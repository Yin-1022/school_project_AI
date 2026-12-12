PRIORITY_NONE = 0
PRIORITY_LOW = 1
PRIORITY_MEDIUM = 2
PRIORITY_HIGH = 3

def resolve_priority_reward(
    reward_high: float,
    reward_medium: float,
    reward_low: float,
    ue_player_damage: float,
    ue_boss_damage: float,
    ue_episode_result: int,
) -> dict:
    high_active = ue_episode_result != 0

    medium_active = (
        ue_player_damage > 1e-8
        or ue_boss_damage > 1e-8
    )

    low_active = abs(reward_low) > 1e-8

    if high_active:
        return {
            "priority": PRIORITY_HIGH,
            "reward": reward_high,
        }

    if medium_active:
        return {
            "priority": PRIORITY_MEDIUM,
            "reward": reward_medium,
        }

    if low_active:
        return {
            "priority": PRIORITY_LOW,
            "reward": reward_low,
        }

    return {
        "priority": PRIORITY_NONE,
        "reward": 0.0,
    }

def resolve_additive_reward(
    reward_high: float,
    reward_medium: float,
    reward_low: float,
    ue_player_damage: float,
    ue_boss_damage: float,
    ue_episode_result: int,
) -> dict:
    resolved = resolve_priority_reward(
        reward_high=reward_high,
        reward_medium=reward_medium,
        reward_low=reward_low,
        ue_player_damage=ue_player_damage,
        ue_boss_damage=ue_boss_damage,
        ue_episode_result=ue_episode_result,
    )

    resolved["reward"] = (
        reward_high
        + reward_medium
        + reward_low
    )

    if (
        resolved["priority"] < PRIORITY_MEDIUM
        and abs(reward_medium) > 1e-8
    ):
        resolved["priority"] = PRIORITY_MEDIUM

    return resolved