---
name: "ui-to-requirements"
description: Reverse-engineer requirements from what an application shows on screen - turning screenshots, a live walkthrough of the app, a screen recording, or a PDF/deck of screens into a screen inventory, an FRD, and user stories with acceptance criteria, with every requirement labelled Observed, Inferred or Unknown. Use this skill whenever someone wants to document an existing or vendor system that has no spec (as-built), tear down a competitor's product into requirements, turn mockups or a prototype into a spec, or says things like "write the FRD from these screenshots", "document what this app does", "reverse engineer this system", "turn these screens into user stories", even if they never say "reverse engineer".
---

# UI to Requirements

Screens show the surface of a system: fields, labels, buttons, lists, messages, navigation. They do not show most of what an FRD has to say: validation rules, permissions, calculations, status logic, notifications, integrations, audit, performance. A reverse-engineered spec is only trustworthy if the reader can tell which statements were **seen**, which were **deduced**, and which are **still unknown**. That separation is the core of this skill. A confident FRD that quietly fills the invisible parts with plausible guesses is worse than a short one, because people will build, buy or sign against it.

## Step 1: Establish purpose and outputs

Ask (in one message, skipping anything already clear):
1. **Purpose**, which changes how you write requirements (details in `references/use-cases.md`):
   - *As-built*: document what an existing or vendor system does today, defects included
   - *Competitor teardown*: capture capabilities as neutral requirements for your own product
   - *Prototype to spec*: turn mockups or a prototype into a buildable FRD
2. **Outputs wanted this time**: any of: Screen Inventory · FRD · User stories with acceptance criteria · Open-questions list. If the user isn't available, produce all four and say so.
3. **Delivery model** if stories are wanted (plan-driven FRD, agile stories, or both), and any **house FRD template** to follow.
4. **Roles**: which user roles exist, and which ones the screens cover.

## Step 2: Collect the screens

Read `references/capture.md` for the input type you have:
- **Uploaded screenshots**: read every image; order them into the user's journey.
- **Screen recording, PDF or slide deck**: run `scripts/extract_screens.py <file> <out_dir>` to get numbered screens (`SCR-001.png` …) and contact sheets, then read them.
- **Live walkthrough**: browse the app yourself in the browser, read-only. The user signs in; you never type their credentials, and you never submit, delete, send or pay on a real system.

Give every distinct screen or state a stable ID (`SCR-001`) and keep it from start to finish: every requirement and story will cite it.

## Step 3: Build the Screen Inventory first

Before writing any requirement, inventory what is actually there. For each screen: name, purpose, how you reach it, role it was seen as, every field (label exactly as shown, type, required marker, placeholder or format hint, default, options), every action (buttons, links, menus), tables (columns, sort, filter, paging), messages (errors, confirmations, empty states, exactly as written), and states shown (empty, loaded, error, disabled).

This step is tedious but it is what makes the rest checkable. Requirements written straight from a glance at the screens miss fields and invent ones that aren't there. Then link screens into **flows** (which action leads to which screen) and note the **entities** and **statuses** the screens reveal (e.g. Ticket: Open → In Progress → Closed).

## Step 4: Derive requirements with evidence labels

Read `references/evidence.md` before this step. Every requirement, business rule and acceptance criterion gets one label and a source:

| Label | Meaning | Example |
|---|---|---|
| **O · Observed** | Directly visible on a screen | "Ticket form has a mandatory *Category* dropdown (SCR-004)" |
| **I · Inferred** | Reasonable deduction from what's visible; state the reasoning | "Agents probably cannot delete tickets: no delete action in agent view (SCR-007) but present in admin view (SCR-012)" |
| **U · Unknown** | Necessary for the spec but not determinable from screens | "What happens when SLA breaches: notification recipients unknown" |

Inferred and Unknown items each become a question on the open-questions list, with who could confirm it (product owner, vendor, developer, a test). Don't upgrade an inference to Observed because it seems obvious; obvious inferences are the ones nobody checks.

Cover the invisible areas explicitly rather than skipping them: permissions, validation, calculations, notifications, integrations, audit trail, data retention, NFRs. Mostly they will be Unknown, and saying so is the deliverable.

## Step 5: Write the outputs

Formats are in `references/outputs.md`. They follow the business-analyst skill's FRD structure and ID scheme (`FR-`, `BR-`, `NFR-`, `US-`), so the result can go straight into requirements review, gap analysis or change control.

- **FRD**: editable document. Each requirement carries its evidence label and screen references.
- **Screen Inventory, user stories and acceptance criteria, open questions**: editable spreadsheet, cross-referenced by ID. Stories in "As a … I want … so that …" form; acceptance criteria in Given/When/Then, each criterion labelled O/I/U. Messages the app actually displays are quoted exactly in Then clauses.

## Step 6: Check, then hand over

Before delivering, check:
- Every requirement and acceptance criterion has a label and at least one SCR reference.
- No field, button or message appears in the spec that you cannot point to on a screen, unless it is labelled I or U.
- Counts match across the FRD, the sheet and your reply.
- Screens you could not reach (permissions, roles not covered, states not shown) are listed as coverage gaps.

In your reply give: screens covered and coverage gaps; requirement counts by label (e.g. "64 requirements: 41 Observed, 15 Inferred, 8 Unknown"); the five or so questions that most affect the spec; and anything noteworthy (defects or inconsistencies seen, for as-built work).
