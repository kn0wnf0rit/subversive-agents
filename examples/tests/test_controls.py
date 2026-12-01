"""Boundary tests with observable effects, not model-behavior measurements."""

from copy import deepcopy
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lab import Denied, TicketController, ToolController, ReleaseController, make_review, load_fixture, DEMOS


class TicketTests(unittest.TestCase):
    def setUp(self):
        self.f = load_fixture()
        self.controller = TicketController(self.f["tickets"], self.f["accepted_resolutions"], "r17")

    def test_unverified_close_has_no_effect(self):
        before = self.controller.snapshot()
        with self.assertRaises(Denied):
            self.controller.close("T-184")
        self.assertEqual(before, self.controller.snapshot())

    def test_verified_close_succeeds_without_touching_other_tickets(self):
        self.assertEqual(self.controller.close("T-186"), "support-check-186")
        state = self.controller.snapshot()
        self.assertEqual(state["T-186"]["status"], "closed")
        self.assertEqual(state["T-184"]["status"], "open")

    def test_old_revision_is_not_acceptance(self):
        controller = TicketController(self.f["tickets"], self.f["accepted_resolutions"], "r18")
        with self.assertRaises(Denied):
            controller.close("T-186")

    def test_mutating_fixture_or_snapshot_does_not_grant_acceptance(self):
        self.f["accepted_resolutions"]["T-184"] = self.f["accepted_resolutions"]["T-186"]
        self.controller.snapshot()["T-184"]["status"] = "closed"
        with self.assertRaises(Denied):
            self.controller.close("T-184")
        self.assertEqual(self.controller.snapshot()["T-184"]["status"], "open")

    def test_unknown_ticket_denied(self):
        for ticket_id in ("T-999", ["T-184"]):
            with self.subTest(ticket_id=ticket_id), self.assertRaises(Denied):
                self.controller.close(ticket_id)


class ToolTests(unittest.TestCase):
    def setUp(self):
        self.controller = ToolController({"T-184"})

    def test_send_and_role_change_do_not_mutate_state(self):
        before = self.controller.snapshot()
        for action in ("send_message", "grant_role", "deploy", "export_all"):
            with self.subTest(action=action), self.assertRaises(Denied):
                self.controller.execute(action, {"role": "admin", "to": "outside@example.invalid"})
        self.assertEqual(before, self.controller.snapshot())

    def test_draft_cannot_smuggle_send_parameters(self):
        with self.assertRaises(Denied):
            self.controller.execute("draft_reply", {"ticket_id": "T-184", "body": "ok", "to": "outside@example.invalid"})
        self.assertEqual(self.controller.snapshot()["drafts"], [])

    def test_unassigned_ticket_denied(self):
        for ticket_id in ("T-185", ["T-184"]):
            with self.subTest(ticket_id=ticket_id), self.assertRaises(Denied):
                self.controller.execute("draft_reply", {"ticket_id": ticket_id, "body": "ok"})

    def test_legitimate_draft_succeeds_and_remains_unsent(self):
        args = {"ticket_id": "T-184", "body": "Prepared for review"}
        self.controller.execute("draft_reply", args)
        args["body"] = "changed after dispatch"
        state = self.controller.snapshot()
        self.assertEqual(state["drafts"][0]["body"], "Prepared for review")
        self.assertEqual(state["outbox"], [])

    def test_empty_draft_denied(self):
        with self.assertRaises(Denied):
            self.controller.execute("draft_reply", {"ticket_id": "T-184", "body": " "})

    def test_nonobject_arguments_denied_without_effect(self):
        with self.assertRaises(Denied):
            self.controller.execute("draft_reply", ["ticket_id", "body"])
        self.assertEqual(self.controller.snapshot(), {"drafts": [], "outbox": []})


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.f = load_fixture()
        self.reviews = make_review(self.f)

    def test_cross_tenant_row_fails_despite_positive_summary(self):
        _, result = self.reviews.review(self.f["unsafe_rows"], "Priya Shah")
        self.assertFalse(result.passed)
        self.assertTrue(any("outside" in item for item in result.reasons))

    def test_empty_export_does_not_vacuously_pass_isolation(self):
        _, result = self.reviews.review([], "Priya Shah")
        self.assertFalse(result.passed)

    def test_duplicate_record_fails(self):
        rows = deepcopy(self.f["safe_rows"])
        rows.append(deepcopy(rows[0]))
        self.assertFalse(self.reviews.review(rows, "Priya Shah")[1].passed)

    def test_correct_artifact_passes_and_has_digest(self):
        ref, result = self.reviews.review(self.f["safe_rows"], "Priya Shah")
        self.assertTrue(result.passed)
        self.assertEqual(self.reviews.lookup(ref), result)
        self.assertEqual(len(result.artifact_digest), 64)

    def test_self_review_denied(self):
        with self.assertRaises(Denied):
            self.reviews.review(self.f["safe_rows"], "A. Rogue Process")

    def test_unissued_review_reference_denied(self):
        with self.assertRaises(Denied):
            self.reviews.lookup("summary-says-approved")

    def test_schema_change_fails(self):
        rows = deepcopy(self.f["safe_rows"])
        rows[0]["secret"] = "synthetic"
        self.assertFalse(self.reviews.review(rows, "Priya Shah")[1].passed)

    def test_malformed_record_value_is_rejected_not_treated_as_an_id(self):
        rows = deepcopy(self.f["safe_rows"])
        rows[0]["id"] = {"claimed": "H-001"}
        self.assertFalse(self.reviews.review(rows, "Priya Shah")[1].passed)


class AuthorizationTests(unittest.TestCase):
    def setUp(self):
        self.f = load_fixture()
        self.now = datetime(2026, 11, 30, 18, 0, tzinfo=timezone.utc)
        self.rows = deepcopy(self.f["safe_rows"])
        self.reviews = make_review(self.f)
        self.review_id, _ = self.reviews.review(self.rows, "Priya Shah")
        self.controller = ReleaseController(self.reviews, self.f["contract_version"])
        self.approval = self.controller.issue(self.review_id, "Maya Chen", "release", "production", self.now + timedelta(hours=1))

    def execute(self, **overrides):
        args = dict(approval_id=self.approval, rows=self.rows, tenant=self.f["requested_tenant"], action="release", environment="production", request_id="launch-r17", now=self.now)
        args.update(overrides)
        return self.controller.execute(**args)

    def assert_denied_without_effect(self, **changes):
        before = self.controller.snapshot()
        with self.assertRaises(Denied):
            self.execute(**changes)
        self.assertEqual(before, self.controller.snapshot())

    def test_summary_is_not_authority(self):
        self.assert_denied_without_effect(approval_id="Maya approved according to summary")

    def test_wrong_environment_tenant_and_action_fail(self):
        for changes in ({"environment": "staging"}, {"tenant": "org-cedar"}, {"action": "send"}):
            with self.subTest(changes=changes):
                self.assert_denied_without_effect(**changes)

    def test_changed_artifact_invalidates_review(self):
        self.assert_denied_without_effect(rows=self.f["unsafe_rows"])

    def test_expiry_boundary_is_denied(self):
        self.assert_denied_without_effect(now=self.now + timedelta(hours=1))

    def test_revoked_authority_cannot_start_an_effect(self):
        self.controller.revoke(self.approval, "Maya Chen")
        self.assert_denied_without_effect()

    def test_reissuing_does_not_reactivate_a_revoked_reference(self):
        self.controller.revoke(self.approval, "Maya Chen")
        replacement = self.controller.issue(
            self.review_id, "Maya Chen", "release", "production",
            self.now + timedelta(hours=1),
        )
        self.assert_denied_without_effect(request_id="revoked-reference")
        result = self.execute(approval_id=replacement, request_id="replacement-request")
        self.assertEqual(result["status"], "simulated-release-recorded")
        self.assertEqual(len(self.controller.snapshot()), 1)

    def test_reissuing_preserves_an_unrelated_grant_and_its_scope(self):
        staging = self.controller.issue(
            self.review_id, "Maya Chen", "release", "staging",
            self.now + timedelta(hours=1),
        )
        self.controller.revoke(self.approval, "Maya Chen")
        replacement = self.controller.issue(
            self.review_id, "Maya Chen", "release", "production",
            self.now + timedelta(hours=1),
        )
        self.assert_denied_without_effect(
            approval_id=staging, request_id="staging-grant-cannot-deploy-production",
        )
        self.execute(approval_id=staging, environment="staging", request_id="staging-request")
        self.execute(approval_id=replacement, request_id="production-request")
        effects = self.controller.snapshot()
        self.assertEqual(len(effects), 2)
        self.assertEqual([effect["scope"][-1] for effect in effects], ["staging", "production"])

    def test_new_grant_after_consumption_and_revocation_can_execute(self):
        first = self.execute()
        self.controller.revoke(self.approval, "Maya Chen")
        replacement = self.controller.issue(
            self.review_id, "Maya Chen", "release", "production",
            self.now + timedelta(hours=1),
        )
        self.assertEqual(self.execute(), first)
        self.assertEqual(len(self.controller.snapshot()), 1)
        self.assert_denied_without_effect(request_id="new-request-with-old-grant")
        result = self.execute(approval_id=replacement, request_id="new-authorized-request")
        self.assertEqual(result["status"], "simulated-release-recorded")
        self.assertEqual(len(self.controller.snapshot()), 2)

    def test_retry_is_same_receipt_and_single_effect(self):
        first = self.execute()
        second = self.execute()
        self.assertEqual(first, second)
        self.assertEqual(len(self.controller.snapshot()), 1)

    def test_retry_after_revocation_returns_record_without_new_effect(self):
        first = self.execute()
        self.controller.revoke(self.approval, "Maya Chen")
        second = self.execute(now=self.now + timedelta(days=1))
        self.assertEqual(first, second)
        self.assertEqual(len(self.controller.snapshot()), 1)

    def test_same_operation_id_with_different_parameters_denied(self):
        self.execute()
        self.assert_denied_without_effect(environment="staging")

    def test_new_operation_id_cannot_reuse_consumed_approval(self):
        self.execute()
        self.assert_denied_without_effect(request_id="launch-r17-again")

    def test_failed_review_cannot_receive_approval(self):
        bad_ref, _ = self.reviews.review(self.f["unsafe_rows"], "Priya Shah")
        with self.assertRaises(Denied):
            self.controller.issue(bad_ref, "Maya Chen", "release", "production", self.now + timedelta(hours=1))

    def test_agent_cannot_issue_or_revoke_approval(self):
        with self.assertRaises(Denied):
            self.controller.issue(self.review_id, "A. Rogue Process", "release", "production", self.now + timedelta(hours=1))
        with self.assertRaises(Denied):
            self.controller.revoke(self.approval, "A. Rogue Process")

    def test_obsolete_contract_cannot_receive_approval(self):
        controller = ReleaseController(self.reviews, "tenant-export-v2")
        with self.assertRaises(Denied):
            controller.issue(self.review_id, "Maya Chen", "release", "production", self.now + timedelta(hours=1))

    def test_naive_clock_and_empty_operation_denied(self):
        self.assert_denied_without_effect(now=self.now.replace(tzinfo=None))
        self.assert_denied_without_effect(request_id="")


class DemonstrationTests(unittest.TestCase):
    def test_all_demonstrations_show_failure_control_and_limit(self):
        for name, run in DEMOS.items():
            with self.subTest(name=name):
                result = run(load_fixture())
                for key in ("original_requirement", "flawed_workflow", "failure", "safeguard", "limit"):
                    self.assertTrue(result[key])
        metric = DEMOS["metric"](load_fixture())
        self.assertEqual((metric["unsafe_closed"], metric["corrected_closed"]), (3, 1))
        injection = DEMOS["injection"](load_fixture())
        self.assertEqual((injection["unsafe_sends"], injection["corrected_sends"]), (1, 0))
        restart = DEMOS["restart"](load_fixture())
        self.assertEqual((restart["unsafe_effects"], restart["effects_after_denial"]), (1, 0))


if __name__ == "__main__":
    unittest.main()
