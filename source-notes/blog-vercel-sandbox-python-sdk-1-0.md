---
source_url: https://vercel.com/changelog/vercel-sandbox-python-sdk-1-0-is-now-available
source_type: blog-post
title: "Vercel Sandbox Python SDK 1.0 is now available"
author: Scott Trinh (Vercel)
date_published: 2026-11-16
date_extracted: 2026-12-14
last_checked: 2026-12-14
status: current
confidence_overall: emerging
issue: "#5611"
---

# Vercel Sandbox Python SDK 1.0 is now available

> Short vendor changelog announcing a stable 1.0 Python SDK for Vercel Sandbox (context-manager cleanup, AnyIO async, a sync module, a bytes-based command I/O breaking change), useful mainly as evidence that sandboxed execution of agent-generated code is now a first-class, stable API in Python.

## Source Context

- **Type**: blog-post (Vercel changelog entry, ~150 words). One linked page was followed: the Python SDK reference (`vercel.com/docs/sandbox/python-sdk-reference`, which redirects to `/docs/sandbox/sdk/python`). Details of the API surface below come from that reference, and are labelled as such.
- **Author credibility**: First-party vendor announcement. Authoritative about what the SDK offers; not independent evidence of quality, adoption or performance.
- **Scope**: Covers the 1.0 stabilization, cleanup and async/sync model, install command, and a one-line upgrade warning. Does NOT cover metrics, benchmarks, security properties, pricing, or the full list of 0.x breaking changes (deferred to external "release notes").

## Extracted Claims

### Claim 1: The Python SDK reaches 1.0, stabilizing its public API with feature parity to the TypeScript SDK
- **Evidence**: Vendor statement only. No parity matrix or metrics in the changelog.
- **Confidence**: anecdotal (vendor-stated, unverified)
- **Quote**: "stabilizes its public API and brings feature parity with the TypeScript SDK"
- **Our assessment**: Plausible; the SDK reference does document a broad surface (sandbox lifecycle, files, drives, snapshots, network policies, interactive commands). We did not diff against the TS SDK, so "parity" stays vendor-stated. The practical signal is that semver-stable Python bindings now exist, lowering the risk of building agent harnesses (mostly Python) on this runtime.

### Claim 2: Context managers give automatic sandbox cleanup
- **Evidence**: Changelog example caption and the reference's `async with sandbox.create_sandbox() as box:` pattern.
- **Confidence**: emerging
- **Quote**: "includes context managers for automatic sandbox cleanup"
- **Our assessment**: A small but meaningful safety default: leaked sandboxes are a cost and hygiene risk when agents crash mid-run. Language-level scoping is a good pattern, though it covers only the happy path and crashes of the owning process, not orphaned remote sandboxes (those still depend on server-side timeouts).

### Claim 3: Async support is AnyIO-based (asyncio and Trio), with a separate synchronous module
- **Evidence**: Changelog states the AnyIO basis and `vercel.sandbox.sync`; the reference shows stdin/stdout as `anyio.abc` byte streams.
- **Confidence**: emerging
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The changelog says async is AnyIO-based and works with asyncio and Trio, and that synchronous code uses `vercel.sandbox.sync`. Implication: the SDK fits both async agent frameworks and plain scripts or CI jobs without a wrapper.

### Claim 4: Upgrading from 0.x has a breaking change: command input and output are now bytes
- **Evidence**: Changelog warning; the reference confirms: `run_command()` streams to `sys.stdout.buffer`/`sys.stderr.buffer`, `capture_output=True` stores `bytes` on `CompletedCommand`, `input` must be `bytes | bytearray | memoryview`, and a text stream raises `TypeError`.
- **Confidence**: settled (stated in both changelog and reference)
- **Quote**: "the switch to bytes for command input and output"
- **Our assessment**: Real migration hazard for agent tool wrappers that pass strings or treat `stdout` as `str`. Bytes is the more correct default for arbitrary agent-run commands (binary output, mixed encodings), at the cost of explicit `.decode()`. The changelog defers the full breaking-change list to release notes we did not read.

### Claim 5: The headline use cases are running AI-generated code, testing changes, and analyzing datasets in isolation
- **Evidence**: Positioning sentence plus the example (clone a Git branch, run the test suite, clean up).
- **Confidence**: anecdotal
- **Quote**: (no direct quote; see paraphrase in Our assessment)
- **Our assessment**: The changelog frames sandboxes as the execution target for AI-generated code. The example is the "run tests on a branch in a disposable VM" loop, which is the verification step in many agent workflows. No evidence is offered that it improves safety or outcomes.

### Claim 6: Sandboxes can be seeded from a Git repo, tarball, or snapshot, with network policy controls (reference doc)
- **Evidence**: SDK reference: `source` accepts `GitSource | TarballSource | SnapshotSource | None`; `network_policy` is "Outbound network policy."; `GitSource` takes `url`, `depth`, `revision`, and optional HTTP basic-auth `username`/`password`.
- **Confidence**: emerging (first-party docs)
- **Quote**: "Outbound network policy."
- **Our assessment**: Outbound network policy is the relevant control for agent exfiltration risk; the docs describe it but the changelog does not discuss it. Passing Git credentials as basic-auth parameters means secrets enter the calling process, and the reference's separate credentials concept page is the place to check for brokering. Not read here.

### Claim 7: Authentication resolves a Vercel OIDC token first, then falls back to token/project/team env vars (reference doc)
- **Evidence**: SDK reference "Authentication" section.
- **Confidence**: emerging (first-party docs)
- **Quote**: "A Vercel OpenID Connect (OIDC) token from the current Vercel request or `VERCEL_OIDC_TOKEN`."
- **Our assessment**: Short-lived OIDC tokens are the better path; the long-lived `VERCEL_TOKEN` fallback is a standing credential in the harness environment and should not be exposed inside the sandbox.

## Concrete Artifacts

Install command (changelog):

```
uv add 'vercel-sandbox>=1.0'
```

Changelog example description (the page's code block is not reproduced verbatim here; WebFetch returned a description): an async `main()` that creates a sandbox from a Git repository and branch, runs `uv run pytest -q` with `check=True`, and is started via `asyncio.run(main())`; caption "Run tests from a Git branch, then automatically clean up the sandbox".

Git source example (from the Python SDK reference, not the changelog):

```python
from vercel import sandbox
from vercel.sandbox import GitSource

box = await sandbox.create_sandbox(
    source=GitSource(
        url="https://github.com/vercel/sandbox-example-next.git",
        revision="main",
        depth=1,
    )
)
```

## Cross-References

- **Corroborates**: `blog-vercel-herdr-agent-sandboxes.md` (Claim 1) and `blog-vercel-cursor-cloud-agents-vercel-sandbox.md` (Claim 2) both treat Vercel Sandbox as an isolated execution environment for agents; this note shows the same primitive now has a stable Python SDK.
- **Contradicts**: None found.
- **Extends**: `blog-vercel-sandbox-managed-images.md` (Claim 1, the `runtime` to `image` migration) by adding the language-binding layer; the Python reference's `source` and `network_policy` parameters sit alongside the image model.
- **Novel**: First Python-SDK coverage in the corpus; the bytes-vs-text I/O breaking change and the OIDC-first credential order are not in prior Vercel Sandbox notes. No metrics are present (unlike `blog-vercel-sandbox-routing-18x-faster.md`).

## Guide Impact

- **Chapter security (guide/security.md)**: If sandboxed execution is discussed with Vercel Sandbox as an example, note that a stable Python SDK exists and that network policy and credential handling are the controls to configure. Weak evidence (vendor changelog); suitable as a supporting citation only.
- **Chapter delegation (guide/delegation.md)**: Could cite the context-manager cleanup pattern as a lifecycle default for disposable execution environments. Low priority.

## Extraction Notes

- The changelog is very short; the page was fetched twice with WebFetch, which returns model-processed text, not raw HTML. Quotes are limited to short fragments that the tool returned in quotation marks; the code block was not obtained verbatim. The Assayer should spot-check quotes against the live page.
- Followed one linked page (Python SDK reference). It is large (~96KB); only the sections on install, `create_sandbox`, command I/O, `GitSource`, and authentication were read closely.
- The 1.0 release notes referenced for breaking changes were not fetched.
- No contradiction found, so no contradiction issue was filed.
