# Portal download ledger for 120 synthetic IDs

Open [the workbook](portal_download_ledger_120ids.xlsx) beside the [portal batch guide](../../guides/portal-batch-downloads-and-timeout-duplicate-prevention.md). No portal access is needed.

Filter Requests column L to 0. Expect 116 passes and four exceptions.

| Request | Byte check | SHA check | Action |
| --- | --- | --- | --- |
| REQ-0003 | 0 | 0 | Inspect the missing final newline. |
| REQ-0004 | 1 | 0 | Reject the equal-length file carrying another ID. |
| REQ-0005 | 0 | 0 | Locate the missing read-only export. |
| REQ-0006 | 0 | 0 | Keep the unconfirmed submission on hold. Ask the vendor for its disposition. |

I and J compare supplied byte counts and SHA-256 digests. Excel does not read files or compute hashes here. L also requires READ_ONLY. Copy E and G into F and H on the held row in a scratch copy. Both checks should pass while L stays 0. A file match cannot confirm a write.

The generator builds UTF-8 CSV payloads in memory with LF endings, including a final newline. Expected lists the answers. To rebuild both fixtures with Python 3.9+ and openpyxl 3.1.5, run `python3 samples/build_portal_and_invoice_samples.py` from the repository root.
