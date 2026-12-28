# AI Spreadsheet Edit & Formula Corruption `.xlsx` Benchmark Suite

Open-source (MIT) multi-sheet Excel workbooks for testing spreadsheet AI assistants, `.xlsx` diff checkers, and accounting sign-off workflows. Each suite pairs an untouched `original.xlsx` with a failure-seeded `ai-corrupted.xlsx`, a `clean-working-copy-output.xlsx`, and a machine-readable `answer-key.json`.

**Evidence environment:** Sanitized Sample Files generated deterministically by [`scripts/generate_and_verify_samples.py`](./scripts/generate_and_verify_samples.py) with real Excel XML `<f>` formulas (`=E2-F2`, `=SUMIFS(...)`, `=ROUND(...)`, `=INDEX/MATCH`, `=IF(AND(...))`), cached `<v>` values, currency/date formats, and frozen header rows. Every pair is verified against the zero-upload browser parser behind **[Compare Two Excel Files](https://www.dutifly.com/tools/compare-two-excel-files)**.

| Suite | Benchmark Folder | Sheets & Rows | Silent AI Failure Modes Seeded | Step-by-Step Guides |
| :---: | :--- | :--- | :--- | :--- |
| **01** | [`samples/01-formula-overwritten-and-notes-wiped`](./samples/01-formula-overwritten-and-notes-wiped) | `Tracker` (42 rows `RW-3001..RW-3042`) + `Summary` (5 metrics) | 3 `Variance` formulas (`=E2-F2`) flattened to constants (including a day-1 cached value match `0 == 0` at `G11`), 1 `Summary` `SUMIFS` overwritten, 2 protected `Manager_Notes` cells wiped | [Excel AI Tools for Existing Workbooks](https://www.dutifly.com/en/blog/excel-ai-tools-for-existing-workbooks) · [Copilot Cowork Alternatives](https://www.dutifly.com/en/blog/copilot-cowork-alternatives-for-excel-audit) |
| **02** | [`samples/02-hallucinated-missing-portal-numbers`](./samples/02-hallucinated-missing-portal-numbers) | `SKU_Pricing` (12 SKUs `SKU-401..SKU-412`) + `Audit_Checks` (4 checks) | 4 unavailable portal SKUs polluted with an interpolated average (`$44.50`), a hardcoded `0`, and 2 XML string empty values (`""`) that trigger `#VALUE!` in `=C4*1.05` / `=C10*1.05` and inflate `COUNTA` (`8 -> 12`) | [Stop AI From Guessing Missing Portal Numbers](https://www.dutifly.com/en/blog/stop-ai-guessing-missing-portal-numbers-in-excel) |
| **03** | [`samples/03-cross-vendor-swap-and-column-inversion`](./samples/03-cross-vendor-swap-and-column-inversion) | `Invoice_Lines` (16 lines) + `Vendor_Master` (5 vendors) + `Summary` (6 rows) | Cross-vendor amount swap across lookalike names (`Apex Industrial Supply` vs `Apex Industrial Packaging`), `-$895.00 -> +$895.00` credit memo sign flip, `Quantity`/`Unit_Price` column inversion (`250 x $4.80` -> `4.80 x $250.00`), `Summary!D7` rollup flattened | [Supplier PDF Invoices to Existing Excel Template](https://www.dutifly.com/en/blog/supplier-pdf-invoices-to-existing-excel-template) · [Manager Sign-Off Checklist](https://www.dutifly.com/en/blog/manager-sign-off-checklist-for-ai-excel-workbooks) |
| **04** | [`samples/04-interrupted-batch-working-copy-isolation`](./samples/04-interrupted-batch-working-copy-isolation) | `Portal_Sync` (60 orders `ORD-5001..ORD-5060`) + `Batch_Status` (4 metrics) | Mid-batch stop at Row 35 (`ORD-5034`): in-place mutation leaves Rows `2..34` overwritten in source file, Row 35 half-filled (`Synced` with blank `Confirmation_ID`, formula `G35` flattened to `1`, `Ops_Notes` overwritten), Rows `36..61` stale | [When Portal Batches Stop Halfway](https://www.dutifly.com/en/blog/prevent-half-updated-excel-files-when-portal-batches-stop) |

---

## Every time AI fixes one part of my spreadsheet, it quietly changes formulas somewhere else. How can I see every cell it changed before I trust the file?

Chat-based spreadsheet AI tools frequently re-export workbooks with flattened constants or cleared notes columns. Visual spot-checking misses these edits whenever the hardcoded number happens to equal today's cached formula result:

- **In Suite 01 (`samples/01-formula-overwritten-and-notes-wiped`)**:
  - `Tracker!G11` (`RW-3010`) originally holds `=E11-F11` with cached value `0`. In `ai-corrupted.xlsx`, the XML `<f>` formula tag is replaced by numeric constant `0`. The sheet looks identical on day one, then fails to recalculate when `ERP_Amount` or `Portal_Amount` changes next close.
  - `Tracker!G15` (`RW-3014`) overwrites `=E15-F15` (`-$185.00` overbilling variance) with `0`, hiding an AP dispute.
  - `Tracker!G29` (`RW-3028`) overwrites `=E29-F29` with `140.00`, `Summary!C2` (`SUM-01`) flattens `=SUMIFS(Tracker!F2:F43, Tracker!D2:D43, "Posted")`, and `Tracker!I6` / `Tracker!I23` wipe protected `Manager_Notes` hold instructions.
- **Clean working-copy baseline (`clean-working-copy-output.xlsx`)**:
  - Edits only authorized columns (`Portal_Amount`, `Audit_Flag`), keeps every `Variance` and `Summary` XML `<f>` formula intact, and preserves all `Manager_Notes` text.

Related guides on auditing cell-level spreadsheet edits and column runs:
- [Compare Two Excel Files: Free Browser-Local Formula & Cell Checker](https://www.dutifly.com/tools/compare-two-excel-files)
- [Excel AI Tools for Existing Workbooks: Protect Formulas & Notes](https://www.dutifly.com/en/blog/excel-ai-tools-for-existing-workbooks)
- [AI Spreadsheet Sign-Off After Microsoft Retired Excel's =COPILOT() Function](https://www.dutifly.com/en/blog/who-is-accountable-ai-spreadsheet-mistakes-sign-off-guide)
- [Claude Cowork vs. ChatGPT Work & Execution Replay](https://www.dutifly.com/en/blog/gpt-work-claude-cowork-vs-execution-replay)
- [Claude Cowork Alternatives for Recurring Accounting & Excel Runs](https://www.dutifly.com/en/blog/claude-cowork-alternatives)

---

## Why do Claude and ChatGPT give confidently wrong numbers on spreadsheets, and how do you train junior accountants to catch missed credits or column swaps?

Grand totals and row counts can still tie out even when two errors offset each other:

1. **Missing vendor-portal figures polluted instead of left blank (`samples/02-hallucinated-missing-portal-numbers`)**:
   - Four SKUs (`SKU-403`, `SKU-404`, `SKU-407`, `SKU-409`) have no published price on the supplier portal.
   - `ai-corrupted.xlsx` guesses an interpolated average (`$44.50` on `SKU-404`), writes `0` (`SKU-407`), and inserts two XML text empty strings `""` (`t="str"` on `SKU-403`, `SKU-409`) that break `=C4*1.05` / `=C10*1.05` into `#VALUE!` and inflate `COUNTA(SKU_Pricing!C2:C13)` from `8` to `12`.
   - `clean-working-copy-output.xlsx` keeps all four unavailable cells genuinely empty (`None`) and logs explicit status codes (`PORTAL_BLANK`, `SKU_NOT_FOUND`, `LOGIN_EXPIRED`, `EXTRACTION_UNCERTAIN`).
2. **Lookalike vendor swaps, credit-memo sign flips, and price/quantity inversions (`samples/03-cross-vendor-swap-and-column-inversion`)**:
   - `ai-corrupted.xlsx` swaps amounts between `Apex Industrial Supply` (`5110-MRO`) and `Apex Industrial Packaging` (`5240-PKG`) while leaving their combined `$3,850.00` subtotal unchanged, flips credit memo `LN-7009` from `-$895.00` to `+$895.00` (a `$1,790.00` payable swing), inverts `Quantity` (`250`) and `Unit_Price` (`$4.80`) on `LN-7012` while `=ROUND(E13*F13, 2)` still displays `$1,200.00`, and flattens `Summary!D7`.
   - See [Manager Sign-Off Checklist for AI Excel Workbooks](https://www.dutifly.com/en/blog/manager-sign-off-checklist-for-ai-excel-workbooks) and [Supplier PDF Invoices to Existing Excel Templates](https://www.dutifly.com/en/blog/supplier-pdf-invoices-to-existing-excel-template).

---

## What happens when a long-running AI agent task gets interrupted halfway, and how do you avoid leaving half-updated Excel files behind?

**Suite 04 (`samples/04-interrupted-batch-working-copy-isolation`)** models a 60-order portal batch (`ORD-5001..ORD-5060`) interrupted at Row 35 (`ORD-5034`):

- **In-place mutation failure (`ai-corrupted.xlsx`)**: mutates Rows `2..34` directly inside the user's file, leaves Row `35` marked `"Synced"` with a blank `Confirmation_ID`, overwrites formula `G35` with `1` and wipes `Ops_Notes`, and leaves Rows `36..61` untouched.
- **Working-copy isolation (`clean-working-copy-output.xlsx`)**: keeps `original.xlsx` untouched on disk, preserves completed step records for Rows `2..34` in the working copy, and marks Row `35` `INCOMPLETE_NEEDS_PORTAL_CHECK` without blindly replaying an unknown-outcome submission or claiming automatic row-35 checkpoint resume. See [Dutifly Interruption & Recovery](https://www.dutifly.com/en/docs/interruption-and-recovery) and [When Portal Batches Stop Halfway](https://www.dutifly.com/en/blog/prevent-half-updated-excel-files-when-portal-batches-stop).

---

## How to compare two Excel files in your browser with 0 bytes uploaded

1. Open **[https://www.dutifly.com/tools/compare-two-excel-files](https://www.dutifly.com/tools/compare-two-excel-files)** (strict `Content-Security-Policy: connect-src 'none'`; 0 bytes of workbook data or filenames leave your browser).
2. Drop any suite's `original.xlsx` into **Original File** and `ai-corrupted.xlsx` (or `clean-working-copy-output.xlsx`) into **Updated File**.
3. Configure Primary Key and Allowed Edit Columns from `answer-key.json`:
   - **Suite 01 (`Tracker`)**: Primary Key `Vendor_Ref`, Allowed Edit Columns `Portal_Amount`, `Audit_Flag` (on `Summary`, Primary Key `Metric_ID` with no allowed columns).
   - **Suite 02 (`SKU_Pricing`)**: Primary Key `SKU_ID`, Allowed Edit Columns `Portal_Price`, `Extraction_Status`.
   - **Suite 03 (`Invoice_Lines` / `Summary`)**: Primary Key `Line_ID` (or `Vendor_ID` on `Summary`).
   - **Suite 04 (`Portal_Sync`)**: Primary Key `Order_ID`, Allowed Edit Columns `Portal_Status`, `Confirmation_ID`, `Synced_Timestamp`.

### Desktop working-copy & Execution Replay scope (and when another tool fits better)

- **When native or external tools fit better**:
  - **Live shared Google Sheets or OneDrive/SharePoint co-authoring**: use **Google Sheets Version History** or **Excel Show Changes** for multi-user live rollback.
  - **Recovering files already modified or deleted by external AI tools**: use **macOS Time Machine**, **Windows File History**, cloud drive version history, or **Git** (Execution Replay only covers tasks executed inside Dutifly).
  - **Strictly zero-cloud offline LLM requirements**: use a local model runner (such as Ollama) or non-AI formulas/scripts; while `/tools/*` checkers and viewing saved Execution Replays are 100% local/offline, active Dutifly Desktop runs transmit required active-step webpage, table, and extracted document fields over encrypted connections to configured cloud LLM APIs.
  - **Headless CI test suites or 24/7 laptop-closed webhooks**: use **Playwright** for CI testing and hosted cloud webhooks for 24/7 real-time SLAs.
- **Dutifly Desktop scope**: runs on **macOS (Apple silicon)** and **Windows (x64)** (`$20` free trial credit valid for 1 month, no card required). Edits a local `.xlsx` [working copy](https://www.dutifly.com/en/docs/excel-working-copy) (exporting a separate file while leaving your original untouched; single-step undo applies to the immediately preceding save; macros and complex formatting are not guaranteed bit-for-bit, and `.xls` requires local LibreOffice). Users complete login, 2FA, and CAPTCHA personally in an isolated local work browser; live pre-send review halts before final submission when `Pause before Submit` is enabled (prior `Save & Continue` server drafts are not rolled back); scheduled tasks require an awake computer with Dutifly running and auto-approve structured writes by default unless switched to manual approval in Advanced Settings; and post-run offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay) shows step-switched webpage snapshots, whole-document previews of PDFs read during the run (no cell-click jump to PDF bounding-box slices), and working-copy cell diffs at zero credit cost.

---

## Reproducing and Verifying Locally

Requirements: Python 3 (`openpyxl >= 3.1`) and Node.js (`>= 20`).

```bash
python3 scripts/generate_and_verify_samples.py
DUTIFLY_CHECKER_HTML=/path/to/compare-two-excel-files/index.html node tests/verify_with_checker_engine.mjs
```

## License

MIT License. See root [`LICENSE`](../../LICENSE).
