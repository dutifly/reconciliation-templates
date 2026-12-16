# Accounting, 3PL Freight & Shortage Reconciliation Templates (`.xlsx`) + Browser-Local Checkers

Free, zero-macro Excel (`.xlsx`) workbooks, synthetic sample CSV/XLSX datasets, and **browser-local exception checkers** (`0` bytes uploaded, no signup) for US bookkeeping, accounts payable (AP), 3PL freight audit, Amazon FBA / Vendor Central, and Shopify inventory teams.

> **Synthetic Sample Data Notice:** Every vendor name, invoice number, shipment ID, PO reference, card number, and dollar amount in these workbooks and sample CSVs is **synthetic illustrative data** created for reproducible verification. None of these files contain customer records.

- **Free Browser-Local Spreadsheet Checkers (No Login · 0 Bytes Uploaded):** [https://www.dutifly.com/tools](https://www.dutifly.com/tools)
- **Try Multi-App Workflows Live in Browser (No Install / No Login):** [https://play.dutifly.com/](https://play.dutifly.com/)
- **Dutifly Desktop App (macOS & Windows, $20 free trial credit, no card):** [https://www.dutifly.com/en](https://www.dutifly.com/en)

---

## Free Browser-Local Spreadsheet Checkers & Calculators (`0 Bytes Uploaded`)

Every tool below runs 100% inside browser memory enforced by `Content-Security-Policy: connect-src 'none'` (open Chrome DevTools `F12 -> Network` to verify zero outbound data requests).

| Live Tool (`www.dutifly.com/tools/*`) | Target Exception & Input Files | Repo Sample Dataset |
| :--- | :--- | :--- |
| **[3-Way Match Exception Checker](https://www.dutifly.com/tools/3-way-match-checker)** | Compares Purchase Orders, Goods Receipts, and Vendor Bills; flags partial-delivery overbilling, consolidated PO lines, 10x decimal price jumps, freight overages, and renumbered duplicate invoices | [`samples/3-way-match/`](./samples/3-way-match/) |
| **[Amazon FBA Inbound & Inventory Ledger Checker](https://www.dutifly.com/tools/fba-inbound-discrepancy-checker)** | Matches 3P Seller Central FBA shipped carton exports against **Inventory Ledger (Detailed View)** receipts and prior reimbursements; flags cross-FC net shortages, inbound damage, and potential SKU mis-scan offsets | [`samples/fba-inbound/`](./samples/fba-inbound/) |
| **[Shopify Inventory "All States" CSV Checker](https://www.dutifly.com/tools/shopify-inventory-csv-checker)** | Validates `Products -> Inventory -> Export -> All states` CSVs, aggregates multi-bin warehouse count sheets into `On hand (new)` without wiping untracked rows, and verifies post-import snapshots | Built-in sample downloads on page |
| **[QuickBooks Bank CSV vs. Register Checker](https://www.dutifly.com/tools/quickbooks-bank-reconciliation-checker)** | Cross-checks raw bank or credit card CSV/OFX/QFX statements against QuickBooks Online account register exports; catches duplicate entries, missing transactions, sign flips, and `$0`-net offsetting errors | [`samples/quickbooks-bank/`](./samples/quickbooks-bank/) |
| **[3PL DIM Weight (`139 vs 166`) & Surcharge Calculator](https://www.dutifly.com/tools/freight-dim-weight-surcharge-checker)** | Instant no-CSV parcel audit comparing contracted DIM divisor (`166` / `194`) vs. carrier-billed (`139`), `L + 2W + 2H` girth tiers, residential/DAS surcharges, and compounded fuel surcharges | Built-in 5-line 3PL dispute batch |

---

## Included `.xlsx` Reconciliation Workbooks

| Workbook | Target Workflow | Formula & Exception Rules Included | Step-by-Step Guide |
| :--- | :--- | :--- | :--- |
| [`workbooks/AP-2FA-Portal-Invoice-Tie-Out.xlsx`](./workbooks/AP-2FA-Portal-Invoice-Tie-Out.xlsx) | Weekly AP open-bills ledger vs. 2FA supplier / freight billing portal | Flags missing invoices (`INV-4022`), variances over `$50` (`INV-4021` `+$1,420`), minor wire/handling fees (`+$35`), and due-date mismatches (`INV-3086`) | [Reconcile 2FA Supplier & Freight Portals Against Excel](https://www.dutifly.com/en/blog/reconcile-2fa-supplier-freight-portals-excel) |
| [`workbooks/3PL-Freight-DIM-Weight-Audit.xlsx`](./workbooks/3PL-Freight-DIM-Weight-Audit.xlsx) | Weekly 3PL fulfillment bill vs. contract dimensional weight & accessorial terms | Computes `MAX(Actual, ROUNDUP((L*W*H)/Divisor, 0))` to flag wrong DIM divisors (`139` vs. `166`), scan-dimension jumps, and residential surcharges on commercial docks | [3PL Invoice Audits & Shortage Claims With Pre-Submit Replay](https://www.dutifly.com/en/blog/amazon-shortage-claims-3pl-invoice-audits-replay) |
| [`workbooks/Vendor-Central-Shortage-Claim-Checklist.xlsx`](./workbooks/Vendor-Central-Shortage-Claim-Checklist.xlsx) | Pre-submit staging for retailer / Amazon Vendor Central (1P) shortage disputes | Separates ready-to-draft POs from 3 hold conditions: cartons-vs-units ambiguity, missing signed BOL PDF, and wrong-PO PDF attachment | [Pre-Submit Verification With Execution Replay](https://www.dutifly.com/en/blog/amazon-shortage-claims-3pl-invoice-audits-replay) |

---

## Recommended Verification Pattern (Read-Only First)

1. **Start read-only.** Connect one portal you check every week inside an isolated local work browser. Leave portal records and your original workbook unchanged; write flagged rows to an output tab or review copy.
2. **Verify source rows offline before booking adjustments.** In Dutifly's offline **Execution Replay**, compare the captured portal row side-by-side with the before-and-after Excel cell values without reloading the live portal.
3. **Keep final `Submit` human-controlled.** For dispute or claim forms, pause on the review screen before `Submit` and check four items: PO/invoice match, units vs. cartons basis, carrier delivery date, and attached PDF header.
4. **Domain caveat on 3PL & shortage audits:** A difference between actual weight and billed weight is a flag for human review alongside your contract rate card, cubic thresholds, and rounding rules—not automatic proof of overbilling. Similarly, a signed Bill of Lading documents carrier carton handoff and does not by itself guarantee SKU-level claim approval.

## License

MIT — free to copy, adapt, and use in internal finance, bookkeeping, CAS, and operations workflows.

---

## Practical Reconciliation & Desktop AI Verification Guides

| Guide (Markdown Mirror) | Canonical Article |
| :--- | :--- |
| [With ChatGPT Work and Claude Cowork Here, Why Build Dutifly Around Execution Replay?](./guides/gpt-work-claude-cowork-vs-execution-replay.md) | [dutifly.com](https://www.dutifly.com/en/blog/gpt-work-claude-cowork-vs-execution-replay) |
| [With ChatGPT Skydive and Browser Use, Does Turning Websites Into a CLI Still Matter?](./guides/why-turning-websites-into-cli-still-matters.md) | [dutifly.com](https://www.dutifly.com/en/blog/why-turning-websites-into-cli-still-matters) |
| [ChatGPT Skydive Is Faster. Can You Hand It Your Weekly Work?](./guides/chatgpt-skydive-vs-execution-replay-excel-reconciliation.md) | [dutifly.com](https://www.dutifly.com/en/blog/chatgpt-skydive-vs-execution-replay-excel-reconciliation) |
| [When a Work Website Has No API: Website-to-CLI Actions vs. Desktop RPA and Screen-Clicking AI](./guides/no-api-portals-learned-actions-vs-rpa-and-screen-clicking.md) | [dutifly.com](https://www.dutifly.com/en/blog/no-api-portals-learned-actions-vs-rpa-and-screen-clicking) |
| [How to Check What AI Read, Changed, and Drafted With Execution Replay](./guides/execution-replay-verify-ai-work-without-watching-screen.md) | [dutifly.com](https://www.dutifly.com/en/blog/execution-replay-verify-ai-work-without-watching-screen) |
| [Try Dutifly in Your Browser Before Installing It: A Live Workspace Tour](./guides/try-dutifly-playground-in-your-browser.md) | [dutifly.com](https://www.dutifly.com/en/blog/try-dutifly-playground-in-your-browser) |
| [Line-by-Line Amazon Shortage Claims & 3PL Invoice Audits: Pre-Submit Verification With Execution Replay](./guides/amazon-shortage-claims-3pl-invoice-audits-replay.md) | [dutifly.com](https://www.dutifly.com/en/blog/amazon-shortage-claims-3pl-invoice-audits-replay) |
| [How to Reconcile High-Volume 2FA Supplier & Freight Portals Against Excel Without Cloud Scrapers Breaking](./guides/reconcile-2fa-supplier-freight-portals-excel.md) | [dutifly.com](https://www.dutifly.com/en/blog/reconcile-2fa-supplier-freight-portals-excel) |
| [When a Desktop AI Uses Your Local Files and Browser, What Data Reaches the Cloud?](./guides/local-files-and-cloud-models-what-leaves-your-computer.md) | [dutifly.com](https://www.dutifly.com/en/blog/local-files-and-cloud-models-what-leaves-your-computer) |
| [Getting It Right Once Is a Start. What About Next Time?](./guides/reusable-workflows-agent-consistency.md) | [dutifly.com](https://www.dutifly.com/en/blog/reusable-workflows-agent-consistency) |
| [Handling Address Changes and Support Emails Across Gmail, Shopify, and ShipStation](./guides/customer-emails-shipping-changes-across-four-apps.md) | [dutifly.com](https://www.dutifly.com/en/blog/customer-emails-shipping-changes-across-four-apps) |
| [Stop Re-Explaining Rules in Every Chat: Save Recurring Web Work as a No-Code Workflow](./guides/turn-recurring-web-work-into-reusable-workflows.md) | [dutifly.com](https://www.dutifly.com/en/blog/turn-recurring-web-work-into-reusable-workflows) |
| [Three ways to try Dutifly with invoices, freight bills, and shortage claims](./guides/repeat-website-work-dutifly.md) | [dutifly.com](https://www.dutifly.com/en/blog/repeat-website-work-dutifly) |
| [What is Dutifly? How to check AI work with Execution Replay](./guides/what-is-dutifly.md) | [dutifly.com](https://www.dutifly.com/en/blog/what-is-dutifly) |
