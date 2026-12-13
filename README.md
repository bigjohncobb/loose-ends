# loose-ends

A Claude Code skill that audits a codebase for product gaps, not bugs. It finds features that handle the first step of a job and leave the user to finish the rest by hand.

Some examples of what it finds:

- Invoices can be archived one at a time, but nobody can select fifty.
- A report can be run but not scheduled.
- A record can be deleted but not restored.
- The backend tracks login failures, but no screen shows them.
- Users export to a spreadsheet every Friday because the app has no filter for the thing they need.

Each finding cites the code that shows the gap and is written as an issue an engineer can pick up, rated by severity and effort. It's checked against the project's issue tracker, so you see which gaps users already asked for and which the maintainer has already declined. Then a short interview helps you decide what to build. Findings are stored with stable IDs, so a re-audit shows what's new, what's fixed and what came back.

## Example

[`examples/linkding/`](examples/linkding) is the full output of one run on [linkding](https://github.com/sissbruecker/linkding), an open-source bookmark manager: [the report](examples/linkding/REPORT.md) with 61 findings, [the fix plan](examples/linkding/PLAN.md), the issue files, and [the first fix](examples/linkding/LE-027-fix.diff) made with `next`. It used every command, and ends with a `decide` interview against linkding's 838 GitHub issues. Two of its findings:

- Deleting bookmarks is permanent, even a bulk delete across every result of a search (LE-008, High).
- Feeds filtered by bundle return 404 in feed readers, which the existing tests miss because they log in first (LE-028, a bug).

## Install

As a Claude Code plugin (Claude Code 2.1.275 or later):

```
/plugin install loose-ends --marketplace bigjohncobb/loose-ends
```

On older versions, add the marketplace first:

```
/plugin marketplace add bigjohncobb/loose-ends
/plugin install loose-ends@loose-ends
```

Or clone it as a personal skill:

```sh
git clone https://github.com/bigjohncobb/loose-ends ~/.claude/skills/loose-ends
```

Use one or the other, not both. Installed as a plugin, the command is `/loose-ends:loose-ends`; plain `/loose-ends` works too unless another command already has that name. The examples below use the short form.

Requires Python 3.8+ for its findings script (standard library only).

## Quick start

In the project you want to audit:

```
/loose-ends init      # answer a few questions about users, platforms and non-goals
/loose-ends audit     # map the features, audit every area, write the report
```

Then decide what to build. `decide` asks a few product questions, each with a recommendation and its evidence. One answer can settle a whole group of findings ("Is the API meant for sync clients?"), so 50 findings take about a dozen questions. Each finding ends up as build, later or never:

```
/loose-ends decide
```

Or read `loose-ends/REPORT.md` and approve the findings you want as issues directly:

```
/loose-ends approve drafts:high
/loose-ends approve LE-004,LE-011
/loose-ends dismiss LE-007 "we don't support mobile"
/loose-ends fix LE-004
/loose-ends github approved   # optional: open them as GitHub issues (it asks first)
```

Or let it suggest an order. `plan` sorts the open findings into waves (quick wins first, then the larger High and Medium fixes) and moves a fix ahead when another depends on it. Accept or edit the plan, then work through it one item at a time:

```
/loose-ends plan
/loose-ends next      # fixes the next item, shows progress, asks before the one after
```

Plain requests work too: "what's missing from invoices?", "can users do things in bulk?", "what does the backend track that users can't see?"

## Commands

| Command | What it does |
|---|---|
| `init` | Records the product, user roles, platforms in scope and non-goals in `CONTEXT.md` |
| `map` | Builds an inventory of features and the actions each supports |
| `audit` | Runs the core lenses across every feature area and writes the report |
| `<lens>` | Runs one lens, e.g. `/loose-ends bulk` or `/loose-ends undo feature=invoices` |
| `power` | Where heavy users hit a ceiling: speed, scale, API, customization |
| `surface` | Data the backend stores or computes that users never see |
| `collab` | Places users leave the product to involve someone else |
| `workarounds` | Spreadsheets, scripts and other tools users reach for instead, each filed as a gap |
| `serendipity` | Opt-in. Where the product could help users find something they weren't looking for |
| `tracker` | Reads the project's issue tracker and links findings to the issues that request, decline or already did them (an `audit` does this too) |
| `decide` | The build-decision interview: settles the drafts as build, later or never in a few questions, and records the product choices each fix depends on |
| `approve` | Turns draft findings into issue files in `loose-ends/issues/` |
| `dismiss` | Marks a finding won't-fix, with a reason. Later audits don't raise it again |
| `github` | Files approved issues on GitHub with `gh`, after showing what will be filed and where, and closes them when the fix is done |
| `fix` | Implements one approved issue against its acceptance criteria |
| `plan` | Suggests a fix order by priority (after `decide`, only what you chose to build); accepting it approves the drafts in it |
| `next` | Fixes the next item of the plan and asks before continuing |
| `pin` | Creates a shortcut, e.g. `/bulk` for `/loose-ends bulk` |

The 19 core lenses: bulk, recurring, team, lifecycle, import-export, undo, api, exceptions, presets, history, self-serve, mobile, keyboard, search, notifications, customization, scale, surface, adjacent.

## What it writes

Everything goes in a `loose-ends/` folder at the root of the audited project:

```
loose-ends/
  CONTEXT.md      product, roles, platforms, non-goals
  inventory.md    features and their actions
  findings.json     every finding, with its ID, status and history
  REPORT.md       findings by severity, quick wins, changes since the last audit
  PLAN.md         the accepted fix plan and its progress
  tracker.json    a copy of the project's issues, for matching
  issues/         one Markdown issue per approved finding
```

`findings.json` is the source of truth. `REPORT.md`, `PLAN.md` and the issue files are rendered from it by `scripts/findings.py`, so edit through the script rather than by hand. Commit the folder if you want to share the backlog with your team.

## How an audit works

1. It reads `CONTEXT.md`, so a desktop-only tool isn't told it lacks a mobile app.
2. It maps the features, then hands each area to a subagent with the lenses to apply. Each agent writes its findings to a file and checks it with `findings.py check`, so findings are stored exactly as the agent wrote them.
3. Every finding needs evidence: a `file:line` reference or a UI observation. When it claims something is missing, it says what it searched for.
4. It drops non-goals, dismissed findings and duplicates (`findings.py dupes` lists findings from different areas that look alike). One root cause with many symptoms becomes one finding with a list of instances.
5. It rates each finding by severity (Blocker, High, Medium, Low) and effort (low, medium, high, xhigh: from a few hours to a project that needs its own design). Most gaps are Medium or Low; Blocker is reserved for data loss, security, or a core job that can't be done at all.
6. It merges the findings into `findings.json`, then links them to the project's issue tracker: a request with 40 👍 is demand, a maintainer's "no plans to" is a decision already made. Then it stops. Nothing becomes an issue until you decide or approve it.

Audits are read-only. Only `fix` changes application code, and it shows a plan first when the change is large.

## Cost

A full audit is expensive. It reads a lot of code, and on a larger app it splits the work across up to about 8 subagents running in parallel.

For scale, one real run: a server-rendered web app of about 28,000 lines, split into 6 feature areas, audited with 18 of the 19 core lenses (team was skipped, since only one person uses it). The 6 subagents used about 1.03 million tokens in total (145,000 to 193,000 each) and finished in about 6 minutes, running in parallel. That figure doesn't include the main session's own work (mapping, checking findings, merging). The audit produced 66 findings.

The [linkding example](examples/linkding) cost about the same: about 640,000 subagent tokens for the 5-agent audit of a 36,000-line app, and about 1 million for the whole run including `power`, `surface` and `workarounds`.

Cheaper ways in:

- **One area:** `/loose-ends audit feature=billing` audits a single part of the product.
- **One lens:** `/loose-ends undo` or `/loose-ends bulk` asks a single question across the product.
- **Quick mode:** `/loose-ends audit depth=quick` runs in the main session with no subagents. It's less thorough, but a good first look.
- **Small apps** (under about 15 features) are audited in the main session automatically.

`plan` and `next` cost little to suggest and accept. Each fix is a normal coding task, and `next` stops after every one, so you choose how far to go.

## Tests

```sh
python3 -m unittest discover -s scripts/tests
```

## Author

Built by John Cobb ([johnbcobb.com](https://johnbcobb.com)).

loose-ends is a side project. I try to address every issue and pull request within two weeks.

## License

MIT
