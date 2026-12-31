---
title: "What is Dutifly? How to check AI work with Execution Replay"
published: false
description: "Compare portal records with local spreadsheets and PDFs. Review a final submission live and inspect captured evidence offline afterward."
tags: ai, desktop, automation, productivity
canonical_url: https://www.dutifly.com/en/blog/what-is-dutifly
cover_image: https://www.dutifly.com/images/blog/what-is-dutifly/cover-en.png
---
Dutifly is a desktop AI app for macOS (Apple silicon) and Windows (x64). It compares records from work websites with files on your computer. Execution Replay keeps a local record of what the AI saw and changed.

---

## Which invoice did the AI read?

A supplier has corrected an invoice since you checked it this morning. The amount in your spreadsheet still looks wrong. Opening the portal now shows the new total. How do you find out which amount the AI saw?

Open the morning run in **Execution Replay**. The snapshot shows the invoice number and amount as they appeared at the time. If the saved or linked PDF is available, open the full preview and check the invoice total. For spreadsheet edits, inspect the old and new values.

Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.

## Try a read-only check first

Sign in to the supplier portal in Dutifly's isolated, built-in work browser. If the site asks for two-factor authentication (2FA) or your session expires, Dutifly waits for you to complete verification. Access depends on your permissions and the site's rules. You don't need to set up an API.

Choose a local workbook and a PDF invoice you know well. Give Dutifly a specific instruction.

> Match the invoice number, amount, and due date in the portal to the PDF and my open bills in Excel. Flag discrepancies. Leave the portal and workbook unchanged.

You can also use a CSV export. Pick one flagged invoice and compare its captured row with the PDF. If the mismatch comes from a different due date, you know exactly which field to investigate.

## What happens before Submit?

Enable **Pause before Submit** for a live review just before final submission. Rejecting or canceling stops that write. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

Dutifly marks unfinished runs as `incomplete`. Dutifly never automatically retries pending writes or writes with an unknown outcome. Check the destination before deciding whether to resubmit.

## What carries over to the next run?

Tell **Workflow Memory** how you handle exceptions. For example, "When the amounts match but the due dates differ, leave the date alone and flag it for me." Save that rule locally. Next time, Dutifly applies it to the current portal records and the new files.

Original files, signed-in sessions, workflows and replays stay on your device. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

New schedules automatically approve structured workflow writes by default. Choose manual approval in advanced settings for individual review. Keep the app running and the computer awake and online.

---

> **Try it with sample data**
> - **Live Browser Sandbox:** [Try Dutifly Playground (play.dutifly.com)](https://play.dutifly.com) *(simulated sample data, no login)*
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

---

*Originally published at [https://www.dutifly.com/en/blog/what-is-dutifly](https://www.dutifly.com/en/blog/what-is-dutifly).*
