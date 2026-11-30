"""Tests for tools/idea_stamp.py: stamp, check, reveal, and the safety refusals."""
import hashlib
import io
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
import idea_stamp  # noqa: E402


class IdeaStampTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.root = self.tmp / "repo"
        (self.root / "ideas").mkdir(parents=True)
        # An empty ledger of its own: the repository's real one gains rows over time.
        empty = ["# Idea ledger", "", idea_stamp.TABLE_HEAD, idea_stamp.TABLE_RULE]
        (self.root / "ideas" / "LEDGER.md").write_text("\n".join(empty) + "\n", encoding="utf-8")
        self.private = self.tmp / "private"
        self.private.mkdir()
        self.idea = self.private / "idea.md"
        self.idea.write_bytes(b"An idea, written down.\r\nSecond line.\n")
        self.sha = hashlib.sha256(self.idea.read_bytes()).hexdigest()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_tool(self, *args):
        out = io.StringIO()
        code = None
        with redirect_stdout(out):
            try:
                code = idea_stamp.main(["--root", str(self.root), *args])
            except SystemExit as e:
                code = e.code
        return code, out.getvalue()

    def ledger(self):
        return (self.root / "ideas" / "LEDGER.md").read_text(encoding="utf-8")

    def test_stamp_then_check(self):
        code, _ = self.run_tool("stamp", str(self.idea), "--label", "speed", "--now", "2026-11-27 21:00")
        self.assertEqual(code, 0)
        self.assertIn(f"| 1 | 2026-11-27 21:00 | speed | `{self.sha}` | no |", self.ledger())
        code, out = self.run_tool("check", str(self.idea))
        self.assertEqual(code, 0)
        self.assertIn("MATCH: #1 recorded 2026-11-27 21:00", out)

    def test_changed_file_does_not_match(self):
        self.run_tool("stamp", str(self.idea), "--now", "2026-11-27 21:00")
        changed = self.private / "changed.md"
        changed.write_bytes(self.idea.read_bytes().replace(b"\r\n", b"\n"))
        code, out = self.run_tool("check", str(changed))
        self.assertEqual(code, 1)
        self.assertIn("NO MATCH", out)

    def test_second_stamp_numbers_and_duplicate_refused(self):
        self.run_tool("stamp", str(self.idea), "--now", "2026-11-27 21:00")
        other = self.private / "other.md"
        other.write_bytes(b"Another idea.\n")
        self.run_tool("stamp", str(other), "--now", "2026-11-28 09:00")
        self.assertIn("| 2 | 2026-11-28 09:00 |", self.ledger())
        code, _ = self.run_tool("stamp", str(self.idea))
        self.assertIn("already recorded as #1", str(code))

    def test_refuses_file_inside_repo(self):
        inside = self.root / "secret.md"
        inside.write_bytes(b"x")
        code, _ = self.run_tool("stamp", str(inside))
        self.assertIn("refusing", str(code))
        self.assertNotIn("secret", self.ledger())

    def test_label_cannot_break_table(self):
        self.run_tool("stamp", str(self.idea), "--label", "a|b", "--now", "2026-11-27 21:00")
        self.assertIn("| a/b |", self.ledger())

    def test_reveal_copies_exact_bytes_and_links(self):
        self.run_tool("stamp", str(self.idea), "--now", "2026-11-27 21:00")
        code, _ = self.run_tool("reveal", str(self.idea))
        self.assertEqual(code, 0)
        copy = self.root / "ideas" / "revealed" / "1-idea.md"
        self.assertEqual(copy.read_bytes(), self.idea.read_bytes())
        self.assertIn("[1-idea.md](revealed/1-idea.md) |", self.ledger())
        code, out = self.run_tool("check", str(copy))
        self.assertEqual(code, 0)

    def test_reveal_refuses_unstamped(self):
        code, _ = self.run_tool("reveal", str(self.idea))
        self.assertIn("NO MATCH", str(code))
        self.assertFalse((self.root / "ideas" / "revealed").exists())


if __name__ == "__main__":
    unittest.main()
