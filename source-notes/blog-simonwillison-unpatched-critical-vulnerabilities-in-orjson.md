---
source_url: https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/
source_type: blog-post
title: "Unpatched critical vulnerabilities in orjson"
author: Simon Willison (link post to Trail of Bits advisory)
date_published: 2026-12-11
date_extracted: 2026-12-15
last_checked: 2026-12-15
status: current
confidence_overall: emerging
issue: "#5622"
---

# Unpatched critical vulnerabilities in orjson

> A link post plus the underlying Trail of Bits advisory: critical, still-unpatched flaws in the ubiquitous `orjson` library (maintainer unresponsive), with a migrate-or-fork mitigation path and a reminder to audit transitive dependencies.

## Source Context

- **Type**: blog-post (Willison link post, 2026-12-11) and the linked Trail of Bits advisory (https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/), which holds nearly all the substance.
- **Author credibility**: Willison is a high-signal LLM-tooling commentator who is relaying here, not investigating. Trail of Bits is a well-known security firm, and the advisory credits OpenAI with an independent discovery. Trail of Bits also ships the recommended fork, so it has an interest in the remedy.
- **Scope**: Covers vulnerability classes, affected versions, CVEs, disclosure timeline and mitigation steps. Exploit code was not reproduced in the extraction, and I could not independently verify the exploits. The triage comment mentions that GPT-5.6 / GPT-6 / GPT-6 Cyber were used for discovery; my fetch of the advisory did not surface that detail, so it is NOT claimed here. Check the advisory directly before citing it.

## Extracted Claims

### Claim 1: A widely used JSON library has critical vulnerabilities with no upstream patch
- **Evidence**: Trail of Bits and OpenAI independently found them; both demonstrated code execution. The maintainer did not respond to disclosure attempts. Per the advisory, affected versions are orjson 3.13.0, all 3.12.x and 3.11.x, and back to at least 3.10.6 (July 2024). Older versions may be affected too, so downgrading is not a fix.
- **Confidence**: emerging (vendor-reported, single advisory, CVEs assigned)
- **Quote**: "were unable to get the maintainer to release a patched version"
- **Our assessment**: Credible given the CVE assignments (OpenAI CNA: CVE-2026-111182, -111186, -111189; CERT/CC: CVE-2026-120505, -120506). Note the quote is a fragment from Willison's post as relayed by the fetch tool; the Assayer should confirm exact wording.

### Claim 2: Two distinct vulnerability classes: code execution when serializing untrusted data, and key-cache poisoning when parsing
- **Evidence**: Advisory says serializing untrusted data can allow arbitrary code execution. A weak hash in orjson's key cache lets attackers forge or overwrite keys within one call and across requests; the authors show a forged admin JWT claim.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Notable because the cache-poisoning class is cross-request, so it breaks isolation assumptions for agent or API servers that handle JSON from many principals. The exploit chain was taken from the advisory's description and not reproduced.

### Claim 3: Blast radius is huge via transitive dependency, including AI infrastructure
- **Evidence**: About 3,000 packages depend on orjson directly and about 17,000 indirectly; roughly eight million downloads per day. Willison names vLLM, AutoGPT, Streamlit and DSPy as dependents and cites gitranks (155th most popular PyPI package, ~227M monthly downloads).
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Most AI-native stacks inherit orjson without choosing it. Direct-dependency review alone would miss it.

### Claim 4: Mitigation order is migrate first, fork second
- **Evidence**: Migrate to stdlib `json` or `jiter` if performance and API allow (orjson is said to be about ten times faster than stdlib and has built-in NumPy support, so migration has a cost). Otherwise use Trail of Bits' `meteorjson` fork (orjson 3.13 API-compatible), maintained through 2027-05-31 with no ongoing guarantee.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Reasonable, though adopting a fork from the same party that published the advisory is itself a trust decision, and a time-boxed fork is a stopgap.

### Claim 5: Find transitive users with tooling, then shim if no update exists
- **Evidence**: Advisory commands: `uv tree --frozen --invert --package orjson` or `pip show orjson`; `meteorjson[orjson]` is a compatibility shim that redirects imports but "may fail in some setups".
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: Practical and concrete. Import rewriting needs manual review for aliased imports and multi-module lines.

### Claim 6: The disclosure process stalled for months against an unresponsive maintainer
- **Evidence**: Timeline (2026): Jul 25 discovery; Aug 6 first email; Aug 14 and Oct 7 releases (3.12.0, 3.13.0) shipped without a fix; Aug 19 PSF's Seth Larson reached out; Oct 15 OpenAI CNA CVEs; Oct 26 CERT/CC engaged; Nov 2 CERT could not reach the maintainer, assigned two CVEs; Nov 17 deadline passed; Dec 10 public disclosure.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: A real-world failure case for coordinated disclosure when the maintainer is absent, as opposed to the cooperative-maintainer model assumed in the OpenAI framework note. About 4.5 months from discovery to disclosure.

## Concrete Artifacts

```
# Trail of Bits advisory, mitigation commands (attributed; relayed via fetch summary)
uv add meteorjson
uv remove orjson
# requirements.txt: replace orjson line with
meteorjson>=3.12,<4
# find transitive dependents
uv tree --frozen --invert --package orjson
pip show orjson
```

## Cross-References

- **Corroborates**: `failure-microsoft-mastra-npm-supply-chain-compromise-sapphire-sleet.md` (Claim 1: single-maintainer risk; Claim 8: pinning/dependency-review mitigations). Different mechanism (account takeover vs. unresponsive maintainer) but same single-maintainer dependency fragility.
- **Contradicts**: none found.
- **Extends**: `blog-openai-coordinated-disclosure-critical-vulnerabilities.md` (Claim 3 expects AI-found vulnerabilities to increase; Claim 11 says small maintainer teams need help). This is a concrete case where a solo maintainer did not engage at all. OpenAI is a participant in the discovery here.
- **Novel**: A specific, named, unpatched critical vulnerability in a core dependency of popular AI tooling (vLLM, DSPy, AutoGPT, Streamlit), with a time-boxed fork remedy.

## Guide Impact

- **Security chapter (guide/security.md)**: Add orjson as a worked example of a transitive-dependency risk in AI stacks, with the `uv tree --invert` audit step. Do not state the AI-discovery claim until verified against the advisory.
- **Guardrails chapter (guide/guardrails.md)**: Treat serialization/parsing of untrusted data as a trust boundary; do not assume a fast native library is safe.
- **Harness/teams material**: If dependency hygiene is covered, add "maintainer unresponsiveness" as a risk criterion alongside compromise.

## Extraction Notes

- Fetched the Willison post and the Trail of Bits advisory via a summarizing fetch tool, so nothing could be verbatim-extracted beyond the one short fragment. Most claims therefore carry no direct quote by design. The Assayer should check the advisory directly.
- Exploit code listings in the advisory were not captured.
- Unverified from triage: the GPT-5.6 / GPT-6 / GPT-6 Cyber discovery detail, and the ~3,000 direct / ~17,000 indirect figures (the latter is confirmed in the advisory fetch).
