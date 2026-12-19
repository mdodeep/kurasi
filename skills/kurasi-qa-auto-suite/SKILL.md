---
name: kurasi-qa-auto-suite
description: "Comprehensive evidence-based QA/QC skill for applications. Use to inventory and test features, every in-scope UI screen and rendered element, UX workflows, component instances, visual states, responsive layouts, CSS/styles, UI scripts, frontend behavior, backend, API, database, integrations, security, and end-to-end flows. Build traceable test matrices, execute safely, diagnose defects and regressions, and report verified results. Not a substitute for requirements, production monitoring, authorized security testing, or a guarantee that software is defect-free."
allowed-tools: Read Write Edit Glob Grep Bash
license: MIT
metadata:
  author: mdodeep
---

# Kurasi QA Auto Suite

> A systematic, risk-aware, reproducible, and evidence-based QA workflow for AI coding agents.

Use this skill when auditing application quality, mapping features to tests, designing or implementing automated tests, running test suites, investigating failures, checking regressions, or preparing QA/QC reports.

This skill can operate independently. When the project has a UI, the UI/UX, responsive, and accessibility checks defined in this skill are still mandatory within the declared QA scope; they are not optional merely because other skills are not loaded. When available, consult `kurasi-ui` for design-system criteria, `kurasi-layoutmobile` for responsive expectations, and `kurasi-human` for detailed accessibility criteria. Use `kurasi-docs-writer` when substantial QA reports or project documentation must be maintained. These companion skills deepen the criteria; they do not replace element-level execution and evidence. For Laravel projects, consult `kurasi-laravel` for framework-version compatibility, Laravel-specific architecture, database, authorization, queue, deployment, and framework testing criteria.

The goal is not to maximize test count or produce a green summary. The goal is to provide credible, traceable evidence that every in-scope behavior and every discovered user-interface surface has been inspected and tested at the appropriate level. When an interface exists, QA must cover its screens, rendered component instances, visible elements, interactions, visual states, responsive behavior, styles, and UI-affecting scripts as well as the underlying application logic. Uninspected or unverified areas must remain visible in the report.

---

## 1. Operating principles

Apply these principles throughout every phase:

1. **Evidence before claims.** Every result must come from an inspection, command, assertion, measurement, or artifact that was actually produced.
2. **Traceability.** Connect each in-scope feature to its source implementation, expected behavior, test scenarios, test code, and execution result.
3. **Risk-based depth.** Spend more test effort on security boundaries, data integrity, critical workflows, and high-impact behavior. Do not apply an identical test recipe to every feature.
4. **Determinism.** Control data, time, environment, dependencies, state, and external effects so that tests can be repeated and diagnosed.
5. **Meaningful assertions.** Verify observable behavior and relevant side effects, not merely that code ran or an HTTP request returned a success status.
6. **Isolation and safety.** Use an isolated non-production environment. Never risk production data, credentials, payments, messages, or third-party services.
7. **Regression protection.** Preserve existing test intent and run appropriate regression tests after changes.
8. **Honest coverage.** Distinguish feature mapping, test execution, feature outcomes, and code coverage. Never use one metric as a substitute for another.
9. **No false confidence.** A passing test suite is evidence about the tested scope, not proof that the application contains no defects.
10. **Minimal, justified change.** Reuse the existing stack and test conventions. Add tools or restructure tests only when the current project has a demonstrable gap.
11. **UI is part of product quality.** When a user interface exists, do not limit QA to routes, APIs, or business logic. Inventory and inspect every in-scope screen and rendered element instance.
12. **Element-level traceability.** Each discovered actionable element and each visual element under review must have an individual inventory record, outcome, and evidence reference. Shared test code does not remove the need to record each instance.

### 1.1 What this skill does not authorize

This skill does not authorize destructive operations against production, penetration testing of systems outside the user's control, load testing against public services, use of real customer data, capturing or uploading private UI screenshots to an unapproved third-party service, or live payment and messaging transactions. Stop and report `BLOCKED` when a safe testing boundary cannot be established.

Do not claim regulatory, security, reliability, or performance conformance solely because a set of automated checks passes.

### 1.2 Scope and change intent

First determine whether the user asked for:

- **Audit only:** inspect and report; do not change application code or tests unless explicitly requested.
- **Test implementation:** create or improve tests, fixtures, test configuration, and supporting test utilities. Do not silently change product behavior to satisfy a test.
- **QA and remediation:** test the application and fix confirmed defects within the requested scope. Preserve existing user changes and report every product-code change.
- **CI integration:** add or adjust pipeline execution only when requested or clearly part of the task.

If the intent is reasonably clear, proceed without asking redundant questions. Ask only when a missing decision materially affects safety, scope, or expected behavior. Record assumptions that can be safely resolved from the repository.

---

## 2. Phase 0: inspect the project and establish a safe baseline

Do not edit files or run state-changing tests until the project and environment are understood.

### 2.1 Inspect repository state

Inspect the actual repository rather than assuming a framework or folder layout.

- Check the current Git branch and working tree, for example with `git status --short`.
- Identify user changes, untracked files, generated artifacts, and existing test work.
- Do not overwrite, reset, clean, stash, or revert user changes without explicit authorization.
- Identify the repository root and relevant package or application directories.
- Read the applicable `README`, contribution guide, architecture notes, testing instructions, and environment documentation.

### 2.2 Identify the technical stack

Establish the versions and configuration that are actually present:

- Languages, runtimes, frameworks, and application entry points.
- Frontend and backend architecture, if separated.
- Package manager and lockfiles.
- Build, lint, type-check, test, and coverage scripts.
- Routes, middleware, authentication, and authorization mechanisms.
- Database engine, migration system, transaction behavior, and test database setup.
- Queues, schedulers, events, workers, file storage, and cache.
- External integrations and their sandbox or mock options.
- Existing test runners, fixtures, factories, mocks, and test conventions.
- CI workflows and existing test reports.

Use the lockfile and installed project configuration as the source of truth for dependency versions. Do not infer versions from memory or install a new major version without a compatibility reason.

### 2.3 Confirm a non-production environment

Before running tests that write data, verify all relevant environment settings:

1. Confirm that the application is configured for a dedicated testing environment.
2. Confirm the database host, database name, credentials source, and connection target.
3. Confirm that storage, cache, queue, mail, payment, messaging, and other external services are fake, sandboxed, or safely isolated.
4. Confirm that migrations, seeders, factories, cleanup hooks, and teardown code cannot reach production resources.
5. Use synthetic fixtures or approved test data. Do not copy customer records or production secrets into test fixtures.
6. Redact credentials, tokens, personal information, and secret response values from logs and reports.

Do not rely on an environment variable name alone as proof that a database is safe. Verify the actual connection target using the project's supported configuration or a read-only connection check.

If the environment cannot be verified, run only inspections and non-mutating checks that are demonstrably safe. Mark blocked execution as `BLOCKED` and state what needs to be configured.

### 2.4 Establish baseline health

Before changing anything, record the relevant baseline:

- Existing test results, if available.
- Existing lint, type-check, and build results, if available.
- Existing failures, skipped tests, quarantined tests, and known flaky tests.
- Current Git changes.
- Existing coverage reports and their scope.

Do not attribute a pre-existing failure to the current work without comparing it to the baseline.

---

## 3. Phase 1: define scope and inventory application behavior

### 3.1 Discover behavior from multiple sources

Inspect more than the visible navigation or frontend pages. Use the sources that exist in the project:

- Routes, route groups, command registrations, and API definitions.
- Pages, layouts, reusable components, forms, dialogs, and frontend state transitions.
- Controllers, handlers, services, repositories, domain logic, and validation rules.
- Authentication, middleware, guards, policies, permissions, tenancy, and ownership rules.
- Models, relationships, migrations, constraints, transactions, and database triggers where applicable.
- Events, listeners, observers, background jobs, queues, and scheduled tasks.
- File upload, download, preview, import, and export flows.
- Notifications, integrations, webhooks, and external service adapters.
- Feature flags, configuration-driven behavior, and status-dependent workflows.
- Existing requirements, acceptance criteria, support notes, and user-facing documentation.

Follow important call paths from entry point to persistence or external effect. A route's existence does not prove that a feature is implemented or usable.

### 3.2 Define a feature consistently

Treat a feature as a user-visible or system-level capability with a meaningful behavior, actor or trigger, preconditions, and observable outcome. Do not equate one page with one feature, and do not count every route or component as a separate feature without considering the underlying behavior.

Split a feature when its business behavior, permission boundary, state transition, or failure mode requires materially different verification. Group purely technical variants when they exercise the same behavior and risk.

### 3.3 Record scope and exclusions

Create an explicit inventory containing:

- In-scope behavior.
- Out-of-scope behavior and the reason for exclusion.
- Unimplemented or partially implemented behavior.
- Areas that could not be inspected.
- External dependencies that cannot be verified in the available environment.

Do not silently omit inaccessible modules. State the limitation and how it affects confidence in the inventory.

### 3.4 Assign stable identifiers

Use stable identifiers for traceability:

- Feature IDs: `FT-001`, `FT-002`, and so on.
- Scenario IDs: `SC-001`, `SC-002`, and so on.
- Test case IDs: `TC-001`, `TC-002`, and so on, when the test framework supports a stable mapping.
- Defect IDs: use the project's issue tracker IDs, or a report-local identifier such as `BUG-001`.

Do not renumber existing identifiers unnecessarily. Keep identifiers stable when a test moves between files.

### 3.5 Create the feature coverage matrix

Use the project's existing QA documentation location. If none exists, propose a clear location such as `qa/` or `docs/qa/` and avoid duplicating an existing reporting system.

At minimum, capture:

| Field | Required information |
|---|---|
| Feature ID | Stable feature identifier |
| Module | Product or technical area |
| Behavior | What the feature actually does |
| Actor / role | User, service, or system actor |
| Preconditions | Required state and permissions |
| Expected outcome | Verifiable acceptance behavior |
| Source references | Route, component, handler, service, model, schema, or requirement |
| Scenarios | Happy path, negative path, edge case, and security cases when relevant |
| Test layer | Unit, integration, API, E2E, security, and so on |
| Test references | Test file, test name, and test ID |
| Status | Current feature-level status |
| Notes | Scope limits, assumptions, and evidence links |

Initialize new test scenarios as `UNTESTED`. Never mark an item `PASS` merely because a test file has been created.

**Inventory gate:** do not claim complete feature discovery until the relevant routes, code paths, access rules, asynchronous processes, and configuration-driven features have been examined. If the repository is too large or access is incomplete, report the inspected scope and the unresolved areas instead of claiming 100% discovery.

---

## 4. Phase 2: assess risk and choose test strategy

### 4.1 Prioritize by risk

Assess each feature using factors such as:

- Impact of failure on users, operations, finances, privacy, or data integrity.
- Likelihood of failure based on complexity, change history, dependencies, and known defects.
- Exposure to untrusted input or unauthorized access.
- Transactional, irreversible, or cross-tenant effects.
- Frequency and importance of use.
- Difficulty of detecting failure after release.

Use a simple risk label such as `Critical`, `High`, `Medium`, or `Low`, and document the reason. Do not create a false numerical risk score without a defined method.

Prioritize authentication and authorization boundaries, sensitive data, financial or approval workflows, destructive operations, core business processes, and data migration paths.

### 4.2 Select appropriate test layers

Choose the lowest test layer that can credibly verify the behavior, and add higher-level tests where integration or real user flow creates additional risk.

| Test layer | Typical scope | Evidence sought |
|---|---|---|
| Static checks | Lint, type checks, static analysis, configuration checks | Diagnostics produced by the relevant tool |
| Unit | Pure functions, domain rules, services, calculations | Inputs produce the expected outputs and side effects |
| Component / UI | Isolated UI components and state behavior | Rendered state, interaction, validation, and accessibility behavior |
| Integration | Connected services, models, repositories, events, and storage adapters | Components work together across their boundary |
| API / contract | HTTP endpoints, schemas, request validation, response contracts | Status, headers, response shape, permissions, and state changes |
| Database | Constraints, relationships, transactions, migrations, and persistence | Stored data and rollback behavior match expectations |
| End-to-end | Critical user journeys across the running application | Complete observable workflow from entry to result |
| Security | Authentication, authorization, input boundaries, and data exposure | Access is correctly allowed or denied in the authorized test environment |
| Performance / resilience | Agreed performance budgets, timeouts, retries, and failure recovery | Measurements and behavior under the defined test conditions |
| Accessibility | Keyboard, assistive technology semantics, contrast, and interaction | Results from applicable automated and manual checks |

Do not force every layer onto every feature. Record why a layer is appropriate or not applicable. A mock-based test does not prove the real third-party integration works. An E2E test does not replace unit tests for complex domain rules.

For applications with a user interface, also include the following UI-specific evidence layers as applicable:

| UI evidence layer | What it verifies | What it cannot prove alone |
|---|---|---|
| UI inventory | Every discovered screen, region, component instance, element, state, and interaction is recorded | That an element works or looks correct |
| DOM/component inspection | Semantic structure, presence, accessible names, roles, attributes, and rendered state | Perceived visual quality or real user task success |
| Interaction testing | Each actionable instance produces its expected observable result | All possible data, role, and device combinations |
| Computed-style inspection | Actual dimensions, layout, typography, colors, overflow, visibility, and style state | Whether composition feels coherent to a person |
| Screenshot/visual review | Alignment, hierarchy, clipping, visual anomalies, consistency, and visual regression | Backend correctness or all hidden states |
| Responsive testing | Reflow, overflow, content fit, navigation, and controls across selected viewports | Every possible viewport and device model |
| Accessibility testing | Semantics, keyboard operation, focus, contrast, assistive-technology behavior | Full accessibility conformance from automation alone |
| UX task-flow review | Whether critical user tasks can be completed clearly and predictably | Population-wide usability without user research |
| Style/script source audit | CSS, tokens, selectors, media queries, handlers, state logic, and UI scripts are mapped to UI behavior | Runtime correctness without executing the relevant paths |

Use `references/ui-element-inventory-template.md`, `references/ui-interaction-matrix-template.md`, `references/ui-visual-audit-template.md`, and `references/ui-style-script-inventory-template.md` when they fit the task. Use `references/ui-dom-audit-playwright-example.md` as an optional inventory aid when Playwright is already available.

### 4.3 Define scenario depth per feature

For every feature, evaluate the scenarios relevant to its behavior:

- **Happy path:** valid actor, valid input, and expected preconditions.
- **Negative path:** invalid input, forbidden action, unavailable resource, or failed dependency.
- **Edge case:** boundaries, empty values, duplicates, concurrency, unusual state, or other meaningful limits.
- **Authorization:** allowed and denied roles, resource ownership, tenant or organization scope, and privilege boundaries.
- **State and persistence:** actual state transition, stored values, relationships, rollback, and absence of unintended side effects.
- **Recovery:** retry, cancellation, timeout, conflict, or correction behavior where relevant.

These are scenario categories, not a fixed quota. Do not manufacture irrelevant cases just to fill a checklist. If a category is not applicable, state the technical reason.

### 4.4 Model role and permission coverage

For features protected by roles, policies, ownership, or tenancy, create an access matrix based on the real authorization rules. Include relevant combinations such as:

- Anonymous or unauthenticated actor.
- Authenticated actor without the required permission.
- Authorized actor with access to the target resource.
- Actor who owns a different resource.
- Actor from a different tenant, organization, or scope.
- Elevated administrator, only where the application defines such a role.

Do not invent roles or permissions. Derive the matrix from policies, middleware, guards, requirements, or existing product rules.


### 4.5 UI and UX are mandatory QA scope when the application has an interface

Do not interpret QA/QC as backend and business-logic testing only. If the project
contains a website, web application, desktop application, mobile application,
admin panel, embedded interface, or other user-facing surface, include its UI
and UX in the test scope unless the user explicitly excludes it.

The UI audit is not a single screenshot review. It is a traceable inspection of
all discovered screens, rendered component instances, visible elements,
interactive controls, meaningful visual states, responsive variants, styles,
and scripts that affect the interface.

The required scope includes:

- Page shells, layouts, headers, navigation, sidebars, footers, content regions,
  sections, containers, grids, split panes, and responsive wrappers.
- Every rendered component instance and visible element that can be identified
  in the in-scope screens, including repeated instances in lists and tables.
- Text, headings, labels, helper text, links, buttons, icons, badges, tags,
  chips, avatars, images, video, charts, tables, lists, cards, separators,
  backgrounds, borders, shadows, and decorative elements.
- Forms and every field/control: text inputs, selects, checkboxes, radios,
  switches, date/time pickers, file inputs, uploaders, editors, autocomplete,
  validation, and form actions.
- Menus, dropdowns, tabs, accordions, tooltips, popovers, dialogs, drawers,
  command palettes, pagination, filters, search, sorting, and bulk actions.
- Empty, loading, error, success, disabled, selected, focused, active, expanded,
  collapsed, read-only, permission-denied, and other states that actually apply.
- Responsive behavior across phone, tablet, laptop, desktop, orientation changes,
  browser zoom, and constrained viewport widths.
- Visual system and implementation: design tokens, typography, spacing, sizing,
  alignment, layout constraints, colors, contrast, borders, radii, shadows,
  gradients, overlays, transitions, animations, CSS rules, media queries,
  pseudo-elements, and relevant inline or CSS-in-JS styles.
- UI-affecting scripts and logic: event handlers, state updates, routing,
  validation, rendering, hydration, API/data binding, timers, observers,
  keyboard handling, focus management, animation controls, and cleanup.

A backend-only project may mark the UI audit `N/A` with a repository-based
reason. Do not mark it `N/A` merely because UI testing was not planned.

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



## 5. Phase 3: design high-quality test cases


### 5.1 Specify each test before implementing it

A test case should make the following clear:

1. **Purpose:** which behavior or risk it verifies.
2. **Setup:** the known initial state, actor, permissions, and fixture data.
3. **Action:** the user or system operation being performed.
4. **Assertion:** the observable result that proves the behavior.
5. **Cleanup:** how test-owned data and resources are isolated or removed.

Use Arrange / Act / Assert or the project's established equivalent. Keep tests focused enough that a failure identifies the likely behavior that regressed.

### 5.2 Require meaningful assertions

Assertions must verify a relevant result. The following are not sufficient by themselves:

```typescript
expect(true).toBe(true);
```

```typescript
expect(response.status()).toBe(200);
```

An HTTP status assertion can be useful, but add assertions for the response contract and relevant application state.

For example:

```typescript
expect(response.status()).toBe(201);

const body = await response.json();

expect(body.data).toMatchObject({
  name: "Test User",
  status: "active",
});

await expect(page.getByText("Test User")).toBeVisible();
```

The example is illustrative. Adapt it to the project's actual API contract and UI. Do not copy example field names into a project that does not use them.

Depending on the behavior, assert:

- Response status, headers, schema, and payload.
- Rendered UI state and user-visible feedback.
- Validation errors and field associations.
- Database records, relationships, uniqueness, and constraints.
- State transitions and audit events.
- Permission-denied behavior and absence of protected data.
- Expected side effects and the absence of unintended side effects.
- Queue, notification, file, or integration behavior within the test boundary.

Do not make assertions broader or weaker merely to get a passing result.

### 5.3 Keep selectors and interactions robust

For browser tests:

- Prefer accessible role, label, and visible text selectors when they accurately identify the control.
- Use dedicated test IDs when semantic selectors cannot reliably distinguish the target.
- Avoid selectors tied to incidental CSS classes, generated IDs, or DOM nesting unless that structure is part of the contract.
- Wait for observable conditions instead of fixed sleeps.
- Check that the test interacts with the intended element, not merely the first matching element.
- Verify keyboard and touch paths when they are part of the supported interaction.

Do not modify the product's accessibility semantics solely to accommodate a brittle test selector. Fix the selector or address a genuine accessibility defect.

### 5.4 Avoid over-mocking

Mock only the boundary that is outside the test's intended scope. Keep core business logic and the behavior under test real.

- Use fakes for deterministic clocks, queues, mail, and storage where suitable.
- Use contract or integration tests to verify adapters and request/response mapping.
- Use sandbox credentials only for authorized external integration tests.
- Clearly label mock-based evidence as mock-based.

A mock can establish how the application handles a simulated response. It cannot establish that a real provider is available, correctly configured, or accepting the request.

---

## 6. Phase 4: implement tests using the existing stack

### 6.1 Choose tools from the repository

Inspect `package.json`, lockfiles, project manifests, test configuration, and CI scripts before choosing tools. Prefer the existing framework unless there is a specific capability gap.

Examples of common ecosystems:

| Project stack | Typical testing tools |
|---|---|
| JavaScript / TypeScript frontend | Vitest or Jest, plus the framework's component testing tools |
| Browser end-to-end | Playwright or the project's existing E2E framework |
| Node.js backend | Vitest, Jest, or native framework test tools |
| Python | pytest or the framework's native test tooling |
| PHP / Laravel | Pest or PHPUnit; browser E2E when the project needs it |
| .NET | xUnit, NUnit, or MSTest |
| Java | JUnit and the project's integration testing stack |
| Ruby / Rails | RSpec or Minitest |

This table is a selection guide, not a mandate. Check installed versions, compatibility, and project conventions before adding a dependency. Do not install multiple overlapping runners without a documented need.

### 6.2 Preserve repository conventions

- Follow existing test folder structure and naming.
- Reuse factories, fixtures, helpers, and test setup when sound.
- Add new configuration only when needed and explain the reason.
- Keep test-only utilities separate from production code where practical.
- Avoid hard-coded environment secrets and machine-specific paths.
- Do not commit local reports, screenshots, traces, videos, or generated output unless they belong in the project's established artifact workflow.

If a new structure is needed, use names consistent with the framework and repository. A possible structure is illustrative, not mandatory:

```text
tests/
├── unit/
├── integration/
├── api/
└── e2e/
```

### 6.3 Keep test identifiers traceable

Where supported, include feature or scenario IDs in test titles, metadata, tags, or a mapping file. Example:

```typescript
test("FT-001 / SC-002: rejects an invalid login password", async ({ page }) => {
  // Arrange, act, assert.
});
```

Do not sacrifice readable test names or framework conventions to force an identifier into the code. The coverage matrix can carry the mapping when the runner has no suitable metadata mechanism.

### 6.4 Treat skipped and focused tests as findings

Inspect for disabled, skipped, pending, quarantined, and focused tests, including patterns such as `test.skip`, `it.skip`, `xit`, `pytest.mark.skip`, `.only`, and framework-specific equivalents.

- Do not remove an existing skip without understanding why it exists.
- Record the reason, owner, and condition for any accepted skip or quarantine.
- Do not allow focused-only execution to masquerade as a full-suite run.
- Do not report skipped or pending tests as executed or passed.
- Prefer fixing the underlying environment or test issue over permanently skipping a required test.

### 6.5 Change product code carefully

When a test reveals a product defect and remediation is within the user's requested scope:

1. Confirm the failure against the expected product behavior or documented requirement.
2. Identify the smallest safe fix that addresses the root cause.
3. Preserve validation, authorization, invariants, and error handling.
4. Add or update a regression test that would fail before the fix.
5. Run the focused test and the appropriate regression suite.
6. Record the product files changed and why.

Do not change application behavior merely to satisfy an incorrect test. If expected behavior is unclear or conflicts with product requirements, record the ambiguity rather than inventing a rule.

---

## 7. Phase 5: deterministic data, isolation, and external effects

### 7.1 Control test data and environment

Use project factories, fixtures, or builders to create data that is:

- Explicit and minimal.
- Unique where collisions are possible.
- Independent of a developer's local database contents.
- Cleaned up or isolated between tests.
- Safe to log, with secrets and personal data removed.

Avoid dependence on unspecified record ordering, real current time, random values, shared mutable state, or network availability.

### 7.2 Control time, randomness, and concurrency

When behavior depends on time, timezone, locale, or randomness:

- Use the framework's fake clock or time-freezing facility where appropriate.
- Set timezone and locale explicitly when they affect behavior.
- Seed pseudo-random generators when reproducibility is required.
- Avoid asserting unstable timestamps or generated identifiers unless they are the subject of the test.
- Test concurrency and race conditions with a deliberate setup and bounded execution.
- Verify parallel test execution does not share conflicting state.

### 7.3 Control third-party integrations

For email, payments, SMS, messaging, cloud storage, geolocation, analytics, and external APIs:

1. Use provider sandboxes for authorized end-to-end integration checks.
2. Use fakes or mocks for application behavior tests that do not need the real provider.
3. Verify request formatting, authentication mapping, response handling, timeout, retry, and failure behavior at the appropriate boundary.
4. Prevent real charges, real messages, customer notifications, and irreversible external operations.
5. State whether evidence came from a mock, sandbox, or live integration. Do not conflate them.

Never send test traffic to a live third-party system unless the user explicitly authorizes it and the provider's terms and safety boundaries permit it.

---

## 8. Phase 6: execute the test plan

### 8.1 Discover the correct commands

Read the project scripts, task definitions, CI workflow, and framework configuration. Use the actual package manager and project command. The commands below are examples only:

```bash
npx playwright test --reporter=list
npx vitest run
npx jest --verbose
pytest -v
php artisan test
```

Do not run all examples. Select the commands that apply to the stack and environment.

### 8.2 Execute in a useful sequence

A typical sequence is:

1. Non-mutating static checks and test discovery.
2. Focused tests for recently changed or high-risk behavior.
3. Unit and component tests.
4. Integration, API, and database tests.
5. Critical end-to-end journeys.
6. The full relevant regression suite.
7. Build and runtime smoke checks.
8. Additional security, accessibility, performance, or resilience tests when they are in scope and safe.

Adapt the order to dependencies and project architecture. A full test suite is required before making a whole-suite pass claim. If it cannot run, explain why and identify the smaller scope that did run.

### 8.3 Record actual execution evidence

For each command, retain or record:

- Exact command and working directory.
- Tool and runtime versions where relevant.
- Environment category, without exposing secret values.
- Start or execution date and duration when available.
- Exit code.
- Tests discovered, executed, passed, failed, skipped, and pending, as reported by the runner.
- Relevant assertion failures and stack traces.
- Report, coverage, screenshot, trace, or log artifact paths where generated.

Do not reconstruct terminal output from memory. Quote or summarize only output that was actually observed. Redact tokens, passwords, cookies, personal information, and sensitive payloads.

### 8.4 Handle flaky tests explicitly

A flaky test produces inconsistent outcomes under materially equivalent conditions. When suspected:

1. Preserve the original failure output.
2. Repeat only enough controlled runs to investigate the inconsistency.
3. Compare environment, timing, parallelism, network, data, and shared state.
4. Determine whether the issue is in the product, test, environment, or external dependency.
5. Record the number and outcome of reruns.
6. Mark unresolved flaky behavior as `FLAKY` at test level and do not count it as a reliable pass.

Do not increase retries or add sleeps merely to hide instability. A retry policy may help diagnose transient conditions, but it is not evidence that the underlying test is deterministic.

---

## 9. Phase 7: diagnose failures and prevent regressions

Classify each failure before changing code:

- **Product defect:** implementation violates an established requirement or acceptance criterion.
- **Test defect:** the test setup, selector, assertion, or expectation is incorrect.
- **Environment defect:** configuration, unavailable dependency, permissions, or infrastructure prevented valid execution.
- **Data defect:** fixture, seed, migration, or test isolation is incorrect.
- **External dependency issue:** a provider or service failed outside the application boundary.
- **Flaky behavior:** outcomes vary under equivalent controlled conditions.
- **Requirement ambiguity:** the expected behavior is not established by source requirements or product rules.

For each failure, record the evidence and likely root cause. Do not label a failure as a product bug until the expected behavior has been established.

When remediation is authorized, fix the root cause, add regression coverage, and run:

- The previously failing test.
- Tests directly dependent on the changed code.
- Tests for adjacent permission, data, and state boundaries.
- The full relevant regression suite before final delivery.

Do not suppress a regression by weakening assertions, deleting tests, skipping a scenario, or changing business rules without authorization.

---

## 10. Phase 8: security and quality checks

Perform security testing only in the authorized, isolated scope. Use safe test payloads and synthetic accounts. Do not attack external targets, production infrastructure, or real user accounts.

Check applicable risks such as:

- Authentication bypass and session handling.
- Authorization bypass, privilege escalation, IDOR, and cross-tenant access.
- Sensitive information exposed in API responses, logs, or error messages.
- Server-side input validation and mass assignment.
- SQL injection and unsafe query construction.
- XSS, CSRF, and content security behavior where relevant to the architecture.
- File upload type, size, path, and content handling.
- Rate limiting and abuse controls where required.
- Secret handling, environment configuration, and accidental debug exposure.
- Transaction integrity and rollback behavior.

Run static analysis, dependency checks, lint, type checking, and build validation when the project provides relevant tools. Use performance testing only with a defined workload, safe target, and agreed budget. Do not report performance numbers without a measurement artifact and test conditions.

For UI accessibility checks, use `kurasi-human` when available and relevant. An automated accessibility scan does not replace keyboard, screen-reader, zoom, or manual interaction checks required by the task.

---

## 11. Phase 9: evaluate feature coverage and test outcomes

### 11.1 Use distinct status models

**Feature-level status** describes the overall verification state of a feature:

| Status | Meaning |
|---|---|
| `PASS` | Every required scenario mapped to the feature was executed successfully, and no unresolved failure remains for the defined scope. |
| `FAIL` | At least one required executed scenario failed, or a confirmed defect violates expected behavior. |
| `PARTIAL` | Some required scenarios passed, but other required scenarios remain unexecuted, skipped, or unresolved. |
| `BLOCKED` | Required verification could not proceed because a material environment, access, dependency, or safety prerequisite is missing. |
| `UNTESTED` | No relevant test has been executed for the feature. |
| `N/A` | The feature is outside the agreed test scope or the scenario is technically inapplicable, with a documented reason and approval where scope is affected. |

**Test-level status** describes each individual test:

- `PASS`
- `FAIL`
- `SKIPPED`
- `BLOCKED`
- `FLAKY`
- `NOT RUN`

A skipped, blocked, flaky, or not-run test must never be counted as a pass. A feature with one failed required scenario cannot be `PASS`. A feature with some passed scenarios and some unrun required scenarios is `PARTIAL`, not `PASS`.

### 11.2 Keep coverage metrics separate

Report the metric name, numerator, denominator, exclusions, and source of the data.

**Feature mapping coverage**

`Applicable in-scope features mapped to at least one relevant scenario and test reference / Total applicable in-scope features × 100%`

This measures traceability, not successful execution. A feature that is blocked by the environment can still be mapped to planned scenarios and test references. Exclude only documented `N/A` items, not features merely because execution is blocked.

**Feature pass rate**

`In-scope applicable features with status PASS / Total in-scope applicable features × 100%`

Show `PARTIAL`, `FAIL`, `BLOCKED`, and `UNTESTED` separately. Exclude `N/A` only when the exclusion is documented.

**Test execution rate**

`Required test cases actually executed / Total required in-scope test cases × 100%`

Show skipped, blocked, and not-run counts separately. Define how retries and flaky cases are handled.

**Code coverage**

Report line, statement, function, or branch coverage only when generated by a coverage tool. Include the tool, configuration, and scope. Do not infer code coverage from feature coverage or test count.

**Risk coverage**

Describe which identified high-risk behaviors have relevant tests and which remain uncovered. Do not reduce risk coverage to a percentage unless a defined and useful counting method exists.

### 11.3 Do not turn 100% into a false quality target

Aim to map every discovered in-scope feature and every material risk to relevant tests. A 100% mapping result means the inventory is connected to a test plan; it does not mean every possible input, state, integration, user, or line of code has been tested.

Do not claim complete feature discovery if important modules could not be inspected. Do not claim 100% execution if some required tests were skipped or blocked. Do not claim 100% code coverage unless the coverage tool actually reports it for the declared scope.

### 11.4 Update the coverage matrix from evidence

Update statuses only after reviewing actual execution results. Link each test reference to its file and test name. Keep unresolved, skipped, flaky, and blocked cases visible. Do not overwrite historical results without retaining the relevant report or run reference.

---

## 12. Phase 10: produce the QA/QC report

Use the project's existing reporting convention. If none exists, create a focused location such as `qa/reports/` or `docs/qa/`. Do not create a parallel reporting structure when one already exists.

A useful report contains:

1. Project, branch, commit, date, and test environment.
2. Scope, assumptions, exclusions, and inaccessible areas.
3. Stack, runtime, and test tools with relevant versions.
4. Feature inventory summary and links to the coverage matrix.
5. Exact commands executed and their exit codes.
6. Actual totals for discovered, executed, passed, failed, skipped, blocked, flaky, and unrun tests.
7. Separate feature mapping, feature outcome, test execution, and code coverage metrics.
8. Defects and risks, with severity, evidence, impact, and status.
9. Fixes made, files changed, and regression tests run.
10. External integration boundaries and mock/sandbox limitations.
11. Artifacts such as logs, test reports, coverage files, screenshots, or traces.
12. A conclusion proportional to the evidence.

### 12.1 Severity classification

Use the project's established severity scale if one exists. Otherwise use:

- **Critical:** confirmed issue causing severe data loss, broad unauthorized access, major security compromise, or failure of an essential service.
- **High:** serious security or business-flow failure with substantial user or operational impact.
- **Medium:** meaningful defect with limited scope, a workaround, or a contained impact.
- **Low:** minor defect with limited impact and no material data or access risk.
- **Informational:** observation, improvement opportunity, or verified limitation that is not a defect.

Severity describes impact, not test priority or certainty. Mark uncertainty explicitly and do not inflate severity to dramatize findings.

### 12.2 Final QA/QC conclusion

Use one of these overall outcomes:

- **`PASS`:** the defined scope was inspected; all required in-scope scenarios were executed and passed; no unresolved material defect remains in that scope; and the relevant regression checks completed.
- **`PASS WITH LIMITATIONS`:** the completed scope passed, but one or more material checks could not be verified, external integrations were mocked, or documented exclusions limit the conclusion.
- **`FAIL`:** one or more confirmed required behaviors fail, a material regression exists, or an unresolved defect violates the expected behavior in scope.
- **`BLOCKED`:** safety, access, environment, dependency, or setup constraints prevented meaningful execution of the required verification.

A large number of passing tests does not override a critical failure. A build passing does not override failed functional tests. A test suite passing does not prove that the application is defect-free.

---

## 13. Final delivery gate

Before reporting completion, verify every applicable item:

### Scope and safety

- [ ] The user's requested scope and change intent are recorded.
- [ ] The Git working tree and existing user changes were preserved.
- [ ] The test environment was confirmed non-production before state-changing tests.
- [ ] Destructive and external side effects were isolated or blocked.
- [ ] Secrets and personal data were excluded from logs and reports.

### Inventory and traceability

- [ ] Relevant routes, code paths, roles, data flows, jobs, and integrations were inspected.
- [ ] In-scope features have stable IDs and source references.
- [ ] Material features and risk boundaries map to relevant scenarios and tests.
- [ ] Uninspected areas, exclusions, and assumptions are documented.

### Test quality and execution

- [ ] Test tools match the actual stack and repository conventions.
- [ ] Assertions verify meaningful behavior and state.
- [ ] Tests are isolated and deterministic to the extent established by evidence.
- [ ] Disabled, focused, skipped, flaky, and blocked tests are accounted for.
- [ ] The required test commands were actually executed, or their blockers are reported.
- [ ] Relevant regression checks were run after changes.
- [ ] Test output, exit codes, and generated artifacts were recorded.

### UI, UX, visual, and element-level verification

- [ ] Every in-scope screen and major region has a stable inventory ID.
- [ ] Every discovered rendered component and element instance has an individual inventory record or an explicitly documented inspection limitation.
- [ ] Every actionable element instance has an interaction record and an observed outcome, or a justified `N/A`/`BLOCKED` status.
- [ ] Relevant states (loading, empty, error, success, disabled, selected, focus, hover, expanded, and others) are inspected where they apply.
- [ ] Each in-scope screen has been inspected at the declared responsive viewports and relevant role/data states.
- [ ] Visual findings identify the exact screen, element, state, viewport, evidence, criterion, and user impact.
- [ ] Layout, visual hierarchy, alignment, spacing, typography, color, contrast, component consistency, content integrity, and decoration have been reviewed against the actual design direction or documented usability criteria.
- [ ] Relevant stylesheets, design tokens, active rules, responsive overrides, pseudo-elements, and dynamic styling have been mapped and checked.
- [ ] UI-affecting scripts, event handlers, state transitions, async behavior, console errors, and failed network requests have been inspected and tested where applicable.
- [ ] Screenshot review or visual regression evidence is attached where browser tooling and an appropriate baseline are available.
- [ ] Automated UI scans are not represented as a substitute for visual or manual review.
- [ ] Visual craft is assessed separately from functional correctness, including art direction, composition, typography, media, surface treatment, component polish, and motion where applicable.
- [ ] Substantial dashboards are checked for application-shell hierarchy, first-viewport composition, information density, differentiated module anatomy, truthful metrics/empty states, and responsive shell behavior against the dashboard quality reference.
- [ ] A page requested to be modern, dynamic, elegant, or expressive has been reviewed for those qualities in the rendered result; it has not been marked acceptable solely because it is clean and functional.
- [ ] Has the screen been checked for boxification, square/pill shape substitution, repeated identical card grids, and surface-only reskinning? (R-45, R-47)
- [ ] Does the visual system show product-specific customization in composition, typography, component anatomy, surface language, and interaction where relevant? (R-46)
- [ ] Has a rendered visual refinement pass been evidenced at representative viewports? (R-48)
- [ ] Do key component families rely on generic repeated anatomy instead of context-designed visual and interaction structure? (R-50)
- [ ] Were dashboard/enterprise and landing/marketing surfaces audited with the correct, distinct quality reference? (R-51)
- [ ] Before/after comparisons use equivalent conditions, do not sabotage the baseline, and evaluate the actual contribution of the skill under test.
- [ ] UI results are reported separately for visual, interaction, responsive, accessibility, runtime, and UX task-flow dimensions.
- [ ] Any inaccessible, virtualized, paginated, hidden-by-permission, or untested elements are explicitly counted and described; no sample is presented as exhaustive.

### Coverage and reporting

- [ ] Feature mapping, feature outcomes, test execution, and code coverage are reported separately.
- [ ] No skipped, blocked, flaky, or unrun case is counted as a pass.
- [ ] Every reported number is traceable to a tool output or an explicit calculation.
- [ ] Findings include impact, evidence, and current status.
- [ ] The final conclusion matches the evidence and limitations.

If an item cannot be completed, do not silently mark it as passed. State the reason and its impact. Deliver an honest partial result rather than fabricating a complete QA report.

---

## 14. Recommended deliverable structure

Adapt this structure to the repository rather than imposing it:

```text
qa/                         # or the repository's established QA location
├── feature-inventory.md
├── coverage-matrix.md
├── test-plan.md
├── ui/
│   ├── screen-inventory.md
│   ├── element-inventory.md
│   ├── interaction-matrix.md
│   ├── visual-audit.md
│   └── style-script-inventory.md
└── reports/
    └── YYYY-MM-DD-qa-report.md
```

The test code remains in the framework's expected test directories. The QA documents describe scope, traceability, rationale, evidence, and results; they do not replace executable tests.

Use the bundled templates when helpful:

- `references/feature-coverage-matrix-template.md`
- `references/qa-report-template.md`
- `references/ui-element-inventory-template.md`
- `references/ui-interaction-matrix-template.md`
- `references/ui-visual-audit-template.md`
- `references/ui-style-script-inventory-template.md`
- `references/ui-dom-audit-playwright-example.md`

---

## 15. Working agreement

The complete QA workflow is:

**Inspect project → Confirm safety → Define scope → Inventory backend and UI surfaces → Register every screen and element instance → Map visual, interaction, responsive, accessibility, style, script, and business scenarios → Implement tests → Execute tests and visual reviews → Diagnose failures → Fix only when authorized → Run regression checks → Verify element and feature coverage → Report evidence and limitations.**

Do not stop after creating a test plan or adding test files when execution was requested and the environment permits it. Do not proceed with unsafe execution merely to complete the workflow. Be explicit about what was inspected, what was run, what passed, what failed, what remains untested, and why.
