---
source_url: https://ghuntley.com/unikernels/
source_type: blog-post
title: "unikernels were hard. key word: were."
author: Geoffrey Huntley
date_published: 2026-10-11
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: anecdotal
issue: "#4059"
---

# unikernels were hard. key word: were.

> Opinion piece arguing that removing the shell and interpreter from an application turns a drive-by RCE into a targeted attack, plus a single anecdote (an agent porting `mkfs.xfs` to Rust against the original tool as an oracle) supporting "if you have an oracle, porting is a loop."

## Source Context

- **Type**: blog-post (write-up of a conversation with Justin Cormack, formerly of MirageOS / Unikernel Systems; Cormack's edited transcript is published separately in his newsletter, not read here)
- **Author credibility**: Geoffrey Huntley, prolific practitioner-blogger on agentic coding (Ralph loops). Opinion plus personal anecdote; no measurements.
- **Scope**: Why unikernels are viable again, the attack-surface argument, porting libraries with agents, S3-as-primary-storage, Nix tests and overlays. **The post is partly paywalled**: the free portion ends at the start of the "if you care about security, you have two choices" section, so that section's conclusion was not read.

## Extracted Claims

### Claim 1: Unikernels were hard because of missing libraries and tooling; AI has removed that friction because the "hard" concepts are now in the model weights
- **Evidence**: Author's 2015 experience with MirageOS; Cormack's recollection that Mirage had TCP and HTTPS stacks but almost nothing for storage and pulled drivers from NetBSD. No evidence of a recent agent-built unikernel is given.
- **Confidence**: anecdotal
- **Quote**: "These hard concepts are now in the model weights. All you've got to do is prompt for them and, cognitively, get rid of the dogma that they're hard."
- **Our assessment**: Plausible framing ("dogma about hard tech is stale") but asserted, not demonstrated. Same speculative stance as readable-explainable Claim 6.

### Claim 2: Removing the shell and interpreter turns a drive-by RCE into a targeted attack, because the model has nothing to act on
- **Evidence**: Reasoning only. Argument: attackers popping a userland app get a shell; with no shell/interpreter there is no "next hop" and nothing for model weights to drive.
- **Confidence**: anecdotal
- **Quote**: "if there's no shell and no interpreter, there's nothing in the model weights that knows what to do next."
- **Our assessment**: A useful threat-model framing for Ch06 (reduce what a compromised process can do, not just what an agent may do), but unmeasured. Assumes the attacker's capability is bounded by available tooling, which a capable attacker model could weaken by supplying its own payloads.

### Claim 3: Counterpoint (Cormack): attack-surface reduction claims are fuzzy; Linux containers without a shell still have interpreter-like paths and memory-safety gadgets
- **Evidence**: Expert objection from Justin Cormack, relayed by the author; no data.
- **Confidence**: anecdotal
- **Quote**: "You can execute a new program without a writable filesystem. You've still got memory safety and gadgets to worry about."
- **Our assessment**: Strong, specific objection the author concedes ("All true") but answers only with a historical trend argument (see Claim 4). Net: the claim in Claim 2 is contested by an informed party and unresolved.

### Claim 4: Industry history shows a steady move toward shrinking the attack surface (no compiler in production, build vs. production containers, Chainguard); unikernels are the end of that trajectory
- **Evidence**: Author's recollection of the SunOS/cgi-bin-era adage and later practices.
- **Confidence**: anecdotal
- **Quote**: "We keep chipping away at the attack surface, instead of going in the opposite direction and ensuring there is no attack surface."
- **Our assessment**: Reasonable historical narrative; does not rebut Cormack's specific technical points.

### Claim 5: Missing-library objections to unikernels disappear because an agent can run a loop to port the library from another language
- **Evidence**: One-sentence assertion (porting a Go Stripe library to OCaml). No evidence offered.
- **Confidence**: anecdotal
- **Quote**: "Now? Run a loop to port the Go library to OCaml. Here you go: Stripe in a unikernel."
- **Our assessment**: Unsupported; do not generalize. Payment-library correctness and security are exactly where an unreviewed port is risky.

### Claim 6: An agent wrote `mkfs.xfs` in Rust with byte-for-byte identical output in a few hours, using the original tool as a golden oracle
- **Evidence**: Anecdote from Cormack (building minimal Linux appliance images). Agent reverse-engineered on-disk formats one by one, with tests across block sizes. No repo, code, or timing breakdown linked in the free portion.
- **Confidence**: anecdotal
- **Quote**: "he sat down with an agent and had it write mkfs.xfs in Rust, producing byte-for-byte identical output, with every flag interpreted."
- **Our assessment**: A concrete, plausible data point for oracle-driven porting; secondhand and single. Corroborates the "verifiable output makes porting easy" pattern.

### Claim 7: If you have an oracle, porting is a loop (generate inputs, run both implementations, diff, port the tests across, automate)
- **Evidence**: Mechanism described from the mkfs.xfs example.
- **Confidence**: emerging
- **Quote**: "That works because the original tool is a golden oracle. Generate filesystems at different sizes with both implementations and diff them. Port the tests across. Automate it."
- **Our assessment**: A crisp statement of differential testing as the verification backbone for ports; matches readable-explainable Claim 8. Limit: only works where the original is available and deterministic.

### Claim 8: S3 as primary storage with local NVMe cache and LRU fills the unikernel storage gap, if latency isn't the constraint
- **Evidence**: Cites the turbopuffer approach; Cormack is also an "S3 for everything" fan.
- **Confidence**: anecdotal
- **Quote**: "As long as latency isn't the constraint, you get infinite storage with multi-user access, and you can build everything on it."
- **Our assessment**: Architecture opinion, peripheral to the guide.

### Claim 9: NixOS machine tests and Nix overlays let agents test fleet interactions and patch upstream problems as first-party source
- **Evidence**: Cormack's agent built all tests into flakes when prototyping an OS; asserted benefits of overlays.
- **Confidence**: anecdotal
- **Quote**: "Agents need the ability to modify the world as first-party source, not as third-party bundled binaries."
- **Our assessment**: Repeats blog-ghuntley-patch-the-planet and blog-ghuntley-nix-overlay-agent-environments; the machine-test mention is the only slightly new element.

## Concrete Artifacts

No code or configs in the free portion. The only concrete procedure is the oracle-port loop (from the post):

```
Generate filesystems at different sizes with both implementations and diff them.
Port the tests across. Automate it.
(Source: ghuntley.com/unikernels/, "you can just port the missing libraries now")
```

## Cross-References

- **Corroborates**: `blog-ghuntley-readable-explainable.md` Claim 8 (porting is easy when verifiable); this post adds a concrete example (mkfs.xfs) and the "oracle" framing.
- **Contradicts**: None filed. Cormack's pushback is an internal disagreement within the post (Claims 2 vs 3), recorded as opinion, not a corpus contradiction.
- **Extends**: `blog-ghuntley-readable-explainable.md` Claim 6 (unikernels / deleting the OS layer) with the attack-surface argument and its rebuttal. Also overlaps `blog-ghuntley-patch-the-planet.md` and `blog-ghuntley-nix-overlay-agent-environments.md` (Nix overlay section; not re-extracted) and mentions in `blog-ghuntley-agency-nobody-types-code.md`.
- **Novel**: The "no shell/interpreter means model weights have nothing to act on" threat-model argument with a named expert counterpoint; the mkfs.xfs oracle anecdote.

## Guide Impact

- **Chapter 06**: Could add, as a clearly labeled opinion, the minimal-runtime argument (remove shell/interpreter so a compromised process gives an attacker model nothing to drive), alongside Cormack's counterpoint that interpreter-like paths and memory-safety gadgets remain. Not evidence-grade.
- **Chapter 03**: Can cite the mkfs.xfs port as one anecdote for "a golden oracle plus differential tests turns porting into a loop"; do not generalize beyond oracle-available cases.

## Extraction Notes

- Paywalled: the post's final section ("if you care about security, you have two choices") is cut off for non-subscribers; the free text ends after a sentence about two generations of developers not knowing unikernels. The post's chapter links and Cormack's transcript were not read.
- Header date shows 11 Oct 2026; the feed entry listed 10 Oct GMT. Used the page date.
- Scoped as a standalone note since the attack-surface argument is a distinct claim, per the triage suggestion.
