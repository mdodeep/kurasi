---
name: kurasi-ui
description: "Design, build, redesign or audit web and product UI, landing pages, dashboards, forms and interactive components. Use for art direction, Tailwind CSS, library selection, responsive styling, motion, and correcting generic or repetitive layouts. Pair with kurasi for the shared workflow."
allowed-tools: Read Write Edit Glob Grep
license: MIT
metadata:
  author: mdodeep
---

# Kurasi UI

Use the resolved Kurasi mode and core Delivery Gate. Standalone use follows the same user scope, evidence requirements and project constraints. In audit mode inspect and report only. Resolve local references relative to this skill directory. If a companion is missing, use the guidance here and disclose any material limitation.

## Start with the task

- **Local change.** Preserve the application shell, established tokens, navigation and behavior. Read the affected component, check the styling choice once and verify the changed state plus adjacent breakpoints. Skip speculative redesign.
- **New surface or substantial redesign.** Read [visual direction](references/visual-direction.md) before laying out components. Use the sequence below. Apply both the operational and public-page standards to a product with both surfaces, each on its own routes.
- **Existing design or exact brief.** Preserve its identity. Treat screenshots according to their stated role. A screenshot of an unwanted result describes what to fix. Never clone it by default.

## 1. Make a concrete design decision

1. Inspect the brief, project design guide, current screen, actual content, assets, data, permissions, actions and routes. Capture a baseline if available. Identify one decision the primary audience needs to make.
2. For substantial work, extend the core Design Read with the focal object, reading sequence, phone transformation and meaningful interaction. For an open brief, compare two structurally different options in short notes. Choose one based on evidence. Do not make the user select a concept unless requested or materially blocked.
3. Define typography roles, spacing, surfaces, semantic colors, media treatment, component density and feedback. Decide which detail will be recognizable without the logo. Tie it to a real artifact, task or piece of content.
4. Replace vague style words with testable details. For elegance, tune measure, line breaks, alignment, contrast and optical weight. For dynamism, animate the relationship between a user's action and the changed object, retain context and make interruption safe. For an expressive brief, give real media or the product itself enough space to lead.
5. Give every section a job. Remove filler. A narrow measure for prose need not constrain images or tables. Avoid repeated generic two-column bands, dashboard panels of equal weight, and layouts held together by placeholder text.

## 2. Choose the implementation before writing styles

**Evaluate Tailwind CSS and suitable UI libraries for every UI project** (R-52). Use [Tailwind and libraries](references/tailwind-and-libraries.md) for new work, dependency changes, unfamiliar stacks or build issues.

- Prefer Tailwind on a new, compatible web stack without established styles. Keep a coherent existing system, including an earlier Tailwind major. Respect native, no-build, no-package and browser constraints. Do not migrate silently.
- Inspect the workspace manifest, actual imports, lockfile, CSS build, theme and existing primitives. Choose the most suitable maintained component for complex behavior after checking native and installed options. A project can benefit from an accessible unstyled control, an editable component, an icon set or a charting library without adopting an entire theme.
- Use utilities and component variants for shared structure. Write focused custom CSS for what the system cannot express cleanly. Avoid building another reset, utility framework or focus manager. No duplicated component libraries, blanket package installs or unreviewed generated files.
- Preserve behavior and define a product-specific treatment. Example for an incident queue — use the kit's dialog and focus handling, but design the trigger around the session, severity text, timestamp and the operator's next action. A ready-made demo screen is insufficient.

## 3. Build one working section, then the rest

Start with the dominant decision, real text, real media or a working example and one important state. Inspect it at actual size before propagating the layout. Use the appropriate references by task.

| Scope | Read and apply |
|---|---|
| Substantial design or redesign | [Visual craft and scorecard](references/visual-craft-and-component-design.md). Translate direction into proportions, rhythm, media, surfaces and state feedback. |
| Dashboard, ERP, portal, admin or data-heavy application | [Dashboard standard](references/dashboard-and-enterprise-application-design.md). Put the decision and its evidence together. Keep global context compact and preserve visible alerts. |
| Marketing or landing page | [Landing-page standard](references/landing-page-and-marketing-site-design.md). Build a narrative from evidence through a working action. Check beyond the hero. |
| Key component families | [Component craft](references/context-designed-component-craft.md). Adapt anatomy and states to the job. Consult the [component catalog](references/component-catalog.md) only to explore alternatives. |
| Forms, async work, overlays, or motion | [Micro-interactions](references/micro-interactions.md). Define trigger, acknowledgement, transition, confirmed outcome, cancellation, recovery and accessible equivalent. |
| Detailed implementation or review | [Implementation checks](references/implementation-checks.md). Select relevant sections for branding, shell, badges, tokens, media, controls, layout, interaction, accessibility and performance. |

Use `kurasi-copywriting` for visible copy. Verify claims and actions. Keep demo status clear, never invent proof and never publish instructions for the author as the finished page. When imagery is missing, build around a real specimen, legible diagram, working interaction or deliberate type composition.

Use `kurasi-layoutmobile` for responsive composition. Recompose key content for constrained containers. Keep labels, meaningful values and the primary path visible. Use `kurasi-human` for accessibility. Preserve semantic HTML, labels, contrast, focus, keyboard and touch operation, zoom, and reduced-motion behavior. Reserve media dimensions and load only code needed for the task.

## 4. Render, correct and verify

Use the core Delivery Gate, the relevant scorecards and `kurasi-qa-auto-suite` for full QA. Apply each applicable check independently.

- [ ] Verify the build and imports. Check generated styles for non-default variants, overlays and shared components in the production output where applicable.
- [ ] Inspect phone, tablet, intermediate and desktop sizes on significant work. Compare the first viewport with the whole page. Verify text scale, alignment, media crops, contrast, loading behavior and whitespace at actual size.
- [ ] Mentally hide the name. Identify what makes this interface specific to its users. If only stock blocks, interchangeable sections or decorative polish remain, change the dominant object, reading path or interaction and render again.
- [ ] Walk the primary task by pointer and keyboard. Exercise representative empty, pending, error, success, focus and permission states. Check touch and reduced motion. Verify motion in a running interface.
- [ ] Compare with the baseline at matching widths and states. Correct structural problems before tuning colors or borders. Recheck affected paths and retain evidence. In audit mode report findings and suggested changes without modifying the product.
- [ ] Cite the stack decision, visible change, behavior tested and evidence. Separate observed failures from missing evidence. Use `NOT VERIFIED` for unrendered visual quality. A clean build alone supplies no visual score.
