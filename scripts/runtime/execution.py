from time import monotonic

from .types import ActionSource, ExecutionState, RuntimeAction, ExecutionResult, ExecutionEndReason


class ExecutionController:
    def __init__(
        self,
        start_timeout: float = 1.0,
        end_timeout: float = 5.0,
        *,
        persistent_movement: bool = False,
        heartbeat_timeout: float = 2.0,
    ):
        self.state = ExecutionState()
        self.start_timeout = start_timeout
        self.end_timeout = end_timeout

        self.persistent_movement = persistent_movement
        self.heartbeat_timeout = heartbeat_timeout

        self.retiring_state: ExecutionState | None = None
        self.retiring_since: float | None = None

    def can_send(self) -> bool:
        if self.retiring_state is not None:
            return False

        if not self.state.busy:
            return True

        return (
            self.is_persistent(
                self.state.current_action
            )
            and not self.state.waiting_start
            and self.state.decision_ready
        )

    def on_action_sent(
        self,
        action: RuntimeAction,
        command_id: int | None = None,
    ) -> None:
        if not self.can_send():
            raise RuntimeError(
                "Cannot send action while busy"
            )

        now = monotonic()

        if self.state.busy:
            self.retiring_state = self.state
            self.retiring_since = now

        self.state = ExecutionState(
            busy=True,
            waiting_start=True,
            current_action=action,
            sent_at=now,
            started_at=None,
            command_id=command_id,
        )

    def on_action_started(self) -> None:
        if not self.state.busy or not self.state.waiting_start:
            return

        self.state.waiting_start = False
        self.state.started_at = monotonic()

    def on_action_running(
        self,
        command_id: int,
    ) -> bool:
        if not self.matches_command(command_id):
            return False

        if not self.is_persistent(
            self.state.current_action
        ):
            return False

        self.on_action_started()

        self.state.last_running_at = monotonic()
        self.state.decision_ready = True

        return True

    def on_action_ready(
        self,
        command_id: int,
    ) -> bool:
        if not self.matches_command(command_id):
            return False

        action = self.state.current_action

        if action is None or action.name not in {
            "StrafeLeft",
            "StrafeRight",
        }:
            return False

        if self.state.waiting_start:
            return False

        if self.state.ue_timeout_received:
            return False

        if self.state.buffer_ready:
            return False

        self.state.buffer_ready = True

        return True

    def can_prepare_buffer(self) -> bool:
        action = self.state.current_action

        return (
            self.retiring_state is None
            and self.state.busy
            and not self.state.waiting_start
            and not self.state.ue_timeout_received
            and self.state.buffer_ready
            and action is not None
            and action.name in {
                "StrafeLeft",
                "StrafeRight",
            }
        )

    def on_action_end(self) -> ExecutionResult | None:
        if not self.state.busy:
            return None

        action = self.state.current_action

        if action is None:
            return None

        reason = (
            ExecutionEndReason.END_TIMEOUT
            if self.state.ue_timeout_received
            else ExecutionEndReason.COMPLETED
        )

        result = ExecutionResult(
            action=action,
            reason=reason,
            command_id=self.state.command_id,
        )

        self._clear_current()

        return result

    def check_timeout(self, now: float | None = None) -> ExecutionResult |None:
        if now is None:
            now = monotonic()

        if (
            self.retiring_state is not None
            and self.retiring_since is not None
            and now - self.retiring_since
                >= self.heartbeat_timeout
        ):
            raise RuntimeError(
                "Persistent switch not confirmed: "
                f"old=#{self.retiring_state.command_id}, "
                f"new=#{self.state.command_id}"
            )

        if not self.state.busy:
            return None

        action = self.state.current_action
        if action is None:
            return None

        if self.state.waiting_start:
            if now - self.state.sent_at >= self.start_timeout:
                result = ExecutionResult(
                    action=action,
                    reason=ExecutionEndReason.START_TIMEOUT,
                    command_id=self.state.command_id,
                )
                self._clear_current()
                return result

        else:
            if self.is_persistent(
                self.state.current_action
            ):
                reference_time = (
                    self.state.last_running_at
                    if self.state.last_running_at is not None
                    else self.state.started_at
                )

                expired = (
                    now - reference_time
                    >= self.heartbeat_timeout
                )
            else:
                expired = (
                    now - self.state.started_at
                    >= self.end_timeout
                )

            if expired:
                result = ExecutionResult(
                    action=action,
                    reason=ExecutionEndReason.END_TIMEOUT,
                    command_id=self.state.command_id,
                )

                self._clear_current()
                return result

        return None

    def matches_command(self, command_id: int | None) -> bool:
        return (
            self.state.busy
            and command_id is not None
            and self.state.command_id == command_id
        )

    def on_strafe_timeout(
        self,
        command_id: int,
    ) -> bool:
        if not self.matches_command(command_id):
            return False

        action = self.state.current_action

        if action is None or action.name not in {
            "StrafeLeft",
            "StrafeRight",
        }:
            return False

        self.state.ue_timeout_received = True

        return True

    def abort(
        self,
        reason: ExecutionEndReason,
    ) -> ExecutionResult | None:
        if reason not in {
            ExecutionEndReason.REJECTED,
            ExecutionEndReason.INTERRUPTED,
        }:
            raise ValueError(f"Invalid abort reason: {reason}")

        if not self.state.busy:
            return None

        action = self.state.current_action
        if action is None:
            return None

        if (
            reason == ExecutionEndReason.INTERRUPTED
            and self.state.ue_timeout_received
        ):
            reason = ExecutionEndReason.END_TIMEOUT

        result = ExecutionResult(
            action=action,
            reason=reason,
            command_id=self.state.command_id,
        )

        self._clear_current()
        return result

    def is_persistent(
        self,
        action: RuntimeAction | None,
    ) -> bool:
        if not self.persistent_movement or action is None:
            return False

        if action.source == ActionSource.POLICY:
            return action.name in {"Advance","PatrolStep",}

        if action.source == ActionSource.RUNTIME_FALLBACK:
            return action.name == "Advance"

        return False

    def matches_retiring_command(
        self,
        command_id: int | None,
    ) -> bool:
        return (
            self.retiring_state is not None
            and command_id is not None
            and self.retiring_state.command_id
            == command_id
        )


    def finish_retiring_command(
        self,
        command_id: int,
    ) -> ExecutionResult | None:
        if not self.matches_retiring_command(
            command_id
        ):
            return None

        old = self.retiring_state

        result = ExecutionResult(
            action=old.current_action,
            reason=ExecutionEndReason.SUPERSEDED,
            command_id=old.command_id,
        )

        self.retiring_state = None
        self.retiring_since = None

        return result

    def _clear_current(self) -> None:
        self.state = ExecutionState()
                
    def reset(self) -> None:
        self._clear_current()
        self.retiring_state = None
        self.retiring_since = None