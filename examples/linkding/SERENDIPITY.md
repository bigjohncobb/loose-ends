# Serendipity audit: linkding

2026-12-13 · commit 33a9c58 · audit #6 (`--lenses serendipity`)

## Applicability
**Mixed.** linkding is mainly a retrieval tool: users save links and find them again by search, tag and bundle, and focus is right for most of it. Two surfaces have something to discover: the user's **own collection**, which grows to thousands of links saved over years and is only ever met newest first, and **other users' shared bookmarks** on a multi-user instance. The audit covers those, plus the transitional moments (empty results, the details panel). Forms, settings, admin, the API and import/export are out of scope.

## Scope statement
```
Audit scope:       bookmark list, archive, search results and their empty state, tag cloud, bundles sidebar,
                   details panel, shared and public shared views, RSS feeds. Verdict: mixed.
Success criteria:  every surface where a user meets bookmarks has its selection logic read from the code,
                   and each opportunity passes the five checks in references/serendipity.md §4.
Assumptions:       most instances are single-user, so the shared views matter only on multi-user instances;
                   no click or visit tracking exists, so "least visited" orderings aren't available.
Out of scope:      the bookmark form, settings, admin, API, import/export, reader mode (high-intent or
                   transactional; focus is right). Anything using other users' private data.
```

## Summary
- 12 surfaces inventoried: serendipity present on 0, partial on 2 (tag cloud, shared view), none on 10.
- Biggest opportunity: **LE-059, a useful empty state for searches with no results** (Medium; requested in #84). It's a transitional moment that now misleads ("You have no bookmarks yet").
- 3 findings: LE-059 (transitional), LE-060 random order (interaction, #1061), LE-061 related bookmarks in the details panel (content). See REPORT.md, "Serendipity opportunities by dimension".
- Considered and dropped: "on this day" resurfacing (no demand in 838 issues, and LE-060's random order covers the long tail), aggregate "popular on this instance" (most instances have one user, and it raises privacy questions for small groups), and a random pick in the feeds (an instance of LE-060).

## Discovery surface inventory

### Bookmark list
Surface:                     /bookmarks, the main list · `bookmarks/views/bookmarks.py`, `templates/bookmarks/bookmark_list.html`
Content type:                the user's own bookmarks
Current selection logic:     recency by default (`models.py:255` added_desc); user can pick added/modified/title (`queries.py:294-307`)
User intent at this moment:  browsing or retrieval
Repeat exposure risk:        yes: the same newest items first, every visit
Cross-domain potential:      medium: the long tail of years-old bookmarks
Serendipity present:         no
Serendipity opportunity:     medium: a random order (LE-060) for users who treat it as a reading pile

### Search results
Surface:                     the bookmark list with `q` · `bookmarks/queries.py`, `services/search_query_parser.py`
Content type:                own bookmarks matching words, phrases and tags
Current selection logic:     literal match over title, description, notes and URL; optional lax tag mode
User intent at this moment:  high-intent search
Repeat exposure risk:        no
Cross-domain potential:      low
Serendipity present:         no
Serendipity opportunity:     low: exact retrieval is right here (only the empty case below)

### Empty result state
Surface:                     `templates/bookmarks/empty_bookmarks.html`, included by `bookmark_list.html:2` and `bundles/preview.html`
Content type:                a message
Current selection logic:     none: "invalid query" or "You have no bookmarks yet" (also for a search with no matches)
User intent at this moment:  transitional (a dead end)
Repeat exposure risk:        no
Cross-domain potential:      high: the same query in the archive or shared view, a looser query
Serendipity present:         no
Serendipity opportunity:     medium: LE-059

### Tag cloud (sidebar)
Surface:                     `templates/bookmarks/tag_cloud.html`, `TagCloudContext` `views/contexts.py:460`
Content type:                tags of the bookmarks in the current result
Current selection logic:     tags of the matching bookmarks, alphabetical groups (`views/contexts.py:421`)
User intent at this moment:  browsing
Repeat exposure risk:        no
Cross-domain potential:      medium: co-occurring tags lead sideways
Serendipity present:         partial: after selecting a tag, the cloud shows the tags that co-occur with it
Serendipity opportunity:     low

### Bundles (sidebar)
Surface:                     `BundlesContext` `views/contexts.py` (order_by("order"))
Content type:                the user's saved filters
Current selection logic:     manual order
User intent at this moment:  navigation
Repeat exposure risk:        n/a
Cross-domain potential:      none
Serendipity present:         no
Serendipity opportunity:     none: these are the user's own shortcuts

### Details panel
Surface:                     `templates/bookmarks/details/form.html`, `BookmarkDetailsContext` `views/contexts.py:567`
Content type:                one bookmark: URL, files, tags, date, description, notes
Current selection logic:     n/a (one record); tags link to a search
User intent at this moment:  passive / transitional
Repeat exposure risk:        no
Cross-domain potential:      medium: other bookmarks from the same site or with the same tags
Serendipity present:         no
Serendipity opportunity:     low to medium: LE-061

### Archive
Surface:                     /bookmarks/archived · `ArchivedBookmarkListContext`
Content type:                own archived bookmarks
Current selection logic:     as the bookmark list
User intent at this moment:  retrieval
Repeat exposure risk:        yes
Cross-domain potential:      low
Serendipity present:         no
Serendipity opportunity:     low: covered by LE-060's instances

### Shared bookmarks
Surface:                     /bookmarks/shared · `SharedBookmarksContext` `views/contexts.py:111`, `UserListContext`
Content type:                other users' shared bookmarks on the instance
Current selection logic:     recency, filter by user
User intent at this moment:  browsing
Repeat exposure risk:        yes
Cross-domain potential:      high: other people's collections
Serendipity present:         partial: it is a social discovery surface, but newest-first only
Serendipity opportunity:     low: saving a found bookmark is LE-030; random order is an instance of LE-060

### Public shared page (guests)
Surface:                     /bookmarks/shared for unauthenticated visitors
Content type:                publicly shared bookmarks
Current selection logic:     recency
User intent at this moment:  browsing
Repeat exposure risk:        yes
Cross-domain potential:      medium
Serendipity present:         no
Serendipity opportunity:     low (its empty state is part of LE-059)

### RSS feeds
Surface:                     `bookmarks/feeds.py` (all, unread, shared, public)
Content type:                bookmarks as feed items
Current selection logic:     the query's order, newest first
User intent at this moment:  passive
Repeat exposure risk:        no
Cross-domain potential:      low
Serendipity present:         no
Serendipity opportunity:     low: "a random link a day" (#1061) is an instance of LE-060

### Reader mode and snapshots
Surface:                     `assets.read`, `templates/bookmarks/read.html`
Content type:                one archived page
Current selection logic:     n/a
User intent at this moment:  reading
Repeat exposure risk:        no
Cross-domain potential:      low
Serendipity present:         no
Serendipity opportunity:     none: focus is right while reading

### In-app notices (toasts)
Surface:                     `Toast` `models.py:485`
Content type:                release and migration notices
Current selection logic:     unacknowledged, by date
User intent at this moment:  passive
Repeat exposure risk:        no
Cross-domain potential:      none
Serendipity present:         no
Serendipity opportunity:     none
