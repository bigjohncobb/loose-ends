# Issue format and the finding schema

## 1. The issue (what `approve` writes and REPORT.md shows)

```markdown
# LE-012 · Bulk archive for invoices

Title: Bulk archive for invoices
Priority: urgent | high | normal | low
Tracker: Bug | Feature | Support
Severity: High · Effort: low · Lens: bulk · Feature: Billing · Status: approved

## Current behavior
What actually happens now, from the user's side, then the code that makes it so.

## Expected behavior
What the user should be able to do instead.

## Context
File paths, component names and code references; reproduction steps where they apply; the similar
pattern elsewhere in the codebase, if there is one.
Evidence:
- `app/controllers/invoices_controller.rb:88`: archive acts on params[:id] only

## Scope
Which parts of the system are affected: files, modules, user flows, roles, platforms.

## What Done Looks Like
- [ ] Clear, testable acceptance criteria, one per line
```

`findings.py` renders this from the finding, so you never write the file yourself. It adds a "Decision" line (`decide`), an "In the issue tracker" list in Context (`tracker link`) and a "## Product decisions" section before "What Done Looks Like" (`question`, `answer`) when the finding has them. Those fields (`decision`, `tracker_refs`, `questions`) are set only through those commands, never in an agent's findings file.

## 2. The finding schema (what agents return and `findings.py merge` takes)

```json
{
  "key": "billing:bulk:archive-invoices",
  "title": "Bulk archive for invoices",
  "feature": "billing",
  "lens": "bulk",
  "severity": "high",
  "effort": "low",
  "tracker": "Feature",
  "current": "…",
  "expected": "…",
  "context": "…",
  "scope": "…",
  "done": ["…", "…"],
  "evidence": [
    {"file": "app/controllers/invoices_controller.rb:88", "note": "archive acts on params[:id] only"},
    {"ui": "/invoices at 1280px", "note": "no row selection"}
  ],
  "root_cause": "never-considered",
  "change_type": ["ui", "api"],
  "verified": true,
  "instances": [],
  "interpretations": "",
  "category": "bulk-scale",
  "risk": "data-loss",
  "workaround": {"tool": "spreadsheet", "description": "Export, filter in Excel, archive one by one.", "load_bearing": false},
  "confirmed_in_ui": false,
  "confidence": "high"
}
```

| Field | Rule |
|---|---|
| `key` | `<area-slug>:<lens>:<capability-slug>`, lowercase kebab-case. **Reuse an existing key** (from `findings.py keys`) for the same gap. A new key means a new ID. Name the capability, not the wording: `archive-invoices`, not `cannot-archive-many-invoices-at-once` |
| `feature` | Optional: the area slug, the key's first part. The script always sets it from the key; the report shows the area's name from `inventory.md` |
| `lens` | One of: bulk, recurring, team, lifecycle, import-export, undo, api, exceptions, presets, history, self-serve, mobile, keyboard, search, notifications, customization, scale, surface, adjacent, serendipity. It must match the key's middle part |
| `root_cause` | Required. `intentional-scope` (a product decision; usually means drop it, or file it as Low with the reading stated), `admin-only` (exists, but only operators can see or do it), `tech-debt` (built partially or the old way), `never-considered`, `complexity-underestimated` (attempted but stopped short), `unknown` |
| `change_type` | Required, a list of one or more of `ui`, `api`, `computation`, `permissions`, `architecture`. What the fix needs: a UI change, an API addition, a new computation or aggregation, a permission system change, or a fundamental architectural addition |
| `verified` | Default `true`. `false` when the code couldn't confirm the capability is absent rather than just hard to find (e.g. it might come from a service or config you can't see). The report and issue mark it UNVERIFIED |
| `instances` | Optional list. When one root cause explains many gaps, file one finding and list each place here |
| `interpretations` | Optional. When the gap has more than one valid reading (intentional simplification, power user gap, missing feature, technical constraint), give the other readings here instead of silently picking the most alarming one |
| `category` | Set it when the command you're running has categories, on every finding it reports, whatever the finding's lens: `power` (`references/power.md` §1), `surface` (`references/lenses/surface.md`), `collab` (`references/lenses/team.md`), `serendipity` (dimensions in `references/lenses/serendipity.md`). Leave it out in a regular audit. Each finding keeps one category per command, so a finding re-found by `power` and by `surface` appears in both report sections |
| `risk` | Optional: `data-loss` or `security` when the gap can lose user data (hard delete, silent overwrite) or expose it (a credential users can't revoke). `plan` puts these first whatever their effort. It doesn't change the severity rules |
| `workaround` | Optional, encouraged: `{tool, description, load_bearing}`. What users reach for instead today; tools and rules in `references/workarounds.md` §1 |
| `severity` / `effort` / `tracker` | Per `references/severity.md` |
| `done` | A list of 2–6 testable criteria |
| `evidence` | At least one entry; `file` entries as `path:line` |
| `confidence` | `high` when you read code that proves it; `medium` when it's inferred from absence after searching; `low` means don't submit it, investigate more or drop it |

## 3. Writing rules
- **Title:** under ~70 characters. Name the capability and the thing: "Bulk archive for invoices", "Restore deleted projects", "Webhook on ticket status change". Not "Users can't…" or "Missing…".
- **Current behavior:** the user's experience first ("To archive 30 invoices, a user opens each one and clicks Archive, 30 times"), then the code fact ("`archive` takes a single `id`; the list view has no selection"). Plain and specific.
- **Expected behavior:** what the user can do, not how to build it. Mention an implementation approach only in Context, and only when the codebase already has a pattern to copy.
- **Context:** paths with lines; the similar pattern elsewhere ("tickets already do this: `TicketsBulkController`"); reproduction steps for Bug and Support. When a help article promises the capability, quote and cite it.
- **Scope:** the affected files and modules, the user flows, the roles, the platforms (web, mobile, API), and whether a migration is likely.
- **What Done Looks Like:** each criterion is observable and testable: "Selecting 2+ invoices on /invoices shows an Archive action that archives all selected"; "Archiving 500 invoices completes without a timeout (background job, progress shown)"; "Each archived invoice records who archived it and when". Cover the edge cases: permissions (a user can only bulk-act on records they could act on singly), partial failure (report which failed and why), the empty or limit case, and audit or undo where it applies. No "works well" or "is intuitive".
- **Never invent** numbers, customer names, quotes or usage data. "Likely" is fine for an inference, with its basis ("support docs describe monthly reconciliation of 100+ invoices").
- **Pronouns:** for users and roles, say "the user", "the admin", "they".
