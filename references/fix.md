# `fix <id>`: implement one approved issue

`fix` is the only command that changes application code.

## 1. Preconditions
- Run `findings.py show <id>`. The status must be `approved`. A draft: offer `approve <id>` first. Done, resolved or dismissed: say so and stop.
- The git working tree must be clean, or the user OKs mixing changes. Work on a new branch `loose-ends/LE-NNN-slug` when the project uses git, unless the user says otherwise. Don't commit or push unless the user asks.

## 2. Plan
0. **Product decisions:** if the issue's "Product decisions" section has open questions, ask them now, with a recommended answer for each, and record the answers (`findings.py answer ID N "…"`). Build to the answers. If the user can't answer one yet, stop before building the part that depends on it.
1. Re-read the cited evidence. The code may have moved since the audit. If the gap is already closed, `findings.py resolve <id> --note "…"` and stop.
2. Find the codebase's own pattern for this capability (the issue's Context often names one: "tickets already have bulk actions"). Copy that pattern rather than inventing a new one.
3. Map each "What Done Looks Like" criterion to the change and the test that will prove it.
4. **Show the plan and wait for a go-ahead** when it touches more than ~5 files, adds a migration or data backfill, changes permissions, or changes a public API. For a small, contained change, state the plan in two or three lines and proceed.

## 3. Build
- Follow the project's conventions: framework idioms, naming, the test framework, the lint rules. Read CLAUDE.md or the contributing guide if present.
- Every criterion gets a test where the project has tests: request or feature tests for flows, unit tests for services. Bulk actions test the permission and partial-failure cases; undo and restore test the round trip; exports test the content and the large-set behavior.
- Keep the scope to the issue. Note adjacent gaps you notice in the reply, and suggest re-running the lens for them rather than fixing them silently.

## 4. Verify
- Run the relevant tests and the linter. Report failures honestly, with output.
- Go through the criteria one by one. State how each was verified (test name, or a manual check in the running app with the steps). Any criterion you couldn't verify stays open, and you say why.
- For UI changes, look at the result in the browser if one is available, at desktop and phone widths when the issue mentions mobile.

## 5. Close
- All criteria verified: `findings.py done <id> --note "<branch or short summary>"`. This ticks the criteria in the issue file and updates REPORT.md.
- If the finding was filed on GitHub (the issue file shows a GitHub link), offer to close the issue with a comment (`references/github.md`, "Closing issues"). Don't close it unasked.
- Partially done: leave it approved, and list what remains.
- Reply with: what changed (files), the tests added and their results, each criterion ✓ or ✗ with how, and anything that needs the user (a migration to run, a docs update, a review).
