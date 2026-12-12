# LE-037 · Update bundles and auto-tag rules on tag rename, merge or delete

Title: Update bundles and auto-tag rules on tag rename, merge or delete
Priority: normal
Tracker: Bug
Severity: Medium · Effort: low · Lens: lifecycle · Feature: Tags · Status: approved
Root cause: never-considered · Change: computation, ui · Power user: Customization and configuration

## Current behavior
When a user renames, merges or deletes a tag on the Tags page, only the tag row and its bookmark links change. Bundles store tag names as text (any/all/excluded tags) and auto-tagging rules are free text, so they keep the old name: a bundle that required `js` now shows nothing after `js` is merged into `javascript`, an excluded tag stops excluding, and an auto-tagging rule `github.com js` silently re-creates the merged-away `js` tag on the next save (get_or_create_tag creates missing tags). Nothing tells the user which bundles or rules reference the tag.

## Expected behavior
Renaming or merging a tag updates every bundle and auto-tagging rule that refers to it, or at least lists the affected bundles and rules so the user can fix them; deleting a tag warns when bundles or rules still reference it.

## Context
Rename: `views/tags.py:88-109` saves the Tag only. Merge: `views/tags.py:112-156` re-points bookmark links and deletes the merged tags. Delete: `views/tags.py:19-23`. No code reads `BookmarkBundle.any_tags/all_tags/excluded_tags` or `UserProfile.auto_tagging_rules` outside filtering and rule evaluation (grep of `any_tags` and `auto_tagging_rules` across bookmarks/*.py). Bundles match tags by name (`queries.py:189-212`); rules create tags by name via `services/bookmarks.py:226-240` -> `get_or_create_tags`.

Evidence:
- `bookmarks/views/tags.py:94-97`: rename saves the tag only
- `bookmarks/views/tags.py:122-149`: merge updates bookmark links and deletes tags; bundles/rules untouched
- `bookmarks/models.py:200-202`: bundle tag filters stored as free-text names
- `bookmarks/models.py:451`: auto_tagging_rules is a TextField of names
- `bookmarks/services/tags.py:18-25`: missing tag names are created, so stale rules resurrect merged tags

Workaround today: Repeating the step by hand, one record at a time: Likely: after each rename or merge the user opens every bundle and the auto-tagging textarea and edits the old tag name by hand, if they remember to.

Instances (same root cause):
- Tag rename vs bundles
- Tag rename vs auto-tagging rules
- Tag merge vs bundles
- Tag merge vs auto-tagging rules (re-creates merged tag)
- Tag delete vs bundles and rules (no warning)

Other readings: Storing names as text may be a deliberate simplicity choice; the minimal fix is a warning listing references rather than automatic rewriting.

## Scope
bookmarks/views/tags.py (edit, merge, delete), possibly a services/tags.py helper; BookmarkBundle text fields; UserProfile.auto_tagging_rules; web only (API has no rename). No migration needed.

## What Done Looks Like
- [ ] Renaming tag A to B changes A to B in every bundle's any/all/excluded tags of that user
- [ ] Merging A into B replaces A with B in bundles and in auto-tagging rules, without creating duplicates in a field
- [ ] After merging A into B, saving a bookmark that matches a rule that used A does not re-create tag A
- [ ] Deleting a tag that a bundle or rule references shows which bundles/rules are affected before confirming
- [ ] Other users' bundles and rules are never changed

<!-- loose-ends key: tags:lifecycle:propagate-tag-rename -->
