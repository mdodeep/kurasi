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

## Product-specific review

Use one row per route, viewport and meaningful state. Record the user's task, including the next action or decision. Do not enter a score for a missing render. Link to actual evidence, mark screenshots of unwanted designs as negative examples, and distinguish a proposed fix from a verified result.

| Route / viewport / state | Task and leading object | Specific defect to avoid | Observed impact | Baseline → revised evidence | Retest / status |
|---|---|---|---|---|---|
| [screen / width / state] | [decision and action] | [brief or observed issue] | [what was clear or difficult] | [same data and theme] | NOT INSPECTED |

Check a full page for interchangeable section layouts, author instructions presented as copy, a dominant but empty media frame, or repeated equal-weight modules that hide the next decision. Review the first viewport at real size. If a pattern supports the task, record why. Keep measured defects separate from subjective preference.

## Dashboard / enterprise shell review (complete when applicable)

| Area | Expected criterion | Observed result | Status | Evidence / viewport |
|---|---|---|---|---|
| Application shell | Navigation groups, active state, role/scope, and global utilities are coherent | [observation] | NOT INSPECTED | [artifact] |
| Page context | Title, breadcrumb, scope/period, filters, and primary actions are correctly related | [observation] | NOT INSPECTED | [artifact] |
| First-viewport composition | Main decision/task is prominent; no oversized low-information panel | [observation] | NOT INSPECTED | [artifact] |
| Content density | Space supports scanning and decisions without clutter or unexplained emptiness | [observation] | NOT INSPECTED | [artifact] |
| Module anatomy | Metrics, charts, tables, queues, and module links use role-appropriate structures | [observation] | NOT INSPECTED | [artifact] |
| Data integrity | Metrics/charts are real or explicitly demo; empty/unavailable states are truthful | [observation] | NOT INSPECTED | [artifact] |
| Visual finish | Typography, brand language, surfaces, controls, and detail reach the requested craft bar | [observation] | NOT INSPECTED | [artifact] |
| Responsive shell | Desktop navigation, page controls, charts, and tables re-compose intentionally | [observation] | NOT INSPECTED | [artifact] |

For a polished/custom dashboard request, also complete the 1–5 scorecard in
`skills/kurasi-ui/references/dashboard-and-enterprise-application-design.md`.
Scores require rendered evidence and human review; do not infer them from DOM
inspection or a successful build.

## Landing-page / marketing-site review (complete when applicable)

| Area | Expected criterion | Observed result | Status | Evidence / viewport |
|---|---|---|---|---|
| Positioning and hero | Clear audience/value proposition, authored hero concept, appropriate media, and primary action | [observation] | NOT INSPECTED | [artifact] |
| Narrative and section rhythm | Each section supports the visitor journey; composition is not repetitive | [observation] | NOT INSPECTED | [artifact] |
| Proof and assets | Claims, testimonials, statistics, logos, and imagery are authentic or explicitly labeled | [observation] | NOT INSPECTED | [artifact] |
| Component craft | Feature, service, portfolio, pricing, form, CTA, and navigation anatomy fits its purpose | [observation] | NOT INSPECTED | [artifact] |
| Conversion and interaction | Destinations, forms, validation, and submission outcomes work truthfully | [observation] | NOT INSPECTED | [artifact] |
| Full-page finish | Lower sections, navigation, forms, and footer receive the same craft attention as the hero | [observation] | NOT INSPECTED | [artifact] |
| Responsive art direction | Hero, media, section composition, and forms adapt intentionally across widths | [observation] | NOT INSPECTED | [artifact] |

For a professional/premium landing-page request, also complete the 1–5 scorecard in
`skills/kurasi-ui/references/landing-page-and-marketing-site-design.md`.

## Context-designed component review (complete for key component families)

| Component family | Purpose/content anatomy | Visual concept / variants | Interaction and states | Responsive behavior | Rendered evidence | Status |
|---|---|---|---|---|---|---|
| Card / surface | [purpose] | [concept] | [states] | [behavior] | [artifact] | NOT INSPECTED |
| Form / field group | [purpose] | [concept] | [states] | [behavior] | [artifact] | NOT INSPECTED |
| Table / list | [purpose] | [concept] | [states] | [behavior] | [artifact] | NOT INSPECTED |
| Navigation / actions | [purpose] | [concept] | [states] | [behavior] | [artifact] | NOT INSPECTED |
| Other specialized elements | [purpose] | [concept] | [states] | [behavior] | [artifact] | NOT INSPECTED |

Use `skills/kurasi-ui/references/context-designed-component-craft.md` for the
component-level acceptance criteria. A clean DOM or successful build is not
rendered visual evidence.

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
- Overall UI result: `PASS / FAIL / PARTIAL / BLOCKED / NOT INSPECTED / N/A`
