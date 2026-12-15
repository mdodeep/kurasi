# Feature coverage matrix

> Replace every example or placeholder with repository-specific evidence. Do not
> mark a feature as `PASS` until all required mapped scenarios have executed and
> passed.

## Scope

- Project:
- Branch / commit:
- Environment:
- Inventory date:
- Inspected areas:
- Excluded areas and reasons:
- Uninspected areas and limitations:

## Feature inventory

| Feature ID | Module | Behavior | Actor / role | Preconditions | Expected outcome | Source references | Risk | Scenarios | Test references | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| FT-001 | [module] | [observable behavior] | [actor] | [precondition] | [expected result] | `[file/path]` | [Critical/High/Medium/Low] | SC-001, SC-002 | `[test file]` / `[test name]` | UNTESTED | [limitations] |

## UI traceability references

| Screen ID | Route | Element inventory | Interaction matrix | Visual audit | Style/script inventory | UI status | Limitations |
|---|---|---|---|---|---|---|---|
| SCR-001 | [route] | `[path]` | `[path]` | `[path]` | `[path]` | NOT INSPECTED | [limits] |

Use the UI inventory references to track screens and individual rendered
instances. Feature-level coverage alone does not prove the UI was inspected.

## Scenario inventory

| Scenario ID | Feature ID | Scenario | Preconditions / test data | Expected result | Test layer | Test case ID | Test file | Test status | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| SC-001 | FT-001 | [specific scenario] | [controlled setup] | [observable assertion] | [unit/API/E2E/etc.] | TC-001 | `[path]` | NOT RUN | [run link or artifact] |

## Status definitions

- Feature: `PASS`, `FAIL`, `PARTIAL`, `BLOCKED`, `UNTESTED`, `N/A`.
- Test: `PASS`, `FAIL`, `SKIPPED`, `BLOCKED`, `FLAKY`, `NOT RUN`.
- Explain every `N/A`, `BLOCKED`, `SKIPPED`, and `FLAKY` status.
