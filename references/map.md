# `map`: the feature and entity inventory

The inventory is what the lenses run against. Its quality caps the audit's quality: a feature missing from the map gets no findings.

## 1. Find the entities and features
Work from the outside in, so you find what users actually touch:
1. **Routes and entry points:** the route file or router (`config/routes.rb`, `urls.py`, `routes/*.php`, Express/Nest controllers, Next.js `app/` or `pages/`, React Router config, GraphQL schema), the navigation and menu components, and CLI commands if users run them.
2. **Models and schema:** ORM models, migrations, the `schema.prisma` / `schema.rb` / SQL files. Each user-facing table is usually an entity.
3. **Actions per entity:** controller actions, mutations, service objects, form submissions and the buttons in the UI components. Record which actions exist: create, read/list, update, delete, plus domain verbs (send, approve, publish, assign, close…).
4. **Cross-cutting surfaces:** the background jobs and schedulers, mailers and notifications, the API namespace, webhooks, import and export code, search, permissions and policies, the audit or versioning library, and the admin panel (ActiveAdmin, Django admin, Filament, Retool…).
5. **Docs and help content:** they show what's promised. A help article for something the code doesn't support is itself a finding (exceptions lens, or the lens it belongs to). So is the reverse, a doc that sends users to a workaround for something the product now does (tracker Support). Note both in the inventory's Notes column.

Ignore internal-only plumbing that users never touch (health checks, migrations, dev tooling), unless CONTEXT.md says admins or internal staff are users.

## 2. Group into feature areas
Group the entities a user experiences as one job ("Billing" = invoices, payments, credit notes, tax rates). Areas are the unit of fan-out in an audit, so aim for 4–12 areas of similar size. Slug each area in lowercase kebab-case (`billing`, `team-management`). These slugs are the first part of every finding key, so **keep them stable across runs**: on a re-map, reuse the existing slugs from `inventory.md` and `findings.py keys`.

## 3. Write `loose-ends/inventory.md`

```markdown
# Inventory: <product> · mapped <YYYY-MM-DD> at <git short SHA if available>

## <Area name> (`area-slug`)
Users: <roles>  ·  Platforms: <web, mobile web, API…>

| Entity / feature | Entry points | Actions present | Notes |
|---|---|---|---|
| Invoice | `app/controllers/invoices_controller.rb`, `app/views/invoices/` , `GET/POST /api/v1/invoices` | create, list, show, edit, delete (single), send, mark paid | no batch routes; PDF via `InvoicePdf` |
```

**Actions present** is the heart of it. Write the actual verbs found, each with its form: `delete (single)`, `export (CSV, list page only)`, `status change (one at a time)`. The lenses read the gaps off this column.

Keep it factual: what exists, with paths. No findings in the inventory.

## 4. Freshness
An inventory is fresh when its SHA matches `git rev-parse --short HEAD`, or when no files under the app's source directories changed since its date (`git log --since`). If it's stale, re-map only the areas whose files changed and keep the rest.

## 5. Deliver (`map` run on its own)
In the reply, give the areas with their entity counts and one line each, then the path to `inventory.md`. Note anything that surprised you (a big feature with no UI, an API with no docs). End by suggesting `audit` or a lens.
