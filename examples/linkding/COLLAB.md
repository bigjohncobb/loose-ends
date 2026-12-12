# Collaboration boundary audit · linkding · 2026-12-12 at 33a9c58

```
Audit scope:       all areas; bookmarks, shared list, bundles, tags, feeds, user administration
Who collaborates:  people sharing one instance (a household, friends, a small team) who read each other's shared
                   bookmarks; guests who read publicly shared bookmarks; the instance admin who manages accounts
Assumptions:       multi-user instances exist and are a supported use (sharing, guest profile and the user filter
                   on /bookmarks/shared all assume it); most instances are single-user (inferred, CONTEXT.md)
Out of scope:      comments, team workspaces, real-time co-editing (non-goals in CONTEXT.md); bookmarks that are
                   not shared (private by design)
```

**Data model verdict:** single-owner. Bookmark, Tag and BookmarkBundle each have one `owner` (bookmarks/models.py:24, :72, :218) and every query is scoped to it; there is no membership or group table. Collaboration is read-only publishing of individual bookmarks (`shared` flag, models.py:68), gated per owner by `enable_sharing` / `enable_public_sharing` (queries.py:53-55). Because team workspaces are a non-goal, this is not filed as an `access-model` finding.

## Boundary map

| Entity / view | Share | Guest access | Comments / mentions | Assign / delegate | Approval | Permission granularity | Concurrent edits | Presence | Activity feed | Exit users take today |
|---|---|---|---|---|---|---|---|---|---|---|
| Bookmark | live, per bookmark (`shared`) | yes, if owner enables public sharing | none (non-goal) | none; owner fixed for life | n/a | public vs instance is per user, not per bookmark (LE-032) | n/a (single owner) | n/a | none | copy the URL into chat or re-add it by hand to keep it (LE-030, inferred) |
| Shared list `/bookmarks/shared` | live; filter by user, search, tags | yes (public subset) | none | n/a | n/a | — | n/a | n/a | RSS, ordered by date added only (LE-029) | follow the RSS feed; older bookmarks shared later are missed (LE-029) |
| Bundle | no (owner only); shared view can be filtered by query instead | no | none | no | n/a | — | n/a | n/a | bundle feed broken for feed readers (LE-028) | send a `/bookmarks/shared?q=…` link (inferred) |
| Tags | no (owner's own vocabulary) | no | none | no | n/a | — | n/a | n/a | none | none needed |
| User accounts (admin) | n/a | n/a | n/a | no hand-over; delete cascades to all data (LE-044) | n/a | staff vs regular | n/a | n/a | none | log in as the departing user, export, import into another account (LE-044, inferred) |

## Findings

See REPORT.md, section "Collaboration exits by category".

- sharing: LE-030 · Save a shared bookmark to my own collection (low · S) · LE-032 · Per-bookmark choice between instance-only and public sharing (low · M)
- assignment: LE-044 · Hand over a departing user's bookmarks (low · M)
- collab-activity: LE-029 · Shared feeds that surface newly shared older bookmarks (medium · S)
- conversation, approvals, access-model, concurrency: none (non-goals or not applicable to a single-owner, read-only sharing model)
