---
title: "Three ways to try Dutifly with invoices, freight bills, and shortage claims"
published: false
description: "Try a read-only supplier invoice check, audit 3PL freight charges in Excel, and prepare a shortage claim with a signed PDF. Verify each in Execution Replay."
tags: automation, excel, productivity, ai
canonical_url: https://www.dutifly.com/en/blog/repeat-website-work-dutifly
cover_image: https://www.dutifly.com/images/blog/repeat-website-work-dutifly/cover-en.png
---
Start with a read-only supplier check. Then try recording exceptions in a working copy or reviewing a live claim before submission.

---

These examples use simulated records. On macOS (Apple silicon) and Windows (x64), sign in to your own portal in the separate work browser and complete 2FA or CAPTCHA prompts yourself.

## 1. Match supplier invoices to Excel in read-only mode

> Compare posted invoices in my supplier portal with `AP-Open-Bills.xlsx`. Match by invoice number and flag missing bills or amounts that differ. Leave both sources unchanged.

Open **Execution Replay** and pick a flagged invoice. Compare the captured number and amount with the Excel row. If the bill appears to be missing, check whether the workbook dropped a leading zero from the invoice number before treating it as a new bill.

## 2. Audit 3PL freight weights and surcharges

> Match each shipment in `June-3PL-Freight-Bill.xlsx` to the fulfillment portal by shipment ID. Compare billed weight with shipped weight and check for duplicate surcharges. Write the exceptions to `Overcharges.xlsx`. Leave the portal unchanged.

A higher billed weight can reflect dimensional pricing. Check the weight basis and surcharge description before disputing a charge.

Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.

In offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay), switch steps to review captured webpages and compare cell values before and after a change. Whole-PDF previews require a saved or accessible linked file.

## 3. Prepare a shortage claim

Enable **Pause before Submit** for a live review just before final submission. Rejecting or canceling stops that write. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

> Match each shortage in `Disputed-POs.xlsx` to its purchase order in Vendor Central. Use the delivery date and carton count from the signed `BOL.pdf` on my computer. Attach the PDF and pause on the review screen before Submit.

Compare the draft with the signed bill of lading. Does the purchase order match? Is the quantity in cartons or individual units? Check the attached filename, then decide whether to submit in the portal. Offline Execution Replay reads local snapshots without reloading the live site or sending the form again.

## Save a rule for the next batch

Tell Dutifly, "If the signed document lists cartons but the portal asks for units, leave the quantity blank and flag the claim for me." Save the rule locally with **Workflow Memory** so it applies to the next batch of files.

---

> **Try it with sample data**
> - **Live Browser Sandbox:** [Try Dutifly Playground (play.dutifly.com)](https://play.dutifly.com) *(simulated sample data, no login)*
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

---

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

*Originally published at [https://www.dutifly.com/en/blog/repeat-website-work-dutifly](https://www.dutifly.com/en/blog/repeat-website-work-dutifly).*
