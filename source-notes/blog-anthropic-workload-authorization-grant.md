---
source_url: https://claude.com/resources/articles/workload-authorization-grant
source_type: blog-post
title: "Workload Authorization Grant: an open standard for secure agent access"
author: Anthropic (no individual byline)
date_published: 2026-12-08
date_extracted: 2026-12-09
last_checked: 2026-12-09
status: current
confidence_overall: emerging
issue: "#5481"
---

# Workload Authorization Grant: an open standard for secure agent access

> Anthropic announces WAG, an OAuth-based open standard (IETF draft) in which each agent receives its own short-lived credential from its platform and exchanges it at a system's authorization server for a scoped access token, with named MCP-server and identity-provider adopters.

## Source Context

- **Type**: blog-post (first-party Anthropic product announcement, claude.com/resources/articles, Dec 8, 2026, 5 min read; products: Claude Managed Agents, Claude Tag)
- **Author credibility**: Anthropic is a co-author of the standard and the vendor of both launch platforms, so adoption and benefit claims are vendor-reported. The standard itself is an external IETF draft co-authored by engineers from several companies.
- **Scope**: Motivation (shared keys/service accounts), the high-level flow, the three adopter roles (platforms, MCP servers, IdPs), named adopters, standards status, and availability. It does NOT give protocol-level detail (token formats, claims, exchange grant types, revocation mechanics); that lives in the linked IETF draft and MCP extension, which were not read for this note.

## Extracted Claims

### Claim 1: Authorization assumes a human behind each request, which breaks when agents act for teams and organizations
- **Evidence**: Argument by description of the failure mode; no data.
- **Confidence**: emerging
- **Quote**: "Authorization today often assumes a person is behind every request."
- **Our assessment**: Consistent with the per-user-ACL critique in the agent-identity note. Plausible framing; the post offers no measurements.

### Claim 2: Shared API keys / service accounts cause three concrete problems: unattributable calls, over-broad access, and all-or-nothing revocation
- **Evidence**: Stated list; no incident data.
- **Confidence**: emerging
- **Quote**: "Cutting off one agent means replacing the key for all of them"
- **Our assessment**: Useful, crisp rationale for per-agent credentials. The other two bullets in the source are "Systems can't tell which agent is calling" and "Agents often get more access than they need".

### Claim 3: WAG gives each agent its own short-lived credential from its platform, exchanged for a scoped access token
- **Evidence**: Description of the flow only; protocol detail deferred to the draft.
- **Confidence**: emerging
- **Quote**: "With WAG, each agent gets its own short-lived credential from its platform, such as Claude Tag or Claude Managed Agents. The agent presents it to a system's authorization server, which checks that it came from a trusted platform and returns an access token."
- **Our assessment**: The core model. The trust anchor is the platform (issuer), checked by the target system's authorization server. Same shape as OIDC workload federation, applied to the agent-to-tool direction.

### Claim 4: Per-agent credentials enable cross-system tracing and revocation without affecting other deployments
- **Evidence**: Assertion.
- **Confidence**: emerging
- **Quote**: "With no shared key, access can easily be revoked without affecting other deployments."
- **Our assessment**: Logically follows from the design; "easily" is untested. Whether revocation is of the grant at the platform or the token at the target is not specified.

### Claim 5: Three roles can adopt WAG: agent platforms issue, MCP servers accept, identity providers broker trust
- **Evidence**: Role descriptions; Claude Managed Agents issues WAGs from a credential vault; Claude Tag admins use federated agent access to choose which Slack channels can reach a system.
- **Confidence**: emerging
- **Quote**: "Claude Managed Agents issues WAGs from a credential vault, so long-running agents can reach MCP servers without stored API keys."
- **Our assessment**: Extends the Claude Tag per-channel identity model into a cross-vendor flow. "Without stored API keys" is a notable claim for long-running agents.

### Claim 6: IdPs between agents and MCP servers reduce the trust-relationship count from N platforms to one IdP
- **Evidence**: Architectural claim; Defakto supports WAG, Okta is "building support".
- **Confidence**: emerging
- **Quote**: "sit between agents and MCP servers, so a server only needs to trust a company's identity provider, rather than every agent platform separately."
- **Our assessment**: Sound architectural argument (federation hub). Only one IdP is claimed to ship support today.

### Claim 7: Named adopters: Datadog and PostHog MCP servers, CVS Health in production-like reference architecture
- **Evidence**: Vendor-reported; no independent confirmation.
- **Confidence**: anecdotal
- **Quote**: "CVS Health uses WAG to connect agents built on Claude Managed Agents to its internal MCP servers."
- **Our assessment**: Mark as vendor-reported. The CVS claim that the setup is in its "supported reference architecture" so that teams can build agents "without an administrator setting each one up by hand" is the practical benefit (reduced per-agent admin toil), unquantified.

### Claim 8: WAG is proposed as an IETF draft co-authored across Anthropic, Defakto, Okta, OpenAI, and Ping Identity
- **Evidence**: Linked draft: draft-carleton-workload-authz-grant (not read in depth).
- **Confidence**: emerging
- **Quote**: "WAG is proposed as an IETF draft, co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity."
- **Our assessment**: Cross-vendor authorship (incl. OpenAI) is a stronger signal than a single-vendor spec, but it is a draft, not a ratified standard.

### Claim 9: Availability is beta only
- **Evidence**: Availability statement.
- **Confidence**: settled (as a statement of status on the date)
- **Quote**: "WAG is available today as a public beta in Claude Tag and a private beta in Claude Managed Agents for hosted and self-hosted deployments."
- **Our assessment**: Guide should not present WAG as generally available; Managed Agents access is request-gated.

## Concrete Artifacts

No code or config in the post. Linked resources (listed, not read):

```
Source: claude.com/resources/articles/workload-authorization-grant (links section)
- Accept WAGs in MCP servers: https://platform.claude.com/docs/en/managed-agents/accept-workload-authorization-grants
- MCP extension: github.com/modelcontextprotocol/ext-auth (experimental/workload-identity-federation.mdx)
- IETF draft: datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/
- Claude Tag federated access docs: claude.com/docs/claude-tag/admins/federated-access/overview
```

Flow as described in the post:

```
Agent platform --issues short-lived credential--> Agent
Agent --presents credential--> System's authorization server
Authorization server --verifies trusted platform--> returns scoped access token
Agent --token--> MCP server / system
(optional: company IdP sits between agents and MCP servers)
```

## Cross-References

- **Corroborates**: `blog-anthropic-agent-identity-access-model.md` Claim 1 (per-user ACLs unworkable for team AI) and Claim 12 (revoking an agent identity ends access across systems); `blog-anthropic-workload-identity-federation.md` Claim 3 (replace static keys with short-lived scoped credentials) and Claim 5 (per-workload identity and audit trails).
- **Contradicts**: None found.
- **Extends**: `blog-anthropic-agent-identity-access-model.md` Claim 8 (credentials injected at network boundary) and Claim 13 (roadmap for JIT credential grants): WAG is a standards-based mechanism for per-agent, short-lived grants across vendors, though the post does not itself say it is the roadmap item. `blog-anthropic-workload-identity-federation.md` Claim 7 (OIDC token federation into Claude Platform) covers the inbound-to-Claude direction; WAG covers agents calling external systems/MCP servers. Also see `blog-simonwillison-sean-lynch-mcp-auth-gateway.md` for the MCP auth-gateway pattern.
- **Novel**: Open cross-vendor standard (IETF draft with OpenAI, Okta, Ping co-authors); the IdP-brokered trust model for MCP servers; named third-party adopters (Datadog, PostHog, CVS Health, Defakto).

## Guide Impact

- **security.md**: Add WAG as the emerging standards-based answer to shared agent API keys/service accounts, marked beta, vendor-reported adoption, citing this note alongside the agent-identity and WIF notes. Recommend (as a design principle) one credential per agent, short-lived, scoped, individually revocable.
- **multi-agent.md** (if agents acting for teams are discussed): note that team-level agents need identities distinct from users; point to WAG's issue/accept/broker roles.
- Avoid describing spec-level behavior until the IETF draft is mined.

## Extraction Notes

- Read the full article via raw HTML fetch; quotes were verified against that text. Did not follow linked IETF draft or docs pages (post is thin on technical detail; a follow-up source for the draft would be worthwhile).
- All adoption claims are vendor-reported by a co-author of the standard.
