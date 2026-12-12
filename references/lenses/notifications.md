# Lens: notifications (blunt alerts vs. controlled awareness)

**The question:** can a user get exactly the notifications they need (the events they care about, through the channel they want, at the rate they can handle) and set their own alerts for conditions that matter to them?

## Probes
1. **Inventory:** list every notification the product sends (mailers, in-app notifications, push, SMS, Slack/Teams) and the event that triggers each one.
2. **Granularity:** can users choose per event type, per channel (email vs. in-app vs. push), and per relationship (records I own, I'm assigned, I'm mentioned in, I follow)? Or is it one on/off switch, or not configurable at all?
3. **Follow and unfollow:** can users watch a record they don't own, or mute a noisy one?
4. **Custom alerts:** can users create a condition-based alert: a record enters a state, a metric crosses a threshold, a deadline is near, a saved search gets a new match?
5. **Volume control:** digests (hourly or daily), quiet hours or do-not-disturb, batching repeated events ("12 comments on X"), priority levels.
6. **The in-app inbox:** is there a notification center with read and unread, mark all read, and links to the source? Can the user get back to a notification they dismissed?
7. **Team level:** can a lead set defaults for their team (also customization)?

## Signals it exists
- Frameworks: Rails `ActionMailer` + `noticed` gem, Laravel Notifications (`via()` channels), Django `django-notifications`, Novu, Knock, Courier, OneSignal, Firebase Cloud Messaging, `web-push`.
- Preference models: `notification_settings`, `notification_preferences`, `email_preferences`, `subscriptions`, `watchers`, `followers`, `mute`, `digest`, `quiet_hours`, `frequency`.
- Alert rules: `alerts`, `thresholds`, `conditions`, `monitors`, `triggers` (overlaps with presets rules).

```bash
grep -rniE "mailer|notif|noticed|via\(|push|fcm|onesignal|novu|knock|courier|preference|subscri|watcher|follower|mute|digest|quiet|threshold|alert|monitor" --include=* <src dirs> | head -100
```

## Typical gaps
- Every notification is sent to everyone involved, and the only control is unsubscribing from all email.
- No per-channel control (in-app only, or email only).
- No way to follow a record the user cares about but isn't assigned to.
- No digest, so heavy users get dozens of emails a day and start filtering them away, then miss the important ones.
- No condition-based alerts; users poll a list to see whether something changed.
- No in-app notification history.

## Don't flag
- Transactional or legally required messages (password reset, receipts, security alerts) that must not be optional.
- Elaborate preference matrices in a product that sends a handful of notifications.

## Severity hints
High when the volume (CONTEXT.md) makes all-or-nothing notifications unusable, so users switch them off and miss critical events. Medium for missing digests, follow or channel control. Low for polish. Custom alerts are Medium when users check for the condition daily by hand.
