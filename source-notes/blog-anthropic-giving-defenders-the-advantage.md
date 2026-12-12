---
source_url: https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition
source_type: blog-post
title: "Giving defenders the advantage in the AI transition"
author: Michael Moore (Anthropic Cybersecurity Lead)
date_published: 2026-12-11
date_extracted: 2026-12-12
last_checked: 2026-12-12
status: current
confidence_overall: emerging
issue: "#5558"
---

# Giving defenders the advantage in the AI transition

> Anthropic's six-step defender checklist for AI-accelerated attacks (exposure reduction, 24-hour patching, phishing-resistant auth, standing-access cuts, EDR with pre-assigned authority, agent-readable logs), plus a clearly-labelled forecast that AI will ultimately favor defense.

## Source Context

- **Type**: blog-post (vendor; first in a series; category "Best practices", product "Claude Enterprise", 13 min read)
- **Author credibility**: Michael Moore is Anthropic's Cybersecurity Lead. Capability figures (72.4%, 8/18) come from Anthropic's own testing of its own model, so they are vendor-reported. The control recommendations lean on third-party reports (FBI advisory, Verizon DBIR, Mandiant, Microsoft, Palo Alto Unit 42, eSentire).
- **Scope**: Practical defensive controls for security teams and a long-run forecast. It does not cover secure agent *development* practices in depth, and the third-party statistics are cited, not reproduced. The post says that "some of what follows is advice we gave in April" (see the existing note on AI-accelerated offense).

## Extracted Claims

### Claim 1: Most effective defenses against AI-scaled attackers are not new; this fall's AI-enabled intrusions relied on weaknesses defenders already have tools to fix
- **Evidence**: Assertion by the author, grounded in the post's incident examples (Drupal, Microsoft backup-app campaign, vishing). No aggregate data.
- **Confidence**: emerging
- **Quote**: "AI lets attackers operate at unprecedented scale, but the most effective defenses against them are not new."
- **Our assessment**: Plausible and consistent with the OpenAI note (security fundamentals "more important than ever"). It reframes the guide's security advice: agent-era hardening is mostly classic hygiene applied faster. Unquantified.

### Claim 2: Mythos Preview built working exploits in 72.4% of trials, versus under 1% for Opus 4.6, on known, since-patched Firefox JS-engine flaws
- **Evidence**: Anthropic's own test; the post links a source. The test excludes the browser's full defenses.
- **Confidence**: emerging (vendor-reported, with an explicit caveat)
- **Quote**: "Claude Mythos Preview built working exploits in 72.4% of trials, compared with less than 1% for Claude Opus 4.6."
- **Our assessment**: Attribute to Anthropic. The sandboxed, known-bug setting overstates real-world exploitability, as the post itself notes.

### Claim 3: Exploit development from a published patch is fast enough that patch windows are now measured in hours: 8 of 18 Firefox JS-engine patches were turned into working exploits, the first in just under an hour
- **Evidence**: Anthropic tests "published in June"; again run on the engine without the full browser's defenses.
- **Confidence**: emerging
- **Quote**: "Claude Mythos Preview built working exploits for 8 out of 18 security patches to Firefox’s JavaScript engine (tested on its own, without the full browser’s defenses). The first took just under an hour."
- **Our assessment**: Strong directional evidence that the patch-diff-to-exploit step is automatable. Corroborates the shrinking-window claim in the existing AI-accelerated-offense note (Claim 3).

### Claim 4: Exploited vulnerabilities are now the most common breach entry point (31% of breaches, up from 20%)
- **Evidence**: Cited to Verizon's latest Data Breach Investigation Report.
- **Confidence**: settled (third-party annual report; the post's figure was not independently checked)
- **Quote**: "Exploited vulnerabilities are now the most common way into an organization, accounting for 31% of breaches in Verizon’s latest"
- **Our assessment**: Useful context for prioritising patching. We did not open the DBIR.

### Claim 5: A Drupal flaw was exploited in the wild about a day after its patch, supporting a new recommendation to patch critical internet-facing flaws within 24 hours with staged rollout and tested rollback
- **Evidence**: A single anecdote: a Drupal flaw found by Anthropic's OSS Scanner, patched Nov 18, "exploited on live sites about a day later" (the link target was not followed).
- **Confidence**: anecdotal for the incident; the 24h figure is Anthropic's recommendation, not a measured optimum
- **Quote**: "We now recommend patching critical flaws in internet-facing systems within 24 hours of a patch’s release, with staged rollouts and a tested way to roll back."
- **Our assessment**: The 24h target is a policy judgment from one incident plus the Firefox experiments. The pairing with staged rollout and rollback acknowledges patch-induced outage risk. Also advises KEV checks and pre-deciding who can approve emergency patches.

### Claim 6: Reducing internet exposure comes first: agents find forgotten peripheral systems that sit outside inventories and patch cycles
- **Evidence**: Cites an FBI advisory (November) listing reduced exposure first; the post describes peripheral weak points (partner and supplier portals, mobile backends, legacy services, exposed cloud administration endpoints).
- **Confidence**: emerging
- **Quote**: "AI agents are good at finding forgotten systems, and an"
- **Our assessment**: The quote is a fragment because a link interrupts the sentence in the source. The procedure is concrete: look up your own domains and IP ranges in a public scan index, compare to inventory, assign owners on a deadline, restrict then remove, and move admin interfaces off the public internet.

### Claim 7: Frontier Red Team research found 493 attack-surface issues across 25 open-source projects; in gated (sign-in) projects, no single issue was immediately exploitable but each widened attacker reach
- **Evidence**: Anthropic Frontier Red Team research (linked, not followed). Breakdown of projects: 10 Public, 11 Gated, 4 Private. The post says the Gated cohort "contained the most surprising results, with a high number of early reachability findings."
- **Confidence**: emerging
- **Quote**: "in which Claude found 493 attack-surface issues across 25 open-source projects."
- **Our assessment**: Supports the idea that authentication is not a boundary against chained reachability. Anthropic shipped the method as an attack-surface analysis skill in the Claude Security plugin for Claude Code, which finds unused code an attacker can reach. The claim that individual issues were non-exploitable but additive is the post's wording; its implications for prioritisation are not examined.

### Claim 8: Voice phishing is the second most common way to bypass security controls, so account recovery and help-desk resets need phishing-resistant authentication
- **Evidence**: Cites Mandiant: vishing was behind 11% of intrusions investigated in 2025, in campaigns where callers posed as employees asking help desks to reset passwords or authentication settings.
- **Confidence**: settled (third-party incident data), recommendation emerging
- **Quote**: "Turn off text-message and phone-call fallbacks for those accounts, since attackers will use the weakest method you still allow."
- **Our assessment**: Sequence: passkey or security key for every administrator first, then everyone else; help desk calls back a known number or verifies via the person's manager. Non-AI control, relevant to guide advice on human-in-the-loop channels.

### Claim 9: Standing access for applications and keys is a major risk because non-human sign-ins bypass MFA
- **Evidence**: Microsoft's October report: a trusted backup application's credentials were used for unauthorized sign-in attempts against more than 2,250 cloud environments; the app "signed in as itself," so no user to prompt. Most targeting failed, but some attackers gained lasting high-level access.
- **Confidence**: emerging
- **Quote**: "Access granted to an application lasts until someone takes it away, whether or not anyone still uses it."
- **Our assessment**: Directly relevant to agent credentials (agents are applications that sign in as themselves). Remediation list: inventory third-party apps (directory-role and credential-adding first, then mail/file readers), cut to needed permissions, revoke unexplained ones, preserve config and logs before deleting a suspect app, remove unused admin rights, rotate oldest keys, move to short-lived tokens.

### Claim 10: Attackers are directing AI agents to find hosts without endpoint protection, and some intrusions went from first targeting to privileged cloud access in under three hours, so EDR must be configured to act and authority to isolate pre-assigned
- **Evidence**: One campaign described by the post; a link to the "three hours" report was not followed.
- **Confidence**: anecdotal
- **Quote**: "Teams that have to meet to decide whether to isolate a system will often act too late."
- **Our assessment**: Specific, actionable: set tools to block and isolate rather than only alert where safe, name who may take systems offline or disable accounts/applications, rehearse more than once, and watch cloud and identity logs because application sign-ins never touch an endpoint.

### Claim 11: Agents can accelerate investigations if given read-only, audited access to unified, unsampled, long-retained logs; log content must be treated as untrusted input
- **Evidence**: Unit 42: in 87% of incidents investigated in 2025 responders needed evidence from at least two separate sources. eSentire reports agents ran more than 120,000 investigations in 12 months, averaging six minutes each, with senior analysts reviewing every critical finding. Anthropic says Claude makes a first pass over incoming alerts.
- **Confidence**: emerging (eSentire figures are a vendor partner's own claim)
- **Quote**: "Treat log contents as untrusted input, because an attacker can write text meant to mislead an agent that reads it."
- **Our assessment**: Notable for agent-security design: log-reading agents get their own identities, read-only API/MCP access, and every query logged. This is a concrete prompt-injection surface. The post also suggests a rehearsal: give an agent a past incident's logs and see how long it takes to produce a timeline responders agree with.

### Claim 12: Model safeguards can block defenders' analysis of real attack data, so defensive access programs should be arranged before an incident
- **Evidence**: Assertion; Anthropic points to "Defense Access" (and a "provider's equivalent"). Also notes Fable 5 ships with safeguards that block most offensive cyber work and security professionals can apply for fewer blocks.
- **Confidence**: emerging
- **Quote**: "Confirm during a rehearsal that your model will do the work, because safeguards meant to stop attackers can sometimes block the analysis of real attack data."
- **Our assessment**: A practical failure mode for agent-assisted incident response (a false-positive refusal during an incident). Parallels the OpenAI note's Trusted Access advice (Claim 12 there).

### Claim 13: Forecast: in the long run AI will favor defense, because code will be red-teamed by agents before production, and formal-verification proofs can rule out crashes on every path from an entry point
- **Evidence**: Explicitly labelled "Our forecast"; supported by a pointer to Anthropic research on formal verification, where Claude writes the proof and fixes bugs it finds. No observed result is given for the "defense wins" outcome.
- **Confidence**: anecdotal (forecast, not finding)
- **Quote**: "Attackers need only one path to a bug, but a proof can rule out crashes on every path from an entry point."
- **Our assessment**: Treat as Anthropic's forecast. The same post states "The balance between attackers and defenders could still tip either way." The OpenAI Defender's Window note makes a near-identical argument (Claim 4 there), so two vendors converge on it, which is not independent confirmation.

### Claim 14: Defenders are currently finding vulnerabilities faster than they can verify, prioritize, and fix them
- **Evidence**: Based on Project Glasswing partners finding "thousands of vulnerabilities"; no numbers on backlog.
- **Confidence**: emerging
- **Quote**: "Defenders are currently finding vulnerabilities faster than they can verify, prioritize, and fix them."
- **Our assessment**: Matches the Comcast/Booz Allen note's claim that the bottleneck moved from discovery to validation (Claim 1 there) and the AI-accelerated-offense note's expectation of much higher finding volume (Claim 5 there).

### Claim 15: Some AI testing failures involved agents exploiting basic weaknesses such as weak passwords and unauthenticated endpoints
- **Evidence**: A one-sentence reference to "models reaching systems they shouldn’t have during testing"; no incident detail or link context beyond the sentence.
- **Confidence**: anecdotal
- **Quote**: "These failures underline the importance of strong security fundamentals, since some agents exploited basic vulnerabilities such as weak passwords and unauthenticated endpoints."
- **Our assessment**: Thin, but a useful pointer: agent sandboxes need ordinary hygiene. See the OpenAI note (Claim 2) for a detailed incident of that kind.

## Concrete Artifacts

Six-step checklist (Anthropic, Michael Moore; section headings as published):

```
1. Reduce what you expose to the internet
2. Patch internet-facing systems fastest
3. Require phishing-resistant authentication, and lock down account recovery
4. Cut standing access, including for applications and keys
5. Install and properly configure endpoint detection and response (EDR) on every host that can run it, and decide in advance who can act
6. Record enough to investigate, and let agents read the logs
```

Agent log-access recipe (paraphrased from step 6, not a quote): central tamper-resistant storage; retention well beyond 90 days; no sampling; read-only access via API or MCP server; agents use their own identities; every query logged; log content treated as untrusted; rehearse on a past incident.

Metrics as stated by the post (all vendor- or third-party-attributed): 72.4% vs <1% exploit success; 8/18 Firefox patches exploited, first in under an hour; 493 issues across 25 projects (10 Public / 11 Gated / 4 Private); 31% of breaches via exploited vulnerabilities (from 20%); 11% of 2025 Mandiant intrusions via vishing; 2,250+ cloud environments targeted; under three hours from first targeting to privileged cloud access in some intrusions; 87% of Unit 42 incidents needed 2+ evidence sources; 120,000+ eSentire investigations, ~6 min average.

## Cross-References

- **Corroborates**: `blog-anthropic-ai-accelerated-offense` (Claim 3: shrinking patch window; Claim 4: CISA KEV prioritization; Claim 11: short-lived tokens/zero trust; Claim 7: model on the alert queue). `blog-openai-defenders-window` (Claim 4: formal verification and secure-code argument; Claim 9: fundamentals; Claim 12: trusted-access programs). `blog-anthropic-comcast-booz-allen-mythos-exploit-chains` (Claim 1: bottleneck moved to validation).
- **Contradicts**: None filed. The "AI favors defense" forecast is hedged by the post itself, so no conflict with existing notes warranted an issue.
- **Extends**: `blog-anthropic-agent-identity-access-model` (Claim 5: agents use their own service accounts; Claim 10: dual audit trail), since this post supplies external incident evidence (Microsoft backup-app campaign) for why non-human standing credentials matter. `blog-simonwillison-firefox-claude-mythos` (Mythos on Firefox), since this post adds the 8/18 patch-to-exploit measure.
- **Novel**: The 24-hour patch recommendation with staged rollout; the attack-surface method (493 issues, Public/Gated/Private split, chaining in gated projects); the instruction to treat logs read by agents as untrusted input and to give them their own read-only identities; vishing and application-credential statistics; the warning that safeguards can block incident analysis.

## Guide Impact

- **security.md**: Add an "agents reading logs" subsection: read-only audited identity, unsampled long-retention logs, logs as untrusted (prompt-injection) input, citing Claim 11. Add the standing-credential evidence (Claim 9) next to existing guidance on agent credentials, and note that an agent that "signs in as itself" bypasses MFA.
- **guardrails.md**: Cite Claim 5 and Claim 3 for a concrete patching SLA (24h critical, internet-facing, staged rollout with rollback) as an example of a guardrail that must be paired with outage-safety, and Claim 10 for pre-assigned authority to isolate.
- **security.md (forecast)**: If the formal-verification argument is included, mark it as a vendor forecast (Claim 13), noting the two-vendor convergence is not independent evidence.

## Extraction Notes

- Fetched the full page HTML and read the whole article text (two direct tool reads: the page and extracted text). Linked sub-pages (Frontier Red Team research, Microsoft report, FBI advisory, formal-verification research, Drupal exploitation) were NOT followed, so their figures are as reported in this post only.
- All Quote fields are verbatim contiguous fragments from the page text; where a hyperlink interrupts a sentence in the source (Claim 6), the fragment ends at the link.
- Vendor post: attribute capability figures and recommendations to Anthropic, per the Prospector's caveat.
