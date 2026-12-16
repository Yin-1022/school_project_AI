"""Run from project root with Actor and Learner stopped. Never overwrite v2."""
import argparse
import math
from pathlib import Path

import torch

from constant import (
    ACTION_SPACE_VERSION, ACTOR_CHECKPOINT_PATH, LEARNER_CHECKPOINT_PATH,
    EXTRA_DIM, NUM_ACTIONS, extra_feature_order,
)
from models import TeacherActorCriticNet

OLD = "explicit_attack_v1"
INSERT = extra_feature_order.index("last_action_Attack3")


def expand(name, value, *, moment=False):
    if name == "extra_mlp.0.weight":
        # Insert the new one-hot column BEFORE time_since_last_action.
        zero = value.new_zeros((value.shape[0], 1))
        return torch.cat((value[:, :INSERT], zero, value[:, INSERT:]), dim=1)
    if name in {"policy_head.weight", "policy_head.bias"}:
        # Initially give Attack3 one quarter of Attack2's unnormalised mass.
        row = torch.zeros_like(value[-1:]) if moment else value[-1:].clone()
        if not moment and name.endswith(".bias"):
            row -= math.log(4)
        return torch.cat((value, row), dim=0)
    return value


def convert(actor, learner):
    if (ACTION_SPACE_VERSION, NUM_ACTIONS, EXTRA_DIM, INSERT) != (
            "explicit_attack_v2", 13, 27, 21):
        raise ValueError("Unexpected target layout")
    if any(c.get("action_space_version") != OLD for c in (actor, learner)):
        raise ValueError("Expected two explicit_attack_v1 checkpoints")
    if actor["training_step"] != learner["training_step"]:
        raise ValueError("Actor and Learner steps differ")
    old = TeacherActorCriticNet(extra_dim=26, num_actions=12)
    weights = learner["model_state_dict"]
    old.load_state_dict(weights, strict=True)
    other = actor["model_state_dict"]
    if weights.keys() != other.keys() or any(
            not torch.equal(w, other[k]) for k, w in weights.items()):
        raise ValueError("Actor and Learner weights differ")
    model = TeacherActorCriticNet(extra_dim=EXTRA_DIM, num_actions=NUM_ACTIONS)
    new = {k: expand(k, w) for k, w in weights.items()}
    model.load_state_dict(new, strict=True)

    # train_impala.py constructs Adam(model.parameters()) with one group.
    opt = learner["optimizer_state_dict"]
    groups = opt["param_groups"]
    names = list(old.named_parameters())
    if len(groups) != 1 or groups[0]["params"] != list(range(len(names))):
        raise ValueError("Unexpected Adam parameter order")
    state = {}
    for index, slots in opt["state"].items():
        name, param = names[index]
        state[index] = {}
        for slot, value in slots.items():
            if slot != "step":
                if value.shape != param.shape:
                    raise ValueError(f"Unexpected {name} {slot} shape")
                value = expand(name, value, moment=True)
            state[index][slot] = value
    new_opt = dict(opt, state=state)
    torch.optim.Adam(model.parameters()).load_state_dict(new_opt)

    # Verify original logits and V(s) with Attack3 absent from action history.
    old.eval()
    model.eval()
    with torch.no_grad():
        frames = torch.zeros(2, 3, 4, 16, 16)
        x = torch.arange(52).float().reshape(2, 26) / 52
        y = torch.cat((x[:, :INSERT], x.new_zeros(2, 1), x[:, INSERT:]), 1)
        logits, v = old(frames, x)
        updated, v2 = model(frames, y)
        torch.testing.assert_close(logits, updated[:, :12])
        torch.testing.assert_close(v, v2)
    common = dict(model_state_dict=new, action_space_version=ACTION_SPACE_VERSION)
    return dict(actor, **common), dict(learner, **common, optimizer_state_dict=new_opt)


def migrate(directory, check_only=False):
    paths = [directory / p.name for p in (ACTOR_CHECKPOINT_PATH, LEARNER_CHECKPOINT_PATH)]
    sources = [p.with_name(p.name.replace(ACTION_SPACE_VERSION, OLD)) for p in paths]
    pair = convert(*(torch.load(p, map_location="cpu", weights_only=True) for p in sources))
    print(f"Migration verified: step={pair[0]['training_step']}, actions=13, extra=27")
    if check_only:
        return
    if any(p.exists() for p in paths):
        raise FileExistsError("v2 checkpoint already exists. No files written.")
    created = []
    try:
        for dest, payload in zip(paths, pair):
            with dest.open("xb") as stream:
                created.append(dest)
                torch.save(payload, stream)
    except BaseException:
        for dest in created:
            dest.unlink(missing_ok=True)
        raise
    for dest in paths:
        print(f"Created {dest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true")
    parser.add_argument("--directory", type=Path, default=LEARNER_CHECKPOINT_PATH.parent)
    args = parser.parse_args()
    migrate(args.directory, args.check_only)
