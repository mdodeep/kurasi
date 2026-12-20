# Responsive patterns by surface

Read the relevant sections for the declared scope. Paths starting with `references/` are relative to this skill directory. Other Kurasi skill paths start at the installed skills directory.

## Contents

- 4. Containers, grids, and composition
- 5. Typography and content resilience
- 6. Navigation and application shell
- 7. Dashboard and data-heavy interfaces
- 8. Forms and data entry
- 9. Touch, pointer, and gesture behavior
- 9.1 Touch micro-interactions and responsive motion
- 10. Overflow, scrolling, and viewport sizing
- 11. Mobile dialogs, dropdowns, calendars, and overlays

## 4. Containers, grids, and composition

### 4.1 Fluid containers

- Prefer fluid width with sensible maximum widths over hard-coded page widths.
- Ensure flex and grid children can shrink when appropriate; check `min-width: 0` on constrained children where intrinsic content otherwise forces overflow.
- Use `minmax()`, fractional tracks, wrapping, and content-aware sizing when supported by the current layout system.
- Fixed dimensions are acceptable for items with a real intrinsic or interaction requirement, such as an icon hit area, compact control, or known thumbnail ratio. They must not force page overflow.
- Do not use `width: 100vw` inside containers where it can include scrollbar width and exceed the available content area. Prefer container-relative sizing when appropriate.

### 4.2 Grid selection

- Choose the number of columns from the minimum usable width of the content, not from a desire to fill every row.
- One column is often appropriate on narrow screens, but two columns can be better for compact, independent metrics or controls when the resulting text remains readable.
- Do not force a 12-column desktop grid onto a phone if it adds arbitrary spans without improving the content structure.
- Do not force every item to have equal height or width. Equal sizing is appropriate only when items are genuinely comparable and equal dimensions improve scanning.
- Avoid a bento mosaic as a default responsive strategy. Use it only when different content priorities genuinely require different areas.

### 4.3 Symmetry and asymmetry

- Preserve consistent alignment for related items, repeated controls, form fields, table columns, and navigation.
- Do not mirror unrelated content solely to make the grid symmetrical.
- Do not create random asymmetry by using arbitrary offsets, negative margins, absolute positioning, overlapping cards, or uneven gaps.
- On smaller screens, prioritize reading order and action reachability over preserving the exact desktop geometry.
- Use visual variation only to express hierarchy or content differences, not to fill empty space.

### 4.4 Reflow order

- Preserve semantic and logical reading order by default.
- Change visual order only when it improves the task flow and does not create a mismatch between visual order, DOM order, and keyboard focus order.
- Do not move actions away from the content they affect without a clear interaction reason.
- Avoid CSS `order` or grid-area reordering that causes keyboard users to encounter controls in a confusing sequence.

### 4.5 Spacing and dimensions

- Use the spacing scale defined by the existing design system.
- Reduce large desktop gutters and section padding on narrow screens in deliberate steps, not by arbitrary per-component values.
- Do not compress spacing so tightly that controls touch, text becomes crowded, or groups lose separation.
- Do not preserve large desktop hero heights or 96px/128px section padding on a phone without a specific content reason.
- Keep control hit areas usable even when surrounding visual spacing is reduced.

## 5. Typography and content resilience

- Preserve the project's typography scale and hierarchy. Use fluid typography such as `clamp()` only when it improves scaling and remains bounded at small and large widths.
- Do not make body text tiny to fit more content. Reflow, wrap, or change presentation instead.
- Ensure headings, breadcrumbs, identifiers, email addresses, URLs, long organization names, and user-generated text wrap safely.
- Use `overflow-wrap: anywhere` or equivalent selectively for genuinely unbreakable strings; do not apply aggressive word breaking to all body text.
- Use truncation only when the full value remains available through a sensible detail view, tooltip, copy action, or accessible text. Do not truncate critical data without an alternative.
- Avoid fixed-height text containers that clip translations, validation messages, or long labels.
- Keep labels visible on form controls. Do not remove labels on mobile and rely on placeholder text alone.

## 6. Navigation and application shell

### 6.1 Header and branding

- Keep the same product identity and brand assets across breakpoints.
- Do not duplicate a logo, wordmark, application name, subtitle, or breadcrumb to fill mobile header space.
- If the logo already contains the full wordmark, do not add the same application name beside it unless the existing product specification explicitly requires both.
- Do not add decorative `•`, `|`, dots, status lights, badges, or labels to the mobile header to occupy unused space.
- Preserve essential account, search, and page actions. Move secondary actions into an accessible menu only when their discoverability and reachability remain clear.

### 6.2 Sidebar transformation

Choose the pattern based on the number of primary destinations, task frequency, and product architecture:

- A collapsible drawer can suit an application with a broad navigation tree.
- A compact top navigation can suit a small number of primary destinations.
- A bottom navigation can suit a few frequent, top-level destinations in a task-oriented mobile app.
- A persistent sidebar may remain appropriate on large tablets or landscape layouts.

Do not force a bottom navigation into every dashboard. Do not hide all navigation behind an unlabeled hamburger if key destinations become undiscoverable. Do not duplicate the full menu in multiple navigation regions without a real need.

### 6.3 Drawer and menu behavior

- Provide a clear trigger with an accessible name and visible state.
- Support keyboard operation, Escape to close, focus management, and focus return where applicable.
- On touch screens, the menu must open and close without hover.
- Ensure the drawer does not cover essential content without a clear dismiss path.
- Avoid nested menus that are difficult to operate on touch devices. Simplify hierarchy when possible without removing necessary destinations.

### 6.4 Sticky and fixed navigation

- Use sticky or fixed positioning only when persistent access materially helps the task.
- Keep fixed headers and bottom bars compact so they do not dominate the viewport.
- Reserve space for fixed elements; content, form actions, and the final list item must remain reachable.
- Respect device safe areas with `env(safe-area-inset-top)`, `env(safe-area-inset-bottom)`, and related values when needed.
- Do not use `position: fixed` as a shortcut for a layout that should flow normally.

### 6.5 Responsive enterprise application shell

For a multi-module dashboard or role-based portal, the mobile layout must preserve the information architecture without copying the desktop shell literally:

- Transform a desktop sidebar into a discoverable drawer or a deliberately reduced primary navigation. Preserve active location, group hierarchy, and the user's role/scope context.
- Keep the mobile top bar focused on identity, navigation trigger, and the most important global action. Move less frequent utilities into a clearly labeled menu instead of shrinking every desktop control into the header.
- Put page title, scope/period controls, and primary actions in a stable reading order. Allow actions to wrap or move into a menu without separating them from their context.
- Prioritize the main operational decision before secondary analytics. Reorder regions only when it supports the user's task; do not blindly preserve desktop DOM order when it produces a poor mobile workflow.
- Convert large KPI bands into compact two-column summaries or prioritized rows only when each value remains legible with its unit and comparison context.
- Keep chart labels and legends interpretable. Use a concise summary or an accessible data alternative when a chart cannot fit without becoming unreadable.
- Keep filters discoverable, applied-filter state visible, and reset/removal actions reachable.
- Do not turn every module into a full-width mobile card. Use compact navigation rows, grouped lists, accordions, or a purpose-built list/detail pattern where more suitable.
- At intermediate widths, check for the point where sidebar, toolbar, and content grid compete for space; do not test only one desktop and one phone width.

Mobile enterprise screens must feel intentionally recomposed, not like a desktop dashboard whose identical boxes were stacked vertically.

## 7. Dashboard and data-heavy interfaces

### 7.1 Dashboard cards and metrics

- Do not automatically turn every desktop KPI into a full-width card on mobile. Consider compact two-column metrics, a prioritized list, a summary row, or a single key metric based on readability and task importance.
- Keep labels and values associated when they wrap or reflow.
- Do not hide units, comparison periods, or qualifiers that change the meaning of a metric.
- Do not fabricate values or trend indicators to make a mobile dashboard look populated. Follow core data-truth rules.
- Avoid adding badges, decorative labels, or icons solely to distinguish every metric card.

### 7.2 Data tables

A desktop table should not be blindly squeezed into a phone width. Choose an intentional presentation:

1. **Responsive table:** retain important columns and permit a clearly bounded horizontal scroll region when comparing columns is central to the task.
2. **Priority columns:** show the fields needed for the primary mobile decision and provide access to secondary fields through row details or a meaningful expansion.
3. **List or record cards:** transform each row into a structured record view only when the fields remain clearly associated and the mobile task is better served by vertical scanning.
4. **Alternative view:** use a dedicated list or detail pattern when the table's wide comparison task is fundamentally unsuitable for a phone.

Requirements:

- Never create page-level horizontal overflow as a side effect of a wide table.
- If horizontal scrolling is necessary, contain it to the table region, make the scroll affordance discoverable, and preserve keyboard accessibility.
- Do not silently remove key columns or actions merely to fit the viewport.
- Keep row identity, status, and primary action understandable in the mobile representation.
- Avoid repeating every desktop column as a separate badge or decorative label inside a mobile card.
- Ensure pagination, filters, bulk actions, and row actions remain reachable and do not overlap.
- Test realistic long values, localization, and empty/loading/error states.

### 7.3 Charts and visualizations

- Choose a chart form that remains interpretable at the available width. A compact line chart may need fewer ticks; a detailed legend may move below the chart or become a selectable list.
- Do not shrink text or chart labels until they are unreadable.
- Keep essential units, context, and values available in an accessible alternative such as a summary or data table when needed.
- Avoid hover-only tooltips. Provide tap, keyboard, or persistent detail alternatives for important chart values.
- Do not force charts into fixed-height boxes that clip legends or axis labels.
- Use the chart library already present in the project where it meets the need. Do not add another chart package just for mobile behavior.

### 7.4 Filters and toolbars

- Group filters by task and priority. On narrow screens, a filter panel or disclosure can be more usable than a compressed row of tiny controls.
- Keep applied filter state visible and provide a clear way to remove or reset filters.
- Keep the primary action visible and move secondary actions into an accessible menu when appropriate.
- Avoid duplicate search fields or a desktop toolbar plus a redundant mobile toolbar.

## 8. Forms and data entry

- Reflow multi-column forms into a readable sequence where necessary, but keep logically related fields together when side-by-side entry remains comfortable.
- Preserve the same label, validation, helper-text, and required-field conventions across breakpoints.
- Make inputs and controls large enough to use with touch. Follow core R-03 and platform guidance; do not rely on a narrow visual border as the hit area.
- Use appropriate input types and `inputmode` values for numeric, email, telephone, and other specialized data.
- Ensure date pickers, select menus, autocomplete, tag inputs, and multi-select controls can be operated without hover and are not clipped by viewport edges.
- Keep validation messages adjacent to the relevant field and allow the form to grow naturally when messages appear.
- Do not place critical submit, save, or confirmation actions behind a fixed footer that covers form content or the keyboard.
- When a mobile keyboard opens, ensure the active field and its validation feedback remain visible and reachable.
- Avoid unnecessarily long multi-step forms. Use steps only when they reflect a real workflow or reduce meaningful cognitive load.

## 9. Touch, pointer, and gesture behavior

- Every hover-dependent interaction must have an equivalent touch and keyboard path.
- Aim for touch targets around 44 by 44 CSS pixels where practical. Treat this as a usability target (also aligned with WCAG 2.5.5 Target Size Enhanced, Level AAA), not the WCAG 2.2 AA minimum. WCAG 2.5.8 AA uses 24 by 24 CSS pixels with defined exceptions; see `kurasi-human/references/WCAG.md`. For visually compact controls, enlarge the hit area or provide enough separation and a clear accessible alternative.
- Keep adjacent touch targets sufficiently separated to reduce accidental activation.
- Provide visible active/pressed feedback; do not rely on hover styling for touch feedback.
- Do not use gesture-only actions for essential operations. Any swipe, drag, or long-press action must have a discoverable button or menu alternative.
- Do not hijack normal page scrolling for carousels, sliders, horizontal panels, or custom gestures.
- Drag-and-drop must have a tap/click alternative, such as a file picker or move controls.
- Do not assume a pointer, hover capability, keyboard, or touch screen is always present. Use capability queries only when they improve interaction behavior, not to infer the user's identity or device model.

## 9.1 Touch micro-interactions and responsive motion

Mobile interaction must not depend on hover. Every important pointer-hover affordance must have a touch and keyboard equivalent where the action is available.

- Provide a clear pressed state for buttons and tappable rows; use selected or expanded states for controls whose state persists after the tap.
- A tap must receive prompt acknowledgement. Do not wait for a long animation before starting navigation, validation, submission, or other work.
- Keep the interaction meaning consistent with desktop. Do not create a mobile-only color, icon, badge, or state vocabulary.
- Reduce movement distance, stagger, and layered transforms when a narrow viewport makes them distracting or expensive. Preserve the transition's purpose, not necessarily its desktop choreography.
- Do not use hover to reveal essential mobile actions. Use a visible action, contextual menu trigger, or an accessible disclosure pattern.
- Ensure drawers, sheets, popovers, and menus have discoverable open/close behavior, visible pressed/expanded state, and an unobstructed dismissal path.
- Avoid gesture-only interactions. Swipes, drags, and long-press actions need an appropriate button, keyboard, or single-pointer alternative.
- Do not add haptic feedback by assumption. Use it only when the platform, browser, product, and user permission model genuinely support it; never make haptics the only feedback channel.
- Respect `prefers-reduced-motion`. Keep useful state feedback, but replace large movement, parallax, and staged motion with immediate or low-motion transitions.
- Use `@media (hover: hover) and (pointer: fine)` for hover-only visual enhancements. Do not make functionality available only inside that media query.

For shared timing, easing, and component patterns, follow `kurasi-ui/references/micro-interactions.md` when available. This skill owns viewport and input-method adaptation, not a separate mobile motion design system.

## 10. Overflow, scrolling, and viewport sizing

### 10.1 Find the source of overflow

When horizontal overflow appears, identify the element causing it. Common causes include fixed-width children, unbreakable strings, tables, wide code blocks, absolute positioning, `100vw`, excessive min-content sizing, and translated content.

Do not apply `overflow-x: hidden` to `html` or `body` as a blanket fix. That hides content and focusable controls instead of correcting the cause. Use overflow clipping only when deliberate cropping is part of the component, such as an image thumbnail.

### 10.2 Scroll containers

- Prefer native scrolling and platform behavior unless the product has a concrete need for a custom scroll container.
- Keep horizontal scrolling local to the component that needs it; do not make the whole page scroll sideways.
- Do not hide scrollbars when their visibility is needed to communicate that more content exists.
- Use `overscroll-behavior` carefully. Do not prevent expected browser navigation or scrolling without a user-centered reason.
- Avoid nested scroll containers where a single page scroll is more predictable.
- Ensure focus navigation can bring off-screen controls into view.

### 10.3 Viewport units

- Avoid assuming `100vh` equals the visible mobile browser area. Browser chrome and virtual keyboards can change the usable viewport.
- Let content-driven sections use natural height by default.
- Use `svh`, `lvh`, or `dvh` only when the intended viewport behavior is understood and supported by the project's browser targets.
- A full-height screen or app shell must account for mobile browser chrome, safe areas, and keyboard behavior.
- Do not force every mobile page section to fill a viewport.

### 10.4 Images and media

- Images and media must not exceed their containing width unless intentional cropping is part of the design.
- Preserve useful aspect ratios and reserve intrinsic space to avoid layout shift, following core R-40.
- Use responsive image sources or appropriate sizing when the project supports them.
- Avoid loading desktop-sized assets on narrow screens when a smaller source is available and materially improves performance.
- Do not hide essential information inside images without a text equivalent.

## 11. Mobile dialogs, dropdowns, calendars, and overlays

- Keep overlays within the visible viewport and account for safe areas and virtual keyboards.
- Choose modal, drawer, popover, or full-page navigation based on the amount of content and task complexity.
- Large forms and detailed workflows often need a full page or a larger sheet rather than a tiny centered modal.
- Ensure dropdowns, date pickers, autocomplete menus, and tooltips do not render off-screen or behind sticky headers.
- Do not assume hover-triggered popovers work on touch devices.
- Make dialogs closable by an explicit control and Escape when applicable. Keep focus management consistent with the core accessibility rules.
- Avoid stacking dialogs. Prefer one clear interaction layer or a navigable detail screen.
- Keep primary and destructive actions visually distinct and reachable without accidental taps.
