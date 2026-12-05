#!/usr/bin/env python3
"""Re-dispatch the source pipeline for intake issues that got stuck.

An intake issue (labels ``new-source``, ``new-repo``, ``new-failure``,
``new-seed``, ``source-submission``, or ``seed-submission``) normally gets
``pre-screen:pass`` or ``rejected`` within minutes, and a ``triaged:*``,
``mining-queued``, ``feed-candidate``, or ``site-seed-candidate`` label
soon after. If the pipeline run fails, for example from Claude errors when
many issues arrive at once, nothing used to retry it, and 51 issues sat
untouched from September to December 2026.

This sweep finds open intake issues older than ``--min-age-hours`` that
never reached triage, and dispatches ``source-pipeline.yml`` for each one
(its guard step resumes at the right stage). Dispatches are spaced out and
capped per run so a sweep can't cause the burst it is cleaning up after.
Issues are retried at most ``--max-attempts`` times, tracked with
``intake-retry-N`` labels. An issue past that limit is labeled
``intake-stuck`` for a human to look at.

Run daily from ``.github/workflows/daily-scan.yml``. Needs ``gh`` with a
token that can dispatch workflows and edit issues.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone

INTAKE = {"new-source", "new-repo", "new-failure", "new-seed", "source-submission", "seed-submission"}
DONE = {"rejected", "mining-queued", "mining-complete", "feed-candidate", "site-seed-candidate",
        "contradiction", "intake-stuck"}
DONE_PREFIXES = ("triaged:",)


def gh(*args: str) -> str:
    return subprocess.check_output(["gh", *args], text=True)


def stuck_issues(repo: str, min_age: timedelta) -> list[dict]:
    raw = gh("issue", "list", "--repo", repo, "--state", "open", "--limit", "500",
             "--json", "number,title,labels,createdAt")
    now = datetime.now(timezone.utc)
    out = []
    for it in json.loads(raw):
        labels = {l["name"] for l in it["labels"]}
        if not labels & INTAKE:
            continue
        if labels & DONE or any(l.startswith(DONE_PREFIXES) for l in labels):
            continue
        created = datetime.fromisoformat(it["createdAt"].replace("Z", "+00:00"))
        if now - created < min_age:
            continue
        attempts = max([int(l.rsplit("-", 1)[1]) for l in labels
                        if l.startswith("intake-retry-") and l.rsplit("-", 1)[1].isdigit()] or [0])
        out.append({**it, "attempts": attempts, "labels": sorted(labels)})
    return sorted(out, key=lambda i: i["createdAt"])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--max", type=int, default=15, help="Max dispatches this run (default 15).")
    ap.add_argument("--spacing", type=float, default=60, help="Seconds between dispatches (default 60).")
    ap.add_argument("--min-age-hours", type=float, default=6)
    ap.add_argument("--max-attempts", type=int, default=3)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    issues = stuck_issues(args.repo, timedelta(hours=args.min_age_hours))
    print(f"{len(issues)} stuck intake issue(s) found.")
    dispatched = 0
    for it in issues:
        n = it["number"]
        if it["attempts"] >= args.max_attempts:
            print(f"  #{n}: {it['attempts']} retries already — labeling intake-stuck")
            if not args.dry_run:
                subprocess.run(["gh", "label", "create", "intake-stuck", "--repo", args.repo,
                                "--color", "b60205", "--description",
                                "Source pipeline failed repeatedly on this issue; needs a human"],
                               capture_output=True)
                gh("issue", "edit", str(n), "--repo", args.repo, "--add-label", "intake-stuck")
            continue
        if dispatched >= args.max:
            continue
        nxt = it["attempts"] + 1
        print(f"  #{n}: dispatch attempt {nxt} — {it['title'][:70]}")
        if not args.dry_run:
            if dispatched:
                time.sleep(args.spacing)
            label = f"intake-retry-{nxt}"
            subprocess.run(["gh", "label", "create", label, "--repo", args.repo, "--color", "ededed",
                            "--description", "Source pipeline re-dispatched by the intake sweep"],
                           capture_output=True)
            gh("issue", "edit", str(n), "--repo", args.repo, "--add-label", label)
            gh("workflow", "run", "source-pipeline.yml", "--repo", args.repo,
               "--field", f"issue_number={n}")
        dispatched += 1
    remaining = sum(1 for i in issues if i["attempts"] < args.max_attempts) - dispatched
    print(f"Dispatched {dispatched}; {max(0, remaining)} left for the next sweep.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
