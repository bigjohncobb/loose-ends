# LE-008 · Trash and restore for deleted bookmarks

Title: Trash and restore for deleted bookmarks
Priority: high
Tracker: Feature
Severity: High · Effort: medium · Lens: undo · Feature: Bookmarks · Status: approved · Risk: Data loss
Root cause: never-considered · Change: ui, architecture · Power user: Bulk operations and scale

## Current behavior
Deleting a bookmark, singly or in bulk, removes it permanently. A user who selects "All N bookmarks" across a search, picks Delete instead of Archive in the bulk dropdown and confirms the generic "Are you sure?" loses every matching bookmark, with its notes, tags and HTML snapshot files. There is no trash, no undo toast and no restore. The only way back is the instance admin restoring a database backup taken earlier, which also rolls back every other change made since. In code, `remove` calls `bookmark.delete()` and `delete_bookmarks` runs a queryset `.delete()`; the model has no soft-delete field; the asset post_delete signal removes snapshot files from disk; the confirm question is the same for every bulk action and doesn't state the count.

## Expected behavior
Deleted bookmarks go to a trash the user can open, where they can restore one or many (with tags, notes and assets intact) or empty it, within a retention period. After a delete, the user is told how many bookmarks were deleted and can undo right away. The bulk delete confirmation names the action and the number of bookmarks affected.

## Context
Archive already gives a soft state (`is_archived`) with its own list and bulk unarchive (`views/bookmarks.py:399-402`), so the list, filter and bulk patterns for a trash view exist. Snapshot and upload files are deleted by `bookmark_asset_deleted` (`models.py:173`) and preview images by `bookmark_deleted` (`models.py:116`), so a restore needs those deletions deferred until the trash is emptied. The confirm dropdown falls back to "Are you sure?" (`frontend/components/confirm-dropdown.js:70`) and the bulk Execute button sets no `data-confirm-question`. Bulk delete via "select across" acts on the whole filtered query (`views/bookmarks.py:392-394`).

Evidence:
- `bookmarks/views/bookmarks.py:255`: remove(): bookmark.delete(), hard delete
- `bookmarks/services/bookmarks.py:117`: delete_bookmarks: queryset .delete() over selection or all filtered results
- `bookmarks/views/bookmarks.py:392`: bulk_select_across applies the action to the whole filtered query
- `bookmarks/models.py:173`: post_delete signal removes snapshot/upload files from disk
- `bookmarks/templates/bookmarks/bulk_edit_bar.html:31`: Execute button uses data-confirm with no question, so every bulk action asks only "Are you sure?"
- `bookmarks/frontend/components/confirm-dropdown.js:70`: default question text "Are you sure?"

Workaround today: Restoring a backup: Likely: the instance admin restores a database backup made with the backup command (docs/backups.md) and loses later changes, or the user re-imports an old Netscape export, which doesn't bring back notes or snapshots.

Other readings: Archive is linkding's existing 'get it out of the way' state, so the maintainer may consider archive-before-delete enough and keep delete deliberately final. Even under that reading, a count-bearing confirmation on bulk delete (effort S) addresses the mis-click risk. Severity is High rather than Blocker because a confirmation exists and backups are documented (docs/backups.md), but restoring one needs the instance admin and rolls back unrelated changes.

## Scope
Bookmark model (soft-delete field, migration), services/bookmarks.py delete paths, views/bookmarks.py single and bulk delete, a trash list view and template, asset and preview-file deletion signals, confirm dropdown text, all queries that list bookmarks (must exclude trashed), the REST API DELETE (which should behave consistently). Regular users, desktop and mobile web.

## What Done Looks Like
- [ ] Deleting a bookmark from the list, details or bulk bar moves it to a trash view instead of removing it from the database
- [ ] From the trash, the user can restore selected bookmarks or all of them, and restored bookmarks keep their tags, notes, snapshots and uploads
- [ ] Trashed bookmarks don't appear in the active, archived or shared lists, search, feeds or the tag cloud counts
- [ ] Asset and preview-image files are only removed from disk when a bookmark is permanently deleted (emptied from trash or past retention)
- [ ] The bulk delete confirmation states the action and the number of bookmarks, e.g. "Delete 1,240 bookmarks?"
- [ ] After a delete, a message shows how many bookmarks were deleted with an Undo action

<!-- loose-ends key: bookmarks:undo:restore-deleted-bookmarks -->
