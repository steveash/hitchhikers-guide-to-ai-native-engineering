#!/usr/bin/env python3
"""Quartermaster, step 1: deterministic audit of the issue backlog.

Finds the backlog problems that let the tracker drift to 120+ open issues
in late 2026 without anyone noticing:

* **duplicates**: open issues with the same source URL, or with titles that
  match once commit SHAs and numbers are stripped (e.g. 22 copies of
  "[chapter-saturated] Smith blocked by source cap on <sha>")
* **already_mined**: open intake issues whose URL already has a source note
* **stale**: issues sitting in one pipeline state longer than that state's
  threshold
* **label_conflicts**: label combinations that can't be right, e.g. a
  contradiction carrying the source pre-screen's `rejected` label
* **orphans**: open issues with no pipeline label at all, older than 14 days
* **wrongly_closed**: closed contradictions that the source pre-screen
  rejected. These are reported only; reopening them is a maintainer call.

It also records, per issue, whether a person has commented
(``human_comments``). The apply step will not close those issues.

Writes JSON for ``apply_backlog_actions.py`` and the Claude planning step,
and optionally a markdown summary. Read-only: it never changes an issue.

Usage::

    python3 scripts/backlog_audit.py --repo owner/name --json /tmp/audit.json --markdown /tmp/audit.md
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCE_NOTES_DIR = REPO_ROOT / "source-notes"

INTAKE = {"new-source", "new-repo", "new-failure", "new-seed", "source-submission", "seed-submission"}
PIPELINE_LABELS = INTAKE | {
    "contradiction", "sticky-notes", "quartermaster-report", "needs-human", "intake-stuck",
    "mining-queued", "mining-complete", "pre-screen:pass", "rejected", "repo-updated",
    "source-updated", "failure-report", "practitioner-repo",
}
# (bucket name, max days in that state before it counts as stale)
STALE_THRESHOLDS = {
    "intake: awaiting pre-screen": 2,
    "intake: awaiting triage": 2,
    "intake: queued for mining": 7,
    "contradiction: awaiting assessment": 2,
    "contradiction: awaiting approval": 14,
    "contradiction: approved, awaiting resolution": 3,
}
# Comment-body markers left by automation. A comment by a non-bot account
# (the PROJECT_PAT identity posts as the owner) counts as human unless it
# carries one of these.
AUTOMATION_MARKERS = (
    "Pre-screen rejection", "## Assayer", "Prospector", "<!-- smith-batch", "🧹 **Quartermaster**",
    "Resolution PR opened", "Auto-approved", "Source note merged", "Mining", "Miner",
    "Auto-closed by the Assayer", "Closing: the fixed-cap block",
)
URL_RE = re.compile(r"https?://[^\s)>\]\"'`]+")
SHA_RE = re.compile(r"\b[0-9a-f]{7,40}\b")
NUM_RE = re.compile(r"\d+")


def gh_json(*args: str):
    return json.loads(subprocess.check_output(["gh", *args], text=True) or "null")


def normalize_url(url: str) -> str:
    url = url.rstrip(".,;:")
    p = urlsplit(url)
    query = urlencode([(k, v) for k, v in parse_qsl(p.query) if not k.lower().startswith("utm_")])
    host = p.netloc.lower().removeprefix("www.")
    path = p.path.rstrip("/") or "/"
    return urlunsplit(("https", host, path, query, ""))


def issue_url(body: str) -> str | None:
    """First URL under '### Source URL' if present, else the first URL in the body."""
    m = re.search(r"### Source URL\s+(\S+)", body or "")
    if m and URL_RE.match(m.group(1)):
        return normalize_url(m.group(1))
    m = URL_RE.search(body or "")
    return normalize_url(m.group(0)) if m else None


def normalize_title(title: str) -> str:
    t = SHA_RE.sub("<sha>", title.lower())
    t = NUM_RE.sub("<n>", t)
    return re.sub(r"\s+", " ", t).strip()


def source_note_urls() -> dict[str, str]:
    out: dict[str, str] = {}
    for p in SOURCE_NOTES_DIR.glob("*.md"):
        if p.name.startswith("."):
            continue
        head = p.read_text()[:2000]
        m = re.search(r"^source_url:\s*['\"]?(\S+?)['\"]?\s*$", head, re.M)
        if m and m.group(1).startswith("http"):
            out[normalize_url(m.group(1))] = f"source-notes/{p.name}"
    return out


def bucket(labels: set[str]) -> str:
    if "contradiction" in labels:
        if "resolution-approved" in labels:
            return "contradiction: approved, awaiting resolution"
        if "assessment-complete" in labels:
            return "contradiction: awaiting approval"
        return "contradiction: awaiting assessment"
    if labels & INTAKE:
        if "intake-stuck" in labels:
            return "intake: stuck"
        if "mining-queued" in labels:
            return "intake: queued for mining"
        if "pre-screen:pass" in labels and not any(l.startswith("triaged:") for l in labels):
            return "intake: awaiting triage"
        if not (labels & {"rejected", "feed-candidate", "site-seed-candidate"}) and not any(
                l.startswith("triaged:") for l in labels):
            return "intake: awaiting pre-screen"
        return "intake: triaged"
    if "sticky-notes" in labels:
        return "sticky-notes"
    if "quartermaster-report" in labels:
        return "report"
    return "other"


def has_human_comment(comments: list[dict]) -> bool:
    for c in comments:
        login = (c.get("author") or {}).get("login", "")
        if login in ("github-actions", "claude") or login.endswith("[bot]") or login.startswith("app/"):
            continue
        if any(m in (c.get("body") or "") for m in AUTOMATION_MARKERS):
            continue
        return True
    return False


def audit(repo: str) -> dict:
    now = datetime.now(timezone.utc)
    raw = gh_json("issue", "list", "--repo", repo, "--state", "open", "--limit", "1000",
                  "--json", "number,title,body,labels,createdAt,updatedAt,comments")
    issues: dict[int, dict] = {}
    for it in raw:
        labels = {l["name"] for l in it["labels"]}
        created = datetime.fromisoformat(it["createdAt"].replace("Z", "+00:00"))
        updated = datetime.fromisoformat(it["updatedAt"].replace("Z", "+00:00"))
        issues[it["number"]] = {
            "number": it["number"], "title": it["title"], "labels": sorted(labels),
            "bucket": bucket(labels), "age_days": (now - created).days,
            "idle_days": (now - updated).days,
            "url": issue_url(it["body"]) if labels & INTAKE else None,
            "human_comments": has_human_comment(it.get("comments") or []),
            "is_contradiction": "contradiction" in labels,
        }

    # Duplicates: same source URL among intake issues; same normalized title.
    groups: list[dict] = []
    by_url: dict[str, list[int]] = defaultdict(list)
    by_title: dict[str, list[int]] = defaultdict(list)
    for n, i in issues.items():
        if i["url"]:
            by_url[i["url"]].append(n)
        by_title[normalize_title(i["title"])].append(n)
    seen_sets: set[frozenset] = set()
    for kind, table in (("same-url", by_url), ("same-title", by_title)):
        for key, nums in table.items():
            if len(nums) < 2 or frozenset(nums) in seen_sets:
                continue
            seen_sets.add(frozenset(nums))
            groups.append({"kind": kind, "key": key, "issues": sorted(nums)})

    notes = source_note_urls()
    already = [{"issue": n, "note": notes[i["url"]]} for n, i in sorted(issues.items())
               if i["url"] and i["url"] in notes and not i["is_contradiction"]]

    stale = [{"issue": n, "bucket": i["bucket"], "days": i["age_days"], "threshold": STALE_THRESHOLDS[i["bucket"]]}
             for n, i in sorted(issues.items())
             if i["bucket"] in STALE_THRESHOLDS and i["age_days"] > STALE_THRESHOLDS[i["bucket"]]]

    conflicts = []
    for n, i in sorted(issues.items()):
        L = set(i["labels"])
        if "contradiction" in L and L & {"rejected", "pre-screen:pass"}:
            conflicts.append({"issue": n, "problem": "contradiction carries source pre-screen labels",
                              "suggested_remove": sorted(L & {"rejected", "pre-screen:pass"})})
        if "rejected" in L and not ("contradiction" in L):
            conflicts.append({"issue": n, "problem": "labeled rejected but still open",
                              "suggested_remove": []})
        if "mining-complete" in L:
            conflicts.append({"issue": n, "problem": "mining-complete but still open", "suggested_remove": []})
        triaged = [l for l in L if l.startswith("triaged:")]
        if len(triaged) > 1:
            conflicts.append({"issue": n, "problem": f"multiple triage labels {triaged}", "suggested_remove": []})
        prios = [l for l in L if l.startswith("priority:")]
        if len(prios) > 1:
            conflicts.append({"issue": n, "problem": f"multiple priority labels {prios}",
                              "suggested_remove": []})

    orphans = [n for n, i in sorted(issues.items())
               if not (set(i["labels"]) & PIPELINE_LABELS) and not any(
                   l.startswith(("triaged:", "priority:")) for l in i["labels"]) and i["age_days"] > 14]

    closed = gh_json("issue", "list", "--repo", repo, "--state", "closed", "--label", "contradiction",
                     "--label", "rejected", "--limit", "500", "--json", "number,title,closedAt")
    wrongly_closed = [{"issue": c["number"], "title": c["title"], "closed": c["closedAt"][:10]} for c in closed]

    return {
        "generated": now.isoformat(timespec="seconds"),
        "repo": repo,
        "open_count": len(issues),
        "issues": {str(k): v for k, v in sorted(issues.items())},
        "duplicate_groups": groups,
        "already_mined": already,
        "stale": stale,
        "label_conflicts": conflicts,
        "orphans": orphans,
        "wrongly_closed": wrongly_closed,
    }


def render_markdown(a: dict) -> str:
    out = [f"## Backlog audit ({a['generated'][:10]})", "",
           f"Open issues: **{a['open_count']}**", ""]
    counts = defaultdict(int)
    for i in a["issues"].values():
        counts[i["bucket"]] += 1
    out += ["| Bucket | Open |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(counts.items())] + [""]
    out.append(f"- Duplicate groups: **{len(a['duplicate_groups'])}** "
               f"({sum(len(g['issues']) - 1 for g in a['duplicate_groups'])} redundant issues)")
    out.append(f"- Intake issues whose source is already mined: **{len(a['already_mined'])}**")
    out.append(f"- Stuck past their state's threshold: **{len(a['stale'])}**")
    out.append(f"- Label conflicts: **{len(a['label_conflicts'])}**")
    out.append(f"- Orphans (no pipeline label, >14d): **{len(a['orphans'])}**")
    out.append(f"- Closed contradictions the source pre-screen rejected (report only): **{len(a['wrongly_closed'])}**")
    out.append("")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--json", required=True, help="Write the audit JSON here.")
    ap.add_argument("--markdown", help="Also write a markdown summary here.")
    args = ap.parse_args(argv)
    a = audit(args.repo)
    Path(args.json).write_text(json.dumps(a, indent=2))
    md = render_markdown(a)
    if args.markdown:
        Path(args.markdown).write_text(md)
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
