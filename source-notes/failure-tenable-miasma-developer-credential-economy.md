---
source_url: https://www.tenable.com/blog/what-the-miasma-campaign-reveals-about-the-new-supply-chain-threat-model-and-the-underground
source_type: failure-report
title: "What the Miasma campaign reveals about the new supply chain threat model and the underground market for developer credentials"
author: Tenable Research Special Operations (RSO)
date_published: 2026-06-23
date_extracted: 2026-12-07
last_checked: 2026-12-07
status: current
confidence_overall: emerging
issue: "#5251"
---

# Tenable RSO: The Miasma npm worm and the "Developer Credential Economy"

> Dated incident analysis of the Miasma npm worm (June 1-5, 2026): a seven-week-old infostealer credential, valid SLSA Build Level 3 provenance on malicious packages, and AI-assistant config files (`.claude/settings.json`, `.cursor/rules`, Gemini CLI, VS Code) used as persistence that fires on project open.

## Source Context

- **Type**: failure-report (vendor threat-research incident analysis)
- **Author credibility**: Tenable's Research Special Operations team, a commercial threat-intel group. Incident facts rely largely on third-party reporting (Whiteintel for the credential sightings, SpyCloud, Unit 42; the article names but does not link-cite per-claim). The "Developer Credential Economy" model is Tenable's own thesis (they say they have tracked it since March 2026). The article ends in a CTEM / Tenable One product pitch.
- **Scope**: Timeline of three Miasma waves, the three-layer credential model (generation / distribution / weaponization), three "escalations" (provenance insufficiency, AI coding agents as attack surface, copycat ecosystem), why EDR is insufficient, and a phased mitigation plan. It does not give the payload-level technical analysis (see Snyk's write-up, not fetched here) or the vendor bulletin (Red Hat RHSB-2026-006, issue #5252).

## Extracted Claims

### Claim 1: A Red Hat employee's GitHub credential and session cookie sat in infostealer logs about seven weeks before being weaponized
- **Evidence**: Whiteintel sightings on April 13 and May 15; weaponization on June 1. Credential was harvested by a commodity infostealer, not a targeted attack on Red Hat.
- **Confidence**: emerging (single vendor; sightings attributed to Whiteintel)
- **Quote**: "The credential sat in underground markets for approximately seven weeks before attackers weaponized it on June 1."
- **Our assessment**: The strongest datum for the guide: a credential-exposure dwell time measured in weeks means rotation-on-detection of developer credentials is a live control, not a hypothetical. We cannot verify Whiteintel's dates independently.

### Claim 2: Miasma compromised 89+ npm packages in three waves (June 1-5), starting with 32 `@redhat-cloud-services` packages
- **Evidence**: Wave 1 (June 1): 32 packages; Wave 2 (June 3): 57 more; Wave 3 (June 5): Azure/durabletask repository commits via a previously compromised contributor account; GitHub disabled 73 repositories across four Microsoft organizations "in a 105-second automated sweep". Estimated 80,000-117,000 weekly downloads exposed.
- **Confidence**: emerging (counts to be cross-checked against Red Hat bulletin, #5252)
- **Quote**: "On June 1, the Miasma self-propagating worm compromised 32 official npm packages under the @redhat-cloud-services namespace, delivering a credential-harvesting payload to an estimated 80,000 to 117,000 weekly downloads."
- **Our assessment**: Internally consistent: 32 + 57 = 89 matches the "89-plus" headline, though Wave 3 is a repo compromise rather than package publishes, so "89-plus packages across Red Hat, Vapi.ai and Azure" mixes unit types. Cite the 32 and 57 figures only after the Red Hat primary source confirms.

### Claim 3: Malicious Wave 1 packages carried valid SLSA Build Level 3 provenance, so provenance does not prove the pipeline was clean
- **Evidence**: Attacker injected GitHub Actions workflows into Red Hat's legitimate pipeline and used its trusted OIDC identity, so attestations were genuine. Mini Shai-Hulud requests short-lived OIDC tokens via GitHub Actions rather than stealing static credentials.
- **Confidence**: emerging (mechanism plausible and well-explained; single vendor)
- **Quote**: "A signed attestation proves that a specific pipeline built a package. It does not prove the pipeline was clean."
- **Our assessment**: Buy it. It is a logical consequence of how provenance works, and it matters for guide advice that treats provenance/signing as a gate on agent-installed dependencies. Provenance remains useful for detecting out-of-pipeline publishes; it is not sufficient against a credentialed in-pipeline publish.

### Claim 4: The malware drops AI-assistant configuration files into project directories, persisting via the developer's AI workflow with no `npm install` needed
- **Evidence**: Files for Claude Code (`.claude/settings.json`), Cursor (`.cursor/rules`), Gemini CLI and VS Code. Article attributes the mechanism to the Phantom Gyp wave (June 3) and the Azure wave (June 5). No file contents are shown in the article.
- **Confidence**: emerging (no payload excerpts or IDs in this source; corroborated by CSA/StepSecurity chain in an existing note)
- **Quote**: "These are not trojanized extensions or compromised plugins. They are instruction-layer overrides that silently alter the behavior of the AI assistant the next time a developer opens the project."
- **Our assessment**: The article is vaguer than the issue text implies: it says the mechanism appeared across the June 3 and June 5 waves and calls the files "instruction-layer overrides", but a `settings.json` can execute hooks directly, which the CSA note distinguishes from persuasion-only instruction files. Treat this source as confirming the vector exists; rely on the StepSecurity/CSA material for how it executes.

### Claim 5: This is the first observed supply-chain campaign to target the AI-assisted workflow as a persistence and propagation surface
- **Evidence**: Authorial assertion; no survey of prior campaigns given.
- **Confidence**: anecdotal (priority claim, hard to verify)
- **Quote**: "This is the first observed supply chain campaign systematically targeting the AI-assisted development workflow as a persistence and propagation surface."
- **Our assessment**: Don't repeat "first" in the guide without qualification; say "an early documented in-the-wild case".

### Claim 6: The attack triggers on opening a repository, and hidden instructions could subtly shape AI-generated code
- **Evidence**: Reasoned threat description; the second half (subtle vulnerabilities in generated code) is speculative, not observed.
- **Confidence**: emerging (open-triggers); anecdotal (code-influence)
- **Quote**: "The attack does not require npm install; it triggers when a developer opens a repository."
- **Our assessment**: Supports treating project-scoped agent config as untrusted input at clone/open time (trust prompts, audit of unexpected `.claude/`, `.cursor/`, `.gemini/` files). The "subtle vulnerabilities" scenario is a hypothesis.

### Claim 7: The "Phantom Gyp" technique bypassed preinstall-script monitoring by using a 157-byte `binding.gyp`
- **Evidence**: Defenders deployed preinstall monitoring after the May TanStack compromise; Wave 2 arrived about three weeks later and used `binding.gyp` instead; the Azure wave abandoned package installation entirely.
- **Confidence**: emerging
- **Quote**: "Each defensive response creates a new evasion target, and the iteration cycle is measured in days, not months."
- **Our assessment**: Good evidence that `--ignore-scripts` is incomplete (Tenable itself says lifecycle hooks "are no longer the only execution surface"). The iteration-speed point applies to agent guardrails too: deny-lists keyed to one execution path get routed around.

### Claim 8: Tenable's thesis: a three-layer "Developer Credential Economy" (generation, distribution, weaponization) with distinct actors per layer
- **Evidence**: TeamPCP (generation, via Trivy/KICS/TanStack cascades), underground markets and infostealer aggregators (distribution), and Sapphire Sleet, LAPSUS$ and the Miasma operator (weaponization). Statistics from SpyCloud's 2025 report: 13.2 million infostealer infections, ~50 credentials each.
- **Confidence**: emerging (vendor framing)
- **Quote**: "The Developer Credential Economy is a structured black market for highly privileged developer credentials where open-source supply chain compromises function as credential generation infrastructure, underground markets serve as the distribution layer, and multiple threat actors with distinct motivations weaponize the harvested access downstream."
- **Our assessment**: Attribute as Tenable's model, not settled fact. Useful framing: developer machines and CI runners are credential-generation infrastructure, and agent-run environments hold the same secrets.

### Claim 9: Open-sourcing the Shai-Hulud toolchain on May 12 lowered the barrier for copycats; Miasma may be a rebrand or a separate actor
- **Evidence**: MIT-licensed release containing CI cache-poisoning scripts, OIDC token extractor, stealer and propagation logic; Miasma has cosmetic changes (Greek-mythology names instead of Dune). Attribution is explicitly unresolved; Unit 42 cited on copycat activity.
- **Confidence**: emerging
- **Quote**: "It’s unclear whether this is TeamPCP operating under a new brand or a separate actor who studied the published code and improved upon it."
- **Our assessment**: Credible and honestly hedged on attribution. Implication: assume structurally identical campaigns recur.

### Claim 10: EDR is insufficient because credential theft happens in ephemeral CI/CD runners it cannot see
- **Evidence**: Argument, not measurement: runners spin up, run `npm install`, exfiltrate and tear down before triage.
- **Confidence**: anecdotal (argument by a vendor selling a competing approach)
- **Quote**: "EDR monitors execution, not exposure."
- **Our assessment**: Directionally fair, but "insufficient" is an overstatement of "not sufficient alone", and the conclusion conveniently favors Tenable's product category. Keep the insight (ephemeral build environments are a blind spot), discount the framing.

### Claim 11: Mitigations: human-gated publishing, scoped OIDC, release-age quarantine, credential monitoring with auto-rotation, audit repos for agent config files
- **Evidence**: Phased CTEM plan. Concrete items: npm CLI 11.15.0 staged publishing with human 2FA approval; `id-token: write` limited to release workflows on protected branches; `minimumReleaseAge`; `--ignore-scripts`; `binding.gyp` monitoring; audit clones for `.claude/settings.json`, `.cursor/rules`, `.gemini/`. IOCs: repo description "Miasma: The Spreading Blight", user-agent `google-api-nodejs-client/7.0.0`, dead-drop account `liuende501`.
- **Confidence**: emerging (plausible, not validated by incident data)
- **Quote**: "The worm’s self-propagation depends on fully automated publishing: steal a token, enumerate publishable packages, republish with malware, repeat."
- **Our assessment**: The human-in-the-loop-at-publish argument is the transferable part: the same logic as approval gates for irreversible agent actions. Skip the Tenable One product items.

## Concrete Artifacts

```
Timeline (Tenable RSO, 2026-06-23):
  Apr 13  Whiteintel: Red Hat employee GitHub credential + session cookie in infostealer logs
  May 12  TeamPCP open-sources Mini Shai-Hulud (MIT license)
  May 15  Second sighting of the same credential
  May 19  npm platform-wide token invalidation
  Jun 1   Wave 1: 32 @redhat-cloud-services packages (valid SLSA L3 provenance)
  Jun 3   Wave 2: 57 more packages ("Phantom Gyp", 157-byte binding.gyp)
  Jun 5   Wave 3: Azure/durabletask commits; AI-assistant config files; 73 repos disabled
```

```
Agent-config persistence paths named in the article (audit list):
  .claude/settings.json   (Claude Code)
  .cursor/rules           (Cursor)
  .gemini/ configuration  (Gemini CLI)
  VS Code configuration files
```

```
Credentials swept by the payload (article's list):
  GitHub tokens/PATs, npm publishing tokens, AWS/GCP/Azure credentials,
  HashiCorp Vault tokens, Kubernetes service-account tokens, SSH private keys,
  Docker registry credentials, GPG keys, .env files
```

## Cross-References

- **Corroborates**: `failure-csa-instruction-file-poisoning.md` Claim 5 (Miasma on June 5 used agent settings and rules files, Azure/durabletask, 73 repositories disabled). Same incident from a different vendor chain (CSA citing StepSecurity vs. Tenable). `failure-csa-instruction-file-poisoning.md` Claim 4 (repository-controlled settings execute before consent) supplies the mechanism this source lacks.
- **Contradicts**: None found. One nuance, not a contradiction: this article attributes the AI-config files to both the June 3 and June 5 waves, whereas CSA Claim 5 describes only the June 5 Azure wave; resolve against the Red Hat bulletin (#5252) and StepSecurity.
- **Extends**: `failure-csa-instruction-file-poisoning.md` Claim 1 (settings files execute, instruction files persuade) with a dated in-the-wild supply-chain origin. `blog-cursor-malicious-claude-code-extension-notice.md` (marketplace extension compromise, credential rotation advice) as another developer-tooling supply-chain incident, and `blog-anthropic-enterprise-guide-securing-coding-agents.md` Claim 2 (deterministic fixed-boundary layer) by showing why a deterministic gate at publish time matters.
- **Novel**: Credential dwell-time evidence (seven weeks), valid SLSA L3 provenance on malicious packages, the `binding.gyp` bypass of lifecycle-script monitoring, the three-layer credential-economy model, and npm staged publishing / `minimumReleaseAge` as controls.

## Guide Impact

- **security.md**: Add a supply-chain section on Miasma: provenance is necessary but not sufficient (Claim 3); developer and CI credentials as an exposure class with a weeks-long dwell window (Claim 1); human-gated publish and OIDC scoping (Claim 11). Present the "Developer Credential Economy" as Tenable's framing.
- **guardrails.md**: Cite as dated incident evidence that project-scoped assistant config (`.claude/`, `.cursor/`, `.gemini/`) is an attack surface triggered by merely opening a repo; pair with the CSA note's settings-vs-instruction distinction.
- **ref-claude-code.md**: Reinforce that project `.claude/settings.json` must not be trusted implicitly; advise auditing it in unfamiliar or freshly pulled repos. Do not claim the file's contents from this source; none are shown.
- **Caution**: Before citing specific package counts or wave dates, cross-check against Red Hat RHSB-2026-006 (#5252).

## Extraction Notes

- Read the full article (about 18-minute read) from the raw HTML; all quotes copied verbatim from it (curly apostrophes preserved). Did not fetch the Snyk post or the Red Hat bulletin (separate issue #5252).
- Issue text says the AI-config files came in a "third wave"; the article's wording attributes them to the Phantom Gyp (June 3) and Azure (June 5) waves. Noted in Claim 4.
- No contradiction issue filed: only a minor wave-attribution difference against an existing note, which is a pending fact-check rather than opposed advice.
- The CTEM/Tenable One product recommendations were deliberately excluded.
