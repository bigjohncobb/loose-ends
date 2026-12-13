# Loose ends report

_Rendered by `findings.py` from `findings.json`; edits here are overwritten. Use `/loose-ends approve|dismiss|fix` instead._

Last audit: #6 on 2026-12-13, all features; lenses: serendipity, commit `33a9c58`.

## Summary

| Severity | Open | Draft | Approved |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| High | 2 | 0 | 2 |
| Medium | 12 | 0 | 12 |
| Low | 0 | 0 | 0 |
| **Total** | **14** | **0** | **14** |

Deferred: 38. Closed: 1 done, 0 resolved, 8 dismissed.

## Since the previous audit

- New: 3
- Reopened (regressions): 0
- Still open: 0
- Not re-found, to check: 0
- Suppressed because dismissed earlier: 0

## Fix plan

1 of 15 closed; next: LE-008 · Trash and restore for deleted bookmarks. See `PLAN.md`.

## Quick wins

Blocker, High or Medium impact with low effort.

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-001 | Search filter for bookmarks with missing or failed snapshots | Archiving and assets | search | low | approved |
| LE-002 | Failure reason for HTML, PDF and Internet Archive snapshots | Archiving and assets | exceptions | low | approved |
| LE-009 | Dead-link handling in Refresh from website | Bookmarks | exceptions | low | approved |
| LE-015 | Per-bookmark error report after import | Import, export and API | import-export | low | approved |
| LE-021 | Bulk bookmark actions in the REST API | Import, export and API | api | low | approved |
| LE-022 | API endpoints for snapshot, metadata refresh and profile settings | Import, export and API | api | low | approved |
| LE-028 | Bundle-filtered feeds that work in feed readers | Sharing and feeds | api | low | approved |
| LE-029 | Shared feeds that surface newly shared older bookmarks | Sharing and feeds | notifications | low | approved |
| LE-037 | Update bundles and auto-tag rules on tag rename, merge or delete | Tags | lifecycle | low | approved |
| LE-038 | Bulk delete and "delete all unused" for tags in the UI | Tags | bulk | low | approved |
| LE-040 | Tag rename, merge, counts and auto-tag rules in the REST API | Tags | api | low | approved |
| LE-052 | Show when background tasks are disabled on the instance | Platform | surface | low | approved |

## Findings by severity

### Blocker (0)

None.

### High (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-008 | Trash and restore for deleted bookmarks | Bookmarks | undo | medium | approved |
| LE-014 | Preview and undo for bookmark imports | Import, export and API | undo | medium | approved |

### Medium (12)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-001 | Search filter for bookmarks with missing or failed snapshots | Archiving and assets | search | low | approved |
| LE-002 | Failure reason for HTML, PDF and Internet Archive snapshots | Archiving and assets | exceptions | low | approved |
| LE-009 | Dead-link handling in Refresh from website | Bookmarks | exceptions | low | approved |
| LE-015 | Per-bookmark error report after import | Import, export and API | import-export | low | approved |
| LE-021 | Bulk bookmark actions in the REST API | Import, export and API | api | low | approved |
| LE-022 | API endpoints for snapshot, metadata refresh and profile settings | Import, export and API | api | low | approved |
| LE-028 | Bundle-filtered feeds that work in feed readers | Sharing and feeds | api | low | approved |
| LE-029 | Shared feeds that surface newly shared older bookmarks | Sharing and feeds | notifications | low | approved |
| LE-037 | Update bundles and auto-tag rules on tag rename, merge or delete | Tags | lifecycle | low | approved |
| LE-038 | Bulk delete and "delete all unused" for tags in the UI | Tags | bulk | low | approved |
| LE-040 | Tag rename, merge, counts and auto-tag rules in the REST API | Tags | api | low | approved |
| LE-052 | Show when background tasks are disabled on the instance | Platform | surface | low | approved |

### Low (0)

None.

## Findings by workaround

What users reach for today instead. Each is demand that already exists.

### Email and chat threads (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-029 | Shared feeds that surface newly shared older bookmarks | Sharing and feeds | notifications | low | approved |

### Support tickets (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-015 | Per-bookmark error report after import | Import, export and API | import-export | low | approved |

### Re-entering or rebuilding from scratch (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-028 | Bundle-filtered feeds that work in feed readers | Sharing and feeds | api | low | approved |

### Custom scripts and scheduled jobs (4)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-001 | Search filter for bookmarks with missing or failed snapshots | Archiving and assets | search | low | approved |
| LE-009 | Dead-link handling in Refresh from website | Bookmarks | exceptions | low | approved |
| LE-021 | Bulk bookmark actions in the REST API | Import, export and API | api | low | approved |
| LE-040 | Tag rename, merge, counts and auto-tag rules in the REST API | Tags | api | low | approved |

### Admin panel, server shell or logs (3)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-002 | Failure reason for HTML, PDF and Internet Archive snapshots | Archiving and assets | exceptions | low | approved |
| LE-038 | Bulk delete and "delete all unused" for tags in the UI | Tags | bulk | low | approved |
| LE-052 | Show when background tasks are disabled on the instance | Platform | surface | low | approved |

### Restoring a backup (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-008 | Trash and restore for deleted bookmarks | Bookmarks | undo | medium | approved |
| LE-014 | Preview and undo for bookmark imports | Import, export and API | undo | medium | approved |

### Repeating the step by hand, one record at a time (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-037 | Update bundles and auto-tag rules on tag rename, merge or delete | Tags | lifecycle | low | approved |

### Switching device, screen size or interface (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-022 | API endpoints for snapshot, metadata refresh and profile settings | Import, export and API | api | low | approved |

## Power user findings by category

### Bulk operations and scale (3)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-008 | Trash and restore for deleted bookmarks | Bookmarks | undo | medium | approved |
| LE-009 | Dead-link handling in Refresh from website | Bookmarks | exceptions | low | approved |
| LE-038 | Bulk delete and "delete all unused" for tags in the UI | Tags | bulk | low | approved |

### Customization and configuration (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-037 | Update bundles and auto-tag rules on tag rename, merge or delete | Tags | lifecycle | low | approved |

### API and programmatic access (3)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-021 | Bulk bookmark actions in the REST API | Import, export and API | api | low | approved |
| LE-022 | API endpoints for snapshot, metadata refresh and profile settings | Import, export and API | api | low | approved |
| LE-040 | Tag rename, merge, counts and auto-tag rules in the REST API | Tags | api | low | approved |

### Import, export and data portability (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-014 | Preview and undo for bookmark imports | Import, export and API | undo | medium | approved |
| LE-015 | Per-bookmark error report after import | Import, export and API | import-export | low | approved |

### Notification and alert control (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-028 | Bundle-filtered feeds that work in feed readers | Sharing and feeds | api | low | approved |
| LE-029 | Shared feeds that surface newly shared older bookmarks | Sharing and feeds | notifications | low | approved |

### Advanced search and filtering (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-001 | Search filter for bookmarks with missing or failed snapshots | Archiving and assets | search | low | approved |

Readiness profile and capability inventory: `POWER.md`.

## UI surface findings by category

### Configuration and settings (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-052 | Show when background tasks are disabled on the instance | Platform | surface | low | approved |

### Error and validation state (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-002 | Failure reason for HTML, PDF and Internet Archive snapshots | Archiving and assets | exceptions | low | approved |
| LE-015 | Per-bookmark error report after import | Import, export and API | import-export | low | approved |

Surface gap profile and backend data inventory: `SURFACE.md`.

## Collaboration exits by category

### Activity and catch-up visibility (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-029 | Shared feeds that surface newly shared older bookmarks | Sharing and feeds | notifications | low | approved |

Collaboration boundary map: `COLLAB.md`.

## In the issue tracker

Open findings that the project's issue tracker already discusses. A request is demand; a decline is a decision already made.

| ID | Title | Status | Tracker |
|---|---|---|---|
| LE-001 | Search filter for bookmarks with missing or failed snapshots | approved | requested [#797](https://github.com/sissbruecker/linkding/issues/797) (4 +1) |
| LE-003 | Save existing and imported bookmarks to the Internet Archive | deferred | requested [#456](https://github.com/sissbruecker/linkding/issues/456) (11 +1) |
| LE-009 | Dead-link handling in Refresh from website | approved | requested [#68](https://github.com/sissbruecker/linkding/issues/68) (40 +1), related [#1219](https://github.com/sissbruecker/linkding/issues/1219) (6 +1) |
| LE-016 | Map browser bookmark folders to tags on import | deferred | requested [#69](https://github.com/sissbruecker/linkding/issues/69) (16 +1) |
| LE-021 | Bulk bookmark actions in the REST API | approved | requested [#598](https://github.com/sissbruecker/linkding/issues/598) (1 +1) |
| LE-028 | Bundle-filtered feeds that work in feed readers | approved | partly-done [#1151](https://github.com/sissbruecker/linkding/issues/1151) |
| LE-038 | Bulk delete and "delete all unused" for tags in the UI | approved | requested [#1528](https://github.com/sissbruecker/linkding/issues/1528) (1 +1) |
| LE-040 | Tag rename, merge, counts and auto-tag rules in the REST API | approved | requested [#1298](https://github.com/sissbruecker/linkding/issues/1298) (6 +1), requested [#1477](https://github.com/sissbruecker/linkding/issues/1477) (1 +1) |
| LE-041 | Apply auto-tagging rules to existing and imported bookmarks | deferred | requested [#1277](https://github.com/sissbruecker/linkding/issues/1277) |
| LE-052 | Show when background tasks are disabled on the instance | approved | related [#1249](https://github.com/sissbruecker/linkding/issues/1249) |
| LE-057 | Field and state operators in the search syntax | deferred | related [#415](https://github.com/sissbruecker/linkding/issues/415) (17 +1), related [#178](https://github.com/sissbruecker/linkding/issues/178) (1 +1) |
| LE-059 | Useful empty state for searches with no results | deferred | requested [#84](https://github.com/sissbruecker/linkding/issues/84) |
| LE-017 | Run large imports as a background job | deferred | related [#202](https://github.com/sissbruecker/linkding/issues/202) |
| LE-036 | Faithful "Create bundle from search" for boolean queries | deferred | requested [#1406](https://github.com/sissbruecker/linkding/issues/1406) |
| LE-045 | Scheduled dead-link check for bookmarks | deferred | requested [#68](https://github.com/sissbruecker/linkding/issues/68) (40 +1), requested [#1330](https://github.com/sissbruecker/linkding/issues/1330) (1 +1) |
| LE-006 | Progress of queued snapshot and favicon jobs for regular users | deferred | related [#673](https://github.com/sissbruecker/linkding/issues/673) |
| LE-011 | Keyboard shortcuts for actions on the focused bookmark | deferred | related [#1224](https://github.com/sissbruecker/linkding/issues/1224) (3 +1) |
| LE-012 | Show modified date on bookmarks | deferred | declined [#85](https://github.com/sissbruecker/linkding/issues/85) (1 +1) |
| LE-031 | Feed URL for the current search, bundle or shared view | deferred | related [#1151](https://github.com/sissbruecker/linkding/issues/1151) |
| LE-033 | Self-serve username, email and account deletion | deferred | related [#172](https://github.com/sissbruecker/linkding/issues/172) |
| LE-034 | Instance defaults for new users' profile settings | deferred | requested [#1221](https://github.com/sissbruecker/linkding/issues/1221) |
| LE-043 | Touch and keyboard reordering for bundles | deferred | related [#1104](https://github.com/sissbruecker/linkding/issues/1104) (4 +1) |
| LE-048 | Open all bookmarks in the current view or selection | deferred | requested [#926](https://github.com/sissbruecker/linkding/issues/926), related [#1207](https://github.com/sissbruecker/linkding/issues/1207) (1 +1) |
| LE-060 | Random order and a random-bookmark entry point | deferred | requested [#1061](https://github.com/sissbruecker/linkding/issues/1061) (2 +1) |
| LE-061 | Related bookmarks in the details panel | deferred | related [#982](https://github.com/sissbruecker/linkding/issues/982) |
| LE-013 | Add several URLs at once | deferred | requested [#186](https://github.com/sissbruecker/linkding/issues/186) (4 +1) |
| LE-049 | Tag suggestions when saving a bookmark | deferred | requested [#917](https://github.com/sissbruecker/linkding/issues/917) (9 +1) |
| LE-004 | Full-text search inside archived snapshots | deferred | requested [#609](https://github.com/sissbruecker/linkding/issues/609) (14 +1) |
| LE-025 | Webhooks for bookmark events | deferred | requested [#492](https://github.com/sissbruecker/linkding/issues/492) (18 +1) |

## Deferred

Decided "later": still real, re-checked by audits, revisited with `/loose-ends decide --include-deferred`.

| ID | Title | Severity | Reason |
|---|---|---|---|
| LE-003 | Save existing and imported bookmarks to the Internet Archive | medium | quick-wins batch: user chose defer all |
| LE-010 | Bulk edit on small screens | medium | real on mobile, but not now |
| LE-016 | Map browser bookmark folders to tags on import | medium | quick-wins batch: user chose defer all |
| LE-018 | Export the current search, tag or bundle | medium | quick-wins batch: user chose defer all |
| LE-024 | Read-only API tokens and last-used dates | medium | quick-wins batch: user chose defer all |
| LE-041 | Apply auto-tagging rules to existing and imported bookmarks | medium | quick-wins batch: user chose defer all |
| LE-057 | Field and state operators in the search syntax | medium | quick-wins batch: user chose defer all |
| LE-059 | Useful empty state for searches with no results | medium | quick-wins batch: user chose defer all |
| LE-017 | Run large imports as a background job | medium | larger Medium batch: user chose defer all |
| LE-019 | Complete self-service export of a user's data | medium | larger Medium batch: user chose defer all |
| LE-036 | Faithful "Create bundle from search" for boolean queries | medium | larger Medium batch: user chose defer all |
| LE-039 | Undo for tag merge and tag delete | medium | larger Medium batch: user chose defer all |
| LE-045 | Scheduled dead-link check for bookmarks | medium | larger Medium batch: user chose defer all |
| LE-056 | Priority for new bookmarks over bulk background jobs | medium | larger Medium batch: user chose defer all |
| LE-006 | Progress of queued snapshot and favicon jobs for regular users | low | Low batch: user chose defer all |
| LE-007 | Consistent bulk refresh for favicons and preview images | low | Low batch: user chose defer all |
| LE-011 | Keyboard shortcuts for actions on the focused bookmark | low | Low batch: user chose defer all |
| LE-012 | Show modified date on bookmarks | low | 2021 decline (#85) predates sort-by-modified; no new demand |
| LE-026 | Update API docs for tokens and the shared endpoint | low | Low batch: user chose defer all |
| LE-030 | Save a shared bookmark to my own collection | low | Low batch: user chose defer all |
| LE-031 | Feed URL for the current search, bundle or shared view | low | Low batch: user chose defer all |
| LE-033 | Self-serve username, email and account deletion | low | Low batch: user chose defer all |
| LE-034 | Instance defaults for new users' profile settings | low | Low batch: user chose defer all |
| LE-035 | Revisit dismissed release and migration notices | low | Low batch: user chose defer all |
| LE-042 | Date range filter for bookmark search | low | Low batch: user chose defer all |
| LE-043 | Touch and keyboard reordering for bundles | low | Low batch: user chose defer all |
| LE-048 | Open all bookmarks in the current view or selection | low | Low batch: user chose defer all |
| LE-053 | Bookmark counts for searches, filters and bundles | low | Low batch: user chose defer all |
| LE-054 | Account identity and sign-in details in Settings | low | Low batch: user chose defer all |
| LE-055 | Show the instance's upload size limit before uploading | low | Low batch: user chose defer all |
| LE-060 | Random order and a random-bookmark entry point | low | Low batch: user chose defer all |
| LE-061 | Related bookmarks in the details panel | low | Low batch: user chose defer all |
| LE-013 | Add several URLs at once | low | Low batch: user chose defer all |
| LE-044 | Hand over a departing user's bookmarks | low | Low batch: user chose defer all |
| LE-049 | Tag suggestions when saving a bookmark | low | Low batch: user chose defer all |
| LE-051 | Start-page or tile layout for a bundle of bookmarks | low | Low batch: user chose defer all |
| LE-004 | Full-text search inside archived snapshots | low | linkding stays minimal, but these are the most-wanted scope requests (#492, #609) |
| LE-025 | Webhooks for bookmark events | low | linkding stays minimal, but these are the most-wanted scope requests (#492, #609) |

## Open findings by lens

| Lens | Open |
|---|---|
| bulk | 1 |
| lifecycle | 1 |
| import-export | 1 |
| undo | 2 |
| api | 4 |
| exceptions | 2 |
| search | 1 |
| notifications | 1 |
| surface | 1 |

## Approved issues

- [LE-008 · Trash and restore for deleted bookmarks](issues/LE-008-trash-and-restore-for-deleted-bookmarks.md)
- [LE-014 · Preview and undo for bookmark imports](issues/LE-014-preview-and-undo-for-bookmark-imports.md)
- [LE-001 · Search filter for bookmarks with missing or failed snapshots](issues/LE-001-search-filter-for-bookmarks-with-missing-or-failed.md)
- [LE-002 · Failure reason for HTML, PDF and Internet Archive snapshots](issues/LE-002-failure-reason-for-html-pdf-and-internet-archive-s.md)
- [LE-009 · Dead-link handling in Refresh from website](issues/LE-009-dead-link-handling-in-refresh-from-website.md)
- [LE-015 · Per-bookmark error report after import](issues/LE-015-per-bookmark-error-report-after-import.md)
- [LE-021 · Bulk bookmark actions in the REST API](issues/LE-021-bulk-bookmark-actions-in-the-rest-api.md)
- [LE-022 · API endpoints for snapshot, metadata refresh and profile settings](issues/LE-022-api-endpoints-for-snapshot-metadata-refresh-and-pr.md)
- [LE-028 · Bundle-filtered feeds that work in feed readers](issues/LE-028-bundle-filtered-feeds-that-work-in-feed-readers.md)
- [LE-029 · Shared feeds that surface newly shared older bookmarks](issues/LE-029-shared-feeds-that-surface-newly-shared-older-bookm.md)
- [LE-037 · Update bundles and auto-tag rules on tag rename, merge or delete](issues/LE-037-update-bundles-and-auto-tag-rules-on-tag-rename-me.md)
- [LE-038 · Bulk delete and "delete all unused" for tags in the UI](issues/LE-038-bulk-delete-and-delete-all-unused-for-tags-in-the.md)
- [LE-040 · Tag rename, merge, counts and auto-tag rules in the REST API](issues/LE-040-tag-rename-merge-counts-and-auto-tag-rules-in-the.md)
- [LE-052 · Show when background tasks are disabled on the instance](issues/LE-052-show-when-background-tasks-are-disabled-on-the-ins.md)

## Closed

| ID | Title | Status | Note |
|---|---|---|---|
| LE-005 | Clean up old snapshots and see archive storage use | dismissed | declined by the owner in #1127: deleting assets in the admin UI is good enough |
| LE-020 | Import from other services' native formats | dismissed | linkding stays a minimal bookmark manager: no automation, feed-reading or reminder features |
| LE-023 | Detect deleted bookmarks when syncing via the API | dismissed | declined by the owner in #1115: 'No plans' |
| LE-027 | Self-serve reset of the RSS feed token | done | done: branch loose-ends/LE-027-reset-feed-token: reset_feed_token view + route, Regenerate feed URLs button, 7 tests; full suite 1387 passed |
| LE-032 | Per-bookmark choice between instance-only and public sharing | dismissed | linkding stays a minimal bookmark manager: no automation, feed-reading or reminder features |
| LE-046 | Reminders or digest for read-later bookmarks | dismissed | linkding stays a minimal bookmark manager: no automation, feed-reading or reminder features |
| LE-047 | Auto-add bookmarks from subscribed web feeds | dismissed | linkding stays a minimal bookmark manager: no automation, feed-reading or reminder features |
| LE-050 | Archive video and media files for bookmarks | dismissed | declined by the owner in #1053: no plans for a full archiving solution |
| LE-058 | Auto-tagging rules beyond URL-to-tag | dismissed | linkding stays a minimal bookmark manager: no automation, feed-reading or reminder features |

## Audit history

| # | Date | Scope | New | Reopened | Not re-found |
|---|---|---|---|---|---|
| 1 | 2026-12-12 | all features; all core lenses | 43 | 0 | 0 |
| 2 | 2026-12-12 | all features; lenses: team | 1 | 0 | 0 |
| 3 | 2026-12-12 | all features; all core lenses; filtered | 7 | 0 | 0 |
| 4 | 2026-12-12 | all features; lenses: surface | 4 | 0 | 0 |
| 5 | 2026-12-12 | all features; lenses: keyboard, bulk, customization, presets, api, import-export, recurring, notifications, search, team, lifecycle, history, scale; filtered | 3 | 0 | 0 |
| 6 | 2026-12-13 | all features; lenses: serendipity | 3 | 0 | 0 |
