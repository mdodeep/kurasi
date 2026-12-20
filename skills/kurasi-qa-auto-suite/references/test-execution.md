# Design and execute tests

Read the relevant sections for the declared scope. Paths starting with `references/` are relative to this skill directory. Other Kurasi skill paths start at the installed skills directory.

## Contents

- 5. Phase 3: design high-quality test cases
- 6. Phase 4: implement tests using the existing stack
- 7. Phase 5: deterministic data, isolation, and external effects
- 8. Phase 6: execute the test plan
- 9. Phase 7: diagnose failures and prevent regressions
- 10. Phase 8: security and quality checks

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
