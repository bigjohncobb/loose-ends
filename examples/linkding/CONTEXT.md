# CONTEXT: linkding

> Test run of loose-ends on a public open-source project (linkding 1.47.0, commit 33a9c58). No maintainer was interviewed: every line below is inferred from the README, `docs/` and the code, and marked (inferred).

## Product
- What it does: a self-hosted bookmark manager. Users save links (browser extension, bookmarklet, PWA share target, web form, API), organise them with tags and bundles (saved tag/search filters), read later, add Markdown notes, archive pages as HTML snapshots or on the Internet Archive, and share bookmarks with other users of the instance or with guests. (inferred, README)
- Stack: Django, server-rendered templates with Turbo and small JS components, Django REST Framework API, Huey background tasks, SQLite or PostgreSQL, Docker. (inferred)
- Main entities: bookmarks, tags, bundles, bookmark assets (snapshots, uploads), user profile/settings, API tokens, feed tokens, toasts. Full list in inventory.md.

## Users
- Roles: a regular user (owns their bookmarks, tags, bundles and settings) and a staff/superuser who can also open the Django admin (user management, raw bookmark and tag data). Guests can view publicly shared bookmarks without logging in. (inferred, `docs/admin.md`, `bookmarks/admin.py`)
- Typical volume: personal collections from hundreds to tens of thousands of bookmarks, often imported in one go from a browser export; a few saved per day. (inferred; no numbers in the repo)
- Admin: the person who self-hosts the instance, usually the main user. Admin-only tasks (user management) are a deliberate Django-admin convenience, not a policy control. (inferred)

## Platforms in scope
- Desktop web: yes · Mobile web: yes (responsive, installable PWA) · Native apps: no (community projects only) · Public API: yes (REST, token auth) · Webhooks: no (none in the code) (inferred)
- Browser extensions and bookmarklet: yes, but they live in separate repositories; only their server endpoints are in scope.

## Non-goals (never raise these)
- No first-party native mobile apps; community apps cover that. (inferred, README "community projects")
- linkding stays minimal: no real-time collaborative editing, no team workspaces, no comments on bookmarks. Sharing is read-only publishing to other users or guests. (inferred, README "minimal" and CONTRIBUTING note)
- No hosted or multi-tenant billing; it's self-hosted. (inferred)
- linkding stays a minimal bookmark manager: no automation, feed-reading or reminder features (e.g. auto-add from web feeds, read-later reminders, rule engines beyond URL-to-tag, imports from other services' formats, per-bookmark public sharing). Webhooks and full-text snapshot search are deferred, not ruled out. (decided 2026-12-13, `decide`)

## Accepted conventions
- Bulk operations the UI lacks can be done in the Django admin by staff users; this is documented in `docs/admin.md`. A gap that the admin covers is Low at most, unless regular users can't reach the admin. (inferred)
- Import and export use the Netscape bookmark HTML format. (inferred, README)

## Known gaps (already planned)
- TBD (no roadmap in the repo)

## Power users
- Who: people with large collections (thousands of bookmarks, hundreds of tags) who curate tags, use the search syntax and bundles, and script against the REST API. (inferred)
- What they know: the search syntax (`docs/search.md`), keyboard shortcuts (`docs/shortcuts.md`), the API, auto-tagging rules, the admin for bulk clean-up.
- Known workarounds: the Django admin for bulk and tag operations; scripts against the API; community tools listed in `docs/community.md`. (inferred)

## Severity overrides
- None.

## Lenses
- Skip: none outright.
- De-emphasise: team (single-user tool with read-only sharing), notifications (no notification system by design), recurring.
- Emphasis: bulk, search, import-export, lifecycle, api, scale, keyboard, surface.
