from time import monotonic
from collections.abc import Mapping
from .execution import ExecutionController
from .attack import AttackGuard
from .stuck_recovery import RecoveryStage, StuckRecoveryController
from .hit_reaction import HitReactionController
from .action_fallback import ActionFallbackController
from .types import RuntimeAction, ExecutionResult, ExecutionEndReason, ActionSource
from .adapters.factory import create_adapter

EXPLICIT_ATTACK_EVENTS = {
    "Attack1": "att1",
    "Attack2": "att2",
    "Attack3": "jumpatt",
}

class RuntimeController:
    def __init__(
        self,
        model: str = "IMPALA",
        *,
        action_values: Mapping[str, float] | None = None,
        persistent_movement: bool = False,
    ) -> None:
        self.model = model
        self.adapter = create_adapter(model, action_values=action_values)
        self.execution = ExecutionController(persistent_movement=persistent_movement)
        self.attack = AttackGuard()
        self.jump_ready_at = 0.0
        self.recovery = StuckRecoveryController()
        self.hit_reaction = HitReactionController()
        self.fallback = ActionFallbackController()

    def policy_action(self, action_name: str) -> RuntimeAction:
        return self.adapter.to_runtime_action(action_name)

    def osc_payload(self, action: RuntimeAction):
        return self.adapter.to_osc_payload(action)

    def can_send(self) -> bool:
        return (
            self.execution.can_send()
            and not self.attack.is_attacking()
        )

    def next_action(
        self,
        policy_action: RuntimeAction | None = None,
    ) -> RuntimeAction | None:
        if (
            policy_action is not None
            and policy_action.source != ActionSource.POLICY
        ):
            raise ValueError("policy_action must have POLICY source")

        if not self.can_send():
            return None

        for controller in [
            self.recovery,
            self.fallback,
            self.hit_reaction,
        ]:
            action = controller.next_action()
            if action is not None:
                return action

        return policy_action

    def on_action_sent(self, action: RuntimeAction, command_id: int | None = None,) -> None:
        previous = self.execution.state.current_action
        replacing = (self.execution.state.busy and self.execution.is_persistent(previous))

        self.execution.on_action_sent(action, command_id=command_id)

        if replacing:
            self.recovery.on_action_finished(previous)

        self.recovery.on_action_sent(action)
        self.hit_reaction.on_action_sent(action)
        self.fallback.on_action_sent(action)

    def on_action_started(self) -> None:
        self.execution.on_action_started()

    def on_action_running(self,command_id: int,) -> bool:
        return self.execution.on_action_running(command_id)

    def on_action_superseded(self, command_id: int,) -> ExecutionResult | None:
        return self.execution.finish_retiring_command(command_id)

    def on_action_ended(self) -> ExecutionResult | None:
        result = self.execution.on_action_end()

        if result is None:
            return None

        if result.reason == ExecutionEndReason.COMPLETED:
            self.recovery.on_action_finished(result.action)

        elif result.reason == ExecutionEndReason.END_TIMEOUT:
            self.recovery.on_action_failed(result)

        return result

    def on_jump_cd(self, command_id, received_at):
        from constant import ATTACK3_RETRY_SEC

        state = self.execution.state
        if (not self.execution.matches_command(command_id)
                or state.current_action is None or state.current_action.name != "Attack3"
                or state.jump_started or state.jump_cd_rejected):
            return False
        state.jump_cd_rejected = True
        self.jump_ready_at = max(self.jump_ready_at, received_at + ATTACK3_RETRY_SEC)
        return True

    def on_attack_start(self, attack_type: str, command_id: int | None = None, *, received_at=None) -> bool:
        if command_id is not None and not self.execution.matches_command(command_id):
            return False

        action = self.execution.state.current_action

        expected_attack = EXPLICIT_ATTACK_EVENTS.get(action.name) if action is not None else None

        if expected_attack is not None and expected_attack != attack_type:
            return False

        if attack_type == "jumpatt":
            state = self.execution.state
            if (expected_attack != "jumpatt" or command_id is None
                    or state.jump_started or state.jump_cd_rejected):
                return False

        accepted = self.attack.on_attack_start(
            attack_type,
            command_id=command_id,
        )

        if accepted and attack_type == "jumpatt":
            from constant import ATTACK3_CD_SEC

            state.jump_started = True
            start = monotonic() if received_at is None else received_at
            self.jump_ready_at = start + ATTACK3_CD_SEC

        if accepted and expected_attack is not None:
            self.execution.on_action_started()

        return accepted

    def on_attack_end(self, attack_type: str, command_id: int | None = None,) -> bool:
        return self.attack.on_attack_end(attack_type, command_id=command_id)

    def is_explicit_attack(self,command_id: int | None,) -> bool:
        if not self.execution.matches_command(command_id):
            return False

        action = self.execution.state.current_action

        return (
            action is not None
            and action.name in EXPLICIT_ATTACK_EVENTS
        )

    def on_action_aborted(self, command_id: int,) -> ExecutionResult | None:
        if not self.execution.matches_command(command_id):
            return None

        result = self.execution.abort(
            ExecutionEndReason.INTERRUPTED,
        )

        if result is not None:
            self.recovery.on_action_failed(result)

        return result

    def on_visibility_updated(self, visible: bool) -> None:
        self.hit_reaction.on_visible_update(visible)

    def on_boss_hit(self, visible: bool) -> None:
        self.hit_reaction.on_boss_hit(
            visible=visible,
            recovery_active=(
                self.recovery.stage != RecoveryStage.IDLE
            ),
            verify_pending=self.recovery.verify_pending,
        )

    def on_cantmove(self) -> None:
        current_stage = self.recovery.stage
        self.recovery.on_cantmove(action=self.execution.state.current_action)

        if current_stage == RecoveryStage.IDLE and self.recovery.stage != RecoveryStage.IDLE:
            self.hit_reaction.cancel_pending()
            self.fallback.cancel_pending()
           
    def on_notseeplayer(self) -> ExecutionResult | None:
        current_action = self.execution.state.current_action

        rejected = self.fallback.on_notseeplayer(current_action=current_action)

        if not rejected:
            return None

        result = self.execution.abort(ExecutionEndReason.REJECTED)
        self.recovery.on_action_failed(result)

        return result

    def tick(self, now: float | None = None) -> ExecutionResult | None:
        if now is None:
            now = monotonic()

        self.attack.check_timeouts(now=now)

        result = self.execution.check_timeout(now=now)

        if result is not None:
            if result.reason in {
                ExecutionEndReason.START_TIMEOUT,
                ExecutionEndReason.END_TIMEOUT,
            }:
                self.recovery.on_action_failed(result)

        return result

    def reset(self) -> None:
        self.execution.reset()
        self.recovery.reset()
        self.hit_reaction.reset()
        self.fallback.reset()
        self.attack.reset()
        self.jump_ready_at = 0.0