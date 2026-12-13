from collections import Counter
from statistics import mean

from ground_truth_audit import ATTACK_ACTIONS


def build_combat_summary(episode_metrics, ground_truth_audit):
    combat_records = episode_metrics.combat_records

    summary = {}

    for action in sorted(ATTACK_ACTIONS):
        records = [
            r for r in ground_truth_audit.records
            if r.source == "policy" and r.action == action
        ]

        matched = [
            (r, combat_records[r.command_id])
            for r in records
            if r.command_id in combat_records
        ]

        completed = [r for r in records if r.completed]

        completed_matched = [
            (r, combat) for r, combat in matched
            if r.completed
        ]

        hit_actions = [
            (r, combat) for r, combat in completed_matched
            if combat["damage_dealt"] > 0
        ]

        miss_actions = [
            (r, combat) for r, combat in completed_matched
            if combat["damage_dealt"] <= 0
        ]

        durations = [
            r.ended_at - r.started_at
            for r in completed
            if r.started_at is not None
            and r.ended_at is not None
            and r.ended_at >= r.started_at
        ]

        start_distances = [
            r.gt_distance_start for r in records
            if r.gt_distance_start is not None
        ]

        hit_distances = [
            r.gt_distance_start for r, _ in hit_actions
            if r.gt_distance_start is not None
        ]

        miss_distances = [
            r.gt_distance_start for r, _ in miss_actions
            if r.gt_distance_start is not None
        ]

        damage_dealt = sum(
            combat["damage_dealt"] for _, combat in matched
        )

        damage_taken = sum(
            combat["damage_taken"] for _, combat in matched
        )

        summary[action] = {
            "attempts": len(records),
            "completed": len(completed),
            "interrupted": len(records) - len(completed),
            "matched": len(matched),
            "completed_matched": len(completed_matched),
            "hit_actions": len(hit_actions),
            "miss_actions": len(miss_actions),
            "hit_rate": (
                len(hit_actions) / len(completed_matched)
                if completed_matched else None
            ),
            "damage_dealt": damage_dealt,
            "damage_taken": damage_taken,
            "damage_per_attempt": (
                damage_dealt / len(matched)
                if matched else None
            ),
            "mean_start_distance": (
                mean(start_distances) if start_distances else None
            ),
            "mean_hit_distance": (
                mean(hit_distances) if hit_distances else None
            ),
            "mean_miss_distance": (
                mean(miss_distances) if miss_distances else None
            ),
            "mean_duration": mean(durations) if durations else None,
            "duration_samples": len(durations),
            "distance_samples": len(start_distances),
            "abort_reasons": dict(Counter(
                r.aborted_reason for r in records
                if not r.completed and r.aborted_reason is not None
            )),
        }

    return summary


def format_combat_summary(summary):
    def fmt(value, suffix=""):
        return f"{value:.2f}{suffix}" if value is not None else "N/A"

    lines = ["========== Combat Evaluation =========="]

    for action, stats in summary.items():
        hit_rate = stats["hit_rate"]
        hit_rate_text = (
            f"{hit_rate:.2%}" if hit_rate is not None else "N/A"
        )

        lines.extend([
            f"{action}:",
            f"  Attempts: {stats['attempts']} | "
            f"Completed: {stats['completed']} | "
            f"Interrupted: {stats['interrupted']}",

            f"  Attribution Coverage: "
            f"{stats['matched']}/{stats['attempts']}",

            f"  Hit Actions: {stats['hit_actions']} | "
            f"Miss Actions: {stats['miss_actions']} | "
            f"Attributed Hit Rate: {hit_rate_text}",

            f"  Damage Dealt: {stats['damage_dealt']:.2f} | "
            f"Damage Taken: {stats['damage_taken']:.2f}",

            f"  Damage per Matched Attempt: "
            f"{fmt(stats['damage_per_attempt'])}",

            f"  Mean Start Distance: "
            f"{fmt(stats['mean_start_distance'])} | "
            f"N={stats['distance_samples']}",

            f"  Mean Hit Start Distance: "
            f"{fmt(stats['mean_hit_distance'])}",

            f"  Mean Miss Start Distance: "
            f"{fmt(stats['mean_miss_distance'])}",

            f"  Mean Duration: "
            f"{fmt(stats['mean_duration'], ' sec')} | "
            f"N={stats['duration_samples']}",

            f"  Abort Reasons: {stats['abort_reasons'] or 'None'}",
        ])

    # lines.append("========================================")

    return "\n".join(lines)


def format_policy_summary(summary):
    lines = [
        "========== Policy Evaluation ==========",
        f"Proposals: {summary['proposals']}",
        f"Overrides: {summary['overrides']}",
        f"Override Rate: {summary['override_rate']:.2%}",
        f"Dispatches: {summary['dispatches']}",
        f"No Dispatch: {summary['no_dispatch']}",
        f"Dispatched Overrides: {summary['dispatched_overrides']}",
        f"Dispatch Override Rate: "
        f"{summary['dispatch_override_rate']:.2%}",
        "",
        "Proposal Counts:",
    ]

    for action, count in Counter(
        summary["proposal_counts"]
    ).most_common():
        lines.append(f"  {action}: {count}")

    lines.append("\nOverride Counts:")

    for mapping, count in Counter(
        summary["override_counts"]
    ).most_common():
        lines.append(f"  {mapping}: {count}")

    lines.append("========================================")

    return "\n".join(lines)