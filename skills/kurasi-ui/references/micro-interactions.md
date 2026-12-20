# Kurasi micro-interaction and motion reference

> A shared, framework-neutral reference for designing, implementing, documenting, and testing small interaction details across Kurasi projects.

## 1. Purpose

A micro-interaction is a small, purposeful response to a user action or a meaningful system-state change. It makes an interface feel responsive, understandable, and carefully finished. A micro-interaction is not an animation added only to make a page look busy.

Use this reference with `kurasi/SKILL.md`, `kurasi-ui/SKILL.md`, `kurasi-layoutmobile/SKILL.md`, `kurasi-human/SKILL.md`, `kurasi-copywriting/SKILL.md`, and `kurasi-qa-auto-suite/SKILL.md` when their concerns apply. The specialist skill remains authoritative for its domain.

## 2. The interaction contract

Design each meaningful micro-interaction as a complete contract:

1. **Trigger:** what action or event starts it? Examples: pointer hover, click, keyboard activation, touch, field input, completed request, or changed selection.
2. **Immediate acknowledgement:** how does the interface show that it received the action? Do not leave the user wondering whether the click registered.
3. **Transition:** what visual or structural change helps the user understand the action? Use motion only when it improves continuity, hierarchy, orientation, or feedback.
4. **Outcome:** what observable state, navigation, data change, or result should follow?
5. **Recovery:** what happens when the action fails, is cancelled, times out, is repeated, or becomes unavailable?
6. **Accessibility equivalent:** how is the same meaning exposed to keyboard, touch, assistive technology, and reduced-motion users?

A beautiful transition without a correct outcome is a broken interaction. A successful backend operation without timely user feedback is an incomplete experience.

## 2.1 Motion must belong to the product, not a generic animation preset

A shared motion system should make components feel related, but it must not make every component move in the same way. Reusing one `fade-up` class for all headings, cards, images, labels, and buttons creates a recognizable template and weakens hierarchy.

- Define a small set of timing and easing tokens once, then assign patterns by interaction role and movement scale.
- Use immediate pressed feedback for controls, subtle indicator movement for selection, content transition for tabs, controlled surface movement for drawers/dialogs, and entrance choreography only for selected high-value content.
- Keep most text and data stable while a primary visual or state transition occurs. Motion needs a focal hierarchy.
- Use stagger only when it clarifies a group or sequence. Do not stagger every item in every section.
- Use scroll reveal selectively. Important content must remain available if JavaScript or animation is unavailable.
- Avoid making a component look custom by adding a lift, scale, glow, or bounce to every hover state. Customize the behavior to the component's role and the product's motion language.
- A component may use no animation at all when immediate state feedback is clearer. A coherent system includes deliberate stillness.

For visual customization beyond motion, read `visual-craft-and-component-design.md`. Motion cannot rescue a boxified or generic page composition.

## 3. Shared state vocabulary

Use the states that apply to a control. Do not manufacture every state for every element.

| State | Meaning | Typical visual/behavioral response |
|---|---|---|
| Rest | Available, not currently interacted with | Stable base appearance |
| Hover | Pointer is over the control | Subtle emphasis or affordance on hover-capable devices |
| Focus-visible | Keyboard or relevant focus is on the control | Clear, high-contrast focus indicator |
| Pressed/active | Activation is in progress | Immediate tactile visual acknowledgement |
| Selected/current | The control represents the current choice or location | Persistent selected/active treatment |
| Expanded/open | A disclosure, menu, or panel is open | Content visibility and state indicator update coherently |
| Disabled | Action is unavailable | Clear disabled appearance and no action |
| Pending/loading | Work has started but is not complete | Progress or pending state; prevent unsafe duplicate action |
| Success | Operation completed successfully | Accurate confirmation and updated UI state |
| Error | Operation failed or validation rejected it | Specific feedback and a recovery path |
| Empty/no results | No data matches the current state | Contextual explanation and a relevant next step |

Do not conflate `disabled` with `loading`, `empty` with `error`, or `zero` with `unknown`. The words, visual state, accessible state, and actual application state must agree.

## 4. Motion tokens and timing

Define a small motion vocabulary in the project's design tokens or shared stylesheet. The following are starting ranges, not mandatory universal values. Tune them to the interface density, platform, movement distance, content, and user testing.

| Token | Suggested starting range | Use |
|---|---:|---|
| Instant feedback | 0-100 ms | Immediate pressed/selection acknowledgement; may be static |
| Quick | 100-180 ms | Hover, focus emphasis, icon/button feedback |
| Standard | 160-280 ms | Menus, tabs, small panels, state transitions |
| Emphasis | 240-420 ms | Dialogs, drawers, larger content transitions |
| Story motion | 350-700 ms | Deliberate hero or narrative movement where the brief justifies it |

These ranges overlap intentionally. A tiny icon should not move as slowly as a large drawer. Avoid delaying an action or its feedback merely to complete an animation.

Use a small set of easing curves, for example:

```css
:root {
  --motion-fast: 140ms;
  --motion-standard: 220ms;
  --motion-emphasis: 360ms;
  --ease-standard: cubic-bezier(0.2, 0.7, 0.2, 1);
  --ease-enter: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-exit: cubic-bezier(0.4, 0, 1, 1);
}
```

Keep the exact values in one design-token location. Do not create unrelated durations in every component. Use `transform` and `opacity` for most decorative movement. Animate layout-affecting properties only when the effect requires it and the performance trade-off is understood. Avoid layout thrashing, expensive blur/filter animation, large animated shadows, and high-frequency JavaScript loops.

## 5. Component patterns

These are common patterns, not a requirement to animate every component.

| Component | Useful micro-interactions | Avoid |
|---|---|---|
| Button | Immediate pressed feedback, restrained hover, pending state, success/error feedback when relevant | Delaying navigation, bouncing every button, fake loading |
| Icon button | Hover/focus surface, pressed response, tooltip when the icon meaning is not obvious | Icon-only control without accessible name |
| Link/navigation | Clear hover/focus, active route indicator, optional subtle underline/indicator transition | Moving every nav item independently or hiding current location |
| Input | Focus ring, label/help state, inline validation, clear error recovery | Shaking on every keystroke or color-only error |
| Select/combobox | Open/close state, selected item, keyboard highlight, loading/no-results | Hover-only menu behavior |
| Tabs | Active indicator and content change that preserves focus and semantic tab behavior | Animated panel that breaks keyboard selection |
| Accordion/disclosure | Expanded indicator and content reveal when helpful | Height animation that clips content or traps focus |
| Dialog/drawer | Controlled entrance/exit, backdrop, focus entry/return, Escape/close behavior | Motion that blocks dismissal or hides focus |
| Toast/snackbar | Clear appearance, readable duration, action/undo when valid | Repeated duplicate toasts or disappearing critical errors |
| Copy action | Temporary copied confirmation, then return to the original label | Claiming copied before the clipboard operation succeeds |
| Upload/import | Progress, phase, completion, failure, cancellation, retry | Fake percentage or success before processing completes |
| Table/list | Row selection, expansion, optimistic update only when safe, pending/error feedback | Animating every row on every render |
| Chart/data view | Focusable marks, tooltip transitions, selection and drill-down feedback | Motion that obscures exact values or changes the data meaning |
| Carousel/media | Explicit controls, progress when meaningful, pause and reduced-motion handling | Uncontrolled autoplay or hover-only controls |

## 6. Input, feedback, and async behavior

- Acknowledge input quickly. If the operation takes time, switch to a genuine pending state.
- Prevent duplicate submissions when duplicate operations would be harmful. Keep the state visible and explain why the control is temporarily unavailable.
- Use optimistic UI only when the operation is safe to reconcile or roll back. Show a pending indication until the server confirms the result.
- Do not show a success message before the operation has actually succeeded.
- Keep validation feedback close to the field or action it concerns. Do not flash, shake, or move the whole form for a local error.
- For long-running work, show meaningful phases or measured progress. Do not invent percentage completion when progress is unknown; use an indeterminate state instead.
- Make cancellation and retry behavior explicit where supported.
- Avoid announcing every decorative transition to assistive technology. Announce meaningful status changes at an appropriate urgency.

### Choose one owner for each transition

Use the existing kit's state attributes and CSS transitions for simple states. Tailwind projects can use `motion-safe:transition-colors` for optional effects. For coordinated layout or exit transitions, evaluate an appropriate library such as Motion for the installed runtime. In React, [useReducedMotion](https://motion.dev/docs/react-use-reduced-motion) can select a lower-motion path. Keep the actual state change independent of animation completion. Do not let two libraries animate the same transform.

Test rapid open–close–open, interrupted navigation and reduced motion. Cancel old work, prevent double submissions and leave the latest state actionable. Prefer native disabled behavior when appropriate. When using `aria-disabled`, also guard activation in the event logic.

## 7. CSS implementation example

This example demonstrates a coherent button interaction. Adapt names and tokens to the project's existing system.

```css
.button {
  transition:
    transform var(--motion-fast) var(--ease-standard),
    background-color var(--motion-fast) var(--ease-standard),
    border-color var(--motion-fast) var(--ease-standard),
    box-shadow var(--motion-fast) var(--ease-standard);
}

@media (prefers-reduced-motion: no-preference) and (hover: hover) and (pointer: fine) {
  .button:where(:not(:disabled, [aria-disabled="true"])):hover {
    transform: translateY(-1px);
  }
}

.button:where(:not(:disabled, [aria-disabled="true"])):active {
  transform: translateY(0) scale(0.985);
}

.button:focus-visible {
  outline: 2px solid var(--focus-ring);
  outline-offset: 3px;
}

.button:disabled,
.button[aria-disabled="true"] {
  cursor: not-allowed;
  transform: none;
}

@media (prefers-reduced-motion: reduce) {
  .button {
    transition: none;
  }
  .button:active {
    transform: none;
  }
}
```

Do not add `cursor`, focus, or state behavior that conflicts with the core semantics or the Human skill. An `aria-disabled` control must still block its action in code; styling alone is insufficient.

## 8. JavaScript and component lifecycle

- Use CSS for simple state transitions; use the framework's existing transition facilities for component lifecycle transitions; use an installed motion library only when it solves a real need.
- Keep animation state derived from component/application state rather than maintaining conflicting visual-only state.
- Cancel timers, observers, animation frames, subscriptions, and asynchronous work when components unmount or operations are superseded.
- Prevent stale responses from overwriting newer state.
- Avoid animating every re-render. Animate meaningful transitions, not routine data refreshes that would cause visual noise.
- Make transitions deterministic in tests. Prefer reduced-motion mode, controlled clocks, or animation hooks over arbitrary sleeps.
- Avoid adding a new animation package for a small hover or press effect.

## 9. Responsive and input-method adaptation

- Do not rely on hover as the only way to reveal information or actions.
- Provide touch feedback through pressed, selected, or expanded states.
- Keep interactive targets usable and separated; refer to `kurasi-human` for WCAG target-size interpretation.
- Reduce movement distance and complexity on narrow screens when it helps usability or performance.
- Do not make scroll, swipe, drag, or pointer gestures the only way to complete a critical task.
- Preserve the same interaction meaning across pointer, touch, keyboard, and assistive technology.

## 10. Review and test checklist

For each meaningful interaction, record its component/element ID, trigger, starting state, expected response, final state, failure/recovery path, input method, motion behavior, reduced-motion result, and evidence.

- [ ] Does the interaction have a clear user or system purpose?
- [ ] Does the interface acknowledge the action without perceptible delay or false feedback?
- [ ] Do visible, accessible, and application states agree?
- [ ] Are hover, focus-visible, pressed, selected, disabled, pending, success, and error states implemented where applicable?
- [ ] Is there a sensible recovery path for errors, cancellation, and timeouts?
- [ ] Is motion consistent with shared tokens and the design direction?
- [ ] Does reduced-motion preserve meaning and functionality?
- [ ] Can the interaction be completed with keyboard and touch where applicable?
- [ ] Are timers, listeners, observers, and transitions cleaned up?
- [ ] Has the rendered interaction been tested rather than inferred from source code alone?

A polished interface does not animate everything. It gives the right feedback at the right moment, with consistent timing, clear outcomes, and no unnecessary friction.
