# LE-029 · Shared feeds that surface newly shared older bookmarks

Title: Shared feeds that surface newly shared older bookmarks
Priority: normal
Tracker: Feature
Severity: Medium · Effort: low · Lens: notifications · Feature: Sharing and feeds · Status: approved
Root cause: never-considered · Change: api · Collaboration: Activity and catch-up visibility · Power user: Notification and alert control

## Current behavior
When a user shares a bookmark they saved a year ago, followers of the shared or public shared feed are unlikely to see it: feeds are always ordered by date added and cut to the latest 100, and each item's pubDate is the date added. A user with more than 100 shared bookmarks who shares an old one publishes nothing new to subscribers. The feed accepts no sort parameter.

## Expected behavior
Subscribers to a shared feed see bookmarks when they are newly shared (or modified), with a date that reflects that, so sharing an older bookmark reaches them.

## Context
`BaseBookmarksFeed.get_object` builds `BookmarkSearch` without `sort` (bookmarks/feeds.py:43-49), so the default `added_desc` applies (bookmarks/models.py:255, queries.py:307). `item_pubdate` returns `date_added` (feeds.py:67-68). Sharing already bumps `date_modified` (bookmarks/services/bookmarks.py:185-187), and the query layer already supports `modified_desc` (queries.py:303), so accepting a `sort` parameter (or defaulting shared feeds to modified order) reuses existing pieces. A dedicated `shared_at` timestamp would be more precise but needs a migration.

Evidence:
- `bookmarks/feeds.py:43`: BookmarkSearch built from q, user, unread, shared, bundle only; no sort
- `bookmarks/feeds.py:67`: item_pubdate is date_added
- `bookmarks/feeds.py:55`: default limit 100
- `bookmarks/services/bookmarks.py:185`: share_bookmarks updates date_modified, which feeds ignore

Workaround today: Email and chat threads: Send the link to followers directly, since the feed won't carry it (likely).

Other readings: The feed may be meant as 'bookmarks in order saved', not 'what was just shared'. Feed readers that dedupe by GUID may still show an item that appears within the top 100, so the impact is mainly for users with more than 100 shared bookmarks.

## Scope
bookmarks/feeds.py, integrations help text; subscribers of shared and public shared feeds; RSS. Optional migration for a shared_at field.

## What Done Looks Like
- [ ] A feed URL with sort=modified_desc (or the shared feeds by default) lists a just-shared old bookmark first
- [ ] The item date for that bookmark reflects when it was shared or modified, not only when it was added
- [ ] The limit parameter still applies after the new ordering
- [ ] The Integrations page documents the sort option

<!-- loose-ends key: sharing-feeds:notifications:feed-newly-shared-items -->
