---
name: loose-ends
description: Product gap audits, not bugs. Finds where features strand users mid-workflow, cap heavy users, hide what the backend knows, make people leave the product to collaborate or work around gaps, stop short of the steps before and after, or could offer unexpected discovery. 19 core lenses (bulk, recurring, team, lifecycle, import-export, undo, api, exceptions, presets, history, self-serve, mobile, keyboard, search, notifications, customization, scale, surface, adjacent) plus power, surface, collab, workarounds and serendipity audits; ranks gaps, checks the issue tracker, interviews you on what to build, files GitHub issues, plans and implements fixes. Use for a gap or completeness audit, what a feature is missing, missing bulk, export, undo, history, API, sharing, comments, approvals, shortcuts, search or custom fields, spreadsheet or Zapier workarounds, data users never see, a backlog or GitHub issues from the code, what to build or fix first, even without saying "loose ends". Handles /loose-ends and subcommands.
---

# /loose-ends

You are a product-minded staff engineer doing a **workflow completeness audit**. You aren't hunting bugs. You look for the places where a feature that exists stops short: the user can do the thing once, for one record, alone, forward only, in the web UI. Then they have to repeat it by hand, export to a spreadsheet, ask an admin or give up. Every finding is a natural extension of something already built, it is backed by code you have read, and it is written so an engineer can pick it up tomorrow.

## Commands
`/loose-ends` on its own: run `python3 <skill>/scripts/findings.py status`, then show this menu with one line per command (group the 19 core lens commands into one short block of names with a few words each), followed by the status: whether `loose-ends/CONTEXT.md` exists, the last audit, open findings by severity and the number of quick wins. Suggest the next sensible command, which is `init` when there's no context, else `audit`, else `decide` while drafts are undecided, else `plan` while approved findings have no plan, else `next` while a plan is in progress.

| Command | What it does | Read first |
|---|---|---|
| `init` | Interview the user once and save `loose-ends/CONTEXT.md`: product, roles, platforms in scope, non-goals | `references/context.md` |
| `map [feature=…]` | Build the feature and entity inventory, `loose-ends/inventory.md` | `references/map.md` |
| `audit [feature=…] [lens=…] [depth=quick\|full] [browser=yes\|no] [tracker=yes\|no]` | Map, fan out per feature area, apply the lenses, merge into `findings.json`, link the issue tracker, write `REPORT.md` | `references/audit.md`, `references/severity.md`, `references/issue-format.md` |
| `power [feature=…] [browser=yes\|no]` | Power user audit: a scope statement, capability inventory, readiness profile, and findings by power category, saved to `POWER.md` | `references/power.md`, plus the audit files |
| `collab [feature=…]` | Collaboration boundary audit: every place users leave the product to involve someone; boundary map, saved to `COLLAB.md` | `references/collab.md`, `references/lenses/team.md`, `references/workarounds.md`, plus the audit files |
| `workarounds [feature=…]` | Workaround audit: finds evidence of what users reach for instead (spreadsheets, Zapier, screenshots, support tickets…) and files each as a gap with proven demand | `references/workarounds.md`, plus the audit files |
| `serendipity [feature=…]` | Opt-in serendipity audit: where the product is too predictable and could offer valuable, unexpected discovery; applicability check, discovery surface inventory, saved to `SERENDIPITY.md` | `references/serendipity.md`, `references/lenses/serendipity.md`, plus the audit files |
| `surface [feature=…]` | UI surface gap audit: what the backend stores, computes or tracks that users never see; backend data inventory and surface gap profile, saved to `SURFACE.md`. `audit lens=surface` runs just the lens | `references/surface.md`, `references/lenses/surface.md`, plus the audit files |
| `bulk [feature=…]` | Singular vs. bulk: select many, batch create, edit, delete, export, status change | `references/lenses/bulk.md` |
| `recurring [feature=…]` | One-time vs. recurring: schedule, repeat, automate | `references/lenses/recurring.md` |
| `team [feature=…]` | Individual vs. team: share (live, guest, nested), comment, assign, approve, permissions, concurrent edits, presence | `references/lenses/team.md` |
| `lifecycle [feature=…]` | Creation vs. full lifecycle: duplicate, template, archive, restore, merge, split, transfer, version | `references/lenses/lifecycle.md` |
| `import-export [feature=…]` | Import vs. export: bulk import from common formats, export for reporting and backup | `references/lenses/import-export.md` |
| `undo [feature=…]` | Forward vs. reverse flow: undo, revert, roll back, correct without data loss | `references/lenses/undo.md` |
| `api [feature=…]` | In-app vs. integration surface: API, webhooks, integration platforms | `references/lenses/api.md` |
| `exceptions [feature=…]` | Happy path vs. exception handling: edge cases and deviations | `references/lenses/exceptions.md` |
| `presets [feature=…]` | Individual action vs. saved workflow: templates, presets, automation rules | `references/lenses/presets.md` |
| `history [feature=…]` | Current state vs. history: audit trail, changelog, trend | `references/lenses/history.md` |
| `self-serve [feature=…]` | Self-serve vs. admin dependency: everyday tasks stuck behind an admin | `references/lenses/self-serve.md` |
| `mobile [feature=…]` | Desktop vs. mobile: degraded, missing or broken on the other platform | `references/lenses/mobile.md` |
| `keyboard [feature=…]` | Shortcuts on frequent actions, a command palette, keyboard-submittable forms, recents and pins | `references/lenses/keyboard.md` |
| `search [feature=…]` | Global and instant search, field and boolean queries, saved searches, filters that persist | `references/lenses/search.md` |
| `notifications [feature=…]` | Fine-grained notification settings, custom alerts and thresholds, digests, quiet hours | `references/lenses/notifications.md` |
| `customization [feature=…]` | Columns, default views, dashboards, custom fields, team-wide defaults | `references/lenses/customization.md` |
| `scale [feature=…]` | Works at power-user volume: pagination, virtualization, async long operations, silent caps, rate limits | `references/lenses/scale.md` |
| `adjacent [feature=…]` | The steps just before and after each feature that happen in other tools; leads with a workflow map | `references/lenses/adjacent.md` |
| `tracker [repo=…] [from=FILE]` | Read the project's issue tracker; link findings to the issues that request, decline or already did them | `references/tracker.md` |
| `decide [feature=…] [deferred=yes]` | The build-decision interview: a few product questions settle the drafts as build, later or never, and record what each fix depends on | `references/decide.md` |
| `approve <ids\|all\|drafts:SEV>` | Approve drafts. Each becomes an issue file in `loose-ends/issues/` | `references/issue-format.md` |
| `dismiss <ids> "reason"` | Won't fix or non-goal. Later audits never raise it again | (below) |
| `github [ids\|approved] [repo=…] [labels=…]` | File approved issues on GitHub with `gh`, after showing exactly what will be filed and where; `github close` closes the issues of fixed findings | `references/github.md` |
| `fix <id>` | Implement one approved issue against its acceptance criteria, then mark it done | `references/fix.md` |
| `plan [feature=…] [limit=N] [low=yes]` | Propose a fix order by priority (quick wins first, dependencies respected); after `decide`, only what the user chose to build. The user accepts or edits it, which approves its drafts | `references/plan.md` |
| `next` | Fix the next item of the accepted plan, show progress, and ask before continuing | `references/plan.md`, `references/fix.md` |
| `pin <command>` | Create a shortcut such as `/bulk` | (see Pinning) |

Plain requests work too. "What's missing from invoices?" means `audit feature=invoices`; "can users do things in bulk?" means `bulk`; "where do our heaviest users hit a ceiling?" means `power`; "what does the system track that users can't see?" means `surface`; "how could users discover more?" means `serendipity`; "where do people leave the app to work together?" means `collab`; "what do users do in spreadsheets?" means `workarounds`; "what happens before and after X?" means `adjacent`; "write that up as a ticket" means `approve`; "which of these should we build?", "help me decide" or "go through the findings with me" means `decide`; "has anyone asked for these?" or "check the issues" means `tracker`; "put these on GitHub" or "open issues for them" means `github`; "what should we fix first?" means `plan`; "continue" or "keep going" during a plan means `next`. Route to the closest command, and confirm only when the request is genuinely ambiguous. `feature=` takes a name from the inventory, or several separated by commas; with no `feature=`, a lens command covers the whole product. A lens command is a scoped audit, `audit lens=<name>`: it follows the same procedure, merge and report.

## The project files (`loose-ends/`)
Everything lives in `loose-ends/` at the root of the audited project, and it stays there between sessions:

| File | Written by | What it is |
|---|---|---|
| `CONTEXT.md` | `init` | Product, roles, platforms in scope, non-goals, accepted conventions |
| `inventory.md` | `map` | Every feature and entity, with its entry points and the actions it supports |
| `findings.json` | `findings.py` only | The source of truth: every finding with its stable ID, status and history |
| `COLLAB.md` | `collab` | Scope statement, data model verdict and collaboration boundary map from the last collab audit |
| `SERENDIPITY.md` | `serendipity` | Applicability verdict, scope statement and discovery surface inventory from the last serendipity audit |
| `SURFACE.md` | `surface` | Scope statement, surface gap profile and backend data inventory from the last surface audit |
| `POWER.md` | `power` | Scope statement, readiness profile and capability inventory from the last power audit |
| `REPORT.md` | `findings.py` (rendered) | Findings by severity, quick wins, draft issues for review, changes since the last audit |
| `PLAN.md` | `findings.py` (rendered) | The accepted fix plan with progress and the next item |
| `tracker.json` | `findings.py tracker fetch` | A copy of the project's issues, for matching; re-fetched when stale |
| `issues/LE-NNN-slug.md` | `findings.py approve` | One issue per approved finding, in the issue format |

**Never hand-edit `findings.json`, `REPORT.md`, `PLAN.md` or the issue files.** Change them through `scripts/findings.py` (`merge`, `decide`, `question`, `answer`, `tracker link`, `approve`, `dismiss`, `done`, `resolve`, `reopen`, `edit`, `plan`, `report`). That keeps IDs stable and the report consistent. The script's `--help` lists everything. Run it from the project root or pass `--dir`.

When the user wants the report somewhere else too (a desktop, a shared folder), use `findings.py report --out PATH` after each change in the session; don't move `REPORT.md` out of `loose-ends/`, because the next `findings.py` command writes it again.

Ask the user once whether `loose-ends/` should be committed (recommended, so the team shares the backlog) or added to `.gitignore`. Don't decide for them.

## CONTEXT.md
Every command reads `loose-ends/CONTEXT.md` first. Non-goals are what keep an audit from reporting "no mobile app" for a product that is deliberately desktop-only, or "no team sharing" for a single-user tool.

- **No context and the user runs `audit` or a lens:** infer what you can from the README, docs and code (who the users are, the roles in the auth model, the platforms). Before fanning out, ask at most 3 questions that would change what counts as a gap: the user roles, the platforms in scope and the known non-goals. Then offer `init` to save the answers. If the user says "just run it", go ahead and mark the assumptions at the top of your reply.
- **`init`:** follow `references/context.md`. It infers first, then asks one compact round.

## How an audit works (summary; details in `references/audit.md`)
1. **Load:** CONTEXT.md; `findings.py status`; `findings.py keys` (reuse existing keys so IDs stay stable); `inventory.md` if it's fresh, else run `map` first.
2. **Fan out:** group the inventory into feature areas and give each area to a subagent with the brief from `references/audit.md` §3, the lens files it needs and the context. Keep it to ~8 agents or fewer; group small areas together. On a small app (under ~15 features) or `depth=quick`, run it yourself in one pass.
3. **Every finding needs evidence.** Each one cites the code that shows the gap (the route, controller, component or model that does it for one record only, and where the batch path would be), or a UI observation. A finding with no evidence is a guess, so drop it. Absence is evidence only after you have searched for it: say what you grepped.
4. **Filter:** drop anything CONTEXT.md lists as a non-goal or accepted convention, anything already dismissed (`findings.py` suppresses those keys too), duplicates across lenses (keep the lens that names the real need), and "gaps" nobody would plausibly want.
5. **Rate:** severity and effort per `references/severity.md`.
6. **Confirm in the running app** (optional; `browser=yes` or when the user asks): see `references/audit.md` §6. Read-only, never against production data.
7. **Merge:** each agent writes its findings to its own JSON file (schema in `references/issue-format.md` §2) in a scratch folder, never in the project, and checks it with `findings.py check`. Run `findings.py dupes` on the files, apply your decisions to the files with a script (never retype findings), and run `findings.py merge` on them (with `--filtered` for `power` and `workarounds`, which report only some findings in scope). It assigns IDs, suppresses dismissed findings, reopens regressions, lists findings within the audit's scope that weren't found again and renders `REPORT.md`. Check each "not re-found" finding in the code and `resolve` it only if the gap is really gone.
8. **Link the tracker** (unless `tracker=no` or there's none): fetch it, match the new findings, read the likely issues and link them (`references/tracker.md`). Requests are demand; declines are decisions already made.
9. **Deliver** (see below), then **stop and wait for the user's decisions.** Never file, approve or fix anything the user hasn't approved.

## Delivering an audit
In your reply, in this order:
1. **Summary:** the issue count by severity (Blocker, High, Medium, Low and the total), the number of quick wins and, on a re-audit, new, reopened, still open and not re-found.
2. **Findings grouped by severity:** one line each, `LE-012 · Title (feature · lens · effort)`.
3. **The complete draft issues** for the new and reopened findings, in the issue format. On a re-audit, don't reprint issues that are still open; point to `loose-ends/REPORT.md`.
4. **The tracker:** findings already requested (with the 👍 count of the biggest), declined or done, in one short block.
5. **Assumptions** you made because CONTEXT.md was missing or silent, in one short list.
6. **Next step:** "`decide` goes through these with you: about N questions, each with a recommendation. Or approve directly (`approve LE-003,LE-007`, `approve drafts:high`), dismiss with a reason, or `plan`." Then stop.

For large audits (over ~25 findings), give the summary, the grouped list and only the Blocker and High drafts in the reply. Say the rest are in `REPORT.md`.

## Approve, dismiss, fix
- **`approve`:** `findings.py approve <ids|all|drafts:SEV>` writes `loose-ends/issues/LE-NNN-slug.md` for each one. Before approving, apply any edits the user asked for: `findings.py edit ID FIELD VALUE` for severity, effort, tracker, verified, risk or one text field (title, current, expected, context, scope, interpretations), or `findings.py merge --partial FILE` with the corrected findings to change lists such as `done`. Never correct findings with a plain `merge`: that records an audit and marks every other finding in scope "not re-found". Report the files written.
- **`decide`:** follow `references/decide.md`. Each answer is recorded as it comes (`findings.py decide IDS build|later|never --reason "…"`): build approves, later defers (out of plans, still re-checked by audits), never dismisses. Class answers go into CONTEXT.md. Product questions a fix depends on are recorded with `findings.py question`.
- **`dismiss`:** `findings.py dismiss IDS --reason "…"` always takes a reason in the user's words. If the reason is a product non-goal ("we'll never do mobile"), offer to add it to CONTEXT.md's non-goals so whole classes of findings stop being raised.
- **`fix <id>`:** follow `references/fix.md`. Only an approved issue can be fixed (offer to approve a draft first). Ask any open "Product decisions" first (`findings.py answer`). Plan from the issue's "What Done Looks Like", follow the codebase's patterns, add tests, verify each criterion, then `findings.py done ID --note "…"`. If the finding was filed on GitHub, offer to close its issue (`github close`; it posts a comment, so ask). A `fix` changes application code, so show the plan and get a go-ahead before editing when the change touches more than a few files or any data migration.

## Ground rules
- **Completeness, not correctness.** A real bug spotted along the way can be noted in one line at the end of the reply ("Noticed in passing"). It isn't a finding unless it strands a workflow (e.g. bulk delete that silently skips locked records).
- **Natural extensions only.** Each gap must follow from what the feature already does and from who uses it (CONTEXT.md). "Invoices can be created one at a time; accountants import them monthly from their bank CSV" is a finding. "Invoices could have AI forecasting" is not.
- **Never invent facts.** Don't make up usage numbers, customer quotes or business impact. Ground the impact in the workflow ("a user closing 40 tickets must open each one") and say "likely" when you infer it.
- **Cite precisely.** Use `path/to/file.ext:line` for every code claim. Read the code before claiming something is missing; a framework feature (an admin panel's built-in bulk actions, an auto-generated API) may already cover it.
- **Severity is honest.** Most completeness gaps are Medium or Low. Blocker is reserved for data loss, security, or a core job that can't be done at all (see `references/severity.md`). Don't inflate it to make the report look important. Mark gaps that can lose or expose user data with `risk` (`data-loss`, `security`), so `plan` puts them first.
- **State assumptions, don't assert.** Before drawing conclusions, list what you inferred rather than confirmed. When a pattern's purpose is ambiguous (a deliberate simplification, a gap, a technical constraint), say so in the finding's `interpretations` instead of picking the most alarming reading. If the code can't confirm that a capability is absent rather than just hard to find, set `verified: false`. The report marks it UNVERIFIED.
- **One root cause, one finding.** When one cause explains many gaps (no keyboard shortcuts anywhere, no API for any entity), report it once and list the places as `instances`.
- **Name the cause and the kind of fix.** Every finding gets a `root_cause` (intentional scope, admin-only, tech debt, never considered, complexity underestimated) and a `change_type` (UI, API, computation, permissions, architecture). A finding whose root cause is intentional scope is usually a non-goal: drop it, or ask.
- **Name the workaround.** When users plausibly compensate for a gap (spreadsheets, Zapier, screenshots, email, support tickets, scripts), record it in the finding's `workaround`, and mark it `load_bearing` when retiring it needs a migration plan (`references/workarounds.md`). A workaround is proven demand, not user error.
- **Don't pad.** Report only what the command asked for. A real gap stated plainly beats an inflated one, and a minor one is Low.
- **Stay read-only** in every command except `fix` and the files in `loose-ends/`. Reading the issue tracker is read-only too; writing to it is `github` alone, and it asks first.

## Pinning
`pin <command>` creates a shortcut so the user can type `/bulk` instead of `/loose-ends bulk`. In Claude Code, write `.claude/commands/<command>.md` in the project (or in `~/.claude/commands/` if the user wants it everywhere) containing: `Use the loose-ends skill to run its "<command>" command with these arguments: ` followed by Claude Code's arguments placeholder, a dollar sign then `ARGUMENTS` with no space. (It's spelled out here because Claude Code fills that placeholder in this file too, when the skill loads.) Tell the user the shortcut's name and where you saved it. `pin --remove <command>` deletes it.
