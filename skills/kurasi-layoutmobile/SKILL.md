---
name: kurasi-layoutmobile
description: "Design and test responsive UI across phones, tablets, laptops, desktop and constrained containers. Use for reflow, Tailwind breakpoints, mobile navigation, touch, tables, overlays, zoom and preserving the primary task at changing widths."
allowed-tools: Read Write Edit Glob Grep
license: MIT
metadata:
  author: mdodeep
---

# Kurasi Responsive Layout

> Kurasi: Rules for AI Coding Agents. Responsive Layout and Mobile UX skill

> Part of Kurasi. Load this skill with `kurasi/SKILL.md` and `kurasi-ui/SKILL.md` for responsive interface work. The core owns the operating mode, purpose test, accessibility requirements, and Delivery Gate. The UI skill owns the broader design system, component, dependency, branding, and visual-consistency rules. This skill focuses on responsive composition, reflow, navigation, touch interaction, overflow, viewport behavior, and verification across screen sizes.

## 1. How to use this skill

- Load `kurasi/SKILL.md` first and `kurasi-ui/SKILL.md` for UI/UX implementation. Load `kurasi-human/SKILL.md` for accessibility-specific checks such as keyboard operation, zoom/reflow, focus visibility, target-size interpretation, and virtual-keyboard behavior. Use this skill whenever layout behavior must work across phone, tablet, laptop, and desktop widths.
- This is a supplemental skill. It does not renumber, replace, or weaken core rules such as R-03, R-32, R-35, R-39, or R-40.
- If a rule here appears to conflict with the core or the existing product, prioritize user requirements, functional completeness, accessibility, the established design system, and the least surprising experience. Explain material trade-offs.
- Do not treat any breakpoint, grid, navigation pattern, component, or package in this file as mandatory by default. Select only what solves the current screen's content and interaction needs.
- Inspect the actual repository before changing layout. Read the existing app shell, templates, styles, design tokens, routes, package manifest, and lockfile. Preserve established conventions unless the task requires a change.
- Do not create a separate mobile visual language. The mobile layout is a responsive expression of the same product design system, not a new theme with unrelated colors, icons, typography, badges, or component styles.

### Core principle

**Responsive design is intentional re-composition, not proportional shrinking.** The page must preserve the user's task, information hierarchy, and product identity while adapting to the available space.

A successful responsive layout is not necessarily symmetrical, asymmetrical, card-based, or minimal. It is the arrangement that makes the content understandable and operable at the current width.

- Avoid mechanical symmetry: do not force unrelated sections, cards, columns, and actions into equal sizes merely to make the page look balanced.
- Avoid arbitrary asymmetry: do not introduce random offsets, overlapping panels, strange order changes, irregular widths, or floating elements merely to look distinctive.
- Keep related elements aligned and predictable. Vary size or position only when it reflects real differences in importance, content, workflow, or available space.
- Do not turn every desktop component into a full-width mobile card by default. Choose between stacking, compact grouping, horizontal scrolling, list presentation, disclosure, or a purpose-built mobile arrangement based on the task.

## 2. Responsive design read

Before implementation, identify:

1. **Primary task:** what the user is trying to complete on this screen.
2. **Priority order:** which information and actions are essential, secondary, or optional.
3. **Content behavior:** which text, names, identifiers, numbers, and user-generated values can become long or unpredictable.
4. **Interaction mode:** pointer, touch, keyboard, screen reader, or a combination.
5. **Existing shell:** header, sidebar, breadcrumbs, content width, page gutters, footer, and shared navigation behavior.
6. **Supported range:** the actual narrowest and widest viewports the project needs to support, including embedded or constrained panels where relevant.
7. **Responsive transformation:** what should reflow, wrap, move, collapse, scroll, or remain visible at each content-driven transition.

Do not assume the user only uses a 375px phone or a 1440px desktop. Do not infer a required device list without product evidence. Test the continuous width range, including intermediate widths where content is likely to break.

## 3. Breakpoints and responsive strategy

### 3.1 Content-driven breakpoints

**Tell:** breakpoints are copied from a device list or added mechanically at familiar numbers, regardless of whether the content needs them.

**Why:** device dimensions change and viewport width alone does not tell whether a particular composition still works.

**Fix:** place breakpoints where the current composition stops meeting its content and usability requirements. Examples include a navigation row no longer fitting, a table becoming difficult to scan, a card reaching an unreadable width, or a form's paired fields becoming cramped. Existing framework breakpoints may be reused when they fit; do not invent new breakpoints just for novelty.

### 3.2 Avoid the two-state trap

**Tell:** the page has one narrow stacked state and one wide desktop state, with tablets and small laptops left to chance.

**Fix:** add intermediate transformations only where the content requires them. Some pages need two states; others need three or more. Do not add breakpoints that produce no meaningful improvement.

### 3.3 Mobile-first is a tool, not a dogma

For new components, simple mobile-first CSS is often easier to reason about: define a robust narrow layout, then enhance it as space becomes available. For an established desktop-first product, do not rewrite the whole styling architecture solely to satisfy a mobile-first slogan. Preserve the project's conventions and make the smallest maintainable change that delivers correct responsive behavior.

### 3.4 Avoid mobile-only patch layers

Do not append a large collection of unrelated overrides to hide symptoms. Group responsive rules with the component or use the project's established responsive organization. Refactor the underlying sizing or layout constraint when an override merely masks the real cause.

### 3.5 Do not overfit screenshots

A layout is not verified because it looks correct at one phone width and one desktop width. Resize gradually through the supported range and inspect the widths immediately before and after each breakpoint.

## 4–11. Apply the relevant responsive patterns

Read [responsive patterns](references/responsive-patterns.md) for the affected surfaces. Use §4–5 for grids, type and media, §6 for navigation, §7 for dashboards and data, §8 for forms, §9 for touch and motion, and §10–11 for viewport sizing, scrolling and overlays. Apply every relevant section before the verification protocol.

### Keep the task in view

- In a wide operational view, let the work area use available room. Give prose its own maximum measure. A narrow paragraph should not force a chart or schedule into the same column. Check for abandoned space when a sidebar is open or collapsed.
- On phones, keep the key object, status and next action together. For example, a flagged exam session can expand inline rather than requiring a trip across a wide table. Preserve headers, scroll context, selection and keyboard focus.
- For a landing page, verify headline wrapping, focal crop, action and the next section at actual size. Recompose a split layout when the content needs it. Shrinking a desktop mockup can make its only evidence unreadable.
- Compare narrow, intermediate and wide screenshots against the same user task. Include a constrained component inside a wide page. Record the first failing width and test just above and below the corrected threshold.

## 12. Responsive behavior of existing dependencies

The project dependencies are candidates, not obligations. Inspect the actual `package.json`, lockfile, and existing usage before importing or installing anything. Prefer the implementation already used by the application and avoid adding overlapping packages.

| Existing package/category | Responsive considerations |
|---|---|
| Tailwind CSS / Bootstrap | Follow the project's existing breakpoint and utility conventions. Do not mix competing layout systems casually. |
| DataTables / Grid.js | Use responsive configuration or a deliberate contained-scroll/list strategy. Do not squeeze every column into a narrow viewport. |
| FullCalendar | Select an appropriate mobile view, toolbar arrangement, and event density. Keep navigation and event details touch-accessible. |
| Flatpickr / Air Datepicker | Check popup positioning, keyboard behavior, touch input, and clipping near viewport edges. Native date inputs may be preferable on some mobile platforms. |
| Choices.js / Multi.js / Dual Listbox | Check menu width, option scrolling, keyboard navigation, touch selection, and whether the enhanced control is better than a native select on mobile. |
| ApexCharts / Chart.js / ECharts / Highcharts | Verify chart resizing, readable axes, legend placement, touch data inspection, and accessible summaries. Use the chart library already established in the project. |
| Dropzone / FilePond / Preline File Upload | Ensure file-picker alternative, touch operation, progress, error, cancellation, and upload state are visible. |
| Quill | Ensure toolbar controls remain usable, editor content wraps, and the virtual keyboard does not obscure the active editing area. |
| SweetAlert2 | Verify dialog sizing, button wrapping, focus, scroll behavior, and keyboard handling on small viewports. |
| Leaflet / GMaps / JSVectorMap | Reassess map control size, touch gestures, popup position, and whether the map should have a constrained height on mobile. |
| GSAP / Swiper / SortableJS / Dragula | Verify touch support and reduced-motion behavior. Never make drag or swipe the only way to complete an essential task. |
| Simplebar | Use only when justified. Confirm touch scrolling, keyboard focus, and scroll affordances are not degraded. |
| Shepherd.js | Ensure tour steps fit the viewport, do not cover their target, and can be skipped or exited. Do not force a tour on every user. |

Optional packages such as `@floating-ui/dom`, `focus-trap`, `interactjs`, `split.js`, `gridstack`, `body-scroll-lock`, `photoswipe`, and `hotkeys-js`, are not assumed to be installed. Verify package availability and need before use. Do not add a package merely to solve a straightforward CSS reflow problem.

## 13. CSS and implementation discipline

- Prefer CSS layout primitives for responsive behavior: Grid, Flexbox, wrapping, min/max sizing, intrinsic sizing, and media/container queries where supported.
- Use container queries when a component's available width matters more than the overall viewport, and only when compatible with the project's browser support and architecture.
- Use JavaScript for responsive behavior only when CSS cannot reasonably express the interaction or when application state genuinely changes.
- Do not use JavaScript to repeatedly measure and set widths that CSS can calculate.
- Avoid device sniffing and user-agent branching for ordinary layout decisions. Adapt to available space and input capabilities.
- Avoid arbitrary absolute positioning, negative margins, fixed widths, forced heights, and high z-index values as responsive repair tools.
- Avoid a long collection of one-off media-query overrides. Consolidate duplicated rules and keep component styles understandable.
- Do not add a new CSS framework or responsive utility library when the existing one is sufficient.
- Do not mutate source styles through external patch scripts. Implement changes in the actual source files, consistent with the core.

### Tailwind and component boundaries

Apply R-52 with `kurasi-ui`. Use the project's configured breakpoints. In Tailwind, unprefixed utilities apply at every width unless overridden. A prefix such as `sm:` starts at its configured minimum width. Check the loaded theme before assuming any pixel value.

With compatible v4, a parent using `@container` and a child using `grid grid-cols-1 gap-4 @md:grid-cols-2` respond to the space available inside a sidebar or panel. The viewport variant `md:` answers a different question. On older stacks verify container support or use the existing equivalent. See [responsive design](https://tailwindcss.com/docs/responsive-design).

Check library dialogs, menus and calendars in the actual portal target. Verify inherited theme, collision handling, safe areas, visual keyboard, scroll restoration and return focus. Resize with a menu already open. Ensure hidden desktop/mobile duplicates cannot both receive focus.

## 14. Common responsive AI-slop patterns

| Pattern | Why it fails | Required correction |
|---|---|---|
| Desktop shrunk to phone | Content becomes cramped and controls collide | Re-compose the layout around mobile task priorities. |
| Every card becomes full-width | Produces a very long, repetitive page and hides relationships | Choose compact grids, lists, or stacked groups according to content. |
| Perfectly equal mobile cards | Forces unrelated content into identical visual weight | Preserve meaningful hierarchy while keeping consistent component rules. |
| Random asymmetrical offsets | Breaks alignment and looks accidental | Align related elements; vary only for a real hierarchy or content reason. |
| Every section becomes a separate card | Adds borders and containers without improving grouping | Use plain sections, lists, tables, or cards only when they clarify relationships. |
| Hamburger for every screen | Hides navigation even when a simpler pattern would work | Select navigation based on destination count and task frequency. |
| Bottom navigation on every app | Consumes screen space and may not fit complex admin navigation | Use only for a small set of frequent primary destinations. |
| All table columns hidden | Removes decision-critical information | Choose priority fields and provide a deliberate path to secondary data. |
| Entire page scrolls horizontally | Makes the interface difficult to navigate | Contain horizontal scrolling to the component that requires it or reflow the content. |
| `overflow-x: hidden` bandage | Silently clips content and focus targets | Find and fix the overflowing child. |
| Fixed bottom action bar covers content | Obscures the final field or list item | Reserve space, respect safe areas, and test with the keyboard open. |
| All forms become one long column | Can create unnecessary vertical effort | Keep related fields grouped where usable; reflow only when needed. |
| Tiny controls to fit the screen | Reduces touch accuracy | Preserve practical hit areas and simplify secondary controls. |
| Hover-only menu or tooltip | Touch users cannot access the content | Provide tap and keyboard alternatives. |
| Swipe-only action | The operation is hidden and inaccessible | Provide a visible button or menu equivalent. |
| Every element has its own breakpoint | Makes layout fragile and hard to maintain | Use a coherent responsive system and component-level rules only where justified. |
| Every mobile section centered | Creates monotonous composition and weak scan hierarchy | Use alignment suited to the content; consistency does not mean centering everything. |
| Giant `100vh` hero | Pushes useful content below the fold and can mismeasure mobile viewport | Use content-driven height or a viewport unit only when the task needs it. |
| Duplicate mobile header branding | Wastes limited space and creates visual noise | Keep one coherent brand treatment across breakpoints. |
| Decorative mobile badges and dots | Adds noise to an already constrained interface | Keep only semantically meaningful status and metadata. |

## 15. Verification protocol

Responsive verification must be evidence-based. Do not claim that a layout works on mobile because the CSS contains media queries or because a single emulator screenshot looks plausible.

### 15.1 Inspect the viewport range

Test:

- The narrowest supported phone width.
- A typical phone width.
- A larger phone width.
- A narrow and a wide tablet width, where applicable.
- A small laptop or constrained desktop width.
- The normal desktop content width.
- Widths immediately before and after each breakpoint.
- Portrait and landscape where the product supports both.

Use actual project-supported ranges and browser tooling. The list above is a coverage guide, not a requirement to add breakpoints at specific device numbers.

### 15.2 Check realistic content

Use real application data where available, plus safe test fixtures for:

- Long names and organization names.
- Long emails, URLs, identifiers, and reference numbers.
- Localized labels and translated text.
- Large numeric and currency values.
- Empty and dense tables.
- Multiple validation messages.
- Long dropdown options and menu labels.
- Images with unusual aspect ratios.
- Loading, empty, error, disabled, permission, and success states.

Do not fabricate production content. Test fixtures must be clearly treated as test data.

### 15.3 Check interaction modes

- Touch: menus, drawers, dropdowns, date pickers, upload controls, charts, dialogs, and primary actions.
- Keyboard: logical Tab order, Enter/Space activation, Escape dismissal, visible focus, and access to horizontally scrolled content.
- Pointer: hover feedback where appropriate without making hover essential.
- Virtual keyboard: form fields, sticky actions, dialogs, and scroll position while typing.
- Reduced motion: no essential information or interaction depends on non-essential animation.

### 15.4 Check layout integrity

- No unintended page-level horizontal overflow.
- No clipped text, hidden controls, or overlapping content.
- No sticky or fixed element covering content.
- No duplicated logo, application name, page title, breadcrumb, badge, or mobile navigation.
- No random decorative separators, dots, or status indicators.
- No unexplained change in color, typography, radius, spacing, or component behavior between breakpoints.
- No layout that is mechanically symmetrical where the content hierarchy differs, and no arbitrary asymmetry.
- No essential information hidden just to preserve a screenshot composition.

### 15.5 Report honestly

Record which viewports, orientations, states, and interaction paths were actually tested. Distinguish browser execution from code inspection. If browser testing or a real device is unavailable, state the limitation; do not imply physical-device verification.

## 15.6 Preserve visual craft, rhythm, and motion on mobile

Responsive design must preserve the product's visual character. Do not interpret mobile optimization as reducing every page to a white background, one centered column, and a vertical stack of identical cards. For public-facing landing and marketing sites, also use `kurasi-ui/references/landing-page-and-marketing-site-design.md`; preserve hero art direction, section narrative, media, and differentiated component anatomy while re-composing for small screens.

- Recompose around the mobile reading order while preserving the important focal point, media, hierarchy, and product identity.
- Keep meaningful section variation. A hero, comparison, gallery, process, and data section may need different mobile compositions; do not convert all of them into the same card stack.
- Preserve image and video quality through deliberate crop, focal-point positioning, art-directed aspect ratios, and appropriate mobile alternatives. Do not hide all meaningful media simply to simplify the layout.
- Adapt overlaps and layered surfaces so they remain intentional and do not cover text or controls. Remove an overlap only when it no longer works at the narrow width.
- Preserve motion when it improves feedback or continuity. Adapt distance, duration, stagger, and trigger for touch and smaller screens rather than disabling all motion by default.
- Avoid heavy parallax, pinned sections, large background videos, or long scroll choreography when they impair performance or usability on mobile. Provide a lighter, static, or reduced-motion alternative when needed.
- Keep touch feedback visible: pressed states, selected states, drawer transitions, and meaningful progress should remain clear without hover.
- Do not make every mobile action full-width unless it improves touch use or layout clarity. Preserve sensible hierarchy between primary and secondary actions.
- Check the page at actual intermediate widths. A design that looks polished at 390px and 1440px may still break at 768px or around a content-driven breakpoint.

**Mobile craft review:** compare desktop and mobile side by side. Ask whether the mobile layout feels intentionally composed for its width, not like a compressed desktop or a generic responsive template. Keep the same design language while adapting its composition.

## 15.7 Preserve custom visual craft across breakpoints

Responsive work must preserve the product's visual identity and the design intent established by `kurasi-ui`. Do not solve a desktop composition by converting every region into the same full-width rounded or square card.

- Re-compose the information for the available width. The order, hierarchy, scale, and relationship between media and text may change when that makes the task clearer.
- Preserve distinctive typography, color roles, component variants, media treatment, and active-state language. Do not introduce an unrelated mobile theme.
- Avoid the default mobile transformation where every desktop feature, metric, navigation item, and content region becomes an identical stacked rectangle.
- Keep open editorial sections open when they remain readable. Convert to cards only when a bounded surface helps touch, grouping, selection, or scanning.
- Consider compact horizontal rails, progressive disclosure, tab/segmented navigation, detail sheets, table-to-list transformations, and reordered media/text layouts only when they support the task and accessibility.
- Retain the page's focal point at narrow widths. A large visual anchor may become a top/bottom composition, a crop, or a contained media region; do not simply hide it to make the page fit.
- Adapt motion distance, stagger, and sequencing for touch and reduced viewport constraints. Do not trigger hover-only effects on touch, and do not use parallax that interferes with scroll.
- Keep shared component state, timing, easing, and focus behavior aligned with the desktop system. Responsive adaptation must not invent inconsistent interaction semantics.
- Test real content lengths, long labels, localization, zoom, virtual keyboard, and all important states, not only empty placeholder cards.

**Mobile rejection test:** if the desktop page is made mobile by stacking every box in the same order, without rethinking hierarchy or interaction, the responsive design is not finished.

Use `kurasi-ui/references/visual-craft-and-component-design.md` for the shared anti-boxification and component-craft standard. For dashboards, admin panels, ERP/SIM systems, and data-heavy portals, also apply `kurasi-ui/references/dashboard-and-enterprise-application-design.md`; preserve its application-shell, hierarchy, and density decisions while re-composing for narrow widths.



## 16. Layoutmobile skill checklist


Run this checklist alongside the core Delivery Gate and the UI skill checklist. Mark an item as not applicable only when the screen genuinely does not contain that behavior.

### Content and composition

- [ ] Is the responsive layout based on the screen's real task and content priorities?
- [ ] Does the interface re-compose rather than merely shrink the desktop layout?
- [ ] Are breakpoints driven by content failures, not copied device labels?
- [ ] Are intermediate widths checked rather than leaving a tablet/small-laptop gap?
- [ ] Is the composition neither mechanically symmetrical nor arbitrarily asymmetrical?
- [ ] Are related items aligned consistently without forcing unrelated content into identical cards or columns?
- [ ] Does the mobile design remain consistent with the existing product identity and component system?
- [ ] Does mobile retain meaningful visual hierarchy and section rhythm instead of becoming an undifferentiated stack of cards?
- [ ] Do key components retain their purpose-specific anatomy on mobile instead of all becoming the same generic rounded rectangle? (R-50)
- [ ] For landing pages, do hero, media, proof, content sections, and conversion actions have intentional mobile art direction? (R-51)
- [ ] Are supplied images/video still used appropriately, with mobile-specific crop or fallback rather than being removed without reason?
- [ ] Is requested motion adapted for touch and smaller screens instead of being disabled by default?

### Navigation and interaction

- [ ] Is mobile navigation discoverable and appropriate to the number and frequency of destinations?
- [ ] Are branding, application name, header labels, badges, and separators free of duplication and decoration without meaning?
- [ ] Can every hover-dependent interaction also be accessed by touch and keyboard?
- [ ] Are touch targets practical and sufficiently separated?
- [ ] Do gesture-based actions have visible alternatives?
- [ ] Are drawers, dialogs, dropdowns, and date pickers operable and positioned within the visible viewport?
- [ ] Do fixed and sticky elements preserve access to the content beneath them?
- [ ] Do touch controls provide immediate pressed/selected feedback without relying on hover?
- [ ] Are transitions shortened or simplified where the mobile context needs it, while preserving meaning and reduced-motion behavior?
- [ ] Do menus, drawers, and sheets expose a clear open/close state and remain easy to dismiss?

### Data and content

- [ ] Are tables, charts, filters, forms, and records readable and usable at narrow widths?
- [ ] Are decision-critical fields preserved in mobile table or list presentations?
- [ ] Are long strings, localized text, large values, and validation messages handled without clipping?
- [ ] Are loading, empty, error, success, disabled, and permission states still understandable?
- [ ] Is no production data, metric, status, or notification invented to fill empty space?

### Technical and verification

- [ ] Is there no unintended page-level horizontal overflow?
- [ ] Is `overflow-x: hidden` not being used to conceal a layout defect?
- [ ] Are viewport units, safe areas, and virtual keyboard behavior handled where relevant?
- [ ] Are media dimensions and responsive sizing consistent with core R-40?
- [ ] Are responsive rules implemented using the project's existing CSS and component conventions?
- [ ] Have the relevant widths, breakpoint edges, orientations, states, and interaction modes actually been tested?
- [ ] Does the report distinguish what was tested from what was only inspected?

A page is not complete merely because it fits a phone screenshot. It is complete when the user's real tasks remain clear, reachable, and reliable throughout the supported viewport range.
