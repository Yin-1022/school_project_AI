from copy import deepcopy
from dataclasses import dataclass, field
from time import monotonic


@dataclass
class PendingAction:
    parent_id: int
    command_id: int
    action: object
    cache: dict
    next_policy_state: dict
    live_policy_state: dict
    awaiting_since: float | None = None
    deferred_events: list = field(default_factory=list)


class StrafeActionBuffer:
    """One reservation; the active policy/cache is untouched until handoff."""

    def __init__(self):
        self.pending = None
        self.cancelled_ids = set()

    def reset(self):
        self.pending = None
        self.cancelled_ids.clear()

    def reserve(self, parent_id, command_id, action, cache,
                next_policy_state, live_policy_state):
        if self.pending is not None:
            raise RuntimeError("Action buffer already occupied")
        self.pending = PendingAction(
            parent_id, command_id, action, cache,
            deepcopy(next_policy_state), live_policy_state,
        )

    def cancel(self):
        if self.pending is not None:
            self.cancelled_ids.add(self.pending.command_id)
            print(f"[buffer] #{self.pending.command_id} cancelled")
            self.pending = None

    def reconcile_parent(self, audit, now=None):
        p = self.pending
        if p is None:
            return
        record = audit.find_command_record(p.parent_id)
        if record is None:
            raise RuntimeError("Buffered Strafe record missing")
        if (
            record.aborted_reason is not None
            or "ue_timeout" in record.failure_signals
            or "cantmove" in record.failure_signals
        ):
            self.cancel()
        elif record.completed and p.awaiting_since is None:
            p.awaiting_since = monotonic() if now is None else now

    def check_timeout(self, now=None):
        p = self.pending
        now = monotonic() if now is None else now
        if (p is not None and p.awaiting_since is not None
                and now - p.awaiting_since >= 2.0):
            raise RuntimeError(
                f"Buffered action #{p.command_id} start not confirmed; "
                "restart round to resynchronise"
            )

    def take(self):
        p = self.pending
        if p is None or p.awaiting_since is None:
            raise RuntimeError("Buffered action cannot be activated yet")
        self.pending = None
        return p


def commit_policy_state(pending, frame_id):
    """Keep original observation; shift only newly armed action deadlines."""
    state = deepcopy(pending.next_policy_state)
    delta = max(0, frame_id - pending.cache["frame_id_end"])
    for key in ("last_action_at_frame", "hold_until_frame"):
        state[key] += delta
    old_cooldowns = pending.live_policy_state["cooldowns"]
    for key, value in state["cooldowns"].items():
        if value != old_cooldowns.get(key):
            state["cooldowns"][key] = value + delta
    pending.live_policy_state.clear()
    pending.live_policy_state.update(state)
