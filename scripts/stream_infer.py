import cv2
from pathlib import Path
import collections
from copy import deepcopy
from strafe_action_buffer import StrafeActionBuffer
from action_mask import build_action_mask
import torch
import numpy as np
from actor_config import ActorConfig, parse_actor_config
from presence_data import save_presence_sample
from visibility import update as vis_update
from policy import init_state as policy_init, step as rule_policy_step
from stream_io import reset_ue_episode_state, send_action, receive_from_ue, tcp_frame_stream, get_osc_client
from observation_builder import build_frame_tensor, build_extra_tensor, ACTION_NAME_TO_ID
from policy_inference import (
    load_actor_critic_model, load_model, 
    infer_action, infer_actor_critic_action,
    load_action_cls_model, infer_player_state, 
    reload_AC_if_newer,
    CLASS_TO_ID
)
from presence_inference import (
    load_presence_model,
    infer_player_presence,
)
from action_postprocess import apply_action_with_state
import threading
import time
from time import monotonic
from constant import (
    ACTION_ID_TO_NAME,
    POLICY_MODE,
    ACTION_MASK_MODE,
    PLAYER_MAX_HP,
    BOSS_MAX_HP,
    LEARNER_CHECKPOINT_PATH,
    ACTOR_CHECKPOINT_PATH,
    CD_STRAFE_REJECT_SEC,
    CD_EVADE_AFTER_END_SEC,
    EVADE_END_TIMEOUT_SEC,
    ATOMIC_END_TIMEOUT_SEC,
    MIN_PATROL_COMMIT_SEC,
    STRAFE_END_TIMEOUT_SEC,
)
from behavior_policy import compute_behavior_probs
from episode_metrics import EpisodeEventAudit, PendingCombatEvents
from ground_truth_audit import GroundTruthAudit
from impala_event_coordinator import consume_action_events, finalize_terminal_episode
from transition_tracker import TransitionTracker
from runtime.controller import RuntimeController
from runtime.types import ExecutionResult, RuntimeAction, ActionSource, ExecutionEndReason
from runtime.adapters.impala_adapter import to_runtime_action, to_osc_payload
from latency_audit import trace_latency

# RAW_DIR = Path("data/raw_videos")
# video_path = RAW_DIR / "raw_video_4_t.mp4"
WEIGHTS_PATH = Path("data/meta/best_teacher_policy.pt")
ACTION_CLS_WEIGHTS_PATH = Path("data/meta/best_action_cls.pt")
PRESENCE_WEIGHTS_PATH = Path("data/meta/best_presence_avgmax_balanced_hardP.pt")
CLIP_FRAMES     = 8          # 每個 clip 的影格數
CLIP_STRIDE     = 4          # 滑窗步長
TARGET_FPS      = 12
FRAME_SIZE      = (192, 192)
SEQ = 0
UE_EVENT_STATE = {
    "att1_active": False,
    "att1_start_pulse": False,
    "att1_end_pulse": False,

    "att2_active": False,
    "att2_start_pulse": False,
    "att2_end_pulse": False,

    "att1_deadline": None,
    "att2_deadline": None,

    "episode_done_flag": False,
    "episode_start_pulse": False,
    "episode_result": 0,

    "act_active": False,
    "act_start_pulse": False,
    "act_end_pulse": False,
    "cantmove_pulse": False,
    "notseeplayer_pulse": False,

    "action_events": collections.deque(maxlen=2048),
    "action_event_overflow": 0,

    "current_map": "unknown",
}
UE_EVENT_LOCK = threading.Lock()
PRESENCE_RECORD_MODE = True
PRESENCE_VIDEO_DIR = Path("data/presence_videos")

def main(config: ActorConfig):
    tracker = None
    video_writer = None
    reconnect_pending = False
    
    try:
        device = "cuda" if torch.cuda.is_available() else "cpu"
        model = None
        loaded_step = 0
        if POLICY_MODE == "bc":
            model = load_model(str(WEIGHTS_PATH), device=device)
        elif POLICY_MODE == "impala":
            model, loaded_step = load_actor_critic_model(str(ACTOR_CHECKPOINT_PATH), device=device)
            print(f"Loaded IMPALA actor step={loaded_step}")
            print(f"[Actor {config.actor_id}]")
            print(f"frame_port={config.frame_port}")
            print(f"action_port={config.action_port}")
            print(f"event_port={config.event_port}")

        action_client = get_osc_client(
            host=config.ue_host,
            action_port=config.action_port,
        )
        event_audit = EpisodeEventAudit(player_max_hp=PLAYER_MAX_HP, boss_max_hp=BOSS_MAX_HP)
        pending_combat = PendingCombatEvents()
        ground_truth_audit = GroundTruthAudit()
        tracker = TransitionTracker(
            actor_id=config.actor_id,
            event_audit=event_audit,
            ground_truth_audit=ground_truth_audit,
            opponent_mode=config.opponent_mode,
            bot_level=config.bot_level,
        )
        receive_from_ue(UE_EVENT_LOCK, UE_EVENT_STATE, event_audit, pending_combat, ground_truth_audit, event_port=config.event_port)
        action_cls_model = load_action_cls_model(str(ACTION_CLS_WEIGHTS_PATH), device=device)

        presence_model = load_presence_model(
            str(PRESENCE_WEIGHTS_PATH),
            device=device,
        )
        presence_state = init_presence_state()

        vis_state = None                    
        pol_state = policy_init() 
        ENABLE_STRAFE_ACTION_BUFFER = True
        ENABLE_PERSISTENT_MOVEMENT = True
        runtime = RuntimeController(model="IMPALA", persistent_movement=ENABLE_PERSISTENT_MOVEMENT)
        

        action_buffer = StrafeActionBuffer()
        frame_ring_buffer = collections.deque(maxlen=CLIP_FRAMES)
        pushed_frames = 0
        recv_frames = 0
        sample_every = 1
        decision_count = 0
        completed_episodes = 0
        terminal_handled = False
        force_decision = False
        global SEQ

        print("ACTION_MASK_MODE: ", ACTION_MASK_MODE)
        print(f"Opponent mode={config.opponent_mode}")
        print(f"Bot level={config.bot_level}")

        for frame in tcp_frame_stream(host=config.frame_host, frame_port=config.frame_port, img_w=192, img_h=192, img_c=3, debug_show=False):
            if frame is None:
                episode_done_now = False
                episode_result_now = 0

                # 給 OSC callback 一點時間把 terminal result 寫進 shared state
                for _ in range(10):   # 最多等 10 * 0.02 = 0.2 秒
                    with UE_EVENT_LOCK:
                        episode_done_now = UE_EVENT_STATE["episode_done_flag"]
                        episode_result_now = UE_EVENT_STATE["episode_result"]
                    if episode_done_now:
                        break
                    time.sleep(0.02)

                if episode_done_now and episode_result_now in (-1, 1) and not terminal_handled:
                    print("[UE event] episode done (disconnect terminal append)")

                    finalize_terminal_episode(
                        runtime=runtime,
                        tracker=tracker,
                        event_audit=event_audit,
                        pending_combat=pending_combat,
                        ground_truth_audit=ground_truth_audit,
                        event_lock=UE_EVENT_LOCK,
                        event_state=UE_EVENT_STATE,
                        episode_result=episode_result_now,
                        policy_step=loaded_step,
                        action_buffer=action_buffer,
                        frame_id=max(0, pushed_frames - 1),
                    )

                    terminal_handled = True

                    completed_episodes += 1

                    print(
                        f"[session] Completed episodes: "
                        f"{completed_episodes}/"
                        f"{config.max_episodes or 'unlimited'}"
                    )

                    if (
                        config.max_episodes > 0
                        and completed_episodes >= config.max_episodes
                    ):
                        print("[session] Episode limit reached")
                        break
                    tracker.clear_pending()
                else:
                    tracker.drop_buffer_on_disconnect()

                    if not terminal_handled:
                        tracker.reset_episode_state()

                        with UE_EVENT_LOCK:
                            event_audit.reset()
                            pending_combat.reset()
                            ground_truth_audit.reset()

                action_buffer.reset()
                print("[stream] disconnected, waiting for UE reconnect")
                tracker.clear_pending()
                reconnect_pending = True
                continue

            if reconnect_pending:
                print("[stream] UE reconnected, resetting runtime state")

                presence_state = init_presence_state()
                vis_state = None
                pol_state = policy_init()

                frame_ring_buffer.clear()
                pushed_frames = 0
                recv_frames = 0

                runtime.reset()
                action_buffer.reset()

                force_decision = False

                terminal_handled = False

                tracker.reset_episode_state()

                with UE_EVENT_LOCK:
                    event_audit.reset()
                    pending_combat.reset()
                    ground_truth_audit.reset()

                    UE_EVENT_STATE["episode_done_flag"] = False
                    UE_EVENT_STATE["episode_result"] = 0

                reset_ue_episode_state(
                    UE_EVENT_LOCK=UE_EVENT_LOCK,
                    UE_EVENT_STATE=UE_EVENT_STATE,
                )

                reconnect_pending = False

            with UE_EVENT_LOCK:
                episode_started = UE_EVENT_STATE["episode_start_pulse"]
                episode_done = UE_EVENT_STATE["episode_done_flag"]
                episode_result = UE_EVENT_STATE["episode_result"]
                current_map = UE_EVENT_STATE["current_map"]

                if episode_started:
                    UE_EVENT_STATE["episode_start_pulse"] = False

            if current_map != "unknown":
                tracker.episode_metrics.map_id = current_map

            if episode_done and episode_result in (-1, 1) and not terminal_handled:

                finalize_terminal_episode(
                    runtime=runtime,
                    tracker=tracker,
                    event_audit=event_audit,
                    pending_combat=pending_combat,
                    ground_truth_audit=ground_truth_audit,
                    event_lock=UE_EVENT_LOCK,
                    event_state=UE_EVENT_STATE,
                    episode_result=episode_result,
                    policy_step=loaded_step,
                    action_buffer=action_buffer,
                    frame_id=max(0, pushed_frames - 1),
                )
                terminal_handled = True
                completed_episodes += 1

                print(
                    f"[session] Completed episodes: "
                    f"{completed_episodes}/"
                    f"{config.max_episodes or 'unlimited'}"
                )

                if (
                    config.max_episodes > 0
                    and completed_episodes >= config.max_episodes
                ):
                    print("[session] Episode limit reached")
                    break

            if episode_started:
                print("[episode] New episode started, resetting runtime state")
                presence_state = init_presence_state()
                vis_state = None
                pol_state = policy_init()

                frame_ring_buffer.clear()

                pushed_frames = 0
                recv_frames = 0
                runtime.reset()
                action_buffer.reset()
                force_decision = False
                terminal_handled = False
                tracker.reset_episode_state()

                with UE_EVENT_LOCK:
                    event_audit.reset()
                    pending_combat.reset()
                    ground_truth_audit.reset()

                reset_ue_episode_state(UE_EVENT_LOCK=UE_EVENT_LOCK, UE_EVENT_STATE=UE_EVENT_STATE)
            elif terminal_handled:
                continue

            recv_frames += 1

            if recv_frames % sample_every != 0:
                continue

            frame = cv2.resize(frame, FRAME_SIZE, interpolation=cv2.INTER_AREA)
            
            if PRESENCE_RECORD_MODE:
                if video_writer is None:
                    PRESENCE_VIDEO_DIR.mkdir(parents=True, exist_ok=True)

                    timestamp = int(time.time())
                    video_path = (
                        PRESENCE_VIDEO_DIR
                        / f"presence_raw_{config.actor_id}_{timestamp}.mp4"
                    )

                    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

                    video_writer = cv2.VideoWriter(
                        str(video_path),
                        fourcc,
                        TARGET_FPS,
                        FRAME_SIZE,
                    )

                    if not video_writer.isOpened():
                        raise RuntimeError(
                            f"Failed to open video writer: {video_path}"
                        )

                    print(f"[presence-record] started: {video_path}")

                video_writer.write(frame)
            
            frame_ring_buffer.append(frame)
            pushed_frames += 1

            # =====================================
            # ID-aware Action Event Processing
            # =====================================

            event_force_decision = consume_action_events(
                runtime=runtime,
                tracker=tracker,
                ground_truth_audit=ground_truth_audit,
                event_lock=UE_EVENT_LOCK,
                event_state=UE_EVENT_STATE,
                action_buffer=action_buffer,
                pending_combat=pending_combat,
                frame_id=max(0, pushed_frames - 1),
            )

            force_decision |= event_force_decision

            now = monotonic()

            expired_attacks = runtime.attack.check_timeouts(now=now)

            for attack in expired_attacks:
                print(
                    f"[attack watchdog] "
                    f"{attack} timeout -> auto unfreeze"
                )

            # Execution Timeout
            current_action = runtime.execution.state.current_action

            action_name = (
                current_action.name
                if current_action is not None
                else None
            )

            if action_name == "EvadeBack":
                runtime.execution.end_timeout = EVADE_END_TIMEOUT_SEC
            elif action_name in {"StrafeLeft", "StrafeRight"}:
                runtime.execution.end_timeout = STRAFE_END_TIMEOUT_SEC
            else:
                runtime.execution.end_timeout = ATOMIC_END_TIMEOUT_SEC

            action_buffer.check_timeout(now)
            timeout_result = runtime.tick(now=now)
            if timeout_result is not None and action_buffer.pending is not None:
                raise RuntimeError("Predecessor watchdog expired with a live UE reservation; restart round")

            if timeout_result is not None:
                if timeout_result.reason in {
                    ExecutionEndReason.START_TIMEOUT,
                    ExecutionEndReason.END_TIMEOUT,
                }:                    
                    trace_latency(
                        "action_timeout",
                        command_id=timeout_result.command_id,
                        action=timeout_result.action.name,
                        reason=timeout_result.reason.value,
                    )
                    
                    print(
                        f"[execution watchdog] "
                        f"{timeout_result.action.name} "
                        f"{timeout_result.reason.value}"
                    )

                    with UE_EVENT_LOCK:
                        ground_truth_audit.record_action_ended(
                            timeout_result.command_id, now
                        )
                        ground_truth_audit.abort_action(
                            timeout_result.reason.value
                        )

                    force_decision = True

            if len(frame_ring_buffer) < CLIP_FRAMES:
                continue

            if (not force_decision) and (
                pushed_frames % CLIP_STRIDE != 0
            ):
                continue

            forced = force_decision
            force_decision = False

            frame_id_end = pushed_frames - 1

            trace_latency(
                "decision_start",
                frame_id=frame_id_end,
                forced=forced,
            )

            frames = build_frame_tensor(frame_ring_buffer)

            presence_prob = infer_player_presence(
                frames=frames,
                model=presence_model,
            )

            presence_raw = int(presence_prob >= 0.60)

            presence_stable = update_presence_state(
                state=presence_state,
                probability=presence_prob,
                enter_threshold=0.60,
                exit_threshold=0.45,
                enter_required=2,
                exit_required=3,
            )

            pred_out = infer_player_state(frames, action_cls_model)
            raw_pred_name = pred_out["pred_name"]
            pred_conf = pred_out["conf"]
            pred_topk_ids = pred_out["topk_ids"][0]
            pred_topk_probs = pred_out["topk_probs"][0]
            pred_topk_names = [pred_out["pred_name"]]  # 先下面再補更完整 mapping
            none_id = CLASS_TO_ID["none"]
            none_prob = pred_out["probs"][0, none_id].item()

            if presence_stable == 1:
                pred_name = raw_pred_name
            else:
                pred_name = "none"

            info, vis_state = vis_update(
                vis_state,
                frames,
                pred_name=pred_name,
                visible=presence_stable,
                frame_id_end=frame_id_end,
            )

            runtime.on_visibility_updated(bool(info["visible"]))
            info["persistent_active"] = (
                runtime.execution.state.busy
                and runtime.execution.is_persistent(
                    runtime.execution.state.current_action
                )
            )

            extra_tensor = build_extra_tensor(info, pol_state, frame_id_end)
            trace_latency(
                "perception_completed",
                frame_id=frame_id_end,
            )
            now = monotonic()

            with UE_EVENT_LOCK:
                ue_boss_hit_count = pending_combat.boss_hit_count
                ue_player_hit_count = pending_combat.player_hit_count
                ue_boss_damage = pending_combat.boss_damage
                ue_player_damage = pending_combat.player_damage
                ue_episode_done = UE_EVENT_STATE["episode_done_flag"]
                ue_episode_result = UE_EVENT_STATE["episode_result"]

                pending_combat.reset()

            tracker.record_frame_events(
                boss_hit_count=ue_boss_hit_count,
                player_hit_count=ue_player_hit_count,
                boss_damage=ue_boss_damage,
                player_damage=ue_player_damage,
                att1_start=False,
                att1_end=False,
                att2_start=False,
                att2_end=False,
                episode_done=ue_episode_done,
                episode_result=ue_episode_result,
            )
            
            if ue_boss_hit_count>0:
                print(f"[UE event] boss hit x {ue_boss_hit_count}")
                runtime.on_boss_hit(visible=bool(info["visible"]))
            if ue_player_hit_count>0:
                print(f"[UE event] player hit x {ue_player_hit_count}")
            if ue_episode_done and ue_episode_result in (-1, 1) and not terminal_handled:
                print("[UE event] episode done")

                finalize_terminal_episode(
                    runtime=runtime,
                    tracker=tracker,
                    event_audit=event_audit,
                    pending_combat=pending_combat,
                    ground_truth_audit=ground_truth_audit,
                    event_lock=UE_EVENT_LOCK,
                    event_state=UE_EVENT_STATE,
                    episode_result=ue_episode_result,
                    policy_step=loaded_step,
                    action_buffer=action_buffer,
                    frame_id=max(0, pushed_frames - 1),
                )
                terminal_handled = True

                completed_episodes += 1

                print(
                    f"[session] Completed episodes: "
                    f"{completed_episodes}/"
                    f"{config.max_episodes or 'unlimited'}"
                )

                if (
                    config.max_episodes > 0
                    and completed_episodes >= config.max_episodes
                ):
                    print("[session] Episode limit reached")
                    break

                continue

            with UE_EVENT_LOCK:
                events_pending = (
                    bool(UE_EVENT_STATE["action_events"])
                    or bool(UE_EVENT_STATE["episode_done_flag"])
                )

            if events_pending:
                force_decision = True
                continue

            current_action = runtime.execution.state.current_action

            if action_buffer.pending is not None:
                continue

            buffering = (
                ENABLE_STRAFE_ACTION_BUFFER
                and POLICY_MODE == "impala"
                and ACTION_MASK_MODE == "rl_v2"
                and runtime.execution.can_prepare_buffer()
                and not runtime.attack.is_attacking()
                and runtime.recovery.next_action() is None
                and runtime.fallback.next_action() is None
                and runtime.hit_reaction.next_action() is None
            )

            if not runtime.can_send() and not buffering:
                if runtime.attack.is_attacking():
                    print(
                        f"[decision freeze] attack_active=1 "
                        f"at t={frame_id_end:05d}, skip new inference"
                    )
                continue
 
            # Shared Runtime Pending Actions
            runtime_action = None if buffering else runtime.next_action()

            if runtime_action is not None:
                source_map = {
                    ActionSource.RUNTIME_RECOVERY: "recovery",
                    ActionSource.RUNTIME_FALLBACK: "runtime_fallback",
                    ActionSource.RUNTIME_HIT_REACTION: "hit_reaction",
                }

                tracker.rotate_at_decision_boundary()

                with UE_EVENT_LOCK:
                    if runtime.execution.state.busy:
                        ground_truth_audit.retire_current_action()

                    ground_truth_audit.begin_action(
                        action=runtime_action.name,
                        source=source_map[runtime_action.source],
                        expected_runtime_action=runtime_action,
                        pred_visible=int(info["visible"]),
                        presence_prob=float(presence_prob),
                        frame_id_end=frame_id_end,
                        policy_step=loaded_step,
                    )

                command_id = send_runtime_action(
                    runtime_action,
                    action_client,
                    runtime,
                )

                with UE_EVENT_LOCK:
                    ground_truth_audit.current.command_id = command_id

                continue

            if ACTION_MASK_MODE == "rl_v2":
                if frame_id_end < pol_state["hold_until_frame"]:
                    continue

                execution_state = runtime.execution.state
                current_action = execution_state.current_action

                if (
                    execution_state.busy
                    and current_action is not None
                    and current_action.name == "PatrolStep"
                    and execution_state.started_at is not None
                    and not info["visible"]
                    and monotonic() - execution_state.started_at
                        < MIN_PATROL_COMMIT_SEC
                ):
                    continue
                              
                now = time.monotonic()

                last_strafe_rejection = next((
                    r for r in reversed(ground_truth_audit.records)
                    if r.source == "policy"
                    and r.aborted_reason == "notseeplayer_rejected"
                    and r.ended_at is not None
                ), None)

                last_evade_end = next((
                    r for r in reversed(ground_truth_audit.records)
                    if r.source == "policy"
                    and r.action == "EvadeBack"
                    and r.ended_at is not None
                ), None)

                info["strafe_rejection_active"] = (
                    last_strafe_rejection is not None
                    and now - last_strafe_rejection.ended_at < CD_STRAFE_REJECT_SEC
                )

                info["evade_recovery_active"] = (
                    last_evade_end is not None
                    and now - last_evade_end.ended_at < CD_EVADE_AFTER_END_SEC
                )

            decision_state = deepcopy(pol_state) if buffering else pol_state
            if info["visible"]:
                decision_state["search_turn_count"] = 0

            trace_latency(
                "policy_pipeline_start",
                frame_id=frame_id_end,
            )

            info["jump_ready"] = monotonic() >= runtime.jump_ready_at
            action_mask = build_action_mask(
                decision_state, frame_id_end, info,
                mode=ACTION_MASK_MODE,
            )

            if not action_mask.any():
                continue

            if POLICY_MODE == "bc":
                policy_out = infer_action(frames, extra_tensor, model, sample=True, action_mask=action_mask)

            elif POLICY_MODE == "impala":
                policy_out = infer_actor_critic_action(frames, extra_tensor, model, sample=True, action_mask=action_mask)

                trace_latency(
                    "policy_completed",
                    frame_id=frame_id_end,
                )

            elif POLICY_MODE == "rule":
                rule_pred_name, rule_conf = derive_rule_pred_name(info)

                proposed_action, pol_state, _, fire_frame = rule_policy_step(
                    pol_state,
                    pred_name=rule_pred_name,
                    conf=rule_conf,
                    visible=info["visible"],
                    phase=info["phase"],
                    search_hint=info["search_hint"],
                    frame_id_end=frame_id_end,
                )

                action = proposed_action
                action_conf = 1.0
                topk_actions = [proposed_action]
                topk_confs = [1.0]

                # rollout_logger 仍需要 logits/probs，先放假資料
                num_actions = len(ACTION_ID_TO_NAME)
                logits_np = np.zeros((1, num_actions), dtype=np.float32)
                probs_np = np.zeros((1, num_actions), dtype=np.float32)
                action_id = ACTION_NAME_TO_ID[proposed_action]
                logits_np[0, action_id] = 1.0
                probs_np[0, action_id] = 1.0

                logits_for_log = torch.from_numpy(logits_np)
                probs_for_log = torch.from_numpy(probs_np)

            if POLICY_MODE in ["bc", "impala"]:
                proposed_action = policy_out["action_name"]
                action_conf = policy_out["conf"]
                valid_topk = [
                    (int(action_id), float(prob))
                    for action_id, prob in zip(
                        policy_out["topk_ids"][0],
                        policy_out["topk_probs"][0],
                    )
                    if action_mask[int(action_id)] and prob > 0
                ]
                topk_actions = [
                    ACTION_ID_TO_NAME[action_id]
                    for action_id, _ in valid_topk
                ]
                topk_confs = [
                    prob for _, prob in valid_topk
                ]

                logits_for_log = policy_out["logits"]
                probs_for_log = policy_out["probs"]

                policy_probs_np = (probs_for_log.squeeze(0).detach().cpu().numpy())

                behavior_probs, action_mapping = compute_behavior_probs(
                    prob=policy_probs_np,
                    pol_state=decision_state,
                    topk_actions=topk_actions,
                    frame_id_end=frame_id_end,
                    info=info,
                    action_mask=action_mask,
                    mode=ACTION_MASK_MODE
                )

                with UE_EVENT_LOCK:
                    events_pending = (
                        bool(UE_EVENT_STATE["action_events"])
                        or bool(UE_EVENT_STATE["episode_done_flag"])
                    )

                if events_pending:
                    force_decision = True
                    continue

                action, decision_state, fire_frame = apply_action_with_state(
                    decision_state,
                    proposed_action=proposed_action,
                    topk_actions=topk_actions,
                    frame_id_end=frame_id_end,
                    info=info,
                    mode=ACTION_MASK_MODE,
                )

                proposed_action_id = ACTION_NAME_TO_ID[proposed_action]
                expected_final_action_id = action_mapping[proposed_action_id]
                actual_final_action_id = ACTION_NAME_TO_ID[action]

                if expected_final_action_id != actual_final_action_id:
                    raise RuntimeError(
                        "Simulated final action does not match "
                        "production final action"
                    )
            elif POLICY_MODE == "rule":
                behavior_probs = np.zeros(len(ACTION_ID_TO_NAME),dtype=np.float32)
                behavior_probs[ACTION_NAME_TO_ID[action]] = 1.0

            if not buffering and POLICY_MODE in {"bc", "impala"}:
                pol_state = decision_state

            print(
                f"[t={frame_id_end:05d}] "
                f"presence={presence_prob:.2f} "
                f"raw={presence_raw} "
                f"stable={presence_stable} "
                f"streak=({presence_state['present_streak']},"
                f"{presence_state['absent_streak']}) "
                f"| raw_pred={raw_pred_name}({pred_conf:.2f}) "
                f"effective_pred={pred_name} "
                f"none_prob={none_prob:.2f} "
                f"visible={info['visible']} "
                f"phase={info['phase']} "
                f"hint={info['search_hint']} "
                f"motion={info['motion']:.4f} "
                f"→ proposed_action={proposed_action}({action_conf:.2f}) "
                f"final_action={action} "
                f"fire@{fire_frame} "
                f"hold_until={decision_state['hold_until_frame']} "
                f"topk={list(zip(topk_actions, topk_confs))}"
            )

            if not buffering:
                tracker.episode_metrics.record_policy_decision(
                    proposed_action=proposed_action,
                    final_action=action,
                    dispatched=fire_frame is not None,
                )

            if fire_frame is None:
                trace_latency(
                    "decision_no_dispatch",
                    frame_id=frame_id_end,
                    proposed_action=proposed_action,
                    final_action=action,
                )
                continue

            SEQ += 1
            jsonMsg = {
                "type": "boss_action",
                "ts_frame": frame_id_end,
                "fire_frame": fire_frame,
                "hold_until": pol_state["hold_until_frame"],
                "action": action,
                "params": {},
                "meta": {
                    "conf": action_conf,
                    "phase": info["phase"],
                    "search_hint": info["search_hint"],
                },
                "seq": SEQ
            }

            selected_action = (to_runtime_action(action) if buffering
                               else runtime.next_action(to_runtime_action(action)))

            if (
                selected_action is None
                or selected_action.source != ActionSource.POLICY
            ):
                raise RuntimeError("Policy dispatch was unexpectedly preempted")

            with UE_EVENT_LOCK:
                current_map = UE_EVENT_STATE["current_map"]

            policy_cache = {
                "frames": frames,
                "extra": extra_tensor,
                "logits": logits_for_log,
                "probs": probs_for_log,
                "behavior_probs": behavior_probs,

                "proposed_action": proposed_action,
                "final_action": action,

                "info": info,
                "pol_state": deepcopy(decision_state if buffering else pol_state),

                "frame_id_end": frame_id_end,
                "fire_frame": fire_frame,

                "ue_att1_start": False,
                "ue_att1_end": False,
                "ue_att2_start": False,
                "ue_att2_end": False,
                "ue_att3_start": False,
                "ue_att3_end": False,
                "ue_boss_hit_count": 0,
                "ue_player_hit_count": 0,
                "ue_boss_damage": 0,
                "ue_player_damage": 0,
                "ue_episode_done": False,
                "ue_episode_result": 0,
                "action_rejected": False,
                "rejection_reason": "",

                "action_mask": action_mask.copy(),
                "actor_policy_step": loaded_step,
                "map_id": current_map,
            }

            if buffering:
                # Last check after inference; no reservation if an end,
                # timeout, rejection or episode event is already queued.
                with UE_EVENT_LOCK:
                    if UE_EVENT_STATE["action_events"] or UE_EVENT_STATE["episode_done_flag"]:
                        force_decision = True
                        continue
                    parent_id = runtime.execution.state.command_id
                    if not runtime.execution.can_prepare_buffer():
                        continue
                    command_id = send_runtime_action(
                        selected_action, action_client, runtime,
                        after_id=parent_id,
                    )
                    policy_cache["command_id"] = command_id
                    policy_cache["buffer_presence_prob"] = float(presence_prob)
                    action_buffer.reserve(
                        parent_id, command_id, selected_action,
                        policy_cache, decision_state, pol_state,
                    )
                print(f"[buffer] #{command_id} reserved after #{parent_id}")
                if POLICY_MODE == "impala":
                    decision_count += 1
                    if decision_count % 10 == 0:
                        loaded_step = reload_AC_if_newer(
                            model, loaded_step, str(ACTOR_CHECKPOINT_PATH), device=device
                        )
                continue

            continuation_from = None
            previous_action = (runtime.execution.state.current_action)

            if (
                runtime.execution.state.busy
                and runtime.execution.is_persistent(previous_action)
                and previous_action == selected_action
            ):
                continuation_from = runtime.execution.state.command_id

            tracker.rotate_at_decision_boundary()
            with UE_EVENT_LOCK:
                if runtime.execution.state.busy:
                    ground_truth_audit.retire_current_action()

                ground_truth_audit.begin_action(
                    action=action,
                    source="policy",
                    expected_runtime_action=selected_action,
                    pred_visible=int(info["visible"]),
                    presence_prob=float(presence_prob),
                    frame_id_end=frame_id_end,
                    policy_step=loaded_step,
                )
                current_map = UE_EVENT_STATE["current_map"]
                ground_truth_audit.current.continuation_from = continuation_from

            tracker.record_policy_sent(policy_cache)

            command_id = send_runtime_action(
                selected_action,
                action_client,
                runtime,
            )
            policy_cache["command_id"] = command_id

            with UE_EVENT_LOCK:
                ground_truth_audit.current.command_id = command_id

            print(
                f"[execution] sent {action}, waiting for /actstart"
            )

            if POLICY_MODE == "impala":
                decision_count+=1

                if decision_count %10 == 0:
                    loaded_step = reload_AC_if_newer(model, loaded_step, str(ACTOR_CHECKPOINT_PATH), device=device)

    finally:
        if video_writer is not None:
            video_writer.release()
            print("[presence-record] video saved")

        cv2.destroyAllWindows()

        if tracker is not None:
            tracker.flush()

def init_presence_state() -> dict:
    return {
        "visible": 0,
        "present_streak": 0,
        "absent_streak": 0,
    }


def update_presence_state(
    state: dict,
    probability: float,
    enter_threshold: float = 0.60,
    exit_threshold: float = 0.25,
    enter_required: int = 2,
    exit_required: int = 2,
) -> int:
    """
    raw present:
      probability >= 0.60

    raw absent:
      probability < 0.25

    0.25~0.60:
      模糊區域，暫時維持原 visible
    """

    if probability >= enter_threshold:
        state["present_streak"] += 1
        state["absent_streak"] = 0

    elif probability < exit_threshold:
        state["absent_streak"] += 1
        state["present_streak"] = 0

    else:
        # 落在 hysteresis 中間區，不切換狀態
        state["present_streak"] = 0
        state["absent_streak"] = 0

    if state["visible"] == 0:
        if state["present_streak"] >= enter_required:
            state["visible"] = 1
            state["present_streak"] = 0

    else:
        if state["absent_streak"] >= exit_required:
            state["visible"] = 0
            state["absent_streak"] = 0

    return state["visible"]

def derive_rule_pred_name(info):
    if info["visible"] == 0:
        return "none", 1.0

    if info["phase"] == "track":
        return "move", 0.8

    return "idle", 0.6

def send_runtime_action(
    action: RuntimeAction,
    action_client,
    runtime: RuntimeController,
    *, after_id=0,
) -> int:
    payload = to_osc_payload(action)

    osc_action_map = {
        "Advance": "advance_noatt",
        "StrafeLeft": "StrafeLeft_noatt",
        "StrafeRight": "StrafeRight_noatt",
        "PatrolStep": "PatrolStep_noatt",
        "Attack1": "attack1",
        "Attack2": "attack2",
        "Attack3": "jumpatt",
    }

    payload["action"] = osc_action_map.get(
        action.name,
        action.name,
    )

    if action.name in {"PatrolStep", "SearchTurn"}:
        payload["angle"] = action.value

    command_id = send_action(
        payload,
        action_client=action_client,
        after_id=after_id,
    )

    if not after_id:
        runtime.on_action_sent(
            action,
            command_id=command_id,
        )

    return command_id

# def save_teacher_sample(frames, extra, action_name, frame_id_end):
#     out_dir = Path("data/teacher_samples")
#     out_dir.mkdir(parents=True, exist_ok=True)

#     frames = frames.squeeze(0).detach().cpu().numpy()   # shape (C,T,H,W)
#     extra = extra.squeeze(0).detach().cpu().numpy()     # shape (24,)
#     if action_name not in ACTION_NAME_TO_ID:
#         raise ValueError(f"Unknown action_name: {action_name}")
#     action_id = ACTION_NAME_TO_ID[action_name]

#     timestamp = int(time.time() * 1000)
#     out_path = out_dir / f"sample_{timestamp}_{frame_id_end:06d}.npz"

#     np.savez(
#         out_path, 
#         frames=frames, 
#         extra=extra, 
#         action_id=np.int64(action_id),
#         action_name=action_name,
#         frame_id_end=np.int64(frame_id_end),
#     )
#     print(f"Saved teacher sample to {out_path}")
    
if __name__ == "__main__":
    config = parse_actor_config()
    main(config)