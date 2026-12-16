
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1]),
)

from episode_metrics import EpisodeMetrics


class RewardDamageAuditTests(unittest.TestCase):

    def setUp(self):
        self.metrics = EpisodeMetrics(actor_id="actor_0")
        self.metrics.player_max_hp = 100.0
        self.metrics.boss_max_hp = 500.0

    def test_fully_attributed_damage(self):
        m = self.metrics
        m.boss_damage_to_player_raw = 20.0
        m.player_damage_to_boss_raw = 500.0

        m.attributed_boss_damage_to_player = 20.0
        m.attributed_player_damage_to_boss = 500.0

        m.medium_reward_total = -0.8

        audit = m.build_reward_damage_audit()

        self.assertAlmostEqual(audit["coverage_dealt"], 1.0)
        self.assertAlmostEqual(audit["coverage_taken"], 1.0)
        self.assertTrue(audit["medium_reward_consistent"])

    def test_runtime_damage_included(self):
        m = self.metrics
        m.boss_damage_to_player_raw = 20.0
        m.player_damage_to_boss_raw = 500.0

        m.attributed_boss_damage_to_player = 20.0
        m.attributed_player_damage_to_boss = 300.0
        m.runtime_reward_damage_taken = 200.0

        m.medium_reward_total = -0.8

        audit = m.build_reward_damage_audit()

        self.assertAlmostEqual(audit["excluded_damage_taken"], 0.0)
        self.assertAlmostEqual(audit["coverage_taken"], 1.0)
        self.assertTrue(audit["medium_reward_consistent"])

    def test_excluded_damage(self):
        m = self.metrics
        m.boss_damage_to_player_raw = 40.0
        m.player_damage_to_boss_raw = 500.0

        m.attributed_boss_damage_to_player = 40.0
        m.attributed_player_damage_to_boss = 200.0
        m.runtime_reward_damage_taken = 100.0

        m.medium_reward_total = -0.2

        audit = m.build_reward_damage_audit()

        self.assertAlmostEqual(audit["excluded_damage_taken"], 200.0)
        self.assertAlmostEqual(audit["coverage_taken"], 0.6)
        self.assertTrue(audit["medium_reward_consistent"])

    def test_duplicate_damage(self):
        m = self.metrics
        m.player_damage_to_boss_raw = 500.0
        m.attributed_player_damage_to_boss = 500.0
        m.runtime_reward_damage_taken = 100.0

        m.medium_reward_total = -1.2

        audit = m.build_reward_damage_audit()

        self.assertAlmostEqual(audit["excluded_damage_taken"], -100.0)
        self.assertAlmostEqual(audit["coverage_taken"], 1.2)

    def test_zero_damage(self):
        audit = self.metrics.build_reward_damage_audit()

        self.assertIsNone(audit["coverage_dealt"])
        self.assertIsNone(audit["coverage_taken"])
        self.assertTrue(audit["medium_reward_consistent"])

    def test_inconsistent_medium_reward(self):
        m = self.metrics
        m.player_damage_to_boss_raw = 500.0
        m.attributed_player_damage_to_boss = 500.0

        m.medium_reward_total = -0.5

        audit = m.build_reward_damage_audit()

        self.assertFalse(audit["medium_reward_consistent"])
        self.assertAlmostEqual(audit["medium_reward_difference"], 0.5)

    def test_record_transition_accumulates_runtime_damage(self):
        cache = {
            "final_action": "Advance",
            "ue_player_hit_count": 0,
            "ue_boss_hit_count": 1,
            "ue_player_damage": 0.0,
            "ue_boss_damage": 20.0,
            "runtime_damage_dealt": 10.0,
            "runtime_damage_taken": 40.0,
        }

        self.metrics.record_transition(
            cache=cache,
            rewards={"medium_reward": -0.02},
            selected_reward=-0.02,
        )

        audit = self.metrics.build_reward_damage_audit()

        self.assertAlmostEqual(audit["reward_damage_dealt"], 10.0)
        self.assertAlmostEqual(audit["reward_damage_taken"], 60.0)
        self.assertTrue(audit["medium_reward_consistent"])


if __name__ == "__main__":
    unittest.main()
