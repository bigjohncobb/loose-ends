# Example: loose-ends on linkding

This folder is the complete `loose-ends/` output of one run on [linkding](https://github.com/sissbruecker/linkding), a self-hosted bookmark manager built with Django, at commit `33a9c58` (version 1.47.0), on 2026-12-12, with `serendipity`, the tracker links and a `decide` interview added on 2026-12-13. Nothing here was reviewed by linkding's maintainers or sent to them. It's an illustration of what the skill produces, not a verdict on linkding.

## Start here

| File | What it is |
|---|---|
| [`REPORT.md`](REPORT.md) | The report: open findings by severity, quick wins, findings grouped by workaround, power user, UI surface, collaboration and serendipity sections, the findings already in linkding's issue tracker, and what was deferred or dismissed and why |
| [`PLAN.md`](PLAN.md) | The accepted fix plan: 15 items, data loss and security first, 1 done |
| [`issues/`](issues) | One issue file per approved finding |
| [`LE-027-fix.diff`](LE-027-fix.diff) | The first plan item, fixed with `next`: a self-serve "Regenerate feed URLs" action, with 7 tests |
| [`CONTEXT.md`](CONTEXT.md), [`inventory.md`](inventory.md) | What `init` and `map` wrote |
| [`POWER.md`](POWER.md), [`SURFACE.md`](SURFACE.md), [`COLLAB.md`](COLLAB.md), [`SERENDIPITY.md`](SERENDIPITY.md) | The scope statements, inventories and profiles from `power`, `surface`, `collab` and `serendipity` |
| [`findings.json`](findings.json) | The source of truth the files above are rendered from. Deferred findings have no issue file: `findings.py show LE-045` prints one |

## What it found

61 findings: 58 from the audits and 3 from `serendipity`. After the `decide` interview: 14 approved (the fix plan), 38 deferred, 8 dismissed, 1 done. Before the interview there were 2 High, 27 Medium and 31 Low open. Some examples:

- **LE-008 (High, data loss):** deleting bookmarks is permanent, including a bulk delete across "All N bookmarks" of a search. There's no trash or undo.
- **LE-014 (High, data loss):** an import updates existing bookmarks by URL, overwriting their dates, unread state and text, with no preview or undo.
- **LE-027 (High, security, done):** a leaked feed URL could only be revoked by an admin in the Django admin panel.
- **LE-028 (Medium, bug):** feeds filtered by bundle return 404 in feed readers, because the bundle is looked up for the logged-in session user, and feed readers have none. The existing tests log in first, so they miss it.
- **LE-045 (Medium):** no scheduled dead-link check, while two community tools listed in linkding's docs exist to do exactly that.

## How it was run

`init` → `map` → `audit` (5 parallel agents, all 19 core lenses) → `collab` → `workarounds` → `surface` → `power` → `plan` → `next`, then on the next day `serendipity` → `tracker` → `decide`. `browser=yes` wasn't run.

- **CONTEXT.md is inferred.** No maintainer was interviewed; every line came from linkding's README, docs and code and is marked "(inferred)". Severities reflect that reading.
- **`power`, `surface` and `workarounds` ran as one agent each** across the whole product, rather than one agent per area, to keep the cost down.
- **The findings were rebuilt once.** The run found six problems in the skill itself (fixed in 0.6.1, see the changelog), so the saved agent files were merged again with the fixed script. The findings, IDs and evidence are the agents' own; workarounds that the agents had filed as "other" were re-filed under the tool values added in 0.6.1, and three findings were marked with `risk`.
- **Cost:** about 1 million subagent tokens for the whole run, roughly 640,000 of them for the 5-agent audit.
- **The fix** in `LE-027-fix.diff` was made on a local branch; linkding's full test suite passed (1,387 tests) and ruff and djlint were clean.

## Serendipity

The verdict was **mixed**. linkding is mainly a tool for finding links again, but users' own collections grow to thousands of links met only newest first, and multi-user instances share bookmarks. 12 places where users meet bookmarks were inventoried, and 3 findings filed, each already in the tracker:
- **LE-059 (Medium):** a search with no results says "You have no bookmarks yet" and offers no way forward (#84; one user thought they had lost their data).
- **LE-060 (Low):** a random order that stays stable across pages (#1061).
- **LE-061 (Low):** related bookmarks in the details panel (#982).

## The issue tracker and the decision interview

`tracker` read linkding's 838 issues, and an agent following `references/tracker.md` linked 36 of them to 30 findings: 20 requested, 11 related, 4 declined, 1 partly done. It was told which four findings the earlier manual check (below) had found declined, and one of the issues; it found the other three issues itself. The owner's comments behind them were checked by hand.

`decide` then took 7 questions to settle the 46 undecided drafts. The person answering played the product owner; nobody from linkding was involved.
- **Never (8):** the 3 recent declines, each dismissed with the owner's quote, and 5 findings under a new CONTEXT.md non-goal, "linkding stays a minimal bookmark manager: no automation, feed-reading or reminder features".
- **Later (38):** the 2021 decline of LE-012 (asked about rather than assumed, since the product has moved), webhooks and full-text snapshot search (the most-wanted scope requests), bulk edit on phones, then every batch: 7 quick wins, 6 larger Medium findings and 21 Low ones.
- **Build (0):** the 14 items already in the fix plan stay approved.

The run fixed two things in `decide`. It now opens with the fix plan in progress, which is the capacity behind every "build?". And when a batch is answered against the recommendation, it asks once why, so a deferral carries a reason.

## Checked against linkding's issue tracker

After the run, all 58 findings were compared with linkding's 838 GitHub issues (read-only, December 2026). For each finding, the maintainer's comments on the matching issues decided the verdict.

| Verdict | Findings | What it means |
|---|---|---|
| Already requested | 21 | An open issue asks for the same thing. The most-wanted: dead-link detection (#68, 40 👍; LE-009 and LE-045), tag suggestions (#917, LE-049), and #69, #492, #609, #456 |
| Related | 24 | Issues touch the area but ask for something materially different |
| Partly done | 1 | LE-028: bundle feeds were built (#1151), but they 404 in feed readers, the bug the audit found |
| Declined by the maintainer | 4 | LE-005, LE-012, LE-023 and LE-050, e.g. "no plans to build linkding into a full blown archiving solution" (#1053) |
| Not raised by anyone | 8 | Including LE-008 (trash for deleted bookmarks, High) and LE-037 (bundles and auto-tag rules break on tag rename) |
| Already built (finding wrong) | 0 | |

Two lessons for the skill, both since acted on (0.9.0 reads the tracker during an audit): four findings (all Medium or Low) re-raise things the maintainer declined, which reading the tracker during the audit would have caught; and LE-009 and LE-045 both answer #68, an overlap the duplicate check missed.
