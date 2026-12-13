# Severity and effort

## Severity → priority
| Severity | Priority | Use when | Completeness examples |
|---|---|---|---|
| **Blocker** | urgent | It prevents core functionality, risks data loss, or is a security vulnerability | Delete has no confirmation, no soft-delete and no restore on records users can't recreate; an import silently overwrites existing records with no undo; a "remove member" flow leaves them with API access; the only way to do a core job is a direct DB edit by an admin |
| **High** | high | It significantly degrades the workflow or correctness and has **no workaround** | Users who handle many records a day must act on them one at a time, with no bulk action, export, API or filter-then-act route; a reverse step (reopen, unsend) is impossible, so mistakes need an admin; history needed for disputes doesn't exist |
| **Medium** | normal | A noticeable problem **with a workaround** (tedious, error-prone or slow) | Export only from the list page, not filtered results; there's an API but no webhooks, so integrators poll; a schedule exists but can't repeat; works on mobile but the key action is hidden in a menu |
| **Low** | low | Minor polish or a nice-to-have | Duplicate a record (copy and paste works); saved filters; a CSV export missing two columns; history exists but has no diff view |

### Deciding
1. **Is there a workaround a normal user can do?** If none (only admin or developer intervention), it's High or Blocker. If there's a tedious one, it's Medium. If it's an easy one, it's Low.
2. **How often, and for how many?** Weight by CONTEXT.md's volumes and roles. An everyday task for the main role is worth one level more than a quarterly task for one admin.
3. **What does failure cost?** Data loss, security exposure, money, compliance or audit failure pushes it up. Lost minutes don't.
4. **Blocker is rare.** A completeness audit of a healthy product usually has 0–2. If you have more than ~10% Blockers, you're inflating.
5. **Apply CONTEXT.md's severity overrides and accepted conventions** last. They win over these rules and over a lens file's severity hints ("a gap the admin panel covers is Low at most").
6. **Rate for the deployment CONTEXT.md describes as typical,** not the worst case. When the gap is much worse in a less common setup (a multi-user instance of a mostly single-user product, a phone when most use is on desktop), rate the typical case and give the worse reading in `interpretations`, unless it is data loss or a security exposure: those are rated where they happen.
7. **Tracker demand is evidence** (`references/tracker.md`). A request with many 👍, duplicates closed into it or a long history supports the higher of two plausible severities. It never lifts a finding above what the workflow impact supports. A maintainer's decline doesn't lower severity: it goes to `decide`, where the user confirms it.
8. **Mark data loss and security with `risk`** (`references/issue-format.md` §2), whatever the severity. `plan` puts those findings first. "Silently" matters for the Blocker examples: a warning shown before an overwrite, or a confirmation that names what will be lost, usually makes it High.

### Tracker
- **Feature:** a capability that's missing. Most findings are this.
- **Bug:** the capability exists but breaks the workflow: bulk delete skips locked records silently, the mobile layout hides the submit button, export truncates at 1,000 rows without saying so.
- **Support:** the capability exists but users can't find it or it isn't documented, e.g. an API endpoint with no docs, or a feature only reachable by URL. The fix is docs, discoverability or configuration.

## Effort
Estimate it from the code you read, for a developer who knows the codebase:

| Effort | Meaning | Typical shape |
|---|---|---|
| **low** | Hours to ~2 days | It reuses existing pieces: add checkboxes and a batch endpoint over an existing single action; add a CSV export to a list that already has the query; expose an existing service through the API |
| **medium** | ~3 days to 2 weeks | New but contained: a new model or table, a background job, a new UI flow, a permission change across one area |
| **high** | ~2 to 6 weeks | Cross-cutting: versioning or an audit trail across many entities, a webhook system from scratch, soft delete and a trash across every entity that can be deleted |
| **xhigh** | Over ~6 weeks, or needs its own design first | A new subsystem or a change to the architecture: a sharing and permissions model where there was none, real-time co-editing, a native mobile app, a recommender or event pipeline, multi-tenancy |

Use xhigh sparingly: it says "this is a project, not a ticket". Such a finding usually needs a design doc before anyone can estimate it, so say what that design has to settle in its Scope section. The S / M / L scale of earlier versions is still accepted and read as low / medium / high.

When the codebase already has the pattern elsewhere (e.g. tickets have bulk actions, invoices don't), say so in the Context section. It is the strongest effort signal and usually means low.

## Quick wins
Quick wins are open findings that are **Blocker, High or Medium with low effort**. `findings.py` lists them in `REPORT.md` and `status`. Mention their count in every audit summary.
