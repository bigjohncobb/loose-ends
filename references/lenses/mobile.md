# Lens: mobile (desktop vs. mobile completeness)

**The question:** the feature works fully in one context. Is it degraded, missing or broken in another context the user reasonably expects it to work in?

"Context" is mainly mobile vs. desktop, but it also covers a native app vs. the web app, the web vs. the API (see api), small vs. large screens, touch vs. mouse, and offline or flaky connections where the domain calls for it (field work). Read CONTEXT.md's platforms: an out-of-scope platform is a non-goal.

## Probes
1. **Which jobs happen away from a desk?** Infer from the domain and roles (approvals, field updates, check-ins, quick replies, photo capture, lookups). Those are the ones to check.
2. **Responsive layout:** do the key screens adapt (breakpoints, `@media`, Tailwind `sm:`/`md:`) or are they desktop-only (fixed widths, wide tables, hover-only menus)?
3. **Interaction:** hover-only actions (`:hover` menus, tooltips that hold the only copy of info), drag-and-drop with no touch alternative, tiny tap targets, right-click menus, keyboard-only shortcuts with no button.
4. **Parity in native apps:** if there's a native app, list the web features it lacks (from its routes and screens vs. the web inventory).
5. **Inputs:** camera and photo upload where useful, correct `type`/`inputmode` on inputs (numeric, email, tel), date pickers usable on touch.
6. **Offline:** for field roles, is work lost when the connection drops? Is there drafting or queueing?
7. **Notifications:** do push or SMS notifications exist where the mobile user needs to act quickly?

## Signals
- Responsive: viewport meta tag, `@media`, Tailwind responsive prefixes, `useMediaQuery`, `Hidden`/`Show` breakpoint components, `display: none` on mobile for key actions (a gap signal).
- Desktop-only signals: `min-width: 1024px`, `overflow-x: auto` on huge tables, `onMouseEnter`-only actions, `title=` as the only label, `draggable` with no alternative, `@dnd-kit`/`react-beautiful-dnd` with no touch sensors.
- Native: `ios/`, `android/`, `react-native`, `expo`, `flutter`, `capacitor`; a PWA via `manifest.json`, `service-worker`, `workbox`.
- Inputs: `capture=`, `accept="image/*"`, `inputmode`, `type="tel"`.

```bash
grep -rniE "@media|viewport|useMediaQuery|sm:|md:|lg:|hidden md:|onMouseEnter|:hover|draggable|dnd|touch|inputmode|capture=|service.?worker|manifest.json|offline|push" --include=* <src dirs> | head -100
```

If a browser tool is available and the user agreed (`browser=yes`), open the key screens at 390×844 and check them. That's the strongest evidence for this lens.

## Typical gaps
- The approval or reply action, which people do on their phones, sits in a desktop table with a hover-only menu.
- Wide data tables with no mobile card layout; key columns are cut off.
- Drag-and-drop is the only way to reorder or move items.
- The native app lacks a feature its users rely on (e.g. attachments), so they switch to a laptop.
- Field forms lose data when the connection drops.
- Date and number inputs bring up the wrong keyboard.

## Don't flag
- Heavy configuration or reporting screens that nobody reasonably uses on a phone; a "best on desktop" notice is enough.
- Platforms CONTEXT.md marks out of scope.

## Severity hints
High when a job that's usually done on the move (approvals, field updates, on-call responses) is broken or impossible on mobile. Medium when it's possible but painful (zoom and scroll, hidden menu). Low for polish (input types, tap target size on secondary actions). A mobile layout that hides a required control or submits the wrong data is a Bug.
