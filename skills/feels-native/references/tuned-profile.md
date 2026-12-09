# Tuned profile: explicit opt-in

A complete, tested set of values from a production mobile web app. Use it to get a coherent starting point quickly, or to match a product that already follows it. These are not universal mobile defaults. A target project's own explicit decisions always win.

To apply these values together with the shell behavior behind them, follow the [full shell checklist](full-shell-checklist.md), which also has portable code.

## Values

| Area | Value | How to apply it |
| --- | --- | --- |
| Common navigation | 360ms total | Include every delay within the budget |
| Sequential transition | 180ms exit + 180ms entry | Prevents doubled artwork or copy |
| Navigation easing | cubic-bezier(0.23, 1, 0.32, 1) | Share it across CSS, WAAPI and RAF progress |
| Exit easing | cubic-bezier(0.4, 0, 1, 1) | Accelerating exit where the recipe calls for it |
| Page/local travel | 24px / 8px | Semantic defaults, not mandatory movement |
| Local feedback | 200ms, scale 0.97 | Kept separate from CTA press tokens |
| Popover/state | 180ms / 220ms | Don't collapse these into navigation timing |
| Drawer button close/open | 360ms | Independent of sheet height |
| Drawer release | Frequencies 24/s return, 30/s close | Velocity-preserving damped settle, max 360ms |
| Drawer settle | 0.5px tolerance after 60ms | End exactly at rest |
| Drawer backdrop | Scale 0.9166, blur 4px, final opacity 0.4 | Driven by the same progress as the sheet |
| Drawer geometry | Context top 32px, sheet top 75px plus the applicable safe inset | Preserves ownership of safe areas |
| Drawer drag | 5px intent, 20px protected side edges | Doesn't compete with browser Back |
| Drawer dismissal | min(150px, 24% height), or 28px + 0.6px/ms downward velocity | Reject upward reversal; sample the last 100ms |
| Mobile composition | Max width 480px, gutters 24px | Don't force this on desktop products |
| Input text | 16px minimum | Keeps the native caret and selection |
| Hit target | 44px minimum | Can be larger than the visible icon |

Centralize these values in one token source. Never scatter them as literals across screens. Branded trajectories and illustrations are not needed to make another product feel native.

## Deliberate product exceptions

These are restrictions a specific product chose. They are listed so you can recognize them and apply them on purpose, never by default.

- **Zoom:** `touch-action: pan-x pan-y` on app and dialog surfaces, plus scoped WebKit gesture cancellation. Generic products must preserve pinch zoom. Never add `user-scalable=no`, `maximum-scale=1` or blanket touchmove cancellation. A crop surface stays independently zoomable.
- **Selection:** long-press selection blocked on display text, with native selection and callouts kept in inputs, textareas and contenteditable regions. Other products should keep meaningful content copyable.
- **Orientation:** a portrait notice on coarse-pointer devices, with routes kept mounted and inert underneath, sharing the scroll lock. Use real orientation signals; keyboard height is not orientation. This does not lock the operating system.
- **Theme:** `color-scheme: only light` with matching metadata, to hold an approved palette. Never add this to a product that supports dark mode.
- **Focus appearance:** focus outlines removed globally while focus behavior is kept. This has an accessibility cost and is not a reusable default. Keep visible keyboard focus in generic products. Applying this exception does not establish accessibility compliance.
- **Autofill:** follow the target product's current field policy. Generic products keep appropriate native autofill.
- **Browser refresh:** CSS containment needed a scoped compatibility fallback on iPhone. A product's own pull gesture is a separate interaction and does not authorize browser reloads or backend refreshes.

## Evidence

On a physical phone, these values were confirmed for drawer dismissal, navigation interruption and an initial keyboard pass. The full device matrix was not completed, and reduced motion was not part of that round. Re-verify in your own product: earlier results are not test results for a new application of this profile.
