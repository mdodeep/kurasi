# Scope and test strategy

Read the relevant sections for the declared scope. Paths starting with `references/` are relative to this skill directory. Other Kurasi skill paths start at the installed skills directory.

## Contents

- 3. Phase 1: define scope and inventory application behavior
- 4. Phase 2: assess risk and choose test strategy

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
