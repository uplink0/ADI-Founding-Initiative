import tempfile
import unittest
from pathlib import Path

from tools.strict_json import strict_load


class StrictJSONBoundaryTests(unittest.TestCase):
    def make_path(self, raw: bytes) -> Path:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        path = Path(directory.name) / "input.json"
        path.write_bytes(raw)
        return path

    def test_invalid_utf8_is_rejected(self):
        raw = b'{"value":"' + bytes([0xFF]) + b'"}'
        path = self.make_path(raw)
        with self.assertRaisesRegex(ValueError, "must be UTF-8"):
            strict_load(path)

    def test_exact_depth_limit_is_accepted(self):
        path = self.make_path(b'{"a":{"b":[]}}')
        self.assertEqual(strict_load(path, max_depth=3), {"a": {"b": []}})

    def test_one_level_over_depth_limit_is_rejected(self):
        path = self.make_path(b'{"a":{"b":[]}}')
        with self.assertRaisesRegex(ValueError, "nesting depth exceeds limit"):
            strict_load(path, max_depth=2)

    def test_non_positive_byte_limit_is_rejected(self):
        path = self.make_path(b"{}")
        with self.assertRaisesRegex(ValueError, "limits must be positive"):
            strict_load(path, max_bytes=0)

    def test_non_positive_depth_limit_is_rejected(self):
        path = self.make_path(b"{}")
        with self.assertRaisesRegex(ValueError, "limits must be positive"):
            strict_load(path, max_depth=0)

    def test_exact_byte_limit_is_accepted(self):
        raw = b'{"x":1}'
        path = self.make_path(raw)
        self.assertEqual(strict_load(path, max_bytes=len(raw)), {"x": 1})


if __name__ == "__main__":
    unittest.main()
