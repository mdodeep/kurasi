# UI implementation checks

Select sections by the affected component or task. Section numbers retain their original order. File names in this guide are relative to the references directory.

## Contents

- 5. Branding, header, and separator rules
- 6. Badge, label, chip, dot, and metadata rules
- 7. Layout composition: coherent, not mechanically symmetrical
- 8. Visual system and style consistency
- 8.9 Mandatory custom visual treatment: no flat template, no shape swapping
- 8.10 Component-level creative craft is mandatory
- 9. Interaction, behavior, and states
- 10. Content integrity and semantic clarity
- 11. UX consistency across the application
- 12. Responsive behavior
- 13. Accessibility and usability baseline
- 14. Common AI-slop patterns and required corrections
- 15. Performance and implementation quality

## 5. Branding, header, and separator rules

This section directly addresses common AI-generated header mistakes.

### 5.1 One brand identity, one time per context

- Inspect the actual logo asset before constructing the header. Determine whether it is a symbol mark, wordmark, or combined symbol-and-wordmark.
- If the logo asset already contains the full application name, **do not repeat the application name beside it**.
- If the logo is a symbol-only mark, a text wordmark may appear beside it when the product's established brand system calls for it.
- Do not add a second application title, tagline, eyebrow, or subtitle merely to fill header space.
- Do not repeat the application name in the header, breadcrumb, page title, and subtitle unless each occurrence serves a distinct navigational or contextual purpose.
- Do not add generic labels such as `ADMIN PANEL`, `MANAGEMENT SYSTEM`, `CONTROL CENTER`, or `DASHBOARD` beside the logo as decoration.
- Do not add a version number, environment, organization, or account label unless it is useful to the current user and accurate.

### 5.2 Separators and punctuation

- Never append a decorative bullet sequence such as `Application • Dashboard`, `SIM • Overview`, or `Admin • Management` merely to make a heading look designed.
- Do not use `•`, `|`, `/`, `—`, or repeated dots as arbitrary decoration in headers, titles, subtitles, metadata, or navigation.
- Separators are allowed when they express a real structure: breadcrumb levels, table column boundaries, date ranges, or clearly grouped metadata.
- Prefer semantic breadcrumb markup and its established separator over manually typed bullet characters.
- Do not place a colored dot next to a heading unless it represents an actual state such as online, active, live, or warning.

### 5.3 Header composition

- Header content should be limited to the elements needed for orientation and global actions: brand mark/wordmark, navigation where applicable, search only when useful, notifications when real, and account controls.
- Avoid duplicate user identity in both sidebar and header unless the two placements serve distinct functions.
- Keep header alignment stable, but do not force all controls into identical-width boxes or symmetric groups.
- Do not add empty header slots, ornamental separators, badges, or placeholder controls to balance the layout visually.

## 6. Badge, label, chip, dot, and metadata rules

### 6.1 Badge test

A badge is allowed only when it communicates a meaningful, current, and preferably actionable fact. Examples include:

- Record state: `Aktif`, `Nonaktif`, `Menunggu`, `Disetujui`, `Ditolak`
- A real count attached to the item it counts
- A genuine category or classification needed to scan or filter records
- A genuine release state such as `Beta`, when that state is accurate and relevant

Remove badges used only as decoration, including generic labels such as `OVERVIEW`, `WELCOME`, `MANAGEMENT`, `DASHBOARD`, `ADMIN`, `FEATURED`, `POPULAR`, `AI POWERED`, or `NEW` when they do not communicate a true state.

### 6.2 Do not badge every heading

- Section headings normally need a heading, not a pill.
- Navigation labels normally need text and an active state, not a badge.
- Form labels must be plain labels unless a real state or classification must be communicated.
- Do not create a pill above the page title that repeats the title or category.
- Do not add a label just because an example/template uses one.

### 6.3 Counts and status must be real

- Never fabricate notification counts, unread counts, user counts, totals, percentages, or status labels.
- A badge with `0` is shown only when zero is relevant; otherwise omit it.
- A live/online dot must correspond to actual presence or service state.
- Do not animate or pulse status dots continuously unless the underlying live state genuinely requires it.
- Use consistent semantic colors and text labels; do not communicate critical state through color alone.

### 6.4 Chips and tags

Use chips for real selected filters, removable tokens, or compact categories. Do not turn every word or piece of metadata into a chip. Avoid excessive chip wrapping and pill-shaped text decoration.

## 7. Layout composition: coherent, not mechanically symmetrical

### 7.1 Avoid the perfectly symmetrical dashboard template

Do not automatically produce:

- Four identical KPI cards in one row.
- A centered title with two identical columns below it on every page.
- Equal-width cards for content with different importance.
- A chart and table side by side simply because the grid has two columns.
- A mosaic/bento grid on every dashboard.
- Repeated three-column or four-column sections regardless of content.
- Identical card heights when content length and importance differ.
- Perfect left/right mirroring where it does not reflect the workflow.

A perfectly symmetrical arrangement is not inherently wrong. Use it only when the content is genuinely equivalent and the symmetry improves scanning. Do not use symmetry as a substitute for hierarchy.

### 7.2 Avoid arbitrary asymmetry as well

Do not create random offsets, uneven widths, diagonal composition, overlapping cards, floating panels, or inconsistent alignment merely to make the page look less generic. Asymmetry must express importance, workflow, grouping, or a real difference in content.

### 7.3 Composition rules

- Start with the user's primary task and the most important information.
- Place the primary content where the user's reading and interaction flow naturally leads.
- Give the most important content proportionate visual weight; secondary content should not compete with it.
- Align related edges, baselines, labels, and controls consistently.
- Use grids for structure, not as an instruction to make every cell equal.
- Vary component size only when the information hierarchy justifies it.
- Use whitespace to separate groups and show relationships. Do not fill whitespace with decorative cards, badges, icons, or labels.
- Keep related controls close to the content they affect.
- Avoid nested containers unless they communicate a genuine hierarchy or separate interaction context.
- Avoid card-in-card structures. Prefer a section heading and direct content within one clear container.
- Use one dominant page title. Supporting description is optional and must add context not already obvious from the title.
- Do not add a chart, quick-links panel, activity feed, or statistic row solely because a dashboard template includes one.

### 7.4 Grid, spacing, and alignment

- Define and reuse a spacing scale. Do not invent arbitrary margin and padding values per component.
- Use consistent page gutters and section spacing, with smaller gaps for related elements and larger gaps between distinct groups.
- Align columns and controls intentionally; avoid near-alignment that looks accidental.
- Use responsive columns based on the available width and the minimum viable content width.
- Do not leave a narrow orphan column, an empty grid cell, or an isolated card without a content reason.
- Do not make every section use the same vertical rhythm if the content structure differs.
- Do not compress complex forms or tables merely to preserve a desktop screenshot's proportions.

### 7.5 Page-specific layout decisions

A dashboard, list page, detail page, edit form, report, approval queue, and settings page have different jobs. Do not force them into one universal layout.

- **Overview/dashboard:** prioritize the decisions and indicators users need most. Use only relevant metrics and supporting visualizations.
- **List/index:** prioritize search, filters, record scanning, bulk actions, and pagination.
- **Detail:** prioritize identity, current status, key facts, history, and permitted actions.
- **Create/edit form:** prioritize field grouping, clear labels, validation, and a predictable action area.
- **Report:** prioritize parameters, date range, legibility, and export/print behavior.
- **Approval/workflow:** prioritize current step, decision context, evidence, approver actions, and audit history.
- **Settings:** prioritize clear categories and stable navigation; avoid dashboard-style KPI cards.

### 7.6 Dashboard quality floor

For substantial admin/dashboard work, apply the dedicated dashboard reference. Do not settle for a stack of wide outline panels and identical module boxes. Design the whole application shell, make the main decision/action obvious in the first viewport, use a deliberate content grid with differentiated module anatomy, and give data/empty states a proportionate visual treatment. If the user supplies a polished admin reference, extract its principles and craft level rather than cloning its layout or data. A substantial dashboard must pass the reference's rendered visual scorecard before it is described as complete.

### 7.7 Landing-page and marketing-site quality floor

For substantial public-facing marketing work, apply `landing-page-and-marketing-site-design.md`. Establish positioning, a distinctive hero composition, credible proof, a visitor narrative, section rhythm, meaningful media, a clear conversion path, and a deliberate responsive art direction. Do not ship a generic headline/button hero followed by repeated feature cards. The complete page—including forms, lower sections, navigation, and footer—must pass the rendered scorecard.

## 8. Visual system and style consistency

### 8.1 Design tokens

Define or reuse tokens for:

- Brand, primary, secondary, accent, neutral, success, warning, danger, and informational colors
- Text primary, secondary, muted, inverse, and disabled
- Page, surface, elevated surface, and overlay backgrounds
- Border colors and focus ring
- Typography families, sizes, weights, and line heights
- Spacing scale and layout gutters
- Border radii
- Shadow/elevation levels
- Breakpoints and container widths
- Motion durations and easing

Do not hardcode slightly different shades, radii, shadows, or spacing values in each component. Do not use every semantic color as a decorative accent.

### 8.2 Color

- Derive the palette from the existing brand or the product's audience and domain.
- Keep neutral surfaces as the foundation and use brand/accent colors for hierarchy and actions.
- Reserve semantic colors for real statuses and feedback.
- Do not use blue-purple gradients, rainbow gradients, neon combinations, or pastel gradients as a default identity.
- Do not color every card, icon, chart, and badge differently.
- Check contrast for text, controls, charts, and focus indicators.

### 8.3 Typography

- Use a consistent type scale and a small number of weights.
- Establish a clear hierarchy between page title, section title, field label, body text, and metadata.
- Avoid excessive uppercase, tracking, monospace headings, or giant display text in administrative interfaces.
- Do not use muted text for important instructions or critical values.
- Avoid duplicate title/subtitle copy and labels that merely restate adjacent content.

### 8.4 Radius, border, shadow, and elevation

- Use a small, consistent radius scale that distinguishes inputs, buttons, cards, and dialogs appropriately.
- Do not make every object a pill.
- Keep most surfaces flat or subtly separated. Apply shadows only where elevation communicates layering or interaction.
- Do not add thick borders and shadows to every card.
- Use glassmorphism only for a justified overlay/accent, not across navbar, sidebar, cards, and dialogs simultaneously.
- Glow is not a default interaction style. Use a clear focus ring for keyboard focus instead.

### 8.5 Icons and imagery

- Use the project's existing icon family. Do not mix Iconify, Unicons, Bootstrap Icons, Boxicons, Lucide, and Remix Icon arbitrarily on one interface.
- Choose icons by semantic relevance, not decoration. If no appropriate icon exists, use text.
- Keep icon size, stroke/fill style, baseline, and container treatment consistent.
- Do not use emoji as interface icons or scatter sparkle, rocket, star, magic, lightning, or AI-orb symbols as generic decoration.
- Use real product screenshots, relevant illustrations, or no illustration. Do not add generic 3D blobs or unrelated stock illustrations to fill space.

### 8.6 Art direction and visual finish

A coherent design system is necessary, but a token set alone does not make a page feel designed. For a substantial page or redesign, define a short art direction that connects the product identity to composition, typography, media, surfaces, depth, and motion.

**Art-direction brief**

Record the following before implementation:

- Product character and audience.
- Desired visual tone, such as editorial, technical, cinematic, warm, institutional, playful, refined, or utilitarian.
- Primary visual anchor: a real screenshot, photograph, video, illustration, diagram, data visualization, or typographic composition.
- Typography roles: display, heading, body, label, and code/technical text where needed.
- Surface language: flat, layered, outlined, tonal, textured, translucent, or elevated.
- Composition rhythm across the page.
- Motion language and reduced-motion equivalent.

**Do not ship a default-framework skin as the final design when a crafted result is requested.** Bootstrap, Tailwind, Preline, and similar tools are implementation aids, not an art direction. They may be used for grid, responsive utilities, accessibility primitives, and behavior, but customize the actual visual language: type scale, component proportions, spacing, color roles, surface treatment, icon sizing, borders, hover/focus states, navigation, and page composition. Do not simply restyle every default card with a different accent color.

**Visual composition requirements**

- A landing-page hero needs a clear visual idea, not only a headline placed over a generic background. Combine the message with an intentional visual anchor: real product UI, an authored diagram, an editorial image crop, a video composition, layered interface fragments, or a typographic treatment that belongs to the product.
- When a supplied image or video is important, art-direct its crop, focal point, overlay, contrast, foreground relationship, and responsive behavior. Do not cover it with a dark overlay by default if that destroys the asset's character.
- Avoid defaulting every page to a centered title followed by a uniform card grid. Use a sequence of compositions that matches the narrative: hero, proof/demo, editorial split, process, comparison, data/feature detail, or other structures only when they suit the content.
- Use intentional depth where it helps: overlapping media and content, layered surfaces, varied tonal planes, borders, texture, subtle gradients, perspective, or shadow. Do not stack effects indiscriminately.
- Use section transitions and changes in density to create pacing. Not every section needs a background band, card wrapper, or identical top padding.
- Keep a coherent grid and deliberate alignments even when the composition is asymmetric. Every offset, overlap, and crop must look intentional at all supported widths.
- Use high-quality, relevant assets. If real product screenshots exist, present them clearly and preserve their content. Never fabricate product UI or customer evidence.

**Visual finish pass**

After the first functional implementation, perform a separate refinement pass. Inspect the rendered page at real viewport sizes and tune:

1. Hero composition and focal hierarchy.
2. Display typography, line breaks, measure, and vertical rhythm.
3. Image/video crop, contrast, and relation to foreground content.
4. Section-to-section composition and density changes.
5. Surface depth, borders, shadows, gradients, and background transitions.
6. Component proportions, optical alignment, and spacing details.
7. Hover, focus, active, selected, loading, and transition states.
8. Motion timing, easing, stagger, continuity, and reduced-motion fallback.

Do not declare the page finished after only the structural pass. The refinement pass must make the rendered outcome visibly more considered, not just change source code.

### 8.7 Craft level by page type

- **Marketing/landing page:** use `landing-page-and-marketing-site-design.md`; build a distinct hero, persuasive narrative, authentic proof, meaningful media, varied section composition, bespoke component anatomy, clear conversion path, and deliberate responsive art direction.
- **Product/app dashboard:** use `dashboard-and-enterprise-application-design.md`; prioritize task clarity, navigation, data density, polished proportions, differentiated module anatomy, meaningful chart/table design, truthful empty states, and coherent component depth. Do not turn the app into a marketing page.
- **Documentation or content page:** prioritize reading comfort, typography, navigation, diagrams/examples where useful, and a deliberate editorial hierarchy. Do not apply dashboard cards to every paragraph.
- **Forms and workflows:** prioritize clarity and validation, with refined grouping, progress feedback, responsive states, and smooth but unobtrusive transitions.

### 8.8 Frameworks and component libraries are implementation tools, not art direction

Use the [Tailwind and library guide](tailwind-and-libraries.md) to select or reuse a compatible styling system and appropriate components. Do not treat their default demo appearance as the finished design when the brief requires a distinctive, polished product.

- Inspect the installed theme, tokens, component variants, and existing overrides before styling.
- Preserve the framework's semantic and interaction behavior, but tailor the visual layer to the product: typography, scale, spacing, density, proportions, surfaces, borders, colors, icon treatment, responsive composition, and feedback states.
- Establish shared tokens and a small set of component variants before applying one-off overrides across pages.
- Customize component anatomy when needed. A table, card, form, navigation item, or dialog should reflect its actual task instead of receiving the same rounded rectangle treatment as every other element.
- Avoid a shallow reskin where only primary color and border radius change while default component spacing, typography, shadows, density, and composition remain untouched.
- Do not replace an entire working design system just to avoid a framework look. Improve it incrementally and preserve accessibility and maintainability.
- Verify the rendered result at real routes and realistic content lengths. A component showcase or isolated screenshot is not sufficient evidence for application-wide consistency.

## 8.9 Mandatory custom visual treatment: no flat template, no shape swapping

This section is a required implementation standard for significant UI work. Read `visual-craft-and-component-design.md` before a new page, landing page, dashboard redesign, or substantial visual overhaul.

### A. Customization must change the design, not only the decoration

When the user asks for modern, elegant, dynamic, premium, smooth, expressive, or fully customized UI, do not ship the same structure with different colors, square corners, pill corners, borders, shadows, or badges. A shallow reskin is a FAIL.

Customize the relevant layers as one design system:

1. **Page composition:** change the arrangement and hierarchy to match the page's actual purpose. Decide which regions are open, grouped, full-bleed, editorial, data-led, media-led, or interactive.
2. **Typography:** define display, heading, body, metadata, numeric, and code roles. Tune measure, line breaks, size contrast, weight, and line-height. Do not merely import a fashionable font.
3. **Shape and surface language:** define where content sits directly on the page, where it needs a bounded surface, and where edges, rules, tonal planes, media masks, or elevation help. Do not boxify everything.
4. **Component anatomy:** tailor component proportions, density, layout, internal alignment, affordances, and variants. Changing only border-radius is not component customization.
5. **Color and material:** build meaningful roles for page background, surfaces, text, accent, semantic states, borders, and focus. Apply texture, gradients, depth, and transparency only where they strengthen the visual idea.
6. **Media:** use real assets or relevant visualizations. Art-direct crop, focal point, scale, overlay, and relationship to content. Never use unrelated imagery to fill a blank space.
7. **Interaction and motion:** customize state feedback and transitions through the shared motion vocabulary. Do not apply one generic animation preset to every element.
8. **Responsive composition:** preserve the design's identity while re-composing it for each viewport. Do not convert every desktop element into an identical mobile card.

The goal is a custom product experience, not a collection of individually unusual components. Reuse coherent primitives and shared tokens so the result remains maintainable.

### B. Boxification is a design defect when boundaries have no purpose

Do not automatically turn every content group into a card or panel. In particular:

- Do not use the same rectangular box for headings, feature descriptions, statistics, testimonials, steps, metadata, and images.
- Do not replace a meaningless pill badge with a square badge, outlined label, dot, or eyebrow. Remove the meaningless label.
- Do not make each navigation item, section title, or short data label a pill or boxed control.
- Do not present all features using the same icon + title + paragraph card anatomy.
- Do not put a card inside another card unless the inner boundary represents a distinct interactive or semantic context.
- Do not use a grid of identical boxes as the only visual rhythm across a long page.

Use open typography, editorial text blocks, structured lists, ruled rows, media-led sections, comparison layouts, timelines, diagrams, tables, and direct page-surface content where these better fit the information. Cards remain valid for independent objects, bounded summaries, selectable items, and interactive modules.

### C. Give each substantial page a composition plan

Before styling, define the page's composition sequence. For a long landing page, use distinct compositions where content supports them, for example:

- A hero that combines a clear message with a product-specific visual anchor.
- An open editorial introduction or problem statement.
- A visually strong before/after comparison or real product demonstration.
- A skill or feature explanation that uses grouping appropriate to the content rather than a repeated card grid.
- A process, architecture, or workflow diagram.
- A typographic installation/CTA section with real commands and copy feedback.

Do not use all examples automatically. Select, combine, reorder, or omit based on the product narrative. A dashboard or operational screen should use a different composition grammar from a marketing page.

For every major section, state internally what the section needs to communicate and why its chosen layout is suitable. If two adjacent sections have the same visual structure, verify that this repetition is useful rather than accidental.

### D. Build a product-specific component language

For each shared component category, define relevant variants and the rules that distinguish them. Examples:

- Buttons: primary, secondary, quiet/text, destructive, icon-only, pending, and disabled only as needed.
- Navigation: default, current, hover, focus, expanded, and mobile states with one clear active-location treatment.
- Data presentation: open metric, bounded metric, table row, trend visualization, or detail summary according to the data.
- Labels: plain text for metadata; semantic badge only for actual status or category; selected chip only for a real selection/filter.
- Surfaces: page plane, content surface, elevated overlay, and interactive surface only where the hierarchy requires them.

Do not create a variant for every individual component. Use a small, coherent set of primitives that can express actual differences in role, priority, state, and content density.

### E. Two-pass visual implementation is mandatory for substantial work

**Pass 1, structure and behavior:** implement content hierarchy, semantic markup, core layout, working interactions, data states, and responsive behavior.

**Pass 2, visual craft:** inspect the running page and deliberately refine composition, typography, component proportions, surface language, image treatment, optical alignment, section rhythm, motion, and responsive details. This pass must result in perceptible improvement in the rendered page; changing source tokens without inspecting the outcome is insufficient.

For requested high-craft work, use the visual craft scorecard in the shared reference. If the browser cannot be run, report the visual result as `NOT VERIFIED`, not as polished or complete.

### F. Final rejection tests

Reject and revise the page if any of these remain:

- It could be mistaken for an unmodified Bootstrap, Preline, Tailwind component demo, or admin template.
- Most sections use the same heading + same card grid composition.
- The only customization is color, radius, shadows, border, or changing pill labels to square labels.
- The visual system is coherent only because every component has the same shape and container.
- A modern/dynamic brief produces a static, flat, lifeless page with no meaningful motion or state feedback.
- Animation is present but generic, disconnected from user action, or repeated identically everywhere.
- The page looks attractive only in one hero screenshot while the remaining sections are unfinished or monotonous.

A restrained visual direction can pass. A default-looking result cannot pass merely because it is clean.



## 8.10 Component-level creative craft is mandatory

For substantial work, apply `context-designed-component-craft.md`. Every key component family must have a purposeful concept and anatomy derived from its user task, content, visual hierarchy, brand, interaction model, and responsive transformation.

- Cards must not default to the same icon-circle/title/paragraph/badge/action recipe. Choose featured, editorial, media-led, analytical, compact, row-based, selectable, or open-surface anatomy only when its role supports it.
- Forms must not become a monotonous vertical list of identical controls. Use meaningful field groups, field-specific widths, contextual help, progressive disclosure, review/step patterns, and responsive column logic when the actual workflow benefits.
- Tables must be designed for record identity, scan paths, data alignment, status, row actions, filtering, and narrow-screen behavior.
- Buttons, navigation, filters, tabs, dialogs, charts, uploaders, timelines, and other specialized elements must have distinct visual and interaction anatomy appropriate to their role.
- Keep the system cohesive through semantic tokens, shared spacing/type rules, consistent states, and a small number of purposeful variants. Do not introduce random one-off decoration or novelty that reduces usability.
- For key component families, inspect at least one realistic rendered instance plus relevant empty/error/disabled/loading states and responsive behavior. Source-only review is not visual proof.

A component is not custom merely because its color, radius, icon, shadow, or border changed. If unrelated elements still share the same generic anatomy, redesign the component structure and hierarchy.

## 9. Interaction, behavior, and states


Every control must have a real behavior or be removed. A control that only looks clickable is a defect.

### 9.1 Required interaction states

Implement the states relevant to each component:

- Default
- Hover (pointer devices)
- Focus-visible (keyboard)
- Active/pressed
- Selected
- Disabled
- Loading/pending
- Success
- Error/invalid
- Empty/no results
- Expanded/collapsed
- Read-only, where applicable

Do not create a state visually if the underlying behavior does not exist. Do not omit feedback for an action that changes or submits data.
Every meaningful user action must acknowledge input promptly. Keep the visual state, application state, and accessible state synchronized. Do not show a success state before a server-confirmed result or fabricate progress for work whose progress is unknown.

### 9.2 Micro-interaction system and behavior contract

For every meaningful control or dynamic UI region, define the complete behavior before styling it:

1. Trigger and preconditions.
2. Immediate acknowledgement that the action was received.
3. State transition and any motion used to explain it.
4. Actual result: navigation, selected value, persisted data, expanded content, or another observable outcome.
5. Pending, failure, cancellation, duplicate-action, and recovery behavior where relevant.
6. Keyboard, touch, screen-reader, and reduced-motion equivalents.

Use consistent tokens for timing and easing. Start with the shared reference ranges and tune by component size and task. Tiny control feedback should feel immediate; larger panels can move more slowly. Never delay a critical action until a decorative animation finishes.

Common patterns include:

| Component | Expected micro-interaction behavior |
|---|---|
| Button | Press feedback, hover on pointer devices, visible focus, pending/disabled state, truthful completion feedback |
| Navigation item | Hover/focus affordance, persistent current-page indicator, predictable menu open/close |
| Icon button | Clear pressed/focus state, accessible name, tooltip only when it adds needed clarity |
| Input | Focus/focus-within, validation state, clear error association, no disruptive shaking |
| Select/combobox | Keyboard-highlighted option, selected state, open/close feedback, loading/no-results behavior |
| Tabs | Current tab indication, keyboard model, coherent content transition |
| Accordion | Expanded/collapsed state and content visibility that does not clip focus or content |
| Dialog/drawer | Controlled entrance/exit, backdrop behavior, focus management, Escape and close behavior |
| Toast/snackbar | Accurate message, appropriate duration, optional undo only when the operation is genuinely reversible |
| Copy/upload/export | Pending and completed feedback tied to the actual clipboard/file operation |
| Table/list | Selection, expansion, row action and pending state linked to the correct record |

Do not add a visible animation for every state. Some changes should be immediate. Some states need text or an icon rather than motion. Follow `kurasi-human` for announcements, semantics, focus, target size, and reduced motion. Follow `kurasi-copywriting` for the actual words.

For CSS and JavaScript patterns, lifecycle rules, timing guidance, and review examples, read `micro-interactions.md`.

### 9.3 Buttons and actions

- Use one primary action per context where possible. Secondary actions must be visually subordinate.
- Button labels must describe the action (`Simpan`, `Tambah anggota`, `Unduh laporan`), not vague decoration (`Explore`, `Let's go`, `Discover`).
- Do not add arrows, sparkle icons, or external-link glyphs to every button.
- Do not use a button for navigation when a link is semantically correct.
- Do not show destructive actions as prominent primary actions without confirmation or appropriate safeguards.
- Do not invent toolbar actions or three-dot menus when no useful action exists.

### 9.4 Forms

- Give each field a persistent, visible label.
- Use helper text only when it clarifies format, consequences, or expectations.
- Show validation next to the affected field and summarize form-level errors when necessary.
- Preserve entered values after recoverable errors.
- Group fields by real subject or workflow, not arbitrary card boundaries.
- Avoid multi-step forms when one clear form is faster and safe.
- Do not add icons to every field.

### 9.5 Dialogs and notifications

- Use inline feedback for local problems, toast/snackbar for brief non-blocking outcomes, and dialogs only when the user must make a consequential decision or complete a focused task.
- Do not show a confirmation dialog for every harmless action.
- Do not stack modals or open nested modal flows without a strong requirement.
- Keep notifications factual, specific, and actionable.
- Avoid duplicate success toasts and persistent banners that repeat inline messages.

### 9.6 Motion

Motion is part of the interface language. A page may be visually static when the product calls for it, but a brief asking for dynamic, modern, smooth, lively, or expressive motion must result in visibly intentional motion.

Use a motion system rather than a pile of effects:

- **Entrance:** reveal the primary hierarchy in a considered order. Do not animate every DOM node with the same fade-up preset.
- **Continuity:** use transitions when navigation, panels, filters, tabs, or content states change so the user can understand what changed.
- **Interaction:** add precise hover, pressed, focus, drag, and selection feedback. Keep controls responsive and never delay an action for decoration.
- **Scroll:** use section reveal, pinned storytelling, or restrained parallax only when it helps the page narrative. Avoid scroll-jacking and effects that fight native scrolling.
- **Media:** coordinate video, image, and foreground movement without distracting from text or controls.
- **Timing:** use a small, consistent timing/easing vocabulary, but allow a deliberate hero sequence or important transition to have its own duration.
- **Reduced motion:** remove or simplify non-essential movement while preserving state feedback, content order, and functionality.

For a polished landing page, a useful motion plan may include a short hero entrance, staggered visual layers, subtle navigation state feedback, scroll-triggered section transitions, responsive image/media movement, and precise button/card hover states. Select a subset that suits the direction; do not apply all patterns indiscriminately.

Avoid perpetual floating, pulsing, bouncing, shimmer, random cursor trails, and parallax on every section. Never use motion to disguise weak composition or missing content.

Use existing project tools first. `gsap` may be appropriate for choreographed timelines or scroll-based sequences when it is already installed; `swiper` is for genuine carousels/sliders, not general page animation. CSS transitions and keyframes are often sufficient for small interactions. Add a motion dependency only for a concrete capability gap.

## 10. Content integrity and semantic clarity

- Never fabricate users, members, transactions, activity feeds, audit records, notifications, metrics, rankings, percentages, dates, or trend deltas.
- Use real project data where available. For prototypes, make sample data visibly and consistently identifiable as demo data.
- Keep table cells empty when data is absent; do not fill them with plausible-looking fake information.
- Use placeholders only as examples of expected format, not as substitutes for labels or persisted data.
- Use the same terminology across navigation, headings, forms, tables, alerts, and reports.
- Match the user's language. Do not mix Indonesian and English randomly.
- Avoid marketing slogans, generic welcome copy, repeated descriptions, and filler metadata in operational systems.
- Distinguish zero, unknown, unavailable, not applicable, and not yet loaded. They are not interchangeable states.

## 11. UX consistency across the application

A page is not finished merely because it looks good in isolation. It must fit the rest of the application.

- Reuse the same application shell, header behavior, navigation model, content width, page gutters, and responsive breakpoints.
- Reuse button variants, input sizes, table patterns, badge semantics, modal behavior, toast behavior, and empty/loading/error states.
- Keep page-title placement and action placement consistent across pages of the same type.
- Use the same icon family, typography scale, color tokens, border radii, shadows, and spacing scale.
- Keep statuses mapped to the same labels and semantic colors everywhere.
- Keep date, time, currency, number, and phone formats consistent with the locale and product rules.
- Do not create one-off component styles unless a real product requirement justifies the difference.
- Avoid duplicating components under different names. Extend an existing component with a variant when that is clearer than creating a near-copy.
- Preserve established behavior when editing a page unless the task explicitly asks to change it.

## 12. Responsive behavior

- Design for the actual supported breakpoints, not only a desktop screenshot.
- Decide what changes at each breakpoint: columns collapse, sidebar becomes a drawer, table gains an intentional overflow strategy, actions move, and content order changes only when it improves the task flow.
- Avoid horizontal page overflow, clipped controls, overlapping text, and tiny touch targets.
- Do not hide essential information on mobile merely to preserve a desktop composition.
- Ensure dialogs, dropdowns, date pickers, tables, and menus remain usable on touch screens.
- Use responsive tables or alternate card/list presentations only when the data and user task justify the change.

## 13. Accessibility and usability baseline

- Use semantic HTML elements and meaningful heading order.
- Associate every form control with a label.
- Provide keyboard navigation and visible focus indicators.
- Ensure dialogs manage focus correctly and return focus when closed.
- Provide accessible names for icon-only buttons.
- Do not communicate state through color alone.
- Respect reduced-motion preferences.
- Ensure adequate contrast and touch target sizes.
- Use `axe-core` or another existing accessibility tool only when available and appropriate; do not assume it is installed.
- Avoid custom controls when a native accessible control is sufficient.

## 14. Common AI-slop patterns and required corrections

| Pattern | Required correction |
|---|---|
| Logo already contains the application name, followed by the same name as text | Remove the duplicate text. Use the asset's actual logo variant. |
| `App • Dashboard` or `SIM • Overview` used as decorative heading copy | Remove the bullet sequence. Use a proper page title or semantic breadcrumb only if navigation context is needed. |
| Badge above every page or section heading | Remove it unless it communicates a real status/category not already expressed by the heading. |
| Colored dot beside every heading or menu item | Remove it unless it represents actual active/live/presence state. |
| Every section enclosed in a rounded card | Use direct sections, lists, tables, or simple containers where appropriate. |
| Four equal KPI cards regardless of importance | Show only useful metrics and give them hierarchy based on importance. |
| Perfectly mirrored columns for unrelated content | Recompose around reading order and task priority. |
| Random asymmetry, overlapping cards, and offset panels | Restore alignment; keep variation only when it communicates hierarchy. |
| Same card size and layout for all content | Use the correct component and proportion for each content type. |
| Gradient, glow, shadow, and blur on every surface | Return to brand tokens and use effects only for a clear hierarchy or interaction reason. |
| Sparkles, rockets, stars, and generic AI icons | Replace with relevant semantic icons or no icon. |
| Decorative left stripes, dots, and separators | Remove unless they encode a real state or structure. |
| Fake activity feed, fake chart data, and invented KPI deltas | Use verified data or a clearly labeled demo state; otherwise omit. |
| Search, export, refresh, or action controls that do nothing | Implement the behavior or remove the control. |
| Every action opens a modal or toast | Select feedback based on consequence and context. |
| Same sidebar + topbar + chart + table on every page | Use a page-specific layout based on the module's job. |
| Excessive explanatory text in an operational dashboard | Keep only information that supports the task. |
| Mixed icon libraries and inconsistent button styles | Standardize on the project's existing design system. |

## 15. Performance and implementation quality

- Avoid unnecessary dependencies, duplicate initialization, duplicate event listeners, and repeated DOM work.
- Avoid rendering heavy charts, maps, editors, and media players when they are not needed or visible.
- Use lazy loading for below-the-fold media, but do not lazy-load the page's actual largest above-the-fold image.
- Give images, video, and embedded media dimensions or an aspect ratio to prevent layout shift.
- Load third-party scripts asynchronously or defer them when appropriate.
- Avoid unnecessary animation scripts and scroll listeners.
- Do not report performance metrics unless they have been measured.
- Preserve the project's current build tool and module system. Do not mix Vite and Webpack configuration patterns without an explicit migration task.
