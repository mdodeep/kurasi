---
name: kurasi-qa-auto-suite
description: "Plan, run and report evidence-based QA/QC for applications, including feature coverage, UI element and interaction inventories, responsive and visual audits, CSS builds, accessibility, regression, backend, database, API and end-to-end checks. Use to assess a redesign or identify untested states."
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

## Workflow map

Follow the phases in order. Read only the sections required for the agreed scope. The linked protocols retain the full procedures. Load [scope and strategy](references/scope-and-strategy.md) for planning, [UI audit](references/ui-audit.md) for every in-scope interface and [test execution](references/test-execution.md) for test design, execution and diagnosis. Return here for reporting and the final gate.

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

## 3–4. Phases 1–2

Apply [scope and test strategy](references/scope-and-strategy.md) to inventory features, actors, roles, risks, evidence and test layers. Assign stable IDs and record exclusions. If the application includes a UI, include the in-scope UI inventory, rendered checks and actual interactions. Mark UI as N/A only with a supported reason.

### 4.6–4.20 Inspect UI instances and workflows

For in-scope UI, apply [UI inventory and execution](references/ui-audit.md). Follow §§4.6–4.9 for each screen, component, state and relevant surface scorecard, §§4.10–4.13 for styles, scripts, interactions and viewports, and §§4.14–4.20 for visual regression, task flows, status, motion and craft. Keep each required instance traceable. For identified UI work, perform the following checks alongside that protocol.

### 4.21 Verify styling, libraries and visible differentiation

- **R-52.** Identify active CSS entry, package manager, locked versions, actual imports, reset order, design tokens and component owner. Validate reasons for adoption or reuse. No penalty for a justified alternative. Flag unrequested migrations, duplicated responsibilities, missing styles and unreviewed template overrides.
- With Tailwind, compare the production route to the intended state. Exercise a non-default class mapping, a shared component outside the main source tree and a portal where applicable. Inspect computed focus, selected and theme styles. A successful build can still omit classes.
- With a library, run a complete open, operate, dismiss and reopen sequence by keyboard and pointer. Test after navigation or hydration. Check disabled, pending, error, touch, focus return, reduced motion and overlay clipping. Compare visual state with semantics and actual data.
- **R-53.** Record the intended user decision, what attracts attention first, the evidence shown and the next action. Use the project's brief. Classify each screenshot as desired, unwanted, a baseline or a source asset. Repeating a stated failure requires a finding.
- **R-54.** Review first viewport and full page, including tablet and narrow widths. For a redesign compare matching before/after captures. For a first build compare the first render with the final one. Note whether the main task remains legible without the logo, copy has been filled in and structure has improved beyond a theme swap. Test interactions separately. Score only inspected states. Use `kurasi-ui/references/visual-direction.md` when available.
- Record each result in [visual audit](references/ui-visual-audit-template.md) and [style inventory](references/ui-style-script-inventory-template.md). A known failure stays `FAIL`. When a browser is unavailable, use `BLOCKED` for the missing execution or `NOT INSPECTED` for the individual unchecked items. In the core report map missing visual evidence to `NOT VERIFIED`. Give no inferred score. A supplied screenshot supports only observations visible at its captured state.

## 5–10. Phases 3–8

Use [design and execute tests](references/test-execution.md) for the relevant phases. Specify observable outcomes and negative cases, implement tests using the existing stack, isolate data and external effects, run and record exact commands, diagnose failures, then apply security and quality checks. Preserve evidence for skipped, flaky, blocked and failed checks. Never change application behavior during audit-only work.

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
