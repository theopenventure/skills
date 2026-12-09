# Feels Native

Make a mobile web app feel like an app, not a website in a browser.

Most "it feels janky on mobile" reports aren't about animation. The keyboard shoves the layout around, a bottom sheet fights the scroll inside it, a tap highlight flashes, Back lands you at the top of a list you were halfway through, or a save runs twice because an animation was interrupted. **Feels Native** gives your agent the decisions, traps and verification steps that fix those things properly, while keeping zoom, focus, selection and native editing intact.

---

## Contents

- [What it covers](#what-it-covers)
- [Install](#install)
- [Quick start](#quick-start)
- [How it works](#how-it-works)
- [Opt-in layers](#opt-in-layers)
- [File structure](#file-structure)
- [Principles](#principles)
- [Testing](#testing)
- [Limitations](#limitations)
- [Changelog](#changelog)

---

## What it covers

| Area | Examples |
|---|---|
| **Viewport and input** | Safe areas, `svh` vs `dvh`, a form shell that follows `visualViewport` when the keyboard opens, 16px inputs without disabling zoom, the right keyboard and autofill attributes, one-time-code fields, animated typing that never replaces the real input |
| **Touch and overlays** | Press feedback that doesn't hijack activation, hover gated by capability, `touch-action` per gesture owner, scroll chaining, a shared reference-counted scroll lock, bottom sheets with correct drag, flick and dismissal, pointer-capture traps, crop gestures |
| **Motion and navigation** | One motion token source, an end-to-end navigation budget, direction from history metadata, View Transitions as progressive enhancement, interruption and cleanup, return continuity (scroll, focus, selection by stable id) |
| **Validation** | A behavior matrix covering keyboard, sheets, scroll locks, rapid taps, Back during transitions and reduced motion, plus how to record honest physical-device evidence |

It is for browser-based apps, including React and PWAs. It is not a React Native or SwiftUI guide.

---

## Install

```sh
npx skills add theopenventure/skills --skill feels-native
```

Or copy the `feels-native` folder into your agent's skills directory, for example `~/.claude/skills/feels-native` for Claude Code. In the Claude apps, zip the folder and add it as a custom skill.

No dependencies. Code samples are TypeScript and CSS and framework-agnostic, with notes for Next.js App Router where it differs.

---

## Quick start

> Use feels-native to audit this mobile app. Find where keyboard, scrolling, gestures and navigation break the feeling of continuity. Show the causes and a prioritized correction plan.

> Use feels-native to fix this bottom sheet. It should track the finger, preserve internal scrolling, and restore the page and focus when closed.

> The layout jumps when the iPhone keyboard opens on the signup form. Use feels-native to fix it.

> Use feels-native to make this whole app feel like an app everywhere.

---

## How it works

The skill follows the same sequence every time:

1. **Starts from your product.** It reads your repository instructions, framework versions, components and tokens, and follows your newest explicit decisions over older ones.
2. **Finds the owners.** It identifies who owns each part of the journey (route, viewport, scroll lock, dialog, press feedback, gestures, motion) and reuses them instead of building parallel systems.
3. **Reproduces before fixing.** It records the browser, viewport and input method, and separates observed defects from suggested enhancements.
4. **Loads only what it needs.** `SKILL.md` is a short guide that points to one reference per area, so the agent reads the keyboard guidance for a keyboard bug and nothing else.
5. **Makes the smallest complete change.** For an audit, you get prioritized findings with file locations, causes and verification steps. For a fix, you get the change itself, within scope.
6. **Finishes with evidence.** It reports what changed, what was tested, and what still needs a physical phone. It never presents desktop emulation as a device test.

---

## Opt-in layers

Two references are deliberately opt-in. The skill uses them only when you ask.

**[Tuned profile](references/tuned-profile.md).** A complete set of tested values from a production app: 360ms navigation budget, easing curves, drawer physics (intent, protected edges, dismissal thresholds, settle tolerance), hit targets and composition widths. It also lists *deliberate product exceptions*, such as blocking zoom, locking to light mode or hiding focus outlines. Those are documented so they can be recognized and chosen on purpose, never applied by default.

> Use feels-native with the tuned profile for this product.

**[Full shell checklist](references/full-shell-checklist.md).** Fifteen shell-level behaviors to install once (viewport meta, pinch and pull-to-refresh guards, selection, shared scroll lock, portrait notice, keyboard inside sheets, return after background and more), with portable code. The skill reports every row as *applied*, *deliberately different* or *not applicable*. It exists because the usual failure is a partial pass that fixes drawers and gestures but leaves the global shell browser-default, so the app still feels like a website.

> Use feels-native to apply the full shell to this app.

---

## File structure

```
feels-native/
├── SKILL.md                          # Workflow, contracts, reference map
├── README.md                         # This documentation (for humans)
├── references/
│   ├── viewport-and-input.md         # Safe areas, keyboard, form shell, text entry
│   ├── touch-and-overlays.md         # Press, scroll, sheets, scroll lock, crop
│   ├── motion-and-navigation.md      # Tokens, budgets, transitions, continuity
│   ├── validation.md                 # Behavior matrix and device evidence
│   ├── tuned-profile.md              # Opt-in: tested values and product exceptions
│   └── full-shell-checklist.md       # Opt-in: whole-shell pass with code
├── evals/
│   └── evals.json                    # Test prompts and expected behavior
└── agents/
    └── openai.yaml                   # Display metadata for agents that read it
```

---

## Principles

The skill holds to these whatever the request:

- **The real input stays in charge.** Value, caret, selection, autofill and accessibility belong to a real field. Visual effects sit on top, inert.
- **Feedback on press, action on click.** Immediate visual response, but saving, deleting and navigating stay on semantic activation.
- **One owner per gesture.** Native scrolling stays native, and browser edge-swipes stay with the browser.
- **Business state never depends on animation.** An interrupted transition can't lose or duplicate a save.
- **One motion source, one budget.** A stagger spends the navigation budget; it doesn't extend it.
- **Accessibility by default.** Zoom, visible focus, selectable content and orientation are preserved unless a product explicitly decides otherwise.
- **Clean up everything.** RAFs, timers, observers, listeners, snapshots, pointer capture and scroll locks.
- **No capability creep.** No install prompts, service workers, vibration or native wrappers just to "feel native".

---

## Testing

`evals/evals.json` holds test prompts with the behavior each should produce. They cover an audit, a keyboard fix, a sheet gesture fix, the full shell pass, a request to disable zoom, and keeping the tuned profile out of products that didn't ask for it.

To run them:
1. Install the skill in a fresh agent session, pointed at a real or sample mobile web project.
2. Send each prompt and compare the result against its `expectations`.
3. Repeat across the models you plan to support.

After editing the skill, keep `SKILL.md` under 500 lines and make sure every link in the reference table resolves.

---

## Limitations

- **Real hardware is the final word.** Safe areas, the software keyboard, edge swipes, overscroll and native pickers can't be certified from code or emulation. The skill marks these as pending until a phone confirms them.
- **Browser behavior moves.** Notes about WebKit and Chrome reflect testing at the time of writing. Re-check anything that looks surprising against current browsers.
- **The tuned values come from one product.** They're a coherent, tested starting point, not universal truths. Your product's explicit decisions always win.

---

## Changelog

### 1.0.0
- First public release as `feels-native`: workflow and interaction contracts, four area references, an opt-in tuned profile, an opt-in full shell checklist with portable code, and evals.
