from math import isfinite
from episode_finalizer import finalize_episode
from ground_truth_audit import GroundTruthAudit
from episode_metrics import EpisodeEventAudit, PendingCombatEvents
from runtime.controller import RuntimeController
from runtime.types import ExecutionEndReason
from transition_tracker import TransitionTracker
from latency_audit import trace_latency

def handle_rejection_pulse(
    *,
    pulse: bool,
    runtime: RuntimeController,
    tracker: TransitionTracker,
    ground_truth_audit: GroundTruthAudit,
    event_lock,
) -> bool:
    """Reconcile a rejected Strafe immediately."""

    if not pulse:
        return False

    result = runtime.on_notseeplayer()

    if result is None:
        return False

    if result.reason != ExecutionEndReason.REJECTED:
        raise RuntimeError(
            f"Unexpected rejection reason: {result.reason}"
        )

    # The Tracker owns Policy Cache and combat attribution.
    tracker.mark_rejected_policy(
        expected_action=result.action,
        reason="notseeplayer",
    )

    # The Audit owns execution records.
    with event_lock:
        current = ground_truth_audit.current

        if current is not None:
            if current.expected_runtime_action == result.action:
                ground_truth_audit.abort_action(
                    "notseeplayer_rejected"
                )
            else:
                print(
                    "[audit warning] rejected action mismatch: "
                    f"expected={current.expected_runtime_action}, "
                    f"received={result.action}"
                )

    print(
        f"[execution] {result.action.name} rejected "
        "-> runtime fallback pending"
    )

    return True


def finalize_terminal_episode(
    *,
    runtime: RuntimeController,
    tracker: TransitionTracker,
    event_audit: EpisodeEventAudit,
    pending_combat: PendingCombatEvents,
    ground_truth_audit: GroundTruthAudit,
    event_lock,
    event_state: dict,
    episode_result: int,
    policy_step: int,
) -> dict:
    """Reconcile pending rejection before finalizing an episode."""

    if episode_result not in (-1, 1):
        raise ValueError(
            f"Invalid terminal episode result: {episode_result}"
        )

    # Consume any rejection arriving after the last frame poll.
    if "action_events" in event_state:
        consume_action_events(
            runtime=runtime,
            tracker=tracker,
            ground_truth_audit=ground_truth_audit,
            event_lock=event_lock,
            event_state=event_state,
        )

    else:
        # Legacy path for existing callers/tests.
        with event_lock:
            rejection_pulse = bool(
                event_state.get("notseeplayer_pulse", False)
            )
            event_state["notseeplayer_pulse"] = False

        handle_rejection_pulse(
            pulse=rejection_pulse,
            runtime=runtime,
            tracker=tracker,
            ground_truth_audit=ground_truth_audit,
            event_lock=event_lock,
        )

    summary = finalize_episode(
        tracker=tracker,
        event_audit=event_audit,
        pending_combat=pending_combat,
        ground_truth_audit=ground_truth_audit,
        event_lock=event_lock,
        episode_result=episode_result,
        policy_step=policy_step,
    )

    # No recovery/fallback/hit-reaction survives terminal.
    runtime.reset()

    return summary

def consume_action_events(
    *,
    runtime: RuntimeController,
    tracker: TransitionTracker,
    ground_truth_audit: GroundTruthAudit,
    event_lock,
    event_state: dict,
) -> bool:
    """
    Consume queued OSC action events.

    Returns True when a fresh policy decision is needed.
    """

    with event_lock:
        if event_state.get("action_event_overflow", 0):
            raise RuntimeError(
                "OSC action event queue overflow"
            )

        events = list(event_state["action_events"])
        event_state["action_events"].clear()

    force_decision = False

    # 保留同批次中 rejection 優先於 actend 的既有語意。
    # 目前每批最多只有一個正在執行的 Command。
    rejected_ids = {
        event.command_id
        for event in events
        if event.event_type == "notseeplayer"
    }

    ending_events = []

    for event in events:
        kind = event.event_type
        cid = event.command_id

        if kind in {
            "actstart",
            "actend",
            "act_abort",
            "actrunning",
            "cantmove",
            "strafeleftfail",
            "notseeplayer",
            "failtoplayer",
            "att1start",
            "att1end",
            "att2start",
            "att2end",
            "timeout",
            "actready",
        }:
            trace_latency(
                "event_consumed",
                command_id=cid,
                event_type=kind,
                received_at=event.received_at,
                current_command_id=(
                    runtime.execution.state.command_id
                ),
            )

        if cid is None:
            print(f"[OSC warning] Missing ID: {kind}")
            continue

        # Ground Truth 可回填已完成的歷史紀錄。
        if kind == "enemy/status":
            status = parse_status_payload(event.payload)

            if status is not None:
                can_see, distance = status

                with event_lock:
                    ground_truth_audit.record_enemy_status(
                        can_see=can_see,
                        distance=distance,
                        command_id=cid,
                    )

            continue

        # Target loss is an execution failure, not an initial rejection.
        # It may arrive after /actend; attribute by ID, never to the
        # current command implicitly. Do not trigger wall recovery.
        if kind == "failtoplayer":
            with event_lock:
                ground_truth_audit.record_failure_signal(
                    "failtoplayer", command_id=cid,
                )
            continue

        # UE forced a Strafe to terminate.
        # Keep the action active until actend/act_abort or watchdog.
        if kind == "timeout":
            with event_lock:
                ground_truth_audit.record_failure_signal(
                    "ue_timeout",
                    command_id=cid,
                )

            accepted = runtime.execution.on_strafe_timeout(cid)

            if accepted:
                print(
                    f"[execution] #{cid} UE Strafe timeout "
                    "-> waiting for action end"
                )

            continue

        # Attack End 可能晚於 Action End。
        if kind in {"att1end", "att2end"}:
            attack_type = kind[:4]

            accepted = runtime.on_attack_end(
                attack_type,
                command_id=cid,
            )

            if accepted:
                record_attack_event(tracker, kind)
                force_decision = True

            continue

        if runtime.execution.matches_retiring_command(cid):
            if kind in {"act_abort", "actend"}:
                if kind == "act_abort":
                    status = parse_status_payload(
                        event.payload
                    )

                    if status is not None:
                        with event_lock:
                            ground_truth_audit.record_abort_status(
                                command_id=cid,
                                can_see=status[0],
                                distance=status[1],
                            )

                result = runtime.on_action_superseded(cid)

                if result is not None:
                    with event_lock:
                        ground_truth_audit.record_action_ended(
                            cid, event.received_at
                        )
                        ground_truth_audit.finish_superseded_action(
                            command_id=cid,
                        )

                    print(
                        f"[execution] #{cid} "
                        f"{result.action.name} superseded"
                    )

                    force_decision = True

            continue

        # 其他事件必須屬於目前 Command。
        if not runtime.execution.matches_command(cid):
            print(
                f"[OSC stale] #{cid} {kind}, "
                f"current=#{runtime.execution.state.command_id}"
            )
            continue

        if kind == "actstart":
            runtime.on_action_started()

            with event_lock:
                ground_truth_audit.record_action_started(
                    cid, event.received_at
                )

        elif kind == "actrunning":
            accepted = runtime.on_action_running(cid)

            if accepted:
                with event_lock:
                    ground_truth_audit.record_action_started(
                        cid, event.received_at
                    )
                force_decision = True

        elif kind == "actready":
            accepted = runtime.execution.on_action_ready(cid)

            if accepted:
                print(
                    f"[execution] #{cid} "
                    "Strafe action buffer ready"
                )

                force_decision = True

        elif kind in {"att1start", "att2start"}:
            attack_type = kind[:4]

            accepted = runtime.on_attack_start(
                attack_type,
                command_id=cid,
            )

            if accepted:
                record_attack_event(tracker, kind)

                with event_lock:
                    ground_truth_audit.record_action_started(
                        cid, event.received_at
                    )

        elif kind == "cantmove":
            with event_lock:
                ground_truth_audit.record_failure_signal(
                    "cantmove"
                )

            if cid not in rejected_ids:
                runtime.on_cantmove()
                force_decision = True

        elif kind == "strafeleftfail":
            with event_lock:
                ground_truth_audit.record_failure_signal(
                    "strafeleftfail"
                )

        elif kind in {
            "actend",
            "act_abort",
            "notseeplayer",
        }:
            ending_events.append(event)

    # 先處理同一批次的 GT 與 Attack 資料，
    # 再結束 Command。
    ending_events.sort(
        key=lambda event: (
            event.event_type != "notseeplayer"
        )
    )

    for event in ending_events:
        cid = event.command_id
        kind = event.event_type

        if not runtime.execution.matches_command(cid):
            continue

        if kind == "notseeplayer":
            rejected = handle_rejection_pulse(
                pulse=True,
                runtime=runtime,
                tracker=tracker,
                ground_truth_audit=ground_truth_audit,
                event_lock=event_lock,
            )

            if rejected:
                with event_lock:
                    ground_truth_audit.record_action_ended(
                        cid, event.received_at
                    )

            force_decision |= rejected
            continue

        if kind == "actend":
            result = runtime.on_action_ended()

            if result is not None:
                with event_lock:
                    ground_truth_audit.record_action_ended(
                        cid, event.received_at
                    )

                    if result.reason == ExecutionEndReason.END_TIMEOUT:
                        ground_truth_audit.abort_action(
                            result.reason.value
                        )

                    else:
                        ground_truth_audit.finish_action(
                            result.action
                        )

        else:
            status = parse_status_payload(event.payload)

            with event_lock:
                if status is not None:
                    ground_truth_audit.record_abort_status(
                        command_id=cid,
                        can_see=status[0],
                        distance=status[1],
                    )

            result = runtime.on_action_aborted(cid)

            if result is not None:
                with event_lock:
                    ground_truth_audit.record_action_ended(
                        cid, event.received_at
                    )

                    ground_truth_audit.abort_action(
                        result.reason.value
                    )

        if result is not None:
            trace_latency(
                "action_resolved",
                command_id=result.command_id,
                action=result.action.name,
                reason=result.reason.value,
            )
            print(
                f"[execution] #{result.command_id} "
                f"{result.action.name} "
                f"{result.reason.value}"
            )

            force_decision = True

    return force_decision

def parse_status_payload(payload):
    if len(payload) < 2:
        print(f"[GT warning] Invalid payload: {payload}")
        return None

    visible, distance = payload[:2]

    if (
        not isinstance(visible, (bool, int))
        or visible not in (0, 1)
    ):
        return None

    if (
        isinstance(distance, bool)
        or not isinstance(distance, (int, float))
        or not isfinite(distance)
        or distance < 0
    ):
        return None

    return bool(visible), float(distance)

def record_attack_event(
    tracker: TransitionTracker,
    event_type: str,
) -> None:
    tracker.record_frame_events(
        boss_hit_count=0,
        player_hit_count=0,
        boss_damage=0.0,
        player_damage=0.0,
        att1_start=event_type == "att1start",
        att1_end=event_type == "att1end",
        att2_start=event_type == "att2start",
        att2_end=event_type == "att2end",
        episode_done=False,
        episode_result=0,
    )
