# `serendipity`: the serendipity audit

The point of view: where the product is **too predictable**. Users only see what they already know, find what they searched for, and get what the algorithm decided. Each such place is examined as a concrete opportunity for unexpected, valuable discovery: the thing libraries, record stores, good bookshops and museums build into their design, and most software doesn't.

`serendipity` is an **opt-in** audit with one lens (`references/lenses/serendipity.md`: read it in full, especially "When serendipity is wrong" and the ethics guard), a discovery surface inventory, and the scope statement. Its findings are opportunities and use the same findings file, IDs, approval and `fix` as everything else. A regular `audit` never runs it, and its findings are never marked "not re-found" by one.

## 1. Applicability first
Before the inventory, decide in two or three lines whether the product has anything to discover: content, items, records with rich connections, or other users. Use the inventory, CONTEXT.md and the README.
- **Clearly a discovery product** (catalog, library, marketplace, community, content, learning, knowledge base): run the full audit.
- **Mixed** (a work tool with a content side, a knowledge base, a template gallery): audit those surfaces only, and say which surfaces you left out and why.
- **Focus tool** (accounting, ops, admin, developer tooling): say so. Give the inventory and at most a couple of findings for transitional moments (empty states, post-action) where a quiet suggestion is clearly useful, or none. Don't manufacture opportunities. Offer to stop there.

## 2. Before auditing: the scope statement
State in the reply and at the top of `SERENDIPITY.md`:

```
Audit scope:       <surfaces and areas examined, and the applicability verdict from §1>
Success criteria:  <what a complete serendipity audit of this product looks like>
Assumptions:       <anything inferred rather than confirmed, e.g. how recommendations rank when the code calls an external service>
Out of scope:      <high-intent and transactional flows, safety-critical surfaces, other adjacent concerns excluded>
```

## 3. The discovery surface inventory (before any suggestions)
Walk the code for every surface where users meet content, other users, items, results or information: feeds, lists, search results, home and dashboards, detail pages, empty states, success screens, notifications and emails, sidebars. For each one, record:

```
### <Surface>
Surface:                     <name and description> · <path:line>
Content type:                <what the user encounters here>
Current selection logic:     recency / popularity / relevance / manual / algorithmic / random
User intent at this moment:  high-intent search / browsing / passive / transitional
Repeat exposure risk:        yes / no (can the user see the same things repeatedly?)
Cross-domain potential:      <could this surface connect users to things outside their current context?>
Serendipity present:         yes / no / partial
Serendipity opportunity:     high / medium / low / none, with a brief rationale
```

The selection logic must come from the code (the query's `ORDER BY`, the ranking function, the recommender call). If it's computed by an external service you can't see, say so and mark the inventory line unverified.

With fan-out, give each agent the lens file, this template and the checklist in §4. Small products: do it yourself.

## 4. The suggestion checklist
Every finding must pass all five checks. Drop any that fail:
- [ ] It's grounded in an observed product feature, data model or user flow (cite it).
- [ ] Serendipity produces a clearly better outcome here than pure relevance or recency.
- [ ] The benefit to the user is concrete (unexpected discovery, not unwanted noise), and the surface isn't one where focus is right.
- [ ] Implementation complexity is honestly assessed (`effort`, and `change_type`: `ui` when the data and query exist, `computation` for new ranking, similarity or aggregation, `architecture` for a recommender or event pipeline).
- [ ] Priority reflects actual user value, not novelty.

Also: when the product may already do it (a related-items service you can't see, an experiment behind a flag), say so and set `verified: false`. When focus may be a deliberate design choice, give that reading in `interpretations`. File one core gap with `instances`, not each variation. Every finding gets `lens: serendipity` and a `category` (dimension). Its acceptance criteria include the ethics guard items that apply (dismissible, labeled, aggregate-only, opt-in).

**Merge** with `--lenses serendipity` (`references/audit.md` §5).

## 5. Write `loose-ends/SERENDIPITY.md`
`serendipity` writes this file itself: the date and commit, the applicability verdict, the scope statement, a three-line summary (surfaces inventoried; how many with serendipity present, partial or none; the single biggest opportunity with its ID), and the full inventory, with a pointer to REPORT.md's "Serendipity opportunities by dimension" section. On a re-run, overwrite it and add one line comparing it with the previous summary.

## 6. Deliver
In your reply, in this order:
1. The applicability verdict and the scope statement.
2. The discovery surface inventory as a compact table (surface, content, selection logic, intent, repeat risk, serendipity present, opportunity). The full blocks are in SERENDIPITY.md.
3. Suggestions grouped by dimension, in this order: discovery architecture, contextual and transitional, personalization without the filter bubble, social and ambient, content and item, interface and interaction, measurement and infrastructure. Within each one, order by user value. One line each: `LE-061 · Title (priority · effort · change type)`.
4. The complete draft issues for new and reopened findings.
5. The count by priority, then the approval prompt, then stop.
