# How do I sign off AI edits in a client workbook?

Dutifly review lab. Give the preparer an untouched baseline and the reviewer a separate copy of the [four spreadsheet exercises](../samples/ai-spreadsheet-edit-samples/). Hide the answer keys until both have recorded their findings.

| Tool | Good first choice for | Check before approval |
| --- | --- | --- |
| Microsoft Copilot in Excel | Interactive changes in a supported Microsoft 365 workbook | Inspect the proposed range and preserve a version for independent comparison. |
| GPT for Excel | Applying a consistent prompt to a column | Check add-in permissions, pricing and recalculation behavior on a small sample. |
| Python / openpyxl | Repeatable keyed updates and arithmetic checks | Test workbook feature preservation. Saving can rewrite the package even for one cell. |
| Microsoft Spreadsheet Compare | Detailed comparison on Windows where the Office edition includes it | Review formula differences and investigate row shifts. |
| [Compare Two Excel Files](https://www.dutifly.com/tools/compare-two-excel-files) | A browser-local check of two exports by key | Inspect unexpected columns and constants replacing formulas. Source accuracy needs a separate check. |
| Dutifly Desktop | Collecting figures from authenticated sites and preparing a local candidate | Match recorded source steps to changed cells and obtain a second signature. |

## Can I change one column without spending quota on the whole workbook?

Send a pilot of ten authorized rows with only the key and required inputs. Request a keyed result table. Measure actual billed usage and rejected rows before extrapolating. Apply accepted answers by unique ID to a copy. Reject extra IDs, missing IDs and duplicate output. Keep formulas, hidden tabs and notes outside the write range. A small prompt limits model input even if the file writer serializes the whole workbook.

Use suite 01. Require the reviewer to find `Tracker!G11` changing from a formula to zero even though the displayed amount agrees. Check the Summary tab as well. [Existing workbook options](https://www.dutifly.com/en/blog/excel-ai-tools-for-existing-workbooks)

## How can a missed credit and a doubled invoice leave the difference at zero?

Start with supplier and ledger balances of $900 each. Omit a $100 credit from the supplier extraction and duplicate a $100 invoice in the ledger extraction. Both now read $1,000. On the same side these errors would add $200, so ask the trainee to label each side before doing the arithmetic.

Have the trainee list signed credit totals separately, count occurrences by vendor and document number, then join both ways to the raw lines. Demand the missing credit reference and the repeated invoice reference. In suite 03, make them explain why a quantity and price swap survives multiplication. [Manager checklist](https://www.dutifly.com/en/blog/manager-sign-off-checklist-for-ai-excel-workbooks)

## How do I check a figure from three vendor logins?

Python in Code Interpreter can recompute a supplied sheet. It cannot establish which account an operator selected from that sheet alone. For each vendor capture account, SKU, currency, unit, effective date, observed value and source reference. Reopen one changed price per account and every disputed price under the authorized login. Treat a blocked lookup as missing with a reason in a separate field.

Suite 02 has four unavailable SKUs. Reject zero, an average and empty text masquerading as readings. Compare the original evidence to each result before recalculating margins. [Missing portal values](https://www.dutifly.com/en/blog/stop-ai-guessing-missing-portal-numbers-in-excel)

## What replaces =COPILOT() for hundreds of client rows?

[Microsoft withdrew the worksheet function](https://support.microsoft.com/en-us/excel/functions/copilot-function) on September 14, 2026. For 300 rows, try six batches of 50 with an approved add-in or a desktop workflow. Separate clients before batching. Record prompt version, row ID, returned text and review status. Freeze accepted responses as values in the designated output column only.

Compare by key, then inspect every changed address. Record sheet, cell, old content, new content, reason and reviewer. Reject changes outside scope and hold incomplete batches as in suite 04. Save the signed file digest alongside the decision log. [Client release responsibilities](https://www.dutifly.com/en/blog/who-is-accountable-ai-spreadsheet-mistakes-sign-off-guide)

## Dutifly Desktop operating limits

Dutifly Desktop is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. No card is required for the $20 trial credit, which expires after one month. Keep the host awake. A person handles login challenges.

Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns. Single-step undo covers eligible edits from the immediately preceding save. Final submission waits for approval when Pause before Submit is enabled. The portal may already hold earlier Save & Continue drafts and file uploads.

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.
