---
source_url: https://developers.googleblog.com/go-agentic-across-robotics-domains-with-gemini-helium-and-google-antigravity/
source_type: blog-post
title: "Go agentic across robotics domains with Gemini Helium and Google Antigravity"
author: "Alvin Zhou (Senior Product Manager) and Alex Gruenstein (Distinguished Software Engineer), Google"
date_published: 2026-12-18
date_extracted: 2026-12-19
last_checked: 2026-12-19
status: current
confidence_overall: anecdotal
issue: "#5754"
---

# Go agentic across robotics domains with Gemini Helium and Google Antigravity

> Google's launch post for Gemini Helium and four Antigravity robotics plugins; its useful contribution to the guide is a set of agent workflows gated on external physical/simulation oracles (MuJoCo, ChArUco, SysID), plus an interactive session distilled into a reusable offline script, all backed by vendor-measured numbers only.

## Source Context

- **Type**: blog-post (official Google Developers Blog, Dec. 18, 2026). Product announcement. The embedded demo videos were not viewable in the extraction pipeline (the HTML returned only playback placeholders), so demo claims come from the prose and captions. No linked pages were followed; the GitHub skill repositories were not read.
- **Author credibility**: Named Google staff (a senior PM and a distinguished engineer) writing first-party about Google's own product. Credible about what the product does; not independent on how well it works.
- **Scope**: Covers Gemini Helium's robotics improvements, four Antigravity plugins (Planning & Control, Simulation, Hardware Design, Human-Robot Interaction), a weekend dinosaur-robot build, and install steps. It does NOT give benchmark methodology, sample sizes (beyond "one live control task", "one robot arm", and a "21-task" benchmark named in a chart caption), or any third-party validation. Gemini Helium and Hydrogen are compared only against each other.

## Extracted Claims

### Claim 1: An interactive agent session can be distilled into a standalone offline script that bundles calibration and the control pipeline
- **Evidence**: Described workflow with a prompt example. A single reported "live control task".
- **Confidence**: anecdotal
- **Quote**: "Then ask Antigravity to "save that workflow as a standalone Python script" to bundle the calibrated camera transforms, grasp heights, and live computer vision + IK pipeline into reusable code that can run offline."
- **Our assessment**: A plausible instance of "explore interactively, then crystallize into deterministic code". The agent is used at authoring time, not at run time. Worth noting as a pattern; the post gives no data on how often the generated scripts work first time.

### Claim 2: Helium plus upgraded skills made interactive control faster and cheaper than Hydrogen with the previous plugin, on one task
- **Evidence**: Vendor-measured; one live control task; chart not readable here.
- **Confidence**: anecdotal
- **Quote**: "On one live control task using Helium and the upgraded skills, interactive control runs finished up to 55% faster with up to 58% fewer total tokens and yielded more reliable offline scripts, compared to Hydrogen with the previous plugin version."
- **Our assessment**: The comparison changes model AND plugin together, and "up to" with n=1 task is a best case. Do not cite as a general efficiency gain.

### Claim 3: Physical calibration against real hardware measurably reduces error in agent-produced behaviour
- **Evidence**: Hardware tests on one robot arm, vendor-reported.
- **Confidence**: anecdotal
- **Quote**: "In hardware tests on one robot arm, ChArUco cut camera sweep reprojection error by up to 51%, reducing mis-grasps. SysID cut held-out joint tracking error by up to 24%."
- **Our assessment**: The SysID figure is on held-out data, which is a good sign. Still a single arm and "up to". The domain-general idea: fit the simulator to reality so that simulator verification means something.

### Claim 4: The simulation plugin has the agent validate a task before a human tests it (reachability, collisions, stability, success scoring)
- **Evidence**: Feature description only, no metrics.
- **Confidence**: anecdotal
- **Quote**: "it checks arm reachability, collision-free meshes, and gravity stability, then opens the task in MuJoCo Studio with 3D goal zones, solved IK keyframes, direct object dragging, and live 0–100% success scoring so you can test edge cases."
- **Our assessment**: Pre-flight checks by the agent followed by human edge-case testing. Success criteria are made explicit and scorable ("unambiguous success criteria" per the post), which is the transferable point.

### Claim 5: Hardware design is gated on a simulator pass before anything is printed, and failure observations feed back into a re-verification loop
- **Evidence**: Worked example (holiday ball track) with prompts; an observed failure ("the ball bounces out of the finish gate") reproduced in sim, fixed, and re-verified.
- **Confidence**: anecdotal
- **Quote**: "Antigravity reproduces the bounce in MuJoCo, fixes the CAD (including wrist-camera clearance and baseplate slip), re-verifies catches, and updates SKILL.md."
- **Our assessment**: Strong example of reproduce-then-fix with an external oracle, mirroring red/green debugging in software. The agent also updates a SKILL.md artifact so the learned behaviour persists.

### Claim 6: Co-evolving design and control passes the physics gates where single-domain edits fail
- **Evidence**: Vendor-measured MuJoCo physics checks on one ball-track design.
- **Confidence**: anecdotal
- **Quote**: "In MuJoCo physics checks on the ball track, co-evolving CAD geometry and manipulation control reached 12/12 collision-free passes vs 0/12 for CAD-only or control-only edits."
- **Our assessment**: 12 vs 0 on one design is a demonstration, not a benchmark. The conceptual point (when two artifacts are coupled, edit and verify them together) is plausible but untested beyond this example.

### Claim 7: End-to-end, the model plus plugin combination improved pass rate and cut cost on a 21-task hardware benchmark
- **Evidence**: Vendor numbers; the "21-task" detail appears only in a chart caption ("21-task hardware benchmark comparing Gemini 4 Hydrogen, Gemini Helium, and Gemini Helium with the plugin"). Benchmark contents not disclosed.
- **Confidence**: anecdotal
- **Quote**: "From end-to-end, Gemini Helium and the plugin together improved overall task pass rates from 71% to 100%, reduced wall time by 71% and output tokens by 76%."
- **Our assessment**: 100% on a self-authored 21-task benchmark is a ceiling result from a vendor and cannot be independently assessed. Treat as marketing-grade evidence.

### Claim 8: Packaged skills with an open contribution path let third parties extend agent capability per robot
- **Evidence**: Feature description.
- **Confidence**: anecdotal
- **Quote**: "adds guided XLeRobot bring-up and an OEM Bring-Up Contribution Guide on GitHub so robot makers can contribute new bring-up skills via pull request."
- **Our assessment**: Domain knowledge distributed as skills (SKILL.md) contributed by device vendors. Consistent with the skills ecosystem trend seen elsewhere in the corpus.

### Claim 9: Calibration effort should scale with task precision needs
- **Evidence**: Design guidance in prose.
- **Confidence**: anecdotal
- **Quote**: "calibration scales with the task: rely on camera-guided alignment for zero-setup tasks, place a printed ChArUco calibration sheet on the table to solve camera extrinsics, table tilt, latency, and joint offsets"
- **Our assessment**: Tiered verification cost: cheap checks by default, heavier oracles when precision demands. Analogous to choosing test depth by risk.

## Concrete Artifacts

Example prompts quoted from the post (Google Developers Blog, Dec. 18, 2026):

```
Pick up the blue box and place it in the packing zone
save that workflow as a standalone Python script
Run system identification on my I2RT YAM arm
Design a support-free holiday ball track with a pop-up Star-Tree flag, and test it with my SO-101 in MuJoCo.
Watch this test clip: the ball bounces out of the finish gate. Remove the front arch, deepen the catch pocket, and re-verify in MuJoCo.
```

Vendor-reported metrics (all Google-measured; see Claims 2, 3, 6, 7): up to 55% faster / up to 58% fewer tokens (one task); up to 51% lower reprojection error; up to 24% lower held-out joint tracking error; 12/12 vs 0/12 physics passes; 71% to 100% pass rate, -71% wall time, -76% output tokens.

## Cross-References

- **Corroborates**: None directly. Loosely adjacent to `blog-google-antigravity-local-ai-models.md` (Claim 8: adversarial local verification of patches), as both gate agent output on an independent check rather than the agent's own judgement.
- **Contradicts**: None found.
- **Extends**: `blog-google-conductor-plugin-antigravity.md` (Claim 1: plugins packaging skills, rules, MCP servers and hooks) - this post shows domain-specific plugins on the same Antigravity plugin mechanism, delivered via a "Robotics & Hardware Engineering shelf".
- **Novel**: Simulation-as-oracle for agent-generated physical artifacts (CAD plus control co-verified in MuJoCo); using system identification to align the oracle with reality. `blog-thebatch-nvidia-chip-design-robotics.md` (Claim 8, verification as the longest stage in chip design) is a conceptual neighbour but covers a different domain and is not corroborating evidence.

## Guide Impact

- **guide/verification.md**: Optional short example: when output can be checked by a simulator or physical measurement, make that check a gate (design passes the sim before printing) and calibrate the oracle against reality. Cite as vendor-reported illustration only, not as evidence of effect size.
- **guide/interactive-sessions.md**: Optional example of promoting an interactive session into a standalone script ("save that workflow as a standalone Python script"). No effect-size evidence.
- No change recommended to any guide claim based on the metrics; they are single-task, vendor-measured and not independently verifiable.

## Extraction Notes

- Read the full article text from the raw HTML (WebFetch only provided a summary, so quotes were taken from the raw page text). Quotes retain the source's typography; inner double quotes in Claim 1 are as in the source.
- Videos and charts were not viewable; the chart captions are the only evidence for the "21-task" benchmark detail.
- Triage rated novelty low; the note is deliberately short and flags evidence quality as the main caveat. No contradiction issue was filed.
