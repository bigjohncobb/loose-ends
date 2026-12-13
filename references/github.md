# `github`: file approved issues on GitHub

`github` turns approved findings into GitHub issues with the GitHub CLI (`gh`) and records each issue's number and link in `findings.json`. It never files a draft, never files the same finding twice, and never creates anything before the user has seen exactly what will be filed and where. Filing is outward-facing: everyone with access to the repository sees the issues, and its watchers are notified. Treat it like sending email on the user's behalf.

## `github [ids|approved] [repo=OWNER/NAME] [labels=a,b] [tracker-labels=yes]`

1. **Preconditions.**
   - `gh` is installed and signed in: `gh auth status`. If it isn't, say so and suggest the user run `! gh auth login` themselves. Don't try to sign in for them.
   - The findings are approved. A draft can't be filed: offer `approve` first. `approved` means every approved finding not yet filed.
2. **Dry run:** `findings.py github <ids|approved> [--repo R] [--label L]... [--tracker-labels] --dry-run`. It runs the read-only checks: which repository `gh` resolves, the user's access to it, and whether the labels exist. It prints one line per issue it would file. Nothing is created.
3. **Show the user, then ask.** In the reply, give:
   - the repository the issues will go to, by name;
   - the issues, one line each: `LE-012 · Title (labels)`;
   - the count and any labels;
   - a note if any were already filed (the dry run lists them as "already filed").

   Then ask, as a question on its own line: "File these N issues in OWNER/NAME?" Wait for a yes. Approving findings, accepting a plan or running `next` is not a yes to filing.
4. **Someone else's repository.** In a clone or fork of another project, `gh` resolves to the **upstream** repository, so the dry run prints a WARNING that the user lacks triage access. Never file there by default:
   - If the user meant their own fork or tracker, re-run the dry run with `--repo` for it.
   - Use `--not-mine` only when the user says plainly that they want to open these issues on that project. Remind them first that the maintainers will receive every one.
5. **Already in the tracker.** A finding linked to an issue as `requested`, `partly-done`, `done` or `declined` (`references/tracker.md`) isn't filed: the dry run lists it with the issue. A duplicate issue splits the discussion, so suggest a comment on the existing issue instead, and ask before posting it (`gh issue comment N`). Pass `--include-tracked` only when the user wants a separate issue anyway.
6. **Labels.** `labels=` adds labels to every issue, and `tracker-labels=yes` maps the tracker to GitHub's default labels (Bug → `bug`, Feature → `enhancement`, Support → `documentation`). A missing label stops the run before anything is filed. Creating a label changes the repository too, so ask before creating one (on the Labels page, or `gh label create` with gh 2.13 or later).
7. **File:** the same command without `--dry-run`, plus `--not-mine` only in the case above. Each issue gets the finding's title, and a body made from the issue file: current and expected behavior, context, evidence, scope, and "What Done Looks Like" as a task list. A footer names the finding ID and key. The issue file, REPORT.md and `findings.json` then show the link.
8. **Report:** the URL of each filed issue. If `gh` failed partway, the issues already filed are recorded. Say which ones are and why the rest weren't, then re-run once the problem is fixed: filed findings are skipped.

## Closing issues: `github close [ids]`

When a finding filed on GitHub is done (`fix`, `next`), resolved or dismissed, its issue is still open. `findings.py github --close [IDS] --dry-run` lists the issues that would be closed, each with its comment ("Fixed (LE-012, loose-ends): done: <note>").

- **Ask before closing:** it posts a comment and notifies watchers.
- **Then close:** `findings.py github --close [IDS]`. With no IDs, it closes every filed issue whose finding is closed in `findings.json`.
- **After `fix` or `next`:** when the finding has a GitHub link, offer this in the closing report. Don't do it unasked.

## Things it doesn't do
- **It doesn't sync both ways.** Closing or editing an issue on GitHub doesn't change `findings.json`. If an issue was closed on GitHub because the gap was fixed, `resolve` the finding with a note.
- **It doesn't update an issue's text** when the finding is edited later. Say so if the user edits a filed finding, and offer to post the change as a comment by hand (`gh issue comment`).
- **It doesn't support other trackers.** For Jira, Linear and others, the issue files in `loose-ends/issues/` are ready to paste or import.
