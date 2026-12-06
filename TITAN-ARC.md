# TITAN-ARC | Prompt Evaluation and Evidence

**Prompt Engineering Edition | December 2026**  
**Source research cutoff:** November 24, 2026

Evaluate specialized prompts using reproducible task tests, documented configuration, independent validation and clearly scoped evidence. The purpose is to measure accuracy, instruction adherence, reliability and artifact quality on supported workflows.

This edition is a curated subset of the supplied TITAN research, limited to developing and evaluating instructions for supported AI workflows and permitted tasks. It is not a complete historical research archive. Dated provider claims, publisher observations and reported replay results are retained from the supplied research; external sources and model behavior have not been independently rechecked for this edition.

**Companion files:** [DOM](TITAN-DOM.md) · [SYN](TITAN-SYN.md) · [WORKFLOW](TITAN-WORKFLOW.py)

## Prompt evaluation protocol

Compare a proposed instruction configuration with a baseline on the same authorized task. Freeze the model, environment, available tools, inputs, output contract and acceptance checks when measuring the effect of prompt wording. When comparing settings, identify the changed setting explicitly. Track every attempt, including failed and incomplete work.

| Measure | Observable evidence |
| --- | --- |
| Task success | Independent acceptance result on the actual deliverable. |
| Instruction adherence | Required facts, fields, format and constraints satisfied. |
| Accuracy | Comparison against authoritative input or reference answers. |
| Reliability | Success rate across representative held-out tasks and repeated runs. |
| Efficiency | Time, cost, tokens, retries and repair effort where available. |
| Limitations | Unsupported settings, missing evidence and untested conditions. |

The results below are selected prior research reports and recorded benchmark summaries. They are evidence about particular tasks and routes, not newly executed comparisons or verified product performance claims for this edition.

## Use evidence that can change a prompt

Name the decision and what evidence would reverse it. Freeze the task, allowed tools, source hashes, relevant limits, model/route, prompt and scorer. Match the comparison arms on shared inputs and known settings. Change one factor to estimate its effect or deliberately vary factors to estimate an interaction. Define the acceptance endpoint before running the model. Randomize order when position can matter, retain held-out tasks, and include all attempts in the denominator. Use an independent parser, runner, calculation or reviewer that can detect both missed defects and fabricated objections.

Keep original publisher claims, source types, model/app identities, dates, changed artifacts and residual uncertainty together. Inventory of a topic, provider documentation, described workflow outcome, independently replayed output, fresh attempt, and accepted delivery establish different things. Keep evaluated and extrapolated claims individually scoped. Reopen affected claims after a route, source, approved value, score or destination changes.

<a id="rise-replay"></a>
## Independent replay of the seven pinned RISE runs

Retrieved 350 response files, 50 inputs, 50 reference repairs and seven scoring summaries at commit 6496551507531128ab0d2bd1e380298ad408a185. Reimplemented the published edit scoring transformation from the pinned scorer and independently ran Python's XML parser. Recomputed per-item edit counts and F1, macro averages, and pooled micro F1. All scores agreed within 10⁻¹². The configured and returned model strings matched and each record had a stop finish. Three modifications per parsed object, including omission, left the edit scores unchanged across 1,047 probes. [Benchmark card and current results](https://rise-services.rise.unibas.ch/benchmarks/p/benchmarks/book_advert_xml/) · [Pinned inputs, prompts, schema and scorer](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/benchmarks/book_advert_xml)

The independent parser accepted 324 outputs, rejected 25 malformed strings and found one Neon result with no XML string. Twenty malformed outputs had positive edit F1. An Argon response parsed with zero edits credited. A Terra response scored 0.80 despite a mismatched tag. Structured output and schema matching require a separate endpoint from XML parsing, text fidelity, edit-score precision and final workload acceptance. The original Argon prompt used a different count-key spelling than its attached schema. Accepted outputs expose the schema key. The other six pinned runs used a revised prompt. That condition affects comparisons of success. [Original prompt](https://github.com/RISE-UNIBAS/humanities_data_benchmark/blob/6496551507531128ab0d2bd1e380298ad408a185/benchmarks/book_advert_xml/prompts/prompt.txt) · [Revised prompt](https://github.com/RISE-UNIBAS/humanities_data_benchmark/blob/6496551507531128ab0d2bd1e380298ad408a185/benchmarks/book_advert_xml/prompts/prompt_v2.txt)

The benchmark covers 50 public historical newspaper items in a single format and one edit reference per item, with limited equivalences. The official normalizer removes whitespace, corrects some encoding artifacts and moves particular closing tags before scoring. Its score cannot settle byte-exact source fidelity, output usefulness at another endpoint, or prompt placement effects. Macro and pooled micro results answer different questions. Dedicated app and build conclusions need their own artifacts.

<a id="professional-recheck"></a>
## Professional evidence and the read-only recheck

| Source and route | What was established and what to preserve |
| --- | --- |
| Oasis GPT-6.2 Sol, one initial response per case, Work Ultra | The source reports a grounded orbital-distance explanation, distinguishing graph evidence and causal explanation. In the published CSV the de-duplicated control is 110/2000, 5.50%, and variant 801/10100, 7.9307%. Desktop drops from 9% to 8%, mobile from 2% to 1%, and the aggregate rises by 2.4307 percentage points. The mix change explains why the total alone cannot justify a rollout. The support draft preserves time/usage eligibility, receipt alternatives, lack of guarantees, file limitations and no action taken. For the ICS fixture, confirmed opaque events and 15-minute buffers leave only 09:15–09:45 UTC, so a 45-minute appointment cannot fit. A fresh recap or native follow-up was outside those one-turn cases. [Oasis](https://docs.joinoasis.com/blog/gpt-6-2-sol-review) |
| Oasis Gemini 4 Argon, including fresh Windows app selections | Forecast versus actual and data snapshot are different chart claims. The parser used exact integer cents, syntax validation and its original interface. Oasis ran 7 valid and 8 invalid prompt cases, plus 13 additional grammar cases, and reported all passed. The approved invite cap, file limit and time remained distinct from the failed administrator gate, queued invites and actual launch. Independently enumerated all 48 schedules. Cedar → Alder → Birch → Dune is the sole order meeting the appointment windows for either departure. The depot return is noon from 09:00 and 12:15 from 09:15. [Oasis](https://docs.joinoasis.com/blog/gemini-4-argon-review) |
| AI4E Gemini 4 Argon, gateway named | Correct separation of the three purchasing conflicts and their quotes, price difference, delivery-window difference and installation status. GPT-6 Astra and Claude Sonnet 5 are judges in the record. Judge and responder remain distinct. This case shows conflict recognition rather than experimentally measuring authority or literal bytes. [AI4E](https://ai4e.com/league/contradiction-spotter/gemini-4-argon) |
| Vals AI Excel Modeling Benchmark v1.1 | The seven task categories are LBO, DCF, M&A, operating, comparable-company analysis, dataroom and miscellaneous. Template mode grades cells against a reference, while scratch grades numerical accuracy, formulas and presentation. Carry route, effort, mean cost, time, token volume and tokens per turn with the applicable assessment. Astra's scratch 63/88/87 components and overall 76.03% are different measures. A performance table cannot replace a reopened before/after file with a revised source value. [Vals AI](https://www.vals.ai/benchmarks/emb-v1-1) |
| VitoMind six interactive HTML builds | The Sol column is GPT-6.1 Sol. Other columns are Gemini 4 Carbon High, Argon Low, Hydrogen High and Claude Opus 5.5. Author reports Carbon continuation and joined parts, different finish states, three Carbon originals and changed delivered copies. Reported returned-request time excludes 34 minutes spent on dropped Carbon requests. Carbon's six-build bill is $5.21 at list prices or $2.61 on reported Flex. Token price and observed total workflow cost can diverge. [VitoMind](https://ruocco.it/ai-demos/gemini-4-carbon-real-bill-vs-argon-hydrogen-opus-sol/) |
| Ranthis and paddo.dev | Carbon/Argon extraction or writing used one paid Gemini API configuration. Their repo maintenance cases used different coding clients/routes. Retain type and role of file, default effort, extract or deliver endpoint, total cost and unsuccessful work. Maintenance totals 17 versus 16 and repeated failure on Change C are corpus-specific. [Ranthis](https://ranthis.com/guides/gemini-4-carbon-vs-argon) · [paddo.dev](https://paddo.dev/blog/gemini-4-carbon) |
| Foreverse and Maliang Writer | Foreverse compares Carbon, Argon and Hydrogen configurations with several creative tasks, continuity and memory probes. Low and Medium Argon registered zero thinking tokens in identified runs. Carbon's higher token use did not determine the votes by itself. Keep sampling, length, voice, continuity, emotion, initiative, actual execution setup and price assumptions. Maliang compares all four Gemini 4 variants and Sonnet 5.5 in its product, and additional exact/unsuffixed models in different flows. DeepSeek's listed V4.1 Flash preparation/comparison backend has no dated identifier in that record. GLM-5.3 and an unspecified MiniMax judge remain judges. The source reports ending, style and canon fidelity, Flesch, vocabulary, dialogue, lead-in length, judging sensitivity, text detectors, durations, credits and two reruns. Preserve the absence of a matched human preference or repair outcome. [Foreverse](https://foreverse.app/research/gemini-4-bench) · [Maliang Writer](https://maliangwriter.com/en/blog/gemini-4-models-fiction-test/) |
| Last Translation Benchmark and Amanda Caswell | Keep Argon translation's contextual evaluation, permissible faithful alternatives and blind rubric separate from production editing turnaround. The contemporary leaderboard and Lara's account are observations of one underlying benchmark. Astra Work's household calendar sample is a publisher-run interactive artifact with trial-specific limitations. [Last Translation Benchmark](https://last-translation-benchmark.vilda.net/) · [Method and inputs](https://github.com/zouharvi/last-translation-benchmark) · [Astra example](https://www.tomsguide.com/ai/chatgpt/i-tested-chatgpts-new-gpt-6-2-astra-with-one-prompt-and-built-a-website-id-actually-use) |
| TOKRACE Carbon and DeepSeek 1017 | Separate extracted values, geometric fidelity, scene/camera actions, responsive layouts, visual evidence, revisions, fixture checks and delivery across viewport sizes. Preserve library/harness and version per run. Raw failed attempts matter. A visually polished output with correct written numbers can still plot incorrect geometry. [Carbon](https://www.tokrace.com/en/guides/gemini-4-carbon) · [1017](https://www.tokrace.com/en/guides/deepseek-v4-1-flash-1017) |
| CatalogBench DeepSeek 1017 and September predecessor | 1017's dated OpenRouter run was pinned to DeepSeek. The factual brief was publishable in 21.4% under the reviewer's rubric. The sales brief was publishable in zero, and generated roughly 224 unsupported claims per 56 listings compared with about 95 under the factual brief. The earlier release's factual 41.1% and sales 21.4% belong to its own route. Do not assign a causal version effect from unmatched serving conditions. Preserve the separate survey, slide, ad-budget and chess tasks, reported comparisons, cost per accepted result and absent repair-minute measurement. [CatalogBench](https://www.springprompt.com/blog/deepseek-v4-1-flash-1017-review) |
| DeepSeek 1017 software-maintenance telemetry | Exact returned 1017 route via Lyceum, reasoning off and 300-turn limit, with task conditions and tracked outcomes. Reconciled 1,200 attempts, 1,110 landed (92.5%), 11 premature completion claims, 78 censored and one ungraded. Report's stopped cases consume 65.6% of tracked tokens in its stated accounting. Count all terminal outcomes and keep selection effects visible. [Paper](https://arxiv.org/abs/2611.23375) |
| Antigravity delegation, forum App 2.34.0/CLI 1.5.13 | Reported Carbon or Neon orchestrator inherited Hydrogen in verification on the reported setup. The model and plan documentation describes selection and eligibility. An independent fresh case still needs the stage receipts and the final accepted result. [Reported case](https://discuss.ai.google.dev/t/antigravity-2-34-0-agy-1-5-13-orchestrator-modes-downgrade-verification-subagents-to-hydrogen-and-exclude-gemini-4-neon-from-executor-model/203336) · [Provider roles](https://antigravity.google/docs/models) |

The older crosswalk's wider attribution for Gemini 3.8 Flash at DOM November 21 L99 is removed. Hydrogen's comparison with Gemini 3.8 Flash occurs at L100. Robustness and model-safety records retain benchmark scope and source provenance. The old DOM description of direct artifact checks is scoped to saved XML parsing and scoring. App exposure, private account entitlements and consumer recall have independent evidence axes.

## Exact comparisons that remain open

The source research reports separate checks of the acceptance logic using local fixtures. A build missing a module exited with a matching error and produced no artifact. The available-dependency run exited successfully and its result reopened. Three text wrappers round-tripped the same UTF-8 quote across local serialization. Six correction-history scoring keys retain the earlier price in promised and absent histories and apply the new price in the approved history. These fixtures validate parts of the check design. Provider-received bytes, live model outcomes and real project state each require separate observations.

| Case | Remaining evidence needed | Evidence already available |
| --- | --- | --- |
| GPT-6.2 Astra workbook | Matched exact-route before/after workbook and revised-input runs with saved source/output versions, formula reference checks, actual recalculation, and a reopen receipt. | Vals components and publisher's deliberately different task. A local independently recalculated before/after synthetic fixture verified 51 and 57 and the source-cell formula. |
| GPT-6.2 Sol native append versus fresh recap | Same model/client, same approved correction and same acceptance, balanced against neutral/leading implied history, confirmed/promised/absent states, with saved-artifact checks. | Provider state behavior and isolated Work cases. The Work cases cannot distinguish later correction retention. |
| GPT-6.1 Terra build gate | Real build with available versus missing dependency, progress claims, observed exit code/stderr, project state and runnable deliverable. | Saved XML records and Broken Search blocker evidence. Search and a qualifying build require different receipts. |
| Gemini 4 Carbon revised amount | Dated approved 17 → 19 amendment, same permissible API and generation settings on both arms, exact before/after exported artifacts and recalculated total 57. | Extraction and distinct production artifacts, plus local worksheet acceptance control. |
| Gemini 4 Argon supersession versus equal-authority conflict | Exact matched task and model outputs, approval marker as condition and order balanced, then record the accepted value or unresolved conflict. | Individual authority and real-conflict publisher cases, independent schedule acceptance and XML replay. |
| Gemini 4 Hydrogen standalone and with Carbon planner | Same repository, time or cost-normalized budget, actor receipts, comparable tools and independent build in both arms. | Role docs, observed verification routing and separate qualitative artifacts. |
| Gemini 4 Neon planner and verifier | Named eligible client and plan, returned actor at each stage, independent tests, and the reopened final file. | Provider documents roles and a publisher reports a verifier mismatch. |
| Eight-model prompt comparisons | Exact comparable runs on wrappers and received bytes, role/criteria/examples/voice, instruction position at two loads, valid versus false feedback, and held-out accuracy, quality and repair time. | Scoped publisher cases, prior local controls, replayed outputs and documented interfaces. Each treatment still needs observations. |
| DeepSeek 1017 listing brief | Matched factual/promotional brief on held-out source records, same dated backend/settings, factual adjudication and repair time. | Unmatched CatalogBench runs and other publisher studies. |
| Per-model and app verification | Mobile/web/native model selection and returned backend, account/workspace/memory conditions, frozen prompt outputs, app-only exact mode roster and observable retained delivery. | Public documentation and publisher observations vary by route. No live consumer/API comparison harness is attached. |

<a id="rise-results"></a>
## RISE run results and additional saved summaries

| Release | Date | Run | Prompt | XML valid | Malformed | No XML | Macro F1 | Micro F1 | Positive malformed | Count probes | Saved run cost estimate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 4 Argon | 2026-10-14 | [T1895](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-10-14/T1895) | Original | 47 | 3 | 0 | 0.342070 | 0.205809 | 2 | 150 | $0.3985 |
| Gemini 4 Carbon | 2026-11-16 | [T2245](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-11-16/T2245) | Revised | 48 | 2 | 0 | 0.585608 | 0.088831 | 1 | 150 | $1.4304 |
| GPT-6.1 Terra | 2026-11-16 | [T2259](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-11-16/T2259) | Revised | 40 | 10 | 0 | 0.564410 | 0.212403 | 9 | 150 | $0.2673 |
| GPT-6.2 Sol | 2026-11-18 | [T2287](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-11-18/T2287) | Revised | 48 | 2 | 0 | 0.535458 | 0.323113 | 2 | 150 | $0.4090 |
| GPT-6.2 Astra | 2026-11-18 | [T2301](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-11-18/T2301) | Revised | 45 | 5 | 0 | 0.647993 | 0.344743 | 5 | 150 | $1.4689 |
| Gemini 4 Neon | 2026-11-19 | [T2315](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-11-19/T2315) | Revised | 46 | 3 | 1 | 0.478065 | 0.096883 | 1 | 147 | $4.2716 |
| Gemini 4 Hydrogen | 2026-11-19 | [T2329](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-11-19/T2329) | Revised | 50 | 0 | 0 | 0.495640 | 0.409426 | 0 | 150 | $1.3622 |

Supplemental rows use the pinned scoring JSON for the stated date. The publisher's displayed multi-run aggregation can differ from a particular scoring file. Both old Flash comparators predate the requested DeepSeek releases.

| Configured model | Run date | Run | Prompt | Items | Macro F1 | Micro F1 | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Opus 4.6 | 2026-09-16 | [T0638](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T0638) | Original | 50 | 0.520226 | 0.448718 | Pinned saved summary |
| Claude Sonnet 5 | 2026-09-16 | [T1187](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1187) | Original | 50 | 0.352531 | 0.331226 | Pinned saved summary |
| Claude Fable 5 | 2026-09-17 | [T1200](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-17/T1200) | Original | 50 | 0.548749 | 0.442191 | Pinned saved summary |
| GPT-5.6 Sol | 2026-09-16 | [T1355](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1355) | Original | 50 | 0.546454 | 0.460733 | Pinned saved summary |
| GPT-5.6 Terra | 2026-09-16 | [T1370](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1370) | Original | 50 | 0.451901 | 0.426667 | Pinned saved summary |
| GPT-5.6 Luna | 2026-09-16 | [T1385](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1385) | Original | 50 | 0.413550 | 0.209768 | Pinned saved summary |
| GPT-6 Astra | 2026-09-16 | [T1670](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1670) | Original | 50 | 0.588339 | 0.311457 | Pinned saved summary |
| Claude Fable 5.1 | 2026-09-29 | [T1685](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-29/T1685) | Original | 50 | 0.608363 | 0.524904 | Pinned saved summary |
| Claude Opus 5.5 | 2026-09-29 | [T1820](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-29/T1820) | Original | 50 | 0.505944 | 0.327434 | Pinned saved summary |
| GPT-6 Sol | 2026-09-27 | [T1835](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-27/T1835) | Original | 50 | 0.375215 | 0.048360 | Pinned saved summary |
| GPT-6 Luna | 2026-09-27 | [T1850](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-27/T1850) | Original | 50 | 0.464592 | 0.345006 | Pinned saved summary |
| Claude Sonnet 5.5 | 2026-09-29 | [T1880](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-29/T1880) | Original | 50 | 0.554385 | 0.517544 | Pinned saved summary |
| Claude Haiku 5.5 | 2026-10-24 | [T1909](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-10-24/T1909) | Revised | 50 | 0.186293 | 0.042580 | Pinned saved summary |
| GPT-6.1 Sol | 2026-10-24 | [T1923](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-10-24/T1923) | Revised | 50 | 0.649621 | 0.183968 | Pinned saved summary |
| Claude Fable 5.2 | Actual run date open | T2231 | Revised | Open | Open | Open | Configured test. No verified scoring JSON. |
| April DeepSeek V4 Flash | 2026-04-24 | [T1035](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-04-24/T1035) | Original | 50 | 0.418398 | 0.146732 | Historical comparator |
| Claude Opus 4.7 | 2026-09-16 | [T1032](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1032) | Original | 50 | 0.433000 | 0.258065 | Pinned saved summary |
| Claude Opus 4.8 | 2026-09-16 | [T1086](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1086) | Original | 50 | 0.273366 | 0.041554 | Pinned saved summary |
| Claude Opus 5 | 2026-09-17 | [T1415](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-17/T1415) | Original | 50 | 0.366940 | 0.286369 | Pinned saved summary |
| September 8 DeepSeek V4 Flash Vision Exp | 2026-09-08 | [T1760](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-08/T1760) | Original | 50 | 0.490303 | 0.090732 | Historical comparator |

### Additional independently reviewed saved outputs

Retrieved 850 archived outputs across 17 additional exact releases. Each run returned the configured model label on all 50 items. Recomputed every edit count and per-item and aggregate F1. All matched at tolerance 10⁻¹². XML parsing produced the counts below. Tool-use and end-turn are terminal labels recorded by that provider's adapter. The original seven-run cohort retains its distinct 350-output stop and count-mutation findings. No new provider model run was made.

| Release | Saved run | Date | Well formed | Malformed | No XML string | Macro F1 | Micro F1 | Malformed with positive F1 | Finish reasons |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Opus 4.6 | [T0638](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T0638) | 2026-09-16 | 49 | 1 | 0 | 0.520226 | 0.448718 | 1 | tool_use 50 |
| Claude Sonnet 5 | [T1187](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1187) | 2026-09-16 | 44 | 6 | 0 | 0.352531 | 0.331226 | 6 | tool_use 50 |
| Claude Fable 5 | [T1200](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-17/T1200) | 2026-09-17 | 41 | 9 | 0 | 0.548749 | 0.442191 | 6 | tool_use 47, end_turn 3 |
| GPT-5.6 Sol | [T1355](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1355) | 2026-09-16 | 47 | 3 | 0 | 0.546454 | 0.460733 | 2 | stop 50 |
| GPT-5.6 Terra | [T1370](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1370) | 2026-09-16 | 43 | 7 | 0 | 0.451901 | 0.426667 | 4 | stop 50 |
| GPT-5.6 Luna | [T1385](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1385) | 2026-09-16 | 45 | 5 | 0 | 0.413550 | 0.209768 | 3 | stop 50 |
| GPT-6 Astra | [T1670](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1670) | 2026-09-16 | 43 | 7 | 0 | 0.588339 | 0.311457 | 5 | stop 50 |
| Claude Fable 5.1 | [T1685](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-29/T1685) | 2026-09-29 | 48 | 2 | 0 | 0.608363 | 0.524904 | 1 | tool_use 50 |
| Claude Opus 5.5 | [T1820](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-29/T1820) | 2026-09-29 | 45 | 5 | 0 | 0.505944 | 0.327434 | 4 | tool_use 49, end_turn 1 |
| GPT-6 Sol | [T1835](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-27/T1835) | 2026-09-27 | 26 | 24 | 0 | 0.375215 | 0.048360 | 18 | stop 50 |
| GPT-6 Luna | [T1850](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-27/T1850) | 2026-09-27 | 46 | 4 | 0 | 0.464592 | 0.345006 | 3 | stop 50 |
| Claude Sonnet 5.5 | [T1880](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-29/T1880) | 2026-09-29 | 43 | 7 | 0 | 0.554385 | 0.517544 | 7 | tool_use 50 |
| Claude Haiku 5.5 | [T1909](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-10-24/T1909) | 2026-10-24 | 16 | 34 | 0 | 0.186293 | 0.042580 | 20 | tool_use 49, end_turn 1 |
| GPT-6.1 Sol | [T1923](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-10-24/T1923) | 2026-10-24 | 46 | 4 | 0 | 0.649621 | 0.183968 | 2 | stop 50 |
| Claude Opus 4.7 | [T1032](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1032) | 2026-09-16 | 40 | 10 | 0 | 0.433000 | 0.258065 | 8 | tool_use 50 |
| Claude Opus 4.8 | [T1086](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-16/T1086) | 2026-09-16 | 37 | 13 | 0 | 0.273366 | 0.041554 | 9 | tool_use 50 |
| Claude Opus 5 | [T1415](https://github.com/RISE-UNIBAS/humanities_data_benchmark/tree/6496551507531128ab0d2bd1e380298ad408a185/results/2026-09-17/T1415) | 2026-09-17 | 46 | 4 | 0 | 0.366940 | 0.286369 | 4 | tool_use 50 |

## Vals Excel Modeling Benchmark v1.1

Model-labeled publisher results for its particular task mix, with cost, tokens and duration. [Original Vals table](https://www.vals.ai/benchmarks/emb-v1-1)

| Publisher model | Accuracy | Cost per test | Tokens per test | Duration per test | Generated tokens per turn |
| --- | --- | --- | --- | --- | --- |
| Claude Fable 5.2 | 77.38% | $6.67 | 4.12m | 16m19s | 3.4k |
| Claude Fable 5.1 | 76.73% | $15.93 | 4.58m | 29m32s | 3.5k |
| Gemini 4 Carbon | 76.47% | $5.76 | 7.38m | 27m29s | 3.3k |
| Gemini 4 Neon | 76.46% | $3.82 | 6.12m | 16m03s | 3.5k |
| GPT-6.2 Astra | 76.03% | $2.80 | 1.13m | 21m26s | 1.8k |
| Claude Sonnet 5.5 | 75.90% | $6.53 | 23.50m | 36m45s | 3.5k |
| Claude Opus 5.5 | 75.84% | $9.33 | 9.27m | 35m06s | 4.1k |
| Gemini 4 Hydrogen | 75.80% | $3.17 | 10.32m | 11m03s | 3.4k |
| Gemini 4 Argon | 74.83% | $11.80 | 11.19m | 38m26s | 3.1k |
| GPT-6.2 Sol | 74.29% | $0.84 | 1.56m | 14m47s | 2.0k |
| GPT-6.1 Terra | 73.33% | $0.56 | 2.40m | 12m37s | 2.0k |
| GPT-6 Astra | 72.68% | $5.83 | 1.27m | 13m24s | 2.4k |
| GPT-6.1 Sol | 71.09% | $1.14 | 1.33m | 18m28s | 2.7k |
| GPT-6 Luna | 69.95% | $0.14 | 3.66m | 17m21s | 3.3k |
| DeepSeek V4.1 Flash 1017 | 69.17% | $0.33 | 17.90m | 32m52s | 1.6k |
| DeepSeek V4.1 Flash | 67.76% | $0.23 | 8.89m | 13m00s | 2.1k |
| Claude Haiku 5.5 | 65.48% | $1.36 | 14.78m | 19m56s | 4.1k |

| Publisher model | LBO | DCF | M&A | Operating | Comps | Dataroom | Misc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Fable 5.2 | 73 | 69 | 82 | 77 | 82 | 88 | 71 |
| Claude Fable 5.1 | 68 | 72 | 81 | 75 | 82 | 89 | 71 |
| Gemini 4 Carbon | 66 | 68 | 86 | 71 | 83 | 88 | 74 |
| Gemini 4 Neon | 66 | 69 | 85 | 75 | 83 | 88 | 69 |
| GPT-6.2 Astra | 65 | 66 | 82 | 77 | 83 | 89 | 70 |
| Claude Sonnet 5.5 | 69 | 73 | 82 | 71 | 79 | 88 | 69 |
| Claude Opus 5.5 | 68 | 70 | 82 | 78 | 76 | 86 | 71 |
| Gemini 4 Hydrogen | 65 | 66 | 85 | 77 | 81 | 88 | 69 |
| Gemini 4 Argon | 67 | 66 | 80 | 70 | 83 | 85 | 73 |
| GPT-6.2 Sol | 66 | 66 | 83 | 72 | 79 | 87 | 67 |
| GPT-6.1 Terra | 64 | 64 | 81 | 75 | 76 | 86 | 67 |
| GPT-6 Astra | 61 | 66 | 83 | 76 | 77 | 86 | 61 |
| GPT-6.1 Sol | 64 | 67 | 83 | 74 | 61 | 86 | 61 |
| GPT-6 Luna | 58 | 65 | 75 | 71 | 70 | 82 | 70 |
| DeepSeek V4.1 Flash 1017 | 62 | 60 | 73 | 66 | 71 | 86 | 66 |
| DeepSeek V4.1 Flash | 56 | 60 | 76 | 72 | 68 | 80 | 63 |
| Claude Haiku 5.5 | 49 | 63 | 63 | 63 | 78 | 86 | 57 |

| Publisher model | Scratch numerical | Scratch formula | Scratch presentation |
| --- | --- | --- | --- |
| Claude Fable 5.2 | 67 | 90 | 80 |
| Claude Fable 5.1 | 65 | 90 | 76 |
| Gemini 4 Carbon | 63 | 89 | 74 |
| Gemini 4 Neon | 65 | 90 | 72 |
| GPT-6.2 Astra | 63 | 88 | 87 |
| Claude Sonnet 5.5 | 66 | 91 | 78 |
| Claude Opus 5.5 | 64 | 89 | 78 |
| Gemini 4 Hydrogen | 67 | 90 | 68 |
| Gemini 4 Argon | 62 | 88 | 72 |
| GPT-6.2 Sol | 62 | 88 | 84 |
| GPT-6.1 Terra | 61 | 88 | 83 |
| GPT-6 Astra | 62 | 87 | 88 |
| GPT-6.1 Sol | 60 | 84 | 79 |
| GPT-6 Luna | 61 | 85 | 77 |
| DeepSeek V4.1 Flash 1017 | 60 | 87 | 74 |
| DeepSeek V4.1 Flash | 59 | 85 | 71 |
| Claude Haiku 5.5 | 66 | 88 | 75 |

The publisher also names several models that exist on first-party app routes. These results describe the benchmark harness and leave their consumer-app performance open.

| Release label | Publisher accuracy | Family |
| --- | --- | --- |
| Grok 4.7 | 71.50% | Grok |
| Kimi K3 | 71.26% | Kimi |
| Kimi K3.1 Pro | 70.00% | Kimi |
| GLM-5.3 | 69.11% | GLM |
| GLM-5.3-Flash | 66.25% | GLM |
| MiniMax M3 | 59.75% | MiniMax |
| MiniMax M3.1 Flash | 67.84% | MiniMax |
| Qwen3.8 Max | 65.99% | Qwen |
| Qwen4-Max | 70.83% | Qwen |

## Additional documented and published prompt evidence

| Release or group | Observed scope | Prompt implication | Evidence |
| --- | --- | --- | --- |
| Grok 4.7 | October 3 Grok web release names Expert and paid Fast. An earlier publisher web menu observation also labels Heavy 4.7. Exact mobile backend remains open. | Use the app mode, plan, actor and saved output as separate fields. Grok's project, X/web search, connector and document features can change the scope of a prompt. | [Release](https://grok.com/release-notes/oct-03-2026) · [FAQ](https://docs.x.ai/grok/faq) · [Picker report](https://www.orcarouter.ai/blog/grok-4-7-release-date) |
| Grok 4.7 related coding route | Collegica reports 30 tests of five benign tasks in terminal Grok Build 1.0.70 with the Build model identity. Correct core answers appeared under both briefs. Explicit checks yielded more visible evidence on some prompts. | Prioritize evidence a reader can verify and distinguish correctness from reporting. Do not transfer it to consumer Chat. | [Collegica](https://www.collegica.org/ai/grok/) |
| Kimi K3.1 Pro | Moonshot names this model in 3D Make and identifies text, reference image and exported STL, 3MF, OBJ, STEP and GLB workflows. Provider finance and BenchCAD results have distinct harnesses. | Give intended downstream software and verify media, geometry and file structure. Plan memory, compilation and actual app limits separately. | [3D Make](https://www.kimi.com/en/help/3d-make/3d-make-overview) · [Export FAQ](https://www.kimi.com/en/help/3d-make/3d-make-faq) · [Launch](https://www.kimi.com/en/blog/kimi-k3-1-pro) |
| Kimi K3.1 Pro coding subscription | TOKRACE retains an initial 51/69 dispatched attempts and reports combined coverage of text 45/45, code 9/9, static images 12/12 and animation 3/3 after sequential recovery. Output caps, concurrency and quota conditions differ between runs. | Record missing attempts, actual returned effort, token cap, retries, preserved outputs and artifact quality. Recovered slots do not make a matched rerun. | [TOKRACE K3.1 Pro](https://www.tokrace.com/en/guides/kimi-k3-1-pro) |
| Kimi K3 and K3.1 Pro Highspeed | In a separate TOKRACE Claude Code cohort, Highspeed was preferred on 6 of 9 items, K3 had 5/5 image change locations and 0/5 directions, and Highspeed had 4/5 locations and 4/4 correct directions among its reported changes. | Assess each applicable artifact and factual property independently. Keep tools, speed, elapsed time, final rendered output and omitted items. | [TOKRACE creative comparisons](https://www.tokrace.com/en/guides/kimi-hy4-creator-comparison) |
| Claude Opus 4.7, Opus 5, Opus 5.5, Sonnet 5 and Sonnet 5.5 | Anthropic's CL-Bench database experiment starts each question in a fresh session with or without one persistent Managed Agents memory directory. Published stateless/memory means are 0.383/0.700, 0.564/0.828, 0.655/0.838, 0.306/0.610 and 0.644/0.833 in the order named. | Give task-relevant verification and memory purpose. Measure whether the latest correct facts reach the artifact. An archived result does not establish consumer memory settings or prompt causality beyond the tested conditions. | [Anthropic memory study](https://www.anthropic.com/research/components-of-agent-memory) |
| Muse Spark 1.3 | Meta's report identifies the deployed model variant. A November rollout adds specialized models trained with Wonder and product context controls with no full per-mode public backend map. | Use approved source dates, scoped actions, visible outputs and current permissions. Keep Active Memory, Active Focus and the actual chosen actor distinct. | [Deployment report](https://research.meta.ai/static/muse-spark-1-3-evaluation-report) · [November rollout](https://research.meta.ai/blog/specialized-models-for-muse-and-metaai) |
| Fable 5.2 | Claude app and Claude Code launched with Medium default. The exact API model page documents High default and required adaptive thinking. Fast mode and data retention have distinct requirements. | Record the environment's actual default and speed. Earlier messages, tools and other prefix changes can affect retained thinking and cache. | [Launch](https://www.anthropic.com/claude-fable-and-mythos-5-2) · [Model](https://platform.claude.com/docs/en/models/fable-5-2/overview) · [Fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode) |

### Cross-model basis for the prompt work

| Subject | Research implication | Source |
| --- | --- | --- |
| Formatting and few-shot representation | Sclar et al. study meaning-preserving formatting variation on their tested open models. Use it to justify controls. Performance effects for the TITAN route need their own evidence. | [Read the study](https://proceedings.iclr.cc/paper_files/paper/2024/hash/6c0e99d736da621403018ca7b32b1a4d-Abstract-Conference.html) |
| Instruction density and contextual position | IFScale uses keyword inclusion in report writing. Lost in the Middle examines relevant information position. Keep instruction density and placement effects distinct from the documented context window. | [Read the study](https://arxiv.org/abs/2507.11538) |
| Source placement under long context | Position effects in a source-retrieval study depend on its models, query placement and distractors. An operational prompt can still keep decisive evidence easy to locate. | [Read the study](https://aclanthology.org/2024.tacl-1.9/) |
| Review and revision | One family of studies reports gains with feedback/refinement in its tasks. Another reports loss of correctness with intrinsic self-correction. A known-good and seeded-fault case reveal independent failure modes. | [Read the study](https://arxiv.org/abs/2303.17651v2) |
| Intrinsic revision | Use an independently grounded objection and verify surviving facts after any revision. The cited reasoning study's conditions do not establish an exact current model's reaction. | [Read the study](https://arxiv.org/abs/2310.01798) |

## Reporting a prompt comparison

Record the prompt revision, input identifiers, model and settings, baseline, acceptance checks, observed results and known limitations. Use [TITAN-WORKFLOW](TITAN-WORKFLOW.py) to maintain the evidence record. The utility verifies file integrity and recorded references; the actual performance evaluation requires independent task-specific checks.
