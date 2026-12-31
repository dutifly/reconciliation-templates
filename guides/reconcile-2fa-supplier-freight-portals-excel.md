---
title: "How to Reconcile High-Volume 2FA Supplier & Freight Portals Against Excel Without Cloud Scrapers Breaking"
published: false
description: "Why cloud scrapers fail on 2FA vendor billing portals, and how bookkeepers run repeatable local Excel tie-outs backed by offline Execution Replay."
tags: automation, excel, security, productivity
canonical_url: https://www.dutifly.com/en/blog/reconcile-2fa-supplier-freight-portals-excel
cover_image: https://www.dutifly.com/images/blog/reconcile-2fa-supplier-freight-portals-excel/cover-en.png
---
Compare posted invoices in a supplier portal with a local workbook. Start with a read-only check. For exceptions, verify the invoice ID, amount and due date using captured records in offline Execution Replay.

---

## Why API tools still leave hours of manual AP portal work

Most US bookkeeping and CAS teams already have clean pipelines for their main channels: bank feeds flow into QuickBooks, and tools like A2X or Synder summarize standard store payouts.

The work that still stalls month-end close sits outside those connectors. Regional distributors, freight carriers, packaging vendors, and municipal portals rarely offer an API, almost never email line-item PDFs reliably, and sit behind 2FA or SMS login gates.

Someone on the team still has to sign in every week, open thirty or forty posted invoices, compare amounts and due dates against `AP-Open-Bills.xlsx`, and hunt down the two bills carrying an unapproved fuel surcharge or a price jump.

## Why cloud scrapers and brittle RPA break on 2FA portals

Hosting a browser bot in the cloud runs into three immediate walls on real accounting portals:

- **2FA and trusted-device checks.** A new device or expired session can trigger a fresh verification request.
- **No visibility when an agent guesses.** If a generic AI browser agent misreads a credit memo or swaps a date column, you only find out after the workbook is already wrong, or you waste ten minutes sitting there watching it click.
- **Credential exposure.** Handing vendor portal passwords to a third-party cloud vault is a non-starter for client books.

On macOS (Apple silicon) and Windows (x64), sign in yourself in the separate work browser. Your personal browser profile stays separate. Complete any 2FA or CAPTCHA prompts as they appear.

## Start with one high-volume portal (read-only first)

Start with **one** supplier or freight billing portal where your team checks dozens of rows every week.

1. **Connect the portal.** Sign in and check which operations are available to your account.
2. **Run a read-only Excel tie-out.** Attach `AP-Open-Bills.xlsx` and use a clear, read-only prompt:

> In the supplier billing portal, pull this week's posted invoices. Match invoice numbers and totals against `AP-Open-Bills.xlsx` and list missing bills or amount mismatches. Leave the portal and workbook unchanged.

3. **Review the exceptions in Execution Replay.**

![Dutifly workflow and review example](https://www.dutifly.com/images/home/hero-task-en-poster.png)

Check a `$1,420.00` difference in the recorded run.

- **Captured portal row:** View the exact webpage table row the AI read at runtime (for example, `#INV-4021` posted at `$4,820.00`).
- **Workbook.** Compare the captured invoice with the amount on the matching spreadsheet row. A read-only run leaves the workbook unchanged.
- **No live reloads:** Because the trace is saved locally, scrubbing through snapshots never refreshes the vendor portal or risks triggering a second action.

## Lock in your exception rules for next month's close

Once your first read-only run matches your expectations, coach your close rules directly in the sidebar, for example coding wire-fee shortfalls under `$40` to Bank Fees in column G while holding any invoice variance over `$50` for review.

Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.

In offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay), switch steps to review captured webpages and compare cell values before and after a change. Whole-PDF previews require a saved or accessible linked file.

---

> **Try it with sample data**
> - **Free 3-Way Match Checker:** [Compare POs, Goods Receipts & Vendor Bills in Your Browser](https://www.dutifly.com/tools/3-way-match-checker) *(partial deliveries & duplicate bills, 0 bytes uploaded)*
> - **Free QuickBooks Bank CSV Checker:** [Compare Bank/Card CSV vs. QuickBooks Register](https://www.dutifly.com/tools/quickbooks-bank-reconciliation-checker) *(0 bytes uploaded)*
> - **Live Browser Sandbox:** [Open Live Sandbox (play.dutifly.com)](https://play.dutifly.com) *(simulated sample data, no login)*
> - **Free Excel Workbook:** [Download AP Tie-Out Sample (.xlsx)](../workbooks/AP-2FA-Portal-Invoice-Tie-Out.xlsx) *(no email gate)*
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

---

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

*Originally published at [https://www.dutifly.com/en/blog/reconcile-2fa-supplier-freight-portals-excel](https://www.dutifly.com/en/blog/reconcile-2fa-supplier-freight-portals-excel).*
