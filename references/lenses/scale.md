# Lens: scale (works at demo size vs. works at power-user volume)

**The question:** does the product keep working for the users with the most data and the most activity? Or do lists, searches, exports, reports and bulk actions slow down, time out or break as an account grows?

This is a completeness lens, not a profiling exercise. Report only what the code shows will fail or degrade at volumes CONTEXT.md says real users reach. Don't guess at milliseconds.

## Probes
1. **Lists:** server-side pagination, or the whole collection loaded? Is the page size fixed and small (10–25) with no way to raise it? Is there virtualization for long client-side lists?
2. **Queries:** N+1 patterns on list pages (associations loaded per row), missing indexes on the columns lists filter and sort by, `COUNT(*)` on huge tables on every page load, `OFFSET` pagination deep into large tables.
3. **Long operations:** are exports, imports, reports, bulk actions and recalculations done in the request, or as background jobs? If they're jobs: progress shown, the user notified on completion, resumable or retryable, partial results kept?
4. **Limits:** hard caps (max export rows, max attachments, max items per project) that a heavy user hits, and whether hitting them is explained or silent (silent truncation is a Bug).
5. **API rate limits:** the numbers, per-key or per-IP, documented, with burst allowance, higher tiers or a way to request more. Do the limits block legitimate integrations (see api)?
6. **Front-end weight:** dashboards that compute aggregates in the browser from full datasets; charts plotting every point.

## Signals
- Pagination: `paginate`, `page_size`, `per_page`, `limit`, `kaminari`, `pagy`, `will_paginate`, DRF `PAGE_SIZE`, cursor pagination; `.all` or `findMany()` with no `take` in list endpoints.
- Virtualization: `react-window`, `react-virtualized`, `@tanstack/react-virtual`, `virtual-scroller`, AG Grid row virtualization.
- N+1 guards: `includes`/`preload` (Rails), `select_related`/`prefetch_related` (Django), `with()` (Laravel), `bullet` gem, Prisma `include`.
- Jobs: see recurring; `perform_later`, `delay`, `apply_async`, `dispatch(`, `queue`. In-request `send_data` of large CSVs is a gap signal.
- Limits: `MAX_`, `limit:`, `rate_limit`, `rack-attack`, `throttle`, `express-rate-limit`, `django-ratelimit`.

```bash
grep -rniE "paginate|page_size|per_page|PAGE_SIZE|pagy|kaminari|react-window|react-virtual|virtual|includes\(|preload|select_related|prefetch_related|with\(|perform_later|apply_async|dispatch\(|send_data|MAX_|rate.?limit|rack.?attack|throttle" --include=* <src dirs> | head -100
```

## Typical gaps
- A list endpoint loads every record; fine for most accounts, breaks for the largest.
- Page size fixed at 20 with no option, so heavy users page through dozens of screens.
- Long client-side lists rendered without virtualization.
- Export or report built in the request and timing out for large accounts, with no async path.
- Bulk actions loop synchronously (also bulk).
- Silent caps: export truncated at N rows, search capped at N results, with no notice.
- Rate limits sized for casual use, undocumented, with no way to request more.

## Don't flag
- Theoretical scale far beyond any account in CONTEXT.md.
- Micro-optimizations. This lens is about operations that fail or become unusable, not about being faster.

## Severity hints
High when an operation users depend on fails (timeouts, crashes, silent truncation) at volumes real accounts reach. Blocker if it loses data or corrupts it (a partial import with no record of what was done). Medium when it's slow but completes, or has a workaround (smaller date ranges). Low for page-size options and virtualization on mid-size lists.
