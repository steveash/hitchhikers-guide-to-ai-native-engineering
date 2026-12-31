---
source_url: https://openai.com/business/customer-stories/intuit
source_type: blog-post
title: "Intuit and OpenAI build NightFalcon to secure complex workflows"
author: "OpenAI (customer story; quoting Atticus Tysen, CISO and CIO, Intuit)"
date_published: 2026-12-03
date_extracted: 2026-12-31
last_checked: 2026-12-31
status: current
confidence_overall: anecdotal
issue: "#5954"
---

# Intuit and OpenAI build NightFalcon to secure complex workflows

> An OpenAI/Intuit customer story on NightFalcon, an open-source multi-agent security-review harness (code-graph mapping, finding agents, adversarial debate agents that can reject/narrow/escalate, proof-of-concept attempts, evidence-bearing reports) with a self-reported 87% confirmed-and-fixed rate and no published denominator or false-negative rate.

## Source Context

- **Type**: blog-post (OpenAI customer story co-presented with Intuit; vendor-reported metrics). Also read the linked Intuit engineering blog post and checked the GitHub repo.
- **Author credibility**: OpenAI marketing page with a quote from Intuit's CISO/CIO. Commercial incentive to promote Daybreak Red/Blue. The Intuit blog post is more technical and includes an explicit limitations caveat. The repo `intuit/NightFalcon` exists and is public (verified via GitHub API; description: "Agentic security review for Claude Code, Codex, and Cursor, with evidence-backed findings, adversarial validation, proof-of-concept testing, and actionable reports.").
- **Scope**: Covers the pipeline shape and headline results. Does not give the number of findings, the number of repos reviewed, a false-negative rate, cost, or how "benign" was determined.

## Extracted Claims

### Claim 1: Security review must now reason about business workflows that span services and repositories, not only per-file code flaws
- **Evidence**: Problem framing by OpenAI/Intuit; no data.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The page says flaws can hide in workflows spanning services and repos even when features pass functional tests, and that AI-accelerated code output outpaces security teams. Plausible and consistent with authorization-gap findings dominating results, but it is framing, not evidence.

### Claim 2: NightFalcon first builds a code graph of services, data and workflows, optionally taking company policies and business rules as input, then traces whether permissions and business rules hold across it
- **Evidence**: Intuit blog architecture description.
- **Confidence**: anecdotal
- **Quote**: "an open-source security-review harness that coordinates specialized AI agents."
- **Our assessment**: A concrete "map first, then review" pattern, i.e. giving agents a structural model plus the organization's rules rather than raw files. No ablation shows the graph's contribution.

### Claim 3: Higher-severity findings go to a separate group of agents that assess independently, debate, and can reject, narrow or escalate to an engineer
- **Evidence**: Architecture description; findings are scored by CVSS and routed by severity.
- **Confidence**: anecdotal
- **Quote**: "Higher-severity findings go to a separate group of agents."
- **Our assessment**: Severity-gated adversarial verification is a transferable maker/checker design (cost spent where stakes are high). Missing: how often the debate overturns a finding, and whether debate agents share the same model/blind spots as finders.

### Claim 4: The pipeline has nine steps ending in proof-of-concept attempts and per-repo plus application-wide reports in Markdown, JSON and SARIF
- **Evidence**: Intuit blog step list: fetch code at a recorded version, map the application, trace the business workflow, find and score issues (CVSS), challenge findings, check public advisories, attempt proofs of concept, write per-repository reports, combine into an application-wide summary.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Notable design points: pinning to a recorded code version (reproducibility), SARIF output (tool interoperability), two separate agents debating each PoC attempt with failures logged as skipped rather than hidden.

### Claim 5: Reports for engineers include affected code, evidence, reproduction steps and suggested fixes
- **Evidence**: OpenAI page description.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Evidence-bearing output lets the human reviewer verify rather than trust. Consistent with the "report alone doesn't protect" theme in the Daybreak notes.

### Claim 6: In Intuit's use, 87% of findings were confirmed vulnerabilities that were fixed and the rest were assessed as benign
- **Evidence**: Self-reported by Intuit/OpenAI; the Intuit blog says "closed findings", so the denominator excludes any still-open findings.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Precision-like figure only. No count, no false-negative/recall figure, no baseline against traditional tools, and "benign" classification is unexplained. Do not cite as accuracy of the system.

### Claim 7: Most common findings were authorization gaps (~3 in 10), excessive permissions (nearly 2 in 10) and missing authentication (~1 in 7)
- **Evidence**: Self-reported category mix.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Suggests the harness's strength is access-control/business-logic issues that pattern-matching SAST handles poorly, but with no comparison data that is inference. Together the three categories are roughly 60% of findings.

### Claim 8: A single run is not a complete security assessment; LLM reviews can miss vulnerabilities and report incorrect findings
- **Evidence**: Intuit authors' own caveat.
- **Confidence**: emerging
- **Quote**: "a single run is not a complete security assessment."
- **Our assessment**: A rare candid limitation in a vendor-adjacent source; it matches the missing false-negative figure. Worth surfacing alongside the 87% number.

### Claim 9: Reviewing patterns across findings lets security teams spot recurring weaknesses, guide developer training and prioritize broader fixes, freeing engineers for design-level flaws
- **Evidence**: OpenAI page assertion; no examples.
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Plausible second-order benefit (findings as aggregate data); unquantified.

### Claim 10: NightFalcon was open-sourced and supports Codex, Claude Code and Cursor
- **Evidence**: Repo verified at github.com/intuit/NightFalcon (public, org-owned); Intuit blog says setup instructions cover Codex, Claude Code and Cursor. Repo contents/code were not audited.
- **Confidence**: emerging
- **Quote**: "Intuit and OpenAI built NightFalcon together to tackle a challenge many companies share."
- **Our assessment**: Quote is Tysen's, supporting the joint-build framing only. The open-sourcing claim is verified by the repo's existence; a vendor-neutral harness is useful as a reference implementation, and a reason to inspect rather than trust the summary.

## Concrete Artifacts

```
NightFalcon pipeline (paraphrased from Intuit blog post, 9 steps):
1 fetch code at recorded version -> 2 map application (code graph) -> 3 trace business workflow
-> 4 find + score issues (CVSS) -> 5 challenge findings (higher severity -> debate agents:
reject / narrow / escalate to engineer) -> 6 check public advisories
-> 7 attempt proofs of concept (two agents debate each; failures logged as skipped)
-> 8 per-repository reports -> 9 application-wide summary
Outputs: Markdown, JSON, SARIF
```

```
Reported results (self-reported; no denominator, no false-negative rate):
- 87% of closed findings: confirmed vulnerabilities, fixed; remainder assessed benign
- Mix: authorization gaps ~3/10; excessive permissions ~<2/10 ("nearly 2 in 10"); missing authentication ~1/7
```

## Cross-References

- **Corroborates**: `blog-openai-block-ai-powered-security.md` Claim 2 (agents verifying each other's work plus human hooks) and Claim 4 (confirm exploitability, verify fix, human deploys); `blog-openai-daybreak-cyber-partner-program.md` Claim 3 (a report alone does not protect; need exploitability, fix, production).
- **Contradicts**: None found.
- **Extends**: `blog-openai-gpt-6-cyber-aligned-security-agents.md` Claim 6 (tiered Daybreak Blue/Red access) with a customer-built open-source harness on those tiers; `blog-openai-jiostar-ai-discovery-evals-maker-checker.md` (maker/checker pattern) into the security-review domain with severity gating.
- **Novel**: Severity-gated multi-agent debate with explicit reject/narrow/escalate outcomes; code-graph plus business-rules input for cross-service authorization review; an open-source reference implementation that works across Codex, Claude Code and Cursor.

## Guide Impact

- **Chapter 02 (agentic review / verification loops)**: Add NightFalcon as a worked example of severity-gated adversarial verification (Claim 3), flagged as vendor-reported with unpublished rejection rates.
- **Chapter 04 (security and review in AI-accelerated delivery)**: Cite the code-graph-plus-business-rules approach for authorization review (Claims 2, 7), and pair the 87% figure with the authors' own caveat (Claim 8) and the missing recall data. Mention the open-source repo as something to evaluate, not an endorsed tool.

## Extraction Notes

- Read the OpenAI customer page and followed the one substantive link (Intuit blog, via a redirect to intuit.com/blog) and checked the GitHub repo metadata via the API. The repo's code and README were not read.
- The fetch tool returned summaries rather than raw page text. The few quoted strings are the ones the tool surfaced as quotes. The Assayer should spot-check them against the live pages. Where I could not confirm exact wording, I set Quote to "no direct quote" rather than reconstruct one.
- All metrics are self-reported; no sample size, finding count or false-negative rate is published.
- Cross-referenced claim numbers were checked against the cited notes' numbered claims. Claims 2 and 4 of the Block note were verified from its text.
