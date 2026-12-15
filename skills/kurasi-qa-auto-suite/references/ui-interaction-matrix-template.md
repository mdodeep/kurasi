# UI interaction test matrix

> Create one record for every actionable rendered element instance. A shared
> component test can be reused, but every on-screen instance must retain its own
> ID and outcome. Record the actual result and an evidence reference.

## Test environment

- Project / commit:
- Environment:
- Browser / version:
- Device or viewport:
- Test account and role (synthetic only):
- Data fixture:
- Test runner / version:
- Date and timezone:

## Interaction matrix

| Action ID | Element ID | Screen ID | Label / accessible name | Role | Starting state | Input method | Action performed | Expected result | Actual result | State / URL / data evidence | Console / network | Test ID / file | Status | Defect ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACT-001 | EL-001 | SCR-001 | [label] | button | default | pointer | [click] | [observable outcome] | NOT RUN | [artifact] | [clean/error] | TC-001 / `[path]` | NOT RUN | - |

## Required interaction dimensions

Mark each dimension `PASS`, `FAIL`, `BLOCKED`, `NOT TESTED`, or `N/A` with a
reason. Do not assume all dimensions apply to every control.

| Element ID | Pointer | Keyboard | Touch | Focus order / visibility | Hover / active | Disabled / pending | Success / error | Duplicate action prevention | Persistence / navigation | Status / evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| EL-001 | NOT TESTED | NOT TESTED | NOT TESTED | NOT TESTED | NOT TESTED | NOT TESTED | NOT TESTED | NOT TESTED | NOT TESTED | [reason/evidence] |

## Micro-interaction contract matrix

| Element ID | Trigger | Immediate acknowledgement | Transition / motion | Expected outcome | Pending / duplicate protection | Failure / recovery | Reduced motion | Accessible equivalent | Evidence | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| EL-001 | [click/tap/key/input] | [visible response] | [transition or none] | [state/data/navigation] | [behavior] | [message/action] | NOT TESTED | NOT TESTED | [screenshot/video/trace] | NOT TESTED |

Record only states that apply to the component. `N/A` requires a reason. Do not infer animation or state correctness from CSS inspection alone.

## Form control matrix

| Element ID | Field label | Input type | Valid input | Invalid input | Empty input | Boundary / format | Validation timing | Error message | Corrected submission | Persisted result | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EL-010 | [label] | [type] | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT TESTED |

## Navigation matrix

| Element ID | Link / menu item | Expected destination | Direct load | In-app navigation | Browser back/forward | Active/current state | Unauthorized behavior | Broken link check | Status | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| EL-020 | [label] | `[route]` | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT TESTED | [artifact] |

## Overlay and composite-control matrix

| Element ID | Control type | Open trigger | Close trigger(s) | Escape | Outside click (if intended) | Focus entry/return | Scroll lock | Nested behavior | Status | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| EL-030 | [dialog/menu/popover] | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT TESTED | [artifact] |

## Exceptions and limitations

| Element ID | Reason not tested | Risk | Required access / setup | Owner / next action | Status |
|---|---|---|---|---|---|
| EL-999 | [specific blocker] | [impact] | [requirement] | [action] | BLOCKED |

## Summary

- Actionable element instances discovered:
- Actionable element instances tested:
- Passed:
- Failed:
- Blocked:
- Not tested:
- N/A (with reasons):
- Micro-interaction instances inventoried / tested:
- Reduced-motion interaction paths tested:
- False-success, duplicate-action, and stale-state defects:
- Critical workflows not verified:
- Evidence directory / report link:
