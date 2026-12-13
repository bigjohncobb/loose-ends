# plan and next

`plan` proposes the order in which to fix the open findings and waits for the user to accept or edit it. `next` (or "continue") fixes the next item of the accepted plan, then stops and asks before the one after. `findings.json` stores the plan; `PLAN.md` and a "Fix plan" section in `REPORT.md` show progress.

## `plan [feature=…] [limit=N] [low=yes]`

1. **Get the mechanical order.** Run `findings.py plan --suggest` (add `--feature F`, `--limit N`, `--include-low`). After a `decide` session, add `--approved-only`: the plan then orders what the user chose to build, Low included, and leaves out undecided drafts. If drafts are still undecided and no `decide` has run, offer `decide` first, in one line. It sorts open findings into waves:
   0. **Data loss and security:** findings with a `risk` (`data-loss`, `security`), whatever their effort.
   1. **Quick wins:** Blocker, High or Medium with low effort.
   2. **High impact, larger:** Blocker or High with medium, high or xhigh effort.
   3. **Medium, larger:** Medium with medium, high or xhigh effort.
   4. **Low:** deferred unless the user asks for it (`low=yes`).

   Within a wave: approved findings first, then regressions, then severity, bugs before features, and findings of the same feature together.
   With no `limit`, suggest at most ~15 items and say how many more are open; a plan nobody finishes is worse than a short one.
2. **Apply judgment to the order.** Read each candidate (`findings.py show ID`) and look for:
   - **Dependencies:** one finding builds what another needs: a page, an API endpoint, a table, an audit record, a notification channel. Put the foundation first, even if it is lower severity, and say why.
   - **Shared files:** findings that change the same controller, template or model. Put them next to each other so one session covers both.
   - **Data loss and security:** these go first whatever their effort. The script does this for findings with a `risk`; if a finding plainly risks data loss or exposure but has none, set it (`findings.py edit ID risk data-loss`) and say so.
   - **Risky changes:** a migration or an architecture change goes after the quick wins in its area, not first, unless something else depends on it.

   Don't reorder against severity without a stated reason. Don't add findings that aren't in `findings.json`.
3. **Propose** in the reply:
   - One line per item, numbered, grouped by wave: `3. LE-045 · Audit log viewer (Operations · medium · effort low): LE-031 links into it`. The reason is only needed when the item moved from the suggested order.
   - The total by effort (`9 low · 3 medium · 1 xhigh`). An xhigh item is a project: say so, and suggest a design step before `next` starts it and what was left out (Low findings, items over the limit, anything you held back and why).
   - Then: "Accepting this plan approves the N drafts in it. Accept, edit (`drop LE-012`, `move LE-001 first`, `only wave 1`), or skip planning." Then stop.
4. **On acceptance** (with any edits the user gave): `findings.py plan --set ID,ID,… --approve`. Report the number of items and that `loose-ends/PLAN.md` was written. Don't start fixing; say "`next` starts with LE-0xx · Title."

A new `plan` replaces the old one. If a plan is in progress, show its progress (`findings.py plan`) and ask before replacing it.

A plan goes out of date when a later audit finds new or regressed findings. `merge`, `PLAN.md` and REPORT.md say how many arrived since it was accepted. Revising it means a new `plan`; items already done stay done. `findings.py plan --clear` drops the plan; the findings keep their status.

## `next` (also "continue", "keep going", "go")

1. Run `findings.py plan --next`. It prints the next open item, its status and the progress, or "plan complete". With no plan, offer `plan`. If `findings.py plan` says the plan is out of date and a new finding is Blocker or High, say so and ask whether to revise the plan before continuing.
2. **Fix it** by following `references/fix.md` in full, including its go-ahead for large changes or migrations. The plan's acceptance approved the issue; it is not approval to skip that check.
3. When it's verified, `findings.py done ID --note "…"` (as in `fix.md`). If the finding has a GitHub issue, offer to close it in the report (`references/github.md`).
4. **Report and ask:** what changed (files, tests, criteria verified), the progress (`4 of 12 closed`), then "Continue with LE-0xx · Title (feature · effort)?" Then stop. Never start the next item without the user's go-ahead.
   - "Do the rest of wave 1" or "do the next three" authorizes exactly those items. Work them in order and report after each one. Stop early at a failure, a blocked fix, or a fix that needs the large-change go-ahead.
5. **When a fix can't be finished** (the gap is already closed, a test fails you can't fix, the user's decision is needed), say so plainly:
   - If the gap is already gone, `findings.py resolve ID --note "…"` and offer the next item.
   - If the item is blocked, leave it approved and offer to skip it: re-run `findings.py plan --set` with it moved to the end.
6. **When the plan is complete,** say so, give the totals (done, resolved, dismissed) and offer a re-audit of the areas touched (`audit feature=…`) to confirm the gaps are closed and nothing regressed.
