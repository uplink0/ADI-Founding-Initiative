import json
import tempfile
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

    def test_validator_rejects_duplicate_members_before_schema_validation(self):
        source = (ROOT / "examples/message-envelope.example.json").read_text(encoding="utf-8")
        marker = '"protocol":'
        self.assertIn(marker, source)
        duplicate = source.replace(marker, '"protocol": "adi-federation",\n  "protocol":', 1)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "message-envelope.example.json"
            path.write_text(duplicate, encoding="utf-8")
            errors = validate_document(path, "message")
        self.assertTrue(any("duplicate JSON member" in error for error in errors))

    def test_validator_rejects_nonstandard_numeric_constants(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "message-envelope.example.json"
            path.write_text('{"payload":{"n":NaN}}', encoding="utf-8")
            errors = validate_document(path, "message")
        self.assertTrue(any("non-standard JSON numeric constant" in error for error in errors))

    def test_message_rejects_uppercase_digest_even_if_schema_accepts_it(self):
        message = json.loads((ROOT / "examples/message-envelope.example.json").read_text(encoding="utf-8"))
        message["content_digest"] = "sha256:" + ("A" * 64)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "message-envelope.example.json"
            path.write_text(json.dumps(message), encoding="utf-8")
            errors = validate_document(path, "message")
        self.assertTrue(any("digest must use lowercase" in error for error in errors))

    def test_message_rejects_authentication_scheme_without_profile(self):
        message = json.loads((ROOT / "examples/message-envelope.example.json").read_text(encoding="utf-8"))
        message["authentication"]["scheme"] = "https_mtls"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "message-envelope.example.json"
            path.write_text(json.dumps(message), encoding="utf-8")
            errors = validate_document(path, "message")
        self.assertTrue(any("unsupported by the ADI draft verifier profile" in error for error in errors))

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
