---
source_url: https://developers.googleblog.com/thinking-less-answering-faster-rl-fine-tuning-gemma-4-for-bigquery-conversational-analytics-with-tunix-on-tpus/
source_type: blog-post
title: "Thinking Less, Answering Faster: RL Fine-Tuning Gemma 4 for BigQuery Conversational Analytics with Tunix on TPUs"
author: "Sravan Bodapati, Shashwat Singh Jamwal, Ganesh Kumar Gella, Tianshu Bao, Weiren Yu, Shadi Noghabi (Google)"
date_published: 2026-12-18
date_extracted: 2026-12-20
last_checked: 2026-12-20
status: current
confidence_overall: emerging
issue: "#5781"
---

# Thinking Less, Answering Faster: RL Fine-Tuning Gemma 4 for BigQuery Conversational Analytics with Tunix on TPUs

> A vendor-reported RL recipe that cuts thinking tokens ~44% and wasted tool-loop turns ~75% in a multi-turn text-to-SQL agent, hinging on a two-pool trajectory reward because a naive "correctness minus length" reward trades accuracy for brevity.

## Source Context

- **Type**: blog-post (Google Developers Blog, engineering write-up with pseudocode, tables and training curves)
- **Author credibility**: Six Google engineers/PMs from the BigQuery and Tunix teams. First-party vendor content that promotes Tunix and TPUs. Metrics are self-reported. The article says a Gemini judge scored the rubric metrics, and that paired significance tests (p < 0.05) were run.
- **Scope**: Model post-training (GRPO with LoRA on Gemma 4 31B) for a tool-using SQL agent. The "open proxy workload" is 408 tasks over 135 local SQLite databases, 102 steps, TPU v6e. The production BigQuery stack is not shown ("select optimizations slated for our proprietary stack"), and the code is not yet released. It does not cover day-to-day harness use. Relevance to the guide is cost/efficiency economics, reward and eval design, and tool-loop behavior.

## Extracted Claims

### Claim 1: Naive "correctness minus length" rewards backfire; efficiency RL needs reward design
- **Evidence**: Authors' account after "20+ iterations of reward shaping and curriculum design". No ablation numbers for the naive reward are shown.
- **Confidence**: anecdotal
- **Quote**: "A naive "correctness minus length" reward doesn't hold up. Correctness and token counts live on different scales, and once the length term dominates, the model will trade correct answers for short ones."
- **Our assessment**: Plausible, and consistent with the general reward-hacking pattern. The failure is asserted, not measured. Useful as a design warning, not as a quantified result.

### Claim 2: Splitting each GRPO group into a correct pool and a wrong pool, with the pools ordered, prevents gaming efficiency
- **Evidence**: `score_group` pseudocode. The pool C gate is `r.is_correct and r.delivered and r.has_data_ref`. Pool C is z-scored on overhead tokens. Pool W gets partial credit.
- **Confidence**: emerging
- **Quote**: "Reward weights keep the lowest Pool C score above the highest Pool W score so the model cannot game efficiency by answering quickly and wrongly."
- **Our assessment**: This is the central transferable idea: efficiency only competes among outcomes that pass a verifiable correctness gate. The gate includes grounding, meaning the answer must cite a returned result table. The weights are not published, so the claim is not independently checkable.

### Claim 3: The reward scores the whole trajectory, combining answer grounding in returned data with thinking-token and tool-call costs
- **Evidence**: Task description, plus the overhead definition: "latency-equivalent token overhead (thinking, tool calls, answer text, and wasted SQL round-trip fees)".
- **Confidence**: emerging
- **Quote**: "Our reward function scores the entire trajectory—combining how well the final answer is grounded in the returned data with the thinking tokens and tool calls spent getting there."
- **Our assessment**: Pricing tool calls and tokens on one latency-equivalent scale is a neat cost-per-task framing. It echoes the cost-per-successful-task metric in the existing Google routing note.

### Claim 4: Thinking tokens fell 44.4% on average, with matched accuracy or better (vendor-reported)
- **Evidence**: Table 1 on two suites: 1,534-example BIRD-dev and a 462-example held-out BigQuery Analytics set. Same agent harness for base and RLFT, step-100 checkpoint. Single run, pass@1 at temperature 1.0.
- **Confidence**: emerging
- **Quote**: "Cut mean thinking tokens by 44.4% across both benchmarks (46.9% on BIRD-dev and 42.0% on our BigQuery Analytics evaluation set), which can lower decode overhead and serving cost."
- **Our assessment**: The result is credible as a direction. Caveats: the base is an untuned model with verbose thinking, the "best validation checkpoint" was chosen, the BigQuery set is internal, and the judge is a Gemini model. The article says BIRD-dev EX and BigQuery Trustworthiness were "statistically on par", so accuracy was held, not clearly improved, on those.

### Claim 5: Wasted non-tool LLM turns fell 75.4% and single-SQL solve rate rose from 46.2% to 50.2%
- **Evidence**: Per-benchmark: 84.9% (BIRD-dev) and 65.8% (BigQuery Analytics) fewer non-tool turns. Average LLM calls fell only 3.9% (2.21 to 2.13 per conversation).
- **Confidence**: emerging
- **Quote**: "Cut wasted non-tool LLM turns by 75.4% on average (84.9% on BIRD-dev and 65.8% on BigQuery Analytics), lowered average LLM calls by 3.9% (2.21 to 2.13 per conversation), and raised Single-SQL Solve Rate (exact result match on the first SQL query) by +3.9 percentage points (46.2% to 50.2%)."
- **Our assessment**: The 75.4% figure is large in relative terms but applies to a rare event class. Total LLM calls fell just 3.9%, so the headline overstates the loop-level saving. Read both numbers together. The article's per-benchmark call figures (2.13 to 2.07 and 2.29 to 2.18) differ slightly from the summary pair (2.21 to 2.13), which is probably an averaging artifact.

### Claim 6: Matched-hardware latency dropped 26.4% and EX rose 2.48pp on BIRD-dev, with caveats on production transfer
- **Evidence**: 21.2 to 15.6 min at 48-way concurrency on 1,534 local-SQLite examples. Live BigQuery was omitted "due to load variance".
- **Confidence**: emerging
- **Quote**: "While token savings can directly reduce serving cost, treat these latency numbers as a decode-bound reference—production wall-clock gains will vary with hardware, concurrency, schema prompt length, and live BigQuery execution time."
- **Our assessment**: Honest hedging by the authors. Latency is measured on a GPU proxy and excludes real query execution, so it does not demonstrate production gains.

### Claim 7: Recovery-safe pricing: reward single-shot accuracy without punishing genuine self-correction, and penalize zero-thinking collapse
- **Evidence**: Described reward rules. Part of the thinking cost is waived on a first SQL turn only if it errors or returns empty. Retries and redundant follow-ups get escalating penalties. Turns with fewer than 15 thinking tokens are penalized.
- **Confidence**: emerging
- **Quote**: "SQL turns that skip reasoning (under 15 thinking tokens) are also penalized and ranked below correct siblings that reasoned, preventing collapse to zero thinking."
- **Our assessment**: Notable because the failure mode is two-sided: too verbose and too terse. A floor on reasoning matters as much as a ceiling. No ablation is given for the floor.

### Claim 8: Wrong-pool shaping prevents thinking collapse
- **Evidence**: Pool W design: partial credit for format, execution and SQL similarity, with penalties for extra SQL calls (up to three) and thinking past 200 tokens.
- **Confidence**: anecdotal
- **Quote**: "Pool W (partial shaping to prevent thinking collapse): Gives partial credit for valid formatting, running SQL, and SQL similarity when delivered, while penalizing extra SQL calls (after the first, up to three) and thinking past 200 tokens."
- **Our assessment**: Intuitive, but there is no counterfactual run without Pool W shaping, so the "prevents" claim is design intent.

### Claim 9: RL is chosen over SFT because SFT only imitates static traces and cannot teach brevity-versus-correctness trade-offs in live tool loops
- **Evidence**: Argument only. No SFT baseline is reported.
- **Confidence**: anecdotal
- **Quote**: "Unlike SFT—which can only imitate static demonstration traces and can't teach how to balance brevity against correctness across live tool loops—RL directly optimizes the full multi-turn trajectory against verifiable SQL execution outcomes, error recovery, and latency-equivalent thinking-token and tool-call costs."
- **Our assessment**: Reasonable, but untested here. The strong word "can't" is an assertion with no comparison.

### Claim 10: Disaggregated rollout, trainer and CPU orchestrator, with LoRA-only training, avoids idle TPUs and a second 31B reference copy
- **Evidence**: Architecture description: three GKE JobSets, asynchronous SQL execution on host CPU, adapter-only weight sync.
- **Confidence**: emerging
- **Quote**: "Because the trainer updates only the LoRA adapters, the KL reference is the base model with LoRA switched off (no second 31B copy in High Bandwidth Memory, HBM)."
- **Our assessment**: The infrastructure content is incremental to the existing Tunix throughput note. The LoRA-off-as-reference trick is a concrete, cheap memory saver.

### Claim 11: Training stayed on-policy and bounded across 102 steps
- **Evidence**: Figures 1 and 2. Per-token |Δ log p| between 0.0081 and 0.0130 nats, correlation r ≥ 0.9966 every step, KL below 0.023 nats, median gradient norm 0.95 against a 1.0 clip.
- **Confidence**: emerging
- **Quote**: "Across all 102 steps, mean per-token |Δ log p| stayed bounded between 0.0081 and 0.0130 nats, staying flat throughout, with token-probability correlation r ≥ 0.9966 on every step (Figure 2)."
- **Our assessment**: Good diagnostic hygiene for disaggregated RL, worth borrowing as a checklist. These are single-run curves with no seeds.

### Claim 12: Training-time behavior shifted toward fewer, first-try tool calls without losing SQL accuracy
- **Evidence**: Epoch 1 to Epoch 2: SQL calls per episode 1.69 to 1.42 (−15.5%), thinking tokens 668 to 469 (−29.8%), billed overhead 1,444 to 993 (−31.2%), rollout SQL correctness 81.9% to 82.8%.
- **Confidence**: emerging
- **Quote**: "Mean thinking tokens per episode dropped 29.8% from Epoch 1 to Epoch 2 (668 down to 469), and total billed overhead covering thinking tokens, tool calls, final answer tokens, and SQL retry fees dropped 31.2% (1,444 down to 993)."
- **Our assessment**: The training-set trend supports the eval numbers. The ~85% screened base pass rate means the curriculum was easy for the base model, so the generalization claim rests on the two held-out suites.

## Concrete Artifacts

Reward-scoring pseudocode, copied from the source (a simplified view of `score_group`). The constants (`W_CORRECT`, `E_CLIP` and similar) are not disclosed:

```python
def score_group(rollouts):
  """Scores the 8 rollouts sampled for one prompt; returns advantages."""
  valid = np.array([r.is_correct and r.delivered and r.has_data_ref for r in rollouts], dtype=bool)
  overhead = np.array([r.overhead_tokens for r in rollouts], dtype=float)
  mu = overhead[valid].mean() if valid.any() else None
  sigma = max(overhead[valid].std(), TOKEN_STD_FLOOR) if valid.any() else None
  scores = []
  for i, r in enumerate(rollouts):
    if valid[i]:
      efficiency = np.clip((mu - overhead[i]) / sigma, -E_CLIP, E_CLIP)
      s = (W_CORRECT + efficiency + W_CONTENT * r.content_score
           - NO_INSIGHT_PENALTY * (not r.has_insight and not r.empty_result)
           + ASSUMPTION_BONUS * (r.allow_assumption and r.has_assumption)
           + W_EFF_BONUS * np.clip(1 - overhead[i] / EFF_REF_TOKENS, 0, 1))
    else:
      think_cost = np.clip((r.thinking_tokens - WRONG_THINK_FREE_TOKENS) / WRONG_THINK_SPAN_TOKENS, 0, 1)
      s = (W_FORMAT * r.format_ratio + W_EXEC * r.exec_ratio
           + r.delivered * W_SIM * min(0.99, r.sql_similarity)
           - EXTRA_SQL_PENALTY * min(max(r.sql_calls - 1, 0), 3)
           - WRONG_THINK_PENALTY * think_cost)
    scores.append(s)
  scores = np.array(scores)
  # GRPO normalization: keeps near-identical groups from becoming large advantages.
  floor = 0.5 if valid.any() else 0.25
  return (scores - scores.mean()) / max(scores.std(), floor)
```

Training setup (source text, "The setup"): GRPO, 8 rollouts/prompt, β = 0.02, ε = 0.2, grad-norm clip 1.0, 102 steps (2 epochs, 64 rollouts/step), 6-bucket stratified curriculum, LoRA rank/alpha 64 (float32) on a bfloat16 base, LR 3e-5 with warmup, cosine decay to 1e-5, TP=4 for training, vLLM for rollouts, temperature 1.0. Data: 408 multi-turn SQL tasks over 135 local read-only SQLite databases.

Results table (the source's Table 1 did not survive text extraction; numbers below are from the prose):

| Metric | Base to RLFT |
|---|---|
| Thinking tokens (mean) | −46.9% BIRD-dev; −42.0% BigQuery Analytics; −44.4% avg |
| Non-tool LLM turns | −84.9% BIRD-dev; −65.8% BigQuery Analytics; −75.4% avg |
| Single-SQL Solve Rate | +3.8pp BIRD-dev; +4.1pp BigQuery Analytics |
| EX | 55.53% to 58.01% (+2.48pp macro) |
| Latency (BIRD-dev, 48-way) | 21.2 to 15.6 min (−26.4%) |
| Skipped-SQL conversations (BIRD-dev) | 20 to 7 (−65.0%) |

## Cross-References

- **Corroborates**: `blog-google-cost-per-task-classifier-routing.md`, Claim 5 ("If the cheap option does not reduce thinking, no router can save money") and Claim 11 (instrument thinking-token counts). Both treat thinking tokens as the primary controllable driver of agent cost. This source attacks the same cost from the training side.
- **Contradicts**: None filed. No existing note claims that length penalties work. Nothing here materially opposes an existing claim, so no contradiction issue was filed.
- **Extends**: `blog-google-tunix-multi-turn-agentic-rl-gemma4.md`: that note's Claim 10 admits that a single trajectory-level reward limits credit assignment. This source shows a more elaborate trajectory-level reward (pool gating, group-relative efficiency). It is still trajectory-level, so it does not solve per-turn credit assignment. `blog-google-tunix-agentic-rl-throughput.md`, Claims 1 to 5 (asynchronous rollouts and producer-consumer queues): the same disaggregated design is shown here in a concrete workload with the LoRA-only reference trick.
- **Novel**: Concrete reward pseudocode for efficiency-aware agent RL, a verifiable-outcome gate on efficiency scoring, a two-sided guard (penalties for too much thinking and for too little), recovery-safe retry pricing, and a quantified thinking-token reduction in a tool loop.

## Guide Impact

- **`guide/economics.md`**: Add this as evidence that thinking tokens in tool loops are a trainable cost lever, with the vendor-reported 44.4% reduction and the caveat of a proxy workload and a single run. Cite with the routing note's Claim 5. Note that call-count savings were modest (3.9%) next to thinking-token savings, so cost modeling should separate decode tokens from call count.
- **`guide/evals.md`**: Add the reward-design lesson: gate efficiency on verifiable correctness and grounding (the result must reference returned data), and floor reasoning as well as cap it. The same applies to eval metrics: report efficiency only conditional on correctness. Also use Single-SQL Solve Rate as a first-try accuracy metric.
- **`guide/harness.md`**: Low priority. Note that "non-tool LLM turns" and redundant retries are measurable harness-level waste signals worth instrumenting. Do not recommend the RL recipe itself to harness users.

## Extraction Notes

- Read the full article through a raw HTML to text conversion. The automated fetch summarizer refused verbatim reproduction. Quotes were copied from the converted text. Table 1 and the figures did not come through as text, so the table values here come from the prose and the table's metrics footnote.
- The article's own numbers differ slightly in places (LLM calls 2.21 to 2.13 in the summary versus per-benchmark pairs in the body). Both are recorded as published.
- No linked pages were followed: the Tunix repo, Kaggle and Hugging Face, and BigQuery docs are references, and the codebase is "soon" to be open-sourced, so it was not available.
- Published 2026-12-18, so the source is recent. Confidence is `emerging` (vendor-reported, single run, proxy workload).
