---
source_url: https://ghuntley.com/agony/
source_type: blog-post
title: "automatically verifying software via loops of agony"
author: Geoffrey Huntley
date_published: 2026-12-14
date_extracted: 2026-12-14
last_checked: 2026-12-14
status: current
confidence_overall: anecdotal
issue: "#5608"
---

# automatically verifying software via loops of agony

> Huntley argues that instead of formal methods, teams should build a property catalog with Antithesis's open skill packs, write property-based tests with Hegel/Bombadil, and let a swarm of agents inject faults to find counterexamples. The agent must report only (one markdown file per fault), never fix.

## Source Context

- **Type**: blog-post
- **Author credibility**: Geoffrey Huntley, a prolific practitioner of agentic coding (Ralph loops) and author of several existing notes in this corpus. He says he worked "under the Antithesis CEO Will Wilson" for five months. The post states he **no longer works at Antithesis** as of the previous week and has joined Shopify. The Prospector's triage said he works for Antithesis, but the post itself says otherwise. His affiliation is still relevant: the recommended tooling (Hegel, Bombadil, antithesis-skills) is Antithesis's, the post is favourable to the company, and it ends with a promotion for Rewind VM.
- **Scope**: Covers the case against formal methods for most teams, the role of property-based testing, the Antithesis skill packs, and one long "chaos testing" prompt. It has no measurements, no bug counts, no named projects tested and no run logs. It does not cover how to triage the produced faults beyond "decide what to do next".

## Extracted Claims

### Claim 1: Few people have real formal-verification experience, so "formal methods" claims deserve skepticism
- **Evidence**: Authority and anecdote only; no data on practitioner counts.
- **Confidence**: anecdotal
- **Quote**: "the number of folks with real formal verification experience is exceptionally, exceptionally, exceptionally small"
- **Our assessment**: Directionally plausible and consistent with Wayne's view (see Cross-References). The "litmus test" (ask "What kind?") is a useful heuristic, but the claim is rhetorical rather than measured.

### Claim 2: Formal proof gives weak feedback; falsification via random testing is what unblocks a stuck verifier
- **Evidence**: Argument via QuickChick in the Rocq ecosystem. The passage appears to be quoted from Hillel Wayne's blog post "Test, don't (just) verify" (the Antithesis blog), which is embedded in the page.
- **Confidence**: emerging
- **Quote**: "the absence of a proof does not imply that a theorem is wrong, but the witness of a violation of the theorem definitely does"
- **Our assessment**: Sound logically. It supports property-based testing as the pragmatic alternative to proofs. It is a secondhand excerpt from Wayne, so Wayne's own writing is the better citation.

### Claim 3: Property-based testing beats example-based tests because examples only check what you specify
- **Evidence**: Assertion; PBT is well established.
- **Confidence**: settled
- **Quote**: "The problem with example based tests (unit tests) is that they only test what you specify, so edge cases slip through."
- **Our assessment**: Agree. Not novel, but it frames the rest of the pattern.

### Claim 4: Current models are poor at writing good properties because they must infer what matters in the domain; the human supplies the domain invariant
- **Evidence**: Author's experience; example of payment processing (charged once, refunded once).
- **Confidence**: anecdotal
- **Quote**: "these models currently suck at writing properties"
- **Our assessment**: Matches Wayne's note, Claim 9 (LLMs write weak properties). Together these suggest the human's job shifts to naming invariants. The payment example is a concrete illustration the guide can reuse.

### Claim 5: Skill packs (hegel-skill, Bombadil skills, antithesis-skills) steer an LLM toward better property tests and produce a property catalog by walking the codebase
- **Evidence**: Links to public GitHub repos (hegeldev/hegel-skill, antithesishq/bombadil .agents/skills, antithesishq/antithesis-skills) and an example scratchbook in ghuntley/overalls. No evaluation of the quality of the catalogs is given.
- **Confidence**: anecdotal
- **Quote**: "Both Hegel and Bombadil come with skill packs that help steer the LLM when authoring tests with the libraries. You should use them."
- **Our assessment**: A concrete, checkable pointer. The effectiveness is unverified, and the vendor is the affiliation named in the post. The two-stage approach (catalog first, then tests) is the useful structure.

### Claim 6: A single prompt, run in a few loops, can drive a swarm of agents to chaos-test existing software and surface counterexamples
- **Evidence**: The prompt is reproduced in full on the page. No outputs, bug counts or example faults from running it are reported.
- **Confidence**: anecdotal
- **Quote**: "If you aren't doing Jepsen-style work, then you can verify existing software through a singular prompt in this manner once you have your catalogue:"
- **Our assessment**: The prompt is a copyable artifact. The claim that it "finds gold" is untested in the post. Note it relies on `sudo` install rights and unrestricted CPU/memory/disk/network faults, so it needs an isolated sandbox.

### Claim 7: Report-only constraint: the agent must not fix problems it finds but write one markdown report per fault so a human decides next steps
- **Evidence**: Appears in both the short prompt and the long prompt; no discussion of why.
- **Confidence**: anecdotal
- **Quote**: "Do not fix problems surfaced by authoring the property based tests but instead create a report in markdown one per issue detected in faults/<issue-name>.md."
- **Our assessment**: A good pattern: it keeps the discovery agent from "fixing" the test or hiding the failure. Note a path inconsistency: the first prompt says `faults/<issue-name>.md`, the second `fault/<*.md>`. The rationale is inferred, not argued in the post.

### Claim 8: Agents should be confined to the machine; outbound network access should be restricted during fault injection
- **Evidence**: Instruction inside the long prompt.
- **Confidence**: anecdotal
- **Quote**: "Don't go external from the machine where we're doing this agony."
- **Our assessment**: Sensible containment given that the prompt gives the agent sudo and licence to drop networks and tear disks. The post never says what sandbox to use.

### Claim 9: Serious distributed systems should use the Antithesis platform; everyone else can shake existing software with the right techniques instead of formal methods
- **Evidence**: Authority/product recommendation; the post notes the platform is "expensive".
- **Confidence**: anecdotal
- **Quote**: "all you really need to do is shake the trees of your existing software with the right techniques, and you will find gold."
- **Our assessment**: Plausible as a low-cost approach, but unevidenced here. The author's prior affiliation applies to the platform recommendation.

### Claim 10: The loop costs roughly $10k+ in tokens
- **Evidence**: A single throwaway line with no measurements.
- **Confidence**: anecdotal
- **Quote**: "Run that in a couple of loops and kiss $10k+ USD goodbye in tokens."
- **Our assessment**: Per the Prospector's guidance, treat as unsupported; recorded only so the Assayer sees it was seen and deliberately not extracted as a finding. The catalog skill is also described as one that "will blast thousands of dollars' worth of tokens", likewise unmeasured.

## Concrete Artifacts

Short prompt (Huntley, "you need a property catalog" section):

```
Utilize the antithesis-research skill and generate a property catalog. Use as many agents as you desire to create the catalog and when the catalog exists create property based tests in [Hegel|Bombadil] using the [Hegel|Bombadil] skill packs. Do not fix problems surfaced by authoring the property based tests but instead create a report in markdown one per issue detected in faults/<issue-name>.md.
```

Long chaos-testing prompt is given in the source under "verifying existing software". Its structural elements, paraphrased (not a quote): swarm agents that communicate; run on Linux against the property-based tests; inject faults (clock skew, disk tearing/IO drops, network drops via netem, CPU and memory pressure); may install anything via sudo; use the Antithesis and Hegel/Bombadil skills but do not run a workload on the Antithesis platform; report each finding as a separate markdown file in `fault/<*.md>` rather than fixing; restrict outbound network.

Tooling referenced: Hegel (Rust property-testing engine with FFI adapters), Bombadil (property testing for web/terminal UIs), antithesis-skills (`antithesis-research` skill), hegeldev/hegel-skill, Rewind VM (deterministic KVM VMs; promotional ps).

## Cross-References

- **Corroborates**: `blog-pragmaticengineer-orosz-wayne-formal-methods` Claim 7 (property-based testing as the practical technique for most engineers) and Claim 9 (LLMs generate weak properties); the post's Claim 4 matches the latter. `blog-pragmaticengineer-orosz-allen-software-correctness` Claim 6 (a property-based workload is inputs plus validation).
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-ghuntley-engineer-away-slop` Claims 6, 8 and 9 (deterministic testing and Antithesis as part of software factories); this post adds an actionable prompt and workflow. Also see that note's Claim 11 on Huntley's Antithesis disclosure; this post reports he has since left.
- **Novel**: The report-only agent constraint (one markdown file per fault, no fixes); a copyable property-catalog-then-PBT prompt; the use of vendor skill packs for property authoring; agent-driven chaos testing with sudo inside a self-contained machine.

## Guide Impact

- **`guide/verification.md`**: Add a short sidebar or example: a property-catalog-first workflow followed by agent fault injection, citing this note as an anecdotal source, with the Wayne note for the PBT rationale. Flag that effectiveness is unmeasured.
- **`guide/guardrails.md`** (possible): The "report, don't fix" constraint is a candidate pattern for adversarial or discovery agents; it separates finding from fixing.
- **`guide/software-factories.md`**: Add this as a concrete instance of the adversarial-verification stage referenced via `blog-ghuntley-engineer-away-slop` Claim 9. Do not cite the $10k figure.
- Record the vendor affiliation (Antithesis tooling; Rewind VM promotion) wherever this source is cited.

## Extraction Notes

- Read the full post from raw HTML (curl), so quotes were copied from the page text. Embedded excerpts (Wayne's blog, an X image, social embeds) were not followed. The linked GitHub repos and Antithesis blog post were not read in this pass.
- The page's long prompt contains profanity; excerpted only structurally.
- Discrepancy with triage: triage says the author works for Antithesis; the post says he left the week before publication and joined Shopify. Both facts are recorded above.
- The source is thin on evidence: no results or measurements are provided, so confidence is anecdotal throughout.
