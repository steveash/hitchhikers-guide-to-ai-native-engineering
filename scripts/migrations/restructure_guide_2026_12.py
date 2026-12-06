#!/usr/bin/env python3
"""One-off migration: restructure the guide from 7 numbered chapters into
13 chapters in four parts, plus tool-reference pages (December 2026).

Why: a meta review on 2026-12-06 found the seven-chapter layout frozen in an
early-2026 picture of the work. It had no home for delegation, multi-agent
work, software factories, evals or cost, and tool-version facts were decaying
inside chapter prose. See docs/GUIDE-STRUCTURE.md for the new layout.

What this script does: it MOVES existing sections. It does not rewrite them.
Sections are addressed by their exact heading text (not line numbers), so the
script can be re-run against a newer ``--ref`` if the old chapters changed
while the restructure branch was open. Every ``##`` section of every old
chapter must be placed or listed in DROPPED, or the script fails.

Usage::

    python3 scripts/migrations/restructure_guide_2026_12.py --ref origin/main --check
    python3 scripts/migrations/restructure_guide_2026_12.py --ref origin/main --write

``--ref`` is the git ref holding the OLD chapters (they are read with
``git show``, so the script still works after the old files are deleted).
This file is kept as the record of what moved where.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GUIDE_DIR = REPO_ROOT / "guide"
TODAY = "2026-12-06"

OLD = {
    "00": "00-principles.md",
    "01": "01-daily-workflows.md",
    "02": "02-harness-engineering.md",
    "03": "03-verification.md",
    "04": "04-context-engineering.md",
    "05": "05-team-adoption.md",
    "06": "06-security-threat-model.md",
}

GRADES = ("settled", "emerging", "anecdotal", "editorial", "stale", "debated", "superseded")
CITATION_RE = re.compile(r"\[source:\s*([^\]]+?)\]\s*\[[a-z-]+\]")


# ---------------------------------------------------------------------------
# Parsing the old chapters
# ---------------------------------------------------------------------------


@dataclass
class Section:
    src: str            # "02"
    level: int          # 2 or 3
    heading: str        # full heading line, e.g. "## CLAUDE.md Structure"
    lead: list[str]     # lines after the heading, before the first child
    children: list["Section"] = field(default_factory=list)
    used: bool = False

    def render(self, *, promote: bool = False, title: str | None = None) -> str:
        """Markdown for this section and the children still attached to it."""
        shift = 1 if promote else 0
        head = self.heading
        if title:
            head = "#" * self.level + " " + title
        lines = [_shift(head, shift)]
        lines += _shift_block(self.lead, shift)
        for c in self.children:
            if c.used:
                continue
            lines.append(_shift(c.heading, shift))
            lines += _shift_block(c.lead, shift)
        return _trim("\n".join(lines))


def _shift(heading: str, shift: int) -> str:
    return heading[shift:] if shift and heading.startswith("##") else heading


def _shift_block(lines: list[str], shift: int) -> list[str]:
    """Promote headings inside a block by ``shift`` levels, skipping code fences."""
    if not shift:
        return list(lines)
    out, fenced = [], False
    for ln in lines:
        if ln.lstrip().startswith("```"):
            fenced = not fenced
        if not fenced and re.match(r"^#{3,6} ", ln):
            ln = ln[shift:]
        out.append(ln)
    return out


def _trim(text: str) -> str:
    """Drop trailing blank lines and a trailing horizontal rule."""
    lines = text.rstrip().splitlines()
    while lines and lines[-1].strip() in ("", "---"):
        lines.pop()
    return "\n".join(lines)


def parse(src: str, text: str) -> tuple[list[str], list[Section]]:
    """Return (preamble lines, ## sections with their ### children)."""
    preamble: list[str] = []
    sections: list[Section] = []
    cur2: Section | None = None
    cur3: Section | None = None
    fenced = False
    for ln in text.splitlines():
        if ln.lstrip().startswith("```"):
            fenced = not fenced
        if not fenced and ln.startswith("## "):
            cur2 = Section(src, 2, ln.rstrip(), [])
            sections.append(cur2)
            cur3 = None
        elif not fenced and ln.startswith("### ") and cur2 is not None:
            cur3 = Section(src, 3, ln.rstrip(), [])
            cur2.children.append(cur3)
        elif cur3 is not None:
            cur3.lead.append(ln)
        elif cur2 is not None:
            cur2.lead.append(ln)
        else:
            preamble.append(ln)
    return preamble, sections


def strip_footer(sections: list[Section]) -> None:
    """Remove the trailing '*Sources for this chapter…*' / '*Last updated…*' block."""
    if not sections:
        return
    last = sections[-1]
    target = last.children[-1].lead if last.children else last.lead
    for i, ln in enumerate(target):
        if ln.startswith("*Sources for this chapter") or ln.startswith("*Sources:"):
            del target[i:]
            return
    for i, ln in enumerate(target):
        if ln.startswith("*Last updated"):
            del target[i:]
            return


# ---------------------------------------------------------------------------
# The new layout
# ---------------------------------------------------------------------------


def S(src: str, heading: str, *, promote: bool = False, title: str | None = None):
    return ("section", src, heading, promote, title)


def T(text: str):
    return ("text", text.strip("\n"))


STUB_NOTE = (
    "> **Status: new chapter, first synthesis pending.** The 2026-12 restructure\n"
    "> created this chapter. Sections below were moved here from the earlier\n"
    "> chapters; the material listed under \"Scope\" has source notes in the corpus\n"
    "> but has not been synthesized yet."
)

# slug → (title, summary blockquote, intro paragraph, [items])
LAYOUT: dict[str, dict] = {}


def chapter(slug: str, title: str, summary: str, items: list, intro: str = "") -> None:
    LAYOUT[slug] = {"title": title, "summary": summary.strip(), "intro": intro.strip(), "items": items}


# ---- Part I: Foundations ---------------------------------------------------

chapter(
    "principles", "Principles",
    """
> The mental models that hold up across tools, models, and workflows.
> These are the foundational ideas underneath every recommendation in this guide.
> If you skip this chapter, the rest of the guide is a bag of tricks.
> If you internalize this chapter, you can derive the rest yourself.
""",
    [
        S("00", "## Verification Over Generation"),
        S("00", "## Specification Quality Is the New Leverage Point"),
        S("00", "## Deterministic Tools for Deterministic Work"),
        S("00", "## Context Is a Budget, Not a Feature"),
        S("00", "## The Comprehension Work Is the Job"),
        S("05", "### The verification ramp", promote=True, title="The Autonomy Ladder"),
        S("00", "## Summary: Five Principles"),
    ],
)

chapter(
    "harness", "The Harness: Instructions, Commands and Skills",
    """
> Your AI agent reads your configuration files before it reads your code.
> The harness — instruction files, commands, skills — is the single
> highest-leverage surface you control. Get it right and the agent starts
> every task already knowing how your project works. Get it wrong and you
> spend every session re-correcting the same mistakes.
""",
    [
        S("02", "## CLAUDE.md Structure"),
        S("02", "## What to Put in CLAUDE.md"),
        S("02", "## What NOT to Put in CLAUDE.md"),
        S("02", "## Repetition for Context Resilience"),
        S("02", "## Process Enforcement via CLAUDE.md"),
        S("02", "## Multi-Tool Configuration"),
        S("02", "## Monorepo Patterns"),
        S("02", "## Custom Commands"),
        S("01", "## Workflow Commands"),
        S("02", "## Skills and External Config"),
        S("02", "## Agent Output Ergonomics"),
        S("02", "## The Harness Shrinks as the Model Grows"),
        S("02", "## Anti-Patterns (With Evidence)"),
        S("02", "## Quick Reference: Harness File Inventory"),
    ],
    intro="""
This chapter covers what the agent is told: instruction files, commands and
skills. What the agent is *prevented* from doing — permissions, hooks and
sandboxes — is in [Guardrails](guardrails.md). How much of the context window
all of this costs is in [Context Engineering](context.md). Facts that depend
on one tool's version live in the tool notes, starting with
[Claude Code](ref-claude-code.md).
""",
)

chapter(
    "context", "Context Engineering",
    """
> The conversation is the smallest thing in the context window.
> In one practitioner's measured snapshot, the chat itself was 4% of the
> total budget. The other 96% was system prompts, tool definitions, memory
> files, and harness boilerplate -- and most of it was loaded before the
> first message was typed. Context engineering is the discipline of
> managing that 96%, then protecting what's left of the 4% from compaction.
""",
    [
        S("04", "## Context as Budget"),
        S("04", "## Specs and Plans as Compressed Context"),
        S("04", "## Session Segmentation"),
        S("04", "## Memory and Persistence"),
        S("04", "## Pre-Session Corpus Loading for Low-Coverage Domains"),
        S("04", "## The Restart Recovery Pattern"),
        S("04", "## Cache Layer Hierarchy"),
        S("04", "## Tool Choice and Context Cost"),
        S("04", "## Per-Query Context Scoping"),
        S("04", "## Concrete Context Engineering Checklist"),
        S("04", "## Summary: The Context Engineering Stack"),
    ],
    intro="""
This chapter is about treating the context window as an operating budget,
not a free resource. Every claim that follows is grounded in practitioner
measurements or first-person failure reports from the post-2025-12 corpus.
Harness-specific behaviour (what one tool keeps across compaction, where its
triggers sit) is in the tool notes: [Claude Code](ref-claude-code.md) and
[other harnesses](ref-other-harnesses.md).
""",
)

chapter(
    "guardrails", "Guardrails: Permissions, Hooks and Sandboxes",
    """
> Instructions ask. Guardrails enforce. Anything the agent must never do
> belongs in a mechanism that does not depend on the agent reading and
> obeying a sentence: a permission rule, a hook, or a sandbox boundary.
> This chapter is about bounding your own agents so that their mistakes
> stay small.
""",
    [
        S("02", "## The Enforcement Hierarchy"),
        S("02", "## The Three-Tier Boundary System"),
        S("02", "## .claude/settings.json — Permission Models"),
        S("02", "## Hooks — Silent Behavior Injection"),
        S("02", "### 3. No Settings.json When You Need One — CRITICAL", promote=True,
          title="Anti-Pattern: No Settings File When You Need One"),
        S("03", "### Dangerous command execution", promote=True,
          title="Failure Mode: Dangerous Command Execution"),
        S("06", "## Bounding Your Own Agents: Least Agency and the Toolchain Attack Surface"),
        S("06", "## The Sandbox Is the Control — Even When Someone Else Runs It"),
    ],
    intro="""
The line between this chapter and [Security](security.md): guardrails protect
you from your own agent's mistakes; security covers adversaries who are trying
to make the agent do the wrong thing. Sandboxing and machine-checkable limits
are also the precondition for the more autonomous ways of working in
[Delegation](delegation.md) and later chapters.
""",
)

# ---- Part II: Ways of working ----------------------------------------------

chapter(
    "interactive-sessions", "Interactive Sessions",
    """
> What a productive attended session looks like, from the first prompt to
> the final commit: how to open it, how to run the loop, and when to throw
> the session away and start a clean one.
""",
    [
        S("01", "## Session Structure"),
        S("01", "## The Single-Agent Loop"),
        S("01", "## When to Restart a Session"),
    ],
    intro="""
This is the first rung of the [autonomy ladder](principles.md#the-autonomy-ladder):
you are present and steering. Work you hand off and walk away from is covered
in [Delegation](delegation.md).
""",
)

chapter(
    "delegation", "Delegation: Background and Long-Running Agents",
    """
> Delegation is deciding what an agent may do while you are not watching,
> and designing the stop conditions and evidence before you leave. The skill
> is decomposition and judgment: what to hand off, what done looks like in
> a form a machine can check, and when to pull the plug.
""",
    [
        T(STUB_NOTE),
        T("""
## Scope

This chapter covers work handed to an agent that runs without you attending
each step:

- deciding what to delegate and what to keep (below)
- goal-driven loops with machine-checkable completion criteria (below; the
  product features that now implement them still need synthesis)
- background and cloud agents that return a pull request plus evidence
- unattended and overnight runs, and what must be in place first
- the "manager of agents" day: dispatch, triage, review, redirect
- stop conditions and circuit breakers (below)
"""),
        S("01", "## When NOT to Delegate"),
        S("01", "## The Ralph Loop"),
        S("03", "## Kill Criteria: When to Stop the Agent"),
        S("02", "### 6. No Circuit Breaker on Retry Loops — CRITICAL", promote=True,
          title="Anti-Pattern: No Circuit Breaker on Retry Loops"),
    ],
)

chapter(
    "multi-agent", "Multi-Agent Work: Subagents, Teams and Swarms",
    """
> Running several agents at once changes the job from pair-programming to
> managing. The patterns that hold up are small and deliberate: one
> orchestrator, isolated workspaces, a durable record of the work, and an
> independent check on each result.
""",
    [
        T(STUB_NOTE),
        T("""
## Scope

- subagents used to isolate context (see also
  [Context Engineering](context.md#sub-agents-as-parallel-context-firewalls))
- small, deliberately designed teams of agents: roles, coordination, merging
- isolated workspaces for parallel work (worktrees, below)
- self-organizing swarms, and why the evidence for them is limited to tasks
  with strong automated tests (not yet synthesized)
- planner/worker/judge hierarchies and durable work ledgers (not yet
  synthesized)
"""),
        S("01", "## Multi-Agent Orchestration"),
        S("02", "## Multi-Agent Coordination Patterns"),
        S("02", "## Two-Plane Orchestration for Multi-Agent Work"),
        S("02", "## Git Worktrees for Parallel Work"),
    ],
)

chapter(
    "software-factories", "Software Factories, Lit and Dark",
    """
> A software factory is the system around the agents, not the agents: a
> queue of specified work, harnessed agent loops, automated checks, a review
> gate, and production signals feeding back in. A "dark" factory ships code
> no human reads. Whether a loop can run dark depends on whether its check
> is cheap, fast, and hard to fake.
""",
    [
        T("> **Status: new chapter, first synthesis pending.** The 2026-12 restructure\n"
          "> created this chapter. It has no synthesized content yet."),
        T("""
## Scope

Nothing in the earlier chapters covered this topic, so no sections were moved
here. The corpus holds the source notes; the first synthesis will cover:

- what a factory consists of: intake queue, agent loops, checks, review gate,
  feedback from production
- lit versus dark: which loops can run with no human reading the output, and
  the back-pressure rule for deciding
- published case studies, with their caveats (most are vendor self-reports)
- known failure modes: comprehension debt, self-grading, pipelines that
  cannot be halted or debugged, work that resists parallelism
- the skeptical position, and what would change the assessment
"""),
    ],
)

# ---- Part III: Assurance ---------------------------------------------------

chapter(
    "verification", "Verification and Review at Scale",
    """
> The bottleneck is no longer generation. It is verification.
> This chapter is about building a verification stack that catches what you
> miss -- because you will miss things. Every practitioner we studied has been
> bitten at least once. The ones who survive have layers.
""",
    [
        S("03", "## The Verification-as-Bottleneck Thesis"),
        S("03", "## The Verification Stack"),
        S("03", "## The Two-Agent Review Pattern"),
        S("01", "### Cross-model audit for shortcut detection", promote=True,
          title="Cross-Model Audit for Shortcut Detection"),
        S("05", "## Code Review When AI Wrote It"),
        S("03", "## Quality Gates Framework"),
        S("03", "## CI as Verification Backstop: Patterns from Practice"),
        S("03", "## Architectural Verification: Separate Reasoning from Computation"),
        S("03", "## Known Verification Failure Modes"),
        S("03", "## Concrete Verification Checklist"),
        S("03", "## Summary: The Verification Stack"),
    ],
    intro="""
Verification asks "is this change correct?". The separate question "is my
agent, harness or AI reviewer any good?" is in [Evals](evals.md), and
adversarial threats are in [Security](security.md).
""",
)

chapter(
    "evals", "Evals: Measuring Agents, Harnesses and Reviewers",
    """
> Verification checks one change. Evals check the thing producing the
> changes: the model, the harness around it, and the AI reviewer you trust
> to catch its mistakes. Public benchmark scores and vendor claims do not
> transfer to your repositories; run the measurement on your own work.
""",
    [
        T(STUB_NOTE),
        T("""
## Scope

- benchmark scores and what they do and do not measure (below)
- measuring whether a harness change helped (below)
- quality signals from production use (below)
- testing vendor efficiency claims (below)
- attributing a failure to the model, the harness or the task (below)
- how much AI code reviewers actually catch, and how to evaluate a reviewer
  on your own incidents and reverts (not yet synthesized)
- re-running evals when the model changes (not yet synthesized)
"""),
        S("03", "## Benchmark Scores Can Measure Retrieval, Not Coding"),
        S("02", "## How Much Does the Harness Actually Move?"),
        S("03", "## Online Quality Signals"),
        S("03", "## Vendor \"Token Savings\" Claims Are Marketing Until You A/B Them"),
        S("06", "### Three-axis attribution when the agent gets it wrong", promote=True,
          title="Three-Axis Attribution When the Agent Gets It Wrong"),
    ],
)

chapter(
    "security", "Security: Adversaries and the Supply Chain",
    """
> AI changes the security calculus on both sides: it makes offensive capability
> cheaper and faster, and it introduces new attack surface inside your own
> toolchain. This chapter is the adversarial counterpart to the Verification
> chapter — not "is the code correct?" but "who is trying to make it wrong, and
> what does a defensible posture look like?"
""",
    [
        S("06", "## Security Threat Model for AI-Native Teams"),
        S("06", "### The MCP supply chain: rug-pull tool redefinition", promote=True,
          title="The MCP Supply Chain: Rug-Pull Tool Redefinition"),
        S("03", "### Prompt injection in workflow inputs", promote=True,
          title="Prompt Injection in Workflow Inputs"),
        S("03", "### Shell execution attack surface", promote=True,
          title="Shell Execution Attack Surface"),
        S("03", "### Secrets in agent memory stores", promote=True,
          title="Secrets in Agent Memory Stores"),
        S("06", "## Browser Agents: Defense in Depth, Not a Solved Problem"),
    ],
    intro="""
Controls that bound your own agents (permissions, hooks, sandboxes) are in
[Guardrails](guardrails.md). This chapter is about adversaries.
""",
)

# ---- Part IV: In an organisation -------------------------------------------

chapter(
    "economics", "Economics: Cost and Measured Impact",
    """
> Two questions decide whether any of this is worth it: what it costs, and
> what you measurably get. Cost is now driven by token volume, not seat
> licenses, and it varies enormously between engineers. Impact is smaller
> than vendor numbers and only visible with a careful measurement design.
""",
    [
        T(STUB_NOTE),
        T("""
## Scope

- spend ceilings for unattended agents (below)
- choosing models per task tier (below)
- allocating access (below)
- measuring impact at the team level (below)
- token economics and spend governance: per-engineer budgets, chargeback,
  what drives volume, cost per outcome (not yet synthesized)
"""),
        S("02", "### 7. No Dollar Ceiling on Unsupervised Agent Spend", promote=True,
          title="Anti-Pattern: No Dollar Ceiling on Unsupervised Agent Spend"),
        S("01", "### Model mixing across orchestration tiers", promote=True,
          title="Model Mixing Across Orchestration Tiers"),
        S("05", "### License allocation: by verification capacity, not by headcount", promote=True,
          title="License Allocation: By Verification Capacity, Not by Headcount"),
        S("05", "## Measuring Impact"),
    ],
)

chapter(
    "teams", "Teams: Rollout, Roles and Comprehension",
    """
> How to go from one person using AI agents to a team doing it consistently.
> The earlier chapters were about getting one engineer's setup right.
> This chapter is about what changes -- and what doesn't -- when you scale that
> to twenty, two hundred, or two thousand. The honest answer: less than vendors
> claim, more than skeptics fear, and almost nothing about it is automatic.
""",
    [
        S("05", "## The Empirical Anchor"),
        S("05", "## Start with the Harness"),
        S("05", "## Verification Before Autonomy"),
        S("05", "## Shared Commands and Rules"),
        S("05", "## Model Deprecation Is a Recurring Governance Event"),
        S("05", "## How AI Changes Who Does the Iteration Work"),
        S("03", "## Comprehension Debt: The Invisible Risk"),
        S("05", "## Forming the Human-Agent Team"),
        S("05", "## Common Objections and Real Answers"),
        S("05", "## Pulling It Together: A Rollout Playbook"),
        S("05", "## Summary: The Three Anchors"),
    ],
    intro="""
Measuring whether adoption is paying off, and what it costs, is in
[Economics](economics.md). Reviewing AI-written code is in
[Verification](verification.md#code-review-when-ai-wrote-it).
""",
)

# ---- Reference pages -------------------------------------------------------

REF_NOTE = (
    "> **Tool notes.** This page holds facts that depend on one tool and its\n"
    "> version. They go out of date faster than the chapters, so each should\n"
    "> carry the version it was observed on and the date it was last checked\n"
    "> against the vendor's documentation. Sections moved here in the 2026-12\n"
    "> restructure have **not** been re-verified yet; treat them as of the date\n"
    "> of their sources."
)

chapter(
    "ref-claude-code", "Tool Notes: Claude Code",
    REF_NOTE,
    [
        S("02", "### The Permission Architecture", promote=True,
          title="The Permission Architecture"),
        S("04", "### What persists in Claude Code", promote=True,
          title="What Persists Across Compaction"),
        S("04", "### Where Claude Code customization lives", promote=True,
          title="Where Customization Lives"),
        S("04", "### The hidden persistence layer: session JSONL files", promote=True,
          title="The Hidden Persistence Layer: Session JSONL Files"),
    ],
)

chapter(
    "ref-other-harnesses", "Tool Notes: Other Harnesses",
    REF_NOTE,
    [
        S("04", "### Know your harness's compaction trigger", promote=True,
          title="Compaction Triggers by Harness"),
        S("04", "## Compaction Quality Varies by Harness"),
    ],
)

chapter(
    "ref-github-agentic-workflows", "Tool Notes: GitHub Agentic Workflows",
    REF_NOTE,
    [
        S("05", "## Multi-Repo Coordination Topologies"),
        S("05", "## Distributing Harness Improvements Across Repos"),
    ],
)

# ## sections of the old chapters that are deliberately not carried over.
DROPPED = {
    ("01", "## Summary: Daily Workflow Patterns"):
        "summary table spanning what are now four chapters; each new chapter gets its own",
}

# Cross-references that named an old chapter or pointed at a section that
# moved. (old text, new text); every old text must occur at least once.
XREFS: list[tuple[str, str]] = [
    ("Chapter 03 carries the full debate.",
     "The [Verification](verification.md) chapter carries the full debate."),
    ("running TDD inside the agent loop is covered in Chapter 03.",
     "running TDD inside the agent loop is covered in [Verification](verification.md)."),
    ("necessary but not sufficient -- use hooks (Ch03) or settings.json",
     "necessary but not sufficient -- use hooks (see [Verification](verification.md), Layer 2) or settings.json"),
    ("shape (Ch04, §The four-phase loop);",
     "shape ([Context Engineering](context.md), §The four-phase loop);"),
    ("a fixed model (Ch04). Naming them",
     "a fixed model ([Context Engineering](context.md)). Naming them"),
    ("in Ch04: continuity instead of isolation.",
     "in [Context Engineering](context.md): continuity instead of isolation."),
    ('Chapter 04, "Specs and Plans as Compressed Context").',
     '[Context Engineering](context.md), "Specs and Plans as Compressed Context").'),
    ("Chapter 04 (Context Engineering) for more rigorous context-budget",
     "[Context Engineering](context.md) for more rigorous context-budget"),
    ("Chapter 02) to create natural pause points.",
     "[Guardrails](guardrails.md)) to create natural pause points."),
    ("(see Chapter 02, §Git Worktrees for", "(see §Git Worktrees for"),
    ("Parallel Work, for the concrete infrastructure and a reference workflow).",
     "Parallel Work below, for the concrete infrastructure and a reference workflow)."),
    ("Coordinator Prompts in Ch01). The fix", "Coordinator Prompts above). The fix"),
    ('Chapter 01, §Multi-Agent Orchestration — "The 15-minute cadence"). In',
     '§Multi-Agent Orchestration above — "The 15-minute cadence"). In'),
    ("[Verification chapter](03-verification.md)", "[Verification chapter](verification.md)"),
    ("(see §CI as Verification Backstop above).",
     "(see §CI as Verification Backstop in [Verification](verification.md))."),
    ("§The find-and-fix loop already reaches",
     "§The find-and-fix loop (in [Security](security.md)) already reaches"),
    ("as §The one number below: a", "as §The one number in [Security](security.md): a"),
    ("(Ch02): long CLAUDE.md files", "([The Harness](harness.md)): long CLAUDE.md files"),
    ("as their primary agent surface (Ch02).",
     "as their primary agent surface ([The Harness](harness.md))."),
    ("allowlist of 60+ Bash command prefixes (Ch02) is the structural",
     "allowlist of 60+ Bash command prefixes ([Guardrails](guardrails.md)) is the structural"),
    ("§Secrets in agent memory stores treats",
     "§Secrets in agent memory stores (in [Security](security.md)) treats"),
    ("hooks, settings.json. Chapter 02", "hooks, settings.json. [The Harness](harness.md)"),
    ("patterns from Chapter 02 (thin redirect,",
     "patterns from [The Harness](harness.md) (thin redirect,"),
    ("Ch03 §Tier human review by", "[Verification](verification.md) §Tier human review by"),
    ("(see Ch02 hierarchy)", "(see the enforcement hierarchy in [Guardrails](guardrails.md))"),
    ("redirect pattern (see Chapter 02) is the cheapest",
     "redirect pattern (see [The Harness](harness.md)) is the cheapest"),
    ("capability-bound (Ch05,", "capability-bound ([Teams](teams.md),"),
    ("problem Ch03 documents for coding-agent benchmarks generally.",
     "problem §Benchmark Scores above documents for coding-agent benchmarks generally."),
    ("The sections above defend against attackers wielding AI against your code. The",
     "The [Security](security.md) chapter defends against attackers wielding AI against your code. The"),
    ("the Ralph Loop (defined below) for long tasks",
     "the Ralph Loop (see [Delegation](delegation.md)) for long tasks"),
    ("the same separate-context principle as the two-agent review pattern above. And the",
     "the same separate-context principle as the two-agent review pattern in [Verification](verification.md). And the"),
    ("the verification ramp earlier in this",
     "the [autonomy ladder](principles.md#the-autonomy-ladder) in the Principles"),
    ("**Months 3-6: Pilot with verification at Rung 1-2.**",
     "**Months 3-6: Pilot with verification at Rung 1-2 of the [autonomy ladder](principles.md#the-autonomy-ladder).**"),
    ("A consecutive-failure circuit breaker (anti-pattern #6) bounds a retry loop",
     "A consecutive-failure circuit breaker (see [Delegation](delegation.md#anti-pattern-no-circuit-breaker-on-retry-loops)) bounds a retry loop"),
]


# ---------------------------------------------------------------------------
# Assembly
# ---------------------------------------------------------------------------


def git_show(ref: str, path: str) -> str:
    return subprocess.check_output(["git", "show", f"{ref}:{path}"], cwd=REPO_ROOT, text=True)


def cited_slugs(text: str, known: set[str]) -> list[str]:
    out: set[str] = set()
    for m in CITATION_RE.finditer(text):
        for part in re.split(r"[,;]", m.group(1)):
            cleaned = re.sub(r"\s*\(.*\)\s*$", "", part.strip())
            cleaned = cleaned.split()[0] if cleaned else ""
            if cleaned in known:
                out.add(cleaned)
    return sorted(out)


def build(ref: str) -> tuple[dict[str, str], list[str]]:
    problems: list[str] = []
    parsed: dict[str, list[Section]] = {}
    index: dict[tuple[str, str], list[Section]] = {}
    for key, fname in OLD.items():
        _pre, sections = parse(key, git_show(ref, f"guide/{fname}"))
        strip_footer(sections)
        parsed[key] = sections
        for s in sections:
            index.setdefault((key, s.heading), []).append(s)
            for c in s.children:
                index.setdefault((key, c.heading), []).append(c)

    # First pass: mark every explicitly placed section as used, so a parent
    # rendered before its extracted child still leaves the child out.
    placed: list[tuple[str, tuple]] = []
    for slug, spec in LAYOUT.items():
        for item in spec["items"]:
            if item[0] != "section":
                continue
            _, src, heading, _promote, _title = item
            hits = index.get((src, heading), [])
            if len(hits) != 1:
                problems.append(f"{slug}: heading {heading!r} in {OLD[src]} matched {len(hits)} sections")
                continue
            if hits[0].used:
                problems.append(f"{slug}: {heading!r} in {OLD[src]} is placed twice")
            hits[0].used = True
            placed.append((slug, item))

    for (src, heading) in DROPPED:
        hits = index.get((src, heading), [])
        if len(hits) != 1:
            problems.append(f"DROPPED: {heading!r} in {OLD[src]} matched {len(hits)} sections")
        else:
            hits[0].used = True

    for key, sections in parsed.items():
        for s in sections:
            if not s.used:
                problems.append(f"UNPLACED: {OLD[key]} :: {s.heading}")

    known = {p.stem for p in (REPO_ROOT / "source-notes").glob("*.md")}
    out: dict[str, str] = {}
    for slug, spec in LAYOUT.items():
        parts = [f"# {spec['title']}", spec["summary"]]
        if spec["intro"]:
            parts.append(spec["intro"])
        body: list[str] = []
        for item in spec["items"]:
            if item[0] == "text":
                body.append(item[1])
                continue
            _, src, heading, promote, title = item
            hits = index.get((src, heading), [])
            if len(hits) != 1:
                continue
            body.append(hits[0].render(promote=promote, title=title))
        text = "\n\n".join(parts) + "\n\n---\n\n" + "\n\n---\n\n".join(body) + "\n"
        slugs = cited_slugs(text, known)
        footer = "\n---\n\n"
        if slugs:
            footer += "*Sources for this chapter:\n" + ",\n".join(slugs) + "*\n\n"
        footer += (f"*Last updated: {TODAY} (restructured from the earlier seven-chapter guide; "
                   "moved sections keep their original text and dates of evidence)*\n")
        out[slug] = text + footer

    for old, new in XREFS:
        n = sum(t.count(old) for t in out.values())
        if n == 0:
            problems.append(f"XREF not found: {old!r}")
        for slug in out:
            out[slug] = out[slug].replace(old, new)

    # Conservation check: every non-blank body line of the old chapters must
    # appear in the new files (headings may have been retitled or promoted).
    new_lines: dict[str, int] = {}
    for t in out.values():
        for ln in t.splitlines():
            new_lines[ln.strip()] = new_lines.get(ln.strip(), 0) + 1
    reverse = {new: old for old, new in XREFS}
    missing = 0
    for key, sections in parsed.items():
        for s in sections:
            if (key, s.heading) in DROPPED:
                continue
            for blk in [s.lead] + [c.lead for c in s.children]:
                fenced = False
                for ln in blk:
                    raw = ln.strip()
                    if raw.startswith("```"):
                        fenced = not fenced
                    if not raw or raw == "---":
                        continue
                    cand = raw
                    if not fenced and re.match(r"^#{3,6} ", raw):
                        continue  # nested heading, possibly promoted
                    if cand in new_lines:
                        continue
                    if any(old in cand for old, _ in XREFS):
                        continue
                    missing += 1
                    if missing <= 15:
                        problems.append(f"LOST LINE from {OLD[key]} :: {s.heading}: {raw[:90]}")
    if missing > 15:
        problems.append(f"... and {missing - 15} more lost lines")
    return out, problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ref", default="origin/main", help="Git ref holding the old chapters.")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true", help="Report sizes and problems; write nothing.")
    g.add_argument("--write", action="store_true", help="Write the new chapter files.")
    args = ap.parse_args(argv)

    out, problems = build(args.ref)
    known = {p.stem for p in (REPO_ROOT / "source-notes").glob("*.md")}
    print(f"{'page':34} {'lines':>6} {'sources':>8}")
    for slug, text in out.items():
        print(f"{slug:34} {len(text.splitlines()):>6} {len(cited_slugs(text, known)):>8}")
    print(f"{'TOTAL':34} {sum(len(t.splitlines()) for t in out.values()):>6}")
    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print("  -", p)
        return 1
    if args.write:
        for slug, text in out.items():
            (GUIDE_DIR / f"{slug}.md").write_text(text)
        print(f"\nWrote {len(out)} files to guide/. Old chapter files are not deleted by this script.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
