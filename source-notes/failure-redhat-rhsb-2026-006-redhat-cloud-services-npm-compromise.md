---
source_url: https://access.redhat.com/security/vulnerabilities/RHSB-2026-006
source_type: failure-report
title: "RHSB-2026-006: Supply chain compromise of @redhat-cloud-services npm packages"
author: Red Hat Product Security
date_published: 2026-06-01
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5252"
---

# Red Hat RHSB-2026-006: malicious VS Code extension to GitHub account to 32 poisoned npm packages

> A vendor postmortem of the "Miasma" / "Mini Shai-Hulud" npm compromise in which a developer-tooling foothold (a malware-bearing VS Code extension) led to unauthorized commits, config-file changes meant to infect other developers, and 32 malicious npm package versions, with the vendor's own account of which controls limited the impact.

## Source Context

- **Type**: failure-report (vendor security bulletin, first-party postmortem). Created 2026-06-01, updated 2026-07-02, status "Resolved"; incident closed 2026-06-17.
- **Author credibility**: Red Hat Product Security, the affected organization, so first-party knowledge of its own org, tokens and build systems. Single-party account with no independent verification, and brief: it is an executive and technical summary, not a forensic report. Names no extension, no attacker, and no IOCs.
- **Scope**: Covers the `@redhat-cloud-services` npm namespace (frontend libraries for the Hybrid Cloud Console) and the `RedHatInsights` GitHub organization. Does not cover how the extension was malicious, how the config-file alteration worked, which files were altered, which token types were abused, or exactly how the packages were published. Related but separate: issue #5251 (Tenable analysis of the same campaign), which emphasizes an infostealer-harvested credential.

## Failure Report Details

- **What was attempted**: Normal development in a GitHub org whose repos publish npm packages. A developer machine ran a VS Code extension that turned out to contain malware.
- **What went wrong**: On 2026-05-29 the compromised GitHub account pushed unauthorized commits to repos in the RedHatInsights org; malicious code went into packages, and configuration files were altered to infect other developers who opened those directories. 32 `@redhat-cloud-services` npm packages were published with compromised versions.
- **Root cause (per author)**: "a GitHub account, compromised via a VS code extension containing malware". The bulletin also says it "corrected the push protection infrastructure", implying a gap in push protection, but does not describe the gap.
- **What they switched to / response**: Investigation; revoked compromised user and automation tokens; removed malicious registry packages; corrected push protection; forensic endpoint isolation. The extension was contained 2026-06-01.
- **Our take**: A real attack-chain example (not misconfiguration alone). Impact was limited largely by luck of architecture (no release in the window, install scripts stripped in the publish path), not by prevention at the developer or registry edge. Sparse on technical detail, so treat control recommendations as our inference.

## Extracted Claims

### Claim 1: The initial foothold was a malicious VS Code extension on a developer machine, not the registry
- **Evidence**: Vendor root-cause statement after completed investigation.
- **Confidence**: emerging (single first-party account; extension unnamed)
- **Quote**: "a GitHub account, compromised via a VS code extension containing malware, was used to inject malicious code into packages maintained in a Red Hat GitHub organization"
- **Our assessment**: Believable and consistent with the extension-marketplace incident in our corpus. For agentic engineering it means the editor/agent extension set is part of the trust boundary: anything an extension can read (tokens, git credentials) can publish code as the developer. Differs in emphasis from Tenable's infostealer-credential framing (#5251); the two may be compatible (the extension acts as the infostealer), but we cannot confirm that from this source.

### Claim 2: Repo configuration files were altered to propagate infection to other developers
- **Evidence**: Stated in the executive summary; no file names or mechanism given.
- **Confidence**: anecdotal (stated but unspecified)
- **Quote**: "altered configuration files to infect other developers opening those directories"
- **Our assessment**: The non-obvious part: committed repo config is an execution vector triggered by merely opening a directory. This is directly relevant to AI coding tools that auto-load project config (hooks, MCP servers, tasks, settings) from the working tree. The bulletin does not say which config files, so do not claim they were agent configs.

### Claim 3: 32 packages were compromised and published to npm, and no others were found
- **Evidence**: Technical summary.
- **Confidence**: emerging
- **Quote**: "Our investigation identified 32"
- **Our assessment**: Exact figure from the vendor. (Full sentence continues: "@redhat-cloud-services npm packages that were compromised and published to the npm registry. No additional compromised packages were identified.") The page itself lists no package names or versions.

### Claim 4: Publication-pipeline protections that strip install-time scripts, plus no release in the window, limited downstream impact
- **Evidence**: Vendor statement; build-system and dependency-tracking analysis cited for the "no product builds" claim.
- **Confidence**: emerging (vendor self-report)
- **Quote**: "Red Hat's publication process includes protections that strip installation-time scripts from packages before deployment to console.redhat.com."
- **Our assessment**: A concrete control worth recommending: strip or disable install-time lifecycle scripts in the pipeline that consumes packages. Caveat: the vendor also credits that "No release of the Hybrid Cloud Console was published during the compromise window", so luck of timing contributed and the control was not tested by an actual release.

### Claim 5: No products shipped with the compromised versions; no customer action required
- **Evidence**: Dependency tracking and build analysis; packages are for Console development, not product components.
- **Confidence**: emerging
- **Quote**: "No Red Hat products or enterprise software were identified as built or shipped with a compromised version of these packages."
- **Our assessment**: Plausible but self-attested, and scoped to Red Hat's own builds. The bulletin's "no actions from customers are required" does not cover third parties who installed the packages directly; it notes only that "there is no expectation that a customer would download these packages directly".

### Claim 6: Namespace naming can mislead scope assessment
- **Evidence**: Explicit disclaimer listing managed services verified as unaffected.
- **Confidence**: anecdotal
- **Quote**: "Despite the apparent naming overlap of redhat-cloud-services, the affected packages are not used by any Red Hat-managed cloud services."
- **Our assessment**: Minor but useful for incident-communication practice: state explicitly what is and isn't affected when names suggest broader scope.

### Claim 7: Response required token revocation (user and automation), package removal, push-protection repair, and endpoint isolation
- **Evidence**: Listed response actions.
- **Confidence**: emerging
- **Quote**: "revoked compromised user and automation tokens, removed the malicious registry packages, corrected the push protection infrastructure, and initiated forensic endpoint isolation."
- **Our assessment**: Useful minimal checklist; note "automation tokens" are revoked alongside user tokens, matching the point that CI/publish credentials are in scope for a compromised developer account.

### Claim 8: The attack used a reusable open-source malware kit
- **Evidence**: Named in the technical summary.
- **Confidence**: emerging
- **Quote**: "The attack utilized an open-source malware kit known as \"Miasma\" (also referred to as \"Mini Shai-Hulud\")."
- **Our assessment**: Indicates commodity tooling, lowering the bar for repeat attacks. No kit detail is given here.

## Concrete Artifacts

```
Timeline (Red Hat Product Security, RHSB-2026-006):
2026-05-29  Compromised GitHub account pushes unauthorized commits to RedHatInsights org repos
2026-06-01  Compromise disclosed; compromised VS Code extension contained (bulletin created)
2026-06-17  Red Hat closes the incident
2026-07-02  Bulletin updated with completed-investigation findings
Scope: 32 @redhat-cloud-services npm packages; no products built/shipped with them
```

(Dates and counts as stated in the bulletin; the timeline layout is ours.)

## Cross-References

- **Corroborates**: `blog-cursor-malicious-claude-code-extension-notice.md`: Claim 2 there (extensions run with developer-user privileges) and Claim 5 (rotate reachable credentials) are consistent with an extension compromising a GitHub account.
- **Contradicts**: None filed. The only tension is Tenable's root-cause emphasis (infostealer-harvested credential, issue #5251, not yet mined); the triage comment asked to note, not merge, this. Not filed as a contradiction because the claims may be compatible.
- **Extends**: `blog-cursor-security-incident-update.md` and `failure-cursor-allowlist-env-var-bypass-cve-2026-22708.md` as additional developer-tooling attack-surface cases, here ending in registry publication.
- **Novel**: Package-registry publication from a compromised developer account; repo config files as lateral-propagation vector; install-script stripping as an impact limiter.

## Guide Impact

- **Security chapter (`guide/security.md`, supply-chain section)**: Add this as a case where a developer-tooling foothold led to npm publication; recommend treating editor extensions as part of the trust boundary, stripping install-time scripts in consuming pipelines, and revoking automation tokens in response.
- **Guardrails chapter (`guide/guardrails.md`)**: Note that committed repo configuration is an infection vector on open; cite Claim 2 with the caveat that files are unspecified.

## Extraction Notes

- Read the full bulletin (fetched raw HTML and stripped markup; quotes copied from that text). It is short and has no sub-pages, timeline section, IOCs, or package list.
- Issue body and triage said "contained June 1" and "no product builds"; both verified. Closure date (June 17) is from the bulletin, not the triage.
- Claim 3's quote is a fragment because the source splits the package name onto a separate line.
