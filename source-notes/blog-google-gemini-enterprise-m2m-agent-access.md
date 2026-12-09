---
source_url: https://developers.googleblog.com/securing-machine-to-machine-access-to-gemini-enterprise-agents/
source_type: blog-post
title: "Securing machine-to-machine access to Gemini Enterprise agents"
author: Madhav Sood and Neeraj Agrawal (Forward Deployed Engineers, Google Cloud)
date_published: 2026-12-08
date_extracted: 2026-12-09
last_checked: 2026-12-09
status: current
confidence_overall: emerging
issue: "#5487"
---

# Securing machine-to-machine access to Gemini Enterprise agents

> A vendor how-to showing per-agent least privilege for non-human callers: a two-layer IAM model (project API gate plus per-agent Agent User on Restricted agents) and three keyless caller-identity patterns chosen by where the workload runs.

## Source Context

- **Type**: blog-post (vendor how-to with IAM policy JSON, curl/A2A examples, and a companion repo `madhav0407/gemini-enterprise-m2m-agent-samples`, not reviewed)
- **Author credibility**: Two Google Cloud Forward Deployed Engineers describing Google's own product. First-hand product knowledge; no independent validation, metrics, or incident data.
- **Scope**: Machine callers (CI/CD, Cloud Run, ticketing, other clouds) invoking specific agents inside one shared Gemini Enterprise app. Does not cover human/delegated-user auth (see the earlier companion post) or prompt-level controls. Product-specific roles and endpoints; the pattern generalizes.

## Extracted Claims

### Claim 1: Machine callers in a shared agent app tend to get over-privileged because the UI cannot assign per-agent permissions to machine identities
- **Evidence**: Author assertion with a motivating scenario (IT, Finance, HR, Legal agents in one app).
- **Confidence**: emerging
- **Quote**: "Because the Gemini Enterprise UI doesn't assign per-agent permissions to machine identities, teams often fall back on risky shortcuts: opening agents to All users, granting broad project roles, or exporting static Service Account keys."
- **Our assessment**: Plausible and a familiar failure mode: when the fine-grained control path is awkward, teams take the coarse one. Names three concrete shortcuts worth listing as anti-patterns.

### Claim 2: Isolation within a shared app comes from two independent IAM checks: a project-level API gate and a per-agent grant on Restricted agents
- **Evidence**: Role description (Discovery Engine User on project; Agent User on each agent); verified, per the author, with two restricted agents (Agent Engine-hosted IT agent, low-code Finance agent) in the companion repo.
- **Confidence**: emerging
- **Quote**: "A bot authorized for one restricted agent can call it, while calls to any other restricted agent in the same app are rejected with a 403 error."
- **Our assessment**: Sound defense-in-depth structure. The 403 behaviour is vendor-asserted; we did not run the repo.

### Claim 3: Broad project editor/admin roles on machine callers silently defeat Restricted sharing
- **Evidence**: Stated warning in the Layer 1 description.
- **Confidence**: emerging
- **Quote**: "Avoid granting broad project editor or admin roles to machine callers, because those roles bypass restricted sharing across every agent in the app."
- **Our assessment**: High-value operational gotcha: a per-agent control is only as strong as the broadest role the caller holds elsewhere. Generalizes to any agent platform with layered grants.

### Claim 4: Per-agent policy updates are whole-policy replacements, so version, etag and existing bindings must be preserved (and the API is Preview)
- **Evidence**: Two-step curl procedure (getIamPolicy then setIamPolicy), plus a helper script in the repo.
- **Confidence**: emerging
- **Quote**: "Updating replaces the full policy, therefore always preserve the returned policy version, etag and any existing bindings"
- **Our assessment**: A real footgun: a naive "add me" write can drop an existing owner binding or clobber a concurrent change. Automating grants through an agent or script needs read-modify-write with etag.

### Claim 5: Registered custom agents expose a built-in A2A endpoint for headless execution, which is what M2M callers use
- **Evidence**: A2A `message:send` curl example with bearer token and quota-project header.
- **Confidence**: emerging
- **Quote**: "Every custom agent registered in Gemini Enterprise (whether built with ADK, A2A, or Workflow Builder) exposes a built-in A2A endpoint for direct headless execution without interactive confirmation prompts"
- **Our assessment**: Notable: "without interactive confirmation prompts" means no human-in-the-loop gate on this path, so the IAM layers are the only control. Strengthens the case for tight per-agent grants.

### Claim 6: Workloads already on Google Cloud should attach a dedicated service account and use ADC rather than static keys (Pattern 1)
- **Evidence**: Pattern description; local testing via service account impersonation.
- **Confidence**: settled
- **Quote**: "Because the caller already runs on Google Cloud, attach a dedicated Service Account to the workload and skip static JSON keys:"
- **Our assessment**: Standard cloud practice; unremarkable but correct. One dedicated SA per caller is what makes per-agent grants meaningful.

### Claim 7: External callers should default to direct Workload Identity Federation, with grants to a single subject or an attribute group (Pattern 2)
- **Evidence**: `principal://` and `principalSet://` member JSON mapping token subject and department claims.
- **Confidence**: emerging
- **Quote**: "Attribute group: Grants access to every bot whose verified token carries a matching claim (here, the IT operations department), while blocking bots from other departments such as finance."
- **Our assessment**: Claim-based group grants scale better than per-bot bindings but make the IdP's claim hygiene part of the trust boundary. Federated tokens also need the quota project header passed explicitly (author notes this).

### Claim 8: WIF plus service-account impersonation trades an extra hop for governance benefits (Pattern 3)
- **Evidence**: Three listed reasons; gating via Workload Identity User on the SA only for the authorized attribute group.
- **Confidence**: emerging
- **Quote**: "Bots outside the finance department are turned away before a Service Account token is ever minted, and the resulting token can reach only the Finance agent."
- **Our assessment**: The reasons (shared binding across pools, 15-minute tokens vs 1-hour STS default, SA-email audit logs) are the actual decision criteria. Adds a second authorization gate before any usable credential exists.

### Claim 9: Choose the pattern by where the caller runs, defaulting to direct WIF off-cloud
- **Evidence**: Closing decision list.
- **Confidence**: emerging
- **Quote**: "Calling from Azure, AWS, ServiceNow, or CI/CD? Default to Pattern 2 (Direct WIF). Use Pattern 3 (WIF + Service Account impersonation) when your governance model requires a Service Account identity."
- **Our assessment**: A usable decision rule; the Pattern 2 default is a vendor preference, not an evidence-based result.

## Concrete Artifacts

```
Source: Google Developers Blog, 2026-12-08 (verbatim)
{
  "role": "roles/discoveryengine.agentUser",
  "members": [
    "principal://iam.googleapis.com/projects/123456789012/locations/global/workloadIdentityPools/ge-m2m-external-pool/subject/it-bot-1",
    "principalSet://iam.googleapis.com/projects/123456789012/locations/global/workloadIdentityPools/ge-m2m-external-pool/attribute.department/it-ops"
  ]
}
```

```
Source: same post (condensed from the setIamPolicy example)
1. GET  <agent>:getIamPolicy?options.requestedPolicyVersion=3   -> capture version, etag, bindings
2. POST <agent>:setIamPolicy  {policy:{version, etag, bindings:[{role: roles/discoveryengine.agentUser,
                                members:[existing..., machine principal]}]}}
Caller: POST .../agents/${AGENT_ID}/a2a/v1/message:send with Authorization: Bearer ${CALLER_TOKEN}
        and X-Goog-User-Project: ${PROJECT_ID}
```

## Cross-References

- **Corroborates**: `blog-google-gemini-enterprise-custom-ui-auth.md` Claim 3 (keyless STS exchange avoids service-account keys) and Claim 2 (a shared workload identity is seen as one identity); this post operationalizes the shared-identity case by narrowing it per agent. `blog-anthropic-agent-identity-access-model.md` Claim 4 (per-compartment agent access) parallels per-agent grants to machine identities; Claim 11 (minimal-footprint start, deliberate incremental grants) matches the least-privilege posture.
- **Contradicts**: None.
- **Extends**: `blog-google-gemini-enterprise-custom-ui-auth.md`: that note covers human/delegated flows and mentions WIF only as the shared-bot option; this adds the per-agent Agent User layer, the Restricted-sharing model, and the Pattern 3 impersonation trade-off. `blog-anthropic-workload-identity-federation.md` (Claim 3, short-lived scoped credentials replacing static keys; Claim 7, federation rules bind external identities to service accounts) covers the same primitive on another platform. `blog-google-adk-zero-trust-agents.md` Claim 4 (per-agent service account identity) is the identity-for-writes counterpart.
- **Novel**: Two-layer project-gate plus per-agent IAM on a multi-agent app; warning that broad project roles bypass restricted sharing; replace-whole-policy etag gotcha; criteria for choosing between direct WIF and WIF plus SA impersonation.

## Guide Impact

- **guide/security.md**: add a short sidebar on non-human callers of shared agent platforms: grant per agent, not per project (Claims 2, 3), avoid broad project roles, and prefer keyless identities (Claims 6-8). Cite as one vendor's implementation, `emerging`.
- **guide/guardrails.md**: note that headless agent endpoints (Claim 5) bypass interactive confirmation, so authorization scope is the primary blast-radius control; add the read-modify-write/etag caution (Claim 4) for automated permission grants.

## Extraction Notes

- Read the full article via the raw HTML text; did not follow the companion repo or the linked docs. Untested vendor claims (403 isolation, token lifetimes) remain unverified.
- Figures/diagrams: none relevant found in the text. The article reports no metrics or incidents.
- Quotes were copied from the page text. Claim 4's quote is a contiguous fragment ending without terminal punctuation.
- Per the Prospector, only the new material was extracted; overlap with the custom-UI note is cross-referenced rather than re-extracted.
