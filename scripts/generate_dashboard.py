#!/usr/bin/env python3
"""Daily DASHBOARD.md generator — content-derived guide metrics.

Reads ``source-notes/`` frontmatter, ``guide/*.md`` markdown, and the local
git history to compute four metrics per chapter that GitHub Projects can't
show natively:

1. **Source count vs cap** — number of unique source-note slugs cited in the
   chapter, against that chapter's cap from its ledger in ``chapter-ledgers/`` (default ``guide.max_sources_per_chapter`` in
   ``hitchhiker.config.json``). Mirrors ``check_chapter_source_cap.py``.
2. **Oldest source** — earliest ``date_published`` among the chapter's cited
   source notes. Surfaces decay candidates for the Gardener.
3. **Staleness percentage** — fraction of cited source notes whose
   ``last_checked`` is more than 90 days old (matches the ``[stale]`` tag
   semantics in README.md).
4. **Weekly line-count delta** — chapter line count today vs. the most recent
   commit from at least 7 days ago. Cheap proxy for "is this chapter
   actively churning."
5. **Newest source and aging sections** — the newest ``date_published`` a
   chapter cites, how many of its sources are recent, and how many of its
   ``##`` sections are aging. Then two sections from
   ``scripts/coverage_report.py``: *Section freshness* (which sections are
   aging) and *Coverage candidates* (phrases common in recent source notes
   that the guide barely uses). They exist because page-level numbers stayed
   healthy through 2026 while whole topics went uncovered.

It also renders a **Pipeline health** section from the GitHub API (via the
``gh`` CLI) and git: alerts, how long since the guide last changed and was
released, the Smith's synthesis backlog, each workflow's last result and
failure streak, and where open issues are queued. That section exists
because the Smith failed 28 runs in a row (2026-09 to 2026-12) without
anyone noticing. If ``gh`` is unavailable, the section says so and the
content metrics still render.

Run by ``.github/workflows/daily-scan.yml`` once per UTC day; the workflow
commits the regenerated ``DASHBOARD.md`` alongside the registry/state diff.
Linked from README.md alongside the GitHub Project link. See bead hi-4yk.18.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path

import check_chapter_source_cap as capcheck
import coverage_report

REPO_ROOT = Path(__file__).resolve().parent.parent
GUIDE_DIR = REPO_ROOT / "guide"
SOURCE_NOTES_DIR = REPO_ROOT / "source-notes"
CONFIG_PATH = REPO_ROOT / "hitchhiker.config.json"
DASHBOARD_PATH = REPO_ROOT / "DASHBOARD.md"

# Citation regex matches ``[source: foo, bar (Claim 5)] [grade]``. Kept in
# sync with scripts/check_chapter_source_cap.py and scripts/gardener.py.
GRADES = ("settled", "emerging", "anecdotal", "editorial", "stale")
CITATION_RE = re.compile(
    r"\[source:\s*([^\]]+?)\]\s*\[(" + "|".join(GRADES) + r")\]"
)
DATE_PUBLISHED_RE = re.compile(r"^date_published:\s*(\d{4}-\d{2}-\d{2})", re.M)
LAST_CHECKED_RE = re.compile(r"^last_checked:\s*(\d{4}-\d{2}-\d{2})", re.M)

# Matches the README.md trust-model definition of `[stale]`: source is older
# than 90 days and hasn't been re-verified.
STALE_DAYS = 90


def load_cap() -> int:
    """Default cap for chapters whose ledger has no CAP entry."""
    return capcheck.default_cap()


def parse_frontmatter_date(path: Path, regex: re.Pattern[str]) -> date | None:
    """Pull a YYYY-MM-DD date out of a source-note's YAML frontmatter.

    Returns ``None`` if the file has no frontmatter or the field is missing
    — both are real cases (a few practitioner profiles ship without YAML).
    """
    text = path.read_text()
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    match = regex.search(text[:end])
    if not match:
        return None
    try:
        return datetime.strptime(match.group(1), "%Y-%m-%d").date()
    except ValueError:
        return None


def collect_source_notes() -> dict[str, tuple[date | None, date | None]]:
    """Map ``slug -> (date_published, last_checked)`` for every source note."""
    notes: dict[str, tuple[date | None, date | None]] = {}
    for path in SOURCE_NOTES_DIR.glob("*.md"):
        if path.name.startswith("."):
            continue
        notes[path.stem] = (
            parse_frontmatter_date(path, DATE_PUBLISHED_RE),
            parse_frontmatter_date(path, LAST_CHECKED_RE),
        )
    return notes


def chapter_sources(chapter: Path, known: set[str]) -> set[str]:
    """Return the set of source-note slugs cited in ``chapter``.

    Splits on commas inside ``[source: ...]`` and strips trailing
    parenthetical qualifiers like ``(Claim 5)`` so the leftover token can be
    matched against actual filenames on disk. Identical extraction logic to
    check_chapter_source_cap.py.
    """
    found: set[str] = set()
    for match in CITATION_RE.finditer(chapter.read_text()):
        for part in re.split(r"[,;]", match.group(1)):
            cleaned = re.sub(r"\s*\(.*\)\s*$", "", part.strip())
            if cleaned in known:
                found.add(cleaned)
    return found


def commit_a_week_ago() -> str | None:
    """SHA of the most recent commit from at least 7 days before HEAD.

    Returns ``None`` if the repo is younger than a week or git is unhappy —
    callers downgrade the line-delta column to "n/a" in that case rather
    than failing the whole report.
    """
    try:
        out = subprocess.check_output(
            ["git", "-C", str(REPO_ROOT), "rev-list", "-1",
             "--before=7.days.ago", "HEAD"],
            stderr=subprocess.DEVNULL,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return out.decode().strip() or None


def line_count_at(chapter: Path, ref: str) -> int | None:
    """Line count of ``chapter`` at git ``ref``, or ``None`` if absent then."""
    rel = chapter.relative_to(REPO_ROOT).as_posix()
    try:
        out = subprocess.check_output(
            ["git", "-C", str(REPO_ROOT), "show", f"{ref}:{rel}"],
            stderr=subprocess.DEVNULL,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return out.decode().count("\n")


def render(chapters: list[Path], today: date) -> str:
    default_cap = load_cap()
    notes = collect_source_notes()
    known = set(notes)
    week_ref = commit_a_week_ago()
    coverage = coverage_report.build(today)
    fresh_by_page = {p["page"]: p for p in coverage["freshness"]["pages"]}

    rows = []
    for chapter in chapters:
        slugs = chapter_sources(chapter, known)
        dated = sorted((notes[s][0], s) for s in slugs if notes[s][0])
        oldest_date, oldest_slug = dated[0] if dated else (None, None)
        checked = [notes[s][1] for s in slugs if notes[s][1]]
        stale = sum(1 for d in checked if (today - d).days > STALE_DAYS)
        stale_pct = (stale * 100 // len(checked)) if checked else 0
        cur_lines = chapter.read_text().count("\n")
        prev_lines = line_count_at(chapter, week_ref) if week_ref else None
        delta = cur_lines - prev_lines if prev_lines is not None else None
        rel = chapter.relative_to(REPO_ROOT).as_posix()
        rows.append({
            "rel": rel,
            "cap": capcheck.effective_cap(rel, default_cap),
            "pending": len(capcheck.pending_reviews(rel)),
            "count": len(slugs),
            "oldest_date": oldest_date,
            "oldest_slug": oldest_slug,
            "stale_pct": stale_pct,
            "fresh": fresh_by_page.get(rel, {}),
            "lines": cur_lines,
            "delta": delta,
        })

    out = [
        "# Guide Dashboard",
        "",
        f"_Generated {today.isoformat()} (UTC) by `scripts/generate_dashboard.py`._",
        "",
        "Content metrics for the living guide, plus pipeline health (see",
        "[Pipeline health](#pipeline-health) below). Refreshed daily by",
        "`.github/workflows/daily-scan.yml`.",
        "",
        "| Chapter | Sources / cap | Ledger reviews pending | Oldest source | Newest source | Recent sources | Aging sections | Stale % | Lines (Δ7d) |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        cap = r["cap"]
        sat_marker = " ⚠" if r["count"] >= cap else ""
        if r["oldest_date"]:
            oldest = f"{r['oldest_date'].isoformat()} (`{r['oldest_slug']}`)"
        else:
            oldest = "—"
        if r["delta"] is None:
            delta_cell = f"{r['lines']} (n/a)"
        else:
            delta_cell = f"{r['lines']} ({r['delta']:+d})"
        fresh = r["fresh"]
        if fresh.get("sections_judged"):
            aging_cell = f"{fresh['sections_aging']} of {fresh['sections_judged']}"
        else:
            aging_cell = "—"
        out.append(
            f"| `{r['rel']}` | {r['count']}/{cap}{sat_marker} | {r['pending'] or '—'} | {oldest} | "
            f"{fresh.get('newest') or '—'} | {fresh.get('recent_sources', 0)} | {aging_cell} | "
            f"{r['stale_pct']}% | {delta_cell} |"
        )
    out += [
        "",
        "**Source cap**: each chapter's movable cap is recorded in its ledger ",
        "(`chapter-ledgers/`). Chapters at the cap are marked ⚠; there the ",
        "Smith must swap out a weaker citation or justify a cap change, and the ",
        "Gardener prunes or re-evaluates the cap weekly. *Ledger reviews pending* ",
        "counts SWAP/PRUNE decisions awaiting the Gardener's double-check.",
        "",
        f"**Staleness**: percentage of cited source notes whose `last_checked` ",
        f"frontmatter field is more than {STALE_DAYS} days old. Matches the ",
        "`[stale]` confidence tag defined in README.md.",
        "",
        f"**Δ7d**: line-count delta vs. the most recent commit from at least 7 ",
        "days ago. `n/a` means the repo (or this chapter) is younger than a week.",
        "",
        f"**Recent sources**: cited source notes published in the last "
        f"{coverage['freshness']['inflow_days']} days. **Aging sections**: see ",
        "[Section freshness](#section-freshness).",
        "",
    ]
    out += coverage_report.render_freshness(coverage["freshness"])
    out += coverage_report.render_topics(coverage["topics"])
    out += render_pipeline(today, rows)
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Pipeline health
# ---------------------------------------------------------------------------

WORKFLOWS = [
    # (file, display name, failure streak that raises an alert)
    ("daily-scan.yml", "Daily Scanner", 2),
    ("source-pipeline.yml", "Source Processing Pipeline", 5),
    ("miner-batch.yml", "Batch Miner", 3),
    ("smith-on-source-merge.yml", "Smith synthesis", 2),
    ("assayer.yml", "Assayer (PR gate)", 5),
    ("contradiction-resolver.yml", "Contradiction Resolver", 3),
    ("gardener.yml", "Weekly Gardener", 2),
    ("herald-weekly.yml", "Herald weekly changelog", 2),
    ("quartermaster.yml", "Quartermaster (backlog)", 2),
]
INTAKE = {"new-source", "new-repo", "new-failure", "new-seed", "source-submission", "seed-submission"}
TRIAGED = {"rejected", "mining-queued", "mining-complete", "feed-candidate", "site-seed-candidate"}


def _gh_json(*args: str):
    out = subprocess.check_output(["gh", *args], text=True, stderr=subprocess.DEVNULL)
    return json.loads(out or "null")


def _git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(REPO_ROOT), *args], text=True,
                                   stderr=subprocess.DEVNULL).strip()


def _days(iso: str | None, today: date) -> int | None:
    if not iso:
        return None
    return (today - datetime.fromisoformat(iso.replace("Z", "+00:00")).date()).days


def _ago(iso: str | None, today: date) -> str:
    d = _days(iso, today)
    return "never" if d is None else f"{iso[:10]} ({d}d ago)"


def workflow_health(repo: str, today: date) -> tuple[list[str], list[str]]:
    lines = ["| Workflow | Last meaningful run | Last success | Failure streak |", "|---|---|---|---|"]
    alerts = []
    for wf, name, threshold in WORKFLOWS:
        runs = _gh_json("run", "list", "--repo", repo, "-w", wf, "-L", "60",
                        "--json", "conclusion,status,createdAt")
        # "skipped"/"cancelled" runs are label-triggered no-ops or superseded
        # duplicates; they say nothing about health.
        real = [r for r in runs if r["conclusion"] not in ("skipped", "cancelled", "")
                and r["status"] == "completed"]
        last = real[0] if real else None
        succ = next((r for r in real if r["conclusion"] == "success"), None)
        streak = 0
        for r in real:
            if r["conclusion"] != "failure":
                break
            streak += 1
        flag = " 🔴" if streak >= threshold else ""
        lines.append(f"| {name} | {(last['conclusion'] + ' · ' + _ago(last['createdAt'], today)) if last else '—'} "
                     f"| {_ago(succ['createdAt'], today) if succ else 'none in last 60 runs'} | {streak}{flag} |")
        if streak >= threshold:
            alerts.append(f"**{name}** has failed {streak} run(s) in a row.")
    return lines, alerts


def issue_queues(repo: str, today: date) -> tuple[list[str], list[str]]:
    issues = _gh_json("issue", "list", "--repo", repo, "--state", "open", "--limit", "1000",
                      "--json", "number,labels,createdAt")
    buckets: dict[str, list[dict]] = {k: [] for k in (
        "Intake: awaiting pre-screen", "Intake: passed pre-screen, awaiting triage",
        "Intake: queued for mining", "Intake: stuck (sweep gave up)",
        "Contradiction: awaiting assessment", "Contradiction: awaiting approval",
        "Contradiction: approved, awaiting resolution PR", "Other")}
    for it in issues:
        labels = {l["name"] for l in it["labels"]}
        if "contradiction" in labels:
            if "resolution-approved" in labels:
                k = "Contradiction: approved, awaiting resolution PR"
            elif "assessment-complete" in labels:
                k = "Contradiction: awaiting approval"
            else:
                k = "Contradiction: awaiting assessment"
        elif labels & INTAKE:
            if "intake-stuck" in labels:
                k = "Intake: stuck (sweep gave up)"
            elif "mining-queued" in labels:
                k = "Intake: queued for mining"
            elif labels & TRIAGED or any(l.startswith("triaged:") for l in labels):
                k = "Other"
            elif "pre-screen:pass" in labels:
                k = "Intake: passed pre-screen, awaiting triage"
            else:
                k = "Intake: awaiting pre-screen"
        else:
            k = "Other"
        buckets[k].append(it)
    lines = [f"Open issues: **{len(issues)}**", "", "| Queue | Open | Oldest |", "|---|---|---|"]
    alerts = []
    for k, items in buckets.items():
        oldest = min((i["createdAt"] for i in items), default=None)
        lines.append(f"| {k} | {len(items)} | {_ago(oldest, today) if oldest else '—'} |")
        age = _days(oldest, today) if oldest else None
        if k.startswith("Intake: awaiting") and items and age is not None and age >= 2:
            alerts.append(f"{len(items)} intake issue(s) waiting for the pipeline, oldest {age} days.")
        if k == "Intake: stuck (sweep gave up)" and items:
            alerts.append(f"{len(items)} intake issue(s) labeled `intake-stuck` need a human.")
    return lines, alerts


def render_pipeline(today: date, rows: list[dict]) -> list[str]:
    out = ["## Pipeline health", "",
           "Workflow and queue status, regenerated with the table above. ",
           "🔴 marks a failure streak at or above that workflow's alert threshold.", ""]
    repo = os.environ.get("GITHUB_REPOSITORY")
    try:
        if not repo:
            repo = _gh_json("repo", "view", "--json", "nameWithOwner")["nameWithOwner"]
        alerts: list[str] = []
        flow: list[str] = ["| Signal | Value |", "|---|---|"]

        last_guide = _git("log", "-1", "--format=%cI", "--", "guide/*.md", ":(exclude)guide/SOURCES.md")
        flow.append(f"| Last guide content change | {_ago(last_guide, today)} |")
        rel = _gh_json("release", "list", "--repo", repo, "-L", "1", "--json", "tagName,publishedAt")
        rel_iso = rel[0]["publishedAt"] if rel else None
        flow.append(f"| Last release | {(rel[0]['tagName'] + ' · ' + _ago(rel_iso, today)) if rel else 'none'} |")

        try:
            base = _git("rev-parse", "smith-last-run")
            pending = len([l for l in _git("diff", "--name-only", "--diff-filter=AM", base, "HEAD", "--",
                                           "source-notes/*.md").splitlines()
                           if l and not l.split("/")[-1].startswith(".")])
            base_date = _git("log", "-1", "--format=%cI", base)
        except subprocess.CalledProcessError:
            pending, base_date = None, None
        chunk = json.loads(CONFIG_PATH.read_text()).get("smith", {}).get("max_notes_per_run", 25)
        flow.append(f"| Smith backlog (source notes not yet synthesized) | "
                    f"{'unknown' if pending is None else pending} (baseline {_ago(base_date, today)}; "
                    f"{chunk} per run) |")

        prs = _gh_json("pr", "list", "--repo", repo, "--state", "open", "--limit", "200",
                       "--json", "number,headRefName,labels,createdAt")
        smith_open = [p for p in prs if p["headRefName"].startswith("smith/source-merge-")]
        needs_human = [p for p in prs if any(l["name"] == "needs-human" for l in p["labels"])]
        flow.append(f"| Open PRs (Smith in flight / needs-human / total) | "
                    f"{len(smith_open)} / {len(needs_human)} / {len(prs)} |")
        abandoned = _gh_json("pr", "list", "--repo", repo, "--state", "closed", "--label",
                             "synthesis-abandoned", "--limit", "100", "--json", "number")
        flow.append(f"| Smith PRs abandoned after a retry | {len(abandoned)} |")
        pending_reviews = sum(r["pending"] for r in rows)
        flow.append(f"| Ledger decisions awaiting Gardener review | {pending_reviews} |")

        gd = _days(last_guide, today)
        if pending and gd is not None and gd > 14:
            alerts.append(f"The guide hasn't changed in {gd} days while {pending} source notes await synthesis.")
        if pending and pending > 4 * chunk:
            alerts.append(f"Smith backlog is {pending} notes (> {4 * chunk}).")
        rd = _days(rel_iso, today)
        if rd is not None and rd > 21:
            alerts.append(f"No release in {rd} days.")
        if abandoned:
            alerts.append(f"{len(abandoned)} Smith PR(s) labeled `synthesis-abandoned`: their notes failed review twice.")
        if needs_human:
            alerts.append(f"{len(needs_human)} open PR(s) labeled `needs-human`.")
        old_smith = [p for p in smith_open if (_days(p["createdAt"], today) or 0) >= 3]
        if old_smith:
            alerts.append(f"A Smith PR has been open {_days(old_smith[0]['createdAt'], today)} days, which blocks further synthesis.")

        wf_lines, wf_alerts = workflow_health(repo, today)
        q_lines, q_alerts = issue_queues(repo, today)
        alerts = wf_alerts + alerts + q_alerts

        out += ["### Alerts", ""] + ([f"- ⚠ {a}" for a in alerts] or ["- None. All signals are within thresholds."]) + [""]
        out += ["### Flow", ""] + flow + [""]
        out += ["### Workflows", ""] + wf_lines + [""]
        out += ["### Issue queues", ""] + q_lines + [""]
    except (subprocess.CalledProcessError, FileNotFoundError, KeyError, TypeError, ValueError) as exc:
        out += [f"_Pipeline health unavailable: `gh` CLI/API not reachable ({type(exc).__name__})._", ""]
    return out


def main() -> int:
    chapters = capcheck.all_chapters()  # reading order, from the config
    today = datetime.now(timezone.utc).date()
    DASHBOARD_PATH.write_text(render(chapters, today))
    rel = DASHBOARD_PATH.relative_to(REPO_ROOT)
    print(f"wrote {rel} ({len(chapters)} chapters)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
