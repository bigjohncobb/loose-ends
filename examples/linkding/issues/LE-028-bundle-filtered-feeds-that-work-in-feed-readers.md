# LE-028 · Bundle-filtered feeds that work in feed readers

Title: Bundle-filtered feeds that work in feed readers
Priority: normal
Tracker: Bug
Severity: Medium · Effort: low · Lens: api · Feature: Sharing and feeds · Status: approved
Root cause: complexity-underestimated · Change: api, ui · Power user: Notification and alert control

## Current behavior
Feeds accept a `bundle` parameter (added in 'Allow filtering feeds by bundle'), but a feed reader requesting /feeds/<key>/all?bundle=3 gets a 404: the bundle is looked up against the session user, and a feed reader has no session, only the feed key. It only works when the URL is opened in a browser where the user is logged in. The parameter is also not listed among the feed parameters on the Integrations page, and no bundle offers a feed link.

## Expected behavior
A user can subscribe to a feed of one of their bundles in any feed reader, authenticated by the feed key alone, and can find that feed URL from the bundle or the Integrations page.

## Context
`BaseBookmarksFeed.get_object` calls `access.bundle_read(request, bundle_id)` (bookmarks/feeds.py:40-41), which resolves `BookmarkBundle.objects.get(pk=..., owner=request.user)` (bookmarks/views/access.py:35-43). No middleware authenticates feed requests from the token (bookmarks/middlewares.py). Feed tests pass only because `setUp` calls `self.client.force_login(user)` (bookmarks/tests/test_feeds.py:24). Fix: look up the bundle with `owner=feed_token.user` (and refuse it for the public feed). CHANGELOG.md:203 announces the feature.

Evidence:
- `bookmarks/feeds.py:40`: bundle resolved via access.bundle_read(request, ...)
- `bookmarks/views/access.py:41`: bundle lookup filtered by owner=request.user (anonymous for feed readers)
- `bookmarks/tests/test_feeds.py:24`: tests log the client in, masking the problem
- `bookmarks/templates/settings/integrations.html:205`: documented feed params list limit, q, unread, shared, user; not bundle

Workaround today: Re-entering or rebuilding from scratch: Rebuild the bundle's tag and search filters by hand as a `q` search query in the feed URL, and keep it in sync when the bundle changes (likely).

In the issue tracker:
- Partly done: [#1151](https://github.com/sissbruecker/linkding/issues/1151) [Feature request] rss feed for bundles or tags (closed, completed). Owner: feeds accept the search q parameter, but 'Filtering by bundles doesn't work yet'

Other readings: If the intent was only for logged-in browser use, it still contradicts the purpose of a key-authenticated feed. Not run against a live instance; conclusion is from code and tests.

## Scope
bookmarks/feeds.py, bookmarks/views/access.py (or a feed-specific lookup), templates/settings/integrations.html, bundles UI; feed readers; tests in test_feeds.py should run without force_login.

## What Done Looks Like
- [ ] GET /feeds/<key>/all?bundle=<id> without a session returns the bundle's bookmarks for the token's owner
- [ ] A bundle id owned by another user returns 404 (or an empty feed), as today
- [ ] The public shared feed ignores or rejects the bundle parameter
- [ ] The Integrations page documents the bundle parameter
- [ ] Feed tests cover the unauthenticated (no session) case

<!-- loose-ends key: sharing-feeds:api:bundle-feed -->
