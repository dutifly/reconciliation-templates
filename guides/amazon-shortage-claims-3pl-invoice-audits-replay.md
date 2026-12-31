---
title: "Amazon shortage claims and 3PL invoice audits, from live review to offline replay"
published: false
description: "Check freight charges, review a claim live before submission and inspect the captured evidence afterward."
tags: ecommerce, automation, excel, ai
canonical_url: https://www.dutifly.com/en/blog/amazon-shortage-claims-3pl-invoice-audits-replay
cover_image: https://www.dutifly.com/images/blog/amazon-shortage-claims-3pl-invoice-audits-replay/cover-en.png
---
Start with the shipment ID and the signed bill of lading. Use the contract to check freight charges, then verify the purchase order, quantity and attached proof before submitting a dispute.

---

## Where US e-commerce margin actually leaks

If you run operations or finance for a US brand, you probably already have catalog uploads and basic payout syncing covered. Native CSV imports, Matrixify, and accounting connectors handle the clean paths well.

The margin leaks happen in the messy exceptions those tools never touch:

- **3PL billing overcharges:** Weekly fulfillment spreadsheets where billed dimensional weight or accessorial surcharges disagree with actual shipped weights in your WMS or carrier portal.
- **Retailer shortage and chargeback claims.** A signed bill of lading can document a carton handoff. Check the receipt and the unit count separately before challenging a deduction.

Disputing those line items requires opening the portal, matching PO numbers against your local Excel sheet, pulling delivery dates and carton counts from PDF proofs, filling out a web dispute form, uploading the right attachment, and double-checking every field before hitting Submit.

## Why operators hesitate to hand dispute portals to AI

Submitting a dispute with the wrong PO reference, wrong unit count, or wrong attached PDF can get a valid claim permanently rejected. Because of that risk, most teams either do every line manually or sit over an AI agent's shoulder watching every field get typed.

Watching an agent click for twenty minutes defeats the point of automation. Review the prepared claim on the live portal before you submit.

## Workflow 1. Check the freight bill without changing the portal

Sign in to the fulfillment portal through the separate work browser. Complete any 2FA and CAPTCHA prompts yourself. Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.

> Match each billed shipment in `June-3PL-Freight-Bill.xlsx` to the fulfillment record by shipment ID. Flag weight differences and duplicate surcharges in the working copy. Leave portal records unchanged.

Check the billed weight against the contracted divisor and rounding rules before treating a difference as an overcharge. In offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay), switch steps to review captured webpages and compare cell values before and after a change. Whole-PDF previews require a saved or accessible linked file.

## Workflow 2. Review a shortage claim in Amazon Vendor Central

Enable **Pause before Submit** for a live review just before final submission. Rejecting or canceling stops that write. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

> Match each shortage in `Disputed-POs.xlsx` to its purchase order. Draft the dispute using the delivery date from the signed bill of lading. Flag any difference between cartons and units for my review.

![Dutifly workflow and review example](https://www.dutifly.com/images/home/hero-task-en-poster.png)

During live review, check three details before approving the final submission.

1. Match the PO reference in the draft to the workbook and the signed bill of lading.
2. Verify that the claim uses the requested unit of measure.
3. Confirm the delivery date and open the attached file to check its header.

Dutifly marks unfinished runs as `incomplete`. Dutifly never automatically retries pending writes or writes with an unknown outcome. Check the destination before deciding whether to resubmit.

---

> **Try it with sample data**
> - **Free 3PL DIM & Surcharge Calculator:** [Audit 139 vs. 166 DIM Divisors & Girth Cliffs](https://www.dutifly.com/tools/freight-dim-weight-surcharge-checker) *(no CSV or login, 0 bytes uploaded)*
> - **Free FBA Inbound & Ledger Checker:** [Compare FBA Shipments vs. Inventory Ledger Detailed View](https://www.dutifly.com/tools/fba-inbound-discrepancy-checker) *(0% fee, 0 bytes uploaded)*
> - **Live Browser Sandbox:** [Open Live Sandbox (play.dutifly.com)](https://play.dutifly.com) *(simulated sample data, no login)*
> - **Free Excel Workbook:** [Download 3PL Freight Audit (.xlsx)](../workbooks/3PL-Freight-DIM-Weight-Audit.xlsx) *(no email gate)*
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

---

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

*Originally published at [https://www.dutifly.com/en/blog/amazon-shortage-claims-3pl-invoice-audits-replay](https://www.dutifly.com/en/blog/amazon-shortage-claims-3pl-invoice-audits-replay).*
