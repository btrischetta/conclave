# Conclave

**Get a second opinion you can examine.**

Conclave is an independent Windows app for decisions where a missed detail could change your mind. Ask several AI providers the same question, compare what they disagree about and save the answer with a record of how it was reached.

[Choose your council](MODEL_MAINTENANCE.md) · [What's new in 4.0](CHANGELOG.md) · [Privacy](SECURITY.md) · [Roadmap](ROADMAP.md)

## Try a decision

> Our current supplier charges $900 a month. A new supplier wants $700 a month plus $3,000 to switch. We might close the site in a year. Should we switch? Check the arithmetic, make the strongest case against your recommendation and tell me which contract term to verify.

The price difference is $200 a month. The switch breaks even after 15 months. At 12 months it still costs $600 more. Now check **Sources**. Did a model assume the site stays open? Did anyone ask about cancellation fees? The most useful answer may be the one that spotted a missing term.

1. **Start in Synthesis.** Choose Light on the Council page. Available sources answer separately. A model you select weighs shuffled, lettered responses and writes the recommendation. A provider in an active review seat sits out as a source.
2. **Inspect the answer.** Open Sources and the run report. Slow replies may arrive after synthesis starts. At Thorough and Deep, a second provider normally checks the answer and can trigger a revision. Read the review to see what changed.
3. **Save the decision record.** Expand the coverage summary under the answer and download the text file. It includes the available question, answer, participating sources, review status, shared links and estimated cost. Read it before sharing.
4. **Test a changed assumption.** Ask what happens if the site stays open for 24 months. Synthesis follow-ups normally go to the writer alone. Choose **Full council this reply** for a fresh comparison.

Use **Research** when you want to compare conflicting claims on every turn. Several models can repeat the same mistake or draw on the same page. Check consequential claims against original evidence.

## Install on Windows

Use Windows 10 or 11, Python 3.14 and Git. Install in a private folder outside cloud sync. The app runs in a browser window on your PC. You supply your own provider API keys and pay those providers directly.

```powershell
git clone https://github.com/btrischetta/conclave.git
cd conclave
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\launch_conclave.bat
```

Next time, double-click **launch_conclave.bat**. If the window opens before the server is ready, refresh [the local app](http://127.0.0.1:8501). Close the terminal to stop it.

Open **Settings & API Keys**. Start with a writer and at least one other provider for a source. Choose a third for an independent audit. Select providers you have keys for in **Council**. No search service, helper or Tencent account is required. **Check models** compares your pickers with provider catalogs. A listed model can still require special access.

**Updating from an earlier Git installation** — Close the app, back up your history from Settings, then run `git pull --ff-only` in the same folder and repeat the install-dependencies command above. If Git reports local changes, preserve them before continuing. Recheck saved model choices and web settings after upgrading.

## What leaves your computer

Windows protects saved keys under your account. Chat history is readable on disk. Enabled providers can receive the question, relevant prior context and supported attachments. Reviewers receive other models' answers. Search services receive queries. Optional helpers, dictation and cloud speech can send additional data. **Read aloud on Windows** uses a local voice. [Read the data guide](SECURITY.md) before using confidential material.

**Seven providers form the preset lineup.** Seven more, including Tencent and NVIDIA, are available for manual comparisons. Light selects four before key and reviewer checks. Open **Council → Compare source costs** to compare standard rates on the same sample. Each model, search, audit or revision can add charges. Use Light first, look at the turn cost and set limits with your providers. Estimates can omit tool fees and missing usage. A subscription to a chat app may provide no API credit.

## Project

Created by [Brian Trischetta](https://github.com/btrischetta). Conclave is independently maintained. Providers supply their own services and have their own terms.

[Apache License 2.0](LICENSE) · [Notice](NOTICE) · [Contributing](CONTRIBUTING.md) · [Report a problem](https://github.com/btrischetta/conclave/issues)
