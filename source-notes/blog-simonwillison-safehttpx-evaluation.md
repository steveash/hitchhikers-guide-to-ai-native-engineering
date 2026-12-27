---
source_url: https://simonwillison.net/2026/Dec/21/safehttpx-evaluation/
source_type: blog-post
title: "Fetching and streaming user-provided URLs with safehttpx"
author: Simon Willison
date_published: 2026-12-21
date_extracted: 2026-12-27
last_checked: 2026-12-27
status: current
confidence_overall: emerging
issue: "#5904"
---

# Fetching and streaming user-provided URLs with safehttpx

> A short Simon Willison post linking an LLM-generated (Codex + GPT-6.3 Astra) research report that tests a Python SSRF-safe fetch library; useful as a concrete example of SSRF/DNS-rebinding/resource-exhaustion risks for any agent tool that fetches user- or model-supplied URLs, and of using a coding agent to run an evidence-based library evaluation.

## Source Context

- **Type**: blog-post (short; the substance is in the linked report at https://github.com/simonw/research/tree/main/safehttpx-evaluation#readme, which I read via its raw README)
- **Author credibility**: Simon Willison, long-time Python/Datasette developer and prolific LLM tooling writer. The report itself is labeled AI-generated ("This is an AI-generated research report. All text and code in this report was created by an LLM"), so claims rest on the reproducible tests, not on author review of each line.
- **Scope**: Evaluation of safehttpx 0.2.3 (Gradio) with httpx2 2.18.1: IP validation/pinning, DNS resolver fallback, redirects, size limits, memory use. Not an agent-security piece; the AI angle is only that an agent produced the evaluation. Test environment was simulated DNS and local servers, so live-network behavior is untested.

## Extracted Claims

### Claim 1: Server-side URL fetching combines several distinct attack classes
- **Evidence**: Author's framing in the post; standard SSRF/DNS-rebinding threat model.
- **Confidence**: settled
- **Quote**: "You need to watch out for DNS rebinding attacks, where you resolve DNS from an attacker's server which then switches the response to something malicious in between your initial check and your final response."
- **Our assessment**: Accurate and well established. Relevant because an agent "fetch URL" tool is exactly a user-initiated HTTP request from inside an application, with the model as an extra, injectable source of URLs.

### Claim 2: Validating then re-resolving is unsafe; connecting to the validated IP while preserving Host/SNI mitigates DNS rebinding
- **Evidence**: Tested with synthetic DNS answer `1.1.1.1` for `download.test`; socket address was `1.1.1.1:8443`, server saw `Host: download.test:8443`, SNI was `download.test`; wrong-hostname certificate failed before any HTTP request.
- **Confidence**: emerging (single library, simulated DNS)
- **Quote**: "The [secure transport](https://github.com/gradio-app/safehttpx/blob/d36367740b46c98c08137399e85c4e7fa36079fd/safehttpx/__init__.py#L170-L206) connects to the IP address that passed the check."
- **Our assessment**: Sound design pattern (resolve once, validate, pin). Evidence is a unit-level test, not a live attack.

### Claim 3: The stock resolver can leak internal hostnames to Google DNS (split-DNS hazard)
- **Evidence**: Four-case controlled-DNS table; when the system resolver returns only private IPs and Google DoH returns a public IP, the request connects to the public IP.
- **Confidence**: emerging
- **Quote**: "A name that resolves to an internal address locally can be sent to Google and fetched at a different, public address."
- **Our assessment**: A real surprise: a "safe" library can send internal names to a third party and fetch from a different address. Worth citing as a "read the dependency's resolver behavior" example.

### Claim 4: Default GET helpers buffer whole responses and have no size limit
- **Evidence**: Memory table (peak MiB, 128 MiB body): `await get()` 345.0–347.3; `await get(max_bytes=…)` 353.7; `get_sync()` ~331; sync/async stream ~43–44. `stream=True` raised `TypeError`.
- **Confidence**: emerging (macOS ARM64, CPython 3.15.0, two runs)
- **Quote**: "The default has **no size limit**."
- **Our assessment**: Concrete resource-exhaustion evidence; a fetch tool exposed to an agent needs explicit byte budgets and streaming, or a hostile or merely huge URL can exhaust memory.

### Claim 5: Streaming with pinned transport keeps memory flat even for 1 GiB responses
- **Evidence**: 1 GiB HTTPS stream hashed with matching byte count and SHA-256; peak memory rose from 61.3 to 66.5 MiB.
- **Confidence**: emerging
- **Quote**: "In a separate HTTPS test I streamed and hashed a **1 GiB** response with a 5.2 MiB increase in peak memory."
- **Our assessment**: Credible; caveat that baseline included pytest and a server thread.

### Claim 6: Library-level validation is not enough; isolate the fetcher at network level and control budgets in the application
- **Evidence**: Author's production recommendations; cites OWASP SSRF cheat sheet. Notes a "public" address can still serve a private app, and that per-phase timeouts don't stop slow-trickle responses (hence `asyncio.timeout()`).
- **Confidence**: settled
- **Quote**: "I'd keep the fetcher isolated from internal services, metadata endpoints and sensitive public addresses using [network-level restrictions](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)."
- **Our assessment**: Defense in depth matches mainstream guidance; aligns with sandbox/egress-control notes in the corpus.

### Claim 7: Footguns in the API: `domain_whitelist` and custom transports skip validation
- **Evidence**: Report notes matching names skip address validation and pinning; passing `_transport` or `False` skips built-in validation. Redirects are off by default; HTTPS→HTTP redirects were allowed when enabled; arbitrary custom headers survive cross-origin redirects.
- **Confidence**: emerging
- **Quote**: "**Be careful with `domain_whitelist`.**"
- **Our assessment**: Useful as an example of security-named parameters with non-obvious semantics.

### Claim 8: A coding agent can produce a reproducible, test-backed library evaluation
- **Evidence**: Post says Codex + GPT-6.3 Astra did the evaluation; report states 112 tests passed on CPython 3.11–3.15 with simulated DNS and local servers.
- **Confidence**: anecdotal
- **Quote**: "Here's a research report where I had Codex + GPT-6.3 Astra evaluate the library for me."
- **Our assessment**: The only AI-native claim. The report's own disclaimer and its explicit statement that live DNS/routing/firewall behavior depends on deployment show the limits; humans should still verify before relying on it.

## Concrete Artifacts

Pinned-transport streaming pattern (from the linked report README, by Codex/GPT-6.3 Astra):

```python
@asynccontextmanager
async def stream(url):
    url = httpx2.URL(url)
    if url.scheme not in ("http", "https") or not url.host:
        raise ValueError("Invalid URL")

    ip = await safehttpx.async_validate_url(url.host)
    transport = safehttpx.AsyncSecureTransport(ip)

    async with httpx2.AsyncClient(transport=transport) as client:
        async with client.stream("GET", url, follow_redirects=False) as response:
            response.raise_for_status()
            yield response
```

Memory table (peak MiB, from the report):

```
Client                    8 MiB        128 MiB
await get()               63.1–63.2    345.0–347.3
await get(max_bytes=…)    61.8–62.0    353.7
Async stream              44.3–44.5    44.3–44.4
```

## Cross-References

- **Corroborates**: `blog-simonwillison-smolmachines-untrusted-sandbox.md` and `blog-primeradiant-external-sandboxes-coding-agents.md` (isolating untrusted execution/network access rather than trusting in-process checks) — thematic only; those notes concern agent sandboxes, not URL fetching.
- **Contradicts**: none found.
- **Extends**: `blog-simonwillison-prompt-injection-role-confusion.md` — thematic: model-supplied URLs are an injection-reachable input to a fetch tool.
- **Novel**: Concrete SSRF/DNS-rebinding/memory-exhaustion measurements for a URL-fetch primitive; no existing note covers SSRF or DNS rebinding.

## Guide Impact

- **Security chapter**: Optionally add a short example under tool-level guardrails: an agent URL-fetch tool needs resolve-validate-pin, no redirects by default, byte and wall-clock budgets, and network-level egress isolation (Claims 2, 4, 6). Low priority; evidence is a single library evaluation.
- **Guardrails chapter**: Could cite Claim 3/7 as an example that security-labeled dependencies need behavior review (resolver fallbacks, whitelist semantics).

## Extraction Notes

- The blog post itself is ~5 sentences; I followed its link to the research report README (raw GitHub) and extracted from there. I did not read `notes.md` or the code files.
- Quotes are verbatim from the blog post (claims 1, 8) or the report README (others).
- Prospector flagged the AI angle as thin; kept claims focused on SSRF/resource-exhaustion per triage, with one claim on agent-generated evaluation.
