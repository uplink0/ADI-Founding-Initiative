import tempfile
import unittest
from pathlib import Path

from tools.strict_json import strict_load


class StrictJSONTests(unittest.TestCase):
    def load_text(self, value):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        path = Path(directory.name) / "input.json"
        path.write_text(value, encoding="utf-8")
        return strict_load(path)

    def test_duplicate_top_level_member_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON member"):
            self.load_text('{"role":"reader","role":"admin"}')

    def test_duplicate_nested_member_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON member"):
            self.load_text('{"payload":{"scope":"read","scope":"write"}}')

    def test_nan_rejected(self):
        with self.assertRaisesRegex(ValueError, "non-standard JSON numeric constant"):
            self.load_text('{"confidence":NaN}')

    def test_infinity_rejected(self):
        with self.assertRaisesRegex(ValueError, "non-standard JSON numeric constant"):
            self.load_text('{"value":Infinity}')

    def test_valid_json_accepted(self):
        self.assertEqual(self.load_text('{"items":[1,true,null]}'), {"items":[1, True, None]})


if __name__ == "__main__":
    unittest.main()
