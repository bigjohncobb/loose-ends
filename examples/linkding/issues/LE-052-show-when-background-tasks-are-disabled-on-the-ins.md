# LE-052 · Show when background tasks are disabled on the instance

Title: Show when background tasks are disabled on the instance
Priority: normal
Tracker: Bug
Severity: Medium · Effort: low · Lens: surface · Feature: Platform · Status: approved
Root cause: never-considered · Change: ui · UI surface: Configuration and settings

## Current behavior
When the instance runs with LD_DISABLE_BACKGROUND_TASKS=True, favicons, preview images, Internet Archive snapshots, metadata refresh and HTML snapshots silently never happen, but every control for them stays on screen and some report success. A user can tick 'Enable Favicons', 'Enable Preview Images' and 'Internet Archive integration', pick 'Refresh from website' or 'Create HTML snapshot' in the bulk bar, click 'Create HTML snapshot' in the details panel or 'Create missing HTML snapshots' in Settings, and nothing changes. The settings page even answers 'Scheduled favicon update. This may take a while...' or 'No missing snapshots found.' although no task was queued. In code, every task entry point checks the flag and returns early, while the templates gate the controls only on LD_ENABLE_SNAPSHOTS and the user's own profile toggles.

## Expected behavior
When background tasks are disabled, the user can see it: the affected settings and actions are hidden or marked as unavailable on this instance, and the settings page never reports that work was scheduled or that nothing was missing when the feature simply can't run.

## Context
Flag read at `bookmarks/settings/base.py:170`. Early returns: `services/tasks.py:43-50` (Internet Archive), `tasks.py:109-118` (favicons, previews), `tasks.py:161-163` (refresh favicons), `tasks.py:221-223` (refresh metadata), `tasks.py:246-247` (`is_html_snapshot_feature_active` requires background tasks), `tasks.py:366-368` (create missing snapshots returns 0). UI gates ignore the flag: `views/settings.py:34` (`has_snapshot_support = LD_ENABLE_SNAPSHOTS`), `views/contexts.py:241` and `:590` (bulk-bar and details snapshot buttons), `templates/settings/general.html:152-176,200`. Messages: `views/settings.py:78-83` ('Scheduled favicon update') and `:93-96` ('No missing snapshots found.'). The pattern to copy already exists: the snapshot controls are hidden when LD_ENABLE_SNAPSHOTS is off, and `tasks.is_html_snapshot_feature_active()` already combines both flags, so the views can call it instead of reading LD_ENABLE_SNAPSHOTS directly. Docs: `docs/src/content/docs/options.md:43-49`. Search for a UI read path: `grep -rn LD_DISABLE_BACKGROUND_TASKS bookmarks/views bookmarks/templates` returns nothing.

Evidence:
- `bookmarks/services/tasks.py:246`: snapshot feature requires background tasks, UI does not check this
- `bookmarks/views/settings.py:34`: has_snapshot_support reads only LD_ENABLE_SNAPSHOTS
- `bookmarks/views/contexts.py:241`: bulk-bar snapshot option gated only on LD_ENABLE_SNAPSHOTS
- `bookmarks/views/settings.py:95`: 'No missing snapshots found.' shown when the task was skipped because of the flag
- `bookmarks/views/settings.py:79`: 'Scheduled favicon update' shown though schedule_refresh_favicons returns early
- `bookmarks/templates/settings/general.html:152`: favicon, preview and Internet Archive settings shown regardless of the flag

Workaround today: Admin panel, server shell or logs: Likely: the user notices favicons or snapshots never appear, searches the docs or issue tracker, and asks the admin to check the container environment.

In the issue tracker:
- Related: [#1249](https://github.com/sissbruecker/linkding/issues/1249) Background tasks queue but don't execute (Huey not running) (open). Tasks queue but never run; owner's first guess is LD_DISABLE_BACKGROUND_TASKS, user couldn't tell

Instances (same root cause):
- Favicons (tasks.py:109)
- Preview images (tasks.py:115)
- Internet Archive snapshots (tasks.py:43)
- Refresh from website (tasks.py:221)
- HTML snapshots, single, bulk and 'create missing' (tasks.py:246, 366)
- Refresh favicons button (tasks.py:161)

Other readings: On a single-user instance the admin set the flag and knows it, so the cost is confusion months later. On a multi-user instance the other users have no way to learn the flag exists. The flag is documented as a troubleshooting switch, so it may be left on after the problem is gone.

## Scope
bookmarks/views/settings.py, bookmarks/views/contexts.py, templates/settings/general.html, bulk_edit_bar.html, details/assets.html; all users of an instance with the flag set; web. No migration.

## What Done Looks Like
- [ ] With LD_DISABLE_BACKGROUND_TASKS=True, the settings page shows that favicons, preview images, Internet Archive and HTML snapshots are unavailable on this instance (or hides those settings)
- [ ] With the flag set, 'Create HTML snapshot' is not offered in the details panel or the bulk bar, and 'Refresh from website' is not offered or says it is unavailable
- [ ] With the flag set, 'Refresh favicons' and 'Create missing HTML snapshots' never report 'Scheduled' or 'No missing snapshots found.'
- [ ] With the flag unset, all controls and messages behave as today

<!-- loose-ends key: platform:surface:background-tasks-disabled-state -->
