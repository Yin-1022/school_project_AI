import numpy as np

from constant import ACTION_ID_TO_NAME, RL_MAX_CONSECUTIVE_SEARCH
from policy import is_ready

ACTION_NAME_TO_ID = {
    name: action_id
    for action_id, name in ACTION_ID_TO_NAME.items()
}

ATTACK_ACTIONS = {"Attack1", "Attack2", "Attack3"}.intersection(ACTION_NAME_TO_ID)

def build_action_mask(pol_state, frame_id_end, info, mode="masked"):
    if mode == "rl_v2":
        return build_rl_action_mask(
            pol_state, frame_id_end, info
        )

    mask = np.ones(len(ACTION_ID_TO_NAME), dtype=np.bool_,)

    # 永久 legality：
    # 新遊戲版本已經不存在 Retreat
    mask[ACTION_NAME_TO_ID["Retreat"]] = False

    if not info.get("visible", 0):
        for action in ATTACK_ACTIONS:
            mask[ACTION_NAME_TO_ID[action]] = False

    if "Attack3" in ACTION_NAME_TO_ID and (
        not info.get("jump_ready", False) or info.get("strafe_rejection_active", False)
    ):
        mask[ACTION_NAME_TO_ID["Attack3"]] = False

    if mode == "baseline":
        if not mask.any():
            raise RuntimeError(
                "Action mask contains no valid actions"
            )
        return mask

    if mode != "masked":
        raise ValueError(
            f"Unknown action mask mode: {mode}"
        )

    if not is_ready(pol_state, "EvadeBack", frame_id_end):
        mask[ACTION_NAME_TO_ID["EvadeBack"]] = False

    if not is_ready(pol_state, "SearchTurn", frame_id_end):
        mask[ACTION_NAME_TO_ID["SearchTurnLeft"]] = False
        mask[ACTION_NAME_TO_ID["SearchTurnRight"]] = False

    if not is_ready(pol_state, "PatrolStep", frame_id_end):
        mask[ACTION_NAME_TO_ID["PatrolStepLeft"]] = False
        mask[ACTION_NAME_TO_ID["PatrolStepRight"]] = False

    visible = info.get("visible", 0)
    phase = info.get("phase", "patrol")

    if visible == 1 and phase == "track":
        mask[ACTION_NAME_TO_ID["SearchTurnLeft"]] = False
        mask[ACTION_NAME_TO_ID["SearchTurnRight"]] = False
        mask[ACTION_NAME_TO_ID["PatrolStepLeft"]] = False
        mask[ACTION_NAME_TO_ID["PatrolStepRight"]] = False

    if not mask.any():
        raise RuntimeError(
            "Action mask contains no valid actions"
        )

    return mask

def build_rl_action_mask(pol_state, frame_id_end, info):
    visible = bool(info.get("visible", 0))
    phase = info.get("phase", "patrol")

    if visible:
        allowed_actions = {
            "Advance",
            "StrafeLeft",
            "StrafeRight",
            "EvadeBack",
            "Attack1",
            "Attack2",
        }

        if info.get("jump_ready", False):
            allowed_actions.add("Attack3")

        if phase != "track":
            allowed_actions.update({
                "SearchTurnLeft",
                "SearchTurnRight",
                "PatrolStepLeft",
                "PatrolStepRight",
            })
    else:
        allowed_actions = {
            "SearchTurnLeft",
            "SearchTurnRight",
            "PatrolStepLeft",
            "PatrolStepRight",
        }

    cooldown_actions = {
        "EvadeBack": {"EvadeBack"},
        "SearchTurn": {"SearchTurnLeft", "SearchTurnRight"},
        "PatrolStep": {"PatrolStepLeft", "PatrolStepRight"},
    }

    for cooldown, actions in cooldown_actions.items():
        if not is_ready(pol_state, cooldown, frame_id_end):
            allowed_actions.difference_update(actions)

    if info.get("strafe_rejection_active", False):
        allowed_actions.difference_update({
            "StrafeLeft", "StrafeRight",
            "Attack1", "Attack2", "Attack3",
        })

        if is_ready(pol_state, "SearchTurn", frame_id_end):
            allowed_actions.update({
                "SearchTurnLeft", "SearchTurnRight"
            })

        if is_ready(pol_state, "PatrolStep", frame_id_end):
            allowed_actions.update({
                "PatrolStepLeft", "PatrolStepRight"
            })

    if info.get("evade_recovery_active", False):
        allowed_actions.discard("EvadeBack")

    if not visible and (
        pol_state.get("search_turn_count", 0)
        >= RL_MAX_CONSECUTIVE_SEARCH
    ):
        allowed_actions.difference_update({
            "SearchTurnLeft",
            "SearchTurnRight",
        })

    return np.asarray([
        action in allowed_actions
        for action in ACTION_ID_TO_NAME.values()
    ], dtype=np.bool_)