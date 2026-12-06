#!/usr/bin/env python3
"""Coverage and freshness report for the guide.

The synthesis agents can only add to pages that exist, so nothing in the
pipeline notices when the field moves somewhere the guide has no page for.
That is how the guide went most of 2026 without a word on software
factories, agent swarms or cost (see docs/GUIDE-STRUCTURE.md). This script
produces the two signals a person or the Gardener needs to notice it:

1. **Topic candidates.** Phrases that recur in the titles and claim headings
   of recent source notes and that the guide barely uses. The list is a set
   of leads, not findings: it contains product names and phrases the guide
   covers under other words. The Gardener's weekly coverage review
   (``.github/workflows/gardener.yml``) triages it against
   docs/GUIDE-STRUCTURE.md and reports real gaps to a maintainer.

2. **Section freshness.** For each ``##`` section of each page: how many
   citations it has, when its newest cited source was published, and what
   share of its citations are graded ``[stale]``. A section is *aging* when
   its newest source is older than ``section_max_age_days`` or at least
   ``section_stale_share`` of its citations are stale. Page-level averages
   hide this: a page can gain new sections every week while an old section
   in the middle of it goes two years without a new source.

Pure and offline: reads ``source-notes/``, ``guide/`` and
``hitchhiker.config.json`` (``guide.coverage``). Used by
``scripts/generate_dashboard.py`` and by the Gardener.

Usage::

    python3 scripts/coverage_report.py              # markdown to stdout
    python3 scripts/coverage_report.py --json       # machine-readable
    python3 scripts/coverage_report.py --today 2026-12-06
"""

from __future__ import annotations

import argparse
import collections
import json
import re
import statistics
import sys
from datetime import date, timedelta
from pathlib import Path

import check_chapter_source_cap as capcheck

REPO_ROOT = Path(__file__).resolve().parent.parent
GUIDE_DIR = REPO_ROOT / "guide"
SOURCE_NOTES_DIR = REPO_ROOT / "source-notes"
CONFIG_PATH = REPO_ROOT / "hitchhiker.config.json"

DEFAULTS = {
    # Topic candidates
    "window_days": 180,          # only notes published this recently count
    "min_notes": 8,              # a phrase must recur in at least this many notes
    "min_titles": 2,             # ... and in at least this many note titles
    "mention_ratio": 4,          # guide mentions below max(3, notes / ratio) => candidate
    "max_candidates": 40,
    "ignore_terms": [],
    # Section freshness
    "section_min_citations": 3,  # smaller sections are not judged
    "section_max_age_days": 180,
    "section_stale_share": 0.6,
    "inflow_days": 90,           # "recent" for the per-page inflow count
}

CITATION_RE = capcheck.CITATION_RE
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
CLAIM_HEADING_RE = re.compile(r"^### (?:Claim|Lesson|Pattern) \d+[a-z]?: (.*)$", re.M)

# Words a topic phrase may not start or end with. Deliberately generic: the
# aim is to drop "even though" and "now supports", not to decide what a topic
# is. Anything subtler goes in guide.coverage.ignore_terms or is left for the
# Gardener's triage.
STOPWORDS = frozenset("""
a an the and or of to in on for with by from at as is are was were be been it
its this that these those into over under about after before between vs via
not no how what why when which who their our your his her they we you i can
may will would should could more most less than then also but if so do does
did has have had new use using used one two three first per up out off only
own any all some each other such very much many make makes made get gets
claim claims source sources note notes quote evidence says said say according
reported reports report describes described article post blog author because
even though now specifically let short first-party generally available essay
arguing weekly update public preview open question starting point fall back
lower higher rather across while without within against whether both either
instead still already just like well way ways being able need needs needed
give gives given take takes run runs running show shows showed found finds
find called based include includes including
""".split())


def load_config() -> dict:
    cfg = dict(DEFAULTS)
    try:
        raw = json.loads(CONFIG_PATH.read_text())
    except (OSError, json.JSONDecodeError):
        return cfg
    for key, value in raw.get("guide", {}).get("coverage", {}).items():
        if key in cfg:
            cfg[key] = value
    return cfg


def _parse_date(value: str | None) -> date | None:
    try:
        return date.fromisoformat((value or "").strip()[:10])
    except ValueError:
        return None


def load_notes() -> dict[str, dict]:
    """``slug -> {published, title, headings}`` for every source note."""
    notes: dict[str, dict] = {}
    for path in sorted(SOURCE_NOTES_DIR.glob("*.md")):
        if path.name.startswith("."):
            continue
        text = path.read_text(errors="replace")
        fm: dict[str, str] = {}
        m = FRONTMATTER_RE.match(text)
        if m:
            for line in m.group(1).splitlines():
                key, sep, value = line.partition(":")
                if sep and not key.startswith((" ", "\t")):
                    fm[key.strip()] = value.strip().strip("\"'")
        notes[path.stem] = {
            "published": _parse_date(fm.get("date_published")),
            "checked": _parse_date(fm.get("last_checked")),
            "title": fm.get("title", ""),
            "headings": CLAIM_HEADING_RE.findall(text),
        }
    return notes


def guide_pages() -> list[tuple[Path, str]]:
    """``(path, kind)`` for every guide page, in reading order."""
    kinds = {}
    try:
        raw = json.loads(CONFIG_PATH.read_text())
        kinds = {c["slug"]: c.get("kind", "chapter") for c in raw["guide"]["chapters"]}
    except (OSError, json.JSONDecodeError, KeyError):
        pass
    return [(p, kinds.get(p.stem, "chapter")) for p in capcheck.all_chapters()]


# ---------------------------------------------------------------------------
# Topic candidates
# ---------------------------------------------------------------------------

def _normalize(phrase: str) -> str:
    """Fold plurals so "agent swarms" and "agent swarm" count together."""
    return " ".join(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w
                    for w in phrase.split())


def _phrases(text: str) -> dict[str, str]:
    """Two- and three-word phrases in ``text``: ``normalized -> as written``."""
    found: dict[str, str] = {}
    for segment in re.split(r"[^\w\s.+-]+|\n", text.lower()):
        words = [w.rstrip(".") for w in re.findall(r"[a-z][a-z0-9.+-]*[a-z0-9]|[a-z]", segment)]
        for size in (2, 3):
            for i in range(len(words) - size + 1):
                gram = words[i:i + size]
                if gram[0] in STOPWORDS or gram[-1] in STOPWORDS:
                    continue
                if any(len(w) < 2 for w in gram):
                    continue
                phrase = " ".join(gram)
                found.setdefault(_normalize(phrase), phrase)
    return found


def topic_candidates(notes: dict[str, dict], today: date, cfg: dict) -> dict:
    pages = [p for p, _ in guide_pages()]
    guide_text = "\n".join(p.read_text() for p in pages)
    guide_norm = _normalize(re.sub(r"\s+", " ", guide_text.lower()))
    known = set(notes)
    cited: set[str] = set()
    for m in CITATION_RE.finditer(guide_text):
        cited.update(capcheck.cited_slugs(m.group(1), known))

    since = today - timedelta(days=cfg["window_days"])
    in_notes: dict[str, list[str]] = collections.defaultdict(list)
    in_titles: collections.Counter[str] = collections.Counter()
    surface: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    window_notes = 0
    for slug, note in notes.items():
        published = note["published"]
        if not published or not (since < published <= today):
            continue
        window_notes += 1
        title_phrases = _phrases(note["title"])
        all_phrases = dict(_phrases("\n".join(note["headings"])))
        all_phrases.update(title_phrases)
        for key, written in all_phrases.items():
            in_notes[key].append(slug)
            surface[key][written] += 1
        for key in title_phrases:
            in_titles[key] += 1

    ignore = {_normalize(t.lower()) for t in cfg["ignore_terms"]}
    rows = []
    for key, slugs in in_notes.items():
        if len(slugs) < cfg["min_notes"] or in_titles[key] < cfg["min_titles"] or key in ignore:
            continue
        pattern = r"(?<![a-z0-9])" + re.escape(key).replace(r"\ ", r"[\s-]+")
        mentions = len(re.findall(pattern, guide_norm))
        if mentions >= max(3, len(slugs) / cfg["mention_ratio"]):
            continue
        newest = sorted(slugs, key=lambda s: notes[s]["published"], reverse=True)
        rows.append({
            "term": surface[key].most_common(1)[0][0],
            "notes": len(slugs),
            "titles": in_titles[key],
            "guide_mentions": mentions,
            "cited_notes": sum(1 for s in slugs if s in cited),
            "examples": [{"slug": s, "title": notes[s]["title"]} for s in newest[:4]],
        })
    rows.sort(key=lambda r: (-r["notes"], r["term"]))
    return {
        "window_days": cfg["window_days"],
        "window_notes": window_notes,
        "cited_in_window": sum(
            1 for s in cited
            if notes[s]["published"] and since < notes[s]["published"] <= today),
        "candidates": rows[:cfg["max_candidates"]],
        "total_candidates": len(rows),
    }


# ---------------------------------------------------------------------------
# Section freshness
# ---------------------------------------------------------------------------

def _sections(text: str) -> list[tuple[str, str]]:
    """Split a page into ``(## heading, body)``; text before the first is dropped."""
    out: list[tuple[str, list[str]]] = []
    fenced = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        if not fenced and line.startswith("## "):
            out.append((line[3:].strip(), []))
        elif out:
            out[-1][1].append(line)
    return [(heading, "\n".join(body)) for heading, body in out]


def section_freshness(notes: dict[str, dict], today: date, cfg: dict) -> dict:
    known = set(notes)
    inflow_since = today - timedelta(days=cfg["inflow_days"])
    sections, pages = [], []
    for path, kind in guide_pages():
        rel = path.relative_to(REPO_ROOT).as_posix()
        page_slugs: set[str] = set()
        judged = aging_count = undated = 0
        for heading, body in _sections(path.read_text()):
            graded = stale = 0
            slugs: set[str] = set()
            for m in CITATION_RE.finditer(body):
                found = capcheck.cited_slugs(m.group(1), known)
                if not found:
                    continue
                slugs.update(found)
                graded += 1
                stale += m.group(2) == "stale"
            page_slugs |= slugs
            dates = sorted(notes[s]["published"] for s in slugs if notes[s]["published"])
            # The withdrawn-advice log cites old sources on purpose.
            if kind == "log" or graded < cfg["section_min_citations"]:
                continue
            newest = dates[-1] if dates else None
            checked = [notes[s]["checked"] for s in slugs if notes[s]["checked"]]
            undated += newest is None
            stale_share = stale / graded
            reasons = []
            if newest and (today - newest).days > cfg["section_max_age_days"]:
                reasons.append(f"newest source is {(today - newest).days} days old")
            if stale_share >= cfg["section_stale_share"]:
                reasons.append(f"{round(stale_share * 100)}% of citations are [stale]")
            judged += 1
            aging_count += bool(reasons)
            median = date.fromordinal(int(statistics.median(d.toordinal() for d in dates))) if dates else None
            sections.append({
                "page": rel, "heading": heading, "citations": graded, "notes": len(slugs),
                "newest": newest.isoformat() if newest else None,
                "newest_age_days": (today - newest).days if newest else None,
                "last_checked": max(checked).isoformat() if checked else None,
                "median": median.isoformat() if median else None, "stale_share": round(stale_share, 2),
                "aging": bool(reasons), "reasons": reasons,
            })
        page_dates = [notes[s]["published"] for s in page_slugs if notes[s]["published"]]
        pages.append({
            "page": rel, "kind": kind, "sources": len(page_slugs),
            "newest": max(page_dates).isoformat() if page_dates else None,
            "recent_sources": sum(1 for d in page_dates if d > inflow_since),
            "sections_undated": undated, "sections_judged": judged, "sections_aging": aging_count,
        })
    aging = sorted((s for s in sections if s["aging"]),
                   key=lambda s: (-s["stale_share"], -(s["newest_age_days"] or 0)))
    return {
        "max_age_days": cfg["section_max_age_days"],
        "stale_share": cfg["section_stale_share"],
        "inflow_days": cfg["inflow_days"],
        "pages": pages, "aging": aging,
        "sections_judged": len(sections),
        "undated": [s for s in sections if s["newest"] is None],
    }


def build(today: date) -> dict:
    cfg = load_config()
    notes = load_notes()
    return {
        "generated": today.isoformat(),
        "topics": topic_candidates(notes, today, cfg),
        "freshness": section_freshness(notes, today, cfg),
    }


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

def render_freshness(fresh: dict, limit: int = 20) -> list[str]:
    aging = fresh["aging"]
    out = [
        "## Section freshness",
        "",
        f"{len(aging)} of {fresh['sections_judged']} sections are aging: the newest source "
        f"they cite is more than {fresh['max_age_days']} days old, or at least "
        f"{round(fresh['stale_share'] * 100)}% of their citations are graded `[stale]`. "
        "Sections with fewer than three citations are not judged. An aging section is a "
        "prompt to look for newer evidence, not proof that its advice is wrong.",
        "",
    ]
    if fresh["undated"]:
        out.append(f"{len(fresh['undated'])} assessed sections lack publication dates. "
                   "Only their stale-citation share could be evaluated.")
        out.append("")
        for section in fresh["undated"]:
            out.append(f"- `{section['page']}` — {section['heading']} "
                       f"(newest source check: {section['last_checked'] or 'unknown'})")
        out.append("")
    if not aging:
        return out + ["_No aging sections._", ""]
    out += ["| Page | Section | Citations | Newest source | Stale citations |", "|---|---|---|---|---|"]
    for s in aging[:limit]:
        published = f"{s['newest']} ({s['newest_age_days']}d)" if s["newest"] else "unknown"
        out.append(
            f"| `{s['page']}` | {s['heading']} | {s['citations']} | {published} | "
            f"{round(s['stale_share'] * 100)}% |")
    if len(aging) > limit:
        out.append("")
        out.append(f"_{len(aging) - limit} more; run `python3 scripts/coverage_report.py` for all._")
    return out + [""]


def render_topics(topics: dict, limit: int = 15) -> list[str]:
    rows = topics["candidates"]
    out = [
        "## Coverage candidates",
        "",
        f"Phrases that recur in the titles and claim headings of source notes published in "
        f"the last {topics['window_days']} days ({topics['window_notes']} notes, "
        f"{topics['cited_in_window']} of them cited somewhere in the guide) and that the guide "
        "rarely uses. These are leads, not findings: the list includes product names and "
        "topics the guide covers under other words. The Gardener triages it weekly against "
        "`docs/GUIDE-STRUCTURE.md`; a maintainer decides whether a real gap needs a new "
        "section or page. Silence a phrase with `guide.coverage.ignore_terms` in "
        "`hitchhiker.config.json`.",
        "",
    ]
    if not rows:
        return out + ["_No candidates._", ""]
    out += ["| Phrase | Recent notes | Of those, cited | Uses in guide | Newest example |",
            "|---|---|---|---|---|"]
    for r in rows[:limit]:
        example = f"`{r['examples'][0]['slug']}`" if r["examples"] else "—"
        out.append(f"| {r['term']} | {r['notes']} | {r['cited_notes']} | "
                   f"{r['guide_mentions']} | {example} |")
    if topics["total_candidates"] > limit:
        out.append("")
        out.append(f"_{topics['total_candidates'] - limit} more; run "
                   "`python3 scripts/coverage_report.py` for all._")
    return out + [""]


def render_markdown(report: dict, full: bool = True) -> str:
    limit_sections = 10_000 if full else 20
    limit_topics = 10_000 if full else 15
    lines = [f"# Guide coverage and freshness ({report['generated']})", ""]
    lines += render_freshness(report["freshness"], limit_sections)
    lines += render_topics(report["topics"], limit_topics)
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--json", action="store_true", help="emit JSON instead of markdown")
    parser.add_argument("--today", help="ISO date to treat as today (default: today, UTC)")
    args = parser.parse_args(argv)
    today = _parse_date(args.today) if args.today else date.today()
    if today is None:
        print(f"Invalid --today value: {args.today}", file=sys.stderr)
        return 2
    report = build(today)
    print(json.dumps(report, indent=2) if args.json else render_markdown(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
