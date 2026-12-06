# Sticky Notes: All Chapters

Editorial guidance that applies to **every** page under `guide/`. The Smith
reads this file on every run, in addition to the file for each chapter it
edits.

Sticky notes capture prescriptive or conditional editorial guidance that the
synthesis agents must respect when updating a chapter. Each note has a unique
ID that is never reused, even after the note is resolved. Several notes here
were first filed against one of the old numbered chapters and said "any
section"; they were moved here in the 2026-12 restructure so they are no
longer tied to a single chapter. SN-02-005, SN-03-003 and SN-05-002 state the
same rule.

## Note Format

```
## SN-NNNN: Short title
- **Created**: YYYY-MM-DD
- **Type**: prescriptive | conditional
- **Status**: active | resolved | stale
- **Section**: §section-name (what part of the chapter this applies to)
- **Condition**: (conditional notes only) the condition under which the note applies
- **Note**: the editorial guidance
- **Resolved**: (resolved notes only) YYYY-MM-DD — one-line reason
```

New notes take the next ID in one sequence shared by every file in this
directory (SN-1001, SN-1002, ...). Notes written before the 2026-12
restructure keep their original SN-NN-NNN IDs; the NN was the number of the
old chapter they were filed against.

## Index

| ID | Title | Type | Status | Section |
|----|-------|------|--------|---------|
| SN-01-002 | Don't restate the Rule in the preceding paragraph | prescriptive | active | any section with a **Rule** block |
| SN-02-003 | Split citations when settled facts and emerging inferences share a paragraph | prescriptive | active | any |
| SN-02-004 | Rules with vendor-restricted scope must carry a scope qualifier | prescriptive | active | any |
| SN-02-005 | Every Rule block must carry an inline [source:] citation | prescriptive | active | any |
| SN-03-001 | Benchmark data without a practitioner rule belongs in source notes, not the guide | prescriptive | active | any section presenting benchmark results |
| SN-03-002 | Inline citation grade must match the per-claim grade in the source note | prescriptive | active | any inline `[source: <slug>, Claim N] [grade]` citation |
| SN-03-003 | Every Rule block must carry an inline [source:] citation | prescriptive | active | any |
| SN-04-003 | Replace internal implementation jargon with plain language | prescriptive | active | any section citing internal source code |
| SN-05-002 | Every Rule block must carry an inline [source:] citation | prescriptive | active | any |
| SN-05-003 | Tag Smith synthesis and prescriptive directives [editorial] | prescriptive | active | any |

---

## SN-01-002: Don't restate the Rule in the preceding paragraph
- **Created**: 2026-04-16
- **Type**: prescriptive
- **Status**: active
- **Section**: any section with a **Rule** block
- **Note**: When a **Rule** block immediately follows a paragraph, the paragraph must not repeat what the rule states. Use the paragraph to present evidence, context, or the failure mode being addressed. Let the **Rule** carry the actionable takeaway. Reviewer flagged a paragraph that restated the rule's content as redundant.

**Why:** Repeating the rule in prose before the rule itself doubles the word count for no added value and makes readers skip the paragraph.
**How to apply:** After writing any **Rule** block, read the immediately preceding paragraph and remove any sentence that restates the rule. Keep only what adds context or grounds the rule in evidence.

---

## SN-02-003: Split citations when settled facts and emerging inferences share a paragraph
- **Created**: 2026-05-02
- **Type**: prescriptive
- **Status**: active
- **Section**: any
- **Note**: When a paragraph mixes a `[settled]` factual claim with an `[emerging]` inference derived from that same source, each must carry its own citation line. Do not roll both under a single `[settled]` tag — this overstates the confidence of the inferential sentence.

**Why:** A single `[settled]` citation covering a paragraph that ends with an interpretation (e.g., "this means X is a neutral landing zone") implies the interpretation is as firmly established as the underlying fact. Reviewers caught this pattern twice on the skill-path addition.
**How to apply:** Wherever a paragraph concludes with an inference ("this means...", "this suggests...", "this makes X a..."), give the inferential sentence its own citation line at the appropriate grade. The factual sentence keeps its grade separately.

---

## SN-02-004: Rules with vendor-restricted scope must carry a scope qualifier
- **Created**: 2026-05-02
- **Type**: prescriptive
- **Status**: active
- **Section**: any
- **Note**: When a Rule's applicability is restricted to a specific tool, IDE, or platform (as indicated by Extraction Notes in the source), include a parenthetical qualifier in the Rule text stating the current scope and the unknown. The Rule's confidence tag should reflect the weakest supporting claim.

**Why:** A Rule stated without scope qualification implies broad adoption. The skill-path Rule said "for cross-tool compatibility" when multi-path discovery was confirmed for Visual Studio Copilot only; reviewers flagged this as implying broader adoption than the evidence supports.
**How to apply:** Check the source note's Extraction Notes for scope caveats. If the evidence is IDE/vendor-specific, add "(currently confirmed for X; whether Y adopts the same pattern is not yet documented)" to the Rule text and downgrade to the weakest cited claim's confidence grade.

---

## SN-02-005: Every Rule block must carry an inline [source:] citation
- **Created**: 2026-06-21
- **Type**: prescriptive
- **Status**: active
- **Section**: any
- **Note**: Every **Rule** block must be followed immediately, on its own line, by an inline `[source: <slug>, ...] [grade]` citation — even when the Rule restates a point already cited earlier in the same section. A Rule is a recommendation, and the guide convention is that every recommendation carries its own inline citation.

**Why:** The Rule is the most actionable line in each section; an uncited Rule reads as bare editorial assertion rather than evidence-backed synthesis. Reviewers flagged four Rule blocks across ch02/03/05 in a single PR for missing their inline citations ("the guide convention seen elsewhere in these chapters").
**How to apply:** After writing any `**Rule**:` block, add a citation line on the next line pointing at the source(s) the rule is drawn from, at the appropriate confidence grade. The cited slug must already back the rule's content — do not invent a citation to satisfy the convention; if no source backs the rule, it is `[editorial]`, not a Rule.

---

## SN-03-001: Benchmark data without a practitioner rule belongs in source notes, not the guide
- **Created**: 2026-04-16
- **Type**: prescriptive
- **Status**: active
- **Section**: any section presenting benchmark results
- **Note**: Do not include a benchmark table or dataset in the guide unless it produces a generalizable rule that practitioners can act on. Presenting data + caveats alone ("here are the numbers, but the vendor ran the study, results may vary") is not useful — the lesson "don't trust benchmarks" is obvious to the target audience. Reviewer said "i find this section useless; there is no clear lesson other than to not trust benchmarks which is obvious."

**Why:** The guide's job is practitioner-actionable synthesis, not data presentation. A benchmark that only supports "be skeptical" should stay in the source note. If the data does produce a rule (e.g., "LLM-only review misses >50% of vulnerabilities; anchor it with static analysis"), lead with the rule and trim the data to one supporting sentence.
**How to apply:** Before including any benchmark or study result, ask: "What is the practitioner rule this data justifies?" If the answer is only "be skeptical of benchmarks," cut the section. If there is a concrete rule, state the rule first, then cite the data in one sentence.

---

## SN-03-002: Inline citation grade must match the per-claim grade in the source note
- **Created**: 2026-05-09
- **Type**: prescriptive
- **Status**: active
- **Section**: any inline `[source: <slug>, Claim N] [grade]` citation
- **Note**: When a source note assigns different confidence grades to different claims (e.g., Claim 1 = emerging, Claim 2 = anecdotal), the inline citation in the guide must use the per-claim grade, not the source's `confidence_overall`, not a default, and not a heuristic downgrade. Open the source note, find the specific claim, and copy its `Confidence:` field verbatim.

**Why:** The confidence ladder in §7 of agents/SMITH.md depends on each citation accurately reflecting how strongly that specific claim is supported. Defaulting to `[anecdotal]` for first-party Anthropic research that the source note grades `emerging` understates the evidence and misleads the reader. Reviewer caught two such mismatches on blog-anthropic-ai-accelerated-offense (Claims 1 and 7 both graded emerging in the note, but cited as anecdotal in the guide).
**How to apply:** Whenever you write or revise a `[source: <slug>, Claim N] [grade]` citation, open `source-notes/<slug>.md`, locate the matching `### Claim N:` block, and use the grade from its `**Confidence**:` field. If a single citation references multiple claims with different grades, either split the citation or use the lower of the two grades and explain in prose.

---

## SN-03-003: Every Rule block must carry an inline [source:] citation
- **Created**: 2026-06-21
- **Type**: prescriptive
- **Status**: active
- **Section**: any
- **Note**: Every **Rule** block must be followed immediately, on its own line, by an inline `[source: <slug>, ...] [grade]` citation — even when the Rule restates a point already cited earlier in the same section. A Rule is a recommendation, and the guide convention is that every recommendation carries its own inline citation.

**Why:** The Rule is the most actionable line in each section; an uncited Rule reads as bare editorial assertion rather than evidence-backed synthesis. Reviewers flagged four Rule blocks across ch02/03/05 in a single PR for missing their inline citations ("the guide convention seen elsewhere in these chapters").
**How to apply:** After writing any `**Rule**:` block, add a citation line on the next line pointing at the source(s) the rule is drawn from, at the appropriate confidence grade. The cited slug must already back the rule's content — do not invent a citation to satisfy the convention; if no source backs the rule, it is `[editorial]`, not a Rule.

---

## SN-04-003: Replace internal implementation jargon with plain language
- **Created**: 2026-04-16
- **Type**: prescriptive
- **Status**: active
- **Section**: any section citing internal source code (e.g., from the Claude Code source map leak)
- **Note**: When referencing internal implementation details derived from source code leaks or architecture maps, translate jargon into plain language before including it in the guide. Terms like "cache-break vector with sticky latches" are not meaningful to practitioners without definition; replace with plain equivalents (e.g., "14 distinct ways a cache can be invalidated — with internal guards to prevent accidental busting"). Reviewer said "no clue what that means concretely."

**Why:** The guide audience is practitioners, not Anthropic engineers. Internal naming conventions carry no shared meaning outside their original context.
**How to apply:** After quoting or paraphrasing from leaked source code, read the sentence aloud and ask: "Would a senior engineer who has never seen this codebase understand this in one pass?" If not, replace or define the jargon before publishing.

---

## SN-05-002: Every Rule block must carry an inline [source:] citation
- **Created**: 2026-06-21
- **Type**: prescriptive
- **Status**: active
- **Section**: any
- **Note**: Every **Rule** block must be followed immediately, on its own line, by an inline `[source: <slug>, ...] [grade]` citation — even when the Rule restates a point already cited earlier in the same section. A Rule is a recommendation, and the guide convention is that every recommendation carries its own inline citation.

**Why:** The Rule is the most actionable line in each section; an uncited Rule reads as bare editorial assertion rather than evidence-backed synthesis. Reviewers flagged four Rule blocks across ch02/03/05 in a single PR for missing their inline citations ("the guide convention seen elsewhere in these chapters").
**How to apply:** After writing any `**Rule**:` block, add a citation line on the next line pointing at the source(s) the rule is drawn from, at the appropriate confidence grade. The cited slug must already back the rule's content — do not invent a citation to satisfy the convention; if no source backs the rule, it is `[editorial]`, not a Rule.

---

## SN-05-003: Tag Smith synthesis and prescriptive directives [editorial]
- **Created**: 2026-06-26
- **Type**: prescriptive
- **Status**: active
- **Section**: any
- **Note**: Any sentence or block that is the Smith's own synthesis — a conclusion drawn *across* multiple sources rather than extracted from one — must carry an `[editorial]` tag, even when the underlying sources are cited inline. The same applies to any prescriptive instruction the Smith addresses to the reader (e.g. "Treat it as a hypothesis", "do not drop review depth"): a directive the Smith is asserting, not lifting from a source, is `[editorial]`. Reviewers flagged two such untagged blocks in a single PR — a cross-source synthesis combining Faros + Coinbase, and a prescriptive "treat it as a hypothesis" instruction.

**Why:** Inline `[source:]` cites tell the reader where evidence came from; the confidence grade tells the reader how much to trust it. A synthesis or directive that carries source cites but no grade reads as a directly-extracted, fully-corroborated claim when it is actually the Smith's own reasoning. `[editorial]` is the honest grade for synthesis and authorial directives.
**How to apply:** Before opening the PR, scan for sentences that (a) draw a conclusion the cited sources don't each state on their own, or (b) instruct the reader to do/believe something. If the conclusion or instruction is the Smith's, end the block with `[editorial]`. This is distinct from [[ch05-team-adoption]] SN-05-002: that note is about Rule blocks needing a `[source:]` cite; this one is about synthesis/directive prose needing the `[editorial]` grade.
