from dataclasses import dataclass, field
from collections import Counter
from time import monotonic

@dataclass
class PendingCombatEvents:
    boss_hit_count: int = 0
    player_hit_count: int = 0

    boss_damage: float = 0.0
    player_damage: float = 0.0

    def reset(self):
        self.boss_hit_count = 0
        self.player_hit_count = 0
        self.boss_damage = 0.0
        self.player_damage = 0.0

@dataclass
class EpisodeEventAudit:
    player_max_hp: float
    boss_max_hp: float

    player_hits_on_boss_raw: int = 0
    boss_hits_on_player_raw: int = 0
    unattributed_player_hits_on_boss: int = 0
    unattributed_boss_hits_on_player: int = 0

    final_player_health: float = 100.0
    final_boss_health: float = 500.0
    boss_damage_to_player_raw: float = 0.0
    player_damage_to_boss_raw: float = 0.0
    unattributed_player_damage_to_boss: float = 0.0
    unattributed_boss_damage_to_player: float = 0.0

    def record_player_health(self, current_health: float):
        current_health = float(current_health)
        current_health = max(0.0, min(current_health, self.player_max_hp))

        damage = max(0.0, self.final_player_health - current_health)

        self.boss_damage_to_player_raw += damage
        self.final_player_health = current_health

        return damage

    def record_boss_health(self, current_health: float):
        current_health = float(current_health)
        current_health = max(0.0, min(current_health, self.boss_max_hp))

        damage = max(0.0, self.final_boss_health - current_health)

        self.player_damage_to_boss_raw += damage
        self.final_boss_health = current_health

        return damage

    def reset(self):
        self.player_hits_on_boss_raw = 0
        self.boss_hits_on_player_raw = 0
        self.unattributed_player_hits_on_boss = 0
        self.unattributed_boss_hits_on_player = 0

        self.final_player_health = self.player_max_hp
        self.final_boss_health = self.boss_max_hp
        self.unattributed_player_damage_to_boss = 0.0
        self.unattributed_boss_damage_to_player = 0.0
        self.boss_damage_to_player_raw = 0.0
        self.player_damage_to_boss_raw = 0.0

    def __post_init__(self):
        self.final_player_health = self.player_max_hp
        self.final_boss_health = self.boss_max_hp

@dataclass
class EpisodeMetrics:
    actor_id: str
    map_id: str = "unknown"

    episode_steps: int = 0
    policy_step: int | None = None

    selected_return: float = 0.0

    high_reward_total: float = 0.0
    medium_reward_total: float = 0.0
    low_reward_total: float = 0.0

    boss_hits_on_player: int = 0
    player_hits_on_boss: int = 0
    raw_player_hits_on_boss: int = 0
    raw_boss_hits_on_player: int = 0
    unattributed_player_hits_on_boss: int = 0
    unattributed_boss_hits_on_player: int = 0
    unattributed_boss_damage_to_player: float = 0.0
    unattributed_player_damage_to_boss: float = 0.0
    attributed_boss_damage_to_player: float = 0.0
    attributed_player_damage_to_boss: float = 0.0

    boss_damage_to_player_raw: float = 0.0
    player_damage_to_boss_raw: float = 0.0

    normalized_damage_dealt: float = 0.0
    normalized_damage_taken: float = 0.0
    normalized_damage_net: float = 0.0
    normalized_attributed_damage_dealt: float = 0.0
    normalized_attributed_damage_taken: float = 0.0
    hypothetical_damage_net: float = 0.0

    final_player_health: float = 0.0
    final_boss_health: float = 0.0
    player_max_hp: float = 0.0
    boss_max_hp: float = 0.0

    action_counts: Counter = field(default_factory=Counter)

    combat_records: dict = field(default_factory=dict)

    policy_proposals: int = 0
    policy_overrides: int = 0
    policy_dispatches: int = 0
    dispatched_overrides: int = 0
    proposal_counts: Counter = field(default_factory=Counter)
    override_counts: Counter = field(default_factory=Counter)

    episode_result: int = 0
    start_time: float = field(default_factory=monotonic)
    duration: float = 0.0

    def record_step(
        self,
        *,
        final_action: str,
        rewards: dict,
        selected_reward: float,
        boss_hits_on_player: int,
        player_hits_on_boss: int,
        boss_damage_to_player: float,
        player_damage_to_boss: float,
    ):
        self.episode_steps += 1
        self.selected_return += selected_reward

        self.high_reward_total += rewards.get("high_reward", 0.0)
        self.medium_reward_total += rewards.get("medium_reward", 0.0)
        self.low_reward_total += rewards.get("low_reward", 0.0)

        self.boss_hits_on_player += boss_hits_on_player
        self.player_hits_on_boss += player_hits_on_boss
        self.attributed_boss_damage_to_player += boss_damage_to_player
        self.attributed_player_damage_to_boss += player_damage_to_boss

        self.action_counts[final_action] += 1

    def record_policy_decision(
        self,
        proposed_action: str,
        final_action: str,
        dispatched: bool,
    ):
        overridden = proposed_action != final_action

        self.policy_proposals += 1
        self.proposal_counts[proposed_action] += 1

        if overridden:
            self.policy_overrides += 1
            self.override_counts[
                f"{proposed_action} -> {final_action}"
            ] += 1

        if dispatched:
            self.policy_dispatches += 1
            self.dispatched_overrides += int(overridden)

    def record_transition(
        self,
        *,
        cache: dict,
        rewards: dict,
        selected_reward: float,
    ):
        self.record_step(
            final_action=cache["final_action"],
            rewards=rewards,
            selected_reward=selected_reward,
            boss_hits_on_player=cache["ue_player_hit_count"],
            player_hits_on_boss=cache["ue_boss_hit_count"],
            boss_damage_to_player=cache["ue_player_damage"],
            player_damage_to_boss=cache["ue_boss_damage"],
        )

        command_id = cache.get("command_id")

        if command_id is not None:
            self.combat_records[command_id] = {
                "action": cache["final_action"],
                "damage_dealt": float(cache["ue_player_damage"]),
                "damage_taken": float(cache["ue_boss_damage"]),
                "hit_events": int(cache["ue_player_hit_count"]),
                "received_hit_events": int(cache["ue_boss_hit_count"]),
                "rejected": bool(cache["action_rejected"]),
            }

    def finish_episode(self, episode_result: int, event_audit, policy_step: int | None = None) -> dict:
        self.episode_result = episode_result
        self.policy_step = policy_step
        self.duration = monotonic() - self.start_time

        self.raw_player_hits_on_boss = (event_audit["player_hits_on_boss_raw"])
        self.raw_boss_hits_on_player = (event_audit["boss_hits_on_player_raw"])
        self.unattributed_player_hits_on_boss = (event_audit["unattributed_player_hits_on_boss"])
        self.unattributed_boss_hits_on_player = (event_audit["unattributed_boss_hits_on_player"])

        self.unattributed_player_damage_to_boss = (event_audit["unattributed_player_damage_to_boss"])
        self.unattributed_boss_damage_to_player = (event_audit["unattributed_boss_damage_to_player"])
        self.player_damage_to_boss_raw = (event_audit["player_damage_to_boss_raw"])
        self.boss_damage_to_player_raw = (event_audit["boss_damage_to_player_raw"])
        self.final_player_health = (event_audit["final_player_health"])
        self.final_boss_health = (event_audit["final_boss_health"])
        self.player_max_hp = (event_audit["player_max_hp"])
        self.boss_max_hp = (event_audit["boss_max_hp"])

        #From boss perspective
        self.normalized_damage_dealt = self.boss_damage_to_player_raw / event_audit["player_max_hp"]
        self.normalized_damage_taken = self.player_damage_to_boss_raw / event_audit["boss_max_hp"]
        self.normalized_damage_net = self.normalized_damage_dealt - self.normalized_damage_taken
        self.normalized_attributed_damage_dealt = self.attributed_boss_damage_to_player / event_audit["player_max_hp"]
        self.normalized_attributed_damage_taken = self.attributed_player_damage_to_boss / event_audit["boss_max_hp"]
        self.hypothetical_damage_net = self.normalized_attributed_damage_dealt - self.normalized_attributed_damage_taken

        return self.build_summary()

    def build_summary(self):
        if self.episode_result == 1:
            result = "Boss Win"
        elif self.episode_result == -1:
            result = "Boss Loss"
        else:
            result = "Unknown"

        return {
            "actor_id": self.actor_id,
            "map_id": self.map_id,
            "policy_step": self.policy_step,

            "result": result,
            "steps": self.episode_steps,
            "duration_sec": self.duration,

            "selected_return": self.selected_return,

            "high_reward_total": self.high_reward_total,
            "medium_reward_total": self.medium_reward_total,
            "low_reward_total": self.low_reward_total,

            "boss_hits_on_player": self.boss_hits_on_player,
            "player_hits_on_boss": self.player_hits_on_boss,
            "raw_player_hits_on_boss": self.raw_player_hits_on_boss,
            "raw_boss_hits_on_player": self.raw_boss_hits_on_player,
            "unattributed_player_hits_on_boss": self.unattributed_player_hits_on_boss,
            "unattributed_boss_hits_on_player": self.unattributed_boss_hits_on_player,
            "attributed_boss_damage_to_player": self.attributed_boss_damage_to_player,
            "attributed_player_damage_to_boss": self.attributed_player_damage_to_boss,
            "unattributed_boss_damage_to_player": self.unattributed_boss_damage_to_player,
            "unattributed_player_damage_to_boss": self.unattributed_player_damage_to_boss,
            "boss_damage_to_player_raw": self.boss_damage_to_player_raw,
            "player_damage_to_boss_raw": self.player_damage_to_boss_raw,

            "normalized_damage_dealt":self.normalized_damage_dealt,
            "normalized_damage_taken":self.normalized_damage_taken,
            "normalized_damage_net":self.normalized_damage_net,
            "normalized_attributed_damage_dealt":self.normalized_attributed_damage_dealt,
            "normalized_attributed_damage_taken":self.normalized_attributed_damage_taken,
            "hypothetical_damage_net":self.hypothetical_damage_net,

            "final_player_health":self.final_player_health,
            "final_boss_health":self.final_boss_health,

            "player_max_hp":self.player_max_hp,
            "boss_max_hp":self.boss_max_hp,

            "action_counts": dict(self.action_counts),
            "policy_decisions": self.build_policy_summary(),
        }

    def build_policy_summary(self):
        return {
            "proposals": self.policy_proposals,
            "overrides": self.policy_overrides,
            "dispatches": self.policy_dispatches,
            "dispatched_overrides": self.dispatched_overrides,
            "override_rate": (
                self.policy_overrides / self.policy_proposals
                if self.policy_proposals else 0.0
            ),
            "dispatch_override_rate": (
                self.dispatched_overrides / self.policy_dispatches
                if self.policy_dispatches else 0.0
            ),
            "no_dispatch": (
                self.policy_proposals - self.policy_dispatches
            ),
            "proposal_counts": dict(self.proposal_counts),
            "override_counts": dict(self.override_counts),
        }

def attribute_combat_events(
    *,
    last_step_cache,
    event_audit,
    boss_hit_count,
    player_hit_count,
    boss_damage,
    player_damage,
):
    if last_step_cache is not None:
        last_step_cache["ue_boss_hit_count"] += boss_hit_count
        last_step_cache["ue_player_hit_count"] += player_hit_count
        last_step_cache["ue_boss_damage"] += boss_damage
        last_step_cache["ue_player_damage"] += player_damage
    else:
        event_audit.unattributed_player_hits_on_boss += boss_hit_count
        event_audit.unattributed_boss_hits_on_player += player_hit_count
        event_audit.unattributed_player_damage_to_boss += boss_damage
        event_audit.unattributed_boss_damage_to_player += player_damage

def format_summary(summary: dict) -> str:
    return (
        "========== Episode Summary ==========\n"
        f"Actor {summary['actor_id']} | "
        f"Policy Step: {summary['policy_step']} | "
        f" Map: {summary['map_id']} | \n"
        f"Result: {summary['result']} | "
        f"Steps: {summary['steps']} | "
        f"Duration: {summary['duration_sec']:.2f} sec | \n"
        f"Selected Return: {summary['selected_return']:+.2f} | \n"
        "\nReward Channels:\n"
        f"  High: {summary['high_reward_total']:+.2f} | "
        f"  Medium: {summary['medium_reward_total']:+.2f} | "
        f"  Low: {summary['low_reward_total']:+.2f} | \n"
        "\nActions:\n"
        f"  Advance: {summary['action_counts'].get('Advance', 0)}\n"
        f"  Hold: {summary['action_counts'].get('Hold', 0)}\n"
        f"  StrafeLeft: {summary['action_counts'].get('StrafeLeft', 0)}\n"
        f"  StrafeRight: {summary['action_counts'].get('StrafeRight', 0)}\n"
        f"  SearchTurnLeft: {summary['action_counts'].get('SearchTurnLeft', 0)}\n"
        f"  SearchTurnRight: {summary['action_counts'].get('SearchTurnRight', 0)}\n"
        f"  EvadeBack: {summary['action_counts'].get('EvadeBack', 0)}\n"
        f"  PatrolRight: {summary['action_counts'].get('PatrolStepRight', 0)}\n"
        f"  PatrolLeft: {summary['action_counts'].get('PatrolStepLeft', 0)}\n"
        f"  Attack1: {summary['action_counts'].get('Attack1', 0)}\n"
        f"  Attack2: {summary['action_counts'].get('Attack2', 0)}\n"
        "====================================="

        "\nAttributed Hits:\n"
        f"  Boss -> Player: {summary['boss_hits_on_player']} | "
        f"  Player -> Boss: {summary['player_hits_on_boss']} | \n"

        "\nUnattributed Hits:\n"
        f"  Boss -> Player: {summary['unattributed_boss_hits_on_player']} | "
        f"  Player -> Boss: {summary['unattributed_player_hits_on_boss']} | \n"

        "\nRaw UE Hit Events:\n"
        f"  Boss -> Player: {summary['raw_boss_hits_on_player']} | "
        f"  Player -> Boss: {summary['raw_player_hits_on_boss']} |\n"
        "====================================="
        "\nDamage Audit:\n"
        f"  Attributed Damage:\n"
        f"    Boss -> Player: {summary['attributed_boss_damage_to_player']:.2f} | \n"
        f"    Player -> Boss: {summary['attributed_player_damage_to_boss']:.2f} | \n"
        f"  Unattributed Damage:\n"
        f"    Boss -> Player: {summary['unattributed_boss_damage_to_player']:.2f} | \n"
        f"    Player -> Boss: {summary['unattributed_player_damage_to_boss']:.2f} | \n"
        f"  Raw Damage:\n"
        f"    Boss -> Player: {summary['boss_damage_to_player_raw']:.2f}/ {summary['player_max_hp']:.2f} | \n"
        f"    Player -> Boss: {summary['player_damage_to_boss_raw']:.2f}/ {summary['boss_max_hp']:.2f} | \n"
        f"  Normalized Damage:\n"
        f"    Damage Dealt (Boss -> Player): {summary['normalized_damage_dealt']:.4f} | \n"
        f"    Damage Taken (Player -> Boss): {summary['normalized_damage_taken']:.4f} | \n"
        f"    Net Damage (Dealt - Taken): {summary['normalized_damage_net']:.4f} | \n"
        # "====================================="
        # "\nReward Comparison:\n"
        # f"  Active Damage-based Medium: "
        # f"{summary['medium_reward_total']:+.2f}\n"
        # "\n"
        # f"  Legacy Hit-based Medium:\n"
        # f"    Dealt: "
        # f"{summary['normalized_attributed_damage_dealt']:+.4f}\n"
        # f"    Taken: "
        # f"{-summary['normalized_attributed_damage_taken']:+.4f}\n"
        # f"    Net:   "
        # f"{summary['hypothetical_damage_net']:+.4f}\n"
        # "====================================="
    )