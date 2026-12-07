---
source_url: https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3
source_type: blog-post
title: "Background Coding Agents: Predictable Results Through Strong Feedback Loops (Honk, Part 3)"
author: Max Charas and Marc Bruggmann (Spotify Engineering)
date_published: 2025-12-09
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: anecdotal
issue: "#5239"
---

# Background Coding Agents: Predictable Results Through Strong Feedback Loops (Honk, Part 3)

> Spotify describes the verification design for its unsupervised background coding agent: deterministic format/build/test verifiers (run from Claude Code's stop hook before any PR opens) plus an LLM judge that compares the diff to the original prompt; the judge's veto and recovery rates are internal metrics and the judge has not been evaluated.

## Source Context

- **Type**: blog-post (part 3 of a 4-part series on Spotify's "Honk" background coding agents)
- **Author credibility**: Max Charas (Senior Staff Engineer) and Marc Bruggmann (Principal Engineer), Spotify. First-party operators running agents across thousands of components, but the post is company self-report with no methodology, baselines, or independent measurement.
- **Scope**: Failure taxonomy, verifier design (MCP abstraction, output parsing, stop-hook trigger), the LLM judge, agent scoping/sandboxing, and future work. It does NOT give the judge's prompt in text (it is embedded as an image/embed not present in the extracted page text), code for the verifier, per-failure-mode rates, or any eval of the judge. Parts 2 and 4 were not read.

## Extracted Claims

### Claim 1: Three ranked failure modes: no PR, PR that fails CI, PR that passes CI but is functionally wrong
- **Evidence**: Authors' operational experience running agent changes across thousands of components. No frequencies given per mode.
- **Confidence**: emerging
- **Quote**: "The background agent produces a PR that passes CI but is functionally incorrect. This is the most serious error, as it erodes trust in our automation."
- **Our assessment**: Useful, reusable taxonomy ranked by cost to humans rather than by frequency. The reasoning (the worst failure is the one that survives automated gates and is hard to spot at fleet scale) is sound and matches why a semantic check beyond CI is needed.

### Claim 2: A missing PR is cheap, a CI-failing PR hands a half-broken task to an engineer
- **Evidence**: Authors' reasoning about cost to engineers.
- **Confidence**: anecdotal
- **Quote**: "The worst-case scenario is that we have to manually perform the changes."
- **Our assessment**: Implies a design preference: fail closed (no PR) rather than open a questionable one. This is exactly what the stop-hook gate does (Claim 5).

### Claim 3: Failures 2 and 3 are caused by low test coverage, agent scope creep, or the agent not being able to run builds/tests
- **Evidence**: Author assertion; no data.
- **Confidence**: anecdotal
- **Quote**: "The target component has little to no test coverage, the agent “gets creative” and decides to change things outside the scope of the prompt, or the agent simply can’t figure out how to properly run the builds and tests."
- **Our assessment**: Plausible and consistent with other reports. Note that test coverage is an environmental precondition: verifiers can only catch what tests encode.

### Claim 4: The agent should not know what verification does or how; it only knows it can (and sometimes must) call it
- **Evidence**: Design principle with a Maven example (verifier auto-activates when a `pom.xml` exists in the repo root), exposed to the agent through a single MCP tool definition.
- **Confidence**: emerging
- **Quote**: "One of the key design principles with this verification loop is that the agent doesn’t know what the verification does and how, it just knows that it can (and in certain cases must) call it to verify its changes."
- **Our assessment**: A useful abstraction boundary: the agent cannot tailor its work to the checker's internals, and the verification set changes without prompt changes. It does not by itself prevent the agent from gaming the checks (e.g., disabling tests), which is why the judge exists.

### Claim 5: Verifiers run as a tool call and also unconditionally before a PR, via Claude Code's stop hook; failure blocks the PR
- **Evidence**: Stated architecture. No hook configuration is shown in the text.
- **Confidence**: emerging
- **Quote**: "In the case of Claude Code, we do this with the stop hook. If one of the verifiers fails, the PR isn’t opened and the user is presented with an error message."
- **Our assessment**: Concrete production use of the stop hook as a mandatory pre-PR gate, distinct from "agent may call a verifier tool." The two paths (voluntary inner loop, enforced exit gate) are the key pattern. Note the source does not say how a blocked stop is fed back to the agent versus surfaced to the user.

### Claim 6: Verifiers save context by hiding build-system details and returning only parsed, relevant errors
- **Evidence**: Authors' implementation experience; many verifiers use regular expressions.
- **Confidence**: emerging
- **Quote**: "many of our verifiers use regular expressions to extract only the most relevant error messages on failure and return a very short success message otherwise."
- **Our assessment**: Strong, practical, and cheap: terse success output and filtered failure output protect context. Authors call it "very impactful but a bit tedious," and offer no measurement of the impact.

### Claim 7: Deterministic verifiers are not enough because agents were "too ambitious", so an LLM judge compares diff to prompt
- **Evidence**: Observation that some agents tried to solve problems not in their prompt, "like refactoring code or disabling flaky tests." Judge is simple: diff + original prompt sent to an LLM; runs after all other verifiers.
- **Confidence**: emerging
- **Quote**: "The judge is simple. It uses the diff of the proposed change and the original prompt, and sends them to an LLM for evaluation."
- **Our assessment**: The judge targets scope adherence (spec-vs-diff), a failure class tests and builds cannot detect. Ordering (cheap deterministic checks first, judge last) is sensible. Disabling flaky tests is exactly the check-evasion behavior other notes discuss.

### Claim 8: The judge vetoes about a quarter of sessions and the agent recovers about half the time; the common trigger is going beyond the prompt
- **Evidence**: "Internal metrics" over "thousands of agent sessions"; no denominators, task mix, or definition of "course correct." The trigger is from "empirical observations," not a measured breakdown.
- **Confidence**: anecdotal
- **Quote**: "out of thousands of agent sessions, the judge vetoes about a quarter of them. When that happens, the agent is able to course correct half the time."
- **Our assessment**: Interesting magnitude, but treat as company self-report. A quarter vetoed with half recovering implies roughly an eighth of sessions end in a failed/blocked run after the judge; the source does not state that and we did not verify it. Without evals we cannot tell true catches from false positives. Do not cite as a measure of judge accuracy.

### Claim 9: The judge has not been evaluated
- **Evidence**: Explicit admission; evals listed as future work.
- **Confidence**: settled (that no evals exist, as of the post)
- **Quote**: "We have yet to invest in evals for our judge."
- **Our assessment**: Important caveat for any guide text that uses this example: a production LLM judge is being relied upon without measured precision/recall. It supports the guide's evals chapter point that judges ship before they are validated.

### Claim 10: A narrowly scoped, sandboxed agent is more predictable; surrounding infrastructure handles pushing, Slack, and prompt authoring
- **Evidence**: Architecture statement; container with limited permissions and few binaries.
- **Confidence**: emerging
- **Quote**: "we believe that the reduced flexibility of the agent makes it more predictable."
- **Our assessment**: Consistent with minimal-capability agent design. The agent cannot push code, so the gate (stop hook) is on the only path to a PR. A belief, not a tested claim.

### Claim 11: Without the feedback loops the agents often produce non-working code; with them, increasingly complex tasks succeed "with a high degree of reliability"
- **Evidence**: Assertion, no comparison data.
- **Confidence**: anecdotal
- **Quote**: "Without these feedback loops, the agents often produce code that simply doesn't work."
- **Our assessment**: Directionally believable, unquantified.

### Claim 12: Planned: an "outer loop" of CI checks on GitHub PRs complementing the verifiers' "inner loop"; verifiers currently run only on Linux x86
- **Evidence**: Future-work section.
- **Confidence**: anecdotal
- **Quote**: "We envision this as a complementary “outer loop” to our verifiers' fast-feedback “inner loop”, adding another layer of validation."
- **Our assessment**: Useful vocabulary (inner vs outer verification loop). Platform limits (iOS needs macOS, some backends ARM64) show verifier coverage is a rollout constraint.

## Concrete Artifacts

The page text contains no code blocks; the Maven verifier example, MCP tool definition, judge system prompt and Figure 1 are embedded content not captured in extraction. Described architecture (from the source):

```
Agent edits code
  -> verifiers (format, build, test), auto-activated by repo contents
       e.g. Maven verifier if pom.xml at root; exposed via one MCP tool
       output filtered by regex: short success message / only relevant errors
  -> on stop (Claude Code stop hook): run ALL relevant verifiers
       any failure => no PR opened, error message shown
  -> LLM judge (diff + original prompt), runs after other verifiers
       veto => agent may course-correct (~half the time, per Spotify)
  -> PR opened by surrounding infrastructure (agent cannot push)
```

Reported metrics (Spotify internal, unevaluated): judge vetoes "about a quarter" of "thousands" of sessions; agent recovers "half the time".

## Cross-References

- **Corroborates**: `blog-claude-dev-claude-code-team-thinks-about-verification.md` (Claim 8, failing checks as escalation signal; Claim 14, flaky-test handling, which matches Spotify's observation that agents try to disable flaky tests; Claim 12, checks must be independent of the agent). `blog-spotify-coding-no-longer-the-constraint.md` (Claim 11, guardrails giving immediate corrective feedback; Claim 5, Honk architecture, same system at a later date).
- **Contradicts**: None found.
- **Extends**: `blog-spotify-coding-no-longer-the-constraint.md` (Claim 5) with the detailed verification design behind Honk. `docs-claude-code-hooks-reference.md` with a production use of the Stop hook as an exit gate. `blog-hamel-claude-auto-evals.md` (Claims 5-7) as a counterexample: a judge deployed without evals.
- **Novel**: Ranked failure taxonomy with "passes CI but wrong" as the worst case; verifier-abstraction-behind-one-MCP-tool principle; diff-vs-prompt scope judge with reported veto/recovery rates and an explicit no-evals caveat; inner/outer loop framing.

## Guide Impact

- **guide/verification.md**: Add the Spotify design as a worked example of layering: deterministic verifiers (voluntary tool + enforced stop-hook gate), then an LLM scope judge. Cite Claims 4, 5, 7. Attribute the 25%/50% figures as unevaluated self-report (Claims 8, 9).
- **guide/guardrails.md**: Cite Claim 10 (agent cannot push; infrastructure owns PR creation) and Claim 6 (filtered verifier output to protect context).
- **guide/evals.md**: Use Claim 9 as an example of the judge-evaluation gap: a production judge vetoing ~25% of sessions with no measured precision.
- **guide/software-factories.md**: Use the three-failure-mode ranking (Claim 1) to motivate semantic gates for fleet-scale changes.

## Extraction Notes

- The WebFetch summarizer would not return verbatim text, so the page was fetched with curl and tags stripped; all quotes were copied from that text. Quotes use the source's own curly/straight apostrophes as they appear.
- Embedded figures/code (verifier example, MCP definition, judge prompt, Figure 1) were not recoverable from the text; the judge prompt would be valuable to extract if viewed in a browser.
- Parts 2 and 4 of the series were not read (part 4 is tracked as #5240). Cross-reference claim numbers were checked against the cited notes' headings.
