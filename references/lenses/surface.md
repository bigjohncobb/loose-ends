# Lens: surface (what the system knows vs. what the user can see)

**The question:** is there data, a state, an action, a configuration or feedback that exists in the backend (the database, the API, background jobs, logs, configuration) and that a user would want to know, act on or configure, but that appears nowhere in the UI that user can reach?

This lens works **backend first**: start from the schema, jobs, config and logs, and look for the read path to the user. The other lenses start from the user's workflow. When a gap fits a more specific lens (stored history with no viewer is also `history`), check `findings.py keys` for that area across all lenses and reuse an existing key for the same gap rather than creating a second one.

**Only real data.** Every finding names a specific column, response attribute, job state, config value or log that exists. Never suggest surfacing something the system doesn't track or compute; that's a feature request for another lens, not a surfacing gap. Don't suggest surfacing data with no user value (internal IDs, cache keys, plumbing).

**Who sees it.** Judge "surfaced" for the **relevant user**. Data visible only in the admin console counts as unsurfaced for end users when end users need it, and as surfaced when only operators need it. Admin-only by design goes in CONTEXT.md as a non-goal; when it's unclear, set `root_cause: admin-only` and give the readings in `interpretations`.

## How to check whether something is surfaced
1. Find the field or state: the schema or migrations, the model, job classes, config files, logging calls.
2. Trace the read path: is it in a serializer, an API response, a GraphQL type, a view, a template or a component? `grep -rn "<field_name>"` across the front end and the views. Read-only use in backend logic doesn't count.
3. Check whether a front-end component actually renders it: a field in the API response that no component reads is still unsurfaced (`change_type: ui`). A field missing from the API too needs `api`. A value that must be derived first needs `computation`.
4. If you can't tell (e.g. the front end is in another repo, or the field is rendered dynamically), set `verified: false`.

## Categories (`category` values), probes and signals

### `fields`: data model fields with no UI representation
- Columns that are written (by forms, jobs, imports) but never rendered; fields maintained at write cost with no read for any user.
- Computed values (durations, percentages, derived statuses, scores, age) calculated in the backend and never shown.
- Metadata: `created_at`, `updated_at`, `created_by`, `updated_by`, `version`, `source`, `import_batch_id` that would explain provenance.
- Status, enum and flag columns that change how the app treats a record (`locked`, `priority`, `risk_level`, `is_flagged`) with no UI indication.
- `deleted_at`, `archived_at`, `suspended_at` populated with no indicator, no archived view, no count and no restore (also `lifecycle`).
- Signals: diff the columns in the schema against the attributes in serializers or templates. `attr_readonly`, model methods named `*_duration`, `*_percentage`, `*_score`, `compute_*`, `calculate_*`.

### `system-state`: system state and health
- User-triggered jobs (export, import, report, bulk action, email send, file processing) with no queued, running, done or failed state in the UI.
- Queue position or estimated wait the system could compute, shown only as "processing".
- Progress tracked in the backend (`processed_count`, `total`, `progress`, `percent`) not polled or streamed to the UI.
- Failed jobs that log an error and notify nobody (also `exceptions`).
- Quotas, rate limits, storage caps and tier limits enforced but not displayed, so the user meets them as a surprise error.
- Signals: job models (`export_jobs`, `imports`, `job_status`), `sidekiq-status`, `ActiveJob` status gems, Celery `AsyncResult`/`update_state`, BullMQ `job.progress`, `rescue`/`except` in jobs that only log; `quota`, `limit`, `usage`, `plan_limits`, `rack-attack`, `throttle`.

### `account`: user account and profile data
- Login history, sessions, devices, IPs stored by the auth system, with no "your sessions" view and no "sign out other sessions".
- The user's own activity log stored but not shown to them.
- The user's roles and permissions not shown to them (they discover them by trial and error).
- OAuth grants, API tokens and connected apps stored but not listed with a revoke action.
- Notification preference options in the DB that the settings UI doesn't expose.
- Signals: `sessions`, `login_activities` (authtrail), Devise `trackable` (`sign_in_count`, `last_sign_in_ip`), `django-axes`, `user_sessions`, `oauth_access_tokens`, `personal_access_tokens`, `authorized_applications`, `notification_preferences` columns vs. settings form fields.

### `configuration`: configuration and settings
- Settings in env vars, admin tables or feature flags that affect a user's experience, with no visibility of what applies to them.
- System-chosen defaults the user never saw and can't review (time zone, currency, week start, retention, privacy).
- Feature flags enabling capabilities per user or segment, with no explanation of why one user has a feature and another doesn't.
- Per-account limits and overrides (enterprise rate limits, custom retention, storage) stored but not shown to the account.
- Signals: `Flipper`, `LaunchDarkly`, `Unleash`, `GrowthBook`, `django-waffle`, `feature_flags` tables, `ENV[`/`os.environ` reads that branch user-facing behavior, `account_settings`, `plan_overrides`, `limits` columns, `default:` values in migrations for user-facing preferences.

### `relationships`: relationship and association data
- Foreign keys, join tables and polymorphic links that exist but can't be navigated in the UI.
- Child counts on parents (tasks per project, items per category, records per user) that are stored (`counter_cache`, `*_count`) or trivially countable but not shown.
- One-directional navigation: the child shows its parent, the parent doesn't list its children (or the reverse).
- Join-table attributes (`added_by`, `added_at`, `role` on a membership) stored but never shown.
- Signals: `belongs_to`/`has_many`/`ForeignKey`/`ManyToManyField`/`@relation` vs. links and lists in views; `counter_cache`, `*_count` columns; `through:` models with extra columns.

### `errors`: error and validation state
- Validation errors stored on records (`errors`, `validation_errors`, `failure_reason`, `last_error`) after imports, bulk processing or background updates, never shown.
- Import, sync and webhook failures logged in detail with no user-facing error report, count or per-row list.
- Soft failures and warnings (duplicate allowed, value truncated, fallback used) handled silently, so the system decides for the user without saying so.
- Signals: `import_errors`, `row_errors`, `failed_rows`, `sync_errors`, `webhook_deliveries` with `response_code`, `logger.warn` in import or sync code, `truncate(`, `rescue … next`.

### `audit-trail`: history and audit trail
- Audit and version tables populated on every write with no viewer (also `history`; reuse the key if `history` already filed it).
- Previous values stored (`previous_status`, `*_was` persisted, versions) but never shown as a before and after.
- Deletion logs, trash tables or soft-delete timestamps with no review or restore UI.
- Signals: `paper_trail` `versions`, `audits`, `django-simple-history` `history`, `activity_log`, `deleted_records`, `trash`.

### `communication`: notifications and communication state
- Email delivery status (delivered, bounced, opened) received from the provider by webhook or stored, never shown (e.g. whether an invitation reached the invitee).
- Notification records with no history view; dismissed notifications unrecoverable (also `notifications`).
- Preferences the system infers (auto-unsubscribe after bounces, engagement-based throttling) stored without telling the user or letting them correct it.
- Signals: Postmark, SendGrid, Mailgun, SES or Resend webhooks; `email_events`, `deliveries`, `bounced_at`, `opened_at`; `notifications` table with `read_at`; `suppression_list`, `unsubscribed_at`.

### `usage`: performance and usage data
- Usage the system collects for billing, analytics or capacity (API calls, storage, records, seats, actions) not shown to the user it describes.
- Durations and performance of the user's own operations (import took 4 minutes; last run took 2) logged, not shown where they'd help.
- With usage-based pricing: a consumption breakdown by feature, operation or period exists in billing data but not in the UI.
- Signals: `usage_records`, `metering`, `api_requests` logs, `storage_bytes`, Stripe metered usage (`usage_record`), `ahoy`, `analytics_events`, `duration_ms`, `started_at`/`finished_at` on job records.

## Don't flag
- Internal and operational data with no user meaning (cache state, internal IDs, retry counters).
- Data that should stay admin-only (security internals, other users' data, fraud signals); suggest a user-facing summary only when it helps the user and leaks nothing.
- Things the system doesn't track. That's a different finding, under a different lens, or none.

## Severity hints
High when the user makes decisions or loses money or work without information the system already has: silent job failures, invisible import errors, quotas met by surprise, unknown sessions on their account (security: consider Blocker if users can't see or end active sessions after a credential leak). Medium for unsurfaced status that changes behavior, missing progress on long jobs, unseen per-account limits, delivery status. Low for metadata, counts and provenance polish. UI-only changes surfacing High or Medium data are quick wins: rate their effort honestly (often S).
