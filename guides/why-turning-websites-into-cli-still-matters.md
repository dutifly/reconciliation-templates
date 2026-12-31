---
title: "With ChatGPT Skydive and Browser Use, Does Turning Websites Into a CLI Still Matter?"
published: false
description: "Does Qty mean cartons or individual units, and which ID belongs in Ref #? Reading webpages is already easy for modern AI, but turning web forms into CLI actions lets your team settle field rules once and reuse them."
tags: ai, automation, productivity, webdev
canonical_url: https://www.dutifly.com/en/blog/why-turning-websites-into-cli-still-matters
cover_image: https://www.dutifly.com/images/blog/why-turning-websites-into-cli-still-matters/cover-en.png
---
For a claim form, a team needs to agree on which identifier belongs in `Ref #` and how to handle conflicting units. Dutifly uses internal actions with structured fields and saves the team's decisions in a local workflow. These actions operate inside the product.

---

## 1. What goes in `Ref #`?

Codex, ChatGPT Skydive, and Browser Use can already navigate websites and read order tables on their own. You do not need to tell a modern agent which menu opens a list of orders.

Now ask an agent to **fill out a business form**, such as a shortage claim or an internal purchase request.

The first input box says `Ref #`, while your records carry three different numbers: a customer order ID, an internal purchase order (PO) number, and a carrier tracking number. Picking a category in the next dropdown reveals three new required sub-fields. At the bottom sit `Save Draft` and `Submit` (depending on the portal, clicking `Submit` may notify a supplier or start a formal claim right away).

Nothing on the webpage screen tells an unconfigured browser session which ID your team puts in `Ref #`, or where missing line items should come from. Without saved field parameters and rules, you end up typing the same field-by-field instructions into the chat box on every form: `"Use the PO number for Ref #, pick Shortage, pull the items from my cart, and stop before Submit."`

Dutifly splits that context into two reusable local layers:

1. **Website-to-CLI actions**: Connecting a portal converts its read operations (such as reading cart items or order details) and form inputs into structured parameters, so the model works against defined fields rather than raw page widgets.
2. **Saved workflow rules**: You tell Dutifly once in plain English which record supplies each field and when to pause, and save those instructions locally in a reusable workflow.

For the next claim, ask for a draft from `BOL.pdf` using the saved rules. Enable **Pause before Submit** for a live review just before final submission. Rejecting or canceling stops that write. Earlier drafts saved on the server by steps such as `Save & Continue` remain there.

## 2. The document says 12 cartons. The form asks for units.

Reading a table tolerates minor ambiguity; filling a quantity or amount box does not.

Suppose your signed bill of lading (`BOL.pdf`) shows `12 cartons` delivered, while the portal's `Quantity` field asks for `individual units`. Unless the pack size per carton is confirmed, entering `12` records the wrong claim quantity.

If the signed proof lists cartons and the form asks for individual units, use a rule that leaves the quantity blank and flags the claim for your review. Check the purchase order and delivery date on the live form.

> **Try it with sample data**
> - **Live Browser Sandbox:** [Open Dutifly Playground (play.dutifly.com)](https://play.dutifly.com) *(simulated sample data, no login)*
> - Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

## 3. Helping teammates fill twenty-field portals without a manual or a terminal

A new operations, purchasing, or support teammate can spend half an hour checking an internal screenshot guide just to verify which reference number a portal expects and which reason code maps to a short shipment. Here is what changes once the site's CLI actions and your team's field rules are saved locally:

| Everyday work step | Unconfigured browser session (no saved field rules) | Website-to-CLI actions + saved workflow (Dutifly) |
| :--- | :--- | :--- |
| **Opening pages & reading tables** | Navigates menus and summarizes visible lists autonomously | Calls structured read actions to pull clean source fields |
| **Typing required to fill a form** | Repeat field meanings, dropdown choices, and pause instructions in chat | Short plain-English prompt; CLI fields and saved rules supply context |
| **Handling unit or field conflicts** | Interprets terse labels and dynamic inputs on the fly | Follows saved field mappings and leaves flagged unit mismatches for review |
| **Onboarding non-technical staff** | Teammate still has to know each field's rule to prompt accurately | Zero terminal commands and no memorizing field manuals |
| **Checking before submission** | Watch live during entry or check the form afterward | Enable `Pause before Submit` and check the live form before final submission |

(Developer-oriented tools like Codex and Browser Use also let engineering teams script custom tools or project instruction files; Dutifly gives non-technical business teams that structured field discipline inside a desktop app with zero code or CLI commands.)

When a portal adds a required field, test the form with sample data and review the field mapping again. In offline [Execution Replay](https://www.dutifly.com/en/docs/execution-replay), switch steps to review captured webpages and compare cell values before and after a change. Whole-PDF previews require a saved or accessible linked file.

## 4. Try the browser workspace, then test a real form on your computer

Open the shared [Dutifly Playground (`play.dutifly.com`)](https://play.dutifly.com) in your browser to test how Dutifly works across connected sample apps before installing anything. Use built-in sample data only: other visitors share this public workspace, and it resets after five minutes of inactivity.

On your own portal, begin with a read-only check. Dutifly marks unfinished runs as `incomplete`. Dutifly never automatically retries pending writes or writes with an unknown outcome. Check the destination before deciding whether to resubmit.

---

## Frequently Asked Questions

### If modern AI agents can already open websites and read tables on their own, why turn a website into a CLI?

For opening a portal, navigating menus, and summarizing a table, tools like Codex, ChatGPT Skydive, and Browser Use already work well without step-by-step guidance. The harder job is filling content into multi-field business forms. Turning a site into CLI-style actions exposes its inputs, dropdown options, and read operations as clear parameters instead of raw page widgets. Pairing those parameters with saved rules in a local workflow lets you ask for a form draft in one short sentence without re-explaining every field.

### Where do company-specific field rules come from: the CLI action or the user?

Both work together. The connected action describes the fields. A saved workflow can specify which purchase order supplies `Ref #`, where to find the delivery date and when to flag conflicting units. Enable `Pause before Submit` separately for live review.

### Does 'turning a website into a CLI' mean non-technical staff have to use a terminal?

No. Teammates never open a terminal or type command flags. The CLI structure sits underneath so the AI fills defined parameters rather than guessing across raw screen widgets, while staff ask for drafts in plain everyday language.

### What happens when a portal changes its form layout or adds required fields?

After a portal change, check the available actions and verify the new field mapping with sample data. Enable `Pause before Submit` to review the final submission live.

---

Files, isolated work browser sessions, saved workflows and replays stay on your computer. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training.

*Originally published at [https://www.dutifly.com/en/blog/why-turning-websites-into-cli-still-matters](https://www.dutifly.com/en/blog/why-turning-websites-into-cli-still-matters).*
