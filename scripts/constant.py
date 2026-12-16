from pathlib import Path

#For extract_clips.py
CLIP_FRAMES     = 8          
CLIP_STRIDE     = 4          
TARGET_FPS      = 12
FRAME_SIZE      = (192, 192)
RAW_DIR         = Path("data/raw_videos")
OUT_DIR         = Path("data/clips")
ms_per_frame    = int(1000 / TARGET_FPS)
delta_t_ms      = CLIP_STRIDE * ms_per_frame

TAU_ACTION = 0.35
MIN_HOLD_FRAMES = 2
RT_FRAMES = round(0.2 * TARGET_FPS)
CD_EVADE = round(0.8 * TARGET_FPS)
CD_TURN = round(0.3 * TARGET_FPS)
CD_PATROL = round(0.5 * TARGET_FPS)
CD_STRAFE = round(0.6 * TARGET_FPS)
SAME_ACTION_REFIRE_FRAMES = 4
MAX_SEARCH_TURNS = 4
ATTACK3_CD_SEC = 10.0
ATTACK3_RETRY_SEC = 1.0
CD_STRAFE_REJECT_SEC = 2.0
CD_EVADE_AFTER_END_SEC = 1.5
EVADE_END_TIMEOUT_SEC = 8.0
ATOMIC_END_TIMEOUT_SEC = 5.0
STRAFE_END_TIMEOUT_SEC = 6.0
MIN_PATROL_COMMIT_SEC = 1.5
RL_MAX_CONSECUTIVE_SEARCH = 8

TEACHER_DATA_MODE = False
TEACHER_EVADE_PROB = 0.25   
TEACHER_EVADEBACK_PROB = 0.45 

PLAYER_MAX_HP = 100.0
BOSS_MAX_HP = 500.0

POLICY_MODE = "impala"
# "bc"
# "impala"

TRAINING_RUN = "bot_curriculum"
# "controlled"
# "curriculum"
# "bot_curriculum"

CHECKPOINT_DIR = (
    Path("data/meta")
    if TRAINING_RUN == "controlled"
    else Path("data/meta") / TRAINING_RUN
)

# Keep legacy BC and rule policies on their original action layout.
ATTACK3_ENABLED = POLICY_MODE == "impala"
ACTION_SPACE_VERSION = "explicit_attack_v2" if ATTACK3_ENABLED else "explicit_attack_v1"

LEARNER_CHECKPOINT_PATH = (
    CHECKPOINT_DIR / f"impala_learner_{ACTION_SPACE_VERSION}.pt"
)

ACTOR_CHECKPOINT_PATH = (
    CHECKPOINT_DIR / f"impala_actor_{ACTION_SPACE_VERSION}.pt"
)

ACTION_MASK_MODE = "rl_v2"
# "baseline"
# "masked"
# "rl_v2"

MAP_VERSION = "new_map_v1"

ROLLOUT_PROFILE = "train"
# "eval"
# "train"

if ROLLOUT_PROFILE == "eval":
    ROLLOUT_SAVE_EVERY = 1000
elif ROLLOUT_PROFILE == "train":
    ROLLOUT_SAVE_EVERY = 20

REWARD_VERSION = "reward_v3"
ADDITIVE_REWARD_VERSIONS = {"reward_v2", "reward_v3"}

TERMINAL_REWARD = 5.0

REJECTED_ACTION_PENALTY = 0.08
ATTACK_MISS_PENALTY = 0.08
SEARCH_REACQUIRE_REWARD = 0.04
SEARCH_LOST_PENALTY = 0.02
ACTION_TIMEOUT_PENALTY = 0.05

TIME_COST_PER_SEC = 0.005
MAX_TIME_COST_PER_STEP = 0.05

if POLICY_MODE in ["bc", "impala"]:
    rollout_name = (
        f"rollouts_{ACTION_SPACE_VERSION}_"
        f"{ACTION_MASK_MODE}_{REWARD_VERSION}"
    )

    if TRAINING_RUN != "controlled":
        rollout_name += f"_{TRAINING_RUN}"

    ROLLOUT_DIR = Path("data/rollouts") / rollout_name
else:
    ROLLOUT_DIR = Path("data/rollouts/rollouts_rule")

ENABLE_LATENCY_AUDIT = False

ACTION_ID_TO_NAME: dict[int, str] = {
    0: "Hold",
    1: "Advance",
    2: "StrafeLeft",
    3: "StrafeRight",
    4: "EvadeBack",
    5: "Retreat",
    6: "SearchTurnLeft",
    7: "SearchTurnRight",
    8: "PatrolStepLeft",
    9: "PatrolStepRight",
    10: "Attack1",
    11: "Attack2",
}
if ATTACK3_ENABLED:
    ACTION_ID_TO_NAME[12] = "Attack3"

NUM_ACTIONS = len(ACTION_ID_TO_NAME)
EXTRA_DIM = 14 + NUM_ACTIONS

BLOCKING_ACTIONS = {
    "EvadeBack",
    "SearchTurnLeft",
    "SearchTurnRight",
    "Retreat",
    "PatrolStepLeft",
    "PatrolStepRight",
    "Attack1",
    "Attack2",
}
if ATTACK3_ENABLED:
    BLOCKING_ACTIONS.add("Attack3")

obs_features = {
    "frames": {
        "shape": (3, 8, 192, 192),
        "dtype": "float32",
        "range": [0.0, 1.0]
    },
    "extra": {
        "shape": (EXTRA_DIM,),
        "dtype": "float32",
        "features": {
            "visible": {
                "type": "scalar",
                "values": [0.0, 1.0]
            },
            "motion": {
                "type": "scalar",
            },
            "phase": {
                "type": "one_hot",
                "size": 3,
                "mapping": {
                    "track":  [1, 0, 0],
                    "reacq":  [0, 1, 0],
                    "patrol": [0, 0, 1]
                }
            },
            "search_hint": {
                "type": "one_hot",
                "size": 4,
                "mapping": {
                    "left":   [1, 0, 0, 0],
                    "right":  [0, 1, 0, 0],
                    "center": [0, 0, 1, 0],
                    "none":   [0, 0, 0, 1]
                }
            },
            "last_action": {
                "type": "one_hot",
                "size": NUM_ACTIONS,
                "mapping": {
                    name: [
                        int(i == action_id)
                        for i in range(NUM_ACTIONS)
                    ]
                    for action_id, name in ACTION_ID_TO_NAME.items()
                },
            },
            "time_since_last_action": {
                "type": "scalar",
            },
            "hold_active": {
                "type": "scalar",
                "values": [0.0, 1.0]
            },
            "evade_ready": {
                "type": "scalar",
                "values": [0.0, 1.0]
            },
            "turn_ready": {
                "type": "scalar",
                "values": [0.0, 1.0]
            },
            "patrol_ready": {
                "type": "scalar",
                "values": [0.0, 1.0]
            }
        }
    }
}

PHASE_TO_ONEHOT = {
    "track":  [1.0, 0.0, 0.0],
    "reacq":  [0.0, 1.0, 0.0],
    "patrol": [0.0, 0.0, 1.0],
}

SEARCH_HINT_TO_ONEHOT = {
    "left":   [1.0, 0.0, 0.0, 0.0],
    "right":  [0.0, 1.0, 0.0, 0.0],
    "center": [0.0, 0.0, 1.0, 0.0],
    "none":   [0.0, 0.0, 0.0, 1.0],
    None:     [0.0, 0.0, 0.0, 1.0],
}

extra_feature_order = [
    "visible",
    "motion",
    "phase_track",
    "phase_reacq",
    "phase_patrol",
    "search_left",
    "search_right",
    "search_center",
    "search_none",
    "last_action_Hold",
    "last_action_Advance",
    "last_action_StrafeLeft",
    "last_action_StrafeRight",
    "last_action_EvadeBack",
    "last_action_Retreat",
    "last_action_SearchTurnLeft",
    "last_action_SearchTurnRight",
    "last_action_PatrolStepLeft",
    "last_action_PatrolStepRight",
    "last_action_Attack1",
    "last_action_Attack2",
    *(["last_action_Attack3"] if ATTACK3_ENABLED else []),
    "time_since_last_action",
    "hold_active",
    "evade_ready",
    "turn_ready",
    "patrol_ready",
]

