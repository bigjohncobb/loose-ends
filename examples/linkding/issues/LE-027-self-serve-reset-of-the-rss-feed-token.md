# LE-027 · Self-serve reset of the RSS feed token

Title: Self-serve reset of the RSS feed token
Priority: high
Tracker: Feature
Severity: High · Effort: low · Lens: self-serve · Feature: Sharing and feeds · Status: done · Risk: Security
Root cause: admin-only · Change: ui · UI surface: User account and profile data

## Current behavior
A user who pasted a feed URL into a third-party reader, or shared the 'Shared bookmarks' feed URL with a friend, and now wants to revoke it is told on Settings > Integrations to delete the feed token in the admin panel. Regular (non-superuser) users have no admin link and cannot open the Django admin, so they have to ask the instance admin or live with a leaked credential. The token is one key per user and the same key unlocks the all, unread and shared feeds, including private bookmarks and any `q` query against them.

## Expected behavior
The user can regenerate (or revoke) their own feed token from the Integrations page; the old feed URLs stop working immediately and new URLs are shown.

## Context
Integrations page text: "If you think that a URL was compromised you can delete the feed token for your user in the admin panel. After deleting the feed token, new URLs will be generated when you reload this settings page." The view already re-creates a missing token with `FeedToken.objects.get_or_create` (views/settings.py:178), so a POST that deletes the user's token and redirects is enough. API tokens already have the same self-serve delete pattern (`delete_api_token`, views/settings.py:226-239, with `data-confirm`). The Admin menu link is gated on `is_superuser` (templates/shared/nav_menu.html:40).

Evidence:
- `bookmarks/templates/settings/integrations.html:231`: help text sends users to the admin panel to delete a compromised feed token
- `bookmarks/views/settings.py:178`: token is only ever get_or_create'd; no reset view exists
- `bookmarks/models.py:492`: FeedToken: one token per user (OneToOneField), shared by all private feeds
- `bookmarks/admin.py:316`: AdminFeedToken is the only place a token can be deleted
- `bookmarks/templates/shared/nav_menu.html:40`: Admin link shown only to superusers

Workaround today: Support tickets: Ask the instance admin to delete the FeedToken row in the Django admin, then reload Integrations to get new URLs (likely).

Other readings: On a single-user instance the user is the superuser and can use the admin, so this only bites on multi-user instances. CONTEXT.md treats admin-only tasks as a convenience, not a policy, and a leaked credential is a security cost, hence High rather than Low.

## Scope
bookmarks/views/settings.py, bookmarks/urls.py, templates/settings/integrations.html; regular users; web. No migration.

## What Done Looks Like
- [x] Settings > Integrations shows a 'Regenerate feed URLs' action to every logged-in user, with a confirmation
- [x] After confirming, requests to the old /feeds/<old-key>/all, /unread and /shared URLs return 404
- [x] The page then shows new feed URLs built from a new key
- [x] A user can only reset their own token; the public shared feed is unaffected
- [x] The help text no longer points non-admin users to the admin panel

<!-- loose-ends key: sharing-feeds:self-serve:reset-feed-token -->
