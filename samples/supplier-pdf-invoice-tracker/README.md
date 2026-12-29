# AP tracker with separate billing and work dates

Open [the synthetic tracker](ap_service_period_tracker_template.xlsx) and the [invoice mapping guide](../../guides/varied-pdf-invoice-layouts-into-existing-excel-trackers.md). Source filenames are illustrative. No vendor PDFs are included.

Use AP as a four-row regression test. Preserve the supplier and invoice key, the formulas in D, H and I, and the handwritten reviewer notes in J. Enter actual Excel dates in C, E and F. For new rows copy the formulas down and enter a fresh note.

- Invoice_Month uses the issue date. Accrual_Period_Formula proposes a month only for an ordered service interval within one calendar month. Both use numeric YYYYMM keys. A zero displays as CHECK.
- Prepaid_Split_Flag is 1 for missing month keys, reversed or multi-month intervals, or work in a later month than billing. A reviewer decides the accounting treatment.
- Compare against Expected. BR-81 has a November service month and a December invoice. LS-14 crosses years. VT-70 covers January in advance. BR-82 lacks service dates.

In a scratch copy, give BR-82 a December 10 start and December 12 end in 2026. H5 should display 2026-12 and I5 should become 0. J5 should still read "Awaiting signed work order".

Rebuild both fixtures from the repository root with `python3 samples/build_portal_and_invoice_samples.py` using Python 3.9+ and openpyxl 3.1.5.
