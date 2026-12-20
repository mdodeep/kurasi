# Context-designed UI component craftsmanship standard

> Mandatory companion reference for substantial UI implementation and redesign. Use it with `kurasi-ui/SKILL.md`, the dashboard reference for application interfaces, and the landing-page reference for marketing websites.

## 1. The component must be designed, not merely instantiated

A component is not finished because it has semantic HTML, rounded corners, a border, an icon, and a hover color. Each visible component must have a deliberate visual and interaction concept that fits:

- Its user task and information role.
- The product's brand, audience, domain, and visual direction.
- Its content model, density, hierarchy, and expected content lengths.
- Its interaction model, permissions, and state transitions.
- Its position in the page composition and its relationships to nearby components.
- Its behavior across desktop, intermediate, tablet, and mobile widths.

The goal is **contextual originality within a coherent system**. Do not make components generic; do not make them randomly different either. Distinctive treatment must come from a clear role, not decoration for decoration's sake.

## 2. Create a component design brief before implementation

For each substantial or repeated component family, record:

1. **Purpose:** what the component helps the user understand or do.
2. **Content anatomy:** required data, labels, hierarchy, metadata, supporting context, and actions.
3. **Visual concept:** silhouette, layout, typography, surface, media, icon use, and hierarchy.
4. **Variants:** which real priorities or contexts justify a featured, compact, dense, interactive, read-only, or status variant.
5. **Interaction contract:** triggers, focus/hover/pressed/selected states, pending outcome, success/error, and recovery.
6. **Responsive transformation:** what changes, what stays visible, and how content is reordered or condensed.
7. **Accessibility contract:** semantics, accessible name, keyboard model, focus behavior, target size, contrast, and reduced motion.

Do not build a large component catalogue before understanding the product screens. Inventory actual UI and user journeys first; then define shared primitives and authored variants.

### Start with reliable behavior

Apply [the library selection guide](tailwind-and-libraries.md). Inspect the rendered HTML and public API of an existing native or library control. Preserve its state machine, keyboard semantics and focus management. Customize hierarchy, size, spacing, typography, slots, labels, icons and responsive variants around the real job. For example, a schedule option should expose its time range and availability to assistive technology even if the visual treatment uses a compact timeline. Recheck keyboard and touch after wrapping or restyling.

## 3. Cards and content surfaces

A card is a content composition, not a default wrapper. Choose its anatomy from the content and task. Possible treatments include:

- Editorial/media card with an intentional image crop and text relationship.
- Featured insight with a dominant value, short interpretation, and contextual action.
- Dense operational summary with compact metadata and clear state.
- Interactive selection surface with selected, disabled, and focus states.
- Horizontal record preview with identity, status, and action aligned to a scan path.
- Open/borderless content grouping where typography and spacing provide sufficient structure.
- Split-panel composition when supporting context or an action area genuinely belongs beside the primary content.

These are options, not a preset library. Do not make every card a colored icon medallion + heading + short paragraph + small badge. Avoid one-size-fits-all card proportions, identical title placement, and identical actions for unrelated content. Do not add a container merely to make an element feel finished.

For repeated data items, preserve consistency in semantics, alignment, state, and interaction while varying anatomy only when the role or content warrants it. Keep visual variants limited and reusable.

## 4. Forms and data-entry components

A professional form is a guided task, not a stack of identical full-width text inputs. Design the form around the information model and the user's decision path.

Consider, only where appropriate:

- Meaningful section groups with concise descriptions and clear completion boundaries.
- Responsive multi-column field layouts for related fields with compatible reading order.
- Field widths that reflect expected values (short code, date, amount, address, description).
- Contextual help, examples, constraints, or inline previews near the field they explain.
- Prefixes, suffixes, units, character counts, masks, autocomplete, or searchable selection when they improve accuracy.
- Progressive disclosure for conditional or advanced fields.
- Stepper/wizard patterns for genuinely multi-stage tasks, including progress, back, save, and recovery behavior.
- File-upload zones with clear accepted formats, size rules, preview, remove/replace, and upload status.
- Sticky or anchored action areas only when long-form workflows benefit from them.
- Inline summary, review step, or contextual side panel when it helps prevent high-impact errors.

Every form still requires persistent labels, correct grouping, field-level validation, useful error placement, keyboard access, and truthful submit/pending/success/failure states. Do not use floating labels, giant rounded controls, decorative icons, or placeholder-only labels by default. Never sacrifice scanability or accessibility for novelty.

## 5. Tables, lists, and data views

A data component should make comparison and action easier:

- Define row identity and the primary scan column.
- Use alignment appropriate to the data type; numeric values and dates should scan predictably.
- Distinguish primary data from metadata, status, and secondary actions.
- Use status treatments consistently and only for real states.
- Design filters, sorting, saved views, pagination, selection, bulk actions, and row actions as one coherent workflow when they exist.
- Provide usable loading, no-results, empty, error, and permission states.
- On narrow screens, preserve decision-critical fields and explain any transformation into cards, stacked rows, or horizontal scrolling.

Do not compress tables until content becomes illegible. Do not turn all tabular information into cards merely to avoid solving responsive table behavior.

## 6. Buttons, actions, and navigation

- Establish a clear action hierarchy: primary, secondary, tertiary, destructive, and quiet/link actions where needed.
- Give each action a concise verb label and a clear object/context when ambiguity is possible.
- Make icon-only controls rare, accessible-name complete, and visually discoverable.
- Keep navigation items recognizably navigational; do not render every link as a button or card.
- Use menus and dropdowns for coherent action groups, not to hide essential actions without reason.
- Design active, current, expanded, collapsed, disabled, loading, and permission-filtered states as applicable.
- Do not add arbitrary chevrons, arrows, dots, counters, or icon circles as decoration.

## 7. Specialized components deserve specialized treatment

Charts, calendars, timelines, kanban boards, maps, uploaders, editors, dialogs, drawers, notifications, progress indicators, tabs, accordions, and status summaries each have different information and interaction needs. Do not style them as generic rectangles with a title. Identify the specific task, content density, state model, responsive behavior, and accessibility semantics before choosing their anatomy.

## 8. Component creativity without inconsistency

- Build a recognizable product-specific grammar using typography, spacing, color roles, proportions, shape, surface, iconography, media, and motion.
- Allow a small set of component variants with explicit reasons; avoid a single generic component used for everything or uncontrolled one-off styling.
- Use creative composition at the component level: asymmetrical internal layouts, purposeful media placement, typographic emphasis, compact metadata rails, inline context, split actions, and distinctive empty states when each is relevant.
- Keep interaction feedback consistent even when visual anatomy differs.
- Avoid novelty that impairs recognition, speed, readability, keyboard operation, or touch use.
- Test long titles, long organization names, missing images, large values, empty content, localization, error messages, and permission states.

## 9. Component-level quality gate

For every key component family, review a rendered instance and record evidence for:

| Dimension | Reject when | Minimum acceptable result |
|---|---|---|
| Purpose and content | It exists because the template had one | Its content and action match a real task |
| Visual anatomy | Generic default shape with no hierarchy | Product-specific structure and clear information order |
| Contextual creativity | Same treatment as unrelated components | A deliberate concept appropriate to its role |
| System coherence | Random one-off styling | Shared tokens and predictable variants |
| Interaction | Dead, ambiguous, or missing states | Observable, accessible, truthful behavior |
| Responsive behavior | Clipping or indiscriminate stacking | Intentional adaptation preserving key information |
| Content resilience | Breaks with realistic values or errors | Handles long, missing, empty, and exceptional content |

For a brief requesting polished, creative, premium, or high-craft UI, no key dimension may score 1/5; purpose, anatomy, and interaction must score at least 3/5. A score requires rendered evidence. Source inspection alone is `NOT VERIFIED`.

## 10. Final rejection tests

Reject and revise when:

- Cards, forms, buttons, tables, filters, and menus all look like the same generic component family despite serving different roles.
- Every card uses the same icon circle, title, paragraph, badge, and action arrangement.
- Forms are only long columns of identical full-width controls without grouping or field-specific sizing.
- A table has no deliberate hierarchy for record identity, status, data, and row actions.
- A button's shape/color is the only meaningful distinction between action priorities.
- A component's only customization is a color, radius, shadow, border, or icon swap.
- A design system is interpreted as making all components identical.
- Creativity is implemented as random asymmetry, decoration, animation, or inconsistent controls.
- The most important component has no rendered or responsive evidence.

Fix the information model, component anatomy, visual hierarchy, interaction contract, or responsive transformation. Do not solve a component-craft problem with another gradient or border.
