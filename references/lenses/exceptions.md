# Lens: exceptions (happy path vs. exception handling)

**The question:** the main flow works. What happens when the user needs to handle an edge case, an exception or a deviation from the standard flow?

This lens is about the **workflow** having a path for real-world deviations, not about input validation bugs. "The form crashes on an emoji" is a bug. "There is no way to record a partial payment" is a completeness gap.

## Probes (per workflow)
1. **Partial:** partial payment, partial shipment, partial approval, partial refund, partial completion. Does the model allow amounts or quantities below the whole?
2. **Split and combine:** split one item across several payers, dates or owners; combine several into one.
3. **Hold and skip:** pause a workflow, put a record on hold, skip a step with a reason, set an exception date (holiday, closure).
4. **Override:** a manual override of a computed value (price, tax, due date, score) with a reason recorded. Who can do it?
5. **Out of order:** can steps happen in a different order when reality demands it (pay before invoice, ship before approval with a flag)?
6. **External failure:** what happens when a payment fails, an email bounces, a sync errors or a third party times out? Does the user find out, and can they retry or fix it from the UI?
7. **Odd but legitimate data:** multiple currencies, time zones, names without a surname, international addresses, zero and negative amounts where the domain allows them (credits), very long lists.
8. **Promised but missing:** do the help docs, FAQ or onboarding describe handling a case the code doesn't support?

## Signals it exists
- Model fields: `partial`, `amount_paid` vs `amount_due`, `quantity_shipped`, `on_hold`, `paused`, `skipped`, `override`, `manual_*`, `reason`, `exception`, `currency`, `timezone`.
- Error handling that surfaces to users: `failed_at`, `last_error`, `retry`, `bounced`, `status: :failed`, error notifications, a "retry" button.
- Docs: help articles that mention edge cases. Grep the docs folder for "if you need to", "partial", "exception", "special case", "contact support".

```bash
grep -rniE "partial|amount_paid|on_hold|pause|skip|override|manual|reason|exception|failed_at|last_error|retry|bounce|currency|timezone|contact support" --include=* <src dirs> <docs dirs> | head -100
```

## Typical gaps
- Payment, shipment or approval is all-or-nothing in the model.
- No override of a computed value, so users fake the inputs to force the result.
- A background failure (sync, payment, email) is logged for developers but never shown to the user, who only learns of it when something is missing.
- No hold or pause status, so users invent tags or notes to track exceptions.
- The help docs say "contact support to…" for a routine deviation, which also overlaps with self-serve.
- A single currency or time zone assumed in the model where the users are international (from CONTEXT.md).

## Don't flag
- Exotic edge cases no user in CONTEXT.md would meet.
- Deviations the business deliberately forbids. Flag only missing *messaging* if users hit a wall with no explanation.

## Severity hints
High when common real-world deviations (partial payments in invoicing, failed payments in billing) have no path and force off-system tracking or corrupt data. High when failures are silent and lead to lost work or money. Medium when a clumsy workaround exists. Low for rare deviations.
