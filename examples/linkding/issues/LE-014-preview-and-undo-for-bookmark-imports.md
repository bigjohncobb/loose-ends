# LE-014 · Preview and undo for bookmark imports

Title: Preview and undo for bookmark imports
Priority: high
Tracker: Feature
Severity: High · Effort: medium · Lens: undo · Feature: Import, export and API · Status: approved · Risk: Data loss
Root cause: never-considered · Change: ui, computation · Power user: Import, export and data portability

## Current behavior
A user uploads a Netscape HTML file and the import runs straight away. Bookmarks whose URL already exists are overwritten with the file's values: date added, unread state, and title, description and notes whenever the file has them. Re-importing an older export, or another tool's export, therefore silently reverts edits the user made in linkding, and a wrong file adds hundreds or thousands of bookmarks. There is no preview or dry run showing how many will be created vs. updated, imported bookmarks are not marked in any way, and there is no undo. Code: `bookmark_import` calls `import_netscape_html` directly; `_copy_bookmark_data` overwrites fields and `_import_batch` bulk-updates them; nothing records which bookmarks an import touched.

## Expected behavior
Before committing, the user sees how many bookmarks will be created, updated (with which fields changing) and skipped, and can choose whether existing bookmarks are updated or left alone. After an import, the user can find the bookmarks it created (e.g. via an import tag) and roll the import back.

## Context
The settings page says the import 'will execute a sync where new bookmarks are added and existing ones are updated' (general.html:291), so updating is disclosed, but the user can't see or limit what will change. The only recovery is restoring a backup, which needs the admin and also reverts everything else since then. Bulk delete with select-across exists in the bookmark list (views/bookmarks.py:391-395), so removing created bookmarks is possible only if the user can filter them, which they can't without an import marker. Tagging imported bookmarks via the existing TagCache/bulk relationship code in importer.py would be a cheap first step.

Evidence:
- `bookmarks/views/settings.py:256`: file read and imported immediately, no preview step
- `bookmarks/services/importer.py:264`: date_added overwritten on existing bookmarks
- `bookmarks/services/importer.py:271`: unread overwritten unconditionally
- `bookmarks/services/importer.py:201`: bulk_update of title, description, notes, dates, unread, shared on matched bookmarks
- `bookmarks/templates/settings/general.html:291`: UI describes import as a sync that updates existing bookmarks

Workaround today: Restoring a backup: Likely: export all bookmarks before every import as a manual backup, then fix wrong titles or notes by hand or ask the admin to restore a database backup.

Other readings: Merging by URL may be a deliberate choice so that re-importing a newer export from another tool refreshes data. Under that reading the gap is the missing preview and 'add only' option, not the merge itself. Severity could be Medium if one treats an admin backup restore as an acceptable workaround.

## Scope
bookmarks/services/importer.py, bookmarks/views/settings.py, bookmarks/templates/settings/general.html, management command import_netscape. Regular users on web; a model or field for import batches would need a migration.

## What Done Looks Like
- [ ] Uploading a file shows a summary (to create, to update, duplicates or invalid entries skipped) before anything is written
- [ ] The user can choose 'only add new bookmarks' so existing bookmarks are never modified
- [ ] Every bookmark created by an import can be found afterwards (an import tag or an import filter)
- [ ] The user can undo the most recent import: created bookmarks are removed and updated ones get their previous field values back
- [ ] Undo affects only the importing user's bookmarks

<!-- loose-ends key: import-export-api:undo:undo-import -->
