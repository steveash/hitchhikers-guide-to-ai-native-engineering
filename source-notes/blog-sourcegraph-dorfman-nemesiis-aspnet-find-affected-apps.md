---
source_url: https://sourcegraph.com/blog/dotnet-framework-aspnet-cve-2026-142748-find-affected-apps
source_type: blog-post
title: "NemesIIS (CVE-2026-142748): Which ASP.NET apps should you check first?"
author: Justin Dorfman (Sourcegraph)
date_published: 2026-12-08
date_extracted: 2026-12-10
last_checked: 2026-12-10
status: current
confidence_overall: emerging
issue: "#5511"
---

# NemesIIS (CVE-2026-142748): Which ASP.NET apps should you check first?

> Fourth post in Sourcegraph's runtime-CVE series; its durable contribution is an explicit statement of what source-code search cannot see (vendor installs, host patch status), "patch before inventory finishes", and WAF rules framed as temporary compensating controls.

## Source Context

- **Type**: blog-post (Sourcegraph company blog, 2026-12-08; auto-discovered via the `sourcegraph` trusted feed).
- **Author credibility**: Justin Dorfman, Sourcegraph, a vendor selling Code Search / Deep Search. CVE facts are relayed from Microsoft, Searchlight Cyber and Cloudflare, not original research. The Miner did not verify the advisory or the CVE.
- **Scope**: short CVE summary, patch-first guidance, vendor-inventory and WAF caveats, three Code Search regexes, a Deep Search prompt, and a close-out criterion. CVE specifics and regexes expire quickly and are deliberately not recorded as durable patterns (per triage guidance).

## Extracted Claims

### Claim 1: Patch affected hosts immediately; do not wait for the inventory to finish
- **Evidence**: Author's operational guidance, supported by Microsoft's critical rating (CVSS 3.1 9.8) and "Exploitation More Likely" and the fact that no exploitation was reported at publication.
- **Confidence**: emerging
- **Quote**: "Those factors buy time, not safety. Install the security update on affected Windows hosts and restart them, starting with internet-facing servers. Do not wait for an inventory to finish."
- **Our assessment**: The transferable principle is that discovery and remediation run in parallel, with a coarse priority order (internet-facing first). Reasonable and consistent with the earlier series notes; no outcome data.

### Claim 2: Code Search cannot inventory vendor installations or servers configured outside source control
- **Evidence**: Author's scoping statement; cites Cloudflare's recommendation to include Exchange Server and SharePoint Server.
- **Confidence**: settled
- **Quote**: "Code Search cannot inventory vendor installations or servers configured outside source control."
- **Our assessment**: An unusually candid vendor limitation. Generalizes: any repo-centric (or agent-over-repo) inventory has a blind spot for software the org runs but did not write.

### Claim 3: A search match is a lead, not proof of an unpatched deployment; zero results do not mean safe
- **Evidence**: Detailed list of false negatives (split tags, missing attributes, .vbproj, SDK-style projects, variable image tags) and false positives (desktop apps, tests, build stages, mutable tags).
- **Confidence**: settled
- **Quote**: "A match is a lead to investigate, not proof of an unpatched deployment."
- **Our assessment**: Same stance as Ruby2Shell Claim 9. Strongest generalizable point in the post for agent-driven inventory: source evidence yields candidates; patch state requires host evidence.

### Claim 4: Zero search results must not be read as "unaffected"
- **Evidence**: Follows from the limits listed above.
- **Confidence**: settled
- **Quote**: "Zero search results do not mean a host is unaffected."
- **Our assessment**: Absence-of-evidence warning worth carrying into any agent prompt that reports "nothing found".

### Claim 5: WAF rules are temporary compensating controls, not a fix
- **Evidence**: Author cites Cloudflare's note that Microsoft lists no workaround, and points to Cloudflare and Azure WAF rules for those who cannot patch and restart today.
- **Confidence**: emerging
- **Quote**: "WAF rules are temporary compensating controls, not a fix for the vulnerable .NET Framework."
- **Our assessment**: Sensible framing. Contrast with Java4Shell Claim 9 (a front proxy is not a mitigation): here a WAF rule is an acceptable stopgap, but only with the explicit label "temporary".

### Claim 6: Unpatchable or unsupported hosts need a vendor-confirmed path rather than an assumed one
- **Evidence**: Author states Microsoft's table lists no update for Server 2012 / 2012 R2 even though Searchlight says exposure extends to them.
- **Confidence**: anecdotal
- **Quote**: "If you run either release, confirm exposure and the support or update path with Microsoft."
- **Our assessment**: CVE-specific detail, but the pattern (end-of-support hosts have no fix, so the "remediation" is a decision) matches Ruby2Shell Claim 6 where Ruby 3.2 and earlier get no fix.

### Claim 7: In-place runtime upgrades mean the targeted version in source is not the installed version
- **Evidence**: .NET Framework 4.x versions replace older ones in place.
- **Confidence**: settled
- **Quote**: "Newer 4.x versions replace older ones in place, so an app targeting 4.5.2 can run on a 4.8 host."
- **Our assessment**: Another instance of "declared version != running version" (Ruby2Shell Claim 7). Version pins in repos are weak evidence for runtime state.

### Claim 8: An AI inventory agent should treat unknown patch status as unknown and cite evidence
- **Evidence**: The published Deep Search prompt (see Artifacts); the post shows a run on four public repos that kept two candidates and explained exclusions. No fleet-scale results.
- **Confidence**: emerging
- **Quote**: "Report patch status as unknown without host-installed-update and restart evidence. Do not infer internet exposure from source."
- **Our assessment**: Good prompt-design pattern: explicit "unknown" categories, forbidden inferences, and checked-repo counts. A prompt, not a measured result; the post itself says the demo "does not show whether any host is patched."

### Claim 9: Close the finding only on operator confirmation of update plus restart on every host, including vendor apps and rebuilt images
- **Evidence**: Author's close-out criterion; ownership split (owners get candidate apps, operators get unresolved hosts).
- **Confidence**: emerging
- **Quote**: "Close the finding only when operators confirm the update and a restart on every Windows host running ASP.NET, including vendor apps, rebuilt container images, and servers source search can't see."
- **Our assessment**: Defines "done" by host-level evidence rather than by merged PRs. Extends Java4Shell Claim 11 (restart required).

## Concrete Artifacts

Deep Search prompt constraints (verbatim from the post, excerpt):

```
Separate runtime evidence from build/CI-only pins and modern .NET. For each candidate cite repo, file and line, Framework family, Windows release if known, and runtime-compilation evidence. Flag floating tags, conflicting pins, unknown hosts, and unchecked repos.
...
Report patch status as unknown without host-installed-update and restart evidence. Do not infer internet exposure from source. Include checked repos without candidates and non-overlapping category counts.
```

The three Code Search regexes (web.config targetFramework, .csproj TargetFrameworkVersion, Windows ASP.NET Dockerfile FROM) are CVE-specific and not reproduced.

## Cross-References

- **Corroborates**: `blog-sourcegraph-dorfman-ruby2shell-find-vulnerable-ruby` Claim 9 (queries narrow, don't prove exposure) and Claim 7 (declared version vs running runtime); `blog-sourcegraph-dorfman-java4shell-find-vulnerable-jdk` Claim 10 (vendor-bundled runtimes invisible to host-level checks) and Claim 11 (restart required).
- **Contradicts**: none found. Java4Shell Claim 9 (proxy buffering is not a mitigation) differs on WAF/proxy controls only because the mitigation mechanisms differ; this is a context difference, not a contradiction.
- **Extends**: `blog-sourcegraph-dorfman-java4shell-find-vulnerable-jdk` Claim 14 and `blog-sourcegraph-dorfman-ruby2shell-find-vulnerable-ruby` Claim 14 (constrained fleet-wide agent prompts) with explicit "unknown" patch-status reporting and a host-evidence close-out criterion; `blog-sourcegraph-dorfman-repo-security-posture` Claim 4 (teams can't tell which repos are exposed).
- **Novel**: the explicit separation of "first-party candidates from source" and "all affected hosts", and WAF-as-labelled-stopgap framing; patch-before-inventory ordering stated outright.

## Guide Impact

- **Guide security chapter (vulnerability triage and remediation at scale)**: Add that repo-based/agent inventory finds candidates only; vendor installs and host patch state need separate evidence (Claims 2, 3, 4). Cite with Ruby2Shell Claim 9 as corroboration.
- **Same chapter**: Recommend patching in parallel with inventory and treating WAF rules as time-boxed compensating controls (Claims 1, 5). Vendor-reported, emerging.
- **Agent prompt guidance (verification)**: Cite Claim 8 as a pattern: require "unknown" status and forbid inferring exposure from source.

## Extraction Notes

- Read the full post via raw HTML fetch, text-extracted so quotes are verbatim. Linked sources (Microsoft, Searchlight, Cloudflare, Azure) were not followed.
- Per triage guidance, CVE details and regexes were not recorded as durable patterns. CVE ID and facts are as reported by the post and unverified here.
- No contradiction issue filed.
