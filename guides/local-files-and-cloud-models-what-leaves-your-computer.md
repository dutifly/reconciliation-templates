---
title: "When a Desktop AI Uses Your Local Files and Browser, What Data Reaches the Cloud?"
published: false
description: "See what stays on your computer when drafting a web form from a local PDF or triaging inbox requests, what reaches an AI model provider via API, and how offline replays work."
tags: security, privacy, ai, localfirst
canonical_url: https://www.dutifly.com/en/blog/local-files-and-cloud-models-what-leaves-your-computer
cover_image: https://www.dutifly.com/images/blog/local-files-and-cloud-models-what-leaves-your-computer/cover-en.png
---
Your local PDFs, spreadsheets, work browser sessions, saved workflows, and replays stay on your computer. When you run a task, Dutifly sends relevant webpage content and task inputs, including any needed document or table fields, to cloud model providers through their APIs. For task data, Dutifly retains only operational metadata in its cloud. Providers follow their own retention policies. Dutifly never uses your personal or project data for model training, and viewing replays works offline.

---

## Where data goes when preparing a web draft from a local file

Start with the delivery date and quantity in `BOL.pdf` and use those fields to prepare a claim. Enable **Pause before Submit** for a live review just before final submission. Cancelling, rejecting or timing out ends the run. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

During a run, the configured cloud model API receives the webpage, spreadsheet and document fields needed for the active step over an encrypted connection. Dutifly does not retain that content or use it for training. Providers apply their own API policies. See the [Privacy Policy](https://www.dutifly.com/en/privacy) for details.

## Item-by-item breakdown: local disk, model APIs, and Dutifly's cloud

| Data or asset | Where it lives | What happens during a task? | Retention & model-training rules |
| :--- | :--- | :--- | :--- |
| Local `PDF`, `.xlsx` and `.csv` files | Local disk | The configured cloud model API processes the fields needed for the current step | Dutifly does not retain these files or fields or use them for training. Providers apply their own API policies. |
| Website logins & 2FA sessions | Built-in work browser on your device | You sign in directly with the website; portal credentials and session cookies are not sent to model APIs | Complete 2FA and CAPTCHAs locally; never put passwords or secrets in task instructions |
| Learned site actions, workflows & rules | Your computer's local disk | Saved rules stay on your device to guide the steps; active task inputs go to the model provider | Dutifly does not retain your saved workflows, learned site capabilities, or personal rules in its cloud |
| Execution Replay | Local disk | Opening a replay makes no model API call and reloads no website | Inspect captured webpages, full PDF previews and working-copy cell changes offline |
| Active step webpage content & task inputs | Sent over API during execution | Sent to LLM service providers through cloud APIs to execute the active step | Dutifly retains no work webpage content or task inputs; LLM service providers process and retain data under their applicable policies |
| Task metadata, account & billing records | Dutifly cloud service | Records task types, execution status, and credit usage needed to operate the service | Full payment card numbers are handled by the payment processor, not stored by Dutifly; account and metadata records are kept for service delivery and legal compliance |

> **Try it with sample data**
> - **Live Browser Sandbox:** [Try the Shared Sandbox (play.dutifly.com)](https://play.dutifly.com/) *(simulated sample data, no login)*
> - [Dutifly Desktop](https://www.dutifly.com/en) for macOS (Apple silicon) and Windows (x64) includes $20 in trial credit, valid for 1 month, with no card required. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

## Can the AI see my other open windows?

On an operations or support monitor, a Slack or Teams notification can pop up next to your browser, or a separate internal document can stay open in another window. Tools that stream continuous full-desktop video capture whatever appears on the display unless you close every other app beforehand.

Dutifly does not stream your desktop monitor. It works inside its separate built-in work browser (separate from your personal Chrome profile) and with the local files you select for that task, so unrelated windows open beside your work are not part of the run.

## Reviewing evidence afterward

Dutifly edits a local `.xlsx` working copy. Export creates a new file and leaves the original untouched. After a run, open offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay) to step through captured webpage snapshots, switch to full previews of PDFs read during the task and compare before-and-after cell values in the working copy.

Opening saved evidence costs no credits and submits no form. Replay covers only tasks performed in Dutifly.

## Before connecting company websites or files

1. **Confirm system and cloud-AI authorization**: Connect only websites you are authorized to access and process only content approved for cloud AI services. If your compliance review needs details on the LLM providers used and their data policies, email `support@dutifly.com`.
2. **Keep credentials out of prompts**: Sign in and complete two-factor authentication directly in the built-in work browser, and never type passwords, tokens, or API keys into task instructions (configured API keys stay stored on your device).
3. **Start every new website with a read-only lookup**: After you [download Dutifly for macOS (Apple silicon) and Windows (x64)](https://www.dutifly.com/en), run your first task as a read-only summary and review the captured records in Execution Replay before asking Dutifly to edit a file copy or prepare a form draft.

---

## Frequently Asked Questions

### Does task execution happen entirely offline on my computer?

No. Your local files, portal login sessions, saved workflows, and Execution Replay snapshots are stored on your device, but running a task sends relevant work webpage content and task inputs through cloud APIs to large language model (LLM) service providers. Opening a saved Execution Replay afterward reads local snapshots without calling model APIs or reloading websites.

### What is the difference between what Dutifly retains and what LLM providers retain?

For each task, Dutifly retains operational metadata in its cloud, such as task type and execution status, and does not retain work webpage content or task inputs. Account, subscription, payment, and support records have separate retention rules in our Privacy Policy, and we never use your personal or project data for model training. LLM service providers process and retain API requests under their own applicable policies; email support@dutifly.com for details on the providers used.

### Can the AI see other open windows on my monitor while a task runs?

Dutifly does not stream your full desktop screen. It works inside its separate built-in work browser and with the local files you select for the task, so a Slack notification or another open window beside your work is not captured as desktop video.

### What rules should our staff follow when connecting work websites?

Connect only systems you are authorized to access and provide only content you are authorized to process with cloud AI services. Sign in and complete two-factor authentication directly inside the work browser, and never include passwords, API keys, or secrets in task instructions.

---

*Originally published at [https://www.dutifly.com/en/blog/local-files-and-cloud-models-what-leaves-your-computer](https://www.dutifly.com/en/blog/local-files-and-cloud-models-what-leaves-your-computer).*
