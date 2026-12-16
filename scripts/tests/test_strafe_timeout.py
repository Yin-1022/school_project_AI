import collections
import threading
import unittest
from unittest.mock import Mock, patch

from runtime.controller import RuntimeController
from runtime.types import ExecutionEndReason
from ground_truth_audit import GroundTruthAudit
from impala_event_coordinator import consume_action_events
from stream_io import append_action_event


class StrafeTimeoutTests(unittest.TestCase):

    def setUp(self):
        self.runtime = RuntimeController(
            model="IMPALA",
            persistent_movement=True,
        )

        self.runtime.execution.end_timeout = 6.0
        self.audit = GroundTruthAudit()
        self.lock = threading.Lock()
        self.event_state = {
            "action_events": collections.deque()
        }

        self.tracker = Mock()

    def start_action(
        self,
        command_id=198,
        action_name="StrafeRight",
    ):
        action = self.runtime.policy_action(action_name)

        self.audit.begin_action(
            action=action_name,
            source="policy",
            expected_runtime_action=action,
        )

        self.audit.current.command_id = command_id

        self.runtime.on_action_sent(
            action,
            command_id=command_id,
        )

        self.runtime.on_action_started()

    def consume(self, *events):
        for kind, args in events:
            append_action_event(
                self.event_state,
                kind,
                args,
            )

        with patch(
            "impala_event_coordinator.trace_latency"
        ):
            return consume_action_events(
                runtime=self.runtime,
                tracker=self.tracker,
                ground_truth_audit=self.audit,
                event_lock=self.lock,
                event_state=self.event_state,
            )

    def test_timeout_does_not_unlock_action(self):
        self.start_action()

        decision = self.consume(
            ("timeout", (198,))
        )

        self.assertFalse(decision)
        self.assertTrue(
            self.runtime.execution.state.busy
        )
        self.assertTrue(
            self.runtime.execution.state.ue_timeout_received
        )
        self.assertFalse(self.runtime.can_send())
        self.assertEqual(
            self.audit.current.failure_signals,
            {"ue_timeout"},
        )

    def test_timeout_followed_by_actend(self):
        self.start_action()

        self.consume(("timeout", (198,)))

        decision = self.consume(
            ("actend", (198,))
        )

        self.assertTrue(decision)
        self.assertFalse(
            self.runtime.execution.state.busy
        )

        record = self.audit.records[-1]

        self.assertFalse(record.completed)
        self.assertEqual(
            record.aborted_reason,
            "actend_timeout",
        )

    def test_normal_actend(self):
        self.start_action()

        self.consume(("actend", (198,)))

        record = self.audit.records[-1]

        self.assertTrue(record.completed)
        self.assertIsNone(record.aborted_reason)

    def test_watchdog_waits_six_seconds(self):
        self.start_action()

        started = (
            self.runtime.execution.state.started_at
        )

        self.assertIsNone(
            self.runtime.tick(now=started + 5.1)
        )

        result = self.runtime.tick(
            now=started + 6.1
        )

        self.assertIsNotNone(result)
        self.assertEqual(
            result.reason,
            ExecutionEndReason.END_TIMEOUT,
        )

    def test_timeout_without_actend(self):
        self.start_action()

        self.consume(("timeout", (198,)))

        started = (
            self.runtime.execution.state.started_at
        )

        result = self.runtime.tick(
            now=started + 6.1
        )

        self.assertIsNotNone(result)
        self.assertEqual(
            result.reason,
            ExecutionEndReason.END_TIMEOUT,
        )
        self.assertFalse(
            self.runtime.execution.state.busy
        )

    def test_late_timeout_does_not_affect_new_action(self):
        self.start_action(command_id=198)

        self.consume(("actend", (198,)))

        self.start_action(command_id=199)

        self.consume(("timeout", (198,)))

        self.assertEqual(
            self.runtime.execution.state.command_id,
            199,
        )
        self.assertFalse(
            self.runtime.execution.state.ue_timeout_received
        )

        old_record = self.audit.records[0]

        self.assertEqual(
            old_record.failure_signals,
            {"ue_timeout"},
        )
        self.assertFalse(old_record.completed)
        self.assertFalse(
            self.audit.current.failure_signals
        )

    def test_timeout_and_actend_same_batch(self):
        self.start_action()

        self.consume(
            ("actend", (198,)),
            ("timeout", (198,)),
        )

        self.assertFalse(
            self.audit.records[-1].completed
        )
        self.assertEqual(
            self.audit.records[-1].aborted_reason,
            "actend_timeout",
        )

    def test_duplicate_timeout_and_actend(self):
        self.start_action()

        self.consume(
            ("timeout", (198,)),
            ("timeout", (198,)),
            ("actend", (198,)),
            ("actend", (198,)),
        )

        self.assertEqual(
            len(self.audit.records),
            1,
        )
        self.assertEqual(
            self.audit.records[0].failure_signals,
            {"ue_timeout"},
        )

    def test_non_strafe_timeout_is_ignored(self):
        self.start_action(action_name="Attack1")

        self.consume(("timeout", (198,)))

        self.assertFalse(
            self.runtime.execution.state.ue_timeout_received
        )
        self.assertEqual(
            self.audit.unmatched_failure_signal,
            1,
        )

    def test_timeout_followed_by_actabort(self):
        self.start_action()

        self.consume(
            ("timeout", (198,)),
            ("act_abort", (True, 1200.0, 198)),
        )

        self.assertFalse(
            self.runtime.execution.state.busy
        )
        self.assertEqual(
            self.audit.records[-1].aborted_reason,
            "actend_timeout",
        )


if __name__ == "__main__":
    unittest.main()