# Lens: team (individual vs. team)

**The question:** the feature works for one user. What happens when more than one person needs to be involved? Can it be shared, discussed, assigned, approved, delegated and worked on together, or do people **leave the product** to involve someone (a screenshot, a CSV, a link pasted into Slack, an email describing what's on screen)? Every such exit is a finding.

Skip this lens when CONTEXT.md says the product is single-user by design. The `collab` command (`references/collab.md`) runs this lens alone, with a boundary map and the categories below; a regular audit uses the same probes.

## Probes, by category (`category` values used by `collab`)

### `sharing`: sharing, guest access and live views
1. Can key entities (records, views, reports, dashboards, documents) be shared by link or invitation, or only reached by their creator?
2. Is sharing **live** (the recipient can drill in, ask, act) or only a static snapshot (PDF, screenshot, CSV)?
3. Is there guest or external access (a client, contractor or stakeholder with limited, scoped access) without provisioning a full internal account?
4. Is sharing available at the right level, or only for the parent (a whole project but not one record or one view inside it), forcing people to over-share or export the piece?

### `conversation`: comments, annotations and mentions
5. Can users comment on, annotate or ask a question about records, decisions and outputs, attached to the thing itself?
6. Can they @mention a person so that person is notified and pointed straight at the thing? (Notification *settings* belong to `notifications`.)

### `assignment`: assignment, ownership and delegation
7. Who owns a record (`user_id`, `owner_id`, `created_by`)? Can it be assigned, re-assigned, or assigned to several people? Is the assignee notified?
8. Can a user act on behalf of another (an assistant, out-of-office cover, a manager approving for a report)?
9. When a user leaves or is deactivated, can their records be handed over?

### `approvals`: approval and review flows
10. Actions with real-world consequences (publish, send, delete, spend, change prices, grant access): is there a native request-approval, review or sign-off step? Or do people run approval chains in email or a PM tool?

### `access-model`: permission and data ownership model
11. Access control: binary (full or none), or roles and granular permissions fine enough for ordinary teams ("can edit their team's records but not billing")? Do teams share credentials or one account because of it?
12. Data model: are resources hard-wired to a single owner (`belongs_to :user` everywhere, queries scoped `where(user_id: current_user)`, no membership or organization table)? Then collaboration is a structural refactor, not a feature: say so, with `change_type: architecture` and honest effort.

### `concurrency`: concurrent editing and presence
13. Can two users edit the same record at once? Is there locking, conflict detection or merging, or does the last write silently win?
14. Presence and awareness: "currently editing", "last viewed by", "3 people are looking at this", to avoid duplicated or conflicting work.

### `collab-activity`: activity and catch-up visibility
15. Can a collaborator see who did what and when, and catch up on what changed since they last looked, without asking someone? (Stored history with no viewer is also `history` or `surface`: reuse the key.)

## Signals it exists
- Models: `team_id`, `organization_id`, `account_id`, `workspace_id`, `memberships`, `shares`, `share_links`, `collaborators`, `guests`, `invitations`, `permissions`, `assignee_id`, `assignments`, `delegat*`, `acl`, `visibility`, `comments`, `annotations`, `mentions`, `approvals`, `reviews`, `approval_requests`, `lock_version`, `locked_by`, `presence`.
- Auth: Pundit/CanCanCan policies, Django permissions/guardian, Laravel Gates/Policies, CASL, Casbin, Oso, row-level security.
- Concurrency: optimistic locking (`lock_version`, `@Version`, ETags, `If-Match`), CRDT or OT libraries (Yjs, Automerge, ShareDB, Liveblocks), ActionCable/Channels/Socket.IO presence.
- The UI: "Share", "Invite", "Copy link", "Assign to", "@", "Request approval", "Comment", avatars on records.

```bash
grep -rniE "team_id|organization_id|workspace_id|membership|shar(e|ing)|share_link|guest|invit|collaborat|assign|delegat|comment|annotat|mention|approv|review|permission|policy|role|visibility|acl|lock_version|locked_by|presence|yjs|automerge|liveblocks|actioncable|socket\.io" --include=* <src dirs> | head -120
```

## Typical gaps
- Records scoped to their creator, so teammates in one organization can't see each other's work.
- Share produces a PDF or CSV, never a live link; the recipient can't drill in or reply.
- No guest access, so clients get screenshots by email.
- No comments; the discussion about a record lives in email or Slack, detached from it.
- Consequential actions (publish, send, spend) with no approval step; approvals happen in email.
- A member-or-admin role model, so people are made admins to do ordinary work, or share a login.
- Last write wins silently when two people edit.
- Sharing only at project level; one record can't be shared on its own.
- Departing users' records are orphaned or admin-only.

## Don't flag
- Deliberately private records (personal notes, drafts) where CONTEXT.md says so.
- Fine-grained permissions in a product whose users are all trusted equals, unless the code starts a role model it doesn't finish.
- Real-time co-editing where records are short and rarely edited by two people; conflict detection is enough.

## Severity hints
High when the product is sold to teams but core records can't be seen or handed between members, when approvals for consequential actions happen outside with no record, or when silent overwrites hit important records. Medium when a workaround exists: shared credentials (also a security smell; say so), email approvals, screenshots. A permission gap that exposes data across tenants is a security issue: Blocker, and tell the user directly. Single-owner data models are often L effort: say so rather than understating it.
