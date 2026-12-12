# Workarounds: the `workaround` field and the `workarounds` command

Workarounds aren't user error; they're signals. A user who exports to Excel to filter data is telling you exactly what the product should do. Every workaround already has a user base, proven demand, and a user paying the cost of the gap every day. So every finding that has one records it, and the `workarounds` command hunts for them directly.

## 1. The `workaround` field (every command)
On any finding where users plausibly compensate for the gap, add:

```json
"workaround": {"tool": "spreadsheet", "description": "Export invoices to CSV, filter by overdue in Excel, email the list to collections.", "load_bearing": false}
```

| `tool` | Typical gap behind it |
|---|---|
| `spreadsheet` | Weak filtering, grouping, aggregation or calculated fields (search, customization); bulk edit by export, edit and re-import (bulk) |
| `automation-glue` | Zapier, Make or n8n doing triggers, schedules or rules the product lacks (recurring, presets, api) |
| `copy-paste` | No duplication, templating, linking or sync between records, modules or tools (lifecycle, adjacent) |
| `screenshot` | No shareable link, embeddable view or guest access (team) |
| `external-docs` | Context, SOPs or reference info kept in Notion, Docs or Word instead of attached to records (team, adjacent) |
| `calendar` | No due dates, reminders, escalation or time-awareness (recurring, exceptions) |
| `email-chat` | No comments, mentions, activity or attached discussion (team, notifications) |
| `manual-reporting` | No scheduled reports, summaries or dashboards non-admins can reach (customization, adjacent) |
| `shared-credentials` | No multi-user model, team workspace or limited access (team) |
| `browser-extension` | Third-party add-ons supplying bulk actions, shortcuts, extraction or UI fixes (bulk, keyboard) |
| `support-ticket` | Recurring requests for things that should be self-serve (self-serve) |
| `re-creation` | Rebuilding the same structure or content repeatedly (lifecycle, presets) |
| `script` | Custom scripts, scheduled exports or API jobs users or their IT wrote |
| `meeting` | Walk-throughs and handoffs held because the product can't carry the context (team, adjacent) |
| `admin-console` | An admin panel, server shell, CLI command or log file used for something users should see or do themselves (self-serve, surface, exceptions) |
| `backup-restore` | Restoring a backup, or taking one before a risky action, because there's no undo (undo, lifecycle) |
| `manual-repetition` | Doing the same step by hand, one record at a time, or re-editing every place a change should have reached (bulk, lifecycle) |
| `switch-device` | Moving to a desktop, another screen size or another interface (the web UI instead of the API) to finish the job (mobile, api) |
| `third-party-app` | A separate app or service that replaces a missing feature (a dead-link checker, a start page, a search add-on) (any lens) |
| `other` | Anything else; describe it |

- **`description`** is concrete: what the user does, step by step, in a line or two. Never invented usage numbers.
- **Evidence.** Code or docs that show the workaround (a help article that says "export to Excel to…", a CSV template for re-import, a Zapier app in the repo, a rake task run for customers, `mailto:` share buttons) go in `evidence`. A workaround inferred only from the gap is fine; say "likely" in the description.
- **`load_bearing: true`** when teams now depend on it so heavily that removing the need needs a **migration plan**, not just a feature ship: scheduled exports feeding other systems, scripts against the API that other processes rely on, a Zapier flow that is the real integration. Its acceptance criteria then include the migration: a parity check against the workaround's output, a transition period, and how users are moved over. Mention it in Scope.
- A workaround doesn't change the severity rules, but it's evidence for them: a costly, daily workaround with no native path supports High.

`REPORT.md` groups open findings by workaround tool ("Findings by workaround") and counts the load-bearing ones.

## 2. The `workarounds` command
It runs the core lenses with one question per feature, view and action: **what would a user need to do that this doesn't support, and what would they reach for instead?** It also hunts for evidence of workarounds already in use.

1. **Load** as for an audit (`references/audit.md` §1).
2. **Hunt for evidence first** (yourself, before fanning out):
   - Docs, help center, FAQs, changelogs and support macros in the repo: "export to", "Excel", "Google Sheets", "spreadsheet", "Zapier", "Make", "n8n", "copy and paste", "screenshot", "email us", "contact support", "workaround", "in the meantime", "for now".
   - Integration code and partner listings: a Zapier/Make app definition, webhook consumers built for one customer, public API endpoints that mirror a UI action (often added because someone scripted it).
   - Ops artifacts: rake, management or artisan tasks and SQL snippets run on behalf of customers (`support-ticket`), scheduled exports configured per customer (`script`, often load-bearing).
   - CSV import formats identical to the export format (round-trip bulk editing: `spreadsheet`).
   - Browser-extension or bookmarklet references in docs or issues.
   List each with its path. This is the **workaround evidence list**.
3. **Fan out** with the core lens files and the instruction that every finding must carry a `workaround`. Findings without a plausible workaround are left out of this command (a regular audit can still find them).
4. **Merge** with `--filtered` (`references/audit.md` §5): this command leaves out findings with no workaround, so the merge mustn't mark them "not re-found". Re-found findings keep their text and gain the workaround and evidence. Each evidenced workaround from step 2 should map to a finding; any that doesn't map is a gap the lenses missed, so add it. One evidence item may map to more than one finding.
5. **Deliver:** the evidence list (compact), then findings grouped by workaround tool in the table order above, load-bearing ones first in each group and marked. Then the draft issues for new findings, the count by severity with the number of load-bearing workarounds, and the approval prompt. Then stop.
