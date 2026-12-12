# Lens: self-serve (self-serve vs. admin dependency)

**The question:** the user can do most things themselves. Are there common tasks that needlessly require an admin (or support, or a developer), creating a bottleneck for legitimate everyday use?

Read CONTEXT.md's "who administers it, and why" first. Admin-only by policy is a non-goal, not a gap.

## Probes
1. List every action gated by an admin check (`admin?`, `is_staff`, `role == 'admin'`, `authorize :manage`, an admin namespace, the admin panel). For each one, would an ordinary user plausibly need it weekly or more?
2. **Account basics:** change email or password, enable 2FA, manage notifications, update billing details, download invoices, close the account. Can users do these themselves?
3. **Team basics** (if team is in scope): invite a colleague, change a member's role within their own team, remove someone who left.
4. **Configuration:** custom fields, statuses, categories, tags, templates, email settings. Are these locked behind an admin or a developer (hard-coded enums, seed files, env vars)?
5. **Support-only operations:** what does the help center tell users to "contact support" for? Each is a candidate: a data correction, a restore, an export, an ownership change, unlocking.
6. **Developer-only operations:** rake, manage.py or artisan tasks and SQL snippets in the docs or runbooks for routine requests. These are hidden admin dependencies.

## Signals it exists / signals of dependency
- Admin gates: `admin?`, `is_admin`, `is_staff`, `is_superuser`, `role: admin`, `before_action :require_admin`, `@admin_required`, `Gate::define('admin'`, `/admin/` routes, `ActiveAdmin`, Django admin `register`.
- Hard-coded configuration: `enum status: [...]` that users would want to edit, constants for categories, settings in `config/` or env vars.
- Runbooks: `docs/runbook*`, `lib/tasks/*.rake`, `management/commands/`, `app/Console/Commands/`, `scripts/`. Look for tasks that act on one customer's data.
- Help content: "contact support", "ask your administrator", "email us".

```bash
grep -rniE "admin\?|is_admin|is_staff|superuser|require_admin|admin_required|role.*admin|contact (us|support)|ask your admin" --include=* <src dirs> <docs dirs> | head -100
ls lib/tasks app/Console/Commands */management/commands scripts docs 2>/dev/null
```

## Typical gaps
- Only admins can invite users, so team leads wait on IT for every new hire.
- Statuses and categories are hard-coded enums; changing them needs a deploy.
- Restoring a deleted record or correcting a locked one needs a support ticket and a console command.
- Users can't download their own invoices or update their card.
- An API key or webhook can only be set up by an admin.
- A rake or management task exists to do X for one customer, which is a sure sign customers ask for X.

## Don't flag
- Controls that exist for security, compliance or billing policy (CONTEXT.md). If the policy is real but the *request flow* is missing ("request access", "ask admin to approve" in-app), suggest that instead.
- Genuinely rare operations (a domain change, an SSO setup) in small organizations.

## Severity hints
High when a weekly or daily task for the main role waits on an admin, support or a deploy. Medium when it's monthly or there's an in-app request flow. Low when it's rare. Developer-console fixes for routine customer requests are at least Medium: they cost engineering time too, and the issue should say so.
