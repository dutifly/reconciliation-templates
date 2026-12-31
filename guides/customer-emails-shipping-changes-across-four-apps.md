---
title: "Handling Address Changes and Support Emails Across Gmail, Shopify, and ShipStation"
published: false
description: "Before telling a customer you updated their shipping address or processed a return, you have to check fulfillment, printed labels, and warehouse logs. Here is how to run that check and draft replies safely."
tags: ecommerce, automation, ai, customersupport
canonical_url: https://www.dutifly.com/en/blog/customer-emails-shipping-changes-across-four-apps
cover_image: https://www.dutifly.com/images/blog/customer-emails-shipping-changes-across-four-apps/cover-en.png
---
Before confirming a shipping address change or return follow-up in Gmail, check the order's fulfillment status in Shopify, verify whether a carrier label already exists in ShipStation, and review support or warehouse rows in Google Sheets. Dutifly can gather those records inside its built-in work browser, flag orders that already have labels or conflicting quantities, save a Gmail reply draft without sending it, and let you review the captured records in Execution Replay.

---

## Why a two-sentence support email opens four browser tabs

Most daily ecommerce support queues are filled with short, time-sensitive requests:

- "I just placed Order #1042 and mistyped my apartment number. Can you fix it before it ships?"
- "I mailed my return back last week. Has the warehouse checked it in yet?"

Typing the reply takes thirty seconds. Making sure you do not promise the wrong thing takes four tabs: your inbox, the store admin, the shipping station, and the team's shared support or warehouse spreadsheet. Every app below is preloaded in the shared [Dutifly Playground (`play.dutifly.com`)](https://play.dutifly.com) workspace (use sample data only) so you can inspect the exact screens yourself.

## Request 1: "Can you change my shipping address before it ships?"

Updating an address in `Shopify` and replying "All set!" without checking the packing queue is a classic fulfillment trap. Warehouse staff often import orders into `ShipStation` and generate carrier labels before the tracking syncs back to the store.

A safer triage sequence checks three places first:

1. Pull the order number (or customer email) and requested address from the `Gmail` thread.
2. Open the order in `Shopify` to check payment status, current shipping address, and fulfillment state.
3. Check `ShipStation` across both `Orders awaiting shipment` and `Recent Labels` (plus shipped shipments):
   - **No label created yet**: Prepare the address update or save a `Gmail` reply draft for review without sending it automatically.
   - **Label already printed or parcel in transit**: Leave the address untouched, skip the standard confirmation reply, and flag the order so an operator can decide whether to void the label or intercept the shipment.

> **Try it with sample data**
> - **Live Browser Sandbox:** [Test in Dutifly Playground (play.dutifly.com)](https://play.dutifly.com) *(simulated sample data, no login)*
> - Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

## Request 2: "Where does my support ticket or return stand?"

When a customer follows up on an open issue or returned parcel, each tab holds only one piece of the timeline:

| Tab | What it shows | What goes wrong if you reply from this tab alone |
| :--- | :--- | :--- |
| Business inbox (`Gmail`) | Customer's latest message, order reference, and prior promises | Does not show physical parcel location or warehouse check-in logs |
| Shared tracker (`Google Sheets`) | `Returns & Support` workbook (`Support tickets` and `Warehouse returns` tabs with SKUs, quantities, and received dates) | Warehouse staff log received boxes without seeing recent Shopify actions |
| Shipping portal (`ShipStation`) | Label timestamps, carrier services, and tracking numbers | A generated return label may still be unshipped or in transit |
| Store admin (`Shopify`) | Original items, SKUs, fulfillment details, and prior order updates | Misses external warehouse notes and open inbox conversations |

Copying order numbers across all four tabs twenty times a morning slows response times and leads to two teammates answering the same thread differently.

### Preparing reply drafts while holding conflicts for judgment

Once you sign into those sites inside Dutifly's built-in work browser, you can save your team's triage rules as a workflow:

- Match each `Gmail` follow-up by order number against `Shopify` order details, `ShipStation` tracking, and the `Support tickets` and `Warehouse returns` tabs in `Google Sheets`.
- When the records agree, save an unsent reply in the mailbox so a support agent can check it before sending. Saving the draft changes the mailbox.
- When a parcel has not arrived, quantities or SKUs conflict, or a ticket is already marked resolved, hold the thread in an exception list for human judgment instead of drafting a routine promise.

After the run, step through captured webpage snapshots in offline Execution Replay. Check the order number on the email, order, shipping label and warehouse record.

## Try it on the sample store workspace

Use the shared [Playground](https://play.dutifly.com) with synthetic records only. For a reproducible local test, try the address-change and returns tasks in the [Accounting Operations Sandbox](https://github.com/dutifly/accounting-ops-sandbox).

---

## Frequently Asked Questions

### Why isn't checking Shopify fulfillment status enough before changing a customer's address?

Many teams batch-print carrier labels in ShipStation before fulfillment status syncs back to Shopify. Updating the address in Shopify alone after a label exists risks shipping the parcel to the old address unless the original label is voided and a new one is created with the correct address.

### Will Dutifly automatically send replies to our customers?

Ask for a read-only report if you do not want any changes. Saving an unsent draft is a write. Enable **Pause before Submit** for a live review just before final submission. Rejecting or canceling stops that write. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

### Do we need engineering to integrate Gmail, Shopify, ShipStation, and Google Sheets?

No API development is required. You sign into each site inside Dutifly's built-in work browser and complete any two-factor authentication yourself. Available operations such as reading orders, checking recent labels, reading sheets, and saving drafts are organized for each connected site, subject to your account permissions and each site's policies.

### Can our support team test this workflow without connecting live customer data?

Yes. The shared public demo at play.dutifly.com includes simulated Gmail threads, Shopify orders, ShipStation labels, and the Returns & Support spreadsheet for the fictional Pine & Trail store. Keep real customer information out of the shared demo.

---

> **Try It Yourself (Zero Install / Free Browser Tools)**
> - **Free Shopify Inventory CSV Checker:** [Validate Shopify "All States" & On Hand (New) CSVs](https://www.dutifly.com/tools/shopify-inventory-csv-checker) *(0 bytes uploaded)*
> - **Live Browser Sandbox:** [Test Inbox-to-Shipping Checks at play.dutifly.com](https://play.dutifly.com) *(sample store data, no login)*

---

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

*Originally published at [https://www.dutifly.com/en/blog/customer-emails-shipping-changes-across-four-apps](https://www.dutifly.com/en/blog/customer-emails-shipping-changes-across-four-apps).*
