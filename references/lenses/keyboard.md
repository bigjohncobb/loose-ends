# Lens: keyboard (mouse-only vs. keyboard speed)

**The question:** can a user who does the same actions dozens of times a day do them at speed from the keyboard, or does every action need the mouse and a trip through the menus?

## Probes
1. **High-frequency actions:** which actions do the main roles repeat most (create, save, next or previous record, change status, assign, reply, search)? Do they have shortcuts?
2. **A shortcut system:** is there a global keybinding layer, a shortcut help overlay (`?`), hints in tooltips or menus, and user-customizable bindings?
3. **Command palette:** ⌘K / Ctrl+K to jump to any screen or record, or to run any action by name.
4. **Forms and dialogs:** Enter or ⌘Enter submits; Esc closes; the tab order is logical; the focus lands in the first field; confirmation dialogs can be answered by keyboard; multi-step flows advance by keyboard.
5. **List navigation:** j/k or arrow keys move through rows, Enter opens one, `x` selects one (pairs with bulk), and returning to the list keeps your place.
6. **Recent and pinned:** recent records, recent searches, favorites or pinned items reachable in one or two actions.

## Signals it exists
- Libraries: `react-hotkeys-hook`, `hotkeys-js`, `mousetrap`, `tinykeys`, `@github/hotkey`, `kbar`, `cmdk`, `ninja-keys`, VS Code-style `keybindings`.
- Handlers: `keydown`/`onKeyDown` with `metaKey`/`ctrlKey`, `accesskey`, `aria-keyshortcuts`, `useHotkeys`.
- Recent and pinned: `recent_*`, `recently_viewed`, `favorites`, `pinned`, `starred`, `bookmarks`, localStorage keys for recents.
- Gap signals: clickable `div`/`span` with `onClick` and no `tabIndex`/`role="button"`, modals without focus trap, forms without `type="submit"`.

```bash
grep -rniE "hotkey|mousetrap|tinykeys|kbar|cmdk|command.?palette|keydown|onKeyDown|metaKey|ctrlKey|accesskey|keyshortcuts|recent|favorite|pinned|starred|bookmark" --include=* <src dirs> | head -100
```

## Typical gaps
- No shortcuts anywhere. Report this **once**, as a root cause, and list the highest-frequency actions as instances.
- Shortcuts exist but aren't discoverable (no help overlay, no hints).
- No command palette in a product with many screens.
- Forms need a click to submit; dialogs can't be closed with Esc.
- No keyboard navigation through list rows.
- No recents or favorites, so users bookmark URLs in the browser.

## Don't flag
- Products used occasionally (CONTEXT.md volumes), where shortcuts help almost nobody. At most one Low finding.
- Basic keyboard accessibility failures that affect everyone (no focus styles, an unreachable control). Those are accessibility bugs: note them "in passing" unless they block a power workflow.

## Severity hints
Medium for no shortcuts or palette in a daily-use, high-volume product (the mouse is a workaround, a slow one). High only when a core high-frequency flow can't be completed without the mouse and CONTEXT.md says users live in it all day. Low for hints, customization and recents polish.
