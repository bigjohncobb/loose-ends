# Lens: presets (individual action vs. saved workflow)

**The question:** the user performs a sequence of steps repeatedly. Can they save that sequence as a template, preset or automation rule?

Different from recurring (which is time-triggered repetition of one action) and lifecycle templates (which are a starting copy of one record). Presets are about **saving the user's own configuration or sequence** so the next time is one click, and about **rules** that act on events.

## Probes (per workflow)
1. **Saved views:** filters, sorts, columns and groupings the user sets up again on every visit. Can they save, name and share views?
2. **Form presets:** forms filled with the same values repeatedly (the same assignee, category, terms). Are there defaults, "remember last", or named presets?
3. **Multi-step sequences:** does the user repeat the same chain (create a project, add these 6 tasks, assign them, set these dates)? Can it be saved as a playbook or checklist template?
4. **Rules / automations:** "when X happens, do Y" (when a ticket is tagged urgent, assign it to on-call; when an invoice is overdue 7 days, send a reminder). Is there a rules engine, and can users edit it without a developer?
5. **Canned content:** saved replies, snippets, message templates, signatures.
6. **Keyboard and quick actions** for power users who do the same thing hundreds of times (a lesser form of preset; Low).

## Signals it exists
- `saved_view`, `saved_filter`, `saved_search`, `view_preferences`, `presets`, `defaults`, `last_used`, `playbook`, `checklist_template`, `macro`, `automation`, `rule`, `trigger`, `condition`, `action`, `workflow`, `canned_response`, `snippet`, `message_template`.
- Query state in URLs (`?status=open&owner=me`) with no persistence. That's a partial signal: views can be bookmarked but not saved.

```bash
grep -rniE "saved_?(view|filter|search)|preset|default|last_used|playbook|checklist|macro|automation|rule|trigger|condition|canned|snippet|message_template|hotkey|shortcut" --include=* <src dirs> | head -100
```

## Typical gaps
- Complex filters reset on every visit, and saved views aren't supported (or are personal only, not shareable).
- The same form fields are retyped many times a day, with no defaults or presets.
- Teams follow a standard multi-step setup but have to rebuild it every time (no playbook or checklist template).
- Notifications and routing are hard-coded in the code; users can't define their own simple rules.
- Canned replies exist per user but can't be shared with the team.

## Don't flag
- Presets for actions done a few times a year.
- A full workflow automation engine in a simple product; suggest the smallest step (saved views, defaults) instead.

## Severity hints
Usually Medium or Low: there's a workaround by definition (do it by hand again). High when CONTEXT.md volume shows the main role repeating a long sequence many times a day, or when routing rules are needed for correctness (urgent items missed because assignment is manual).
