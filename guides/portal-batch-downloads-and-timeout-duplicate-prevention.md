# How to download hundreds of reports by ID and avoid duplicate portal submissions

A missing file can mean two different things. A download failed, or the vendor accepted a request to generate a report and the receipt never reached you. Before repeating anything, find out whether the button retrieves an existing file or creates a job.

## When the date picker changes after every search

Start with the [120-ID ledger](../samples/portal-batch-id-download-log/). Try REQ-0014 first. Its window crosses from January into February. A calendar may render two buttons marked "1", including a faded day in the previous month.

1. Sign in yourself and complete any 2FA or CAPTCHA challenge. Confirm the account displayed on the results page.
2. Clear the previous ID. Select each date by year, month and day. Read both fields back after the picker closes. Check whether the portal includes the final day.
3. Wait for the results header to echo the new ID and range. An enabled Download button can still belong to the previous search.
4. Stage one file at a time. Reject a login page saved as CSV. Check the ID inside the report before assigning its expected filename. Record byte count and SHA-256 against an independent manifest where available.
5. Run a short batch first. Compare counts by ID and window before scaling up. Keep unresolved writes off the download queue.

| Approach | What to test on the second search |
| --- | --- |
| Playwright + Python | Use role locators and download events if someone can maintain the script. Assert the refreshed header before saving. Keep Playwright for CI tests. |
| UI.Vision | An XPath macro based on calendar cell position can break when a new month shifts the grid. Try a full date label. |
| Power Automate Desktop | On Windows, use a flow for a stable form. Check selectors again after the portal redraws its calendar. |
| Browse AI / Octoparse | Try a repeated results grid first. Confirm the recorder can supply two new dates per ID and deliver the actual files within an authenticated session. |
| Dutifly Desktop | For an operator working from Excel, rehearse one month boundary and inspect the recorded search steps before reusing the workflow. |

See [portal export options](https://www.dutifly.com/en/blog/octoparse-alternatives-for-portal-exports?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_12) and [how web actions work](https://www.dutifly.com/en/docs/web-actions?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_12).

## What if Submit times out after the vendor receives the form?

If you own the service, assign one idempotency key per business operation. Store the payload fingerprint and result with the write transaction. Return the original receipt for a matching repeat and reject a different payload under that key. A local spreadsheet ID alone cannot impose this behavior on a vendor.

For a third-party form, use **zero blind retries**. In Power Automate Desktop, route the write error to a stop branch outside any retry loop. In Axiom.ai, end the sequence at an ambiguous response and keep the item out of scheduled reruns. Dutifly Desktop marks an uncertain interrupted submission `incomplete`. It cannot inspect the vendor's database or automatically resume at row N+1.

For REQ-0006, record `OUTCOME_UNKNOWN_TIMEOUT_HOLD`, the time, account and business reference. Search vendor history for that reference. Attach a matching receipt if found. An empty search can reflect indexing delay. Keep the hold until the vendor confirms the outcome. Only authorize a fresh submission after confirming the first one failed.

Review the final action when Pause before Submit is enabled. Earlier Save & Continue drafts and file uploads can persist on the portal. Check those separately before starting over.

Read the [duplicate entry example](https://www.dutifly.com/en/blog/portal-submit-timeout-prevent-duplicate-entries?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_45) and [interruption rules](https://www.dutifly.com/en/docs/interruption-and-recovery?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_45).

## Desktop scope

Dutifly Desktop is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The free trial includes $20 in credits valid for 1 month, no card required. Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns. Single-step undo covers eligible edits from the immediately preceding save.

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.
