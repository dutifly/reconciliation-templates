---
title: "What is Dutifly? How to check AI work with Execution Replay"
published: false
description: "Dutifly checks portal records against local Excel files and PDFs. See which rows the AI read, which cells changed, and where a draft paused before Submit."
tags: ai, desktop, automation, productivity
canonical_url: https://www.dutifly.com/en/blog/what-is-dutifly
cover_image: https://www.dutifly.com/images/blog/what-is-dutifly/cover-en.png
---
**Summary:** Dutifly is a desktop AI app for macOS and Windows. It compares records from work websites with files on your computer. Execution Replay keeps a local record of what the AI saw and changed.

---

## Which invoice did the AI read?

A supplier has corrected an invoice since you checked it this morning. The amount in your spreadsheet still looks wrong. Opening the portal now shows the new total. How do you find out which amount the AI saw?

Open the morning run in **Execution Replay**. The snapshot shows the invoice number and amount as they appeared at the time. If Dutifly updated a cell in Excel, you can see its previous value and the value it wrote.

## Try a read-only check first

Sign in to the supplier portal in Dutifly’s isolated, built-in work browser. If the site asks for two-factor authentication (2FA) or your session expires, Dutifly waits for you to complete verification. Access depends on your permissions and the site’s rules. You don’t need to set up an API.

Choose a local workbook and a PDF invoice you know well. Give Dutifly a specific instruction.

> Match the invoice number, amount, and due date in the portal to the PDF and my open bills in Excel. Flag discrepancies. Leave the portal and workbook unchanged.

You can also use a CSV export. Pick one flagged invoice and compare its captured row with the PDF. If the mismatch comes from a different due date, you know exactly which field to investigate.

## What happens before Submit?

If you ask Dutifly to prepare a dispute, it fills in the form and pauses on the review screen. Check the draft against the invoice before deciding whether to submit. Replay reads snapshots on your computer. It works offline, so opening it neither refreshes the portal nor sends the dispute again.

## What carries over to the next run?

Tell **Workflow Memory** how you handle exceptions. For example, “When the amounts match but the due dates differ, leave the date alone and flag it for me.” Save that rule locally. Next time, Dutifly applies it to the current portal records and the new files.

Your spreadsheets, PDFs, workflows, and replays stay on your computer. During a run, model services process only the page and table context needed for the current step. They do not use it for model training. Dutifly does not retain files or webpage text on its servers.

[Try a read-only check](https://www.dutifly.com/en#first-task) with $20 in free trial credit. No card is required.

---

> **Try It Yourself (Zero Install / Free Templates)**
> - **Live Browser Sandbox:** [Try Dutifly Playground (play.dutifly.com)](https://play.dutifly.com/) *(simulated sample data, no login)*
> - **Desktop App (macOS & Windows):** [Download Dutifly ($20 free trial credit, no card)](https://www.dutifly.com/en#start)

---

*Originally published at [https://www.dutifly.com/en/blog/what-is-dutifly](https://www.dutifly.com/en/blog/what-is-dutifly).*
