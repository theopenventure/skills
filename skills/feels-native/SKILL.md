---
name: feels-native
description: Builds and refines mobile web apps that feel native, covering stable keyboards and viewports, touch feedback, gesture ownership, bottom sheets, scroll restoration, interruptible motion and state continuity. Use when a mobile website feels unlike an app, an iPhone keyboard shifts the layout, a drawer fights scrolling, navigation jumps, or a user wants the full app-like shell applied to a product. For browser-based apps, including React and PWAs; not a React Native or SwiftUI implementation guide.
---

# Feels Native

Make the interface respond as one continuous system. Preserve the product's visual identity and native editing, scrolling and navigation. A native feeling comes from predictable behavior, not from adding an animation to every element.

## Start from the actual product

1. Read the repository instructions, installed framework versions, current components, tokens and interaction contracts. Follow the newest explicit decision for each subject. Older audits can describe problems that were already fixed, so investigate conflicts instead of merging incompatible recipes.
2. Identify the affected journey and its owners: route/history, viewport, scroll lock, dialog, press feedback, gestures and motion. Reuse these owners across features. Don't build a second shell for another audience.
3. Reproduce the symptom and record the browser, viewport, input method and available device evidence. Separate an observed defect from a proposed enhancement.
4. For an audit, report prioritized findings with file locations, causes and verification steps. For an implementation request, make the smallest complete correction within the authorized scope. Don't stop at advice or introduce unrelated features.
5. Read only the references the work needs (table below). Use the [tuned profile](references/tuned-profile.md) only when the user explicitly asks for it or the product already follows it. Never impose its restrictions on other products.
6. When the user asks for the whole app-like shell ("make it feel like an app everywhere", "apply everything"), work through the entire [full shell checklist](references/full-shell-checklist.md), not only the rows tied to the current symptom. Report every row as applied, deliberately different or not applicable. A partial pass that skips the global shell (selection, zoom, pull-to-refresh, scroll lock, orientation, keyboard in sheets) still feels like a website.

## Load the relevant reference

| Work | Read |
| --- | --- |
| Viewport, keyboard, safe areas, form layout | [Viewport and input](references/viewport-and-input.md) |
| Press, scrolling, sheets, carousels, crop gestures | [Touch and overlays](references/touch-and-overlays.md) |
| Navigation, animation, snapshots, state continuity | [Motion and navigation](references/motion-and-navigation.md) |
| Exact tuned values and deliberate product exceptions | [Tuned profile](references/tuned-profile.md) |
| Applying the whole app-like shell to a product, with code | [Full shell checklist](references/full-shell-checklist.md) |
| Verification and physical-device evidence | [Validation](references/validation.md) |

## Non-negotiable interaction contracts

- Keep a real input authoritative for value, caret, selection, autofill, composition and accessibility. Visual copies are temporary, inert and hidden from assistive technology.
- Give immediate press feedback, but activate actions with semantic click/keyboard behavior. Never move saving, deleting or navigation to pointer-down.
- Assign each gesture one owner. Keep ordinary scrolling native, and protect browser edge navigation and editable controls.
- Preserve route identity, draft values, carousel selection, scroll and return focus wherever the journey needs continuity.
- Commit business state independently of presentation. An interrupted animation must never lose or duplicate a save, grant, redemption or navigation.
- Use one motion token source and one end-to-end navigation budget. A stagger consumes that budget; it does not extend it.
- Handle reduced motion both on load and when the preference changes. End presentation on interruption, hidden page, route teardown and incompatible viewport changes.
- Preserve zoom, visible keyboard focus, selectable content and orientation support by default. Restrictions are product exceptions, not evidence of native quality.
- Clean up RAFs, timers, observers, listeners, snapshots, pointer capture and scroll locks. Make completion idempotent.
- Don't add installation prompts, service workers, vibration, offline writes or a native wrapper just to make the app feel native. Those are separate capabilities with their own requirements.

## Finish with evidence

Run the project's relevant checks and the behavioral cases in [Validation](references/validation.md). Report what changed, what was tested, and what remains unverified on a physical phone. Never call desktop emulation a real-device test. Never claim this skill turns a web app into native software.
