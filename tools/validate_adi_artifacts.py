#!/usr/bin/env python3
"""Validate ADI task manifests and evidence bundles.

Requires: pip install -r requirements-dev.txt
This validates structure and selected semantic invariants; it does not prove truth,
identity, safety, or source quality.
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

try:
    # Works both as `python tools/validate_adi_artifacts.py` and as a package import.
    from tools.strict_json import strict_load
except ModuleNotFoundError:
    from strict_json import strict_load


ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = {
    "task": ROOT / "schemas" / "task-manifest.schema.json",
    "evidence": ROOT / "schemas" / "evidence-bundle.schema.json",
    "message": ROOT / "schemas" / "message-envelope.schema.json",
}


def load_json(path: Path) -> Any:
    """Load JSON while rejecting duplicate members and non-standard constants."""
    return strict_load(path)


def parse_timestamp(value: str, field: str, errors: list[str]) -> datetime | None:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (TypeError, ValueError):
        errors.append(f"{field}: invalid ISO-8601 timestamp")
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        errors.append(f"{field}: timezone offset is required")
        return None
    return parsed


def unique_ids(items: list[dict[str, Any]], field: str, label: str, errors: list[str]) -> set[str]:
    values = [item.get(field) for item in items]
    seen: set[str] = set()
    duplicates: set[str] = set()
    for value in values:
        if value in seen:
            duplicates.add(str(value))
        seen.add(value)
    if duplicates:
        errors.append(f"{label}: duplicate identifiers: {', '.join(sorted(duplicates))}")
    return {str(value) for value in values if value is not None}


def validate_task_semantics(document: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    created = parse_timestamp(document.get("created_at"), "created_at", errors)
    expires = parse_timestamp(document.get("expires_at"), "expires_at", errors)
    if created and expires and expires <= created:
        errors.append("expires_at: must be later than created_at")

    unique_ids(document.get("inputs", []), "input_id", "inputs", errors)

    classifications = {
        item.get("classification")
        for item in document.get("inputs", [])
        if item.get("classification") != "public"
    }
    publication = document.get("participation_terms", {}).get("publication")
    if classifications and publication == "public":
        errors.append(
            "participation_terms.publication: public output is disallowed when any input "
            "is non-public; use a non-public publication mode or create an explicitly "
            "reviewed, declassified task"
        )
    return errors


def validate_evidence_semantics(document: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    unique_ids(document.get("claims", []), "claim_id", "claims", errors)
    source_ids = unique_ids(document.get("sources", []), "source_id", "sources", errors)
    evidence_ids = unique_ids(document.get("evidence", []), "evidence_id", "evidence", errors)

    for evidence in document.get("evidence", []):
        evidence_id = evidence.get("evidence_id", "<unknown>")
        for source_id in evidence.get("source_ids", []):
            if source_id not in source_ids:
                errors.append(f"evidence[{evidence_id}]: unknown source_id {source_id}")

    for claim in document.get("claims", []):
        claim_id = claim.get("claim_id", "<unknown>")
        for field in ("evidence_ids", "counterevidence_ids"):
            for evidence_id in claim.get(field, []):
                if evidence_id not in evidence_ids:
                    errors.append(f"claim[{claim_id}].{field}: unknown evidence_id {evidence_id}")
    return errors


def validate_document(path: Path, kind: str) -> list[str]:
    try:
        document = load_json(path)
        schema = load_json(SCHEMAS[kind])
    except (OSError, ValueError) as exc:
        return [f"invalid JSON input or schema: {exc}"]
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = [
        f"schema at {'/'.join(map(str, error.absolute_path)) or '<root>'}: {error.message}"
        for error in sorted(validator.iter_errors(document), key=lambda item: list(map(str, item.absolute_path)))
    ]
    if errors:
        return errors
    if kind == "task":
        return validate_task_semantics(document)
    if kind == "message":
        semantic_errors: list[str] = []
        issued = parse_timestamp(document.get("issued_at"), "issued_at", semantic_errors)
        expires = parse_timestamp(document.get("expires_at"), "expires_at", semantic_errors)
        if issued and expires and expires <= issued:
            semantic_errors.append("expires_at: must be later than issued_at")
        digest = document.get("content_digest", "")
        if isinstance(digest, str) and digest != digest.lower():
            semantic_errors.append("content_digest: hexadecimal digest must use lowercase")
        authentication = document.get("authentication", {})
        scheme = authentication.get("scheme") if isinstance(authentication, dict) else None
        if scheme != "ed25519_detached":
            semantic_errors.append(
                f"authentication.scheme: unsupported by the ADI draft verifier profile: {scheme!r}"
            )
        return semantic_errors
    return validate_evidence_semantics(document)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="JSON files to validate")
    args = parser.parse_args()
    targets = args.files or [
        ROOT / "examples" / "task-manifest.example.json",
        ROOT / "examples" / "evidence-bundle.example.json",
        ROOT / "examples" / "message-envelope.example.json",
    ]
    failed = False
    for path in targets:
        try:
            kind = "task" if "task-manifest" in path.name else ("message" if "message-envelope" in path.name else "evidence")
            errors = validate_document(path, kind)
        except (OSError, ValueError, KeyError) as exc:
            errors = [f"unable to validate: {exc}"]
        if errors:
            failed = True
            print(f"FAIL {path}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"PASS {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
