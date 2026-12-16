from time import monotonic

class AttackGuard:
    def __init__(
            self,
            duration: dict[str, float] | None = None,
            margin: float = 0.15,
    ):
        if duration is None:
            duration = {
                "att1": 52/30.0,
                "att2": 69/30.0,
                "jumpatt": 0.85,
            }
        self.duration = duration
        self.margin = margin
        self.active_deadline: dict[str, float] = {}
        self.active_command_ids: dict[str, int | None] = {}

    def on_attack_start(self, attack_type: str, command_id: int | None = None,) -> bool:
        if attack_type not in self.duration:
            raise ValueError(f"Unknown attack type: {attack_type}")
        if attack_type in self.active_deadline:
            return False
        self.active_deadline[attack_type] = monotonic() + self.duration[attack_type] + self.margin
        self.active_command_ids[attack_type] = command_id
        return True

    def on_attack_end(self, attack_type: str, command_id: int | None = None,) -> bool:
        if attack_type not in self.active_deadline:
            return False

        if self.active_command_ids.get(attack_type) != command_id:
            return False

        del self.active_deadline[attack_type]
        self.active_command_ids.pop(attack_type, None)

        return True

    def is_attacking(self) -> bool:
        return bool(self.active_deadline)

    def check_timeouts(self, now=None) -> list[str]:
        if now is None:
            now = monotonic()

        expired_attacks = [attack for attack, deadline in self.active_deadline.items() 
                           if now >= deadline]

        for attack in expired_attacks:
            del self.active_deadline[attack]
            self.active_command_ids.pop(attack, None)

        return expired_attacks

    def reset(self) -> None:
        self.active_deadline.clear()
        self.active_command_ids.clear()