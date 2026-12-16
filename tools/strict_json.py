from __future__ import annotations

import json
from pathlib import Path
from typing import Any

MAX_JSON_BYTES = 1_048_576
MAX_JSON_DEPTH = 64


def unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """Reject duplicate JSON object keys instead of silently choosing one value."""
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON member: {key!r}")
        result[key] = value
    return result


def reject_constant(value: str) -> None:
    raise ValueError(f"non-standard JSON numeric constant: {value}")


def _check_nesting_depth(source: str, max_depth: int) -> None:
    """Bound structural nesting before invoking the recursive stdlib decoder."""
    depth = 0
    in_string = False
    escaped = False
    for char in source:
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\\\":
                escaped = True
            elif char == '"':
                in_string = False
            continue
        if char == '"':
            in_string = True
        elif char in "[{":
            depth += 1
            if depth > max_depth:
                raise ValueError(f"JSON nesting depth exceeds limit ({max_depth})")
        elif char in "]}":
            depth = max(0, depth - 1)


def strict_load(
    path: Path,
    *,
    max_bytes: int = MAX_JSON_BYTES,
    max_depth: int = MAX_JSON_DEPTH,
) -> Any:
    """Load bounded UTF-8 JSON, rejecting duplicate keys and non-standard constants."""
    if max_bytes <= 0 or max_depth <= 0:
        raise ValueError("JSON size and depth limits must be positive")
    raw = path.read_bytes()
    if len(raw) > max_bytes:
        raise ValueError(f"JSON document exceeds size limit ({max_bytes} bytes)")
    try:
        source = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("JSON document must be UTF-8") from exc
    _check_nesting_depth(source, max_depth)
    return json.loads(
        source,
        object_pairs_hook=unique_object,
        parse_constant=reject_constant,
    )
