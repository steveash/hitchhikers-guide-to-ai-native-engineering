---
source_url: https://sourcegraph.com/blog/find-and-migrate-rsa-across-your-codebase
source_type: blog-post
title: "Where is RSA hiding in your codebase? A guide to finding it and moving off it"
author: Justin Dorfman (Sourcegraph)
date_published: 2026-11-30
date_extracted: 2026-12-02
last_checked: 2026-12-02
status: current
confidence_overall: emerging
issue: "#5042"
---

# Where is RSA hiding in your codebase? A guide to finding it and moving off it

> Sourcegraph vendor how-to whose transferable contribution is a method for org-wide cryptographic deprecation: classify by usage role (not the string "RSA"), treat every code-search hit as a review candidate rather than proof of deployed config, verify live behaviour, then migrate one contract at a time via one reviewable changeset per repo.

## Source Context

- **Type**: blog-post (Sourcegraph company blog; published 2026-11-30, updated 2026-12-01; auto-discovered via the `sourcegraph` trusted feed).
- **Author credibility**: Justin Dorfman, Sourcegraph; also author of the Java4Shell, Ruby2Shell and repo-security-posture notes. Vendor author selling Code Search, Deep Search and Agentic Batch Changes, but the post cites primary standards (RFC 10015, RFC 8332, RFC 8017, RFC 7518, NIST SP 800-57, GitHub's SSH security post) and is hedged and practitioner-oriented rather than pure marketing. Acknowledges contributions from Dan Adler, Carter Brainerd, Erik Seliger and Warren Gifford.
- **Scope**: Code Search regexes for TLS static-RSA suites, nginx `ssl_ciphers`, SSH `ssh-rsa` overrides, application RSA APIs and JWT RS/PS signing; a Deep Search inventory prompt; migration guidance per contract; an Agentic Batch Changes prompt for the TLS case. Does not cover post-quantum migration, managed services/live systems in depth (it only says to check them), or non-listed languages.
- **Verification status**: The dated policy claims (RFC 10015 scope, GitHub `ssh-rsa` removal on 2027-01-13, brownouts 2026-11-04 and 2026-12-09, the 3072-bit rule since 2026-10-14) are the article's own statements and were NOT independently checked against RFC 10015 or GitHub's changelog by the Miner. Cite them as "per Sourcegraph" until verified. The article's screenshots (Deep Search output, Hyperledger Fabric changeset) were not viewable in text form; only captions were read.

## Extracted Claims

### Claim 1: RSA is not broken; it serves different jobs, and only some uses are being retired, so "uses RSA" is not a migration decision
- **Evidence**: Argument by role distinction, backed by RFC 10015 (static RSA key exchange) vs. RSA certificates/signatures; NIST SP 800-57 figures cited (112 bits for 2048-bit RSA, 128 bits for 3072-bit).
- **Confidence**: settled
- **Quote**: "Neither change means that every RSA key, certificate, or JWT must go."
- **Our assessment**: Sound and the framing the rest of the post depends on. The transferable lesson: inventory by role (key exchange / authentication / signing / encryption), because a string-level "find all X" over-scopes the migration and creates outages.

### Claim 2: A standards change is not a configuration change; the hard part is knowing which RSA use is which before a policy change breaks a client
- **Evidence**: RFC 10015 says (D)TLS 1.2 clients and servers must not offer/select static RSA key exchange; the author notes this changes the standard, not deployed systems.
- **Confidence**: emerging
- **Quote**: "That changes the standard, not deployed configurations."
- **Our assessment**: Correct and useful for deprecation-planning. RFC 10015 content is relayed by the vendor and unverified by us.

### Claim 3: RSA hides in proxy cipher lists, SSH flags, key generation, token signing, and files that do not say "RSA"; source repos are only the first layer, live systems and managed services must be checked separately
- **Evidence**: Enumerated categories, each with a query; explicit statement that source code cannot see managed services.
- **Confidence**: emerging
- **Quote**: "Start with your repositories, then check the live systems and managed services that source code cannot see."
- **Our assessment**: Honest scoping that cuts against the vendor's own product pitch. Matches the Java4Shell note's argument that inventory must span images, CI, and vendor-bundled runtimes.

### Claim 4: Every code-search match is a review candidate, not proof that a setting is active or a key is deployed (tests, comments, vendored libraries and example configs also match)
- **Evidence**: Stated up front and repeated per section; the captions show library cipher-suite definitions, lab files and test scripts as matches.
- **Confidence**: emerging
- **Quote**: "Matches are review candidates, not proof that a setting is active or a key is deployed."
- **Our assessment**: The most reusable discipline in the post. Equivalent to Ruby2Shell Claim 9 (search results over-match and under-match) but stated as a general rule for any security inventory. Also a guardrail for agents: an LLM must not infer deployed state from a grep hit.

### Claim 5: A missing match is not safety either; defaults, templates, generated configs and load-balancer policies can enable static RSA without any explicit cipher list
- **Evidence**: nginx `ssl_ciphers` discussion: the `.conf` filter misses templates and other extensions; a proxy relying on defaults has no explicit list; aliases (`ALL`, `kRSA`, `RC4+RSA`) and exclusions (`!kRSA`) change meaning; `AES128-SHA` can be a substring of `ECDHE-RSA-AES128-SHA`.
- **Confidence**: emerging
- **Quote**: "Check pinned proxy and ingress versions, load-balancer policies, and the live handshake rather than interpreting a missing match as safety."
- **Our assessment**: Strong, concrete illustration of false negatives AND false positives in text search over config languages that have their own semantics (OpenSSL cipher strings). Technically accurate.

### Claim 6: Static RSA key exchange (`TLS_RSA_WITH_*`) is a different thing from an RSA certificate authenticating an ephemeral exchange (`TLS_ECDHE_RSA_WITH_*`)
- **Evidence**: Cipher-suite naming; Deep Search output in the post classifies ingress-nginx and Harbor settings as RSA authentication with ephemeral key exchange.
- **Confidence**: settled
- **Quote**: "An RSA certificate with TLS_ECDHE_RSA_WITH_* authenticates an ephemeral exchange; it is not the same thing."
- **Our assessment**: Correct TLS knowledge. Practical consequence: the TLS migration removes suites and keeps RSA certificates.

### Claim 7: The `ssh-rsa` label names both a key format and a SHA-1 signature type, so the label alone does not require key rotation; check the negotiated signature
- **Evidence**: RFC 8332 (rsa-sha2-256/512 with the same RSA key) cited in sources; GitHub is removing the `ssh-rsa` signature type on 2027-01-13 per the post.
- **Confidence**: emerging
- **Quote**: "A key with that format can use rsa-sha2-256 or rsa-sha2-512 signatures, so the label alone does not require key rotation."
- **Our assessment**: Technically consistent with RFC 8332. The dates (brownouts 2026-11-04 and 2026-12-09, removal 2027-01-13) and the 3072-bit minimum for new keys since 2026-10-14 need checking against GitHub's own changelog before the guide repeats them.

### Claim 8: Application-code RSA API search yields owners, not insecure code; follow each call to key size, purpose, padding and consumers
- **Evidence**: Starting-list regex across Go, Java, Python, Node (see Artifacts); the post disclaims completeness.
- **Confidence**: emerging
- **Quote**: "These entry points help find owners, not insecure code; follow each call to its key size, purpose, padding, and consumers, then search the APIs your services actually use."
- **Our assessment**: Good framing: inventory output is an ownership map for conversations, not a defect list. The regex is explicitly partial (language/library coverage gaps).

### Claim 9: RS256/PS256 are signing contracts negotiated between issuer and verifiers (often an external identity provider), so they cannot be changed unilaterally
- **Evidence**: Role argument; migration guidance to keep RS256 unless issuer and verifiers support a change.
- **Confidence**: emerging
- **Quote**: "An RS256 hit is not evidence of weak encryption."
- **Our assessment**: Correct (RS256 is signing, not encryption). Illustrates the "one contract at a time" idea: the unit of migration is the issuer/verifier pair, not the repo.

### Claim 10: Inventory record fields before changing anything: endpoint or issuer, owner, clients, key size, configured scheme, where the key lives, and whether the source setting is deployed
- **Evidence**: Prescribed checklist.
- **Confidence**: emerging
- **Quote**: "Inventory first: record the endpoint or issuer, owner, clients, key size, configured scheme, where the key lives, and whether the source setting is deployed."
- **Our assessment**: A reusable inventory schema for any crypto/dependency deprecation. The "deployed?" column is what distinguishes it from a plain grep dump.

### Claim 11: Migrate one contract at a time with compatibility checks and verification at the live edge: TLS (verify negotiated suites, monitor handshake failures), SSH (upgrade clients/servers first), tokens (overlap keys with distinct `kid` until old tokens expire, pin accepted algorithms)
- **Evidence**: Per-contract guidance; no incident data or metrics provided.
- **Confidence**: emerging
- **Quote**: "Verify negotiated suites at the edge and monitor handshake failures."
- **Our assessment**: Standard, sound practice (expand/contract with overlap). Notably the post gives no measured outcomes, so it is guidance, not evidence of results.

### Claim 12: Deep Search output should be verified against Code Search and not treated as an exhaustive answer; the prompt forbids inferring deployed settings from hits and requires cited evidence per classification
- **Evidence**: The Deep Search prompt (see Artifacts) separates test fixtures, defaults and unresolved cases and requires citations.
- **Confidence**: emerging
- **Quote**: "Ask it to cite files, and verify its list against Code Search results rather than treating a generated answer as exhaustive:"
- **Our assessment**: A vendor explicitly telling users to cross-check its own AI feature against deterministic search is a valuable pattern: LLM investigation for triage and ownership, deterministic query for completeness.

### Claim 13: Agentic Batch Changes prompt for repeated changes should preserve syntax, leave ambiguous cases unchanged and report them, require per-change validation guidance, and produce one reviewable changeset per repo without auto-publish or merge
- **Evidence**: Full prompt reproduced (see Artifacts); a Hyperledger Fabric changeset (Go TLS list, two static RSA suites removed, ECDHE kept) is shown as a screenshot.
- **Confidence**: emerging
- **Quote**: "Prepare one reviewable changeset per repo; do not publish or merge them automatically."
- **Our assessment**: Concrete, well-constrained agent prompt: negative constraints ("Do not remove TLS_ECDHE_RSA_WITH_*"), escape hatch ("leave it unchanged and report it for review"), and an evidence output requirement. Consistent with Java4Shell Claim 14. The post offers one worked example only and no merge-rate or defect data.

### Claim 14: The batch diff is a starting point for owner conversation and canary testing, and keys/settings are retired only after the new configuration is confirmed working
- **Evidence**: Closing guidance.
- **Confidence**: emerging
- **Quote**: "The diff gives your team a place to start, not a reason to retire every RSA key."
- **Our assessment**: Keeps the human in the loop for a change whose failure mode is a client outage. Reasonable.

## Concrete Artifacts

Code Search queries (verbatim from the post; scope by prepending `repo:^github\.com/your-org/`):

```
patterntype:regexp /TLS_RSA_WITH_[A-Z0-9_]+/ count:all

file:\.conf$ patterntype:regexp /^\s*ssl_ciphers\s+/ count:all

patterntype:regexp /(HostKeyAlgorithms|PubkeyAcceptedAlgorithms|PubkeyAcceptedKeyTypes|CASignatureAlgorithms)[^\n]*ssh-rsa/ count:all

patterntype:regexp /(rsa\.(GenerateKey|EncryptOAEP|DecryptOAEP|EncryptPKCS1v15|DecryptPKCS1v15)\(|KeyPairGenerator\.getInstance\("RSA"\)|RSA\.generate_private_key\(|generateKeyPairSync\(['"]rsa['"])/ count:all

patterntype:regexp /\b(RS|PS)(256|384|512)\b/ count:all
```

Second-pass strings: `-----BEGIN RSA PRIVATE KEY-----`, `id_rsa`, `algorithm: RSA` in certificate manifests, and `ANBgkqhkiG9w0BAQEFAA` (finds RSA keys under generic `BEGIN PUBLIC KEY` / `BEGIN PRIVATE KEY` PEM headers; also appears in public certificates and fixtures).

Deep Search prompt (Sourcegraph post):

```
In repositories matching github.com/<your-org>/*, investigate the RSA uses found in TLS cipher settings, SSH algorithm overrides, key generation, and JWT signing. For each deployed service, give the repo and file/line, the RSA role (key exchange, authentication, signing, or encryption), the configured key size and padding or signature scheme if visible, and the owner and consumers you can trace. Separate test fixtures, defaults and unresolved cases. Do not label RSA itself broken or infer a deployed setting from a search hit. Cite the evidence for every classification.
```

Agentic Batch Changes prompt (Sourcegraph post):

```
Scope: repositories matching github.com/<your-org>/*.
Task: remove explicitly configured TLS_RSA_WITH_* suites from deployed TLS 1.2
server and client cipher lists. Do not remove TLS_ECDHE_RSA_WITH_* suites or
change RSA certificates. Find the actual owning configuration, not examples,
vendored files, comments, or test fixtures. Preserve all other cipher suites
and the file's syntax. If removing a suite would empty the list, or a client
needs that suite, leave it unchanged and report it for review.
For each proposed change, report the repo and file, the old and new cipher
lists, the affected endpoint or client, and the validation to run against
that deployed endpoint. Run available config checks and tests. Prepare one
reviewable changeset per repo; do not publish or merge them automatically.
```

Dated facts as stated by the post (unverified by us): RFC 10015 deprecates static RSA key exchange and finite-field DH (incl. DHE) in (D)TLS 1.2; GitHub requires new RSA SSH keys >= 3072 bits since 2026-10-14; GitHub `ssh-rsa` signature removal 2027-01-13 after a 2026-11-04 brownout, another scheduled 2026-12-09.

## Cross-References

- **Corroborates**: `blog-sourcegraph-dorfman-ruby2shell-find-vulnerable-ruby` Claim 9 (search results over-match and under-match; regexes narrow but do not prove exposure); `blog-sourcegraph-dorfman-java4shell-find-vulnerable-jdk` Claim 6 (the thing you are hunting hides in many places that pin it differently, so discovery is the bottleneck) and Claim 14 ("one spec, one PR per repo, and a dashboard", with ambiguity routed to a "needs review" list); `blog-sourcegraph-dorfman-repo-security-posture` Claim 8 (codebase-wide visibility enables finding every instance and seeing blast radius before acting); `blog-sourcegraph-tanner-vulnerability-remediation-scale` Claim 12 (exhaustive occurrence detection plus coordinated cross-repo PR remediation).
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-sourcegraph-preston-agentic-batch-changes` Claim 3 (describe change, trial in one repo, roll out, human review) and Claim 6 (human review and the agent stops to ask) with a fully specified, constraint-heavy prompt for a security-policy migration; the Java4Shell/Ruby2Shell playbook, moving from a single CVE to a standards-driven, non-emergency crypto deprecation. Adjacent context only: `blog-simonwillison-cryptographic-weaknesses-mythos` and `blog-thoughtworks-hayer-quantum-countdown` (cryptography migration motivation; neither covers RSA inventory mechanics).
- **Novel**: Role-based classification of cryptographic use as the inventory axis; the explicit "a missing match is not safety" rule for config-language semantics (OpenSSL aliases/exclusions); the signature-type vs key-format distinction for `ssh-rsa`; the LLM-plus-deterministic-search cross-check instruction for Deep Search; the inventory record schema including a "deployed?" field; the concrete RSA regex set.

## Guide Impact

- **Chapter 06 (security / threat model)**: Add a "deprecating a primitive across an org" workflow: (1) classify by usage role, not keyword; (2) treat grep/code-search hits as candidates; (3) verify deployed behaviour (negotiated suite, actual SSH signature, issuer/verifier contract); (4) migrate one contract at a time with canary and overlap. Cite this note. Keep RSA specifics to a short worked example; do not state the GitHub/RFC dates until verified against primary sources.
- **Chapter 03 (verification)**: Use the "configuration match is not proof of deployed behaviour" discipline and the "missing match is not safety" corollary as an example of agent-output verification; cite Claims 4, 5 and 12.
- **Chapter 05 (team-scale migrations)**: Cite the Batch Changes prompt (Claim 13) as an example of a well-constrained migration prompt: explicit do-not-touch list, report-don't-guess escape hatch, per-change validation output, one changeset per repo, no auto-merge. Pair with Preston Claim 3 and Java4Shell Claim 14.
- No existing chapter claim appears to be contradicted.

## Extraction Notes

- The WebFetch summarizer refused verbatim output, so the page HTML was fetched directly and converted to text; all quotes were copied from that text. Quotes avoid the page's curly-quote characters.
- Read the full article (about 10k characters). The "Sources" list links to RFC 10015, RFC 8332, GitHub's SSH security post, NIST SP 800-57 Part 1 Rev. 5, RFC 8017, RFC 7518 and RFC 7517; none were followed, so the standards-related and dated claims remain unverified.
- Product CTAs (demo booking, "Unblock your organization") ignored. The post provides no quantitative outcomes; confidence is `emerging` overall (technically sound guidance, vendor-authored, single source).
- Cross-reference claim numbers were verified against the numbered headings in the cited notes.
