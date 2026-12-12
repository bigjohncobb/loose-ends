# LE-015 · Per-bookmark error report after import

Title: Per-bookmark error report after import
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: import-export · Feature: Import, export and API · Status: approved
Root cause: never-considered · Change: ui, computation · UI surface: Error and validation state · Power user: Import, export and data portability

## Current behavior
When some entries fail, the user sees only 'N bookmarks could not be imported. Please check the logs for more details.' Regular users can't read server logs; on a multi-user instance that means asking the admin, and even the admin gets a log line truncated to 100 characters per entry. Duplicate URLs within the file are counted as 'failed' although they were deliberately skipped, and tags longer than 64 characters are dropped with only a server log warning. Code: ImportResult holds counts only; failures go to `logging.exception`/`logger.warning`.

## Expected behavior
After an import the user sees which entries failed or were skipped (URL, title, reason), with duplicates and dropped tags reported separately from real errors, and can download that list to fix and re-import.

## Context
ImportResult already tracks total/success/failed and imported_urls (importer.py:16-20); adding a list of (url, reason) to it and rendering it on the settings page is a small change.

Evidence:
- `bookmarks/views/settings.py:263`: message tells the user to 'check the logs'
- `bookmarks/services/importer.py:161`: in-file duplicates logged and counted as failed
- `bookmarks/services/importer.py:105`: over-long tags dropped with only a log warning
- `bookmarks/services/importer.py:16`: ImportResult carries counts only, so the per-entry reasons never reach the view

Workaround today: Support tickets: Likely: the user asks the instance admin to grep the container logs for the failed entries, or diffs the source file against an export by hand.

## Scope
bookmarks/services/importer.py, bookmarks/views/settings.py, settings template; web, regular users and the CLI command output.

## What Done Looks Like
- [ ] After an import with failures, the settings page lists each failed entry with its URL and the reason
- [ ] Duplicates inside the file are reported as 'skipped (duplicate)', not as failures
- [ ] Tags dropped for exceeding 64 characters are listed with the bookmark they belonged to
- [ ] The failure list can be downloaded as a file
- [ ] The import_netscape CLI command prints the same summary

<!-- loose-ends key: import-export-api:import-export:import-error-report -->
