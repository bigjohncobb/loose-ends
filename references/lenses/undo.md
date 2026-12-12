# Lens: undo (forward flow vs. reverse flow)

**The question:** the user can move forward through a workflow. Can they undo, revert, roll back or correct a mistake without data loss or an admin stepping in?

## Probes (per workflow)
1. Map the state machine: statuses, enums and transition methods (`submit`, `approve`, `send`, `publish`, `close`, `complete`, `ship`, `pay`). For each forward transition, is there a reverse one (reopen, unpublish, recall, unapprove, void, refund, revert to draft)?
2. **Immediate undo:** after a destructive or bulk action, is there an "Undo" toast, a trash, or a grace period?
3. **Correction:** can a submitted, sent or finalized record be corrected, by amending, issuing a correction (credit note, adjustment), or reverting to the previous version?
4. **Who can reverse?** If only an admin or a database edit can reverse it, that belongs under self-serve as well. Pick the lens the user would name.
5. **Side effects:** when reversed, are the side effects reversed or at least handled (emails sent, inventory decremented, payments captured, webhooks fired)?
6. Are irreversible actions clearly marked, and confirmed before they happen?

## Signals it exists
- State machines: AASM, `state_machines`, `statesman`, django-fsm, XState, `enum status`, `transition`, `event :`. Look for reverse events: `reopen`, `revert`, `rollback`, `undo`, `unpublish`, `recall`, `void`, `cancel`, `refund`, `reverse`, `restore`.
- UI: "Undo" toasts (`sonner`, `react-hot-toast` with action), a trash or bin view, "Revert to version".
- Versioning libraries that back a revert (`paper_trail` `reify`, `django-reversion` `revert`).

```bash
grep -rniE "aasm|state_machine|statesman|fsm|transition|event :|reopen|revert|rollback|undo|unpublish|recall|void|refund|revers|restore|confirm\(" --include=* <src dirs> | head -100
```

## Typical gaps
- "Submit", "Approve" or "Close" has no way back. A wrong click needs an admin or a support ticket.
- Sent or finalized documents can't be corrected or reissued (no credit note or amendment path).
- A bulk or destructive action with no undo and no confirmation.
- Reversing a status doesn't reverse the side effects (stock stays decremented, a notification claims it's done).
- A wrong value in a locked record can't be corrected, so users create a duplicate and the reports double-count.

## Don't flag
- Reversals that must not happen for legal or audit reasons (a posted ledger entry). There, the correction path (reversing entry, credit note) is the expectation; flag it only if that's missing.
- Actions with external effects that can't be reversed (an email that's already sent). Flag only missing confirmation or the missing follow-up ("send correction").

## Severity hints
Blocker when a common mis-click destroys data irrecoverably. High when a frequent forward transition has no reverse and needs admin or developer intervention. Medium when reversal exists but leaves side effects inconsistent, or a correction is possible only by a clumsy workaround. Low for missing undo toasts on easily redone actions.
