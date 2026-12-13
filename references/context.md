# `init`: the project context (CONTEXT.md)

The context file decides what counts as a gap. A missing bulk action is a High finding in an ops tool where users process hundreds of records a day, and noise in a tool where users touch three records a month. Write it once, and update it when the user dismisses whole classes of findings.

## 1. Infer first
Before asking anything, read:
- the README, the docs folder, any help center or marketing copy in the repo, and the changelog;
- the auth and permission model: role enums, policy or ability classes, admin namespaces, `is_admin` / `role` columns, RBAC tables;
- the platforms: a responsive CSS framework, a native app folder (`ios/`, `android/`, React Native, Flutter), a PWA manifest, an `api/` namespace, a webhooks module, public API docs (OpenAPI);
- the scale hints: pagination sizes, seed data, background job setup, plan or tier checks (`plan.allows?`, feature flags).

Draft every section from that. Mark what you inferred `(inferred)` so the user can correct it quickly.

## 2. Ask one compact round
Ask only what you can't infer, at most 9 questions, multiple-choice where it helps. These matter most, in order:
1. **Who uses it, and at what volume?** Roles, and roughly how many records a typical user handles per day or week. Volume drives the bulk, presets and recurring lenses.
2. **Platforms in scope:** desktop web, mobile web, native apps, API consumers. Out-of-scope platforms become non-goals.
3. **Non-goals:** things the product deliberately doesn't do, such as single-user only, no public API, no self-serve billing, or admin-gated by policy (e.g. a compliance rule that only admins delete records).
4. **Is there an integration story?** Public API, webhooks, Zapier/Make, or none planned.
5. **Who are the admins, and is admin dependency a deliberate control or an accident?**
6. **Known gaps already on the roadmap**, so they're recorded as known rather than "discovered".
7. **Power users:** who the heaviest users are, what they do all day, and roughly at what volume. This drives `power` and the keyboard, search, customization and scale lenses.
8. **The issue tracker:** where users file requests (a GitHub repository, or Jira, Linear… with an export), so audits can link findings to them. Infer it from the git remote; ask only if there's none or it's ambiguous.
9. **Severity overrides:** anything the user considers more severe than the defaults (e.g. "any missing export is High; our customers are audited").

## 3. Write `loose-ends/CONTEXT.md`

```markdown
# CONTEXT: <product>
## Product
- What it does, in one paragraph:
- Stack (framework, front end, API style, job runner):
- Main entities / features (one line; the full list is in inventory.md):
## Users
- Roles and what each does:
- Typical volume (records per user per day/week):
- Who administers it, and why some tasks are admin-only:
## Platforms in scope
- Desktop web: yes/no · Mobile web: yes/no · Native apps: yes/no · Public API: yes/no · Webhooks: yes/no
## Non-goals (never raise these)
- <e.g. "No native mobile app; mobile web is view-only by design">
- <e.g. "Deleting a closed invoice is admin-only for audit reasons">
## Accepted conventions
- <e.g. "Exports go through the reporting module, not per page">
## Issue tracker
- <e.g. "GitHub: owner/repo" or "Jira project APP; export to loose-ends/jira.json"> · or "none"
## Known gaps (already planned)
- <gap> · <ticket or quarter, if known>
## Power users
- Who they are (role), what they do most, daily volume:
- What they've learned that beginners haven't (shortcuts, API, imports):
- Workarounds they're known to use (spreadsheets, scripts, browser bookmarks):
## Severity overrides
- <e.g. "Missing export on any financial record: High">
## Lenses
- Skip: <lenses irrelevant to this product, e.g. mobile, team>
- Emphasis: <lenses that matter most>
```

Leave unknowns as `TBD` rather than guessing. Non-goals are written in the user's words.

## 4. Keep it current
- When the user dismisses a finding because of a product decision, offer to add a non-goal line.
- `decide` adds the answers to its class questions here: non-goals, accepted conventions, severity overrides and lens emphasis, in the user's words.
- When an audit relied on an inferred assumption that turned out wrong, fix the line.
- Known gaps the audit rediscovers are still recorded, as Low with the note "known, planned", unless the user would rather skip them. Ask once and record the answer under Known gaps.
