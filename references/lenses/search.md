# Lens: search (simple lookup vs. precise retrieval)

**The question:** can a user who knows exactly what they're looking for find it from anywhere, express a precise query, and come back to the same result set without rebuilding it?

## Probes
1. **Global search:** a search box reachable from every screen (or by a shortcut) that searches **all** entity types at once and groups the results by type. Or is search a per-entity page?
2. **Instant:** results as you type, or a submit and a page load?
3. **Query power:** field-specific search (`status:open owner:me`), AND/OR/NOT, quoted phrases, date ranges, numeric comparisons, has or missing a field. Fuzzy matching and typo tolerance?
4. **Filters:** which fields can lists be filtered by? Can filters be combined, and does "any of" or "none of" exist? Can users filter on custom fields and related records?
5. **Persistence:** does filter and sort state survive leaving the page and coming back? Is it in the URL (shareable, bookmarkable)? Are there saved searches, search history, or pinned queries? Overlaps with presets: saved *views* belong there; saved *queries* belong here. Pick one, don't file both.
6. **Acting on results:** can the filtered set be the target of a bulk action or an export? Report it under bulk or import-export, and mention it here only as context.
7. **Scale:** does search use an index (full-text search, a search engine), or `LIKE '%q%'` scans that will crawl on large accounts?

## Signals it exists
- Engines: Elasticsearch/OpenSearch, Meilisearch, Typesense, Algolia, `pg_search`, `tsvector`/`to_tsquery`, `searchkick`, `django-haystack`, Laravel Scout, SQLite FTS5.
- Query parsing: `search_query`, `parse_query`, `field:value` parsing, `ransack` (Rails), `django-filter`, query-builder UIs.
- Persistence: `useSearchParams`, `URLSearchParams`, `query-string`, `saved_searches`, `search_history`, `filters` stored in localStorage or user preferences.
- Gap signals: `ILIKE '%...%'`, `icontains`, `where("name LIKE ?")` on large tables; filter state in component state only (`useState`) and lost on navigation.

```bash
grep -rniE "elasticsearch|opensearch|meili|typesense|algolia|pg_search|tsvector|tsquery|searchkick|haystack|scout|fts5|ransack|django_filters|icontains|ilike|like \?|saved_search|search_history|useSearchParams|URLSearchParams" --include=* <src dirs> | head -100
```

## Typical gaps
- Search exists per list only; nothing searches across notes, records, files and messages at once.
- Keyword only: no field filters, no operators, no date ranges.
- Filters reset when the user opens a record and comes back.
- Filter state isn't in the URL, so a view can't be shared or bookmarked.
- No saved searches for queries that are run daily.
- `LIKE` scans that are fine at demo size and time out on large accounts (also scale).

## Don't flag
- A boolean query language in a product whose users run a few simple lookups. Filters may be enough.
- Searching entity types users never look for.

## Severity hints
High when filters reset on every navigation in a list the main role works through all day, or when there's no way to find records across types in a product with many of them. Medium for missing operators, saved searches or URL state. Low for fuzziness and polish. Search that fails or times out on large accounts: High, and report it under scale.
