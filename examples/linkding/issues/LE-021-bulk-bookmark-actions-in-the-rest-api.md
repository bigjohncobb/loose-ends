# LE-021 · Bulk bookmark actions in the REST API

Title: Bulk bookmark actions in the REST API
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: api · Feature: Import, export and API · Status: approved
Root cause: never-considered · Change: api · Power user: API and programmatic access

## Current behavior
The web list offers eleven bulk actions (archive, unarchive, delete, tag, untag, mark read/unread, share/unshare, refresh metadata, create snapshots), including 'all matching the search'. The API has none of them: a script that tags or archives 2,000 bookmarks makes 2,000 PATCH or POST calls, each reloading and re-validating the bookmark. Code: BookmarkViewSet only exposes single-record actions; the bulk service functions in services/bookmarks.py are called only from the web view.

## Expected behavior
An integrator can apply any of the web's bulk actions to a list of bookmark IDs or to all bookmarks matching a search query in one API call.

## Context
services/bookmarks.py already has archive_bookmarks, delete_bookmarks, tag_bookmarks, untag_bookmarks, mark_bookmarks_as_read/unread, share/unshare_bookmarks, refresh_bookmarks_metadata and create_html_snapshots taking ID lists and the user, so a `POST /api/bookmarks/bulk/` action is a thin wrapper. Community tools (linkding-cleanup, linkding-healthcheck in docs/community.md) archive or tag bookmarks one call at a time.

Evidence:
- `bookmarks/views/bookmarks.py:399`: web bulk actions dispatch to service functions
- `bookmarks/api/routes.py:34`: BookmarkViewSet has no bulk action
- `docs/src/content/docs/community.md:40`: cleanup scripts act on bookmarks via the API one by one
- `docs/src/content/docs/community.md:41`: linkding-cli and client libraries in four languages (community.md:66-69) exist for scripting the API

Workaround today: Custom scripts and scheduled jobs: Scripts loop over the list endpoint and send one PATCH, archive or DELETE per bookmark.

In the issue tracker:
- Requested: [#598](https://github.com/sissbruecker/linkding/issues/598) [Feature request] Bulk Archive API (open, 1 +1). Bulk archive by an array of IDs via the API

## Scope
bookmarks/api/routes.py, docs api.md; API integrators.

## What Done Looks Like
- [ ] One API call applies a named bulk action to a list of IDs
- [ ] The same call can target all bookmarks matching a `q` search instead of IDs
- [ ] IDs the token's user doesn't own are ignored and reported, not acted on
- [ ] The response says how many bookmarks were affected
- [ ] The endpoint is documented in api.md

<!-- loose-ends key: import-export-api:api:bulk-bookmark-actions -->
