# Loose ends report

_Rendered by `findings.py` from `findings.json`; edits here are overwritten. Use `/loose-ends approve|dismiss|fix` instead._

Last audit: #5 on 2026-12-12, all features; lenses: keyboard, bulk, customization, presets, api, import-export, recurring, notifications, search, team, lifecycle, history, scale; filtered, commit `33a9c58`.

## Summary

| Severity | Open | Draft | Approved |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| High | 2 | 0 | 2 |
| Medium | 26 | 14 | 12 |
| Low | 29 | 29 | 0 |
| **Total** | **57** | **43** | **14** |

Closed: 1 done, 0 resolved, 0 dismissed.

## Since the previous audit

- New: 3
- Reopened (regressions): 0
- Still open: 35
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
| LE-003 | Save existing and imported bookmarks to the Internet Archive | Archiving and assets | bulk | low | draft |
| LE-009 | Dead-link handling in Refresh from website | Bookmarks | exceptions | low | approved |
| LE-010 | Bulk edit on small screens | Bookmarks | mobile | low | draft |
| LE-015 | Per-bookmark error report after import | Import, export and API | import-export | low | approved |
| LE-016 | Map browser bookmark folders to tags on import | Import, export and API | import-export | low | draft |
| LE-018 | Export the current search, tag or bundle | Import, export and API | import-export | low | draft |
| LE-021 | Bulk bookmark actions in the REST API | Import, export and API | api | low | approved |
| LE-022 | API endpoints for snapshot, metadata refresh and profile settings | Import, export and API | api | low | approved |
| LE-024 | Read-only API tokens and last-used dates | Import, export and API | api | low | draft |
| LE-028 | Bundle-filtered feeds that work in feed readers | Sharing and feeds | api | low | approved |
| LE-029 | Shared feeds that surface newly shared older bookmarks | Sharing and feeds | notifications | low | approved |
| LE-037 | Update bundles and auto-tag rules on tag rename, merge or delete | Tags | lifecycle | low | approved |
| LE-038 | Bulk delete and "delete all unused" for tags in the UI | Tags | bulk | low | approved |
| LE-040 | Tag rename, merge, counts and auto-tag rules in the REST API | Tags | api | low | approved |
| LE-041 | Apply auto-tagging rules to existing and imported bookmarks | Tags | presets | low | draft |
| LE-052 | Show when background tasks are disabled on the instance | Platform | surface | low | approved |
| LE-057 | Field and state operators in the search syntax | Search and bundles | search | low | draft |

## Findings by severity

### Blocker (0)

None.

### High (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-008 | Trash and restore for deleted bookmarks | Bookmarks | undo | medium | approved |
| LE-014 | Preview and undo for bookmark imports | Import, export and API | undo | medium | approved |

### Medium (26)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-001 | Search filter for bookmarks with missing or failed snapshots | Archiving and assets | search | low | approved |
| LE-002 | Failure reason for HTML, PDF and Internet Archive snapshots | Archiving and assets | exceptions | low | approved |
| LE-003 | Save existing and imported bookmarks to the Internet Archive | Archiving and assets | bulk | low | draft |
| LE-009 | Dead-link handling in Refresh from website | Bookmarks | exceptions | low | approved |
| LE-010 | Bulk edit on small screens | Bookmarks | mobile | low | draft |
| LE-015 | Per-bookmark error report after import | Import, export and API | import-export | low | approved |
| LE-016 | Map browser bookmark folders to tags on import | Import, export and API | import-export | low | draft |
| LE-018 | Export the current search, tag or bundle | Import, export and API | import-export | low | draft |
| LE-021 | Bulk bookmark actions in the REST API | Import, export and API | api | low | approved |
| LE-022 | API endpoints for snapshot, metadata refresh and profile settings | Import, export and API | api | low | approved |
| LE-024 | Read-only API tokens and last-used dates | Import, export and API | api | low | draft |
| LE-028 | Bundle-filtered feeds that work in feed readers | Sharing and feeds | api | low | approved |
| LE-029 | Shared feeds that surface newly shared older bookmarks | Sharing and feeds | notifications | low | approved |
| LE-037 | Update bundles and auto-tag rules on tag rename, merge or delete | Tags | lifecycle | low | approved |
| LE-038 | Bulk delete and "delete all unused" for tags in the UI | Tags | bulk | low | approved |
| LE-040 | Tag rename, merge, counts and auto-tag rules in the REST API | Tags | api | low | approved |
| LE-041 | Apply auto-tagging rules to existing and imported bookmarks | Tags | presets | low | draft |
| LE-052 | Show when background tasks are disabled on the instance | Platform | surface | low | approved |
| LE-057 | Field and state operators in the search syntax | Search and bundles | search | low | draft |
| LE-017 | Run large imports as a background job | Import, export and API | scale | medium | draft |
| LE-019 | Complete self-service export of a user's data | Import, export and API | import-export | medium | draft |
| LE-023 | Detect deleted bookmarks when syncing via the API | Import, export and API | api | medium | draft |
| LE-036 | Faithful "Create bundle from search" for boolean queries | Search and bundles | search | medium | draft |
| LE-039 | Undo for tag merge and tag delete | Tags | undo | medium | draft |
| LE-045 | Scheduled dead-link check for bookmarks | Bookmarks | recurring | medium | draft |
| LE-056 | Priority for new bookmarks over bulk background jobs | Archiving and assets | scale | medium | draft |

### Low (29)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-005 | Clean up old snapshots and see archive storage use | Archiving and assets | lifecycle | low | draft |
| LE-006 | Progress of queued snapshot and favicon jobs for regular users | Archiving and assets | surface | low | draft |
| LE-007 | Consistent bulk refresh for favicons and preview images | Archiving and assets | bulk | low | draft |
| LE-011 | Keyboard shortcuts for actions on the focused bookmark | Bookmarks | keyboard | low | draft |
| LE-012 | Show modified date on bookmarks | Bookmarks | surface | low | draft |
| LE-026 | Update API docs for tokens and the shared endpoint | Import, export and API | api | low | draft |
| LE-030 | Save a shared bookmark to my own collection | Sharing and feeds | adjacent | low | draft |
| LE-031 | Feed URL for the current search, bundle or shared view | Sharing and feeds | adjacent | low | draft |
| LE-033 | Self-serve username, email and account deletion | Settings and administration | self-serve | low | draft |
| LE-034 | Instance defaults for new users' profile settings | Settings and administration | customization | low | draft |
| LE-035 | Revisit dismissed release and migration notices | Settings and administration | surface | low | draft |
| LE-042 | Date range filter for bookmark search | Search and bundles | search | low | draft |
| LE-043 | Touch and keyboard reordering for bundles (unverified) | Search and bundles | mobile | low | draft |
| LE-048 | Open all bookmarks in the current view or selection | Bookmarks | bulk | low | draft |
| LE-053 | Bookmark counts for searches, filters and bundles | Bookmarks | surface | low | draft |
| LE-054 | Account identity and sign-in details in Settings | Settings and administration | surface | low | draft |
| LE-055 | Show the instance's upload size limit before uploading (unverified) | Platform | surface | low | draft |
| LE-013 | Add several URLs at once | Bookmarks | bulk | medium | draft |
| LE-020 | Import from other services' native formats | Import, export and API | import-export | medium | draft |
| LE-032 | Per-bookmark choice between instance-only and public sharing | Sharing and feeds | team | medium | draft |
| LE-044 | Hand over a departing user's bookmarks | Settings and administration | team | medium | draft |
| LE-046 | Reminders or digest for read-later bookmarks | Bookmarks | notifications | medium | draft |
| LE-047 | Auto-add bookmarks from subscribed web feeds | Import, export and API | recurring | medium | draft |
| LE-049 | Tag suggestions when saving a bookmark | Bookmarks | adjacent | medium | draft |
| LE-051 | Start-page or tile layout for a bundle of bookmarks | Bookmarks | customization | medium | draft |
| LE-058 | Auto-tagging rules beyond URL-to-tag | Tags | presets | medium | draft |
| LE-004 | Full-text search inside archived snapshots | Archiving and assets | search | high | draft |
| LE-025 | Webhooks for bookmark events | Import, export and API | api | high | draft |
| LE-050 | Archive video and media files for bookmarks | Archiving and assets | adjacent | high | draft |

## Findings by workaround

What users reach for today instead. Each is demand that already exists.

### Zapier, Make, n8n or similar glue (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-047 | Auto-add bookmarks from subscribed web feeds | Import, export and API | recurring | medium | draft |
| LE-025 | Webhooks for bookmark events | Import, export and API | api | high | draft |

### Copy-paste between records or tools (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-030 | Save a shared bookmark to my own collection | Sharing and feeds | adjacent | low | draft |
| LE-031 | Feed URL for the current search, bundle or shared view | Sharing and feeds | adjacent | low | draft |

### External docs (Notion, Google Docs, Word) (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-035 | Revisit dismissed release and migration notices | Settings and administration | surface | low | draft |

### Email and chat threads (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-029 | Shared feeds that surface newly shared older bookmarks | Sharing and feeds | notifications | low | approved |

### Shared logins or duplicate accounts (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-032 | Per-bookmark choice between instance-only and public sharing | Sharing and feeds | team | medium | draft |
| LE-044 | Hand over a departing user's bookmarks | Settings and administration | team | medium | draft |

### Browser extensions and bookmarklets (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-011 | Keyboard shortcuts for actions on the focused bookmark | Bookmarks | keyboard | low | draft |
| LE-048 | Open all bookmarks in the current view or selection | Bookmarks | bulk | low | draft |

### Support tickets (3)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-015 | Per-bookmark error report after import | Import, export and API | import-export | low | approved |
| LE-017 | Run large imports as a background job | Import, export and API | scale | medium | draft |
| LE-033 | Self-serve username, email and account deletion | Settings and administration | self-serve | low | draft |

### Re-entering or rebuilding from scratch (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-028 | Bundle-filtered feeds that work in feed readers | Sharing and feeds | api | low | approved |
| LE-034 | Instance defaults for new users' profile settings | Settings and administration | customization | low | draft |

### Custom scripts and scheduled jobs (17)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-001 | Search filter for bookmarks with missing or failed snapshots | Archiving and assets | search | low | approved |
| LE-009 | Dead-link handling in Refresh from website | Bookmarks | exceptions | low | approved |
| LE-016 | Map browser bookmark folders to tags on import | Import, export and API | import-export | low | draft |
| LE-018 | Export the current search, tag or bundle | Import, export and API | import-export | low | draft |
| LE-021 | Bulk bookmark actions in the REST API | Import, export and API | api | low | approved |
| LE-040 | Tag rename, merge, counts and auto-tag rules in the REST API | Tags | api | low | approved |
| LE-057 | Field and state operators in the search syntax | Search and bundles | search | low | draft |
| LE-019 | Complete self-service export of a user's data | Import, export and API | import-export | medium | draft |
| LE-023 | Detect deleted bookmarks when syncing via the API | Import, export and API | api | medium | draft |
| LE-045 | Scheduled dead-link check for bookmarks | Bookmarks | recurring | medium | draft |
| LE-013 | Add several URLs at once | Bookmarks | bulk | medium | draft |
| LE-020 | Import from other services' native formats | Import, export and API | import-export | medium | draft |
| LE-046 | Reminders or digest for read-later bookmarks | Bookmarks | notifications | medium | draft |
| LE-049 | Tag suggestions when saving a bookmark | Bookmarks | adjacent | medium | draft |
| LE-058 | Auto-tagging rules beyond URL-to-tag | Tags | presets | medium | draft |
| LE-004 | Full-text search inside archived snapshots | Archiving and assets | search | high | draft |
| LE-050 | Archive video and media files for bookmarks | Archiving and assets | adjacent | high | draft |

### Admin panel, server shell or logs (4)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-002 | Failure reason for HTML, PDF and Internet Archive snapshots | Archiving and assets | exceptions | low | approved |
| LE-038 | Bulk delete and "delete all unused" for tags in the UI | Tags | bulk | low | approved |
| LE-052 | Show when background tasks are disabled on the instance | Platform | surface | low | approved |
| LE-006 | Progress of queued snapshot and favicon jobs for regular users | Archiving and assets | surface | low | draft |

### Restoring a backup (3)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-008 | Trash and restore for deleted bookmarks | Bookmarks | undo | medium | approved |
| LE-014 | Preview and undo for bookmark imports | Import, export and API | undo | medium | approved |
| LE-039 | Undo for tag merge and tag delete | Tags | undo | medium | draft |

### Repeating the step by hand, one record at a time (8)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-003 | Save existing and imported bookmarks to the Internet Archive | Archiving and assets | bulk | low | draft |
| LE-037 | Update bundles and auto-tag rules on tag rename, merge or delete | Tags | lifecycle | low | approved |
| LE-041 | Apply auto-tagging rules to existing and imported bookmarks | Tags | presets | low | draft |
| LE-036 | Faithful "Create bundle from search" for boolean queries | Search and bundles | search | medium | draft |
| LE-056 | Priority for new bookmarks over bulk background jobs | Archiving and assets | scale | medium | draft |
| LE-005 | Clean up old snapshots and see archive storage use | Archiving and assets | lifecycle | low | draft |
| LE-007 | Consistent bulk refresh for favicons and preview images | Archiving and assets | bulk | low | draft |
| LE-042 | Date range filter for bookmark search | Search and bundles | search | low | draft |

### Switching device, screen size or interface (3)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-010 | Bulk edit on small screens | Bookmarks | mobile | low | draft |
| LE-022 | API endpoints for snapshot, metadata refresh and profile settings | Import, export and API | api | low | approved |
| LE-043 | Touch and keyboard reordering for bundles (unverified) | Search and bundles | mobile | low | draft |

### A separate third-party app or service (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-051 | Start-page or tile layout for a bundle of bookmarks | Bookmarks | customization | medium | draft |

### Other (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-024 | Read-only API tokens and last-used dates | Import, export and API | api | low | draft |
| LE-053 | Bookmark counts for searches, filters and bundles | Bookmarks | surface | low | draft |

## Power user findings by category

### Speed and keyboard efficiency (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-011 | Keyboard shortcuts for actions on the focused bookmark | Bookmarks | keyboard | low | draft |

### Bulk operations and scale (10)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-008 | Trash and restore for deleted bookmarks | Bookmarks | undo | medium | approved |
| LE-003 | Save existing and imported bookmarks to the Internet Archive | Archiving and assets | bulk | low | draft |
| LE-009 | Dead-link handling in Refresh from website | Bookmarks | exceptions | low | approved |
| LE-010 | Bulk edit on small screens | Bookmarks | mobile | low | draft |
| LE-038 | Bulk delete and "delete all unused" for tags in the UI | Tags | bulk | low | approved |
| LE-039 | Undo for tag merge and tag delete | Tags | undo | medium | draft |
| LE-005 | Clean up old snapshots and see archive storage use | Archiving and assets | lifecycle | low | draft |
| LE-006 | Progress of queued snapshot and favicon jobs for regular users | Archiving and assets | surface | low | draft |
| LE-007 | Consistent bulk refresh for favicons and preview images | Archiving and assets | bulk | low | draft |
| LE-013 | Add several URLs at once | Bookmarks | bulk | medium | draft |

### Customization and configuration (3)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-037 | Update bundles and auto-tag rules on tag rename, merge or delete | Tags | lifecycle | low | approved |
| LE-041 | Apply auto-tagging rules to existing and imported bookmarks | Tags | presets | low | draft |
| LE-058 | Auto-tagging rules beyond URL-to-tag | Tags | presets | medium | draft |

### API and programmatic access (7)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-021 | Bulk bookmark actions in the REST API | Import, export and API | api | low | approved |
| LE-022 | API endpoints for snapshot, metadata refresh and profile settings | Import, export and API | api | low | approved |
| LE-024 | Read-only API tokens and last-used dates | Import, export and API | api | low | draft |
| LE-040 | Tag rename, merge, counts and auto-tag rules in the REST API | Tags | api | low | approved |
| LE-023 | Detect deleted bookmarks when syncing via the API | Import, export and API | api | medium | draft |
| LE-026 | Update API docs for tokens and the shared endpoint | Import, export and API | api | low | draft |
| LE-025 | Webhooks for bookmark events | Import, export and API | api | high | draft |

### Import, export and data portability (5)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-014 | Preview and undo for bookmark imports | Import, export and API | undo | medium | approved |
| LE-015 | Per-bookmark error report after import | Import, export and API | import-export | low | approved |
| LE-016 | Map browser bookmark folders to tags on import | Import, export and API | import-export | low | draft |
| LE-018 | Export the current search, tag or bundle | Import, export and API | import-export | low | draft |
| LE-019 | Complete self-service export of a user's data | Import, export and API | import-export | medium | draft |

### Notification and alert control (3)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-028 | Bundle-filtered feeds that work in feed readers | Sharing and feeds | api | low | approved |
| LE-029 | Shared feeds that surface newly shared older bookmarks | Sharing and feeds | notifications | low | approved |
| LE-031 | Feed URL for the current search, bundle or shared view | Sharing and feeds | adjacent | low | draft |

### Advanced search and filtering (5)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-001 | Search filter for bookmarks with missing or failed snapshots | Archiving and assets | search | low | approved |
| LE-057 | Field and state operators in the search syntax | Search and bundles | search | low | draft |
| LE-036 | Faithful "Create bundle from search" for boolean queries | Search and bundles | search | medium | draft |
| LE-042 | Date range filter for bookmark search | Search and bundles | search | low | draft |
| LE-004 | Full-text search inside archived snapshots | Archiving and assets | search | high | draft |

### Collaboration at power user scale (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-034 | Instance defaults for new users' profile settings | Settings and administration | customization | low | draft |
| LE-032 | Per-bookmark choice between instance-only and public sharing | Sharing and feeds | team | medium | draft |

### Performance at power user volume (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-017 | Run large imports as a background job | Import, export and API | scale | medium | draft |
| LE-056 | Priority for new bookmarks over bulk background jobs | Archiving and assets | scale | medium | draft |

Readiness profile and capability inventory: `POWER.md`.

## UI surface findings by category

### Data model fields with no UI representation (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-012 | Show modified date on bookmarks | Bookmarks | surface | low | draft |

### System state and health (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-006 | Progress of queued snapshot and favicon jobs for regular users | Archiving and assets | surface | low | draft |
| LE-055 | Show the instance's upload size limit before uploading (unverified) | Platform | surface | low | draft |

### User account and profile data (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-054 | Account identity and sign-in details in Settings | Settings and administration | surface | low | draft |

### Configuration and settings (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-052 | Show when background tasks are disabled on the instance | Platform | surface | low | approved |

### Relationship and association data (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-053 | Bookmark counts for searches, filters and bundles | Bookmarks | surface | low | draft |

### Error and validation state (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-002 | Failure reason for HTML, PDF and Internet Archive snapshots | Archiving and assets | exceptions | low | approved |
| LE-015 | Per-bookmark error report after import | Import, export and API | import-export | low | approved |

### Notifications and communication state (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-035 | Revisit dismissed release and migration notices | Settings and administration | surface | low | draft |

### Performance and usage data (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-005 | Clean up old snapshots and see archive storage use | Archiving and assets | lifecycle | low | draft |

Surface gap profile and backend data inventory: `SURFACE.md`.

## Collaboration exits by category

### Sharing, guest access and live views (2)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-030 | Save a shared bookmark to my own collection | Sharing and feeds | adjacent | low | draft |
| LE-032 | Per-bookmark choice between instance-only and public sharing | Sharing and feeds | team | medium | draft |

### Assignment, ownership and delegation (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-044 | Hand over a departing user's bookmarks | Settings and administration | team | medium | draft |

### Activity and catch-up visibility (1)

| ID | Title | Feature | Lens | Effort | Status |
|---|---|---|---|---|---|
| LE-029 | Shared feeds that surface newly shared older bookmarks | Sharing and feeds | notifications | low | approved |

Collaboration boundary map: `COLLAB.md`.

## Open findings by lens

| Lens | Open |
|---|---|
| bulk | 5 |
| recurring | 2 |
| team | 2 |
| lifecycle | 2 |
| import-export | 5 |
| undo | 3 |
| api | 8 |
| exceptions | 2 |
| presets | 2 |
| self-serve | 1 |
| mobile | 2 |
| keyboard | 1 |
| search | 5 |
| notifications | 2 |
| customization | 2 |
| scale | 2 |
| surface | 7 |
| adjacent | 4 |

## Draft issues for review

Approve with `/loose-ends approve LE-001,LE-004` (or `all`, or `drafts:high`); dismiss with `/loose-ends dismiss LE-002 "reason"`.

### LE-003 · Save existing and imported bookmarks to the Internet Archive

Title: Save existing and imported bookmarks to the Internet Archive
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: bulk · Feature: Archiving and assets · Status: draft
Root cause: tech-debt · Change: ui, computation · Power user: Bulk operations and scale

#### Current behavior
With the Internet Archive integration on, a save is requested only when a bookmark is created, or when its URL changes. There is no button to request one for an existing bookmark, no bulk action, and imported bookmarks are never sent. A user who enables the integration after importing thousands of bookmarks, or whose save was rate-limited, cannot get those pages archived on the Wayback Machine. The only trick is to edit the URL, which forces a new save.

#### Expected behavior
The user can request an Internet Archive save for one bookmark, for a selection, or for every bookmark without one, the same way HTML snapshots offer single, bulk and 'create missing' actions.

#### Context
`bookmarks/services/bookmarks.py:40` (create, force_update False) and `:69-71` (update, only when URL changed) are the only callers of `tasks.create_web_archive_snapshot` (`services/tasks.py:53`). The importer schedules favicons and previews but not Wayback (`services/importer.py:85-88`). The old bulk scheduler `_schedule_bookmarks_without_snapshots_task` is now an empty stub (`tasks.py:102-106`). HTML snapshots already have the full pattern: single (`views/bookmarks.py:282`), bulk (`views/bookmarks.py:421`, `bulk_edit_bar.html:25`) and create-missing (`views/settings.py:85`).

Evidence:
- `bookmarks/services/bookmarks.py:71`: Wayback save on update only when the URL changed
- `bookmarks/services/importer.py:85`: import schedules favicons/previews, not Wayback
- `bookmarks/services/tasks.py:102`: former bulk scheduler is an empty stub
- `bookmarks/templates/bookmarks/bulk_edit_bar.html:25`: bulk action exists for HTML snapshots only

Workaround today: Repeating the step by hand, one record at a time: Edit a bookmark's URL (e.g. add and remove a trailing slash) to force a new save, or open web.archive.org/save/<url> by hand for each page.

Other readings: The integration may be deliberately de-emphasised now that local HTML snapshots exist (the CDX loading code was removed). Bulk saving thousands of URLs also risks Wayback rate limits, which may be why it was not offered; a paced queue addresses that.

#### Scope
`services/tasks.py`, `services/bookmarks.py`, bulk edit bar and details template, settings page; regular users with web_archive_integration enabled; web (and API if the api finding is fixed). The Wayback save API is rate-limited, so bulk requests must be queued and paced.

#### What Done Looks Like
- [ ] Bookmark details has an action to request an Internet Archive save when the integration is enabled
- [ ] The bulk edit bar offers the same action for selected bookmarks and for 'select all' across a search
- [ ] Imported bookmarks can be archived via a 'save missing to Internet Archive' action in settings
- [ ] Bulk requests run in the background and respect Wayback rate limits without failing the whole batch
- [ ] The action is hidden when the integration or background tasks are disabled

<!-- loose-ends key: archiving-assets:bulk:request-wayback-snapshot -->

---

### LE-010 · Bulk edit on small screens

Title: Bulk edit on small screens
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: mobile · Feature: Bookmarks · Status: draft
Root cause: intentional-scope · Change: ui · Power user: Bulk operations and scale

#### Current behavior
On a phone (viewport 600px or narrower), the bulk edit toggle is hidden, so a user triaging their unread list from the installed PWA can only archive, mark read or tag bookmarks one at a time, and can't add tags, share or delete in bulk at all. The toggle button carries the `hide-sm` class, which is `display: none !important` at max-width 600px.

#### Expected behavior
On a phone the user can enter a selection mode, pick several bookmarks (or all matching the search) and apply the same bulk actions as on desktop, in a layout that fits the screen.

#### Context
The bulk bar, checkboxes and select-across all exist (`templates/bookmarks/bulk_edit_bar.html`, `frontend/components/bookmark-page.js:65-115`); only the entry point is hidden on small screens. The bar's horizontal layout (select, tag input, Execute, "All N bookmarks") likely needs to wrap or move to a bottom sheet.

Evidence:
- `bookmarks/templates/bookmarks/bookmark_page.html:13`: bulk-edit-active-toggle has class hide-sm
- `bookmarks/styles/responsive.css:89`: hide-sm is display:none !important under 600px

Workaround today: Switching device, screen size or interface: Likely: switch to a laptop, or rotate the phone or request the desktop site to get above 600px, then bulk edit.

Other readings: Hiding it was probably a deliberate space trade-off rather than an oversight; the bar was designed for desktop width. Single-item actions work on mobile, which is why this is Medium and not High.

#### Scope
templates/bookmarks/bookmark_page.html, styles/bookmark-page.css bulk-edit rules, frontend bookmark-page component. Regular users on mobile web and PWA.

#### What Done Looks Like
- [ ] At 390px width, a bulk edit control is visible on the active and archived bookmark lists
- [ ] At 390px width, the user can select several bookmarks and run each bulk action available on desktop
- [ ] The select-across "All N bookmarks" option is reachable on mobile
- [ ] The bulk bar fits the viewport without horizontal scrolling

<!-- loose-ends key: bookmarks:mobile:bulk-edit-on-mobile -->

---

### LE-016 · Map browser bookmark folders to tags on import

Title: Map browser bookmark folders to tags on import
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: import-export · Feature: Import, export and API · Status: draft
Root cause: never-considered · Change: computation, ui · Power user: Import, export and data portability

#### Current behavior
A user moving from Chrome, Firefox or Safari imports their browser's bookmark export, whose organisation lives entirely in nested folders (<H3> headings). linkding ignores folders: tags come only from a TAGS attribute, which browser exports don't use, so thousands of bookmarks arrive untagged and the user has to re-organise them by hand. Code: the parser has handlers for DT, A, DD and the end of DL only; there is no handler for H3 and no folder stack.

#### Expected behavior
On import the user can choose to turn each bookmark's folder (or folder path) into tags, so the structure they built in the browser carries over.

#### Context
The parser dispatches by tag name (`handle_start_<tag>`, parser.py:41-45), so adding H3/DL handlers that keep a folder stack fits the existing pattern. ImportOptions already carries one option (map_private_flag) and is the natural place for a second. CONTEXT.md says collections are 'often imported in one go from a browser export'.

Evidence:
- `bookmarks/services/parser.py:64`: tags only from the A element's TAGS attribute
- `bookmarks/services/parser.py:58`: only DL end is handled; no H3 handler, folders are dropped

Workaround today: Custom scripts and scheduled jobs: Likely: pre-process the browser HTML with a script that writes folder names into TAGS attributes, or bulk-tag bookmarks by hand after import.

Other readings: Folder mapping may have been left out because linkding is tag-only; mapping folders to tags keeps that model, so it is a missing option rather than a design conflict.

#### Scope
bookmarks/services/parser.py, bookmarks/services/importer.py (ImportOptions), settings import form, import_netscape command; regular users on web.

#### What Done Looks Like
- [ ] The import form has an option to add folder names as tags
- [ ] With the option on, a bookmark in Bookmarks bar > Work > Docs gets tags derived from those folder names
- [ ] Folder names are normalised to valid tag names (spaces, length limit) and the result is reported
- [ ] With the option off, the import behaves as today

<!-- loose-ends key: import-export-api:import-export:import-folders-as-tags -->

---

### LE-018 · Export the current search, tag or bundle

Title: Export the current search, tag or bundle
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: import-export · Feature: Import, export and API · Status: draft
Root cause: never-considered · Change: ui · Power user: Import, export and data portability

#### Current behavior
To share or move a subset (one tag, one bundle, a search result, a selection), the user can only download every bookmark they own from Settings and cut the HTML file down by hand. Code: `bookmark_export` uses `Bookmark.objects.filter(owner=request.user)` with no search parameters; the list's bulk-action menu has no export action.

#### Expected behavior
From the bookmark list, the user can export exactly what they're looking at: the current search, tag, bundle or selected bookmarks, in the same format.

#### Context
BookmarkSearch.from_request and queries.query_bookmarks already produce the filtered queryset (used by the API list and the bulk actions with select-across, views/bookmarks.py:391-395), so the export view only needs to accept the same query string.

Evidence:
- `bookmarks/views/settings.py:281`: export always queries all bookmarks of the user
- `bookmarks/templates/settings/general.html:324`: 'Export all bookmarks', no other option

Workaround today: Custom scripts and scheduled jobs: Page through GET /api/bookmarks/?q=... and build the file in a script, or edit the full HTML export by hand.

#### Scope
bookmarks/views/settings.py (or a new export action), bookmark list bulk-action menu; web; regular users.

#### What Done Looks Like
- [ ] The bookmark list offers 'Export' for the current search, and the file contains only matching bookmarks
- [ ] Selecting bookmarks and choosing a bulk 'Export' downloads only those
- [ ] Exporting with select-across exports all matches, not just the visible page
- [ ] Archived-list export includes archived bookmarks with the archived marker

<!-- loose-ends key: import-export-api:import-export:filtered-export -->

---

### LE-024 · Read-only API tokens and last-used dates

Title: Read-only API tokens and last-used dates
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: api · Feature: Import, export and API · Status: draft
Root cause: never-considered · Change: permissions, ui · Power user: API and programmatic access

#### Current behavior
Users hand API tokens to many third-party tools (search sidebars, Alfred workflows, Telegram bots, mobile apps, AI tagging bots in the community list). Every token has full read, write and delete access to all of the user's bookmarks, and the token list shows only name and creation date, so the user can't tell which tokens are still in use before revoking one. Code: ApiToken has key, user, name and created; authentication grants the full API.

#### Expected behavior
When creating a token the user can make it read-only, and the token list shows when each token was last used, so search-only tools get the least access and stale tokens can be revoked with confidence.

#### Context
Multiple named tokens already exist (views/settings.py:203-240). A boolean `read_only` checked in a DRF permission class for unsafe methods, and a `last_used` timestamp updated in LinkdingTokenAuthentication, are small additions.

Evidence:
- `bookmarks/models.py:518`: ApiToken has no scope, expiry or last-used fields
- `bookmarks/api/auth.py:17`: authentication only resolves the user; no per-token permissions
- `docs/src/content/docs/community.md:27`: read-only integrations like linkding-injector need only search

Workaround today: Other: Create one named token per tool and revoke it if the tool is suspect; no way to limit what it can do.

Instances (same root cause):
- No read-only scope
- No last-used date on tokens
- No expiry date

Other readings: For a single-user tool, full-access tokens may be an accepted simplification; the cost is a bigger blast radius when a third-party tool leaks its token.

#### Scope
bookmarks/models.py (migration), bookmarks/api/auth.py, a DRF permission, settings/integrations template and create-token modal, docs api.md.

#### What Done Looks Like
- [ ] The create-token form has a read-only option
- [ ] A read-only token gets 403 on POST, PUT, PATCH and DELETE and works for GET
- [ ] The token list shows each token's access level and last-used date
- [ ] Existing tokens keep full access after the migration

<!-- loose-ends key: import-export-api:api:token-scopes -->

---

### LE-041 · Apply auto-tagging rules to existing and imported bookmarks

Title: Apply auto-tagging rules to existing and imported bookmarks
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: presets · Feature: Tags · Status: draft
Root cause: never-considered · Change: computation, ui · Power user: Customization and configuration

#### Current behavior
Auto-tagging rules only run when a single bookmark is created or edited. A user who adds a new rule (e.g. `youtube.com video`) gets it on future bookmarks only; the hundreds of matching bookmarks already saved, including everything brought in by a Netscape import, stay untagged. There is no "apply rules to all bookmarks" action.

#### Expected behavior
The user can apply the auto-tagging rules (all, or a newly added one) to existing bookmarks in one action, and imports can apply the rules to imported bookmarks.

#### Context
Rules are applied in `_update_bookmark_tags` (`services/bookmarks.py:226-240`), called only from create_bookmark and update_bookmark (`services/bookmarks.py:37,60`). The importer creates tags from the file only (`services/importer.py:59-78`); no auto_tagging call. Bulk tag assignment already exists for bookmarks (`views/bookmarks.py:405-410`) and a background task queue exists (Huey, `services/tasks.py`), so a batch apply can reuse both.

Evidence:
- `bookmarks/services/bookmarks.py:226-240`: rules applied per bookmark on create/update only
- `bookmarks/services/importer.py:59-78`: import path never calls auto_tagging
- `docs/src/content/docs/auto-tagging.md`: 'When a bookmark is created or updated' rules are applied

Workaround today: Repeating the step by hand, one record at a time: For each rule, search the domain word, enable select-across in bulk edit and use 'Add tags'; path and query-string rules can't be reproduced exactly this way.

Other readings: Keeping rules forward-only may be intentional to avoid surprising mass changes; an explicit, opt-in action addresses that.

#### Scope
bookmarks/services/auto_tagging.py, services/bookmarks.py, services/importer.py, settings page (auto-tagging section), possibly a Huey task for large collections; web. No migration.

#### What Done Looks Like
- [ ] Settings offers an action that applies current auto-tagging rules to all of the user's bookmarks and reports how many bookmarks gained tags
- [ ] Applying rules only adds tags, never removes existing ones
- [ ] Applying rules to 10,000 bookmarks runs without a request timeout (background task) and the user is told when it finishes
- [ ] Imported bookmarks receive tags from matching rules when the user opts in

<!-- loose-ends key: tags:presets:apply-auto-tagging-existing -->

---

### LE-057 · Field and state operators in the search syntax

Title: Field and state operators in the search syntax
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: search · Feature: Search and bundles · Status: draft
Root cause: never-considered · Change: computation, ui · Power user: Advanced search and filtering

#### Current behavior
A user with thousands of bookmarks who wants 'everything from github.com', 'bookmarks with notes', 'titles containing rust', 'my unshared bookmarks tagged #work or #client', or 'this term, archived or not' can't say it in a query. Every word matches title, description, notes and URL at once, so `github.com` also returns bookmarks that merely mention it. The only keywords are `!unread` and `!untagged`; any other `!keyword` silently matches everything. Shared and unshared exist only as a filter-drawer setting outside the query, so they can't be combined with or/not or saved in a bundle's search. Archived bookmarks are a separate view and API endpoint, so one search never covers the whole collection.

#### Expected behavior
The user can restrict a word to a field (URL or domain, title, notes), test for state (has notes, shared, unshared, archived) inside the query, combine these with tags and and/or/not, and search active and archived bookmarks together when they want to.

#### Context
`TermExpression` ORs title, description, notes and URL (`bookmarks/queries.py:61-67`). Special keywords: `unread`, `untagged`, else `Q()` (`queries.py:90-97`). Active and archived are split at the query root (`queries.py:33-44`) and in the API (`bookmarks/api/routes.py:58-62`). The tokenizer already has a `!` keyword path (`bookmarks/services/search_query_parser.py:111,155`) that new state keywords can reuse; a `field:value` token is a small tokenizer addition. Snapshot-state keywords (LE-001) and date terms (LE-042) are filed separately.

Evidence:
- `bookmarks/queries.py:61`: a word always matches title, description, notes and URL together
- `bookmarks/queries.py:90`: only !unread and !untagged; unknown keywords match all
- `bookmarks/queries.py:33`: active and archived queries are separate entry points
- `bookmarks/api/routes.py:58`: API list and archived are separate endpoints
- `docs/src/content/docs/search.md:11`: documented expressions: word, phrase, tag, and/or/not, grouping

Workaround today: Custom scripts and scheduled jobs: Likely: pull the collection through the API (q plus paging, once for /api/bookmarks/ and once for /archived/) and filter by URL host, title or notes in a script; or accept noisy results and scan them.

Instances (same root cause):
- URL / domain-only word
- Title-only word
- Has notes / no notes
- Shared / unshared inside the query (today a separate filter)
- Active and archived together in one search
- Unknown !keyword silently matches everything

Other readings: linkding aims to stay minimal and the filter drawer covers shared/unread; a reading where field operators are overkill for most users is valid, but CONTEXT.md names the search syntax as what power users rely on. Overlaps LE-001 (snapshot keywords) and LE-042 (date range), which keep their own keys.

#### Scope
`bookmarks/services/search_query_parser.py`, `bookmarks/queries.py`, `docs/src/content/docs/search.md`; bookmark list, bundles (if the bundle search field adopts the full syntax, see LE-036), feeds and the API, which all share the query; regular users. No migration.

#### What Done Looks Like
- [ ] A documented field operator restricts a word to the URL (e.g. matches github.com bookmarks but not ones that only mention it in the description)
- [ ] Documented keywords select bookmarks with notes, shared and unshared bookmarks, and combine with tags and and/or/not
- [ ] A documented way to search active and archived bookmarks together returns matches from both, in the UI and the API
- [ ] An unknown `!keyword` or field name shows a query error instead of matching everything
- [ ] docs/search.md lists the new operators with examples

<!-- loose-ends key: search-bundles:search:field-scoped-search -->

---

### LE-017 · Run large imports as a background job

Title: Run large imports as a background job
Priority: normal
Tracker: Feature
Severity: Medium · Effort: medium · Lens: scale · Feature: Import, export and API · Status: draft
Root cause: tech-debt · Change: architecture, ui · Power user: Performance at power user volume

#### Current behavior
Import parses and writes every bookmark inside the upload request. The default request timeout is 60 seconds; the docs tell users with large files to raise LD_REQUEST_TIMEOUT, which only the instance admin can do. Requests are not atomic and batches of 200 are committed one by one, so a timed-out import leaves part of the file imported with no message saying how far it got. Code: `bookmark_import` calls `import_netscape_html` synchronously; uwsgi harakiri follows LD_REQUEST_TIMEOUT.

#### Expected behavior
A user can upload a file with tens of thousands of bookmarks; the import runs in the background, the page shows progress, and the user is told when it finished and with what result.

#### Context
Huey background tasks already exist (bookmarks/services/tasks.py) and the importer already schedules favicon and preview loading as tasks after import (importer.py:86-88). The import_netscape management command is the admin's workaround for big files.

Evidence:
- `bookmarks/views/settings.py:257`: import runs synchronously in the request
- `uwsgi.ini:30`: harakiri set from LD_REQUEST_TIMEOUT
- `docs/src/content/docs/options.md:102`: docs advise raising the timeout for large imports
- `bookmarks/services/importer.py:81`: batches committed separately, no transaction around the whole import

Workaround today: Support tickets: The user asks the admin to raise LD_REQUEST_TIMEOUT and restart, or to run the import_netscape management command inside the container.

#### Scope
bookmarks/views/settings.py, bookmarks/services/importer.py, bookmarks/services/tasks.py, settings template; an import status record likely needs a migration.

#### What Done Looks Like
- [ ] Uploading a file returns immediately and the import runs as a background task
- [ ] The settings page shows that an import is running and how many bookmarks have been processed
- [ ] When it finishes, the user sees the created, updated and failed counts
- [ ] If the task fails midway, the user is told how many bookmarks were imported before the failure

<!-- loose-ends key: import-export-api:scale:import-background-job -->

---

### LE-019 · Complete self-service export of a user's data

Title: Complete self-service export of a user's data
Priority: normal
Tracker: Feature
Severity: Medium · Effort: medium · Lens: import-export · Feature: Import, export and API · Status: draft
Root cause: admin-only · Change: ui, computation · Power user: Import, export and data portability

#### Current behavior
The only export a user can run is the bookmark HTML file. It leaves out their HTML snapshots and uploaded files, bundles, and settings (auto-tagging rules, custom CSS). The full backup that includes assets is a management command run in the container by the admin and covers the whole instance, not one user. A user on a shared instance who wants to leave or keep their own archive must download each asset per bookmark through the API, or ask the admin.

#### Expected behavior
A user can download all of their own data in one archive: bookmarks with notes and tags, their snapshots and uploaded files, bundles and settings, in a form linkding can import again.

#### Context
Assets are already streamable per item (assets.stream_asset_file, used by the API download action, api/routes.py), and full_backup already zips the assets folder, so a per-user zip combines existing pieces. Restoring bundles would need an import path for them too. The archive also needs to re-import with snapshots attached to the right bookmarks: restoring the assets folder alone leaves them unlinked (docs/src/content/docs/backups.md:99).

Evidence:
- `bookmarks/services/exporter.py:30`: export writes bookmark fields only; no assets or bundles
- `docs/src/content/docs/backups.md:20`: full backup is a CLI command run with docker exec
- `bookmarks/api/routes.py:190`: assets can only be downloaded one at a time via the API
- `docs/src/content/docs/backups.md:99`: export does not include snapshots; restored assets are unlinked
- `docs/src/content/docs/backups.md:28`: full backup is a server CLI command
- `bookmarks/api/routes.py:189`: asset download only one file per call
- `docs/src/content/docs/backups.md:29`: docker exec -it linkding python manage.py full_backup: the only path to a backup with assets

Workaround today: Custom scripts and scheduled jobs: A script lists all bookmarks via the API, then lists and downloads every asset per bookmark (likely); or the user asks the admin to run full_backup with docker exec and hand over the zip.

Instances (same root cause):
- Snapshots and uploaded assets not in the user export
- Bundles not in the user export and no bundle import
- Profile settings (auto-tagging rules, custom CSS) not exportable

Other readings: On single-user instances the user is the admin and full_backup covers this; the gap bites on shared instances and for users who don't have shell access to their own deployment (managed hosting, docs/managed-hosting.md).

#### Scope
bookmarks/services/exporter.py, bookmarks/views/settings.py, management/commands/full_backup.py as reference; regular users on web; large accounts may need the export to run in the background.

#### What Done Looks Like
- [ ] Settings offers a 'Download all my data' action available to any user
- [ ] The archive contains the bookmarks export, every snapshot and uploaded asset of the user's bookmarks, bundles, and profile settings
- [ ] It contains only the requesting user's data
- [ ] A large archive is prepared in the background and the user is told when it is ready
- [ ] The bookmarks and bundles in the archive can be imported into another linkding instance

<!-- loose-ends key: import-export-api:import-export:account-export -->

---

### LE-023 · Detect deleted bookmarks when syncing via the API

Title: Detect deleted bookmarks when syncing via the API
Priority: normal
Tracker: Feature
Severity: Medium · Effort: medium · Lens: api · Feature: Import, export and API · Status: draft
Root cause: complexity-underestimated · Change: api, architecture · Power user: API and programmatic access

#### Current behavior
Clients that mirror bookmarks (mobile apps, start pages, search tools listed in the community docs) can fetch changes with `modified_since`, but deleted bookmarks simply vanish: delete is a hard delete with no record. To notice deletions, a client must download the full collection and diff IDs on every sync, which for tens of thousands of bookmarks means hundreds of paged requests.

#### Expected behavior
An integrator can ask which bookmarks were deleted since a timestamp and keep a mirror in sync with incremental requests only.

#### Context
modified_since and added_since are already supported in queries.py:238-248. Deletion goes through Bookmark.objects.filter(...).delete() (services/bookmarks.py:120). A small tombstone table (id, owner, deleted_at) written on delete would be enough.

Evidence:
- `bookmarks/queries.py:239`: modified_since exists for incremental sync
- `bookmarks/services/bookmarks.py:120`: hard delete, nothing recorded
- `docs/src/content/docs/community.md:36`: Komrade 'syncs with Linkding'

Workaround today: Custom scripts and scheduled jobs: Likely: clients periodically page through the full bookmark list and diff IDs to find deletions.

Other readings: Clients may be content with full re-syncs at personal-collection sizes; the cost grows with collection size.

#### Scope
bookmarks/models.py (new table, migration), services/bookmarks.py delete paths (single, bulk, admin), api routes and docs.

#### What Done Looks Like
- [ ] Deleting a bookmark by any path (UI, bulk, API) records its ID and deletion time
- [ ] An API call returns IDs of the user's bookmarks deleted after a given timestamp
- [ ] Tombstones are kept for a documented period, and the docs say what clients should do when their last sync is older
- [ ] Documented in api.md next to modified_since

<!-- loose-ends key: import-export-api:api:deletion-sync -->

---

### LE-036 · Faithful "Create bundle from search" for boolean queries

Title: Faithful "Create bundle from search" for boolean queries
Priority: normal
Tracker: Bug
Severity: Medium · Effort: medium · Lens: search · Feature: Search and bundles · Status: draft
Root cause: complexity-underestimated · Change: ui, computation · Power user: Advanced search and filtering

#### Current behavior
A user who builds a working query in the search bar (e.g. `#book or #article`, `rome not #article`, `"history of rome"`) and picks "Create bundle from search" gets a bundle that matches something else. The conversion splits the query on spaces with the legacy parser: `#book or #article` becomes search term "or" plus all-tags "book article" (AND instead of OR); `not #article` becomes search term "not" plus all-tags "article" (the inverse); phrases become separate words with stray quote characters; `!unread`/`!untagged` are dropped. The current unread/shared filter of the view is not passed either. The bundle's own Search field also ignores anything but plain words: a `#tag` typed there is silently discarded by `_filter_bundle`. No warning is shown; the preview is the only hint.

#### Expected behavior
Saving the current search as a bundle produces a bundle that returns the same bookmarks as the search did, including boolean operators, phrases, special keywords and the active unread/shared filters. If a query can't be represented, the user is told before saving rather than getting a silently different bundle.

#### Context
The search bar uses the new expression parser (`services/search_query_parser.py`, `queries.py:59-117`), but both the bundle-from-search conversion and bundle filtering use the legacy word splitter `parse_query_string` (`queries.py:398-420`). The bundle form help text says "All of these search terms must be present" (`templates/bundles/form.html:12`), so the bundle model itself is intentionally AND-only; the gap is that the menu offers to save any search as a bundle. Repro: search `#book or #article`, open Bundles menu > Create bundle from search, save; the bundle shows only bookmarks containing the word "or" and tagged with both tags.

Evidence:
- `bookmarks/views/bundles.py:44-51`: bundle-from-search splits q with legacy parse_query_string: terms -> search, #tags -> all_tags
- `bookmarks/queries.py:176-187`: _filter_bundle only uses search_terms from parse_query_string; tag tokens and !keywords in bundle.search are dropped
- `bookmarks/queries.py:398-420`: legacy parser treats 'or', 'not', quotes as plain words
- `bookmarks/templates/bookmarks/bundle_section.html:16-21`: 'Create bundle from search' passes only q, not unread/shared
- `docs/src/content/docs/search.md`: documents and/or/not, grouping and phrases as the search syntax

Workaround today: Repeating the step by hand, one record at a time: Likely: after creating the bundle, the user compares the preview with the search and hand-edits the any/all/excluded tag fields; queries with nested boolean logic can't be expressed and are re-typed in the search bar each time instead.

Instances (same root cause):
- Create bundle from search: `or` queries become AND
- Create bundle from search: `not #tag` becomes required tag
- Create bundle from search: phrases split into quoted fragments
- Create bundle from search: !unread / !untagged and view filters dropped
- Bundle Search field: `#tag` silently ignored

Other readings: Bundles may be deliberately limited to AND-of-words plus three tag lists (form help text says so). Under that reading the smaller fix is to warn or refuse when a search can't be represented, rather than extending bundle semantics.

#### Scope
bookmarks/views/bundles.py (_handle_edit), bookmarks/queries.py (_filter_bundle, parse_query_string), templates/bookmarks/bundle_section.html, bundle form; web and API (bundle `search` field). Likely no migration if the bundle `search` field is evaluated with the new parser; a migration only if existing bundle semantics must be preserved.

#### What Done Looks Like
- [ ] Creating a bundle from `#book or #article` yields a bundle whose bookmark list equals the search result
- [ ] Creating a bundle from a query with `not`, parentheses or a quoted phrase yields a bundle with the same results as the search
- [ ] The active unread and shared filters are carried into the new bundle's filter fields
- [ ] A `#tag` or `!unread` entered in the bundle Search field is either honoured or rejected with a visible validation message, never silently ignored
- [ ] Existing bundles keep returning the same bookmarks after the change

<!-- loose-ends key: search-bundles:search:bundle-from-search-query -->

---

### LE-039 · Undo for tag merge and tag delete

Title: Undo for tag merge and tag delete
Priority: normal
Tracker: Feature
Severity: Medium · Effort: medium · Lens: undo · Feature: Tags · Status: draft
Root cause: never-considered · Change: ui, computation · Power user: Bulk operations and scale

#### Current behavior
Merging tags in the Merge Tags dialog submits immediately with no confirmation and no preview of how many bookmarks are affected, then deletes the merged tags and their links. If the user picked the wrong tag (an autocomplete slip), there is no undo: which bookmarks carried the merged tag is lost, so the user can't re-tag them by hand. Deleting a tag from the list has a confirm but also no undo, and removes the tag from all its bookmarks.

#### Expected behavior
Before a merge the user sees how many bookmarks and tags will change and confirms; after a merge or delete they can undo it for a short time (or restore it later), getting the original tags back on the original bookmarks.

#### Context
Merge: `views/tags.py:122-149` bulk-creates target links, deletes merge-tag links and tags in one transaction, then shows a success message only. Merge form has Cancel/Merge buttons, no `data-confirm` (`templates/tags/merge.html:45-46`). No soft-delete or history for tags (Tag has name, date_added, owner only, `models.py:21-24`). Searched for undo/restore/soft delete in bookmarks/ for tags: none.

Evidence:
- `bookmarks/views/tags.py:143-149`: merge deletes links and tags irreversibly
- `bookmarks/templates/tags/merge.html:45-46`: merge submits without confirmation
- `bookmarks/views/tags.py:19-23`: tag delete is a hard delete

Workaround today: Restoring a backup: Restore a database backup (admin, CLI) or re-tag from memory; usually the lost grouping is simply accepted.

Instances (same root cause):
- Tag merge
- Tag delete

Other readings: A confirmation step with an affected-count preview may be enough for a minimal tool; full undo is the stronger fix.

#### Scope
bookmarks/views/tags.py, templates/tags/merge.html, possibly a toast/undo mechanism or a stored merge record; web. A small table or JSON record of removed links may need a migration.

#### What Done Looks Like
- [ ] The merge dialog shows the number of bookmarks affected and requires a confirmation
- [ ] After a merge, an Undo action restores the merged tags and re-attaches them to exactly the bookmarks that had them
- [ ] After deleting a tag, an Undo action restores the tag and its bookmark links
- [ ] Undo is only available to the tag's owner and expires after a stated time

<!-- loose-ends key: tags:undo:restore-merged-tags -->

---

### LE-045 · Scheduled dead-link check for bookmarks

Title: Scheduled dead-link check for bookmarks
Priority: normal
Tracker: Feature
Severity: Medium · Effort: medium · Lens: recurring · Feature: Bookmarks · Status: draft
Root cause: never-considered · Change: computation, ui

#### Current behavior
A user with years of bookmarks has no way to learn which links have died since they saved them. linkding never re-checks a saved URL on its own: the task queue only runs jobs triggered by a save, an import or a button, and there is no periodic task. The only re-check is the manual bulk 'Refresh from website', which records no link status (see LE-009). Two independent community tools exist only to fill this: linkding-cleanup and linkding-healthcheck, both run on a schedule against the API.

#### Expected behavior
The user can turn on a periodic link check. Each bookmark records its last check time and result (ok, not found, gone, unreachable), dead links can be found with a search filter, and the user decides what to do with them (tag, archive, delete) with existing bulk actions.

#### Context
Huey is already the task runner (`bookmarks/services/tasks.py:9`) and supports periodic tasks, but only `@huey.on_startup()` (`tasks.py:327`) and on-demand tasks are registered. Fetching a page already lives in `services/website_loader.py`; the status-code pattern is in `services/preview_image_loader.py:44`. A status field per bookmark is the same data LE-009 needs, so the two share a model change. Search special keywords (`queries.py:90`) are where a `!dead`-style filter would go.

Evidence:
- `docs/src/content/docs/community.md:40`: linkding-cleanup: checks reachability and archives/unarchives accordingly
- `docs/src/content/docs/community.md:43`: linkding-healthcheck: tags dead and problematic URLs
- `bookmarks/services/tasks.py:327`: only an on_startup hook; no periodic task registered
- `bookmarks/models.py:66`: Bookmark has unread/date fields but no link status or last-checked field

Workaround today: Custom scripts and scheduled jobs: Run linkding-cleanup or linkding-healthcheck on a cron: it pages through the API, requests every URL, and tags or archives the dead ones, which the user then searches by tag.

Other readings: Recurring is de-emphasised in CONTEXT.md, but two independently built community tools for the same job are proven demand. Reading as intentional scope: a minimal manager may leave link rot to external tools; then a documented status field the tools can write via the API would still remove most of the cost. Related to LE-009 (refresh ignores errors), which is the on-demand half.

#### Scope
`services/tasks.py`, `services/website_loader.py`, `Bookmark` model (migration), `queries.py`, settings UI for the opt-in and interval, `docs/search.md`. Regular users; web and API. Load on the instance and on target sites needs throttling.

#### What Done Looks Like
- [ ] A user can enable a periodic link check in settings; it is off by default
- [ ] Each checked bookmark stores the last check time and an outcome (ok, not found, gone, unreachable)
- [ ] A documented search keyword returns bookmarks whose last check failed, and select-across bulk actions work on the result
- [ ] A check never overwrites title or description
- [ ] Checks are rate-limited per host and skip non-public addresses as snapshot creation does

<!-- loose-ends key: bookmarks:recurring:scheduled-link-check -->

---

### LE-056 · Priority for new bookmarks over bulk background jobs

Title: Priority for new bookmarks over bulk background jobs
Priority: normal
Tracker: Feature
Severity: Medium · Effort: medium · Lens: scale · Feature: Archiving and assets · Status: draft
Root cause: complexity-underestimated · Change: computation, ui · Power user: Performance at power user volume

#### Current behavior
After a user runs 'Create missing HTML snapshots' on a large imported collection, or the bulk 'Create HTML snapshot' or 'Refresh from website' action on 'All N bookmarks' of a search, every bookmark saved afterwards, by them or anyone else on the instance, waits behind that backlog. HTML snapshots are taken one at a time for the whole instance in strict creation order, each allowed up to 120 seconds, so the automatic snapshot of a page saved today is taken only after thousands of older ones, by which time the page may have changed or gone. Metadata, preview image, favicon and Internet Archive tasks share one Huey queue with two worker threads, and the bulk refresh enqueues two tasks per bookmark inside the web request. There is no priority, and no way to cancel a queued backlog: the bookmark details panel even disables 'Create HTML snapshot' while a snapshot is pending.

#### Expected behavior
Bookmarks the user saves now are snapshotted and get their metadata promptly even while a bulk backlog is being worked through, and the user can see and cancel a bulk backlog they started.

#### Context
`_get_next_pending_asset` picks the oldest pending snapshot asset across all users (`bookmarks/services/tasks.py:292-301`); `_process_html_snapshots_task` drains them one by one under a single lock (`tasks.py:303-325`); the per-page timeout is `LD_SINGLEFILE_TIMEOUT_SEC` = 120 (`bookmarks/settings/base.py:350`). New bookmarks queue their snapshot through the same path (`bookmarks/services/bookmarks.py:50`). Huey runs with 2 thread workers (`settings/base.py:178-187`). `refresh_bookmarks_metadata` loops over the selection and enqueues `refresh_metadata` and `load_preview_image` per bookmark in the request (`services/bookmarks.py:198-207`); the scheduling tasks carry `# TODO: Implement bulk task creation` (`tasks.py:155,171,213`). The asset model already has a status field; a priority (or 'user-initiated vs. bulk') marker on assets and ordering newest-created-bookmark first for automatic snapshots would be a contained change. Pending assets are visible to staff only (see LE-006).

Evidence:
- `bookmarks/services/tasks.py:292`: next pending snapshot = oldest by date_created, instance-wide
- `bookmarks/services/tasks.py:303`: single locked loop processes all pending snapshots sequentially
- `bookmarks/settings/base.py:178`: SqliteHuey with 2 thread workers for every background job
- `bookmarks/settings/base.py:350`: up to 120 s per snapshot
- `bookmarks/services/bookmarks.py:198`: bulk refresh enqueues two tasks per bookmark inside the request
- `bookmarks/services/tasks.py:213`: TODO: Implement bulk task creation
- `bookmarks/templates/bookmarks/details/assets.html:40`: Create HTML snapshot disabled while one is pending

Workaround today: Repeating the step by hand, one record at a time: Likely: avoid bulk snapshot or refresh on large selections, or run them in small batches and wait; the instance admin can delete pending assets in the Django admin.

Instances (same root cause):
- HTML snapshot queue: strict FIFO across all users (tasks.py:292)
- Huey task queue: metadata, previews, favicons, Internet Archive behind bulk jobs (settings/base.py:178)
- Bulk refresh enqueues per bookmark inside the request (services/bookmarks.py:198)
- No cancel for a queued bulk backlog

Other readings: The sequential snapshot processing is deliberate (single-file can't run in parallel, tasks.py:274-277); the gap is ordering and cancellation, not parallelism. How long a backlog takes depends on the sites and hardware; no timings were measured. Whether the in-request enqueue loop times out at 60 s for a given collection size was not tested (verified refers to the ordering, which the code shows).

#### Scope
`bookmarks/services/tasks.py`, `services/bookmarks.py`, `BookmarkAsset` (likely a migration for a priority field), bookmark details template; all users of an instance (the queue is shared); web and API (API-created bookmarks use the same path).

#### What Done Looks Like
- [ ] With 5,000 bulk-queued snapshots pending, a newly saved bookmark's automatic snapshot is processed before the remaining bulk items
- [ ] Bulk 'Refresh from website' on 'All N bookmarks' returns within the request timeout for 20,000 bookmarks (tasks are enqueued in a background task or in batches)
- [ ] The user can cancel all of their own pending bulk snapshots in one action; cancelled assets are removed, not marked failed
- [ ] One user's bulk backlog does not stop other users' new bookmarks from being snapshotted in order of saving

<!-- loose-ends key: archiving-assets:scale:background-queue-priority -->

---

### LE-005 · Clean up old snapshots and see archive storage use

Title: Clean up old snapshots and see archive storage use
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: lifecycle · Feature: Archiving and assets · Status: draft
Root cause: never-considered · Change: ui, computation · UI surface: Performance and usage data · Power user: Bulk operations and scale

#### Current behavior
Every 'Create HTML snapshot', bulk snapshot or SingleFile upload adds another asset; older and failed ones stay until the user opens each bookmark and clicks Remove on each asset, confirming every time. There is no 'keep only the latest snapshot' or bulk removal of failed or old snapshots, and the user cannot see how much disk their archive uses, although every asset's file_size is stored.

#### Expected behavior
The user can remove old or failed snapshots across many bookmarks at once (for example keep only the latest per bookmark) and can see the total size of their snapshots and uploads.

#### Context
Remove is one asset at a time: `bookmarks/templates/bookmarks/details/assets.html:21-27`, `views/bookmarks.py:299-301`, `services/assets.py:266-285`. The bulk edit bar (`templates/bookmarks/bulk_edit_bar.html`) has no asset removal. `BookmarkAsset.file_size` is stored (`models.py:143,158-164`) and shown per asset only (`assets.html:13`); no total anywhere. Docs warn the plus image 'Requires more disk space' (`docs/src/content/docs/installation.md:35`). Staff can bulk delete assets in the Django admin (`bookmarks/admin.py`), per the accepted convention.

Evidence:
- `bookmarks/templates/bookmarks/details/assets.html:22`: Remove acts on one asset with a confirm
- `bookmarks/models.py:143`: file_size stored per asset, never totalled
- `bookmarks/services/tasks.py:260`: bulk snapshot creation adds new assets without pruning old ones

Workaround today: Repeating the step by hand, one record at a time: Open each bookmark and remove assets one by one, or (staff) delete assets in the Django admin; check disk use with du on the server.

Instances (same root cause):
- Bulk remove old snapshots (keep latest)
- Bulk remove failed snapshot assets
- Total archive storage per user (models.py:143)

Other readings: Automatic snapshots are created only once per bookmark, so accumulation comes from manual re-snapshots and SingleFile uploads; for most users this is housekeeping. The admin can bulk-delete assets in the Django admin, which per CONTEXT.md caps this at Low.

#### Scope
Bulk edit bar and service, settings page (storage summary); regular users; web. No migration.

#### What Done Looks Like
- [ ] A bulk action removes all but the latest complete snapshot for the selected bookmarks, keeping uploads
- [ ] A bulk action removes failed snapshot assets for the selected bookmarks
- [ ] latest_snapshot remains correct for every affected bookmark after bulk removal
- [ ] The settings page shows the total size and count of the user's snapshots and uploads

<!-- loose-ends key: archiving-assets:lifecycle:prune-old-snapshots -->

---

### LE-006 · Progress of queued snapshot and favicon jobs for regular users

Title: Progress of queued snapshot and favicon jobs for regular users
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: surface · Feature: Archiving and assets · Status: draft
Root cause: admin-only · Change: ui, computation · UI surface: System state and health · Power user: Bulk operations and scale

#### Current behavior
After 'Create missing HTML snapshots' the user sees 'Queued N missing snapshots. This may take a while...' and nothing more; 'refresh favicons' says the same. Snapshots are processed one at a time for the whole instance, so a large queue can take hours, but the only place to see what is pending is the staff-only 'Background tasks' admin page. A regular user cannot tell how many of their snapshots are still pending, done or failed.

#### Expected behavior
The user can see, for their own bookmarks, how many snapshots are pending, complete and failed, and roughly whether processing is moving.

#### Context
Messages only: `bookmarks/views/settings.py:78-93`. Staff view: `bookmarks/admin.py:29-75` (`background_task_view`). Single global sequential processing: `services/tasks.py:274-324` (one lock across all users). Counts are derivable from `BookmarkAsset.status` per owner (`models.py:136-147`); favicon progress is not tracked per job (favicon_file empty vs. set).

Evidence:
- `bookmarks/views/settings.py:89`: only a one-off 'Queued N' message
- `bookmarks/admin.py:61`: background task list is staff-only
- `bookmarks/services/tasks.py:278`: one global lock processes all users' snapshots sequentially
- `bookmarks/templates/bookmarks/details/assets.html:10`: per-asset '(queued)'/'(failed)' only inside each bookmark's details; no aggregate

Workaround today: Admin panel, server shell or logs: Open the Django admin background tasks page (staff only) or spot-check bookmark details for '(queued)'.

Other readings: On a typical single-user instance the user is the admin and can open the admin task list, so this matters mostly on multi-user instances. The admin task list shows raw Huey tasks, not per-asset status, so even the admin gets only a queue length.

#### Scope
Settings page (or a small status block near the archiving buttons); regular users; web. No migration.

#### What Done Looks Like
- [ ] The settings page shows the user's counts of pending, complete and failed snapshots
- [ ] The counts update on reload while processing continues
- [ ] Counts include only the current user's assets
- [ ] Failed count links to the list of affected bookmarks once a search filter exists

<!-- loose-ends key: archiving-assets:surface:snapshot-queue-progress -->

---

### LE-007 · Consistent bulk refresh for favicons and preview images

Title: Consistent bulk refresh for favicons and preview images
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: bulk · Feature: Archiving and assets · Status: draft
Root cause: tech-debt · Change: ui · Power user: Bulk operations and scale

#### Current behavior
Favicons and preview images have mismatched refresh paths. The bulk 'Refresh from website' action reloads title, description and preview image but not the favicon. Favicons can be refreshed only for all bookmarks at once from settings (if LD_ENABLE_REFRESH_FAVICONS is on), or one bookmark at a time by saving its edit form. Preview images have no 'refresh all' and are loaded for the whole collection only at the moment the setting is switched on.

#### Expected behavior
The user can refresh favicons and preview images for a selection (or a whole search result) from the bulk bar, and for all bookmarks from settings, the same way for both.

#### Context
`bookmarks/services/bookmarks.py:198-206` (`refresh_bookmarks_metadata` calls `refresh_metadata` and `load_preview_image`, not `load_favicon`). Refresh-all favicons: `views/settings.py:78-84`, `services/tasks.py:161-173`, gated by `LD_ENABLE_REFRESH_FAVICONS` (`settings/base.py:303`). Previews scheduled only on enabling (`views/settings.py:113-115`) and after import (`services/importer.py:87-88`), and only for bookmarks with no preview.

Evidence:
- `bookmarks/services/bookmarks.py:206`: bulk refresh reloads preview image, not favicon
- `bookmarks/views/settings.py:113`: preview images loaded in bulk only when the setting is switched on

Workaround today: Repeating the step by hand, one record at a time: Toggle the preview images setting off and on to reload missing previews, or open and save each bookmark to refresh its favicon.

Instances (same root cause):
- Bulk refresh skips favicons (services/bookmarks.py:198)
- No refresh-all for preview images (views/settings.py:113)

Other readings: Favicon refresh for all bookmarks may be deliberately admin-gated (LD_ENABLE_REFRESH_FAVICONS) to limit load on the favicon provider; a selection-scoped refresh would be lighter.

#### Scope
`services/bookmarks.py`, settings template and view; regular users; web. No migration.

#### What Done Looks Like
- [ ] The bulk 'Refresh from website' action also reloads favicons when favicons are enabled
- [ ] Settings offers a refresh-all for preview images when previews are enabled
- [ ] Both run as background tasks and do nothing when the feature is disabled

<!-- loose-ends key: archiving-assets:bulk:refresh-favicons-previews -->

---

### LE-011 · Keyboard shortcuts for actions on the focused bookmark

Title: Keyboard shortcuts for actions on the focused bookmark
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: keyboard · Feature: Bookmarks · Status: draft
Root cause: never-considered · Change: ui · Power user: Speed and keyboard efficiency

#### Current behavior
A power user can move through the list with the arrow keys, but to archive, mark read, edit, open details, delete or select the focused bookmark for bulk edit they must reach for the mouse or tab through each link. Mark as read also asks for confirmation every time. The global handler only knows n, s, e and the arrow keys, and there is no shortcut help overlay in the app.

#### Expected behavior
With a bookmark focused, the user can open its details, edit it, archive or unarchive it, toggle read, delete it (with confirmation) and toggle its bulk-selection checkbox from the keyboard, and can see the available shortcuts from within the app.

#### Context
Shortcuts live in one keydown handler (`frontend/shortcuts.js:1`) that already identifies the focused list item for arrow navigation; the single-item actions are form buttons with `name`/`value` in `bookmark_list.html`, so a shortcut can click the matching button in the current item. Documented shortcuts: `docs/src/content/docs/shortcuts.md`. Also filed by the settings-admin audit, where the shortcut list lives (docs/shortcuts.md); merged.

Evidence:
- `bookmarks/frontend/shortcuts.js:13`: only arrow navigation, e, s, n handled
- `bookmarks/templates/bookmarks/bookmark_list.html:118`: mark as read button requires data-confirm each time
- `bookmarks/frontend/shortcuts.js:60`: 'n' hard-codes /bookmarks/new
- `bookmarks/frontend/shortcuts.js:36`: arrow navigation only focuses a link; no item actions
- `docs/src/content/docs/shortcuts.md:8`: only four shortcuts documented, outside the app
- `bookmarks/templates/settings/general.html:61`: only in-app mention of any shortcut
- `bookmarks/frontend/shortcuts.js:59`: last handler in the only global keydown listener; no paging or view-switch keys anywhere in bookmarks/frontend

Workaround today: Browser extensions and bookmarklets: Likely: a link-hint extension such as Vimium to click Archive, Edit or Mark as read on the focused row from the keyboard, or the mouse.

Instances (same root cause):
- Archive/unarchive focused bookmark
- Mark focused bookmark read/unread
- Open details / edit focused bookmark
- Delete focused bookmark
- Select focused bookmark for bulk edit
- Shortcut help overlay
- No shortcut: mark as read
- No shortcut: archive / unarchive
- No shortcut: edit
- No shortcut: open details
- No shortcut: select for bulk edit
- No in-app shortcut help
- 'n' ignores LD_CONTEXT_PATH (bug)
- No shortcut: next / previous page of results
- No shortcut: switch between Bookmarks, Archived, Shared and bundles
- No shortcuts on the Tags and Bundles pages

Other readings: The inventory lists keyboard shortcuts as a global feature under settings-admin; if that audit files a general shortcuts finding, merge this into it. Kept Low because volumes are a few saves per day and the mouse works.

#### Scope
frontend/shortcuts.js, bookmark_list.html, docs shortcuts page. Desktop web, regular users.

#### What Done Looks Like
- [ ] With a bookmark focused via arrow keys, pressing the archive shortcut archives it and focus moves to the next bookmark
- [ ] Shortcuts exist for view details, edit, toggle read and delete (delete still asks to confirm, answerable by keyboard)
- [ ] A shortcut toggles the focused bookmark's bulk checkbox when bulk edit is active
- [ ] Pressing ? shows the list of shortcuts
- [ ] Shortcuts don't fire while typing in an input, select or textarea

<!-- loose-ends key: bookmarks:keyboard:bookmark-action-shortcuts -->

---

### LE-012 · Show modified date on bookmarks

Title: Show modified date on bookmarks
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: surface · Feature: Bookmarks · Status: draft
Root cause: never-considered · Change: ui · UI surface: Data model fields with no UI representation

#### Current behavior
The list can be sorted by "modified", but every row still shows the date added, and the details view shows only the date added, so a user sorting by modified can't see when each bookmark changed. `date_modified` is maintained on every edit, tag change, archive and refresh but isn't rendered in any template. A third field, `date_accessed`, exists on the model but is never written or read.

#### Expected behavior
When the list is sorted by modified date, rows show the modified date; the details view shows both the added and the last modified date.

#### Context
`display_date` is always computed from `date_added` (`views/contexts.py:181-185`); the details template renders only `date_added` (`templates/bookmarks/details/form.html:104`). Sort options include modified asc/desc (`models.py:227-228`).

Evidence:
- `bookmarks/views/contexts.py:181`: display_date always from date_added
- `bookmarks/templates/bookmarks/details/form.html:104`: details shows only Date added
- `bookmarks/models.py:70`: date_modified maintained but not rendered
- `bookmarks/models.py:71`: date_accessed never written or read

Other readings: date_accessed looks like a leftover (tech-debt) rather than tracked data, so it isn't proposed for surfacing; populating it (e.g. last opened) would be a separate feature.

#### Scope
views/contexts.py (BookmarkItem display date), bookmark_list.html, details/form.html. Web, regular users. No migration.

#### What Done Looks Like
- [ ] With sort set to modified, each list row shows its modified date in the user's chosen date format
- [ ] The details view shows "Date modified" alongside "Date added"
- [ ] With other sort orders, the list shows the added date as today

<!-- loose-ends key: bookmarks:surface:modified-date-display -->

---

### LE-026 · Update API docs for tokens and the shared endpoint

Title: Update API docs for tokens and the shared endpoint
Priority: low
Tracker: Support
Severity: Low · Effort: low · Lens: api · Feature: Import, export and API · Status: draft
Root cause: tech-debt · Change: ui · Power user: API and programmatic access

#### Current behavior
The API docs say 'The application automatically generates an API token for each user', but tokens are now created by the user in Settings > Integrations (named, multiple). The public `GET /api/bookmarks/shared/` endpoint, which works without authentication for publicly shared bookmarks, is not documented in api.md.

#### Expected behavior
An integrator reading api.md learns how to create a token and finds every public endpoint, including the shared list and its parameters.

#### Context
Token creation: views/settings.py:203. Shared action: api/routes.py (shared, AllowAny). Singlefile upload is documented in archiving.md only.

Evidence:
- `docs/src/content/docs/api.md:10`: stale statement about auto-generated tokens
- `bookmarks/api/routes.py:89`: shared action exists but is missing from api.md
- `docs/src/content/docs/api.md:34`: list parameters documented: q, limit, offset, modified_since, added_since, bundle only
- `bookmarks/models.py:240`: BookmarkSearch.params also accepts sort, shared, unread; the API builds its query from these (api/routes.py:59)

Instances (same root cause):
- api.md says tokens are generated automatically (api.md:10)
- GET /api/bookmarks/shared/ undocumented (routes.py:89)
- `sort`, `unread` and `shared` list parameters work but are undocumented (api.md:34-40, models.py:240)

#### Scope
docs/src/content/docs/api.md.

#### What Done Looks Like
- [ ] The authentication section explains creating and deleting named tokens
- [ ] GET /api/bookmarks/shared/ is documented with its parameters and unauthenticated behaviour
- [ ] POST /api/bookmarks/singlefile/ is listed in api.md or linked from it

<!-- loose-ends key: import-export-api:api:api-docs-drift -->

---

### LE-030 · Save a shared bookmark to my own collection

Title: Save a shared bookmark to my own collection
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: adjacent · Feature: Sharing and feeds · Status: draft
Root cause: never-considered · Change: ui · Collaboration: Sharing, guest access and live views

#### Current behavior
A logged-in user browsing another user's shared bookmarks who wants to keep one has no action for it: shared items show only View and 'Shared by <user>'. They copy the URL, open Add bookmark, paste it and retype the tags and description they liked.

#### Expected behavior
On a shared bookmark (list and details), a logged-in user can open the Add bookmark form prefilled with its URL, title, description and tags, and save it to their own collection.

#### Context
Shared items render no owner actions (templates/bookmarks/bookmark_list.html:107-112) and the details modal footer is owner-only (templates/bookmarks/details/modal.html:11). The new-bookmark form already accepts `url`, `title`, `description`, `notes` and `tags` as GET parameters (bookmarks/forms.py:62-68), which is what the bookmarklet uses, so the action is a link.

Evidence:
- `bookmarks/templates/bookmarks/bookmark_list.html:107`: shared bookmark actions: only 'Shared by' link
- `bookmarks/templates/bookmarks/details/modal.html:11`: footer actions only when is_editable
- `bookmarks/forms.py:62`: new form prefill from GET params already exists

Workaround today: Copy-paste between records or tools: Copy the shared bookmark's URL, open Add bookmark, paste it and retype tags/description.

Other readings: Sharing is read-only publishing by design (CONTEXT.md); this keeps it read-only and only shortens the viewer's next step.

#### Scope
templates/bookmarks/bookmark_list.html, templates/bookmarks/details/modal.html; logged-in users on /bookmarks/shared; web.

#### What Done Looks Like
- [ ] A shared bookmark not owned by the viewer shows a 'Save' (or 'Add to my bookmarks') action for logged-in users
- [ ] The action opens the new bookmark form prefilled with URL, title, description and tags
- [ ] Guests do not see the action
- [ ] If the viewer already has the URL, the form shows the existing duplicate warning/edit path

<!-- loose-ends key: sharing-feeds:adjacent:save-shared-bookmark -->

---

### LE-031 · Feed URL for the current search, bundle or shared view

Title: Feed URL for the current search, bundle or shared view
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: adjacent · Feature: Sharing and feeds · Status: draft
Root cause: never-considered · Change: ui · Power user: Notification and alert control

#### Current behavior
To get a feed for a search they just ran (a tag, a user's shares, a query), users follow the Integrations page instructions: run the search, copy the `q` parameter from the address bar, and append it to a feed URL by hand. The shared page's RSS autodiscovery link always points to the unfiltered public feed, even when the page is filtered to one user or query, and for logged-in users it omits their non-public shared bookmarks. The bookmark list and bundles have no feed link.

#### Expected behavior
From a filtered bookmark list, a bundle, or the shared page, the user can copy a feed URL that reproduces what they are looking at.

#### Context
Integrations help: "You can get an example by doing a search in the bookmarks view and then copying the parameter from the URL" (templates/settings/integrations.html:212-213). `shared` view sets `rss_feed_url` to the bare public feed (bookmarks/views/bookmarks.py:141), rendered as `<link rel=alternate>` (templates/shared/head.html:57). Feeds already accept q, user, unread, shared and bundle, so the link is a URL built from the current search.

Evidence:
- `bookmarks/templates/settings/integrations.html:212`: users told to copy the q parameter from the URL by hand
- `bookmarks/views/bookmarks.py:141`: rss_feed_url ignores the current search

Workaround today: Copy-paste between records or tools: Run the search, copy the q parameter from the address bar, URL-encode it and append it to the feed URL from Integrations.

Instances (same root cause):
- /bookmarks/shared autodiscovery link ignores ?user= and ?q=
- /bookmarks list: no feed link for the current query
- bundles: no feed link (see sharing-feeds:api:bundle-feed for the bundle param itself)

#### Scope
bookmarks/views/bookmarks.py, templates/shared/head.html, list/bundle templates; logged-in users and guests; web, RSS.

#### What Done Looks Like
- [ ] The shared page's feed link carries the current q and user parameters
- [ ] A logged-in user on a filtered list sees a 'Feed for this view' (copy) action that includes their feed key and the current filters
- [ ] Opening the copied URL in a feed reader returns the same bookmarks as the view (subject to the feed limit)
- [ ] Guests only ever get public feed URLs, never a feed key

<!-- loose-ends key: sharing-feeds:adjacent:feed-link-current-view -->

---

### LE-033 · Self-serve username, email and account deletion

Title: Self-serve username, email and account deletion
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: self-serve · Feature: Settings and administration · Status: draft
Root cause: admin-only · Change: ui

#### Current behavior
A regular user can change their password and preferences, but cannot change their username (shown to others as 'Shared by <username>' and used in ?user= filters), set an email, or delete their own account and data. The docs place 'user self-management' in the Django admin, which only staff can open.

#### Expected behavior
A regular user can edit their username and email and delete their own account (with confirmation) from Settings.

#### Context
docs/src/content/docs/admin.md: "The admin app provides several features that are not available in the linkding UI: User management and user self-management". Settings shows only a 'Change password' link (templates/settings/general.html:15). Account fields are editable only in `AdminCustomUser` (bookmarks/admin.py:301). Deleting the User cascades to bookmarks, tags, tokens via existing FKs.

Evidence:
- `bookmarks/templates/settings/general.html:15`: only a Change password link for account data
- `bookmarks/admin.py:301`: user fields editable only in the Django admin
- `docs/src/content/docs/admin.md:10`: self-management documented as an admin-app feature

Workaround today: Support tickets: Ask the instance admin to rename or delete the account in the Django admin.

Other readings: CONTEXT.md says admin-only tasks are a convenience, and the admin is usually the main user, so this matters only for other users on shared instances; rare per user. Usernames may be intentionally stable because they appear in shared URLs.

#### Scope
bookmarks/views/settings.py, forms.py, templates/settings/general.html; regular users on multi-user instances; web.

#### What Done Looks Like
- [ ] Settings lets a user change their username, with uniqueness validation
- [ ] Settings lets a user set or change their email
- [ ] A user can delete their own account after re-entering their password; their bookmarks, tags, bundles, assets and tokens are removed
- [ ] The last superuser cannot delete their own account this way
- [ ] OIDC/proxy-auth users see these fields as read-only where the identity provider owns them

<!-- loose-ends key: settings-admin:self-serve:account-self-management -->

---

### LE-034 · Instance defaults for new users' profile settings

Title: Instance defaults for new users' profile settings
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: customization · Feature: Settings and administration · Status: draft
Root cause: never-considered · Change: ui, computation · Power user: Collaboration at power user scale

#### Current behavior
An admin who adds family members or colleagues gets each new user with model defaults (favicons off, sharing off, 30 per page, no custom CSS or auto-tagging rules). To give everyone the same setup, the admin logs in as or walks each user through Settings, or edits each profile inline in the Django admin.

#### Expected behavior
An admin can choose a profile whose settings new users start with.

#### Context
Profiles are created with field defaults in the `create_user_profile` post_save handler (bookmarks/models.py:474-478). `GlobalSettings.guest_profile_user` (bookmarks/models.py:555) already uses one user's profile as the template for guests (bookmarks/middlewares.py:39-43); a sibling 'new user profile template' setting can copy that profile's fields on creation, including for OIDC-created users.

Evidence:
- `bookmarks/models.py:474`: new profile created with hard-coded model defaults
- `bookmarks/models.py:555`: guest_profile_user: existing precedent of a profile used as a template

Workaround today: Re-entering or rebuilding from scratch: Set the same preferences again for each new user, by hand or in the Django admin profile inline.

Other readings: Single-user instances never need this; CONTEXT.md de-emphasises team needs. Whether personal settings such as custom CSS should be copied is a design choice.

#### Scope
GlobalSettings (migration), GlobalSettingsForm, create_user_profile signal, settings template; superusers; web.

#### What Done Looks Like
- [ ] Global settings has a 'Default profile for new users' choice
- [ ] A user created afterwards (admin, OIDC, auth proxy) starts with that profile's display, sharing and default settings
- [ ] Users can still change their own settings afterwards; existing users are unaffected
- [ ] When unset, behaviour is unchanged

<!-- loose-ends key: settings-admin:customization:new-user-default-settings -->

---

### LE-035 · Revisit dismissed release and migration notices

Title: Revisit dismissed release and migration notices
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: surface · Feature: Settings and administration · Status: draft
Root cause: never-considered · Change: ui · UI surface: Notifications and communication state

#### Current behavior
Upgrade notices are shown as toasts at the top of the page (for example the new search engine notice that explains how to switch back to legacy search). Once a user clicks the close button, the message is gone from the UI for good, even though the row stays in the database with `acknowledged=True`. A user who dismissed it and later hits the problem it described has no way to read it again.

#### Expected behavior
A user can see past notices (e.g. a list in Settings > About) after dismissing them.

#### Context
Toast model with `acknowledged` flag (bookmarks/models.py:485-489); acknowledge only flips the flag (bookmarks/views/toasts.py:8-12); layout renders only unacknowledged toasts (templates/shared/layout.html:10-24). Toasts are created by migrations, e.g. bookmarks/migrations/0050_new_search_toast.py:13-18. Only staff can see acknowledged toasts, in AdminToast (bookmarks/admin.py:310).

Evidence:
- `bookmarks/models.py:485`: Toast rows kept with acknowledged flag
- `bookmarks/views/toasts.py:8`: acknowledge hides the toast; no read path afterwards
- `bookmarks/migrations/0050_new_search_toast.py:13`: notice with actionable advice (legacy search) delivered only as a toast

Workaround today: External docs (Notion, Google Docs, Word): Look up the release notes on GitHub to find the advice the toast gave.

Other readings: The CHANGELOG and release notes carry the same information, so this is polish.

#### Scope
templates/settings/general.html (About section), views/settings.py; all users; web.

#### What Done Looks Like
- [ ] Settings lists the user's past notices, newest first, including acknowledged ones
- [ ] Dismissing a toast still hides it from the page header
- [ ] Notices with no rows show an empty state

<!-- loose-ends key: settings-admin:surface:dismissed-toast-history -->

---

### LE-042 · Date range filter for bookmark search

Title: Date range filter for bookmark search
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: search · Feature: Search and bundles · Status: draft
Root cause: never-considered · Change: ui, computation · Power user: Advanced search and filtering

#### Current behavior
A user looking for "the article I saved last spring" in a collection of thousands can only sort by date and page through. The search syntax has no date terms, the UI has no date filter, and bundles can't be limited by date. `added_since` and `modified_since` exist as URL/API parameters, but only as lower bounds, undocumented for the UI, and not available in bundles.

#### Expected behavior
The user can restrict a search (and a bundle) to bookmarks added or modified within a date range.

#### Context
`BookmarkSearch.params` includes `added_since` and `modified_since` (`models.py:239-248`), applied in `_base_bookmarks_query` (`queries.py:238-248`), documented only for the API (`docs/api.md` list parameters). No upper bound exists. Search syntax (`docs/search.md`) has no date expressions; `SpecialKeywordExpression` handles only unread/untagged (`queries.py:90-98`).

Evidence:
- `bookmarks/queries.py:238-248`: only added_since/modified_since lower bounds
- `bookmarks/queries.py:90-98`: special keywords limited to unread and untagged
- `docs/src/content/docs/search.md`: no date expressions in search syntax

Workaround today: Repeating the step by hand, one record at a time: Sort by date added and page through, or hand-edit ?added_since= in the URL (lower bound only).

Other readings: Sorting by date may be judged sufficient for a minimal tool; the API's added_since suggests date filtering is already considered useful for integrations.

#### Scope
bookmarks/models.py (BookmarkSearch), queries.py, search parser or search UI, BookmarkBundle (if bundles get it), docs/search.md; web, API, feeds. Bundle support needs a migration.

#### What Done Looks Like
- [ ] A search can be limited to bookmarks added between two dates
- [ ] The date restriction is kept in the URL so the result can be bookmarked
- [ ] The date restriction is documented in docs/search.md
- [ ] Combining a date range with tags and words returns only bookmarks satisfying all

<!-- loose-ends key: search-bundles:search:date-range-filter -->

---

### LE-043 · Touch and keyboard reordering for bundles

Title: Touch and keyboard reordering for bundles
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: mobile · Feature: Search and bundles · Status: draft · UNVERIFIED
Root cause: never-considered · Change: ui

#### Current behavior
Bundles can only be reordered by HTML5 drag and drop on the Bundles page. On touch devices (the PWA on a phone) and for keyboard users there is no move up/down control, so the bundle order can't be changed there.

#### Expected behavior
A user can reorder bundles on a phone and from the keyboard, e.g. with move up/down buttons.

#### Context
`templates/bundles/index.html:27` sets `draggable="true"` and the inline script uses dragstart/dragend/dragenter only (`:59-120`); no touch handlers or buttons. The backend already supports arbitrary positions (`views/bundles.py:31-35`, `services/bundles.py:17-28`) and the API accepts `order`. The inventory's "move up/down" refers to this drag reorder; no buttons exist.

Evidence:
- `bookmarks/templates/bundles/index.html:27`: rows are draggable=true, only reorder mechanism
- `bookmarks/templates/bundles/index.html:66-72`: only mouse drag event listeners

Workaround today: Switching device, screen size or interface: Reorder on a desktop browser, or set `order` via the bundles API.

Other readings: Some mobile browsers now map long-press to HTML5 drag, so reordering may work on some phones; not checked in a browser.

Unverified: absence could not be confirmed from the code; check before building.

#### Scope
bookmarks/templates/bundles/index.html; web (mobile, keyboard). No backend change, no migration.

#### What Done Looks Like
- [ ] Each bundle row has controls to move it up and down that work by tap and by keyboard
- [ ] The first bundle has no 'up' and the last no 'down' control
- [ ] Reordering via the controls persists and is reflected in the bundle sidebar

<!-- loose-ends key: search-bundles:mobile:reorder-bundles-touch -->

---

### LE-048 · Open all bookmarks in the current view or selection

Title: Open all bookmarks in the current view or selection
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: bulk · Feature: Bookmarks · Status: draft
Root cause: never-considered · Change: ui

#### Current behavior
A user who keeps a bundle or tag of links they open together (a morning reading set, a project's dashboards) has to click each link in turn. The bulk bar has archive, delete, tag, read, share, refresh and snapshot actions, but nothing to open the selected bookmarks. A community bookmarklet exists only to open every link on the current linkding page in new tabs.

#### Expected behavior
With bookmarks selected (or for the current page of a search or bundle), the user can open them all in new tabs in one action, with a confirmation above a sensible count.

#### Context
Bulk actions are listed in `bookmarks/templates/bookmarks/bulk_edit_bar.html:10-25` and dispatched server-side; an 'open' action would be client-side only. Pop-up blockers allow multiple `window.open` calls only from one user gesture in some browsers, so a confirmation step that triggers the opens is needed.

Evidence:
- `docs/src/content/docs/community.md:59`: 'Open all links bookmarklet': opens all links on the current linkding page in new tabs
- `bookmarks/templates/bookmarks/bulk_edit_bar.html:10`: bulk actions: archive, delete, tag, read, share, refresh, snapshot; no open

Workaround today: Browser extensions and bookmarklets: Install the community 'Open all links' bookmarklet and click it on a filtered linkding page, or middle-click each link.

Other readings: Can be read as browser territory (middle-click each link); the community bookmarklet shows users want it in one step.

#### Scope
`bulk_edit_bar.html` and the bulk-edit front-end component. Regular users; desktop web (on mobile, multi-tab open is limited by the browser).

#### What Done Looks Like
- [ ] Selecting 2+ bookmarks shows an 'Open' action that opens each selected URL in a new tab
- [ ] Above a threshold (for example 10) the user confirms first
- [ ] Opening marks nothing as read unless the user enabled that elsewhere
- [ ] If the browser blocks some tabs, the user is told

<!-- loose-ends key: bookmarks:bulk:open-all-links -->

---

### LE-053 · Bookmark counts for searches, filters and bundles

Title: Bookmark counts for searches, filters and bundles
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: surface · Feature: Bookmarks · Status: draft
Root cause: never-considered · Change: ui, computation · UI surface: Relationship and association data

#### Current behavior
A user who searches, filters to unread or opens a bundle can't see how many bookmarks matched; they see pages of results with numbered links. The total is computed on every list load (the paginator's count) and rendered, but only inside the bulk-edit bar's 'All N bookmarks' checkbox, which appears after entering bulk mode and selecting a whole page, and in the bundle editor's preview ('Found N bookmarks matching this bundle'). The Bundles page lists bundle names only, with no count, and the reading-list backlog (unread count) is nowhere.

#### Expected behavior
The bookmark list shows how many bookmarks match the current view (search, filters, bundle, archived, shared), and the Bundles page shows how many bookmarks each bundle holds.

#### Context
Total computed at `bookmarks/views/contexts.py:220-222` (`bookmarks_total = paginator.count`), already in the page (`templates/bookmarks/bookmark_list.html:10` as data attribute, `templates/bookmarks/bulk_edit_bar.html:40`). Bundle preview already shows a count (`templates/bundles/preview.html:5`). Bundles index queries bundles only (`views/bundles.py:16-19`, `templates/bundles/index.html:33`). The Tags page already shows per-tag counts (`views/tags.py:30`, `templates/tags/index.html:97`), the pattern to copy. Search for other read paths: `grep -rn bookmarks_total bookmarks/templates` hits only the bulk bar, the data attribute and the bundle preview.

Evidence:
- `bookmarks/views/contexts.py:222`: bookmarks_total computed on every list load
- `bookmarks/templates/bookmarks/bulk_edit_bar.html:40`: total shown only in bulk select-across
- `bookmarks/views/bundles.py:17`: Bundles page loads bundles without counts
- `bookmarks/templates/bundles/preview.html:5`: count exists only in the bundle editor preview

Workaround today: Other: Enter bulk edit, select the page, and read the 'All N bookmarks' label, or open a bundle's edit form to see its preview count.

Instances (same root cause):
- Search/filter/bundle result total (contexts.py:222)
- Per-bundle bookmark count on the Bundles page (bundles.py:17)

Other readings: A count line may have been left out to keep the list minimal; it could be shown only when a search or filter is active. Per-bundle counts run one query per bundle, which needs care on large collections.

#### Scope
bookmark_list.html or search.html (count line), views/bundles.py and bundles/index.html (per-bundle count via the existing bundle query); regular users; web. No migration.

#### What Done Looks Like
- [ ] The bookmark list shows 'N bookmarks' for the current search, filters and bundle, matching the bulk bar's total
- [ ] An empty result shows 0 rather than nothing
- [ ] The Bundles page shows each bundle's bookmark count, equal to what the bundle preview reports
- [ ] The Bundles page loads in comparable time with 50 bundles over 10,000 bookmarks

<!-- loose-ends key: bookmarks:surface:result-counts -->

---

### LE-054 · Account identity and sign-in details in Settings

Title: Account identity and sign-in details in Settings
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: surface · Feature: Settings and administration · Status: draft
Root cause: never-considered · Change: ui · UI surface: User account and profile data

#### Current behavior
The Settings page's Profile section offers only 'Change password'. A user never sees which account they are signed in as (username, or the email claim used as username with OIDC), when they last signed in, when the account was created, or whether they are an admin. Staff users who are not superusers have Django admin access but no Admin link in the menu. On a shared instance, someone who signs in through OIDC or an auth proxy can't confirm which linkding account the identity mapped to, which is the name other users see on shared bookmarks.

#### Expected behavior
Settings shows the signed-in username, the sign-in method, the account's role (admin or regular user), the account creation date and the last sign-in time, and staff users get the Admin link they can already use.

#### Context
Django's User stores username, date_joined, last_login (updated on each login by contrib.auth's update_last_login signal), is_staff and is_superuser; they are editable only in `AdminCustomUser` (`bookmarks/admin.py:301`). Settings Profile section: `templates/settings/general.html:12-16`. Admin link gated on `is_superuser` (`templates/shared/nav_menu.html:40,100`) while Django admin admits `is_staff`. The username is rendered only as 'Shared by <username>' on other users' shared bookmarks (`templates/bookmarks/bookmark_list.html:111`). OIDC username claim: `bookmarks/settings/base.py:228`. Search: `grep -rn 'last_login\|date_joined\|user.username\|is_staff' bookmarks/templates` finds no settings or nav use. Related: LE-033 asks for editing these fields; this finding is only about seeing them.

Evidence:
- `bookmarks/templates/settings/general.html:14`: Profile section shows only a Change password link
- `bookmarks/templates/shared/nav_menu.html:40`: Admin link only for superusers, not staff
- `bookmarks/admin.py:301`: account fields visible only in the Django admin
- `bookmarks/settings/base.py:228`: OIDC maps the email claim to the username, never shown back

Instances (same root cause):
- Username / sign-in identity
- last_login and date_joined
- Role (is_superuser / is_staff) and Admin link for staff

Other readings: On a single-user instance this is trivia; it matters on shared instances with SSO. Showing the previous sign-in is a lightweight check for unexpected access, but linkding stores no per-session list, so a full 'your sessions' view would need new tracking (out of scope here). Changing the password already ends other sessions via Django's PasswordChangeView.

#### Scope
templates/settings/general.html (Profile section), templates/shared/nav_menu.html; all signed-in users; web. No migration.

#### What Done Looks Like
- [ ] Settings > Profile shows the signed-in username and whether the account is an admin
- [ ] Settings > Profile shows the account creation date and the previous sign-in time
- [ ] Users signed in via OIDC or an auth proxy see which method was used
- [ ] A staff user who is not a superuser sees an Admin menu link

<!-- loose-ends key: settings-admin:surface:account-identity -->

---

### LE-055 · Show the instance's upload size limit before uploading

Title: Show the instance's upload size limit before uploading
Priority: low
Tracker: Feature
Severity: Low · Effort: low · Lens: surface · Feature: Platform · Status: draft · UNVERIFIED
Root cause: never-considered · Change: ui, api · UI surface: System state and health

#### Current behavior
An admin can cap POST bodies with LD_REQUEST_MAX_CONTENT_LENGTH, which the uwsgi server enforces before Django sees the request. A user who uploads a file to a bookmark, uploads a bookmark export to import, or sends a SingleFile snapshot over the limit gets a server-level rejection with no explanation, and nothing on the upload button or the import form tells them a limit exists or what it is. PDF snapshots over LD_SNAPSHOT_PDF_MAX_SIZE fail the same way (covered by LE-002).

#### Expected behavior
Where the user uploads a file (asset upload, import), they can see the maximum size the instance accepts, and an oversized upload gets a message naming the limit.

#### Context
`uwsgi.ini:33-35` (`limit-post` from LD_REQUEST_MAX_CONTENT_LENGTH); documented in `docs/src/content/docs/options.md:92-96`. The value is not read in Django settings (`grep -rn REQUEST_MAX_CONTENT bookmarks` returns nothing), so surfacing it needs it read into settings first. Upload paths: `views/bookmarks.py:287-296` (asset upload), `views/settings.py:243` (import), `api/routes.py:137` (singlefile). Asset upload is already gated by LD_DISABLE_ASSET_UPLOAD, so the pattern of reading an upload setting into the view exists. The exact response a browser shows on a uwsgi limit-post rejection was not reproduced.

Evidence:
- `uwsgi.ini:33`: limit-post enforced at the server, outside the app
- `docs/src/content/docs/options.md:92`: documented as an admin option only
- `bookmarks/views/bookmarks.py:287`: upload view has no size hint or check

Instances (same root cause):
- Asset upload
- Bookmark import file
- SingleFile upload via API

Other readings: Default is no limit, so this affects only instances where the admin set one; the admin may consider the limit an infrastructure detail.

Unverified: absence could not be confirmed from the code; check before building.

#### Scope
bookmarks/settings/base.py (read the env var), details/assets.html upload button, settings import form; regular users; web and API error message. No migration.

#### What Done Looks Like
- [ ] When LD_REQUEST_MAX_CONTENT_LENGTH is set, the asset upload and import forms state the maximum file size
- [ ] Selecting a file larger than the limit shows a message naming the limit before upload
- [ ] When the variable is unset, no limit text is shown

<!-- loose-ends key: platform:surface:upload-size-limit -->

---

### LE-013 · Add several URLs at once

Title: Add several URLs at once
Priority: low
Tracker: Feature
Severity: Low · Effort: medium · Lens: bulk · Feature: Bookmarks · Status: draft
Root cause: never-considered · Change: ui · Power user: Bulk operations and scale

#### Current behavior
A user with a list of links (from a text file, a chat, or a research session) adds them one at a time through the new-bookmark form, or builds a Netscape HTML file to import. The form takes a single URL (`BookmarkForm.url`), and the API has no batch create.

#### Expected behavior
The user can paste several URLs (one per line), optionally give tags to apply to all of them, and save them in one step; existing URLs are reported as already bookmarked rather than overwritten, and titles are fetched in the background.

#### Context
`create_bookmark` already handles one URL, metadata and tags (`services/bookmarks.py:12`); the importer batches creates (`services/importer.py`) and could be reused. Bulk tag after creating is possible today via the bulk bar.

Evidence:
- `bookmarks/forms.py:33`: single url field
- `bookmarks/views/bookmarks.py:221`: new() creates one bookmark per submit
- `docs/src/content/docs/community.md:35`: feed2linkding adds many URLs via the API, the same loop users write to add a list

Workaround today: Custom scripts and scheduled jobs: Likely: loop over the list with the REST API POST /api/bookmarks/, or hand-build a Netscape HTML file and import it.

Other readings: Netscape HTML import is the documented bulk-create path and belongs to import-export; this finding only covers the quick 'paste a list' case. May be judged out of scope for a minimal product.

#### Scope
New form/view (or a mode of bookmarks/new), services/bookmarks.py or importer reuse, background metadata loading. Web, regular users.

#### What Done Looks Like
- [ ] Pasting 20 URLs, one per line, into the multi-add form creates 20 bookmarks
- [ ] Tags entered once are applied to every created bookmark
- [ ] URLs already bookmarked are listed as skipped and their existing data is unchanged
- [ ] Invalid lines are reported without blocking the valid ones
- [ ] Titles and descriptions are loaded in the background, so the request returns without waiting for each site

<!-- loose-ends key: bookmarks:bulk:add-multiple-urls -->

---

### LE-020 · Import from other services' native formats

Title: Import from other services' native formats
Priority: low
Tracker: Feature
Severity: Low · Effort: medium · Lens: import-export · Feature: Import, export and API · Status: draft
Root cause: intentional-scope · Change: computation

#### Current behavior
Only Netscape HTML is accepted. Users migrating from services whose exports are CSV or JSON (e.g. Pocket) need a separate community migration tool. Code: the import view passes the file straight to the Netscape parser; there is no format detection.

#### Expected behavior
A user can import the common exports of other bookmark and read-later services (CSV, JSON) directly, keeping tags, dates and read state.

#### Context
docs/community.md lists Pocket2Linkding, a standalone migration tool, which shows the demand. CONTEXT.md names Netscape HTML as the accepted convention, so this is an addition, not a fix.

Evidence:
- `bookmarks/views/settings.py:257`: content always parsed as Netscape HTML
- `docs/src/content/docs/community.md:47`: Pocket2Linkding community tool exists for migration

Workaround today: Custom scripts and scheduled jobs: Run a community converter such as Pocket2Linkding (which exists to keep Pocket's dates and tags), or convert a CSV to Netscape HTML with a script before importing.

Other readings: CONTEXT.md says import and export use Netscape HTML; this may be a deliberate boundary with migration left to community tools. Filed Low for that reason.

#### Scope
bookmarks/services/parser.py and importer.py, import form; regular users on web.

#### What Done Looks Like
- [ ] The import form accepts at least one CSV-based export format and maps URL, title, tags, date added and read state
- [ ] An unrecognised file produces a clear error naming the supported formats
- [ ] Netscape HTML import behaves exactly as before

<!-- loose-ends key: import-export-api:import-export:import-formats -->

---

### LE-032 · Per-bookmark choice between instance-only and public sharing

Title: Per-bookmark choice between instance-only and public sharing
Priority: low
Tracker: Feature
Severity: Low · Effort: medium · Lens: team · Feature: Sharing and feeds · Status: draft
Root cause: intentional-scope · Change: ui, api · Collaboration: Sharing, guest access and live views · Power user: Collaboration at power user scale

#### Current behavior
Whether a shared bookmark is visible to guests is a single profile switch (`enable_public_sharing`). A user who wants most shares visible only to people on the instance, but a few public (for example a public reading list), must choose: turn public sharing on and expose every shared bookmark to the internet, or keep it off and publish nothing.

#### Expected behavior
A user can mark an individual shared bookmark (or set of bookmarks) as public or instance-only.

#### Context
Bookmark has a single `shared` boolean (bookmarks/models.py:68). Public visibility is decided by the owner's profile in `query_shared_bookmarks` (bookmarks/queries.py:53-55) and `access.bookmark_read` (bookmarks/views/access.py:14-19). Would need a visibility field on Bookmark, form and bulk-edit options, and query changes.

Evidence:
- `bookmarks/models.py:68`: single shared boolean on Bookmark
- `bookmarks/queries.py:53`: public filter is the owner's profile flag, not per bookmark
- `bookmarks/models.py:440`: enable_public_sharing is a profile-wide switch

Workaround today: Shared logins or duplicate accounts: Run a second linkding account (or instance) used only for public bookmarks, and copy bookmarks into it (likely).

Other readings: Likely a deliberate simplification consistent with linkding's minimalism (CONTEXT.md). Only matters on multi-user instances that also enable public sharing. A tag-based workaround does not exist because the public flag is not filterable per bookmark.

#### Scope
Bookmark model (migration), queries.py, access.py, bookmark form and bulk edit, feeds; regular users and guests; web, RSS, API.

#### What Done Looks Like
- [ ] A shared bookmark can be set to instance-only or public individually
- [ ] Guests and the public feed see only public bookmarks; logged-in users see both
- [ ] Bulk edit can set the visibility of a selection
- [ ] Existing shared bookmarks keep their current effective visibility after migration

<!-- loose-ends key: sharing-feeds:team:per-bookmark-visibility -->

---

### LE-044 · Hand over a departing user's bookmarks

Title: Hand over a departing user's bookmarks
Priority: low
Tracker: Feature
Severity: Low · Effort: medium · Lens: team · Feature: Settings and administration · Status: draft
Root cause: never-considered · Change: ui, computation · Collaboration: Assignment, ownership and delegation

#### Current behavior
On a shared instance (a family or a small group), when the admin deletes a user, every bookmark, tag, bundle and snapshot they owned is deleted with them, including bookmarks they shared that others rely on. Nothing in the UI or the admin moves a user's bookmarks to another account first. The admin can't export another user's bookmarks either: export works only for the logged-in user, so the practical path is to log in as the departing user, export, log in as the recipient and import, which loses snapshots.

#### Expected behavior
Before or while removing a user, the admin can transfer that user's bookmarks (with tags, notes and assets) to another account, or keep their shared bookmarks available under another owner.

#### Context
Bookmark, Tag and BookmarkBundle have `owner = ForeignKey(User, on_delete=models.CASCADE)` (bookmarks/models.py:24, :72, :218), and assets cascade from bookmarks (models.py:140). The Django admin shows owner as a list filter (bookmarks/admin.py:122) but offers no reassign action; no code changes `owner` after creation (grepped `owner =`, transfer, reassign: only creation paths in services/bookmarks.py:28, services/bundles.py:7, forms.py:152). Export is scoped to request.user (bookmarks/views/settings.py:278).

Evidence:
- `bookmarks/models.py:72`: Bookmark.owner on_delete=CASCADE
- `bookmarks/models.py:24`: Tag.owner on_delete=CASCADE
- `bookmarks/admin.py:122`: owner is a filter only; no reassign action
- `bookmarks/views/settings.py:278`: export covers the logged-in user only

Workaround today: Shared logins or duplicate accounts: Log in as the departing user (resetting their password if needed), export bookmarks to HTML, log in as the recipient and import; snapshots and bundles are lost (likely).

Other readings: On the typical single-user instance this never comes up. It matters on family or small-group instances, which the sharing features exist for. The admin could also be expected to use full_backup and a manual database edit; that is the workaround, not a fix.

#### Scope
bookmarks/admin.py (an admin action on users or bookmarks), services for moving tags with de-duplication by name; instance admins on multi-user instances; web (admin).

#### What Done Looks Like
- [ ] An admin can move all bookmarks of user A to user B, with tags merged by name and notes and assets kept
- [ ] Bookmarks whose URL B already has are merged or reported, not duplicated silently
- [ ] Deleting a user whose bookmarks were moved leaves the moved bookmarks intact
- [ ] The admin docs describe the hand-over

<!-- loose-ends key: settings-admin:team:transfer-user-bookmarks -->

---

### LE-046 · Reminders or digest for read-later bookmarks

Title: Reminders or digest for read-later bookmarks
Priority: low
Tracker: Feature
Severity: Low · Effort: medium · Lens: notifications · Feature: Bookmarks · Status: draft
Root cause: intentional-scope · Change: computation, ui

#### Current behavior
A user who saves links 'to read later' (unread, or a tag such as #toread) is never reminded of them; the pile grows unseen unless they open the Unread filter. linkding sends no email and has no digest or reminder. The unread RSS feed lists the items, but only for users with a feed reader, and it doesn't resurface old ones. linkding-reminder exists in the community list to email a reminder for links with a given tag.

#### Expected behavior
A user can opt in to a periodic reminder of their unread or tagged bookmarks (for example a weekly digest of the oldest unread items), through a channel they already check.

#### Context
No email setup in the code: no `EMAIL_*` settings in `bookmarks/settings/base.py` and no `send_mail` anywhere. The unread feed exists (`bookmarks/urls.py:103`) and is the cheapest native step: a feed of 'oldest unread' or a random unread sample would let feed readers act as the reminder without email.

Evidence:
- `docs/src/content/docs/community.md:45`: linkding-reminder: emails a reminder for links with a specific tag
- `bookmarks/urls.py:103`: unread feed exists, the only native resurfacing channel
- `bookmarks/settings/base.py:225`: settings configure OIDC etc. but no EMAIL_* backend anywhere

Workaround today: Custom scripts and scheduled jobs: Run linkding-reminder on a schedule to email links carrying a chosen tag, or subscribe to the unread RSS feed in a feed reader; otherwise open the Unread filter by habit.

Other readings: Notifications are de-emphasised in CONTEXT.md (no notification system by design), so this may be a deliberate omission; it is filed Low only because a community tool built for it is proven demand. The feed-based variant avoids adding email to the product.

#### Scope
Settings (opt-in, schedule), a periodic Huey task, email configuration for the instance, or alternatively a new feed variant in `bookmarks/feeds.py`. Regular users; web.

#### What Done Looks Like
- [ ] A user can opt in to a reminder of unread (or a chosen tag's) bookmarks and choose a frequency
- [ ] The reminder lists the bookmarks with links back to them and a way to mark them read
- [ ] Users who don't opt in receive nothing; instances without mail configured hide the option
- [ ] The digest covers only the user's own bookmarks

<!-- loose-ends key: bookmarks:notifications:read-later-reminder -->

---

### LE-047 · Auto-add bookmarks from subscribed web feeds

Title: Auto-add bookmarks from subscribed web feeds
Priority: low
Tracker: Feature
Severity: Low · Effort: medium · Lens: recurring · Feature: Import, export and API · Status: draft
Root cause: intentional-scope · Change: computation, ui

#### Current behavior
A user who wants every item from a blog or link-blog feed saved as a bookmark has to add each one by hand. linkding consumes no feeds: it only publishes them. feed2linkding is a community CLI that reads a web feed and posts every item link to the API, run on a schedule.

#### Expected behavior
A user can subscribe to a feed URL with default tags (and unread state), and new items are added as bookmarks periodically, without duplicates.

#### Context
Feeds are output only (`bookmarks/feeds.py`, routes at `bookmarks/urls.py:102-109`). There are no periodic tasks (`services/tasks.py:327` is only on_startup). Creating bookmarks with merge-by-URL already exists (`services/bookmarks.py:12`), so duplicates are handled.

Evidence:
- `docs/src/content/docs/community.md:35`: feed2linkding: CLI that adds all web feed item links via the API
- `bookmarks/urls.py:102`: feeds are published only; nothing reads feeds in

Workaround today: Zapier, Make, n8n or similar glue: Run feed2linkding from cron (or an n8n/Zapier RSS-to-HTTP flow) that posts each new feed item to POST /api/bookmarks/.

Other readings: Recurring is de-emphasised and linkding is not a feed reader, so this is plausibly out of scope; filed Low because a community tool exists only for it. Webhooks (LE-025) would not help here; this is inbound.

#### Scope
New subscription model and settings UI, a periodic Huey task, feed parsing dependency. Regular users; web and API. Migration needed.

#### What Done Looks Like
- [ ] A user can add, edit and remove feed subscriptions with default tags
- [ ] New feed items become bookmarks on the next run; already saved URLs are not duplicated
- [ ] A subscription that fails to fetch shows its last error and time
- [ ] Removing a subscription keeps the bookmarks it created

<!-- loose-ends key: import-export-api:recurring:feed-subscription-import -->

---

### LE-049 · Tag suggestions when saving a bookmark

Title: Tag suggestions when saving a bookmark
Priority: low
Tracker: Feature
Severity: Low · Effort: medium · Lens: adjacent · Feature: Bookmarks · Status: draft
Root cause: never-considered · Change: computation, ui, api

#### Current behavior
When saving a page, the only tag help is autocomplete of names the user types and the 'Auto tags' hint, which shows only what the user's own hand-written auto-tagging rules produce for the URL. Nothing proposes tags from the user's history (tags used on other bookmarks from the same site) or from the page itself. Community tools fill this: linkding-bot generates tags and notes with AI, and an iOS Shortcut pulls previously used tags to pick from at save time.

#### Expected behavior
When adding a bookmark, the user sees a few suggested tags (for example tags they used on other bookmarks from the same domain, or keywords from the page metadata) and can add them with one click.

#### Context
The check endpoint returns only rule-based `auto_tags` (`bookmarks/api/routes.py:117-131`), shown as a hint in `templates/bookmarks/form.html:173-181`. The same endpoint is called on URL entry, so it is the natural place to return suggestions; a 'tags of same-domain bookmarks' query is a simple aggregation over the user's bookmarks.

Evidence:
- `docs/src/content/docs/community.md:39`: linkding-bot: generates tags and notes with AI
- `docs/src/content/docs/community.md:56`: iOS Shortcut that pulls previously used tags for tagging at creation
- `bookmarks/api/routes.py:120`: check returns auto_tags from user rules only
- `bookmarks/templates/bookmarks/form.html:173`: form shows only the 'Auto tags' hint

Workaround today: Custom scripts and scheduled jobs: Run linkding-bot (AI tags via Telegram) or an iOS Shortcut that fetches /api/tags/ to choose from; otherwise recall and type tags by hand, or write auto-tagging rules per site.

Other readings: AI tagging is likely beyond linkding's minimal stance; the history-based variant is small and local. Part of the iOS Shortcut's reason to exist is that iOS can't use the PWA share target, which is a platform limit, not this gap.

#### Scope
`api/routes.py` check action, `bookmarks/form.html`, possibly metadata keywords from `services/website_loader.py`. Regular users; web, API (extension uses the check endpoint).

#### What Done Looks Like
- [ ] Entering a URL on the add form shows suggested tags drawn from the user's own bookmarks on the same domain
- [ ] Clicking a suggestion adds it to the tag field
- [ ] The check API returns the suggestions so the browser extension can show them
- [ ] Suggestions never include tags from other users' bookmarks

<!-- loose-ends key: bookmarks:adjacent:tag-suggestions -->

---

### LE-051 · Start-page or tile layout for a bundle of bookmarks

Title: Start-page or tile layout for a bundle of bookmarks
Priority: low
Tracker: Feature
Severity: Low · Effort: medium · Lens: customization · Feature: Bookmarks · Status: draft
Root cause: never-considered · Change: ui

#### Current behavior
A user who wants their most-used links as a start page (big tiles or a grid, grouped by tag) can only show the bookmark list, a vertical list with optional preview images. Community projects Komrade and linktiles exist to render linkding bookmarks as a start page or tile mosaic.

#### Expected behavior
The user can view a bundle or tag as a compact grid of tiles (favicon or preview image plus title), suitable as a browser start page, and set it as their home view.

#### Context
The list is a single `<ul class="bookmark-list">` layout (`templates/bookmarks/bookmark_list.html:6`); display settings (`models.py:399-447`) toggle fields, not layout. Bundles already define the saved filter a start page would show; favicons and preview images are already loaded.

Evidence:
- `docs/src/content/docs/community.md:36`: Komrade: start page/dashboard that syncs with linkding
- `docs/src/content/docs/community.md:46`: linktiles: displays links as tiles in a configurable mosaic
- `bookmarks/templates/bookmarks/bookmark_list.html:6`: one list layout only
- `bookmarks/models.py:399`: display settings toggle fields; no layout option

Workaround today: A separate third-party app or service: Deploy a second app (Komrade or linktiles) that syncs bookmarks from the API and set it as the browser start page.

Other readings: Could be read as a separate product (a dashboard) rather than a bookmark-manager view; linkding's minimal stance may leave it to such tools. Filed Low.

#### Scope
Bookmark list templates and CSS, a profile display setting, bundles. Regular users; desktop and mobile web.

#### What Done Looks Like
- [ ] A user can switch a bundle or search view to a tile layout
- [ ] The tile layout shows favicon or preview image and title, and opens the link on click
- [ ] The choice persists per user (or per bundle)
- [ ] The tile view works on mobile widths

<!-- loose-ends key: bookmarks:customization:start-page-view -->

---

### LE-058 · Auto-tagging rules beyond URL-to-tag

Title: Auto-tagging rules beyond URL-to-tag
Priority: low
Tracker: Feature
Severity: Low · Effort: medium · Lens: presets · Feature: Tags · Status: draft
Root cause: intentional-scope · Change: computation, ui · Power user: Customization and configuration

#### Current behavior
A user who curates hundreds of tags with rules can only write 'URL pattern, then tags'. Rules can't match the title or description, can't use wildcards, and can only add tags: they can't mark a bookmark unread or shared, archive it, or remove a tag. Users who need more script it against the API; the community list includes an AI tagging bot and an iOS shortcut that pulls previously used tags.

#### Expected behavior
The user can write rules that match on more than the URL (title, description, wildcards) and that set the common bookmark states (unread, shared, archived) as well as tags.

#### Context
`auto_tagging.get_tags` parses each line as a URL pattern plus tag names and returns only tags (`bookmarks/services/auto_tagging.py:7-55`); it runs in `_update_bookmark_tags` on single create and update (`services/bookmarks.py:226-240`). The docs state the limit: 'URL matching currently does not support any kind of wildcards. Rule matching only works based on the URL' (`docs/src/content/docs/auto-tagging.md:40`). Applying rules to existing bookmarks is a separate finding (LE-041).

Evidence:
- `bookmarks/services/auto_tagging.py:7`: rules map a URL pattern to tags only
- `docs/src/content/docs/auto-tagging.md:40`: no wildcards; matching only on the URL
- `docs/src/content/docs/community.md:39`: linkding-bot generates tags and notes with AI via the API
- `docs/src/content/docs/community.md:56`: iOS shortcut pulls previously used tags via the API

Workaround today: Custom scripts and scheduled jobs: Scripts or bots against the API that read new bookmarks and PATCH tags or state; community examples exist.

Instances (same root cause):
- Match on title/description
- Wildcards in host or path
- Actions other than adding tags (unread, shared, archive)

Other readings: The documented URL-only rules may be a deliberate simplification ('currently' suggests not a permanent one). Filed Low with that reading. A full rules engine would cut against linkding's minimal scope; the smallest useful step is title matching and wildcards.

#### Scope
`bookmarks/services/auto_tagging.py`, `services/bookmarks.py`, the auto-tagging settings field and `docs/auto-tagging.md`; the API check endpoint's `auto_tags` preview (`api/routes.py:113-122`), which browser extensions use. Regular users. No migration if rules stay text.

#### What Done Looks Like
- [ ] A rule can match a word or pattern in the bookmark title and tags matching bookmarks on save
- [ ] A rule with a wildcard host or path (e.g. *.substack.com) matches as documented
- [ ] A rule can mark matching bookmarks unread or shared on save, and the form preview shows it
- [ ] Existing rule lines keep working unchanged

<!-- loose-ends key: tags:presets:auto-tagging-rule-conditions -->

---

### LE-004 · Full-text search inside archived snapshots

Title: Full-text search inside archived snapshots
Priority: low
Tracker: Feature
Severity: Low · Effort: high · Lens: search · Feature: Archiving and assets · Status: draft
Root cause: intentional-scope · Change: architecture, computation · Power user: Advanced search and filtering

#### Current behavior
A user who archived a page to keep its content cannot find it by something the page said. Search matches only the bookmark's title, description, notes, URL and tags; the text of HTML snapshots, PDFs and uploads is stored on disk, gzipped, and never searched.

#### Expected behavior
The user can search their bookmarks by words in the archived page content, as an opt-in or with a search modifier, and see which bookmarks matched in their snapshot.

#### Context
Term search: `bookmarks/queries.py:61-68` (title, description, notes, url). Snapshots are written as gzipped files (`bookmarks/services/assets.py:59-89`, `92-148`) with no extracted text stored. Search uses `icontains` scans, so adding content needs an extracted-text column or a full-text index (SQLite FTS5 or Postgres tsvector), not just another `icontains`.

Evidence:
- `bookmarks/queries.py:62`: term search covers title, description, notes, URL only
- `bookmarks/services/assets.py:68`: snapshot stored only as a gzip file
- `docs/src/content/docs/community.md:48`: serchding: community-built full-text search for linkding

Workaround today: Custom scripts and scheduled jobs: Run serchding, a separate community full-text search service, next to the instance and search there; or the self-hosting admin runs zgrep over the assets folder and maps file names back to bookmarks by hand (likely).

Other readings: Likely a deliberate scope decision given linkding's 'minimal' stance and SQLite default; filed Low. A smaller step is extracting the page's text into the existing notes/description or a hidden field on snapshot completion.

#### Scope
Snapshot pipeline (text extraction on completion and upload), a new text store or index (migration), `queries.py`, docs/search.md; regular users; web and API. Storage grows with indexed text.

#### What Done Looks Like
- [ ] Words that appear only in a bookmark's HTML snapshot can find that bookmark when content search is enabled
- [ ] Text is extracted for new snapshots, uploads of HTML/PDF, and existing snapshots via a backfill
- [ ] Content search on a collection of tens of thousands of bookmarks returns without timing out
- [ ] Users can still search metadata only (content search is opt-in or a separate modifier)

<!-- loose-ends key: archiving-assets:search:search-snapshot-content -->

---

### LE-025 · Webhooks for bookmark events

Title: Webhooks for bookmark events
Priority: low
Tracker: Feature
Severity: Low · Effort: high · Lens: api · Feature: Import, export and API · Status: draft
Root cause: intentional-scope · Change: architecture, api, ui · Power user: API and programmatic access

#### Current behavior
Tools that react to new bookmarks (archivers, media downloaders, AI taggers in the community list) have to poll the API on a schedule with added_since to find new work. There is no outbound event when a bookmark is created, changed or deleted.

#### Expected behavior
A user can register a URL that is called when their bookmarks are created, updated or deleted, so integrations react immediately without polling.

#### Context
Searched for webhook, hmac, signature in bookmarks/: nothing. Huey tasks (services/tasks.py) could deliver events with retries.

Evidence:
- `bookmarks/api/routes.py:34`: API is request/response only; no event delivery anywhere in bookmarks/
- `docs/src/content/docs/community.md:44`: linkding-media-archiver and similar tools act on new bookmarks

Workaround today: Zapier, Make, n8n or similar glue: Integrations poll GET /api/bookmarks/?added_since=... on a cron schedule.

Other readings: CONTEXT.md records 'Webhooks: no' and the product aims to stay minimal; this may be out of scope. Filed Low; polling with added_since/modified_since is a working substitute.

#### Scope
New model and settings UI for endpoints, delivery task, signing, docs; integrators.

#### What Done Looks Like
- [ ] A user can add, test and remove a webhook URL in Settings > Integrations
- [ ] Creating, updating and deleting a bookmark sends a signed POST with the bookmark ID and event type
- [ ] Failed deliveries are retried and the last delivery status is shown

<!-- loose-ends key: import-export-api:api:webhooks -->

---

### LE-050 · Archive video and media files for bookmarks

Title: Archive video and media files for bookmarks
Priority: low
Tracker: Feature
Severity: Low · Effort: high · Lens: adjacent · Feature: Archiving and assets · Status: draft
Root cause: intentional-scope · Change: computation, ui, architecture

#### Current behavior
A user who bookmarks a video or podcast page and wants to keep it gets, at best, an HTML snapshot of the page around the player. Server-side archiving creates only an HTML snapshot or downloads a PDF. Two community tools exist to add the media: linkding-media-archiver downloads media with yt-dlp and uploads it as an asset, and linkding-archiver combines SingleFile with Tube Archivist.

#### Expected behavior
The user can choose to archive the media of a bookmark (video, audio) alongside or instead of the HTML snapshot, and play or download it from the bookmark's assets.

#### Context
`services/assets.py:40-50` chooses PDF or HTML only. The asset upload API (`api/routes.py:208`, `assets.upload_asset` at `services/assets.py:176`) is what the community tools use, so the asset model already holds arbitrary files.

Evidence:
- `docs/src/content/docs/community.md:44`: linkding-media-archiver: downloads media with yt-dlp into linkding
- `docs/src/content/docs/community.md:38`: linkding-archiver: SingleFile plus Tube Archivist for links and videos
- `bookmarks/services/assets.py:49`: snapshot is either PDF download or HTML; no media path

Workaround today: Custom scripts and scheduled jobs: Run linkding-media-archiver or linkding-archiver on a schedule: it finds bookmarks, downloads the media with yt-dlp or Tube Archivist, and uploads it through the asset API.

Other readings: Plausibly deliberate: media archiving is heavy (storage, yt-dlp upkeep) and the upload API is a reasonable extension point that the community tools already use. Filed Low; a smaller step is documenting the upload API as the supported route for media archivers.

#### Scope
`services/assets.py`, a media-download dependency in the plus image, asset viewer for media, storage settings. Instance admin (image choice) and regular users.

#### What Done Looks Like
- [ ] A user can trigger 'archive media' on a bookmark whose URL has downloadable media
- [ ] The media is stored as an asset of that bookmark and is playable or downloadable from the details panel
- [ ] Failure (unsupported site, too large) is shown on the asset with a reason
- [ ] An instance setting limits maximum media size or disables the feature

<!-- loose-ends key: archiving-assets:adjacent:archive-media -->

---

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
| LE-027 | Self-serve reset of the RSS feed token | done | done: branch loose-ends/LE-027-reset-feed-token: reset_feed_token view + route, Regenerate feed URLs button, 7 tests; full suite 1387 passed |

## Audit history

| # | Date | Scope | New | Reopened | Not re-found |
|---|---|---|---|---|---|
| 1 | 2026-12-12 | all features; all core lenses | 43 | 0 | 0 |
| 2 | 2026-12-12 | all features; lenses: team | 1 | 0 | 0 |
| 3 | 2026-12-12 | all features; all core lenses; filtered | 7 | 0 | 0 |
| 4 | 2026-12-12 | all features; lenses: surface | 4 | 0 | 0 |
| 5 | 2026-12-12 | all features; lenses: keyboard, bulk, customization, presets, api, import-export, recurring, notifications, search, team, lifecycle, history, scale; filtered | 3 | 0 | 0 |
