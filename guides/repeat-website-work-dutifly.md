---
title: "Three ways to try Dutifly with invoices, freight bills, and shortage claims"
published: false
description: "Try a read-only supplier invoice check, audit 3PL freight charges in Excel, and prepare a shortage claim with a signed PDF. Verify each in Execution Replay."
tags: automation, excel, productivity, ai
canonical_url: https://www.dutifly.com/en/blog/repeat-website-work-dutifly
cover_image: https://www.dutifly.com/images/blog/repeat-website-work-dutifly/cover-en.png
---
**Summary:** Start with a read-only supplier check. Then try writing exceptions to a local workbook or preparing a claim that stops before Submit. Each example includes an instruction and a way to check the result.

---

These are illustrative workflows, not customer case studies. On macOS or Windows, sign in to the relevant portal in Dutifly’s isolated work browser. Complete any two-factor authentication (2FA) yourself. You can run these checks without setting up an API.

## 1. Match supplier invoices to Excel in read-only mode

> Compare posted invoices in my supplier portal with `AP-Open-Bills.xlsx`. Match by invoice number and flag missing bills or amounts that differ. Leave both sources unchanged.

Open **Execution Replay** and pick a flagged invoice. Compare the captured number and amount with the Excel row. If the bill appears to be missing, check whether the workbook dropped a leading zero from the invoice number before treating it as a new bill.

## 2. Audit 3PL freight weights and surcharges

> Match each shipment in `June-3PL-Freight-Bill.xlsx` to the fulfillment portal by shipment ID. Compare billed weight with shipped weight and check for duplicate surcharges. Write the exceptions to `Overcharges.xlsx`. Leave the portal unchanged.

A higher billed weight can reflect dimensional pricing. In Replay, check the captured shipment row against the before-and-after cell values in the output workbook. Look for the weight basis and the surcharge description before you dispute a charge.

## 3. Prepare a shortage claim and pause before Submit

> Match each shortage in `Disputed-POs.xlsx` to its purchase order in Vendor Central. Use the delivery date and carton count from the signed `BOL.pdf` on my computer. Attach the PDF and pause on the review screen before Submit.

Compare the draft with the signed bill of lading. Does the purchase order match? Is the quantity in cartons or individual units? Check the attached filename, then decide whether to submit in the portal. Offline Execution Replay reads local snapshots without reloading the live site or sending the form again.

## Save a rule for the next batch

Tell Dutifly, “If the signed document lists cartons but the portal asks for units, leave the quantity blank and flag the claim for me.” Save the rule locally with **Workflow Memory** so it applies to the next batch of files.

---

> **Try It Yourself (Zero Install / Free Templates)**
> - **Live Browser Sandbox:** [Try Dutifly Playground (play.dutifly.com)](https://play.dutifly.com/) *(simulated sample data, no login)*
> - **Desktop App (macOS & Windows):** [Download Dutifly ($20 free trial credit, no card)](https://www.dutifly.com/en#start)

---

*Originally published at [https://www.dutifly.com/en/blog/repeat-website-work-dutifly](https://www.dutifly.com/en/blog/repeat-website-work-dutifly).*
