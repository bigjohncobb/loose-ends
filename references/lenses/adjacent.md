# Lens: adjacent (the product's slice vs. the user's whole workflow)

**The question:** for each feature, what did the user just do before this, and what will they do immediately after? Every answer that involves another tool, a manual step or a context switch is a candidate. The finding is the step immediately upstream or downstream where extending the product is **low-effort, high-value and naturally expected** by a user already in its mental model.

This isn't about building random features. Only extend to the **adjacent** step: one hop from existing functionality, using data the product already has. "After approving an expense, the approver emails finance" is adjacent. "Add a full accounting module" isn't.

## Method
For each feature in the inventory, write one line of its workflow: **before → in the product → after**, with any **mid-flow** switches. Infer it from:
- the data shape: what the product expects to arrive already prepared (import formats, required fields users must look up elsewhere);
- the outputs: exports, PDFs, emails, "copy" buttons, which show where work goes next;
- the docs and help content: "first, gather…", "then send…", "you'll need…", "export and…", setup guides, CSV templates;
- end states: what a record's final status is, and what nothing in the product does next;
- CONTEXT.md's roles: whom the output is for.

Mark a step as **evidenced** (the code or docs show it) or **inferred** (domain knowledge). Inferred steps can become findings only with `verified: false` and the reasoning in `interpretations`.

## Probes (patterns)
1. **Upstream data preparation:** users gather, clean or format data elsewhere (spreadsheets as staging, conversions) before import or entry.
2. **Downstream distribution:** the output is exported, reformatted, pasted into a report, emailed or uploaded somewhere else. The last mile happens outside.
3. **Reference material:** users keep another tab open to look up values (rates, codes, customer details, policies) that inform decisions in the product.
4. **Manual triggering:** users start recurring things by hand on a schedule; the user is the cron job (also `recurring`: reuse the key).
5. **Parallel tracking:** users keep a spreadsheet, Notion page or PM board mirroring the product's status because its reporting or tracking falls short.
6. **Pre-flight checklists:** validation, review or approval done in a separate doc before acting in the product.
7. **Post-action follow-up:** after an action users notify someone, update a record elsewhere, log what happened or kick off a next step; the product doesn't close the loop.
8. **Handoffs between people:** work passed on by email, chat or a meeting (also `team`; reuse the key).
9. **Intake and requests:** the work the product processes is requested in email, a form tool or chat; the product picks up mid-workflow instead of owning the start.
10. **Result communication:** results reformatted into slides or emails for stakeholders instead of a shareable native summary.
11. **Onboarding and setup:** configuration, migration or team setup relies on external docs, spreadsheet templates or support.
12. **Successive workflows:** after completing X, users typically do Y next, and Y is unsupported; completion is treated as the end when it's the start.
13. **Integration gaps:** the tools immediately adjacent in the user's stack (from docs, CONTEXT.md, existing partial integrations) aren't connected, so users bridge systems by hand (also `api`).

## Signals
- Docs and help: "before you", "you'll need", "first", "then", "export", "send to", "template", "checklist", "copy", "paste", onboarding and migration guides, downloadable CSV templates.
- Code: `mailto:` links, "copy to clipboard" buttons, PDF or CSV generators at the end of flows, terminal statuses with no follow-up hooks, integration stubs or half-built connectors, `external_id`/`*_ref` fields (data from another system typed in by hand), free-text fields holding structured references.

```bash
grep -rniE "mailto:|clipboard|copy link|export|download|template|checklist|external_id|_ref\b|integration|connector|oauth|webhook|status.*(complete|done|closed|final)" --include=* <src dirs> | head -100
grep -rniE "before you|you('ll| will) need|first,|then (send|export|email|upload)|copy (and|&) paste|spreadsheet|template" <docs dirs> | head -60
```

## Run on its own (`adjacent`)
Lead the reply with the **workflow map**: one row per feature (feature · before · mid-flow switches · after · evidenced or inferred), then the findings. The map is often the most useful output: it's where product managers see the boundaries.

## Don't flag
- Steps two or more hops away, or ones needing data the product doesn't have.
- Adjacent steps that belong to a dedicated tool users are happy with (CONTEXT.md, or an existing integration that covers it).
- Anything CONTEXT.md lists as a non-goal or a partner product's job.

## Severity hints
High when the adjacent step is done for every use of a core feature and is error-prone (re-keying data between systems, manual follow-ups that get missed). Medium for a frequent but safe manual bridge. Low for occasional steps. Fill `workaround` on every finding: an adjacent gap is defined by what users do instead.
