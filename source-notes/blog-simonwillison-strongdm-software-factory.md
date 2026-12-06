---
source_url: https://simonwillison.net/2026/Feb/7/software-factory/
source_type: blog-post
title: "How StrongDM's AI team build serious software without even looking at the code"
author: Simon Willison
date_published: 2026-02-07
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5216"
---

# How StrongDM's AI team build serious software without even looking at the code

> Willison's first-hand account of StrongDM's "Software Factory" (no human-written, no human-reviewed code) contributes the concrete verification model: scenarios kept as holdouts, a probabilistic "satisfaction" metric, and a Digital Twin Universe of cloned third-party services.

## Source Context

- **Type**: blog-post (visit report plus extended quotation of StrongDM's own post "Software Factories and the Agentic Moment")
- **Author credibility**: Simon Willison, prolific practitioner-commentator on LLM tooling. He visited the StrongDM AI team in October 2025 as one of a small group of invited guests and saw working demos. He did not audit the code or verify StrongDM's outcomes independently.
- **Scope**: StrongDM's two rules and spend heuristic; scenario/holdout validation; the Digital Twin Universe (DTU); named techniques; the Attractor and cxdb repos; Willison's reservations on cost. Not covered: any measured defect rates, production incident data, or what the factory actually shipped to customers. Much of the page quotes StrongDM's wording; the quoted blocks below are StrongDM's words as relayed by Willison, not Willison's own.

## Extracted Claims

### Claim 1: StrongDM's software factory is defined by two rules: code must not be written by humans, and must not be reviewed by humans
- **Evidence**: StrongDM's published description (quoted by Willison) plus Willison's in-person demo in October 2025. The team started with "no hand-coded software" in July 2025.
- **Confidence**: emerging
- **Quote**: "Code must not be written by humans"
- **Our assessment**: A charter, not a result. Willison reports the rule and singles out the second rule as "the most interesting" without endorsing it. Stated as a rule form alongside a kōan ("Why am I doing this?") and a practical form (token spend).

### Claim 2: The no-review rule is the radical one, and it forces the question of how to prove software works
- **Evidence**: Willison's framing; he identifies it as the most consequential open question.
- **Confidence**: emerging
- **Quote**: "This feels like the most consequential question in software development right now: how can you prove that software you are producing works if both the implementation and the tests are being written for you by coding agents?"
- **Our assessment**: Good statement of the verification problem. Also notes the failure mode that agent-written tests can "cheat and assert true". The page poses the question; StrongDM's answer (Claims 3-5) is not proven safe.

### Claim 3: Scenarios stored outside the codebase act like holdout sets, hidden from the coding agents
- **Evidence**: StrongDM's description, inspired by Cem Kaner's scenario testing (2003) per Willison. Willison compares it to an external QA team.
- **Confidence**: emerging
- **Quote**: "We repurposed the word scenario to represent an end-to-end “user story”, often stored outside the codebase (similar to a “holdout” set in model training), which could be intuitively understood and flexibly validated by an LLM."
- **Our assessment**: A concrete mitigation for test-gaming: separate the evaluation set from what the implementer can read. Plausible and borrowed from ML practice, but no data on how well it prevents overfitting. Note "often", not always, and validation is by an LLM judge.

### Claim 4: Success is redefined from a boolean green suite to a probabilistic "satisfaction" metric
- **Evidence**: StrongDM's rationale is that the software they build itself has an agentic component.
- **Confidence**: emerging
- **Quote**: "of all the observed trajectories through all the scenarios, what fraction of them likely satisfy the user?"
- **Our assessment**: Notable shift; fits nondeterministic software. Open issue: "likely satisfy" is judged by an LLM, so the metric's validity depends on judge quality, which the page does not address.

### Claim 5: A Digital Twin Universe of behavioral clones of third-party services lets agents validate beyond production limits
- **Evidence**: Twins of Okta, Jira, Slack, Google Docs, Google Drive and Google Sheets, demoed to Willison. Willison understood the method as dumping full public API docs into the harness and having it build the API imitation as a self-contained Go binary, with a simplified UI on top (his understanding, hedged "As I understood it").
- **Confidence**: emerging
- **Quote**: "We can run thousands of scenarios per hour without hitting rate limits, triggering abuse detection, or accumulating API costs."
- **Our assessment**: Strong, specific, and the most novel idea here. Directly useful: unlimited, safe, failure-injectable test environments. Fidelity to the real services is the open risk; compatibility with real SDKs (Claim 6) is the stated control.

### Claim 6: Fidelity strategy: use popular public reference SDK clients as compatibility targets with a 100% compatibility goal
- **Evidence**: Added by Willison as an update, citing DTU creator Jay Taylor on Hacker News.
- **Confidence**: anecdotal
- **Quote**: "Use the top popular publicly available reference SDK client libraries as compatibility targets, with the goal always being 100% compatibility."
- **Our assessment**: A repeatable, checkable prompting strategy (the SDKs act as an executable spec). Second-hand relay of a forum comment; no fidelity measurements given.

### Claim 7: Cloning a SaaS product at high fidelity was always possible but never economically feasible, and agents change that
- **Evidence**: Quoted from StrongDM's text; Willison calls it a demonstration of how disruptive agent tooling can be.
- **Confidence**: anecdotal
- **Quote**: "Creating a high fidelity clone of a significant SaaS application was always possible, but never economically feasible."
- **Our assessment**: Reasonable economics argument; cost of building the twins is not given.

### Claim 8: StrongDM suggests at least $1,000 per engineer per day on tokens; Willison questions this as a business-model exercise
- **Evidence**: StrongDM's "practical form" statement. Willison added a section after his first version glossed over it: $1,000/day is about $20,000/month per engineer (his arithmetic). He offers no cost data from StrongDM; his only evidence is his own $200/month Claude Max experience.
- **Confidence**: anecdotal
- **Quote**: "If these patterns really do add $20,000/month per engineer to your budget they’re far less interesting to me."
- **Our assessment**: The page gives no evidence that the spend produces proportional value; it is a heuristic of intent, and the author hopes for much lower-spend variants. Treat as a cost ceiling signal, not a recommendation.

### Claim 9: Named techniques: Gene Transfusion, Semports, Pyramid Summaries
- **Evidence**: From StrongDM's techniques page, described by Willison (page not followed by us).
- **Confidence**: anecdotal
- **Quote**: "Pyramid Summaries for providing multiple levels of summary such that an agent can enumerate the short ones quickly and zoom in on more detailed information as it is needed."
- **Our assessment**: Pyramid Summaries is a context-management pattern worth cross-checking against our context chapters; Gene Transfusion (patterns extracted from existing systems) and Semports (direct cross-language porting) are named but only briefly described.

### Claim 10: Attractor is released as a repo with no code, only specification markdown; cxdb is a conventional codebase
- **Evidence**: Willison's description of github.com/strongdm/attractor (three markdown files with a README telling users to feed them to a coding agent) and github.com/strongdm/cxdb (16,000 lines of Rust, 9,500 of Go, 6,700 of TypeScript; an "AI Context Store" holding conversation histories and tool outputs in an immutable DAG).
- **Confidence**: emerging
- **Quote**: "Except the repo itself contains no code at all—just three markdown files describing the spec for the software in meticulous detail"
- **Our assessment**: Spec-as-the-distributed-artifact is a striking data point for spec-driven development. Willison did not inspect output quality from those specs on the page.

### Claim 11: Engineers' role shifts from building the code to building and semi-monitoring the systems that build it
- **Evidence**: Willison's impression from the October 2025 demo by a three-person team (Justin McCarthy, Jay Taylor, Navan Chauhan) formed three months earlier; demos predated the Opus 4.5 / GPT 5.2 releases.
- **Confidence**: anecdotal
- **Quote**: "It felt like a glimpse of one potential future of software development, where software engineers move from building the code to building and then semi-monitoring the systems that build the code."
- **Our assessment**: Author's impression, hedged ("one potential future"). Small team, short observation window, security software built this way was noted as surprising by the author.

### Claim 12: The model-capability inflection that made this viable was identified as late 2024 (Claude 3.5 revision), earlier than the November 2025 consensus
- **Evidence**: StrongDM's catalyst narrative, quoted; Willison contrasts it with the November 2025 Opus 4.5 / GPT 5.2 inflection.
- **Confidence**: anecdotal
- **Quote**: "long-horizon agentic coding workflows began to compound correctness rather than error."
- **Our assessment**: Self-reported rationale; useful as a claimed threshold ("compounding correctness") rather than as a measured one.

## Concrete Artifacts

```
StrongDM rule form (quoted in Willison, 2026-02-07):
Code must not be written by humans
Code must not be reviewed by humans

Practical form:
If you haven’t spent at least $1,000 on tokens today per human engineer, your software factory has room for improvement

Definition of satisfaction (StrongDM, via Willison):
"of all the observed trajectories through all the scenarios, what fraction of them likely satisfy the user?"
```

Workflow as described (paraphrase of the page, Willison's understanding): full public API docs of a service -> agent harness -> self-contained Go binary clone (+ simplified UI) -> scenario tests run as scripts by simulated testers against the clones, using top public SDK clients as compatibility targets.

## Cross-References

- **Corroborates**: `blog-simonwillison-2026-in-llms-so-far.md` (Claim 8) reports the same two rules second-hand and stresses the verification question; this note is the primary-visit account behind it. `blog-fowler-vaccari-tests-as-data.md` (Claim 11) describes agents generating local simulators of external services, the same idea as the DTU.
- **Contradicts**: None filed. The no-human-review rule stands against guides advocating human review of agent output, but the corpus positions it as a stated charter, and no direct opposing claim was checked against a specific numbered claim, so no contradiction issue was filed.
- **Extends**: `blog-addyosmani-software-factories-light-dark.md` (dark-factory term and comprehension debt) and `blog-pragmaticengineer-orosz-openai-software-factory.md` (the dark-factory framing from OpenAI) with the concrete StrongDM design.
- **Novel**: Holdout scenarios, the "satisfaction" metric, the Digital Twin Universe with SDK-compatibility fidelity target, spec-only repo release (Attractor), the $1,000/day spend heuristic and its critique, and the techniques Gene Transfusion / Semports / Pyramid Summaries.

## Guide Impact

- **software-factories chapter**: Add the StrongDM charter (two rules) as the strongest stated dark-factory position, attributed as a charter reported by a visitor, with Willison's reservation on the $1,000/day spend as the author's view.
- **verification chapter**: Add the holdout-scenario + satisfaction-metric model as a pattern for verifying unreviewed agent code, and the DTU as a way to test at volume against clones of third-party services; flag that LLM-judged satisfaction and twin fidelity are unmeasured on this page.
- **Context-management material**: Consider Pyramid Summaries as a named pattern.

## Extraction Notes

- Read the full page (fetched raw HTML and stripped markup so quotes are verbatim, including the curly quotes/apostrophes). Did not follow the linked StrongDM posts, techniques page, or repos; claims about them are as relayed by Willison.
- Several quoted blocks are StrongDM's text, not Willison's; each Claim says so where it matters.
- The $1,000/day section is a later addition to the post, per Willison's own note that he "glossed over this detail in my first published version".
