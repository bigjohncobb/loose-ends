# Changelog

## 0.5.0 — 2026-12-11
From the collaboration boundary, adjacent workflow and workaround audit prompts:
- **`collab` command** (`references/collab.md`): every place users leave the product to involve someone.
  - **Before findings:** a collaboration boundary map (the exit users take for each entity) and a verdict on whether the data model supports shared ownership. A single-owner model is filed once, as the root cause.
  - **Findings:** grouped in 7 categories, saved to `loose-ends/COLLAB.md`.
- **`team` lens rewritten** around those categories: live vs. snapshot sharing, guest access, sharing nested records, comments and mentions, approval flows, single-owner data models, concurrent editing and presence, catch-up activity.
- **New core lens `adjacent`** (`references/lenses/adjacent.md`): the steps just before and after each feature that happen in other tools. It covers data preparation, distribution, reference material, parallel tracking, pre-flight checks, follow-ups, handoffs, intake, reporting results, setup, the next workflow and neighboring integrations. Only one hop out, and on its own it leads with a workflow map.
- **`workaround` field on every finding** (`references/workarounds.md`): the tool users reach for instead (14 kinds), a description, and `load_bearing` (retiring it needs a migration plan, which goes into the acceptance criteria). REPORT.md gains "Findings by workaround".
- **`workarounds` command:** finds evidence of workarounds in docs, support content, integration code and ops scripts first, then audits with a workaround on every finding.
- **Skill description** rewritten to name the audits by group so it stays under 1,024 characters. Tests: 14.

## 0.4.0 — 2026-12-11
- **`serendipity` command** (`references/serendipity.md`, lens `references/lenses/serendipity.md`), from the serendipity audit prompt. It's **opt-in**: a regular `audit` never runs it or marks its findings "not re-found".
  - **Applicability check first:** focus tools (accounting, ops, admin, developer tooling) get a short inventory and few or no findings.
  - **Then the main audit:** the scope statement, a discovery surface inventory taken from the code (selection logic, intent, repeat exposure, opportunity), your 5-point checklist, and findings in 7 dimensions. Saved to `loose-ends/SERENDIPITY.md`.
  - **"When serendipity is wrong"** keeps it off high-intent, transactional and safety-critical flows.
  - **Ethics guard:** no engagement bait; ambient and social signals are aggregate-only; matching people is opt-in on both sides; every suggestion can be dismissed.
  - **Priority:** Blocker never applies, and High is rare.
- **`ledger.py`:** `serendipity` lens and dimensions, a "Serendipity opportunities by dimension" REPORT.md section, and default audit scope limited to the 18 core lenses. Tests: 13.

## 0.3.0 — 2026-12-11
- **`surface` command** (`references/surface.md`), from the UI surface gap audit prompt: finds what the backend stores, computes or tracks (models, API, jobs, config, logs) that the relevant user never sees. It writes a scope statement, a backend data inventory, a surface gap profile (counts by surfaced state and by UI-only, API or computation work) and findings in 9 categories, saved to `loose-ends/SURFACE.md`. It uses the same ledger, approval and `fix`.
- **18th lens, `surface`** (`references/lenses/surface.md`): how to trace a field from the schema to a rendered component, the probes and code signals per category, and what not to flag. It runs in every full audit too, or alone with `audit lens=surface`.
- **Keys reused across lenses:** a gap already filed under another lens (e.g. hidden history under `history`) keeps its key and ID.
- **`ledger.py`:** new `admin-only` root cause, new `computation` change type, surface categories with their own section in REPORT.md. Tests: 12.

## 0.2.0 — 2026-12-11
- **`power` command** (`references/power.md`), from the power user audit prompt: a scope statement, a capability inventory per feature area, a readiness profile with churn risk and quick wins, and findings grouped into 9 power user categories. Saved to `loose-ends/POWER.md`; findings go through the same ledger, approval and `fix`.
- **5 new lenses:** `keyboard` (shortcuts, command palette, keyboard forms, recents), `search` (global, query power, saved searches, persistent filters), `notifications` (granularity, custom alerts, digests), `customization` (columns, views, dashboards, custom fields, team defaults) and `scale` (pagination, virtualization, async long operations, silent caps, rate limits). They run in every full audit too.
- **New rules for every audit:** each finding needs a `root_cause` and a `change_type`. Findings the code can't confirm are marked `verified: false` (UNVERIFIED). One root cause becomes one finding with `instances`. Other readings of a gap go in `interpretations`.
- **CONTEXT.md:** new "Power users" section and `init` question.
- **`ledger.py`:** validates the new fields, renders them in issues, adds a "Power user findings by category" section to REPORT.md, and marks unverified findings. Tests: 10.

## 0.1.0 — 2026-12-11
- First version, built from the workflow completeness audit prompt and an interview with you.
- **Commands:** `init`, `map`, `audit`, the 12 lens commands (`bulk`, `recurring`, `team`, `lifecycle`, `import-export`, `undo`, `api`, `exceptions`, `presets`, `history`, `self-serve`, `mobile`), `approve`, `dismiss`, `fix` and `pin`.
- **Project files** in `loose-ends/`: `CONTEXT.md` (roles, platforms, non-goals), `inventory.md`, `ledger.json`, the rendered `REPORT.md` and `issues/LE-NNN-*.md`.
- **Findings:** severity (Blocker/High/Medium/Low → urgent/high/normal/low) plus effort (S/M/L), with quick wins listed.
- **Re-audits:** stable IDs. Dismissed findings are suppressed, fixed findings that return are reopened as regressions, and findings that weren't found again are listed for checking.
- **Audits:** map first, then fan out per feature area with subagents (8 at most). Every finding needs code or UI evidence. The running app can be checked read-only in a browser.
- `scripts/ledger.py` (stdlib only) with 7 tests in `scripts/tests/`.
