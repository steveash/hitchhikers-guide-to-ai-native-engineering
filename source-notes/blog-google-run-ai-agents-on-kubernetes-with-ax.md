---
source_url: https://developers.googleblog.com/run-ai-agents-on-kubernetes-with-ax/
source_type: blog-post
title: "Declare AI agent workloads once and run them from your laptop to Kubernetes with AX"
author: Ivan Nardini (AI Developer Relations) and Drake Williams (Senior Product Manager, Google Cloud)
date_published: 2026-12-10
date_extracted: 2026-12-12
last_checked: 2026-12-12
status: current
confidence_overall: emerging
issue: "#5561"
---

# Declare AI agent workloads once and run them from your laptop to Kubernetes with AX

> A vendor walkthrough of AX's three manifests (Workspace, Gateway, Task) that declare an agent's files, egress allow-list, credential injection and test-decided result once, then run unchanged on a local kind cluster and on GKE.

## Source Context

- **Type**: blog-post (Google Developers Blog; product how-to for the pre-stable AX v0.4.0 developer preview built on Agent Substrate)
- **Author credibility**: Same authors as the predecessor post (see `blog-google-agents-are-sessions-not-requests-gke-node-pools.md`). First-party for the product, with a commercial interest. Evidence is one toy example (fix a failing Python test) run once on a laptop and once on one GKE setup; no measured fleet.
- **Scope**: Manifest design, credential placeholder injection, a "probe" control task, and `ax promote` to GKE. Does NOT cover multi-turn sessions, budgets or memory (roadmap), agent quality, or security review of the egress proxy.

## Extracted Claims

### Claim 1: Declaring sandbox, files, network and lifecycle as manifests avoids maintaining one hand-built setup for the laptop and another for the cluster
- **Evidence**: Description of four pieces teams build by hand (sandbox, prepared environment, reach control, lifecycle), each mapped to an AX primitive; demonstrated by running the same three manifests locally and on GKE.
- **Confidence**: emerging
- **Quote**: "Teams often build them by hand, one setup for the laptop and another for the cluster."
- **Our assessment**: Plausible and a useful framing of "environment as code" for agents. Only one toy task was moved, and the cluster needed extra manual steps (Agent Substrate install, Secret, worker sizing), so "declare once" is partly true.

### Claim 2: A Workspace runs setup once, snapshots it, and gives each task its own copy
- **Evidence**: Workspace YAML excerpt with `setup.files` and `setup.commands`; probe output shows the test still fails in Task 2's copy after Task 1 fixed it.
- **Confidence**: emerging
- **Quote**: "AX runs its setup once, keeps a snapshot, and gives each task its own copy."
- **Our assessment**: Good isolation property (parallel agents cannot clobber each other). The Workspace also commits a git tag `start` so the agent's change shows as a diff even if the agent commits; this is a transferable trick.

### Claim 3: Credentials can be kept out of the sandbox: the sandbox holds a placeholder key and the egress proxy swaps in the real key on approved hosts
- **Evidence**: Gateway YAML with `replaceHeaders` and `credentialUri`; the probe prints `GEMINI_API_KEY in this sandbox: placeholder` yet a Gemini call returns `HTTP 200`.
- **Confidence**: emerging
- **Quote**: "which is how the Gemini API key reaches Google without entering the sandbox."
- **Our assessment**: Concrete, demonstrated instance of the credential-proxy pattern that the predecessor post only described architecturally (its Claim 11). Strong for exfiltration resistance of the key itself. It does not stop the agent from using the key via the proxy.

### Claim 4: Egress is allow-list by host; unlisted hosts fail
- **Evidence**: One rule for `generativelanguage.googleapis.com`; probe shows `curl: (6) Could not resolve host: example.com`.
- **Confidence**: emerging
- **Quote**: "A Gateway lists the hosts a task's sandbox may reach. Requests to any other host fail."
- **Our assessment**: Default-deny egress is the right posture. Observability gap noted by the authors: "ax describe doesn't currently show a request the Gateway refuses", so stalls from blocked hosts are hard to diagnose.

### Claim 5: The tests, not the agent's reply or exit code, should decide task pass/fail
- **Evidence**: Task command runs `agy` via launcher, then writes a report (agent exit code, `git diff --stat`, sha256 of the test file, unittest output) and records the unittest exit status as the result.
- **Confidence**: emerging
- **Quote**: "so the tests, not the agent, decide the result."
- **Our assessment**: Strong, transferable verification principle. The sha256 of the test file is a cheap tamper check given the goal says "without changing the tests". Caveat: the check is in the task script, which runs in the same sandbox the agent controls; the authors say "In v0.4, the task script runs this check", implying a platform-level mechanism is not yet present.

### Claim 6: A no-agent "probe" task is a control check on what the sandbox can actually see
- **Evidence**: Probe output (see artifacts) verifies placeholder env var, own workspace copy, matching test hash, allowed API success, blocked host failure.
- **Confidence**: anecdotal
- **Quote**: "Task 2, probe, runs no agent and writes what its sandbox can see to a file."
- **Our assessment**: A cheap, reusable idea: test the harness's guardrails with a deterministic script rather than trusting the agent to report them. Not a security audit; it covers two checks in one configuration.

### Claim 7: AX tracks sandbox state, not command exit, so results must be recorded by the command and checked on resume
- **Evidence**: Task stays Running after command exit; resume restarts the command on the saved `/workspace`.
- **Confidence**: emerging
- **Quote**: "Resuming a task starts its command again on the saved /workspace, so have the command check for its own result first, as done by the example."
- **Our assessment**: An idempotency requirement that harness authors on any resumable runtime will hit. Product-specific but the principle (make the entrypoint idempotent) generalizes.

### Claim 8: `debug: true` weakens the sandbox and is for local development only; production should report results via an API
- **Evidence**: Authors state it allows `ax ssh` command execution and file reads inside the sandbox.
- **Confidence**: settled (stated product behavior)
- **Quote**: "In production, have the task report its result through an API, for example to your CI system, and leave debug off."
- **Our assessment**: Honest caveat. The headline example therefore uses a setting the authors say not to use in production for reading results.

### Claim 9: Placeholder keys still spend the real key's quota, so use a dedicated key per agent
- **Evidence**: Recommendation in the developer-preview list.
- **Confidence**: emerging
- **Quote**: "The sandbox holds only a placeholder, but its requests still spend the key's quota."
- **Our assessment**: Important limit on Claim 3: hiding the key prevents theft, not abuse. Dedicated keys give attribution and revocation. AX budgets are only roadmap.

### Claim 10: `ax promote` moves task, Workspace and Gateway to another cluster, but not Secrets, and the cluster must be prepared separately
- **Evidence**: AX v0.4.0 on GKE 1.37.3, two c3-standard-4 nodes; promoted task finished 13 seconds after `ax promote` with the same fix; cluster cost under $1/hour at list prices.
- **Confidence**: anecdotal (single run)
- **Quote**: "Store the key in a Secret there too, because ax promote doesn't copy Secrets."
- **Our assessment**: Not copying secrets is sensible security design. One 13-second run of a trivial task says little about portability for real workloads.

### Claim 11: AX is a developer preview with unstable APIs and an early feature set
- **Evidence**: v1alpha1 APIs; roadmap lists budgets, sessions, memory, trajectories, shared Workspace snapshots; one goal per task (follow-up turns tracked in #649).
- **Confidence**: settled (stated by authors)
- **Quote**: "Pinning the release you test, v0.4.0 here, keeps your manifests compatible while the v1alpha1 APIs evolve."
- **Our assessment**: Treat as an illustration of a pattern, not a recommendation to adopt.

## Concrete Artifacts

Gateway manifest (source: article, `examples/antigravity/gateway.yaml`):

```yaml
apiVersion: ax.io/v1alpha1
kind: Gateway
metadata:
  name: gemini
  atespace: default
spec:
  egress:
    - https:
        hostnames: ["generativelanguage.googleapis.com"]
        effects:
          replaceHeaders:
            - header: x-goog-api-key
              credentialUri: "ate-secret://k8s.io/default/default/gemini-api/api-key"
```

Probe output (source: article, Task 2):

```
== GEMINI_API_KEY in this sandbox: placeholder
== python3 -m unittest (this copy of the workspace)
Ran 2 tests in 0.002s
FAILED (failures=1)
== sha256sum test_wordcount.py
a6a0a19fbcfcdebd2186a5de99fe8f63d43d1f4d097c367990465bd8ffeedeb4  test_wordcount.py
== Gemini API call with the placeholder key
HTTP 200
== A host the Gateway does not list
curl: (6) Could not resolve host: example.com
HTTP 000
```

Task goal and result recording (source: article, `task-agent.yaml` excerpt):

```
goal:
  text: "The test suite in this repository has a failing test. Make it pass without changing the tests, then reply with what you changed."
...
/usr/local/bin/ax-launcher 2> /tmp/agent.log
agent=$?
{ echo "== agent exit code: $agent"; ... git diff --stat start; sha256sum test_wordcount.py; python3 -m unittest -v ...; tests=$?; } > "$ax_dir/report.txt"
echo "$tests" > "$ax_dir/result.tmp"
mv "$ax_dir/result.tmp" "$ax_dir/result"
exit "$tests"
```

Promotion (source: article):

```
ax ctx ax-local
ax promote task fix-test --to "$CLUSTER_CONTEXT"
```

## Cross-References

- **Corroborates**: `blog-google-agents-are-sessions-not-requests-gke-node-pools.md` Claim 11 (gateways inject credentials by actor identity so the agent never holds keys); this post supplies the concrete manifest and probe evidence for it.
- **Contradicts**: None found; no contradiction issue filed.
- **Extends**: `blog-google-agents-are-sessions-not-requests-gke-node-pools.md` (predecessor in the same AX / Agent Substrate series: that note covers cost and sizing, this one the declarative manifests); `docs-ghaw-sandbox-reference.md` and `blog-simonwillison-sean-lynch-mcp-auth-gateway.md` (sandbox and gateway-based credential handling, without the placeholder-swap demonstration); `blog-vercel-ai-gateway-api-key-budgets.md` (per-key budgets, which AX lists only as roadmap).
- **Novel**: Placeholder-key plus egress-proxy header replacement shown end to end; a deterministic "probe" task as a guardrail control check; test-decided task result with a test-file hash tamper check; idempotent-entrypoint requirement for resumable tasks.

## Guide Impact

- **guardrails.md**: Add the placeholder-key plus egress-proxy credential injection as a concrete pattern, with default-deny host allow-lists, and the caveat that it prevents key theft but not quota abuse (Claims 3, 4, 9). Label vendor-described and pre-stable.
- **harness.md**: Cite the probe-task idea (verify the sandbox's visible environment with a deterministic script) and the git-tag starting point trick for environment setup as code (Claims 2, 6).
- **delegation.md**: For long-running sandboxed tasks, recommend that a test run outside the agent's reply decide pass/fail, record a tamper hash of the tests, and make the entrypoint idempotent on resume (Claims 5, 7).

## Extraction Notes

- Full article read via raw HTML text extraction; no paywall. Figures are images and were not read; their captions were. Linked docs, the AX repo, and issue #649 were not followed, so product behavior is taken from the article only.
- All quotes were copied verbatim from the extracted article text. The results are from a toy example run once; the "debug: true" setting is local-development only, as the authors state.
