---
title: "Try Dutifly in Your Browser Before Installing It: A Live Workspace Tour"
published: false
description: "A customer emails asking to fix a shipping address. Has the warehouse printed the label yet? Test how Dutifly checks Gmail, Shopify, and ShipStation in your browser, then verify the source apps yourself."
tags: ai, webdev, sandbox, productivity
canonical_url: https://www.dutifly.com/en/blog/try-dutifly-playground-in-your-browser
cover_image: https://www.dutifly.com/images/blog/try-dutifly-playground-in-your-browser/cover-en.png
---
**Direct Summary:** Open Dutifly Playground at play.dutifly.com in your browser to test the app inside a simulated workspace for a fictional brand called Pine & Trail, with no installer or account required. Try checking customer address-change emails in Gmail against Shopify fulfillment status and ShipStation shipping labels, then open those apps yourself to verify every order. Because this public demo is shared, other visitors can see and change tasks, files, and workflows, so use sample data only.

---

## Test an everyday multi-tab task before installing anything

Suppose a customer emails support five minutes after ordering: they typed the wrong apartment number and want to update the shipping address. Before anyone replies, someone has to check Shopify to see if the order is fulfilled and check ShipStation to make sure a shipping label has not already been printed.

A recorded product video cannot show how an app handles the specific question you type. Inside [Dutifly Playground (`play.dutifly.com`)](https://play.dutifly.com/), a simulated workspace for a fictional outdoor brand called Pine & Trail is already signed in across those apps. You can run a prompt in the browser, then open the inbox, store admin, and shipping portal yourself to check whether Dutifly reported every order accurately.

Note before you start: `play.dutifly.com` is a **shared public demo**. Other visitors can see and change tasks, files, and workflows, and the workspace resets after five minutes of idle time (or whenever you click `Reset Sandbox` in the top bar). Use only the built-in sample data and never enter real passwords or company records.

> **Try It Yourself (Zero Install / Free Templates)**
> - **Live Browser Sandbox:** [Launch Dutifly Playground (play.dutifly.com)](https://play.dutifly.com/) *(simulated sample data, no login)*
> - **Desktop App (macOS & Windows):** [Download Dutifly ($20 free trial credit, no card)](https://www.dutifly.com/en#start)

## What is inside the `play.dutifly.com` workspace?

The Dutifly window opens on the right. The sample web apps and files sit on the left:

| Everyday work area | Icons on the left | Sample records you can inspect |
| :--- | :--- | :--- |
| Business inbox & drafts | `Gmail` | Customer address-change requests, delivery questions, return threads, and vendor emails, with draft-reply support |
| Store orders & shipping | `Shopify`, `ShipStation`, `Stripe` | Shopify orders with shipping addresses and fulfillment status, ShipStation `Recent Labels` and orders awaiting shipment, plus a Stripe icon |
| Support & warehouse sheets | `Sheets` | Google Sheets `Returns & Support` workbook containing `Support tickets` and `Warehouse returns` tabs |
| Operations workbooks | `Procurement Match`, `Shopify Inventory`, `FBA Shortage` | Three desktop files for inventory, purchasing, and shipment shortage follow-up (plus `Downloads`) |
| Back-office & banking | `QuickBooks`, `Accounting`, `Xero`, `Bank` | Sample billing, multi-client workspaces, and monthly PDF statements if finance teammates want to explore |

## Two tasks you can paste and verify right away

### 1. Check whether orders with address-change emails have already shipped

Paste this read-only instruction into Dutifly on the right:

> Check Gmail for customer emails asking to update a shipping address or check shipment status. Look up the matching orders in Shopify and ShipStation, and report each order's fulfillment status and whether a shipping label already exists. Leave all records unchanged and do not send any email.

When it finishes, open `Gmail`, `Shopify`, and `ShipStation` on the left. Compare the order numbers, recipient details, and `Recent Labels` entries directly against Dutifly's summary.

### 2. Triage open support tickets against warehouse return logs

When support teams review their queue, inbox messages and shared trackers often get out of sync. Try this second check:

> Open the Returns & Support workbook in Google Sheets and review both Support tickets and Warehouse returns alongside matching customer threads in Gmail. List which open items already have a recorded warehouse receipt and which still need follow-up. Leave all records unchanged.

Open `Sheets` and `Gmail` on the left to check each ticket and order number row by row.

## Browse what actions are available on each connected site

In Dutifly's left sidebar, you can inspect the actions available for each connected app without an API integration. In the sample workspace, Gmail lists 11 actions (such as finding correspondence, downloading attachments, and saving reply drafts), Shopify lists 10 actions (such as finding orders and reading order details), ShipStation lists 9 actions (such as reading orders awaiting shipment and inspecting recent labels), and Google Sheets lists 6 actions.

## Moving from the browser demo to your own computer

When you want to try a routine task on your own work websites (`Download for Mac / Windows` in the top bar, or [download here](https://www.dutifly.com/en#first-task)), you sign into your sites inside Dutifly's separate local work browser and complete any two-factor authentication yourself.

Your local files, signed-in sessions, saved workflows, and offline Execution Replay snapshots stay on your computer, while cloud model services process the page and file context needed for active steps. Registration includes $20 in free trial credit with no card required: start with one read-only summary across two tabs you check every day, inspect the captured records in Execution Replay, and save the workflow once it fits your routine.
---

## Frequently Asked Questions

### Do I need an account or installer to try play.dutifly.com?

No. Open play.dutifly.com in a desktop browser to use the simulated workspace immediately. No download, signup, or company login is required.

### Is the Playground workspace private?

No. Playground is a shared public demo where other visitors can see and change tasks, files, and workflows. It resets automatically after five minutes of inactivity, and you can click Reset Sandbox in the top bar at any time. Use only the built-in sample data.

### How can I verify that Dutifly actually read the simulated apps?

Every app on the left side of the workspace is interactive. After asking Dutifly to check address-change emails against Shopify orders and ShipStation labels, open those apps yourself and compare the order numbers, addresses, and label statuses.

### What changes when I move from Playground to the desktop app?

On the Windows (64-bit, Windows 10/11) or macOS (Apple silicon) desktop app, you sign into your own work websites inside a separate local work browser. Your local files, signed-in sessions, saved workflows, and offline Execution Replay snapshots stay on your computer, while cloud model services process the page and file context needed during active steps. Registration includes $20 in free trial credit with no card required.

---

*Originally published at [https://www.dutifly.com/en/blog/try-dutifly-playground-in-your-browser](https://www.dutifly.com/en/blog/try-dutifly-playground-in-your-browser).*
