from constant import (
    PLAYER_MAX_HP,
    BOSS_MAX_HP,
    TERMINAL_REWARD,
    REJECTED_ACTION_PENALTY,
    ATTACK_MISS_PENALTY,
    SEARCH_REACQUIRE_REWARD,
    SEARCH_LOST_PENALTY,
    ACTION_TIMEOUT_PENALTY,
    TIME_COST_PER_SEC,
    MAX_TIME_COST_PER_STEP,
)

from ground_truth_audit import (
    ATTACK_ACTIONS,
    SEARCH_ACTIONS,
)


def compute_reward_v2(cache: dict) -> dict:
    action = cache["final_action"]
    outcome = cache.get("action_outcome", {})

    # Boss win/loss
    high_reward = (
        TERMINAL_REWARD * cache["ue_episode_result"]
    )

    # Decision-level damage:
    # combat attribution + subsequent runtime effects.
    damage_dealt = (
        cache["ue_player_damage"]
        + cache.get("runtime_damage_dealt", 0.0)
    )

    damage_taken = (
        cache["ue_boss_damage"]
        + cache.get("runtime_damage_taken", 0.0)
    )

    medium_reward = (
        damage_dealt / PLAYER_MAX_HP
        - damage_taken / BOSS_MAX_HP
    )

    low_reward = 0.0

    # Command-specific rejections
    if (
        cache["action_rejected"]
        and cache["rejection_reason"] == "notseeplayer"
        and action in {"StrafeLeft", "StrafeRight"}
    ):
        low_reward -= REJECTED_ACTION_PENALTY

    jump_rejected = (
        action == "Attack3" and cache["action_rejected"]
        and cache["rejection_reason"] == "jumpatt_cd_rejected"
    )
    if jump_rejected:
        low_reward -= REJECTED_ACTION_PENALTY

    if outcome.get("completed", False) and not jump_rejected:
        # Attack, but didn't deal damage 
        if action in ATTACK_ACTIONS:
            if cache["ue_player_damage"] <= 0:
                low_reward -= ATTACK_MISS_PENALTY

        elif action in SEARCH_ACTIONS:
            visible_start = outcome.get("visible_start")
            visible_end = outcome.get("visible_end")

            # Re-found the player
            if visible_start is False and visible_end is True:
                low_reward += SEARCH_REACQUIRE_REWARD

            # Lost the player
            elif visible_start is True and visible_end is False:
                low_reward -= SEARCH_LOST_PENALTY

    # Action timeout penalty
    if not jump_rejected and outcome.get("aborted_reason") in {
        "actstart_timeout",
        "actend_timeout",
    }:
        low_reward -= ACTION_TIMEOUT_PENALTY

    # Time cost penalty
    elapsed_sec = cache.get("decision_elapsed_sec", 0.0)

    low_reward -= min(
        max(0.0, elapsed_sec) * TIME_COST_PER_SEC,
        MAX_TIME_COST_PER_STEP,
    )

    return {
        "high_reward": high_reward,
        "medium_reward": medium_reward,
        "low_reward": low_reward,
    }