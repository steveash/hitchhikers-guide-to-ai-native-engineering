---
source_url: https://fion.ac/jellyfish.pdf
source_type: paper
title: "Artificial Intelligence in the Firm: Bottlenecks in Software Production"
author: Fiona Chen, James Stratton (Harvard University)
date_published: 2026-11-19
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5263"
---

# Artificial Intelligence in the Firm: Bottlenecks in Software Production

> A Harvard job-market paper using Jellyfish data (445M work events, 720,542 workers, 655 firms) finds that AI assistants and agents raise code output substantially (agents: +35.7% PRs opened) but final software output barely moves (Jira issues resolved +13.7%, borderline significant), with code review identified as the bottleneck (agents: time from PR submission to merge +56.1%).

## Source Context

- **Type**: paper (economics job-market paper; version "Current: November 19, 2026", first version January 7, 2026; 122 pages including appendices). Not peer-reviewed at time of extraction.
- **Author credibility**: Fiona Chen and James Stratton, Harvard University; acknowledgements thank Brynjolfsson, Chetty, Katz, Pallais, Shapiro and others. Funded by the Stripe Economics of AI Fellowship, Harvard Kennedy School, and Schmidt Sciences. Data partner is Jellyfish; the paper states the manuscript "was reviewed by the data partner solely to verify that it does not disclose proprietary information".
- **Scope**: Firm-level staggered difference-in-differences on adoption of AI coding *assistants* (Copilot, Cursor; available from Feb 2023) and *agents* (from Nov 2024; Claude Code, Cursor Agent, Devin, Copilot agent), outcomes drawn from GitHub, Jira and Google Calendar, effects over the first ~12 months post-adoption. Plus a calibrated production model and 5-year simulation. Sample is largely medium-to-large established firms. Does NOT measure code quality in production beyond Jira bug-report counts, does not isolate individual developers' speed on controlled tasks, and the agent effect is the added effect of agent adoption relative to assistant adoption.

## Extracted Claims

### Claim 1: AI substantially increases code output but has small effects on final software output and no detectable employment effect; code review becomes the bottleneck
- **Evidence**: Staggered DiD across 655 firms; event-study coefficients 12 months after adoption. Headline contrast is PRs opened vs Jira issues resolved (agents: +35.7% vs +13.7%, and the paper "can rule out increases larger than 30.7%" on issues).
- **Confidence**: emerging
- **Quote**: "AI substantially increases code output but has small effects on final software output and no detectable effect on employment. Code review becomes the bottleneck."
- **Our assessment**: Strongest large-N firm-level evidence in the corpus for the "code gets written faster, but throughput doesn't follow" thesis. Caveat: many key coefficients are "marginally insignificant" by the authors' own wording, so the claim is "smaller and noisy", not "zero".

### Claim 2: Assistants raise code output moderately and agents add substantially more on top (12 months post-adoption)
- **Evidence**: Lines of code: assistants +30.4% (1,045.9 lines/worker-month on baseline 3,445.3, marginally insignificant), agents +44.0% (baseline 4,806.1, marginally insignificant). Commits: +16.8% / +36.0% (significant). PRs opened: +20.9% (0.734 on baseline 3.52) / +35.7% (1.73 on baseline 4.83), both significant. Raw medians: lines of code per worker-month 3,115→4,424 after assistants, 3,679→6,482 after agents.
- **Confidence**: emerging
- **Quote**: "AI agents lead to larger additional increases in all three measures — 44.0% for lines of code, 36.0% for commits, and 35.7% for pull requests opened."
- **Our assessment**: Consistent with prior productivity literature the authors benchmark against (their Appendix Figure A9). Lines of code is the weakest of the three (insignificant, verbosity-prone); commits and PRs are the more trustworthy signals.

### Claim 3: Final software output barely changes — Jira issues and epics resolved show near-zero effects for assistants and modest, borderline-significant effects for agents
- **Evidence**: Assistants: issues −1.5% (−0.027 on baseline 1.80), epics +3.4% (baseline 0.095). Agents: issues +13.7%, epics +18.0%, both marginally insignificant; upper bounds +30.7% and +41.5%. LLM-labelled and supervised-predicted issue size show no compositional shift (so the null is not just bigger tickets). Bug reports per worker show no significant change.
- **Confidence**: emerging
- **Quote**: "The effects from AI agents are slightly larger — 13.7% on issues and 18.0% on epics — with the effect of agents on issues resolved being borderline significant."
- **Our assessment**: Jira "resolved" is a proxy for deployed work and could be under-recorded when teams speed up (the authors acknowledge this, and lean on epics as less susceptible). Confidence intervals are wide enough that a 20-30% output gain from agents is not ruled out.

### Claim 4: Agent adoption lengthens review — time-to-merge +56.1%, both from waiting for a reviewer (+59.9%) and from longer active review (+58.5%)
- **Evidence**: Time from PR submission to merge up 1.99 days on a 3.56-day baseline. Backlog (waiting) up 1.67 days on 2.78; active review up 2.33 days on 3.98 (computed on PRs with ≥1 comment). Assistants show no significant effect on any review margin, which the authors attribute to their smaller code-volume effect.
- **Confidence**: emerging
- **Quote**: "the average time from the code’s review submission to its merge increases by 56.1%."
- **Our assessment**: The only measured number for review slowdown at firm scale in the corpus. The paper reads the two components as two mechanisms: capacity constraint (backlog) and lower code quality entering review (active review time). Note this is a different figure from secondary coverage reporting "+49% time to merge" — see Extraction Notes.

### Claim 5: Reviewers request more changes on agent-era code: comments per PR +38.6%; share of PRs with ≥1 comment +13.1%; blocked share +1.07pp (both marginally insignificant)
- **Evidence**: Comments per PR +0.629 on baseline 1.63 (significant). Share of PRs blocked by formal change request: 2.77% baseline, +1.07 percentage points (38.5%). Share with at least one comment: 35.17% baseline, +4.61pp. PR size (lines added per PR) shows no significant change, ruling out "bigger PRs" as the explanation.
- **Confidence**: emerging
- **Quote**: "the number of comments on each code change increases by 38.6%."
- **Our assessment**: Supports "AI-generated code needs more correction in review" (review intensity up), but is observational and cannot separate lower code quality from reviewers scrutinizing AI code harder.

### Claim 6: Only ~62.7% of the extra PRs opened after agent adoption get merged, versus an 86.1% baseline merge rate
- **Evidence**: Merged PRs per worker-month +26.0% (1.08 on baseline 4.16) vs PRs opened +35.7%. For assistants the extra PRs are merged at roughly the baseline rate (79.2% vs 85.4%).
- **Confidence**: emerging
- **Quote**: "only about 62.7% of the additional pull requests opened following agent adoption are merged, well below the 86.1% of pull requests merged at baseline."
- **Our assessment**: A crisp, reusable statistic: the marginal agent-written PR is far less likely to land. Could reflect rejection, abandonment, or still-in-queue PRs at the 12-month horizon.

### Claim 7: AI code-review tools are widely adopted but have not removed the human bottleneck
- **Evidence**: As of July 2026, 79.1% of firms had used AI tools in code review, yet only 23.3% of review comments are AI-generated and only 10.8% of PRs receive at least one AI-generated comment. Detection is from bot accounts (e.g. coderabbitai[bot], Greptile, Copilot Reviewer, Cursor Bug Bot) and commit signatures.
- **Confidence**: emerging
- **Quote**: "79.1% of firms have adopted AI code review tools, but still largely keep humans in the loop, with the overwhelming majority of reviews and comments being written by humans."
- **Our assessment**: Useful counterweight to claims that AI review dissolves the bottleneck. Measured through Aug 2026; usage is moving fast so the 23.3% share is a snapshot. Detection relies on visible bot traces and may undercount.

### Claim 8: Reviewers are not fungible — review depends on codebase familiarity and seniority, which is why labor cannot freely shift to review
- **Evidence**: 82.8% of reviews are in a codebase where the reviewer previously committed or opened a PR (vs 17.2% if assigned at random within firm-month). Senior engineers do 75.7% of reviews of senior-authored PRs vs 32.8% for junior-authored. Heterogeneity: in the top tercile of repositories, agent time-to-merge rises 69.7% (vs 25.4% bottom tercile) while PRs/worker rise 30.0% (vs 64.3%).
- **Confidence**: emerging
- **Quote**: "In the top tercile of repositories, time to merge rises by 69.7% — against 25.4% in the bottom tercile — while pull requests per worker rise by 30.0%, against 64.3%."
- **Our assessment**: The complexity gradient is the paper's most direct test that the bottleneck is about reviewer reallocation. It is a tercile split, not a randomized contrast. Also supports ownership/CODEOWNERS and "who can approve" as scaling levers.

### Claim 9: Engineers spend only ~31–41% of their time writing code, so accelerating coding alone caps out under Amdahl-style limits
- **Evidence**: Time imputed from GitHub/Jira/Calendar signals gives 40.8% coding; a Prolific survey of 100 engineers gives 30.8%.
- **Confidence**: emerging
- **Quote**: "engineers spend only 40.8% of their time writing code."
- **Our assessment**: Imputation method is model-dependent, but two independent estimates agree on roughly a third. Explains why 2-4x coding speedups do not compound into 2-4x output.

### Claim 10: Intermediate metrics (lines of code, commits) overstate the return on AI; measuring ROI requires the whole production process
- **Evidence**: Paper's own contrast — PRs +35.7% vs issues +13.7% for agents; commits/LOC larger still.
- **Confidence**: emerging
- **Quote**: "intermediate metrics, such as lines of code or commits, overstate the gains from AI adoption."
- **Our assessment**: Direct empirical support for avoiding activity metrics as ROI proxies. Note the authors' own "final output" proxies (Jira issues) are also imperfect.

### Claim 11: Employment effects over the first ~12 months are not detectable, but estimates are noisy and the design is partial-equilibrium and short-run
- **Evidence**: Engineers active in Jellyfish: assistants +3.0% (rules out below −4.7%), agents −2.6% (rules out below −15.6%). LinkedIn-based total firm employment: bounds −4.5% to +5.1% (assistants), −2.5% to +10.3% (agents). No junior-hiring decline found, contrary to some prior work; marginally significant rise in senior separations after agents.
- **Confidence**: emerging
- **Quote**: "We cannot attribute significant employment changes to AI, though our estimates are noisy."
- **Our assessment**: Credible as "no large short-run displacement within adopting firms"; says little about long-run or market-level effects (the authors flag business-stealing in general equilibrium).

### Claim 12: Structural model estimates agents raise coding productivity ~73.7% while lowering review productivity ~7.0%, shifting labor from coding (−22.7%) to review (+43.4%)
- **Evidence**: Minimum-distance estimation of the authors' two-stage (code, review) model with output, PR and employment effects as moments. Authors note productivity effect exceeds the observed code-output effect because labor is reallocated from coding to review.
- **Confidence**: anecdotal (model-derived, not directly observed)
- **Quote**: "AI agents raise coding productivity by 73.7% and slightly lower review productivity (−7.0%), and firms shift labor from coding to review"
- **Our assessment**: Interesting as an interpretation (teams quietly become reviewers), but these are model-recovered quantities that depend on functional-form assumptions. Do not cite as measured.

### Claim 13: Long-run outcomes depend on whether review productivity rises as fast as coding productivity — if review stays fixed, output gains plateau
- **Evidence**: Simulation to 2031: review productivity fixed → output +57.8%, employment −10.3%, output levels off once the review constraint binds; review keeps pace → output +341.4%, employment −76.2%. At mean software demand elasticity (2.27, below the 3.68 threshold) the model predicts output +16.1% and employment −13.2% after firm adjustment.
- **Confidence**: anecdotal (scenario modeling)
- **Quote**: "If review productivity stays fixed, the model predicts that output rises by 57.8% by 2031 and employment falls by 10.3%, with output leveling off once the review constraint binds."
- **Our assessment**: Scenario forecasts, not findings. Value for the guide is the framing: investment in review/verification capacity is what determines the ceiling. The demand-elasticity inputs are taken from older literature on software products.

### Claim 14: Practitioner interviews describe review as the binding constraint and AI-attributed outages generating extra approval rules
- **Evidence**: 21 qualitative interviews with software workers. One engineer's account: a single senior approver reviewed weekly; after outages from AI-generated commits, new rules required senior approval for AI-generated code.
- **Confidence**: anecdotal
- **Quote**: "People could make a huge number of commits quickly, but code review was still the bottleneck."
- **Our assessment**: Small, unsystematic sample, but illustrates a feedback loop: AI-caused incidents → stricter review policy → bigger review queue.

## Concrete Artifacts

Headline effects 12 months after adoption (source: Sections 4.3, 4.5, 5.2; baseline means in parentheses):

```
Outcome                           Assistants        Agents (incremental)
Lines of code added / worker-mo   +30.4% (3,445.3)  +44.0% (4,806.1)   [both marginally insignificant]
Commits / worker-month            +16.8% (18.55)    +36.0% (26.43)
PRs opened / worker-month         +20.9% (3.52)     +35.7% (4.83)
PRs merged / worker-month         +19.4% (3.00)     +26.0% (4.16)
Jira issues resolved              -1.5%  (1.80)     +13.7%            [upper bound +30.7%]
Jira epics resolved               +3.4%  (0.095)    +18.0%            [upper bound +41.5%]
Days PR submit->merge             n.s.              +56.1% (3.56 d)
  waiting (backlog) days          n.s.              +59.9% (2.78 d)
  active review days              n.s.              +58.5% (3.98 d)
Comments per PR                   n.s.              +38.6% (1.63)
Share of PRs with >=1 comment     n.s.              +13.1% (35.17%)
Share of PRs blocked              n.s.              +38.5% (2.77%)
Engineering headcount (JF)        +3.0%             -2.6%             [noisy; not significant]
```

Model-based quantities (Section 6): agent coding productivity +73.7%; review productivity −7.0%; coding labor −22.7%; review labor +43.4%. Simulation to 2031: review fixed → output +57.8% / employment −10.3%; review keeps pace → output +341.4% / employment −76.2%.

Methodology (Section 4.2): firm-level staggered DiD, `Activity_fm = γ_f + δ_m + Σ_{k≠-1} β_k AI^k_fm + θ_m X_fm + ε_fm`; firms not yet adopted serve as comparison; 8 pre-periods, 12 post-periods for agents (16 for assistants); SEs clustered at firm level. Adoption detection includes bot accounts (`copilot-swe-agent[bot]`, `coderabbitai[bot]`) and commit signatures such as "Co-authored-by: Claude Code" and "Created by Devin".

## Cross-References

- **Corroborates**:
  - `blog-faros-claude-code-roi.md` Claim 3 (Team B at 60% adoption merges 47% more PRs daily but has 35% longer review times) and Claim 5 (vanity metrics such as lines of code and raw PR counts) — this paper gives a much larger, DiD-identified version of the same pattern and the same warning about activity metrics.
  - `blog-pragmaticengineer-orosz-code-review-approaches.md` Claim 1 (GitHub-wide PRs opened up fivefold over three years) — the volume side of the review queue; this paper measures the consequence for time-to-merge.
  - `blog-metr-uplift-update-experiment-redesign.md` Claim 5 — individual-task speedup evidence is mixed/uncertain; this paper shows firm-level pass-through is the more binding question even if individual speedups are real.
  - `blog-thoughtworks-patole-context-real-bottleneck-ai-agents.md` — also frames a non-coding "bottleneck" for agents, but argues context rather than review and presents no measurements; this paper supplies the measured review-bottleneck case.
- **Contradicts**: None filed. Potential tension with vendor/lab narratives of large end-to-end gains (e.g., the paper cites frontier labs saying AI writes 80% of their code), but those are not claims in an existing source note that directly oppose a measured result here. Differing *context* (large enterprise firms vs. AI-native labs) rather than a contradiction, so no contradiction issue was filed.
- **Extends**:
  - `blog-thoughtworks-kamelman-token-crisis.md` Claim 2 (Uber executive: no demonstrated link between token consumption and useful features shipped) and Claim 5 (Duolingo dropping AI-activity metrics) — supplies empirical backing for "usage ≠ output". The same Jellyfish platform appears in that note's Claim 6 assessment (per-developer token consumption), but this paper does not analyze tokens.
  - `blog-pragmaticengineer-orosz-code-review-approaches.md` Claim 8 (Duckbill Group: human-reviewed PRs median 26 hours to merge vs 1 hour with no human review) — small-company anecdote of the same queue effect.
- **Novel**: (a) First peer-institution, firm-level causal estimates in the corpus separating assistants from agents; (b) quantified decomposition of review slowdown into waiting vs active review time; (c) the 62.7% vs 86.1% marginal-merge-rate statistic; (d) evidence that AI review tools are adopted at 79.1% of firms yet generate only 23.3% of review comments; (e) reviewer familiarity/seniority stats (82.8%, 75.7%); (f) the codebase-complexity gradient in the bottleneck; (g) model-based simulation tying output ceiling to review productivity.

## Guide Impact

- **Chapter 02 / Chapter 04 (review and verification)**: Add this paper as the quantitative anchor for "review is the new bottleneck": agent adoption is associated with +35.7% PRs opened but only ~62.7% of the extra PRs merged and +56.1% time-to-merge. Recommend citing with a hedge (observational, ~12-month window, several estimates marginally insignificant). Chapters currently relying on the Faros single-team example or Pragmatic Engineer anecdotes should add this as the larger-sample evidence.
- **Measurement / ROI guidance (team-level measurement chapters)**: Replace or qualify any suggestion to track LOC, commits or PR counts as productivity signals with the paper's finding that "intermediate metrics... overstate the gains"; recommend tracking time-to-first-review, time-in-review, merge rate of opened PRs, and resolved-work counts as paired metrics.
- **Teams/process guidance**: Use the reviewer-familiarity and seniority numbers (82.8%, 75.7%) and the repository-complexity gradient to argue that review capacity must be planned (ownership, reviewer pools, modular codebases), not assumed fungible.
- **AI-assisted review guidance**: Temper claims that AI reviewers remove the human bottleneck — measured AI share of review comments is 23.3% (through mid-2026).
- **Economics/employment framing**: If the guide discusses headcount, cite the "no detectable short-run employment effect, wide intervals" result and avoid citing the 2031 simulation outputs as predictions.
- **Source-handling note for writers**: Do not use the "+30% LOC / +23% PRs / +49% time-to-merge" figures from secondary coverage; use the figures in this note (see Extraction Notes).

## Extraction Notes

- Full 122-page PDF downloaded from the source URL and text-extracted (pypdf); read the abstract, introduction, data/institutional section (2.4), methodology (4.2), results (4.3-4.6), bottleneck section (5.1-5.4), conclusion, and skimmed the appendix figure captions. Model derivations (Section 3) and the estimation details (Section 6) were read only at summary level (via the introduction and conclusion); appendix robustness sections, IV estimates, and Figures A9/A13-A28 were not read in detail. Figures themselves are images and could not be read; numbers come from the text.
- **Discrepancy with the issue body / secondary coverage**: the issue cites "+30% lines of code, +23% PRs, +49% time to merge". In this November 19, 2026 version, +30.4% is the *assistant* effect on lines of code; PRs opened are +20.9% (assistants) and +35.7% (agents); time to merge is +56.1% for agents (no significant effect for assistants). The secondary figures likely come from the earlier January 2026 version or a different specification; they are not in the version read here. Cite the version/date.
- Authorship: the issue title says "Chen, Stratton (Harvard)"; the PDF first page confirms Fiona Chen and James Stratton, Harvard University.
- Title wording in the PDF: "Artificial Intelligence in the Firm: Bottlenecks in Software Production".
- Quotes were copied from the extracted text with line-wrap breaks joined by a space; "’" apostrophes are as in the PDF.
- Data-partner independence: Jellyfish reviewed only for confidentiality; Jellyfish is also a vendor of engineering-analytics products (a conflict-of-interest consideration, though the authors state the conclusions "do not represent the views of Jellyfish").
- Jellyfish's own 2026-01-28 blog post linking an earlier version was not fetched.
