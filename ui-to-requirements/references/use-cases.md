# Adjusting for the purpose

## As-built specification (existing or vendor system)
Goal: a faithful description of what the system does today, for a rebuild, migration, UAT baseline, vendor handover or audit.
- Describe, don't improve. Requirements state current behaviour, even awkward or defective behaviour; list the issues separately as observations or possible defects.
- Capture every role's view where possible. Permission differences are among the most valuable and most often missed facts.
- Capture data elements fully (fields, formats, codes, lists of values), because migration depends on them. A data dictionary tab is usually worth the effort.
- State the version or date of the system observed.

## Competitor teardown
Goal: understand a rival's capabilities to inform your own requirements.
- Write capabilities in **neutral, functional terms** ("Users can schedule a report to be emailed weekly"), not the competitor's wording, branding, screen designs or proprietary names. You're documenting what it does, not copying how it's presented or reproducing its content.
- Only use what the user can legitimately access (public pages, trial accounts, demos, their own subscription). Don't attempt to get around paywalls, logins or technical protections.
- Add a "Relevance to us" note per capability group (must match / differentiate / ignore) when the user's own product context is known. Feed the result into the gap-analysis skill for a formal comparison.
- Expect more Unknowns than as-built work: the backend of someone else's product is invisible.

## Prototype to spec (mockups, Figma, Lovable or similar)
Goal: a buildable FRD from a design that shows intent.
- The prototype is the intent; mock data is not a rule. Sample values ("John Doe", "₦25,000") are examples, not requirements.
- Prototypes skip unhappy paths. For each flow, list the missing states (validation errors, empty lists, loading, failures, permissions) as **proposed** requirements, clearly marked as proposals for the product owner to accept, or as Unknowns.
- Clickable prototypes often fake navigation; confirm which interactions are real design decisions.
- Push hardest on the invisible areas (rules, roles, notifications, integrations, NFRs); a prototype-derived FRD is most dangerous when it looks complete.
