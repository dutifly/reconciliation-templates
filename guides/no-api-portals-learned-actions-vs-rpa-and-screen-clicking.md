---
title: "When a Work Website Has No API: Website-to-CLI Actions vs. Desktop RPA and Screen-Clicking AI"
published: false
description: "Compare four ways to check shipments, pull records, and draft web forms on a two-factor authentication admin portal that offers no API."
tags: automation, ai, architecture, webdev
canonical_url: https://www.dutifly.com/en/blog/no-api-portals-learned-actions-vs-rpa-and-screen-clicking
cover_image: https://www.dutifly.com/images/blog/no-api-portals-learned-actions-vs-rpa-and-screen-clicking/cover-en.png
---
When a portal has no API, check whether a connector supports your sign-in method for simple table imports. For detail pages and forms, compare how each tool handles authentication, website changes and review. Dutifly uses internal actions for connected sites in its own work browser.

---

## An everyday portal task with no API integration

Suppose an operations coordinator logs into a shipping or partner portal every afternoon, enters a verification code, checks orders with delivery exceptions, and fills out a shortage or service claim form using delivery dates and quantities from a signed `BOL.pdf` stored on their computer.

Where an official API already moves data cleanly, keep using it. When no API exists, choosing a tool depends on four practical questions: how it interacts with pages, how sign-in verification works, what happens when the portal changes, and how you review a draft before anything goes live.

## What each option requires

### 1. Web data connectors (such as Excel Power Query)

Web connectors support several authentication methods, browser-assisted table retrieval, and PDF table extraction. When a site exposes the data you need through a supported sign-in method and you only need to pull a table, refreshing a query is fast. Tasks that require custom multi-step verification, opening individual ticket pages, or filling fields back into a web form call for browser or desktop automation.

### 2. Desktop RPA (such as Power Automate Desktop or UiPath)

Desktop RPA tools let you record or configure browser and desktop flows, define fallback selectors, and run on your desktop or in a separate session such as picture-in-picture mode. Before building an RPA flow for an operations team, clarify two points: who will update the selectors and steps when a portal adds a dialog or renames fields, and what source snapshots or draft summaries the flow will save for the person approving the submission.

### 3. Screen-based AI agents

Computer-use agents navigate interfaces from visual screenshots or live desktop streams without upfront selector engineering. Some share your active desktop cursor, while others run in a separate environment. For repeat back-office work, check how sign-in handoffs work and whether you can inspect captured source records and form fields afterward without watching the entire run live.

> **Try it with sample data**
> - **Live Browser Sandbox:** [Explore Dutifly Playground (play.dutifly.com)](https://play.dutifly.com) *(simulated sample data, no login)*
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

## How Dutifly approaches a no-API work website

### 1. Sign in and verify inside the built-in work browser

Open the portal inside Dutifly's built-in work browser on macOS (Apple silicon) and Windows (x64). You sign in with your own account and complete any two-factor authentication, SMS code, or CAPTCHA the website requests. Access stays within your own user permissions and the website's policies.

### 2. Inspect available site operations

Once a website is connected, Dutifly lists the operations available on that site in the left sidebar. For example, in the shared [Dutifly Playground (`play.dutifly.com`)](https://play.dutifly.com) demo (use sample data only), ShipStation lists 9 actions (such as reading orders awaiting shipment, inspecting recent labels, and editing unshipped addresses) and Gmail lists 11 actions (such as finding threads, downloading attachments, and saving reply drafts). Your saved workflow combines those actions with local PDFs and spreadsheets.

Portal redesigns can still affect saved operations: if a partner updates its web form or table layout, recheck the site's actions and verify captured records on a read-only run first.

### 3. Tell Dutifly what it may change

In your task instructions, set the boundary that matches the job:

- **Read-only summary**: Ask Dutifly to read shipment statuses or open tickets and report exceptions without changing the website or local files.
- **Write to a local file copy.** Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.
- **Review the final submission.** Enable **Pause before Submit** for a live review just before final submission. Rejecting or canceling stops that write. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

## Comparing the four approaches

| Question | Web data connector | Desktop RPA | Screen-based AI agent | Dutifly |
| :--- | :--- | :--- | :--- | :--- |
| How do I read or fill pages? | Import tables through a supported connector | Record or configure an automated flow | Ask the agent to navigate the interface | Use structured actions saved for the connected site |
| What happens at sign-in? | Depends on the connector and supported auth method | Depends on the configured flow and handoff steps | Depends on session setup and live handoff support | You complete requested verification in the built-in work browser |
| What if the page changes? | Check whether the query still returns expected fields | Review and update affected selectors and steps | Verify that the agent still identifies the right controls | Recheck saved site actions and verify captured records |
| How do I review before sign-off? | Inspect the query steps and imported table | Inspect logs, files, or screenshots configured in the flow | Check which screenshots and action records are retained | Enable `Pause before Submit` for live review. Check captured evidence offline after a run. |

## Start with one read-only lookup

Explore simulated actions in the shared [Playground](https://play.dutifly.com) with built-in samples only. Begin with a read-only lookup on your own portal. In offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay), switch steps to review captured webpages and compare cell values before and after a change. Whole-PDF previews require a saved or accessible linked file.

---

## Frequently Asked Questions

### When is a web data connector like Power Query insufficient on a work portal?

Web connectors can import tables and PDFs through supported authentication methods. When a job requires an interactive verification prompt, clicking into individual shipment or ticket pages, or filling out a web form using fields from a local PDF, additional browser or desktop automation is usually needed.

### Do I have to record mouse clicks or write CSS selectors to connect a website in Dutifly?

No. You open the site inside Dutifly's built-in work browser, sign in with your own account, and complete any two-factor authentication or CAPTCHA yourself. Available operations for the connected site are organized automatically. Access always follows your account permissions and each website's policies.

### What happens if an internal admin or partner portal redesigns its interface?

Any browser or UI automation can be affected when a website changes its layout, form fields, or navigation steps. After a portal update, recheck the saved site actions and run a read-only lookup first to verify the captured records in Execution Replay.

### How do I prevent unwanted edits or accidental form submissions on a live portal?

Ask for a read-only check first. For a live form, enable `Pause before Submit` and review the final submission. Dutifly marks unfinished runs as `incomplete`. Dutifly never automatically retries pending writes or writes with an unknown outcome. Check the destination before deciding whether to resubmit.

---

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

*Originally published at [https://www.dutifly.com/en/blog/no-api-portals-learned-actions-vs-rpa-and-screen-clicking](https://www.dutifly.com/en/blog/no-api-portals-learned-actions-vs-rpa-and-screen-clicking).*
