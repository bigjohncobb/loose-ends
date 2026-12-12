# Lens: lifecycle (creation vs. full lifecycle)

**The question:** the user can create the thing. Can they also duplicate it, make a template from it, archive, restore, merge, split, transfer ownership, or version it?

## Probes (per entity)
1. **Duplicate / clone:** "make another like this one". Is it there? Does it copy the children (line items, steps, attachments)?
2. **Template:** can a record become a reusable starting point, and can users start from a template?
3. **Archive vs. delete:** is there a way to get records out of the way without destroying them? Are archived records still searchable and reportable?
4. **Restore:** can deleted or archived records come back? Who can do it, and for how long?
5. **Merge:** duplicates happen (contacts, companies, tags, accounts). Can two records be merged, keeping the history and references?
6. **Split:** can one record become two (an order into shipments, a task into subtasks, a contact into two people)?
7. **Transfer:** can ownership move between users, teams, projects or workspaces?
8. **Version:** for documents, configs, templates, price lists and contracts, can users see and return to earlier versions?
9. **End of life:** close, complete, expire, retention. Is there a defined final state, and does it do something sensible?

## Signals it exists
- `duplicate`, `clone`, `copy`, `dup`, `deep_clone`, `amoeba`, `template`, `from_template`, `archive`, `archived_at`, `discarded_at` (discard gem), `deleted_at` (paranoia / acts_as_paranoid / Laravel SoftDeletes / django-safedelete / Prisma middleware), `restore`, `undelete`, `merge`, `split`, `transfer`, `move_to`, `version`, `paper_trail`, `django-reversion`, `audited`, `revision`.

```bash
grep -rniE "duplicat|clone|copy|deep_clone|template|archiv|discard|deleted_at|soft.?delet|restore|undelet|merge|split|transfer|move_to|version|paper_trail|reversion|revision" --include=* <src dirs> | head -100
```

## Typical gaps
- Hard delete only, with no archive or restore, on records users invest real work in.
- Soft delete exists in the model (`deleted_at`), but there's no UI to view the trash or restore.
- No duplicate on complex records (a multi-step form, a campaign, a project), so users rebuild them by hand.
- Duplicate copies the parent but not its children.
- Duplicate records pile up (contacts, customers) with no merge, so reports double-count.
- No ownership transfer between projects or workspaces.
- Templates exist but can't be created from an existing record, or can't be edited after creation.

## Don't flag
- Duplicate on trivially simple records (a tag, a single-field setting).
- Merge for entities where duplicates can't occur (unique constraints with natural keys).
- Versioning on ephemeral records.

## Severity hints
Blocker when hard delete destroys records users can't recreate, with no confirmation or backup path, or when a cascade deletes children unexpectedly. High when there's no restore for records that are deleted often by mistake, or duplicates break reporting with no merge. Medium for missing duplicate or template on complex records (a rebuild workaround exists). Low for transfer and versioning nice-to-haves.
