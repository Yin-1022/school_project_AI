from dataclasses import dataclass, field
from collections import Counter
from runtime.types import RuntimeAction

EPS = 1e-3
MOVEMENT_ACTIONS = {
    "Advance",
    "StrafeLeft",
    "StrafeRight",
}

SEARCH_ACTIONS = {
    "SearchTurnLeft",
    "SearchTurnRight",
    "PatrolStepLeft",
    "PatrolStepRight",

    # runtime actions
    "SearchTurn",
    "PatrolStep",
}

ATTACK_ACTIONS = {"Attack1", "Attack2", "Attack3"}

BEFORE_AFTER_STATUS_ACTIONS = (
    MOVEMENT_ACTIONS
    | SEARCH_ACTIONS
    | ATTACK_ACTIONS
)

@dataclass
class GroundTruthActionRecord:
    action: str
    source: str
    expected_runtime_action: RuntimeAction | None = None

    pred_visible: int | None = None
    presence_prob: float | None = None
    frame_id_end: int | None = None
    policy_step: int | None = None

    gt_can_see_start: bool | None = None
    gt_distance_start: float | None = None

    gt_can_see_end: bool | None = None
    gt_distance_end: float | None = None

    failure_signals: set[str] = field(default_factory=set)
    completed: bool = False
    aborted_reason: str | None = None

    command_id: int | None = None
    started_at: float | None = None
    ended_at: float | None = None

    continuation_from: int | None = None

    proxy_can_see_start: bool | None = None
    proxy_distance_start: float | None = None

    end_status_from_abort: bool = False

@dataclass
class GroundTruthAudit:
    current: GroundTruthActionRecord | None = None
    records: list = field(default_factory=list)

    unmatched_status: int = 0
    unmatched_distance: int = 0
    unmatched_failure_signal: int = 0
    action_mismatch: int = 0

    def begin_action(
            self, 
            action: str, 
            source: str, 
            pred_visible: int | None = None, 
            presence_prob: float | None = None, 
            frame_id_end: int | None = None, 
            policy_step: int | None = None, 
            expected_runtime_action: RuntimeAction | None = None,
    ):
        if self.current is not None:
            self.action_mismatch += 1
            self.current.completed = False
            self.current.aborted_reason = "begin_action called while another action is in progress"
            self.records.append(self.current)
        self.current = GroundTruthActionRecord(
            action=action,
            source=source,
            expected_runtime_action=expected_runtime_action,
            pred_visible=pred_visible,
            presence_prob=presence_prob,
            frame_id_end=frame_id_end,
            policy_step=policy_step,
        )

    def record_action_started(self, command_id: int, received_at: float):
        record = self.find_command_record(command_id)

        if record is not None and record.started_at is None:
            record.started_at = received_at

    def record_action_ended(self, command_id: int, received_at: float):
        record = self.find_command_record(command_id)

        if record is not None and record.ended_at is None:
            record.ended_at = received_at

    def record_enemy_status(self, can_see: bool, distance: float, command_id: int | None = None,):
        record = (
            self.current
            if command_id is None
            else self.find_command_record(command_id)
        )

        if record is None:
            self.unmatched_status += 1
            return

        if record.action not in BEFORE_AFTER_STATUS_ACTIONS:
            self.unmatched_status += 1
            return

        if record.gt_can_see_start is None:
            record.gt_can_see_start = can_see
            record.gt_distance_start = distance
            return

        if record.gt_can_see_end is None:
            record.gt_can_see_end = can_see
            record.gt_distance_end = distance
            return

        self.unmatched_status += 1

    def record_abort_status(
        self,
        command_id: int,
        can_see: bool,
        distance: float,
    ) -> None:
        record = self.find_command_record(command_id)

        if record is None:
            self.unmatched_status += 1
            return

        record.gt_can_see_end = can_see
        record.gt_distance_end = distance
        record.end_status_from_abort = True

    def record_enemy_distance(self, distance: float):
        if self.current is None or self.current.action not in MOVEMENT_ACTIONS:
            self.unmatched_distance += 1
            return
        if self.current.action in MOVEMENT_ACTIONS:
            self.current.gt_distance_end = distance

    def find_command_record(
        self,
        command_id: int,
    ) -> GroundTruthActionRecord | None:
        if (
            self.current is not None
            and self.current.command_id == command_id
        ):
            return self.current

        for record in reversed(self.records):
            if record.command_id == command_id:
                return record

        return None

    def finish_action(self, action: str | RuntimeAction):
        if self.current is None:
            self.action_mismatch += 1
            return

        current = self.current

        if isinstance(action, RuntimeAction):
            expected = current.expected_runtime_action
            matched = (
                expected is not None
                and expected == action
            )
        else:
            # 相容舊版純字串 Audit 呼叫。
            # 已綁定 RuntimeAction 的紀錄不能退回字串自我驗證。
            expected = current.action
            matched = (
                current.expected_runtime_action is None
                and expected == action
            )

        if not matched:
            self.action_mismatch += 1
            current.completed = False
            current.aborted_reason = (
                f"finish mismatch: expected={expected}, got={action}"
            )
        else:
            current.completed = True

        self.records.append(current)
        self.current = None

    def abort_action(self, reason: str):
        if self.current is None:
            self.action_mismatch += 1
            return
        self.current.completed = False
        self.current.aborted_reason = reason
        self.records.append(self.current)
        self.current = None

    def record_failure_signal(
        self,
        reason: str,
        command_id: int | None = None,
    ):
        record = (
            self.current
            if command_id is None
            else self.find_command_record(command_id)
        )

        if record is None or (
            reason in {"failtoplayer", "ue_timeout"}
            and record.action not in {
                "StrafeLeft",
                "StrafeRight",
            }
        ):
            self.unmatched_failure_signal += 1
            return

        record.failure_signals.add(reason)

        # Handle a timeout notification arriving after actend.
        if reason == "ue_timeout" and record.completed:
            record.completed = False
            record.aborted_reason = "actend_timeout"

    def retire_current_action(self) -> None:
        if self.current is None:
            return

        self.records.append(self.current)
        self.current = None

    def finish_superseded_action(self,command_id: int) -> None:
        record = self.find_command_record(command_id)

        if record is None:
            self.action_mismatch += 1
            return

        record.completed = True
        record.aborted_reason = None

    def resolve_continuation_proxies(self):
        records_by_id = {
            record.command_id: record
            for record in self.records
            if record.command_id is not None
        }

        for record in self.records:
            if record.continuation_from is None:
                continue

            previous = records_by_id.get(
                record.continuation_from
            )

            if (
                previous is None
                or not previous.completed
                or not previous.end_status_from_abort
                or previous.expected_runtime_action != record.expected_runtime_action
                or record.gt_distance_start is not None
            ):
                continue

            record.proxy_can_see_start = (
                previous.gt_can_see_end
            )

            record.proxy_distance_start = (
                previous.gt_distance_end
            )

    def finalize_unclosed_records(self) -> None:
        for record in self.records:
            if (
                not record.completed
                and record.aborted_reason is None
            ):
                record.aborted_reason = "episode_terminal"

    def reset(self):
        self.current = None
        self.records.clear()
        self.unmatched_status = 0
        self.unmatched_distance = 0
        self.unmatched_failure_signal = 0
        self.action_mismatch = 0

    def build_summary(self):
        movement_records = [
            record
            for record in self.records
            if (
                record.source == "policy"
                and record.action in MOVEMENT_ACTIONS
            )
        ]

        search_records = [
            record
            for record in self.records
            if (
                record.source == "policy"
                and record.action in SEARCH_ACTIONS
            )
        ]

        perception_records = [
            r for r in self.records
            if r.source == "policy"
            and r.action in BEFORE_AFTER_STATUS_ACTIONS
        ]

        perception_summary = build_perception_summary(
            perception_records
        )

        perception_by_group = {
            group: build_perception_summary([
                r for r in perception_records
                if r.action in actions
            ])
            for group, actions in {
                "movement": MOVEMENT_ACTIONS,
                "search": SEARCH_ACTIONS,
                "attack": ATTACK_ACTIONS,
            }.items()
        }

        coverage = {}
        for action in MOVEMENT_ACTIONS | SEARCH_ACTIONS:
            records = [
                r for r in self.records
                if r.source == "policy"
                and r.action == action
                and r.completed
            ]

            measured = [
                r for r in records
                if r.gt_distance_start is not None
                and r.gt_distance_end is not None
            ]

            proxy_measured = [
                r for r in records
                if r.gt_distance_start is None
                and r.proxy_distance_start is not None
                and r.gt_distance_end is not None
            ]

            proxy_deltas = [
                r.proxy_distance_start - r.gt_distance_end
                for r in proxy_measured
            ]

            coverage[action] = {
                "completed": len(records),
                "measured": len(measured),
                "proxy_measured": len(proxy_measured),
                "missing": (
                    len(records)
                    - len(measured)
                    - len(proxy_measured)
                ),
                "proxy_mean_delta": (
                    sum(proxy_deltas) / len(proxy_deltas)
                    if proxy_deltas else 0.0
                ),
            }

        movement_summary = {}
        for action in MOVEMENT_ACTIONS:
            records = [r for r in movement_records if r.action == action]
            completed_count = sum(r.completed for r in records)

            measured_records = [
                r for r in records
                if (
                    r.completed
                    and r.gt_distance_start is not None
                    and r.gt_distance_end is not None
                )
            ]
            deltas = [
                r.gt_distance_start - r.gt_distance_end
                for r in measured_records
            ]
            close_count = sum(delta > EPS for delta in deltas)
            farther_count = sum(delta < -EPS for delta in deltas)
            unchanged_count = len(deltas) - close_count - farther_count

            failure_signals = Counter(
                signal
                for r in records
                for signal in r.failure_signals
            )

            abort_reasons = Counter(
                r.aborted_reason
                for r in records
                if (
                    not r.completed
                    and r.aborted_reason is not None
                )
            )

            movement_summary[action] = {
                "attempts": len(records),
                "completed": completed_count,
                "aborted": len(records) - completed_count,  
                "abort_reasons": dict(abort_reasons),
                "failure_signals": dict(failure_signals),
                "completed_with_failure": sum(
                    r.completed and bool(r.failure_signals) for r in records
                ),
                "closer": close_count,
                "farther": farther_count,
                "unchanged": unchanged_count,
                "mean_delta_distance": sum(deltas) / len(deltas) if deltas else 0.0,
            }

        search_summary = {}
        for action in SEARCH_ACTIONS:
            records = [r for r in search_records if r.action == action]
            completed_count = sum(r.completed for r in records)

            measured_records = [
                r for r in records
                if (
                    r.completed
                    and r.gt_can_see_start is not None
                    and r.gt_can_see_end is not None
                    and r.gt_distance_start is not None
                    and r.gt_distance_end is not None
                )
            ]
            visible_after_count = sum(bool(r.gt_can_see_end) for r in measured_records)

            start_distances = [
                r.gt_distance_start
                for r in measured_records
                if r.gt_distance_start is not None
            ]

            end_distances = [
                r.gt_distance_end
                for r in measured_records
                if r.gt_distance_end is not None
            ]

            reacquired = sum(
                not r.gt_can_see_start and r.gt_can_see_end
                for r in measured_records
            )

            failed_reacquire = sum(
                not r.gt_can_see_start and not r.gt_can_see_end
                for r in measured_records
            )

            maintained = sum(
                r.gt_can_see_start and r.gt_can_see_end
                for r in measured_records
            )

            lost = sum(
                r.gt_can_see_start and not r.gt_can_see_end
                for r in measured_records
            )

            reacquire_attempts = reacquired + failed_reacquire

            reacquire_rate = (
                reacquired / reacquire_attempts
                if reacquire_attempts > 0
                else 0.0
            )

            search_summary[action] = {
                "attempts": len(records),
                "completed": completed_count,
                "aborted": len(records) - completed_count,
                "visible_after": visible_after_count,
                "reacquired": reacquired,
                "failed_reacquire": failed_reacquire,
                "maintained": maintained,
                "lost": lost,
                "reacquire_rate": reacquire_rate,
                "mean_start_distance": sum(start_distances) / len(start_distances) if start_distances else 0.0,
                "mean_end_distance": sum(end_distances) / len(end_distances) if end_distances else 0.0,
            }

        return {
            "perception": perception_summary,
            "perception_by_group": perception_by_group,
            "movement": movement_summary,
            "search": search_summary,
            "coverage": coverage,

            "diagnostics": {
                "unmatched_status": self.unmatched_status,
                "unmatched_distance": self.unmatched_distance,
                "unmatched_failure_signal": self.unmatched_failure_signal,
                "action_mismatch": self.action_mismatch,
            },
        }

def build_perception_summary(records):
    records = [
        r for r in records
        if r.pred_visible is not None
        and r.gt_can_see_start is not None
    ]

    tp = sum(r.pred_visible == 1 and r.gt_can_see_start for r in records)
    tn = sum(r.pred_visible == 0 and not r.gt_can_see_start for r in records)
    fp = sum(r.pred_visible == 1 and not r.gt_can_see_start for r in records)
    fn = sum(r.pred_visible == 0 and r.gt_can_see_start for r in records)

    def ratio(numerator, denominator):
        return numerator / denominator if denominator else 0.0

    return {
        "compared": len(records),
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "accuracy": ratio(tp + tn, len(records)),
        "precision": ratio(tp, tp + fp),
        "recall": ratio(tp, tp + fn),
        "specificity": ratio(tn, tn + fp),
        "f1": ratio(2 * tp, 2 * tp + fp + fn),
    }

def format_perception_summary(name, stats):
    def rate(key, denominator):
        return f"{stats[key]:.2%}" if denominator else "N/A"

    tp, tn = stats["tp"], stats["tn"]
    fp, fn = stats["fp"], stats["fn"]

    return (
        f"  {name}: N={stats['compared']}\n"
        f"    TP={tp} | TN={tn} | FP={fp} | FN={fn}\n"
        f"    Accuracy={rate('accuracy', stats['compared'])} | "
        f"Precision={rate('precision', tp + fp)} | "
        f"Recall={rate('recall', tp + fn)}\n"
        f"    Specificity={rate('specificity', tn + fp)} | "
        f"F1={rate('f1', 2 * tp + fp + fn)}\n"
    )

def format_gt_summary(summary: dict) -> str:
    perception = summary["perception"]
    movement = summary["movement"]
    search = summary["search"]
    diagnostics = summary["diagnostics"]

    coverage_text = f"Ground Truth Coverage:\n"

    for action, stats in sorted(summary.get("coverage", {}).items()):
        if not stats["completed"]:
            continue

        coverage_text += (
            f"  {action}: "
            f"Measured={stats['measured']} | "
            f"Proxy={stats['proxy_measured']} | "
            f"Missing={stats['missing']} | "
            f"Completed={stats['completed']} | "
            f"Proxy Mean ΔDistance={stats['proxy_mean_delta']:+.2f}\n"
        )

    perception_text = format_perception_summary(
        "Overall", perception
    )

    for group, stats in summary.get("perception_by_group", {}).items():
        perception_text += format_perception_summary(
            group.capitalize(), stats
        )

    return (
        "========== Ground Truth Audit ==========\n"

        "Perception:\n"
        f"{perception_text}"

        "\nMovement:\n"
        f"  Advance:\n"
        f"    Attempts: {movement['Advance']['attempts']} | "
        f"Completed: {movement['Advance']['completed']} | "
        f"Aborted: {movement['Advance']['aborted']}\n"
        f"    Abort Reasons: "
        f"{format_reason_counts(movement['Advance']['abort_reasons'])}\n"
        f"    Failure Signals: "
        f"{format_reason_counts(movement['Advance']['failure_signals'])}\n"
        f"    Completed With Failure: "
        f"{movement['Advance'].get('completed_with_failure', 0)}\n"
        f"    Closer: {movement['Advance']['closer']} | "
        f"Farther: {movement['Advance']['farther']} | "
        f"Unchanged: {movement['Advance']['unchanged']}\n"
        f"    Mean ΔDistance: "
        f"{movement['Advance']['mean_delta_distance']:+.2f}\n"

        f"  StrafeLeft:\n"
        f"    Attempts: {movement['StrafeLeft']['attempts']} | "
        f"Completed: {movement['StrafeLeft']['completed']} | "
        f"Aborted: {movement['StrafeLeft']['aborted']}\n"
        f"    Abort Reasons: "
        f"{format_reason_counts(movement['StrafeLeft']['abort_reasons'])}\n"
        f"    Failure Signals: "
        f"{format_reason_counts(movement['StrafeLeft']['failure_signals'])}\n"
        f"    Completed With Failure: "
        f"{movement['StrafeLeft'].get('completed_with_failure', 0)}\n"
        f"    Closer: {movement['StrafeLeft']['closer']} | "
        f"Farther: {movement['StrafeLeft']['farther']} | "
        f"Unchanged: {movement['StrafeLeft']['unchanged']}\n"
        f"    Mean ΔDistance: "
        f"{movement['StrafeLeft']['mean_delta_distance']:+.2f}\n"

        f"  StrafeRight:\n"
        f"    Attempts: {movement['StrafeRight']['attempts']} | "
        f"Completed: {movement['StrafeRight']['completed']} | "
        f"Aborted: {movement['StrafeRight']['aborted']}\n"
        f"    Abort Reasons: "
        f"{format_reason_counts(movement['StrafeRight']['abort_reasons'])}\n"
        f"    Failure Signals: "
        f"{format_reason_counts(movement['StrafeRight']['failure_signals'])}\n"
        f"    Completed With Failure: "
        f"{movement['StrafeRight'].get('completed_with_failure', 0)}\n"
        f"    Closer: {movement['StrafeRight']['closer']} | "
        f"Farther: {movement['StrafeRight']['farther']} | "
        f"Unchanged: {movement['StrafeRight']['unchanged']}\n"
        f"    Mean ΔDistance: "
        f"{movement['StrafeRight']['mean_delta_distance']:+.2f}\n"

        "\nSearch:\n"
        f"  SearchTurnLeft:\n"
        f"    Attempts: {search['SearchTurnLeft']['attempts']} | "
        f"Completed: {search['SearchTurnLeft']['completed']} | "
        f"Aborted: {search['SearchTurnLeft']['aborted']}\n"
        f"    Reacquired: {search['SearchTurnLeft']['reacquired']} | "
        f"Failed: {search['SearchTurnLeft']['failed_reacquire']}\n"
        f"    Maintained: {search['SearchTurnLeft']['maintained']} | "
        f"Lost: {search['SearchTurnLeft']['lost']}\n"
        f"    Reacquire Rate: {search['SearchTurnLeft']['reacquire_rate']:.2%}\n"
        f"    Mean Start Distance: {search['SearchTurnLeft']['mean_start_distance']:.2f}\n"
        f"    Mean End Distance: {search['SearchTurnLeft']['mean_end_distance']:.2f}\n"

        f"  SearchTurnRight:\n"
        f"    Attempts: {search['SearchTurnRight']['attempts']} | "
        f"Completed: {search['SearchTurnRight']['completed']} | "
        f"Aborted: {search['SearchTurnRight']['aborted']}\n"
        f"    Reacquired: {search['SearchTurnRight']['reacquired']} | "
        f"Failed: {search['SearchTurnRight']['failed_reacquire']}\n"
        f"    Maintained: {search['SearchTurnRight']['maintained']} | "
        f"Lost: {search['SearchTurnRight']['lost']}\n"
        f"    Reacquire Rate: {search['SearchTurnRight']['reacquire_rate']:.2%}\n"
        f"    Mean Start Distance: {search['SearchTurnRight']['mean_start_distance']:.2f}\n"
        f"    Mean End Distance: {search['SearchTurnRight']['mean_end_distance']:.2f}\n"

        f"  PatrolStepLeft:\n"
        f"    Attempts: {search['PatrolStepLeft']['attempts']} | "
        f"Completed: {search['PatrolStepLeft']['completed']} | "
        f"Aborted: {search['PatrolStepLeft']['aborted']}\n"
        f"    Reacquired: {search['PatrolStepLeft']['reacquired']} | "
        f"Failed: {search['PatrolStepLeft']['failed_reacquire']}\n"
        f"    Maintained: {search['PatrolStepLeft']['maintained']} | "
        f"Lost: {search['PatrolStepLeft']['lost']}\n"
        f"    Reacquire Rate: {search['PatrolStepLeft']['reacquire_rate']:.2%}\n"
        f"    Mean Start Distance: {search['PatrolStepLeft']['mean_start_distance']:.2f}\n"
        f"    Mean End Distance: {search['PatrolStepLeft']['mean_end_distance']:.2f}\n"

        f"  PatrolStepRight:\n"
        f"    Attempts: {search['PatrolStepRight']['attempts']} | "
        f"Completed: {search['PatrolStepRight']['completed']} | "
        f"Aborted: {search['PatrolStepRight']['aborted']}\n"
        f"    Reacquired: {search['PatrolStepRight']['reacquired']} | "
        f"Failed: {search['PatrolStepRight']['failed_reacquire']}\n"
        f"    Maintained: {search['PatrolStepRight']['maintained']} | "
        f"Lost: {search['PatrolStepRight']['lost']}\n"
        f"    Reacquire Rate: {search['PatrolStepRight']['reacquire_rate']:.2%}\n"
        f"    Mean Start Distance: {search['PatrolStepRight']['mean_start_distance']:.2f}\n"
        f"    Mean End Distance: {search['PatrolStepRight']['mean_end_distance']:.2f}\n"

        f"\n{coverage_text}"

        "\nDiagnostics:\n"
        f"  Unmatched Status: "
        f"{diagnostics['unmatched_status']}\n"
        f"  Unmatched Distance: "
        f"{diagnostics['unmatched_distance']}\n"
        f"  Unmatched Failure Signal: "
        f"{diagnostics['unmatched_failure_signal']}\n"
        f"  Action Mismatch: "
        f"{diagnostics['action_mismatch']}\n"

        # "========================================"
    )

def format_reason_counts(reason_counts: dict) -> str:
    if not reason_counts:
        return "None"

    return ", ".join(
        f"{reason}={count}"
        for reason, count in reason_counts.items()
    )