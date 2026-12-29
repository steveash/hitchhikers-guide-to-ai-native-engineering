import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import eval_editorial
import evidence_gaps


class EditorialChecks(unittest.TestCase):
    def test_pairs_share_evidence_and_keep_answers_out_of_prompt(self):
        cases = json.loads(eval_editorial.CASES.read_text())
        pairs = {}
        for case in cases:
            prompt = eval_editorial.prompt_for(case)
            self.assertIn(case["excerpt"], prompt)
            self.assertNotIn(case["why"], prompt)
            pairs.setdefault(json.dumps(case["claims"], sort_keys=True), []).append(case["expected"])
        self.assertEqual(len(pairs), 3)
        for verdicts in pairs.values():
            self.assertCountEqual(verdicts, ["accept", "revise"])

    def test_gap_matches_are_local_to_a_named_passage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            page = root / "guide.md"
            page.write_text("## METR result\nThe corpus holds only second-hand accounts.\n\n"
                            "## Harness-Bench\nThe paper has no source\nnote yet.\n\n"
                            "## Other\nNo source note measures our costs.\n\n"
                            "```\nNo source note on METR here.\n```\n")
            paths = []
            for slug, title in [("blog-metr-update", "Updated experiment"),
                                ("paper-yao-harness-bench", "Harness-Bench study")]:
                path = root / (slug + ".md")
                path.write_text(f"title: {title}\n")
                paths.append(path)
            report = io.StringIO()
            with patch.object(evidence_gaps.cap, "all_chapters", return_value=[page]), \
                    patch.object(evidence_gaps.cap, "REPO_ROOT", root), contextlib.redirect_stdout(report):
                evidence_gaps.main(paths)
            output = report.getvalue()
            self.assertIn("guide.md:2 — METR result\nCandidate notes: blog-metr-update", output)
            self.assertIn("guide.md:5 — Harness-Bench\nCandidate notes: paper-yao-harness-bench", output)
            self.assertNotIn("our costs", output)
            self.assertNotIn("here.", output)


if __name__ == "__main__":
    unittest.main()
