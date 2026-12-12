# Power user audit · linkding · 2026-12-12 at 33a9c58

## Scope statement

```
Audit scope:          All seven areas (bookmarks, tags, search-bundles, archiving-assets, sharing-feeds,
                      import-export-api, settings-admin). Lenses: keyboard, bulk, customization, presets, api,
                      import-export, recurring, notifications, search, team, lifecycle, history, scale. team,
                      notifications and recurring were run lightly, as CONTEXT.md asks.
Power user profile:   A self-hoster (often also the instance admin) with thousands to tens of thousands of bookmarks
                      and hundreds of tags, usually brought in by a large browser import. They curate tags (rename, merge,
                      clean up), live in the search syntax and bundles, keep HTML snapshots of what they save, subscribe
                      to feeds, and script against the REST API with several tokens handed to community tools. They know
                      the shortcuts, the auto-tagging rules and the Django admin for bulk clean-up. (inferred, CONTEXT.md)
Success criteria:     Every web bulk action also works on "all results" and in the API. Tag clean-up stays consistent
                      (bundles, rules) and can be undone. Queries can say anything the data model knows (field, state,
                      date, snapshot status). Import, export and background work stay safe and visible at 10k+ items,
                      and the user can get all of their own data out without the admin.
Assumptions:          Volumes come from CONTEXT.md (inferred, no numbers in the repo). No timings were measured. Community
                      tools in docs/community.md are treated as evidence of workarounds.
Out of scope:         Native apps; real-time collaboration, team workspaces, comments (non-goals); billing; behaviour of
                      the browser extensions themselves; Internet Archive rate limits (external); Netscape HTML as the
                      import/export format (accepted convention); the Django admin as the documented bulk path for staff.
```

## Capability inventory

### Bookmarks (`bookmarks`)
Feature area:                   Save, list, edit, archive, read-later, share and delete bookmarks; list display options.
Current power user capability:  Eleven bulk actions on a selection or on "All N bookmarks" of any search (`views/bookmarks.py:391-424`); sort by added/modified/title; page size 10+ with no upper cap; per-action visibility toggles; arrow-key list navigation and n/s/e shortcuts.
Power user ceiling:             Deletes are permanent even for select-across bulk delete (LE-008); keyboard stops at moving focus: no archive/read/edit/select/paging keys (LE-011); bulk is hidden on phones (LE-010); no multi-URL add (LE-013); bulk refresh overwrites titles of dead links (LE-009).
Workaround available:           yes, Django admin bulk actions for staff; API scripts; mouse for everything past navigation.
Workaround cost:                annoying (significant for recovering a mistaken delete: needs a DB restore).
API exposure:                   yes, partial (CRUD, archive/unarchive; no bulk, snapshot or refresh: LE-021, LE-022).
Bulk capability:                yes (web), no (API).
Automation capability:          partial (auto-tagging on save; API polling only, no webhooks).
Keyboard accessibility:         partial.
Power user gap rating:          medium.

### Tags (`tags`)
Feature area:                   Tag management page (search, sort by count, unused filter, rename, merge, delete), tag cloud, auto-tagging rules.
Current power user capability:  Find tags by name or usage, merge many tags into one, rename, delete one at a time; URL-based auto-tagging on save.
Power user ceiling:             Rename/merge/delete don't update bundles or rules (LE-037); no undo for merge/delete (LE-039); no bulk delete of unused tags outside the admin (LE-038); rules never re-run on existing bookmarks (LE-041) and can only map URL to tags (LE-058); no tag rename/merge/counts in the API (LE-040). Tag autocomplete loads at most 5,000 tags (`frontend/utils/tag-cache.js:17`), noted only; beyond CONTEXT.md volumes.
Workaround available:           yes, Django admin "delete unused tags" for staff; API scripts that PATCH every bookmark.
Workaround cost:                significant.
API exposure:                   yes, partial (list/create/delete only).
Bulk capability:                partial (merge is many-to-one; no bulk delete in the UI).
Automation capability:          partial (URL rules on save only).
Keyboard accessibility:         partial (forms only; no shortcuts).
Power user gap rating:          high.

### Search and bundles (`search-bundles`)
Feature area:                   Boolean search syntax, filter drawer (unread/shared/sort), saved search preferences, search history, bundles (saved filters) with API CRUD.
Current power user capability:  Words, phrases, #tags, and/or/not, grouping; !unread/!untagged; bundles with any/all/excluded tags; bundle filter on lists, feeds (logged in) and API.
Power user ceiling:             No field or state operators (URL-only, has notes, shared inside the query, active+archived together: LE-057); no date range (LE-042); no snapshot-state filter (LE-001); no full-text search of snapshots (LE-004); "Create bundle from search" mistranslates boolean queries and bundles' search field ignores #tags (LE-036). Bundles have no own sort order (noted, not filed).
Workaround available:           yes, API scripts with client-side filtering; community serchding for full text.
Workaround cost:                annoying.
API exposure:                   yes, complete for reading (q, sort, unread, shared, bundle, added/modified_since; partly undocumented, LE-026).
Bulk capability:                yes (select-across acts on the whole query).
Automation capability:          partial (bundles as saved queries; no alert on new matches except feeds).
Keyboard accessibility:         partial (s focuses search; autocomplete is keyboard-driven).
Power user gap rating:          medium.

### Archiving and assets (`archiving-assets`)
Feature area:                   HTML snapshots (automatic, single, bulk, "create missing"), uploads, Internet Archive, favicons and preview images, Huey background queue.
Current power user capability:  Snapshot every new bookmark automatically; bulk-snapshot a whole search; download/upload assets via API.
Power user ceiling:             Bulk backlogs delay every new bookmark (strict FIFO, 2 workers, no cancel: LE-056); no progress for regular users (LE-006); can't find missing/failed snapshots (LE-001); no Wayback save for existing/imported bookmarks (LE-003); no pruning or storage view (LE-005); inconsistent bulk refresh for favicons/previews (LE-007).
Workaround available:           yes, open details per bookmark; staff-only task admin; community archivers.
Workaround cost:                significant.
API exposure:                   yes, partial (assets list/get/download/upload/delete; can't trigger a server snapshot: LE-022).
Bulk capability:                partial.
Automation capability:          partial (automatic snapshot on save only).
Keyboard accessibility:         none specific.
Power user gap rating:          high.

### Sharing and feeds (`sharing-feeds`)
Feature area:                   Share to instance users or guests, shared list per user, RSS feeds (all, unread, shared, public) with q filter.
Current power user capability:  Bulk share/unshare; feeds filtered by any query via `q`; feed `limit` parameter.
Power user ceiling:             Bundle feeds 404 in feed readers (LE-028); old bookmarks shared later never reach subscribers (LE-029); no feed link for the current view (LE-031); public vs. instance-only is all-or-nothing (LE-032).
Workaround available:           yes, hand-build feed URLs from the address bar.
Workaround cost:                annoying.
API exposure:                   yes, partial (shared list endpoint; no feed or sharing settings via API).
Bulk capability:                yes (share/unshare).
Automation capability:          partial (feeds as the only outbound channel).
Keyboard accessibility:         none specific.
Power user gap rating:          medium.

### Import, export and API (`import-export-api`)
Feature area:                   Netscape HTML import/export, REST API with named tokens, CLI backups.
Current power user capability:  Import with URL merge; export everything as one HTML file; API for bookmarks, tags, bundles, assets with `modified_since`/`added_since`; multiple named tokens.
Power user ceiling:             Import has no preview/undo (LE-014), no error report (LE-015), ignores folders (LE-016), runs in the request (LE-017); export can't be filtered (LE-018) and omits assets, bundles and settings (LE-019); API has no bulk (LE-021), lacks some actions (LE-022), can't see deletions (LE-023), tokens are all-powerful with no last-used date (LE-024), no webhooks (LE-025), docs drift (LE-026).
Workaround available:           yes, API scripts; admin-run full backup; community migration tools.
Workaround cost:                significant.
API exposure:                   yes, partial.
Bulk capability:                partial (import only).
Automation capability:          partial (polling scripts; no webhooks, no scheduled export).
Keyboard accessibility:         not applicable.
Power user gap rating:          high.

### Settings and administration (`settings-admin`)
Feature area:                   Profile settings, global settings, users and SSO, toasts, shortcuts.
Current power user capability:  Rich per-user display options, custom CSS, saved search defaults, auto-tagging rules, page size without a cap.
Power user ceiling:             Profile settings can't be read in full or written via the API (LE-022, LE-040); no instance defaults for new users (LE-034); no landing view choice for a bundle (noted, not filed: a browser bookmark covers it).
Workaround available:           yes, edit each user in the Django admin; bookmark a URL as the start page.
Workaround cost:                negligible to annoying.
API exposure:                   yes, partial (GET profile only).
Bulk capability:                not applicable.
Automation capability:          no.
Keyboard accessibility:         partial (forms).
Power user gap rating:          low.

## Readiness profile

```
Overall power user readiness:        capable
Keyboard efficiency:                 minimal
Bulk operation coverage:             partial
API completeness:                    partial
Import/export capability:            basic
Customization depth:                 moderate
Search and filter power:             moderate
Performance at scale:                adequate
Most critical power user gap:        LE-008: a select-across bulk delete is
                                     permanent and only a full DB restore brings it back, the risk grows with collection size
                                     and with how often the user acts on "All N bookmarks".
Most common power user workaround:   Scripts against the REST API (one call per bookmark for bulk changes, full re-sync to
                                     detect deletions, client-side filtering), plus the Django admin for tag clean-up and the
                                     community tools in docs/community.md (dead-link checkers, full-text search, AI tagging).
Estimated power user churn risk:     medium (expert judgment, not a measurement): the web UI scales well for reading and
                                     tagging, but curation at volume is unsafe (no undo for delete, merge or import: LE-008,
                                     LE-039, LE-014) and tag changes silently break bundles and rules (LE-037), while the API
                                     lacks the bulk and sync primitives scripters need (LE-021, LE-023).
Quick wins identified:               20 (findings.py status; Blocker/High/Medium with low effort, all commands)
```

What each rating rests on:
- Readiness "capable": strong web bulk with select-across, a real query language, bundles, and an API covering every entity; held back by missing undo, API bulk and import safety.
- Keyboard "minimal": four shortcuts plus arrow navigation; no action, paging or view keys and no in-app help (LE-011).
- Bulk "partial": eleven web bulk actions over whole queries, but none in the API (LE-021), none on phones (LE-010), no bulk tag delete for regular users (LE-038), Wayback/favicon/prune missing (LE-003, LE-005, LE-007).
- API "partial": all entities reachable, but no bulk, no deletion sync, no tag rename/merge, no profile write, no webhooks (LE-021 to LE-025, LE-040).
- Import/export "basic": one format both ways, whole-collection only, no preview, undo, error report or user-level full export (LE-014 to LE-019).
- Customization "moderate": many per-user display settings and custom CSS, saved defaults and bundles; rules are URL-to-tag only and never re-applied (LE-041, LE-058), no instance defaults (LE-034).
- Search "moderate": boolean syntax with tags and phrases, but no field, state, date or snapshot operators (LE-057, LE-042, LE-001) and no content search (LE-004).
- Performance "adequate": lists paginate server-side with prefetching and the API prefetches tags; imports run in the request (LE-017) and bulk background work starves new bookmarks (LE-056).

Findings in this run: 38 (35 reused keys with a category added, 3 new). Left out as not power-specific: LE-002, LE-012, LE-020, LE-027, LE-030, LE-033, LE-035, LE-043.


## Findings
See REPORT.md, section "Power user findings by category".
