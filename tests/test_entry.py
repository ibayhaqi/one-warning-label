import os
import subprocess
import sys
import tempfile
import unittest

EXPECTED = "NOTICE: The important warning was printed on the box you already threw away."


def run_entry(tmpdir):
    out = os.path.join(tmpdir, "entry.txt")
    result = subprocess.run(
        [sys.executable, os.path.join(os.path.dirname(__file__), "..", "main.py"), out],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    with open(out, encoding="utf-8") as f:
        return f.read()


class TestEntry(unittest.TestCase):
    def test_label_format(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            content = run_entry(tmpdir)
        lines = content.splitlines()
        self.assertEqual(len(lines), 1, "entry must be exactly one line")
        label = lines[0]
        self.assertTrue(1 <= len(label) <= 140, f"label length {len(label)} out of range")
        self.assertTrue(label.strip(), "label must be non-whitespace")
        self.assertNotIn("!", label, "label must not contain an exclamation mark")
        self.assertEqual(label, EXPECTED)

    def test_character_count(self):
        self.assertEqual(len(EXPECTED), 76)


if __name__ == "__main__":
    unittest.main()
