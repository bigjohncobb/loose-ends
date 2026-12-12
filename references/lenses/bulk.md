# Lens: bulk (singular vs. bulk)

**The question:** the feature works on one record. Does it also work on many?

## Probes (per entity)
1. Which single-record actions exist (inventory "Actions present")? For each one, is there a way to apply it to many: select and act, act on all filtered results, or an API batch call?
2. Can users **create** many at once (multi-row form, paste a list, import)? Import counts here only as a create path; its depth belongs to import-export.
3. Batch **edit**: set one field (owner, status, tag, due date, category) across a selection?
4. Batch **delete / archive**, batch **status change** (close, approve, publish), batch **assign**, batch **export** of a selection?
5. Does the list view support selection at all: row checkboxes, select all on the page, **select all matching the filter** (beyond the page)?
6. For bulk actions that exist: are they the full set, or only delete? Do they respect per-record permissions? Do they report partial failures? Do large selections run as background jobs?

## Signals it exists
- Routes or handlers named `bulk_*`, `batch*`, `mass_*`, `*_many`, `update_all`, `destroy_all`, `ids[]`, `ids:` params, `where(id: params[:ids])`, `in_bulk`, `bulk_create`, `bulk_update`, `createMany`, `updateMany`, `deleteMany`, `whereIn('id'`.
- The UI: `checkbox` in table rows, `selectedIds`, `selectedRows`, `rowSelection` (TanStack Table / AG Grid / MUI DataGrid `checkboxSelection`), a "bulk actions" toolbar, `onSelectionChange`.
- Admin frameworks: Django admin `actions = [...]`, ActiveAdmin `batch_action`, Filament `BulkAction`, Rails Administrate. These give admins bulk, not end users: check who the user is.
- The API: batch endpoints, GraphQL list mutations, JSON:API bulk extension.

```bash
grep -rniE "bulk|batch|mass_|_many\b|update_all|destroy_all|in_bulk|createMany|updateMany|deleteMany|selectedIds|rowSelection|checkboxSelection|batch_action|BulkAction" --include=* <src dirs> | head -80
```

## Typical gaps
- Bulk delete exists, but there's no bulk status change or assign, which is the more common daily need.
- Select-all selects only the visible page; nothing applies "all N matching this filter".
- Bulk actions exist only in the admin panel, but the everyday role needs them.
- The bulk action loops synchronously in the request: it times out on large sets, with no progress and no partial-failure report.
- There's a batch API endpoint but no UI, or the reverse.
- A bulk action skips records the user can't act on, without saying so.

## Don't flag
- Entities users handle a few at a time by nature (account settings, a single company profile).
- Destructive bulk actions deliberately withheld (CONTEXT.md non-goal), but suggest a safer alternative only if a real need exists.
- When filter-then-export plus re-import is the product's documented bulk-edit path and CONTEXT.md accepts it.

## Severity hints
High when the main role handles dozens of these per day and every action is one at a time. Medium when bulk exists but is partial, or a tedious workaround exists (API scripting, import overwrite). Low for rare batch needs. Blocker only when a bulk path risks data loss: a bulk delete with no confirmation or restore, or one that bypasses permissions.
