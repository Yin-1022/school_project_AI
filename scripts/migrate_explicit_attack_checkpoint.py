from pathlib import Path

import torch

from models import TeacherActorCriticNet

from constant import (
    NUM_ACTIONS,
    EXTRA_DIM,
    ACTOR_CHECKPOINT_PATH,
    LEARNER_CHECKPOINT_PATH,
    ACTION_SPACE_VERSION,
)


OLD_ACTOR_PATH = Path(
    "data/meta/impala_actor_smoke.pt"
)

LEARNING_RATE = 1e-4


def atomic_save(payload, path):
    path.parent.mkdir(parents=True, exist_ok=True)

    temp_path = path.with_suffix(".tmp")
    torch.save(payload, temp_path)
    temp_path.replace(path)


def main():
    if (
        ACTOR_CHECKPOINT_PATH.exists()
        or LEARNER_CHECKPOINT_PATH.exists()
    ):
        raise RuntimeError(
            "Explicit attack checkpoint already exists"
        )

    torch.manual_seed(42)

    old_checkpoint = torch.load(
        OLD_ACTOR_PATH,
        map_location="cpu",
    )

    old_model = TeacherActorCriticNet(
        in_ch=3,
        extra_dim=24,
        num_actions=10,
    )

    old_model.load_state_dict(
        old_checkpoint["model_state_dict"]
    )

    new_model = TeacherActorCriticNet(
        in_ch=3,
        extra_dim=EXTRA_DIM,
        num_actions=NUM_ACTIONS,
    )

    old_state = old_model.state_dict()
    new_state = new_model.state_dict()

    special_keys = {
        "extra_mlp.0.weight",
        "policy_head.weight",
        "policy_head.bias",
        "value_head.weight",
        "value_head.bias",
    }

    with torch.no_grad():

        # Preserve compatible shared parameters.
        for key, value in old_state.items():
            if key in special_keys:
                continue

            if new_state[key].shape != value.shape:
                raise RuntimeError(
                    f"Unexpected shape mismatch: {key}"
                )

            new_state[key].copy_(value)

        # Extra observation migration:
        # Old: [9 + 10 + 5]
        # New: [9 + 12 + 5]

        old_extra = old_state["extra_mlp.0.weight"]
        new_extra = new_state["extra_mlp.0.weight"]

        new_extra.zero_()

        new_extra[:, :19].copy_(
            old_extra[:, :19]
        )

        new_extra[:, 21:26].copy_(
            old_extra[:, 19:24]
        )

        # Preserve original policy outputs.
        old_policy_weight = old_state[
            "policy_head.weight"
        ]

        old_policy_bias = old_state[
            "policy_head.bias"
        ]

        new_policy_weight = new_state[
            "policy_head.weight"
        ]

        new_policy_bias = new_state[
            "policy_head.bias"
        ]

        new_policy_weight[:10].copy_(
            old_policy_weight
        )

        new_policy_bias[:10].copy_(
            old_policy_bias
        )

        # Initialize new attack actions from Advance.
        for attack_id in (10, 11):
            noise = (
                torch.randn_like(old_policy_weight[1])
                * 0.01
            )

            new_policy_weight[attack_id].copy_(
                old_policy_weight[1] + noise
            )

            new_policy_bias[attack_id].copy_(
                old_policy_bias[1] - 0.7
            )

    new_model.load_state_dict(new_state)

    # Value head retains its fresh initialization.
    optimizer = torch.optim.Adam(
        new_model.parameters(),
        lr=LEARNING_RATE,
    )

    actor_payload = {
        "model_state_dict": new_model.state_dict(),
        "training_step": 0,
        "action_space_version": ACTION_SPACE_VERSION,
    }

    learner_payload = {
        **actor_payload,
        "optimizer_state_dict": optimizer.state_dict(),
    }

    atomic_save(
        learner_payload,
        LEARNER_CHECKPOINT_PATH,
    )

    atomic_save(
        actor_payload,
        ACTOR_CHECKPOINT_PATH,
    )

    print(
        "Migrated checkpoint:",
        f"10 -> {NUM_ACTIONS} actions,",
        f"24 -> {EXTRA_DIM} extra features",
    )

    print(
        "Source training step:",
        old_checkpoint["training_step"],
    )


if __name__ == "__main__":
    main()