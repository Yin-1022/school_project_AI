import collections
import threading
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from impala_event_coordinator import consume_action_events
from strafe_action_buffer import StrafeActionBuffer


class StrafeBufferHandoffTests(unittest.TestCase):
    def setUp(self):
        self.buffer = StrafeActionBuffer()
        self.live = {"last_action_at_frame": 1, "hold_until_frame": 2, "cooldowns": {}}
        self.cache = {
            "frame_id_end": 10, "final_action": "Attack1",
            "proposed_action": "Attack1", "info": {"visible": 1},
            "buffer_presence_prob": .9, "actor_policy_step": 10,
        }
        state = {"last_action_at_frame": 10, "hold_until_frame": 14, "cooldowns": {}}
        self.buffer.reserve(1, 2, "Attack1", self.cache, state, self.live)
        self.record = SimpleNamespace(completed=False, aborted_reason=None, failure_signals=set())
        self.runtime = Mock()
        self.runtime.execution.state.busy = True
        self.tracker = Mock()
        self.audit = Mock()
        self.audit.find_command_record.return_value = self.record
        self.state = {"action_events": collections.deque()}
        self.lock = threading.Lock()
        self.batches = []

    def batch(self, events, runtime, tracker, audit, lock):
        self.batches.append([e.command_id for e in events])
        for event in events:
            if event.command_id == 1 and event.event_type == "actend":
                self.record.completed = True
                runtime.execution.state.busy = False
            if event.command_id == 1 and event.event_type == "timeout":
                self.record.failure_signals.add("ue_timeout")
        return bool(events)

    def consume(self, *events):
        for cid, kind in events:
            self.state["action_events"].append(SimpleNamespace(
                command_id=cid, event_type=kind
            ))
        with patch("impala_event_coordinator._consume_batch", side_effect=self.batch):
            return consume_action_events(
                runtime=self.runtime, tracker=self.tracker,
                ground_truth_audit=self.audit, event_lock=self.lock,
                event_state=self.state, action_buffer=self.buffer,
                frame_id=16,
            )

    def test_same_batch_parent_end_child_start(self):
        self.consume((2, "actstart"), (1, "actend"))
        self.assertEqual(self.batches, [[1], [2]])
        self.tracker.rotate_at_decision_boundary.assert_called_once()
        self.tracker.record_policy_sent.assert_called_once_with(self.cache)
        self.runtime.on_action_sent.assert_called_once_with("Attack1", command_id=2)
        self.assertIsNone(self.buffer.pending)

    def test_end_without_start_waits(self):
        self.consume((1, "actend"))
        self.tracker.rotate_at_decision_boundary.assert_not_called()
        self.assertIsNotNone(self.buffer.pending)
        self.consume((2, "actstart"))
        self.tracker.rotate_at_decision_boundary.assert_called_once()

    def test_child_arrives_before_parent_end(self):
        self.consume((2, "actstart"))
        self.tracker.rotate_at_decision_boundary.assert_not_called()
        self.consume((1, "actend"))
        self.tracker.rotate_at_decision_boundary.assert_called_once()

    def test_timeout_cancels_without_rollout(self):
        self.consume((1, "timeout"))
        self.assertIsNone(self.buffer.pending)
        self.tracker.record_policy_sent.assert_not_called()
        with self.assertRaises(RuntimeError):
            self.consume((2, "actstart"))

    def test_timeout_and_child_start_same_batch_detected(self):
        with self.assertRaises(RuntimeError):
            self.consume((1, "timeout"), (2, "actstart"))
        self.tracker.record_policy_sent.assert_not_called()


if __name__ == "__main__":
    unittest.main()
