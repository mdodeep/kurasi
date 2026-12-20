# UI inventory and execution

Read the relevant sections for the declared scope. Paths starting with `references/` are relative to this skill directory. Other Kurasi skill paths start at the installed skills directory.

## Contents

- 4.6 Create a screen, state, viewport, and component-instance inventory
- 4.7 UI element inventory taxonomy
- 4.8 Inspect every element using a consistent per-element protocol
- 4.9 Evaluate visual quality using explicit criteria
- 4.9.1 Dashboard and enterprise application review
- 4.9.2 Landing-page and marketing-site review
- 4.9.3 Context-designed component review
- 4.10 Audit CSS, styles, design tokens, and rendered appearance
- 4.11 Audit UI-affecting JavaScript and runtime behavior
- 4.12 Execute one-by-one interaction testing
- 4.12.1 Inventory and test micro-interactions individually
- 4.13 Verify screens, states, and viewport combinations
- 4.14 Perform visual regression and screenshot-based review
- 4.15 Evaluate UX and task completion, not appearance alone
- 4.16 Use the right tooling without creating unnecessary dependencies
- 4.17 UI-specific status and completion rules
- 4.18 Assess visual craft, design maturity, and motion quality
- 4.19 Review micro-interaction quality and consistency
- 4.20 Detect superficial reskins, boxification, and template substitution

### 4.6 Create a screen, state, viewport, and component-instance inventory

Before judging visual quality or writing UI tests, discover the complete set of
in-scope interface surfaces. Use routes, navigation, feature flags, role-based
menus, source components, and runtime browser inspection. Do not rely on the
homepage or the main navigation alone.

Create stable identifiers for each level:

- `SCR-###`: screen or route.
- `REG-###`: major region within a screen, such as header, navigation, main,
  toolbar, content panel, or footer.
- `CMP-###`: component type or reusable component definition.
- `EL-###`: individual rendered element/component instance.
- `ACT-###`: action or interaction contract.
- `STATE-###`: meaningful UI state.
- `VP-###`: viewport and display configuration.
- `STYLE-###`: style rule, token, or computed-style anomaly under review.
- `JS-###`: script, handler, state transition, or UI-affecting behavior.

Maintain a registry that connects every element instance to its screen, region,
component type, source file or selector, relevant state, viewport, expected
behavior or appearance, test reference, evidence, and result.

**One-by-one inspection rule:**

1. Inventory every discovered in-scope rendered element instance, not just each
   component type or a few representative screenshots.
2. Inspect every visible instance for presence, content, alignment, sizing,
   clipping, overlap, readability, visual consistency, and unexpected styling.
3. Exercise every interactive control instance in the declared test data and
   screen state. Record its unique element ID and observed result.
4. For repeated, data-generated controls, test each rendered instance in the
   active test fixture where practical. Also verify the shared behavior across
   distinct data states, permissions, and pagination. Do not claim every record
   in an unbounded production dataset was clicked.
5. If virtualization, pagination, infinite scrolling, access restrictions, or
   runtime limitations prevent exhaustive instance inspection, record exactly
   which range or states were inspected and mark the remaining items `BLOCKED`
   or `NOT INSPECTED`. Never silently call a sample exhaustive.
6. A reusable component definition and each rendered instance are separate
   traceability levels. Test the shared component contract and inspect every
   rendered instance for context-specific defects.
7. For responsive applications, inspect every in-scope screen at a declared
   mobile, tablet, and desktop baseline, plus each breakpoint transition that
   changes the layout. Include laptop widths when they create a distinct layout
   state. Test immediately below and above a breakpoint when a boundary defect
   is plausible. If a screen or viewport class is genuinely unsupported, record
   the product constraint and do not silently mark it passed.
8. Every rendered element instance must be rechecked at each viewport/state
   combination where its layout, visibility, content, or interaction can change.
   Do not assume that a desktop PASS carries over to mobile or another theme.

Do not merge different controls into one matrix row merely because they look
similar. Each actionable control receives an element ID and an outcome. Shared
component behavior may point to a common test implementation, but the instance
result remains individually traceable.

### 4.7 UI element inventory taxonomy

Use this inventory as a discovery checklist. Only mark a category `N/A` after
confirming that it does not exist in the application or in the agreed scope.

**A. Application shell and layout**

- Application shell, page wrapper, content container, max-width container.
- Header, topbar, utility bar, footer, main landmark, page title region.
- Sidebar, nested navigation, mobile drawer, bottom navigation, breadcrumbs.
- Sections, subsections, columns, rows, grids, flex groups, split panes.
- Sticky, fixed, floating, full-screen, and scrollable regions.
- Responsive wrappers, safe-area padding, scroll containers, and overlays.

**B. Navigation and wayfinding**

- Brand/logo area, primary/secondary navigation, menu items, submenu items.
- Breadcrumb links, tabs, pagination, stepper, wizard, anchor links.
- Back links, skip links, route transitions, active/current location markers.
- Search navigation, command menu, context menu, and mobile navigation controls.

**C. Typography and content**

- H1-H6, page title, section title, subtitle, paragraph, caption, overline.
- Labels, helper text, descriptions, validation text, metadata, timestamps.
- Inline links, external links, code, preformatted text, lists, quotes, counters.
- Empty-state copy, confirmation copy, toast text, alert text, error messages.

**D. Actions and controls**

- Primary, secondary, tertiary, text, outline, ghost, icon-only, split, toggle,
  floating, loading, disabled, destructive, and grouped buttons.
- Links, close controls, overflow menus, row actions, bulk actions.
- Keyboard shortcuts and controls that appear on hover or focus.

**E. Forms and data entry**

- Text, email, password, search, number, telephone, URL, currency, and masked
  inputs; textarea; OTP/PIN; hidden/read-only/disabled fields.
- Select, searchable select, autocomplete, combobox, multi-select, tags,
  checkbox, radio, switch, slider, rating, color picker.
- Date, time, date-time, range, timezone, and duration controls.
- File input, drag-and-drop upload, image cropper, rich-text editor, signature.
- Labels, required indicators, instructions, character count, errors, success,
  touched/untouched states, submit/reset/cancel actions.

**F. Data presentation**

- Cards, statistic/KPI blocks, lists, description lists, key-value rows.
- Tables, data grids, table headers/cells/footers, row selection, filters,
  sorting, pagination, expansion, inline editing, column controls.
- Charts, legends, axes, tooltips, drilldowns, gauges, maps, timelines,
  kanban boards, calendars, trees, organizational charts.
- Avatars, badges, chips, tags, status labels, progress indicators, counters.

**G. Feedback and states**

- Loading indicators, skeletons, progress bars, spinners.
- Empty, no-results, offline, error, success, warning, and permission states.
- Toasts, snackbars, banners, alerts, notification centers, confirmation views.
- Disabled, read-only, selected, checked, invalid, valid, focused, hovered,
  active, pressed, expanded, collapsed, and dragging states.

**H. Overlays and layered UI**

- Modal, dialog, alert dialog, drawer, sheet, popover, tooltip, dropdown.
- Backdrop, lightbox, image viewer, preview panel, context menu, command palette.
- Nested overlay behavior, focus order, dismiss behavior, z-index, scroll lock.

**I. Media, files, and rich content**

- Images, logos, illustrations, icons, SVG, canvas, video, audio, embeds.
- File previews, PDF/document viewers, galleries, thumbnails, QR/barcodes.
- Media controls, captions, transcripts, alt text, aspect ratio, loading states.

**J. Decorative and structural styling**

- Backgrounds, gradients, patterns, dividers, borders, corner radii, shadows.
- Focus rings, outlines, separators, overlays, masks, pseudo-elements.
- Color tokens, typography tokens, spacing tokens, elevation and z-index scales.
- Responsive rules, themes, density modes, animation and transition rules.

**K. UI-affecting scripts**

- Click, submit, input, change, key, pointer, touch, drag, and scroll handlers.
- State stores, reducers, context providers, reactive bindings, watchers.
- Client-side validation, route guards, lazy loading, hydration, render logic.
- Timers, intervals, observers, event subscriptions, animation loops.
- API calls, optimistic updates, error recovery, cancellation, cleanup/disposal.

### 4.8 Inspect every element using a consistent per-element protocol

For each `EL-###`, record the checks that apply. Do not treat an element as
passed because its component type passed elsewhere.

**Identity and existence**

- Is the element present where the information architecture and screen state
  require it?
- Is it missing, duplicated, unexpectedly repeated, or rendered in the wrong
  region?
- Does its text, icon, image, value, status, and destination match the source
  data and user task?
- Does the element have a clear semantic role and accessible name?

**Geometry and layout**

- Is its position and size intentional relative to its parent and neighbors?
- Does it align with the established grid, spacing system, and edge rhythm?
- Does it overlap, collide, clip, overflow, wrap unexpectedly, or create
  horizontal scrolling?
- Does it have enough room for realistic long text, localized labels, large
  numbers, validation messages, and dynamic content?
- Does it remain usable at the tested viewport and zoom level?

**Visual treatment**

- Are typography, font weight, line height, color, contrast, background,
  border, radius, shadow, icon scale, and spacing consistent with the design
  system and neighboring components?
- Is the visual hierarchy clear? Does the element attract more attention than
  its importance warrants, or disappear when it should be prominent?
- Does it look malformed, distorted, blurry, stretched, pixelated, or cropped
  in a way that removes essential content?
- Are visual decorations meaningful rather than random, redundant, or noisy?
- Are hover, focus, active, selected, disabled, loading, and error treatments
  consistent wherever those states apply?

**Content and meaning**

- Is the wording accurate, concise, consistent, and appropriate for the user?
- Are labels and status descriptions understandable without relying on color?
- Is information duplicated, contradictory, misleading, truncated, or stale?
- Are numbers, dates, currencies, units, and status values formatted correctly?
- Are placeholders clearly placeholders and not fabricated production data?

**Interaction and behavior**

- If interactive, can the element be activated using its intended input methods?
- Does it perform the action its label and affordance promise?
- Does it produce the expected navigation, state update, validation, persistence,
  download, upload, or feedback?
- Does it prevent duplicate submissions and handle pending states where relevant?
- Does it support keyboard, touch, and pointer input as applicable?
- Does it handle unavailable, invalid, delayed, interrupted, and failed outcomes?

**Accessibility and robustness**

- Is the native semantic element or appropriate role used?
- Is the accessible name, description, state, and relationship correct?
- Is focus visible and logical? Is focus obscured by sticky or fixed content?
- Does text reflow under zoom and text-spacing overrides?
- Does the control remain understandable in high contrast or forced-colors mode
  where applicable?

If an item does not apply, record `N/A` with a short reason. If the result
cannot be inspected, use `BLOCKED` or `NOT INSPECTED`, not `PASS`.

### 4.9 Evaluate visual quality using explicit criteria

The user may describe a screen as ugly, weird, awkward, cluttered, inconsistent,
or unprofessional. Convert such observations into reproducible findings. Do
not rely on an unexplained aesthetic opinion.

Evaluate each screen and relevant element against the project's existing
`design.md`, `DESIGN.md`, design tokens, brand guide, reference implementation,
and established patterns. If no design direction exists, assess basic usability,
readability, consistency, and layout integrity without inventing a brand style.

Use these visual quality dimensions:

1. **Visual hierarchy:** the most important information and actions are clearly
   identifiable; secondary content does not compete with primary tasks.
2. **Composition and balance:** elements have intentional relationships and
   proportions. Do not force perfect symmetry, equal card sizes, or identical
   column patterns. Do not introduce random asymmetry merely to look creative.
3. **Alignment:** edges, baselines, columns, labels, controls, and content groups
   follow a coherent alignment system.
4. **Spacing and density:** padding, gaps, and whitespace separate related and
   unrelated content appropriately. Avoid both cramped content and unexplained
   empty areas.
5. **Typography:** type scale, weight, line length, line height, wrapping, and
   hierarchy support scanning and reading.
6. **Color and contrast:** colors have consistent semantic roles and meet the
   applicable contrast requirements. Avoid accidental color variation.
7. **Component consistency:** components that serve the same purpose share
   consistent structure, sizing, states, and behavior unless a documented
   contextual difference justifies variation.
8. **Decoration restraint:** badges, labels, dots, separators, icons, shadows,
   gradients, borders, and animation carry meaning or a documented design role.
   Remove decorative noise, duplicate branding, meaningless labels, and random
   separators.
9. **Content integrity:** text and data fit their containers, remain legible,
   and accurately describe the actual feature or state.
10. **Brand fit:** visual decisions align with the actual product identity and
    supplied design direction instead of generic template styling.
11. **Responsive composition:** hierarchy and relationships adapt intentionally
    to viewport changes, instead of merely shrinking or breaking.
12. **Perceived affordance:** controls look interactive when they are interactive
    and static content does not misleadingly look like a control.

A visual finding must include the observed condition, location, affected element
IDs, viewport, UI state, screenshot or other evidence, expected result or design
criterion, impact on users, and a reproducible explanation. Avoid findings such
as "the page looks bad" without specifying why.

### 4.9.1 Dashboard and enterprise application review

For admin panels, ERP/SIM systems, multi-module portals, and data-heavy applications, add a dashboard-specific review using `kurasi-ui/references/dashboard-and-enterprise-application-design.md` when available. Inspect the whole shell and page composition, not only individual cards. At minimum, record evidence for:

- Sidebar/navigation hierarchy, active destination, role/scope visibility, and useful global utilities.
- Page title, breadcrumb/context, period or unit scope, filters, and primary actions.
- First-viewport focal point and whether large regions contain enough useful information to justify their size.
- Variety and consistency of module anatomy; repeated full-width outline panels and identical module tiles are craft gaps when they obscure hierarchy.
- KPI values, units, time periods, chart purpose, legends, table structure, task queues, and truthful empty/unavailable states.
- Brand identity, typography hierarchy, surface/depth treatment, and detail quality throughout the full page—not just the top banner.
- Responsive transformations of the shell, filters, metrics, tables, and chart regions at desktop, intermediate, tablet, and phone widths.

When the user asks for a polished/custom dashboard or provides a visual benchmark, apply the reference's 1–5 dashboard scorecard. Scores require rendered screenshots and human observation; automated DOM or CSS checks cannot assign art-direction quality. A score below the reference's minimum gate is a craft finding, not a functional pass.

Do not reject a design solely because it is asymmetric, dense, colorful, minimal,
rounded, or uses a particular visual technique. Judge it against content needs,
brand direction, usability, consistency, and the criteria above.

**Common visual anomaly checks:** explicitly look for duplicate logos or
application names; repeated page titles or subtitles; breadcrumbs that repeat
other navigation labels; badges with no status or information value; fake
notification counts or status dots; arbitrary bullet/vertical separators;
icons that add no meaning; repeated card wrappers; cards nested inside cards
without a hierarchy reason; identical card grids used for unrelated content;
randomly varying card sizes; forced perfect symmetry; random asymmetry; broken
alignment; inconsistent margins; oversized empty areas; cramped text; orphaned
labels; clipped values; inconsistent button heights; unrelated icon styles;
random colors; gradients, glows, shadows, or rounded surfaces used everywhere;
low-contrast muted text; decorative bars and separators; fake chart values;
placeholder content that looks real; and floating controls that cover content.

These are inspection prompts, not automatic bans. For each suspected anomaly,
record what is duplicated, inconsistent, misplaced, misleading, unreadable, or
unusable; identify the affected element IDs; compare it with the actual design
reference or task hierarchy; and explain the user impact. A badge, dot, divider,
card, or asymmetrical layout may pass when it communicates real information or
serves a coherent design purpose.

### 4.9.2 Landing-page and marketing-site review

For public-facing landing pages, product websites, campaign pages, and service sites, use `kurasi-ui/references/landing-page-and-marketing-site-design.md`. Review the entire visitor journey, not only the first viewport. Record rendered evidence for:

- Audience, positioning, primary conversion goal, and credibility of the value proposition.
- Hero composition, dominant message, visual anchor, media crop, navigation, and primary action.
- Narrative flow, section purpose, content ordering, rhythm, and meaningful variation in page composition.
- Authentic proof, projects, portfolios, case studies, testimonials, partner marks, and statistics. Verify each claim and asset; do not accept fabricated social proof.
- Contextual anatomy of feature/service blocks, project items, pricing panels, testimonial presentations, contact forms, and CTA regions.
- Typography, brand identity, imagery quality, surface/depth, section transitions, motion, and finishing details beyond the hero.
- Working navigation, menus, CTA destinations, forms, validation, loading/submission/error/success states, and keyboard/touch equivalence.
- Responsive art direction at desktop, intermediate, tablet, and phone widths; do not accept a page that simply stacks every section into identical cards.

Apply the reference's 1–5 scorecard only after rendered inspection. A static screenshot of the hero or a successful build is insufficient to pass a full-site quality review.

### 4.9.3 Context-designed component review

For each key component family, use `kurasi-ui/references/context-designed-component-craft.md`. Inspect at least one rendered instance and all relevant states. Record:

- Its task, content anatomy, visual concept, and reason for any variants.
- Whether cards, forms, tables, buttons, navigation, filters, and specialized elements have appropriate, differentiated anatomy rather than one repeated generic recipe.
- Whether form grouping, field widths, contextual help, validation, and submit outcomes fit the workflow.
- Whether data views preserve row identity, scan hierarchy, alignment, filtering, row actions, and responsive behavior.
- Whether the component remains coherent with the product design system while still reflecting its distinct purpose.
- Whether creativity improves clarity and recognition without becoming random decoration or reducing accessibility.

A component-craft finding must identify the component instance, state, viewport, screenshot/evidence, observed anatomy, expected task-specific behavior, and user impact. Do not mark a component visually polished based only on its DOM structure or source classes.

### 4.10 Audit CSS, styles, design tokens, and rendered appearance

Inventory the style sources that actually affect the application. Do not stop at listing stylesheet filenames:

- CSS, SCSS, Sass, Less, CSS modules, CSS-in-JS, utility classes, component
  libraries, theme files, design tokens, and framework configuration.
- Global resets, base styles, typography, color systems, spacing scales,
  breakpoints, z-index layers, shadows, borders, and radius tokens.
- Media queries, container queries, pseudo-classes, pseudo-elements,
  transitions, keyframes, transforms, filters, and responsive overrides.
- Inline styles and dynamic styles derived from component state or data.

For every stylesheet, theme file, style module, design-token file, and utility
configuration, create an inventory record. Then give each active selector/rule
block that affects an in-scope screen a `STYLE-###` reference, including rules
inside media/container queries, state selectors, pseudo-elements, and dynamic
style branches. Record the source path and line (when available), selector,
declarations or property group, applicable viewport/state, and every affected
`EL-###` instance. A selector matching 40 rendered controls must be linked to
those 40 element IDs or an explicitly machine-generated element list.

Inspect the relevant computed-style properties for **each rendered element
instance**, not a small visual sample. A browser snapshot helper is available in
`references/ui-dom-audit-playwright-example.md` when Playwright is already part
of the project. Capture the actual UI instances at each declared viewport and
state combination. If a property is not relevant to an element, record `N/A`
with a reason rather than silently omitting that check.

Check for:

- Conflicting, duplicated, overridden, stale, unused, or unexpectedly broad
  selectors and utility classes.
- Arbitrary values that break the project's spacing, type, color, radius,
  sizing, or elevation system.
- Specificity conflicts, unexpected inheritance, incorrect stacking contexts,
  z-index collisions, and clipping caused by overflow rules.
- Fixed dimensions, absolute positioning, viewport units, and minimum widths
  that break real content or responsive behavior.
- Missing, inconsistent, or invalid hover, focus, active, disabled, selected,
  invalid, loading, and reduced-motion styles.
- Theme mismatches, dark/light mode regressions, contrast failures, and state
  colors that rely on hue alone.
- Font-loading shifts, late-loaded media, and layout shifts caused by dynamic
  styles or content.
- Animation that is excessive, distracting, continuous without purpose,
  or not adapted to `prefers-reduced-motion`.

Do not claim every CSS rule is visually correct merely because the stylesheet
parses. Static inspection checks syntax and structure; browser rendering checks
computed styles and actual layout; screenshot review checks perceived output.
Use all three where the tools are available.

**One-by-one style rule:** every active in-scope rule block must be inventoried
and mapped to affected element instances. Every in-scope rendered element must
receive a computed-style review for the relevant property groups: box/layout,
spacing, typography, color/surface, visibility/stacking, interaction affordance,
and motion. Shared declarations may reuse one source-rule record, but every
rendered instance retains its own element-level result. For a huge generated
stylesheet, use a machine-generated rule/selector inventory plus explicit review
of active rules and all matching elements. Report rules or elements that could
not be resolved as `BLOCKED` or `NOT INSPECTED`; do not claim exhaustive style
coverage from checking only the design tokens or a few components.

Also identify style rules that appear unused or unreachable. Do not delete them
solely because a static search found no reference; dynamic class construction,
framework scanning, templates, and runtime states may use them. Confirm before
removing.

### 4.11 Audit UI-affecting JavaScript and runtime behavior

Inventory every script source discovered in the project. Classify each as
UI-affecting, non-UI, build-only, test-only, or unknown. For every UI-affecting
module, create individual `JS-###` records for each relevant event handler,
state transition, async operation, observer, timer, route guard, and render/data
binding. Map each record to the screen and element IDs it affects, its trigger,
dependencies, side effects, cleanup behavior, and test scenarios. Explain
exclusions for scripts that do not affect the user interface.

Inspect and test:

- Event listeners and handler binding, including duplicate or missing binding.
- Component mounting, unmounting, hydration, re-rendering, and cleanup.
- State transitions, derived state, controlled inputs, and synchronization
  between UI, URL, local state, and backend state.
- Form submission, validation, debounce, throttling, cancellation, and prevention
  of duplicate actions.
- Fetch/XHR/API behavior, loading, success, empty, error, retry, and timeout UI.
- Navigation, route guards, browser history, query parameters, and deep links.
- Timers, intervals, observers, subscriptions, event buses, and animation loops.
- File handling, upload progress, preview, download, clipboard, print, export,
  and browser permission behavior.
- Console errors, unhandled promise rejections, failed resources, CSP errors,
  hydration warnings, and relevant network failures.
- Memory leaks, detached listeners, stale callbacks, and state updates after
  components have been disposed where relevant.

Every user-visible event handler or action must be connected to an `ACT-###`
record and an expected result. Test each actionable element instance, not only
the shared handler definition. Test each relevant UI-affecting script behavior
through its actual trigger and observable result. A source-level review of a
handler does not count as its runtime test. A handler unit test does not prove that the UI
control is wired correctly; a browser click does not prove the handler covers
all domain edge cases.

### 4.12 Execute one-by-one interaction testing

Create an interaction matrix for every actionable UI element instance. At
minimum, include:

- Element ID and screen ID.
- Visible label or accessible name.
- Semantic role and selector/locator.
- Expected action and destination or state transition.
- Preconditions, actor/role, and starting UI state.
- Pointer result.
- Keyboard result, where applicable.
- Touch result, where applicable.
- Actual result and evidence.
- Status and defect ID, if any.

Exercise each applicable control individually:

- Every link and navigation item: destination, route, active state, browser
  history, and direct-load behavior.
- Every button and icon button: action, loading, disabled, error, success,
  duplicate submission, and accessible name.
- Every form field: focus, input, type constraints, labels, validation,
  keyboard behavior, clear/reset, error recovery, and persisted value.
- Every dropdown, menu, tab, accordion, tooltip, popover, modal, and drawer:
  open/close, keyboard handling, focus, outside click where intended, Escape,
  nested behavior, and correct content/state.
- Every table row action, bulk action, filter, sort, pagination, and selection
  control: correct target record, result, and state after changes.
- Every file/media control: select, cancel, invalid type/size, progress,
  successful result, failure recovery, and preview/download as relevant.
- Every drag, reorder, slider, map, canvas, or gesture control: pointer/touch
  behavior and a non-drag alternative when required.

Never use a generic assertion such as "button is clickable" as proof that the
action works. Verify the resulting URL, state, data, feedback, or side effect.

If the same visible control appears on several screens, inspect and test each
instance in its own context. Shared implementation may reuse a helper test, but
record each instance's result separately. If a control is unavailable because
of permissions or data state, test the expected restricted/hidden/disabled
behavior and record the actor and state.

### 4.12.1 Inventory and test micro-interactions individually

Micro-interactions are part of the UI behavior inventory. For every in-scope actionable element and dynamic component state, record the applicable trigger, immediate acknowledgement, transition, outcome, failure/recovery behavior, accessibility equivalent, and evidence. Use `references/ui-interaction-matrix-template.md` and the shared component reference in `kurasi-ui/references/micro-interactions.md` when available.

Test applicable cases individually:

- Pointer hover only on devices that support hover; do not mark touch-only devices as failures for having no hover state.
- Keyboard `focus-visible`, activation, and focus movement.
- Pressed/active acknowledgement and click/tap cancellation behavior.
- Selected/current and expanded/collapsed states.
- Disabled and pending/loading state, including duplicate-action prevention.
- Success, validation error, server error, conflict, cancellation, retry, and recovery.
- Open/close transitions for menus, dropdowns, tabs, accordions, dialogs, drawers, and popovers.
- Copy, download, upload, import, export, and long-running job feedback.
- Motion timing, easing, clipping, layout shift, interrupted transition behavior, and cleanup where relevant.
- Reduced-motion behavior and equivalent information/feedback.
- Responsive touch behavior and keyboard behavior for the same control.

Do not test animation by relying on arbitrary fixed sleeps. Use observable state assertions, controlled clocks, animation test hooks, reduced-motion mode, or stable completion conditions. For screenshot capture, disable or control non-essential animation so screenshots are deterministic; separately capture motion evidence when motion quality is in scope.

A test that proves a CSS class exists does not prove that the user sees the correct feedback. A screenshot of a hover state does not prove keyboard or touch behavior. A click does not prove the expected outcome. Connect each result to the element ID and action ID.

### 4.13 Verify screens, states, and viewport combinations

A screen is not fully inspected from its default desktop screenshot alone.
Build a screen-state-viewport matrix based on the application and risks.

For each in-scope screen, consider applicable combinations of:

- Desktop, laptop, tablet, and phone viewport widths.
- Portrait and landscape orientation where supported.
- Default, loading, empty, populated, no-results, error, success, and offline
  states where applicable.
- Anonymous, authorized, unauthorized, and alternate roles where applicable.
- Default, hover, focus-visible, active/pressed, selected/current, disabled,
  pending/loading, expanded/collapsed, success, validation/error, cancellation,
  retry, and reduced-motion states for components that support them.
- Browser zoom and text enlargement, including 200% text resize and reflow
  checks appropriate to the project's accessibility target.
- Long labels, large values, localization, narrow content, and realistic
  data density.

Do not run the full Cartesian product of every possible state and viewport
without regard to relevance. Define equivalence classes and risk-based
combinations, but make each in-scope screen and each distinct component state
traceable. If the user explicitly requests exhaustive combinations, expand the
matrix and report the full execution scope. Never imply every theoretical
combination was tested when only selected representative combinations ran.

### 4.14 Perform visual regression and screenshot-based review

When browser or visual tooling is available, capture screenshots for each
in-scope screen at agreed viewport sizes and meaningful states. Use deterministic
fixtures, stable fonts, controlled animations, and predictable time to reduce
false diffs.

Use the project's existing visual regression tool if present. Do not install a
new hosted visual service or upload private application screenshots without
authorization.

For screenshot comparisons:

1. Record route, commit, browser, viewport, device scale factor, theme, role,
   state, fixture, and capture time.
2. Compare against an approved baseline or design reference, not an arbitrary
   screenshot from an unrelated product.
3. Review each diff. Distinguish meaningful UI defects from expected dynamic
   content, anti-aliasing, font rendering, timestamps, and animation noise.
4. Do not automatically accept all diffs or lower thresholds to hide defects.
5. Attach before/after images or diff artifacts to findings.
6. Inspect the full page and important cropped regions; do not rely only on a
   thumbnail or image similarity percentage.

A screenshot diff is a signal, not a verdict. Pixel-perfect comparison may be
inappropriate for dynamic content, cross-platform font rendering, responsive
reflow, or deliberately fluid layouts. Combine visual diffing with human review
and DOM/computed-style evidence.

### 4.15 Evaluate UX and task completion, not appearance alone

For each critical workflow, verify whether users can understand and complete the
task without confusing or unnecessary steps. Evaluate:

- Information architecture and whether page structure matches user tasks.
- Navigation clarity, location awareness, and consistency.
- Label clarity, terminology, instructions, and action predictability.
- Form order, required-field clarity, validation timing, and error recovery.
- Feedback after actions, including waiting, success, failure, and cancellation.
- Prevention of destructive mistakes and clarity of confirmations.
- Discoverability and consistency of controls.
- Cognitive load, information density, duplicate information, and avoidable
  user effort.
- Empty, first-use, no-results, and permission-denied guidance.
- Keyboard, pointer, touch, assistive technology, zoom, and reduced-motion
  paths relevant to the product.

For critical workflows, record the task, actor, starting point, steps, expected
completion, actual completion, blockers, extra steps, and evidence. Do not infer
real user satisfaction or usability success from automated tests alone. Formal
usability claims require observed user research or an appropriately defined
study.

### 4.16 Use the right tooling without creating unnecessary dependencies

First inspect existing tools and scripts. Use the project's current ecosystem
where it can provide credible evidence. Tool choices may include, when already
available or justified:

- Browser automation: Playwright, Cypress, WebdriverIO, Selenium, or framework
  native browser tests.
- Component tests: Testing Library, Vitest, Jest, Storybook test tooling, or
  framework-native component test utilities.
- Accessibility automation: axe-core, browser accessibility inspectors, or
  equivalent tools.
- Visual regression: the project's approved screenshot/diff tooling.
- Styling and static checks: lint, stylelint, type checking, CSS parsing, build
  analysis, and framework-specific diagnostics.
- Runtime inspection: browser console, network panel, performance traces, DOM
  snapshots, computed styles, and application logs.
- Manual review: human inspection of screenshots, interaction sequences, and
  task flows.

Do not install all listed tools. Do not choose a tool because it is popular.
Select the smallest toolset that covers the identified risks and fits the stack.
Record tool version, configuration, browser, viewport, and limitations.

A screenshot generator, linter, build command, axe scan, or component render
alone cannot prove the whole UI is correct. Use complementary evidence.

### 4.17 UI-specific status and completion rules

Track UI results separately from feature/business-logic results. A page-level
`PASS` requires all required UI element instances, interaction scenarios, states,
and viewport checks in the declared scope to pass or be explicitly excluded
with a justified reason.

Use these UI-level statuses:

- `PASS`: the element/screen/state check was actually executed and met its
  expected visual, semantic, responsive, or interaction criteria.
- `FAIL`: an observed defect violates a defined expectation or criterion.
- `PARTIAL`: some required checks passed, while other required checks remain
  unexecuted or unresolved.
- `BLOCKED`: the required browser, environment, data, permission, device, or
  reference asset was unavailable.
- `NOT INSPECTED`: the item was identified but no adequate inspection occurred.
- `N/A`: the check does not apply, with a recorded reason.

A page can have passing backend tests and still fail UI QA. A component can
render successfully and still fail because it is visually malformed,
inconsistent, inaccessible, clipped, misleading, or non-functional.

Do not combine visual, interaction, accessibility, responsive, and runtime
checks into one unexplained green status. Report each dimension separately and
then derive the screen-level outcome from its required checks.


---

### 4.18 Assess visual craft, design maturity, and motion quality

When applicable, include the dashboard scorecard, landing-page scorecard, and component-level craft gate. Do not merge these into one generic visual score: application shells, public marketing narratives, and individual component families have different acceptance criteria.

Functional correctness and absence of visual defects do not prove that an interface is well designed. When the application has a UI, assess both **conformance** (does it work and follow the design rules?) and **craft** (does the rendered result achieve the quality and character the brief asks for?).

Do not turn subjective taste into a fake automated score. Use the criteria below as a structured human review supported by screenshots, running-page inspection, design references, and recorded observations. Automated scans can find measurable defects, but they cannot independently decide whether the art direction is effective.

#### Visual craft dimensions

Score each applicable dimension from 1 to 5 and attach evidence:

| Dimension | 1: weak | 3: acceptable | 5: highly considered |
|---|---|---|---|
| Art direction | No recognizable direction; default framework/template look | Coherent direction but limited character | Distinctive direction clearly tied to product and audience |
| Hero/focal composition | Generic or unclear focal point | Main message and visual anchor are understandable | Memorable, balanced composition with a deliberate relationship between message and media |
| Typography | Default hierarchy, awkward wrapping, inconsistent scale | Readable and consistent | Strong type pairing/scale, refined measure, line breaks, weight, and rhythm |
| Section rhythm | Same section pattern repeated without reason | Some useful variation | Narrative pacing and composition change intentionally with content |
| Surface and depth | Flat/default or effects stacked randomly | Coherent surfaces with adequate hierarchy | Refined layering, texture, contrast, borders, and depth used with restraint and purpose |
| Color and identity | Generic palette or inconsistent semantics | Coherent palette | Memorable, accessible color language aligned to the actual identity |
| Motion and interaction finish | Static despite a motion brief, or random/excessive effects | Useful feedback and a few coherent transitions | Consistent choreography, responsive micro-interactions, and meaningful continuity, with reduced-motion support |
| Component polish | Default components, uneven spacing, inconsistent states | Consistent components with some refinement | Carefully tuned proportions, states, details, and behavior across instances |
| Media and asset treatment | Missing, irrelevant, distorted, or poorly cropped assets | Relevant assets with adequate placement | Art-directed use of supplied/verified assets, crop, layering, responsive treatment, and loading |
| Responsive composition | Desktop shrunk or mobile card-stack fallback | Usable reflow | Each viewport feels intentionally composed while retaining product identity |

A score of 1 or 2 in a dimension explicitly requested by the user is a design-quality finding. A polished outcome does not need to score 5 in every dimension. Do not average away a critical weakness such as unreadable typography, broken layout, or absent requested motion.

#### Distinguish defects from craft gaps

- **Defect:** a measurable or observable failure, such as overlap, clipped content, wrong asset, dead control, broken transition, inconsistent token, unreadable contrast, or layout shift.
- **Craft gap:** the page works but feels generic, unfinished, static despite a motion brief, compositionally repetitive, weakly art-directed, or visually indistinguishable from an uncustomized framework demo.
- **Preference difference:** a valid design choice that differs from reviewer taste but still meets the brief, brand direction, usability, and consistency. Do not report personal preference as a defect.

For every craft gap, describe the exact region, screenshot/viewport, what is weak, the requirement or design direction it misses, the effect on the experience, and a concrete improvement direction.

#### Before/after visual comparison

When comparing variants:

1. Use the same content, asset set, viewport, browser, state, and interaction path wherever the experiment intends a controlled comparison.
2. Do not intentionally degrade or sabotage the baseline. The baseline must represent a fair implementation without the skill under evaluation.
3. Do not count a changed color, badge, button label, or decorative flourish as meaningful improvement when the skill claims to improve composition, motion, usability, or visual finish.
4. Evaluate the intended contribution of the tested skill. A documentation skill should be demonstrated through documentation quality; a code-comments skill through source-comment quality; QA through coverage, assertions, and evidence. Do not expect those skills to produce arbitrary visual redesign.
5. Capture full-page and focused screenshots where useful, plus short recordings for interaction/motion comparisons when the tooling supports them.
6. Compare visual hierarchy, compositional variation, typography, media treatment, component polish, motion, responsive behavior, and interaction feedback.
7. Record improvements, regressions, unchanged areas, and attribution limits. Do not say a skill caused a difference if other variables changed.

#### Motion review

When motion is included or requested, inspect the running interface rather than relying on CSS/JS inspection alone. Record:

- Trigger and purpose of each meaningful motion pattern.
- Initial and final states.
- Duration/easing behavior where relevant.
- Whether controls remain immediately usable.
- Whether layout shifts or content becomes hidden.
- Whether reduced-motion mode provides an equivalent experience.
- Whether motion is consistent across mouse, keyboard, and touch interactions.

Do not reward motion volume. Reward choreography, clarity, timing, continuity, and restraint relative to the brief.

### 4.19 Review micro-interaction quality and consistency

Review interactions as part of each rendered component instance, not only as a shared component definition. Check whether feedback is prompt, truthful, proportional, consistent, and useful for the current task.

Evaluate:

- Immediate acknowledgement after activation.
- Consistency of timing/easing across equivalent controls.
- Distinction between hover, focus-visible, pressed, selected, disabled, and pending states.
- Correct relation between visual state, accessible state, and backend state.
- No false success, invented progress, duplicated toasts, or lingering loading states.
- Motion does not obscure text, delay task completion, cause layout instability, or prevent cancellation.
- Reduced-motion behavior preserves the same function and feedback.
- Touch and keyboard paths provide equivalent control and state understanding.
- Animations and timers are cancelled or cleaned up when the component or operation ends.

A micro-interaction may be classified as:

- **Functional defect:** action/state does not work or state is false.
- **Accessibility defect:** state cannot be perceived or operated through a required input/assistive path.
- **Visual/motion defect:** timing, transition, or feedback is inconsistent, distracting, clipped, or visually broken.
- **Craft recommendation:** functional behavior is correct but could be refined. Do not mislabel subjective preference as a verified defect.

Record screenshot/video/trace evidence when available. Distinguish measured timing from subjective observation and do not report frame rate or latency values unless measured.

### 4.20 Detect superficial reskins, boxification, and template substitution

A visual audit must identify when a UI has only changed its surface styling while retaining the same generic template. Do not mark visual improvement merely because colors, border radii, card corners, or badge shapes differ.

Inspect every in-scope screen for the following:

- **Boxification:** every section, text block, metric, feature, or metadata item is wrapped in a repeated card/panel without a grouping or interaction reason.
- **Shape substitution:** a pill badge becomes a square badge, a rounded card becomes a sharp rectangle, or an outlined box replaces a decorative label without fixing the underlying semantic or composition problem.
- **Template persistence:** identical heading + icon + paragraph card grids are repeated across unrelated sections or modules.
- **Surface-only reskin:** the primary color, shadow, border, or radius changes but typography, composition, component proportions, page rhythm, and interaction remain generic.
- **Default-library appearance:** an unmodified Bootstrap, Preline, Tailwind, or other component-library demo is presented as a custom final product when bespoke design was requested.
- **False craft through decoration:** more gradients, blur, glow, animation, badges, icons, or background shapes are added without improving hierarchy, task completion, identity, or comprehension.
- **Lifeless interaction:** controls have no immediate acknowledgement, no meaningful state transition, inconsistent timing, or no truthful completion/recovery feedback.

For each finding, record page/screen ID, component/element ID, screenshot or DOM evidence, what is merely cosmetic, why the current treatment is weak, and a concrete redesign direction. Recommend changing information hierarchy or composition when that is the real issue; do not prescribe another arbitrary shape.

**Visual comparison protocol:**

1. Capture before and after using equivalent viewport, content, state, and browser conditions.
2. Compare information architecture, composition, typography, component anatomy, surface language, media treatment, and motion separately.
3. Record whether changes are structural, visual-system-level, component-level, or merely cosmetic.
4. Do not award a visual improvement based only on color, radius, border, shadow, or badge replacement.
5. If the result cannot be rendered and inspected, mark visual quality `NOT VERIFIED`.

Use the visual craft scorecard in `kurasi-ui/references/visual-craft-and-component-design.md` when available. Do not force a visual redesign on a non-visual skill's output; evaluate Docs Writer, Code Comments, Laravel backend, and QA artifacts according to their actual deliverables.
