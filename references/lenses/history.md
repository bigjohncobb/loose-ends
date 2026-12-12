# Lens: history (current state vs. historical visibility)

**The question:** the user can see the current state. Can they see the history, audit trail, changelog or trend over time?

## Probes (per entity)
1. **Record history:** for a record, can the user see who changed what, when, and from what to what? Is it shown in the UI or only in the database?
2. **Status history:** when did it enter each status, and how long did it stay (cycle time, SLA)?
3. **Deleted and archived:** is there a record of what was deleted and by whom?
4. **Trend:** can users see how a number changed over time (counts, totals, rates), or only today's value? Are snapshots kept, or are aggregates computed from current state only, so the past can't be reconstructed?
5. **Activity feed:** per record, per project, per user.
6. **Access and security history:** logins, permission changes, API key use, data exports. Needed in regulated domains (CONTEXT.md).
7. **Retention:** how long is history kept, can it be exported, and is it immutable?

## Signals it exists
- Libraries: `paper_trail`, `audited`, `logidze`, `django-simple-history`, `django-auditlog`, `django-reversion`, `owen-it/laravel-auditing`, `spatie/laravel-activitylog`, `Envers`, Prisma or TypeORM audit middleware, DB triggers into `*_history`/`*_audit` tables.
- Models: `versions`, `audits`, `activities`, `events`, `status_changes`, `*_history`, `changelog`, `snapshots`, `metrics_daily`.
- The UI: "History", "Activity", "Timeline", "Changes", "Audit log" tabs; charts with a date axis.

```bash
grep -rniE "paper_trail|audited|logidze|simple_history|auditlog|reversion|activitylog|envers|versions|audit|activit|history|timeline|changelog|snapshot|status_change|event_log" --include=* <src dirs> | head -100
```

Check whether history that *exists* is **visible**: a `versions` table nobody can see in the UI is a common half-built state.

## Typical gaps
- An audit library is installed and recording, but there's no UI to view it.
- History is tracked for some entities but not for the ones that matter (money, permissions, statuses).
- No status timestamps, so cycle time and SLA reporting is impossible.
- Dashboards show current totals only, with no trend and no snapshots, so last month can't be reproduced.
- No record of deletions or of who exported data.
- History records "updated" without the field-level diff.

## Don't flag
- Trend charts for entities nobody reports on.
- Field-level history on trivial preference records.

## Severity hints
High when disputes, billing, compliance or security depend on "who changed this?" and nothing records it, or the regulated domain in CONTEXT.md requires it (consider Blocker for missing security audit logs in a regulated product). Medium when history is recorded but not visible, or trends need manual snapshots in spreadsheets. Low for activity-feed polish.
