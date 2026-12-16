---
title: "With ChatGPT Skydive and Browser Use, Does Turning Websites Into a CLI Still Matter?"
published: false
description: "Does Qty mean cartons or individual units, and which ID belongs in Ref #? Reading webpages is already easy for modern AI, but turning web forms into CLI actions lets your team settle field rules once and reuse them."
tags: ai, automation, productivity, webdev
canonical_url: https://www.dutifly.com/en/blog/why-turning-websites-into-cli-still-matters
cover_image: https://www.dutifly.com/images/blog/why-turning-websites-into-cli-still-matters/cover-en.png
---
**Direct Summary:** Agents like Codex, ChatGPT Skydive, and Browser Use already navigate websites and read tables well on their own. Turning websites into CLI-style actions in Dutifly matters when filling out multi-field web forms. A CLI action exposes the form's exact fields and accepted formats, while a saved local workflow keeps your team's field rules, such as which ID belongs in Ref #, where to pull values, when to leave conflicting units blank, and when to pause before Submit for offline Execution Replay review.

---

## 1. What goes in `Ref #`?

Codex, ChatGPT Skydive, and Browser Use can already navigate websites and read order tables on their own. You do not need to tell a modern agent which menu opens a list of orders.

Now ask an agent to **fill out a business form**, such as a shortage claim or an internal purchase request.

The first input box says `Ref #`, while your records carry three different numbers: a customer order ID, an internal purchase order (PO) number, and a carrier tracking number. Picking a category in the next dropdown reveals three new required sub-fields. At the bottom sit `Save Draft` and `Submit` (depending on the portal, clicking `Submit` may notify a supplier or start a formal claim right away).

Nothing on the webpage screen tells an unconfigured browser session which ID your team puts in `Ref #`, or where missing line items should come from. Without saved field parameters and rules, you end up typing the same field-by-field instructions into the chat box on every form: `"Use the PO number for Ref #, pick Shortage, pull the items from my cart, and stop before Submit."`

Dutifly splits that context into two reusable local layers:

1. **Website-to-CLI actions**: Connecting a portal converts its read operations (such as reading cart items or order details) and form inputs into structured parameters, so the model works against defined fields rather than raw page widgets.
2. **Saved workflow rules**: You tell Dutifly once in plain English which record supplies each field and when to pause, and save those instructions locally in a reusable workflow.

On the next form, those two layers carry the field context for you. You can type one short request (`"Draft the shortage claim from BOL.pdf and pause before Submit"` or `"Turn the items in my cart into a purchase draft"`) without retyping ten field rules.

## 2. The document says 12 cartons. The form asks for units.

Reading a table tolerates minor ambiguity; filling a quantity or amount box does not.

Suppose your signed bill of lading (`BOL.pdf`) shows `12 cartons` delivered, while the portal's `Quantity` field asks for `individual units`. Unless the pack size per carton is confirmed, entering `12` records the wrong claim quantity.

When the form's inputs are exposed as explicit parameters and your team saves a plain-English rule in the workflow (`"If the proof lists cartons and the form asks for units, leave the quantity for me"`), the run fills the confirmed PO number and delivery date, leaves the quantity field for your review, and pauses before `Submit`.

> **Try It Yourself (Zero Install / Free Templates)**
> - **Live Browser Sandbox:** [Open Dutifly Playground (play.dutifly.com)](https://play.dutifly.com/) *(simulated sample data, no login)*
> - **Desktop App (macOS & Windows):** [Download Dutifly ($20 free trial credit, no card)](https://www.dutifly.com/en#start)

## 3. Helping teammates fill twenty-field portals without a manual or a terminal

A new operations, purchasing, or support teammate can spend half an hour checking an internal screenshot guide just to verify which reference number a portal expects and which reason code maps to a short shipment. Here is what changes once the site's CLI actions and your team's field rules are saved locally:

| Everyday work step | Unconfigured browser session (no saved field rules) | Website-to-CLI actions + saved workflow (Dutifly) |
| :--- | :--- | :--- |
| **Opening pages & reading tables** | Navigates menus and summarizes visible lists autonomously | Calls structured read actions to pull clean source fields |
| **Typing required to fill a form** | Repeat field meanings, dropdown choices, and pause instructions in chat | Short plain-English prompt; CLI fields and saved rules supply context |
| **Handling unit or field conflicts** | Interprets terse labels and dynamic inputs on the fly | Follows saved field mappings and leaves flagged unit mismatches for review |
| **Onboarding non-technical staff** | Teammate still has to know each field's rule to prompt accurately | Zero terminal commands and no memorizing field manuals |
| **Checking before submission** | Watch the live screen during entry or check the live form afterward | Pauses before `Submit`; inspect offline snapshots of source records and drafted fields in Execution Replay before submitting on the portal |

(Developer-oriented tools like Codex and Browser Use also let engineering teams script custom tools or project instruction files; Dutifly gives non-technical business teams that structured field discipline inside a desktop app with zero code or CLI commands.)

When a portal updates a form or adds a required field, run one draft paused before `Submit` and inspect the fields in offline Execution Replay before resuming routine work.

## 4. Try the browser workspace, then test a real form on your computer

Open the shared [Dutifly Playground (`play.dutifly.com`)](https://play.dutifly.com/) in your browser to test how Dutifly works across connected sample apps before installing anything. Use built-in sample data only: other visitors share this public workspace, and it resets after five minutes of inactivity.

To try drafting a multi-field form on your own daily portals on Windows or Mac, [download Dutifly](https://www.dutifly.com/en#first-task) with $20 in free trial credit and no card required, save your field rules once, and inspect your first paused draft in Execution Replay.
---

## Frequently Asked Questions

### If modern AI agents can already open websites and read tables on their own, why turn a website into a CLI?

For opening a portal, navigating menus, and summarizing a table, tools like Codex, ChatGPT Skydive, and Browser Use already work well without step-by-step guidance. The harder job is filling content into multi-field business forms. Turning a site into CLI-style actions exposes its inputs, dropdown options, and read operations as clear parameters instead of raw page widgets. Pairing those parameters with saved rules in a local workflow lets you ask for a form draft in one short sentence without re-explaining every field.

### Where do company-specific field rules come from: the CLI action or the user?

Both work together. Connecting a site in Dutifly turns its recurring read operations and form fields into structured parameters. Your team supplies company conventions once in plain language, such as using the PO number for Ref #, pulling items from a shopping cart or delivery dates from a signed bill of lading, leaving Quantity blank when units differ, and pausing before Submit. Dutifly saves those rules locally in your workflow for future runs.

### Does 'turning a website into a CLI' mean non-technical staff have to use a terminal?

No. Teammates never open a terminal or type command flags. The CLI structure sits underneath so the AI fills defined parameters rather than guessing across raw screen widgets, while staff ask for drafts in plain everyday language.

### What happens when a portal changes its form layout or adds required fields?

Portal updates or new required inputs can affect saved operations. When a website changes a form, run one test draft paused before Submit and verify the captured fields in offline Execution Replay before resuming regular runs.

---

*Originally published at [https://www.dutifly.com/en/blog/why-turning-websites-into-cli-still-matters](https://www.dutifly.com/en/blog/why-turning-websites-into-cli-still-matters).*
