# Example: loose-ends on linkding

This folder is the complete `loose-ends/` output of one run on [linkding](https://github.com/sissbruecker/linkding), a self-hosted bookmark manager built with Django, at commit `33a9c58` (version 1.47.0), on 2026-12-12. Nothing here was reviewed by linkding's maintainers or sent to them. It's an illustration of what the skill produces, not a verdict on linkding.

## Start here

| File | What it is |
|---|---|
| [`REPORT.md`](REPORT.md) | The report: 58 findings by severity, quick wins, findings grouped by workaround, power user, UI surface and collaboration sections, the draft issues |
| [`PLAN.md`](PLAN.md) | The accepted fix plan: 15 items, data loss and security first, 1 done |
| [`issues/`](issues) | One issue file per approved finding |
| [`LE-027-fix.diff`](LE-027-fix.diff) | The first plan item, fixed with `next`: a self-serve "Regenerate feed URLs" action, with 7 tests |
| [`CONTEXT.md`](CONTEXT.md), [`inventory.md`](inventory.md) | What `init` and `map` wrote |
| [`POWER.md`](POWER.md), [`SURFACE.md`](SURFACE.md), [`COLLAB.md`](COLLAB.md) | The scope statements, inventories and profiles from `power`, `surface` and `collab` |
| [`findings.json`](findings.json) | The source of truth the files above are rendered from |

## What it found

58 open findings: 2 High, 26 Medium and 29 Low, with 19 quick wins, after one High was fixed. Some examples:

- **LE-008 (High, data loss):** deleting bookmarks is permanent, including a bulk delete across "All N bookmarks" of a search. There's no trash or undo.
- **LE-014 (High, data loss):** an import updates existing bookmarks by URL, overwriting their dates, unread state and text, with no preview or undo.
- **LE-027 (High, security, done):** a leaked feed URL could only be revoked by an admin in the Django admin panel.
- **LE-028 (Medium, bug):** feeds filtered by bundle return 404 in feed readers, because the bundle is looked up for the logged-in session user, and feed readers have none. The existing tests log in first, so they miss it.
- **LE-045 (Medium):** no scheduled dead-link check, while two community tools listed in linkding's docs exist to do exactly that.

## How it was run

`init` → `map` → `audit` (5 parallel agents, all 19 core lenses) → `collab` → `workarounds` → `surface` → `power` → `plan` → `next`. `serendipity` and `browser=yes` weren't run.

- **CONTEXT.md is inferred.** No maintainer was interviewed; every line came from linkding's README, docs and code and is marked "(inferred)". Severities reflect that reading.
- **`power`, `surface` and `workarounds` ran as one agent each** across the whole product, rather than one agent per area, to keep the cost down.
- **The findings were rebuilt once.** The run found six problems in the skill itself (fixed in 0.6.1, see the changelog), so the saved agent files were merged again with the fixed script. The findings, IDs and evidence are the agents' own; workarounds that the agents had filed as "other" were re-filed under the tool values added in 0.6.1, and three findings were marked with `risk`.
- **Cost:** about 1 million subagent tokens for the whole run, roughly 640,000 of them for the 5-agent audit.
- **The fix** in `LE-027-fix.diff` was made on a local branch; linkding's full test suite passed (1,387 tests) and ruff and djlint were clean.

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

Two lessons for the skill: four findings (all Medium or Low) re-raise things the maintainer declined, which reading the tracker during the audit would have caught; and LE-009 and LE-045 both answer #68, an overlap the duplicate check missed.
