import json
import unittest
from pathlib import Path

from tools.validate_adi_artifacts import (
    ROOT,
    validate_evidence_semantics,
    validate_task_semantics,
    validate_document,
)


class ADIArtifactValidationTests(unittest.TestCase):
    def setUp(self):
        self.task = json.loads((ROOT / "examples/task-manifest.example.json").read_text(encoding="utf-8"))
        self.evidence = json.loads((ROOT / "examples/evidence-bundle.example.json").read_text(encoding="utf-8"))

    def test_published_examples_pass_schema_and_semantics(self):
        self.assertEqual(validate_document(ROOT / "examples/task-manifest.example.json", "task"), [])
        self.assertEqual(validate_document(ROOT / "examples/evidence-bundle.example.json", "evidence"), [])

    def test_message_envelope_example_passes_schema_and_semantics(self):
        self.assertEqual(validate_document(ROOT / "examples/message-envelope.example.json", "message"), [])

    def test_task_expiry_must_follow_creation(self):
        self.task["expires_at"] = self.task["created_at"]
        self.assertTrue(any("must be later" in error for error in validate_task_semantics(self.task)))

    def test_task_rejects_publication_of_non_public_inputs(self):
        self.task["inputs"][0]["classification"] = "confidential"
        self.assertTrue(any("public output is disallowed" in error for error in validate_task_semantics(self.task)))

    def test_duplicate_input_ids_are_rejected(self):
        self.task["inputs"].append(dict(self.task["inputs"][0]))
        self.assertTrue(any("duplicate identifiers" in error for error in validate_task_semantics(self.task)))

    def test_evidence_rejects_dangling_source_reference(self):
        self.evidence["evidence"][0]["source_ids"] = ["missing-source"]
        self.assertTrue(any("unknown source_id" in error for error in validate_evidence_semantics(self.evidence)))

    def test_claim_rejects_dangling_evidence_reference(self):
        self.evidence["claims"][0]["evidence_ids"] = ["missing-evidence"]
        self.assertTrue(any("unknown evidence_id" in error for error in validate_evidence_semantics(self.evidence)))

    def test_duplicate_evidence_ids_are_rejected(self):
        self.evidence["evidence"].append(dict(self.evidence["evidence"][0]))
        self.assertTrue(any("duplicate identifiers" in error for error in validate_evidence_semantics(self.evidence)))


if __name__ == "__main__":
    unittest.main()
