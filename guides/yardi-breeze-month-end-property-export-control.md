# How do I prove every Yardi Breeze property has its month-end reports?

Dutifly close exercise for an eight-building portfolio. A folder with 24 downloads can still leave the controller short one aging report. Use the [fictional close register](../samples/yardi-breeze-month-end-control/) before testing any live export.

| Option | Where it fits best | Control the reviewer still owns |
| --- | --- | --- |
| Yardi Breeze Report Packets | Start with native grouping. Check Premier scheduled owner PDF packets for recurring owner deliveries. | Confirm edition, permissions, included reports and whether accounting also needs individual spreadsheets. |
| Power Query | Recurring folder imports with stable file layouts | Parse report headers, group by property, period and report, then left join from the expected roster. |
| Power Automate Desktop | Windows staff maintaining an attended download flow | Wait for download completion, log the selected building and stop on an unexpected dialog. |
| Dutifly Desktop | Teams on Apple silicon Macs and x64 Windows PCs collecting individual exports across signed-in views | Complete MFA in person. Verify the recorded selector and check the downloaded header against the roster. |

## Which property did the file actually cover?

Freeze the approved roster before collecting files. For November 2026 require a rent roll and AP aging as of November 30 plus an income statement for November 1 through 30. Record the accounting basis and book for each request. Expand the key if multiple books are in scope.

Collect into a fresh folder. Give each arrival its own filename, timestamp and digest. Read the property code, report name and dates inside the report before adding a Received row. Quarantine unreadable headers and wrong periods. Preserve both copies when a browser adds a suffix to a repeated download.

## Why does a simple merge hide the missing file?

An inner join drops AR26 AP aging and repeats LC17. Group arrivals first. Fill absent counts with zero after the left join. Also reverse the join to find unexpected arrivals. Check for duplicate keys in the plan itself.

| November AP aging | Copies | Decision |
| --- | ---: | --- |
| LC17 | 2 | Compare headers, run times and totals. Keep both in evidence until the controller selects a version. |
| AR26 | 0 | Request the missing export. Never rename the extra LC17 file as a repair. |

## What clears the close?

Obtain AR26, move the superseded LC17 copy to an archive outside the import folder and rebuild the register. Require 24 unique expected keys, exactly one accepted file per key and zero unexplained arrivals. Tie aging totals to the AP control account on the same basis. Log timing differences with an owner before circulating the packet.

See [Yardi Breeze export options](https://www.dutifly.com/en/scenarios/yardi-breeze-report-automation?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_11).

## Dutifly Desktop operating limits

Dutifly Desktop is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. No card is required for the $20 trial credit, which expires after one month. Keep the host awake. A person handles login challenges.

Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns. Single-step undo covers eligible edits from the immediately preceding save. Final submission waits for approval when Pause before Submit is enabled. The portal may already hold earlier Save & Continue drafts and file uploads.

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.
