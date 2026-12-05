#!/usr/bin/env python3
"""Quartermaster, step 3: validate the planned backlog actions, then apply them.

The Quartermaster agent (Claude) only *proposes* actions in a JSON plan; it
never runs ``gh``. This script checks every action against the audit from
``backlog_audit.py`` and the guardrails below, applies the ones that pass,
and reports the ones it refused. Same pattern as the contradiction resolver:
the model decides, and deterministic code performs the side effects.

Plan format (``--plan``)::

    {"actions": [
      {"type": "close_duplicate", "issue": 12, "canonical": 9, "reason": "..."},
      {"type": "close_already_mined", "issue": 15, "reason": "..."},
      {"type": "fix_labels", "issue": 20, "add": [], "remove": ["rejected"], "reason": "..."},
      {"type": "set_priority", "issue": 31, "priority": "high", "reason": "..."},
      {"type": "reassess_contradiction", "issue": 40, "reason": "..."},
      {"type": "flag_for_human", "issue": 41, "reason": "..."}
     ],
     "summary": "markdown for the weekly report"}

Guardrails:

* The target issue must be open and present in the audit.
* Never close a contradiction or an issue a person has commented on. Flag
  it for a human instead.
* ``close_duplicate`` requires the issue and its canonical to be in the
  same audit duplicate group, with the canonical still open.
* ``close_already_mined`` requires the issue to be in the audit's
  ``already_mined`` list.
* ``fix_labels`` may only remove labels the audit flagged as conflicting,
  and only add ``needs-human`` or ``priority:*``.
* ``set_priority`` applies to intake issues only.
* ``reassess_contradiction`` applies to contradictions still awaiting
  assessment. It re-adds the ``contradiction`` label, which needs a token
  whose events trigger workflows (PROJECT_PAT).
* Caps per run: 25 closes, 5 reassessments, 60 actions in total.
* Reopening closed issues is not an action. ``wrongly_closed`` is report-only.

Each applied action posts a comment on its issue starting
"🧹 **Quartermaster**".
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

MAX_CLOSES = 25
MAX_REASSESS = 5
MAX_ACTIONS = 60
PRIORITIES = ("high", "medium", "low")
ADD_ALLOWED = {"needs-human"} | {f"priority:{p}" for p in PRIORITIES}
PREFIX = "🧹 **Quartermaster**"


def gh(repo: str, *args: str, dry: bool) -> None:
    cmd = ["gh", *args, "--repo", repo]
    if dry:
        print("    DRY:", " ".join(cmd))
        return
    subprocess.run(cmd, check=True, capture_output=True, text=True)


def ensure_label(repo: str, name: str, dry: bool) -> None:
    if dry:
        return
    subprocess.run(["gh", "label", "create", name, "--repo", repo, "--color", "d93f0b",
                    "--description", "Automation can't resolve this; a maintainer needs to look"],
                   capture_output=True, text=True)


def validate(a: dict, audit: dict, counters: dict) -> str | None:
    """Return a refusal reason, or None if the action is allowed."""
    t, n = a.get("type"), a.get("issue")
    reason = (a.get("reason") or "").strip()
    if not reason:
        return "missing reason"
    issue = audit["issues"].get(str(n))
    if issue is None:
        return f"#{n} is not an open issue in the audit"
    groups = [set(g["issues"]) for g in audit["duplicate_groups"]]
    conflicts = {c["issue"]: set(c.get("suggested_remove", [])) for c in audit["label_conflicts"]}

    if t in ("close_duplicate", "close_already_mined"):
        if issue["is_contradiction"]:
            return "contradictions are never closed by the Quartermaster (flag_for_human instead)"
        if issue["human_comments"]:
            return "a person commented on this issue (flag_for_human instead)"
        if counters["closes"] >= MAX_CLOSES:
            return f"close cap ({MAX_CLOSES}) reached"
        if t == "close_duplicate":
            c = a.get("canonical")
            if str(c) not in audit["issues"]:
                return f"canonical #{c} is not open"
            if c == n or not any({n, c} <= g for g in groups):
                return f"#{n} and #{c} are not in the same audit duplicate group"
        else:
            if n not in {m["issue"] for m in audit["already_mined"]}:
                return f"#{n} is not in the audit's already_mined list"
    elif t == "fix_labels":
        add, rem = set(a.get("add", [])), set(a.get("remove", []))
        if not add and not rem:
            return "no labels to change"
        if add - ADD_ALLOWED:
            return f"may only add {sorted(ADD_ALLOWED)}"
        bad = rem - conflicts.get(n, set()) - {f"priority:{p}" for p in PRIORITIES}
        if bad:
            return f"removing {sorted(bad)} isn't backed by an audit label conflict"
    elif t == "set_priority":
        if a.get("priority") not in PRIORITIES:
            return "priority must be high, medium or low"
        if not issue["bucket"].startswith("intake"):
            return "priority applies to intake issues only"
    elif t == "reassess_contradiction":
        if issue["bucket"] != "contradiction: awaiting assessment":
            return "only contradictions awaiting assessment can be re-assessed"
        if counters["reassess"] >= MAX_REASSESS:
            return f"reassessment cap ({MAX_REASSESS}) reached"
    elif t == "flag_for_human":
        if "needs-human" in issue["labels"]:
            return "already flagged"
    else:
        return f"unknown action type {t!r}"
    return None


def apply(a: dict, audit: dict, repo: str, dry: bool, counters: dict) -> None:
    t, n, why = a["type"], str(a["issue"]), a["reason"].strip()
    labels = audit["issues"][n]["labels"]
    if t == "close_duplicate":
        c = a["canonical"]
        gh(repo, "issue", "close", n, "--reason", "not planned", "--comment",
           f"{PREFIX}: closing as a duplicate of #{c}. {why}", dry=dry)
        counters["closes"] += 1
    elif t == "close_already_mined":
        note = next(m["note"] for m in audit["already_mined"] if str(m["issue"]) == n)
        gh(repo, "issue", "close", n, "--reason", "completed", "--comment",
           f"{PREFIX}: this source is already in the corpus as `{note}`. {why}", dry=dry)
        counters["closes"] += 1
    elif t == "fix_labels":
        args = ["issue", "edit", n]
        for l in a.get("add", []):
            if l == "needs-human":
                ensure_label(repo, l, dry)
            args += ["--add-label", l]
        for l in a.get("remove", []):
            args += ["--remove-label", l]
        gh(repo, *args, dry=dry)
        gh(repo, "issue", "comment", n, "--body",
           f"{PREFIX}: labels fixed (+{a.get('add', [])} −{a.get('remove', [])}). {why}", dry=dry)
    elif t == "set_priority":
        p = f"priority:{a['priority']}"
        args = ["issue", "edit", n, "--add-label", p]
        for old in labels:
            if old.startswith("priority:") and old != p:
                args += ["--remove-label", old]
        gh(repo, *args, dry=dry)
        gh(repo, "issue", "comment", n, "--body", f"{PREFIX}: priority set to `{p}`. {why}", dry=dry)
    elif t == "reassess_contradiction":
        gh(repo, "issue", "edit", n, "--remove-label", "contradiction", dry=dry)
        gh(repo, "issue", "edit", n, "--add-label", "contradiction", dry=dry)
        gh(repo, "issue", "comment", n, "--body",
           f"{PREFIX}: re-triggered the Assayer's contradiction assessment. {why}", dry=dry)
        counters["reassess"] += 1
    elif t == "flag_for_human":
        ensure_label(repo, "needs-human", dry)
        gh(repo, "issue", "edit", n, "--add-label", "needs-human", dry=dry)
        gh(repo, "issue", "comment", n, "--body", f"{PREFIX}: needs a maintainer. {why}", dry=dry)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--audit", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--report", help="Write a markdown report of applied/refused actions here.")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    audit = json.loads(Path(args.audit).read_text())
    try:
        plan = json.loads(Path(args.plan).read_text())
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        print(f"No usable plan ({exc}); nothing applied.")
        plan = {"actions": [], "summary": "_The Quartermaster produced no usable plan this run._"}

    counters = {"closes": 0, "reassess": 0}
    applied, refused = [], []
    for a in (plan.get("actions") or [])[:MAX_ACTIONS]:
        why = validate(a, audit, counters)
        if why:
            refused.append((a, why))
            print(f"  REFUSED {a.get('type')} #{a.get('issue')}: {why}")
            continue
        try:
            apply(a, audit, args.repo, args.dry_run, counters)
            applied.append(a)
            print(f"  applied {a['type']} #{a['issue']}")
        except subprocess.CalledProcessError as exc:
            refused.append((a, f"gh failed: {(exc.stderr or '').strip()[:200]}"))
    extra = len(plan.get("actions") or []) - MAX_ACTIONS
    if extra > 0:
        refused.append(({"type": "…", "issue": "…"}, f"{extra} action(s) over the {MAX_ACTIONS}-action cap"))

    lines = [plan.get("summary", "").strip(), "",
             f"**Applied {len(applied)} action(s)**{' (dry run)' if args.dry_run else ''}:", ""]
    lines += [f"- `{a['type']}` #{a['issue']}"
              + (f" → #{a['canonical']}" if a.get("canonical") else "")
              + (f" ({a['priority']})" if a.get("priority") else "")
              + f": {a['reason']}" for a in applied] or ["- none"]
    if refused:
        lines += ["", f"**Refused by guardrails ({len(refused)})**:", ""]
        lines += [f"- `{a.get('type')}` #{a.get('issue')}: {why}" for a, why in refused]
    report = "\n".join(lines) + "\n"
    if args.report:
        Path(args.report).write_text(report)
    print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
