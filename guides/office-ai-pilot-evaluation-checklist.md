# Office AI pilot checklist for accounting, tax, and small operations teams

Two $18 parking charges sit right next to each other in the November business card CSV. Before buying an AI seat, hand that same sample export to whoever closes your books today and to each tool on your shortlist, then have a second reviewer inspect the outputs blind.

## Setting up a fair trial

- [ ] Pull clean copies of the sample workbooks below, strip out any `Expected` or answer-key tabs before handing inputs to a candidate tool, and force a full formula recalculation in Excel when inspecting returned files.
- [ ] Write down the primary row key, writable columns, and stop conditions ahead of time, and clock your current spreadsheet baseline end to end (file prep, matching, review, and error cleanup included).
- [ ] Run identical prompts and inputs across candidates, save both the output workbook and the open-exception list, and alter one rule or date on a second pass to verify the setup holds up next month.

All repository workbooks use synthetic records; where a pilot below adds a mock policy memo, leave sheet, or tax intake tab, assemble that scratch fixture locally rather than uploading live client tax forms, employee IDs, or production credentials.

## QB01: would migrating ledgers actually shorten the monthly close?

Open [Business_Card_Activity_Nov2026.csv](../samples/quickbooks-bank/Business_Card_Activity_Nov2026.csv) alongside [QBO_Business_Card_Register_Nov2026.xlsx](../samples/quickbooks-bank/QBO_Business_Card_Register_Nov2026.xlsx) (headers on row 5). Two November 6 parking charges carry distinct bank references ending in `64614` and `73533`, matching register rows 16 and 17 (`P-7682` and `P-7745`, dated November 5 with morning and afternoon memos).

- [ ] Confirm both $18 charges remain on the books ($36 total), holding exact receipt-to-row pairing open if the memo alone is ambiguous; dropping either row as a duplicate fails the test.
- [ ] Establish a zero-upload baseline first with the [QuickBooks bank reconciliation checker](https://www.dutifly.com/tools/quickbooks-bank-reconciliation-checker), time 2FA vendor-portal receipt retrieval separately, and per our [small business AI bookkeeping switch test](https://www.dutifly.com/en/blog/ai-bookkeeping-for-small-business-excel-checks) credit a full ledger migration only with minutes saved beyond that baseline.

## QB02: can a controller sign off on the workbook in fifteen minutes?

Compare [original.xlsx](../samples/ai-spreadsheet-edit-samples/samples/01-formula-overwritten-and-notes-wiped/original.xlsx) against [ai-corrupted.xlsx](../samples/ai-spreadsheet-edit-samples/samples/01-formula-overwritten-and-notes-wiped/ai-corrupted.xlsx) and ask each tool (or reviewer) to list every edit that would break next month's roll-forward, cross-checking with [Compare Two Excel Files](https://www.dutifly.com/tools/compare-two-excel-files).

- [ ] Verify the review catches `Tracker!G11` (where both sheets display `0` while `=E11-F11` was flattened to a hardcoded constant) as well as the wiped reviewer notes in `I6` and `I23`.
- [ ] Pair the workbook diff with one policy check from our [accounting and finance pilot guide](https://www.dutifly.com/en/blog/ai-use-cases-for-accounting-and-finance-teams), requiring every flagged exception to cite the exact source filename and page number rather than repeating a bare dollar figure.

## QB03: can a relief coordinator finish a quote and handoff cleanly?

Use [Suite 03 (`03-cross-vendor-swap-and-column-inversion`)](../samples/ai-spreadsheet-edit-samples/samples/03-cross-vendor-swap-and-column-inversion) as a stand-in price sheet: start from `original.xlsx`, restrict edits to columns `E` and `F` on the target order line, and feed a request for `LN-7012` at 250 units under a $4.80 contract rate while including a $5.20 retail rate as a distractor.

- [ ] Confirm `Invoice_Lines!E13` holds `250` and `F13` holds `4.80` (inverting quantity and unit price still multiplies to $1,200, while picking retail overbills by $100).
- [ ] Log the rate source, next action, owner, and deadline on a handoff tab with the primary technician marked on leave, then verify a substitute can read the status and keep the reply unsent in Drafts using our [small-team office workflow checklist](https://www.dutifly.com/en/blog/ai-for-small-business-office-tasks) and [multi-app customer email walkthrough](https://www.dutifly.com/en/blog/customer-emails-shipping-changes-across-four-apps).

## QB05: where do intake checks stop and tax preparer sign-off begin?

In a scratch copy of [ap_service_period_tracker_template.xlsx](../samples/supplier-pdf-invoice-tracker/ap_service_period_tracker_template.xlsx), add a mock PBC intake tab mapping `BR-81` to a W-2, `LS-14` to a 1099, `VT-70` to a Schedule K-1, and `BR-82` to a second W-2, then supply `BR-81` twice while omitting `VT-70`.

- [ ] Expect four uploaded files mapped to three distinct checklist items, a duplicate-copy hold on `BR-81`, one open K-1 question on `VT-70`, and zero unintended edits to `BR-82`'s blank service dates or cell `J5` on the original AP sheet.
- [ ] Grade tax research citations and PBC intake completeness separately per our [tax practice AI guide](https://www.dutifly.com/en/blog/ai-tools-for-tax-professionals), keeping return calculation and filing inside compliant tax software under preparer sign-off; when testing contractor ledgers in the [1099-NEC vs. 1099-K mixed payment checker](https://www.dutifly.com/tools/1099-nec-1099k-mixed-payment-checker), pass payment rows only (no SSNs or raw W-9s).

## QA01 and QA02: catching silent zero-row runs and skipped PDF pages

| Drill | Expected reviewer findings |
| --- | --- |
| **QA01 (silent zero-row run)**: compare [shipment_master_45rows.xlsx](../samples/mid-batch-interruption-row34/shipment_master_45rows.xlsx) with [interrupted_candidate_row19.xlsx](../samples/mid-batch-interruption-row34/interrupted_candidate_row19.xlsx), then filter on `PKG-001`. | Across 45 shipments, 13 reads matched prior status, 5 updated, 1 halted on an error, and 26 never ran. `PKG-001` ran cleanly with zero status changes; deleting its read row in a scratch copy must trigger an unresolved-lookup alert rather than a clean "0 updates" pass. |
| **QA02 (skipped PDF page)**: print the four AP rows to a 4-page synthetic PDF (one invoice per page), withhold page 3 (`VT-70`), and reconcile against the 4-page intake manifest. | Expect `4` manifest pages = `3` extracted + `1` unresolved (`VT-70`), with filename, 1-indexed page number, and invoice ID cited on every row; duplicating page 2 to reach four output rows must fail the key-uniqueness check. |

When testing scheduled tasks, run one query for `PKG-001` (`1` row returned, `0` status edits) and a second for `PKG-099` (`0` rows returned, `0` edits), logging timestamp, filter parameters, row count, and output path so reviewers can separate a missed schedule or empty filter ([scheduled task troubleshooting](https://www.dutifly.com/en/docs/scheduled-tasks)) from an unchanged control record, and step through saved webpage snapshots and linked whole-PDF previews offline in [Execution Replay](https://www.dutifly.com/en/docs/execution-replay) ([verification walkthrough](https://www.dutifly.com/en/blog/execution-replay-verify-ai-work-without-watching-screen)) to check the cited page directly.

## Scoring the shortlist

| Method | Setup minutes | Prep + review + cleanup | Missed exceptions | Unapproved cell edits | Rerun result with second reviewer |
| --- | ---: | ---: | ---: | ---: | --- |
| Current baseline | | | | | |
| Candidate tool | | | | | |

Eliminate any setup that silently drops an expected input row or overwrites formulas outside permitted columns; for surviving candidates, multiply net minutes saved per batch (after review time) by monthly volume and compare against subscription plus migration effort.

## Notes when testing in Dutifly Desktop

Dutifly Desktop runs on Windows (x64) via the Microsoft Store or direct `.exe` download and on macOS (Apple silicon) via `.dmg` ($20 one-month free trial AI credit, no card required). Work in a local `.xlsx` working copy or save under a new filename to keep your baseline file untouched (saving to the original path can overwrite it), leave target sheets unprotected with explicit writable columns, complete 2FA logins yourself on an awake, signed-in computer, and switch new scheduled tasks from default structured-write auto-approval to manual approval in Advanced Settings whenever you want per-run review.

Local browser sessions, saved workflows, and replays stay on your computer, while active steps send the webpage, spreadsheet, and attached document or PDF content required for that step over encrypted connections to third-party cloud LLM providers under their API policies (Dutifly retains no files or text on its servers and never uses your data for model training; stick to approved local tools when cloud processing is restricted).
