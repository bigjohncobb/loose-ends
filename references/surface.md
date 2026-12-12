# `surface`: the UI surface gap audit

The point of view: **the gap between what the system knows and what the user can see.** The system may track something the user cares about, calculate something they need for a decision, hold a state they need to understand, or offer an action they need to take, and the user has no idea any of it exists. The standard: if a user would want to know it, act on it or configure it, and it already exists in the system, it should be in the UI. Every piece of information, actionable state or meaningful configuration that lives only in the database, the admin console or the source code is a finding.

`surface` is an audit with one lens (`references/lenses/surface.md`, read it in full), a backend-first inventory, and three extra outputs: the scope statement, the backend data inventory and the surface gap profile. It uses the same findings file, IDs, approval and `fix` as every other command.

## 1. Before auditing: the scope statement
Read CONTEXT.md, `findings.py keys` (all areas, all lenses: many surfacing gaps may already be filed under `history`, `exceptions`, `notifications` or `lifecycle`; reuse those keys) and the inventory if fresh. Then state, in the reply and at the top of `SURFACE.md`:

```
Audit scope:       <areas, and which backend sources: models, API, jobs, config, logs, computed values>
Success criteria:  <what a complete surface gap audit of this product looks like, in 2–3 lines>
Assumptions:       <anything inferred rather than confirmed, e.g. "the mobile app is in another repo; UI = web only">
Out of scope:      <data the system doesn't track; admin-only data that should stay admin-only (from CONTEXT.md)>
```

If the front end lives in a different repository, say so and ask for its path. Without it, every "not surfaced" call is `verified: false`.

## 2. The backend data inventory (before any findings)
Walk every model, API endpoint, background job, configuration system, event log and computed value. Group the data into **significant categories** (a model's user-facing fields, a job type's states, the session store, the feature flag set), not one row per column. For each category record:

```
### <Data / state / action>
Data / state / action:      <what exists in the backend>
Location in codebase:       model / API / job / config / log / computed · <path:line>
Currently surfaced in UI:   yes / no / partial / admin-only
User relevance:             high / medium / low
Surfacing complexity:       UI-only change / requires API addition / requires new computation
Surface gap severity:       high / medium / low / none
```

With fan-out (`references/audit.md` §2–3), split by area as usual, and give one agent the cross-cutting sources (auth and sessions, feature flags and config, job infrastructure, email provider, usage metering), since they belong to no area. Use the area slug `account`, `platform` or similar for their keys. Add to each agent's brief: the lens file, this inventory template, the checklist in §3 and the instruction to return the inventory blocks along with the findings JSON.

## 3. The finding checklist
Every surface finding must pass all five checks. Drop any that fail:
- [ ] The data, state or action **exists** in the codebase (cite it).
- [ ] It has **no corresponding UI surface** visible to the relevant user (cite the search that shows it, or set `verified: false`).
- [ ] A user would **genuinely benefit** from seeing or acting on it.
- [ ] The implementation path is noted in `change_type`: `ui` (the data already reaches the client or an existing endpoint), `api` (the endpoint must expose it), `computation` (it must be derived or aggregated first).
- [ ] The root cause is reported in `root_cause`: `never-considered` (omission), `tech-debt` (built, never connected), `admin-only` (visible to operators only), `intentional-scope` (a deliberate but questionable decision: state the readings in `interpretations`).

When an entire model or data source has no UI at all, that's **one** finding with its fields listed as `instances`, not one per field. Every finding gets a `category` from the lens file, including existing findings under other lenses that you re-find as surfacing gaps.

**Merge** with `--lenses surface` (`references/audit.md` §5). Gaps filed earlier under other lenses (exceptions, history, self-serve) keep their text and gain the surface category; only `surface`-lens findings you didn't re-find are marked "not re-found".

## 4. The surface gap profile
After the merge, write:

```
Total backend data categories inventoried:   <n>
Categories with no UI surface:               <n> (<%>)
Categories with partial UI surface:          <n> (<%>)
Data requiring UI-only changes to surface:   <n> (no backend work needed)
Data requiring API additions to surface:     <n>
Data requiring new computation to surface:   <n>
Most valuable unsurfaced data category:      <the single most user-impactful gap, with its ID>
Most common reason data is unsurfaced:       omission / admin-only / deliberate scope / technical debt
User segments most affected:                 end users / operators / admins, and who has the biggest blind spot
Quick wins identified:                       <count of UI-only changes surfacing High or Medium value data>
```

The counts come from the inventory (categories) and the findings (change types). Count; don't estimate. Quick wins here are surface findings with `change_type` exactly `["ui"]` and severity Medium or above. That can differ from the report's effort-based quick wins: report this one in the profile, and the report's in the summary.

## 5. Write `loose-ends/SURFACE.md`
`surface` writes this file itself. It contains the date and commit, the scope statement, the profile, the full backend data inventory, and a pointer to REPORT.md's "UI surface findings by category" section. On a re-run, overwrite it, and add one line under the profile comparing it with the previous counts.

## 6. Deliver
In your reply, in this order:
1. The scope statement.
2. The surface gap profile.
3. The backend data inventory as a compact table (data, location, surfaced, relevance, complexity, gap severity). The full blocks are in SURFACE.md.
4. Findings grouped by category, in this order: fields, system state, account, configuration, relationships, errors, audit trail, communication, usage. Within each category, order by user impact. One line each: `LE-044 · Title (severity · effort · ui|api|computation)`.
5. The complete draft issues for new and reopened findings (for large runs, Blocker and High only, and say the rest are in REPORT.md).
6. The summary count by severity and quick wins, then the approval prompt, then stop.
