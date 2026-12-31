---
title: "ChatGPT Skydive Is Faster. Can You Hand It Your Weekly Work?"
published: false
description: "OpenAI's new Mac assistant can click and type as you talk. What happens when you need to check its work before submitting anything?"
tags: ai, macos, productivity, automation
canonical_url: https://www.dutifly.com/en/blog/chatgpt-skydive-vs-execution-replay-excel-reconciliation
cover_image: https://www.dutifly.com/images/blog/chatgpt-skydive-vs-execution-replay-excel-reconciliation/cover-en.png
---
ChatGPT Skydive lets you talk or type while it operates your Mac. Dutifly runs recurring tasks in a separate work browser on macOS (Apple silicon) and Windows (x64). Review the final submission live when enabled and inspect captured evidence offline afterward.

---

## How Skydive speeds up desktop work

On December 14, 2026, OpenAI began rolling out [Skydive](https://openai.com/index/meet-skydive/) in the ChatGPT desktop app for macOS.

Earlier computer-use agents often had to capture a new screenshot after each click. Skydive streams live desktop video to `GPT-6.1 Terra` and accepts typed or spoken instructions. Compared with the previous Fast computer-use mode running the same model, Skydive responded to new screen information 17x faster on Default and 26x faster on Fastest (available on Pro 500 at launch). On the OSWorld 2.1 desktop benchmark, average completion time dropped from about 11 minutes to about 2 minutes at similar accuracy. As noted in OpenAI's [macOS Skydive guide](https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac), you can also slow down clicks and typing without changing the model speed.

If ChatGPT can read your screen and operate apps directly, can you hand it the recurring jobs you run every week?

## What happens when you need to approve the result?

If you are looking for a setting in an unfamiliar app or adjusting the layout on two slides, Skydive can point to the control or make the change while you watch. You are already focused on that window, and you can click Stop whenever you want to take over.

Imagine that every Friday you have 40 supplier bills in a two-factor authentication (2FA) portal to check against a local Excel workbook, or a claim form to fill from signed delivery PDFs. Before handing a batch like that over, three practical questions come up:

1. **Can I keep working while it runs?** When an assistant shares your primary cursor, switching to another window may interrupt the task. Any chat notification or second client file visible on your monitor also appears in the desktop stream unless you close it beforehand.
2. **What did it change before I approved the result?** If an amount looks off or a web form is ready to send, can you inspect the source row it read and the cells it edited without re-checking every page in the live portal?
3. **Will next week's file follow the same rules?** Should two entries with the same order number be combined? Which dollar differences need human review? Those decisions should carry over automatically when a new workbook arrives.

## How Dutifly runs a recurring task

### 1. A separate browser for work websites

Sign in to the portal through Dutifly's built-in work browser. Complete any two-factor authentication yourself, then select the local `.xlsx`, `.csv`, or `PDF` files for the task (access always stays within your account permissions and each site's policies). Dutifly works inside that separate browser window and your chosen files, leaving your mouse cursor and personal Chrome profile free.

### 2. Review the draft before submission

Enable **Pause before Submit** for a live review just before final submission. Rejecting or canceling stops that write. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.

In offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay), switch steps to review captured webpages and compare cell values before and after a change. Whole-PDF previews require a saved or accessible linked file.

### 3. What the workflow remembers next month

Dutifly saves two kinds of information locally:

- **Learned portal actions**: Once connected to a portal, Dutifly learns how to retrieve records, download documents, and fill in drafts so future runs can call those actions directly.
- **Inspectable workflows and rules**: You can save the matching order, exception thresholds, and final checks in a local workflow to reuse on future files.

We tested workflow reuse with a refund reconciliation. In the first session, we saved nine steps covering duplicate requests, revisions, priority, available balances, and final checks. In each of two later sessions, we supplied a new workbook and the same short instruction (`Reconcile the refunds in the attached workbook and put the result in outputs/.`).

In the first follow-up, `P-W02` was approved. In the second, `P-W01` had changed from normal to urgent, so it took priority and was approved instead. The `WEST` group's approved total was `$6` (`600 cents`) both times.

Both results passed verification. Looking only at the total would have hidden which request was approved. The saved workflow reused the decision rules and recalculated the result from the new file.

In a separate [three-round consistency study](https://www.dutifly.com/en/blog/reusable-workflows-agent-consistency), we selected 22 Toolathlon tasks with inconsistent results. Both agents used the same execution model (`gpt-6.1-sol` at low reasoning effort). Baseline Toolathlon Agent passed all three rounds on `8/22` tasks (`36.4%`). Dutifly Agent, reusing successful workflows in later rounds, passed all three rounds on `22/22` tasks (`100%`). Those results apply specifically to the 22 selected tasks and documented test procedure.

> **Try it with sample data**
> - [Try the hosted Playground](https://play.dutifly.com) with synthetic records.
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

## Feature comparison (December 14, 2026)

| Dimension | ChatGPT Skydive | Dutifly |
| :--- | :--- | :--- |
| **Primary use** | Live assistance on your active Mac desktop | Running recurring tasks with saved rules and offline review records |
| **How it operates** | Streams live desktop video to `GPT-6.1 Terra` with typed or voice input; moves your active cursor (action speed adjustable) | Uses learned portal actions inside a built-in work browser; processes local `.xlsx`/`.csv` files and reads `PDF` documents |
| **Operating systems** | macOS at launch (Windows announced as coming soon) | Windows (x64) and macOS (Apple silicon) |
| **Cursor & multitasking** | Shares your desktop cursor; mouse or keyboard input may pause actions, and Stop or double `Escape` within 1s (outside active text fields) ends the task | Runs in its own work browser window so your cursor and other apps stay free |
| **Checking accuracy** | Watch live screen overlays, slow down actions, or step in mid-run | Review captured webpages, full PDF previews and working-copy cell changes by step after the run |
| **Before submission** | Briefly pauses for review before certain actions, such as sending a message or permanently deleting a file | Enable `Pause before Submit` for live review of the final submission |
| **Data handling** | Streams desktop video and microphone audio when listening is on | Original files, sessions, workflows and replays stay local. Cloud providers process required page and file content over encrypted connections under their API policies. |
| **Reuse across runs** | Custom instructions for general preferences plus spoken or typed instructions | Locally saves learned portal actions, matching order, exception thresholds, and final checks |
| **Pricing & quota** | Usage counts toward the applicable plan quota | $20 in trial credit, valid for 1 month, with no card required |

## Which one fits your work?

Choose Skydive when you work on a Mac, subscribe to ChatGPT Pro or Business Premium, and want to talk or type through an ad hoc task while watching it happen on screen.

Choose Dutifly on macOS (Apple silicon) and Windows (x64) when you need to keep working during a batch run, review source records and drafts before submission, and reuse the same rules and final checks on next month's files.

Start with a read-only comparison on one familiar portal, then check a captured row against your workbook in Execution Replay.

---

## Frequently Asked Questions

### Who can use ChatGPT Skydive at launch?

Beginning December 14, 2026, OpenAI started rolling out Skydive in the macOS ChatGPT desktop app, with Windows support announced for a later release. Access covers individual ChatGPT Pro ($100, $200, and $500/month) plans outside the EEA, the UK, and Switzerland, plus assigned ChatGPT Business Premium seats where ChatGPT is available. Dutifly runs on both Windows (x64) and macOS (Apple silicon).

### How do I verify what changed without watching the screen for the whole run?

In Skydive, you can slow down its clicking and typing speed or stop it on a page to inspect. In Dutifly, review the final submission live with `Pause before Submit` enabled. Offline replay covers only tasks that ran in Dutifly.

### Can I keep using my mouse and other apps while a task runs?

Skydive shares your desktop cursor. Moving your mouse or typing can pause some actions, though Skydive may resume pointer control; to stop a task completely, click Stop or press Escape twice within one second when a text input field is not active. Dutifly runs inside its separate work browser and your selected local files, leaving your cursor and personal Chrome profile free.

### What desktop or workbook data is sent to the AI provider?

Skydive streams your desktop while it works and processes microphone audio when voice listening is enabled. Dutifly keeps your files, signed-in sessions, workflows and replays on your device. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

### How do pricing and weekly usage allowances compare?

Skydive draws from the applicable ChatGPT and Codex quota. Dutifly includes $20 in trial credit, valid for 1 month, with no card required. Viewing a saved replay offline uses no credits.

---

*Originally published at [https://www.dutifly.com/en/blog/chatgpt-skydive-vs-execution-replay-excel-reconciliation](https://www.dutifly.com/en/blog/chatgpt-skydive-vs-execution-replay-excel-reconciliation).*
