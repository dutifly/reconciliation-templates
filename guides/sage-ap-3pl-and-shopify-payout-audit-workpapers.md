# How do I build reviewable workpapers for AP, warehouse charges and settlements?

Dutifly engineering reference with fictional amounts. Keep separate tabs for raw lines, normalized records, proposed matches and reviewer decisions. Assign a source ID before sorting. Carry the file digest, page or row, entity, currency and cutoff into every exception. Calculate differences as billed less supported unless a different convention is recorded.

| Job | Start here | When additional work is justified |
| --- | --- | --- |
| Supplier close | Power Query for consistent Sage exports and repeated layouts | Use a document extractor or Dutifly Desktop for changing layouts and portal retrieval. Verify each new layout against a page. |
| Warehouse billing | Excel rate tables and Power Query joins | Collect missing signed receiving logs before disputing labor. |
| Shopify clearing | A2X / Synder for ongoing sync after testing mappings | Reconstruct historical gaps separately before enabling any backfill. |
| Customer allocations | Excel Solver for a small single remittance | Use a scripted integer model for shared invoices, multiple receipts and alternative solutions. |

## How do I review hundreds of supplier statements against Sage?

Inventory every document by supplier, period, page count and opening balance. Split mixed PDFs at supplier boundaries. Route unfamiliar layouts and illegible signs to manual entry. Test opening plus invoices less credits and payments against closing before matching lines. A carried balance is never a new invoice.

Export Sage open items at the same cutoff. Preserve original invoice numbers beside normalized keys. Group by entity, supplier ID, currency and reference before joining. Stop on collisions such as 0012 and 12. A $730 statement against $810 in Sage could mean an unposted $80 credit. Require the credit number and date before proposing an adjustment.

In the Excel manager sheet include both references, signed amounts, difference, reason, source page, owner, disposition and initials. Reconcile processed, rejected and pending document counts back to intake. [AP reconciliation](https://www.dutifly.com/en/scenarios/accounting-ap-reconciliation)

## Which 3PL charges can receiving logs support?

Read the rate card first. Confirm whether storage uses month-end occupancy, daily averages or a peak. Rebuild occupancy from opening stock and dated moves. Receiving logs alone cannot prove closing storage. Keep bins and pallets separate and check whether the contract permits billing both.

| November test | Billed | Supported | Excess |
| --- | ---: | ---: | ---: |
| Month-end bins at $4 | 120 | 115 | $20 |
| Pallets at $12 | 42 | 40 | $24 |
| Receiving person-hours at $30 | 9 | 7.5 | $45 |

For the last row, two workers logged 3.75 hours apiece after breaks. Join shift IDs to receipts before summing time so a ten-line receipt cannot multiply one shift. Check minimum charges and rounding. If all three fees apply independently, attach the $89 calculation, snapshots and time records to the dispute. [3PL audit](https://www.dutifly.com/en/scenarios/ecommerce-claims-3pl-audit)

## Why is QuickBooks clearing drifting six months after Shopify payouts?

Start with the last agreed opening balance. Download six months of payout detail plus subsequent bank activity covering the final settlement delay. Keep sale date, payout date and deposit date separate. Group transactions by payout ID and currency before joining QuickBooks entries to bank references.

For a payout spanning Friday and Monday, $1,200 captured less $90 refunded and $35 in fees yields $1,075. If the deposit arrives Tuesday in the next month, carry $1,075 as outstanding at Monday close. Clear it once Tuesday's bank reference agrees. Investigate reserves and adjustments separately.

Roll each month's opening plus net activity less deposits into the next opening. Find the first month the reconstructed balance diverges from QuickBooks. Trace duplicate journals and missing fees there. Keep sync paused for overlapping historical dates until a reviewer approves the correction list. [Payout matching](https://www.dutifly.com/en/blog/payment-reconciliation-in-excel)

## What if several invoice combinations fit a lump payment?

Use integer cents and filter by customer, currency, open status and cutoff. For one payment, give each eligible invoice a binary cell and constrain SUMPRODUCT of cents and flags to the receipt. Standard [Excel Solver](https://support.microsoft.com/en-us/office/define-and-solve-a-problem-by-using-solver-5d1a388f-079d-43ac-a7eb-f63e45925040) allows 200 variable cells. That budget applies to the entire model.

For a batch, create one binary variable per eligible payment and invoice pair. Require each matched payment to balance exactly and each invoice to appear at most once. Allow unmatched receipts explicitly. Maximize covered receipts, then fix that score and exclude the chosen assignment to test for another optimum. A timeout leaves uniqueness unresolved.

For $150, invoices A $100 plus B $50 tie with C $90 plus D $60. A second $100 receipt might need A. Solve jointly before reserving anything. Send competing allocations, partial payments and unexplained discounts to a person with the remittance advice. [Lump-sum matching](https://www.dutifly.com/en/blog/match-lump-sum-payments-to-multiple-invoices-in-excel)

## Dutifly Desktop operating limits

Dutifly Desktop is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. No card is required for the $20 trial credit, which expires after one month. Keep the host awake. A person handles login challenges.

Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns. Single-step undo covers eligible edits from the immediately preceding save. Final submission waits for approval when Pause before Submit is enabled. The portal may already hold earlier Save & Continue drafts and file uploads.

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.
