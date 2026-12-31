# How do I keep a timeout from leaving a half-updated Excel master?

Dutifly engineering exercise using [45 fictional shipments](../samples/mid-batch-interruption-row34/). These are acceptance tests for your setup. No live portal is required for the workbook checks.

## What survives a failed lookup?

Give each implementation a fresh disposable input. Record its SHA-256 digest outside the output folder. Supply the same ordered responses from the candidate's Reads tab. At PKG-019 return a sign-in challenge without a status. Disable distribution for the entire drill.

| Implementation | Best fit | Inject a failure | Evidence and rejection rule |
| --- | --- | --- | --- |
| openpyxl in-place save | Disposable intermediate files with recoverable inputs | Save after item 18, exit before the next lookup | Expect a different input digest. A successful save alone disqualifies this design for a protected master. A crash during writing may also leave an unreadable ZIP. |
| openpyxl staged output | Repeatable transformations with explicit schema checks | Write to a new temporary path, then supply PKG-006 twice | Reject duplicate keys before publishing. Reopen with formulas visible, compare against the baseline, then rename within the staging volume. Keep the previous release. |
| Power Automate Desktop copy-first flow | Maintained Windows flows with existing exception handlers | Deny access to the destination, then repeat with a stale copy already present | Require a unique run directory and successful copy before launching Excel. The failure branch must log the error and skip all writes. |
| Dutifly Desktop working copy | A reviewer needs the browser history for a partial update | End the session at the challenge | Inspect the offline incomplete Execution Replay ledger. Locate the last supported ID and challenge. Mark any gap unknown. Compare a separate export if available. |

## Can the next shift distinguish unchanged from unread?

1. Join on tracking ID. Reject a blank key, a second occurrence or any unexpected shipment. Preserve the source order for the running summary.
2. Count only successful responses with an ID and a returned status. Expect 13 equal values and five differences. PKG-019 is blocked. PKG-020 through PKG-045 have no attempt. The cross-check is `13 + 5 + 1 + 26 = 45`.
3. Inspect formula text in D2:E46 and note text in F2:F46. In a throwaway copy replace E46 with 5. A value-only check passes today. A formula check must fail. Recalculate in Excel after changing a test status, since openpyxl does no calculation.
4. Hash the original again. Opening a candidate successfully proves readability only. Reject any mutation of the protected input, unexplained difference or absent response record.

## How do I restart safely?

Reauthenticate yourself. Select the 27 unresolved IDs explicitly, plus any success lacking reliable evidence. Never infer a restart position from the last changed cell. If the workflow can write remotely, inspect receipts, drafts and attachments first. Record an existing receipt against its ID before authorizing a retry.

Run a second drill with 17 IDs and a block on number eight. Make two successful responses identical to baseline. Require seven successes, five changes and nine unattempted IDs. This catches reviewers who memorized the first batch's totals.

Keep the incomplete file outside the release directory. Publish only after a second person reconciles every ID and signs the final digest. See [portal interruption handling](https://www.dutifly.com/en/blog/prevent-half-updated-excel-files-when-portal-batches-stop?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_46).

## Dutifly Desktop operating limits

Dutifly Desktop is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. No card is required for the $20 trial credit, which expires after one month. Keep the host awake. A person handles login challenges.

Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns. Single-step undo covers eligible edits from the immediately preceding save. Final submission waits for approval when Pause before Submit is enabled. The portal may already hold earlier Save & Continue drafts and file uploads.

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.
