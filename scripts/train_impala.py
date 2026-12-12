import torch, torch.nn as nn
import numpy as np
from pathlib import Path
import time

from models import (TeacherActorCriticNet, TeacherPolicyNet)
from impala_unroll import build_unrolls
from impala_learner import train_impala_batch, warmstart_actor_critic_from_bc, set_impala_train_mode
from constant import (
    NUM_ACTIONS,
    EXTRA_DIM,
    ACTION_SPACE_VERSION,
    LEARNER_CHECKPOINT_PATH, 
    ACTOR_CHECKPOINT_PATH, 
    ROLLOUT_DIR,
    REWARD_VERSION
)


BC_WEIGHTS_PATH = Path("data/meta/best_teacher_policy.pt")
UNROLL_LENGTH = 20
MIN_BATCH_UNROLLS = 2
MIN_BATCH_VALID_STEPS = 32

LEARNING_RATE = 1e-4
MAX_GRAD_NORM = 40.0

actor_critic = TeacherActorCriticNet(
    in_ch=3,
    extra_dim=EXTRA_DIM,
    num_actions=NUM_ACTIONS,
)

optimizer = torch.optim.Adam(actor_critic.parameters(), lr=LEARNING_RATE)

def atomic_torch_save(payload, path):
    temp_path = path.with_suffix(".tmp")
    torch.save(payload, temp_path)
    temp_path.replace(path)

def main() -> None:
    if LEARNER_CHECKPOINT_PATH.exists():
        checkpoint = torch.load(LEARNER_CHECKPOINT_PATH, map_location="cpu")

        if (checkpoint.get("action_space_version")!= ACTION_SPACE_VERSION):
            raise RuntimeError(
                "Incompatible learner checkpoint version"
            )

        actor_critic.load_state_dict(checkpoint["model_state_dict"])
        optimizer.load_state_dict(checkpoint["optimizer_state_dict"])
        global_step = checkpoint["training_step"]
        print(f"Loaded model from {LEARNER_CHECKPOINT_PATH}")
        print(f"Resuming training step: {global_step}")

    else:
        raise RuntimeError(
            "Explicit attack checkpoint not found. "
            "Run migrate_explicit_attack_checkpoint.py first."
        )
        
    pending_items = []
    queued_paths = set()
    while True:
        processed_any = False
        files = sorted(
                ROLLOUT_DIR.glob("*.npz"),
                key=lambda path: path.stat().st_mtime,
            )
        
        if not files:
            print(f"No rollout files found in {ROLLOUT_DIR}")
            time.sleep(5)
            continue
         
        for path in files:
            if path in queued_paths:
                continue

            print(f"loading: {path}")

            with np.load(path, allow_pickle=False) as data:
                if "rollout_profile" not in data.files:
                    continue

                if not data["rollout_profile"] == "train":
                    continue

                if "actor_id" not in data.files:
                    continue

                if "actor_policy_step" not in data.files:
                    continue

                if (
                    "action_space_version" not in data.files
                    or data["action_space_version"].item() != ACTION_SPACE_VERSION
                ):
                    raise RuntimeError(
                        f"Incompatible rollout version: {path}"
                    )

                if (
                    "reward_version" not in data.files
                    or data["reward_version"].item() != REWARD_VERSION
                ):
                    raise RuntimeError(
                        f"Incompatible reward version: {path}"
                    )

                if data["extra"].shape[-1] != EXTRA_DIM:
                    raise RuntimeError(
                        f"Invalid extra dimension: {path}"
                    )

                processed_any = True
                actor_id = data["actor_id"].item()
                policy_steps = data["actor_policy_step"]
                min_policy_step = policy_steps.min()
                max_policy_step = policy_steps.max()

                unrolls = build_unrolls(
                    data,
                    unroll_length=UNROLL_LENGTH,
                )

                queued_paths.add(path)
                for unroll in unrolls:
                    pending_items.append({
                        "unroll": unroll,
                        "path": path,
                        "actor_id": actor_id,
                        "min_policy_step": min_policy_step,
                        "max_policy_step": max_policy_step,
                    })

                for key in (
                    "probs",
                    "behavior_probs",
                    "action_mask",
                ):
                    if data[key].shape[-1] != NUM_ACTIONS:
                        raise RuntimeError(
                            f"Invalid {key} dimension: {path}"
                        )

            if not unrolls:
                print(f"No valid unrolls found in {path}")
                skipped_dir = ROLLOUT_DIR / "skipped"
                skipped_dir.mkdir(exist_ok=True)

                skipped_path = skipped_dir / path.name
                path.rename(skipped_path)
                queued_paths.discard(path)
                print(f"Moved {path} to {skipped_path}")
                continue

            while True:
                batch = build_ready_batch(pending_items)

                if batch is None:
                    break
                
                metrics = train_impala_batch(
                    model=actor_critic,
                    optimizer=optimizer,
                    batch_unrolls=[item["unroll"] for item in batch],
                    max_grad_norm=MAX_GRAD_NORM,
                )
                global_step += 1
                batch_size = len(batch)
                pending_items = pending_items[batch_size:]

                min_policy_step = min(item["min_policy_step"] for item in batch)
                max_policy_step = max(item["max_policy_step"] for item in batch)

                print(f"Actor: {sorted(set(item['actor_id'] for item in batch))}")
                print(f"Step: {global_step}")
                if max_policy_step == min_policy_step:
                    print(f"Policy steps: {min_policy_step}")
                else:
                    print(f"Policy steps: {min_policy_step} -> {max_policy_step}")
                print(f"Loss: {metrics['total_loss'].item()}")
                print(f"Policy: {metrics['policy_loss'].item()}")
                print(f"Action counts: {metrics['action_counts'].tolist()}")
                print(f"v(s): mean={metrics['v(s)_mean'].item()}, min={metrics['v(s)_min'].item()}, max={metrics['v(s)_max'].item()}")
                print(f"Value: {metrics['value_loss'].item()}")
                print(f"Entropy: {metrics['entropy'].item()}")
                print(f"mean_rho: {metrics['mean_rho'].item()}")
                print(f"min_rho: {metrics['min_rho'].item()}")
                print(f"max_rho: {metrics['max_rho'].item()}")
                print(f"rho_clip_fraction: {metrics['rho_clip_fraction'].item()}")
                print(f"grad_norm: {metrics['grad_norm'].item()}")
                print(f"Valid: {metrics['valid_steps'].item()}")
                print(f"Batch unrolls: {len(batch)}")
                print(f"Terminal transitions: {metrics['terminal_count'].item()}")
                print(
                    f"Terminal results: " 
                    f"wins={metrics['terminal_wins'].item()}, "
                    f"losses={metrics['terminal_losses'].item()}"
                )
                print(
                    "Reward priority counts: "
                    f"high={metrics['priority_high_count'].item()}, "
                    f"medium={metrics['priority_medium_count'].item()}, "
                    f"low={metrics['priority_low_count'].item()}, "
                    f"none={metrics['priority_none_count'].item()}"
                )
                print(f"Reward sum: {metrics['reward_sum'].item()}")
                print(f"Reward mean: {metrics['reward_mean'].item()}")
                print(f"Reward min: {metrics['reward_min'].item()}")
                print(f"Reward max: {metrics['reward_max'].item()}")
                print(f"Reward nonzero ratio: {metrics['reward_nonzero_ratio'].item()}")

                learner_payload = {
                    "model_state_dict": actor_critic.state_dict(),
                    "optimizer_state_dict": optimizer.state_dict(),
                    "training_step": global_step,
                    "action_space_version": ACTION_SPACE_VERSION,
                }

                atomic_torch_save(learner_payload, LEARNER_CHECKPOINT_PATH)

                actor_payload = {
                    "model_state_dict": actor_critic.state_dict(),
                    "training_step": global_step,
                    "action_space_version": ACTION_SPACE_VERSION,
                }

                atomic_torch_save(actor_payload, ACTOR_CHECKPOINT_PATH)

                print("Finished batch: "f"{[str(item['path']) for item in batch]}")

                #move the processed file to another location
                processed_paths = {item["path"]for item in batch}
                processed_dir = ROLLOUT_DIR / "processed"
                processed_dir.mkdir(exist_ok=True)

                for processed_path in processed_paths:
                    still_pending = any(item["path"] == processed_path for item in pending_items)

                    if still_pending:
                        continue

                    target = processed_dir / processed_path.name
                    processed_path.rename(target)
                    queued_paths.discard(processed_path)

        if not processed_any:
            if pending_items:
                pending_valid_steps = sum(
                    get_valid_steps(item) for item in pending_items
                )

                print(
                    f"Waiting for batch: "
                    f"{len(pending_items)} unrolls, "
                    f"{pending_valid_steps}/{MIN_BATCH_VALID_STEPS} valid steps "
                    f"(min unrolls={MIN_BATCH_UNROLLS})"
                )
            else:
                print("No valid rollout files found.")
            time.sleep(5)

def get_valid_steps(item):
    return int(item["unroll"]["valid_mask"].sum())

def build_ready_batch(pending_item):
    if len(pending_item) < MIN_BATCH_UNROLLS:
        return None

    batch = []
    valid_steps = 0

    for item in pending_item:
        batch.append(item)
        valid_steps += get_valid_steps(item)

        if (
            len(batch) >= MIN_BATCH_UNROLLS
            and valid_steps >= MIN_BATCH_VALID_STEPS
        ):
            return batch

    return None

if __name__ == "__main__":
    main()