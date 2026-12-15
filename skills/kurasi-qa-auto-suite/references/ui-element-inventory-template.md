# UI screen and element inventory

> Use this document to inventory every in-scope screen, region, rendered
> component instance, and visible element. Create one row per element instance.
> Shared component definitions may be referenced, but do not merge distinct
> rendered instances into one row. Do not mark an item `PASS` without evidence.

## 1. Audit metadata

- Project:
- Branch / commit:
- Audit owner:
- Audit date and timezone:
- Environment:
- Browser and version:
- Operating system / device:
- Build identifier:
- Design reference (`design.md`, `DESIGN.md`, Figma, or other):
- Viewports included:
- Themes included:
- Roles / user states included:
- Routes / screens in scope:
- Exclusions and reasons:
- Tooling and limitations:

## 2. Screen inventory

| Screen ID | Route / entry point | Page name | Actor / role | Purpose / primary task | Regions identified | States in scope | Viewports | Source references | Screen status | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| SCR-001 | [route] | [screen] | [role] | [task] | REG-001, REG-002 | [states] | [VP IDs] | `[source path]` | NOT INSPECTED | [artifact] |

## 3. Region inventory

| Region ID | Screen ID | Region name | Parent region | Expected position / hierarchy | Components / elements | Source reference | Status | Evidence / notes |
|---|---|---|---|---|---|---|---|---|
| REG-001 | SCR-001 | Header | [root] | [expected relationship] | CMP-001; EL-001, EL-002 | `[path]` | NOT INSPECTED | [notes] |

## 4. Element-instance inventory

**One row per discovered rendered instance.** Use the element ID in screenshots,
interaction records, defect tickets, and test names. Add rows for repeated
controls and repeated data-driven instances separately.

| Element ID | Screen ID | Region ID | Component ID / type | Element name / visible text | Semantic role | Selector / locator | Source file / line | State | Viewport | Visual checks | Behavior checks | Accessibility checks | Status | Evidence / defect ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EL-001 | SCR-001 | REG-001 | CMP-001 / button | [label] | button | `[role/name/test-id]` | `[path:line]` | default | VP-001 | NOT INSPECTED | NOT TESTED | NOT TESTED | NOT INSPECTED | [artifact] |

### Per-element inspection checklist

Record `PASS`, `FAIL`, `BLOCKED`, `NOT INSPECTED`, or `N/A` for each applicable
check. A single overall element status must not hide a failed dimension.

| Element ID | Exists / correct content | Geometry / alignment | Typography / readability | Color / contrast | Borders / radius / shadow | Responsive fit | State styling | Interaction | Keyboard / touch | Semantic / accessible name | Console / network | Overall status | Notes / evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EL-001 | NOT INSPECTED | NOT INSPECTED | NOT INSPECTED | NOT INSPECTED | NOT INSPECTED | NOT INSPECTED | NOT INSPECTED | NOT TESTED | NOT TESTED | NOT TESTED | NOT CHECKED | NOT INSPECTED | [notes] |

## 5. Component definition inventory

| Component ID | Component name | Definition source | Props / variants | States supported | Instances | Shared behavior test | Known dependencies | Status |
|---|---|---|---|---|---|---|---|---|
| CMP-001 | [component] | `[path]` | [variants] | [states] | EL-001, EL-014 | TC-001 | [dependencies] | UNTESTED |

## 6. State inventory

| State ID | Component / element | Trigger / precondition | Expected appearance | Expected behavior | Screens / instances | Test reference | Status | Evidence |
|---|---|---|---|---|---|---|---|---|
| STATE-001 | EL-001 | [trigger] | [appearance] | [behavior] | SCR-001 / EL-001 | TC-001 | NOT RUN | [artifact] |

## 7. Viewport inventory

| Viewport ID | Label | Width × height (CSS px) | Orientation | Browser / device scale | Theme | Screens tested | Reflow expectations | Status |
|---|---|---:|---|---|---|---|---|---|
| VP-001 | Desktop baseline | [1440 × 900] | Landscape | [1] | [light] | SCR-001 | [expected] | NOT INSPECTED |
| VP-002 | Tablet | [768 × 1024] | Portrait | [1] | [light] | SCR-001 | [expected] | NOT INSPECTED |
| VP-003 | Narrow mobile | [320 × 740] | Portrait | [1] | [light] | SCR-001 | [expected] | NOT INSPECTED |

## 8. Coverage summary

| Measure | Count | Denominator | Notes |
|---|---:|---:|---|
| Screens discovered | [n] | [n] | |
| Screens inspected | [n] | [n] | |
| Regions discovered | [n] | [n] | |
| Element instances discovered | [n] | [n] | |
| Element instances inspected | [n] | [n] | |
| Interactive element instances | [n] | [n] | |
| Interactive instances exercised | [n] | [n] | |
| Element checks passed | [n] | [n] | |
| Element checks failed | [n] | [n] | |
| Blocked / not inspected | [n] | [n] | |
| Excluded / N/A | [n] | [n] | Explain each exclusion |

Do not report an overall `100% UI tested` statement unless the numerator,
denominator, states, viewport scope, and exclusions are explicitly defined.
