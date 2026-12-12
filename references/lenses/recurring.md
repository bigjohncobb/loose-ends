# Lens: recurring (one-time vs. recurring)

**The question:** the user can do it once. Can they schedule it, automate it, or set it to repeat on a cadence without coming back to do it by hand each time?

## Probes (per entity and action)
1. Which actions are naturally periodic? Look for sending (reports, invoices, reminders, digests), creating (recurring tasks, invoices, orders), checking (reviews, renewals), exporting (weekly report) and syncing.
2. Can the action be **scheduled** for a future time (send later, publish at)?
3. Can it **repeat**: an interval, a cron-like rule, "every first Monday", an end date or count, skipping holidays?
4. Can users **see, pause, edit and cancel** the schedules they made? Is there a list of what's scheduled?
5. When a scheduled run fails, does anyone find out? Is there retry, and a run history?
6. Is time-zone handling explicit (user's zone vs. server UTC)?

## Signals it exists
- Job infrastructure: Sidekiq/ActiveJob/`perform_later`/`set(wait_until:)`, Celery `beat_schedule`/`apply_async(eta=)`, Laravel `schedule()`/`Kernel.php`, BullMQ `repeat`, `node-cron`, `agenda`, Quartz, `whenever`, `sidekiq-cron`, `django-celery-beat`, k8s CronJob, GitHub Actions `schedule`.
- Models: `recurrence`, `rrule`, `schedule`, `frequency`, `interval`, `cron`, `next_run_at`, `scheduled_at`, `repeat_*`, `ice_cube`, `rrule.js`, `dateutil.rrule`.
- The UI: "Schedule", "Send later", "Repeat", "Every", frequency dropdowns.

```bash
grep -rniE "rrule|recurr|schedul|cron|next_run|run_at|send_at|publish_at|frequency|interval|beat_schedule|perform_later|wait_until|repeat" --include=* <src dirs> | head -80
```

Distinguish **system** schedules (a nightly cleanup the developers wrote) from **user-defined** schedules. Only the second kind satisfies this lens.

## Typical gaps
- A report can be exported on demand, but not emailed weekly.
- An invoice or order can be created, but there's no recurring template for subscription-like customers.
- "Send later" exists, but there's no repeat.
- Schedules are created but there's no screen to list, pause or cancel them.
- Scheduled runs fail silently, with no notification or run log.
- Times are stored in UTC with no zone, so "9am" drifts by an hour twice a year.

## Don't flag
- Actions that are inherently one-off (onboarding, account deletion, a single sale) unless the domain makes them periodic.
- Automation users reasonably do in their calendar or another tool, unless the product's job is that automation.

## Severity hints
High when the domain is periodic by nature (billing, payroll, compliance reports, reminders) and users must remember to come back every cycle. Medium when there's a partial schedule (send later, no repeat) or schedules can't be managed. Low for convenience schedules. A recurring run that can double-charge or double-send with no guard is a Bug and can be Blocker.
