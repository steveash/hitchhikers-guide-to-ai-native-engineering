import json
import subprocess
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

import check_chapter_source_cap as cap
import check_guide_citations as audit
import coverage_report
import gardener
import smith_batch


class GuideChecks(unittest.TestCase):
    def test_wrapped_source_routing_and_demotion(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            page = root / "guide" / "chapter.md"
            page.parent.mkdir()
            text = "[source: first, Claim 1;\nsecond, Claim 4] [emerging]\n"
            page.write_text(text)
            with patch.object(cap, "all_chapters", return_value=[page]), patch.object(cap, "REPO_ROOT", root):
                routes = smith_batch.route(["source-notes/second.md", "source-notes/new.md"])
            self.assertEqual(routes, {"source-notes/second.md": ["guide/chapter.md"], "source-notes/new.md": []})
            with patch.object(gardener, "GUIDE_DIR", page.parent), patch.object(gardener, "REPO_ROOT", root), \
                    patch.object(gardener, "collect_source_note_names", return_value={"first", "second"}):
                changes = gardener.demote_guide_claims({"second"}, dry_run=False)
            self.assertEqual(changes[0]["line"], 1)
            self.assertEqual(page.read_text(), text.replace("[emerging]", "[stale]"))

    def test_unknown_publication_date_can_still_age(self):
        with tempfile.TemporaryDirectory() as directory:
            page = Path(directory) / "page.md"
            page.write_text("## Undated\n" + "[source: doc, Claim 1] [stale]\n" * 3)
            today = date(2026, 12, 6)
            with patch.object(coverage_report, "guide_pages", return_value=[(page, "chapter")]), \
                    patch.object(coverage_report, "REPO_ROOT", page.parent):
                report = coverage_report.section_freshness(
                    {"doc": {"published": None, "checked": today}}, today, coverage_report.DEFAULTS)
            self.assertEqual(report["sections_judged"], 1)
            self.assertEqual(report["aging"], report["undated"])
            self.assertEqual(report["undated"][0]["last_checked"], today.isoformat())

    def test_citation_locators_and_grades(self):
        with patch.object(audit, "sections", return_value=[("Claim 1: Result", "**Confidence**: emerging"),
                                                          ("Concrete Artifacts", "example")]):
            for body in ("[source: doc, Claim 1]", "[source: doc, Claim 1] [settled]",
                         "[source: doc, Claim 2] [emerging]", "[source: absent] [stale]"):
                self.assertTrue(list(audit.check(body, {"doc"})), body)
            self.assertFalse(list(audit.check("[source: doc, Claim 1; Concrete\nArtifacts] [emerging]", {"doc"})))

    def test_no_pr_requires_every_new_and_retried_note(self):
        notes = ["source-notes/new.md", "source-notes/retried.md"]
        script = Path(smith_batch.__file__)
        with tempfile.TemporaryDirectory() as directory:
            result = Path(directory) / "outcome.json"
            for reasons, expected in [(None, False), ({notes[0]: "metadata only"}, False),
                                      (dict.fromkeys(notes, ""), False), (dict.fromkeys(notes, "metadata only"), True)]:
                if reasons is not None:
                    result.write_text(json.dumps(reasons))
                run = subprocess.run(["python3", str(script), "validate", str(result), *notes], capture_output=True)
                self.assertEqual(run.returncode == 0, expected, run.stderr)


if __name__ == "__main__":
    unittest.main()
