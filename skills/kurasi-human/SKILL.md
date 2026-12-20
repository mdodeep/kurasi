---
name: kurasi-human
description: "Review and implement accessible UI and library components. Use for keyboard and screen readers, focus, contrast, forced colors, zoom, forms, reduced motion, input alternatives and status updates across themes."
allowed-tools: Read Write Edit Glob Grep Bash(python *) Bash(python3 *)
license: MIT
metadata:
  author: mdodeep
---

# Kurasi Human

> Kurasi: Human-centered usability and accessibility rules for AI coding agents.

This skill covers the human consequences of interface decisions: whether people can perceive, understand, navigate, and operate the product using different senses, input methods, viewport sizes, assistive technologies, and system preferences.

## 1. How to use this skill

- Always load `kurasi/SKILL.md` first. Load `kurasi-ui/SKILL.md` for UI implementation and `kurasi-layoutmobile/SKILL.md` for responsive work. This skill complements them; it does not replace their design, implementation, or Delivery Gate rules.
- Follow the project's framework, component system, design tokens, and already-installed dependencies. Inspect `package.json`, the lockfile, existing components, and test tooling before recommending or adding tools.
- Treat WCAG 2.2 Level AA as the default technical reference unless the product owner, contract, policy, or applicable law specifies another target. Do not claim legal compliance based only on a checklist or automated score. AAA criteria are enhancements unless specifically required.
- Distinguish three things in reports: (1) verified WCAG failure, (2) usability/accessibility risk that needs human evaluation, and (3) improvement recommendation. Do not label every best practice as a WCAG requirement.
- Automated tests detect only a subset of accessibility barriers. Combine rendered-page checks, code inspection, keyboard testing, and assistive-technology testing when available.
- Every finding should identify the affected page/component, user impact, evidence, relevant success criterion or core rule, priority, and a concrete fix.
- Use the code patterns in `references/A11Y-PATTERNS.md` when needed. Use `references/WCAG.md` as a compact orientation, and the official W3C documents for normative interpretation.

## 2. Evidence-led workflow

Before changing code:

1. Inspect the relevant screens, DOM/component structure, CSS, design tokens, current dependencies, and existing accessibility conventions.
2. Identify the user's actual task and the controls involved. Do not add extra controls, badges, helper copy, labels, alerts, or settings merely to appear accessible.
3. Run the project's existing checks if available: unit/integration tests, browser tests, axe-core, Lighthouse accessibility audit, or a rendered accessibility-tree inspection. Do not install duplicate tooling without a demonstrated need.
4. Test the real states and interaction paths: initial, hover, focus, active, selected, disabled, loading, success, validation error, empty, and permission/error states where applicable.
5. Fix the underlying semantic or interaction problem in source. Do not hide visual failures with clipping, fake labels, ARIA patches, or decorative overlays.
6. Re-run the same checks and test the affected flow with keyboard and touch/pointer input. Record what was actually tested and what could not be tested.

When live browser or assistive-technology tools are unavailable, state the limitation and perform the strongest code-level review possible. Never claim a screen-reader, keyboard, zoom, or contrast test passed unless it was actually performed or computed.

### Verify the composed component

A library's accessibility statement covers only its tested usage. Exercise the actual wrapper with the product theme, utility classes and application data. For each changed pattern, record the input, expected result, observed result and evidence.

| Pattern | Check after customization |
|---|---|
| Trigger composed with a link or button | Inspect the rendered element for nested controls, duplicated tab stops, lost event handlers, missing names and suppressed focus rings. Keep one interactive control per action. |
| Modal dialog or sheet | Confirm an accessible name, deliberate initial focus, contained tab order while modal, a reachable close action, Escape handling and a logical return target. Check background isolation and portal colors in every supported theme. |
| Combobox or menu | Test arrows, selection, Escape, a long label, no results and return to the invoking control. Preserve the primitive's focus model and semantics. |
| Styled tabs, filters or charts | Expose selection beyond hue. Give charts equivalent readable values and a keyboard path to interactive details. Check forced colors and zoom. |
| Pending and error feedback | Prevent duplicate announcements from a library toast and a live region. Preserve field associations after rerender. Test reduced motion during the change. |

For Tailwind, inspect computed `focus-visible`, disabled, selected and dark-theme styles after class merging and CSS resets. A utility name does not establish contrast. Test resolved foreground/background pairs over real surfaces. Use [WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/) for the appropriate interaction model and WCAG for conformance. Report screen-reader operation as unverified if no screen-reader test ran.

## 3. Color contrast and visual perception

### 3.1 Text contrast (WCAG 1.4.3 AA)

- Normal text requires a contrast ratio of at least **4.5:1**.
- Large-scale text requires at least **3:1**. Large-scale means at least **18 pt regular** or **14 pt bold**, approximately **24 CSS px regular** or **18.67 CSS px bold**. Font metrics and rendered size matter; do not classify text as large merely because it is a heading or looks prominent.
- Compare the unrounded ratio to the threshold. A displayed `4.50:1` can still fail if the underlying value is below 4.5.
- The criterion has defined exceptions, including inactive controls, purely decorative text, and text that is part of a logo/brand name. Do not use exceptions to excuse low-contrast functional content.
- Do not assume muted text, placeholder text, helper text, table metadata, chart labels, or disabled-looking content is exempt. Evaluate each item according to its actual role and the applicable criterion.

### 3.2 Non-text contrast (WCAG 1.4.11 AA)

Meaningful visual information needed to identify a user-interface component or its state, and meaningful parts of graphics needed to understand content, generally require **3:1 against adjacent colors**. This does not mean every decorative border, shadow, divider, or inactive component requires 3:1. Evaluate the visual information that communicates the control, state, or meaning.

Pay particular attention to:

- Input boundaries when the boundary is needed to identify the field.
- Checkmarks, selected indicators, toggles, focus indicators, chart marks, and meaningful icon shapes.
- Selected, expanded, checked, invalid, and focused states.
- Thin strokes that may look weaker after anti-aliasing. Prefer a margin above the minimum when feasible.

Do not rely on color alone. Pair status, errors, selection, and required-field states with text, shape, iconography, or another perceivable cue.

### 3.3 Images, gradients, transparency, and themes

- For text over an image or gradient, evaluate the actual rendered background across the complete text area, including the worst-contrast region. A solid scrim or text panel may be more reliable than guessing.
- For translucent foregrounds or overlays, calculate the final composited colors before checking contrast. The checker accepts solid sRGB hex colors; it does not inspect images, gradients, alpha compositing, CSS variables, or live DOM styles.
- Verify the actual foreground/background pair in every shipped theme and relevant state. Do not infer dark-mode contrast from light-mode values.
- Do not make a contrast claim by eye. Use the supplied script or an equivalent trusted checker.

### 3.4 Contrast checker

The script in this skill folder is the reference implementation for solid sRGB hex pairs. It uses the current WCAG sRGB linearization breakpoint `0.04045` and compares unrounded values.

```bash
python3 contrast-check.py "#FFFFFF" "#777777"
python3 contrast-check.py FFF 777 --size normal
python3 contrast-check.py "#FFFFFF" "#666666" --size both --json
python3 contrast-check.py --selftest
```

- `normal` checks 4.5:1.
- `large` checks 3:1. Use only after confirming the text meets the WCAG large-scale definition above.
- `both` reports both thresholds. Its exit code is successful only if both pass.
- `--selftest` verifies the examples in this skill's contrast reference table.
- If the script is missing, use the formula in `references/WCAG.md`. Do not block a task just because the script is unavailable.

## 4. Keyboard operation and focus

- Every function available by pointer must also be available using a keyboard, unless the underlying function is inherently path-dependent and cannot reasonably be replicated. Provide a usable keyboard or single-pointer alternative for custom controls.
- Preserve a logical focus order that follows the meaningful content order. Keep DOM order aligned with visual order; do not use positive `tabindex` to force a visual sequence.
- All interactive elements need a visible `:focus-visible` indicator. Never remove the browser outline without providing a more perceivable replacement.
- Keep focused controls visible. Sticky headers, fixed footers, drawers, dialogs, banners, and overlays must not fully obscure the focused component (WCAG 2.4.11 AA). Prefer keeping the entire control and its focus ring visible.
- Use skip links and semantic landmarks on long or complex pages.
- Use native controls first. Do not recreate buttons, links, checkboxes, radio buttons, selects, dialogs, or tabs with clickable `div`/`span` elements unless the native element cannot support the required interaction.
- Do not add ARIA roles or states that conflict with native semantics. ARIA does not make an otherwise non-operable component accessible.
- A cursor style is a pointer affordance convention, not proof of WCAG conformance. Apply `cursor: pointer` to genuine pointer-operated controls where it improves the project's interaction language; never use it to disguise decorative or inert content.

### Focus management

- Use native `<dialog>` where it meets the product's modal requirements. Otherwise use an existing, maintained focus-management utility if the project already includes one.
- A modal must move focus into the dialog when opened, keep keyboard focus within the modal while modal, close through the expected mechanism (including Escape where appropriate), and return focus to the invoking control when closed.
- Do not hand-roll a focus trap casually. A simplistic selector often includes hidden/disabled controls, misses radio-group behavior, and fails when content changes.
- A non-modal popover, menu, or disclosure should not be given modal focus-trapping behavior.

## 5. Names, labels, semantics, and screen readers

- Every interactive control needs an accessible name that communicates its purpose. For icon-only buttons, use a concise `aria-label` or visually hidden text; hide decorative SVGs from the accessibility tree with `aria-hidden="true"`.
- If visible text exists, the accessible name should contain that visible label (WCAG 2.5.3 Label in Name). Avoid an accessible name that contradicts or replaces the visible wording.
- Give every form field a visible, programmatically associated label. Placeholder text is an example or hint, not a label.
- Use correct native HTML elements and meaningful heading hierarchy. Do not choose heading elements only for their font size.
- Use `alt=""` for decorative images. Provide concise, context-appropriate alternative text for informative images. Do not repeat adjacent captions in alt text unless the image contributes additional information.
- Avoid redundant ARIA labels on controls that already have a clear visible name. Do not label every container or decorative icon.
- Announce asynchronous status messages when needed, but do not move focus for routine updates. Use polite status announcements for ordinary feedback and assertive alerts only for urgent, time-sensitive errors.
- Use `aria-describedby` for relevant instructions and field errors. Apply `aria-invalid="true"` only while the field is actually invalid.
- For complete HTML documents, provide document language, a meaningful unique title, landmarks, a logical heading outline, and a viewport configuration that does not disable user zoom.

## 6. Forms, validation, and error recovery

- Keep label, help text, required state, validation state, and error message consistent across forms.
- Identify errors in text, associate each error with its field, and give a correction suggestion when it is known.
- On submit, provide a concise error summary where useful and move focus to the summary or first invalid field when that helps recovery. Do not steal focus on every keystroke.
- Preserve valid user-entered data after validation or recoverable submission errors.
- Do not mark a field required only by color or an unexplained asterisk. Explain the convention and expose required state programmatically.
- Use appropriate `autocomplete`, input types, and `inputmode` values for common data-entry tasks.
- Avoid time limits and cognitive tests in authentication flows when an accessible alternative is available. Follow WCAG 3.3.8/3.3.9 when applicable.

## 7. State feedback and dynamic content

- Data-driven views must include meaningful empty, loading, and error states, in line with core R-27. Distinguish no records, no search results, permission denied, failed request, and not-yet-loaded data when those conditions differ.
- A loading state should communicate what is loading where that context is useful. Do not use a spinner as the only status for a long-running operation.
- An error state should explain what failed and offer the next reasonable action. Do not expose raw stack traces or sensitive backend errors to end users.
- Success and status feedback must be perceivable without relying on color alone.
- Use `role="status"` or an appropriate polite live region for non-urgent updates. Use `role="alert"` only for urgent messages that need immediate announcement. Do not turn every toast, badge, or changing number into an assertive announcement.
- Keep announcements concise and avoid repeatedly announcing content that changes rapidly.

## 8. Pointer, touch, target size, and dragging

- WCAG 2.2 AA criterion 2.5.8 sets a **24 × 24 CSS px** minimum target size for pointer inputs, with specific exceptions including spacing, equivalent controls, inline targets, user-agent-controlled controls, and essential presentation. Evaluate the criterion and its exceptions instead of applying a simplistic size-only rule.
- Aim for **44 × 44 CSS px** on frequently used touch controls where practical. This is a strong usability target and aligns with WCAG 2.5.5 Target Size (Enhanced), Level AAA; do not misreport it as the AA minimum.
- Provide adequate separation between adjacent controls. A 24px target does not excuse an arrangement that is hard to use in practice.
- Do not make important functionality available only on hover, long-press, dragging, or a complex gesture. Provide equivalent tap/click and keyboard paths as appropriate.
- Any authored drag interaction must have a single-pointer alternative that does not require dragging (WCAG 2.5.7 AA), unless an exception genuinely applies. Examples include move-up/down buttons, numeric entry, or click-to-position alternatives.
- Do not trigger destructive actions on pointer-down. Support pointer cancellation and confirmation for high-impact or irreversible actions.
- Keep hover, focus, active, selected, and disabled feedback distinct where applicable. Disabled controls must not remain operable.

## 9. Zoom, reflow, text spacing, and mobile keyboard

- Do not disable browser zoom with `user-scalable=no` or `maximum-scale=1`.
- Test text resizing to 200% without loss of content or functionality (WCAG 1.4.4 AA).
- Test reflow at a viewport equivalent to **320 CSS px** for vertically scrolling content, without unnecessary two-dimensional scrolling (WCAG 1.4.10 AA). Content that inherently requires a two-dimensional layout, such as a complex data table or map, may need a contained, accessible scrolling region and a suitable alternative presentation.
- Test WCAG text-spacing overrides (WCAG 1.4.12 AA): line height at least 1.5 times font size, paragraph spacing at least 2 times font size, letter spacing at least 0.12 times font size, and word spacing at least 0.16 times font size. Essential content must not be clipped or overlap.
- Fixed pixel typography is not automatically a WCAG failure. The test is whether text can be resized and content reflows without loss. Use fluid and relative sizing when it improves resilience.
- On mobile, ensure the focused field and its validation feedback remain visible when the virtual keyboard opens. Use normal document flow, scroll padding, and suitable viewport behavior; avoid brittle fixed positioning.
- These checks complement `kurasi-layoutmobile`; use that skill for breakpoint and responsive composition decisions.

## 10. Motion, flashing, and user preferences

- Respect `prefers-reduced-motion: reduce` for non-essential transitions, parallax, auto-scrolling, large transforms, and decorative animation. Keep necessary state changes understandable without motion.
- Accessibility is not a reason to remove all motion for every user. Provide a thoughtful default motion experience when it helps orientation, continuity, or feedback, then reduce or remove non-essential movement for users who request reduced motion.
- Do not make content, navigation, validation, or state comprehension depend on animation. Ensure the reduced-motion state preserves visual hierarchy, feedback, and task completion.
- Avoid abrupt removal of all transitions that makes state changes difficult to follow; use immediate, low-motion feedback when a full animated transition is disabled.
- Do not flash content more than three times per second. Avoid strobing, high-contrast flashing, and rapidly pulsing status indicators.
- Auto-moving, blinking, scrolling, or auto-updating content may trigger WCAG 2.2.2 Pause, Stop, Hide when it starts automatically, lasts more than five seconds, and is presented alongside other content, subject to the criterion's exceptions. Evaluate the actual behavior; do not mechanically apply this rule to every short UI transition.
- WCAG 2.3.3 Animation from Interactions is Level AAA. Even when AAA conformance is not the target, reduced-motion support is an important product-quality requirement and is required by the Kurasi core's R-39.
- Avoid auto-advancing carousels where user control is more appropriate. If automatic movement exists, make pause/stop controls discoverable and do not move keyboard focus unexpectedly.

### 10.1 Accessible micro-interactions

Micro-interactions must communicate the same meaning to people using pointer, keyboard, touch, screen readers, and reduced-motion settings.

- Keep focus-visible separate from hover. A hover color change is not a focus indicator.
- Provide clear pressed, selected, expanded, disabled, pending, success, and error states where applicable. State must not be communicated by color or motion alone.
- Do not move focus merely because a button was pressed or a toast appeared. Move focus only when the interaction pattern requires it, such as opening a modal or presenting an error summary that needs attention.
- Announce meaningful asynchronous outcomes through an appropriate status/live region. Do not announce decorative transitions, hover changes, every progress tick, or repeated status text.
- If a control is temporarily unavailable while work is pending, expose the true disabled/busy state programmatically and preserve a usable explanation. Do not trap focus in a pending state.
- Preserve the same information and action when reduced motion is enabled. Replace movement with immediate state changes, subtle opacity changes if appropriate, or clear text/icon feedback.
- Do not use flashing, rapid scaling, large motion, or repeated shaking to signal validation. Error identification must remain readable and stable.
- Ensure focus rings remain visible during animated movement and are not clipped by overflow, transforms, sticky headers, or overlay transitions.
- Never use animation as the only evidence that an action succeeded. The result must be perceivable without motion.

The shared implementation patterns are in `kurasi-ui/references/micro-interactions.md` when that reference is available. Apply the normative accessibility requirements in this skill and the relevant WCAG criteria; do not label every usability recommendation as a WCAG failure.

### 10.2 Preserve visual character while meeting accessibility needs

Accessibility does not require every control to become a plain square, every surface to become flat, or every animation to be removed. Preserve the product's visual language while making states perceivable and operable.

- Customize focus indicators to fit the design system while preserving clear visibility and applicable contrast.
- Distinguish hover, focus-visible, pressed, selected, disabled, pending, success, and error states through more than color alone.
- Use the same component anatomy and visual tokens across pointer, keyboard, touch, and assistive technology. The input method may change the interaction, but the meaning and task must remain consistent.
- Do not replace meaningful badges or selected chips with generic rectangles to satisfy an anti-decoration rule. First determine whether the label or state is meaningful; remove meaningless decoration and retain semantic state indicators.
- Keep motion when it improves continuity or feedback for users who have not requested reduced motion. Under reduced motion, preserve outcome, hierarchy, focus, and state feedback without non-essential movement.
- Do not use large motion, blur, low-contrast outlines, or animated effects as substitutes for a clear focus indicator.

The visual style may be expressive, refined, layered, or minimal. Accessibility checks evaluate perception and operation, not conformity to a generic flat component appearance.



## 11. Audio, video, and other media

- Provide captions for prerecorded synchronized media and live captions where required by the applicable criterion.
- Provide transcripts or audio descriptions when the media conveys information that is not otherwise available.
- Ensure media controls are keyboard-operable and have accessible names.
- Do not autoplay audio. If media starts automatically, provide an obvious way to pause or stop it and evaluate the relevant WCAG timing/audio criteria.
- Provide meaningful text alternatives for charts, diagrams, and complex visualizations. A chart's title or color legend alone is not a complete alternative when the underlying data or trend is essential.

## 12. Contrast checker reference

The reference table and mathematical implementation are in `references/WCAG.md`. The executable checker is `contrast-check.py`; `mcp_server.py` is optional and requires the MCP Python SDK. Do not assume the MCP server is installed or available just because this file exists.

## 13. Human skill checklist

Run this supplement alongside the core Delivery Gate. Mark each item `PASS`, `FAIL`, `NOT APPLICABLE`, or `NOT TESTED`, and give evidence. Do not mark an item passed merely because the source code appears plausible.

- [ ] Text pairs meet the applicable WCAG contrast threshold, checked using final rendered/composited colors. (1.4.3, R-25)
- [ ] Meaningful control boundaries, states, and graphical information meet the applicable non-text contrast requirement. (1.4.11)
- [ ] Status, errors, required fields, and selection are not conveyed by color alone. (1.4.1)
- [ ] Every control has a correct role, accessible name, and visible label where required. (1.3.1, 2.5.3, 3.3.2, 4.1.2, R-39)
- [ ] Keyboard users can reach and operate every function in a logical order, without keyboard traps. (2.1.1, 2.1.2, 2.4.3, R-32)
- [ ] Focus is visible and is not entirely obscured by sticky or overlay content. (2.4.7, 2.4.11, R-32)
- [ ] Dialogs and composite widgets implement the required focus and keyboard model. (2.1.1, 2.4.3)
- [ ] Form labels, instructions, errors, and suggestions are programmatically associated and understandable. (3.3.1-3.3.3)
- [ ] Dynamic status is announced appropriately without excessive or disruptive announcements. (4.1.3)
- [ ] Empty, loading, error, disabled, and success states are perceivable and meaningful where applicable. (R-27, C-4)
- [ ] Text resizes to 200%, reflows at 320 CSS px where applicable, and tolerates text-spacing overrides. (1.4.4, 1.4.10, 1.4.12)
- [ ] Pointer targets meet 2.5.8 AA or a valid exception; frequent touch controls are comfortably sized where practical. (2.5.8, 2.5.5)
- [ ] Dragging and complex gestures have suitable alternatives. (2.5.1, 2.5.7)
- [ ] Reduced-motion preferences, flashing, and auto-moving content are handled appropriately. (2.3.1, 2.2.2, R-39)
- [ ] Motion is not removed indiscriminately: the default experience provides useful, non-disruptive feedback and the reduced-motion experience preserves equivalent meaning and control. (R-19, R-39)
- [ ] Micro-interactions expose equivalent focus, pressed, selected, pending, success, and error meaning without relying on color or motion alone. (R-39, R-44)
- [ ] Dynamic feedback is announced at an appropriate urgency without repeated or disruptive live-region updates. (4.1.3, R-44)
- [ ] Media and complex graphics have appropriate alternatives. (1.1.1, 1.2.x)
- [ ] Automated checks and manual checks are reported separately; no compliance claim exceeds the evidence.

## 14. Official references

Some supporting accessibility patterns and reference materials are distributed under a separate MIT notice. Keep the notice in `LICENSE-accessibility-reference` when redistributing this material. WCAG criteria and thresholds below refer to the W3C Recommendation, which remains the authoritative standard.

- [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/)
- [WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/)
- [WAI-ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/)
- [axe-core](https://github.com/dequelabs/axe-core)
- [Lighthouse accessibility audits](https://developer.chrome.com/docs/lighthouse/accessibility/)
- [Contrast reference and selected criteria](references/WCAG.md)
- [Accessibility code patterns](references/A11Y-PATTERNS.md)
