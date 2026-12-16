import math
import tempfile
import threading
import unittest
from collections import deque
from pathlib import Path

import torch

import constant as C
from action_mask import build_action_mask
from episode_metrics import EpisodeEventAudit
from ground_truth_audit import GroundTruthAudit
from impala_event_coordinator import consume_action_events
from migrate_attack3 import migrate, convert, OLD, INSERT
from models import TeacherActorCriticNet
from observation_builder import build_extra_tensor
from policy import init_state
from reward_shaping import compute_reward_v2
from runtime.controller import RuntimeController
from stream_io import ActionEvent
from transition_tracker import TransitionTracker


class JumpTests(unittest.TestCase):
    def setUp(self):
        self.r = RuntimeController()
        self.g = GroundTruthAudit()
        self.tr = TransitionTracker(actor_id="x", event_audit=EpisodeEventAudit(100, 500),
                                    ground_truth_audit=self.g)
        a = self.r.policy_action("Attack3")
        self.g.begin_action("Attack3", "policy", expected_runtime_action=a)
        self.g.current.command_id = 2
        self.r.on_action_sent(a, command_id=2)
        self.cache = dict(command_id=2, final_action="Attack3", proposed_action="Attack3",
                          ue_boss_hit_count=0, ue_player_hit_count=0, ue_boss_damage=0.,
                          ue_player_damage=0., action_rejected=False, rejection_reason="",
                          ue_episode_result=0)
        self.tr.record_policy_sent(self.cache)

    def emit(self, *kinds, cid=2, at=100.):
        events = deque(ActionEvent(k, cid, (), at) for k in kinds)
        consume_action_events(runtime=self.r, tracker=self.tr, ground_truth_audit=self.g,
                              event_lock=threading.Lock(), event_state={"action_events": events})

    def test_damage_after_jump_end(self):
        self.emit("actstart", "jumpattstart")
        self.emit("jumpattstart", "jumpattcd", at=100.4)
        self.assertEqual(self.r.jump_ready_at, 110.)
        self.assertFalse(self.cache["action_rejected"])
        self.emit("jumpattend", at=100.83)
        self.assertTrue(self.cache["ue_att3_start"] and self.cache["ue_att3_end"])
        self.assertFalse(self.r.can_send())
        self.tr.record_frame_events(boss_hit_count=0, player_hit_count=1, boss_damage=0.,
                                    player_damage=30., att1_start=False, att1_end=False,
                                    att2_start=False, att2_end=False, episode_done=False,
                                    episode_result=0)
        self.emit("actend", at=102.)
        self.assertTrue(self.r.can_send())
        self.assertAlmostEqual(compute_reward_v2(self.cache)["medium_reward"], .30)
        self.r.reset()
        self.assertEqual(self.r.jump_ready_at, 0.)

    def test_rejection_waits_and_penalizes_once(self):
        self.emit("actstart", "jumpattcd")
        self.assertFalse(self.r.can_send())
        self.emit("jumpattcd", "jumpattstart", "actend", "actend", at=100.2)
        self.assertTrue(self.r.can_send())
        self.assertEqual(self.r.jump_ready_at, 101.)
        self.assertEqual(self.cache["rejection_reason"], "jumpatt_cd_rejected")
        self.assertEqual(self.g.find_command_record(2).aborted_reason, "jumpatt_cd_rejected")
        self.cache["action_outcome"] = {"completed": True}
        self.assertEqual(compute_reward_v2(self.cache)["low_reward"], -C.REJECTED_ACTION_PENALTY)

    def test_stale_and_missing(self):
        for cid in (1, None):
            self.emit("jumpattstart", "jumpattcd", cid=cid)
        self.assertFalse(self.cache["action_rejected"])
        self.assertEqual(self.r.jump_ready_at, 0.)
        self.emit("actstart", "jumpattcd", "actend")
        self.assertTrue(self.cache["action_rejected"])
        self.assertTrue(self.r.can_send())

    def test_mask_and_observation(self):
        state = init_state()
        for visible, ready, rejected in [(1, True, False), (0, True, False),
                                         (1, False, False), (1, True, True)]:
            info = dict(visible=visible, phase="track", jump_ready=ready,
                        strafe_rejection_active=rejected)
            mask = build_action_mask(state, 10, info, mode="rl_v2")
            self.assertEqual(len(mask), 13)
            self.assertEqual(mask[12], bool(visible and ready and not rejected))
        state["last_action"] = "Attack3"
        self.assertEqual(build_extra_tensor({}, state, 10)[0, INSERT].item(), 1.)


    def test_buffered_send_and_activation(self):
        from unittest.mock import Mock
        from stream_infer import send_runtime_action
        from strafe_action_buffer import StrafeActionBuffer

        runtime = RuntimeController()
        gt = GroundTruthAudit()
        parent = runtime.policy_action("StrafeRight")
        gt.begin_action("StrafeRight", "policy", expected_runtime_action=parent)
        gt.current.command_id = 198
        runtime.on_action_sent(parent, command_id=198)
        runtime.on_action_started()
        buf = StrafeActionBuffer()
        client = Mock()
        jump = runtime.policy_action("Attack3")
        cid = send_runtime_action(jump, client, runtime, after_id=198)
        client.send_message.assert_called_once_with("/enemy/action", ["jumpatt", 0., cid, 198])
        self.assertEqual(runtime.execution.state.command_id, 198)
        self.assertEqual(runtime.jump_ready_at, 0.)
        self.cache.update(command_id=cid, frame_id_end=10, info={"visible": 1},
                          actor_policy_step=21, buffer_presence_prob=.98)
        buf.reserve(198, cid, jump, self.cache, init_state(), init_state())
        events = deque([ActionEvent("actstart", cid, (), 11.2),
                        ActionEvent("actend", 198, (), 11.),
                        ActionEvent("jumpattstart", cid, (), 11.3)])
        consume_action_events(runtime=runtime, tracker=self.tr, ground_truth_audit=gt,
                              event_lock=threading.Lock(), event_state={"action_events": events},
                              action_buffer=buf, frame_id=15)
        self.assertEqual(runtime.execution.state.command_id, cid)
        self.assertAlmostEqual(runtime.jump_ready_at, 21.3)
        self.assertIsNone(buf.pending)

    def test_rollout_to_learner(self):
        import numpy as np
        import rollout_logger as logger
        from unittest.mock import patch
        from impala_unroll import build_unrolls
        from impala_learner import train_impala_batch

        self.emit("actstart", "jumpattstart", "jumpattend", "actend")
        self.cache.update(frames=torch.zeros(1, 3, 4, 16, 16), extra=torch.zeros(1, 27),
                          logits=torch.zeros(1, 13), probs=torch.ones(1, 13) / 13,
                          behavior_probs=np.ones(13) / 13, action_mask=np.ones(13, dtype=bool),
                          info=dict(visible=1, phase="track", search_hint=None, motion=.1),
                          pol_state=init_state(), frame_id_end=10, fire_frame=12, map_id="test",
                          ue_att1_start=False, ue_att1_end=False, ue_att2_start=False,
                          ue_att2_end=False, ue_episode_done=True, ue_episode_result=1,
                          actor_policy_step=21)
        buf = []
        with tempfile.TemporaryDirectory() as tmp, patch.object(logger, "ROLLOUT_DIR", Path(tmp)), \
                patch.object(logger, "ROLLOUT_PROFILE", "train"):
            logger.append_cached_step(buf, self.cache, done=1)
            logger.flush_rollout_buffer(buf, "test")
            with np.load(next(Path(tmp).glob("*.npz"))) as data:
                self.assertEqual(data["action_space_version"].item(), "explicit_attack_v2")
                self.assertTrue(data["ue_att3_start"][0] and data["ue_att3_end"][0])
                batch = build_unrolls(data, unroll_length=2)
        model = TeacherActorCriticNet(extra_dim=27, num_actions=13)
        result = train_impala_batch(model, torch.optim.Adam(model.parameters()), batch)
        self.assertTrue(torch.isfinite(result["total_loss"]))
        self.assertEqual(result["action_counts"][12].item(), 1)


class MigrationTests(unittest.TestCase):
    def setUp(self):
        model = TeacherActorCriticNet(extra_dim=26, num_actions=12)
        opt = torch.optim.Adam(model.parameters())
        for p in model.parameters():
            p.grad = torch.ones_like(p)
        opt.step()
        self.actor = dict(model_state_dict=model.state_dict(), action_space_version=OLD,
                          training_step=21)
        self.learner = dict(self.actor, optimizer_state_dict=opt.state_dict())

    def test_mismatched_pair(self):
        with self.assertRaises(ValueError):
            convert(self.actor, dict(self.learner, training_step=22))

    def test_files_and_adam_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = [Path(tmp) / p.name for p in (C.ACTOR_CHECKPOINT_PATH, C.LEARNER_CHECKPOINT_PATH)]
            for path, data in zip(dest, (self.actor, self.learner)):
                torch.save(data, path.with_name(path.name.replace(C.ACTION_SPACE_VERSION, OLD)))
            migrate(Path(tmp), check_only=True)
            self.assertFalse(any(p.exists() for p in dest))
            migrate(Path(tmp))
            with self.assertRaises(FileExistsError):
                migrate(Path(tmp))
            data = torch.load(dest[1], weights_only=True)
            self.assertEqual(data["training_step"], 21)
            model = TeacherActorCriticNet(extra_dim=27, num_actions=13)
            model.load_state_dict(data["model_state_dict"])
            b = model.policy_head.bias.detach()
            self.assertAlmostEqual((b[-2] - b[-1]).item(), math.log(4), places=5)
            opt = torch.optim.Adam(model.parameters())
            opt.load_state_dict(data["optimizer_state_dict"])
            moment = opt.state[model.extra_mlp[0].weight]["exp_avg"]
            self.assertFalse(moment[:, INSERT].any())
            self.assertTrue(moment[:, INSERT + 1:].all())
            for p in model.parameters():
                p.grad = torch.ones_like(p)
            opt.step()
