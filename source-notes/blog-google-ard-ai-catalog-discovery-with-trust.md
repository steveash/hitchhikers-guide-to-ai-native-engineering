---
source_url: https://developers.googleblog.com/connecting-the-agentic-web-with-ard-and-ai-catalog/
source_type: blog-post
title: "Discovery with trust: How we are connecting the agentic web with ARD and AI Catalog"
author: Junjie Bu (Senior Staff Software Engineer) and Alan Blount (Technical Product Manager, Google Cloud AI), Google Developers Blog
date_published: 2026-12-14
date_extracted: 2026-12-15
last_checked: 2026-12-15
status: current
confidence_overall: emerging
issue: "#5631"
---

# Discovery with trust: How we are connecting the agentic web with ARD and AI Catalog

> Google's December 2026 follow-up to the ARD launch spells out the four pre-invocation trust controls (namespace ownership, signed trust manifests, split metadata/execution auth, gateway policy), the AI Catalog/ARD layering, and vendor-reported adoption (SAP, AWS, Microsoft/GitHub, Cisco, Snowflake, Hugging Face), plus a joint MIT/Cisco/Google paper on cross-domain resolution.

## Source Context

- **Type**: blog-post (official Google Developers Blog, Dec. 14, 2026; vendor-authored with contributions described from MIT Media Lab Project NANDA and Cisco Outshift/AGNTCY). Auto-discovered via the trusted `google-developers` feed.
- **Author credibility**: Junjie Bu also co-authored the June ARD launch post (see `blog-google-agentic-resource-discovery.md`) and is a co-author of the cited research paper; Alan Blount is a Google Cloud AI product manager. First-party, promotional in tone; the technical structure (URN scheme, JSON entries, endpoints) is concrete, but adoption statements are the vendor's own characterization.
- **Scope**: Covers the AI Catalog + ARD layering, the four indexed resource types, vendor adoption, a research paper on "discovery islands", the four-control trust checklist, example pointer records (enterprise DNS-SVCB, SMB bakery), and a list of live public finders. Does NOT cover: the trust-manifest wire format itself, the paper's content beyond the blog's summary (the SSRN paper was not read), threat-model analysis, revocation, or any independent interoperability testing. The post's "Four-layer stack" figure is an image and its contents were not extractable as text.

## Extracted Claims

### Claim 1: ARD is built on top of AI Catalog; the two are complementary specs with different jobs
- **Evidence**: Architectural statement; both specs and well-known paths named (`/.well-known/ai-catalog.json`, `/.well-known/ard.json`).
- **Confidence**: emerging
- **Quote**: "Why both? ARD is built on top of AI Catalog."
- **Our assessment**: Clarifies what the June note (Claims 3, 7) left vague ("ai-catalog.json-style"). Publishing inventory (AI Catalog) is separated from search/ranking/federated referral (ARD). Practical: an org can publish only `ai-catalog.json` for catalog-only consumers, or `ard.json` for search indexers and coding harnesses.

### Claim 2: Finders rank skills with `representativeQueries` so harnesses load only the needed skill (progressive disclosure)
- **Evidence**: Described design; no measurements.
- **Confidence**: emerging
- **Quote**: "ARD finders rank skills using representativeQueries, so harnesses load only the needed skill through progressive disclosure."
- **Our assessment**: Ties discovery to context-budget management: the finder, not the harness, does the narrowing. Unverified how well ranking performs in practice; no benchmarks given.

### Claim 3: Unverified discovery is a security incident in production; four controls must be verified before an agent calls an external capability
- **Evidence**: Assertion by the authors, framed as "the number one requirement we hear from enterprise architects and security teams". No incident data.
- **Confidence**: emerging
- **Quote**: "In a production bank, healthcare network, or retail platform, unverified discovery is an immediate security incident."
- **Our assessment**: Sensible checklist framing (identity, provenance, split auth, gateway policy). Authoritative-sounding but a design position, not an empirical finding. Useful as a pre-connection checklist in the security chapter.

### Claim 4: Namespace ownership of `urn:air:<publisher-FQDN>:...` identifiers must be verifiable via DNS, SPIFFE/SPIRE, DIDs, or Agent Name Service
- **Evidence**: Spec-level identifier format and list of backing mechanisms; GoDaddy ANS described as X.509 + optional DANE/TLSA + SCITT transparency log.
- **Confidence**: emerging
- **Quote**: "Does the publisher actually control the namespace claiming this URN (urn:air:<publisher-FQDN>:<namespace...>:<short-name>), backed by DNS authority, SPIFFE/SPIRE workload identities, W3C Decentralized Identifiers (DIDs), or the Agent Name Service (ANS)?"
- **Our assessment**: Extends June Claim 3 (domain ownership as trust root) by admitting several identity backends rather than DNS alone, which also hedges the domain-takeover weakness flagged earlier. The multiplicity raises a question of which a client must accept; not addressed.

### Claim 5: Catalog entries are sealed via `trustManifest` (RFC 8785 JCS + detached JWS over the resource digest) or signed as OCI artifacts (Sigstore, AGNTCY ADS)
- **Evidence**: Named standards; no wire-format example in the post.
- **Confidence**: emerging
- **Quote**: "Has the ARD / AI Catalog entry been cryptographically sealed via its trustManifest (using RFC 8785 JSON Canonicalization and detached JWS signatures binding the resource digest and attestations)"
- **Our assessment**: Fills in the "trust metadata" that June Claim 6 said was unspecified in the blog. Binding the signature to a resource *digest* means the descriptor, not just the host, is verified, which is stronger than TLS-only provenance. Spec repo should be consulted before citing as settled.

### Claim 6: Metadata visibility and execution authorization should be split (`auth.metadata` vs `auth.execution`)
- **Evidence**: Worked bakery example with `"auth.metadata": "public"` and `"auth.execution": "payment_or_session_token_required"`; described as a NANDA extension field, not core ARD.
- **Confidence**: emerging
- **Quote**: "Can an agent inspect a public or partner capability card (such as via NANDA's auth.metadata extension field) while enforcing strict OAuth, mTLS, or payment token requirements before invocation (auth.execution)?"
- **Our assessment**: Good design principle: discovery can be open while invocation is gated. Note it lives under the `org.projectnanda` extension, so it is not guaranteed to be universal.

### Claim 7: Every cross-domain discovery query and invocation should pass through an Enterprise Gateway enforcing DLP, rate limits, allowlists, and audit logging
- **Evidence**: Stated as the fourth control; SAP Agent Gateway offered as an example deployment; Google lists Agent Registry, Agent Identity and Agent Gateway.
- **Confidence**: emerging
- **Quote**: "Does every cross-domain discovery query and outbound invocation pass through an organizational Enterprise Gateway that enforces data-loss prevention, rate limits, allowlists, and audit logging?"
- **Our assessment**: Consistent with the gateway-centric zero-trust posture in our corpus. Note the gateway is also where Google sells product, so the recommendation is not neutral.

### Claim 8: Enterprises want open federation so private descriptors stay inside their own administrative boundary
- **Evidence**: Authors' characterization of customer demand; no survey.
- **Confidence**: anecdotal
- **Quote**: "Teams want to keep sensitive descriptors inside their own administrative boundary and federate discovery across trusted partners using ARD."
- **Our assessment**: Plausible motivation; the post's "maintaining one internal registry is plenty of work" aside is color rather than evidence.

### Claim 9: Discovery "islands" arise where administrative ownership fragments (DNS-SVCB enterprises, SMBs on split infrastructure, individuals without a domain, sovereign/vertical registries), requiring a switchboard layer
- **Evidence**: Joint paper "A Global Switchboard for the Agentic Web" (SSRN, not read); example pointer records using `org.projectnanda` extensions with `resolutionRole`/`nandaIndexRole`.
- **Confidence**: emerging
- **Quote**: "Because they cannot write to its /.well-known/ directory, they publish skills and agents on shared developer hubs."
- **Our assessment**: Identifies the real gap in June's "domain ownership is the trust root" model: parties who do not own a domain. The proposed fix (switchboard-namespaced URNs mapped from verified handles/DIDs) reintroduces an intermediary trust point; worth noting as a tradeoff the post does not discuss.

### Claim 10: Vendor-reported adoption: SAP Agent Gateway integration is GA; AWS, Microsoft/GitHub, Cisco, Snowflake, Hugging Face and Google are aligning around open agent discovery
- **Evidence**: Named integrations (GitHub Agent Finder, Hugging Face Discover, Cisco AI Catalog, Chrome Lighthouse `ard.json` audit). Live finder endpoints listed. No usage numbers.
- **Confidence**: emerging
- **Quote**: "This integration is in general availability for customers with provisioned SAP products."
- **Our assessment**: Materially updates the June note's "no independent implementations" caveat: multiple third-party finders now exist. But "aligning" is the vendor's word, the post is Google-hosted, and interoperability between them is not demonstrated. Treat as claims until checked against the spec repo's reference implementations list.

### Claim 11: The SAP reference flow keeps a human approval step before the business action is created
- **Evidence**: Five-step runtime walkthrough (trigger, third-party client request, inbound A2A with identity/tenant ACL validation, human approval, outcome).
- **Confidence**: anecdotal
- **Quote**: "Human approval: The specialist reviews and confirms the draft before creation."
- **Our assessment**: A single illustrative scenario, not evidence of effectiveness, but shows the expected pattern of cross-vendor A2A plus gateway ACL plus human gate.

## Concrete Artifacts

```
Four pre-invocation controls (source: Google Developers Blog, 2026-12-14)
1. Identity and namespace ownership   urn:air:<publisher-FQDN>:<namespace...>:<short-name>
                                       backed by DNS / SPIFFE-SPIRE / DIDs / ANS
2. Cryptographic provenance           trustManifest (RFC 8785 JCS + detached JWS over resource digest)
                                       or OCI artifact signing (Sigstore, transparency logs)
3. Split metadata vs execution auth   auth.metadata (public) / auth.execution (OAuth, mTLS, payment token)
4. Enterprise Gateway policy          DLP, rate limits, allowlists, audit logging
```

```json
{
  "identifier": "urn:air:bakery.example.com:agent:orders",
  "type": "application/a2a-agent-card+json",
  "url": "https://cards.example.org/cards/bakery-orders.json",
  "publisher": { "identifier": "bakery.example.com", "identityType": "dns" },
  "extensions": {
    "org.projectnanda": {
      "resolutionRole": "smb-agent-card",
      "preferredDiscovery": "nandaindex",
      "auth.metadata": "public",
      "auth.execution": "payment_or_session_token_required"
    }
  }
}
```
(Abridged from the source's bakery example; the full record also has displayName, description, tags, runtime fields.)

```
Finder query shape (source): {"query":{"text":"send email"},"pageSize":5}
Endpoints named: POST https://agentfinder.github.com/api/v1/search,
                 POST https://huggingface-hf-discover.hf.space/search,
                 POST https://ora.ai/api/ard/search, POST https://registry.desvela.dev/search
AGNTCY: dirctl daemon start | dirctl routing search --skill "<skill>" | dirctl verify <cid>
```

## Cross-References

- **Corroborates**:
  - `blog-google-agentic-resource-discovery.md` Claim 6 (verify publisher identity before connecting) and Claim 3 (domain ownership as trust root): this post names the concrete mechanisms behind both.
  - `blog-anthropic-zero-trust-ai-agents.md` Claim 6 (first in-the-wild malicious MCP server impersonating a legitimate email service): the namespace-ownership and signed-manifest controls here are the discovery-time countermeasure.
  - `blog-google-adk-a2a-contract-compliance.md` Claim 4 (A2A agents advertise capabilities through Agent Cards at a well-known URL): this post places those cards beneath ARD/AI Catalog entries.
- **Contradicts**: No material contradiction filed. The June note's statement of "no independent implementations" (Extraction/Scope) is superseded by this post's list of finders, but that is an update in evidence, not a conflicting claim.
- **Extends**:
  - `blog-google-agentic-resource-discovery.md` Claims 3, 6 and 7: adds the AI Catalog/ARD layering, the trust-manifest signing scheme, split auth, namespace identity options, and the discovery-islands problem for parties without a domain.
  - `blog-google-a2a-collaborative-agents.md`: A2A agents from that note become one of four ARD-indexed resource types.
- **Novel**:
  - `urn:air:` identifiers and multiple namespace-ownership backends (SPIFFE/SPIRE, DIDs, ANS).
  - Split `auth.metadata`/`auth.execution` as a discovery-record convention.
  - Skills ranked by `representativeQueries` for progressive disclosure at the finder level.
  - Switchboard/pointer-record model for SMBs and individuals without a domain.

## Guide Impact

- **Chapter 04**: Where the June ARD note is cited for cross-org tool discovery, add that finders return skills ranked by `representativeQueries` so only needed skills are loaded (Claim 2), and that live public finders (GitHub Agent Finder, Hugging Face Discover) exist to try. Keep the "emerging" label.
- **Chapter 02**: Update the "spec to watch" guidance from `blog-google-agentic-resource-discovery.md`: there are now multiple third-party finders and vendor-reported GA integration (SAP), but still no independent interoperability evidence; verify against the spec repo before upgrading to settled.
- **Chapter 06**: Add the four pre-invocation controls (Claims 3-7) as a checklist for connecting to externally discovered tools, alongside the existing zero-trust guidance. Flag that the SMB/individual switchboard model introduces an intermediary trust point (Claim 9).

## Extraction Notes

- Fetched the page raw with curl and read the full text (not via a summarizer), so quotes are verbatim from the rendered article text. The "four-layer stack" figure is an image and could not be read.
- The post's publication date (Dec. 14, 2026) is shown in the page header; the feed entry's "unknown" is superseded.
- Did not follow the SSRN paper, the spec repo, or the linked launch blogs; claims about the paper rest on the blog's summary only. Triage asked to check implementer claims against the spec repo; that was not done here and is a follow-up.
- Cross-referenced claim numbers were verified against the cited notes' headings (ARD Claims 3, 6, 7; zero-trust Claim 6; ADK A2A Claim 4).
- No contradiction issue filed; see Cross-References.
