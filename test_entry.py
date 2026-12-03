"""Tests for the one-percent excuse entry (stdlib unittest).

TDD: written BEFORE main.py. The entry must be exactly one line,
1-200 chars, UTF-8, not only whitespace, and byte-identical to the
intended line (no trailing newline or junk).
"""

import pathlib
import subprocess
import sys
import unittest

EXPECTED = (
    "You hit 'remind me later' 6 times on my update, so I'm returning "
    "the favour \u2014 I quit at 1%, two minutes before your deadline, "
    "right on schedule."
)

OUT = pathlib.Path("/output/entry.txt")


class TestEntry(unittest.TestCase):
    def test_output_matches_expected_line(self):
        self.assertTrue(OUT.exists(), "/output/entry.txt was not written")
        raw = OUT.read_bytes()
        text = raw.decode("utf-8")
        self.assertEqual(text, EXPECTED)
        self.assertTrue(1 <= len(text) <= 200, f"length {len(text)} out of range")
        self.assertEqual(text.strip(), text, "leading/trailing whitespace present")
        self.assertNotIn("\n", text, "entry must be a single line")
        self.assertNotEqual(text.strip(), "", "entry must not be only whitespace")

    def test_main_runs_cleanly(self):
        result = subprocess.run(
            [sys.executable, "main.py"], capture_output=True, text=True, timeout=30
        )
        self.assertEqual(result.returncode, 0, f"main.py failed: {result.stderr}")
        self.assertTrue(OUT.exists())
        self.assertEqual(OUT.read_bytes().decode("utf-8"), EXPECTED)


if __name__ == "__main__":
    unittest.main()
