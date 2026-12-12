# Privacy and security

Conclave is designed for a single Windows user. The launcher binds Streamlit to the loopback address. There is no sign-in screen. Keep the app off shared networks and leave Streamlit's request protections enabled.

## What stays on disk

Windows DPAPI protects saved API keys under your Windows account. Conclave refuses to save new keys if encryption is unavailable. Someone running software as you may be able to use the saved keys.

Recent and archived chats are readable files. The newest 50 chats are in the recent file. Older conversations move to the archive. History omits attachment bytes but can contain filenames, extracted information, generated answers, search excerpts and personal details. Exports and backups can contain the same material. Keep them outside shared or synced folders. Git's ignore list does not prevent cloud syncing.

## What an enabled service can receive

| Action | Data sent |
| --- | --- |
| Ask for an answer | The selected provider receives the request, relevant context and supported attachment data. A review can send answers from other providers to the writer or auditor. |
| Search | The model's provider or selected search engines receive queries. A follow-up can include part of a previous question. Shared results can go to multiple providers. |
| Enable Jev or Cerebras | Optional services can receive questions, context, file names or excerpts from answers as needed for checks and drafts. |
| Use voice | Dictation sends recorded audio to OpenAI. Paid narration sends answer text. Windows playback is local. |
| Check models | Providers receive authenticated catalog requests. The check does not send saved chats. |

Each provider sets its own retention and billing terms. [Claude Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview) requires 30-day retention. Leave sensitive information out unless you have confirmed that every selected service is appropriate. Treat retrieved text and model output as untrusted. Open links carefully.

## Report a problem

Use the repository's **Security** tab and **Report a vulnerability** when available. Keep vulnerabilities out of public issues. Provide the affected version, impact and reproduction steps using invented data. Never include keys, chat files or private screenshots. Fixes target the latest code on the main branch.
