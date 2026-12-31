# How to keep a browser AI agent out of everyday Chrome while updating Excel each week

Start with a separate work profile. If the task only involves reading a supplier portal, that may be all you need. Keep personal sync off and sign in to the supplier directly. Never import your personal browser profile to spare yourself a second login.

## Which browser gets the work login?

| Setup | Where the boundary sits | What happens to the workbook |
| --- | --- | --- |
| Everyday Chrome extension attachment | Permissions determine which tabs and sites the extension can access. Closing a banking tab leaves its cookies in the profile. Avoid this setup for personal browsing. | Check file permissions separately. A browser grant alone says little about disk access. |
| Dedicated Chrome `--user-data-dir` profile | A fresh data directory separates cookies and history. Verify which instance the agent attaches to and keep personal accounts out. | Save the report to a work folder and reconcile it with Excel manually or through a separate script. |
| Edge for Business | Choose this when IT manages work identity and extension policies. Test which profile opens a supplier link from email. | Follow the managed storage policy for downloads and workbook edits. |
| Claude Cowork / ChatGPT Desktop | In a folder-only setup without portal access, a person handles the authenticated download. | Manually copy the export and a workbook copy into the approved folder or attach them as needed. Check the access granted to each app. |
| Dutifly Desktop | An isolated local work browser keeps its own profile on disk. It does not import banking cookies, personal tabs or passwords from everyday Chrome. | Compare changes in a local `.xlsx` working copy before exporting a separate file. |

Profile separation does not sandbox a program with broad desktop permissions. Review screen access, file grants and browser integrations independently. Use a synthetic marker in a personal test tab for a dry run. Never use a real bank account as a test fixture.

## What changes when Friday's 2FA portal report has to reach local Excel?

Suppose two branches both download `weekly.csv`. A second Chrome profile separates the logins from personal browsing. It still leaves you to prove which branch supplied the value in the workbook.

1. Use the work browser to sign in. Complete 2FA or CAPTCHA yourself. Reuse a valid work session only while the portal permits it. If challenged next Friday, stop and authenticate again.
2. Read the branch code and week ending date from the report. Match both to one tracker row. If a prior week's file appears, stop before changing any cells.
3. In Dutifly, compare the captured portal step with the workbook change in offline Execution Replay. Verify the old amount and the proposed amount. Single-step undo covers eligible edits from the immediately preceding save. Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.
4. Close the work session if policy requires it. Retain the evidence only as long as your team allows.

## What leaves the laptop during a run?

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

Dutifly Desktop is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 free trial credits are valid for 1 month with no card required.

See [security boundaries](https://www.dutifly.com/en/security?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_42), [work sessions and 2FA](https://www.dutifly.com/en/docs/2fa-sessions?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_42) and [a comparison of portal and Excel workflows](https://www.dutifly.com/en/blog/claude-for-excel-chrome-vs-dutifly-2fa-portals?utm_source=github&utm_medium=referral&utm_campaign=desktop_20261229&utm_content=v2_42).
