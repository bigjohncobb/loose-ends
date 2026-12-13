# `decide`: the build-decision interview

An audit gives the user evidence. `decide` turns it into decisions: for each draft, **build**, **later** or **never**, with a reason in the user's words. It asks product questions that settle whole groups of findings at once, so the next audit stops raising them. And it collects the product questions each fix depends on, so `fix` doesn't stall halfway through to ask them.

The audit can't make these calls itself, because they turn on things the code doesn't show: strategy, users the code doesn't reveal, what the maintainer has already refused. The interview's job is to ask only what the user alone can answer, with a recommendation and its evidence each time, in as few questions as possible.

## `decide [feature=…] [deferred=yes]`

### 1. Load
- `loose-ends/CONTEXT.md`, and `findings.py decide --queue` (add `--feature F`; `--include-deferred` when the user asks to revisit "later" findings). With no undecided drafts, say so and offer `plan`.
- `findings.py plan`: if a fix plan is in progress, note how many items are still open. It's the capacity behind every "build?" question: say it in the first line of the interview ("A plan with 14 open items is in progress; anything you build now goes after it") and in each batch question. "Later: after the current plan" is a fair recommendation when the plan is long.
- If `loose-ends/tracker.json` is missing or more than ~2 weeks old and the project has an issue tracker, run `tracker` first (`references/tracker.md`). A decline found there settles a finding before anyone is asked.
- Read each finding you will ask about (`findings.py show ID`), and the linked issues where the answer may turn on them (`findings.py tracker show N`). A recommendation needs the evidence behind it.

The queue sorts the drafts into four groups:

| Group | What it holds | How it is asked |
|---|---|---|
| Pre-answered by the tracker | Findings linked to an issue the maintainer declined, or that says it's done | One batch confirmation |
| Classes | Lenses, areas, root causes (`intentional-scope`, `admin-only`) and change types (`architecture`, `permissions`) shared by several drafts | One product question each, at most 5 |
| Need a question each | Blocker, High and Medium findings with a reason to ask: maybe intentional, unverified, effort xhigh, a load-bearing workaround, open product questions; and any finding with a `risk` | One question each |
| Clear-cut | Everything else, by wave (quick wins, larger, Low) | One batch question per wave |

`several readings` and `requested #N` are shown as notes. They feed your recommendation, but they don't trigger a question.

### 2. Plan the interview
Before asking anything, decide the questions and their order, and tell the user in one line: "About N questions: 1 batch from the tracker, 3 about direction, 4 single findings, 3 batches. You can stop at any point; anything not decided stays a draft." Aim for 12 questions or fewer. If there are more, cover Blocker, High and Medium first, and leave Low for a later session.

**Order:** tracker batch → classes → single findings → batches. A class answer often removes single questions (once API sync clients are out of scope, LE-023 needs no question), so re-check the queue after each class: `findings.py decide --queue`.

### 3. Ask
Use the environment's question tool when there is one (in Claude Code, AskUserQuestion: up to 4 questions per call, 2 to 4 options each, your recommendation first and marked "(Recommended)"). Otherwise, number the questions in plain text and give each option a letter, so the user can reply "1a 2c 3a".

Every question stands on its own. The user may see only the question dialog, so name the findings and the evidence in the question itself.

**Tracker batch.** "The maintainer already declined these in the tracker: LE-050 (video archiving, #1053: 'no plans to build a full archiving solution'). Dismiss them, citing the issue?" Options: dismiss all (Recommended) / keep some (say which) / keep all. Never dismiss on the tracker's word alone; the user confirms. A decline over ~2 years old, or one the product has since moved past, isn't settled: ask it as a single question instead, with the quote and its year. A finding the tracker says is `done` but the audit still found is a different question: was it done partly, or did it regress? Ask it under single findings instead.

**Class questions.** Ask about direction, not about findings: "Is the REST API meant for sync clients (full CRUD, change detection), or only for the browser extension? 4 findings depend on it: LE-021, LE-022, LE-023, LE-040." Options name what each answer means for the findings:
- "Sync clients are a goal: build the 4 (Recommended: #1115 asks how to detect deleted items)"
- "Extension only: dismiss the 4 and add a non-goal"
- "Undecided: defer the 4"

Pick classes that are real product questions. A lens or an area is only a class when one answer about direction really does settle its findings. "Is archiving a direction you want to invest in?" works; "Do you want the 6 surface findings?" doesn't, because the user would have to read all six to answer. Then use batches instead. `root cause intentional-scope` is always worth asking: "These 8 look deliberate: are any of them gaps after all?"

**Single findings.** One question, four options at most:
- **Build:** what it delivers, in one line.
- **Build a smaller version:** a concrete narrower scope you propose from the finding ("Only flag dead links during manual refresh, no scheduled check"). Leave this option out when no meaningful smaller version exists.
- **Later:** for when the gap is real but the timing isn't.
- **Never:** for when it's out of scope, with the likely reason.

Lead the question with the facts that decide it: the user who hits the gap, the workaround they use today, tracker demand ("#68, 40 👍, open since 2019"), the effort, the risk, and what's ambiguous ("This may be deliberate: `delete` is admin-only in `policies.py:40`"). Keep it under ~5 lines.

**Batches.** "6 quick wins remain (Medium, effort low): LE-003 Internet Archive for imports, LE-016 folders to tags on import, … Build all of them?" Options: build all (Recommended) / go through them one by one / defer all. Low findings: "28 Low findings remain. Defer all of them, or go through them?" Defer is usually the right recommendation for Low.

**Recommendations** come from the evidence, never from a wish to look productive. Recommend **build** for risk findings, tracker demand, load-bearing workarounds and cheap High or Medium fixes. Recommend **later** for xhigh effort without demand, and for Low. Recommend **never** when the tracker or CONTEXT.md points that way. When the evidence is thin, say so ("no demand signal either way").

### 4. Record each answer as it comes
Record right after each answer, so stopping halfway loses nothing:
- **Build:** `findings.py decide IDS build --reason "<why, short>"`. This approves the finding.
- **Smaller version:** first narrow the finding. `findings.py edit ID expected|scope "…"` for the text, `merge --partial` with corrected `done` criteria (`SKILL.md`). Then `decide ID build --reason "smaller: <what>"`.
- **Later:** `findings.py decide IDS later --reason "<the user's words>"`. Deferred findings stay out of `plan` and quick wins, keep being re-checked by audits, and are listed in REPORT.md's "Deferred" section.
- **Never:** `findings.py decide IDS never --reason "<the user's words>"`. This dismisses the finding, so no later audit raises it again.
- **Class answers** also go in CONTEXT.md, in the user's words: a "never" becomes a non-goal, a "this matters more" becomes a severity override or a lens emphasis, and a "we do it on purpose" becomes an accepted convention. Show the line you add. CONTEXT.md is the one file in `loose-ends/` you edit by hand.
- **A batch answered against the recommendation** ("defer all" where you recommended build): ask once, in one short question, what's behind it: capacity (the current plan comes first), not convinced of the value, or not the user's call. Record that as the reason, and keep using it for the next batches without asking again. A bare "later" helps nobody at the next review.
- **"Your call":** record your recommendation, with the reason `user delegated: <your reason>`. Never record a decision the user didn't make, or didn't delegate.

### 5. Product questions for each "build"
A fix stalls when it reaches a choice only the user can make. Collect those choices now, for every finding marked build with effort medium or more, or with change type `permissions` or `architecture`, or wherever the expected behavior leaves a choice open.
- Ask only product questions: retention periods, who may do it, what the default is, what happens to existing data, whether it's on for everyone. Not implementation questions the codebase answers.
- At most 3 per finding, and only where the answer changes what gets built. Ask them in a batch (up to 4 per question call), each with a recommended answer drawn from the codebase's existing patterns ("Bookmarks soft-delete nothing today; tags use a 30-day undo window in `tags.py:88`").
- Record them: `findings.py question ID "…" --answer "…"`. When the user wants to think about one, record it without an answer: `fix` will ask it before building. Answers show in the issue's "Product decisions" section and travel with it to GitHub.

### 6. Wrap up
In the reply:
1. The tally: built N, smaller M, later K, never J, still undecided U.
2. The CONTEXT.md lines you added.
3. Open product questions, if any, by finding.
4. Next step: "`plan` orders the N findings to build" (it runs `plan --suggest --approved-only`). If the session stopped early: "`decide` picks up where we stopped."

Then stop.

## Rules
- **The user decides; you recommend.** Every option comes with the evidence, and the recommendation is marked. Don't argue an answer once given. Record it.
- **Don't re-ask.** Before a question, check CONTEXT.md and the finding's history for an earlier answer. A "never" is a dismissal, and audits suppress it already.
- **Stay short.** If the user starts answering in bulk ("build all the API ones, defer the rest"), follow that and skip the remaining questions it covers.
- **Read-only** except `findings.py` commands and CONTEXT.md. Deciding is not approval to file on GitHub or to start fixing.
