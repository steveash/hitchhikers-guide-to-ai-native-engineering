---
source_url: https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/
source_type: blog-post
title: "How Google Builds a Data Center Supply Chain AI Platform with ADK and MCP"
author: Nick Roan (Technical Lead), Nestor Trejo Gimenez (Technical Program Manager)
date_published: 2026-12-22
date_extracted: 2026-12-23
last_checked: 2026-12-23
status: current
confidence_overall: emerging
issue: "#5849"
---

# How Google Builds a Data Center Supply Chain AI Platform with ADK and MCP

> A Google-internal case study showing a "concept-first" pattern: governed semantic contracts are resolved by a deterministic tool before the model writes SQL, user IAM tier is enforced server-side via tool context, SQL is AST-validated before execution, and the same governed layer is exposed over Remote MCP to both ops chat and IDE coding agents.

## Source Context

- **Type**: blog-post (Google Developers Blog, case study, Dec 22, 2026)
- **Author credibility**: Two named Google staff (a Technical Lead and a Technical Program Manager) describing an internal platform they built. First-party, vendor-published, and promotional for ADK/Gemini/BigQuery/Spanner/MCP. Outcome claims are self-reported with no numbers.
- **Scope**: Covers architecture (semantic router, guarded SQL tool, hybrid structured/unstructured grounding, two-tier IAM over Remote MCP), two outcome anecdotes, and four lessons. Does **not** cover: how the semantic catalog is authored or maintained, `qualify_and_guard` internals, what the two IAM tiers permit, eval methodology, latency or cost, or any quantified results. The code sample is illustrative and uses stubs (`semantic_catalog`, `ast_translator`, `warehouse_client`).

## Extracted Claims

### Claim 1: Putting many wide schemas into one prompt causes hallucinated joins and missed mandatory filters, so every workflow should start with a concept-first semantic router
- **Evidence**: Architectural assertion backed by the authors' production experience; no measurements.
- **Confidence**: emerging
- **Quote**: "Dumping dozens of wide ERP, planning, and BOM schemas into a monolithic prompt leads to hallucinated joins, missed mandatory filters (such as purchasing org codes or latest-snapshot flags), and brittle generated code."
- **Our assessment**: Plausible and consistent with common text-to-SQL experience. The specific failure modes (missed mandatory filters, snapshot flags) are useful concrete examples. There is no ablation against the schema-in-prompt baseline, so it remains an author assertion.

### Claim 2: Business concepts are encoded as versioned semantic contracts (authoritative tables, mandatory WHERE filters, snapshot pinning, source precedence) that a deterministic tool returns before SQL generation
- **Evidence**: Description plus a code sample in which the agent's instruction forces `resolve_business_concept` before any SQL.
- **Confidence**: emerging
- **Quote**: "Business concepts (multi-channel supplier deliveries, need-by date reconciliation, BOM should-cost modeling) live as versioned semantic contracts encoding authoritative tables, mandatory WHERE filters, snapshot pinning, and source precedence."
- **Our assessment**: The core transferable pattern: move domain rules out of the model's inference and into a versioned lookup the model is told to call first. Note the ordering is enforced only by an instruction string ("Always call resolve_business_concept first"), which is a soft constraint. The hard enforcement is in the SQL guard (Claim 4).

### Claim 3: A semantic contract can force exact query structure the model would otherwise get wrong, e.g. a 4-channel UNION ALL with server-side COUNT(DISTINCT site)
- **Evidence**: One worked example (supplier deliveries across direct and integrator channels).
- **Confidence**: anecdotal
- **Quote**: "the semantic contract enforces a 4-channel UNION ALL with server-side COUNT(DISTINCT site) rather than letting the model query a single table or deduplicate site lists in prose."
- **Our assessment**: A good illustration of "don't let the model do exact math/dedup in prose". It is a single example, and how the contract "enforces" this (template vs. hint) is not shown.

### Claim 4: The user's IAM tier is held in tool context, populated at the SSO gate, and is never selectable by the model; generated SQL is validated and guarded via sqlglot AST before execution
- **Evidence**: Code sample (`tool_context.state["user_tier"]`, `ast_translator.qualify_and_guard(sql, tier=user_tier)`) and prose describing column qualification, snapshot pinning, and retry-with-repair.
- **Confidence**: emerging
- **Quote**: "Populated at the entry-boundary SSO gate, never selectable by the model"
- **Our assessment**: This is the strongest guardrail idea in the post: authorization parameters come from out-of-band session state, not from model-controlled tool arguments, and the tool function itself rewrites or rejects SQL. We buy the design. The guard's actual coverage (what it rejects, how tiers map to tables/rows) is undisclosed, so we can't judge its strength.

### Claim 5: Structured queries pass through an AST validator with strict column qualification, snapshot pinning, and automatic retry-with-repair
- **Evidence**: Prose description only.
- **Confidence**: emerging
- **Quote**: "Every generated GoogleSQL query passes through a sqlglot AST translator and validator before hitting Spanner or BigQuery, enforcing strict column qualification, snapshot pinning, and automatic retry-with-repair on syntax or schema edge cases."
- **Our assessment**: Names a concrete, open-source tool (sqlglot) for deterministic SQL validation, and the retry-with-repair loop is a standard harness pattern. The AST rewrite approach (injecting mandatory filters rather than trusting the model to include them) is implied by "snapshot pinning" but not spelled out.

### Claim 6: Unstructured contract audits use a hybrid map-reduce path: narrow candidates via search, fan out parallel workers to extract structured JSON fields, then aggregate and validate in deterministic Python
- **Evidence**: Prose description; example fields (trigger event, tranche percentage, net days, verbatim clause).
- **Confidence**: emerging
- **Quote**: "ADK narrows candidates via agent search in Gemini, then fans out parallel workers over Cloud Storage to extract structured JSON fields (trigger event, tranche percentage, net days, verbatim clause) while deterministic Python aggregates and validates the results."
- **Our assessment**: A clear division of labor: the LLM extracts, code aggregates. Extracting a "verbatim clause" supports the auditability lesson. No accuracy numbers are given.

### Claim 7: The same semantic router, schema catalog, and guarded SQL tools were exposed over a hosted Remote MCP server behind corporate SSO and two-tier IAM, so IDE coding agents get the same governed access as ops chat
- **Evidence**: Architecture description; claimed outcome of "weeks of manual schema discovery into minutes" (self-reported, unquantified).
- **Confidence**: emerging
- **Quote**: "We exposed the exact same ADK semantic router, schema catalog, and guarded SQL tools over a hosted Remote MCP server and agent plugin behind corporate SSO and two-tier IAM"
- **Our assessment**: Interesting reuse pattern: one governed data-access layer serves both end-user agents and builder agents, and the coding agent tests queries under the developer's IAM tier. The velocity claim is unquantified marketing-grade evidence.

### Claim 8: Operators get a read-and-audit assistant that does not autonomously overwrite plans
- **Evidence**: Single sentence of design description.
- **Confidence**: anecdotal
- **Quote**: "Operations teams get an interactive assistant and Control Tower that audits live data without autonomously overwriting plans."
- **Our assessment**: Read-only/human-in-the-loop posture is consistent with the later "under human confirmation" dashboards. Worth noting as a design choice, but thinly described.

### Claim 9: In a reported early production case, the agent caught an unflagged multi-unit chiller shortfall caused by a silent upstream sync dropping rows, and itemized units for human verification
- **Evidence**: Single narrative anecdote; no counts, dates, or dollar figures.
- **Confidence**: anecdotal
- **Quote**: "The agent immediately flagged the unprojected shortfall and itemized every direct-shipped unit for human verification, allowing leadership to amend the purchase order and reallocate buffer units months ahead of campus readiness."
- **Our assessment**: Illustrates agents as cross-system reconcilers with human verification at the end. It is a vendor-authored success story and unverifiable; treat as illustrative only.

### Claim 10: Lessons: treat semantic contracts as first-class versioned code, and use LLMs for unstructured extraction but never for exact math
- **Evidence**: Authors' stated lessons.
- **Confidence**: emerging
- **Quote**: "Treat Semantic Contracts as First-Class Code: Encode domain rules, snapshot pinning, and table precedence in a versioned catalog rather than hoping an LLM infers them from raw schemas."
- **Our assessment**: Matches the deterministic-where-possible theme in the corpus. Also in the post: "Use LLMs for Unstructured Extraction, Never for Exact Math: Let Gemini and ADK parse contracts and notes into structured schemas, then hand sums, variance checks, and ownership routing to deterministic Python and SQL." Neither is tested against alternatives.

### Claim 11: Every insight should surface provenance (source table, snapshot date, exact document clause)
- **Evidence**: Authors' lesson, tied to supply-chain and finance domains.
- **Confidence**: emerging
- **Quote**: "Design for Auditability from Day One: In supply chain and finance, an answer without provenance is unusable."
- **Our assessment**: Reasonable, low-cost practice that generalizes to other high-stakes agent outputs.

### Claim 12: Exposing governed tools over Remote MCP let business teams build tooling (e.g., a BOM-centric pricing engine, regional agentic dashboards) faster than traditional cycles
- **Evidence**: Anecdotes without metrics.
- **Confidence**: anecdotal
- **Quote**: "Teams can move from an operational idea to working dashboards, automated alerts, and custom workflows significantly faster than traditional engineering cycles, inheriting governed schemas and security controls by default."
- **Our assessment**: "Inheriting governed schemas and security controls by default" is the real point (security via the shared layer), but "significantly faster" is unsubstantiated.

## Concrete Artifacts

Code sample from the post (Python, ADK):

```python
from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
def resolve_business_concept(question: str) -> dict:
    """Maps a business question to governed tables, mandatory filters, and SQL rules."""
    return semantic_catalog.match_concepts(question)
def execute_validated_sql(sql: str, tool_context: ToolContext) -> dict:
    """Validates SQL via sqlglot AST, enforces server-side IAM tier, and runs on Spanner/BQ."""
    # Populated at the entry-boundary SSO gate, never selectable by the model
    user_tier = tool_context.state["user_tier"]
    safe_sql = ast_translator.qualify_and_guard(sql, tier=user_tier)
    return warehouse_client.query(safe_sql)
supply_chain_agent = LlmAgent(
    name="supply_chain_orchestrator",
    model="gemini-4-hydrogen",
    instruction=(
        "Always call resolve_business_concept first to obtain governed tables "
        "and mandatory WHERE filters before generating SQL. Never estimate math "
        "in prose when a deterministic tool is available."
    ),
    tools=[resolve_business_concept, execute_validated_sql],
)
```
(Source: the post's "Concept-First Semantic Routing" section; `semantic_catalog`, `ast_translator`, `warehouse_client` are undefined stubs.)

Scale facts stated: "100+ data sources across more than a dozen operational, planning, and commercial systems"; "9-to-12+ month manufacturing lead times". No performance metrics were given.

## Cross-References

- **Corroborates**: `blog-google-adk-zero-trust-agents.md` Claim 8 (a deterministic gateway checking tool calls before they execute) and Claim 1 (prompt instructions are soft constraints). Here the "always call X first" instruction is soft and the AST guard plus server-side tier is the hard layer. `blog-google-adk-2-0-deterministic-workflows.md` Claim 2 (deterministic code when the flow can be mapped in advance) and Claim 7 (structural, not prompt-based, resistance to manipulation).
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-google-cloud-run-mcp-gemini-enterprise-private.md` Claim 8 (user identity passed through so the MCP server enforces per-user permissions): this post shows the downstream step, with the tier carried in tool context and applied by an AST guard to generated SQL. Also `blog-google-semantic-governance-policies.md` as related Google governance work (not claim-matched).
- **Novel**: (1) Concept-first semantic contracts resolved by a deterministic tool before SQL generation; (2) authorization tier read from tool-context state rather than a model-supplied argument, combined with sqlglot AST validation; (3) one governed MCP layer serving both operator chat and IDE coding agents; (4) hybrid structured-SQL vs. parallel map-reduce document path.

## Guide Impact

- **guardrails.md**: Add the "authorization from tool context, not tool arguments" pattern plus AST validation of generated SQL as a concrete example of a deterministic entry-boundary guard, with this source as emerging-confidence, vendor-authored evidence. Pair with `blog-google-adk-zero-trust-agents` Claim 8.
- **security.md**: Cite as an example of SSO plus tiered IAM over a Remote MCP surface where the model cannot choose its privilege level; note the tier definitions and guard coverage are undisclosed.
- **harness.md**: Add the concept-first router (versioned semantic contracts resolved before generation) as an alternative to schema-in-prompt for data agents; flag that the ordering is prompt-enforced while the guard is code-enforced.

## Extraction Notes

- Fetched the raw HTML and read the full post text (approx. 10k characters); the quotes were copied from that text. Images/diagrams referenced in the post ("As shown above") were not visible in the text, so the architecture diagram was not extracted.
- Linked pages (ADK docs, GitHub repo, "BigQuery meets Google ADK & MCP") were not followed; the post is a self-contained case study, and the extra links are generic pointers.
- Evidence is thin on outcomes: no metrics anywhere, and the post uses model names ("Gemini 4 Hydrogen") we have not cross-checked. Treat outcome claims as marketing-adjacent.
