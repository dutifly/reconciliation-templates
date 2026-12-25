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

## Run This Check Read-Only with Dutifly

**Dutifly** runs this 3-way check across local spreadsheets and signed-in vendor portals without altering live records, shows side-by-side invoice and receipt records in **Execution Replay**, and saves the rules as a reusable **Workflow** for your next ACH batch:

- **Step-by-Step Walkthrough & Replay Screenshots:** [Billed for 100 Bearings, Received 72: Flagging $481.60 Before AP Pays](https://www.dutifly.com/en/blog/3-way-match-partial-delivery-overbilling-audit?utm_source=github&utm_medium=repo&utm_campaign=biz_b4_v1)
- **Free Local Browser Checker (0 Bytes Uploaded, No Login):** [3-Way Match Exception Checker](https://www.dutifly.com/tools/3-way-match-checker?utm_source=github&utm_medium=repo&utm_campaign=biz_b4_v1)
- **Live Read-Only Sandbox:** [Try Procurement 3-Way Match in Dutifly Playground](https://play.dutifly.com/?utm_source=github&utm_medium=repo&utm_campaign=biz_b4_v1)
- **Desktop App ($20 Free Trial Credit, No Card Required):** [Download for Mac & Windows](https://www.dutifly.com/en?utm_source=github&utm_medium=repo&utm_campaign=biz_b4_v1#first-task)

*Note: All company names, voucher IDs, and dollar amounts in this workbook are simulated sample data.*
