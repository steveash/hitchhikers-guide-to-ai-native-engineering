---
source_url: https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider
source_type: blog-post
title: "Building a bare-metal cloud provider with 48 people: Railway"
author: Gergely Orosz, interviewing Jake Cooper (Railway founder/CEO)
date_published: 2026-12-09
date_extracted: 2026-12-10
last_checked: 2026-12-10
status: current
confidence_overall: anecdotal
issue: "#5514"
---

# Building a bare-metal cloud provider with 48 people: Railway

> Orosz's 14-point write-up of a podcast with Railway's CEO: founder-reported bare-metal economics, agent-written and formally verified Rust filesystem, post-breach self-red-teaming, and a six-week onboarding plan. All figures are unverified CEO self-reports.

## Source Context

- **Type**: blog-post (episode page for a ~1h38m podcast; the page's "Takeaways" section is Orosz's summary).
- **Author credibility**: Orosz is an established industry journalist. Jake Cooper is the founder/CEO of Railway (5M+ users claimed, <50 staff), so he has firsthand knowledge but a commercial interest. The episode page discloses that Antithesis, a verification vendor Cooper praises, is a sponsor ("Railway is an Antithesis customer, and although I did not ask, Jake enthusiastically mentioned Antithesis during the episode.").
- **Scope**: The readable page covers the 14 takeaways, timestamps and links. The full transcript (shown as a "Transcript" tab) and audio were NOT readable in the fetched HTML, so nuance, caveats and methodology behind figures are not available. Not covered: the breach timeline (see the Railway postmortem note).

## Extracted Claims

### Claim 1: Owned bare-metal servers pay back in ~2.5 months versus the commonly cited four years
- **Evidence**: Founder's own calculation "considering hardware prices and what Railway was charging for its product"; no inputs or spreadsheet shown.
- **Confidence**: anecdotal
- **Quote**: "It reportedly takes four years for a server to “pay back” the investment in it, but Jake ran the numbers and he found it would only take 2.5 months to pay back the cost of each server"
- **Our assessment**: Payback depends on resale pricing (Railway's margin on its own product), utilization and exclusion of staff and datacentre costs. Not generalizable to teams that merely consume cloud. Cooper also says the payback lengthened as hardware prices rose, so the figure is dated.

### Claim 2: Redundant rack design lets a cloud run without onsite engineers
- **Evidence**: Anecdote: an engineer dared Cooper to pull a cable from a production machine and nothing happened.
- **Confidence**: anecdotal
- **Quote**: "They designed their own racks and took the chance to make all components double or triple redundant, like the networking card, CPU, power supply, storage, etc."
- **Our assessment**: A single cable pull is a demo, not a failure-mode test. It is the type of claim the verification stack in Claim 6 is meant to back.

### Claim 3: Agents now dominate Railway usage (70% of users, up from 5% in January)
- **Evidence**: Founder-reported figure; definition of "user" and "agent" not given in the readable page.
- **Confidence**: anecdotal
- **Quote**: "70%of Railway users are AI agents"
- **Our assessment**: Striking if true, but a vendor metric with undefined methodology. The supporting detail is more useful: "managing Railway through Claude or Cursor is far more common now than using the web dashboards", and a public Q&A forum (Central Station) of "hundreds of thousands of documents" that agents were "trained on" is credited for agent recommendations. Suggests agent-legible public knowledge bases influence which tools agents choose.

### Claim 4: AI demand is causing a CPU shortage that raises hardware prices between quote and order
- **Evidence**: Founder report; Orosz links his prior coverage of CPU shortages.
- **Confidence**: anecdotal
- **Quote**: "it’s commonplace that by the time they confirm an order, prices moved up 20-30% from an already recent quote."
- **Our assessment**: Plausible and consistent with a supply-constrained market; single-company observation. Cooper's thesis: "Inference makes tokens. Tokens make code. And code has to be hosted somewhere!"

### Claim 5: Rust is preferred because the compiler gives agents a stronger validation loop
- **Evidence**: Cooper's opinion; Railway runs TypeScript and Go and expects to remove all Go next year.
- **Confidence**: anecdotal
- **Quote**: "During compile time, Rust flags up far more types of error than other languages."
- **Our assessment**: Consistent with the broader "make the machine-checkable surface larger" argument. No Railway data on agent success rates by language.

### Claim 6: Railway combines TLA+, Stateright and Antithesis, and built a custom Rust distributed filesystem with agents and formal verification
- **Evidence**: Tool list and a one-line design description (NVMe write, peer quorum, copy to NAS). No code, spec, bug counts or effort figures in the readable page.
- **Confidence**: anecdotal
- **Quote**: "The team built it using AI agents and formal verification."
- **Our assessment**: One of the few reports of agent-written storage-layer code gated by model checking and deterministic simulation. Unverifiable here; Antithesis sponsorship is a bias flag. Transcript timestamp 59:05 ("Coding agents, sandboxes, and a custom filesystem") would be the place to get detail.

### Claim 7: At hypergrowth companies system design lifespans have shrunk, and tests are now "basically free"
- **Evidence**: Cooper's opinion with rough numbers (18 months to 6-9 months for 1-2 orders of magnitude of growth).
- **Confidence**: anecdotal
- **Quote**: "So, the burden of excellence goes up a lot for the engineering stuff. Also, you should be writing an almost infinite number of tests. They’re basically free now."
- **Our assessment**: Directionally matches the guide's verification emphasis, but "almost infinite tests" ignores review and maintenance cost of generated tests.

### Claim 8: After the October breach, Railway tries to "fight fire with fire": continuous self-attack with abliterated models, reduced access, public disclosure
- **Evidence**: Cooper's retrospective; the page links to the primary postmortem.
- **Confidence**: anecdotal
- **Quote**: "“Fighting fire with fire” like this involves running abliterated models against their own codebase before attackers do."
- **Our assessment**: Concrete defensive practice: use the same unrestricted-model capability the attacker allegedly had. No evidence on findings rate. Pairs with the postmortem's controls (per-build VMs, scoped credentials).

### Claim 9: During the incident Railway paused builds and asked customers to rotate credentials, even though customers could not redeploy with rotated credentials
- **Evidence**: Stated in the episode summary as a discussion topic.
- **Confidence**: anecdotal
- **Quote**: "why the Railway engineering team paused builds while asking customers to rotate credentials, even though it meant customers could not redeploy their services with the rotated credentials!"
- **Our assessment**: A real response trade-off (containment over availability). Detail is in the transcript, not the page.

### Claim 10: Six-week onboarding moves from trivial verifiable tasks to engineers choosing what to build
- **Evidence**: Phase structure described by Orosz.
- **Confidence**: anecdotal
- **Quote**: "Week 5-6: an engineer should be able to answer the question of what the company needs next, and then go and build it."
- **Our assessment**: Concrete, reusable structure (weeks 1-2: five trivial tasks; 3-4: two complex projects to plan plus an oncall shift). No outcome data.

### Claim 11: Standout engineers are defined by taste, structure and agency; AI spend is uncapped
- **Evidence**: Cooper's view; "AI spending without a cap" is a timestamped topic (1:09:41) but the page gives no detail.
- **Confidence**: anecdotal
- **Quote**: "Structure allows creation of good, clear patterns for agents to follow and avoid sloppy code."
- **Our assessment**: "Structure" as an agent-guidance skill matches the guide's harness/context chapters. The unlimited-spend policy cannot be assessed from the page.

### Claim 12: Engineers rarely work weekends; Cooper rejects "996"
- **Evidence**: Cooper tweet cited on the page (Jun 13, 2025, 883K views).
- **Confidence**: anecdotal
- **Quote**: "My hot startup take is that you should almost never work weekends"
- **Our assessment**: Culture claim, low relevance to the guide.

## Concrete Artifacts

```
Onboarding (Orosz summary of Cooper, Railway):
Week 1-2: five onboarding tasks, each trivial enough to validate when finished.
Week 3-4: two more complex projects to plan, and an oncall shift.
Week 5-6: answer what the company needs next, then build it.

Railway verification stack (Orosz summary): Stateright (model checker), TLA+, Antithesis.
Filesystem design: write to NVMe -> quorum from peers -> copy to NAS. Built with agents + formal verification.
Reported metrics (all CEO self-report): payback 2.5 months (vs ~4 years); 70% of users are agents (5% in Jan); CPU quotes rise 20-30% before order; 5M+ users; 48 people.
```

## Cross-References

- **Corroborates**: `failure-railway-october-build-escape-to-kms-decrypt.md` Claim 6 (attacker's alleged use of abliterated models) — this note shows Railway adopting the same capability defensively. `blog-pragmaticengineer-orosz-allen-software-correctness.md` (Antithesis / deterministic simulation as verification) and `blog-fowler-joshi-deterministic-simulation-testing.md` on simulation-based testing of distributed systems.
- **Contradicts**: None found.
- **Extends**: `failure-railway-october-build-escape-to-kms-decrypt.md` — adds founder after-action practices (continuous self-attack, disclosure stance, pausing builds) but not the timeline. `blog-pragmaticengineer-bun-rust-rewrite.md` loosely: both link Rust to agent-driven workflows.
- **Novel**: Bare-metal payback economics for agent-era infrastructure; reported share of platform users who are agents; agent-written formally verified distributed filesystem; the six-week onboarding phases.

## Guide Impact

- **Chapter economics.md**: Optional mention that a vendor reports 20-30% CPU price movement between quote and order and a 2.5-month bare-metal payback, flagged as unverified single-vendor claims.
- **Chapter verification.md**: Add Railway as an example of pairing TLA+/Stateright/Antithesis with agent-written storage code, attributed and caveated (sponsor bias, no metrics).
- **Chapter security.md**: Add "run unrestricted models against your own code before attackers do" as a practice reported by Railway after its breach, linked to the postmortem note.
- **Chapter teams.md**: The six-week onboarding structure could be cited as one example.

## Extraction Notes

- Read the full episode page HTML (14 takeaways, timestamps, links). The transcript was not present in the fetched page, so every claim rests on Orosz's summary, and quotes are from his text, not Cooper's words, except the two passages Orosz quotes directly. Did not follow the linked Railway blog posts; the incident report is covered by the existing note.
- Per Prospector guidance, figures are attributed CEO claims with low confidence.
