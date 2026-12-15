# UI visual and UX audit

> Use this report to describe visual defects with objective criteria and
> reproducible evidence. Do not write only "looks bad" or "looks weird".

## Audit context

- Project / branch / commit:
- Screen ID / route:
- Region ID:
- Element IDs:
- Browser / OS:
- Viewport / orientation / zoom:
- Theme:
- Actor / role:
- Data fixture:
- UI state:
- Design reference / token source:
- Screenshot / video / trace path:

## Screen-level review

| Dimension | Expected criterion | Observed result | Status | Evidence |
|---|---|---|---|---|
| Information hierarchy | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Composition and balance | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Alignment | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Spacing and density | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Typography and wrapping | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Colors and contrast | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Component consistency | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Decoration and visual noise | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Content and data integrity | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Brand/design direction fit | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Responsive behavior | [criterion] | [observation] | NOT INSPECTED | [artifact] |
| Affordance and feedback | [criterion] | [observation] | NOT INSPECTED | [artifact] |

## Element-level findings

| Finding ID | Element ID | Location / selector | Viewport | State | Defect category | Expected | Actual | User impact | Severity | Screenshot / trace | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| UI-001 | EL-001 | [region / selector] | [VP ID] | [STATE ID] | [category] | [expected] | [actual] | [impact] | [Critical/High/Medium/Low/Info] | `[path]` | OPEN |

## Visual defect taxonomy

Use one or more categories:

- `LAYOUT`: broken grid, wrong proportions, unstable alignment, overlap, clipping.
- `SPACING`: inconsistent padding/gaps, cramped content, unexplained whitespace.
- `TYPOGRAPHY`: hierarchy, legibility, line height, wrapping, truncation.
- `COLOR`: inconsistent palette, low contrast, incorrect semantic color.
- `SURFACE`: border, radius, shadow, background, overlay, or elevation defect.
- `ICON_MEDIA`: wrong icon, missing asset, distortion, crop, blur, aspect ratio.
- `REDUNDANCY`: duplicate branding, repeated title, redundant badge or metadata.
- `VISUAL_NOISE`: decoration without purpose, excessive effects, crowded accents.
- `CONSISTENCY`: same-purpose components rendered or behaving differently.
- `CONTENT`: inaccurate, clipped, placeholder, misleading, or mismatched content.
- `RESPONSIVE`: breakpoint, reflow, touch, orientation, or overflow defect.
- `STATE`: missing or inconsistent hover, focus, active, selected, disabled, loading,
  empty, success, or error appearance.
- `AFFORDANCE`: static content looks interactive or controls do not look actionable.
- `ACCESSIBILITY`: semantic, focus, contrast, target, zoom, or assistive-technology issue.
- `MOTION`: disruptive, excessive, broken, or non-reduced motion.
- `RUNTIME`: rendering exception, failed asset, hydration, console, or network issue.

## Visual regression review

| Baseline | Candidate | Viewport / state | Diff tool / threshold | Dynamic regions excluded and reason | Human review | Result | Artifact |
|---|---|---|---|---|---|---|---|
| `[baseline]` | `[candidate]` | [configuration] | [tool/config] | [reason] | NOT DONE | NOT RUN | `[diff]` |

## UX task-flow review

| Task ID | Actor | Start state | Goal | Steps | Expected completion | Actual completion | Friction / extra steps | Evidence | Result |
|---|---|---|---|---|---|---|---|---|---|
| UX-001 | [role] | [state] | [goal] | [steps] | [outcome] | NOT TESTED | [observation] | [trace] | NOT TESTED |

## Overall summary

- Screens discovered:
- Screens reviewed:
- Element instances discovered:
- Element instances visually inspected:
- Visual checks passed:
- Visual defects found:
- UX task flows tested:
- Responsive configurations tested:
- Items blocked or not inspected:
- Highest severity finding:
- Remaining limitations:
- Overall UI result: `PASS / PASS WITH LIMITATIONS / FAIL / BLOCKED`
