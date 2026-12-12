# Lens: import-export (import vs. export)

**The question:** data can be entered by hand. Can it be imported in bulk from common formats? Can it be exported for reporting, backup or use in other tools?

## Probes (per entity)
1. **Import:** can users load many records from CSV, XLSX, JSON or a format specific to the domain (vCard, iCal, OFX/QIF bank files, a competitor's export)?
2. Import quality: column mapping, a preview or dry-run, per-row validation errors, duplicate handling (skip, update or create), large files done as a background job, and undoing an import.
3. **Export:** can users get records out as CSV or XLSX (for spreadsheets), PDF (for sharing or printing) and JSON (for other tools)? Can they export the **filtered** result, the selection, or everything?
4. Export quality: does it include the fields users need (related data, custom fields, IDs for re-import)? Is it correct with commas, Unicode and time zones? Does a large export run in the background and arrive by email or link, rather than timing out?
5. **Round trip:** can an export be edited and re-imported to update records?
6. **Account-level export:** can a customer get all their data out (backup, leaving the product, GDPR portability)?

## Signals it exists
- `csv`, `CSV.generate`, `csv.writer`, `fputcsv`, `papaparse`, `xlsx`, `SheetJS`, `exceljs`, `openpyxl`, `roo`, `caxlsx`, `maatwebsite/excel`, `pandas.to_csv`, `send_data`, `Content-Disposition`, `import`, `upload`, `parse`, `mapping`, `Importer`, `Exporter`, `wicked_pdf`, `prawn`, `puppeteer pdf`, `weasyprint`, `dompdf`.

```bash
grep -rniE "csv|xlsx|excel|spreadsheet|import|export|download|send_data|content-disposition|papaparse|sheetjs|exceljs|openpyxl|fputcsv|to_csv|pdf" --include=* <src dirs> | head -100
```

Filter out dev-only seeds, fixtures and admin-only data scripts unless admins are users.

## Typical gaps
- Records can be created only one at a time; onboarding from an old system means retyping everything.
- An import exists but rejects the whole file on one bad row, with no row-level errors.
- An import has no duplicate handling, so re-running it creates copies; and there's no undo.
- Export dumps all records, ignoring the current filter.
- Export omits related data (line items, custom fields) or the IDs needed to re-import.
- Export runs synchronously and times out on large accounts.
- No account-wide data export, so customers can't back up or leave.
- A report screen shows numbers but can't be exported.

## Don't flag
- Import for entities that are never created in volume (account settings).
- PDF export where nobody shares or prints the record.
- Formats the user base doesn't use; take the cue from CONTEXT.md's users.

## Severity hints
High when the main entities can't be exported at all (users are locked in and reporting needs copy-paste) or onboarding needs re-keying of large volumes. High for an import that can silently corrupt or duplicate data with no undo (Blocker if it overwrites existing records destructively). Medium for exports missing the filter or fields, or a fragile import. Low for extra formats.
