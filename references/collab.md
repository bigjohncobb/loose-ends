# `collab`: the collaboration boundary audit

The point of view: every place a user is forced to **leave the product to involve another person**, by sharing a screenshot, exporting a CSV, copying a link into Slack or describing a screen in an email. Each exit is mapped as a native collaboration opportunity the product doesn't support yet. The question for every feature, view and entity: what happens when more than one person needs to be involved? If the answer is "they work around it", that workaround is the finding.

`collab` runs the `team` lens (`references/lenses/team.md`, read in full) on every area, with its 7 categories, plus the collaboration-relevant parts of `history` and `notifications`. It uses the same findings file, IDs, approval and `fix`. Skip it, and say so, when CONTEXT.md says the product is single-user by design.

## 1. Scope statement
State in the reply and at the top of `COLLAB.md`:

```
Audit scope:       <areas and entities examined>
Who collaborates:  <roles that work together, external parties (clients, contractors, approvers), from CONTEXT.md>
Assumptions:       <anything inferred rather than confirmed>
Out of scope:      <deliberately private data, single-user areas, non-goals>
```

## 2. The collaboration boundary map (before findings)
For each key entity or view, one row:

| Entity / view | Share (live / snapshot / none) | Guest access | Comments / mentions | Assign / delegate | Approval step | Permission granularity | Concurrent edits | Presence | Activity feed | Exit users take today |
|---|---|---|---|---|---|---|---|---|---|---|

The last column is the point: the concrete exit (screenshot to email, CSV to Slack, shared login, meeting walk-through). Infer it from what's missing plus any evidence in docs, support content or code (`mailto:` links, copy-link buttons, PDF exports labeled "for sharing"). Mark inferred exits as inferred.

Also state once whether the **data model** supports shared ownership (membership or organization tables, team-scoped queries) or assumes one owner per resource. If it's single-owner, most findings share that root cause: file it **once** as an `access-model` finding with `change_type: architecture` and the dependent findings referencing it.

## 3. Findings
Every finding gets `lens: team`, a `category` from the team lens and a `workaround` (`references/issue-format.md`): the exit users take today. Typical tools: `screenshot`, `email-chat`, `spreadsheet`, `shared-credentials`, `meeting`.

Checklist for each one:
- [ ] More than one person really needs to be involved in this entity or flow (roles in CONTEXT.md).
- [ ] The exit is observable or strongly evidenced; otherwise `verified: false`.
- [ ] Not deliberately private or single-user.
- [ ] Effort honest: a feature addition vs. a structural refactor.

**Merge** with `--lenses team` (`references/audit.md` §5). Collaboration gaps already filed under `history`, `notifications` or `adjacent` keep their keys and text and gain the collab category.

## 4. Write `loose-ends/COLLAB.md` and deliver
The file holds the date and commit, the scope statement, the data model verdict, the boundary map, and a pointer to REPORT.md's "Collaboration exits by category" section. Overwrite it on a re-run, with one line comparing it with the last map.

In the reply: the scope statement, the data model verdict, the boundary map (compact), findings grouped by category in this order: sharing, conversation, assignment, approvals, access model, concurrency, activity. Order by how often the exit happens within each. Then the draft issues for new findings, the count by severity, and the approval prompt. Then stop.
