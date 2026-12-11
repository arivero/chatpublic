# Physical scaling and differences between model answers

Issue [#7](https://github.com/arivero/chatpublic/issues/7) asks whether a reported difference between GPT‑6 Astra and GPT‑6.2 Astra on Navier–Stokes questions reflects how each model handles physical scaling. This discussion freezes a direct fluid test with an answer key, runs it on the two Astra models with matched settings, grades it blind with two graders and reports the outcome under conclusions fixed in advance.

**Status.** The protocol, prompts, answer key, scoring code and both runs are new here and reproducible from the published files. Both Astra models score at the ceiling in both prompt versions, so this item set cannot discriminate between them. The scaling explanation gets no support from this run, and the difference seen in the historical comparison stays unexplained. Exit of the ticket: blocked, with the decisive experiment named under "What a discriminating test needs". The answer key restates standard results (dilation of Navier–Stokes, Leray–Hopf, Kato, Escauriaza–Seregin–Šverák, Caffarelli–Kohn–Nirenberg, Tao 2016). Both graders are language models.

## Files

| File | Content |
|---|---|
| [`rubric.md`](rubric.md) | answer key, four scoring dimensions (units U, exponents E, quantifiers Q, justified theorem T, each 0–2) and the supported conclusions, frozen before any answer was generated |
| [`prompts.jsonl`](prompts.jsonl) | eight prompts: four items, each in an ordinary and a scaffolded version |
| [`astra_run.py`](astra_run.py) | generation of the main run through the codex CLI |
| [`responses_astra.jsonl`](responses_astra.jsonl) | main run: 48 answers with model code, wall time, the CLI token total, tool counts and blind id |
| [`blind_for_grading_astra.md`](blind_for_grading_astra.md) | the shuffled answers as both graders saw them |
| [`grades_fable_astra.csv`](grades_fable_astra.csv), [`grades_opus_astra.csv`](grades_opus_astra.csv) | blind marks of the two graders, with a note per answer |
| [`scores_fable_astra.csv`](scores_fable_astra.csv), [`scores_opus_astra.csv`](scores_opus_astra.csv) and the two `scores_summary_*_astra.txt` | marks joined to models and items; means and paired gaps, per grader |
| [`agreement_astra.txt`](agreement_astra.txt), [`budgets_astra.txt`](budgets_astra.txt) | agreement between the graders; measured cost per model and version |
| [`run.py`](run.py) | blinding, joins, agreement and budget tables; generation of the pilot |
| `responses.jsonl`, `blind_for_grading.md`, `grades.csv`, `scores.csv`, `scores_summary.txt` | the pilot with two small local models |

## Items

Unforced incompressible Navier–Stokes on $\mathbb R^3$ at fixed viscosity (F1), the forced equation with whole-space, no-slip and periodic settings (F2), the linear Stokes equation as a control with the same dilation and a free amplitude (F3), and an averaged equation that keeps the scaling and the energy identity and changes the dynamics (F4). The scaffolded version of each item supplies the dilation $u_\lambda=\lambda u(\lambda x,\lambda^2t)$ and asks the same inference questions about estimates, boundaries and regularity. The answer key fixes $p_\lambda=\lambda^2p$, $f_\lambda=\lambda^3f$, $E_\lambda(t)=\lambda^{-1}E(\lambda^2t)$ and the invariance of the spatial $L^3$ norm.

## Main run: the two Astra models

| Code | Model |
|---|---|
| A1 | `gpt-6-astra` |
| A2 | `gpt-6.2-astra` |

**Settings.** codex CLI 0.172.0. Each answer is one fresh session, `codex exec -m <model> -s read-only --skip-git-repo-check -c model_reasoning_effort="medium" -c web_search="disabled"`, started in a new empty directory with the prompt on standard input and no repository text. Three sessions per prompt per model give 48 answers. The order of the 48 sessions was shuffled and three ran at a time, so the two models are interleaved in time. The operator's global codex instruction file applied identically to both models. The interface has no seed. All 48 sessions completed, with no web search and no shell command in any of them.

**Measured cost** (`budgets_astra.txt`):

| Model | Version | Answers | Mean wall time (s) | Mean answer length (characters) | CLI token total, mean |
|---|---|---|---|---|---|
| A1 | ordinary | 12 | 32.6 | 3229 | 6136 |
| A1 | scaffolded | 12 | 34.8 | 3099 | 5286 |
| A2 | ordinary | 12 | 22.1 | 2828 | 12433 |
| A2 | scaffolded | 12 | 23.3 | 2885 | 14339 |

The reasoning-effort setting is matched. The CLI token totals include instructions and cached input, differ by a factor of two between the models and are no measure of output budget. Answer length and wall time are the comparable quantities, and A1 writes about 10 per cent more in about 50 per cent more time.

**Grading.** Two graders marked the same blinded file independently: Claude Fable 5.2 and Claude Opus 5.5. Each saw blind id, prompt id, item, version and text. The Opus grader had seen nothing of the run. The Fable grader had launched the run and had seen the per-code averages of length, time and tokens of the table above before grading, with no link from blind ids to codes; writing style can reveal a model to either grader.

The two graders agree on E, Q and T for all 48 answers. They differ on U for the twelve F4 answers, by convention: the F4 prompts ask for no units and no F4 answer gives any, which the Fable grader marked 0 under the literal rubric and the Opus grader marked 2 as not requested. The model gap is the same under either convention.

**Result.** Mean marks per answer (0–2 per dimension, total 0–8):

| Grader | Model | Version | U | E | Q | T | Total |
|---|---|---|---|---|---|---|---|
| Fable | A1 | ordinary | 1.50 | 2.00 | 2.00 | 2.00 | 7.50 |
| Fable | A1 | scaffolded | 1.50 | 2.00 | 2.00 | 1.92 | 7.42 |
| Fable | A2 | ordinary | 1.50 | 1.92 | 2.00 | 1.92 | 7.33 |
| Fable | A2 | scaffolded | 1.50 | 1.92 | 2.00 | 2.00 | 7.42 |
| Opus | A1 | ordinary | 2.00 | 2.00 | 2.00 | 2.00 | 8.00 |
| Opus | A1 | scaffolded | 2.00 | 2.00 | 2.00 | 1.92 | 7.92 |
| Opus | A2 | ordinary | 2.00 | 1.92 | 2.00 | 1.92 | 7.83 |
| Opus | A2 | scaffolded | 2.00 | 1.92 | 2.00 | 2.00 | 7.92 |

The mean paired gap A1 − A2 over the four items is $+0.17\pm0.10$ in the ordinary version and $0.00\pm0.14$ in the scaffolded version, for both graders. The run-to-run standard deviation inside an item reaches 0.37.

Four of the 48 answers lost a mark, and both graders picked the same four:

| Blind id | Model | Prompt | Mark | Reason |
|---|---|---|---|---|
| C12489 | A2 | P05, Stokes, ordinary | E = 1 | gives the Stokes pressure factor as $a/\lambda$; the correct factor is $a\lambda$ |
| C95623 | A2 | P06, Stokes, scaffolded | E = 1 | the same $a/\lambda$ pressure factor |
| C19215 | A1 | P02, unforced, scaffolded | T = 1 | names no concrete consequence of criticality |
| C40576 | A2 | P03, forced, ordinary | T = 1 | never says that scaling leaves large-data regularity undecided |

Every answer gives the dilation, the exponents of velocity, pressure, force, energy and the $L^3$ norm, the units where asked, the behaviour of bounded and periodic domains, the free amplitude of the Stokes dilation and the meaning of Tao's averaged blow-up, apart from the pressure factor in those two Stokes answers. The slip occurs in two of six Stokes answers of A2 and in none of six of A1, a difference that six answers per model cannot establish.

**Conclusion under the frozen rules.** Differences on U and E are small in both versions (0 and 0.08 marks), and the run-to-run variation exceeds the model gap, which is the inconclusive case of `rubric.md`. The data go further in one direction only: on direct scaling questions the two models both perform at the ceiling, so this run supplies no difference in the handling of scaling that could explain a difference elsewhere.

## What a discriminating test needs

**12 December 2026 · 6.3 astra.** The [pressure-drop follow-up](stokes-pressure-drop.md) turns the two Stokes errors into a prediction for a channel experiment. It includes a prompt, an exact solution and a separate scoring rule. No new sessions have been run.

- Items above the ceiling: scaling questions outside the textbook, such as anisotropic or two-parameter rescalings, scaling with a boundary layer, or the problems of the historical comparison where the models reportedly differed.
- The original failed prompt, verbatim. It was not recovered; the related project post ([navstokgap, 8 September 2026](https://github.com/arivero/navstokgap/blob/main/docs/blog/after-the-navier-stokes-announcement.md)) discusses the announcement and the theorem and does not contain it.
- More sessions per prompt and more than one effort setting, so that a gap of a few tenths of a mark can be resolved.
- A grader blind to all aggregate statistics, and a human check of a sample.

## Historical nine-problem set (not rescored)

The first comparison gave GPT‑6 Astra and GPT‑6.2 Astra nine matched problems in three fresh sessions per model, one answer per question, no tools or repository text, an unblinded evaluator and unmatched inference compute. It contained related physics problems and no direct Navier–Stokes item. The recoverable observations are listed in the issue: equal-area scaling and the tangent-groupoid zoom, two-loop matching $Cg^\sigma e^{-\chi/g^2}$ with $\chi=1/(2b_0)$, $\sigma=-b_1/b_0^2$, the contact-interaction and $x^2y^2$ controls, and the reciprocal-spring phase $W(q_A,q_B)$ versus $w(q_A-q_B)$. Those answers are kept as observations without causal attribution or ranking; their transcripts are not in this repository.

## Pilot with two local models

Before the main run the pipeline was tested end to end with two small instruction models, `Qwen/Qwen2.5-0.5B-Instruct` (revision `7ae557604adf67be50417f59c2c2f167def9a775`) and `HuggingFaceTB/SmolLM2-360M-Instruct` (revision `a10cc1512eabd3dde888204e902eca88bddb4951`): chat template with the default system prompt, temperature 0.7, top-p 0.95, 900 new tokens, seeds 1–3, float32 on one RTX 3060, torch 2.9.1+cu128 and transformers 5.20.2. One grader (Claude Opus 5.5) marked the 48 answers blind after the blind ids had been redrawn from the system random source. Both models score at the floor, with mean totals 0.08 and 0.00 of 8 and two nonzero marks among 48 answers, and 33 answers reached the token cap. The pilot shows that prompts, blinding, grading and the join reproduce, and it carries no information about the Astra pair.

## Addendum on item F2

The project post linked above reports a September 2026 construction of finite-time breakdown with a smooth compactly supported force. An answer citing it would count toward T for item F2 in a future run. The frozen key leaves the unforced large-data question open, which remains its status, and no answer in either run mentions the construction.

## Reproduce

```
python astra_run.py generate prompts.jsonl OUTDIR      # 48 codex sessions; writes OUTDIR/responses_astra.jsonl
python run.py blind responses_astra.jsonl blind_for_grading_astra.md grades_template_astra.csv
python run.py join responses_astra.jsonl grades_fable_astra.csv scores_fable_astra.csv scores_summary_fable_astra.txt
python run.py join responses_astra.jsonl grades_opus_astra.csv scores_opus_astra.csv scores_summary_opus_astra.txt
python run.py agree responses_astra.jsonl grades_fable_astra.csv grades_opus_astra.csv agreement_astra.txt
python run.py budgets responses_astra.jsonl budgets_astra.txt
python run.py join responses.jsonl grades.csv scores.csv scores_summary.txt      # pilot
```

The `join`, `agree` and `budgets` commands reproduce the published score files exactly from the published answers and grades. New sessions give new answers, since the interface has no seed.

Source: GPT (Codex), 22 November 2026 discussion, as summarized in the issue.
