# Inventory: linkding · mapped 2026-12-12 at 33a9c58

Paths are relative to the repo root. Routes: `bookmarks/urls.py`. API: `bookmarks/api/routes.py`. Admin: `bookmarks/admin.py`.

## Bookmarks (`bookmarks`)
Users: regular user (owner)  ·  Platforms: desktop web, mobile web/PWA, API, browser extension

| Entity / feature | Entry points | Actions present | Notes |
|---|---|---|---|
| Bookmark | `bookmarks/views/bookmarks.py`, `bookmarks/services/bookmarks.py`, `bookmarks/templates/bookmarks/`, routes `bookmarks`, `bookmarks/new`, `bookmarks/<id>/edit`, `bookmarks/action` | create (single, web form / bookmarklet / extension), list (active, archived, shared views), view details (side panel), edit (single), delete (single + bulk), archive/unarchive (single + bulk), mark read (single) / read+unread (bulk), share/unshare (single unshare + bulk), tag/untag (bulk), refresh metadata (bulk), create HTML snapshot (single + bulk), notes (Markdown, inline toggle), "select across" all search results for bulk (`views/bookmarks.py:392`) | bulk actions dispatched in `handle_action` `views/bookmarks.py:361-424`; duplicate URL on create merges into existing (`services/bookmarks.py:12`, `_merge_bookmark_data:218`) |
| Bookmark list display | `bookmarks/views/contexts.py` (`BookmarkListContext`), `UserProfile` display fields `models.py:396-462` | sort (added/modified/title asc/desc, `models.py:225`), paginate (items_per_page, sticky pagination), per-action visibility toggles, description display modes | |
| Admin bookmark actions (staff) | `bookmarks/admin.py:112-218` | delete, archive, unarchive, mark read/unread selected | staff only |

## Tags (`tags`)
Users: regular user  ·  Platforms: web, API

| Entity / feature | Entry points | Actions present | Notes |
|---|---|---|---|
| Tag | `bookmarks/views/tags.py`, `bookmarks/services/tags.py`, routes `tags`, `tags/new`, `tags/<id>/edit`, `tags/merge`; API `TagViewSet` `api/routes.py:240` | list (paginated 50, `views/tags.py:49`), create, rename/edit, delete (single, `views/tags.py:19`), merge, tag cloud on bookmark pages (grouping options); API: list, retrieve, create, delete (no update) | admin: delete, delete unused (`admin.py:232-260`); `docs/admin.md` still says UI can't manage tags |
| Auto-tagging rules | `bookmarks/services/auto_tagging.py`, `UserProfile.auto_tagging_rules` `models.py:451`, `docs/auto-tagging.md` | edit rules as text in settings; applied on bookmark create/update | |

## Search and bundles (`search-bundles`)
Users: regular user  ·  Platforms: web, API, feeds

| Entity / feature | Entry points | Actions present | Notes |
|---|---|---|---|
| Search | `bookmarks/services/search_query_parser.py`, `bookmarks/queries.py`, `BookmarkSearch` `models.py:224`, `docs/search.md` | words, phrases, `#tag`, and/or/not, grouping; filters unread/shared; sort; save search preferences as default (`views/bookmarks.py:196` "save"); legacy search mode; lax tag mode; OpenSearch (`views/opensearch.py`) | |
| Bundle (saved filter) | `bookmarks/views/bundles.py`, `bookmarks/services/bundles.py`, `BookmarkBundle` `models.py:183`; API `BookmarkBundleViewSet` `api/routes.py:264` | create, edit, delete, reorder (move up/down), preview; fields: search, any/all/excluded tags, unread/shared filters; API CRUD | |

## Archiving and assets (`archiving-assets`)
Users: regular user, instance admin  ·  Platforms: web, API, background tasks

| Entity / feature | Entry points | Actions present | Notes |
|---|---|---|---|
| Bookmark asset (HTML/PDF snapshot, upload) | `bookmarks/services/assets.py`, `bookmarks/views/assets.py`, `BookmarkAsset` `models.py:129`; API `BookmarkAssetViewSet` `api/routes.py:169` (list, retrieve, download, upload, delete); singlefile upload `api/routes.py:137` | create snapshot (single/bulk/automatic on create), upload file, view, read mode, remove; "create missing HTML snapshots" for all (`views/settings.py:85`) | status field (pending/complete/failure); processed by Huey task queue `services/tasks.py:304` |
| Internet Archive integration | `services/wayback.py`, `services/tasks.py:53-106`, `UserProfile.web_archive_integration` | auto-create snapshot on save, load latest | |
| Favicons and preview images | `services/favicon_loader.py`, `services/preview_image_loader.py`, `services/tasks.py:121-220` | load on create, refresh all favicons (`views/settings.py:78`), refresh metadata (bulk) | |
| Background task queue (staff) | `bookmarks/admin.py:29-75` | view pending tasks in admin | |

## Sharing and feeds (`sharing-feeds`)
Users: regular user, guest (unauthenticated)  ·  Platforms: web, RSS

| Entity / feature | Entry points | Actions present | Notes |
|---|---|---|---|
| Sharing | `bookmarks/shared` view, `SharedBookmarksContext` `views/contexts.py:111`, `UserProfile.enable_sharing/enable_public_sharing`, `default_mark_shared` | share/unshare (single unshare, bulk both), shared list filtered by user (`UserListContext` `views/contexts.py:665`), public sharing for guests, guest profile user (`GlobalSettings.guest_profile_user`) | read-only; whole-bookmark granularity |
| Feeds | `bookmarks/feeds.py`, routes `feeds/<key>/all|unread|shared`, `feeds/shared`; `FeedToken` `models.py:492` | RSS of all, unread, shared, public shared; query `q` param filters | one feed token per user; feed URLs listed in settings/integrations |

## Import, export and API (`import-export-api`)
Users: regular user, integrators  ·  Platforms: web, API, CLI (management commands)

| Entity / feature | Entry points | Actions present | Notes |
|---|---|---|---|
| Import | `views/settings.py:243`, `services/importer.py`, `services/parser.py`, `management/commands/import_netscape.py` | Netscape HTML import with "map private flag" option, batched, merges by URL; import result counts in a message | |
| Export | `views/settings.py:278`, `services/exporter.py` | Netscape HTML export of all bookmarks (one file) | |
| REST API | `bookmarks/api/routes.py`, `serializers.py`, `auth.py`, `docs/api.md` | bookmarks CRUD + archive/unarchive + check URL + archived/shared lists; assets list/get/download/upload/delete; tags list/get/create/delete; bundles CRUD; user profile get | token auth via `ApiToken` (named, multiple, `views/settings.py:203-240`) |
| Backups | `management/commands/backup.py`, `full_backup.py`, `docs/backups.md` | CLI-only database / full backup | instance admin |

## Settings and administration (`settings-admin`)
Users: regular user, staff/superuser  ·  Platforms: web

| Entity / feature | Entry points | Actions present | Notes |
|---|---|---|---|
| User profile settings | `views/settings.py:32-135`, `forms.py`, `UserProfile` `models.py:348` | edit theme, display, sharing, favicons/previews, link target, notes, custom CSS, auto-tagging, defaults, pagination | |
| Global settings (staff) | `GlobalSettings` `models.py:541`, `views/settings.py:127` | landing page, guest profile user, link prefetch | |
| Users and auth | `views/auth.py`, Django admin `AdminCustomUser` `admin.py:301`, OIDC (`mozilla_django_oidc`), auth proxy, `management/commands/create_initial_superuser.py` | login, password change, admin user CRUD, OIDC/proxy SSO | |
| Toasts (in-app messages) | `Toast` `models.py:485`, `views/toasts.py` | acknowledge | used for release notes / migration notices |
| Keyboard shortcuts | `docs/shortcuts.md`, front-end JS | n (new), s (search), ↑/↓ navigate, e (notes) | |

## Platform (`platform`)
Users: instance admin, every user indirectly  ·  Platforms: configuration, background jobs

| Entity / feature | Entry points | Actions present | Notes |
|---|---|---|---|
| Instance options | `docs/src/content/docs/options.md`, `bookmarks/settings/base.py` | set by environment variables at deploy time (`LD_DISABLE_BACKGROUND_TASKS`, `LD_ENABLE_SNAPSHOTS`, `LD_REQUEST_MAX_CONTENT_LENGTH`, …) | added by the `surface` audit for cross-cutting sources |
| Background task queue | Huey (`bookmarks/services/tasks.py`), admin task view `bookmarks/admin.py:29-75` | enqueue on save and bulk actions; staff can view pending tasks | |
