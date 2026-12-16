from time import monotonic
from constant import ROLLOUT_SAVE_EVERY, REWARD_VERSION, ADDITIVE_REWARD_VERSIONS
from episode_metrics import (
    EpisodeEventAudit,
    EpisodeMetrics,
    attribute_combat_events,
)
from rollout_logger import append_cached_step, flush_rollout_buffer
from reward_priority import resolve_priority_reward, resolve_additive_reward
from runtime.types import ActionSource, RuntimeAction

class TransitionTracker:
    """IMPALA transition state owner."""

    def __init__(
        self,
        *,
        actor_id: str,
        event_audit: EpisodeEventAudit,
        ground_truth_audit=None,
        opponent_mode: str = "unknown",
        bot_level: int = 0,
    ):
        self.actor_id = actor_id
        self.event_audit = event_audit
        self.ground_truth_audit = ground_truth_audit

        self.opponent_mode = opponent_mode
        self.bot_level = bot_level

        self.episode_metrics = EpisodeMetrics(
            actor_id=actor_id,
            opponent_mode=self.opponent_mode,
            bot_level=self.bot_level,
        )

        self._rollout_buffer: list[dict] = []
        self._last_step_cache: dict | None = None
        self._terminal_anchor_cache: dict | None = None

    def clear_pending(self) -> None:
        self._last_step_cache = None
        self._terminal_anchor_cache = None

    def reset_episode_state(self) -> None:
        self.clear_pending()

        self.episode_metrics = EpisodeMetrics(
            actor_id=self.actor_id,
            opponent_mode=self.opponent_mode,
            bot_level=self.bot_level,
        )

        # 暫時保留原本行為：Episode Start 不清空 Rollout Buffer

    def drop_buffer_on_disconnect(self) -> None:
        if self._rollout_buffer:
            print(
                f"[rollout] dropping {len(self._rollout_buffer)} steps "
                "on disconnect without terminal result"
            )
            self._rollout_buffer.clear()

    def record_policy_sent(self, cache: dict) -> None:
        cache["opponent_mode"] = self.opponent_mode
        cache["bot_level"] = self.bot_level

        if REWARD_VERSION in ADDITIVE_REWARD_VERSIONS:
            now = monotonic()

            if self._terminal_anchor_cache is not None:
                anchor = self._terminal_anchor_cache

                if "decision_started_at" in anchor:
                    anchor["decision_elapsed_sec"] = (
                        now - anchor["decision_started_at"]
                    )

            cache["decision_started_at"] = now

        self._last_step_cache = cache

    def record_frame_events(
        self,
        *,
        boss_hit_count: int,
        player_hit_count: int,
        boss_damage: float,
        player_damage: float,
        att1_start: bool,
        att1_end: bool,
        att2_start: bool,
        att2_end: bool,
        att3_start: bool = False,
        att3_end: bool = False,
        episode_done: bool,
        episode_result: int,
    ) -> None:
        cache = self._last_step_cache
        if cache is not None and cache["action_rejected"]:
            cache = None

        attribute_combat_events(
            last_step_cache=cache,
            event_audit=self.event_audit,
            boss_hit_count=boss_hit_count,
            player_hit_count=player_hit_count,
            boss_damage=boss_damage,
            player_damage=player_damage,
        )

        if cache is None:
            self._record_runtime_damage(
                boss_damage=boss_damage,
                player_damage=player_damage,
            )
            return

        if att1_start:
            cache["ue_att1_start"] = True
        if att1_end:
            cache["ue_att1_end"] = True
        if att2_start:
            cache["ue_att2_start"] = True
        if att2_end:
            cache["ue_att2_end"] = True
        if att3_start:
            cache["ue_att3_start"] = True
        if att3_end:
            cache["ue_att3_end"] = True

        if episode_done:
            cache["ue_episode_done"] = True
            cache["ue_episode_result"] = episode_result

    def record_terminal_combat(self, snapshot: dict) -> None:
        cache = self._last_step_cache

        if cache is not None and cache["action_rejected"]:
            cache = None

        attribute_combat_events(
            last_step_cache=cache,
            event_audit=self.event_audit,
            boss_hit_count=snapshot["pending_boss_hits"],
            player_hit_count=snapshot["pending_player_hits"],
            boss_damage=snapshot["pending_boss_damage"],
            player_damage=snapshot["pending_player_damage"],
        )

        if cache is None:
            self._record_runtime_damage(
                boss_damage=snapshot["pending_boss_damage"],
                player_damage=snapshot["pending_player_damage"],
            )

    def _record_runtime_damage(
        self,
        boss_damage: float,
        player_damage: float,
    ) -> None:
        if REWARD_VERSION not in ADDITIVE_REWARD_VERSIONS:
            return

        cache = self._last_step_cache
        if cache is None:
            cache = self._terminal_anchor_cache
        if cache is None:
            return

        cache["runtime_damage_taken"] = (
            cache.get("runtime_damage_taken", 0.0)
            + boss_damage
        )

        cache["runtime_damage_dealt"] = (
            cache.get("runtime_damage_dealt", 0.0)
            + player_damage
        )

    def mark_rejected_policy(
        self,
        expected_action: RuntimeAction | None = None,
        reason="notseeplayer",
    ) -> None:
        cache = self._last_step_cache

        if expected_action is not None:
            if (
                expected_action.source != ActionSource.POLICY
                or expected_action.name not in (
                    {"Attack3"} if reason == "jumpatt_cd_rejected"
                    else {"StrafeLeft", "StrafeRight"}
                )
            ):
                raise ValueError(
                    f"Invalid rejected action: {expected_action}"
                )

            if (
                cache is not None
                and cache["final_action"] != expected_action.name
            ):
                raise RuntimeError(
                    "Rejected action/cache mismatch: "
                    f"runtime={expected_action.name}, "
                    f"cache={cache['final_action']}"
                )

        if cache is None:
            return

        attribute_combat_events(
            last_step_cache=None,
            event_audit=self.event_audit,
            boss_hit_count=cache["ue_boss_hit_count"],
            player_hit_count=cache["ue_player_hit_count"],
            boss_damage=cache["ue_boss_damage"],
            player_damage=cache["ue_player_damage"],
        )

        self._record_runtime_damage(
            boss_damage=cache["ue_boss_damage"],
            player_damage=cache["ue_player_damage"],
        )

        cache["ue_boss_hit_count"] = 0
        cache["ue_player_hit_count"] = 0
        cache["ue_boss_damage"] = 0.0
        cache["ue_player_damage"] = 0.0

        cache["ue_att1_start"] = False
        cache["ue_att1_end"] = False
        cache["ue_att2_start"] = False
        cache["ue_att2_end"] = False
        cache["action_rejected"] = True
        cache["rejection_reason"] = reason

    def rotate_at_decision_boundary(self) -> None:
        if self._last_step_cache is None:
            return

        if self._terminal_anchor_cache is not None:
            self._append_and_record_step(
                self._terminal_anchor_cache,
                done=0,
            )

        self._terminal_anchor_cache = self._last_step_cache
        self._last_step_cache = None

        if len(self._rollout_buffer) >= ROLLOUT_SAVE_EVERY:
            flush_rollout_buffer(
                self._rollout_buffer,
                self.actor_id,
                self._terminal_anchor_cache,
            )

    def finalize_transitions(self, episode_result: int) -> None:
        if self._last_step_cache is not None:
            if self._terminal_anchor_cache is not None:
                self._append_and_record_step(
                    self._terminal_anchor_cache,
                    done=0,
                )

            cache = self._last_step_cache

        elif self._terminal_anchor_cache is not None:
            cache = self._terminal_anchor_cache

        else:
            cache = None
            print(
                "[episode warning] terminal received "
                "without any trainable policy transition"
            )

        if cache is not None:
            cache["ue_episode_done"] = True
            cache["ue_episode_result"] = episode_result

            if (
                REWARD_VERSION in ADDITIVE_REWARD_VERSIONS
                and "decision_started_at" in cache
            ):
                cache["decision_elapsed_sec"] = (
                    monotonic() - cache["decision_started_at"]
                )

            self._append_and_record_step(cache, done=1)

        self.clear_pending()

    def _attach_action_outcome(self, cache: dict) -> None:
        if self.ground_truth_audit is None:
            return

        command_id = cache.get("command_id")
        if command_id is None:
            return

        record = self.ground_truth_audit.find_command_record(
            command_id
        )
        if record is None:
            return

        cache["action_outcome"] = {
            "completed": record.completed,
            "aborted_reason": record.aborted_reason,
            "visible_start": record.gt_can_see_start,
            "visible_end": record.gt_can_see_end,
        }

    def _append_and_record_step(
        self,
        cache: dict,
        *,
        done: int,
    ) -> None:
        if REWARD_VERSION in ADDITIVE_REWARD_VERSIONS:
            self._attach_action_outcome(cache)

        rewards = append_cached_step(
            self._rollout_buffer,
            cache,
            done=done,
        )

        if rewards is None:
            return

        resolver = (
            resolve_additive_reward
            if REWARD_VERSION in ADDITIVE_REWARD_VERSIONS
            else resolve_priority_reward
        )

        resolved = resolver(
            reward_high=float(rewards["high_reward"]),
            reward_medium=float(rewards["medium_reward"]),
            reward_low=float(rewards["low_reward"]),
            ue_player_damage=float(cache["ue_player_damage"]),
            ue_boss_damage=float(cache["ue_boss_damage"]),
            ue_episode_result=cache["ue_episode_result"],
        )

        self.episode_metrics.record_transition(
            cache=cache,
            rewards=rewards,
            selected_reward=resolved["reward"],
        )

    def flush(self) -> None:
        if self._rollout_buffer:
            flush_rollout_buffer(
                self._rollout_buffer,
                self.actor_id,
            )
