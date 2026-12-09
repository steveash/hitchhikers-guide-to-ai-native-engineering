---
source_url: https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory
source_type: blog-post
title: "What's a \"software factory\" anyway?"
author: Gergely Orosz (The Pragmatic Engineer)
date_published: 2026-12-08
date_extracted: 2026-12-09
last_checked: 2026-12-09
status: current
confidence_overall: emerging
issue: "#5485"
---

# What's a "software factory" anyway?

> Orosz traces "software factory" from Bemer's 1968 coinage through Hitachi's and SDC's 1970s attempts (via Cusumano) to 2026's agentic "factories", and argues the term's history shows that training and engineering practice, not automation or centralised process, moved delivery.

## Source Context

- **Type**: blog-post (The Pragmatic Engineer newsletter; paid tier; published 2026-12-08).
- **Author credibility**: Gergely Orosz, ex-Uber engineering manager, author of the largest paid tech newsletter on Substack; already heavily represented in the corpus (e.g. `blog-pragmaticengineer-orosz-openai-software-factory.md`, `blog-pragmaticengineer-orosz-loop-engineering.md`). The historical sections are secondary reporting on Bemer, McIlroy, Cusumano, and a 2018 US DoD report; Orosz's own contribution is the framing and the observation about 2026 tooling.
- **Scope**: Covers sections 1 (1960s-2020 history), 2 (Ralph loops / loop engineering), and the start of 3 (2026 factories, Dex Horthy's dark-factory quote, what Orosz found in OpenAI/Ramp-style systems). **Paywall**: the page cuts off at the heading "4. Vendors start selling software factories". Section 4 onward (Factory/Warp/Entire vendors, Lauren Tan on Grok Bot's 10,000 PRs/month, "dark loops" vs "dark factory" recommendation, closing section) is only known from the post's own bullet outline in the intro, not from body text. Claims about those sections below are marked as outline-only.

## Extracted Claims

### Claim 1: The term "software factory" was coined in 1968 by Bob Bemer as a computer-controlled programming environment with productivity and cost controls
- **Evidence**: Orosz quotes Bemer's paper "The economics of software production". GE exited the computer business in 1970, so it was never built there.
- **Confidence**: settled (primary-source quote, historical fact; note Orosz spells the name "Bremer" once in the text)
- **Quote**: "A factory … has measures and controls for productivity and quality. Financial records are kept for costing and scheduling. Thus, management is able to estimate from previous data."
- **Our assessment**: Useful provenance. The original vision is tooling plus measurement and estimation, not code generation, which reframes today's usage of the term.

### Claim 2: Hitachi's first software factory worked when it focused on standardised practice and training, with late-project rate falling from 74% (1970) to 7% (1974)
- **Evidence**: Hitachi standardised program design and trained programmers and managers; figures cited by Orosz (sourced to Cusumano's research, though the specific page does not cite the figures' origin inline).
- **Confidence**: emerging (secondhand figures, plausible, not independently verified here)
- **Quote**: "Training up programmers to follow “standard” practices worked surprisingly well."
- **Our assessment**: The "10x improvement" is Orosz's own characterisation of the 74%→7% drop. It is a striking data point for "practices over automation", but it is a 1970s Japanese firm, a different era and a very different task mix. Treat as analogy, not proof for AI-era factories.

### Claim 3: Adding tooling at Hitachi did not improve on-time delivery; late projects hovered at 13-19% from 1976 to 1985, worse than the 1974 low
- **Evidence**: Orosz's account of Hitachi's late-1970s investment in design, documentation, and production-control tools.
- **Confidence**: emerging
- **Quote**: "Interestingly, this investment did not decrease project delivery: between 1976 and 1985, the rate of late projects consistently hovered at around 13-19%"
- **Our assessment**: Correlation only; other variables (project scale, scope growth) are unaddressed. Still, it is the only quantified "tools did not beat training" datapoint in our corpus.

### Claim 4: SDC's 1976-78 "Software Factory" delivered 9 of 10 projects on time, then failed on the LAPD project because of missing domain knowledge and requirements scope creep, not tooling
- **Evidence**: Cusumano's paper "Factory Concepts and Practices in Software Development", quoted by Orosz; the requirements analysis alone took two years and the factory hardware was outdated by the time the spec was done.
- **Confidence**: emerging (published research, relayed by a journalist)
- **Quote**: "To complete [the LAPD police system], SDC reverted to its former job-shop structure and created a dedicated project team of the best people available."
- **Our assessment**: Maps directly to today's "specs and domain understanding are the bottleneck" argument. Notably, SDC's recovery was dedicated teams close to the customer, not better automation.

### Claim 5: Cusumano found every firm attempting factory concepts hit problems (IBM, SDC, Hitachi, Fujitsu, Toshiba)
- **Evidence**: Orosz block-quotes Cusumano's summary with per-firm failure modes: IBM's coordination and centralisation difficulties, SDC's requirements trouble, Hitachi's failure to reuse components or adopt one methodology, Fujitsu letting factory staff do more design, Toshiba tolerating per-department variation.
- **Confidence**: emerging
- **Quote**: "Every firm attempting to introduce factory concepts and practices encountered problems."
- **Our assessment**: Strong historical base rate against the "centralise and standardise everything" form of factory. Does not by itself say agentic factories will fail, since the mechanism (human programmers' variability) differs.

### Claim 6: By 2020 CI/CD, automated testing, and static/dynamic/fuzz testing already delivered much of the 1970s factory vision, and a 2018 US DoD report called these "software factories"
- **Evidence**: Quoted DoD 2018 report. Orosz adds that he does not recall anyone in tech calling CI/CD and testing "software factories" at that time.
- **Confidence**: settled for the DoD usage; anecdotal for Orosz's recollection
- **Quote**: "Modern commercial software development best practices use software factories, which are a set of software tools that programmers use to write their code, confirm it meets style and other requirements, collaborate with other members of the programming team, and automatically build, test, and document their progress."
- **Our assessment**: Supports the framing that agentic factories sit on top of an existing CI/CD and verification substrate rather than replacing it.

### Claim 7: Ralph loops and "loop engineering" were short-lived because harnesses absorbed the functionality behind simple commands
- **Evidence**: Orosz quotes his own earlier loop engineering article and Huntley's one-line Bash loop.
- **Confidence**: emerging
- **Quote**: "Then, Codex, Claude Code, and other AI harnesses built this functionality and abstracted it behind a simple command."
- **Our assessment**: A useful lifecycle observation: patterns that start as user-built scaffolding get absorbed into harnesses. Worth keeping in mind for how long any factory-component advice stays relevant.

### Claim 8: The 2026 "software factories" at OpenAI, Ramp, Uber, Stripe, Monzo look like improved developer tooling plus more automation, not a new category
- **Evidence**: Orosz's own assessment after listing cloud coding harnesses, AI code review, Ramp's Inspect review agent, agentic deploys/feature-flag rollouts, production-log monitoring, and oncall helpers.
- **Confidence**: emerging (reporter's synthesis)
- **Quote**: "What I saw was improved developer tooling, which is impressive in itself and results in a lot more code generated by AI agents, and much faster."
- **Our assessment**: A deflationary but credible read from someone who visited these companies. Consequence he draws: more code to review and renewed appetite for formal verification.

### Claim 9: A fully dark software factory built by Dex Horthy worked for a few months, then the codebase became too complex to understand and bugs could not be fixed, so it was discarded; the sustainable form is "dark loops" with humans kept in the loop
- **Evidence**: Orosz's account of the July 2026 podcast, with a long Horthy quote.
- **Confidence**: anecdotal (one team's experience, consistent with other notes)
- **Quote**: "In the micro, you can have many loops that are ‘dark.’ For example, if the code review agent comes back with a problem, you loop that back to the builder agent, and fix it. And that’s a dark loop. You don’t need a human loop for that."
- **Our assessment**: Corroborates existing HumanLayer/Horthy notes; adds the explicit "dark loop" vs "dark factory" vocabulary that Orosz's outline says he recommends (the recommendation text itself is paywalled).

### Claim 10 (outline-only, paywalled): The factory era faded in the 1970s when focus moved to good engineering practice, and Lauren Tan argues Grok Bot reached 10,000 PRs/month through rigor, static analysis, verification and formal methods, so the term should be retired
- **Evidence**: Only the intro bullet summary is visible; body text not readable.
- **Confidence**: anecdotal (unverified; body not read)
- **Quote**: "She says the “software factory” phrase should be retired."
- **Our assessment**: Do not cite figures or reasoning from this section until the full article or Tan's own writing is mined. Flag as a follow-up source candidate.

## Concrete Artifacts

```
Data as reported by Orosz (citing Cusumano) — share of projects late:
  Hitachi 1970: 74%
  Hitachi 1974: 7%   (after standardisation + training, little automation)
  Hitachi 1976-1985: ~13-19%  (after investing in design/documentation/production-control tools)
SDC Software Factory 1976-78 (Santa Monica, ~200 programmers): 10 projects, 9 on time;
  10th (LAPD) broke it: 2 years of requirements analysis alone.
```

```
while :; do cat PROMPT.md | claude-code ; done
— Geoffrey Huntley's "Ralph" in its purest form, quoted by Orosz.
```

## Cross-References

- **Corroborates**: `talk-horthy-aiewf-why-software-factories-fail.md` Claim 3 and `blog-humanlayer-wsff-why-software-factories-fail.md` Claim 2 (HumanLayer's July 2025 lights-off attempt ended in a rewrite), which this note's Claim 9 retells from the podcast. `blog-addyosmani-software-factories-light-dark.md` Claim 2 (dark factory = shipped code no human has read) and Claim 10 (engineers own the outer loop) align with Horthy's "dark loops" framing. `blog-pragmaticengineer-orosz-openai-software-factory.md` is the OpenAI deepdive Orosz refers to in Claim 8.
- **Contradicts**: none found. Nothing in the existing factory notes asserts that centralised automation succeeded historically.
- **Extends**: `blog-pragmaticengineer-orosz-loop-engineering.md` (Orosz's loop engineering piece, which this article quotes and says the term faded); `blog-simonwillison-strongdm-software-factory.md` and `blog-danshapiro-five-levels-dark-factory.md` by adding historical context.
- **Novel**: The 1968 Bemer coinage, the Hitachi on-time-delivery figures, the SDC/LAPD failure mode, Cusumano's per-firm failure list, and the DoD 2018 usage of "software factory" for CI/CD are not in our corpus.

## Guide Impact

- **`guide/software-factories.md`**: Add a short historical-context paragraph citing this note: prior factory attempts (Hitachi, SDC) improved on-time delivery via standardisation/training and broke on requirements/domain knowledge, which parallels the existing "why factories fail" argument that verification and human judgment, not generation, are the constraint. Present the Hitachi numbers as secondhand analogy.
- **`guide/software-factories.md`**: Consider adopting the "dark loop vs dark factory" vocabulary (Horthy via Orosz) alongside the Osmani framing already cited.
- **`guide/teams.md`**: Possible one-line note that training and standardised practice, not tooling, produced the largest historical gains; low priority and analogical.

## Extraction Notes

- The live page is paywalled after the heading for section 4; the visible body was read via the public feed content and a live fetch, and both end at the same point. Claim 10 relies on the intro outline only.
- Quotes were copied from the feed text; curly quotes are as in the source. Cusumano and Bemer quotes are as quoted by Orosz, not checked against the original papers.
- Follow-up candidates: Cusumano's "Factory Concepts and Practices in Software Development" (IEEE Annals, 1991) and Lauren Tan's writing on Grok Bot.
