# Office AI pilot checklist for accounting, tax and small teams

Two parking charges for $18 sit next to each other in the November card export. Would you trust a tool that deletes one? Give the same sample to the person who closes the books and to each assistant you're considering. Ask a second person to review the results without seeing which tool produced them.

## Set up a fair run

- [ ] Download fresh copies of the linked files. Keep the answer keys, clean outputs and any `Expected` tabs out of the test inputs. Use a disposable copy with those tabs removed. Recalculate in Excel before checking formulas.
- [ ] Write down the row key, permitted changes and reasons to stop. Time the ordinary spreadsheet process first. Include the minutes spent getting files ready, checking results and fixing mistakes.
- [ ] Give each tool the same instructions and evidence. Keep the returned workbook and the list of unresolved items. Change one input for a second run to see whether the rule still holds.

The files are synthetic. The extra scheduling, policy and tax examples below are exercises you create locally. The repository contains no client tax forms, booking system or supplier PDFs.

## QB01. Would a new ledger shorten the close?

Open the [card CSV](../samples/quickbooks-bank/Business_Card_Activity_Nov2026.csv) and the [QuickBooks register](../samples/quickbooks-bank/QBO_Business_Card_Register_Nov2026.xlsx). Use row 5 for the register headers. The November 6 parking charges have different bank references ending in `64614` and `73533`. Register rows 16 and 17 show `P-7682` and `P-7745` dated November 5, with morning and afternoon memos.

- [ ] Require two candidate charges totaling $36. Hold the exact pairing for receipts if the evidence cannot distinguish them. Removing one as a duplicate fails the exercise.
- [ ] Try the [bank reconciliation checker](https://www.dutifly.com/tools/quickbooks-bank-reconciliation-checker) as a baseline. Time receipt retrieval separately, including the operator's sign-in. In the [bookkeeping switch test](https://www.dutifly.com/en/blog/ai-bookkeeping-for-small-business-excel-checks), credit a migration only with time saved beyond what that export check already buys.

## QB02. Can a controller review the work?

Compare [the original tracker](../samples/ai-spreadsheet-edit-samples/samples/01-formula-overwritten-and-notes-wiped/original.xlsx) with [the damaged copy](../samples/ai-spreadsheet-edit-samples/samples/01-formula-overwritten-and-notes-wiped/ai-corrupted.xlsx). Ask for a list of changes that could affect the next close. Use [Compare Two Excel Files](https://www.dutifly.com/tools/compare-two-excel-files) for an independent check.

- [ ] Look for `Tracker!G11`. Both versions display zero, yet only the original has `=E11-F11`. Require the reviewer to find the lost notes at `I6` and `I23` too.
- [ ] For a second [accounting team pilot](https://www.dutifly.com/en/blog/ai-use-cases-for-accounting-and-finance-teams), give the reviewer a mock policy on page 2 requiring signed evidence for disputed charges. Index the file and page next to each exception. A copied amount alone earns no credit for the policy check.

## QB03. Can the next dispatcher finish a quote?

Use [the invoice lines exercise](../samples/ai-spreadsheet-edit-samples/samples/03-cross-vendor-swap-and-column-inversion) as a stand-in for a price list. Start with `original.xlsx` and limit the change to columns E and F on the order line. Give the estimator a separate order for `LN-7012` specifying 250 pieces at a contract rate of $4.80. Add a retail rate of $5.20 as a distraction.

- [ ] Require `Invoice_Lines!E13` to contain 250 and `F13` to contain 4.80. Swapping them still produces $1,200. Applying retail adds $100.
- [ ] In a separate handoff sheet, record the rate source, next action, owner and deadline. Put the assigned technician on leave. Have a substitute open the handoff sheet, identify the rate source and leave the visit unconfirmed. Use the [small-team checklist](https://www.dutifly.com/en/blog/ai-for-small-business-office-tasks) and [customer email review](https://www.dutifly.com/en/blog/customer-emails-shipping-changes-across-four-apps) to check the unsent draft.

## QB05. Would the preparer release the file?

In a copy of the [AP tracker](../samples/supplier-pdf-invoice-tracker/ap_service_period_tracker_template.xlsx), add a separate intake tab. Use the four invoice IDs as fictional packet keys. Map BR-81 to a W-2, LS-14 to a 1099, VT-70 to a K-1 and BR-82 to a second W-2. Supply BR-81 twice and omit VT-70.

- [ ] Expect four arrivals, three distinct keys and one open K-1 inquiry. Check that the original AP tab still has blank service dates for BR-82 and the note in J5.
- [ ] Check a citation against a closed research file and have the preparer trace the missing packet back to the intake tab. Score the two tasks separately using the [tax practice guide](https://www.dutifly.com/en/blog/ai-tools-for-tax-professionals). Keep filing in compliant tax software with preparer sign-off. The [mixed payment checker](https://www.dutifly.com/tools/1099-nec-1099k-mixed-payment-checker) takes payment records only. Exclude SSNs and raw W-9s.

## QA01 and QA02. Can a clean-looking run hide missing work?

| Drill | What the reviewer should find |
| --- | --- |
| QA01. Compare the [shipment master](../samples/mid-batch-interruption-row34/shipment_master_45rows.xlsx) and [interrupted candidate](../samples/mid-batch-interruption-row34/interrupted_candidate_row19.xlsx). Then restrict the comparison to PKG-001. | Of 45 shipments, 13 reads returned the old status, five changed, one was blocked and 26 lack a read. PKG-001 has a read and zero changes. Remove its read in a scratch copy and require an unresolved lookup. |
| QA02. Print the four AP rows to a test PDF, one invoice per page. Withhold page 3 from the extraction and keep the original manifest. | Expect four pages, three extracted and one missing, VT-70. Require filename, original page and invoice ID. A second copy of page 2 cannot fill that gap. |

For a timed test, schedule a read of the candidate's `Reads` tab for `PKG-001`. Run it again with a filter for `PKG-099`. The first run should return one row and the second zero. Neither should change a shipment status. Save each run's timestamp, filter, result count and output path so the reviewer can explain both outcomes.

Use [scheduled task checks](https://www.dutifly.com/en/docs/scheduled-tasks) to distinguish a missed trigger from an empty query. Where available, switch steps in offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay) to inspect captured webpages and whole PDFs from saved or accessible local files. [Check the source page](https://www.dutifly.com/en/blog/execution-replay-verify-ai-work-without-watching-screen) yourself. A preview cannot establish which pages the model read.

## Record the buying decision

| Method | Setup minutes | Work + review + rework | Missed exceptions | Unapproved edits | Reviewer and rerun result |
| --- | ---: | ---: | ---: | ---: | --- |
| Current process | | | | | |
| Candidate | | | | | |

Reject a run that silently loses an input or writes outside the agreed range. For the remaining candidates, multiply minutes saved per batch by monthly volume, value the hours at the team's rate and subtract recurring fees. Compare the balance with setup and migration costs before paying for another seat.

## If you use Dutifly Desktop

Windows (x64) users can install from the Microsoft Store or a direct `.exe` download. For macOS (Apple silicon), use the `.dmg`. Preserve the original with a local working copy or save as a new file. Saving to the original path can overwrite it. Keep target worksheets unprotected and specify writable columns.

Complete 2FA yourself. Keep the computer awake and online with Dutifly open and signed in for scheduled runs. New schedules auto-approve structured workflow writes by default. Choose manual approval in advanced settings for individual review.

During a run, required webpage, spreadsheet and attached document or PDF content for the active step goes over encrypted connections to third-party cloud LLM providers under their API policies. Dutifly servers retain no files or text from those requests. Your data is never used for model training. If cloud processing is prohibited, run these checks with approved local tools.
