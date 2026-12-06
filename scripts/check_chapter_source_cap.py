#!/usr/bin/env python3
"""Per-chapter source cap + chapter-ledger checks.

The cap is *back-pressure*, not a magic number: it forces the guide to keep
only the most important sources per chapter. It is **movable per chapter**,
and every movement is recorded with a justification in that chapter's
ledger (``chapter-ledgers/<slug>.md``). The ledger is the single source
of truth for a chapter's cap — the effective cap is the ``to`` value of the
newest ``CAP`` entry, falling back to ``guide.max_sources_per_chapter`` in
``hitchhiker.config.json`` for a chapter whose ledger has no CAP entry yet.
Because the cap lives in the ledger, it is impossible to change it without
leaving a dated, justified record.

The same ledger records SWAP and PRUNE decisions (citations removed to make
room) so the Gardener can review and, if the Smith got it wrong, revert
them. See ``agents/SMITH.md`` and ``agents/GARDENER.md`` → "Source cap and
the chapter ledger" for the protocol.

Usage::

    # Report every chapter (counts, caps, pending ledger reviews):
    python3 scripts/check_chapter_source_cap.py
    python3 scripts/check_chapter_source_cap.py --json

    # PR gate (used by the Assayer on guide-update PRs). Compares the
    # working tree (PR head) against BASE and enforces the soft-gate rules:
    python3 scripts/check_chapter_source_cap.py --gate origin/main \
        --markdown /tmp/cap-report.md

Report-mode exit codes: 0 = no chapter over its cap, 1 = at least one
chapter over its cap, 2 = usage/config error. Being *at* the cap is fine —
a one-for-one swap keeps a chapter at its cap and must stay possible.

Gate-mode rules (exit 1 on any violation):

1. **No unrecorded growth past the cap.** A chapter may not end the PR over
   its cap *and* with more sources than it had on BASE. Pruning, swapping,
   or leaving an already-over chapter no worse never fails.
2. **Cap moves are bounded and justified.** A cap change of more than
   ``guide.max_cap_change_per_decision`` in one PR fails; so does a change
   whose newest CAP entry is missing its ``Why`` or
   ``Prior decisions consulted`` field.
3. **Removed citations are logged.** Every source slug a PR removes from a
   chapter must be named in a ledger entry added by the same PR.
4. **Ledgers are append-only.** Existing entries may not be edited, except
   the ``- **Review**:`` status line of SWAP/PRUNE entries.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

REPO_ROOT = Path(os.environ.get("HITCHHIKER_REPO_ROOT") or Path(__file__).resolve().parent.parent).resolve()
CONFIG_PATH = REPO_ROOT / "hitchhiker.config.json"
SOURCE_NOTES_DIR = REPO_ROOT / "source-notes"
GUIDE_DIR = REPO_ROOT / "guide"
LEDGER_DIR = REPO_ROOT / "chapter-ledgers"

# Shared by the guide audit, Gardener, Smith and dashboard.
GRADES = ("settled", "emerging", "anecdotal", "editorial", "stale")
CITATION_RE = re.compile(
    r"\[source:\s*([^\]]+?)\]\s*\[(" + "|".join(GRADES) + r")\]"
)

# Ledger entry headings, e.g.
#   ### 2026-12-05 · CAP 30 → 40
#   ### 2026-12-06 · SWAP
#   ### 2026-12-13 · PRUNE
SEP = r"\s*(?:·|—|–|-|\|)\s*"
ENTRY_RE = re.compile(
    r"^###\s+(?P<date>\d{4}-\d{2}-\d{2})" + SEP + r"(?P<kind>CAP|SWAP|PRUNE)\b(?P<rest>.*)$",
    re.M,
)
CAP_RE = re.compile(r"(?P<frm>\d+)\s*(?:→|->)\s*(?P<to>\d+)")
REVIEW_LINE_RE = re.compile(r"^- \*\*Review\*\*:.*$", re.M)
FIELD_RE_TMPL = r"^- \*\*{name}\*\*:[ \t]*(?P<val>\S.*)$"


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------


def load_config() -> dict:
    if not CONFIG_PATH.exists():
        print(f"error: config file missing: {CONFIG_PATH}", file=sys.stderr)
        sys.exit(2)
    try:
        return json.loads(CONFIG_PATH.read_text())
    except json.JSONDecodeError as exc:
        print(f"error: cannot parse {CONFIG_PATH}: {exc}", file=sys.stderr)
        sys.exit(2)


def default_cap(cfg: dict | None = None) -> int:
    """``guide.max_sources_per_chapter`` — cap for chapters with no CAP entry."""
    cfg = cfg if cfg is not None else load_config()
    try:
        cap = cfg["guide"]["max_sources_per_chapter"]
    except (KeyError, TypeError):
        print("error: hitchhiker.config.json is missing guide.max_sources_per_chapter",
              file=sys.stderr)
        sys.exit(2)
    if not isinstance(cap, int) or cap < 1:
        print(f"error: guide.max_sources_per_chapter must be a positive int, got {cap!r}",
              file=sys.stderr)
        sys.exit(2)
    return cap


def max_cap_step(cfg: dict | None = None) -> int:
    cfg = cfg if cfg is not None else load_config()
    return int(cfg.get("guide", {}).get("max_cap_change_per_decision", 5))


# Back-compat alias for older callers.
load_cap = default_cap


# ---------------------------------------------------------------------------
# Citations
# ---------------------------------------------------------------------------


def collect_source_note_names() -> set[str]:
    """Filenames (without ``.md``) of every source note on disk."""
    return {p.stem for p in SOURCE_NOTES_DIR.glob("*.md") if not p.name.startswith(".")}


def cited_slugs(body: str, known_notes: set[str]) -> list[str]:
    slugs = []
    for part in re.split(r"[,;]", body):
        slug = re.sub(r"\s*\(.*\)\s*$", "", part.strip())
        if slug in known_notes:
            slugs.append(slug)
    return slugs


def extract_unique_sources(text: str, known_notes: set[str]) -> set[str]:
    """Return the set of source-note slugs cited anywhere in ``text``.

    A citation looks like ``[source: foo, bar (Claim 5)] [settled]`` or
    ``[source: foo, Claim 2; bar, Claim 5] [emerging]``. We split on commas
    and semicolons, strip trailing parenthetical qualifiers, and keep only
    tokens that match a real source-note filename.
    """
    sources: set[str] = set()
    for match in CITATION_RE.finditer(text):
        sources.update(cited_slugs(match.group(1), known_notes))
    return sources


def count_chapter_sources(chapter: Path, known_notes: set[str]) -> int:
    return len(extract_unique_sources(chapter.read_text(), known_notes))


# ---------------------------------------------------------------------------
# Ledgers
# ---------------------------------------------------------------------------


@dataclass
class LedgerEntry:
    date: str
    kind: str  # CAP | SWAP | PRUNE
    heading: str
    body: str
    cap_from: int | None = None
    cap_to: int | None = None
    fields: dict[str, str] = field(default_factory=dict)

    @property
    def review(self) -> str | None:
        return self.fields.get("Review")

    @property
    def pending_review(self) -> bool:
        return self.kind in ("SWAP", "PRUNE") and (self.review or "").lower().startswith("pending")


def ledger_path_for(chapter_rel: str) -> Path:
    """``guide/harness.md`` → ``chapter-ledgers/harness.md`` (same file name)."""
    return LEDGER_DIR / Path(chapter_rel).name


def chapter_for_ledger(ledger_rel: str) -> str:
    """Inverse of :func:`ledger_path_for` (returns a repo-relative chapter path)."""
    return f"guide/{Path(ledger_rel).name}"


def _field(body: str, name: str) -> str | None:
    m = re.search(FIELD_RE_TMPL.format(name=re.escape(name)), body, re.M)
    return m.group("val").strip() if m else None


def parse_ledger(text: str) -> list[LedgerEntry]:
    entries: list[LedgerEntry] = []
    matches = list(ENTRY_RE.finditer(text))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[m.end():end]
        e = LedgerEntry(date=m.group("date"), kind=m.group("kind"),
                        heading=m.group(0).strip(), body=body)
        if e.kind == "CAP":
            cm = CAP_RE.search(m.group("rest"))
            if cm:
                e.cap_from, e.cap_to = int(cm.group("frm")), int(cm.group("to"))
        for name in ("By", "Why", "Prior decisions consulted", "Removed", "Added", "Review"):
            v = _field(body, name)
            if v is not None:
                e.fields[name] = v
        entries.append(e)
    return entries


def cap_from_ledger_text(text: str | None, fallback: int) -> int:
    if not text:
        return fallback
    caps = [e.cap_to for e in parse_ledger(text) if e.kind == "CAP" and e.cap_to]
    return caps[-1] if caps else fallback


def effective_cap(chapter_rel: str, fallback: int | None = None) -> int:
    fallback = fallback if fallback is not None else default_cap()
    lp = ledger_path_for(chapter_rel)
    return cap_from_ledger_text(lp.read_text() if lp.exists() else None, fallback)


def pending_reviews(chapter_rel: str) -> list[LedgerEntry]:
    lp = ledger_path_for(chapter_rel)
    if not lp.exists():
        return []
    return [e for e in parse_ledger(lp.read_text()) if e.pending_review]


# ---------------------------------------------------------------------------
# Report mode
# ---------------------------------------------------------------------------


def chapter_order(cfg: dict | None = None) -> list[str]:
    """Chapter slugs in reading order, from ``guide.chapters`` in the config."""
    cfg = cfg if cfg is not None else load_config()
    return [c["slug"] for c in cfg.get("guide", {}).get("chapters", [])]


def all_chapters() -> list[Path]:
    """Every guide page except SOURCES.md, in reading order.

    Order comes from ``guide.chapters`` in the config; a page missing from
    the config sorts after the listed ones, alphabetically, so a new file is
    still checked.
    """
    order = {slug: i for i, slug in enumerate(chapter_order())}
    pages = [p for p in GUIDE_DIR.glob("*.md") if p.name != "SOURCES.md"]
    return sorted(pages, key=lambda p: (order.get(p.stem, len(order)), p.name))


def resolve_chapters(args_paths: list[str]) -> list[Path]:
    """CLI args → chapter paths. No args → every chapter except SOURCES.md."""
    if not args_paths:
        return all_chapters()
    resolved: list[Path] = []
    for raw in args_paths:
        path = (REPO_ROOT / raw).resolve() if not Path(raw).is_absolute() else Path(raw).resolve()
        try:
            rel = path.relative_to(REPO_ROOT)
        except ValueError:
            print(f"error: {raw} is outside the repo root", file=sys.stderr)
            sys.exit(2)
        if rel.parts[0] != "guide" or path.suffix != ".md":
            print(f"error: {raw} is not a guide/*.md chapter", file=sys.stderr)
            sys.exit(2)
        if path.name == "SOURCES.md":
            continue  # the source index, never gated
        if not path.exists():
            print(f"error: {raw} does not exist", file=sys.stderr)
            sys.exit(2)
        resolved.append(path)
    return resolved


def build_report(chapters: list[Path]) -> list[dict]:
    fallback = default_cap()
    known = collect_source_note_names()
    report = []
    for chapter in chapters:
        rel = chapter.relative_to(REPO_ROOT).as_posix()
        count = count_chapter_sources(chapter, known)
        cap = effective_cap(rel, fallback)
        report.append({
            "chapter": rel,
            "ledger": ledger_path_for(rel).relative_to(REPO_ROOT).as_posix(),
            "unique_sources": count,
            "cap": cap,
            # ``saturated``: at or over the cap — the next new source needs a
            # swap, a prune, or a justified cap change. ``over_cap``: strictly
            # over — only acceptable if a PR didn't make it worse.
            "saturated": count >= cap,
            "over_cap": count > cap,
            "pending_reviews": len(pending_reviews(rel)),
        })
    return report


# ---------------------------------------------------------------------------
# Gate mode
# ---------------------------------------------------------------------------


def _git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(REPO_ROOT), *args], text=True)


def _show(ref: str, rel: str) -> str | None:
    try:
        return subprocess.check_output(
            ["git", "-C", str(REPO_ROOT), "show", f"{ref}:{rel}"],
            text=True, stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return None


def _normalize_ledger(text: str) -> str:
    """Blank out the parts of a ledger that may change, for append-only checks.

    Those are the Review status lines of SWAP/PRUNE entries, and the
    ``_None yet._`` placeholder a new ledger carries until its first entry.
    """
    text = re.sub(r"(?m)^_None yet\._\s*$\n?", "", text)
    return REVIEW_LINE_RE.sub("- **Review**: *", text).rstrip() + "\n"


def run_gate(base: str) -> tuple[list[dict], list[str]]:
    cfg = load_config()
    fallback = default_cap(cfg)
    step = max_cap_step(cfg)
    known = collect_source_note_names()

    merge_base = _git("merge-base", base, "HEAD").strip()
    changed = _git("diff", "--name-only", f"{merge_base}", "--",
                   "guide/*.md", "chapter-ledgers/*.md").split()
    chapters: set[str] = set()
    for rel in changed:
        if rel.startswith("guide/") and rel != "guide/SOURCES.md":
            chapters.add(rel)
        elif rel.startswith("chapter-ledgers/"):
            chapters.add(chapter_for_ledger(rel))

    rows: list[dict] = []
    violations: list[str] = []
    for ch in sorted(chapters):
        head_path = REPO_ROOT / ch
        head_text = head_path.read_text() if head_path.exists() else ""
        base_text = _show(merge_base, ch) or ""
        ledger_rel = ledger_path_for(ch).relative_to(REPO_ROOT).as_posix()
        head_ledger = (REPO_ROOT / ledger_rel).read_text() if (REPO_ROOT / ledger_rel).exists() else ""
        base_ledger = _show(merge_base, ledger_rel) or ""

        head_src = extract_unique_sources(head_text, known)
        base_src = extract_unique_sources(base_text, known)
        head_cap = cap_from_ledger_text(head_ledger, fallback)
        base_cap = cap_from_ledger_text(base_ledger, fallback)

        # New ledger text = whatever the PR appended after the base ledger.
        nb, nh = _normalize_ledger(base_ledger), _normalize_ledger(head_ledger)
        appended = nh[len(nb):] if nh.startswith(nb) else nh
        new_entries = parse_ledger(appended)

        row = {
            "chapter": ch, "base_sources": len(base_src), "head_sources": len(head_src),
            "base_cap": base_cap, "head_cap": head_cap,
            "added": sorted(head_src - base_src), "removed": sorted(base_src - head_src),
            "new_ledger_entries": [e.heading for e in new_entries],
        }
        rows.append(row)

        if base_ledger and not nh.startswith(nb):
            violations.append(
                f"`{ledger_rel}`: existing ledger entries were edited or removed. Ledgers are "
                f"append-only — only the `- **Review**:` line of SWAP/PRUNE entries may change.")

        if len(head_src) > head_cap and len(head_src) > len(base_src):
            violations.append(
                f"`{ch}`: {len(head_src)} sources exceeds its cap of {head_cap} and the PR grows the "
                f"chapter from {len(base_src)}. Swap out weaker/stale citations (logging SWAP entries) "
                f"or justify a CAP change in `{ledger_rel}`.")

        if head_cap != base_cap:
            if abs(head_cap - base_cap) > step:
                violations.append(
                    f"`{ch}`: cap moved {base_cap} → {head_cap}, more than the "
                    f"{step}-per-decision limit (`guide.max_cap_change_per_decision`). "
                    f"Larger moves need the maintainer.")
            caps = [e for e in new_entries if e.kind == "CAP"]
            if not caps:
                violations.append(f"`{ch}`: cap changed but no new CAP entry was appended to `{ledger_rel}`.")
            else:
                last = caps[-1]
                for need in ("Why", "Prior decisions consulted"):
                    if not last.fields.get(need):
                        violations.append(
                            f"`{ledger_rel}`: CAP entry `{last.heading}` is missing its "
                            f"`- **{need}**:` field.")

        if row["removed"]:
            logged = appended
            unlogged = [s for s in row["removed"] if s not in logged]
            if unlogged:
                violations.append(
                    f"`{ch}`: removed citation(s) {', '.join(f'`{s}`' for s in unlogged)} without a "
                    f"SWAP/PRUNE entry naming them in `{ledger_rel}`.")
    return rows, violations


def render_gate_markdown(base: str, rows: list[dict], violations: list[str]) -> str:
    out = ["## Source-cap gate", "",
           f"Compared against `{base}`. Rules: `scripts/check_chapter_source_cap.py` (gate mode).", ""]
    if not rows:
        out += ["No chapters or chapter ledgers changed in this PR.", ""]
    else:
        out += ["| Chapter | Sources (base → PR) | Cap (base → PR) | Added | Removed | New ledger entries |",
                "|---|---|---|---|---|---|"]
        for r in rows:
            out.append(
                f"| `{r['chapter']}` | {r['base_sources']} → {r['head_sources']} | "
                f"{r['base_cap']} → {r['head_cap']} | {len(r['added'])} | {len(r['removed'])} | "
                f"{'<br>'.join(r['new_ledger_entries']) or '—'} |")
        out.append("")
    if violations:
        out += ["**Result: FAIL**", ""] + [f"- {v}" for v in violations] + [""]
    else:
        out += ["**Result: PASS**", ""]
    return "\n".join(out)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("chapters", nargs="*",
                        help="Chapter paths to report (default: every chapter).")
    parser.add_argument("--json", action="store_true", help="Machine-readable output.")
    parser.add_argument("--gate", metavar="BASE_REF",
                        help="PR gate mode: check the working tree against BASE_REF.")
    parser.add_argument("--markdown", metavar="PATH",
                        help="Gate mode: also write a markdown report to PATH.")
    args = parser.parse_args(argv)

    if args.gate:
        rows, violations = run_gate(args.gate)
        md = render_gate_markdown(args.gate, rows, violations)
        if args.markdown:
            Path(args.markdown).write_text(md)
        if args.json:
            json.dump({"rows": rows, "violations": violations}, sys.stdout, indent=2)
            sys.stdout.write("\n")
        else:
            print(md)
        return 1 if violations else 0

    report = build_report(resolve_chapters(args.chapters))
    if args.json:
        json.dump(report, sys.stdout, indent=2)
        sys.stdout.write("\n")
    else:
        for e in report:
            marker = "OVER" if e["over_cap"] else ("AT CAP" if e["saturated"] else "ok")
            pend = f"  ({e['pending_reviews']} ledger entries pending Gardener review)" if e["pending_reviews"] else ""
            print(f"  {marker:>6}  {e['chapter']}  {e['unique_sources']}/{e['cap']} sources{pend}")
    return 1 if any(e["over_cap"] for e in report) else 0


if __name__ == "__main__":
    sys.exit(main())
