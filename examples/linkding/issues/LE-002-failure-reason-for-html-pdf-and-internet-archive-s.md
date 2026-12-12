# LE-002 · Failure reason for HTML, PDF and Internet Archive snapshots

Title: Failure reason for HTML, PDF and Internet Archive snapshots
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: exceptions · Feature: Archiving and assets · Status: approved
Root cause: complexity-underestimated · Change: ui, api · UI surface: Error and validation state

## Current behavior
When a snapshot fails, the user sees the asset in red with '(failed)' and nothing else. Whether it was bot detection, a timeout, a blocked internal address or a PDF over the size limit is written only to the server log. The troubleshooting docs give a different remedy for each cause (use the Singlefile extension, raise LD_SINGLEFILE_TIMEOUT_SEC, change LD_SINGLEFILE_OPTIONS), but the user cannot tell which applies. Internet Archive failures (rate limiting, Wayback errors) are caught and logged with no state recorded at all, so the user never learns the page was not archived.

## Expected behavior
The user can see why a snapshot failed, in the bookmark details and through the API, with a pointer to the matching remedy, and can tell when an Internet Archive save did not succeed.

## Context
`bookmarks/services/assets.py:53-56` sets STATUS_FAILURE and re-raises; `bookmarks/services/tasks.py:345-349` only logs the exception. `PdfTooLargeError` (`assets.py:26,110-121`) and `BlockedAddressError` (`assets.py:45-47`) are distinct, recognisable causes. Wayback: `tasks.py:84-92` swallows TooManyRequestsError and WaybackError after logging; `Bookmark` has only `web_archive_snapshot_url` (`models.py:63`), no status. `BookmarkAsset` has no error field (`models.py:140-148`). Troubleshooting doc: `docs/src/content/docs/troubleshooting.md:30-39`.

Evidence:
- `bookmarks/services/tasks.py:345`: snapshot exception only logged
- `bookmarks/services/assets.py:53`: status set to failure, cause discarded
- `bookmarks/services/tasks.py:84`: Wayback rate-limit and errors logged, nothing stored
- `docs/src/content/docs/troubleshooting.md:32`: remedies depend on the failure cause

Workaround today: Admin panel, server shell or logs: The self-hosting admin reads the container logs (docker logs) to find the cause, then guesses which troubleshooting step applies.

Instances (same root cause):
- HTML snapshot failure (services/tasks.py:345)
- PDF download over size limit (services/assets.py:110)
- Internet Archive save failure (services/tasks.py:84)

Other readings: On a single-user self-hosted instance the user is also the admin and can read the container logs, which makes this a convenience; on multi-user instances non-admin users have no way to see the logs.

## Scope
`BookmarkAsset` model (new short error/reason field, migration), `services/assets.py`, `services/tasks.py`, details template `details/assets.html`, `BookmarkAssetSerializer` (`api/serializers.py:181`). Regular users; web and API.

## What Done Looks Like
- [ ] A failed HTML snapshot shows a short reason (e.g. timeout, blocked address, HTTP error code) next to '(failed)' in bookmark details
- [ ] A PDF over LD_SNAPSHOT_PDF_MAX_SIZE shows that the size limit was the cause
- [ ] The asset API response includes the failure reason for failed assets
- [ ] A failed Internet Archive save is recorded and visible on the bookmark, distinct from 'never attempted'
- [ ] No stack traces or internal paths are shown to the user

<!-- loose-ends key: archiving-assets:exceptions:snapshot-failure-reason -->
