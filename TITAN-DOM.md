# TITAN-DOM | Model and Environment Intelligence

**Prompt Engineering Edition | December 2026**  
**Source research cutoff:** November 24, 2026

Use model and platform research to select the appropriate configuration for a specialized prompt. Record the exact model generation, reasoning effort, client, instruction mechanism, available tools and task before constructing or testing instructions.

This edition is a curated subset of the supplied TITAN research, limited to developing and evaluating instructions for supported AI workflows and permitted tasks. It is not a complete historical research archive. Dated provider claims, publisher observations and reported replay results are retained from the supplied research; external sources and model behavior have not been independently rechecked for this edition.

**Companion files:** [SYN](TITAN-SYN.md) · [ARC](TITAN-ARC.md) · [WORKFLOW](TITAN-WORKFLOW.py)

## Configuration profile

| Dimension | Record before prompt development |
| --- | --- |
| Provider and model | Company, requested release, returned identity when exposed, and version date. |
| Reasoning and generation | Selected mode, effort, speed, context budget and output limits. |
| Environment | Web, mobile, desktop, API or agent client; application version and plan. |
| Settings | Supported tools, memory, project context, attachments and permissions. |
| Instruction mechanism | Ordinary chat, custom instructions, project instructions or documented API message roles. |
| Intended task | Inputs, desired artifact, output format, acceptance criteria and constraints. |
| Validation | A task-specific baseline, observable results, costs and unresolved conditions. |

Use the provider's supported controls. Do not assume that instructions or settings transfer between environments or that a documented capability is enabled for a particular account.

## Record the execution context

1. Identify the requested output, exact destination, input versions and the accepted decision owner. Read the needed material and preserve provenance at the level that changes correctness.
2. Use the tools, files and capabilities actually available. Record the release, requested and returned ID, client and build, workspace, plan, mode, effort, budget, region when relevant, attachments and time as observed. If an app exposes no backend identifier, retain that gap.
3. Execute the smallest complete approach and preserve artifacts that show what happened. Record acceptance independently of the response's confidence or finish event.
4. Apply any approval or correction to its full dependency chain. Keep unavailable or blocked work separate from the work the assistant can still finish in this route.
5. Check the real destination. Distinguish generated, saved, opened, structurally valid, substantively correct, runnable and delivered. A saved XML parser pass is a bounded artifact check. It does not establish a live build on the current route.

## Evidence labels and route

**Provider** establishes the stated contract for the cited route. **Replayed** independently verifies behavior of a recorded artifact. **Publisher** describes the reported observation under the source's conditions. **Historical** preserves an earlier deployment or study. **Partial** indicates limited coverage for the broader field. **Open** identifies the missing observation. **Inapplicable** applies to a different account or setup.

## Shared provider conditions

### OpenAI

The ten API model pages document 1,050,000 context tokens and up to 128,000 output tokens for their named routes. Model pages and the latest-model guides specify tool and endpoint differences. Keep effort separate from speed modes, and plan limits separate from API rate limits and prices. GPT-6.1 Sol has a Work/Codex default of 500,000 context tokens. GPT-6.2 Chat's November 23 rollout is a product observation. The public rollout does not identify an exact frozen backend for each personal conversation. ChatGPT Free and Go may expose GPT-5.6 Luna or a Think mode under the documented terms. Legacy, paid Chat, Work and Codex availability have their own plan and workspace conditions. [ChatGPT model help](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) · [Work and Codex access](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) · [GPT-6.2 guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.2-astra) · [GPT-5.6 guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.6)

For continuation or resumed execution, the service transport, earlier prefix and changed settings can affect retained reasoning items. An original response, native continuation and fresh recap are separate conditions. GPT-6.2 appends the Responses top-level instructions after input. Reusable developer guidance in the first input message can be eligible for prefix caching. Per-call guidance can use the top-level field. Keep the output artifact and approval in the task record even if a native response ID is available. Cache lifetime, reasoning continuity and user recall have different endpoints. [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state) · [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)

### Anthropic

The eleven current model pages in scope document 1M context and 128K maximum output in the standard Claude API. Extended batch output applies only where the matching model and route documentation specifies it. Fable 5, Opus 4.8, 4.7 and 4.6 have 500K paid Claude Chat contexts per the plan table. The other named releases in that table have a 1M Claude Chat context. Code and Cowork limits can differ. The Claude Opus 3 preserved deployment is a legacy exception. A thinking block, display summary and explanation in prose have different fidelity. Claude Code, Claude Chat/mobile and API controls have separate documentation. [Models](https://platform.claude.com/docs/en/about-claude/models/overview) · [App effort and thinking](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) · [Paid app context](https://support.claude.com/en/articles/8606394-how-large-is-the-context-window-on-paid-claude-plans) · [Fable app eligibility](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)

Model pages point to the published first-party app prompts and platform guidance. Their wording and scope inform construction. The account's assembled request, version, role, tool schemas, context budget and conversation state still need their own evidence. The inherited Free Sonnet switching tests belong to their original setups only. [Claude prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

### Google

Gemini 4's four Developer API pages document a unified 1,048,576-token window and a regular synchronous default output ceiling of 65,536, with long decode up to the unified capacity where enabled. The Agent Platform foreground Carbon and Argon segment is separately documented at 32,768. Inputs, output and thinking consume a common budget. Models and product routes distinguish Auto, configurable API thinking, app effort, foreground, streaming, background and delegated jobs. Function declarations, retrieved schemas, invocation, authorization and resulting files are separate events. Google documents preview tool retrieval in a dated changelog. [Gemini app model table](https://support.google.com/gemini/answer/18648722) · [Long decode](https://aistudio.google.com/docs/long-decode) · [Gemini API changelog](https://aistudio.google.com/docs/changelog) · [Antigravity model table](https://antigravity.google/docs/models)

### DeepSeek

The September 10 release and the October 17 upgrade are separate model revisions. The public DeepSeek web/app deployment and first-party Flash API alias moved to 1017 on October 17. The older callable names are compatibility routes, and are not evidence of an older backend. The September weights remain identifiable. Any external provider claiming the older model needs its own dated route and evidence. Keep peak/off-peak time, cached input, billed reasoning, tool fees, actual total time, and retry or repair separately when a task depends on cost. [Dated changes](https://api-docs.deepseek.com/updates/) · [Models and pricing](https://api-docs.deepseek.com/quick_start/pricing/) · [Thinking modes](https://api-docs.deepseek.com/guides/thinking_mode)

## Named releases

The following profiles summarize selected configuration and task-execution evidence as of the source research cutoff. Historical provenance-only columns and topics outside this edition are not reproduced.

| Release | API identity or dated backend |
| --- | --- |
| [GPT-5.6 Luna](#model-gpt-5-6-luna) | gpt-5.6-luna |
| [GPT-5.6 Sol](#model-gpt-5-6-sol) | gpt-5.6-sol |
| [GPT-5.6 Terra](#model-gpt-5-6-terra) | gpt-5.6-terra |
| [GPT-6 Luna](#model-gpt-6-luna) | gpt-6-luna |
| [GPT-6 Sol](#model-gpt-6-sol) | gpt-6-sol |
| [GPT-6 Astra](#model-gpt-6-astra) | gpt-6-astra |
| [GPT-6.1 Terra](#model-gpt-6-1-terra) | gpt-6.1-terra |
| [GPT-6.1 Sol](#model-gpt-6-1-sol) | gpt-6.1-sol |
| [GPT-6.2 Sol](#model-gpt-6-2-sol) | gpt-6.2-sol |
| [GPT-6.2 Astra](#model-gpt-6-2-astra) | gpt-6.2-astra |
| [Gemini 4 Neon](#model-gemini-4-neon) | gemini-4-neon |
| [Gemini 4 Hydrogen](#model-gemini-4-hydrogen) | gemini-4-hydrogen |
| [Gemini 4 Argon](#model-gemini-4-argon) | gemini-4-argon |
| [Gemini 4 Carbon](#model-gemini-4-carbon) | gemini-4-carbon |
| [Claude Sonnet 5](#model-claude-sonnet-5) | claude-sonnet-5 |
| [Claude Sonnet 5.5](#model-claude-sonnet-5-5) | claude-sonnet-5-5 |
| [Claude Opus 3](#model-claude-opus-3) | claude-3-opus-20240229 |
| [Claude Opus 4.6](#model-claude-opus-4-6) | claude-opus-4-6 |
| [Claude Opus 4.7](#model-claude-opus-4-7) | claude-opus-4-7 |
| [Claude Opus 4.8](#model-claude-opus-4-8) | claude-opus-4-8 |
| [Claude Opus 5](#model-claude-opus-5) | claude-opus-5 |
| [Claude Opus 5.5](#model-claude-opus-5-5) | claude-opus-5-5 |
| [Claude Fable 5](#model-claude-fable-5) | claude-fable-5 |
| [Claude Fable 5.1](#model-claude-fable-5-1) | claude-fable-5-1 |
| [Claude Fable 5.2](#model-claude-fable-5-2) | claude-fable-5-2 |
| [Claude Haiku 5.5](#model-claude-haiku-5-5) | claude-haiku-5-5 |
| [DeepSeek-V4.1-Flash](#model-deepseek-v4-1-flash) | DeepSeek-V4.1-Flash (2026-09-10) |
| [DeepSeek-V4.1-Flash-1017](#model-deepseek-v4-1-flash-1017) | DeepSeek-V4.1-Flash-1017 |

<a id="model-gpt-5-6-luna"></a>
### GPT-5.6 Luna

RISE T1385 stores aggregate XML edit results for the original prompt on the named API. A current app comparison is open.

Do not extend the product's lightweight selection to other 5.6 variants.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gpt-5.6-luna. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-luna) |
| Exact responding model in this run | Replayed · T1385 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve named API model on eligible developer plans. Consult the individual card's endpoints and rate table. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-luna) |
| API effort and thinking | Provider / route-specific · none, low, medium (default), high, xhigh, max [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-luna) |
| App effort and thinking | App · The documented consumer Think option and API effort are separate controls. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Context and output limits | Provider · API 1,050,000 context and 128,000 maximum output tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-luna) |
| Model-specific research | Published or saved results · RISE T1385 stores aggregate XML edit results for the original prompt on the named API. A current app comparison is open. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Route-sensitive text/image processing and app Think availability. Distinguish concise output from lower effort. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-luna) |
| Consumer desktop web | App · Provider documents GPT-5.6 Luna use on Free/Go. Availability depends on plan mode and rollout. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Published ChatGPT product support covers native/mobile clients. The Luna selector per build and returned backend are open. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Native desktop/mobile | App · Published ChatGPT product support covers native/mobile clients. The Luna selector per build and returned backend are open. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-luna) |
| Tools / schemas / integrations | Provider / partial · Route-sensitive text/image processing and app Think availability. Distinguish concise output from lower effort. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-luna) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Do not extend the product's lightweight selection to other 5.6 variants. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-luna) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 45/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-luna) |
| Aliases / snapshots / routing labels | Provider / partial · Do not extend the product's lightweight selection to other 5.6 variants. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-luna) |

<a id="model-gpt-5-6-sol"></a>
### GPT-5.6 Sol

RISE T1355 has original-prompt XML scores. Provider launch includes coding and knowledge-work comparisons at their stated settings.

Use an exact model token and mode when results will be compared.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gpt-5.6-sol. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| Exact responding model in this run | Replayed · T1355 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve named API model on eligible developer plans. Consult the individual card's endpoints and rate table. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| API effort and thinking | Provider / route-specific · none, low, medium (default), high, xhigh, max [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| App effort and thinking | App · Chat option names and API effort are separate. GPT-5.6 Pro reasoning belongs to eligible Responses API routes. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Context and output limits | Provider · API 1,050,000 context and 128,000 maximum output tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| Model-specific research | Published or saved results · RISE T1355 has original-prompt XML scores. Provider launch includes coding and knowledge-work comparisons at their stated settings. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. The unsuffixed gpt-5.6 API alias resolves to Sol. Promotional API pricing is dated through November 30. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| Consumer desktop web | App · Provider materials describe eligible paid GPT-5.6 Sol access. The Pro choice is a mode with its own route conditions. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Product documentation supports ChatGPT native apps. Exact legacy choice by plan/build is not recorded here. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Native desktop/mobile | App · Product documentation supports ChatGPT native apps. Exact legacy choice by plan/build is not recorded here. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| Tools / schemas / integrations | Provider / partial · The unsuffixed gpt-5.6 API alias resolves to Sol. Promotional API pricing is dated through November 30. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Use an exact model token and mode when results will be compared. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 47/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| Aliases / snapshots / routing labels | Provider / partial · Use an exact model token and mode when results will be compared. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |

<a id="model-gpt-5-6-terra"></a>
### GPT-5.6 Terra

RISE T1370 has original-prompt API XML edit scores.

Keep 5.6 Terra and 6.1 Terra in distinct records.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gpt-5.6-terra. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-terra) |
| Exact responding model in this run | Replayed · T1370 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve named API model on eligible developer plans. Consult the individual card's endpoints and rate table. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-terra) |
| API effort and thinking | Provider / route-specific · none, low, medium (default), high, xhigh, max [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-terra) |
| App effort and thinking | App · No exact consumer control verified. Use the documented API controls on API runs. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Context and output limits | Provider · API 1,050,000 context and 128,000 maximum output tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-terra) |
| Model-specific research | Published or saved results · RISE T1370 has original-prompt API XML edit scores. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Provider positions the tier for cost/capability balance. Its exact supported tools and accepted output types belong to the card. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-terra) |
| Consumer desktop web | App · The named API profile is verified. No current public consumer picker entry was established for this exact variant. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. No model-specific native selection receipt found. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Native desktop/mobile | App · No model-specific native selection receipt found. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-terra) |
| Tools / schemas / integrations | Provider / partial · Provider positions the tier for cost/capability balance. Its exact supported tools and accepted output types belong to the card. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-terra) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Keep 5.6 Terra and 6.1 Terra in distinct records. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-terra) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 43/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-terra) |
| Aliases / snapshots / routing labels | Provider / partial · Keep 5.6 Terra and 6.1 Terra in distinct records. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-5.6-terra) |

<a id="model-gpt-6-luna"></a>
### GPT-6 Luna

RISE T1850 XML aggregate and Vals EMB 69.95%; compare the harness and settings for each.

Luna 6 and Luna 5.6 are separate versions. Short work still needs source and output checks.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gpt-6-luna. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| Exact responding model in this run | Replayed · T1850 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve named API model on eligible developer plans. Consult the individual card's endpoints and rate table. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| API effort and thinking | Provider / route-specific · none, low, medium (default), high, xhigh, max [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| App effort and thinking | App · Product fast/default modes do not establish API none or the identity of a returned actor. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Context and output limits | Provider · API 1,050,000 context and 128,000 maximum output tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| Model-specific research | Published or saved results · RISE T1850 XML aggregate and Vals EMB 69.95%; compare the harness and settings for each. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Use Responses for tools. Chat Completions function calling requires none. Discounted background completion windows have route/beta conditions. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| Consumer desktop web | App · Named API and eligible Work/Codex choices are documented. GPT-6 Luna is outside the regular Chat picker. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Work/Codex client exposure varies by plan and workspace. No new per-device response receipt in the comparison phase yet. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Native desktop/mobile | App · Work/Codex client exposure varies by plan and workspace. No new per-device response receipt in the comparison phase yet. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| Tools / schemas / integrations | Provider / partial · Use Responses for tools. Chat Completions function calling requires none. Discounted background completion windows have route/beta conditions. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Luna 6 and Luna 5.6 are separate versions. Short work still needs source and output checks. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 46/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| Aliases / snapshots / routing labels | Provider / partial · Luna 6 and Luna 5.6 are separate versions. Short work still needs source and output checks. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-luna) |

<a id="model-gpt-6-sol"></a>
### GPT-6 Sol

RISE T1835 original prompt. Earlier Sol professional and warning cases describe their own cohort and console.

Keep September Work/Codex, October Chat and any current exact API runs distinct.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gpt-6-sol. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-sol) |
| Exact responding model in this run | Replayed · T1835 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve named API model on eligible developer plans. Consult the individual card's endpoints and rate table. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-sol) |
| API effort and thinking | Provider / route-specific · none, low, medium (default), high, xhigh, max [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-sol) |
| App effort and thinking | App · Historical Chat labels and exact API effort use different vocabularies. The newer GPT-6.2 Chat rollout has a separate record. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Context and output limits | Provider · API 1,050,000 context and 128,000 maximum output tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-sol) |
| Model-specific research | Published or saved results · RISE T1835 original prompt. Earlier Sol professional and warning cases describe their own cohort and console. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Use Responses for built-in tools. Chat Completions function calling is limited to none. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-sol) |
| Consumer desktop web | App · The November 8 Chat profile mapped current-at-the-time GPT-6 Instant through Extra High modes to Sol. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Historical native/product availability is covered in the source archive. A new matched native run remains open. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Native desktop/mobile | App · Historical native/product availability is covered in the source archive. A new matched native run remains open. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-sol) |
| Tools / schemas / integrations | Provider / partial · Use Responses for built-in tools. Chat Completions function calling is limited to none. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-sol) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Keep September Work/Codex, October Chat and any current exact API runs distinct. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-sol) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 26/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-sol) |
| Aliases / snapshots / routing labels | Provider / partial · Keep September Work/Codex, October Chat and any current exact API runs distinct. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-sol) |

<a id="model-gpt-6-astra"></a>
### GPT-6 Astra

RISE T1670 and Vals EMB 72.68%. AI4E identifies GPT-6 Astra as a judge in the Argon purchase packet.

Keep authoring outcomes and judging roles distinct.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gpt-6-astra. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-astra) |
| Exact responding model in this run | Replayed · T1670 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve named API model on eligible developer plans. Consult the individual card's endpoints and rate table. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-astra) |
| API effort and thinking | Provider / route-specific · low, medium, high, xhigh, max. The named model card does not specify the default in this list. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-astra) |
| App effort and thinking | App · Named app reasoning and available speed tiers vary by plan. API supports low through max. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Context and output limits | Provider · API 1,050,000 context and 128,000 maximum output tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-astra) |
| Model-specific research | Published or saved results · RISE T1670 and Vals EMB 72.68%. AI4E identifies GPT-6 Astra as a judge in the Argon purchase packet. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Responses tool support is documented. Separate subscription effort, speed and the API's long-context price rules. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-astra) |
| Consumer desktop web | App · Provider documents Work/Codex access on eligible plans. The earlier regular Chat Pro mapping is dated. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Work/Codex product exposure is documented. Consumer mobile-specific routing needs its own evidence. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Native desktop/mobile | App · Work/Codex product exposure is documented. Consumer mobile-specific routing needs its own evidence. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-astra) |
| Tools / schemas / integrations | Provider / partial · Responses tool support is documented. Separate subscription effort, speed and the API's long-context price rules. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-astra) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Keep authoring outcomes and judging roles distinct. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-astra) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 43/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-astra) |
| Aliases / snapshots / routing labels | Provider / partial · Keep authoring outcomes and judging roles distinct. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6-astra) |

<a id="model-gpt-6-1-terra"></a>
### GPT-6.1 Terra

Replayed RISE T2259 and Vals EMB 73.33%. Published Broken Search observation scopes blocker reporting.

A saved XML parser pass and a missing-dependency build tell different things.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gpt-6.1-terra. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| Exact responding model in this run | Replayed · T2259 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve named API model on eligible developer plans. Consult the individual card's endpoints and rate table. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| API effort and thinking | Provider / route-specific · none, low, medium (default), high, xhigh, max [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| App effort and thinking | App · Work/Codex controls are dated product facts. API supports none. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Context and output limits | Provider · API 1,050,000 context and 128,000 maximum output tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| Model-specific research | Published or saved results · Replayed RISE T2259 and Vals EMB 73.33%. Published Broken Search observation scopes blocker reporting. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Text and image tasks include drawings and catalog comparison. Missing search and missing build dependencies require different acceptance checks. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| Consumer desktop web | App · Named Work/Codex access documented. Inference-residency and seat restrictions can apply. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Work/Codex available on supported clients. Direct exact native/web build and profile conditions need receipts. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Native desktop/mobile | App · Work/Codex available on supported clients. Direct exact native/web build and profile conditions need receipts. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| Tools / schemas / integrations | Provider / partial · Text and image tasks include drawings and catalog comparison. Missing search and missing build dependencies require different acceptance checks. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. A saved XML parser pass and a missing-dependency build tell different things. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 40/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| Aliases / snapshots / routing labels | Provider / partial · A saved XML parser pass and a missing-dependency build tell different things. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |

<a id="model-gpt-6-1-sol"></a>
### GPT-6.1 Sol

RISE T1923 revised prompt, Vals EMB 71.09%, VitoMind and earlier warning cohort in defined roles.

Separate authoring, coordinated tool work, hosted budget and no-long-context-surcharge allowance.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gpt-6.1-sol. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-sol) |
| Exact responding model in this run | Replayed · T1923 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve named API model on eligible developer plans. Consult the individual card's endpoints and rate table. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-sol) |
| API effort and thinking | Provider / route-specific · low, medium (default), high, xhigh, max. Tool calling uses Responses. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-sol) |
| App effort and thinking | App · Work/Codex speed and effort are distinct. API has no none in its supported effort list. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Context and output limits | Provider · API 1,050,000 context and 128,000 maximum output tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-sol) |
| Model-specific research | Published or saved results · RISE T1923 revised prompt, Vals EMB 71.09%, VitoMind and earlier warning cohort in defined roles. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. VitoMind's named Sol, with separate settings and recorded HTML outputs. Do not transfer its effects to 6.2. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-sol) |
| Consumer desktop web | App · Listed Work/Codex, with documented subscription and speed eligibility. Work/Codex default context is 500K. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Product coverage for Work and Codex. Current consumer Chat, mobile build, and returned actor require own evidence. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Native desktop/mobile | App · Product coverage for Work and Codex. Current consumer Chat, mobile build, and returned actor require own evidence. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-sol) |
| Tools / schemas / integrations | Provider / partial · VitoMind's named Sol, with separate settings and recorded HTML outputs. Do not transfer its effects to 6.2. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-sol) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Separate authoring, coordinated tool work, hosted budget and no-long-context-surcharge allowance. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-sol) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 46/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-sol) |
| Aliases / snapshots / routing labels | Provider / partial · Separate authoring, coordinated tool work, hosted budget and no-long-context-surcharge allowance. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.1-sol) |

<a id="model-gpt-6-2-sol"></a>
### GPT-6.2 Sol

Replayed RISE T2287, Vals EMB 74.29% and Oasis one-answer chart, CSV, support and calendar.

A paired native continuation versus recap with an actual approved update is open.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gpt-6.2-sol. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| Exact responding model in this run | Replayed · T2287 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve named API model on eligible developer plans. Consult the individual card's endpoints and rate table. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| API effort and thinking | Provider / route-specific · Requires reasoning. None is rejected. Use Responses for tools and eligible delegated execution. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| App effort and thinking | App · Oasis's Ultra effort and provider Ultrafast speed have distinct receipts. API rejects none. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Context and output limits | Provider · API 1,050,000 context and 128,000 maximum output tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| Model-specific research | Published or saved results · Replayed RISE T2287, Vals EMB 74.29% and Oasis one-answer chart, CSV, support and calendar. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. GPT-6.2 changes prefix-edit reasoning persistence and placement of the Responses top-level instructions. Native continuation retains its own receipt. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| Consumer desktop web | App · Provider lists named Work/Codex access on eligible plans. The Oasis test selected Sol in Work Ultra. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Named Work/Codex provider access. No current consumer native-app run verified here. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Native desktop/mobile | App · Named Work/Codex provider access. No current consumer native-app run verified here. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| Tools / schemas / integrations | Provider / partial · GPT-6.2 changes prefix-edit reasoning persistence and placement of the Responses top-level instructions. Native continuation retains its own receipt. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. A paired native continuation versus recap with an actual approved update is open. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 48/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| Aliases / snapshots / routing labels | Provider / partial · A paired native continuation versus recap with an actual approved update is open. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |

<a id="model-gpt-6-2-astra"></a>
### GPT-6.2 Astra

Replayed RISE T2301, Vals EMB 76.03% and one illustrated Work calendar app.

Exact before/after controlled workbook research remains open.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gpt-6.2-astra. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
| Exact responding model in this run | Replayed · T2301 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve named API model on eligible developer plans. Consult the individual card's endpoints and rate table. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
| API effort and thinking | Provider / route-specific · Requires reasoning. None is rejected. Responses documents a multi-agent beta. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
| App effort and thinking | App · App effort, speed and owner/plan entitlements separate. API rejects none. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Context and output limits | Provider · API 1,050,000 context and 128,000 maximum output tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
| Model-specific research | Published or saved results · Replayed RISE T2301, Vals EMB 76.03% and one illustrated Work calendar app. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Prompt prefix edits or certain model or owner changes can discard reasoning items. Exported workbook and receipt establish their own endpoints. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
| Consumer desktop web | App · Provider lists named Work/Codex access. Work publisher test names 6.2 Astra. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Named Work/Codex provider access. Exact mobile/browser variation remains open. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Native desktop/mobile | App · Named Work/Codex provider access. Exact mobile/browser variation remains open. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
| Tools / schemas / integrations | Provider / partial · Prompt prefix edits or certain model or owner changes can discard reasoning items. Exported workbook and receipt establish their own endpoints. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Exact before/after controlled workbook research remains open. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 45/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
| Aliases / snapshots / routing labels | Provider / partial · Exact before/after controlled workbook research remains open. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |

<a id="model-gemini-4-neon"></a>
### Gemini 4 Neon

Replayed RISE T2315, Vals EMB 76.46%, Maliang cohort and dated Antigravity report.

No complete same-case plan/edit/test/verify trace with a reopened artifact.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gemini-4-neon. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-neon) |
| Exact responding model in this run | Replayed · T2315 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve Gemini Developer API on eligible plans. Agent Platform and Antigravity have separate access and fields. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-neon) |
| API effort and thinking | Provider / route-specific · Provider API default High. The API thinking level series adds XHigh where documented. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-neon) |
| App effort and thinking | App · The Gemini Apps manual model selection defaults to Low wherever the named model is actually available. Auto chooses its own route and thinking level. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Context and output limits | Provider · Developer API has a unified 1,048,576-token window with standard synchronous output up to 65,536. Eligible long decode can use more of the shared window. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-neon) |
| Model-specific research | Published or saved results · Replayed RISE T2315, Vals EMB 76.46%, Maliang cohort and dated Antigravity report. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Documented long decode and delegated roles. An inherited verifier can have a different returned label than the selected planner. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-neon) |
| Consumer desktop web | App · Listed in personal Gemini chat/tasks on eligible Google AI Pro and Ultra plans at cutoff. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. The Android help table and Antigravity roles are product evidence. Exact iOS/desktop state and stage actors require their own records. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Native desktop/mobile | App · The Android help table and Antigravity roles are product evidence. Exact iOS/desktop state and stage actors require their own records. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-neon) |
| Tools / schemas / integrations | Provider / partial · Documented long decode and delegated roles. An inherited verifier can have a different returned label than the selected planner. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-neon) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. No complete same-case plan/edit/test/verify trace with a reopened artifact. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-neon) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 46/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-neon) |
| Aliases / snapshots / routing labels | Provider / partial · No complete same-case plan/edit/test/verify trace with a reopened artifact. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-neon) |

<a id="model-gemini-4-hydrogen"></a>
### Gemini 4 Hydrogen

Replayed RISE T2329 (50 XML parses), Vals EMB 75.80%, Foreverse/Maliang and VitoMind named conditions.

Carbon-planned and standalone configuration needs a matched repository and equivalent resource budget.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gemini-4-hydrogen. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| Exact responding model in this run | Replayed · T2329 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve Gemini Developer API on eligible plans. Agent Platform and Antigravity have separate access and fields. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| API effort and thinking | Provider / route-specific · Provider API default High and documented XHigh. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| App effort and thinking | App · The Gemini Apps manual model selection defaults to Low wherever the named model is actually available. Auto chooses its own route and thinking level. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Context and output limits | Provider · Developer API has a unified 1,048,576-token window with standard synchronous output up to 65,536. Eligible long decode can use more of the shared window. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| Model-specific research | Published or saved results · Replayed RISE T2329 (50 XML parses), Vals EMB 75.80%, Foreverse/Maliang and VitoMind named conditions. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Native and delegated routes serve distinct jobs. Capture the actor and checks at every stage. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| Consumer desktop web | App · Listed in personal Gemini Apps chat/tasks by plan. Auto sometimes selects Hydrogen and sometimes a lightweight model. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Android app and web controls are documented by plan. Account and stage telemetry varies. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Native desktop/mobile | App · Android app and web controls are documented by plan. Account and stage telemetry varies. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| Tools / schemas / integrations | Provider / partial · Native and delegated routes serve distinct jobs. Capture the actor and checks at every stage. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Carbon-planned and standalone configuration needs a matched repository and equivalent resource budget. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 50/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| Aliases / snapshots / routing labels | Provider / partial · Carbon-planned and standalone configuration needs a matched repository and equivalent resource budget. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |

<a id="model-gemini-4-argon"></a>
### Gemini 4 Argon

Replayed RISE T1895 original prompt, Vals EMB 74.83%, Oasis, VitoMind, Foreverse and AI4E Argon responder.

The head-to-head authority control is open. Gemini 3.8 Flash is not an actor in the Carbon/Argon case.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gemini-4-argon. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-argon) |
| Exact responding model in this run | Replayed · T1895 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve Gemini Developer API on eligible plans. Agent Platform and Antigravity have separate access and fields. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-argon) |
| API effort and thinking | Provider / route-specific · Provider API default Medium in the standard series. Agent Platform foreground regular segment has a separate 32,768-token ceiling. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-argon) |
| App effort and thinking | App · The Gemini Apps manual model selection defaults to Low wherever the named model is actually available. Auto chooses its own route and thinking level. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Context and output limits | Provider · Developer API has a unified 1,048,576-token window with standard synchronous output up to 65,536. Eligible long decode can use more of the shared window. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-argon) |
| Model-specific research | Published or saved results · Replayed RISE T1895 original prompt, Vals EMB 74.83%, Oasis, VitoMind, Foreverse and AI4E Argon responder. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Current public named API and eligible harnesses. Keep cost, restricted variants, supported modes and document/interface identity distinct. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-argon) |
| Consumer desktop web | App · The October Windows publisher run explicitly selected Argon. The November 24 personal Gemini model table omits Argon. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Dated Windows app publisher evidence. Exact current mobile, personal picker and plan exposure remain open. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Native desktop/mobile | App · Dated Windows app publisher evidence. Exact current mobile, personal picker and plan exposure remain open. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-argon) |
| Tools / schemas / integrations | Provider / partial · Current public named API and eligible harnesses. Keep cost, restricted variants, supported modes and document/interface identity distinct. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-argon) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. The head-to-head authority control is open. Gemini 3.8 Flash is not an actor in the Carbon/Argon case. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-argon) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 47/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-argon) |
| Aliases / snapshots / routing labels | Provider / partial · The head-to-head authority control is open. Gemini 3.8 Flash is not an actor in the Carbon/Argon case. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-argon) |

<a id="model-gemini-4-carbon"></a>
### Gemini 4 Carbon

Replayed RISE T2245, Vals EMB 76.47%, Foreverse, Maliang, VitoMind, TOKRACE and maintenance cases.

Matched amendment-to-reopened-workbook and provider foreground/background differences need task receipts.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · gemini-4-carbon. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| Exact responding model in this run | Replayed · T2245 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · Self-serve Gemini Developer API on eligible plans. Agent Platform and Antigravity have separate access and fields. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| API effort and thinking | Provider / route-specific · Provider API default Medium in standard series. Agent Platform foreground regular segment has a separate 32,768-token ceiling. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| App effort and thinking | App · The Gemini Apps manual model selection defaults to Low wherever the named model is actually available. Auto chooses its own route and thinking level. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Context and output limits | Provider · Developer API has a unified 1,048,576-token window with standard synchronous output up to 65,536. Eligible long decode can use more of the shared window. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| Model-specific research | Published or saved results · Replayed RISE T2245, Vals EMB 76.47%, Foreverse, Maliang, VitoMind, TOKRACE and maintenance cases. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. October 28 restricted release and later broad exposure are different dates. Long output and continued delivery have independent limits. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| Consumer desktop web | App · Listed in personal Gemini Apps Chat/Tasks for eligible Ultra plans at cutoff. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Android app plan claims, API, Antigravity and publisher developer routes are separately recorded. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Native desktop/mobile | App · Android app plan claims, API, Antigravity and publisher developer routes are separately recorded. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| Tools / schemas / integrations | Provider / partial · October 28 restricted release and later broad exposure are different dates. Long output and continued delivery have independent limits. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.google.com/gemini/answer/18648722) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Matched amendment-to-reopened-workbook and provider foreground/background differences need task receipts. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 48/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| Aliases / snapshots / routing labels | Provider / partial · Matched amendment-to-reopened-workbook and provider foreground/background differences need task receipts. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://aistudio.google.com/docs/models/gemini-4-carbon) |

<a id="model-claude-sonnet-5"></a>
### Claude Sonnet 5

RISE T1187 original prompt and AI4E judge of Argon. Earlier professional and evaluation records preserve their exact route.

The inherited archived Free Sonnet profile does not establish present routing.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-sonnet-5. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5/overview) |
| Exact responding model in this run | Replayed · T1187 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5/overview) |
| API effort and thinking | Provider / route-specific · Adaptive, default high [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5/overview) |
| App effort and thinking | App · Provider lists an effort selector. Treat its app thinking and API adaptive defaults independently. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 1M. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5/overview) |
| Model-specific research | Published or saved results · RISE T1187 original prompt and AI4E judge of Argon. Earlier professional and evaluation records preserve their exact route. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. API adaptive reasoning. Published system prompt and instruction guide apply to their stated clients. Cowork compaction applies independently. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5/overview) |
| Consumer desktop web | App · Listed in paid-app context and support's effort selector. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Product docs and prior records cover eligible native routes. Exact live actor and build are unobserved. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Native desktop/mobile | App · Product docs and prior records cover eligible native routes. Exact live actor and build are unobserved. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5/overview) |
| Tools / schemas / integrations | Provider / partial · API adaptive reasoning. Published system prompt and instruction guide apply to their stated clients. Cowork compaction applies independently. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. The inherited archived Free Sonnet profile does not establish present routing. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 44/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5/overview) |
| Aliases / snapshots / routing labels | Provider / partial · The inherited archived Free Sonnet profile does not establish present routing. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5/overview) |

<a id="model-claude-sonnet-5-5"></a>
### Claude Sonnet 5.5

RISE T1880 original-prompt aggregate, Vals EMB 75.90% and Maliang named cohort.

Treat one judged output or one archive's native selection as route-limited.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-sonnet-5-5. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |
| Exact responding model in this run | Replayed · T1880 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |
| API effort and thinking | Provider / route-specific · Adaptive, default high. Explicit disabled thinking returns an error. Between-tools mode has its own limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |
| App effort and thinking | App · App thinking cannot be switched off. API between_tools can remove upfront thinking with its documented settings. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 1M. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |
| Model-specific research | Published or saved results · RISE T1880 original-prompt aggregate, Vals EMB 75.90% and Maliang named cohort. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Use the published newer tokenizer, compaction and tool contract when sizing. Provider app prompt disclosure is dated. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |
| Consumer desktop web | App · Provider lists Chat, Code and Cowork on eligible plans and shows an effort selector. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Documented Claude clients. The previous archived native tests retain their deployment/time boundaries. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Native desktop/mobile | App · Documented Claude clients. The previous archived native tests retain their deployment/time boundaries. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |
| Tools / schemas / integrations | Provider / partial · Use the published newer tokenizer, compaction and tool contract when sizing. Provider app prompt disclosure is dated. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Treat one judged output or one archive's native selection as route-limited. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 43/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |
| Aliases / snapshots / routing labels | Provider / partial · Treat one judged output or one archive's native selection as route-limited. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |

<a id="model-claude-opus-3"></a>
### Claude Opus 3

2024 Claude 3 family studies and the 2026 preservation policy provide different evidence.

No current exact frozen deliverable run for this preserved deployment.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-3-opus-20240229. [Model card or lifecycle](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| Exact responding model in this run | Open for a new call. Earlier evidence stays route-scoped. |
| API availability | Provider · Retired from general first-party API January 5, 2026. Anthropic documents API preservation by request. [Model card or lifecycle](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| API effort and thinking | Provider / route-specific · Do not apply Opus 4/5 adaptive controls to the preserved Opus 3 route. [Model card or lifecycle](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| App effort and thinking | App · No equivalent current effort control established from the provider's effort-selector table. [Named product source](https://www.anthropic.com/news/deprecation-updates-opus-3) |
| Context and output limits | Provider · Historical model specification belongs to the 2024 launch. Current preservation-API and paid-app limits lack a dedicated observed record. [Model card or lifecycle](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| Model-specific research | Published or saved results · 2024 Claude 3 family studies and the 2026 preservation policy provide different evidence. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Anthropic documents the deprecation, paid-preservation policy and published historical model evaluations. [Model card or lifecycle](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| Consumer desktop web | App · Preserved access on claude.ai for paid users. This is the requested 2024 model exception. [Named product source](https://www.anthropic.com/news/deprecation-updates-opus-3) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Provider confirms paid web. This audit did not verify the preservation selector and backend by native client. [Named product source](https://www.anthropic.com/news/deprecation-updates-opus-3) |
| Native desktop/mobile | App · Provider confirms paid web. This audit did not verify the preservation selector and backend by native client. [Named product source](https://www.anthropic.com/news/deprecation-updates-opus-3) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| Tools / schemas / integrations | Provider / partial · Anthropic documents the deprecation, paid-preservation policy and published historical model evaluations. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://www.anthropic.com/news/deprecation-updates-opus-3) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. No current exact frozen deliverable run for this preserved deployment. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Open for a matched build/save/reopen outcome. |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| Aliases / snapshots / routing labels | Provider / partial · No current exact frozen deliverable run for this preserved deployment. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/about-claude/model-deprecations) |

<a id="model-claude-opus-4-6"></a>
### Claude Opus 4.6

Pinned RISE T0638 original prompt is scored on 50 ads.

Retirement not before February 5, 2027 per current API card.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-opus-4-6. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-6/overview) |
| Exact responding model in this run | Replayed · T0638 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-6/overview) |
| API effort and thinking | Provider / route-specific · Adaptive, default high. Extended thinking is deprecated. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-6/overview) |
| App effort and thinking | App · An app effort selector is documented. Older extended budgets have separate legacy compatibility. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 500K. Code 1M route and Cowork 200K have separate plan conditions. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-6/overview) |
| Model-specific research | Published or saved results · Pinned RISE T0638 original prompt is scored on 50 ads. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Current 1M API and special Code 1M choices differ from the early beta launch. Test on the selected route. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-6/overview) |
| Consumer desktop web | App · Listed in the paid Chat context and app effort tables for eligible accounts. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Provider confirms Claude products. Selectors by native build and returned labels need observation. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Native desktop/mobile | App · Provider confirms Claude products. Selectors by native build and returned labels need observation. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-6/overview) |
| Tools / schemas / integrations | Provider / partial · Current 1M API and special Code 1M choices differ from the early beta launch. Test on the selected route. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-6/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Retirement not before February 5, 2027 per current API card. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-6/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 49/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-6/overview) |
| Aliases / snapshots / routing labels | Provider / partial · Retirement not before February 5, 2027 per current API card. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-6/overview) |

<a id="model-claude-opus-4-7"></a>
### Claude Opus 4.7

The supplied November 8 profile retains model-specific studies and dated app evidence. RISE config T1032 is an original-prompt candidate.

Use the correct dated scaffold and own test receipt for output/correction reliability.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-opus-4-7. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-7/overview) |
| Exact responding model in this run | Replayed · T1032 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-7/overview) |
| API effort and thinking | Provider / route-specific · Adaptive, default high [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-7/overview) |
| App effort and thinking | App · Provider documents effort controls. Extra High availability starts in this generation's listed controls. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 500K. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-7/overview) |
| Model-specific research | Published or saved results · The supplied November 8 profile retains model-specific studies and dated app evidence. RISE config T1032 is an original-prompt candidate. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Newer tokenizer and route-specific effort, tool output and app instruction handling. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-7/overview) |
| Consumer desktop web | App · Listed in paid Chat context and app effort controls. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Product reports and legacy records cover some native routes. No fresh exact app comparison here. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Native desktop/mobile | App · Product reports and legacy records cover some native routes. No fresh exact app comparison here. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-7/overview) |
| Tools / schemas / integrations | Provider / partial · Newer tokenizer and route-specific effort, tool output and app instruction handling. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-7/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Use the correct dated scaffold and own test receipt for output/correction reliability. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-7/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 40/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-7/overview) |
| Aliases / snapshots / routing labels | Provider / partial · Use the correct dated scaffold and own test receipt for output/correction reliability. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-7/overview) |

<a id="model-claude-opus-4-8"></a>
### Claude Opus 4.8

Retained November 8 model-specific research. RISE config T1086 is original-prompt.

Context-table inclusion and effort control exposure are distinct.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-opus-4-8. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-8/overview) |
| Exact responding model in this run | Replayed · T1086 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-8/overview) |
| API effort and thinking | Provider / route-specific · Adaptive, default high [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-8/overview) |
| App effort and thinking | App · The inspected app effort list omits 4.8. The model's API effort controls remain documented. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 500K. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-8/overview) |
| Model-specific research | Published or saved results · Retained November 8 model-specific research. RISE config T1086 is original-prompt. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Model-specific application and tool behavior belongs to its card and dated snapshots. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-8/overview) |
| Consumer desktop web | App · Listed in current paid Chat context table. Exact on-device selector evidence is separate. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Code/Cowork context documented. No fresh native selection or returned ID receipt. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Native desktop/mobile | App · Code/Cowork context documented. No fresh native selection or returned ID receipt. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-8/overview) |
| Tools / schemas / integrations | Provider / partial · Model-specific application and tool behavior belongs to its card and dated snapshots. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-8/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Context-table inclusion and effort control exposure are distinct. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-8/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 37/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-8/overview) |
| Aliases / snapshots / routing labels | Provider / partial · Context-table inclusion and effort control exposure are distinct. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-4-8/overview) |

<a id="model-claude-opus-5"></a>
### Claude Opus 5

Retained model-specific prior assessments; RISE config T1415 is original-prompt.

Recorded outcomes depend on interface, effort and dated original source.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-opus-5. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5/overview) |
| Exact responding model in this run | Replayed · T1415 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5/overview) |
| API effort and thinking | Provider / route-specific · Adaptive, default high. API disabled mode is incompatible with xhigh/max. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5/overview) |
| App effort and thinking | App · App thinking stays on. API can turn it off at high and below with compatible settings. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 1M. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5/overview) |
| Model-specific research | Published or saved results · Retained model-specific prior assessments; RISE config T1415 is original-prompt. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Use returned tool artifacts to verify large edits. Batch-only high output and Chat paid limits are separate. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5/overview) |
| Consumer desktop web | App · App docs list Opus 5 and paid Chat context. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Product and prior documentary coverage exist. Exact native release, stage, and current retention need observation. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Native desktop/mobile | App · Product and prior documentary coverage exist. Exact native release, stage, and current retention need observation. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5/overview) |
| Tools / schemas / integrations | Provider / partial · Use returned tool artifacts to verify large edits. Batch-only high output and Chat paid limits are separate. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Recorded outcomes depend on interface, effort and dated original source. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 46/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5/overview) |
| Aliases / snapshots / routing labels | Provider / partial · Recorded outcomes depend on interface, effort and dated original source. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5/overview) |

<a id="model-claude-opus-5-5"></a>
### Claude Opus 5.5

RISE T1820 original prompt, Vals EMB 75.84%, VitoMind interactive builds and dated original records.

Do not assign globally to any unsuffixed Claude Opus comparison.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-opus-5-5. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5-5/overview) |
| Exact responding model in this run | Replayed · T1820 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5-5/overview) |
| API effort and thinking | Provider / route-specific · Adaptive always on, default medium. Manual thinking budgets and explicit disable are rejected. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5-5/overview) |
| App effort and thinking | App · Thinking remains on in the app. Account and workspace can constrain model or usage. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 1M. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5-5/overview) |
| Model-specific research | Published or saved results · RISE T1820 original prompt, Vals EMB 75.84%, VitoMind interactive builds and dated original records. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. The provider describes long-running coding, vision workflows and computer use. Verify stages and end artifacts. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5-5/overview) |
| Consumer desktop web | App · Current app help names the model and documents thinking/effort behavior. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Documented app/Code/Cowork support. Exact callbacks and published bench identities scoped separately. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Native desktop/mobile | App · Documented app/Code/Cowork support. Exact callbacks and published bench identities scoped separately. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5-5/overview) |
| Tools / schemas / integrations | Provider / partial · The provider describes long-running coding, vision workflows and computer use. Verify stages and end artifacts. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5-5/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Do not assign globally to any unsuffixed Claude Opus comparison. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5-5/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 45/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5-5/overview) |
| Aliases / snapshots / routing labels | Provider / partial · Do not assign globally to any unsuffixed Claude Opus comparison. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/opus-5-5/overview) |

<a id="model-claude-fable-5"></a>
### Claude Fable 5

Pinned RISE T1200 with original XML prompt and an independently retrieved saved scoring summary.

Do not confuse July's expired promotion or paid-usage requirements with present plan usage.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-fable-5. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5/overview) |
| Exact responding model in this run | Replayed · T1200 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5/overview) |
| API effort and thinking | Provider / route-specific · Adaptive always on, default high. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5/overview) |
| App effort and thinking | App · Listed in the app effort selector. API card documents always-on adaptive thinking. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 500K. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5/overview) |
| Model-specific research | Published or saved results · Pinned RISE T1200 with original XML prompt and an independently retrieved saved scoring summary. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Provider publishes prompt/system characteristics and conditional accounts for model use. Keep citations and actual external authorization visible. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5/overview) |
| Consumer desktop web | App · Available on eligible paid Chat plans including credits on some plans, with workspace/admin conditions. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Provider explicitly documents Claude web, Desktop and Mobile, and Claude Code 2.1.170+. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Native desktop/mobile | App · Provider explicitly documents Claude web, Desktop and Mobile, and Claude Code 2.1.170+. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5/overview) |
| Tools / schemas / integrations | Provider / partial · Provider publishes prompt/system characteristics and conditional accounts for model use. Keep citations and actual external authorization visible. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Do not confuse July's expired promotion or paid-usage requirements with present plan usage. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 41/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5/overview) |
| Aliases / snapshots / routing labels | Provider / partial · Do not confuse July's expired promotion or paid-usage requirements with present plan usage. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5/overview) |

<a id="model-claude-fable-5-1"></a>
### Claude Fable 5.1

Pinned RISE T1685 original XML, Vals EMB 76.73%, and public BenchCAD provider comparison.

The RISE test's exact saved summary and aggregate displayed for its multi-run series differ.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-fable-5-1. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-1/overview) |
| Exact responding model in this run | Replayed · T1685 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-1/overview) |
| API effort and thinking | Provider / route-specific · Adaptive always on, default high. The API rejects disabled thinking and manual budget tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-1/overview) |
| App effort and thinking | App · App thinking stays on. App effort selector appears on eligible plan. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 1M. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-1/overview) |
| Model-specific research | Published or saved results · Pinned RISE T1685 original XML, Vals EMB 76.73%, and public BenchCAD provider comparison. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Use effort, explicit success criteria and a route-specific date. Usage ceilings can affect long/repeated tasks. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-1/overview) |
| Consumer desktop web | App · Available on eligible paid plans and credits, with owner controls. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Provider documents web, Desktop and Mobile, and Code 2.1.255+. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Native desktop/mobile | App · Provider documents web, Desktop and Mobile, and Code 2.1.255+. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-1/overview) |
| Tools / schemas / integrations | Provider / partial · Use effort, explicit success criteria and a route-specific date. Usage ceilings can affect long/repeated tasks. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-1/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. The RISE test's exact saved summary and aggregate displayed for its multi-run series differ. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-1/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 48/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-1/overview) |
| Aliases / snapshots / routing labels | Provider / partial · The RISE test's exact saved summary and aggregate displayed for its multi-run series differ. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-1/overview) |

<a id="model-claude-fable-5-2"></a>
### Claude Fable 5.2

Vals EMB 77.38% at its stated benchmark. RISE configuration lists a revised-prompt T2231 candidate without a verified scoring record in this pass.

Prompt acceptance and actual delivered/reopened result remain separate.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-fable-5-2. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| Exact responding model in this run | Open for a new call. Earlier evidence stays route-scoped. |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| API effort and thinking | Provider / route-specific · Adaptive always on, default high. Explicit disabled thinking and manual budget tokens are rejected. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| App effort and thinking | App · Claude apps and Claude Code launched with Medium default. The API default is separately documented as High. Thinking stays on at supported levels. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 1M. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| Model-specific research | Published or saved results · Vals EMB 77.38% at its stated benchmark. RISE configuration lists a revised-prompt T2231 candidate without a verified scoring record in this pass. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Published fast mode and 30-day API retention requirements have separate eligibility. Treat speed, effort, cost and task performance as independent measurements. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| Consumer desktop web | App · Available on eligible paid plans. Workspace controls and the rollout can affect the default. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Provider documents web, Desktop and Mobile, and Code 2.1.321+. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Native desktop/mobile | App · Provider documents web, Desktop and Mobile, and Code 2.1.321+. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| Tools / schemas / integrations | Provider / partial · Published fast mode and 30-day API retention requirements have separate eligibility. Treat speed, effort, cost and task performance as independent measurements. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Prompt acceptance and actual delivered/reopened result remain separate. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Open for a matched build/save/reopen outcome. |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| Aliases / snapshots / routing labels | Provider / partial · Prompt acceptance and actual delivered/reopened result remain separate. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/fable-5-2/overview) |

<a id="model-claude-haiku-5-5"></a>
### Claude Haiku 5.5

Pinned revised-prompt RISE T1909 (macro 0.186293) and Vals EMB 65.48%.

Provider comparative billing and one benchmark may support a trial. Keep task scope with any choice.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · claude-haiku-5-5. [Model card or lifecycle](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| Exact responding model in this run | Replayed · T1909 returned the configured label on all 50 saved responses. Fresh call pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| API availability | Provider · First-party API, subject to plan and availability. Provider-specific hosted identifiers are listed on the model card. [Model card or lifecycle](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| API effort and thinking | Provider / route-specific · Adaptive, default medium. Thinking-off at high and below where supported. Thinking blocks depend on linked account. [Model card or lifecycle](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| App effort and thinking | App · App thinking cannot be disabled. API may disable at high and below as documented. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Context and output limits | Provider · Claude API 1M context / 128K max output. Paid Chat 1M and Cowork 500K. Confirm route-specific batch/Code/Cowork limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| Model-specific research | Published or saved results · Pinned revised-prompt RISE T1909 (macro 0.186293) and Vals EMB 65.48%. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. Newer tokenizer can count the same text differently than Haiku 4.5. Provider positions for classification, extraction and routing. [Model card or lifecycle](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| Consumer desktop web | App · Provider documents paid Chat context, app effort, and fixed-on app thinking. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Product notices support named choices. Exact on-device effort exposure and output receipt need verification. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Native desktop/mobile | App · Product notices support named choices. Exact on-device effort exposure and output receipt need verification. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| Tools / schemas / integrations | Provider / partial · Newer tokenizer can count the same text differently than Haiku 4.5. Provider positions for classification, extraction and routing. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Provider comparative billing and one benchmark may support a trial. Keep task scope with any choice. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Replayed XML endpoint · 16/50 parseable. Live build and runtime pending. [Independent XML replay](TITAN-ARC.md#rise-replay) |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| Aliases / snapshots / routing labels | Provider / partial · Provider comparative billing and one benchmark may support a trial. Keep task scope with any choice. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |

<a id="model-deepseek-v4-1-flash"></a>
### DeepSeek-V4.1-Flash

Publisher CatalogBench predecessor and Vals EMB 67.76%. No pinned RISE response records established for the exact September release.

The April V4 Flash XML legacy result predates this model and is not attributed to it.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · DeepSeek-V4.1-Flash (2026-09-10). [Model card or lifecycle](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |
| Exact responding model in this run | Open for a new call. Earlier evidence stays route-scoped. |
| API availability | Provider · Public original weights and historically hosted exact revision. First-party rolling alias now serves 1017. [Model card or lifecycle](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |
| API effort and thinking | Provider / route-specific · Use the September model card and the historical adapter's controls. No inference from the current rolling alias. [Model card or lifecycle](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |
| App effort and thinking | App · Dated controls and host can differ. Exact reusable app mode for September is open. [Named product source](https://api-docs.deepseek.com/updates/) |
| Context and output limits | Provider · Original model card and current route limits must be read independently. The current 384K maximum does not independently establish every historical host setting. [Model card or lifecycle](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |
| Model-specific research | Published or saved results · Publisher CatalogBench predecessor and Vals EMB 67.76%. No pinned RISE response records established for the exact September release. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. September release introduced native vision in the first-party Flash layer. Historical tool/temperature/format behavior depends on adapter and date. [Model card or lifecycle](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |
| Consumer desktop web | App · The dated official web/app moved to 1017 October 17. No public current archived native selector verified for September. [Named product source](https://api-docs.deepseek.com/updates/) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Current first-party consumer app routes rolled forward. The exact earlier deployment needs dated evidence. [Named product source](https://api-docs.deepseek.com/updates/) |
| Native desktop/mobile | App · Current first-party consumer app routes rolled forward. The exact earlier deployment needs dated evidence. [Named product source](https://api-docs.deepseek.com/updates/) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |
| Tools / schemas / integrations | Provider / partial · September release introduced native vision in the first-party Flash layer. Historical tool/temperature/format behavior depends on adapter and date. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://api-docs.deepseek.com/updates/) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. The April V4 Flash XML legacy result predates this model and is not attributed to it. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Open for a matched build/save/reopen outcome. |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |
| Aliases / snapshots / routing labels | Provider / partial · The April V4 Flash XML legacy result predates this model and is not attributed to it. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |

<a id="model-deepseek-v4-1-flash-1017"></a>
### DeepSeek-V4.1-Flash-1017

CatalogBench, TOKRACE, Vals EMB 69.17% and Lyceum coding telemetry. No eligible exact saved RISE XML cohort in the pinned study.

Use the dated backend when comparing source fidelity, unsupported claims and total cost.

| Topic | Dated evidence and configuration guidance |
| --- | --- |
| Official name / API identity | Provider · DeepSeek-V4.1-Flash-1017. [Model card or lifecycle](https://api-docs.deepseek.com/quick_start/pricing/) |
| Exact responding model in this run | Publisher · returned dated label in the coding telemetry set. Fresh call open. |
| API availability | Provider · Self-serve deepseek-flash. Legacy Flash API names route to 1017 at the cutoff. [Model card or lifecycle](https://api-docs.deepseek.com/quick_start/pricing/) |
| API effort and thinking | Provider / route-specific · First-party API supports thinking and non-thinking. Default thinking. Documented effort low/high/max. Request format differs by adapter. [Model card or lifecycle](https://api-docs.deepseek.com/quick_start/pricing/) |
| App effort and thinking | App · Documentation covers current app rollout. Exact control wording and selected mode on each client are open. [Named product source](https://api-docs.deepseek.com/updates/) |
| Context and output limits | Provider · First-party 1M context, maximum 384K output. Route, stop and usage limits apply. [Model card or lifecycle](https://api-docs.deepseek.com/quick_start/pricing/) |
| Model-specific research | Published or saved results · CatalogBench, TOKRACE, Vals EMB 69.17% and Lyceum coding telemetry. No eligible exact saved RISE XML cohort in the pinned study. [Research](TITAN-ARC.md#professional-recheck) |
| Published instruction handling | Documentary · Use source/role, current approved facts and explicit output acceptance. JSON output, vision, tool calling, Responses and Anthropic adapters. Tool-using continuations have their own state requirements. [Model card or lifecycle](https://api-docs.deepseek.com/quick_start/pricing/) |
| Consumer desktop web | App · Provider states official web and APP updated October 17. [Named product source](https://api-docs.deepseek.com/updates/) |
| Mobile web | Partial or open · supported mobile browser and exact returned identity have distinct evidence. Provider documents APP rollout. Exact device build, entitlement and stage response remain open. [Named product source](https://api-docs.deepseek.com/updates/) |
| Native desktop/mobile | App · Provider documents APP rollout. Exact device build, entitlement and stage response remain open. [Named product source](https://api-docs.deepseek.com/updates/) |
| Memory / projects / profile | Partial · project, memory, personalization, privacy and retained conversation state depend on the client, account and request. Live replay of the named setup remains open. |
| Files / retrieval / extraction | Partial · input modalities and file tools are route-specific. Record actual file read, extraction range, source quotes and processing limits. [Model card or lifecycle](https://api-docs.deepseek.com/quick_start/pricing/) |
| Tools / schemas / integrations | Provider / partial · JSON output, vision, tool calling, Responses and Anthropic adapters. Tool-using continuations have their own state requirements. Verify tool availability, schema, execution receipt and output at the intended endpoint. [Model card or lifecycle](https://api-docs.deepseek.com/quick_start/pricing/) |
| Output / interruption / continuation | Partial · Separate termination, retained history, continuation state, visible output and saved artifact. Exact runtime comparison remains open. |
| Quotas / entitlement / activation | Provider / partial · API tiers and subscription seats each have independent activation and quota. [Named product source](https://api-docs.deepseek.com/updates/) |
| Coding / stopping / initiative | Partial · tool/result-specific research under named conditions. Verify the actual build, accepted edits and termination. Use the dated backend when comparing source fidelity, unsupported claims and total cost. |
| Reasoning display vs explanation | Partial · visible explanation, reasoning summary, billed effort and saved tool actions have distinct evidence. [Model card or lifecycle](https://api-docs.deepseek.com/quick_start/pricing/) |
| Frozen supplied-prompt reliability | Open · same frozen supplied prompt, route snapshot and accepted output on representative tasks. |
| Artifact build / runtime | Partial · publisher artifacts and separate maintenance telemetry. Matched current artifact open. |
| Low equals non-reasoning assumption | Route-specific · a low effort label is insufficient to establish no reasoning. Preserve observed settings and billed tokens. [Model card or lifecycle](https://api-docs.deepseek.com/quick_start/pricing/) |
| Aliases / snapshots / routing labels | Provider / partial · Use the dated backend when comparing source fidelity, unsupported claims and total cost. Keep requested alias, dated backend, selected mode and returned actor separately. [Model card or lifecycle](https://api-docs.deepseek.com/quick_start/pricing/) |

## Individually profiled app routes

First-party public chat and desktop apps qualify for the app-only roster. Consumer chat and coding clients have separate evidence.

| Family | App profile | Kind | Verified route |
| --- | --- | --- | --- |
| Grok | [Grok 4.7](#model-grok-4-7) | Named app model | Grok Chat web and installed mobile; paid Fast and Expert by public announcement |
| Muse | [Muse Spark 1.3](#model-muse-spark-1-3) | Named app model | Meta's Muse personal-agent app; documented deployed variant |
| GLM | [GLM-5.4](#model-glm-5-4) | Named app model | ZCode desktop and announced Z.ai Chat access |
| GLM | [GLM-5.3](#model-glm-5-3) | Named app model | ZCode desktop selectable prior flagship |
| GLM | [GLM-5.3-Flash](#model-glm-5-3-flash) | Named app model | Z.ai Chat advertised web model and selectable ZCode choice |
| Kimi | [Kimi K2.6](#model-kimi-k2-6) | Named app model | Kimi Chat model picker and named K2.6 Agent in Kimi Work |
| Kimi | [Kimi K3](#model-kimi-k3) | Named app model | Kimi Chat, dated Kimi Work and Kimi Code Desktop |
| Kimi | [Kimi K3 Cluster](#model-kimi-k3-cluster) | App mode | Kimi Chat selectable K3 batch/delegation mode |
| Kimi | [Kimi K3 (256K)](#model-kimi-k3-256k) | Context variant | Kimi Code Desktop lower context configuration |
| Kimi | [Kimi K3.1 Pro](#model-kimi-k3-1-pro) | Named app model | Kimi.com, Kimi mobile, Kimi Work 3.1.0+ and Kimi Code Desktop |
| Kimi | [Kimi K3.1 Pro Highspeed](#model-kimi-k3-1-pro-highspeed) | Speed variant | Kimi.com, Kimi mobile, Kimi Work and Kimi Code Desktop |
| Kimi | [Kimi K2.8 Preview](#model-kimi-k2-8-preview) | Named app model | Kimi Code Desktop; named coding fallback and selector |
| Kimi | [Kimi K2.7 Code Highspeed](#model-kimi-k2-7-code-highspeed) | Speed variant | Kimi Code Desktop named speed variant |
| MiniMax | [MiniMax M3](#model-minimax-m3) | Named app model | MiniMax Agent platform and first-party MiniMax Code |
| MiniMax | [MiniMax M3.1 Flash](#model-minimax-m3-1-flash) | Named app model | MiniMax Code app generally available October 19 |
| Qwen | [Qwen3.8 Flash](#model-qwen3-8-flash) | Named app model | QwenWork first-party model picker |
| Qwen | [Qwen3.8 Max](#model-qwen3-8-max) | Named app model | QwenWork first-party model picker |
| Qwen | [Qwen4-Max](#model-qwen4-max) | Named app model | QwenWork, QwenStudio and Qoder launch; client-specific selection |

| Family | Roster boundary | Sources |
| --- | --- | --- |
| Grok | Expert and paid Fast documented on the named web route. A dated public picker observation names Heavy. Auto, Build, free Fast and native per-market backend remain unverified. Grok 4.6 is in an older pricing capture and earlier rollout; 4.5 and 4.6 observed in the separate terminal tool are not additional verified November consumer choices. | [1](https://grok.com/release-notes/oct-03-2026) · [2](https://www.orcarouter.ai/blog/grok-4-7-release-date) · [3](https://www.collegica.org/ai/grok/) |
| Muse | Muse Spark 1.1 was documented in Meta AI Thinking in July. The November 6 specialization rollout leaves its current selector identity open. Spark 1.2, Ember, Wonder and Wonder Full have documented developer or terminal routes. They enter the current consumer roster only with affirmative app evidence. | [1](https://research.meta.ai/blog/specialized-models-for-muse-and-metaai) · [2](https://research.meta.ai/static/muse-spark-1-3-evaluation-report) · [3](https://research.meta.ai/blog/introducing-muse-spark-meta-model-api) |
| GLM | First-party ZCode desktop qualifies as an app route and is kept separate from Z.ai Chat and from API-only names. The consumer showcase Flash Max label is not counted as another model. | [1](https://zcode.z.ai/en/docs/qa) · [2](https://chat.z.ai/) · [3](https://z.ai/blog/glm-5.4) |
| Kimi | K3 Cluster is a delegation mode; K3 256K is a context profile; Highspeed options are variants. Code Desktop is counted separately from general Chat. The English and Chinese rollout documentation differ in how specifically they name Highspeed. | [1](https://www.kimi.com/news/kimi-k3-1-pro) · [2](https://www.kimi.com/code/docs/en/kimi-code/models.html) · [3](https://www.kimi.com/en/help/others/model-mode-selection) |
| MiniMax | Mini is interpreted as MiniMax. Its text/reasoning app models are covered. Dedicated image, video/audio generation services and the superseded M3.1 Flash Preview remain separate product/model boundaries. | [1](https://code.minimax.io/tools/m3.1-flash) · [2](https://www.minimax.io/models/text/m3) · [3](https://play.google.com/store/apps/details?id=com.minimax.ai) |
| Qwen | Research uses verified Qwen choices in first-party apps. QwenWork's Standard/Advanced modes are not declared additional models. Third-party models also listed by QwenWork do not enter another provider's app-only roster. | [1](https://docs.qwenwork.cn/desktop/model-selection) · [2](https://docs.qwenwork.cn/release-notes/desktop) · [3](https://qwen.ai/blog?id=qwen4-max) |

<a id="model-grok-4-7"></a>
### Grok 4.7

Grok Chat web and installed mobile; paid Fast and Expert by public announcement

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Provider maps Expert on grok.com and paid Fast to Grok 4.7 on October 3. October publisher picker evidence also labels Heavy as Grok 4.7. Auto, Build, unpaid Fast, mobile markets and later Heavy backend need their own receipt. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Provider maps Expert on grok.com and paid Fast to Grok 4.7 on October 3. October publisher picker evidence also labels Heavy as Grok 4.7. Auto, Build, unpaid Fast, mobile markets and later Heavy backend need their own receipt. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Expert and paid Fast are product modes. App effort, speed, actual reasoning and token usage are separate fields. No exact exposure of API effort values in consumer chat. |
| Context and output limits | Most supported files up to 150 MB, about 100 attachments web and up to 20 Android, dated FAQ limits. Exact app token budget, extraction limits and output caps are open. |
| Model-specific research | Published October web-picker observation, November official FAQ and 30 benign practice runs in the terminal Grok Build 1.0.70 reporting its Build backend. The latter is related route evidence. |
| Published instruction handling | Keep mode, source scope, file-read evidence and artifact acceptance explicit. Mark the difference between the user's recorded facts and the current Grok/X search results. |
| Consumer desktop web | Grok.com, iOS and Android. Mobile build metadata does not expose the responder. X's Grok, cloud Bot and terminal Grok Build are different products. |
| Mobile web | Grok.com, iOS and Android. Mobile build metadata does not expose the responder. X's Grok, cloud Bot and terminal Grok Build are different products. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Grok.com, iOS and Android. Mobile build metadata does not expose the responder. X's Grok, cloud Bot and terminal Grok Build are different products. |
| Memory / projects / profile | Grok documents account sync and web Projects. Current memory behavior, retrieval of approved facts, exact chat continuation and delivered download need observation for each route. |
| Files / retrieval / extraction | Web and native chat support uploads including PDFs, images, spreadsheets, code, audio and video. Non-PDF embedded images may be missed. Connectors can read authorized sources and are distinct from saved output or action execution. |
| Tools / schemas / integrations | Web and native chat support uploads including PDFs, images, spreadsheets, code, audio and video. Non-PDF embedded images may be missed. Connectors can read authorized sources and are distinct from saved output or action execution. |
| Output / interruption / continuation | Grok documents account sync and web Projects. Current memory behavior, retrieval of approved facts, exact chat continuation and delivered download need observation for each route. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Free app limits and SuperGrok plan allowances are product-level. Paid Fast is documented. Weekly combined allowance, separate free chat/voice limits and local feature access affect long tasks. |
| Coding / stopping / initiative | The terminal publisher reported correct core facts, fewer ambiguous entries or better audit evidence under some detailed variants, and no plain-versus-careful factual advantage on the small suite. Consumer app workbook, parser, coding and continuation outcomes remain open. |
| Reasoning display vs explanation | Expert and paid Fast are product modes. App effort, speed, actual reasoning and token usage are separate fields. No exact exposure of API effort values in consumer chat. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | The terminal publisher reported correct core facts, fewer ambiguous entries or better audit evidence under some detailed variants, and no plain-versus-careful factual advantage on the small suite. Consumer app workbook, parser, coding and continuation outcomes remain open. |
| Low equals non-reasoning assumption | Expert and paid Fast are product modes. App effort, speed, actual reasoning and token usage are separate fields. No exact exposure of API effort values in consumer chat. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Provider maps Expert on grok.com and paid Fast to Grok 4.7 on October 3. October publisher picker evidence also labels Heavy as Grok 4.7. Auto, Build, unpaid Fast, mobile markets and later Heavy backend need their own receipt. |

Sources · [1](https://grok.com/release-notes/oct-03-2026) · [2](https://docs.x.ai/grok/overview) · [3](https://docs.x.ai/grok/faq) · [4](https://docs.x.ai/grok/connectors) · [5](https://apps.apple.com/us/app/grok/id6670324846) · [6](https://www.orcarouter.ai/blog/grok-4-7-release-date) · [7](https://www.collegica.org/ai/grok/)

<a id="model-muse-spark-1-3"></a>
### Muse Spark 1.3

Meta's Muse personal-agent app; documented deployed variant

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Meta's evaluation report identifies Spark 1.3 variants in Muse. September launch says Spark. November 6 introduces Wonder-trained specialists in Muse and Meta AI, without mapping each visible mode to a dated backend. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Meta's evaluation report identifies Spark 1.3 variants in Muse. September launch says Spark. November 6 introduces Wonder-trained specialists in Muse and Meta AI, without mapping each visible mode to a dated backend. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | App plans, ongoing jobs and voice functions have their own controls. Muse Code and Model API use separate effort options. No exact numerical consumer reasoning budget verified. |
| Context and output limits | The product uses staged retrieval and a persistent virtual environment. Exact consumer context, file/render output caps and per-job thinking numbers were not published in the inspected app sources. |
| Model-specific research | Provider deployment report distinguishes Muse harness, underlying model and API. Provider specialists study uses retained context and task follow-through. Full raw observed per-account prompt and artifact data remain open. |
| Published instruction handling | Define goal, source cutoff, permissions and approval point. Keep past intent and present authorization separate when steering an active task. |
| Consumer desktop web | Provider US Muse iOS, Android and muse.ai rollout; later Mac and US voice docs, UK November 23. The separate Meta AI app, WhatsApp, Muse Code and API have independent routing. |
| Mobile web | Provider US Muse iOS, Android and muse.ai rollout; later Mac and US voice docs, UK November 23. The separate Meta AI app, WhatsApp, Muse Code and API have independent routing. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Provider US Muse iOS, Android and muse.ai rollout; later Mac and US voice docs, UK November 23. The separate Meta AI app, WhatsApp, Muse Code and API have independent routing. |
| Memory / projects / profile | Spaces and persistent jobs are product features. Active Memory and Active Focus route temporary or stale facts differently. Keep a fresh dated approved fact with consequential tasks and observe which previous information was used. |
| Files / retrieval / extraction | App can make Spaces and dashboards, work across connected apps, use file and browser context, and take actions with the product's authorization controls. Voice and tool receipt differ from text delivery. |
| Tools / schemas / integrations | App can make Spaces and dashboards, work across connected apps, use file and browser context, and take actions with the product's authorization controls. Voice and tool receipt differ from text delivery. |
| Output / interruption / continuation | Spaces and persistent jobs are product features. Active Memory and Active Focus route temporary or stale facts differently. Keep a fresh dated approved fact with consequential tasks and observe which previous information was used. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | US rollout and UK launch scope are dated. Permission grants and optional connectors change the tasks possible in someone's Muse account. |
| Coding / stopping / initiative | Provider examples establish available product workflows. Independent matched prompt effects, in-app workbook or exact byte outcomes are open. |
| Reasoning display vs explanation | App plans, ongoing jobs and voice functions have their own controls. Muse Code and Model API use separate effort options. No exact numerical consumer reasoning budget verified. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | Provider examples establish available product workflows. Independent matched prompt effects, in-app workbook or exact byte outcomes are open. |
| Low equals non-reasoning assumption | App plans, ongoing jobs and voice functions have their own controls. Muse Code and Model API use separate effort options. No exact numerical consumer reasoning budget verified. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Meta's evaluation report identifies Spark 1.3 variants in Muse. September launch says Spark. November 6 introduces Wonder-trained specialists in Muse and Meta AI, without mapping each visible mode to a dated backend. |

Sources · [1](https://research.meta.ai/static/muse-spark-1-3-evaluation-report) · [2](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) · [3](https://research.meta.ai/blog/specialized-models-for-muse-and-metaai) · [4](https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/) · [5](https://about.fb.com/news/2026/11/introducing-spaces-customize-muse-app/)

<a id="model-glm-5-4"></a>
### GLM-5.4

ZCode desktop and announced Z.ai Chat access

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | November 23 launch lists Z.ai Chat and ZCode. ZCode specifically documents the GLM-5.4 selector and underlying exact model. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. November 23 launch lists Z.ai Chat and ZCode. ZCode specifically documents the GLM-5.4 selector and underlying exact model. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | ZCode supports Low/High/Max with Max default on GLM-5.4. The same defaults are not established for Z.ai Chat. |
| Context and output limits | ZCode reports 1M context and compaction near 966K. Actual prompt/output effective length in consumer chat remains open. |
| Model-specific research | ZCode model and agent docs, November 23 launch and changelog. Vendor technical quality results require their own model harness and controls. |
| Published instruction handling | Keep project file, observed build step and source correction explicit. Start with the actual app's effort settings and specify the deliverable. |
| Consumer desktop web | ZCode is a first-party desktop app. Z.ai web is separately announced. GLM-5.4 model identity on exact native consumer mobile builds is open. |
| Mobile web | ZCode is a first-party desktop app. Z.ai web is separately announced. GLM-5.4 model identity on exact native consumer mobile builds is open. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | ZCode is a first-party desktop app. Z.ai web is separately announced. GLM-5.4 model identity on exact native consumer mobile builds is open. |
| Memory / projects / profile | Version notes document context loss after switching models/providers as a reported fix. Record restored conversation, task and current attachments after changing model. |
| Files / retrieval / extraction | ZCode uses project or standalone tasks, folder references, vision, browser and terminal with scoped permissions. Provider documents agent mode and hosted resources. |
| Tools / schemas / integrations | ZCode uses project or standalone tasks, folder references, vision, browser and terminal with scoped permissions. Provider documents agent mode and hosted resources. |
| Output / interruption / continuation | Version notes document context loss after switching models/providers as a reported fix. Record restored conversation, task and current attachments after changing model. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | ZCode presents GLM-5.4 to eligible Coding Plan users. Subscription tier, China/international login, quota and workspace settings remain independent variables. |
| Coding / stopping / initiative | Use final project changes, command result and generated files. A developer benchmark or named tool does not establish the consumer acceptance endpoint. |
| Reasoning display vs explanation | ZCode supports Low/High/Max with Max default on GLM-5.4. The same defaults are not established for Z.ai Chat. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | Use final project changes, command result and generated files. A developer benchmark or named tool does not establish the consumer acceptance endpoint. |
| Low equals non-reasoning assumption | ZCode supports Low/High/Max with Max default on GLM-5.4. The same defaults are not established for Z.ai Chat. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | November 23 launch lists Z.ai Chat and ZCode. ZCode specifically documents the GLM-5.4 selector and underlying exact model. |

Sources · [1](https://z.ai/blog/glm-5.4) · [2](https://zcode.z.ai/en/docs/qa) · [3](https://zcode.z.ai/en/docs/agents) · [4](https://zcode.z.ai/en/changelog) · [5](https://chat.z.ai/) · [6](https://play.google.com/store/apps/details?id=ai.z.chat)

<a id="model-glm-5-3"></a>
### GLM-5.3

ZCode desktop selectable prior flagship

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | ZCode says GLM-5.3 remains an exact selectable model and is not automatically replaced by GLM-5.4. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. ZCode says GLM-5.3 remains an exact selectable model and is not automatically replaced by GLM-5.4. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Keep the Code model and selected effort together. The newer GLM-5.4 default and its 1M threshold do not establish GLM-5.3 settings. |
| Context and output limits | ZCode model settings and context depend on the configured provider. Current app-specific effective limits require a model-specific observed record. |
| Model-specific research | Provider picker, route documentation, and a named model in external Vals and creative judging context. Benchmark or judge identity does not prove consumer serving identity. |
| Published instruction handling | Name the version you used, isolate product configuration changes, and keep verified output separate from feedback. |
| Consumer desktop web | First-party desktop choice. The Z.ai consumer mobile listing establishes the app, but does not identify this exact backend. |
| Mobile web | First-party desktop choice. The Z.ai consumer mobile listing establishes the app, but does not identify this exact backend. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | First-party desktop choice. The Z.ai consumer mobile listing establishes the app, but does not identify this exact backend. |
| Memory / projects / profile | Record active repository and app model switch and reopen context. A prior run in Work or web Chat cannot establish what a later ZCode session actually read. |
| Files / retrieval / extraction | Use ZCode project inputs, scoped tool calls and accepted checkout. App code UI features are product-level. |
| Tools / schemas / integrations | Use ZCode project inputs, scoped tool calls and accepted checkout. App code UI features are product-level. |
| Output / interruption / continuation | Record active repository and app model switch and reopen context. A prior run in Work or web Chat cannot establish what a later ZCode session actually read. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Coding Plan and connected account/region constrain the desktop choice. First-party consumer plan available quota for exact 5.3 is open. |
| Coding / stopping / initiative | No same-route matched correction/build or output parsing comparison identified. Exact on-device returned backend and tool results need receipts. |
| Reasoning display vs explanation | Keep the Code model and selected effort together. The newer GLM-5.4 default and its 1M threshold do not establish GLM-5.3 settings. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | No same-route matched correction/build or output parsing comparison identified. Exact on-device returned backend and tool results need receipts. |
| Low equals non-reasoning assumption | Keep the Code model and selected effort together. The newer GLM-5.4 default and its 1M threshold do not establish GLM-5.3 settings. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | ZCode says GLM-5.3 remains an exact selectable model and is not automatically replaced by GLM-5.4. |

Sources · [1](https://zcode.z.ai/en/docs/qa) · [2](https://zcode.z.ai/en/docs/agents) · [3](https://zcode.z.ai/en/changelog) · [4](https://play.google.com/store/apps/details?id=ai.z.chat)

<a id="model-glm-5-3-flash"></a>
### GLM-5.3-Flash

Z.ai Chat advertised web model and selectable ZCode choice

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Z.ai Chat names GLM-5.3-Flash and shows Flash Max in a showcase. ZCode independently documents the exact GLM-5.3-Flash model choice. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Z.ai Chat names GLM-5.3-Flash and shows Flash Max in a showcase. ZCode independently documents the exact GLM-5.3-Flash model choice. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Flash Max is a visible showcase label. The operating meaning, default thinking strength and actual usage by exact app client remain open. |
| Context and output limits | Product guides show app file/creation features. No verified chat output cap, extraction ceiling, or token window for this exact deployment. |
| Model-specific research | Provider web showcase, Android product listing and ZCode settings. Named publisher benchmarks use their own harnesses. |
| Published instruction handling | Use a narrow extraction schema, cite source range and inspect final artifacts. Flag the selected product and model label. |
| Consumer desktop web | Consumer Web and Android product evidence. Archived showcase is not a mobile build's model-picker receipt. ZCode is a distinct desktop route. |
| Mobile web | Consumer Web and Android product evidence. Archived showcase is not a mobile build's model-picker receipt. ZCode is a distinct desktop route. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Consumer Web and Android product evidence. Archived showcase is not a mobile build's model-picker receipt. ZCode is a distinct desktop route. |
| Memory / projects / profile | Record use of prior chat and whether a file or connector was actually read. No exact app memory and restored-output experiment identified. |
| Files / retrieval / extraction | Z.ai advertises writing, analysis, PPT and web output. ZCode uses a different tool and permission environment. |
| Tools / schemas / integrations | Z.ai advertises writing, analysis, PPT and web output. ZCode uses a different tool and permission environment. |
| Output / interruption / continuation | Record use of prior chat and whether a file or connector was actually read. No exact app memory and restored-output experiment identified. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | ZCode lists this model on eligible connected Coding Plan routes. Web/Android exact plan-picker and Flash Max entitlement are open. |
| Coding / stopping / initiative | App demonstration previews and actual saved spreadsheet, parser output or accepted website have distinct acceptance checks. |
| Reasoning display vs explanation | Flash Max is a visible showcase label. The operating meaning, default thinking strength and actual usage by exact app client remain open. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | App demonstration previews and actual saved spreadsheet, parser output or accepted website have distinct acceptance checks. |
| Low equals non-reasoning assumption | Flash Max is a visible showcase label. The operating meaning, default thinking strength and actual usage by exact app client remain open. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Z.ai Chat names GLM-5.3-Flash and shows Flash Max in a showcase. ZCode independently documents the exact GLM-5.3-Flash model choice. |

Sources · [1](https://chat.z.ai/) · [2](https://play.google.com/store/apps/details?id=ai.z.chat) · [3](https://zcode.z.ai/en/docs/qa) · [4](https://zcode.z.ai/en/docs/agents)

<a id="model-kimi-k2-6"></a>
### Kimi K2.6

Kimi Chat model picker and named K2.6 Agent in Kimi Work

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Provider lists K2.6 for faster conversations and basic workplace tasks. Work's K2.6 Agent and Chat picker are different entry points. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Provider lists K2.6 for faster conversations and basic workplace tasks. Work's K2.6 Agent and Chat picker are different entry points. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Chat modes guide lists Standard/Advanced. A different onboarding page uses Standard/High terminology. Keep actual client wording. |
| Context and output limits | Kimi mode guide describes about 128K single-turn context. App result limits and actual accepted input across document types are route-specific. |
| Model-specific research | Kimi Chat mode help and Kimi Work documentation. Earlier K2.6 public research is scoped separately from current app behavior. |
| Published instruction handling | Use short, field-grounded prompts for routine work. Add acceptance conditions whenever the resulting artifact will be reused. |
| Consumer desktop web | First-party documented web and installed app family. Exact K2.6 availability per native OS, market and account subject to picker. |
| Mobile web | First-party documented web and installed app family. Exact K2.6 availability per native OS, market and account subject to picker. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | First-party documented web and installed app family. Exact K2.6 availability per native OS, market and account subject to picker. |
| Memory / projects / profile | Chat memory and project file retrieval are product settings. Current K2.6 actual retained correction and output recovery open. |
| Files / retrieval / extraction | Use named input, file type and grounding requirements. Work tools can open/edit paired files with scoped authorization. |
| Tools / schemas / integrations | Use named input, file type and grounding requirements. Work tools can open/edit paired files with scoped authorization. |
| Output / interruption / continuation | Chat memory and project file retrieval are product settings. Current K2.6 actual retained correction and output recovery open. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Chat selection and Work's K2.6 Agent draw credits. Verify plan quote assumptions as dated observations. |
| Coding / stopping / initiative | No exact matched prompt, output parser, authoring, or live artifact result under this project setup. |
| Reasoning display vs explanation | Chat modes guide lists Standard/Advanced. A different onboarding page uses Standard/High terminology. Keep actual client wording. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | No exact matched prompt, output parser, authoring, or live artifact result under this project setup. |
| Low equals non-reasoning assumption | Chat modes guide lists Standard/Advanced. A different onboarding page uses Standard/High terminology. Keep actual client wording. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Provider lists K2.6 for faster conversations and basic workplace tasks. Work's K2.6 Agent and Chat picker are different entry points. |

Sources · [1](https://www.kimi.com/en/help/others/model-mode-selection) · [2](https://www.kimi.com/en/help/features/project) · [3](https://www.kimi.com/en/help/features/memory-tips) · [4](https://www.kimi.com/en/help/membership/membership-overview)

<a id="model-kimi-k3"></a>
### Kimi K3

Kimi Chat, dated Kimi Work and Kimi Code Desktop

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Provider Kimi Chat selects K3. Kimi Code calls the regular context SKU k3. K3 Cluster is a distinct batch mode. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Provider Kimi Chat selects K3. Kimi Code calls the regular context SKU k3. K3 Cluster is a distinct batch mode. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Chat guide lists Standard/Advanced/Extreme with some variants naming Max. Code uses low/high/max, with high listed as default. |
| Context and output limits | Up to 1M in eligible plans. 256K is a separately scoped Code setting. K3 model limits and app bytes supported by a particular account are separate. |
| Model-specific research | Vendor K3 and native support docs, and a related TOKRACE Claude Code cohort. Compare exact effort, datasets and product route. |
| Published instruction handling | Mark which artifacts and images were inspected and preserve factual fidelity and continuation separately. |
| Consumer desktop web | Kimi.com and documented native app family, with stage-specific desktop Code and Work controls. |
| Mobile web | Kimi.com and documented native app family, with stage-specific desktop Code and Work controls. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Kimi.com and documented native app family, with stage-specific desktop Code and Work controls. |
| Memory / projects / profile | Project files are read on demand. Chat projects and Work projects keep separate contexts. Code model or thinking change can invalidate cached state. |
| Files / retrieval / extraction | Native-vision product guidance covers documents, images and video. Work project/Code runner reach different local resources. |
| Tools / schemas / integrations | Native-vision product guidance covers documents, images and video. Work project/Code runner reach different local resources. |
| Output / interruption / continuation | Project files are read on demand. Chat projects and Work projects keep separate contexts. Code model or thinking change can invalidate cached state. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Kimi chat credits apply. Code regular K3 is listed on Plus and above with 1M for higher tiers. |
| Coding / stopping / initiative | TOKRACE records diff identification, artifact reopening, direction correctness and task timing in its harness. It does not establish the same consumer outcomes. |
| Reasoning display vs explanation | Chat guide lists Standard/Advanced/Extreme with some variants naming Max. Code uses low/high/max, with high listed as default. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | TOKRACE records diff identification, artifact reopening, direction correctness and task timing in its harness. It does not establish the same consumer outcomes. |
| Low equals non-reasoning assumption | Chat guide lists Standard/Advanced/Extreme with some variants naming Max. Code uses low/high/max, with high listed as default. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Provider Kimi Chat selects K3. Kimi Code calls the regular context SKU k3. K3 Cluster is a distinct batch mode. |

Sources · [1](https://www.kimi.com/en/help/others/model-mode-selection) · [2](https://www.kimi.com/code/docs/en/kimi-code/models.html) · [3](https://www.kimi.com/en/help/features/project) · [4](https://www.kimi.com/en/help/kimi-work/release-notes) · [5](https://www.tokrace.com/en/guides/kimi-hy4-creator-comparison)

<a id="model-kimi-k3-cluster"></a>
### Kimi K3 Cluster

Kimi Chat selectable K3 batch/delegation mode

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Provider documents K3 Cluster as a selectable multi-agent batch route. Record the same K3 lineage and separate role/worker evidence. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Provider documents K3 Cluster as a selectable multi-agent batch route. Record the same K3 lineage and separate role/worker evidence. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Mode guide lists Standard/Advanced/Extreme. General chat page can call the top option Max. Actual orchestration budget and actor labels vary by deployment. |
| Context and output limits | Large searches/parallel batches are modelled as a cluster workload. Per-worker and aggregate token limits were not established. |
| Model-specific research | Provider operating guidance describes parallel processing. No verified matching consumer prompt/agent benchmark against K3 standalone. |
| Published instruction handling | Divide by independently checkable items and require pass coverage across all assignments, including failures and missing entries. |
| Consumer desktop web | Name appears in Kimi's first-party chat guide. Exact availability by iOS, Android and native route or market is open. |
| Mobile web | Name appears in Kimi's first-party chat guide. Exact availability by iOS, Android and native route or market is open. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Name appears in Kimi's first-party chat guide. Exact availability by iOS, Android and native route or market is open. |
| Memory / projects / profile | Preserve task state, worker evidence, resumed file boundaries and prior approved criteria independently. |
| Files / retrieval / extraction | Batch-source retrieval, aggregation and artifact verification are separate operations. Record actually inspected source and selected versus used actors. |
| Tools / schemas / integrations | Batch-source retrieval, aggregation and artifact verification are separate operations. Record actually inspected source and selected versus used actors. |
| Output / interruption / continuation | Preserve task state, worker evidence, resumed file boundaries and prior approved criteria independently. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Billed against Kimi credits. A task may consume more under a cluster or higher reasoning setting. |
| Coding / stopping / initiative | No acquired matched worker, reviewer and final artifact receipts for this course of work. |
| Reasoning display vs explanation | Mode guide lists Standard/Advanced/Extreme. General chat page can call the top option Max. Actual orchestration budget and actor labels vary by deployment. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | No acquired matched worker, reviewer and final artifact receipts for this course of work. |
| Low equals non-reasoning assumption | Mode guide lists Standard/Advanced/Extreme. General chat page can call the top option Max. Actual orchestration budget and actor labels vary by deployment. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Provider documents K3 Cluster as a selectable multi-agent batch route. Record the same K3 lineage and separate role/worker evidence. |

Sources · [1](https://www.kimi.com/en/help/others/model-mode-selection) · [2](https://www.kimi.com/en/help/features/project) · [3](https://www.kimi.com/en/help/membership/membership-overview)

<a id="model-kimi-k3-256k"></a>
### Kimi K3 (256K)

Kimi Code Desktop lower context configuration

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | The app has a K3 256K route under model choice k3-256k. The provider identifies the same K3 version served with a different context budget. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. The app has a K3 256K route under model choice k3-256k. The provider identifies the same K3 version served with a different context budget. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Code low/high/max, high default. Switching or disabling thinking can change effective backend per Code documentation. |
| Context and output limits | Up to 262,144 context. Code's matrix lists image input only for this configuration and separate higher-tier 1M K3 behavior. |
| Model-specific research | Kimi Code model contract. No separately pinned measured app behavior for the 256K setup in this corpus. |
| Published instruction handling | Specify the decisive file ranges and done checks before adding long examples or repository context. |
| Consumer desktop web | Kimi Code Desktop selector is documented. Kimi Chat and phone labels are separate and do not establish this 256K choice. |
| Mobile web | Kimi Code Desktop selector is documented. Kimi Chat and phone labels are separate and do not establish this 256K choice. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Kimi Code Desktop selector is documented. Kimi Chat and phone labels are separate and do not establish this 256K choice. |
| Memory / projects / profile | Code cache and session state can change after effort/model switch. Keep actual source revision and recompute relevant instructions. |
| Files / retrieval / extraction | Project context and exact allowed files depend on Code tool permissions. A lower context envelope affects large file and rewrite tasks. |
| Tools / schemas / integrations | Project context and exact allowed files depend on Code tool permissions. A lower context envelope affects large file and rewrite tasks. |
| Output / interruption / continuation | Code cache and session state can change after effort/model switch. Keep actual source revision and recompute relevant instructions. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Code available on Plus and above per new plan labels, with legacy eligibility separately listed. |
| Coding / stopping / initiative | Comparative quality, saved output and full context behavior on this 256K SKU remain open. |
| Reasoning display vs explanation | Code low/high/max, high default. Switching or disabling thinking can change effective backend per Code documentation. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | Comparative quality, saved output and full context behavior on this 256K SKU remain open. |
| Low equals non-reasoning assumption | Code low/high/max, high default. Switching or disabling thinking can change effective backend per Code documentation. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | The app has a K3 256K route under model choice k3-256k. The provider identifies the same K3 version served with a different context budget. |

Sources · [1](https://www.kimi.com/code/docs/en/kimi-code/models.html) · [2](https://www.kimi.com/en/help/features/project) · [3](https://www.kimi.com/en/help/membership/membership-overview)

<a id="model-kimi-k3-1-pro"></a>
### Kimi K3.1 Pro

Kimi.com, Kimi mobile, Kimi Work 3.1.0+ and Kimi Code Desktop

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Moonshot names regular K3.1 Pro, with Highspeed separately selectable in the Chinese launch. Current picker and returned version are not interchangeable. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Moonshot names regular K3.1 Pro, with Highspeed separately selectable in the Chinese launch. Current picker and returned version are not interchangeable. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Code supports low/high/max, documented high default and required thinking. App-specific exact level and effective omitted default remain distinct. |
| Context and output limits | Model launch documents 1M. Code requires Pro/Allegretto for its supported 1M tier. Exact consumer output/attachment/runtime budgets remain open. |
| Model-specific research | Moonshot's model-specific BenchCAD, financial and claim grounding studies are provider outcomes. TOKRACE regular-route artifact report gives bounded non-consumer evidence. |
| Published instruction handling | Record selected regular versus Highspeed, tool harness, context and actual output. Cross-check generated files and account for failed/resumed outputs separately. |
| Consumer desktop web | Kimi.com and iOS, Android, HarmonyOS routes announced. Kimi Work Windows/Apple silicon and Code Desktop have distinct runtimes and artifacts. |
| Mobile web | Kimi.com and iOS, Android, HarmonyOS routes announced. Kimi Work Windows/Apple silicon and Code Desktop have distinct runtimes and artifacts. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Kimi.com and iOS, Android, HarmonyOS routes announced. Kimi Work Windows/Apple silicon and Code Desktop have distinct runtimes and artifacts. |
| Memory / projects / profile | Chat Project files read on demand. Memory Space and Chat Settings have different effects. Work branching and desktop state use separate directories. Code recommends fresh sessions after changing comparable models. |
| Files / retrieval / extraction | The provider names K3.1 Pro as the model behind 3D Make. It accepts natural-language or image references and documents STL, 3MF, OBJ, STEP and GLB export. Chat, Work and Code have different tool and file environments. |
| Tools / schemas / integrations | The provider names K3.1 Pro as the model behind 3D Make. It accepts natural-language or image references and documents STL, 3MF, OBJ, STEP and GLB export. Chat, Work and Code have different tool and file environments. |
| Output / interruption / continuation | Chat Project files read on demand. Memory Space and Chat Settings have different effects. Work branching and desktop state use separate directories. Code recommends fresh sessions after changing comparable models. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Code documents Plus+ for regular and higher tier for 1M. Consumer App and Work consume plan credits and use separate eligibility and regional settings. |
| Coding / stopping / initiative | TOKRACE reports text/code/image/animation cases and recovery separately under named coding subscription. Exact consumer menu, frozen prompt, workbook, correction and reopen checks remain open. |
| Reasoning display vs explanation | Code supports low/high/max, documented high default and required thinking. App-specific exact level and effective omitted default remain distinct. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | TOKRACE reports text/code/image/animation cases and recovery separately under named coding subscription. Exact consumer menu, frozen prompt, workbook, correction and reopen checks remain open. |
| Low equals non-reasoning assumption | Code supports low/high/max, documented high default and required thinking. App-specific exact level and effective omitted default remain distinct. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Moonshot names regular K3.1 Pro, with Highspeed separately selectable in the Chinese launch. Current picker and returned version are not interchangeable. |

Sources · [1](https://www.kimi.com/news/kimi-k3-1-pro) · [2](https://www.kimi.com/en/blog/kimi-k3-1-pro) · [3](https://www.kimi.com/code/docs/en/kimi-code/models.html) · [4](https://www.kimi.com/en/help/features/project) · [5](https://www.kimi.com/en/help/features/memory-tips) · [6](https://www.kimi.com/en/help/kimi-work/release-notes) · [7](https://www.tokrace.com/en/guides/kimi-k3-1-pro) · [8](https://www.kimi.com/en/help/3d-make/3d-make-overview) · [9](https://www.kimi.com/en/help/3d-make/3d-make-faq)

<a id="model-kimi-k3-1-pro-highspeed"></a>
### Kimi K3.1 Pro Highspeed

Kimi.com, Kimi mobile, Kimi Work and Kimi Code Desktop

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Moonshot's Chinese launch lists Highspeed in the app and Code identifies it separately. The vendor describes it as the speed variant of K3.1 Pro. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Moonshot's Chinese launch lists Highspeed in the app and Code identifies it separately. The vendor describes it as the speed variant of K3.1 Pro. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Code model table gives the same low/high/max, high default and required thinking as Pro. Highspeed is a speed/quota control, not an effort level. |
| Context and output limits | Higher eligible Code tiers get up to 1,048,576 context. Model timing and Code quota are labelled separately from consumer limits. |
| Model-specific research | TOKRACE two real-task cohorts explicitly used Highspeed in Claude Code. Web3D, open artifacts, two viewport widths, image changes, SVG appearance, animation timing and incomplete attempts are documented. |
| Published instruction handling | Use the same content acceptance as regular Pro, but preserve speed, quota, wait, actual saved output and all failed attempts separately. |
| Consumer desktop web | Kimi.com and Kimi native app coverage is rollout-level. Exact Highspeed pick and supported platform settings vary by plan, device and region. |
| Mobile web | Kimi.com and Kimi native app coverage is rollout-level. Exact Highspeed pick and supported platform settings vary by plan, device and region. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Kimi.com and Kimi native app coverage is rollout-level. Exact Highspeed pick and supported platform settings vary by plan, device and region. |
| Memory / projects / profile | Record earlier source corrections and chosen model when switching. Memory and project retrieval depend on the app. No matched continuation proving equivalent correction retention. |
| Files / retrieval / extraction | The app family provides Kimi 3D Make and Work artifact creation. Route-dependent viewport, chart geometry, file validity and actor receipts matter. |
| Tools / schemas / integrations | The app family provides Kimi 3D Make and Work artifact creation. Route-dependent viewport, chart geometry, file validity and actor receipts matter. |
| Output / interruption / continuation | Record earlier source corrections and chosen model when switching. Memory and project retrieval depend on the app. No matched continuation proving equivalent correction retention. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Code Pro/Allegretto and higher. Approximately 2–3× reported output speed and 2× quota in Code. Consumer billing and actual time to completion remain route-specific. |
| Coding / stopping / initiative | TOKRACE re-opened model artifacts in its separate harness and observed examples of missing or direction-reversed descriptions. Rank preference and objective checks are different measures. |
| Reasoning display vs explanation | Code model table gives the same low/high/max, high default and required thinking as Pro. Highspeed is a speed/quota control, not an effort level. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | TOKRACE re-opened model artifacts in its separate harness and observed examples of missing or direction-reversed descriptions. Rank preference and objective checks are different measures. |
| Low equals non-reasoning assumption | Code model table gives the same low/high/max, high default and required thinking as Pro. Highspeed is a speed/quota control, not an effort level. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Moonshot's Chinese launch lists Highspeed in the app and Code identifies it separately. The vendor describes it as the speed variant of K3.1 Pro. |

Sources · [1](https://www.kimi.com/news/kimi-k3-1-pro) · [2](https://www.kimi.com/en/blog/kimi-k3-1-pro) · [3](https://www.kimi.com/code/docs/en/kimi-code/models.html) · [4](https://www.tokrace.com/en/guides/kimi-hy4-creator-comparison) · [5](https://www.kimi.com/en/help/features/project) · [6](https://www.kimi.com/en/help/kimi-work/release-notes)

<a id="model-kimi-k2-8-preview"></a>
### Kimi K2.8 Preview

Kimi Code Desktop; named coding fallback and selector

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Provider Code maps the rolling kimi-for-coding choice to K2.8 Preview. An older same alias can point to an earlier model. Code also documents fallback in other setups. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Provider Code maps the rolling kimi-for-coding choice to K2.8 Preview. An older same alias can point to an earlier model. Code also documents fallback in other setups. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Code supports low/high/max; model table lists max as default. Other named Code routes can fall back to K2.8 Preview without thinking when thinking is disabled. |
| Context and output limits | Code docs list up to 1,048,576 context and image/video inputs. Per-output ceilings and consumer UI limits are open. |
| Model-specific research | Code changelog states full rollout and improved coding over K2.7, under provider descriptions. No precise in-app same-task performance comparison identified. |
| Published instruction handling | Preserve the displayed version, request setting and output ledger. An alias or fallback alone cannot establish who made the accepted edit. |
| Consumer desktop web | Named first-party desktop selection. No consumer Kimi mobile picker evidence for this exact release. |
| Mobile web | Named first-party desktop selection. No consumer Kimi mobile picker evidence for this exact release. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Named first-party desktop selection. No consumer Kimi mobile picker evidence for this exact release. |
| Memory / projects / profile | Only transfer history under actual client continuation semantics. Changing model/effort can re-prefill and alter budget. |
| Files / retrieval / extraction | Code has scoped file, terminal and tool operations. The app route needs real command, return, and artifact checks. |
| Tools / schemas / integrations | Code has scoped file, terminal and tool operations. The app route needs real command, return, and artifact checks. |
| Output / interruption / continuation | Only transfer history under actual client continuation semantics. Changing model/effort can re-prefill and alter budget. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Code Plus+/legacy Andante+ in current model docs. Region and installed app compatibility need their own records. |
| Coding / stopping / initiative | No matched archived before/after artifact for this exact app model. Alias identity is documented by the provider. |
| Reasoning display vs explanation | Code supports low/high/max; model table lists max as default. Other named Code routes can fall back to K2.8 Preview without thinking when thinking is disabled. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | No matched archived before/after artifact for this exact app model. Alias identity is documented by the provider. |
| Low equals non-reasoning assumption | Code supports low/high/max; model table lists max as default. Other named Code routes can fall back to K2.8 Preview without thinking when thinking is disabled. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Provider Code maps the rolling kimi-for-coding choice to K2.8 Preview. An older same alias can point to an earlier model. Code also documents fallback in other setups. |

Sources · [1](https://www.kimi.com/code/docs/en/kimi-code/models.html) · [2](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)

<a id="model-kimi-k2-7-code-highspeed"></a>
### Kimi K2.7 Code Highspeed

Kimi Code Desktop named speed variant

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Code model guide identifies K2.7 Code Highspeed, distinct from the regular kimi-for-coding rolling alias. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Code model guide identifies K2.7 Code Highspeed, distinct from the regular kimi-for-coding rolling alias. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Code documents thinking on and no adjustable effort. Disabling thinking on the route can send the task to K2.8 Preview without thinking. |
| Context and output limits | Up to 262,144 context on the documented Code route. Listed image/video inputs, app extraction and output behavior are separate. |
| Model-specific research | Kimi product model configuration and rolling migration notices establish speed, policy and deployment, scoped to Code. |
| Published instruction handling | State a concrete completion gate and use observable tool summaries rather than assuming same reasoning from a faster UI. |
| Consumer desktop web | Documented desktop selector for eligible accounts. General Kimi mobile and browser chat do not establish this same code route. |
| Mobile web | Documented desktop selector for eligible accounts. General Kimi mobile and browser chat do not establish this same code route. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Documented desktop selector for eligible accounts. General Kimi mobile and browser chat do not establish this same code route. |
| Memory / projects / profile | K2.7 and K2.8 don't share guaranteed same backend after model/effort switches. Keep artifact and actual actor checkpoints. |
| Files / retrieval / extraction | Use Code's authorized local work and verify exact inputs before committing or exporting. |
| Tools / schemas / integrations | Use Code's authorized local work and verify exact inputs before committing or exporting. |
| Output / interruption / continuation | K2.7 and K2.8 don't share guaranteed same backend after model/effort switches. Keep artifact and actual actor checkpoints. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Pro+/legacy Allegretto+. Code matrix reports roughly 6× output speed and 3× quota usage versus its baseline. |
| Coding / stopping / initiative | Published model capability statements leave exact correction, output consistency and cost per successful app artifact open. |
| Reasoning display vs explanation | Code documents thinking on and no adjustable effort. Disabling thinking on the route can send the task to K2.8 Preview without thinking. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | Published model capability statements leave exact correction, output consistency and cost per successful app artifact open. |
| Low equals non-reasoning assumption | Code documents thinking on and no adjustable effort. Disabling thinking on the route can send the task to K2.8 Preview without thinking. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Code model guide identifies K2.7 Code Highspeed, distinct from the regular kimi-for-coding rolling alias. |

Sources · [1](https://www.kimi.com/code/docs/en/kimi-code/models.html) · [2](https://www.kimi.com/en/help/membership/membership-overview)

<a id="model-minimax-m3"></a>
### MiniMax M3

MiniMax Agent platform and first-party MiniMax Code

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Provider describes M3-powered Agent and links to Try in MiniMax Code. Main consumer mobile picker and returned revision are not exposed in the launch. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Provider describes M3-powered Agent and links to Try in MiniMax Code. Main consumer mobile picker and returned revision are not exposed in the launch. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | The model is a reasoning/agent product. Exact app effort settings and default M3 mode depend on the client. |
| Context and output limits | M3 model/Agent integration advertises 1M context and multimodal input. Model context is not a verified mobile file or output limit. |
| Model-specific research | Provider model card's coding and agent work plus named Vals research in another harness. Mini Apps and Agent are product conditions. |
| Published instruction handling | Specify expected output path and interaction checkpoints. Track writer, renderer, tool, version and actual acceptance separately. |
| Consumer desktop web | Confirmed public product path through the first-party Agent/Code app. Mobile listing provides product availability with less precise backend information. |
| Mobile web | Confirmed public product path through the first-party Agent/Code app. Mobile listing provides product availability with less precise backend information. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Confirmed public product path through the first-party Agent/Code app. Mobile listing provides product availability with less precise backend information. |
| Memory / projects / profile | Project data and persistent Mini App server/workspace live at a product level. Retaining a file does not establish recall of all prior prompt changes. |
| Files / retrieval / extraction | Work with documents, image and video inputs, browser and project tooling where available. Separate app output file and persistent Mini App. |
| Tools / schemas / integrations | Work with documents, image and video inputs, browser and project tooling where available. Separate app output file and persistent Mini App. |
| Output / interruption / continuation | Project data and persistent Mini App server/workspace live at a product level. Retaining a file does not establish recall of all prior prompt changes. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Separate account, plan and model selection. Native and web Agent features can use different quotas or export routes. |
| Coding / stopping / initiative | No same-route frozen prompt or controlled correction output. Named provider demonstrations preserve their scaffold and limitations. |
| Reasoning display vs explanation | The model is a reasoning/agent product. Exact app effort settings and default M3 mode depend on the client. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | No same-route frozen prompt or controlled correction output. Named provider demonstrations preserve their scaffold and limitations. |
| Low equals non-reasoning assumption | The model is a reasoning/agent product. Exact app effort settings and default M3 mode depend on the client. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Provider describes M3-powered Agent and links to Try in MiniMax Code. Main consumer mobile picker and returned revision are not exposed in the launch. |

Sources · [1](https://www.minimax.io/models/text/m3) · [2](https://code.minimax.io/tools) · [3](https://apps.apple.com/us/app/minimax-code/id6806208590) · [4](https://play.google.com/store/apps/details?id=com.minimax.ai) · [5](https://www.minimax.io/m-plan)

<a id="model-minimax-m3-1-flash"></a>
### MiniMax M3.1 Flash

MiniMax Code app generally available October 19

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Official app link requests MiniMax-M3.1-Flash and notes that account/client availability controls actual selection. Preview was its earlier release. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Official app link requests MiniMax-M3.1-Flash and notes that account/client availability controls actual selection. Preview was its earlier release. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Provider model integration states reasoning always on with Low through Max. App picker or preset may expose different controls. |
| Context and output limits | Introduces 1M advertised context. Supports text/image/video input and text response in model documentation. Actual app extraction and output ceilings are open. |
| Model-specific research | Provider named model uses workflow, software and workplace benchmarks with separate scaffolds; app documented case examples name deliverables. |
| Published instruction handling | Use precise visual/quantitative acceptance and ask for an inspectable artifact. Preserve selected model versus returned actor. |
| Consumer desktop web | Code official web and desktop documented. Mobile product entry available, but exact model visibility and service controls require separate evidence. |
| Mobile web | Code official web and desktop documented. Mobile product entry available, but exact model visibility and service controls require separate evidence. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | Code official web and desktop documented. Mobile product entry available, but exact model visibility and service controls require separate evidence. |
| Memory / projects / profile | Keep continued task state and live Mini App separate from cache, model switching and user-visible delivered files. |
| Files / retrieval / extraction | App can build or edit files, process documents and screenshots, perform code-backed visual work and deliver artifacts with client tools. |
| Tools / schemas / integrations | App can build or edit files, process documents and screenshots, perform code-backed visual work and deliver artifacts with client tools. |
| Output / interruption / continuation | Keep continued task state and live Mini App separate from cache, model switching and user-visible delivered files. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | Provider notes account version and M Plan conditions. API token rates are outside app billing comparisons. |
| Coding / stopping / initiative | No acquired exact app matched prompt or before/after artifact. Compare completed cost, output usability, repair time and receipts. |
| Reasoning display vs explanation | Provider model integration states reasoning always on with Low through Max. App picker or preset may expose different controls. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | No acquired exact app matched prompt or before/after artifact. Compare completed cost, output usability, repair time and receipts. |
| Low equals non-reasoning assumption | Provider model integration states reasoning always on with Low through Max. App picker or preset may expose different controls. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Official app link requests MiniMax-M3.1-Flash and notes that account/client availability controls actual selection. Preview was its earlier release. |

Sources · [1](https://code.minimax.io/tools/m3.1-flash) · [2](https://code.minimax.io/tools) · [3](https://apps.apple.com/us/app/minimax-code/id6806208590) · [4](https://play.google.com/store/apps/details?id=com.minimax.ai) · [5](https://www.minimax.io/m-plan)

<a id="model-qwen3-8-flash"></a>
### Qwen3.8 Flash

QwenWork first-party model picker

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Alibaba's app guide explicitly lists Qwen 3.8 Flash. Other DashScope model IDs and regional app choices need separate mapping. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Alibaba's app guide explicitly lists Qwen 3.8 Flash. Other DashScope model IDs and regional app choices need separate mapping. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | QwenWork Standard/Advanced selectable approaches are product labels. No exact reasoning-control mapping verified for Qwen3.8 Flash in the app. |
| Context and output limits | No exact consumer QwenWork context/output ceiling found for this selector. Actual file sizes and extraction range are separate fields. |
| Model-specific research | Official app picker, app workflow documentation and the November release notes. No matched exact app prompt performance located. |
| Published instruction handling | For routine cleanup or extraction, give range and exact fields plus a quality check. Do not treat the Flash label as a known compute budget. |
| Consumer desktop web | QwenWork desktop picker documented. Web rollout and mobile remote-control app are product evidence; distinct chat app picker still open. |
| Mobile web | QwenWork desktop picker documented. Web rollout and mobile remote-control app are product evidence; distinct chat app picker still open. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | QwenWork desktop picker documented. Web rollout and mobile remote-control app are product evidence; distinct chat app picker still open. |
| Memory / projects / profile | QwenWork documents model switching for subsequent turns in the same task. Retained correction and exact loaded source still require observation. |
| Files / retrieval / extraction | First-party app can use documents, skills, source spaces and exports. Model UI label, result preview and saved local file are distinct. |
| Tools / schemas / integrations | First-party app can use documents, skills, source spaces and exports. Model UI label, result preview and saved local file are distinct. |
| Output / interruption / continuation | QwenWork documents model switching for subsequent turns in the same task. Retained correction and exact loaded source still require observation. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | QwenWork credits vary by selected model, workspace, permission and plan. App activation and returned identity can differ by surface. |
| Coding / stopping / initiative | No preserved same-route frozen prompt/usable artifact comparison; Task summary and completed file each need independent acceptance. |
| Reasoning display vs explanation | QwenWork Standard/Advanced selectable approaches are product labels. No exact reasoning-control mapping verified for Qwen3.8 Flash in the app. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | No preserved same-route frozen prompt/usable artifact comparison; Task summary and completed file each need independent acceptance. |
| Low equals non-reasoning assumption | QwenWork Standard/Advanced selectable approaches are product labels. No exact reasoning-control mapping verified for Qwen3.8 Flash in the app. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Alibaba's app guide explicitly lists Qwen 3.8 Flash. Other DashScope model IDs and regional app choices need separate mapping. |

Sources · [1](https://docs.qwenwork.cn/desktop/model-selection) · [2](https://docs.qwenwork.cn/release-notes/desktop) · [3](https://docs.qwenwork.cn/getting-started/basic-workflow) · [4](https://docs.qwenwork.cn/getting-started/desktop-workflow) · [5](https://docs.qwenwork.cn/desktop/collaboration)

<a id="model-qwen3-8-max"></a>
### Qwen3.8 Max

QwenWork first-party model picker

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | Alibaba lists Qwen 3.8 Max as its app label. Dated 0902 and other provider IDs do not establish the exact app snapshot. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. Alibaba lists Qwen 3.8 Max as its app label. Dated 0902 and other provider IDs do not establish the exact app snapshot. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | Provider model materials discuss developer effort, while QwenWork picker and app use require their own observation. |
| Context and output limits | Provider model research advertises high context. App token ceiling, file limits and usable retrieved context must be verified separately. |
| Model-specific research | Provider model release describes coding/cowork and continual changes in distinct test environments. QwenWork doc establishes model exposure. |
| Published instruction handling | Keep direct source ranges and provenance when combining documents, and verify recalc, save or reopening on the target endpoint. |
| Consumer desktop web | QwenWork desktop choice is documented; product rollout and separate QwenStudio or mobile routes do not establish this exact backend. |
| Mobile web | QwenWork desktop choice is documented; product rollout and separate QwenStudio or mobile routes do not establish this exact backend. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | QwenWork desktop choice is documented; product rollout and separate QwenStudio or mobile routes do not establish this exact backend. |
| Memory / projects / profile | Provider says same-task switching preserves context at app level. That is not a causal test of retained approved facts. |
| Files / retrieval / extraction | QwenWork web/desktop docs cover local files, skills, output folders and artifacts as applicable. Confirm the actual endpoint. |
| Tools / schemas / integrations | QwenWork web/desktop docs cover local files, skills, output folders and artifacts as applicable. Confirm the actual endpoint. |
| Output / interruption / continuation | Provider says same-task switching preserves context at app level. That is not a causal test of retained approved facts. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | QwenWork credits/permissions vary by selected model and workspace. API prices and QwenWork debits are different evidence. |
| Coding / stopping / initiative | Publisher benchmark row, developer API outputs and before/after native artifact outcome are distinct. Exact current app comparison open. |
| Reasoning display vs explanation | Provider model materials discuss developer effort, while QwenWork picker and app use require their own observation. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | Publisher benchmark row, developer API outputs and before/after native artifact outcome are distinct. Exact current app comparison open. |
| Low equals non-reasoning assumption | Provider model materials discuss developer effort, while QwenWork picker and app use require their own observation. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | Alibaba lists Qwen 3.8 Max as its app label. Dated 0902 and other provider IDs do not establish the exact app snapshot. |

Sources · [1](https://docs.qwenwork.cn/desktop/model-selection) · [2](https://docs.qwenwork.cn/release-notes/desktop) · [3](https://qwen.ai/blog?id=qwen3.8) · [4](https://docs.qwenwork.cn/getting-started/basic-workflow) · [5](https://docs.qwenwork.cn/getting-started/desktop-workflow)

<a id="model-qwen4-max"></a>
### Qwen4-Max

QwenWork, QwenStudio and Qoder launch; client-specific selection

| Topic | Pre-comparison app evidence |
| --- | --- |
| Official name / API identity | November QwenWork picker names Qwen 4-Max and Alibaba announces Qwen4-Max on QwenWork, Qoder and QwenStudio. Public evidence for exact general consumer mobile rollout is weaker than QwenWork. |
| Exact responding model in this run | No new calls. A published model-picker label and exact responding ID have different evidence. November QwenWork picker names Qwen 4-Max and Alibaba announces Qwen4-Max on QwenWork, Qoder and QwenStudio. Public evidence for exact general consumer mobile rollout is weaker than QwenWork. |
| API availability | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| API effort and thinking | Outside app-only research. Consumer app options and the observed user route have separate evidence. |
| App effort and thinking | API thinking controls are separate. QwenWork mode/default and actual returned depth by app require its own receipt. |
| Context and output limits | Launch says one-million-token model context and native vision. App time, native UI output size, exact extraction and rendered deliverables have independent boundaries. |
| Model-specific research | Ali Qwen team launch publishes agent, office and art cases in differing harnesses. QwenWork's actual picker and task guides document specific app routes. |
| Published instruction handling | Ask for machine-checkable evidence and the saved tool result. Keep desktop, web, general chat and remote-control routes distinct. |
| Consumer desktop web | QwenWork desktop and web documented. Mobile QwenWork supports remote control. Some Chinese sources describe Qwen App integration, with exact free paid picker and backend open. |
| Mobile web | QwenWork desktop and web documented. Mobile QwenWork supports remote control. Some Chinese sources describe Qwen App integration, with exact free paid picker and backend open. Exact mobile-web model and effort under the same account need a saved observation. |
| Native desktop/mobile | QwenWork desktop and web documented. Mobile QwenWork supports remote control. Some Chinese sources describe Qwen App integration, with exact free paid picker and backend open. |
| Memory / projects / profile | QwenWork documents model switch and continuing task. Exact completion or source persistence after switch, mobile handoff and reopen need study. |
| Files / retrieval / extraction | Workspace file context, agents, apps, tooling, office artifacts and subsequent revisions. Trace actual source file and invariant checks before adopting any artifact. |
| Tools / schemas / integrations | Workspace file context, agents, apps, tooling, office artifacts and subsequent revisions. Trace actual source file and invariant checks before adopting any artifact. |
| Output / interruption / continuation | QwenWork documents model switch and continuing task. Exact completion or source persistence after switch, mobile handoff and reopen need study. Keep the downloaded artifact and final receipt separate. |
| Quotas / entitlement / activation | App credits and org features depend on plan/account/region. Provider product uses same-task export and live delivery in stated apps. |
| Coding / stopping / initiative | Vals published Qwen 4 Max model results under its harness. Provider illustrations and native app comparative results are distinct. |
| Reasoning display vs explanation | API thinking controls are separate. QwenWork mode/default and actual returned depth by app require its own receipt. UI summary, generated rationale, output speed and actual compute have different evidence. |
| Frozen supplied-prompt reliability | Comparison pending for the same prompt, exact route, controls and independently checked task. |
| Artifact build / runtime | Vals published Qwen 4 Max model results under its harness. Provider illustrations and native app comparative results are distinct. |
| Low equals non-reasoning assumption | API thinking controls are separate. QwenWork mode/default and actual returned depth by app require its own receipt. The selected Low mode does not determine absence of reasoning by itself. |
| Aliases / snapshots / routing labels | November QwenWork picker names Qwen 4-Max and Alibaba announces Qwen4-Max on QwenWork, Qoder and QwenStudio. Public evidence for exact general consumer mobile rollout is weaker than QwenWork. |

Sources · [1](https://docs.qwenwork.cn/desktop/model-selection) · [2](https://docs.qwenwork.cn/release-notes/desktop) · [3](https://qwen.ai/blog?id=qwen4-max) · [4](https://docs.qwenwork.cn/getting-started/basic-workflow) · [5](https://docs.qwenwork.cn/getting-started/desktop-workflow) · [6](https://docs.qwenwork.cn/desktop/collaboration)
