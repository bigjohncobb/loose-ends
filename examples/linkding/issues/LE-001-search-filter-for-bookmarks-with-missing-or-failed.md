# LE-001 · Search filter for bookmarks with missing or failed snapshots

Title: Search filter for bookmarks with missing or failed snapshots
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: search · Feature: Archiving and assets · Status: approved
Root cause: never-considered · Change: computation, ui · Power user: Advanced search and filtering

## Current behavior
A user who archives pages cannot find which bookmarks have no snapshot, a failed one, or one still queued. The status is shown only inside each bookmark's details panel as '(queued)' or '(failed)'. The bookmark list's snapshot icon silently falls back to a generated Wayback Machine URL when no local snapshot exists, so the list looks the same either way. The search syntax knows only the special keywords !unread and !untagged; any other keyword matches everything.

## Expected behavior
The user can search for bookmarks by snapshot state (for example has a snapshot, has none, has a failed one, has a pending one), combine it with tags and terms, and then act on the result with the existing bulk 'Create HTML snapshot' action or save it as a bundle.

## Context
Special keywords are handled in `bookmarks/queries.py:90-97` (only `unread` and `untagged`). Asset status lives in `BookmarkAsset.status` (`bookmarks/models.py:136-138,147`) and `Bookmark.latest_snapshot` (`models.py:74`). Status is rendered only in `bookmarks/templates/bookmarks/details/assets.html:10-11`. The list uses `snapshot_url` from `bookmarks/views/contexts.py:151-163`, which falls back to `generate_fallback_webarchive_url` when there is no local snapshot. The settings button 'Create missing HTML snapshots' (`views/settings.py:85`, `services/tasks.py:366-383`) already contains the 'bookmarks without a usable snapshot' query, which a `!nosnapshot`-style keyword could reuse. Bulk select-across already applies bulk actions to a whole query (`views/bookmarks.py:391-394`).

Evidence:
- `bookmarks/queries.py:90`: special keywords limited to unread and untagged; unknown keywords match all
- `bookmarks/templates/bookmarks/details/assets.html:10`: queued/failed status shown only per bookmark in details
- `bookmarks/views/contexts.py:157`: list falls back to a Wayback URL, hiding missing local snapshots
- `bookmarks/services/tasks.py:370`: query for bookmarks without snapshots exists but is used only by the settings button
- `docs/src/content/docs/archiving.md:56`: docs: to snapshot an existing bookmark with client-side archiving, click the SingleFile icon on each page manually

Workaround today: Custom scripts and scheduled jobs: Open bookmark details one by one, or script the API (list bookmarks, then GET /api/bookmarks/<id>/assets/ per bookmark) to find missing or failed snapshots (likely). Users on client-side SingleFile archiving then visit each such page and click the SingleFile icon, as docs/archiving.md tells them to.

In the issue tracker:
- Requested: [#797](https://github.com/sissbruecker/linkding/issues/797) [feature request] Indicator it the bookmark list that a page has an HTML Snapshot (open, 4 +1). Asks to see which bookmarks have an HTML snapshot; user tags 'page_captured' by hand as a workaround

Other readings: Overlaps the search-bundles area, which owns the search syntax; filed here because the data and the need are snapshot-specific. A reading where 'Create missing HTML snapshots' is considered enough: it retries everything blindly but still never tells the user which pages could not be archived.

## Scope
Search query handling (`bookmarks/queries.py`, `services/search_query_parser.py` needs no change), `docs/search.md`; regular users; web and API (the bookmark list API uses the same query). No migration.

## What Done Looks Like
- [ ] Searching with a documented keyword for 'no snapshot' returns exactly the bookmarks with no complete or pending snapshot asset
- [ ] A keyword for failed snapshots returns bookmarks whose most recent snapshot asset has status failure
- [ ] The keywords combine with tags, terms, and/or/not like the existing keywords
- [ ] Selecting all results of such a search and running the bulk 'Create HTML snapshot' action queues snapshots for exactly those bookmarks
- [ ] The new keywords are listed in docs/search.md

<!-- loose-ends key: archiving-assets:search:filter-by-snapshot-status -->
