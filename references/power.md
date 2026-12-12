# `power`: the power user audit

The point of view: the **most capable, most engaged users**, who use the product daily and at volume, know every shortcut it has, and are hitting the ceiling of what it lets them do. They stay longest, pay most and refer most, and they leave when the product stops growing with them. The standard is whether the user who knows the product best can work at the speed, scale and depth they're capable of. Every wall a power user hits that a beginner wouldn't notice is a finding.

`power` is an audit with a fixed set of lenses, a power-user filter on every finding, and three extra outputs: the scope statement, the capability inventory and the readiness profile. It uses the same findings file, IDs, approval and `fix` as every other command.

## 1. Lenses and categories
Run these lenses (minus any CONTEXT.md skips), and give every finding a `category`:

| Category (`category` value) | Lenses that feed it |
|---|---|
| Speed and keyboard efficiency (`speed-keyboard`) | keyboard |
| Bulk operations and scale (`bulk-scale`) | bulk (including acting on filtered sets, batch API) |
| Customization and configuration (`customization`) | customization, presets (saved views, macros, automation rules) |
| API and programmatic access (`api`) | api (including rate limits and key self-service) |
| Import, export and data portability (`import-export`) | import-export, recurring (scheduled export) |
| Notification and alert control (`notifications`) | notifications |
| Advanced search and filtering (`search-filtering`) | search |
| Collaboration at power user scale (`collaboration`) | team (delegation, team defaults), lifecycle (templates and blueprints), history (activity detail for coordination) |
| Performance at power user volume (`performance`) | scale |

The lens says what kind of gap it is; the category says where it sits in the power report. A pagination limit is lens `scale`, category `bulk-scale` or `performance` (pick the one the user feels: "I page through 40 screens" is bulk-scale; "the list takes 9 seconds" is performance).

## 2. Before auditing: the scope statement
Read CONTEXT.md (its **Power users** section, see `references/context.md`), the inventory and the finding keys. Then state, in the reply and at the top of `POWER.md`:

```
Audit scope:          <areas and lenses examined>
Power user profile:   <who the most capable user is: role, daily volume, what they do most, what they've learned>
Success criteria:     <what a power-user-complete version of this product looks like, in 2–4 lines>
Assumptions:          <anything inferred rather than confirmed>
Out of scope:         <beginner features, intentional simplifications, limits imposed by external APIs>
```

If CONTEXT.md doesn't describe power users and the code doesn't make it obvious, ask once: who is the heaviest user, and what do they do all day? Or proceed with the profile marked as an assumption.

## 3. The capability inventory (before any findings)
For every feature area, assess and record:

```
### <Feature area>
Feature area:                   <what the product does here>
Current power user capability:  <what a power user can do now>
Power user ceiling:             <where the product stops letting them go further>
Workaround available:           yes, <description> / no
Workaround cost:                negligible / annoying / significant / deal-breaking
API exposure:                   yes, complete / yes, partial / no
Bulk capability:                yes / partial / no
Automation capability:          yes / partial / no
Keyboard accessibility:         full / partial / none
Power user gap rating:          high / medium / low / none
```

Fan-out agents return this block for their areas along with their findings JSON. Add to the subagent brief (`references/audit.md` §3): the power user profile, the categories table above, this template, and the checklist in §4.

## 4. The finding checklist
On top of the normal rules, every power finding must pass all five checks. Drop a finding that fails any of them:
- [ ] It affects high-capability, high-frequency users **more** than average users. Limitations that hit everyone equally belong in a normal audit, not here, and so do beginner-facing ones (a simplified onboarding flow isn't a power user problem).
- [ ] The gap is directly observable in the code or product structure (otherwise it is `verified: false`, see SKILL.md).
- [ ] The power user impact is concrete: how often it happens, how much time it costs, and how capable the workaround is.
- [ ] A reasonable implementation path exists (`change_type`).
- [ ] The root cause is identified (`root_cause`).

When one root cause explains many gaps (no keyboard shortcuts anywhere; no API for any entity), file **one** finding with `instances` listing each place, not one per place.

Findings from other lenses (undo, exceptions, mobile, self-serve, adjacent) belong in a power audit when they pass the checklist: an undo gap that bites at volume, an admin-only step a heavy user hits daily. Give them the category of what the power user is trying to do: an undo or exception gap in bulk work is `bulk-scale`, one in import is `import-export`, a self-serve gap in settings is `customization`, a mobile gap in daily triage is `speed-keyboard`. Reuse their existing keys.

**Merge** with `--filtered` (`references/audit.md` §5): a power audit leaves out findings that don't affect power users more than others, so the merge mustn't mark them "not re-found". Re-found findings keep their text and gain the power category.

## 5. The readiness profile
After the findings are merged, write the profile:

```
Overall power user readiness:        not ready / basic / capable / strong / excellent
Keyboard efficiency:                 none / minimal / partial / comprehensive
Bulk operation coverage:             none / minimal / partial / comprehensive
API completeness:                    none / partial / adequate / complete
Import/export capability:            none / basic / adequate / complete
Customization depth:                 none / minimal / moderate / extensive
Search and filter power:             basic / moderate / advanced / professional
Performance at scale:                degrades / adequate / strong
Most critical power user gap:        <the single limitation most likely to send a power user to a competitor, with its ID>
Most common power user workaround:   <what power users are probably doing to compensate, e.g. spreadsheets, browser bookmarks, scripts against the API>
Estimated power user churn risk:     low / medium / high, with a one-line rationale grounded in the findings
Quick wins identified:               <count, from findings.py status>
```

Each rating follows from the inventory and the findings. Say in a line what it rests on. Churn risk is an expert judgment, not a measurement; say so once, and never invent usage or churn numbers.

## 6. Write `loose-ends/POWER.md`
`power` writes this file itself (it isn't rendered by `findings.py`). It contains the date and commit, the scope statement, the readiness profile, the capability inventory, and a pointer to REPORT.md's "Power user findings by category" section for the findings. On a re-run, overwrite it, and add a line under the profile comparing it with the previous ratings ("Search: basic → moderate since 2026-11-02").

## 7. Deliver
In your reply, in this order:
1. The scope statement.
2. The readiness profile.
3. The capability inventory: a compact table, one row per area (area, ceiling, workaround cost, API, bulk, automation, keyboard, gap rating). The full blocks are in POWER.md.
4. Findings grouped by category in the order of §1. Within each category, order by power user impact: what's most likely to send a power user to a workaround or a competitor comes first. One line each: `LE-031 · Title (severity · effort · change type)`.
5. The complete draft issues for new and reopened findings (for large runs, Blocker and High only, and say the rest are in REPORT.md).
6. The summary count by severity and quick wins, then the approval prompt, then stop.
