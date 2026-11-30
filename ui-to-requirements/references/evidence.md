# Evidence: what screens can and cannot tell you

## Usually Observed (O)
- Screens, navigation structure, menu items, page titles
- Field labels, input types (text, dropdown, date picker, checkbox, file upload), visible options in lists
- Required markers (asterisk, "required" text), placeholder and helper text, character counters, visible defaults
- Buttons and links present or disabled, for the role shown
- Table columns, visible sort/filter/search/export controls, paging
- Messages actually displayed: validation errors, confirmations, warnings, empty states (quote them exactly)
- Statuses, badges and labels shown on records
- Displayed values and totals (check the arithmetic if numbers are shown together)

## Usually Inferred (I): state the reasoning every time
| Signal on screen | Possible inference | Confidence note |
|---|---|---|
| Format hint "DD/MM/YYYY", masked input, max-length counter | Field validation rule | Rule exists client-side; server-side unknown |
| Action present for one role, absent for another | Role-based permission | UI hiding is not proof of enforcement |
| Status badges seen across records | A status lifecycle | Transitions and who triggers them usually Unknown |
| Total equals sum of displayed lines (+ tax at a fixed %) | Calculation rule | Confirm rounding, exemptions |
| Read-only field filled on creation (e.g. reference "TKT-2026-00041") | System-generated ID with a format | Sequence and reset rules Unknown |
| "Last updated by … at …" | Some audit capture | Full audit trail Unknown |
| Bell icon, "email sent" toast | Notifications exist | Recipients, triggers, templates Unknown |
| Logos of payment providers, "Sign in with Google" | Integrations | Direction, data and failure handling Unknown |

Rule of thumb: if two analysts looking at the same screen could reasonably disagree, it's Inferred, not Observed.

## Almost always Unknown (U): list them anyway
- Server-side validation and business rules beyond what messages reveal
- Permission enforcement (as opposed to UI hiding)
- Status transition rules, triggers, timers, SLAs, escalations
- Notifications: triggers, channels, recipients, content
- Integrations and data exchange
- Audit trail depth, data retention and deletion
- NFRs: performance, availability, security controls, capacity, accessibility conformance (unless measured live)
- Reports' underlying definitions (what a KPI counts)
- Error handling for failures you didn't see

Write each as a requirement placeholder with label U and a question ("FR-NOT-012 [U] The system shall notify … on SLA breach. Trigger, recipients and channel to be confirmed: vendor"). Don't silently omit them; an FRD that is quiet about notifications reads as "there are none".

## Observable NFR hints (when browsing live)
HTTPS or not, rough page load times, behaviour at mobile width, visible accessibility problems (missing labels, low contrast, keyboard traps), session timeout prompts, language/locale options. Label these O with the date observed, because they can change.

## Defects and inconsistencies
For as-built work, record what you see even when it looks wrong (a label typo, a total that doesn't add up, inconsistent date formats, an error message that contradicts the hint). Note them in a separate "Observations and possible defects" list, not as requirements, so the as-built spec stays a truthful description while the issues stay visible.
