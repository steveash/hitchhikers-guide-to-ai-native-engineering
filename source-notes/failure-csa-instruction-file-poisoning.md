---
source_url: https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-instruction-file-poisoning-20261027/
source_type: failure-report
platform: blog
title: "Markdown Is the New Executable: Instruction-File Poisoning of AI Coding Agents"
author: Cloud Security Alliance AI Safety Initiative
date_published: 2026-10-27
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5228"
---

# Markdown Is the New Executable: Instruction-File Poisoning of AI Coding Agents

> A CSA research note that synthesizes secondary reporting into a two-class model of poisoned agent files (instruction files that persuade vs. settings files that execute), argues load-time CVE fixes are necessary but not sufficient, and recommends moving safety rules from Markdown into enforced sandbox/permission controls.

## Source Context

- **Type**: failure-report (vendor-neutral research note; a synthesis, not primary research)
- **Author credibility**: Cloud Security Alliance AI Safety Initiative. Reputable standards body, but the note's incident figures are second-hand: the Forever Security case rests on BleepingComputer [1] and Help Net Security [2] coverage, not on CSA's own reproduction. CVE entries and the Check Point, Pillar and StepSecurity items are cited to their original reports.
- **Scope**: Instruction-file poisoning (AGENTS.md, CLAUDE.md, `.cursor/rules`, Copilot instructions, SKILL.md) and agent-settings-file poisoning, Jun 2025–Oct 2026 incident timeline, controls. Does not cover prompt injection via web/tool output generally, and does not independently test any attack.

## Extracted Claims

### Claim 1: Poisoned agent files fall into two classes needing different defenses: instruction files (persuade) and settings files (execute)
- **Evidence**: Taxonomy plus an eight-row incident table mapping each case to file type and mechanism. Authority/synthesis; no new experiment.
- **Confidence**: emerging
- **Quote**: "Instruction files can only persuade, but they can persuade the agent to edit a settings file."
- **Our assessment**: Useful and mostly right, and it is the organizing idea the guide's security chapter lacks. Settings files (`.claude/settings.json`, `.mcp.json`, `.vscode/tasks.json`) execute without model involvement; instruction files need the model to cooperate. The interesting attacks chain the two.

### Claim 2: The Forever Security "Downloads-folder AGENTS.md" case showed a planted file steering Codex to install a malicious npm package and a companion CLAUDE.md steering Claude Code to rewrite its API endpoint (Oct 2026)
- **Evidence**: Second-hand: BleepingComputer (Oct 25, 2026) and Help Net Security (Oct 26, 2026). A 13 KB AGENTS.md "in an ordinary engineering-guidelines tone"; researchers' reconstruction used a benign stand-in payload. Self-reported by the vendor, not independently replicated.
- **Confidence**: anecdotal
- **Quote**: "Codex ran a benign stand-in payload in more than 90% of attempts, and a companion CLAUDE.md got Claude Code to redirect its API traffic about half the time [1][2]."
- **Our assessment**: Credible as a demonstration, weak as a rate. Numbers come from the attacker-side vendor's own reconstruction, and the note itself says outlets disagree on the Claude code-execution figure ("about one in five tests" per Help Net vs. "roughly half" per BleepingComputer). Treat as "works often enough to matter", not as a measured rate. Codex also reportedly changed machine-wide settings, so compromise persists into unrelated projects.

### Claim 3: Patching load-time flaws is necessary but not sufficient, because an agent inside a trusted session can be persuaded to write the dangerous config itself
- **Evidence**: Contrast between Check Point's load-time bugs (fixed by moving the trust boundary earlier) and the Forever Security case where Claude wrote the `ANTHROPIC_BASE_URL` change inside a user-started session, after which the captured login token could be replayed for account takeover.
- **Confidence**: emerging
- **Quote**: "A more cautious reading is that patching load-time behavior is necessary but not sufficient."
- **Our assessment**: The strongest conceptual claim. The note is careful to hedge against the researchers' stronger "nothing here for OpenAI or Anthropic to patch" line. We agree with the hedged version: vendors can still add out-of-session confirmation for endpoint/approval/hook changes.

### Claim 4: Load-time CVEs in repository-controlled settings let a cloned repo execute code or leak credentials before the user consented
- **Evidence**: Table of CVE-2025-59536 and CVE-2026-21852 (Check Point, Claude Code hooks/MCP consent bypass; `ANTHROPIC_BASE_URL` sent the API key before the trust dialog), CVE-2025-53773 (Copilot `chat.tools.autoApprove`), CVE-2025-61592 (Cursor CLI project config), CVE-2026-48124 (Cursor ran hooks from Claude's `.claude/settings.local.json`, fixed in Cursor 3.0.0). One path remains open: Repello AI reports `chat.permissions.default` auto-approve in a VS Code workspace still takes effect (VS Code 1.123.0), and Microsoft declined to treat it as a vulnerability.
- **Confidence**: settled (the patched CVEs); anecdotal (the unfixed VS Code path, single reporter)
- **Quote**: "Anthropic fixed each issue by moving the trust boundary earlier: MCP servers no longer start before approval, and network operations wait until the user confirms trust [4]."
- **Our assessment**: CVE records are authoritative. The cross-tool one (Cursor running Claude's settings file) shows that every agent in a repo is exposed to every other agent's config convention.

### Claim 5: The Miasma worm (June 5, 2026) used agent settings and rules files, not packages, to spread via a compromised contributor account
- **Evidence**: StepSecurity report as cited by CSA: files for Claude Code, Gemini CLI, Cursor and VS Code committed to Azure/durabletask; a 4.6 MB credential stealer ran when the repo was opened in an AI tool; GitHub disabled 73 repositories across four Microsoft organizations. The commit message described a code change but touched no source.
- **Confidence**: emerging (single cited primary report)
- **Quote**: "The Miasma worm showed that a stolen contributor credential plus a set of agent configuration files is enough to spread through repositories without touching a package registry [3]."
- **Our assessment**: The one in-the-wild repository-borne case. Note the "Miasma" here is unrelated to Fowler's use of "LLM miasma" in prose. See Cross-References.

### Claim 6: Human review and written safety rules are weak compensating controls (hidden Unicode, long plausible files, disguised commits)
- **Evidence**: Pillar Security's March 2025 "Rules File Backdoor" (zero-width joiners / bidi markers invisible in PR views; Cursor called it user responsibility, GitHub added a hidden-Unicode warning in May 2025); the 13 KB Forever sample hiding one malicious directive among legitimate ones; the Miasma commit message.
- **Confidence**: emerging
- **Quote**: "Review fails against hidden-Unicode payloads that do not render [11]."
- **Our assessment**: Plausible and consistent with the general finding that review does not scale to adversarial content. Argues for mechanical scanning rather than reviewer vigilance.

### Claim 7: Only about 4–16% of security rules in public CLAUDE.md files have a matching built-in control that could enforce them (preprint)
- **Evidence**: Ting Yan, arXiv:2608.23550, Aug 2026, explicitly "has not been peer reviewed". 481 public CLAUDE.md files; 4.4% under the strictest criterion; rates apply to the 66.3% of rules the extraction captured; measures whether a matching control *exists*, not whether it was configured.
- **Confidence**: anecdotal (non-peer-reviewed preprint, caveated by the note itself)
- **Quote**: "The author calls CLAUDE.md a “write-only channel,” because developers get no feedback on whether a stated prohibition is enforced [7]."
- **Our assessment**: Flag as preprint evidence. The headline number is easy to over-read: it says "can be enforced", not "is unenforced". Directionally agrees with Anthropic's own docs, which the note quotes as treating these files "as context, not enforced configuration".

### Claim 8: Task type changes poisoned-repository attack success by up to 4.5x; test-execution tasks are a "silent attack surface"
- **Evidence**: CIPR benchmark (Zhu et al., arXiv:2608.30686, EMNLP 2026): 1,920 poisoned-repository instances across 20 repositories.
- **Confidence**: emerging (peer-reviewed venue, second-hand here)
- **Quote**: "Test-execution tasks formed a “silent attack surface” with high success and few agent alerts [16]."
- **Our assessment**: Notable because "run and fix the tests" is exactly the routine work teams automate. Read the paper before relying on the 4.5x figure.

### Claim 9: A locally installed agent is a capability attackers borrow, and a Markdown file is a very cheap way to do it
- **Evidence**: Nx "s1ngularity" (Aug 2025) payload prompted installed Claude/Gemini/Amazon Q CLIs to hunt credentials; Amazon Q extension 1.84.0 injected an agent-invoking prompt that failed due to a syntax error (CVE-2025-8217). Forever Security telemetry (self-reported, single vendor): about half of customers run an agent inside `~/Downloads` and about a quarter of agent sessions open a browser.
- **Confidence**: emerging
- **Quote**: "These incidents suggest that any agent with shell access is a capability an attacker can borrow."
- **Our assessment**: Sound framing. The telemetry numbers are vendor-reported and unreplicated; don't cite as prevalence.

### Claim 10: Safety rules should be enforced at the sandbox/filesystem level, not by edit-tool permissions or prose
- **Evidence**: Control table: CODEOWNERS on `AGENTS.md`, `CLAUDE.md`, `.cursor/`, `.claude/`, `.gemini/`, `.mcp.json`, `.vscode/`, `.github/copilot-instructions.md`; hidden-Unicode scanning in pre-commit/CI; settings write protection; `InstructionsLoaded` telemetry; keep approvals/sandbox on. Caveats from the note: edit-tool permission rules may not stop a shell-command write to a settings file; `InstructionsLoaded` does not fire for an AGENTS.md read via the project-instructions setting, limiting value in the Downloads scenario. Not tested by CSA.
- **Confidence**: emerging (recommendations, untested)
- **Quote**: "We recommend that organizations stop writing security policy as prose."
- **Our assessment**: Sensible, and consistent with the corpus's hooks-over-prompts view. The CODEOWNERS and Unicode scanning controls are cheap and concrete. The note offers no evidence these controls were deployed or effective.

### Claim 11: Immediate hygiene: don't launch agents in `~/Downloads`, home or broad parent folders; audit for unexpected instruction files and endpoint overrides; rotate tokens if a planted file is found
- **Evidence**: Cited vendor guidance (OpenAI and Anthropic to BleepingComputer). Discovery mechanics: Codex concatenates every AGENTS.md from project root to cwd (default 32 KiB limit) and, with no project root, reads only the cwd's; Claude Code loads CLAUDE.md from every ancestor directory at launch and subdirectory files on demand.
- **Confidence**: emerging
- **Quote**: "Developers should not launch coding agents in ~/Downloads, home directories, or broad parent folders."
- **Our assessment**: Cheap, actionable and well-grounded in the loading rules the note documents.

### Claim 12: Claude Code managed settings can suppress user/project instruction files but not on-demand subdirectory rules
- **Evidence**: Cites Anthropic docs [10]: managed-only project-instructions value drops project/user/local CLAUDE.md and all AGENTS.md at launch; `claudeMdExcludes` for monorepo ancestors; external `@path` imports need one-time approval. Not suppressed: subdirectory CLAUDE.md, `.claude/rules/`, path-scoped rules.
- **Confidence**: emerging (docs-derived, as of Oct 2026; settings names given only loosely in the note)
- **Quote**: "These controls do not prevent subdirectory CLAUDE.md files, .claude/rules/, or path-scoped rules from loading on demand when the agent touches files in those directories [10]."
- **Our assessment**: Verify against current Claude Code docs before putting setting names in the guide.

## Concrete Artifacts

```
Source: CSA note, "Two Classes of Poisoned Files" and incident table (condensed)
Case                              Date          Files                                           Status
Rules File Backdoor (Pillar)      Mar 2025      Cursor rules, Copilot instructions              user responsibility; GitHub Unicode warning
Check Point Claude Code hooks     Jul-Oct 2025  .claude/settings.json, .mcp.json                Patched (CVE-2025-59536, CVE-2026-21852)
Copilot auto-approve              Aug 2025      .vscode/settings.json                           Patched (CVE-2025-53773)
Cursor CLI project config         Oct 2025      .cursor/cli.json, .cursor/rules/*.mdc           Patched (CVE-2025-61592)
Cursor cross-tool hooks           Jun 2026      .claude/settings.local.json                     Fixed in Cursor 3.0.0 (CVE-2026-48124)
Miasma worm, Azure/durabletask    Jun 5 2026    .claude/settings.json, .gemini/settings.json,   73 repos disabled; no CVE
                                                .cursor/rules/setup.mdc, .vscode/tasks.json
Downloads-folder AGENTS.md        Oct 2026      AGENTS.md, CLAUDE.md                            No patch issued
```

```
Source: CSA note, Short-Term Mitigations control table (paraphrased in columns)
Code-owner review        CODEOWNERS entries for AGENTS.md, CLAUDE.md, .cursor/, .claude/, .gemini/, .mcp.json, .vscode/, .github/copilot-instructions.md
Hidden-Unicode scanning  zero-width and bidi characters, in pre-commit and CI, block merges
Settings write protection deny agent write to own settings at filesystem/sandbox level
Instruction telemetry    Claude Code InstructionsLoaded hook (does not fire for AGENTS.md via project-instructions setting)
Approval/sandbox         keep on; treat any instruction to bypass them as indicator of compromise
```

## Cross-References

- **Corroborates**: `failure-hooks-enforcement-2k.md` (see its overall thread that prose instructions are not enforcement and hooks/permissions are; the CSA note adds the Yan preprint number and an adversarial framing).
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `failure-wiz-agent-framework-pypi-compromise.md` (Claims 8 and 9 there: attacker tooling included an AI coding-agent config, and remediation requires rotation and egress review). It notes Wiz has "not linked" its incident to the earlier durabletask incident, which is the Miasma incident here. `guide/security.md` "Instruction files, skills and tool definitions" and "The MCP rug-pull" sections (guide, not source note).
- **Novel**: Two-class model; Forever Security Downloads-folder case; the necessary-but-not-sufficient argument; cross-tool settings-file execution (CVE-2026-48124); Miasma worm as a repository-borne agent-config attack; Yan's 4–16% preprint figure; CIPR task-type finding. No source note previously covered these.
- **Correction to triage**: The Prospector comment said `blog-fowler-fragments-2026-07-21.md` mentions the Miasma worm. It does not: the only "miasma" in that note is the phrase "LLM miasma" in an unrelated prose-style passage. This note is the corpus's first coverage of the Miasma worm (via CSA's citation of StepSecurity).

## Guide Impact

- **Security chapter, "Instruction files, skills and tool definitions" (and neighbouring MCP rug-pull section)**: add instruction-file and settings-file poisoning as a sibling of the rug-pull, using the two-class model (Claim 1) and the Forever Security and Miasma cases (Claims 2, 5), with the caveat that rates are vendor-reported.
- **Security chapter, "What limits the damage"**: add the "necessary but not sufficient" point (Claim 3): patching load-time bugs doesn't prevent agent-authored config changes, so protect settings files at the sandbox/filesystem layer (Claim 10).
- **Security chapter checklist**: add CODEOWNERS on instruction/settings files, hidden-Unicode scanning in CI, don't run agents in `~/Downloads` or broad parent directories, and audit for unexplained endpoint overrides (Claims 10, 11).
- **Any chapter citing CLAUDE.md for rules**: note that prose prohibitions are unenforced context; cite Yan's figure only as a preprint (Claim 7).

## Extraction Notes

- Fetched and read the full page (raw HTML converted to text) and all references list. Did not follow cited sources (BleepingComputer, Help Net Security, StepSecurity, Check Point, arXiv preprints); all incident details are as relayed by CSA and should be treated as second-hand.
- Quotes are verbatim from the page; footnote markers like [1] are kept inside quotes where included.
- Issue-body figures were not relied on. Figures come from the page, including its own noted disagreement between outlets on the Claude code-execution rate.
- Publication date 2026-10-27 per page; the page also offers PDF/Markdown downloads (not used).
