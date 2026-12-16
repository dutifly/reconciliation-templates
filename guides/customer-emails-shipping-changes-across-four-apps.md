---
title: "Handling Address Changes and Support Emails Across Gmail, Shopify, and ShipStation"
published: false
description: "Before telling a customer you updated their shipping address or processed a return, you have to check fulfillment, printed labels, and warehouse logs. Here is how to run that check and draft replies safely."
tags: ecommerce, automation, ai, customersupport
canonical_url: https://www.dutifly.com/en/blog/customer-emails-shipping-changes-across-four-apps
cover_image: https://www.dutifly.com/images/blog/customer-emails-shipping-changes-across-four-apps/cover-en.png
---
**Direct Summary:** Before confirming a shipping address change or return follow-up in Gmail, check the order's fulfillment status in Shopify, verify whether a carrier label already exists in ShipStation, and review support or warehouse rows in Google Sheets. Dutifly can gather those records inside its built-in work browser, flag orders that already have labels or conflicting quantities, save a Gmail reply draft without sending it, and let you review the captured records in Execution Replay.

---

## Why a two-sentence support email opens four browser tabs

Most daily ecommerce support queues are filled with short, time-sensitive requests:

- "I just placed Order #1042 and mistyped my apartment number. Can you fix it before it ships?"
- "I mailed my return back last week. Has the warehouse checked it in yet?"

Typing the reply takes thirty seconds. Making sure you do not promise the wrong thing takes four tabs: your inbox, the store admin, the shipping station, and the team's shared support or warehouse spreadsheet. Every app below is preloaded in the shared [Dutifly Playground (`play.dutifly.com`)](https://play.dutifly.com/) workspace (use sample data only) so you can inspect the exact screens yourself.

## Request 1: "Can you change my shipping address before it ships?"

Updating an address in `Shopify` and replying "All set!" without checking the packing queue is a classic fulfillment trap. Warehouse staff often import orders into `ShipStation` and generate carrier labels before the tracking syncs back to the store.

A safer triage sequence checks three places first:

1. Pull the order number (or customer email) and requested address from the `Gmail` thread.
2. Open the order in `Shopify` to check payment status, current shipping address, and fulfillment state.
3. Check `ShipStation` across both `Orders awaiting shipment` and `Recent Labels` (plus shipped shipments):
   - **No label created yet**: Prepare the address update or save a `Gmail` reply draft for review without sending it automatically.
   - **Label already printed or parcel in transit**: Leave the address untouched, skip the standard confirmation reply, and flag the order so an operator can decide whether to void the label or intercept the shipment.

> **Try It Yourself (Zero Install / Free Templates)**
> - **Live Browser Sandbox:** [Test in Dutifly Playground (play.dutifly.com)](https://play.dutifly.com/) *(simulated sample data, no login)*
> - **Desktop App (macOS & Windows):** [Download Dutifly ($20 free trial credit, no card)](https://www.dutifly.com/en#start)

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
- When all records line up, save a `Gmail` **reply draft** quoting the verified status (without sending the email) so an agent can review and send in one click.
- When a parcel has not arrived, quantities or SKUs conflict, or a ticket is already marked resolved, hold the thread in an exception list for human judgment instead of drafting a routine promise.

After the run, offline Execution Replay on your computer shows the captured email, order status, sheet row, and prepared draft side by side without reopening all four websites.

## Try it on the sample store workspace

Open the shared [Dutifly Playground (`play.dutifly.com`)](https://play.dutifly.com/) workspace in your browser (keep real customer data out of the public demo), ask Dutifly to triage the sample address-change and support emails in `Gmail`, and open `Shopify`, `ShipStation`, and `Sheets` on the left to check its work. When you are ready to connect your own support and fulfillment tabs on Windows or Mac, [download Dutifly](https://www.dutifly.com/en#first-task) with $20 in free trial credit and start with read-only lookups and unsent drafts.
---

## Frequently Asked Questions

### Why isn't checking Shopify fulfillment status enough before changing a customer's address?

Many teams batch-print carrier labels in ShipStation before fulfillment status syncs back to Shopify. Updating the address in Shopify alone after a label exists risks shipping the parcel to the old address unless the original label is voided and a new one is created with the correct address.

### Will Dutifly automatically send replies to our customers?

You control what it is allowed to do. You can instruct Dutifly to run a read-only lookup or save a reply draft in Gmail without sending, and pause any web form before Submit so a teammate reviews Execution Replay first.

### Do we need engineering to integrate Gmail, Shopify, ShipStation, and Google Sheets?

No API development is required. You sign into each site inside Dutifly's built-in work browser and complete any two-factor authentication yourself. Available operations such as reading orders, checking recent labels, reading sheets, and saving drafts are organized for each connected site, subject to your account permissions and each site's policies.

### Can our support team test this workflow without connecting live customer data?

Yes. The shared public demo at play.dutifly.com includes simulated Gmail threads, Shopify orders, ShipStation labels, and the Returns & Support spreadsheet for the fictional Pine & Trail store. Keep real customer information out of the shared demo.

---

> **Try It Yourself (Zero Install / Free Browser Tools)**
> - **Free Shopify Inventory CSV Checker:** [Validate Shopify "All States" & On Hand (New) CSVs](https://www.dutifly.com/tools/shopify-inventory-csv-checker) *(0 bytes uploaded)*
> - **Live Browser Sandbox:** [Test Inbox-to-Shipping Checks at play.dutifly.com](https://play.dutifly.com/) *(sample store data, no login)*

---

*Originally published at [https://www.dutifly.com/en/blog/customer-emails-shipping-changes-across-four-apps](https://www.dutifly.com/en/blog/customer-emails-shipping-changes-across-four-apps).*
