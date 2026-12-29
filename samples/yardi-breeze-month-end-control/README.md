# Why are there 24 Yardi Breeze files but one report is missing?

Download the [synthetic control workbook](property_export_control_24files.xlsx). Received lists fictional filenames, with no customer data or actual reports. Expected contains eight properties times three November 2026 reports.

1. Filter Expected column E for values other than one. LC17 AP aging has two copies and AR26 AP aging has none. The 24 arrivals represent only 23 distinct keys.
2. In a practice copy, simulate a verified replacement by changing Received!A5 to AR26 and D5 to `AR26_202611_AP aging_v1.xlsx`. Recalculate. Every count should be one. In production, obtain the real file and retain the duplicate separately.
3. Change Received!C5 to `2026-10`. AR26 should fail again. Check unexpected periods independently. The formulas count rows 2 through 100 and only test keys in the plan.

See the [close procedure](../../guides/yardi-breeze-month-end-property-export-control.md) and [Yardi Breeze reporting guide](https://www.dutifly.com/en/scenarios/yardi-breeze-report-automation?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_11).

## How do I rebuild the fixtures?

From the repository root, install `openpyxl==3.1.5` in a Python 3.9+ virtual environment and run `python samples/build_control_samples.py`. The [generator](../build_control_samples.py) overwrites all three synthetic workbooks in both suites and checks their formulas and cached results. Save experiments elsewhere.
