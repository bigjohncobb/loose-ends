# LE-040 · Tag rename, merge, counts and auto-tag rules in the REST API

Title: Tag rename, merge, counts and auto-tag rules in the REST API
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: api · Feature: Tags · Status: approved
Root cause: never-considered · Change: api · Power user: API and programmatic access

## Current behavior
A power user scripting tag clean-up against the API can list, create and delete tags, but can't rename or merge them, can't see how many bookmarks a tag has, and can't filter the tag list by name or unused state. Renaming by script means fetching every bookmark with the tag and PATCHing tag_names on each, then deleting the old tag. Auto-tagging rules are not exposed by the profile endpoint, so they can't be read or updated by script.

## Expected behavior
The API offers the same tag operations as the Tags page: rename, merge, bookmark counts, and name/unused filters on the list; auto-tagging rules can be read and updated.

## Context
`TagViewSet` mixes in List/Retrieve/Create/Destroy only (`api/routes.py:240-255`). `TagSerializer` exposes id, name, date_added (`api/serializers.py:196-203`). Tags page already computes `bookmark_count` and filters by search/unused (`views/tags.py:29-47`); merge logic lives in the view (`views/tags.py:112-156`) and could move to services/tags.py for reuse. `UserProfileSerializer` omits auto_tagging_rules and `UserViewSet.profile` is GET only (`api/routes.py:258-261`). docs/api.md Tags section lists only list/retrieve/create/delete. Also filed under import-export-api as an API gap; merged.

Evidence:
- `bookmarks/api/routes.py:240-255`: TagViewSet has no UpdateModelMixin and no merge action
- `bookmarks/api/serializers.py:196-203`: TagSerializer has no count
- `bookmarks/api/serializers.py:206-222`: profile serializer omits auto_tagging_rules
- `docs/src/content/docs/api.md:305-368`: Tags API: list, retrieve, create, delete only
- `bookmarks/api/routes.py:240`: TagViewSet: no update or merge
- `bookmarks/views/tags.py:113`: merge exists only as a web view

Workaround today: Custom scripts and scheduled jobs: Likely: scripts page through /api/bookmarks/?q=%23old, PATCH tag_names on each bookmark, then DELETE the old tag; or the user does it in the UI instead.

In the issue tracker:
- Requested: [#1298](https://github.com/sissbruecker/linkding/issues/1298) [FEATURE REQUEST] Add tag update/delete support to REST API (open, 6 +1). PUT/PATCH/DELETE /api/tags/{id}/; renaming is impossible via the API
- Requested: [#1477](https://github.com/sissbruecker/linkding/issues/1477) Feature Request: Include bookmark count in `/api/tags/` endpoint (open, 1 +1). bookmark_count on /api/tags/

Instances (same root cause):
- Tag rename
- Tag merge
- Tag bookmark counts / unused filter
- Auto-tagging rules read/write

## Scope
bookmarks/api/routes.py, bookmarks/api/serializers.py, bookmarks/views/tags.py (extract merge to a service), docs/src/content/docs/api.md; API platform. No migration.

## What Done Looks Like
- [ ] PATCH /api/tags/<id>/ renames a tag with the same validation as the UI (duplicate names rejected)
- [ ] A merge endpoint merges one or more tags into a target with the same result as the UI
- [ ] GET /api/tags/ returns a bookmark count per tag and accepts name search and unused filters
- [ ] Auto-tagging rules can be read and updated through the API
- [ ] docs/api.md documents the new endpoints

<!-- loose-ends key: tags:api:tag-rename-merge-api -->
