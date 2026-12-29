# SPDX-License-Identifier: GPL-3.0-only
import unittest
from unittest.mock import patch

from dev.project.rehearse import accepted_result, project_family, reviewed_packet


class ProjectRehearsalTest(unittest.TestCase):
    def test_epic_projection_does_not_replace_a_parent_or_create_an_orphan(self):
        task = {"name": "Reviewed", "description": "Fixture"}
        existing = {"child": dict(task, parent_id="other")}
        with self.assertRaisesRegex(ValueError, "another epic"):
            project_family(existing, "epic", {"kind": "EPIC"}, "child", task)
        with self.assertRaisesRegex(ValueError, "differs"):
            project_family(existing, "epic", {"kind": "EPIC"}, "missing", task)
        self.assertNotIn("epic", existing)

    def test_replay_preserves_conflicting_destination_edit(self):
        packet = reviewed_packet()
        backlog = packet["plane_backlog"]
        child, parent = packet["plane_remote_id"], packet["plane_epic_remote_id"]
        self.assertEqual(backlog[child]["parent_id"], parent)
        self.assertEqual(backlog[parent]["internal_id"], packet["epic_id"])
        reviewed = dict(backlog[parent])
        backlog[parent]["name"] = "Edited after review"
        with self.assertRaisesRegex(ValueError, "changed"):
            project_family(backlog, parent, reviewed, child,
                           {"name": packet["title"], "description": packet["description"]})
        self.assertEqual(backlog[parent]["name"], "Edited after review")

    def test_review_replay_preserves_task_and_projection_identity(self):
        first = reviewed_packet()
        self.assertEqual(first, reviewed_packet())
        self.assertNotEqual(first["document_id"], first["business_document_id"])
        self.assertNotEqual(first["revision_id"], first["business_revision_id"])

    def test_changed_business_source_cannot_use_fixture_approval(self):
        with patch("dev.project.rehearse.BUSINESS_PIN", "0" * 64):
            with self.assertRaisesRegex(ValueError, "Source revision differs"):
                reviewed_packet()

    def test_unrelated_success_is_not_acceptance_of_project_task(self):
        audit = {"operations": [{"id": "op", "task_id": "unrelated", "state": "COMPLETED"}],
                 "attempts": [{"id": "a", "operation_id": "op"}],
                 "acceptance": [{"attempt_id": "a", "evidence_type": "ACCEPTANCE_PASS", "artifact_id": "v"}],
                 "effects": [{"operation_id": "op", "id": "e", "status": "APPLIED"}],
                 "reservations": [{"operation_id": "op", "id": "r"}]}
        with self.assertRaisesRegex(ValueError, "does not match"):
            accepted_result(audit, {"operation_a": "op"}, {"task_id": "expected"})
