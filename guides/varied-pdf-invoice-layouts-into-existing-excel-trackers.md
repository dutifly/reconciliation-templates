# How to update your existing Excel tracker from supplier PDFs and keep both invoice and service dates

Bay Rigging billed $842.50 on December 4 for lifts performed in November. An import can balance to the cent and still put the expense in the wrong month. Keep the issue date and the dates of work in separate fields.

## Try four bills against the same workbook

Open the [AP tracker](../samples/supplier-pdf-invoice-tracker/) and look at BR-81. Column D derives December from the invoice date. Column H proposes November from the service dates. The note asking for a lift ticket belongs to the reviewer.

1. Make a field map for each layout. One supplier prints "Work completed" under the job number. Another puts "From" and "Through" on individual lines. Keep lines separate if they cover different periods. Never substitute the payment due date.
2. Match supplier and invoice number together. For line-level records add a stable line reference. Stop on ambiguous matches. Use the [duplicate vendor invoice checker](https://www.dutifly.com/tools/duplicate-vendor-invoice-checker?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_15) as a separate screening step.
3. For a matched row, permit changes only to C, E, F, G and K. Leave the key, formulas in D, H and I, and AP notes in J alone. Compare the formula text and notes before and after the edit.
4. Check LS-14 against the year boundary. Its $3,100 covers 31 days. Under a daily allocation convention, December gets $1,700 and January gets $1,400. The workbook flags this decision for review. It posts no journal entries.
5. Leave BR-82's service dates empty until the signed work order arrives. A missing date should stay visible in the review queue.

## Which extraction route fits the supplier mix?

| Route | Best first test |
| --- | --- |
| Excel Power Query PDF connector | Combine two months from one stable table. Then switch suppliers. A moved header or merged column can break the transformation. |
| OCR CSV exporters | Useful for scans. A new CSV still needs a keyed merge into the existing tracker and a check for lost leading zeros. |
| Power Automate + AI Builder | For the Excel Online table action, plan for a formatted table in OneDrive for Business or SharePoint. Check how the flow handles conflicting edits. |
| Docparser / Nanonets | Test field rules or trained extraction against an unfamiliar layout. Check confidence exceptions and the mapping back to an existing row. |
| Dutifly Desktop | Use a local `.xlsx` working copy for a tracker with reviewer-owned columns. Inspect the changed rows before export. |

In offline Execution Replay, select the PDF step for a whole-document preview and find the printed service dates. Then compare the workbook edit. Locate the page yourself using the invoice reference. The preview requires the saved or linked local file.

Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns. Single-step undo covers eligible edits from the immediately preceding save.

See [supplier layouts and workbook mapping](https://www.dutifly.com/en/blog/supplier-pdf-invoices-to-existing-excel-template?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_17).

## Before processing real invoices

Dutifly Desktop is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. Free trial credits total $20 and remain valid for 1 month. No card is required.

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.
