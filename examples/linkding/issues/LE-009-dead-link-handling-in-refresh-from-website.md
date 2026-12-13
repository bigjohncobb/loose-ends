# LE-009 · Dead-link handling in Refresh from website

Title: Dead-link handling in Refresh from website
Priority: normal
Tracker: Bug
Severity: Medium · Effort: low · Lens: exceptions · Feature: Bookmarks · Status: approved
Root cause: complexity-underestimated · Change: ui, computation · Power user: Bulk operations and scale

## Current behavior
A user with an old collection selects all bookmarks and runs "Refresh from website" to tidy titles. For links that now return a 404, 410, a parked-domain page or a bot-check page, the refresh replaces the bookmark's title and description with the error page's ("404 Not Found", "Just a moment..."), sets the modified date, and logs "Successfully refreshed". The user isn't told which links failed, has no way to list bookmarks whose links are dead, and can't revert the overwritten titles. In code, `load_page` never checks the HTTP status, `_load_website_metadata` swallows every exception, and `_refresh_metadata_task` overwrites the title whenever any title was parsed.

## Expected behavior
Refreshing skips bookmarks whose page returns an error status and keeps their existing title and description. The user can see which bookmarks failed to refresh and why (not found, gone, unreachable), and can filter the list to those bookmarks to archive, fix or delete them in bulk.

## Context
The preview image loader already checks the response status (`services/preview_image_loader.py:44`), so the pattern exists. Refresh runs as a Huey background task per bookmark (`services/tasks.py:226`), so recording an outcome per bookmark fits the existing task. Bulk refresh is reachable over a whole search via select-across (`views/bookmarks.py:419`).

Evidence:
- `bookmarks/services/website_loader.py:103`: load_page reads the body with no status-code check
- `bookmarks/services/website_loader.py:85`: except Exception: pass, failures are silent
- `bookmarks/services/tasks.py:236`: overwrites title/description with any parsed metadata and logs success
- `bookmarks/services/preview_image_loader.py:44`: existing status-code check pattern
- `docs/src/content/docs/community.md:40`: linkding-cleanup: script that checks reachability, archives/unarchives accordingly and cleans broken titles
- `docs/src/content/docs/community.md:43`: linkding-healthcheck: Go app that tags dead and problematic URLs

Workaround today: Custom scripts and scheduled jobs: Run a community script such as linkding-cleanup or linkding-healthcheck against the API: it requests each bookmark URL, tags or archives the dead ones and repairs broken titles; others restore clobbered titles by hand from an export (likely).

In the issue tracker:
- Requested: [#68](https://github.com/sissbruecker/linkding/issues/68) Add Url Health Function (open, 40 +1). Owner: 'Not ATM, but it's a reasonable idea'; #324, #674, #1242, #1313 closed as dupes; community linkding-healthcheck
- Related: [#1219](https://github.com/sissbruecker/linkding/issues/1219) [Feature] Add 'dead link' attribute (open, 6 +1). Proposes an is_dead flag that points the title to the Internet Archive snapshot

Instances (same root cause):
- Refresh overwrites title/description with error-page metadata (services/tasks.py:236)
- No per-bookmark record or filter of links that fail to load (models.py:53 has no status field)

Other readings: The inventory also lists bulk refresh under archiving-assets (favicons and preview images row); this finding is about bookmark title/description data and link health, not the asset pipeline. A full scheduled link checker would be a larger, separate feature; this finding asks only that the existing refresh path respect errors and record them.

## Scope
services/website_loader.py (status check), services/tasks.py refresh task, possibly a new bookmark field for last check status/time (migration), the list filter or search syntax to find failed links, and the bulk bar. Regular users, web; the API check endpoint uses the same loader.

## What Done Looks Like
- [ ] Running Refresh from website on a bookmark whose URL returns 404 leaves its title and description unchanged
- [ ] Refresh outcomes (ok, error status code, unreachable) are stored per bookmark with a timestamp
- [ ] The user can filter the bookmark list to bookmarks whose last refresh failed, and apply bulk actions to that set
- [ ] The details view shows the last refresh result for a bookmark
- [ ] A successful refresh still updates title and description as today

<!-- loose-ends key: bookmarks:exceptions:dead-link-refresh -->
