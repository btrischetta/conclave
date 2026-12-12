# Changelog

## 4.0.0 · December 2026

- Download a decision record from Synthesis or Research. See source coverage, late replies, review status, available model IDs, estimated cost and shared pages. Older chats may lack coverage details.
- Choose from 14 providers. The presets now select 3, 4, 5, 6 and 7 providers. Compare example token costs on the Council page. Tencent Hy4 and NVIDIA are manual choices. [Compare the choices](MODEL_MAINTENANCE.md).
- Check model availability for the council, Jev and Cerebras from Settings. Jev and live drafts start off. Saved selections have replacements for retired models.
- Use DeepSeek as an optional shared search engine alongside Brave and Tavily. Repeated links appear once. DeepSeek's own model search is a separate setting.
- Read answers aloud using the Windows voice. Paid cloud narration now uses GPT-Realtime-2.1 mini. Dictation uses GPT-Transcribe.
- Fixed a race when two windows first saved history at the same time.

## 3.88.0 — first public release (October 2026)

Conclave's first public release. Earlier versions were developed privately;
their history is not part of this repository.

**What's included**

- A council of 13 AI providers (Claude, ChatGPT, Gemini, Grok, Meta Muse,
  DeepSeek, Kimi, Qwen, Xiaomi MiMo, Z.ai GLM, MiniMax, Mistral, NVIDIA
  Nemotron), each with its native model, reasoning, speed and web-search
  settings.
- Blind, claim-by-claim synthesis into one answer; an optional cross-company
  Adjudicator audit with one controlled revision.
- Synthesizer-only follow-ups with conversation memory, and an opt-in full
  council for any reply.
- Five presets (Fast → Deep) plus Custom, with councils of 3, 5, 8, 11 and 13
  models; any model can be switched on or off, and models without a saved key
  are skipped.
- Each model's own web search, plus an optional shared search through Tavily
  and Brave.
- Images, PDFs and text attachments; dictation and read-aloud.
- Live progress with a running cost, per-answer cost breakdowns, run reports,
  returned reasoning where providers share it, and model report cards.
- A Research workspace for comparing the council's answers.
- **Check models**: asks each company's model list what has been retired or
  added.
- Local-only server, DPAPI-encrypted keys, no telemetry.
