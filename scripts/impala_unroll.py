import numpy as np
from pathlib import Path
from reward_priority import (
    resolve_priority_reward,
    resolve_additive_reward,
)
from constant import ROLLOUT_DIR, ADDITIVE_REWARD_VERSIONS

def pad_first_dim(array, target_length):
    current_length = len(array)

    if current_length >= target_length:
        return array[:target_length]

    padding_shape = target_length - current_length, *array.shape[1:]
    padding = np.zeros(padding_shape, dtype=array.dtype)
    return np.concatenate([array, padding], axis=0)

def pad_action_mask(array, target_length):
    current_length = len(array)

    if current_length >= target_length:
        return array[:target_length]

    padding_shape = (
        target_length - current_length,
        *array.shape[1:],
    )

    padding = np.ones(
        padding_shape,
        dtype=np.bool_,
    )

    return np.concatenate(
        [array, padding],
        axis=0,
    )

def compute_behavior_log_prob(probs, proposed_action_id):
    rows = np.arange(len(proposed_action_id))
    action_probs = probs[rows, proposed_action_id]
    action_probs = np.clip(action_probs, 1e-8, 1.0)

    return np.log(action_probs).astype(np.float32)

def compute_selected_reward(data, start, valid_length):
    reward_version = (
        data["reward_version"].item()
        if "reward_version" in data.files
        else "reward_v1"
    )

    resolver = (
        resolve_additive_reward
        if reward_version in ADDITIVE_REWARD_VERSIONS
        else resolve_priority_reward
    )

    selected_reward = np.zeros(valid_length, dtype=np.float32)
    reward_priority = np.zeros(valid_length, dtype=np.int64)

    for i in range(valid_length):
        data_index = start + i
        resolved = resolver(
            reward_high=float(data["reward_high"][data_index]),
            reward_medium=float(data["reward_medium"][data_index]),
            reward_low=float(data["reward_low"][data_index]),
            ue_player_damage=float(data["ue_player_damage"][data_index]),
            ue_boss_damage=float(data["ue_boss_damage"][data_index]),
            ue_episode_result=int(data["ue_episode_result"][data_index])
            )
        selected_reward[i] = resolved["reward"]
        reward_priority[i] = resolved["priority"]

    return selected_reward, reward_priority

def build_unrolls(data, unroll_length=20, has_behavior_probs=None):
    if has_behavior_probs is None:
        has_behavior_probs = "behavior_probs" in data.files

    required_fields = [
        "frames",
        "extra",
        "proposed_action_id",
        "final_action_id",
        "reward_high",
        "reward_medium",
        "reward_low",
        "ue_player_hit_count",
        "ue_boss_hit_count",
        "ue_player_damage",
        "ue_boss_damage",
        "done",
        "probs",
        "ue_episode_result",
    ]

    missing = [
        field
        for field in required_fields
        if field not in data.files
    ]

    if missing:
        raise ValueError(
            f"Rollout missing required IMPALA fields: {missing}"
        )

    unrolls = []
    total_steps = len(data["proposed_action_id"])
    start = 0

    if "action_mask" in data.files:
        source_action_mask = data["action_mask"]
    else:
        source_action_mask = np.ones(
            (
                total_steps,
                data["probs"].shape[-1],
            ),
            dtype=np.bool_,
        )

    while start < total_steps:
        remaining_steps = total_steps - start

        chunk_done = data["done"][start:start + unroll_length]
        if np.any(chunk_done):
            first_done_index = np.argmax(chunk_done)
            valid_length = first_done_index + 1
            valid_mask = np.zeros(unroll_length,dtype=np.float32)
            valid_mask[:valid_length] = 1.0
            bootstrap_valid = 0

            selected_reward, reward_priority = compute_selected_reward(data, start, valid_length)
            behavior_log_prob = compute_behavior_log_prob(
                    data["probs"][start:start + valid_length], 
                    data["proposed_action_id"][start:start + valid_length]
                )

            unroll_dict = {
                "frames": pad_first_dim(data["frames"][start:start + valid_length], unroll_length),
                "extra": pad_first_dim(data["extra"][start:start + valid_length], unroll_length),
                "proposed_action_id": pad_first_dim(data["proposed_action_id"][start:start + valid_length], unroll_length),
                "final_action_id": pad_first_dim(data["final_action_id"][start:start + valid_length], unroll_length),
                "selected_reward": pad_first_dim(selected_reward, unroll_length),
                "reward_priority": pad_first_dim(reward_priority, unroll_length),
                "reward_high": pad_first_dim(data["reward_high"][start:start + valid_length], unroll_length),
                "reward_medium": pad_first_dim(data["reward_medium"][start:start + valid_length], unroll_length),
                "reward_low": pad_first_dim(data["reward_low"][start:start + valid_length], unroll_length),
                "ue_episode_result": pad_first_dim(data["ue_episode_result"][start:start + valid_length], unroll_length),
                "done": pad_first_dim(data["done"][start:start + valid_length], unroll_length),
                "probs": pad_first_dim(data["probs"][start:start + valid_length], unroll_length),
                "behavior_log_prob": pad_first_dim(behavior_log_prob, unroll_length),
                "bootstrap_frames": np.zeros_like(data["frames"][0]),
                "bootstrap_extra": np.zeros_like(data["extra"][0]),
                "valid_mask": valid_mask,
                "action_mask": pad_action_mask(source_action_mask[start:start + valid_length], unroll_length),
                "bootstrap_valid": np.int64(bootstrap_valid),
            }

            if has_behavior_probs:
                unroll_dict["behavior_probs"] = pad_first_dim(
                    data["behavior_probs"][
                        start:start + valid_length
                    ],
                    unroll_length,
                )
            start = start + valid_length
        elif remaining_steps > unroll_length:
            valid_mask = np.ones(unroll_length,dtype=np.float32)
            bootstrap_valid = 1
            selected_reward, reward_priority = compute_selected_reward(data, start, unroll_length)
            behavior_log_prob = compute_behavior_log_prob(
                    data["probs"][start:start + unroll_length],
                    data["proposed_action_id"][start:start + unroll_length]
                )

            unroll_dict = {
                "frames": data["frames"][start:start + unroll_length],
                "extra": data["extra"][start:start + unroll_length],
                "proposed_action_id": data["proposed_action_id"][start:start + unroll_length],
                "final_action_id": data["final_action_id"][start:start + unroll_length],
                "selected_reward": selected_reward,
                "reward_priority": reward_priority,
                "reward_high": data["reward_high"][start:start + unroll_length],
                "reward_medium": data["reward_medium"][start:start + unroll_length],
                "reward_low": data["reward_low"][start:start + unroll_length],
                "ue_episode_result": data["ue_episode_result"][start:start + unroll_length],
                "done": data["done"][start:start + unroll_length],
                "probs": data["probs"][start:start + unroll_length],
                "behavior_log_prob": behavior_log_prob,
                "bootstrap_frames": data["frames"][start + unroll_length],
                "bootstrap_extra": data["extra"][start + unroll_length],
                "valid_mask": valid_mask,
                "action_mask": source_action_mask[start:start + unroll_length],
                "bootstrap_valid": np.int64(bootstrap_valid),
            }
            if has_behavior_probs:
                unroll_dict["behavior_probs"] = data["behavior_probs"][start:start + unroll_length]

            start = start + unroll_length
        elif remaining_steps == unroll_length:
            valid_mask = np.ones(unroll_length,dtype=np.float32)
            bootstrap_valid = 1
            selected_reward, reward_priority = compute_selected_reward(data, start, unroll_length)
            behavior_log_prob = compute_behavior_log_prob(
                    data["probs"][start:start + unroll_length],
                    data["proposed_action_id"][start:start + unroll_length]
                )
        
            unroll_dict = {
                "frames": data["frames"][start:start + unroll_length],
                "extra": data["extra"][start:start + unroll_length],
                "proposed_action_id": data["proposed_action_id"][start:start + unroll_length],
                "final_action_id": data["final_action_id"][start:start + unroll_length],
                "selected_reward": selected_reward,
                "reward_priority": reward_priority,
                "reward_high": data["reward_high"][start:start + unroll_length],
                "reward_medium": data["reward_medium"][start:start + unroll_length],
                "reward_low": data["reward_low"][start:start + unroll_length],
                "ue_episode_result": data["ue_episode_result"][start:start + unroll_length],
                "done": data["done"][start:start + unroll_length],
                "probs": data["probs"][start:start + unroll_length],
                "behavior_log_prob": behavior_log_prob,
                "bootstrap_frames": data["bootstrap_frames"],
                "bootstrap_extra": data["bootstrap_extra"],
                "valid_mask": valid_mask,
                "action_mask": source_action_mask[start:start + unroll_length],
                "bootstrap_valid": 1
            }
            if has_behavior_probs:
                unroll_dict["behavior_probs"] = data["behavior_probs"][start:start + unroll_length]
            start = start + unroll_length
        else:
            break

        unrolls.append(unroll_dict)

    return unrolls

def main() -> None:
    files = sorted(
        ROLLOUT_DIR.glob("*.npz"),
        key=lambda path: path.stat().st_mtime,
    )

    if not files:
        raise FileNotFoundError(
            f"No rollout files found in {ROLLOUT_DIR}"
        )

    path = files[-1]

    print(f"loading: {path}")

    data = np.load(
        path,
        allow_pickle=False,
    )
    has_behavior_probs = "behavior_probs" in data.files
    unrolls = build_unrolls(data, unroll_length=20, has_behavior_probs=has_behavior_probs)
    print(len(unrolls))

    for i, unroll in enumerate(unrolls):
        terminal = np.any(unroll["done"][unroll["valid_mask"] == 1])
        print(f"===== Unroll {i} =====")
        print(
            "frames:", unroll["frames"].shape,
            "\nproposed_action_id:", unroll["proposed_action_id"].shape,
            "\nbootstrap_frames:", unroll["bootstrap_frames"].shape,
            "\nbootstrap_valid:", unroll["bootstrap_valid"],
            "\nvalid_steps:", unroll["valid_mask"].sum(),
            "\nterminal:", terminal,
        )

    print(
        "\nselected_reward:",
        unroll["selected_reward"][:5],
    )

    print(
        "reward_priority:",
        unroll["reward_priority"][:5],
    )

    print(
        "behavior_log_prob:",
        unroll["behavior_log_prob"][:5],
    )

if __name__ == "__main__":
    main()