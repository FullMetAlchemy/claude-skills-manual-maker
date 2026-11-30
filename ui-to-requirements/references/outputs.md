# Output formats

Follow the user's house template when they have one. Otherwise use these, which match the business-analyst skill's FRD structure and IDs.

## FRD (editable document)
1. **Document control**: version, date, author, status ("Reverse-engineered draft: requires validation")
2. **Introduction**: purpose (as-built / teardown / prototype), system name and version or date observed, sources (screenshots, recording, walkthrough on <date> as <roles>)
3. **Evidence key**: O / I / U definitions, and the headline counts
4. **Coverage and limitations**: screens and roles covered; what could not be seen and why
5. **User roles and permissions**: role × action table, each cell labelled O/I/U
6. **Process / flow overview**: journeys reconstructed from the screens, with SCR references
7. **Functional requirements** by module or flow:

   | ID | Requirement | Evidence | Source | Notes / question ref |
   |---|---|---|---|---|
   | FR-TKT-001 | The system shall allow a customer to log a ticket with Name, Email, Category, Description and an optional attachment. | O | SCR-003 | |
   | FR-TKT-002 | The system shall reject attachments above 5 MB with the message "File exceeds 5 MB limit". | O | SCR-003b | |
   | FR-TKT-003 | Agents shall not be able to delete tickets. | I: delete action visible to Admin (SCR-012) but not Agent (SCR-007) | SCR-007, SCR-012 | Q-04 |

8. **Business rules** (`BR-`): calculations, formats, thresholds, with labels
9. **Data elements**: entity, field, type/format, required, values, evidence
10. **Non-functional requirements**: mostly U with questions; O for anything measured live
11. **Integrations and notifications**: usually U
12. **Observations and possible defects** (as-built) / **Relevance to us** (teardown) / **Proposed additions** (prototype)
13. **Open questions**: ID, question, related requirement IDs, who can answer, impact if unanswered

## Spreadsheet tabs
- **Screen Inventory**: SCR ID · Screen name · State · Role seen as · How reached / URL path · Purpose · Fields (label, type, required, hint/default, options) · Actions · Messages (verbatim) · Image file / timestamp · Notes
- **Requirements**: ID · Module · Requirement · Type (FR/BR/NFR) · Evidence (O/I/U) · Reasoning (for I) · Source SCR IDs · Question ID · Priority (blank unless the user supplies it: priority isn't observable)
- **User Stories & AC**: Story ID · Epic/flow · Role · Story (As a … I want … so that …) · AC ID · Given · When · Then · AC evidence (O/I/U) · Source SCR IDs · Linked FR IDs
- **Data Elements** (as-built and prototype): Entity · Field · Type/format · Required · Allowed values · Example (marked as sample) · Evidence · Source
- **Open Questions**: Q ID · Question · Related IDs · Ask whom · Impact if unanswered · Answer · Status

## User stories and acceptance criteria
- One story per meaningful user goal in a flow, not one per screen.
- "So that" clauses state the user's benefit; when the benefit isn't evident from the screens, label it I.
- Acceptance criteria cover the happy path plus each unhappy path you actually saw (validation messages, empty states, permission differences). Unhappy paths you didn't see go in as U criteria with a question, not as invented Then clauses.
- Quote displayed messages exactly in Then clauses; don't paraphrase what the user will see.

## Priority
Priority (Must/Should/Could) can't be observed from screens. Leave it blank or mark it "To be set by product owner", unless the user provides it.
