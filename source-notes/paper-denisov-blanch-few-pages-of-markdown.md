---
source_url: https://arxiv.org/abs/2608.25241
source_type: paper
title: "A Few Pages of Markdown: Committed AI Configuration and Lower Quality Cost after Coding-Agent Adoption"
author: Yegor Denisov-Blanch, Shyam Agarwal, Pavel Azaletskiy, Hao He, Rylan Schaeffer, Brando Miranda, Bogdan Vasilescu, Sanmi Koyejo
date_published: 2026-08-26
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5189"
---

# A Few Pages of Markdown (Denisov-Blanch, Vasilescu et al., 2026)

> Introduces RAMP, a four-level maturity model built from committed AI-config artifacts. In an observational staggered-DiD re-analysis of coding-agent adopters, repos with no committed AI configuration show roughly twice the cognitive-complexity increase of repos with configuration, while commit gains are similar at every level.

## Source Context

- **Type**: paper (arXiv preprint, cs.SE; v1 26 Aug 2026, v2 14 Sep 2026; not yet peer-reviewed as far as we could see)
- **Author credibility**: Includes Hao He and Bogdan Vasilescu (CMU), authors of the Cursor DiD study already in our corpus, and Shyam Agarwal, first author of the agent-adoption panel re-analyzed here. Stanford co-authors (Koyejo, Schaeffer, Miranda). Strong empirical-SE lineage. The authors frame their own results as hypothesis-generating.
- **Scope**: Development sample of 441 private repos from 27 volunteering commercial organizations (artifact classification, adoption dynamics), plus a 509-repo agent-adoption panel (from Agarwal et al., MSR '26) for the DiD quality analysis. Outcomes are SonarQube proxies and commit/line counts. Does NOT measure defects, review time, or the quality (specificity, enforcement) of the config content.
- **Read via**: arXiv abstract page and HTML version. The final ~16k characters of the HTML (likely appendices) were not read.

## Methodology

- **RAMP levels** (cumulative; a repo's level is the highest level with at least one artifact): L1 Unconfigured (no AI files); L2 Grounded Prompting (rules, config, architecture docs, coding-style docs); L3 Agent-Augmented (named agents, reusable commands, skills); L4 Orchestration (multi-agent flows, pipelines, session logs).
- **Classification**: 43 file patterns, then semantic classification into nine categories (tool-pattern matching plus path and content embeddings), then level assignment.
- **Level distribution (441-repo development sample)**: L1 294 (66.7%), L2 109 (24.7%), L3 38 (8.6%), L4 0. 217 repos had at least one validated artifact (1,046 artifacts, 12 tools).
- **Study 2 panel**: 509 treated repos (236 L1; 273 L2+ = 210 L2, 23 L3, 40 L4). Staggered DiD (Borusyak et al. imputation estimator), stratified by maturity; primary specification is the "agent-first" stratum.
- **Human validation**: 3 annotators, 195 artifacts from 35 repos. Inter-annotator Krippendorff's alpha = 0.572 (moderate). File-level accuracy 81.7%; repo-level 34/35 matched (97.1%).

## Extracted Claims

### Claim 1: Agents raise commit volume by roughly 28-38% regardless of maturity level
- **Evidence**: Staggered DiD, agent-first stratum. Commits +37.56% (SE 0.074) at L1 and +27.52% (SE 0.067) at L2+, both p < 0.001.
- **Confidence**: emerging (observational, but both strata significant)
- **Quote**: "agents accelerate development regardless of maturity (28–38% more commits)"
- **Our assessment**: Velocity is not what differentiates configured from unconfigured repos. Lines added actually run the other way (L1 +48.07% vs L2+ +68.72%), so configured repos are not slower. Note this measures activity, not delivered value. The earlier Cursor study found velocity gains decayed by month 3; this paper's event window is six months, so check before treating the commit gain as durable.

### Claim 2: Agent-first repos without committed AI config see about 2x the cognitive-complexity increase
- **Evidence**: Cognitive complexity +52.70% (SE 0.118, p < 0.001) at L1 vs +26.68% (SE 0.077, p < 0.01) at L2+. Approximate 95% CIs, derived by us from beta ± 1.96·SE (the paper reports SEs and stars, not CIs): L1 about +21% to +92%; L2+ about +9% to +47%. The intervals overlap substantially. Gradient robustness check: +54.4% at L1, +39.8% at L2, indistinguishable from zero at L3-4.
- **Confidence**: emerging
- **Quote**: "Because maturity is observational, correlated engineering discipline or model capability may explain part of the gap;"
- **Our assessment**: This is the headline and it carries the paper's own caveat: maturity is not randomly assigned. The ratio (2.0x) is a ratio of point estimates whose CIs overlap, so "about twice" is soft. Directionally consistent with the monotone gradient. Should be cited as an association, never as "config files cut complexity by half."

### Claim 3: Static-analysis warnings rise 1.7x more without committed config, but this contrast is more weakly identified
- **Evidence**: Warnings +24.08% (SE 0.077, p < 0.01) at L1 vs +14.04% (SE 0.066, p < 0.05) at L2+. Approx 95% CI for L2+: +0.2% to +30%. The authors note pre-treatment coefficients for warnings are elevated in the L1 stratum.
- **Confidence**: anecdotal to emerging (pre-trend concern; lower bound of the L2+ CI near zero)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The 1.7x in the issue/abstract framing is a ratio of point estimates (24.08 / 14.04). The paper itself flags this outcome as weaker than complexity because of pre-trends. Do not present it with equal weight to the complexity result. Note also that the Cursor DiD study reported +30.3% warnings and +41.6% complexity; both strata here are in the same range, with L2+ below.

### Claim 4: Adoption is cumulative, forward-only, and "set-and-forget" (73.8% of artifacts never modified after the first commit)
- **Evidence**: Artifact-lifecycle analysis on the 196-repo temporal subset (about Jan 2025 to Feb 2026). 95.9% of adopters enter at L2; 83.1% add artifacts at only one level; 14.9% progress L2 to L3 (median 154 days, n = 18); 0% reversals; 0.5% abandonment. Maintenance effort does not track maturity once artifact count is controlled (partial rho = -0.072, p = 0.32). Guttman scalogram CR = 0.997.
- **Confidence**: emerging (single sample from 27 volunteering orgs, about 14 months)
- **Quote**: "Adoption is cumulative, forward-only, and set-and-forget: 73.8% of artifacts are committed once and never modified."
- **Our assessment**: Strong descriptive finding with a tension: the guide advises treating context files as living documents, while in practice nearly three quarters are never revisited. It does not show that never-modified files are stale or harmful (the paper measures presence, not quality). It also suggests the quality gap in Claim 2 is associated with having config at all, not with iterating on it.

### Claim 5: Practical guidance: commit at least a rules file and a coding-standards document; Level 2 is often "a few pages"
- **Evidence**: Authors' recommendation in Section 6.2, resting on Claims 2-3. The paper does not give a typical Level 2 artifact length; L2 repos average 2.7 validated artifacts (median 1).
- **Confidence**: emerging (recommendation extrapolated from observational association)
- **Quote**: "Concretely, teams should commit at least a rules file and a coding-standards document"
- **Our assessment**: A low-cost, low-risk recommendation, but its evidential basis is the observational contrast above. The title ("a few pages of markdown") overstates what the data can say about size, since artifact length was not measured.

### Claim 6: The RAMP scale is reproducible by independent human annotators at the repo level (97%), though file-level agreement is moderate
- **Evidence**: 34 of 35 repos matched (97.1%, quadratic-weighted kappa 0.829); file-level accuracy 81.7% (Wilson 95% CI 75.3-86.7, Cohen's kappa 0.743); inter-annotator alpha only 0.572. An LLM labeler scored 81.1%, indistinguishable (McNemar p = 1.0).
- **Confidence**: emerging
- **Quote**: "independent human annotation reproduces RAMP’s repository-level labels on 97% of a held-out sample."
- **Our assessment**: The 97% is repo-level on 35 repos, a small base, and levels are a coarse max over artifacts. Inter-annotator alpha of 0.572 is the more cautious number. The nine categories are defined to map onto levels, so some of the cumulative (Guttman) structure is built in by construction, as the authors acknowledge.

### Claim 7: Most repos in practice are unconfigured; observed practice concentrates in L1-L3, with L4 absent from the development sample
- **Evidence**: 66.7% L1, 24.7% L2, 8.6% L3, 0 L4 in 441 repos. Median 633 days elapse before a first artifact among repos with measurable pre-adoption history. L4 appears only in the 40-repo open-source Study 2 subset.
- **Confidence**: emerging (private repos from volunteering orgs; not representative)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Gives a rough base rate for the guide's maturity framing: multi-agent orchestration artifacts are rare in committed form, so guidance on them is ahead of observed practice. Selection effect: the 27 organizations volunteered.

### Claim 8: The design cannot separate config effects from model capability, discipline, or treatment dose
- **Evidence**: Authors list: L2+ repos may use stronger frontier models; higher-maturity repos may generate more agent PRs (not conditioned on); only 3.8% of agent-first L2+ repos committed an artifact before adoption (argued to bias the gradient downward); L1 is heterogeneous (includes teams using AI without committing files; governance in wikis or PR gates is invisible); outcomes are SonarQube proxies; the L1 IDE-first stratum has only 22 repos.
- **Confidence**: settled (as a statement of limitations)
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The key threat is confounding by engineering discipline: teams that write rules files probably also run stricter CI and review. Any guide sentence derived from this paper should be worded as "associated with", and the Miller/He study's finding that AI amplifies existing velocity-quality dynamics fits this reading equally well.

## Concrete Artifacts

```
RAMP levels (source: arXiv 2608.25241, HTML version, summarized from the paper's level table)
L1 Unconfigured          - no AI-related files
L2 Grounded Prompting    - rules, config, architecture docs, coding-style docs
L3 Agent-Augmented       - named agents, reusable commands, skills
L4 Orchestration         - multi-agent flows, pipelines, session logs
Cumulative; repo level = highest level with at least one artifact.

Agent-first stratum, staggered DiD, % change post-adoption (L1 vs L2+; SE on log scale)
Cognitive complexity   +52.70% (0.118)***  vs +26.68% (0.077)**
Static-analysis warns  +24.08% (0.077)**   vs +14.04% (0.066)*
Duplicated line dens.  +15.44% (0.073)*    vs +14.23% (0.049)**
Comment line density   +7.07%  (0.044)     vs +1.91%  (0.029)
Commits                +37.56% (0.074)***  vs +27.52% (0.067)***
Lines added            +48.07% (0.191)*    vs +68.72% (0.133)***
```

## Cross-References

- **Corroborates**: `paper-miller-speed-cost-quality.md` (Cursor DiD; Claim 2 there: persistent complexity increase, Claim 3: persistent warnings increase, Claim 6: AI amplifies existing velocity-quality dynamics). The L1 stratum here (+52.7% complexity, +24.1% warnings) is in the same range as the Cursor study's +41.6% and +30.3%.
- **Contradicts**: None filed. Potential tension, not a contradiction: `paper-gloaguen-agentsmd-effectiveness.md` Claim 1 (LLM-generated context files reduce task success) and Claim 3 (context files raise inference cost 20-23%) measure task success and cost on benchmarks, while this paper measures long-run repo quality after adoption. Different outcomes and designs; conditioning variables, not an opposed claim, so no C-NNN issue.
- **Extends**: `paper-miller-speed-cost-quality.md`: same research group (He and Vasilescu are authors on both), adds a maturity dimension and uses that study's effect sizes as a benchmark. Also extends `paper-gloaguen-agentsmd-effectiveness.md` Claim 2 (developer-written context files help) from benchmark success to in-the-wild repo quality, at observational strength.
- **Novel**: The RAMP maturity instrument; base rates of committed-config adoption (66.7% L1); the 73.8% set-and-forget lifecycle statistic; maturity-stratified DiD effect sizes.

## Guide Impact

- **`guide/teams.md`**: Where the Miller/He quality-cost evidence is cited, add that a follow-on observational study found the complexity increase about half as large in repos with committed AI config (+26.7% vs +52.7%), with the caveat that confounding by discipline or model capability is not ruled out. Do not state it as causal.
- **`guide/economics.md`**: Qualify any claim that commit/velocity gains justify adoption: the paper shows a 28-38% commit gain at all maturity levels while quality cost differs. Add committed config as a low-cost mitigation to the quality-cost discussion, labelled emerging.
- **`guide/context.md`**: Note the 73.8% never-modified figure as evidence that context files are mostly set-and-forget in practice, and weigh against the guide's "living document" advice; presence was measured, not quality. Cross-link with the Gloaguen findings.

## Extraction Notes

- Read the arXiv abstract page and the HTML full text via a fetch tool that summarizes pages; verbatim quotes were requested explicitly, but the Assayer should spot-check them (Claims 1, 2, 4, 5, 6) against the HTML. Sections 6.2 and the appendices were not read in full, and the final ~16k characters of the HTML were not fetched.
- CIs for Claim 2/3 are our own derivation from the paper's reported log-scale SEs (beta ± 1.96·SE), not paper-reported; they are approximate.
- The issue text called the paper the "successor to the Miller et al. study." The paper does not cite a "Miller et al." work by name; it uses the He et al. (2026) "Speed at the cost of quality" effect sizes as a benchmark. That study is the first-author-He paper already in our corpus under the "Miller" filename.
- The 441 repos are the development (classification and adoption-dynamics) sample. The DiD quality results come from a separate 509-repo panel; the issue's phrasing merges them.
