# `audit` and the lens commands

A lens command (`bulk`, `history`, …) is `audit lens=<name>` and follows the same steps.

## 1. Load
- `loose-ends/CONTEXT.md` (if it's missing, see SKILL.md: ask at most 3 questions or proceed with marked assumptions).
- `python3 <skill>/scripts/findings.py status` and `findings.py keys`. Keep the key list: every finding about a gap that's already in `findings.json` must reuse its exact key, **even when it was filed under another lens** (a stored-but-hidden audit log may already be `history`, a silent job failure `exceptions`). Otherwise it gets a new ID and shows up as a duplicate.
- `loose-ends/inventory.md`. If it's missing or stale (`references/map.md` §4), run `map` first. For `feature=…`, map only those areas.
- The scope: `feature=` (default all areas) × `lens=` (default the 19 core lenses, minus CONTEXT.md's "Skip" lenses; `serendipity` runs only when named, via its own command or `lens=serendipity`). Record it for the merge.

## 2. Plan the fan-out
| Product size | Approach |
|---|---|
| Under ~15 features, `depth=quick`, or a single lens on one area | Do it yourself, one area at a time |
| Larger | One subagent per area (merge small areas), **8 at most**; run them in parallel in one message |

Give a single-lens command on a large product one agent per 2–4 areas. If agents aren't available in this environment, do it yourself area by area and tell the user it's sequential.

## 3. The subagent brief
Each agent gets everything it needs in the prompt. It doesn't see this conversation. Before launching, make an empty folder for this audit's findings in the scratchpad or `/tmp` (never in the project), e.g. `<scratch>/loose-ends-audit-<n>/`, and give each agent its own file path in it. Use this template:

```
You are auditing one area of a codebase for WORKFLOW COMPLETENESS, not bugs: places where an existing
feature stops short and leaves users repeating manual steps, exporting to spreadsheets, asking an admin,
or abandoning the workflow.

Repo: <absolute path>. Area: <name> (`<slug>`). Entities and entry points:
<paste this area's inventory section>

Product context (non-goals are binding; never report them):
<paste CONTEXT.md>

Lenses to apply, each with its probes and code signals: read these files in full:
<absolute paths to references/lenses/<lens>.md for each lens in scope>
Severity and effort rules: <absolute path to references/severity.md>
Finding schema: <absolute path to references/issue-format.md> (§2 schema, §3 writing rules)

Existing finding keys in this area (reuse the exact key when you find the same gap again):
<output of findings.py keys --feature <slug>>

Method: for each entity, take each lens in turn. Answer its probe questions from the code. Search before
claiming absence, and record what you searched. A finding needs evidence (file:line) and a
plausible user who needs it, given the context. Skip gaps that are only theoretical. Read-only: change no files.
State the assumptions you made. If you can't confirm a capability is absent rather than just hard to find,
set "verified": false. If a gap may be a deliberate scope decision or has several readings, say so in
"interpretations" rather than picking the most alarming one. When one root cause explains many gaps
(e.g. no shortcuts anywhere), file ONE finding and list the places in "instances".
When users plausibly compensate for a gap (spreadsheets, Zapier, screenshots, email, support tickets,
scripts), fill "workaround" per <absolute path to references/workarounds.md> §1.
Set "risk" to data-loss or security when the gap can lose or expose user data.
A gap that spans two areas belongs to the area whose entity holds the data or the action (an export of
snapshots belongs where snapshots live); name the other area in "context". When unsure, file it anyway:
overlaps are caught at the merge. Docs that promise what the code doesn't do, or say it can't do what it
now does, are a finding under the lens of that capability (tracker Support for a docs-only fix).
A real bug is a finding only when it strands a workflow (tracker Bug); list other bugs in your reply
under "NOTICED IN PASSING".

Write your findings as a JSON array in the schema to <absolute path, e.g. <scratch>/loose-ends-audit-3/<slug>.json>
(an empty array [] if you found nothing). Then validate it:
  python3 <absolute path to scripts/findings.py> check <that file>
and fix every error it lists until it prints "ok". Don't write anywhere else.

Your reply is short: the file path, the number of findings, and one line
"SEARCHED: <lens>: <what you grepped/read to conclude absence>; ..." for any lens where you found nothing,
and "NOTICED IN PASSING: ..." if you saw bugs that aren't findings. Don't repeat the findings in the reply.
```

**Why a file:** the findings go from the agent's file to `findings.json` untouched. Never retype, summarize or reconstruct an agent's findings from its reply or from memory: that is how invented evidence gets into a backlog. Change findings only by editing the JSON files with a script (or `jq`), and if an agent's file is missing or broken, ask that agent (or a new one) to rewrite it.

## 4. Apply the lenses (yourself or per agent)
For each entity × lens:
1. Read the lens file's **probe questions** and answer them from the code.
2. Look for the **present signals**. If found, the capability exists. Check it's complete (e.g. bulk delete exists but bulk status change doesn't).
3. **Search before claiming absence.** Use the lens's grep patterns, then check the framework: admin panels, generated APIs and UI libraries often provide the capability for free.
4. Apply the lens's **don't-flag** rules and CONTEXT.md's non-goals.
5. Write a finding only when a plausible user from CONTEXT.md would hit it in the course of an ordinary workflow.

## 5. Merge and filter
The agents' files are the input. Run `findings.py check <dir>/*.json` first, then:
- **Find overlaps:** `findings.py dupes <dir>/*.json` lists pairs of findings from different areas whose text is alike, plus new findings that resemble an open finding under another key, most alike first. It is a reading list, not a verdict: open each pair and decide. Related findings that need different fixes both stay.
- **Validate each finding:** its evidence path exists and says what it claims. Spot-check at least the Blocker and High findings yourself by opening the cited lines. Drop or fix any that don't hold up.
- **One root cause, one finding:** when several findings, from one agent or several, trace to the same cause (no API for any entity, no keyboard shortcuts anywhere), merge them into one finding with `instances`, at the severity of the worst instance.
- **Dedupe:** the same need under two lenses (e.g. "no bulk export" under both bulk and import-export) keeps the lens the user would name and mentions the other in its context. A gap that spans several entities in one area becomes one finding with all of them in its scope. Don't file one per entity unless they differ in severity or fix.
- **Calibrate:** agents tend to inflate severity. Re-check against `references/severity.md` and apply CONTEXT.md's overrides.
- **Apply the decisions to the files** with a short script: drop the duplicate, move what it added (instances, evidence, a note in context) into the finding you keep, change a severity, set `verified`. Never retype a finding.
- **Merge:** `python3 <skill>/scripts/findings.py merge <dir>/*.json --commit <short SHA> --features <…|*> --lenses <comma-separated scope>`. Add `--filtered` when the command reports only some of the findings in its scope (`power`, `workarounds`): the audit is recorded, but nothing is marked "not re-found", since leaving a finding out isn't evidence it's fixed. A finding re-found by a filtered merge, or under a lens outside the merge's scope (a surface audit re-finding an `exceptions` gap), keeps its stored text: the merge adds the new evidence, instances, workaround and category to it, and lists any different severity or effort as kept, for you to `edit` if the new rating is right. If it exits 2, fix the listed fields in the files and re-run. To correct findings after the merge, use `findings.py edit` or `merge --partial` (see SKILL.md), never a second plain merge.
- **Plan:** if a fix plan is in progress, the merge says how many findings arrived since it was accepted. Mention it in the delivery and offer `plan` to revise it.
- **Tracker** (skip with `tracker=no` or when the project has none): fetch it if `loose-ends/tracker.json` is missing or over ~2 weeks old, then match, search and link the new and reopened findings as in `references/tracker.md` §2–3. Do this before delivering, so the report shows demand and declines. Do it yourself, not through the audit agents: it needs the merged findings and only a few reads per finding.
- **Not re-found:** for each finding the merge lists under NOT RE-FOUND, open the code. If the gap is gone, `findings.py resolve ID --note "<what changed, file:line>"`. If it's still there, the agents missed it: leave it open and say so.

## 6. Confirm in the running app (optional)
Only when `browser=yes`, when the user asks, or for Blocker and High findings whose code evidence is ambiguous (e.g. behavior assembled client-side).
- Use whichever browser tool the session has (Claude in Chrome, the built-in browser, or Playwright through Bash). Load that tool's skill first if one exists.
- Ask the user for the URL of a **local or staging** instance and a test account. Never use production data, and never use real customers' accounts.
- **Read-only:** navigate, open menus, look for multi-select, resize the window to a phone width for the mobile lens. Don't create, edit or delete records unless the user says the instance is disposable.
- A gap you saw yourself gets `"confirmed_in_ui": true` and a UI evidence entry: `{"ui": "/invoices list at 390px", "note": "no row checkboxes; actions menu per row only"}`.
- If the browser shows the capability exists after all (it's built in a way the code search missed), drop the finding.

## 7. Deliver
Follow "Delivering an audit" in SKILL.md, then stop and wait for approval.

## Lens command delivery
The same as an audit, but lead with one line on how that lens's coverage looks across the product ("Bulk actions exist for 2 of 9 list views: tickets and users"). Before the findings, give a small coverage table: entity × whether the capability is present, partial or missing. It's often the most useful part of a lens run.
