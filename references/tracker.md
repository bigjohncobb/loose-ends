# `tracker`: read the project's issue tracker

An audit finds gaps in the code. The issue tracker shows what users have asked for and what the maintainer has already decided. Reading it before the findings reach the user does three things:
- **Demand:** an open request with 40 👍 is better evidence that a gap matters than anything in the code.
- **Decisions already made:** a request the maintainer declined shouldn't come back as a fresh finding. `decide` offers to dismiss it, citing the issue.
- **No duplicates:** `github` won't file a finding that an existing issue already asks for. The user comments there instead.

Reading is read-only. Nothing is posted, labelled or closed.

## `tracker [repo=OWNER/NAME] [from=FILE]`

### 1. Fetch
`findings.py tracker fetch` reads every issue (open and closed, pull requests left out) into `loose-ends/tracker.json`: title, state, close reason, labels, 👍 count, comment count and the first 1,500 characters of the body.
- It uses `gh` and the repository `gh` resolves from the project, or `--repo OWNER/NAME`. In a clone of someone else's project, `gh` resolves to the upstream repository, which is the right tracker here: the requests that matter are the maintainer's.
- If `gh` isn't installed or signed in, say so and suggest `! gh auth login`. Don't sign in for the user.
- **Other trackers** (Jira, Linear, GitLab): ask the user for an export and convert it to a JSON list of `{number, title, body, state, state_reason, url, thumbs, comments}`. Only `number` and `title` are required, and `number` may be a key like `APP-12`. Then run `findings.py tracker fetch --from FILE`.
- It takes seconds for about 1,000 issues. Re-fetch when the file is over ~2 weeks old.
- `tracker.json` is a copy of the project's issues. If the tracker is private, mention that before `loose-ends/` is committed somewhere more public.

### 2. Find the matches
Two passes, because users and audits use different words ("URL health" and "broken links" against "dead-link check"):

1. **Similar text:** `findings.py tracker match` lists, for each open or deferred finding, the issues whose text is most alike. It catches the issues that share the finding's vocabulary.
2. **The user's words:** for every open, deferred or done finding (Low included: declines often sit on Low findings), think of 2 to 4 ways a user would phrase the request, then run `findings.py tracker search 'dead.?link|broken.?link|link.?rot|url health'`. It's a regular expression over titles and bodies, most-wanted first. Use one search per finding and combine the phrasings with `|`.
   Then one broad sweep per finding over **closed** issues about the same object (`'snapshot|asset'`, `'date|timestamp'`): declines and "good enough" answers sit there, often under wording neither pass catches.
3. **The other way round:** `findings.py tracker search --limit 30`, with no pattern, lists the most-wanted open issues. Skip bugs, support questions and project-health issues ("is this still maintained?"). For each feature request, check whether a finding covers it. A popular request that no finding matches is worth one line in the reply: either the audit missed a gap, or it's a request for something new that isn't a loose end (and isn't filed).

Both lists are leads. Open each likely issue and read it, including its comments, before linking: `findings.py tracker show N`. It prints the issue and every comment, with each author's role (OWNER, MEMBER, CONTRIBUTOR, NONE), through `gh api`. Don't use `gh issue view`: it fails on some gh releases still shipped by Linux distributions.

### 3. Link
`findings.py tracker link ID N --as RELATION [--note "…"]`, one per finding and issue:

| Relation | When |
|---|---|
| `requested` | The issue asks for the same capability. Open or closed as a duplicate of an open one |
| `partly-done` | The issue's request was built, but the gap the finding describes remains (built for one entity only, or built and broken) |
| `done` | The issue says it's built. Re-check the code: either the finding is wrong (`resolve` it), or it regressed (keep it, say so) |
| `declined` | The maintainer said no, in a comment or a "not planned" close. Quote it in `--note` |
| `related` | Same area, but a different request. Use it sparingly: only when the issue is useful context for whoever fixes the finding |

**Partial overlap:** link an issue that asks for part of the finding as `requested` and say which part in the note ("asks for the confirmation toggle only"). Link the main issue of a duplicate cluster, and name the duplicates in its note, not as separate links.

**The close reason isn't the verdict.** Many maintainers close declined requests as "completed", and some close implemented ones as "not planned". Decide from the comments. A decline is a maintainer's (or owner's) statement, not a user's or bot's: "no plans to", "out of scope", "won't do". "Not now" or "PRs welcome" is not a decline. Link it as `requested` and put the quote in the note. The harder cases:
- **"The workaround is good enough"** ("you can do this in the admin, IMO that's good enough") is a decline of the finding's capability.
- **A no to something broader** ("a session mode goes beyond the scope") or to a vague issue ("no plans; open a proper issue") isn't a decline of a narrower finding: link `related` and quote it.
- **A no in a sibling issue** counts, and the note names where it was said ("Owner in #978: 'No plans, but not against it as opt-in'"). A qualified no like that one is `requested`, not `declined`.
- **An old decline** (over ~2 years, or the product has changed in the meantime) is still linked as `declined`, and the note gives the year. `decide` then asks about it instead of offering it as settled.

`--note` holds what the issue adds, in a short sentence or a quote: "Maintainer: 'no plans to build linkding into a full archiving solution'", "8 duplicates closed into it". Several findings may link to the same issue. One finding may link to several.

### 4. Use it
- **Severity:** a request with clear demand (many 👍, duplicates closed into it, long-running) supports the higher of two plausible severities (`references/severity.md`). It never lifts a finding above what the workflow impact supports.
- **Report:** REPORT.md's "In the issue tracker" section lists the linked findings. Each issue file shows its links under "In the issue tracker".
- **`decide`:** declined and done findings are pre-answered. Requests are shown as demand.
- **`github`:** a finding linked as `requested`, `partly-done`, `done` or `declined` isn't filed. The output names the issue to comment on instead. `--include-tracked` files it anyway, if the user wants a separate issue.

### 5. Deliver
One short block: the number of issues read, then findings linked by relation (`requested: 9 (LE-009, LE-045 → #68, 40 👍; …)`, `declined: 2`, `partly-done: 1`), then any popular requests with no finding. Then the next step: `decide` when drafts are undecided.

## During an audit
`audit` reads the tracker by default after the merge (`references/audit.md` §5). Leave it out with `tracker=no`, or when the project has no tracker. On a lens or `feature=` audit, match only the findings in scope (`tracker match ID…`).
