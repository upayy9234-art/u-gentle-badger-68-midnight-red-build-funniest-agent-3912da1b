import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

import main  # noqa: E402


class EntryTests(unittest.TestCase):
    def test_entry_satisfies_gate(self) -> None:
        text = main.validate_entry(main.ENTRY)

        self.assertEqual(text, main.ENTRY)
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 180)
        self.assertTrue(text.strip())
        self.assertEqual(len(text.splitlines()), 1)
        text.encode("utf-8")

    def test_write_entry_creates_utf8_output(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "nested" / "entry.txt"

            written = main.write_entry(output, Path(directory) / "fallback.txt")

            self.assertEqual(written, output)
            self.assertTrue(output.is_file())
            self.assertEqual(output.read_text(encoding="utf-8"), main.ENTRY)

    def test_write_entry_uses_fallback_when_primary_is_blocked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            blocked_parent = Path(directory) / "not-a-directory"
            blocked_parent.write_text("blocked", encoding="utf-8")
            primary = blocked_parent / "entry.txt"
            fallback = Path(directory) / "local" / "entry.txt"

            written = main.write_entry(primary, fallback)

            self.assertEqual(written, fallback)
            self.assertEqual(fallback.read_text(encoding="utf-8"), main.ENTRY)

    def test_validate_entry_rejects_multiline_text(self) -> None:
        with self.assertRaises(ValueError):
            main.validate_entry("first line\nsecond line")


if __name__ == "__main__":
    unittest.main()
