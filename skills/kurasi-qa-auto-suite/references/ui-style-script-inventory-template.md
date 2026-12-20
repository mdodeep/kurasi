# UI style and script inventory

> Map every style source and UI-affecting script to the screens, components, and
> element instances it changes. This is a source and runtime inventory, not a
> claim that parsing a stylesheet or reading a script proves its behavior.

## 1. Audit context

- Project / branch / commit:
- Build / environment:
- Framework / bundler:
- CSS strategy:
- Runtime / browser:
- Themes / viewport configurations:
- Audit date:

### Stack and component evidence

| Area | Active version, owner and rationale | Production probe | Observed result / evidence | Status |
|---|---|---|---|---|
| Styling | [Tailwind major and adapter or existing system] | [entry, reset order, shared source, non-default variant] | [computed style and capture] | NOT INSPECTED |
| Library primitive | [name, maintained wrapper, job] | [keyboard, portal theme, hydration or navigation] | [interaction trace] | NOT INSPECTED |
| Motion or visualization | [library or native technique] | [reduced motion, readable equivalent] | [trace or alternative values] | NOT INSPECTED |

Record N/A with a reason for non-applicable cases. A package listing alone is insufficient evidence.

## 2. Stylesheet and design-token source inventory

| Style source ID | File / module | Style type | Build / import path | Tokens / variables defined | Screens / components affected | Parse / lint result | Status | Evidence |
|---|---|---|---|---|---|---|---|---|
| STF-001 | `[path]` | CSS / Sass / module / CSS-in-JS / utility config | [import/build path] | [token names] | [SCR/CMP IDs] | NOT RUN | NOT INSPECTED | [artifact] |

## 3. Active style-rule inventory

Create one row per active selector/rule block that affects in-scope UI. Keep
separate rows for different media queries, state selectors, pseudo-elements,
and conditional/dynamic styling when they have distinct behavior.

| Style ID | Style source ID | File / line | Selector / rule | Declarations / property group | Media / container condition | State condition | Affected element IDs | Static check | Computed-style check | Status | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| STYLE-001 | STF-001 | `[path:line]` | `[selector]` | [declarations] | [condition] | [condition] | EL-001, EL-002 | NOT RUN | NOT RUN | NOT INSPECTED | [artifact] |

## 4. Per-element computed-style review and anomaly inventory

| Style check ID | Screen / element ID | Viewport / state | Property group | Expected token / range | Computed value | Anomaly / impact | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| STY-001 | SCR-001 / EL-001 | [VP / STATE] | dimensions / typography / color / spacing / surface / position | [expected] | [actual] | [impact] | [screenshot / DOM dump] | NOT INSPECTED |

Inspect relevant computed properties, including as applicable:

- `display`, `position`, `float`, `flex`, `grid`, `order`, `align-*`, `justify-*`.
- `width`, `height`, `min-*`, `max-*`, `box-sizing`, `overflow`, `aspect-ratio`.
- `margin`, `padding`, `gap`, `inset`, `transform`, `z-index`.
- `font-family`, `font-size`, `font-weight`, `line-height`, `letter-spacing`,
  `text-align`, `white-space`, `overflow-wrap`, `text-overflow`.
- `color`, `background`, `border`, `border-radius`, `box-shadow`, `outline`.
- `opacity`, `visibility`, `filter`, `backdrop-filter`, `transition`,
  `animation`, `pointer-events`, `cursor`.

Do not blindly compare every property to one global value. Define expected values
from the relevant design token, component contract, state, and viewport.

## 5. CSS risks and maintenance findings

| Finding ID | Style ID | Selector / rule | Issue | Affected elements | Reproduction | User impact | Severity | Status |
|---|---|---|---|---|---|---|---|---|
| CSS-001 | STYLE-001 | `[selector]` | [conflict / overflow / invalid / unused / override / specificity] | [EL IDs] | [steps] | [impact] | [level] | OPEN |

Check for duplicate or conflicting rules, unexpected overrides, excessive
specificity, invalid declarations, unused selectors, arbitrary values,
unintended inheritance, z-index conflicts, media-query gaps, and layout shifts.
Confirm dynamically generated classes and runtime styles before removing rules.

## 6. UI-affecting script inventory

| Script ID | File / module | Function / handler | Event / trigger | UI elements affected | State / API / data dependency | Side effects | Cleanup / cancellation | Test reference | Status |
|---|---|---|---|---|---|---|---|---|---|
| JS-001 | `[path]` | [function] | click / submit / input / timer / observer / route / etc. | EL-001, EL-002 | [dependency] | [effect] | [cleanup] | TC-001 | NOT TESTED |

## 7. Runtime and script checks

| Runtime check ID | Script ID | Scenario | Expected behavior | Actual behavior | Console / network evidence | Reproducibility | Status |
|---|---|---|---|---|---|---|---|
| JSCHK-001 | JS-001 | [scenario] | [expected] | [actual] | [log / trace] | [repeat details] | NOT RUN |

Check relevant event binding, duplicate listeners, missing handlers, state
synchronization, render/hydration issues, unhandled rejections, failed requests,
timeouts, retry/cancel behavior, cleanup, observer/timer disposal, and stale
state updates. Avoid logging secrets or personal data.

## 8. Coverage summary

| Inventory | Discovered | Mapped to screen / element IDs | Static checks run | Runtime checks run | Findings | Uninspected / blocked |
|---|---:|---:|---:|---:|---:|---:|
| Style source files | [n] | [n] | [n] | [n] | [n] | [n] |
| Active style rule blocks | [n] | [n] | [n] | [n] | [n] | [n] |
| UI-affecting scripts / handlers | [n] | [n] | [n] | [n] | [n] | [n] |

Do not claim all styles or scripts passed because a build completed. State which
source and runtime checks were actually performed.
