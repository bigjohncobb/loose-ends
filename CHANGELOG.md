# Changelog

## 0.6.0 — 2026-12-12
- **`plan` command** (`references/plan.md`): suggests a fix order for the open findings in waves. Quick wins (Blocker, High or Medium with Small effort) come first, then larger High fixes, then larger Medium ones; Low findings are deferred unless asked for. Claude then moves items where one fix depends on another or two touch the same files, and says why. The user accepts or edits the plan, and accepting it approves the drafts in it.
- **`next` command:** fixes the next plan item through the usual `fix` steps, marks it done, shows progress and asks before starting the next one. "Do the rest of wave 1" covers exactly those items and still stops at a failure or a large change.
- **`ledger.py plan`** (`--suggest`, `--set IDS --approve`, `--next`, `--clear`) stores the plan in the ledger and renders `loose-ends/PLAN.md` and a "Fix plan" section in REPORT.md.
- **Agents write findings to files.** Each audit agent writes its findings to its own JSON file and checks it with the new `ledger.py check`; its reply is only the path, a count and what it searched. The main session merges the files directly and never retypes findings, so evidence can't drift between an agent's report and the ledger. `merge` takes several files, plus `--commit`, `--features` and `--lenses`.
- **`ledger.py dupes`** lists findings from different areas whose text is alike (TF-IDF cosine similarity), and new findings that resemble an open ledger finding under another key. On a real 72-finding audit it found all 10 overlaps that were merged by hand, in a list of 25 pairs.
- **Out-of-date plans are flagged:** after an audit, `merge`, `PLAN.md` and REPORT.md say how many open findings arrived since the plan was accepted, naming the Blocker and High ones.
- **`report --out PATH`** copies REPORT.md elsewhere (the original stays in `loose-ends/`, where every ledger command rewrites it).
- **Plugin install:** `.claude-plugin/plugin.json` and `marketplace.json`, so `/plugin install loose-ends --marketplace bigjohncobb/loose-ends` works.
- **CI:** GitHub Actions runs the tests on Python 3.8 and 3.13 and checks the manifests, the description length and that the plugin version matches the changelog.
- Tests: 25.

## 0.5.1 — 2026-12-11
Fixes in `ledger.py`:
- **A finding with a wrong field type no longer breaks the ledger.** Text fields, acceptance criteria, evidence, instances and interpretations are type-checked before anything is saved. Before, a list in a text field was saved and every later `merge` and `report` crashed.
- **`merge --partial`** adds or corrects some findings without recording an audit or marking the rest "not re-found". A plain `merge` of one corrected finding used to flag every other finding in scope.
- **`edit`** now changes `verified` and the text fields (title, feature, current, expected, context, scope, interpretations).
- **Issue files stay in step:** a regression found by `merge` rewrites the issue file (it used to keep saying `done`), and a changed title renames it.
- **Status changes are checked:** `done` needs an approved issue, `resolve` and `dismiss` need an open one, `reopen` needs one that isn't a draft. A refused command changes nothing.
- A non-object finding gets a validation error instead of a traceback; `|` in a feature name no longer breaks REPORT.md tables.
- Tests: 19.

## 0.5.0 — 2026-12-11
Collaboration boundaries, adjacent workflows and workarounds:
- **`collab` command** (`references/collab.md`): every place users leave the product to involve someone.
  - **Before findings:** a collaboration boundary map (the exit users take for each entity) and a verdict on whether the data model supports shared ownership. A single-owner model is filed once, as the root cause.
  - **Findings:** grouped in 7 categories, saved to `loose-ends/COLLAB.md`.
- **`team` lens rewritten** around those categories: live vs. snapshot sharing, guest access, sharing nested records, comments and mentions, approval flows, single-owner data models, concurrent editing and presence, catch-up activity.
- **New core lens `adjacent`** (`references/lenses/adjacent.md`): the steps just before and after each feature that happen in other tools. It covers data preparation, distribution, reference material, parallel tracking, pre-flight checks, follow-ups, handoffs, intake, reporting results, setup, the next workflow and neighboring integrations. Only one hop out, and on its own it leads with a workflow map.
- **`workaround` field on every finding** (`references/workarounds.md`): the tool users reach for instead (14 kinds), a description, and `load_bearing` (retiring it needs a migration plan, which goes into the acceptance criteria). REPORT.md gains "Findings by workaround".
- **`workarounds` command:** finds evidence of workarounds in docs, support content, integration code and ops scripts first, then audits with a workaround on every finding.
- **Skill description** rewritten to name the audits by group so it stays under 1,024 characters. Tests: 13.

## 0.4.0 — 2026-12-11
- **`serendipity` command** (`references/serendipity.md`, lens `references/lenses/serendipity.md`). It's **opt-in**: a regular `audit` never runs it or marks its findings "not re-found".
  - **Applicability check first:** focus tools (accounting, ops, admin, developer tooling) get a short inventory and few or no findings.
  - **Then the main audit:** the scope statement, a discovery surface inventory taken from the code (selection logic, intent, repeat exposure, opportunity), a 5-point checklist, and findings in 7 dimensions. Saved to `loose-ends/SERENDIPITY.md`.
  - **"When serendipity is wrong"** keeps it off high-intent, transactional and safety-critical flows.
  - **Ethics guard:** no engagement bait; ambient and social signals are aggregate-only; matching people is opt-in on both sides; every suggestion can be dismissed.
  - **Priority:** Blocker never applies, and High is rare.
- **`ledger.py`:** `serendipity` lens and dimensions, a "Serendipity opportunities by dimension" REPORT.md section, and default audit scope limited to the 18 core lenses. Tests: 13.

## 0.3.0 — 2026-12-11
- **`surface` command** (`references/surface.md`): finds what the backend stores, computes or tracks (models, API, jobs, config, logs) that the relevant user never sees. It writes a scope statement, a backend data inventory, a surface gap profile (counts by surfaced state and by UI-only, API or computation work) and findings in 9 categories, saved to `loose-ends/SURFACE.md`. It uses the same ledger, approval and `fix`.
- **18th lens, `surface`** (`references/lenses/surface.md`): how to trace a field from the schema to a rendered component, the probes and code signals per category, and what not to flag. It runs in every full audit too, or alone with `audit lens=surface`.
- **Keys reused across lenses:** a gap already filed under another lens (e.g. hidden history under `history`) keeps its key and ID.
- **`ledger.py`:** new `admin-only` root cause, new `computation` change type, surface categories with their own section in REPORT.md. Tests: 12.

## 0.2.0 — 2026-12-11
- **`power` command** (`references/power.md`): a scope statement, a capability inventory per feature area, a readiness profile with churn risk and quick wins, and findings grouped into 9 power user categories. Saved to `loose-ends/POWER.md`; findings go through the same ledger, approval and `fix`.
- **5 new lenses:** `keyboard` (shortcuts, command palette, keyboard forms, recents), `search` (global, query power, saved searches, persistent filters), `notifications` (granularity, custom alerts, digests), `customization` (columns, views, dashboards, custom fields, team defaults) and `scale` (pagination, virtualization, async long operations, silent caps, rate limits). They run in every full audit too.
- **New rules for every audit:** each finding needs a `root_cause` and a `change_type`. Findings the code can't confirm are marked `verified: false` (UNVERIFIED). One root cause becomes one finding with `instances`. Other readings of a gap go in `interpretations`.
- **CONTEXT.md:** new "Power users" section and `init` question.
- **`ledger.py`:** validates the new fields, renders them in issues, adds a "Power user findings by category" section to REPORT.md, and marks unverified findings. Tests: 10.

## 0.1.0 — 2026-12-11
- First version: the workflow completeness audit.
- **Commands:** `init`, `map`, `audit`, the 12 lens commands (`bulk`, `recurring`, `team`, `lifecycle`, `import-export`, `undo`, `api`, `exceptions`, `presets`, `history`, `self-serve`, `mobile`), `approve`, `dismiss`, `fix` and `pin`.
- **Project files** in `loose-ends/`: `CONTEXT.md` (roles, platforms, non-goals), `inventory.md`, `ledger.json`, the rendered `REPORT.md` and `issues/LE-NNN-*.md`.
- **Findings:** severity (Blocker/High/Medium/Low → urgent/high/normal/low) plus effort (S/M/L), with quick wins listed.
- **Re-audits:** stable IDs. Dismissed findings are suppressed, fixed findings that return are reopened as regressions, and findings that weren't found again are listed for checking.
- **Audits:** map first, then fan out per feature area with subagents (8 at most). Every finding needs code or UI evidence. The running app can be checked read-only in a browser.
- `scripts/ledger.py` (stdlib only) with 7 tests in `scripts/tests/`.
