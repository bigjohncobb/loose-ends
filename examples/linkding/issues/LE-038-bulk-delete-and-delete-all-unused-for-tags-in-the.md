# LE-038 · Bulk delete and "delete all unused" for tags in the UI

Title: Bulk delete and "delete all unused" for tags in the UI
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: bulk · Feature: Tags · Status: approved
Root cause: admin-only · Change: ui · Power user: Bulk operations and scale

## Current behavior
After a large browser import a user may hold hundreds of stray tags. The Tags page can filter to "Show only unused tags", but each one must be removed with its own Remove button and confirmation, 50 per page. Bulk delete and "Delete unused tags" exist only as Django admin actions, which non-staff users on a shared instance can't open. docs/admin.md still says "linkding UI currently only allows to create or assign tags", although the UI now has rename, merge and delete.

## Expected behavior
From the Tags page a user can select several tags (or all tags matching the current filter) and delete them in one action, and can remove all unused tags in one step.

## Context
Admin already implements the logic: `AdminTag.delete_unused_tags` (`admin.py:248-270`). Bookmarks already have a bulk-edit bar with select-across (`views/bookmarks.py:385-410`, `templates/bookmarks/bulk_edit_bar.html`), the pattern to copy. Per CONTEXT.md an admin-covered gap is Low unless regular users can't reach the admin; non-staff users can't.

Evidence:
- `bookmarks/views/tags.py:19-23`: delete handles a single delete_tag id
- `bookmarks/templates/tags/index.html:104-108`: per-row Remove button, no row selection
- `bookmarks/admin.py:237`: actions = ['delete_unused_tags'] in admin only
- `docs/src/content/docs/admin.md`: 'linkding UI currently only allows to create or assign tags' (stale)
- `docs/src/content/docs/admin.md:55`: 'While linkding UI currently only allows to create or assign tags, you can use the admin app to manage your tags' (stale; the UI can now rename, merge, delete)

Workaround today: Admin panel, server shell or logs: Staff follow docs/admin.md to the Django admin 'Delete unused tags' action; regular users filter to unused tags and click Remove + confirm on each one, or ask the admin (support-ticket).

In the issue tracker:
- Requested: [#1528](https://github.com/sissbruecker/linkding/issues/1528) Automatically clean up unused tags (open, 1 +1). Wants unused tags cleaned up automatically; commenter found the unused filter hard to discover

Other readings: On single-user instances the owner is usually staff and can use the admin action, which makes this Low there; Medium applies to multi-user instances where regular users can't reach the admin.

## Scope
bookmarks/views/tags.py (tags_index), templates/tags/index.html, docs/src/content/docs/admin.md; web; regular (non-staff) users. No migration.

## What Done Looks Like
- [ ] On /tags, the user can select multiple tags and delete them with one confirmation
- [ ] With "Show only unused tags" active, one action deletes every unused tag across all pages and reports the count
- [ ] Bulk delete only affects tags owned by the current user
- [ ] docs/admin.md no longer states that the UI cannot manage tags

<!-- loose-ends key: tags:bulk:delete-unused-tags -->
