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

A higher billed weight can reflect dimensional pricing. Check the weight basis and surcharge description before disputing a charge. Dutifly edits a local `.xlsx` working copy. Export creates a new file and leaves the original untouched. After a run, open offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay) to step through captured webpage snapshots, switch to full previews of PDFs read during the task and compare before-and-after cell values in the working copy.

## 3. Prepare a shortage claim

Enable **Pause before Submit** for a live review just before final submission. Cancelling, rejecting or timing out ends the run. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

> Match each shortage in `Disputed-POs.xlsx` to its purchase order in Vendor Central. Use the delivery date and carton count from the signed `BOL.pdf` on my computer. Attach the PDF and pause on the review screen before Submit.

Compare the draft with the signed bill of lading. Does the purchase order match? Is the quantity in cartons or individual units? Check the attached filename, then decide whether to submit in the portal. Offline Execution Replay reads local snapshots without reloading the live site or sending the form again.

## Save a rule for the next batch

Tell Dutifly, “If the signed document lists cartons but the portal asks for units, leave the quantity blank and flag the claim for me.” Save the rule locally with **Workflow Memory** so it applies to the next batch of files.

---

> **Try it with sample data**
> - **Live Browser Sandbox:** [Try Dutifly Playground (play.dutifly.com)](https://play.dutifly.com/) *(simulated sample data, no login)*
> - [Dutifly Desktop](https://www.dutifly.com/en) for macOS (Apple silicon) and Windows (x64) includes $20 in trial credit, valid for 1 month, with no card required. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

---

*Local files, isolated browser sessions, saved workflows, and offline Execution Replays stay on disk; active desktop steps process required page and file fields over encrypted cloud LLM APIs (excluded from model training; Dutifly servers retain no files or webpage text). Originally published at [https://www.dutifly.com/en/blog/repeat-website-work-dutifly](https://www.dutifly.com/en/blog/repeat-website-work-dutifly).*
