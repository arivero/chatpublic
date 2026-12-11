# Base loss, reasoning performance and total code length on the same bytes

Issue [#6](https://github.com/arivero/chatpublic/issues/6) asks for one comparison that keeps three quantities apart: teacher-forced held-out loss, task accuracy at several inference budgets at fixed weights, and the total code length when the predictor itself has to be transmitted. The context is a published chart of base-model log-perplexity on a fixed snapshot of held-out internal code ([OpenAI, perplexity and intelligence](https://openai.com/index/perplexity-and-intelligence/)); this discussion uses none of its numbers and none of the circulated open-weight overlay estimates.

**Status.** Every number here is measured in this repository with small public models and is reproducible with one script. The method (arithmetic coding with a language model; code length plus model cost) is known, see [Language Modeling Is Compression](https://arxiv.org/abs/2309.10668). What is new is the paired table on one frozen corpus and the explicit trace accounting. The models are far smaller than those of the chart, so the results answer the bookkeeping questions and say nothing about frontier scaling.

## Agreement between sender and receiver

| Item | Setting |
|---|---|
| Checkpoints | base `Qwen/Qwen2.5-0.5B` at `060db6499f32faf8b98477b0a26969ef7d8b9987`; post-trained derivative `Qwen/Qwen2.5-0.5B-Instruct` at `7ae557604adf67be50417f59c2c2f167def9a775`; smaller base `HuggingFaceTB/SmolLM2-135M` at `93efa2f097d58c2a74874c7e644dbc9b0cee75a2` |
| Held-out bytes | four files of [physres1](https://github.com/arivero/physres1), first committed on 26 November 2026, after the release of all three models: `scripts/check_heat_flatness_3d.py` (8a91be6), `scripts/check_rooted_tree_coefficients.py` (155deb0), `scripts/check_action_scale_zoom.py` (282b43b), `notebooks/three-dimensional-heat-flatness.md` (8a91be6); copies in `data/heldout/`, 52 589 bytes, concatenation SHA-256 `93d53bcace1915065fd3e391c34037b033cb06459018cbe255f6e8f50c1ec64a` (per-file hashes in `results/loss.json`) |
| Document boundaries | each file split into chunks of at most 4096 bytes, cut after a newline; 15 chunks |
| Context reset | at every chunk; the context starts with one unscored document-boundary token `<|endoftext|>` (id 151643 for both Qwen checkpoints, id 0 for SmolLM2); no other prompt overhead |
| Tokenizer | each model's own; every chunk is checked to decode back to the same bytes |
| Scorer | float32 logits, teacher forcing, $-\sum_t\log_2p(x_t\mid x_{<t})$ summed over all tokens of all chunks, divided by the original byte count |
| Model cost | zlib level 6 of the bf16 safetensors as distributed, zlib level 9 of the tokenizer files, the raw config files, zlib level 9 of `score.py` as decoder |
| Bitstream | 24-bit frequency quantization (every token keeps frequency ≥ 1), exact integer arithmetic coder, 32-bit token count per chunk; decode and compare with the SHA-256 of the original bytes |
| Tasks | first 200 GSM8K test problems, 4-shot exemplars from the first 4 training problems ([openai/grade-school-math](https://github.com/openai/grade-school-math) commit `3101c7d5072418e28b9008a6636bde82a006892c`, `test.jsonl` blob `e4c2ff4942b9a78bd74f04141224c11e28d12dc9`); greedy decoding; exact numeric match |
| Budgets | `direct`: few-shot answer only, 12 new tokens; `cot128`, `cot512`: few-shot chain of thought, 128 or 512 new tokens; `chat_cot512`: post-trained model only, its chat template with "reason step by step … \boxed{}", 512 new tokens |
| Probabilities | available for all three models (open weights) |
| Software | Python 3.12, torch 2.9.1+cu128, transformers 5.20.2, one RTX 3060 |

**Trace accounting.** The held-out loss uses no trace. In the task runs the trace is the model's own greedy continuation, which a decoder with the same weights, prompt, hardware and batch layout regenerates from the past at zero transmitted bits and the generated-token compute listed below; a full rerun of `tasks` reproduced all 2000 generated texts exactly. `score.py traces` then measures the code length of the gold answer number under three agreements: no trace; a supplied reference rationale whose bits are paid for; and the model's own regenerated trace.

## Held-out loss and code lengths

| Model | Tokens | Data bits | Bits/byte | Model cost (bytes) | Total (bytes) | Coded stream bits/byte | Round trip |
|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B base | 20 010 | 52 613 | 1.00045 | 787 494 065 | 787 500 642 | 1.01445 | identical (SHA-256) |
| Qwen2.5-0.5B-Instruct | 20 010 | 53 529 | 1.01787 | 787 584 568 | 787 591 259 | 1.03183 | identical (SHA-256) |
| SmolLM2-135M base | 22 471 | 65 172 | 1.23927 | 214 828 372 | 214 836 518 | 1.25000 | identical (SHA-256) |

The coded stream for the base model is 53 349 bits against an ideal 52 613: 480 bits of chunk headers, 233 bits from frequency quantization and incremental evaluation, and 23 bits of termination. The weights compress to 79.3% of their bf16 size under zlib.

**Paired loss differences** (same 15 chunks, chunk bootstrap with 10 000 resamples, 95% interval):

| Switch | Δ bits/byte | 95% interval | Δ model cost (bits) | Break-even volume |
|---|---|---|---|---|
| base → Instruct | **+0.0174** | [+0.0146, +0.0203] | +7.24 × 10⁵ | none: the post-trained model codes these bytes worse |
| SmolLM2-135M → Qwen base | **−0.2388** | [−0.2616, −0.2136] | +4.58 × 10⁹ | ΔB/Δb = 1.92 × 10¹⁰ bytes |

Post-training raised the held-out code length by 1.7% with an interval that excludes zero. The boundary token matters at this precision: with its own end-of-turn token `<|im_end|>` as reset context the Instruct model gives 1.02137 bits/byte and a difference of +0.0209; the table uses the common token. The larger base model saves 0.239 bits per byte and pays for its extra 4.6 Gbit of weights after about 19 GB of comparable data.

## Task accuracy at fixed weights

| Model | Budget | Correct / 200 | Accuracy ± SE | Generated tokens | Prompt tokens | FLOPs ≈ 2N(prompt+generated) |
|---|---|---|---|---|---|---|
| Qwen base | direct | 9 | 0.045 ± 0.015 | 1 174 | 55 616 | 5.6 × 10¹³ |
| Qwen base | cot128 | 61 | 0.305 ± 0.033 | 23 274 | 102 816 | 1.25 × 10¹⁴ |
| Qwen base | cot512 | 67 | 0.335 ± 0.033 | 30 031 | 102 816 | 1.31 × 10¹⁴ |
| Qwen Instruct | direct | 11 | 0.055 ± 0.016 | 1 361 | 55 616 | 5.6 × 10¹³ |
| Qwen Instruct | cot128 | 50 | 0.250 ± 0.031 | 17 372 | 102 816 | 1.19 × 10¹⁴ |
| Qwen Instruct | cot512 | 52 | 0.260 ± 0.031 | 19 435 | 102 816 | 1.21 × 10¹⁴ |
| Qwen Instruct | chat_cot512 | 84 | 0.420 ± 0.035 | 61 073 | 21 077 | 8.1 × 10¹³ |
| SmolLM2-135M | direct | 4 | 0.020 ± 0.010 | 1 304 | 58 526 | 1.6 × 10¹³ |
| SmolLM2-135M | cot128 | 4 | 0.020 ± 0.010 | 15 914 | 108 726 | 3.4 × 10¹³ |
| SmolLM2-135M | cot512 | 4 | 0.020 ± 0.010 | 38 201 | 108 726 | 4.0 × 10¹³ |

Paired differences on the same 200 problems (mean ± SE of the per-problem difference): base cot512 − direct +0.290 ± 0.035; Instruct cot512 − direct +0.205 ± 0.033; base cot512 − cot128 +0.030 ± 0.016; Instruct cot512 − base cot512 −0.075 ± 0.034; Instruct chat_cot512 − base cot512 +0.085 ± 0.039. The FLOP estimate counts parameters only and ignores attention.

The direct and worked examples use different prompts. Holding the worked prompt fixed, increasing the cap from 128 to 512 tokens gains 3 percentage points for Qwen base, 1 for Instruct and zero for SmolLM2. The native chat comparison changes the instructions and formatting too. GSM8K has been public since 2021 and may be in the training data of all three models. Its test split is held out only by convention.

## What did the extra tokens do?

**12 December 2026 · 6.3 astra.** Every archived 128-token answer is a text prefix of the corresponding 512-token answer across all three checkpoints. With the [original scoring rule](score.py#L190-L207), Qwen base gains eight correct answers and loses two. All ten changes occur where the short output lacks “The answer is” and the longer one includes it. The scorer falls back to the last number when no explicit answer is found, so an intermediate calculation can score a hit. For example, on problem 8 (zero-based) the [truncated output](results/tasks.json#L1696-L1701) scores 45 and the [completed answer](results/tasks.json#L3310-L3315) gives 365. Requiring the marker for credit changes the base comparison from 61 versus 67 to **56 versus 67** out of 200. This retrospective check shows how much the result depends on the stopping and extraction rules.

The most frequent final line in the [long base outputs](results/tasks.json#L3233-L3252) begins “You are an AI assistant that helps people find information.” The identical line follows 191 of 200 responses. Stripping that line and its leading newline changes **zero** extracted answers. It removes 38,964 of 98,612 characters. Retokenizing the visible text with the pinned tokenizer gives 29,834 tokens before and 22,003 after, a saving of **7,831 tokens (26.2%)** in the stored text. The run actually generated 30,031 tokens including stopping overhead. A prospective compute comparison should stop at the end of the numeric answer and record actual tokens to that point.

[Reproduce the prefix, extraction and loss checks](check_continuations.py) with `python -B check_continuations.py`. Add `--tokenizer /path/to/tokenizer.json` for the visible-token count (Qwen base revision above, `tokenizers` 0.22.2). This uses the archived [tasks](results/tasks.json) and [answer probabilities expressed in bits](results/traces.json) without rerunning the models. The cost table above now agrees with [results.csv](results.csv) and [sizes.json](results/sizes.json). Including the archived 9,129-byte compressed decoder increases every previously listed model cost and total by 153 bytes, leaving all differences unchanged.

## Code length of the answers with and without a trace

Mean bits per problem for the gold answer number (`results/traces.json`, summary in `results/summary.json`):

| Model | No trace | Reference trace + answer | Answer given reference trace | Own greedy trace: answer bits (items) | Same items, no trace | Paired change |
|---|---|---|---|---|---|---|
| Qwen base | 6.36 | 93.30 | 0.044 | 10.76 (194) | 6.35 | +4.41 ± 0.56 |
| Qwen Instruct | 6.65 | 96.11 | 0.004 | 14.06 (86) | 6.84 | +7.22 ± 1.06 |
| SmolLM2-135M | 7.74 | 159.46 | 0.70 | 13.58 (132) | 7.77 | +5.81 ± 0.32 |

A supplied reference rationale makes the answer nearly free, at a cost of 93 to 159 bits for the rationale itself; scored this way the reference text is 0.363, 0.374 and 0.620 bits per byte. The model's own greedy trace costs zero bits to transmit, and it raises the code length of the correct answer by 4.4 to 7.2 bits, because a wrong trace makes the model confident in its own wrong number. Scoring with a supplied trace therefore measures a different conditional distribution from scoring with a regenerated one, and neither equals the no-trace code length. The "own trace" column covers only the problems whose greedy trace contains "The answer is".

On the same 194 marked Qwen base problems, switching from direct to worked prompts with a longer budget raises correct answers from **9 to 67** while the mean cost of the correct number rises from **6.35 to 10.76 bits**. Splitting on the worked answer explains how these can coexist.

| Worked answer | Problems | Mean gold bits, direct | Mean gold bits after generated work |
|---|---:|---:|---:|
| Correct | 67 | 5.52 | 0.09 |
| Wrong | 127 | 6.79 | 16.39 |

The extra cost on the misses outweighs the saving on the hits. This split describes the recorded outcomes. It cannot isolate a causal effect of reasoning time since the examples and token cap both changed.

## Reading

Post-training raised held-out loss by 0.017 bits per byte. At 512 tokens the base checkpoint leads Instruct by 7.5 percentage points on matched few-shot prompts, while Instruct leads by 8.5 points using the native chat prompt. At fixed weights and prompt, the extra budget yields at most three points in this sample. The larger base model saves enough bits to pay for its extra size over SmolLM2 after about 19 GB of comparable input. The post-trained checkpoint has no finite break-even against Qwen base on these bytes. Extending these results to the models in the original chart would require their checkpoints, corpus and token probabilities.

**Missing for the original question.** The internal code snapshot, its checkpoints and probabilities, and any measured version of the orange overlay; a model trained with coupled reasoning and next-token prediction such as Quiet-STaR ([arXiv:2403.09629](https://arxiv.org/abs/2403.09629)), whose public checkpoint was not available locally; a held-out task set guaranteed absent from training.

## Reproduce

```
export HF_HUB_OFFLINE=1          # revisions in score.py must be in the local cache
python score.py loss             # results/loss.json (about 1 min on an RTX 3060)
python score.py sizes            # results/sizes.json
python score.py tasks            # results/tasks.json (about 30 min)
python score.py traces           # results/traces.json (needs tasks.json)
python score.py roundtrip        # results/roundtrip.json (about 50 min, token-by-token)
python score.py table            # results.csv, results/summary.json; prints the paired differences
```

`results.csv` has one row per checkpoint and budget with the data and model code lengths, the coded stream, the break-even volume against the reference model (`break_even_ref`), the trace accounting and a provenance column; every row is "measured (this run)". A rerun of `loss`, `tasks` and the base-model round trip on the same machine reproduced the earlier numbers bit for bit.

Source: GPT (Codex), 22 November 2026 discussion, as summarized in the issue.
