---
source_url: https://www.wiz.io/blog/tracking-teampcp-investigating-post-compromise-attacks-seen-in-the-wild
source_type: failure-report
title: "Tracking TeamPCP: Investigating Post-Compromise Attacks Seen in the Wild"
author: Eden Abergil, Sean Johnstone, Zoe Rabi, Hila Ramati (Wiz CIRT / Wiz Research)
date_published: 2026-03-30
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5254"
---

# Wiz: TeamPCP post-compromise attacks (Trivy, KICS, LiteLLM, Telnyx)

> First-party incident-response evidence of what attackers did with secrets stolen in the March 2026 TeamPCP supply-chain compromises: validation within hours, AWS discovery within about 24 hours, then malicious-workflow PRs, ECS Exec and bulk exfiltration.

## Source Context

- **Type**: failure-report (vendor incident-response / threat-intel write-up)
- **Author credibility**: Wiz Customer Incident Response Team (CIRT) and Wiz Research, who say they "proactively hunted, notified, and responded" to attacks. Observations come from Wiz customer telemetry, so they are first-hand but limited to Wiz's visibility. The post ends with Wiz Defend detection IDs and a demo CTA (commercial interest).
- **Scope**: Campaign timeline, observed TTPs after credential theft (validation, discovery, code execution, exfiltration), adversary profile, hunting guidance, detection IDs, IOCs. It does NOT cover malware internals or hardening; it defers to separate Wiz posts on Trivy, KICS and LiteLLM. No victim counts, dollar impact or per-victim timelines are given.

## Extracted Claims

### Claim 1: TeamPCP ran four supply-chain compromises in about two weeks, all deploying the same class of credential-harvesting malware
- **Evidence**: Dated list: Trivy (March 19; binary, GitHub Actions, container images), KICS (March 23; GitHub Action and OpenVSX extensions), LiteLLM (March 24; malicious PyPI packages), Telnyx (March 27; malicious PyPI versions).
- **Confidence**: emerging (single vendor, but specific and dated)
- **Quote**: "All four attacks deployed malware that harvests cloud credentials, SSH keys, Kubernetes configuration files, and CI/CD secrets, encrypting and exfiltrating them to attacker-controlled domains."
- **Our assessment**: Pivots from security tooling (Trivy, KICS) to an LLM proxy library (LiteLLM) show AI-stack packages are in the same blast radius as CI tooling. Dates match the Thoughtworks note's secondhand account.

### Claim 2: Stolen secrets were validated with TruffleHog within hours of the Trivy malware being deployed
- **Evidence**: Wiz CIRT saw TruffleHog calls against AWS access keys, Azure application secrets and SaaS tokens. For AWS keys TruffleHog calls `sts:GetCallerIdentity`. IOC table shows TruffleHog validation from 2026-03-19 18:47 UTC, with further validation bursts on March 20-27.
- **Confidence**: emerging (observed in customer telemetry; exact lag per victim not given)
- **Quote**: "Wiz CIRT identified activity leveraging secrets stolen via the Trivy supply chain compromise as early as March 19, just hours after initial malware was deployed."
- **Our assessment**: This resolves the "verify against Wiz" note in Thoughtworks Claim 4: "within hours" is confirmed for validation. The window for rotation after exposure is measured in hours, not days.

### Claim 3: Environment discovery began as quickly as 24 hours after theft, with a distinct focus on ECS and Secrets Manager
- **Evidence**: Enumerated IAM, EC2, Lambda, RDS, Route 53, S3, ECS (ListClusters, ListTaskDefinitions, DescribeTasks, etc.) and Secrets Manager (ListSecrets).
- **Confidence**: emerging
- **Quote**: "After the secrets were validated, and as quickly as 24 hours after the initial theft, the threat actor began performing AWS discovery operations."
- **Our assessment**: The API list is directly usable as a hunting signature. ECS focus points to interactive container access as the intended next step.

### Claim 4: Stolen GitHub PATs were used to open PRs with malicious workflows that run in repo context, after which workflow logs were deleted
- **Evidence**: Nord Stream residue observed in other cases (default branch name `dev_remote_ea5Eu/test/v1`).
- **Confidence**: emerging
- **Quote**: "Using stolen Personal Access Tokens (PATs), the attackers created pull requests containing malicious workflows, which were then triggered to run in the context of the repository."
- **Our assessment**: Wiz says the workflows "likely" gave access to runtime secrets, so the secret-extraction step is inferred, not shown. Reinforces that a PAT with write access is a code-execution primitive in CI. Log deletion means GitHub audit logs, not workflow logs, are the reliable evidence.

### Claim 5: ECS Exec (SSM Agent) was used to run Bash and Python directly in running containers
- **Evidence**: Wiz observed this in AWS victim environments; detection `cer-correlation-id-105` looks for executables absent from the container image, with an SSMSession context tag.
- **Confidence**: emerging
- **Quote**: "In AWS environments, the ECS Exec feature (leveraging the SSM Agent) was used to execute Bash commands and Python scripts directly on running containers."
- **Our assessment**: A legitimate operator feature turned into an attacker shell; the control is restricting `ecs:ExecuteCommand` and alerting on it.

### Claim 6: Exfiltration was bulk and used native tooling: mass `git.clone` via PATs and bulk S3, Secrets Manager and database reads
- **Evidence**: GitHub audit events `git.clone` at scale; AWS reads from S3, Secrets Manager and databases.
- **Confidence**: emerging
- **Quote**: "In GitHub, they abused authenticated access via Personal Access Tokens (PATs) to clone repositories at scale using “git.clone”, enabling access to source code, configuration files, and embedded secrets within impacted environments."
- **Our assessment**: Exfiltrated repos feed a second round of secret theft ("embedded secrets"), so one stolen CI token compounds.

### Claim 7: Attribution is uncertain: speed suggests the same actors, but secrets may have been shared
- **Evidence**: Wiz states it cannot rule out sharing; the adversary profile says data "potentially" shared with other groups.
- **Confidence**: emerging
- **Quote**: "we are not able to rule out the secrets being shared with other groups and used by them."
- **Our assessment**: Good calibration by the source. Treat "TeamPCP did X after theft" as "actors with the stolen secrets did X".

### Claim 8: The actor was noisy, not stealthy, so detection is feasible if logging exists
- **Evidence**: Bold resource names ("pawn", "massive-exfil"), open-source tools with strong signatures, Mullvad VPN exits and VPS hosts like InterServer, a Kali Linux boto3 user agent, and git 2.43.0.
- **Confidence**: emerging
- **Quote**: "TeamPCP is not trying to hide or blend in - they prioritized ease of use and speed by using open-source tools with strong signatures, conducting massive operations, and using bold resource names such as “pawn” or “massive-exfil”."
- **Our assessment**: The defender advantage here is speed of reaction, not subtlety. This may not hold for other actors.

### Claim 9: Detection depends on logs that are off by default
- **Evidence**: Hunting list: VPN use, new ASOs, enumeration calls, many GetSecretValue/GetObject, ExecuteCommand, many `git.clone`, workflow-log deletion.
- **Confidence**: emerging
- **Quote**: "This includes off-by-default logs such as cloud storage logs and IP logging in GitHub audit logs."
- **Our assessment**: Actionable and cheap: enable S3 data-event logging and GitHub audit IP logging before an incident.

## Concrete Artifacts

Campaign timeline (Wiz, "The TeamPCP Campaign"):
```
March 19 - Trivy   (binary, GitHub Actions, container images)
March 23 - KICS    (GitHub Action, OpenVSX extensions)
March 24 - LiteLLM (malicious PyPI packages)
March 27 - Telnyx  (malicious PyPI versions)
```

Hunting list (Wiz, "What should Incident Responders and Threat Hunters do?"):
```
Unusual Enumeration Activity, Ex: "ListUsers", "ListRoles" "DescribeInstances"
Unusual Secret Access and Validation, Ex: "ListSecrets", "GetCallerIdentity"
Many "GetSecretValue", or "GetObject" events in a short period of time by a token or a key
Anomalous execution of "ExecuteCommand" by a token or a key
Many "git.clone" events in a short period of time by a token or a key
Deletion of a Workflow log by a token or a key
```

Selected IOCs (Wiz tables; first observed, UTC, March 2026):
```
105.245.181.120  Vodacom (callback proxy)  Mar 19 18:47  Secret validation with TruffleHog
138.199.15.172   Datacamp (Mullvad VPN)    Mar 19 20:32  GitHub exfiltration, malicious workflow push, AWS recon/exec/exfil
209.159.147.239  Interserver               Mar 20 01:48  Secret validation with TruffleHog
branch name: dev_remote_ea5Eu/test/v1  (default for "Nord Stream")
user agent: git/2.43.0 (GitHub exfiltration)
user agent: Boto3/1.42.73 ... os/linux#6.17.10+kali-amd64 ... (Kali Linux)
```
The full table has ~11 IPs; see the source. Wiz Defend detection IDs (e.g. `cer-github-control-workflowLogDeleted`, `cer-aws-identity-staleIAMAccessKeyUsed`) are listed in the source and are vendor-specific.

## Cross-References

- **Corroborates**: `blog-thoughtworks-attackers-targeting-ai-tools.md` Claim 4 (TeamPCP/Trivy/LiteLLM, credentials exploited "within hours"). This note is the first-party Wiz write-up that Claim 4 asked to be verified against; Wiz confirms hours-to-validation and exploration of cloud environments. `failure-wiz-agent-framework-pypi-compromise.md` (stolen-credential pattern in a PyPI compromise).
- **Contradicts**: none found.
- **Extends**: `failure-tenable-miasma-developer-credential-economy.md` Claim 1 (infostealer credential dwell of about seven weeks before use) and Claim 8 (the "Developer Credential Economy" model): TeamPCP shows the opposite end, where harvested credentials are used within hours. `blog-ghaw-weekly-2026-03-23.md` Claim 2 (Trivy action removed from gh-aw after compromise) gives the defender-side response to the same incident.
- **Novel**: Post-theft attacker behaviour with API-level detail (TruffleHog validation, ECS focus, ECS Exec, PAT-driven malicious workflows with log deletion), and concrete hunting signals and IOCs.

## Guide Impact

- **Chapter 06 (supply chain)**: Where the Thoughtworks Claim 4 "within hours" statement is used, cite this note as primary support, and add that validation began hours after the Trivy malware landed and cloud discovery about 24 hours after theft. State that credential rotation after a suspected tool compromise must be immediate.
- **Chapter 06 (secrets / incident response)**: Add a short checklist from the hunting list: enable off-by-default logs (cloud storage, GitHub audit IP logging), alert on mass `git.clone`, workflow-log deletion, `ExecuteCommand`, and stale key use. Note that PATs with write access allow workflow-based code execution.
- **Chapter 06**: Keep the "which actor" claim hedged, as Wiz does (shared secrets cannot be ruled out).

## Extraction Notes

- Fetched the page directly and read all of it (about 13.5k characters of text). The post has no sub-pages; it links to Wiz's Trivy, KICS and LiteLLM posts and to a Kudelski write-up, none of which were followed.
- Quotes were copied from the extracted page text. The page spells KICS as "KICKS" in one sentence; I used "KICS" in my own prose.
- No contradiction found, so no contradiction issue was filed.
- The IOC table is abridged here; the source has the complete list.
