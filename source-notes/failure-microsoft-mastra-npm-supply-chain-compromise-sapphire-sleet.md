---
source_url: https://www.microsoft.com/en-us/security/blog/2026/06/17/postinstall-payload-inside-mastra-npm-supply-chain-compromise
source_type: failure-report
title: "Postinstall payload: Inside the Mastra npm supply-chain compromise by Sapphire Sleet"
author: Microsoft Threat Intelligence
date_published: 2026-06-17
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5253"
---

# Postinstall payload: Inside the Mastra npm supply-chain compromise by Sapphire Sleet

> A vendor incident analysis of a single-maintainer npm account takeover that pushed a typosquatted, caret-range-staged dependency with a postinstall implant into 140+ packages of an AI agent framework, attributed to a North Korean state actor.

## Source Context

- **Type**: failure-report (vendor threat-intelligence analysis; published 2026-06-17, attribution added 2026-06-19 per the issue)
- **Author credibility**: Microsoft Threat Intelligence; first-party telemetry and reverse engineering of the payload. Attribution is the vendor's own assessment. No official Mastra post-mortem was found (issue #5253 notes the project's GitHub issue 18046 holds only the initial report).
- **Scope**: Attack chain, staging, payload, persistence, IOCs, mitigations. Does not explain how the `ehindero` account was taken over (no root cause for the credential theft is given in what we read), and says nothing specific to agent-development practice.
- **What was attempted (by attacker)**: Publish weaponized versions of every package the account could publish, with a new dependency that executes code at install time.
- **What went wrong**: Install of an affected `mastra`/`@mastra` version pulled `easy-day-js@1.11.22`, whose postinstall hook dropped an implant with persistence on Windows, macOS and Linux.
- **Root cause (per author)**: Account takeover of a maintainer with broad publish rights; the report does not establish the credential-theft vector.
- **Recovery path**: Check lockfiles and `node_modules`, pin, install with `--ignore-scripts`, hunt for IOCs, block C2, rotate credentials.
- **Our take**: A real attack, not misconfiguration. The defender-side lessons (install scripts, caret ranges, blast radius of one publisher) are generic npm hygiene, but they bite agent projects hard because agent frameworks sit on developer machines holding API keys.

## Extracted Claims

### Claim 1: One maintainer account with publish rights across the scope was enough to compromise 140+ packages
- **Evidence**: Vendor investigation; timeline shows `mastra@1.13.1` and 140+ other `@mastra/*` packages published at 01:20 UTC on 2026-06-17.
- **Confidence**: emerging (single vendor source, but specific and consistent with the issue filer's independent check)
- **Quote**: "The threat actor gained control of the ehindero npm account, a listed maintainer with publish rights"
- **Our assessment**: The blast radius came from account scope, not from any weakness in individual packages. Scope-wide publish rights on a single credential is the structural failure. Compare the 32-package scope compromise in the Red Hat note.

### Claim 2: The attack was large in scale (140+ packages), but the page's own references say 80+
- **Evidence**: Body says 140+; the References section cites a LinkedIn post titled with "80+".
- **Confidence**: anecdotal for the exact count; the body figure is the vendor's own analysis
- **Quote**: "a large-scale npm supply chain attack affecting 140+ packages across the mastra and @mastra scopes"
- **Our assessment**: Discrepancy flagged, as the triage requested. The referenced LinkedIn title contains "with 80+ packages compromised through npm account takeover". Likely an earlier, partial count; we cite 140+ (the body's analysis) and note the discrepancy. Not a contradiction between sources, so no contradiction issue filed.

### Claim 3: The attacker staged a clean dependency a day early so a caret range would resolve to the weaponized version
- **Evidence**: Timeline: `easy-day-js@1.11.21` (clean) at 07:05 UTC on June 16; `1.11.22` (adds postinstall running `setup.cjs`) at 01:01 UTC on June 17; `mastra@1.13.1` declared `^1.11.21`.
- **Confidence**: settled for this incident (verifiable from registry history)
- **Quote**: "The semantic versioning (SemVer) range ^1.11.21 resolved to 1.11.22"
- **Our assessment**: The key point is that the packages the attacker published never contained the malicious code. A diff of the `mastra` tarball showed only a new, plausible-looking dependency, and the dependency's earlier version was clean. Reviewing the published package alone would miss it. Pinning exact versions (and lockfiles) breaks the chain only if the lockfile was written before 1.11.22 existed.

### Claim 4: The injected dependency is a typosquat of `dayjs`
- **Evidence**: Package name `easy-day-js`, impersonating a popular date library; section "Typosquat analysis: easy-day-js".
- **Confidence**: settled
- **Quote**: "each injected with easy-day-js@^1.11.21 as a new dependency"
- **Our assessment**: A new, unfamiliar dependency appearing in a patch/minor release of a long-lived package is itself a strong signal. Cheap detection: alert on newly added dependencies in upgrade diffs.

### Claim 5: A postinstall hook ran an obfuscated dropper that disabled TLS verification and fetched a second-stage Node.js implant
- **Evidence**: Payload analysis ("Obfuscation and payload analysis", "TLS bypass to self-deletion"); marker files `$TMPDIR/.pkg_history` and `$TMPDIR/.pkg_logs`; hashes for `setup.cjs` and `protocol.cjs` in the IOC section.
- **Confidence**: settled (reverse-engineered by the vendor)
- **Quote**: "Once installed, easy-day-js triggered a postinstall hook that executed an obfuscated dropper script"
- **Our assessment**: Execution happens at `npm install`, before any code is imported or reviewed. This is the property that makes lifecycle scripts the decisive control.

### Claim 6: The implant targets crypto wallets (166 extension IDs) and persists on all three major operating systems
- **Evidence**: Hardcoded wallet list; Windows Run key launching hidden PowerShell invoking Node.js; macOS LaunchAgent; Linux systemd user unit with restart on failure. Follow-on on some systems: PowerShell backdoor, Defender exclusion, SYSTEM-level service (via `C:\ProgramData\system.bat`).
- **Confidence**: settled (vendor analysis)
- **Quote**: "A hardcoded list of 166 wallet browser-extension IDs"
- **Our assessment**: Wallet theft is the motive here, but the same foothold exposes any API keys, tokens and agent credentials on the host. For agent developers, the dev machine is the asset. Persistence means removal of the package is insufficient; the host must be treated as compromised.

### Claim 7: Microsoft attributes the campaign with high confidence to Sapphire Sleet (North Korea)
- **Evidence**: Section "Who is Sapphire Sleet?"; vendor tradecraft overlap and infrastructure analysis (we did not extract the specific indicators of overlap).
- **Confidence**: emerging (vendor assessment; no independent confirmation seen)
- **Quote**: "Microsoft assesses with high confidence that this activity is attributable to Sapphire Sleet"
- **Our assessment**: Attribution is not needed to act on the lessons. It does indicate that agent-framework packages are now targets of state-level, financially motivated actors, not only opportunistic worms (contrast the self-propagating Miasma campaign).

### Claim 8: Recommended mitigations center on dependency review, pinning, disabling install scripts, IOC checks and credential rotation
- **Evidence**: Mitigation section, listed verbatim below.
- **Confidence**: emerging (standard guidance; not tested against this incident)
- **Quote**: "Run npm install with –ignore-scripts to prevent automatic execution of postinstall hooks"
- **Our assessment**: Sound but incomplete. `--ignore-scripts` is a per-invocation flag that must be enforced in CI and developer config (`.npmrc`) to be a policy. A release-age quarantine would also have blunted this specific attack (1.11.22 was under an hour old when `mastra@1.13.1` shipped), though the report does not recommend it; that point is our inference, and the Tenable note recommends `minimumReleaseAge`.

### Claim 9: Credentials on any system that installed the packages must be treated as exposed
- **Evidence**: Mitigation list; implant collects host and browser data and accepts operator commands.
- **Confidence**: settled in principle
- **Quote**: "Rotate any credentials, tokens, or API keys that may have been present on systems"
- **Our assessment**: Directly applicable to agent environments where LLM provider keys and tool tokens live in env vars or config files.

### Claim 10: CI/CD logs should be audited for postinstall execution and outbound connections to C2
- **Evidence**: Mitigation list; two C2 IPs.
- **Confidence**: emerging
- **Quote**: "Audit CI/CD logs for unexpected outbound connections to the C2 IP addresses or suspicious postinstall script execution."
- **Our assessment**: Reinforces that CI runners are an install-time execution surface, consistent with the Tenable note's CI blind-spot argument.

## Concrete Artifacts

```
Attack timeline (UTC), Microsoft Threat Intelligence, "Timeline analysis":
2026-06-16 07:05  easy-day-js@1.11.21 published (clean bait, no payload)
2026-06-17 01:01  easy-day-js@1.11.22 published (adds postinstall with setup.cjs)
2026-06-17 01:20  mastra@1.13.1 and 140+ other @mastra/* packages published with easy-day-js dependency
```

```
IOCs listed by Microsoft (verbatim from the report, as extracted):
C2 IPs:   23.254.164.92, 23.254.164.123   (report defangs as 23.254.164[.]92 / [.]123)
Domains:  teams.onweblive.org, maskasd.com
Files/paths: setup.cjs, protocol.cjs (spelled "protocal.cjs" elsewhere in the report),
  $TMPDIR/.pkg_history, $TMPDIR/.pkg_logs, <homedir>/<random_hex>.js, C:\ProgramData\system.bat
SHA256 setup.cjs:            B122A9873BEDF145AE2A7FD024B5F309007DBB025149F4DC4AC3F7E4F32A36A4
SHA256 easy-day-js-1.11.22:  AE70DD4F6BC0D1C8C2848E4E6B51934626C4818DCB5AF99D080DDBD7DC337185
SHA256 easy-day-js-1.11.21:  4A8860240E4231C3A74C81949BE655A28E096A7D72F38FBE84E5B37636B98417
SHA256 mastra-1.13.1.tgz:    B73DE25C053C3225A077738A1FCBD9CA6966D7B3CD6F5494A30F0AA0EAE55C7E
SHA256 protocol.cjs:         221c45a790dec2a296af57969e1165a16f8f49733aeab64c0bbd768d9943badf
```

```
Mitigations (Microsoft, "Mitigation and protection guidance"):
- Review dependency trees for direct or transitive usage of affected @mastra packages
- Check for the presence of easy-day-js in node_modules/ or package-lock.json files
- Pin known-good package versions where possible.
- Run npm install with –ignore-scripts to prevent automatic execution of postinstall hooks
- Check systems for indicators of compromise (IOC) artifacts
- Rotate any credentials, tokens, or API keys that may have been present on systems
- Block the C2 IP addresses 23.254.164[.]92 and 23.254.164[.]123 at the network perimeter.
- Audit CI/CD logs for unexpected outbound connections to the C2 IP addresses or suspicious postinstall script execution.
- Enable cloud-delivered protection in Microsoft Defender Antivirus or equivalent antivirus protection.
```

## Cross-References

- **Corroborates**: `failure-redhat-rhsb-2026-006-redhat-cloud-services-npm-compromise.md` Claim 4 (install-time scripts are the execution mechanism; stripping them limits impact) and Claim 3 (scope-wide npm package compromise); `failure-tenable-miasma-developer-credential-economy.md` Claim 11 (mitigations include `--ignore-scripts` and release-age quarantine).
- **Contradicts**: none found. The 140+ vs 80+ discrepancy is internal to this page (see Claim 2), not an opposition between claims, so no contradiction issue was filed.
- **Extends**: Tenable note Claim 2 (Miasma, 89+ packages in waves) with a different actor type: a targeted state actor using a staged typosquat rather than a self-propagating worm. The Tenable note's Claim 7 (the "Phantom Gyp" technique) shows install-script monitoring being evaded; here the plain `postinstall` hook was used.
- **Novel**: Caret-range staging (clean version published a day before the weaponized one); typosquatted dependency injection rather than modifying package code; an agent framework as the target; DPRK attribution in the corpus's npm incidents. `blog-latentspace-flue-2-react-agents.md` mentions Mastra only in passing.

## Guide Impact

- **security.md ("Adversaries and the Supply Chain")**: Add this incident as a worked example of dependency-injection compromise with caret-range staging; recommend exact pinning with lockfile review for newly added dependencies, `ignore-scripts=true` in `.npmrc` for agent projects, and release-age quarantine (the last as our inference, supported by the Tenable note).
- **security.md (MCP supply-chain section)**: Note that the compromised package was an agent framework, i.e. the class of package agent builders install most freely.
- **harness.md / software-factories.md**: If they discuss installing agent frameworks, add that framework installs run lifecycle scripts on hosts holding API keys, so install in a sandbox or with scripts disabled.

## Extraction Notes

- The source page returned HTTP 403 to direct curl. It was read through a page-fetch tool that returns model-processed excerpts, not raw HTML, and it declined to reproduce the whole article. Quotes were requested as short exact sentences; they come from that tool's output and should be spot-checked against the live page. The 166-wallet figure, timeline, IOCs and mitigation list were all taken from those excerpts.
- Not extracted: the full obfuscation analysis, Defender XDR detection names, hunting queries, Security Copilot content, and the "Who is Sapphire Sleet?" background details.
- The 140+ vs 80+ discrepancy is recorded in Claim 2.
- The issue text states attribution was added 2026-06-19; we did not verify that date on the page.
