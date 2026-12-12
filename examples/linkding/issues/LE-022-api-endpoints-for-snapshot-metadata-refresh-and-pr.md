# LE-022 · API endpoints for snapshot, metadata refresh and profile settings

Title: API endpoints for snapshot, metadata refresh and profile settings
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: api · Feature: Import, export and API · Status: approved
Root cause: never-considered · Change: api · Power user: API and programmatic access

## Current behavior
Some actions the web UI offers on a single bookmark or on the user's settings have no API equivalent: creating a server-side HTML snapshot, refreshing title/description/preview, and changing profile settings (the profile endpoint is GET only). Clients such as the community mobile apps can't offer these. Code: BookmarkViewSet has archive, unarchive, check and singlefile only; UserViewSet has a GET profile action only.

## Expected behavior
An integrator can trigger a snapshot, refresh a bookmark's metadata, and update their own profile settings through the API.

## Context
The services exist: create_html_snapshots and refresh_bookmarks_metadata are called by the web bulk actions (views/bookmarks.py:419-422); UserProfileSerializer already lists the settings fields. Creating snapshots server-side (one, several, or all missing) is the most-needed instance; API clients can already poll asset status.

Evidence:
- `bookmarks/api/routes.py:93`: only archive/unarchive/check/singlefile actions on bookmarks
- `bookmarks/api/routes.py:260`: profile is read-only
- `bookmarks/views/bookmarks.py:373`: web has create_html_snapshot single action
- `bookmarks/api/routes.py:169`: asset viewset has no create-snapshot action
- `bookmarks/views/bookmarks.py:282`: UI can create a snapshot for one bookmark
- `bookmarks/views/settings.py:85`: UI can create all missing snapshots

Workaround today: Switching device, screen size or interface: The user switches to the web UI for these actions.

Instances (same root cause):
- Create HTML snapshot for one bookmark
- Refresh bookmark metadata
- Update user profile settings
- Create snapshot for one bookmark (views/bookmarks.py:282)
- Bulk create snapshots (views/bookmarks.py:421)
- Create missing HTML snapshots (views/settings.py:85)
- Refresh all favicons (views/settings.py:78)

Other readings: Profile updates via API may be deliberately withheld to keep settings changes in the UI.

## Scope
bookmarks/api/routes.py, serializers.py, docs api.md.

## What Done Looks Like
- [ ] POST /api/bookmarks/<id>/snapshot/ queues an HTML snapshot and returns 202
- [ ] POST /api/bookmarks/<id>/refresh/ reloads title, description and preview
- [ ] PATCH /api/user/profile/ updates the documented settings fields and rejects unknown ones
- [ ] All are documented in api.md

<!-- loose-ends key: import-export-api:api:bookmark-action-parity -->
