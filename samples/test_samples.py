"""Small regression checks for invalid input and relative-path behavior."""
import tempfile
import unittest
from pathlib import Path
from check_links import check
from summarize_checks import summarize


class SamplesTest(unittest.TestCase):
    def test_links_resolve_from_document_and_ignore_code(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "docs").mkdir()
            (root / "target.md").write_text("ok", encoding="utf-8")
            (root / "docs" / "README.md").write_text(
                "[ok](../target.md) [missing](absent.md)\n"
                "[web](https://example.com) [anchor](#here)\n"
                "```text\n[example](not-real.md)\n```\n",
                encoding="utf-8")
            count, failures = check(root)
            self.assertEqual(count, 2)
            self.assertEqual(len(failures), 1)
            self.assertIn("absent.md", failures[0])

    def test_summary_counts_and_rejects_bad_records(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "checks.jsonl"
            path.write_text(
                '{"name":"one","status":"pass"}\n'
                '{"name":"two","status":"fail"}\n', encoding="utf-8")
            self.assertEqual(summarize(path), {"pass": 1, "fail": 1, "skip": 0})
            for invalid in ("", "bad-json", "[]", '{"name":"x","status":[]}',
                            '{"name":"","status":"pass"}'):
                path.write_text(invalid, encoding="utf-8")
                with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                    summarize(path)


if __name__ == "__main__":
    unittest.main()
