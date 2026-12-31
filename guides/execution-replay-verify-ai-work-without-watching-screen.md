---
title: "How to Check What AI Read, Changed, and Drafted With Execution Replay"
published: false
description: "Checking twenty records across websites and local files takes minutes; verifying which row the AI read, which spreadsheet cells changed, and what sits in a draft form without watching the screen for ten minutes is where Execution Replay helps."
tags: ai, automation, productivity, testing
canonical_url: https://www.dutifly.com/en/blog/execution-replay-verify-ai-work-without-watching-screen
cover_image: https://www.dutifly.com/images/blog/execution-replay-verify-ai-work-without-watching-screen/cover-en.png
---
Suppose a supplier updates a charge after your morning check. Open that Dutifly run in Execution Replay to see the amount the portal showed at the time. Live submission review happens separately during the run.

---

## 1. Which column did the AI read on row 14?

Modern local AI tools can already finish a twenty-item batch across signed-in websites and local files. Live desktop assistants and local coding agents can open tabs, read `.xlsx` sheets and PDFs, and report back a few minutes later: `"Checked 20 records, updated 4 rows in the workbook, and drafted 2 claims."`

For the person whose name goes on the work, that completion message leaves three questions open:

1. On row 14, did it read the portal's billed total or the remaining open balance?
2. Across a 400-row spreadsheet, which four cells actually changed, and what was in them before?
3. On the two drafted web forms, do the purchase order number, units, delivery date, and attached `BOL.pdf` match the source records before anyone clicks `Submit`?

Execution Replay lets you inspect evidence from a Dutifly run offline. It cannot reconstruct earlier work in other tools.

## 2. The three records inside Execution Replay

The available records depend on which pages, spreadsheets and documents the task used.

### 1. Captured portal rows from the moment the run executed

Open the relevant step to check its captured webpage snapshot.

At 9 a.m., the portal showed a `$120` discrepancy. By 3 p.m., the amount on the live website had changed. Opening the morning replay still shows the original `$120` row as it appeared at 9 a.m., so you do not waste half an hour wondering whether your workbook was wrong.

### 2. Before-and-after Excel cell comparisons

Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns. In replay, check the previous and updated values for the cells the run changed.

### 3. Full PDF previews

Switch to the step that read `BOL.pdf`. Open the full preview and check the purchase order and delivery date. Locate the relevant page yourself.

### Reviewing a live submission

Enable **Pause before Submit** for a live review just before final submission. Rejecting or canceling stops that write. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

Dutifly marks unfinished runs as `incomplete`. Dutifly never automatically retries pending writes or writes with an unknown outcome. Check the destination before deciding whether to resubmit.

> **Try it with sample data**
> - **Live Browser Sandbox:** [Try Dutifly Playground (play.dutifly.com)](https://play.dutifly.com) *(simulated sample data, no login)*
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

## 3. Comparing three ways to check finished AI work

| Sign-off question | Watching a live desktop assistant | Checking run summaries & logs (coding agents) | Offline Execution Replay (Dutifly) |
| :--- | :--- | :--- | :--- |
| **Can you use your computer while it runs?** | Shared-cursor tools occupy your mouse while clicking | Runs in the background while you work | Runs in an isolated built-in work browser; your main mouse stays free |
| **How do you audit a 20-item batch?** | Watch live on screen or check screenshots kept in chat | Read tool logs, check generated scripts, or spot-check tabs manually | Step through captured pages, full PDF previews and cell changes |
| **Clear without reading code?** | Visual, though fast page switches are easy to miss | Spreadsheet updates made via ad-hoc scripts may require checking the code or sheet | Shows changed cells and source rows directly in plain business terms |
| **What if a portal figure changes later?** | Depends on whether that row appeared in a retained screenshot | Depends on whether the run archived raw page rows locally | Preserves the portal row snapshot captured during that run |
| **What happens when you open the review?** | Navigating the live portal carries normal misclick risk | Reading logs does not touch live portals | Reads local snapshots offline without reloading sites or submitting forms |

## 4. Separating live execution from offline review

During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

When you open a saved Execution Replay afterward, **Dutifly reads only the snapshots stored on your computer.** Opening a replay never refreshes the business portal, never calls a model API, never repeats the task, and never submits a paused form.

## Start with one read-only check

To test how Dutifly checks records across multiple web apps before installing anything, open the shared [Dutifly Playground (`play.dutifly.com`)](https://play.dutifly.com) in your browser (use built-in sample data only) and compare its summary against the simulated apps on the left.

For a first [desktop run](https://www.dutifly.com/en), compare one invoice with a read-only portal lookup. Inspect the captured amount afterward.

---

## Frequently Asked Questions

### Is Execution Replay a screen recording video?

No. In offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay), switch steps to review captured webpages and compare cell values before and after a change. Whole-PDF previews require a saved or accessible linked file. Reviewing these records offline uses no credits.

### Can opening Execution Replay reload a website or submit a form by accident?

No. During execution, third-party cloud models process required webpage, spreadsheet and attached document or PDF content for the current step. Once the run finishes, Execution Replay snapshots stay on your local computer. Opening a saved replay reads those local snapshots offline without reloading the website, calling a model API, repeating the task, or submitting a form.

### What if a vendor or teammate edits a number on the portal later that day?

Execution Replay keeps the portal row snapshot captured when the task ran. If the live portal shows a different figure later that afternoon, comparing the live page with the morning replay shows what stood on screen during the morning check.

### How do I start safely on a production portal?

Start with a read-only check that leaves both the portal and workbook untouched. Enable `Pause before Submit` for live review before a final submission. Verify earlier saved drafts directly on the site.

---

*Originally published at [https://www.dutifly.com/en/blog/execution-replay-verify-ai-work-without-watching-screen](https://www.dutifly.com/en/blog/execution-replay-verify-ai-work-without-watching-screen).*
