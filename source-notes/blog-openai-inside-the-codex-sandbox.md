---
source_url: https://openai.com/index/inside-the-codex-sandbox
source_type: blog-post
title: "Inside the Codex sandbox"
author: Michael Bolin (OpenAI)
date_published: 2026-11-18
date_extracted: 2026-12-18
last_checked: 2026-12-18
status: current
confidence_overall: settled
issue: "#5717"
---

# Inside the Codex sandbox

> OpenAI's first-party engineering account of the Codex sandbox: conservative `:workspace` defaults and their stated tradeoffs, a harness-mediated per-command escalation model, layered permission-profile config with enterprise constraints, and per-OS enforcement (Seatbelt, bubblewrap+seccomp, MXC) with a shared network proxy, including the author's own statement of where the sandbox stops.

## Source Context

- **Type**: blog-post (vendor engineering post, Engineering category, 2026-11-18).
- **Author credibility**: Michael Bolin, Member of Technical Staff at OpenAI, writing about the harness his team ships. Primary source for Codex internals; code and config are shown. Claims are descriptive of OpenAI's own implementation, not independently audited.
- **Scope**: Defaults, design rationale, harness integration, config language, `codex sandbox` command, and OS-level enforcement. No escape testing, benchmarks, or incident data. Linked docs (security cookbook, config docs) were not followed; the full article was read.

## Extracted Claims

### Claim 1: Conservative defaults that still enable meaningful work: `:workspace` allows workspace writes but keeps `.git` and `.codex` read-only
- **Evidence**: Description of built-in profile behavior; config shown later (`.agents`, `.aws`, `.codex`, `.git` = "read").
- **Confidence**: settled
- **Quote**: "This lets Codex edit source code without seeking permission for every change, while preventing direct changes to .codex/config.toml or Git hooks under .git/hooks."
- **Our assessment**: Concrete, reproducible default. Protecting hooks and agent config from the agent itself is the key design point (self-modification of the control plane).

### Claim 2: Broad filesystem reads are allowed by default, knowingly trading away secret confidentiality for workflow compatibility
- **Evidence**: Design rationale; compilers/runtimes need SDKs and config outside the repo.
- **Confidence**: settled
- **Quote**: "The tradeoff is that sensitive files elsewhere on the machine may also remain readable (such as config files containing API keys)."
- **Our assessment**: Honest and important: the default sandbox is not a confidentiality boundary for local files; it relies on the network being off. Users need `deny` entries for secrets (the post's example denies `**/*.env` and `secrets`).

### Claim 3: Network is disabled by default, which blocks exfiltration but also dependency downloads
- **Evidence**: Profile description; three network options (off, full, proxy-restricted).
- **Confidence**: settled
- **Quote**: "This blocks direct uploads to external services, including attempts to exfiltrate data the command can read."
- **Our assessment**: Read-wide plus network-off is the pairing that makes claim 2 tolerable. Note the post's own caveat that wildcard rules or DNS access can reopen exfiltration (Claim 9).

### Claim 4: The sandbox has a stated limit: a sandboxed command can plant code in a git-ignored local package that later runs outside the sandbox
- **Evidence**: Worked example (`node_modules/prettier`, editor format-on-save); not an observed incident.
- **Confidence**: settled (as a design limitation); the attack is illustrative, not reported in the wild
- **Quote**: "If the user’s editor runs that copy of Prettier on save, simply saving a file could execute the malicious code outside the Codex sandbox."
- **Our assessment**: High-value, vendor-admitted boundary: writes inside the workspace are a persistence/escape channel to any unsandboxed consumer (editor, CI, git hooks outside protected dirs). Also shows why the post frames the sandbox as one layer ("defense in depth") with training and alignment.

### Claim 5: Native OS sandboxing in the user's existing environment is preferred over VMs/containers
- **Evidence**: iOS-on-Mac example: Docker cannot run native Mac toolchains or the simulator; delegating to the host would execute outside the container's sandbox.
- **Confidence**: emerging (a design opinion; contrasts with external-sandbox approaches)
- **Quote**: "For Codex, we prefer to keep things simple by investing heavily in OS-specific sandboxing so Codex can run in the environment that is most appropriate to the task at hand."
- **Our assessment**: Reasonable for local desktop use. It is a different tradeoff from the external/VM sandbox pattern in the Prime Radiant note; not a true contradiction since contexts differ (native-toolchain needs vs. isolation strength).

### Claim 6: Per-command escalation is requested by the model but granted by the harness
- **Evidence**: `sandbox_permissions` field with three values and a `justification`; harness consults user preferences, may prompt or route to auto-review.
- **Confidence**: settled
- **Quote**: "The exec_command tool also lets the model request different permissions for an individual command, but the harness decides whether to grant the request"
- **Our assessment**: Clean separation of proposal from authorization; the enforcement point is outside the model. `require_escalated` means execution outside the sandbox, so the approval policy is the real safety control for that path.

### Claim 7: Child processes inherit the sandbox, so restrictions cover the whole process tree including descendants that outlive the parent
- **Evidence**: API description of `spawn_command_under_sandbox`; seccomp applied to a launcher so it is inherited.
- **Confidence**: settled
- **Quote**: "Each child process inherits its parent’s sandbox constraints, so those restrictions apply throughout the process tree initiated by the command, even to descendants that outlive the original process."
- **Our assessment**: Standard OS property, but worth stating for background-process concerns.

### Claim 8: Permission profiles are layered TOML tables, with enterprise `allowed_permission_profiles` constraints where cloud requirements beat local files
- **Evidence**: Config examples; merge rules (tables merged recursively, arrays replaced whole).
- **Confidence**: settled
- **Quote**: "Tables are merged recursively, with the higher-precedence source winning when values conflict. Arrays are replaced as a whole."
- **Our assessment**: Useful enterprise pattern: users tailor within limits administrators enforce; explicit `false` cannot be overridden by lower layers.

### Claim 9: The network proxy resolves hostnames only after approval, but wildcard rules and DNS access can still leak data
- **Evidence**: Proxy design; explicit-deny-over-allow precedence; unmatched domains suspend the request and delegate to the harness (user prompt or auto-review).
- **Confidence**: settled
- **Quote**: "The order matters here because even a DNS lookup can leak information encoded in a hostname."
- **Our assessment**: Rare, specific treatment of DNS exfiltration. Also admits not all programs honor `*_PROXY` variables; the OS sandbox blocks direct connections as backstop. Relates to the proxy-as-channel concern in blog-green-sandboxing-rogue-agents.

### Claim 10: Enforcement differs per OS: Seatbelt on macOS, bubblewrap plus seccomp-bpf on Linux, MXC on Windows
- **Evidence**: SBPL snippets, bwrap flags, seccomp behavior, MXC JSON.
- **Confidence**: settled
- **Quote**: "Codex’s base profile starts with (deny default), so outbound connections remain blocked unless explicitly allowed."
- **Our assessment**: Includes caveats: `sandbox-exec` is deprecated but still relied on; deny globs are expanded to concrete paths at launch so new matching files are not covered during the command; Linux depends on user-namespace availability (Codex vendors bwrap).

### Claim 11: Linux network isolation needs a relay because the sandbox gets its own network namespace
- **Evidence**: Detailed fd-handoff design: loopback listener inside namespace, host-side process relays to proxy; seccomp blocks standalone Unix domain sockets when proxy enabled.
- **Confidence**: settled
- **Quote**: "On Linux, the command instead connects to a listener inside its isolated namespace, and a process outside the sandbox relays those connections to the configured proxy."
- **Our assessment**: Implementation detail, useful for anyone building their own harness sandbox.

### Claim 12: Windows sandbox is being replaced with Microsoft's MXC to avoid admin setup and persistent host state
- **Evidence**: Listed limitations of old sandbox (admin access, slow ACL operations, persistent ACLs/firewall rules/sandbox users/control-plane files); MXC config example with deny-over-read-only-over-read-write precedence.
- **Confidence**: emerging (transition "currently" in progress)
- **Quote**: "We are currently replacing our existing sandbox with one that makes use of the MXC library."
- **Our assessment**: Signals that vendor-provided OS isolation primitives are maturing; Windows parity is still in transition.

### Claim 13: `codex sandbox` exposes the same sandbox to arbitrary commands, e.g. wrapping stdio MCP servers that Codex does not sandbox itself
- **Evidence**: memory MCP server example with `memory-mcp` profile and `npx --offline`; test of `.vscode` write failing with "Operation not permitted".
- **Confidence**: settled
- **Quote**: "Codex cannot reliably infer which files or network services that server needs, so applying a default sandbox profile could break an otherwise valid configuration."
- **Our assessment**: Practical recipe: MCP servers run unsandboxed by default with user permissions; wrapping them is opt-in. Requires pre-seeding dependencies when network is off.

## Concrete Artifacts

Source: Bolin, "Inside the Codex sandbox" (OpenAI, 2026-11-18).

```python
# Per-command override (from the article)
class ExecCommandToolCall:
    sandbox_permissions: Literal[
        "use_default",
        "with_additional_permissions",
        "require_escalated",
    ] = "use_default"
    justification: str | None = None
    additional_permissions: AdditionalPermissions | None = None
```

```toml
# Custom profile extending the built-in one (from the article)
default_permissions = "dev"

[permissions.dev]
description = "Development with extra read-only protections."
extends = ":workspace"

[permissions.dev.filesystem]
"~/build-cache" = "write"

[permissions.dev.filesystem.":workspace_roots"]
".devcontainer" = "read"
".vscode" = "read"
"**/*.env" = "deny"
"secrets" = "deny"
```

```toml
# Enterprise cloud requirements (from the article)
default_permissions = ":read-only"

[allowed_permission_profiles]
":read-only" = true
":danger-full-access" = false
```

```
# Test a profile (from the article); on macOS fails with:
bash: .vscode/settings.json: Operation not permitted
```

## Cross-References

- **Corroborates**: blog-primeradiant-external-sandboxes-coding-agents Claim 2 ("A sandbox is a protection that doesn't depend on any model's judgment"): Codex enforces limits at OS level rather than via model behavior, though the Codex post explicitly pairs it with training and alignment. Also its Claim 4 (default-deny network with a host allow-list proxy).
- **Contradicts**: none filed. Design preference (native OS sandbox vs. external VM-style sandbox, Prime Radiant Claim 1) differs but is conditioned on context, not a factual conflict.
- **Extends**: blog-green-sandboxing-rogue-agents Claim 5 (sandboxes cannot perfectly isolate useful agents) and Claim 1 (permitted egress proxy turned into a message board): Codex's own admission of the `node_modules` limit and DNS-leak caveat are first-party examples of the same sufficiency limits. blog-primeradiant Claim 7 (Claude Code's Read/Edit bypass the sandbox) contrasts with Codex reusing its sandbox infrastructure for local file reads and modifications.
- **Novel**: Codex's `use_default`/`with_additional_permissions`/`require_escalated` model; the layered profile and managed-requirements config; per-OS enforcement details (SBPL, bwrap/seccomp, MXC); DNS-ordering rationale in the proxy; `codex sandbox` as a reusable primitive for MCP servers.

## Guide Impact

- **guide/guardrails.md (Sandboxes)**: Add Codex `:workspace` as a concrete default profile (workspace-writable, `.git`/`.codex` read-only, broad reads, no network) and state its documented limit: workspace writes to git-ignored packages (`node_modules`) executed later by unsandboxed tools. Cite Claims 1-4.
- **guide/security.md**: Add the read-broadly/no-network pairing and its secret-readability caveat (Claim 2), DNS exfiltration through proxies (Claim 9), and wrapping unsandboxed stdio MCP servers (Claim 13).
- **guide/ref-other-harnesses.md (Codex)**: Document the escalation model (Claim 6), layered config with managed requirements (Claim 8), and per-OS enforcement (Claims 10-12).

## Extraction Notes

- Read the full article (HTML fetched directly; the fetch summarizer was not used for quotes). Quotes were copied from the page text; curly apostrophes preserved.
- Linked pages (security cookbook, config docs, earlier Windows sandbox post, "Unrolling the Codex Agent Loop") were not followed.
- Cross-referenced claim numbers were checked against blog-primeradiant-external-sandboxes-coding-agents and blog-green-sandboxing-rogue-agents headings.
