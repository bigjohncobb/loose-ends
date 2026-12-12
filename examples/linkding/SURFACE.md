# UI surface gap audit · linkding · 2026-12-12 at 33a9c58

## 1. Scope statement

```
Audit scope:       All areas (bookmarks, tags, search-bundles, archiving-assets, sharing-feeds,
                   import-export-api, settings-admin) plus platform sources: Django models
                   (bookmarks/models.py), DRF API (bookmarks/api), Huey tasks (services/tasks.py,
                   admin task view), env/config (bookmarks/settings/base.py, uwsgi.ini,
                   docs/src/content/docs/options.md), auth and sessions (contrib.auth, OIDC, auth proxy),
                   toasts, import results, computed values (paginator totals, tag counts, file sizes).
Success criteria:  Every stored field, job state, config flag and computed value a regular user would
                   want is traced to a template/JS read path or filed; each gap reuses an existing
                   stored key where the gap was already filed under another lens.
Assumptions:       UI = server-rendered templates in bookmarks/templates + bookmarks/frontend (in repo).
                   Browser extension and community apps are out of repo, so "surfaced" means the web UI.
                   last_login is maintained by Django's default update_last_login signal (not overridden).
                   The browser response to a uwsgi limit-post rejection was not reproduced.
Out of scope:      Data the system doesn't track (per-token last-used, link health, per-session list,
                   favicon/preview failure reasons, Huey results: results=False); other users' data;
                   instance-wide admin data (GlobalSettings beyond superusers, raw Huey queue for
                   operators, backups via management commands); native apps, team workspaces (non-goals).
```

## 2. Backend data inventory

### Bookmark core fields (url, title, description, notes, tags, unread, is_archived, shared)
Data / state / action:      user-editable bookmark data and state flags
Location in codebase:       model · bookmarks/models.py:53-75
Currently surfaced in UI:   yes (list, details panel, edit form)
User relevance:             high
Surfacing complexity:       UI-only change
Surface gap severity:       none

### Bookmark dates (date_added, date_modified, date_accessed)
Data / state / action:      timestamps; date_modified maintained on every change, date_accessed never written
Location in codebase:       model · bookmarks/models.py:69-71; views/contexts.py:181
Currently surfaced in UI:   partial (date_added only)
User relevance:             medium
Surfacing complexity:       UI-only change
Surface gap severity:       low · LE-012

### Snapshot/upload asset status and failure cause
Data / state / action:      BookmarkAsset.status pending/complete/failure; failure cause (PdfTooLargeError, BlockedAddressError, timeouts) only logged
Location in codebase:       model/job · bookmarks/models.py:136-148; services/assets.py:53; services/tasks.py:345
Currently surfaced in UI:   partial (per-asset "(queued)"/"(failed)" in details only; cause nowhere)
User relevance:             high
Surfacing complexity:       requires API addition (and a stored reason)
Surface gap severity:       medium · LE-002; list-level filter is LE-001 (search lens, not refiled)

### Asset storage (file_size per asset)
Data / state / action:      stored byte size per asset
Location in codebase:       model · bookmarks/models.py:143,158-164
Currently surfaced in UI:   partial (per asset; no total)
User relevance:             low
Surfacing complexity:       requires new computation (aggregate)
Surface gap severity:       low · LE-005

### Internet Archive snapshot state
Data / state / action:      web_archive_snapshot_url; save failures (rate limit, WaybackError) only logged
Location in codebase:       model/job · bookmarks/models.py:63; services/tasks.py:84-92; views/contexts.py:151-163
Currently surfaced in UI:   partial (link shown, silently falls back to a generated URL; failure not recorded)
User relevance:             medium
Surfacing complexity:       requires API addition (status field)
Surface gap severity:       medium · instance of LE-002

### Favicons and preview images
Data / state / action:      favicon_file, preview_image_file
Location in codebase:       model/job · bookmarks/models.py:64-65; services/tasks.py:109-220
Currently surfaced in UI:   yes (when enabled)
User relevance:             low
Surfacing complexity:       UI-only change
Surface gap severity:       none (failures not tracked)

### Background task queue (Huey)
Data / state / action:      queued tasks per type; single global sequential snapshot processor
Location in codebase:       job · bookmarks/admin.py:29-75; services/tasks.py:274-324; settings/base.py:178
Currently surfaced in UI:   admin-only (raw queue for staff); users get a one-off "Queued N" message
User relevance:             medium
Surfacing complexity:       requires new computation (per-user counts from BookmarkAsset.status)
Surface gap severity:       low · LE-006

### List/search result totals
Data / state / action:      paginator.count for every list/search/bundle view
Location in codebase:       computed · bookmarks/views/contexts.py:220-222
Currently surfaced in UI:   partial (bulk select-across label, bundle preview only)
User relevance:             medium
Surfacing complexity:       UI-only change
Surface gap severity:       low · LE-053

### Bundles (filters, order, dates, bookmark count)
Data / state / action:      BookmarkBundle fields; count derivable
Location in codebase:       model · bookmarks/models.py:183-222; views/bundles.py:16-19
Currently surfaced in UI:   partial (fields editable; no count on index; dates unused, low value)
User relevance:             low
Surfacing complexity:       requires new computation
Surface gap severity:       low · instance of LE-053

### Tags (name, bookmark count, date_added)
Data / state / action:      Tag rows; counts computed on Tags page
Location in codebase:       model · bookmarks/models.py:21-27; views/tags.py:29-47
Currently surfaced in UI:   yes (Tags page with counts, unused filter)
User relevance:             medium
Surfacing complexity:       UI-only change
Surface gap severity:       none (API lacks counts: LE-040, api lens)

### Auto-tagging rules and resulting auto tags
Data / state / action:      rules text; tags applied on save
Location in codebase:       model/API · models.py:451; api/routes.py:115-131; templates/bookmarks/form.html:173-181
Currently surfaced in UI:   yes (settings, "Auto tags:" hint on the form)
User relevance:             medium
Surfacing complexity:       UI-only change
Surface gap severity:       none

### User profile preferences (all UserProfile fields)
Data / state / action:      ~30 display/behaviour settings
Location in codebase:       model · bookmarks/models.py:348-462; forms.py:308-362
Currently surfaced in UI:   yes (every field in UserProfileForm / search preferences)
User relevance:             high
Surfacing complexity:       UI-only change
Surface gap severity:       none

### Date filter params (added_since, modified_since)
Data / state / action:      lower-bound date filters on list queries
Location in codebase:       model/API · bookmarks/models.py:239-259; queries.py:238-248
Currently surfaced in UI:   partial (URL parameter and API only; no control)
User relevance:             medium
Surfacing complexity:       UI-only change
Surface gap severity:       low · covered by LE-042 (search lens, a broader date-range feature; not refiled)

### Sharing state (shared flag, enable_sharing, enable_public_sharing, guest profile)
Data / state / action:      per-bookmark shared flag; per-user sharing switches
Location in codebase:       model · models.py:68,430-431; queries.py:53-55
Currently surfaced in UI:   yes (unshare action, shared filter, settings); per-bookmark public vs instance-only is LE-032 (team lens)
User relevance:             medium
Surfacing complexity:       UI-only change
Surface gap severity:       none

### Feed token
Data / state / action:      one key per user unlocking all private feeds; delete/reset action exists in admin
Location in codebase:       model/admin · models.py:492-512; admin.py:316; views/settings.py:178
Currently surfaced in UI:   partial (feed URLs shown; reset only via admin)
User relevance:             high
Surfacing complexity:       UI-only change
Surface gap severity:       high · LE-027

### API tokens
Data / state / action:      name, created, key; delete
Location in codebase:       model · models.py:515-534; templates/settings/integrations.html:144-150
Currently surfaced in UI:   yes (list with created date and delete)
User relevance:             medium
Surfacing complexity:       UI-only change
Surface gap severity:       none (last-used not tracked: LE-024, api lens)

### Account and auth (username, last_login, date_joined, is_staff/is_superuser, sign-in method)
Data / state / action:      contrib.auth User fields; OIDC username claim
Location in codebase:       model/config · admin.py:301; settings/base.py:210-240; templates/shared/nav_menu.html:40
Currently surfaced in UI:   admin-only
User relevance:             low (medium on shared SSO instances)
Surfacing complexity:       UI-only change
Surface gap severity:       low · LE-054

### Sessions
Data / state / action:      django.contrib.sessions rows (not indexed per user); SESSION_COOKIE_AGE
Location in codebase:       config · settings/base.py:199
Currently surfaced in UI:   no
User relevance:             low
Surfacing complexity:       requires new computation (per-user session tracking)
Surface gap severity:       low · not filed (needs new tracking; password change already ends other sessions)

### Toasts (release/migration notices)
Data / state / action:      Toast rows with acknowledged flag
Location in codebase:       model · models.py:485-489; views/toasts.py:8-12
Currently surfaced in UI:   partial (until dismissed)
User relevance:             low
Surfacing complexity:       UI-only change
Surface gap severity:       low · LE-035

### Import results
Data / state / action:      ImportResult counts; per-entry failures, in-file duplicates, dropped tags logged only
Location in codebase:       computed/log · services/importer.py:16-20,105,161; views/settings.py:263
Currently surfaced in UI:   partial (counts only)
User relevance:             high
Surfacing complexity:       requires new computation (collect reasons)
Surface gap severity:       medium · LE-015

### Instance feature flags (LD_DISABLE_BACKGROUND_TASKS, LD_ENABLE_SNAPSHOTS, LD_DISABLE_ASSET_UPLOAD, LD_ENABLE_REFRESH_FAVICONS)
Data / state / action:      env flags that switch user-facing features on/off
Location in codebase:       config · settings/base.py:170,303,325,331; services/tasks.py:43-247
Currently surfaced in UI:   partial (snapshot/upload/refresh flags hide controls; background-tasks flag does not)
User relevance:             medium
Surfacing complexity:       UI-only change
Surface gap severity:       medium · LE-052

### Instance limits (LD_REQUEST_MAX_CONTENT_LENGTH, LD_SNAPSHOT_PDF_MAX_SIZE, LD_REQUEST_TIMEOUT, TZ)
Data / state / action:      upload cap, PDF cap, request timeout, display time zone
Location in codebase:       config · uwsgi.ini:27-35; settings/base.py:130,351
Currently surfaced in UI:   no
User relevance:             low
Surfacing complexity:       requires API addition (upload cap isn't read by Django)
Surface gap severity:       low · LE-055 (PDF cap is an LE-002 instance; timeout is LE-017; TZ not filed, admin sets it to their own zone)

### Global settings (landing page, guest profile, link prefetch)
Data / state / action:      instance-wide settings
Location in codebase:       model · models.py:541-571; views/settings.py:45,127
Currently surfaced in UI:   yes (superusers)
User relevance:             low
Surfacing complexity:       UI-only change
Surface gap severity:       none (operator data)

### Version info
Data / state / action:      app version + latest GitHub release
Location in codebase:       computed · views/settings.py:140-159
Currently surfaced in UI:   yes (Settings > About)
User relevance:             low
Surfacing complexity:       UI-only change
Surface gap severity:       none

### Backups
Data / state / action:      backup / full_backup management commands
Location in codebase:       management · management/commands/backup.py, full_backup.py
Currently surfaced in UI:   admin-only (CLI)
User relevance:             low
Surfacing complexity:       requires new computation
Surface gap severity:       none here (per-user export is LE-019, import-export lens)

## 3. Findings (11: 7 reused, 4 new)

Reused (category added): LE-002 errors, LE-005 usage, LE-006 system-state, LE-012 fields, LE-015 errors, LE-027 account, LE-035 communication.
New: LE-052 (configuration, medium), LE-053 (relationships, low), LE-054 (account, low), LE-055 (system-state, low, verified false).

Considered and not included: LE-001 (search filter, not hidden data), LE-009/LE-024/LE-017 (data not tracked), LE-033/LE-038 (admin-only actions, filed as self-serve/bulk edits rather than visibility), LE-040 (API, not UI), LE-042 (date params exist but the finding asks for a broader feature).

## 4. Surface gap profile

```
Total backend data categories inventoried:   25
Categories with no UI surface:               5 (20%): 2 no (sessions, instance limits) + 3 admin-only (Huey queue, account/auth, backups)
Categories with partial UI surface:          11 (44%)
Data requiring UI-only changes to surface:   5 findings (LE-012, LE-027, LE-035, LE-052, LE-054)
Data requiring API additions to surface:     2 findings (LE-002, LE-055)
Data requiring new computation to surface:   4 findings (LE-005, LE-006, LE-015, LE-053)
Most valuable unsurfaced data category:      Feed token reset (LE-027, High): a leaked credential the user can see but not revoke.
                                             Most valuable unsurfaced *data*: snapshot failure causes (LE-002) and import errors (LE-015).
Most common reason data is unsurfaced:       omission (never-considered 8 of 11; admin-only 2; complexity-underestimated 1)
User segments most affected:                 regular (non-staff) users on multi-user instances: biggest blind spot
                                             (logs, admin queue, admin-only token reset, env flags); single-user
                                             admins can read logs and the admin.
Quick wins identified:                       2 (change_type exactly ["ui"], Medium+): LE-027, LE-052
```

Severity: High 1 (LE-027) · Medium 3 (LE-002, LE-015, background-tasks) · Low 7.
By category: fields 1 · system-state 2 · account 2 · configuration 1 · relationships 1 · errors 2 · audit-trail 0 · communication 1 · usage 1.


## Findings
See REPORT.md, section "UI surface findings by category".
