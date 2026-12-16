import unittest
from types import SimpleNamespace
from strafe_action_buffer import StrafeActionBuffer, commit_policy_state


class StrafeActionBufferTests(unittest.TestCase):
    def setUp(self):
        self.buffer = StrafeActionBuffer()
        self.live = {
            "last_action_at_frame": 10, "hold_until_frame": 14,
            "cooldowns": {"EvadeBack": 20},
        }
        self.next_state = {
            "last_action_at_frame": 30, "hold_until_frame": 34,
            "cooldowns": {"EvadeBack": 42},
        }
        self.buffer.reserve(
            1, 2, "EvadeBack", {"frame_id_end": 30},
            self.next_state, self.live,
        )
        self.record = SimpleNamespace(
            completed=False, aborted_reason=None, failure_signals=set()
        )
        self.audit = SimpleNamespace(find_command_record=lambda cid: self.record)

    def test_reservation_does_not_change_live_policy(self):
        self.assertEqual(self.live["last_action_at_frame"], 10)
        with self.assertRaises(RuntimeError):
            self.buffer.take()

    def test_duplicate_reservation_rejected(self):
        with self.assertRaises(RuntimeError):
            self.buffer.reserve(1, 3, "Advance", {}, {}, self.live)

    def test_normal_end_waits_for_child(self):
        self.record.completed = True
        self.buffer.reconcile_parent(self.audit, now=10)
        self.assertIsNotNone(self.buffer.pending)
        self.assertEqual(self.buffer.pending.awaiting_since, 10)
        p = self.buffer.take()
        commit_policy_state(p, 35)
        self.assertEqual(self.live["last_action_at_frame"], 35)
        self.assertEqual(self.live["hold_until_frame"], 39)
        self.assertEqual(self.live["cooldowns"]["EvadeBack"], 47)
        self.assertIsNone(self.buffer.pending)

    def test_ue_timeout_cancels_even_before_end(self):
        self.record.failure_signals.add("ue_timeout")
        self.buffer.reconcile_parent(self.audit)
        self.assertIsNone(self.buffer.pending)
        self.assertIn(2, self.buffer.cancelled_ids)
        self.assertEqual(self.live["last_action_at_frame"], 10)

    def test_abort_cancels(self):
        self.record.aborted_reason = "interrupted"
        self.buffer.reconcile_parent(self.audit)
        self.assertIsNone(self.buffer.pending)
        self.assertIn(2, self.buffer.cancelled_ids)

    def test_missing_child_start_is_detected(self):
        self.record.completed = True
        self.buffer.reconcile_parent(self.audit, now=10)
        self.buffer.check_timeout(now=11.9)
        with self.assertRaises(RuntimeError):
            self.buffer.check_timeout(now=12.1)

    def test_reset(self):
        self.buffer.cancel()
        self.buffer.reset()
        self.assertIsNone(self.buffer.pending)
        self.assertFalse(self.buffer.cancelled_ids)


if __name__ == "__main__":
    unittest.main()
