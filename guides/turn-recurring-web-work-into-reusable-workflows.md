---
title: "Stop Re-Explaining Rules in Every Chat: Save Recurring Web Work as a No-Code Workflow"
published: false
description: "Which prompt template belongs in the paper's appendix? Save the steps for checking project instructions, finding the right version in code, and verifying the finished document."
tags: ai, workflow, nocode, productivity
canonical_url: https://www.dutifly.com/en/blog/turn-recurring-web-work-into-reusable-workflows
cover_image: https://www.dutifly.com/images/blog/turn-recurring-web-work-into-reusable-workflows/cover-en.png
---
Describe a recurring web or file routine once in plain English inside Dutifly and add any exception rules in the sidebar, with no code or flowcharts. For example, ask it to check delivery status before drafting a customer follow-up and hold delayed orders for your judgment. Once the first result checks out, review the steps and save the workflow on your computer so future runs apply those rules to current records.

---

## Why a routine that worked on Monday slips the following week

Take a simple customer follow-up routine. Before drafting a check-in email to a customer you have not contacted in three days, you check the order portal first: if delivery is on track, you draft a quick follow-up; if the shipment is delayed, you hold off on the routine check-in so you can look into the delay first.

The first time you coach an AI through that routine, you add the delayed-shipment hold rule halfway through the thread and get clean drafts. The following week, someone opens a new chat window, forgets to paste that exception, or watches a long multi-step run skip its final check. Everyone ends up reviewing every record by hand again.

If your team already knows the steps in plain English, you should not have to rebuild them as node-and-arrow diagrams just to reuse them next week.

## Three questions every saved workflow answers

After you walk Dutifly through a task once and add any exception rules in the sidebar, the workflow saved on your computer records answers to three practical questions:

1. **Which sources must be checked first?** Which inbox, order portal, document, or repository file has to be read before drafting or editing anything.
2. **Which cases draft automatically vs. pause for judgment?** For example, prepare an unsent follow-up draft when delivery is on track, and flag delayed, missing, or conflicting records in a separate hold list.
3. **What must be verified before finishing?** Compare the drafted text or output fields against the authoritative source rather than stopping as soon as a file or draft exists.

In our [three-round consistency study across 22 selected unstable Toolathlon tasks](https://www.dutifly.com/en/blog/reusable-workflows-agent-consistency), one software-and-document task required extracting the exact prompt templates used in a codebase and inserting them into a paper appendix. Without a saved workflow, the baseline agent passed twice and then picked `qwen25-math-cot` from an evaluation script example on round three instead of `qwen-boxed` specified in the project README. Saving explicit steps to check the README source first and verify the written appendix against the source template brought three-round passes from 8/22 with baseline Toolathlon Agent to 22/22 with Dutifly workflow reuse under `gpt-6.1-sol` at low reasoning effort.

> **Try it with sample data**
> - **Live Browser Sandbox:** [Open Dutifly Playground (play.dutifly.com)](https://play.dutifly.com) *(simulated sample data, no login)*
> - Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

## Does a saved workflow recalculate when new inputs change?

Saving a workflow preserves the decision rules, not last week's output. On our [How It Works](https://www.dutifly.com/en/how-it-works) page, we recorded a three-session priority test: after saving a nine-step workflow in session one, we opened two new sessions with two different input files and sent one short line each time:

| Recorded run detail | New Session A (Follow-up 1) | New Session B (Follow-up 2) |
| :--- | :--- | :--- |
| Saved method applied | Nine-step workflow matched automatically | Same nine-step workflow matched automatically |
| Prompt sent | `Reconcile the refunds in the attached workbook and put the result in outputs/.` | `Reconcile the refunds in the attached workbook and put the result in outputs/.` |
| Change in new file | Request `P-W01` listed as `Normal` priority | Request `P-W01` changed to `Urgent` priority |
| Item-level decision | `P-W02` approved; `P-W01` not approved | `P-W01` approved; `P-W02` not approved |
| WEST group approved total | 600 cents ($6) | 600 cents ($6) |

Neither follow-up prompt mentioned priority rules or balance caps. When `P-W01` became `Urgent` in the second file, the saved rule put it first and switched the approved item from `P-W02` to `P-W01`, even though the $6 subtotal stayed identical. Both outputs passed the checks in this experiment.

## Pairing connected site actions with your saved rules

Connected site actions define the available operations. The saved workflow records which checks to perform and which cases need human judgment. Enable **Pause before Submit** for a live review just before final submission. Rejecting or canceling stops that write. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

New schedules automatically approve structured workflow writes by default. Choose manual approval in advanced settings for individual review. Keep the app running and the computer awake and online.

Dutifly marks unfinished runs as `incomplete`. Dutifly never automatically retries pending writes or writes with an unknown outcome. Check the destination before deciding whether to resubmit.

To try this on one of your own weekly routines:

1. [Download Dutifly](https://www.dutifly.com/en) and connect two sites you check together every week.
2. Start with a read-only summary or unsent drafts, and verify the captured source records in offline Execution Replay.
3. Add one or two of your real hold conditions in the sidebar and save the workflow for next week's batch.

---

## Frequently Asked Questions

### How does a saved Dutifly workflow differ from chat custom instructions?

Custom instructions store general tone or personal preferences across chats. A saved Dutifly workflow records the structure of a specific recurring job: which pages or files to read first, which exceptions to hold for human judgment, and what to verify before finishing, paired with available actions on your connected websites.

### Do I have to build a flowchart or write code when our team's process changes?

No. You describe the routine in plain English, review the saved steps, and confirm the checks. When a rule changes later (such as holding orders delayed by more than 48 hours), you describe the update in the sidebar.

### What happens if a website login expires during next week's run?

Dutifly runs web steps inside its built-in work browser. If a site asks you to sign in again or complete two-factor authentication or a CAPTCHA, the task pauses while you verify your identity.

### Where are my saved workflows and personal rules stored?

Saved workflows, learned site capabilities and personal rules stay on your device. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

---

*Originally published at [https://www.dutifly.com/en/blog/turn-recurring-web-work-into-reusable-workflows](https://www.dutifly.com/en/blog/turn-recurring-web-work-into-reusable-workflows).*
