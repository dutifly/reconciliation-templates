# AP 3-Way Match Sample Workbook (`Alder_3Way_Match_Sample.xlsx`)

Sanitized, simulated manufacturing and distribution dataset (`Alder`) for testing line-level 3-way matching across purchase orders, posted warehouse receipts, and vendor bills before a weekly ACH payment run.

## What Is Inside This Folder

- **`Alder_3Way_Match_Sample.xlsx`**: 3-tab Excel workbook containing:
  1. `Purchase Orders` (12 POs, 17 ordered lines)
  2. `Receipts` (18 rows: 17 `Posted` receipts/returns including `-10 FT` vendor return `RT-26-19`, plus 1 unposted `Draft` receipt `GR-26-459` pending QC sign-off)
  3. `Vendor Invoices` (16 rows total: 1 earlier `Paid` voucher `AP-26-1621` used to reconcile split deliveries on `PO-2611-138`, plus 12 `Open` vouchers covering 15 unpaid lines totaling `$24,357.60`)
- **`01_Purchase Orders.csv`**, **`02_Receipts.csv`**, **`03_Vendor Invoices.csv`**: Split CSV exports of the same three tabs.

## Field Mapping & Expected Review Exceptions (`$4,247.60` Flagged for Review)

Join records by `PO No.` + `PO Line` + `Item No.`, net `Posted` receipt `Quantity Change` values (excluding `Draft` rows), and check prior `Paid` vouchers on split orders:

| Exception Flagged | PO / Voucher Reference | Source Basis in Workbook | Amount to Review |
| :--- | :--- | :--- | ---: |
| **Probable duplicate voucher** | `PO-2611-142` / `AP-26-1673` & `AP-26-1683` | Vendor invoice `BM-261204-09` (`40 x $86.00` sensors) keyed twice against one 40-unit receipt (needs confirmation) | **`$3,440.00`** |
| **Partial receipt billed in full** | `PO-2611-139` line 10 / `AP-26-1676` | 100 bearings billed (`$17.20`), Column K of `GR-26-448` logs `72` received, Column P notes `Balance on next shipment` (line 20's 16 locknuts arrived in full) | **`$481.60`** |
| **Unit cost above PO rate** | `PO-2611-140` line 10 / `AP-26-1671` | 60 motor cables received, billed at `$50.50` vs. `$48.00` PO contract price | **`$150.00`** |
| **Subsequent return not yet credited** | `PO-2611-141` line 10 / `AP-26-1678` | 100 FT cable carrier billed on `12/05`; posted `-10 FT` return `RT-26-19` on `12/07` lowered net receipts to 90 FT | **`$126.00`** |
| **Freight above PO cap** | `PO-2611-144` line 20 / `AP-26-1680` | Merchandise matched; freight billed at `$230.00` vs. `$180.00` on PO | **`$50.00`** |
| **Total Flagged for AP Review** | **5 billing exceptions** | **3 separate internal QC / PO-line reference holds (`AP-26-1690`, `AP-26-1686`, `AP-26-1693`) excluded pending internal check** | **`$4,247.60`** |

## Try a read-only check

Compare the sample against the [three-way match walkthrough](https://www.dutifly.com/en/blog/3-way-match-partial-delivery-overbilling-audit) or try the [browser-local checker](https://www.dutifly.com/tools/3-way-match-checker). For a simulated procurement desk, open the [Playground](https://play.dutifly.com). All companies, voucher IDs and amounts in this exercise are fictional.

[Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. Registration includes $20 in trial credit for one month with no card required. Sign in yourself and request a read-only comparison. Check the recorded steps before saving a workflow. If you later request edits, use a local working copy or save as a new file. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify writable columns.

During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.
