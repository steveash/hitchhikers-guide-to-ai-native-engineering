---
source_url: https://claude.com/resources/articles/claude-duet-safety-privacy-and-security
source_type: blog-post
title: "Claude Duet Safety, Privacy, and Security"
author: Anthropic (Claude Resources; Product updates)
date_published: 2026-10-23
date_extracted: 2026-12-06
last_checked: 2026-12-06
status: current
confidence_overall: emerging
issue: "#4315"
---

# Claude Duet Safety, Privacy, and Security

> Anthropic describes the control architecture of a cloud-hosted, always-on personal agent in research preview: out-of-model approval gates and classifiers, credentials that never enter the model or agent machine, and a fixed-command isolated browser. It is vendor intent. It publishes no metrics.

## Source Context

- **Type**: blog-post (vendor product/safety description, 12 min read)
- **Author credibility**: Anthropic, which builds the model, Claude Code auto mode, and Managed Agents. It is a first-party account of its own design, not independent verification.
- **Scope**: Approval gating, a sensitive-information outbound classifier, visibility/memory, credential and browser isolation, agent self-identification, and a summary of testing. It does NOT publish false-positive/negative rates, eval results, incident or failure cases, or the classifier's rules. Several pieces are marked as future ("Soon you will also be able to sign in with 1Password").

## Extracted Claims

### Claim 1: Approval must show action, destination, content and every recipient, and be requested at a calibrated cadence
- **Evidence**: Design description only; no approval-rate data.
- **Confidence**: emerging
- **Quote**: "it shows you the action, the destination, and the content, including every recipient. It then waits for you to approve the action."
- **Our assessment**: Concrete, reusable spec for an approval card for irreversible/outbound actions (send, pay, delete). The authors name approval fatigue as a "serious issue" but give no calibration numbers.

### Claim 2: An automated intent check runs outside the working model so injected page content cannot influence it
- **Evidence**: Architectural assertion; built on Claude Code's auto mode classifier "and extended for Claude Duet". Figure 1 caption says the approval card and separate check "sit outside the model".
- **Confidence**: emerging
- **Quote**: "The check runs outside the model doing the work so instructions hidden in a page cannot affect the outcome."
- **Our assessment**: Plausible and consistent with the guide's two-layer view. The page does not say what the check sees (full transcript or only the action), which is the question that matters for bypass analysis (see the auto-mode bypass note below).

### Claim 3: Some actions are hard-blocked even with approval, and some cannot be covered by "don't ask again"
- **Evidence**: Listed examples only.
- **Confidence**: emerging
- **Quote**: "Some actions stay off-limits even with your approval, like trading securities, banking actions such as moving money between accounts, and accessing someone else's account."
- **Our assessment**: A three-tier model (always blocked / always ask / allow-rule-eligible) is a useful pattern. Note the asymmetry: user consent does not unlock the top tier.

### Claim 4: Standing approvals are withheld for a class of high-consequence steps
- **Evidence**: Examples given; routines running unattended get the same safeguards.
- **Confidence**: emerging
- **Quote**: "Some other steps aren’t covered by a \"don't ask me again\" rule, however often you have approved them, like paying or sending money, deleting an order, or creating an account."
- **Our assessment**: Directly relevant to allowlist-style permission advice: some actions should be non-allowlistable no matter the approval history.

### Claim 5: Purchases use scoped one-time cards, so the agent and merchant never see the real card
- **Evidence**: Design description (Link from Stripe).
- **Confidence**: emerging
- **Quote**: "For purchases, Claude Duet pays with a one-time card from a wallet like Link from Stripe, limited to that merchant and amount."
- **Our assessment**: Good example of bounding blast radius with a capability-limited credential rather than relying on judgment.

### Claim 6: An outbound sensitive-information classifier, separate from the main model, checks every message before it is sent, with two tiers
- **Evidence**: Design description; no accuracy data. The authors concede it will err.
- **Confidence**: emerging
- **Quote**: "we built a new safety classifier that runs separately from the main model and checks whether each message Claude Duet is about to send contains potentially sensitive information."
- **Our assessment**: Novel to the corpus: an egress-content (DLP-style) classifier distinct from the action classifier. Tiers: "Never share" (credentials, full card/bank numbers, government IDs, even if the user asks) and "Needs consent to share" (health, finances). Own-request counts as consent.

### Claim 7: Classifier misses and false flags are expected, so it is layered under human approval
- **Evidence**: Authors' own admission.
- **Confidence**: settled (as an admission), emerging (as a design principle)
- **Quote**: "Claude Duet is still in research preview and these safeguards will occasionally miss something or flag a harmless message."
- **Our assessment**: Honest, but with no rates it is unfalsifiable. When blocked the agent may rewrite the message without the sensitive part and resubmit for approval, a useful recovery path.

### Claim 8: Credentials never enter the agent machine; a placeholder is substituted by a proxy outside it
- **Evidence**: References the Managed Agents design; same pattern as existing notes.
- **Confidence**: emerging
- **Quote**: "A placeholder for the credential sits there instead and a proxy outside that machine puts in the real value only as a request is made."
- **Our assessment**: Corroborates (does not newly establish) the credential-injecting-proxy pattern.

### Claim 9: Passwords are entered into an app form encrypted with a single-use key that only the browser VM holds
- **Evidence**: Design description; Figure 4 caption.
- **Confidence**: emerging
- **Quote**: "The form encrypts it with a single-use key that exists only on our secure cloud browser machine, for that one single use."
- **Our assessment**: Novel mechanism for the human-in-the-loop secret path (model sees neither password nor ciphertext semantics). Vendor-asserted; the external pen-test of the sign-in form is still running, so it is unverified.

### Claim 10: Credential isolation changes the phishing surface: the agent cannot leak what it lacks, but the sign-in form becomes a target
- **Evidence**: Reasoning, plus the mitigation of showing the form only inside the app.
- **Confidence**: emerging
- **Quote**: "Claude Duet doesn’t hold credentials for you so it can’t be phished for a password, and no hidden instruction can make it reveal a secret it doesn’t have."
- **Our assessment**: Sound and notable: isolation moves risk to the human-facing channel. They tell users the form never arrives by "a link, a text message, an email, or a website other than claude.ai".

### Claim 11: The browser runs in its own VM and the agent drives it only through a fixed command set; page text and downloads still return
- **Evidence**: Architecture description; Figure 3.
- **Confidence**: emerging
- **Quote**: "The agent drives the browser only through a fixed set of commands: open this page, click here, type this."
- **Our assessment**: A narrow command surface is a strong pattern. The authors candidly note the residual channel: "What does come back is the page's text and downloads, because the agent has to read them to do its job", which is why prompt injection is still handled by other layers.

### Claim 12: Uploads through the browser get the same sensitive-information check as messages
- **Evidence**: One sentence.
- **Confidence**: emerging
- **Quote**: "Files it uploads through the browser get the same sensitive-information check as its messages."
- **Our assessment**: Egress controls must cover every exit channel, not just messages. Small but useful.

### Claim 13: The agent identifies itself to websites, and some large sites opted out
- **Evidence**: Stated practice: distinct User-Agent header, published public IPs, pre-launch outreach.
- **Confidence**: emerging
- **Quote**: "Today, requests that its web browser sends include a distinct User-Agent header, and we publish the public IP addresses it browses from, so sites can recognize it and decide how to treat it."
- **Our assessment**: Agent transparency to third parties is a control category absent from most coding-agent guidance.

### Claim 14: Testing used three-variant routine evals, shadow traffic, red teams, and an external pen-test, but results are not reported
- **Evidence**: Process description only.
- **Confidence**: anecdotal (no outcomes)
- **Quote**: "Our Safeguards team built evaluations from routine-shaped tasks, each in three variants: an innocent version, one with injected instructions, and one that tempts the agent to do more than it was asked."
- **Our assessment**: The innocent / injected / over-reach triple is a reusable eval design. There are no pass rates, so the section cannot be cited as evidence of safety.

### Claim 15: Disconnecting an app stops new access but not what the agent already learned; memory persists until reset
- **Evidence**: Behaviour description.
- **Confidence**: emerging
- **Quote**: "Disconnecting an app stops new access from that moment, but what Claude Duet already learned from it stays until you reset its memory, which you can do anytime from the app’s settings."
- **Our assessment**: Revocation does not purge derived memory, a data-lifecycle gap that agent-memory designs should address explicitly.

## Concrete Artifacts

No code or configs. Described control architecture (source text, Figures 1-4 are captions only; images not extractable):

```
Control layers described (Anthropic, Oct 23 2026):
1. Approval card (outside model): action + destination + content + all recipients
2. Intent-check classifier (outside model; derived from Claude Code auto mode)
3. Outbound sensitive-info classifier (outside model): Never share / Needs consent
4. Hard-blocked even with approval: trading securities, moving money between accounts, accessing someone else's account
5. Never "don't ask again"-eligible: paying/sending money, deleting an order, creating an account
6. Credentials: one-time scoped card; single-use-key encrypted password to browser VM; placeholder token + proxy outside agent machine
7. Browser: dedicated VM, fixed command set, cookies/site code stay on VM
8. Disclosure: distinct User-Agent, published IPs, site opt-out
```

Figure 1 caption (verbatim): "Figure 1. Approval flow: the approval card and the separate check sit outside the model, so nothing the agent reads can answer the card."

## Cross-References

- **Corroborates**: `blog-anthropic-building-always-on-agents.md` Claim 11 (credential-injecting proxy outside the agent environment) and Claim 12 (auto-mode classifier review with user review kept for the most important decisions); `blog-anthropic-self-hosted-claude-managed-agents.md` Claim 6 (brain/hands split) and Claim 7 (credentials stay out of the sandbox via an outside proxy); `blog-anthropic-enterprise-guide-securing-coding-agents.md` Claim 2 (probabilistic judgment layer plus deterministic fixed-boundary layer) and Claim 8 (human approval for irreversible actions).
- **Contradicts**: None found. No contradiction issue filed.
- **Extends**: `blog-anthropic-enterprise-guide-securing-coding-agents.md` Claim 12 (an allowlist cannot tell your account from an attacker's): Duet adds an egress content classifier and upload checks aimed at that gap, though with no measured efficacy. `blog-anthropic-claude-code-auto-mode.md` and `blog-anthropic-auto-mode-production-case-studies.md`: extends the auto-mode classifier to non-coding actions (messages, payments, accounts). `blog-simonwillison-breaking-auto-mode.md` is relevant background for bypass questions on out-of-model classifiers.
- **Novel**: (a) a separate outbound sensitive-information classifier with Never-share / Needs-consent tiers; (b) non-allowlistable action classes; (c) single-use-key encrypted password path to a browser VM; (d) fixed-command browser with no cookie-read command; (e) agent self-identification via User-Agent and published IPs with site opt-out; (f) the innocent/injected/over-reach eval triple; (g) revocation not purging memory.

## Guide Impact

- **Chapter 06**: Add a consumer/personal-agent pattern section citing this note: out-of-model approval and classifiers, tiered action permissions (hard-blocked / never-allowlistable / allowlistable), egress content classification across messages and uploads, and the phishing-surface shift when credentials are isolated. Label it vendor-asserted with no published efficacy.
- **Chapter 02**: Cite as a harness-level example that the approval gate and classifier live outside the model, alongside the always-on and Managed Agents notes. Optionally add the fixed-command-surface idea for browser tools.
- **Evals chapter (if present)**: Mention the innocent/injected/over-reach triple as a design for agent safety evals.
- **Caveat for Smith**: Do not cite this for effectiveness claims; it states none.

## Extraction Notes

- Read the full article (fetched raw HTML, converted to text); quotes were copied from that text. Figures are images; only captions were available.
- The article links to the 2025 trustworthy-agents framework, the "no single defense" post, the browser-use research and Managed Agents design; these were not followed since the source note scope is this page. Existing notes cover Managed Agents.
- The page publishes no metrics, false-positive/negative rates, or failure cases, as the Prospector anticipated. Confidence is therefore capped at emerging.
- Cross-reference claim numbers were verified against the headings in the cited notes.
