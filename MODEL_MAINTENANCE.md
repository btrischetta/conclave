# Choose your council

[Back to Conclave](README.md) · Version 4.0 · December 2026

Start with **Light**. Move up when the first answer leaves an important assumption untested. Before adding more sources, check whether a better question, the original document or one shared search would settle it for less.

## Who answers

Each row includes the earlier rows. The numbers describe the source switches a preset turns on. Missing keys, web settings and providers assigned to write or review the answer can reduce the independent replies. A review can add separate calls for initial assessments, an audit and a revision.

| Preset | Selected | Added at this level | Try it for |
| --- | ---: | --- | --- |
| Fast | 3 | [ChatGPT](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [Claude](https://platform.claude.com/docs/en/models/fable-5-2/overview), [Gemini](https://aistudio.google.com/docs/models/gemini-4-carbon) | A first draft or short comparison |
| Light | 4 | [DeepSeek V4.1 Flash](https://api-docs.deepseek.com/) | A routine second opinion at modest cost |
| Balanced | 5 | [MiniMax M4](https://platform.minimax.io/docs/guides/text-generation) | Another reasoning pass on a disputed point |
| Thorough | 6 | [Kimi K3.1 Pro](https://platform.kimi.ai/docs/pricing/chat) | A document comparison with an audit |
| Deep | 7 | [Qwen4 Max](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | A difficult decision where extra time and cost are justified |

Presets also adjust model versions and effort. Fast and Light favor smaller or lower-effort options. The highest settings include GPT‑6.3 Astra, Claude Fable 5.2 and Gemini 4 Carbon. Check the exact switch settings on **Council** before sending. Fable 5.2 requires 30-day retention.

## When to swap a source

Open a source card in **Council**. Switch one provider off and a different one on to keep the comparison small. These seven alternatives stay outside every automatic roster. Choose them when you have a reason to test one.

| Manual choice | When it might earn the extra call |
| --- | --- |
| [Tencent Hy4](https://www.tencentcloud.com/document/product/1300/78941) | Compare another provider on a bilingual question or image. Requires TokenHub International access for Singapore. It answers as a source only and needs shared pages for web questions. |
| [Grok 4.7](https://docs.x.ai/developers/models/grok-4.7) | Try a different search route when the first sources miss a current event. Check tool charges. |
| [Meta Muse](https://dev.meta.ai/docs/models) | Test Ember 1.1 for a low-cost draft, Spark 1.3 for general use or Wonder for a preview model. |
| [GLM‑5.4](https://docs.z.ai/guides/llm/glm-5.4) | Compare against Qwen on a disputed inference. Flash is a lower-cost choice. |
| [Xiaomi MiMo V2.6](https://mimo.mi.com/docs/en-US/price/pay-as-you-go.md) | Try Flash or Pro with an existing Xiaomi account. Its own search needs the provider's plugin. |
| [Mistral Large 4](https://docs.mistral.ai/inference/conversations/reasoning) | Compare a different model family using the same supplied text or shared pages. |
| [NVIDIA Nemotron](https://build.nvidia.com/nvidia/nemotron-3.5-super-vl-120b-a12b/build) | Try 3.5 Super VL on an image. Keep it off for routine general questions. Hosted access and rate limits can change. |

These are starting points. A benchmark score cannot tell you which model will catch a missing term in your contract. For a fair test, keep the prompt, writer, documents and search settings fixed. Swap one source. Did it catch a verified mistake, identify a missing condition or change the recommendation? Compare the extra time and cost in the run report.

## Search and optional services

**Web starts off.** A model's own search goes through that provider. Shared search runs once per selected engine for the turn and distributes a common set of pages to participating sources. The app merges duplicate links. Several answers based on one page still represent one underlying source.

- [Tavily](https://docs.tavily.com/documentation/api-credits) starts at Basic, one credit. Advanced uses two. [Brave](https://api-dashboard.search.brave.com/documentation/pricing) provides another index. Both can run if both keys are saved. Select one under **Speed & helpers** to limit cost.
- [DeepSeek Search](https://api-docs.deepseek.com/guides/search/) is a separate opt-in using the DeepSeek key. It receives up to 128 characters per query even if the DeepSeek model is off. Its published rate is $0.75 per 1,000 successful requests. [DeepSeek's own search](https://api-docs.deepseek.com/guides/web_tools/) is available from Thorough.
- [Jev 1.14.0](https://docs.typesafe.ai/models) and [Cerebras GPT‑OSS 120B](https://inference-docs.cerebras.ai/models/overview) start off. Jev can suggest effort and review evidence. Shadow records its assessment. Active can set replies aside or skip an audit. Cerebras shows a provisional draft while you wait. The writer never receives that draft.
- **Read aloud on Windows** uses the local voice for up to 12,000 characters. The paid **Voice** option sends up to 2,400 characters to [OpenAI Realtime](https://developers.openai.com/api/docs/models/gpt-realtime-2.1-mini). Its narration can change wording. Use the written answer for exact figures. Dictation sends recorded audio to OpenAI.

## Check the bill

**Council → Compare source costs** shows the standard token price for the same example workload per selected source. It excludes the writer, audit, tools and optional services. The turn cost estimates what ran. Session spend includes more activity, such as paid playback when usage is returned. Provider invoices are authoritative.

Use **Settings → Check models** to compare available IDs with provider catalogs. The check sends no chat content and changes no selections. A listing difference may reflect account or regional access. [Report a discrepancy](https://github.com/btrischetta/conclave/issues) with the model label, app version and region. Leave out keys, prompts and personal files.
