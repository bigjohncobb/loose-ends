# Lens: customization (one-size layout vs. a fitted workspace)

**The question:** can a user (or a team lead) shape the product around how they actually work: the columns they see, the view they land on, the fields their data needs, and the defaults their team shares?

Overlaps: saved filters and views are presets; saved search queries are search; dashboards built from reports are here. Pick the lens the user would name.

## Probes
1. **Table columns:** show or hide, reorder, resize, choose sort; is that remembered per user?
2. **Default views:** can a user set the view a list opens in (filter, sort, columns, grouping) as their personal default?
3. **Home and dashboard:** a fixed home page, or can users choose, arrange and configure widgets? Are there per-role defaults?
4. **Density and display:** compact or comfortable rows, page size (also scale), time zone and date format, language.
5. **Custom fields:** can users or admins add fields, tags or metadata to the main entities, and then filter, sort, export and use them via the API? Half-built custom fields (stored but unusable in filters or exports) are a finding.
6. **Team-level configuration:** team or workspace defaults for settings, notification preferences and views, inherited by members, with role-based defaults. Or must each member configure themselves?
7. **Terminology and workflow:** can statuses, stages and labels be renamed or added per workspace (also self-serve when it's admin- or deploy-only)?

## Signals it exists
- Preferences storage: `user_preferences`, `settings` JSON columns, `view_preferences`, `column_visibility`, `columnOrder` (TanStack Table), AG Grid `columnState`, localStorage keys for table state.
- Dashboards: `dashboard`, `widgets`, `react-grid-layout`, `gridstack`, `layout` JSON.
- Custom fields: `custom_fields`, `custom_field_values`, EAV tables, `jsonb` `properties`/`metadata` columns, `acts_as_taggable`, `tags`.
- Team defaults: `workspace_settings`, `team_settings`, `organization_settings`, `defaults`, settings inheritance code.

```bash
grep -rniE "preference|settings|columnVisibility|columnOrder|columnState|dashboard|widget|grid-layout|gridstack|custom_field|metadata|properties|taggable|tags|workspace_setting|team_setting|default" --include=* <src dirs> | head -100
```

## Typical gaps
- Fixed table columns. Users can't hide the irrelevant ones or add the ones they need.
- Column and sort choices aren't remembered between sessions.
- A fixed dashboard that's the same for every role.
- No custom fields, so users encode data in titles or notes ("[VIP] Acme") and can't filter on it.
- Custom fields that exist but can't be filtered, exported or reached through the API.
- Settings are per user only; a team lead configures each member by hand.

## Don't flag
- Customization in a product deliberately opinionated (CONTEXT.md non-goal: "one workflow for everyone").
- Dashboard configuration where there's no dashboard and no reporting need.

## Severity hints
High when users encode structured data in free text because there are no custom fields, and reporting depends on it. Medium for column and view persistence, dashboard and team defaults. Low for density and display options.
