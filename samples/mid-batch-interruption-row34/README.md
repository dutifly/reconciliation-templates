# How do I keep my Excel master safe if a shipment lookup stops halfway?

Use [the untouched master](shipment_master_45rows.xlsx) and [the interrupted candidate](interrupted_candidate_row19.xlsx) as separate downloads. Both are synthetic. The folder name is a historical label. This drill blocks on item 19, Excel row 20, with 45 shipments in scope.

## Why did only five statuses change after 18 successful lookups?

Compare Shipments by Tracking ID in [Compare Two Excel Files](https://www.dutifly.com/tools/compare-two-excel-files?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=free_diff). Only C3, C7, C10, C15 and C19 change from In transit to Delivered. Variance and cumulative results recalculate. All 90 formulas and all 45 manager notes must survive.

Inspect Reads separately. The master has headers only. The candidate contains 13 unchanged reads, five changed reads and a blocked PKG-019 with no result. The remaining 26 IDs have no log entry. An old status in column C cannot prove a lookup took place.

## Can I pick up where the batch stopped?

Hold the candidate. Verify the last recorded success, sign in again and select unresolved IDs yourself. Use the [failure matrix](../../guides/excel-batch-interruption-safety-matrix.md) and [interruption notes](https://www.dutifly.com/en/blog/prevent-half-updated-excel-files-when-portal-batches-stop?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_46) to plan the retry.

## How do I rebuild the fixtures?

From the repository root, install `openpyxl==3.1.5` in a Python 3.9+ virtual environment and run `python samples/build_control_samples.py`. The [generator](../build_control_samples.py) overwrites all three synthetic workbooks in both suites and checks their formulas and cached results. Save experiments elsewhere.
