# Dashboard and enterprise application design standard

> Mandatory reference for substantial dashboards, admin panels, ERP/SIM systems, management portals, institutional applications, and other data-dense products. Read with `kurasi/SKILL.md`, `kurasi-ui/SKILL.md`, `kurasi-layoutmobile/SKILL.md`, and the relevant Human/QA skills.

## 1. Purpose and quality floor

This reference sets a higher craft floor for application interfaces. A dashboard can be readable, aligned, responsive, and functional yet still look unfinished or generic. Those are baseline requirements, not the complete design outcome.

For a substantial admin or enterprise interface, aim for a level of finish comparable to a carefully customized commercial dashboard reference: a coherent application shell, clear navigation hierarchy, contextual utility bar, deliberate page composition, confident information hierarchy, differentiated data modules, polished component anatomy, and credible interaction states. A user-supplied professional dashboard reference establishes a *quality floor*, not a layout, color palette, component set, or brand to copy.

**Do not ship a substantial dashboard that consists mainly of a plain header, a narrow unstyled sidebar, a long vertical stack of same-looking white outlined panels, and rows of identical module tiles.** That can be structurally valid, but it is not a finished visual design when the requested bar is higher.

A high-craft dashboard is not necessarily colorful, dense, dark, full of charts, or card-heavy. It is deliberately composed around the product's actual work. Do not add fake metrics, chart data, profile activity, alerts, quick actions, or status indicators to imitate a reference.

## 2. Decompose references into principles, not copies

When the user supplies a polished dashboard screenshot:

1. Identify the reference's reusable principles: shell structure, navigation clarity, content density, hierarchy, composition, typography, component variation, data presentation, surface treatment, and finish.
2. Separate those principles from brand-specific details such as logo, colors, wording, data, exact chart values, illustration, and proprietary assets.
3. Map each principle to the target product's audience, role model, workflow, data model, and identity.
4. Build a distinct target design. Do not reproduce the reference pixel-for-pixel or copy its sample data, text, brand, or component arrangement without a real product reason.
5. Verify the result at the same representative viewport when a fair visual comparison is requested.

A visual reference is evidence of the requested craft level. It is not permission to invent missing product facts or to ignore the target application's real constraints.

### When the dashboard is a negative example

Identify which element steals attention from the operator's decision. Reconcile the chart, counters and list against the same data before assigning space. If a count needs action, take the user to its filtered records and preserve context on return. When the table answers the same question as the chart, keep the representation that supports the task best. Keep required warnings and distinguish stale or missing data from zero. Inspect both a busy and quiet state. See [the exam supervision exercise](visual-direction.md).

## 3. Design the complete application shell

For applications with several modules or frequent daily use, treat the shell as a designed product surface rather than incidental scaffolding.

### 3.1 Navigation system

- Establish a clear information architecture for primary destinations, secondary groups, and contextual destinations.
- Use meaningful group labels and spacing to make the navigation tree scannable.
- Provide a strong active/selected state that remains legible without relying on color alone.
- Make expanded, collapsed, disabled, unavailable, and permission-filtered states visually distinct where those states exist.
- Keep the brand mark and product name proportionate. Do not repeat the identity in multiple header regions without a reason.
- Use icons from one family and only where they improve recognition or scanning. Labels remain the source of meaning.
- For role-based products, show only destinations that the current actor can actually use. Do not render dead links or placeholder modules as active features.
- Choose sidebar width, density, hierarchy, and collapse behavior based on the actual number and frequency of destinations; do not copy a fixed template width blindly.

### 3.2 Global utility bar

Add only the tools the application genuinely needs, but design the region as a deliberate global utility layer. Depending on the product this may include global search/command access, organization or unit context, period selection, notifications, help, theme, and account controls.

- Distinguish global context from page-specific filters and actions.
- Do not add non-functional search, notification, language, theme, or profile controls as decoration.
- Keep the utility bar visually quieter than the page's main task while preserving clear affordances.
- Avoid squeezing long organization, role, or period names into tiny controls; provide a sensible responsive treatment.

### 3.3 Page heading and local actions

A substantial page normally needs a clear page identity and a coherent action area:

- Use breadcrumbs only when they improve location awareness in a deep hierarchy.
- Give the page one dominant title. A subtitle is useful only when it explains scope or purpose not already obvious from the title.
- Place date range, unit/scope, role context, filters, and page actions near the content they govern.
- Group related actions by priority; avoid a lone oversized CTA floating far from the task it changes.
- Preserve the user's current context when switching organization, period, or role. Make scope changes explicit when they affect the data shown.

## 4. Compose the dashboard around decisions

Before choosing cards or a grid, write a one-line answer to: **What should this user understand or do first on this screen?** Then map the real information into a hierarchy.

A useful composition plan often includes a selection from these zones, not every zone:

1. **Context zone:** page identity, unit/organization, period, role, and relevant filters.
2. **Priority zone:** the most important current condition, pending decision, exception, or next action.
3. **Performance zone:** a small set of verified key metrics with meaningful units and comparison periods.
4. **Analysis zone:** one primary visualization or report answering a specific question, with secondary analysis only where it helps.
5. **Work queue zone:** pending approvals, upcoming tasks, unresolved items, or recent activity when the product genuinely has them.
6. **Module discovery zone:** links grouped by workflow or domain, not a wall of identical decorative tiles.

### 4.1 Use deliberate page geometry

- Establish a stable page grid and consistent gutters, then use different column spans and component proportions according to importance.
- An asymmetric main/secondary split (for example, a wider analysis region with a narrower contextual rail) can create useful hierarchy, but it is not a universal dashboard preset.
- Give the first viewport a meaningful focal point. Do not spend most of it on a large, low-density panel that contains only a heading, one sentence, and a couple of controls.
- Avoid a long sequence of full-width bordered panels when a compact toolbar, open section, split layout, table, or grouped list communicates the same information more efficiently.
- Use a mix of open page regions, contained analytical modules, tables, grouped rows, and contextual surfaces. Every visual boundary must communicate a real relationship.
- Do not fill whitespace with decorative cards. Fix weak hierarchy, proportions, or content grouping instead.
- Do not force every dashboard to use the same hero + four KPIs + chart + activity template. Choose the composition from the domain and the actor's first decision.

### 4.2 Give modules different anatomy for real reasons

A metric, trend chart, pending queue, data table, activity stream, scope selector, form, and module link serve different tasks. Their structure should reflect their role:

- A metric emphasizes the value, unit, time period, and relevant comparison; it does not need a full card if an aligned summary row works better.
- A chart needs a question-led title, useful period/scope, legible axes/legend, and an explanation or summary when interpretation is not immediate.
- A task queue emphasizes status, owner, due date, priority, and the next permitted action.
- A data table emphasizes scanability, filtering, sorting, row identity, and meaningful row actions.
- A module link should feel like navigation, not a fake metric card. Group module links by domain and show availability/lock states honestly.
- A role or organization switcher should be visually identifiable as a context control and should explain the active context where ambiguity would be costly.

Repeated elements should share a component system, but component variants must reflect their different jobs. Consistency is not sameness.

## 5. Data, empty states, and truthful density

Visual polish must never come from fabricated data.

- Use only real data, explicitly labeled demo data, or clearly identified placeholders allowed by the user.
- Never invent KPI values, percentage changes, graph trends, dates, member counts, transactions, audit activity, notifications, or rankings.
- If the backend/data model is not ready, design a deliberate unavailable/empty state rather than filling the screen with fictional statistics.
- A useful empty state should explain **what is unavailable, why it is unavailable when known, what becomes available next, and what the user can do now**. Include a relevant action only if the action exists.
- Avoid turning a no-data message into a giant empty bordered panel. Use a proportionate status region, concise context, and a clear next step. For staged rollouts, show only verified stage information and real prerequisites.
- Distinguish `no data yet`, `not configured`, `not authorized`, `loading`, `failed`, and `temporarily unavailable`. They are not interchangeable.
- Do not use demo values that visually resemble production values unless the product explicitly enters a demo environment and labels it clearly.
- Do not draw empty charts with invented lines or percentages. If a visualization cannot be populated truthfully, use a designed empty state or an explanatory static framework that contains no implied data.

**Density rule:** use available space to improve scanning and decision-making, not to inflate containers. A short control group should remain compact. A large explanatory region must contain enough real context to justify its size.

## 6. Visual system for enterprise products

Enterprise does not mean plain Bootstrap defaults, monochrome outlines everywhere, or a sea of identical white cards.

- Establish a confident type hierarchy for page title, module title, metric, body, label, metadata, and table content. Numeric values should be visually legible without overpowering their units or context.
- Create a restrained but identifiable brand language using the real logo, brand colors, typography, icon family, and domain-appropriate motifs. Do not invent a replacement identity.
- Use surface contrast and depth selectively: page plane, main content surface, selected/interactive surface, and overlays may have different treatments when they improve hierarchy.
- Combine subtle borders, tonal surfaces, shadow/elevation, and spacing intentionally. Do not border every section to make its structure visible.
- Avoid relying on one green/blue accent to make an otherwise default layout look branded. The brand should influence typography, hierarchy, navigation, active states, visual motifs, and component details as a coherent system.
- Give charts, tables, forms, navigation, dropdowns, and buttons equal attention to detail. A decorated welcome banner cannot compensate for unfinished modules below it.
- Use a consistent icon system; do not add a colored icon medallion to every statistic merely to make the screen look populated.
- Refine hover, focus-visible, active, selected, disabled, loading, success, and error states. Motion should be purposeful and coherent, not a blanket fade/slide animation.
- Respect the existing design system if it is established and sound. Elevate it through coherent variants instead of creating a competing one.

## 7. Page-type patterns

Use the pattern that matches the actual screen. These are design starting points, not templates to paste unchanged.

| Screen type | Typical priority | Suitable composition options |
|---|---|---|
| Operational overview | Exceptions and next actions | Context header, priority queue, a compact verified KPI band, supporting trend/volume view, recent activity |
| Analytical dashboard | Explain performance and change | Date/scope toolbar, lead metric, primary chart, secondary comparison, detailed table or report |
| Organization portal | Current unit and role context | Organization/period context, permission-aware module navigation, current tasks, verified status summaries |
| Membership or registry | Find and maintain records | Search/filter toolbar, membership state summary, dense list/table, detail preview, explicit empty/permission states |
| Approval/workflow | Decide and track progress | Pending queue, status/step progress, evidence, approver action area, audit history |
| Finance/administration | Reconcile and control | Period context, balance/transaction summary, filters, table/report, exception/approval region; no fake balances |
| Settings | Configure reliably | Clear category navigation, grouped forms, saved-state feedback, destructive actions separated from routine settings |

Do not add an activity feed, chart, hero, or metric strip unless it supports a real user need and the data exists.

## 8. Visual quality gate: minimum dashboard standard

For substantial dashboards or admin screens, perform a human visual review using rendered screenshots. Rate each applicable dimension from 1 to 5 and cite a region/viewport as evidence:

| Dimension | 1 — weak | 3 — sound | 5 — highly considered |
|---|---|---|---|
| Application shell | Generic/unstructured navigation and header | Clear shell and active states | Cohesive, refined shell with purposeful utility/navigation hierarchy |
| Information architecture | User cannot identify the primary task | Primary and secondary tasks are distinguishable | Every region reinforces a clear role-specific workflow |
| Composition and density | Large low-value panels or repeated grids | Efficient, balanced grouping | Strong first-viewport focal point and varied but coherent zones |
| Typography and hierarchy | Nearly uniform text weights/sizes | Readable page/section/value hierarchy | Refined scale, numeric hierarchy, wrapping, and scanning rhythm |
| Component craft | Default or identical modules | Consistent components with useful variants | Precise anatomy, proportions, states, and cross-screen consistency |
| Data presentation | Unclear units, fake or decorative charts | Truthful, legible data and empty states | Question-led visualization and concise interpretation with complete context |
| Brand and surface language | Generic styling or token-only reskin | Coherent product identity | Distinctive, restrained identity integrated through shell and components |
| Interaction finish | Static/dead-looking controls or state gaps | Clear common states | Prompt, coherent, accessible feedback and refined transitions |
| Responsive composition | Desktop-only or generic stacked cards | Usable responsive reflow | Deliberately recomposed shell and data workflows across viewport classes |

**Minimum pass for a brief that requests professional, modern, custom, or polished dashboard quality:**

- At least **3/5** for Application shell, Information architecture, Composition and density, Typography and hierarchy, Component craft, and Brand and surface language.
- At least **3/5** for Data presentation when the screen contains data or data states; do not penalize a truthful no-data phase for missing charts, but assess the quality of its empty state.
- No `1/5` score may be averaged away by a high score elsewhere. Fix every critical craft gap before calling the visual redesign complete.
- Scores require rendered evidence. If the browser cannot be run, record `NOT VERIFIED`; do not invent a score.

A pass does not mean copying a reference or adding every feature listed in this document. It means the delivered interface has a deliberate design system and comparable care in hierarchy, density, composition, and finish.

## 9. Dashboard final rejection tests

Reject and revise the result if any of the following remains for a substantial admin/dashboard task:

- The main page is mostly a vertical stack of identical white, bordered, rounded panels.
- A large portion of the first viewport is occupied by a low-information panel containing only a heading, a sentence, and one or two controls.
- A module directory is a wall of same-looking boxes with no meaningful grouping, priority, or navigation hierarchy.
- The shell contains a sidebar and header but neither communicates active location, role/scope, nor useful global actions.
- The content hierarchy is almost entirely bold headings plus identical small body text, with no distinct visual priority for key values or tasks.
- A prominent CTA is visually detached from the task or context it affects.
- The page uses a color swap, radius change, or shadow addition as its only redesign.
- Charts, KPIs, notification counts, or activity records are fabricated to imitate a reference.
- Only the first viewport is polished while the rest of the page falls back to generic repeated modules.
- The responsive version simply stacks every desktop box in the same order without reconsidering the task.

When a rejection applies, explain the structural cause and revise information hierarchy, page geometry, module anatomy, or application shell. Do not prescribe another arbitrary border or gradient.
