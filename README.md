# Reconciliation templates for accounts payable, freight and e-commerce

Download macro-free Excel workbooks and synthetic CSV and XLSX files. Check purchase orders against receipts and bills, investigate a missing deposit or review a carrier surcharge. All sample vendors, references, card numbers and amounts are fictional.

**[Try the hosted Playground](https://play.dutifly.com)** · **[Run the open-source benchmark](https://github.com/dutifly/accounting-ops-sandbox)** · **[Open the free checkers](https://www.dutifly.com/tools)**

## Engineering guides and practice files

Start with the [office AI pilot evaluation checklist](guides/office-ai-pilot-evaluation-checklist.md) to compare tools on a month of card activity, an interrupted shipment update or a missing page. Each exercise includes a result the reviewer can check against the sample files.

- [Portal downloads by ID and submission timeout holds](guides/portal-batch-downloads-and-timeout-duplicate-prevention.md) · [120-ID ledger](samples/portal-batch-id-download-log/)
- [Supplier PDF invoices in an existing Excel tracker](guides/varied-pdf-invoice-layouts-into-existing-excel-trackers.md) · [AP service period template](samples/supplier-pdf-invoice-tracker/)
- [Work browser isolation for weekly 2FA and Excel updates](guides/isolated-work-browser-vs-everyday-chrome-profile-matrix.md)
- [Excel batch interruption safety matrix](guides/excel-batch-interruption-safety-matrix.md) · [45-shipment interruption sample](samples/mid-batch-interruption-row34/)
- [Background browser and replay checks](guides/background-browser-replay-checks.md)
- [Yardi Breeze month-end export controls](guides/yardi-breeze-month-end-property-export-control.md) · [24-file property close sample](samples/yardi-breeze-month-end-control/)
- [AI workbook sign-off and portal source checks](guides/ai-workbook-edit-signoff-and-portal-source-checks.md)
- [Sage AP, 3PL charges, Shopify payouts and invoice allocations](guides/sage-ap-3pl-and-shopify-payout-audit-workpapers.md)

## From a workbook to a multi-site reconciliation

Start with a sample below. To test a browser or desktop agent, run the [Accounting Operations Sandbox](https://github.com/dutifly/accounting-ops-sandbox) locally. It includes simulated business systems, synthetic records and machine-readable reference answers. Match a payout to posted deposits by reference, check a return against the support log or reconcile a quarter for each of five accounting clients. To see Dutifly in action without installing software, use only sample data in the shared [Playground](https://play.dutifly.com).

## Free browser-local spreadsheet checkers

The checkers process files in your browser without uploading them. No signup is required.

| Live Tool (`www.dutifly.com/tools/*`) | Target Exception & Input Files | Repo Sample Dataset |
| :--- | :--- | :--- |
| **[3-Way Match Exception Checker](https://www.dutifly.com/tools/3-way-match-checker)** | Compares Purchase Orders, Goods Receipts, and Vendor Bills; flags partial-delivery overbilling, consolidated PO lines, 10x decimal price jumps, freight overages, and renumbered duplicate invoices | [`samples/3-way-match/`](./samples/3-way-match/) · [`samples/ap-3-way-match-alder/`](./samples/ap-3-way-match-alder/) |
| **[Amazon FBA Inbound & Inventory Ledger Checker](https://www.dutifly.com/tools/fba-inbound-discrepancy-checker)** | Matches 3P Seller Central FBA shipped carton exports against **Inventory Ledger (Detailed View)** receipts and prior reimbursements; flags cross-FC net shortages, inbound damage, and potential SKU mis-scan offsets | [`samples/fba-inbound/`](./samples/fba-inbound/) |
| **[Shopify Inventory "All States" CSV Checker](https://www.dutifly.com/tools/shopify-inventory-csv-checker)** | Validates `Products -> Inventory -> Export -> All states` CSVs, aggregates multi-bin warehouse count sheets into `On hand (new)` without wiping untracked rows, and verifies post-import snapshots | Built-in sample downloads on page |
| **[QuickBooks Bank CSV vs. Register Checker](https://www.dutifly.com/tools/quickbooks-bank-reconciliation-checker)** | Cross-checks raw bank or credit card CSV/OFX/QFX statements against QuickBooks Online account register exports; catches duplicate entries, missing transactions, sign flips, and `$0`-net offsetting errors | [`samples/quickbooks-bank/`](./samples/quickbooks-bank/) |
| **[3PL DIM Weight (`139 vs 166`) & Surcharge Calculator](https://www.dutifly.com/tools/freight-dim-weight-surcharge-checker)** | Instant no-CSV parcel audit comparing contracted DIM divisor (`166` / `194`) vs. carrier-billed (`139`), `L + 2W + 2H` girth tiers, residential/DAS surcharges, and compounded fuel surcharges | Built-in 5-line 3PL dispute batch |
| **[Duplicate Vendor Bills Checker](https://www.dutifly.com/tools/duplicate-vendor-invoice-checker)** | Normalizes vendor names and flags altered invoice numbers (`1042` vs. `INV-1042R`, `1042-A`, leading zeros, OCR character swaps) plus near-amount repeats within a 30-day window | Built-in sample downloads on page |
| **[1099-NEC vs. 1099-K Mixed Payment Checker](https://www.dutifly.com/tools/1099-nec-1099k-mixed-payment-checker)** | Deduplicates QuickBooks vendor ledgers against bank/Zelle/check exports, excludes IRC §6050W card/1099-K rows from Form 1099-NEC, checks 2026 `$2,000` / 2025 `$600` thresholds, and flags missing W-9s (no SSN uploads) | Built-in sample downloads on page |
| **[Compare Two Excel Files: Formula & Cell Checker](https://www.dutifly.com/tools/compare-two-excel-files)** | Compares original vs. updated `.xlsx` or `.csv` workbooks by primary key or row order, flagging formulas overwritten with constants and edits outside allowed columns | [`samples/ai-spreadsheet-edit-samples/`](./samples/ai-spreadsheet-edit-samples/) (4 suites, 12 `.xlsx` files + answer keys) |
| **[FedEx & UPS Surcharges vs. Shipping Sheet Checker](https://www.dutifly.com/tools/carrier-invoice-surcharge-checker)** | Matches carrier billing CSV/XLSX invoices against your shipping spreadsheet by tracking number to flag commercial docks billed Residential surcharges, `139 vs. 166` DIM bumps, and unexpected accessorials | Built-in sample downloads on page |

---

## Included `.xlsx` Reconciliation Workbooks

| Workbook | Target Workflow | Formula & Exception Rules Included | Step-by-Step Guide |
| :--- | :--- | :--- | :--- |
| [`workbooks/AP-2FA-Portal-Invoice-Tie-Out.xlsx`](./workbooks/AP-2FA-Portal-Invoice-Tie-Out.xlsx) | Weekly AP open-bills ledger vs. 2FA supplier / freight billing portal | Flags missing invoices (`INV-4022`), variances over `$50` (`INV-4021` `+$1,420`), minor wire/handling fees (`+$35`), and due-date mismatches (`INV-3086`) | [Reconcile 2FA Supplier & Freight Portals Against Excel](https://www.dutifly.com/en/blog/reconcile-2fa-supplier-freight-portals-excel) |
| [`samples/ap-3-way-match-alder/`](./samples/ap-3-way-match-alder/) (`Alder_3Way_Match_Sample.xlsx` + 3 CSVs) | AP 3-Way Match Sample Workbook - Alder simulated dataset, 5 flagged exceptions totaling `$4,247.60` | Line-level PO + posted warehouse receipt (`Col K` qty / `Col P` notes) + open vendor bill matching across 12 open bills (`$481.60` partial-shipment bearing gap, `$3,440.00` probable duplicate, `$150.00` unit-price gap, `$126.00` uncredited return, `$50.00` freight overage) | [Billed for 100 Bearings, Received 72: Flagging $481.60 Before AP Pays](https://www.dutifly.com/en/blog/3-way-match-partial-delivery-overbilling-audit) |
| [`workbooks/3PL-Freight-DIM-Weight-Audit.xlsx`](./workbooks/3PL-Freight-DIM-Weight-Audit.xlsx) | Weekly 3PL fulfillment bill vs. contract dimensional weight & accessorial terms | Computes `MAX(Actual, ROUNDUP((L*W*H)/Divisor, 0))` to flag wrong DIM divisors (`139` vs. `166`), scan-dimension jumps, and residential surcharges on commercial docks | [3PL invoice audits and live claim review](https://www.dutifly.com/en/blog/amazon-shortage-claims-3pl-invoice-audits-replay) |
| [`workbooks/Vendor-Central-Shortage-Claim-Checklist.xlsx`](./workbooks/Vendor-Central-Shortage-Claim-Checklist.xlsx) | Pre-submit staging for retailer / Amazon Vendor Central (1P) shortage disputes | Separates ready-to-draft POs from 3 hold conditions: cartons-vs-units ambiguity, missing signed BOL PDF, and wrong-PO PDF attachment | [Review a claim before submission](https://www.dutifly.com/en/blog/amazon-shortage-claims-3pl-invoice-audits-replay) |

---

## AI Spreadsheet Edit & Formula Corruption `.xlsx` Benchmark Suites

Reproducible before-and-after `.xlsx` pairs (`original.xlsx`, `ai-corrupted.xlsx`, `clean-working-copy-output.xlsx`, and `answer-key.json`) in [`samples/ai-spreadsheet-edit-samples/`](./samples/ai-spreadsheet-edit-samples/) for testing spreadsheet AI agents and [Compare Two Excel Files](https://www.dutifly.com/tools/compare-two-excel-files):

| Suite Folder | Failure Pattern Tested | Reference Guide |
| :--- | :--- | :--- |
| [`samples/ai-spreadsheet-edit-samples/samples/01-formula-overwritten-and-notes-wiped/`](./samples/ai-spreadsheet-edit-samples/samples/01-formula-overwritten-and-notes-wiped/) | `=E2-F2` & `=SUMIFS` formulas flattened to constants (including day-1 cached value `0 == 0` match) + wiped `Manager_Notes` | [Excel AI Tools for Existing Workbooks](https://www.dutifly.com/en/blog/excel-ai-tools-for-existing-workbooks) |
| [`samples/ai-spreadsheet-edit-samples/samples/02-hallucinated-missing-portal-numbers/`](./samples/ai-spreadsheet-edit-samples/samples/02-hallucinated-missing-portal-numbers/) | Missing portal prices replaced with guessed `$44.50`, hardcoded `0`, and XML text `""` strings breaking downstream formulas | [Stop AI From Guessing Missing Portal Numbers](https://www.dutifly.com/en/blog/stop-ai-guessing-missing-portal-numbers-in-excel) |
| [`samples/ai-spreadsheet-edit-samples/samples/03-cross-vendor-swap-and-column-inversion/`](./samples/ai-spreadsheet-edit-samples/samples/03-cross-vendor-swap-and-column-inversion/) | Lookalike vendor amount swaps, `-$895 -> +$895` credit memo sign flip, and `Quantity`/`Unit_Price` column inversion | [Manager Sign-Off Checklist for AI Excel Workbooks](https://www.dutifly.com/en/blog/manager-sign-off-checklist-for-ai-excel-workbooks) |
| [`samples/ai-spreadsheet-edit-samples/samples/04-interrupted-batch-working-copy-isolation/`](./samples/ai-spreadsheet-edit-samples/samples/04-interrupted-batch-working-copy-isolation/) | After a 60-order sync stops at row 35, compare an in-place edit with a separate copy marked `INCOMPLETE_NEEDS_PORTAL_CHECK` | [When Portal Batches Stop Halfway](https://www.dutifly.com/en/blog/prevent-half-updated-excel-files-when-portal-batches-stop) |

Also see our AR cash-application and multi-day payout reconciliation guides: [Match Lump-Sum Customer Payments to Multiple Invoices in Excel](https://www.dutifly.com/en/blog/match-lump-sum-payments-to-multiple-invoices-in-excel) and [Reconcile Multi-Day Shopify Payouts, Refunds & Fees in Excel](https://www.dutifly.com/en/blog/payment-reconciliation-in-excel).

---

## How to verify a result

1. **Check the source.** Match the transaction ID, date, currency and status. Two deposits can have the same amount. For a missing invoice, check for dropped leading zeros.
2. **Investigate exceptions.** Compare a freight charge with the contract divisor, cubic thresholds and rounding rules. A weight difference alone does not prove an overcharge.
3. **Review a claim.** Check the purchase order, carton or unit count, delivery date and attached PDF header. A signed bill of lading records the carrier handoff. It does not establish which individual items arrived.

See [accounts payable reconciliation](https://www.dutifly.com/en/scenarios/accounting-ap-reconciliation) and [shortage claims and 3PL audits](https://www.dutifly.com/en/scenarios/ecommerce-claims-3pl-audit) for worked examples.

## Using the templates with Dutifly Desktop

The workbooks and free checkers work independently. For recurring portal checks, [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. Registration includes **$20 in trial credit, valid for 1 month**, with no card required.

- **Start read-only.** Sign in to the portal yourself in the separate work browser. Complete any 2FA and CAPTCHA prompts there. [How it works](https://www.dutifly.com/en/how-it-works)
- **Keep the source file.** Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns. Undo applies only to eligible cells from the most recent save. Check advanced formatting and macros separately.
- **Review live.** Enable **Pause before Submit** to inspect the form just before final submission. Rejecting or canceling stops that write. Earlier steps such as `Save & Continue` may already have stored drafts on the server. Those drafts remain saved.
- **Check schedule settings.** New schedules automatically approve structured workflow writes by default. Choose manual approval in advanced settings for individual review. Keep Dutifly open and signed in with the computer awake and online.
- **Verify interrupted writes.** Unfinished runs are marked `incomplete` and retain step outcomes. Dutifly never automatically retries pending writes or writes with an unknown outcome. Check the destination before deciding whether to resubmit.
- **Review afterward.** Open [Execution Replay](https://www.dutifly.com/en/docs/execution-replay) offline at no credit cost. Step through captured webpages, open whole-PDF previews from saved or still accessible local files and compare before-and-after cell values in the working copy. Only runs performed in Dutifly have replay records.

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training. [Data handling](https://www.dutifly.com/en/security)

## License

The MIT license allows you to copy, adapt and use these templates in your own workflows.

---

## Practical Reconciliation & Desktop AI Verification Guides

| Guide (Markdown edition) | Canonical Article |
| :--- | :--- |
| [With ChatGPT Work and Claude Cowork Here, Why Build Dutifly Around Execution Replay?](./guides/gpt-work-claude-cowork-vs-execution-replay.md) | [dutifly.com](https://www.dutifly.com/en/blog/gpt-work-claude-cowork-vs-execution-replay) |
| [With ChatGPT Skydive and Browser Use, Does Turning Websites Into a CLI Still Matter?](./guides/why-turning-websites-into-cli-still-matters.md) | [dutifly.com](https://www.dutifly.com/en/blog/why-turning-websites-into-cli-still-matters) |
| [ChatGPT Skydive Is Faster. Can You Hand It Your Weekly Work?](./guides/chatgpt-skydive-vs-execution-replay-excel-reconciliation.md) | [dutifly.com](https://www.dutifly.com/en/blog/chatgpt-skydive-vs-execution-replay-excel-reconciliation) |
| [When a Work Website Has No API: Website-to-CLI Actions vs. Desktop RPA and Screen-Clicking AI](./guides/no-api-portals-learned-actions-vs-rpa-and-screen-clicking.md) | [dutifly.com](https://www.dutifly.com/en/blog/no-api-portals-learned-actions-vs-rpa-and-screen-clicking) |
| [How to Check What AI Read, Changed, and Drafted With Execution Replay](./guides/execution-replay-verify-ai-work-without-watching-screen.md) | [dutifly.com](https://www.dutifly.com/en/blog/execution-replay-verify-ai-work-without-watching-screen) |
| [Try Dutifly in Your Browser Before Installing It: A Live Workspace Tour](./guides/try-dutifly-playground-in-your-browser.md) | [dutifly.com](https://www.dutifly.com/en/blog/try-dutifly-playground-in-your-browser) |
| [Amazon shortage claims and 3PL invoice audits, from live review to offline replay](./guides/amazon-shortage-claims-3pl-invoice-audits-replay.md) | [dutifly.com](https://www.dutifly.com/en/blog/amazon-shortage-claims-3pl-invoice-audits-replay) |
| [How to Reconcile High-Volume 2FA Supplier & Freight Portals Against Excel Without Cloud Scrapers Breaking](./guides/reconcile-2fa-supplier-freight-portals-excel.md) | [dutifly.com](https://www.dutifly.com/en/blog/reconcile-2fa-supplier-freight-portals-excel) |
| [When a Desktop AI Uses Your Local Files and Browser, What Data Reaches the Cloud?](./guides/local-files-and-cloud-models-what-leaves-your-computer.md) | [dutifly.com](https://www.dutifly.com/en/blog/local-files-and-cloud-models-what-leaves-your-computer) |
| [Getting It Right Once Is a Start. What About Next Time?](./guides/reusable-workflows-agent-consistency.md) | [dutifly.com](https://www.dutifly.com/en/blog/reusable-workflows-agent-consistency) |
| [Handling Address Changes and Support Emails Across Gmail, Shopify, and ShipStation](./guides/customer-emails-shipping-changes-across-four-apps.md) | [dutifly.com](https://www.dutifly.com/en/blog/customer-emails-shipping-changes-across-four-apps) |
| [Stop Re-Explaining Rules in Every Chat: Save Recurring Web Work as a No-Code Workflow](./guides/turn-recurring-web-work-into-reusable-workflows.md) | [dutifly.com](https://www.dutifly.com/en/blog/turn-recurring-web-work-into-reusable-workflows) |
| [Three ways to try Dutifly with invoices, freight bills, and shortage claims](./guides/repeat-website-work-dutifly.md) | [dutifly.com](https://www.dutifly.com/en/blog/repeat-website-work-dutifly) |
| [What is Dutifly? How to check AI work with Execution Replay](./guides/what-is-dutifly.md) | [dutifly.com](https://www.dutifly.com/en/blog/what-is-dutifly) |
