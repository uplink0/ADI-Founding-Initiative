import tempfile
import unittest
from pathlib import Path

from tools.strict_json import strict_load


class StrictJSONTests(unittest.TestCase):
    def make_path(self, value):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        path = Path(directory.name) / "input.json"
        path.write_text(value, encoding="utf-8")
        return path

    def load_text(self, value, **kwargs):
        return strict_load(self.make_path(value), **kwargs)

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

    def test_size_limit_enforced(self):
        with self.assertRaisesRegex(ValueError, "size limit"):
            self.load_text('{"value":"123456"}', max_bytes=8)

    def test_depth_limit_enforced(self):
        with self.assertRaisesRegex(ValueError, "nesting depth"):
            self.load_text('{"a":{"b":{}}}', max_depth=2)

    def test_brackets_inside_strings_do_not_count_as_nesting(self):
        self.assertEqual(self.load_text('{"text":"[[[[ not structure ]]]]"}'),
                         {"text":"[[[[ not structure ]]]]"})

    def test_escaped_quotes_do_not_end_string_scan(self):
        self.assertEqual(self.load_text('{"text":"escaped \\" [ brace"}'),
                         {"text":'escaped " [ brace'})

    def test_brackets_after_escaped_quote_remain_inside_string(self):
        value = '{"text":"escaped \\" ' + ("[" * 65) + '"}'
        expected = {"text": 'escaped " ' + ("[" * 65)}
        self.assertEqual(self.load_text(value), expected)


if __name__ == "__main__":
    unittest.main()
