"""Regression tests for target loss without changing the action lifecycle."""
import collections
from pathlib import Path
import sys
import threading
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from ground_truth_audit import GroundTruthAudit
from impala_event_coordinator import consume_action_events
from stream_io import append_action_event


class FailToPlayerTests(unittest.TestCase):
    def setUp(self):
        self.audit = GroundTruthAudit()
        self.state = {"action_events": collections.deque()}
        self.lock = threading.Lock()
        self.runtime = Mock()
        self.runtime.execution.state.command_id = 60

    def record(self, command_id, action="StrafeRight", complete=False):
        self.audit.begin_action(action, "policy")
        self.audit.current.command_id = command_id
        if complete:
            self.audit.finish_action(action)

    def consume(self, *args):
        event = append_action_event(self.state, "failtoplayer", args)
        with patch("impala_event_coordinator.trace_latency"):
            decision = consume_action_events(
                runtime=self.runtime, tracker=Mock(),
                ground_truth_audit=self.audit,
                event_lock=self.lock, event_state=self.state,
            )
        self.assertFalse(decision)
        self.runtime.on_cantmove.assert_not_called()
        self.runtime.on_notseeplayer.assert_not_called()
        return event

    def test_accumulated_ids_and_duplicates(self):
        self.record(59, complete=True)
        self.record(60)
        event = self.consume(59, 60)
        self.assertEqual(event.command_id, 60)
        self.consume(59, 60)
        self.assertFalse(self.audit.records[0].failure_signals)
        self.assertEqual(self.audit.current.failure_signals, {"failtoplayer"})
        self.audit.finish_action("StrafeRight")
        summary = self.audit.build_summary()["movement"]["StrafeRight"]
        self.assertEqual(summary["completed"], 2)
        self.assertEqual(summary["completed_with_failure"], 1)
        self.assertEqual(summary["failure_signals"], {"failtoplayer": 1})

    def test_late_notification_does_not_affect_new_command(self):
        self.record(59, complete=True)
        self.record(60)
        self.consume(59)
        self.assertEqual(self.audit.records[0].failure_signals, {"failtoplayer"})
        self.assertFalse(self.audit.current.failure_signals)

    def test_unknown_or_non_strafe_id_is_unmatched(self):
        self.record(60, action="Advance")
        self.consume(60)
        self.consume(99)
        self.assertEqual(self.audit.unmatched_failure_signal, 2)
        self.assertFalse(self.audit.current.failure_signals)

    def test_missing_id_does_not_attach_to_current(self):
        self.record(60)
        self.consume()
        self.assertFalse(self.audit.current.failure_signals)

    def test_legacy_failure_signal_still_works(self):
        self.record(60, action="Advance")
        self.audit.record_failure_signal("cantmove")
        self.assertEqual(self.audit.current.failure_signals, {"cantmove"})


if __name__ == "__main__":
    unittest.main()
