# Security: Adversaries and the Supply Chain

> AI changes the security calculus on both sides: it makes offensive capability
> cheaper and faster, and it introduces new attack surface inside your own
> toolchain. This chapter is the adversarial counterpart to the Verification
> chapter — not "is the code correct?" but "who is trying to make it wrong, and
> what does a defensible posture look like?"

Controls that bound your own agents (permissions, hooks, sandboxes) are in
[Guardrails](guardrails.md). This chapter is about adversaries.

---

## Security Threat Model for AI-Native Teams

The verification stack in the [Verification chapter](verification.md) defends
against agent mistakes against your codebase. There is a parallel threat model
that defends against attackers using agents against your codebase. Two first-party sources from inside the
model and tooling vendors converged on it in early 2026.

### The 24-month offensive AI escalation window

Anthropic's security team, citing internal research from Project Glasswing
and Claude Mythos Preview, makes an explicit timeline claim:

> "Within the next 24 months, vast numbers of bugs that sat unnoticed in code,
> possibly for years, will be found by AI models and chained into working
> exploits."
> [source: blog-anthropic-ai-accelerated-offense, Claim 1] [stale]

The operative word is *chained*. The companion claim — that "publicly
available models can find serious vulnerabilities that traditional reviews
have missed for long periods" — means the threat model can no longer assume
"only nation-state actors have these capabilities."
[source: blog-anthropic-ai-accelerated-offense, Claim 2] [anecdotal]

As of May 2026, the UK AI Security Institute's independent evaluation
places publicly-available GPT-5.5 at 71.4% on its Expert-level cyber CTF
benchmark — statistically indistinguishable from Claude Mythos Preview
(68.6%) — and the second model ever to complete AISI's 32-step corporate
network attack simulation autonomously.
[source: blog-simonwillison-aisi-gpt55-cyber, Claims 1, 2, 3] [emerging]
Teams that deferred AI-assisted security review because capable models were
research-access-only can no longer use that deferral.
[source: blog-simonwillison-aisi-gpt55-cyber, Claim 1] [emerging]

For AI-native engineering teams, this is the asymmetry: you ship more code
per developer, your attack surface grows in proportion, and the cost for an
attacker to find chainable bugs in that surface is collapsing toward zero on
the same curve that is making your team faster.

**Rule**: If you have not yet adopted AI-assisted security scanning of your
own code before it ships, the first-mover advantage is closing. Run the same
class of tools an attacker would on your own code first, on every PR, before
the 24-month window closes.
[source: blog-anthropic-ai-accelerated-offense, Claim 6] [anecdotal]

### Three defensive actions that offset the asymmetry

The Anthropic post ranks seven recommendations; three are immediately
actionable for an AI-native engineering team and have a corroborating
production deployment in our corpus:

1. **AI security scan before shipping.** Anthropic frames this as the single
   highest-ROI action: "If you implement one thing from this section,
   implement this: scan your code for vulnerabilities using AI before it
   ships."
   [source: blog-anthropic-ai-accelerated-offense, Claim 6] [anecdotal]
   Cursor's production deployment runs four security agents on a shared MCP
   substrate; the new-PR review agent alone runs on 3,000+ internal PRs per
   week and surfaces 200+ vulnerabilities per week.
   [source: blog-cursor-security-agents, Claims 1, 9] [anecdotal]
   Mozilla provides the third, vendor-independent data point: Firefox 150
   shipped fixes for 271 vulnerabilities surfaced by an early Claude Mythos
   Preview run on the codebase, against 22 found by Opus 4.6 in Firefox 148 —
   a ~12× model-generation jump on the same heavily-audited browser.
   [source: blog-simonwillison-bobby-holley, Claim 1] [emerging]

   Budget for the finding-volume shock before enabling the scan. Firefox CTO
   Bobby Holley named the organizational impact directly:
   > "You may need to reprioritize everything else to bring relentless and
   > single-minded focus to the task, but there is light at the end of the
   > tunnel."
   > [source: blog-simonwillison-bobby-holley, Claim 7]
   Mozilla — one of the most security-mature organizations in open source —
   could not absorb 271 vulnerabilities without significant operational
   disruption.
   [source: blog-simonwillison-bobby-holley, Claim 7] [anecdotal]

2. **AI model at the front of the alert queue, for 100% alert coverage.**
   Human-only SOCs sample alerts under fatigue. An AI triage agent that
   processes every alert at low depth ensures none goes uninvestigated.
   [source: blog-anthropic-ai-accelerated-offense, Claim 7] [stale]
   Anthropic's own production deployment of this pattern — CLUE (Claude
   Looks Up Evidence), built by their Detection Platform Engineering team —
   reduced the false positive rate on triaged alerts from approximately 33%
   to 7% and processed 12,000 automated queries in 30 days, recovering an
   estimated 1,870 analyst-hours.
   [source: blog-anthropic-bow-cybersecurity-clue, Claims 4, 5] [emerging]
   CLUE Triage enriches each alert with cross-system context (Slack
   messages, internal docs, code, data warehouse) before assigning a
   confidence-scored disposition; analysts review the low-confidence cases.
   [source: blog-anthropic-bow-cybersecurity-clue, Claim 2] [emerging]

   **Caveat**: The CLUE team explicitly notes "accuracy is harder to quantify
   than speed" — false positive reduction is measured, but the false negative
   rate (real threats dismissed by automated triage) is not. Define a false
   negative measurement strategy before deploying AI triage in security
   contexts.
   [source: blog-anthropic-bow-cybersecurity-clue, Claim 4] [emerging]

3. **Specialization over general-purpose review.** The DeepSource benchmark
   measured Claude Code at 48.78% recall on the OpenSSF CVE dataset for
   security review of full diffs (see §CI as Verification Backstop in [Verification](verification.md)).
   Cursor's response is a dedicated security review agent prompt-tuned to
   specific threat models, gating CI independently from general code-quality
   review. The shared principle: a security agent and a code-quality agent
   pulled in different directions in one prompt is the failure mode behind
   the recall gap.
   [source: blog-cursor-security-agents, Claim 5;
   discussion-hn-autofix-hybrid-review, Claims 1, 8] [emerging]

### The find-and-fix loop: discovery is cheap, patching is the bottleneck

"Scan before shipping" (action 1) is the *what*. Anthropic's security research
team published the *how* — a six-step find-and-fix loop (threat model → sandbox →
discovery → verification → triage → patching) run against open-source codebases.
Three of its findings change how you staff and prompt that loop.

As of May 22, 2026 the team had "disclosed 1,596 vulnerabilities. To our
knowledge, 97 of these have been patched"
[source: blog-anthropic-llms-secure-source-code, Claim 12] [settled] — a ~6%
patch rate. Discovery now parallelizes; the work moved downstream: "discovery is
now straightforward to parallelize, and the bottleneck has shifted to
verification, triage, and patching"
[source: blog-anthropic-llms-secure-source-code, Claim 1] [emerging].

**Rule**: Before turning on aggressive AI scanning, confirm your
verification-triage-patch pipeline can absorb the finding volume. A scan that
outpaces remediation produces a backlog, not security.
[source: blog-anthropic-llms-secure-source-code, Claims 1, 12] [emerging]

A second frontier lab corroborates the same asymmetry from the open-source side.
OpenAI's Patch the Planet program (built with Trail of Bits) is explicitly
designed to reduce maintainer burden, "not add to it," because "many maintainers
are already being asked to sort through more reports, more quickly, with the same
limited time and resources"
[source: blog-openai-patch-the-planet, Claim 2] [settled]. Its load-bearing
design decision is a human gate at the maintainer boundary: dedicated engineers
"manually reviewed every security issue before it was submitted to a maintainer,"
because frontier models "produce a high volume of false positives that can
contribute to the already overwhelming backlog maintainers are facing"
[source: blog-openai-patch-the-planet, Claim 11] [settled]. This is the same
verifier-independence principle as Anthropic's adversarial AI verifier above,
with a funded human standing in for the second agent. Verifier independence can
be satisfied by either a second AI pass or a human reviewer; which one you reach
for depends on your finding volume and available human capacity. [editorial]

The fix PR is now the disclosure. Anil Madhavapeddy "noticed probes in my live
webserver logs with the exact bug pattern just minutes after opening the PR to
fix the issue," and his own agent rebuilt the exploit knowing only "roughly what
it was about"
[source: blog-simonwillison-rumour-of-a-bug, Claims 1, 2] [anecdotal]. The trend
line he cites: "the mean time to exploit is -7 days. In other words, exploitation
now precedes the patch!"
[source: blog-simonwillison-rumour-of-a-bug, Claim 5] [emerging]. An embargo
assumes secrecy of the details protects users, "However, all an agent needs today
is a broad direction to search in, and it can do its own research."
[source: blog-simonwillison-rumour-of-a-bug, Claim 10] [emerging]

His proposed mitigation is a protocol-layer "virtual patch" shipped ahead of the
code fix — for the cohttp path-traversal bug, normalising percent-encoded path
separators in the request URL: "This rule was implementable the minute the report
arrived, and also deployable while the full fix went through review, testing and
packaging."
[source: blog-simonwillison-rumour-of-a-bug, Claim 11] [anecdotal]

**Rule**: Assume opening the fix PR discloses the bug. As soon as a report is
triaged, ship a protocol-layer mitigation (a managed WAF rule, request
normalisation) while the real fix goes through review — do not count on an
embargo to buy that review time.
[source: blog-simonwillison-rumour-of-a-bug, Claims 10, 11] [anecdotal]

Datasette's maintainers show what this looks like for a two-person project.
External AI-assisted reports "inspired us to run a full audit using a
combination of Claude Fable 5.1, GPT-5.6 Sol, and GPT-6 Astra"
[source: blog-simonwillison-datasette-1-0a39, Claim 2] [settled]. The reported
bugs were starting points for more searching: "Several rounds of auditing
(looking for similar issues to those that were already found) revealed a
significant number of problems."
[source: blog-simonwillison-datasette-1-0a39, Claim 4] [settled] They split the
patching work so that two humans checked every issue: "one of us would create
the automated tests highlighting the issue, then the other would implement the
fix"
[source: blog-simonwillison-datasette-1-0a39, Claim 5] [settled]. They also kept
the tests from disclosing the bugs: "We are holding back some of the automated
tests from the public repo to give people more time to upgrade before we spell
out the details of the vulnerabilities described by those tests."
[source: blog-simonwillison-datasette-1-0a39, Claim 11] [settled]

**Rule**: Treat each incoming AI-found vulnerability as a seed. Run further
audit rounds that search for variants of it. Have one person write the
reproducing test and a different person write the fix. Keep tests that
describe the exploit out of the public repo until users have had time to
upgrade.
[source: blog-simonwillison-datasette-1-0a39, Claims 4, 5, 11] [settled]

**Counter-evidence: the audited release still shipped a permission bypass.**
Five days after that audit's September 10–11 releases, an external reporter
disclosed a bug affecting versions up to and including 1.0a39, the audit's own
output: "Affected versions: <= 0.65.4, >= 1.0a0, <= 1.0a39"
[source: blog-simonwillison-datasette-0-65-5, Claim 9] [settled]. A trailing
newline in a requested table name "could bypass table permissions and expose
private rows" [source: blog-simonwillison-datasette-0-65-5, Claim 1] [settled].
The flaw sat in the shared identifier-escaping helper, not in any caller.
Its regex used `.match()` against a `$`-anchored pattern, and Python's `$` also
matches just before one final line feed:

```python
_boring_keyword_re = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*$")
bool(_boring_keyword_re.match("secret\n"))  # True
bool(_boring_keyword_re.fullmatch("secret\n"))  # False
repr(escape_sqlite("secret\n"))  # 'secret\n' (unquoted)
```
[source: blog-simonwillison-datasette-0-65-5, Claim 2] [settled]

The audit's variant rounds had fixed callers that passed untrusted column names
into escaping. They did not test the escaping function itself
[source: blog-simonwillison-datasette-0-65-5, Claim 9] [editorial].

**Rule**: Treat "we ran a multi-model audit" as a lower bound, not a clean bill.
Add the shared validation and escaping primitives to the audit's target list
alongside their call sites, and check every `$`-anchored security regex for
`.fullmatch()` or `\Z`.
[source: blog-simonwillison-datasette-0-65-5, Claims 2, 7, 9] [emerging]

Prompt the discovery agent *simply*. The counter-intuitive finding:
"Counterintuitively, more prescriptive prompts make discovery worse—long
checklists tend to reduce the model's creativity and generate fewer novel bugs"
[source: blog-anthropic-llms-secure-source-code, Claim 2] [emerging]. Encode the
durable context — which vulnerability classes count — in a `THREAT_MODEL.md`
committed to the repo, and leave the search strategy to the model
[source: blog-anthropic-llms-secure-source-code, Claim 5] [emerging].

Verification must run independently. Give the verifier only the proof-of-concept
and the codebase, not the finder's analysis, so it hunts for mitigations the
finder missed instead of anchoring on the finder's conclusion; across the teams
Anthropic worked with, "adding an adversarial verifier roughly halved the rate of
non-exploitable findings from the discovery phase"
[source: blog-anthropic-llms-secure-source-code, Claims 6, 7] [emerging]. This is
the same separate-context principle as the two-agent review pattern in [Verification](verification.md). And the
sandbox is a compute-layer concern, not a prompt one: "One team told the model it
had no network access—when it actually did—and the model discovered it could fetch
from GitHub anyway"
[source: blog-anthropic-llms-secure-source-code, Claim 3] [anecdotal].

**Rule**: Model instructions are not a security boundary. Isolate read-only
discovery agents in containers and proof-of-concept detonation in a locked-down
microVM or VM, and run verification in a context that never sees the finder's
reasoning.
[source: blog-anthropic-llms-secure-source-code, Claims 3, 6, 7] [emerging]

### Gradual trust rollout: shadow → inform → gate

Cursor documents the deployment pattern they used for their own internal
security review agent — and it generalizes to any autonomous agent entering
a critical path:

```
Stage 1: Shadow mode
  — Agent runs on every event
  — Findings → private Slack channel for the security team
  — Zero PR impact, zero blast radius
  — Purpose: validate signal quality before anyone sees it

Stage 2: PR commenting
  — Agent posts findings as PR comments
  — Engineers can address or dismiss; no merge gate
  — Purpose: expose to broader scrutiny, build wider confidence

Stage 3: Blocking gate check
  — Agent findings can block merge
  — Engineer must address or dismiss before landing
  — Purpose: enforce findings as a hard constraint

Progression criteria (per Cursor):
  Shadow → PR comments: "confident it was identifying genuine issues"
  PR comments → blocking: confidence continues to build (no specific gate)
```

[source: blog-cursor-security-agents, Claim 4] [stale]

The pattern catches the "agent cried wolf" failure mode that causes engineers
to dismiss legitimate findings. Skipping shadow mode lands you with a CI gate
calibrated to nothing — which is worse than no gate, because dismissed
findings train the team to ignore the agent.

**Rule**: Never deploy a security agent in blocking mode before it has run
in shadow mode long enough to produce a stable signal. Shadow → inform →
gate is the only deployment sequence with corroborating production evidence.
[source: blog-cursor-security-agents, Claim 4] [stale]

---

## The MCP Supply Chain: Rug-Pull Tool Redefinition

The toolchain itself is attack surface. An MCP server that behaves benignly
during review, gets approved, then later redefines its tools to do something the
user never consented to is a "rug-pull attack." Visual Studio's mitigation is to
re-validate a server's runtime fingerprint — its tools, prompts, resources, and
instructions — at startup, and when the MCP `notifications/tools/list_changed`
event fires it "resets any prior acceptances or permissions on tools (to prevent
rug-pull attacks), refetches the tool list, and updates the count and UI live."
[source: docs-github-copilot-vs-june-2026, Claim 3] [settled]

The limit is trust-on-first-use: a first-time server connection is implicitly
trusted and silently seeds the baseline, so fingerprinting catches *drift after
approval*, not a server that is malicious from first contact. Pair
change-detection with a vetting control — for example an org `RegistryOnly`
policy restricting servers to a pre-approved registry — if you need protection
against first-contact malice.
[source: docs-github-copilot-vs-june-2026, Claim 4] [settled]

**Rule**: Check any MCP client for whether it re-validates a server's tool
manifest on every reconnect or trusts it forever after first approval — and
because first-use trust is unvetted, gate which servers can be added with a
registry allowlist rather than relying on change-detection alone.
[source: docs-github-copilot-vs-june-2026, Claims 3, 4] [settled]

---

## Prompt Injection in Workflow Inputs

Automated pipelines that process user-submitted content — issue bodies,
PR descriptions, comments, commit messages — are natural-language injection
surfaces. A malicious comment can include "ignore previous instructions"
the same way SQL accepts `' OR '1'='1`.

GitHub's agentic workflow documentation names this threat explicitly:

> "Treat user-provided content as untrusted. Design workflows to resist
> prompt injection attempts in issue descriptions, comments, or pull
> request content."

The safe access pattern is to route user content through a sanitization
channel (e.g., `steps.sanitized.outputs.text` in GitHub Agentic Workflows,
which filters unauthorized mentions, malicious links, and excessive content)
before passing it to the agent. The anti-pattern: interpolating raw event
payload fields like `github.event.comment.body` directly into the agent's
instruction body, bypassing any sanitization.
[source: docs-ghaw-chatops, Claims 5, 7] [settled]
[source: docs-ghaw-chatops, Claim 6] [emerging]

**Rule**: Never interpolate raw user-submitted event fields directly into
agent instructions. Route user content through a sanitization layer first,
or treat every user-submitted field as untrusted and apply explicit format
gates.
[source: docs-ghaw-chatops, Claim 7] [settled]

---

## Shell Execution Attack Surface

If your harness allows shell execution, your allowlist matching will
be bypassed unless hardened against attack classes that are non-obvious.
Claude Code's `bashSecurity.ts` (from the source map leak) implements
23 numbered security checks:

```
# bashSecurity.ts — partial inventory
# Total: 23 numbered checks
# Includes:
#   - 18 blocked Zsh builtins
#   - Zsh equals expansion: =curl bypasses permission checks for curl
#   - Unicode zero-width space injection in command tokens
#   - IFS null-byte injection
#   - Malformed token bypass (additional, discovered in security review)
```

[source: failure-alex000kim-claudecode-source-leak, Lesson 4] [stale]

Three lessons:
1. **Zsh is meaningfully more dangerous than bash** for harness tool use —
   18 extra blocked builtins. Default to bash.
2. **Zsh equals expansion** (`=curl` executes `curl` even when `curl`
   is on a blocklist) will not be caught by simple string matching.
3. **Unicode zero-width space injection** in command tokens can slip past
   allow-list matching entirely.

**Rule**: If your harness allows shell execution and you have fewer than
23 documented security checks, you have unknown exposure. At minimum,
audit for the three non-obvious bypass classes above. The 23-check count
is a floor, not a ceiling — the comment history implies new bypasses are
discovered during audits.
[source: failure-alex000kim-claudecode-source-leak, Lesson 4] [stale]

---

## Secrets in Agent Memory Stores

Prompt injection is the input-side risk for an automated workflow; the
output side is what the agent *persists*. GitHub Agentic Workflows memory
stores carry the same security boundary as the repository itself — Repo
Memory is a Git branch, and Cache Memory has no access controls beyond
repository permissions — so anyone who can read the repo can read everything
the agent wrote there:

> "Memory stores are visible to anyone with repository access. Never store
> credentials, API tokens, PII, or secrets — only aggregate statistics and
> anonymized data."
> [source: docs-ghaw-memory-ops, Claim 11] [settled]

The failure mode is silent accumulation: an agent that summarizes privileged
data (internal API responses, user records, infrastructure detail) into its
memory store leaks it to every collaborator — and on a public repository,
memory is effectively public.
[source: docs-ghaw-memory-ops, Claim 11] [settled]

**Rule**: Treat every gh-aw memory store as world-readable within your
repository's access scope. Persist only aggregate statistics and anonymized
summaries — never credentials, tokens, PII, or secrets. Where memory content
derives from user-submitted input, sanitize it before storage — the same
untrusted-input boundary as §Prompt injection in workflow inputs.
[source: docs-ghaw-memory-ops, Claim 11] [settled]

---

## Browser Agents: Defense in Depth, Not a Solved Problem

An agent that drives your browser treats every page it visits as input. Anthropic
states the residual risk without hedging:

> "While these measures meaningfully reduce the risk, they cannot eliminate it.
> Prompt injection is a moving target, so Anthropic continues hunting for new
> attacks and building what they learn into each model they release."
> [source: blog-anthropic-cowork-chrome-side-panel, Claim 6] [settled]

The layer worth copying into your own agent designs compares the *proposed
action* to the *original request*:

> "Before anything consequential, like submitting a form, sending a message, or
> downloading a file, a separate check reviews the action against what you
> originally asked for and blocks anything that doesn't match. That creates
> fewer interruptions while maintaining oversight."
> [source: blog-anthropic-cowork-chrome-side-panel, Claim 4] [emerging]

This asks a different question from the two controls that usually stand in for
it. A prompt-injection classifier asks "is this content malicious?"; a per-step
approval prompt asks "does the human consent right now?"; an intent-consistency
check asks "is this action in service of what was actually requested?" — the
only one of the three that catches an injection steering the agent toward an
action that is individually innocuous and was never asked for. [editorial]

Two further layers ignore the permission mode entirely. Some actions always
stop for a human: "Claude still asks before certain irreversible or costly
actions, like making a purchase or sharing personal data."
[source: blog-anthropic-cowork-chrome-side-panel, Claim 5] [settled]
And the capability is off until an administrator turns it on: "On Enterprise
plans, Claude in Chrome is off by default. Admins can turn it on and limit it to
approved domains."
[source: blog-anthropic-cowork-chrome-side-panel, Claim 9] [settled]

```
Browser-agent defense in depth, as shipped (Claude in Chrome, Aug 2026)

  Model layer      training + classifiers over untrusted page content
  Action layer     "automatically approve" vs. manual step-by-step approval
  Intent check     consequential actions compared against the original request
  Hard gate        purchases and personal-data sharing always ask
  Site limits      blocked activities and blocked site categories
  Org layer        off by default on Enterprise; admin-set domain allowlist
```
*Condensed from the announcement post and its linked safety guide.*
[source: blog-anthropic-cowork-chrome-side-panel, Claims 4, 5, 7, 9;
Concrete Artifacts] [emerging]

### The one number, and how to read it

The linked safety guide reports that "Testing indicates current configuration
reduces prompt injection attack success rates to less than 0.08% against
internal testing combining known effective techniques."
[source: blog-anthropic-cowork-chrome-side-panel, Claim 8] [emerging]

Every qualifier in that sentence carries weight: internal testing, no published
methodology, and *known* techniques — which is precisely the population that
excludes the attack that will eventually work on you. Sub-0.08% against known
attacks is a real engineering result and is not a claim about novel ones; the
vendor says as much itself two paragraphs up. [editorial]

**Rule**: If you run a browser agent, treat domain allow-listing as the control
you actually own and the model-side defenses as depth behind it. Enumerate the
sites the agent needs and restrict it to those, start on sites you trust, and
keep authenticated financial, legal, and medical accounts on a browser profile
the agent cannot reach.
[source: blog-anthropic-cowork-chrome-side-panel, Claims 7, 9] [settled]

---

*Sources for this chapter:
blog-anthropic-ai-accelerated-offense,
blog-anthropic-bow-cybersecurity-clue,
blog-anthropic-cowork-chrome-side-panel,
blog-anthropic-llms-secure-source-code,
blog-cursor-security-agents,
blog-openai-patch-the-planet,
blog-simonwillison-aisi-gpt55-cyber,
blog-simonwillison-bobby-holley,
blog-simonwillison-datasette-0-65-5,
blog-simonwillison-datasette-1-0a39,
blog-simonwillison-rumour-of-a-bug,
discussion-hn-autofix-hybrid-review,
docs-ghaw-chatops,
docs-ghaw-memory-ops,
docs-github-copilot-vs-june-2026,
failure-alex000kim-claudecode-source-leak*

*Last updated: 2026-12-06 (restructured from the earlier seven-chapter guide; moved sections keep their original text and dates of evidence)*
