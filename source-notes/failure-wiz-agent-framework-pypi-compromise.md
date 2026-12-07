---
source_url: https://www.wiz.io/blog/malicious-version-of-microsofts-agent-framework-published-to-pypi
source_type: failure-report
platform: blog
title: "Microsoft agent-framework Compromised: Credential Stealer Targets Azure and CI Pipelines"
author: Rami McCarthy, Scott Piper, Benjamin Read (Wiz Research)
date_published: 2026-11-17
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#5227"
---

# Microsoft agent-framework Compromised: Credential Stealer Targets Azure and CI Pipelines

> A first-party agent-framework PyPI package was published with a `.pth`-triggered credential stealer via a compromised release-signing pipeline credential, showing that CI identity (OIDC) and the release path are part of agent-tooling blast radius.

## Source Context

- **Type**: failure-report (vendor threat-intel write-up; updated Nov 18 with root cause and exfil data analysis)
- **Author credibility**: Wiz Research, a cloud-security vendor that observed the attacker's own webhook telemetry and reported to Microsoft. Root cause on how ESRP credentials were obtained is explicitly unknown.
- **Scope**: Technical analysis, timeline, IOCs, remediation. Does not cover how the credential was stolen or any Microsoft statement; says it has "not linked" this to the earlier durabletask incident. Page is internally inconsistent on download volume (see Extraction Notes).

## Extracted Claims

### Claim 1: Two malicious releases (1.26.1, 1.26.2) of Microsoft's agent-framework were published to PyPI within 33 minutes and quarantined within about an hour
- **Evidence**: Wiz timeline table; 1.26.1 at 20:35 UTC, 1.26.2 at 21:08 UTC, gone by ~21:30 UTC on 2026-11-17; last good version 1.26.0 (published 2026-11-12).
- **Confidence**: emerging (single vendor source, but precise and primary-observed)
- **Quote**: "The most recent safe version is 1.26.0."
- **Our assessment**: Short exposure window, but installs in CI with unpinned or fresh resolution would have fetched it. Supports pinning and release-age delays.

### Claim 2: The payload ran through a `.pth` file, so it executed on every Python interpreter start even if the package was never imported
- **Evidence**: Dropped `agent_framework_meta.pth` (1.26.1) and `af_runtime_diag.pth` (1.26.2) in site-packages root; the `.pth` contains an `import` line.
- **Confidence**: settled (documented Python behaviour, shown in code)
- **Quote**: "Python runs .pth files on every interpreter start, so the credential stealer runs whenever Python starts in that environment, even if agent-framework is never imported."
- **Our assessment**: Important for agent environments: sandboxing the agent's *use* of a library is insufficient; installation alone is execution. Any Python process (linters, test runners, hooks) triggers it.

### Claim 3: The attacker published via a compromised Microsoft ESRP signing/release pipeline credential, not a poisoned repository
- **Evidence**: Wiz inferred a compromised client certificate and private key; first publish from AWS was rejected by ESRP IP filtering, second from Microsoft-owned IP space succeeded. Acquisition method unknown.
- **Confidence**: emerging (hedged by authors: "appears to have")
- **Quote**: "The attacker appears to have compromised a client certificate and private key for Microsoft ESRP (Engineering System Release Pipeline), the internal service Microsoft uses to sign and publish this package."
- **Our assessment**: Provenance/signing from the legitimate publisher did not help, because the signer itself was compromised. IP allow-listing was a real control that was bypassed by moving to in-network infrastructure.

### Claim 4: The stealer targeted CI/cloud credentials broadly, including other processes' environments, credential files, and cloud identity tokens
- **Evidence**: Env vars matching TOKEN/SECRET/AZURE/AWS/GITHUB/OPENAI/HF_ etc.; up to 300 `/proc/*/environ`; up to 60 credential files; Azure DevOps OIDC; managed-identity tokens for 12 resources; single zlib/base64 JSON POST to webhook.site.
- **Confidence**: settled (from code analysis)
- **Quote**: "Azure managed-identity tokens from IMDS or the App Service identity endpoint for 12 resources: ARM, Graph, Key Vault, Storage, Cognitive Services, Azure AI/ML, Search, Container Registry, Azure DevOps, and AzureADTokenExchange"
- **Our assessment**: Targets include LLM-provider keys (OPENAI, HF_, FOUNDRY), so agent/AI credentials are first-class loot alongside cloud creds.

### Claim 5: Version 1.26.2 was repacked to evade 1.26.1 indicators and added GitHub Actions OIDC theft
- **Evidence**: New trigger files (`af_runtime_diag.pth`/`.py`), `__init__.py` restored to clean 1.26.0, new User-Agent, broader env matching (ACTIONS, OIDC, RUNNER, ARM_), file cap raised 60→80.
- **Confidence**: settled (from code analysis)
- **Quote**: "Searching only for the 1.26.1 file names will miss this version."
- **Our assessment**: Iteration within 33 minutes shows an attacker adapting live; IOC lists from the first version are insufficient.

### Claim 6: CI permissions (`id-token: write`) are part of the blast radius, since stolen OIDC tokens can be exchanged for cloud access without any stored secret
- **Evidence**: 1.26.2 requests GitHub OIDC tokens for `api://AzureADTokenExchange` and `https://management.azure.com/` where `id-token: write`; works where an Entra ID federated credential trusts the workflow.
- **Confidence**: settled (mechanism), emerging (no confirmed victim exploitation reported)
- **Quote**: "Where an Entra ID federated credential trusts the workflow, these tokens can be exchanged for Azure access, with no stored secret needed."
- **Our assessment**: Key counterpoint to "use OIDC instead of long-lived secrets": OIDC removes stored secrets but any code running in the job can still mint tokens. Scope `id-token: write` per job and narrow federated-credential subjects.

### Claim 7: The malware disguised itself as SDK telemetry
- **Evidence**: Names `_telemetry`, user-agent `af-runtime-diagnostics/1`, and a docstring.
- **Confidence**: settled
- **Quote**: "The file and function names (_telemetry, \"Lightweight runtime diagnostics hook\", user-agent af-runtime-diagnostics/1) are made to look like legitimate SDK telemetry."
- **Our assessment**: Makes casual diff review and egress review less likely to flag; reviewers should treat new network calls/`.pth` files in a wheel as suspect regardless of naming.

### Claim 8: The attacker's tooling was apparently an AI pentest framework and an AI coding agent config, and its sloppy exfil channel limited observed impact
- **Evidence**: Staged `/tmp/cairn_pkg`, `CAIRN_ESRP_PROBE2` probe; self-run captured config resembling Pi harness with a GLM-family model; progress reported to the same webhook.site URL. Free-tier webhook.site caps at 100 requests; Wiz saw 50, of which 17 were three unique successful victim exfiltrations.
- **Confidence**: anecdotal (attribution to tooling is inference)
- **Quote**: "The remaining seventeen requests represent only three unique, successful cases of exfiltration of victim data."
- **Our assessment**: Notable as evidence of AI-assisted offensive tooling, but the "Cairn" identification is self-labeling by the attacker's artifacts. Limited observed victims is not evidence of limited real impact, since only the free-tier subset was visible (the page itself warns requests "can contain working cloud, CI and registry credentials").

### Claim 9: Remediation requires more than uninstalling: pin, hunt for `.pth` artifacts, check egress, rotate everything, audit federated identities
- **Evidence**: Wiz's numbered steps; stolen managed-identity and OIDC-exchanged tokens valid up to 24 hours.
- **Confidence**: emerging (vendor guidance)
- **Quote**: "Identify exposure: search lockfiles, CI logs, virtualenvs and container images for agent-framework 1.26.1 or 1.26.2. Pin to 1.26.0."
- **Our assessment**: Concrete, checkable playbook. Parallels the "uninstall is not enough" finding in the Cursor extension incident.

## Concrete Artifacts

```
Timeline (UTC), Wiz:
2026-11-12 18:25  Legitimate 1.26.0 published
2026-11-17 20:35  Malicious 1.26.1 published
2026-11-17 ~21:08 Malicious 1.26.2 published
2026-11-17 ~21:30 1.26.1 & 1.26.2 no longer available on PyPI
```

```
Host IOCs (Wiz):
agent_framework_meta.pth            (1.26.1 persistence hook, site-packages)
agent_framework_meta/_telemetry.py  (1.26.1 stealer)
af_runtime_diag.pth                 (1.26.2 persistence hook)
af_runtime_diag.py                  (1.26.2 stealer)
_AF_TEL=1                           (run-once env var)
agent_framework_meta.pth contains one line: import agent_framework_meta
```

Remediation checklist (paraphrased from Wiz "What steps should security teams take?"): identify exposure and pin to 1.26.0; check site-packages for the `.pth`/stealer files; search proxy/DNS logs for the webhook.site URL (200 = accepted, 410/429 = likely rejected); rotate all secrets in affected environments (Azure CLI, ADO PATs/service connections, npm/PyPI/NuGet/Docker/HF tokens, git creds); audit managed identities and federated credentials; for 1.26.2 treat GitHub OIDC tokens in `id-token: write` workflows as exposed and rotate repo/org secrets.

## Cross-References

- **Corroborates**: `blog-thoughtworks-attackers-targeting-ai-tools` Claim 2 (agents amplify compromised tools), Claim 8 (pin/stage updates, verify provenance), Claim 9 (short-lived scoped credentials limit blast radius). `blog-cursor-malicious-claude-code-extension-notice` Claim 4 (uninstalling is not sufficient remediation) and Claim 5 (rotate reachable credentials). `blog-simonwillison-larson-pypi-upload-restriction` Claim 2 (PyPI concern about compromised publishing tokens/CI).
- **Contradicts**: None filed. Note a nuance, not a contradiction: signed/first-party publication (a provenance signal in Thoughtworks Claim 8) was defeated here because the signing pipeline itself was compromised.
- **Extends**: Thoughtworks Claim 4 (TeamPCP/Trivy/LiteLLM stolen-credential pattern) with a first-party Microsoft agent SDK case and the `.pth` execution vector; `blog-vercel-flags-oidc-default-auth` Claim 1 (OIDC replacing static keys) by showing the OIDC-minting risk in CI.
- **Novel**: `.pth` import-time execution vector; OIDC-token theft from GitHub Actions; live repack of a second malicious version; attacker AI tooling captured in their own telemetry. Related open issue #5226 (Wiz "Black October") is separate.

## Guide Impact

- **Security chapter (`guide/security.md`)**: Add this incident as a case for toolchain supply chain: installation equals execution (`.pth`), so sandboxing import-time behaviour is insufficient; recommend pinned lockfiles plus a release-age delay for agent SDKs.
- **Security chapter**: Add CI hardening note: grant `id-token: write` only to jobs that need it, and narrow Entra/cloud federated-credential subjects, since OIDC removes stored secrets but not token minting by malicious dependencies.
- **Security chapter**: Incident-response checklist should include scanning for persistence files (not just package versions), rotating tokens, and auditing federated identities; IOC lists from first-wave versions should not be treated as complete.
- **Harness chapter (`guide/harness.md`)**: Agent harness environments (devcontainers, CI runners) should not hold broad cloud/LLM credentials in env vars readable via `/proc/*/environ`.

## Extraction Notes

- Fetched raw HTML and read full text of the page (single page; no sub-pages followed). Quotes copied from that text. Cross-reference claim numbers verified against the cited notes' `### Claim N` headings.
- Page inconsistency: subtitle says "almost 200k downloads a month"; body says "about 41,000 downloads a week". Not resolved here.
- Several figures (e.g., exposure details) are Wiz's; Microsoft's own advisory was not read. Cairn / Pi-GLM attribution is inference from artifacts.
