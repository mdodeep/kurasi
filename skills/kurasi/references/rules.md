# Kurasi rules R-01 through R-51

Use the section names and rule IDs below with the core Delivery Gate. R-52 through R-54 are in the core entry point. Cross-skill paths start at the installed skills directory.

## Contents

- Group 1 — Hard Gate
- Group 2 — Purpose-Gate
- Group 3 — Quality Locks

## Group 1 — Hard Gate

Breaking any Hard Gate rule is a FAIL.

### R-02 — Copywriting punctuation and clarity

- Do not use the em dash character (`—`) in agent-authored UI copy.
- Use commas, periods, colons, parentheses, or a properly structured sentence instead.
- Write naturally and specifically. Avoid generic marketing language and repeated statements.
- This restriction applies to text written by the agent, not to user-provided content that must be preserved. If preserving a supplied sample creates a conflict with this rule, explain the conflict and ask before changing the source text.
- Documentation of this rule is exempt, including rule headings, examples, and references in this skill.

### R-03 — Responsive behavior

- Design for the supported viewport sizes from the beginning, not as a final patch.
- No unintended horizontal overflow, clipped content, overlapping controls, or text escaping its container.
- Navigation, forms, tables, dialogs, charts, and action areas must adapt intentionally to small screens.
- Touch targets should generally be at least 44 by 44 CSS pixels where practical. If a compact control must be smaller, provide adequate spacing and an accessible alternative.
- Do not hide important information or actions merely to make a mobile screenshot look clean.
- Verify real content lengths, not only short placeholder strings.

### R-17 — Data and numbers

- Never invent statistics, counts, percentages, totals, monetary values, trends, growth deltas, or performance numbers.
- Use values from an actual data source, clearly labeled sample/demo data, or omit them.
- Do not imply that placeholder data is live or production data.
- A zero value is meaningful only when the application actually knows the value is zero; unknown is not zero.

### R-18 — Testimonials and social proof

- Never fabricate testimonials, ratings, customer names, job titles, company logos, customer counts, or user portraits.
- Use verifiable material with permission, clearly labeled demo content, or no social-proof section.
- Do not create a testimonial section simply because a landing-page template contains one.

### R-23 — Clarification and visual assets

- Do not invent identity-bearing assets or claims, including official logos, brand marks, profile photos, named people, testimonials, organization seals, or official documents.
- If the requested result depends on an unknown brand asset or identity decision, ask one focused question when practical.
- For ordinary non-identity visuals, use existing approved assets, a neutral placeholder, or no asset. Do not block implementation with a long questionnaire when a safe placeholder is sufficient.
- Reserve visible placeholders for requested templates, wireframes and explicitly unfinished drafts. For a finished page, remove an unsupported block, use a verified alternative or report what still blocks delivery.
- If the user has already provided explicit instructions or assets, use them without asking again.

### R-24 — Navigation integrity

- Every navigation link must lead to an existing page, route, section, or external destination that is intended by the product.
- Do not create ghost links or menu items for imagined modules.
- If a feature is not implemented, omit it from navigation unless the product owner explicitly wants a visible roadmap item. In that case, label it accurately as unavailable or coming soon.
- Keep navigation structure consistent across related screens and respect the user's actual role and permissions.

### R-25 — Color contrast

- Meet WCAG 2.2 AA text contrast: at least 4.5:1 for normal text and 3:1 for large-scale text.
- WCAG large-scale text means at least 18 pt regular (approximately 24 CSS px) or 14 pt bold (approximately 18.67 CSS px). Do not treat any heading or any text at 18 CSS px as large automatically.
- Compare the unrounded contrast ratio with the threshold. Do not round a near-miss up to a pass.
- Meaningful visual information needed to identify UI components, states, and essential graphical objects generally requires 3:1 against adjacent colors under WCAG 1.4.11, subject to its scope and exceptions. This does not apply indiscriminately to decorative borders or inactive components.
- Check final rendered/composited colors across gradients, images, transparency, hover/focus/selected states, and every shipped theme. A solid-hex contrast checker cannot inspect those rendered conditions by itself.
- Do not rely on color alone to communicate status, errors, selection, or required fields.
- When the Human skill is installed, consult `kurasi-human/references/WCAG.md` and use `kurasi-human/contrast-check.py` (or an equivalent verified checker) for solid sRGB color pairs.

### R-26 — Functional interactive elements

Every interactive element must perform its advertised action or be removed.

Examples of valid behavior include:

- A link navigates to a real route or section.
- A button performs an action or submits a form.
- A dialog opens, closes, and handles Escape where appropriate.
- A tab, menu, accordion, filter, or toggle changes state as expected.
- A form validates, submits, and displays a meaningful result.
- A copy, export, download, upload, print, or share action actually works.

Do not ship dead buttons, fake dropdowns, decorative controls that resemble inputs, or clickable `div`/`span` elements in place of semantic controls. If a requested feature cannot be implemented, explain the limitation and do not disguise it as working.

### R-27 — UI states

Data-driven components must implement the states that apply to their behavior:

- Loading or pending
- Empty or no results
- Error or failed request
- Success or completed action
- Disabled, read-only, or permission-denied where relevant

Different causes need distinct messaging. For example, an empty first-use list, a search with no matches, a failed request, and an access-denied state are not interchangeable. State text should explain the situation and the next useful action when one exists.

### R-28 — FAQ relevance

- Do not add an FAQ by default.
- Every FAQ item must address a real product-specific question or user concern.
- Do not add generic template questions simply to fill page space.
- If no verified or useful questions are known, omit the FAQ.

### R-32 — Keyboard accessibility

- Interactive elements must be reachable and operable using the keyboard.
- Tab and Shift+Tab order must follow a logical reading and interaction order.
- Native buttons and links must retain native keyboard behavior.
- Dialogs must manage focus appropriately and support Escape where expected.
- Every keyboard-focused element must have a visible focus indicator.
- Never remove focus outlines without providing a clearly visible replacement.

### R-33 — No source or CSS patching through string-replacement scripts

- Do not implement UI features by running ad hoc scripts that rewrite source files or CSS through fragile string replacement.
- Implement features in the correct source module, stylesheet, component, or build configuration.
- Use codemods or migration tooling only when they are appropriate, scoped, repeatable, and reviewable. Do not leave one-off patch scripts as the implementation of a feature.

### R-34 — Theme integrity

- Do not add a theme toggle unless it is requested, part of the existing product, or a real user need.
- If the product supports multiple themes, every shipped theme must work across components, charts, forms, dialogs, states, and breakpoints.
- Do not leave partial dark mode, unreadable chart labels, broken logos, or inconsistent surface colors.
- Do not force dark or light mode solely because it is fashionable. Follow the brand, product context, and existing application behavior.

### R-35 — Verify before delivery

- Run the relevant development server, tests, type checks, lint, or production build when the project provides them and the environment permits.
- Inspect browser/runtime console output when a browser is available.
- Exercise interactive behavior, not just visual appearance. Check the controls affected by the task, including navigation, forms, dialogs, filters, tabs, menus, and responsive navigation.
- Check relevant themes, viewport sizes, and data states.
- Record what was actually tested and what was only inspected in code.
- Never claim a build, click-through, accessibility audit, or browser test passed if it was not run.
- If the environment prevents execution, state the limitation and provide the strongest available code-level review instead.

### R-36 — No fabricated claims

- Do not invent product capabilities, security claims, compliance status, certifications, uptime, performance improvements, customer relationships, or operational guarantees.
- Claims such as SOC 2, ISO 27001, "enterprise-grade security", or quantified performance gains require real evidence.
- If evidence is absent, omit the claim or label the content as an unverified draft requiring confirmation.

### R-37 — Design direction required

- Before significant UI work, inspect `DESIGN.md`, existing design tokens, brand guidelines, reference screens, and the current product UI.
- If a direction exists, use it as the source of truth. Do not introduce a competing visual language.
- If the direction is incomplete, infer only what the project evidence supports and record the assumptions.
- Ask one decisive question only when an unresolved choice materially changes the design and cannot be safely inferred. Do not ask a long list of aesthetic questions.
- If no design direction exists and the user cannot be asked, label the work **draft without direction** and derive a provisional composition from the main task and available evidence. Do not present it as final brand-approved design.
- When direction is missing and the user cannot be asked, choose a coherent default based on the product type rather than defaulting every dial to 1. For a public-facing landing page or product showcase, a useful starting point is `ENERGY 2-3 / RHYTHM 2-3 / MOTION 2`; for a dense operational dashboard, `ENERGY 2 / RHYTHM 2 / MOTION 1-2` may fit better. These are provisional defaults, not universal presets. Label the result **draft without direction** and do not present it as brand-approved.
- If the supplied direction explicitly requests a pattern that conflicts with a Hard Gate, explain the conflict and offer a compliant alternative. For a Purpose-Gate conflict, explain the trade-off and ask whether the user wants to keep or change the pattern.

### R-38 — Real content or honest placeholder

- Every factual claim, feature, record, user, activity, notification, statistic, navigation item, and product capability must come from real project information or be explicitly marked as sample/demo/placeholder content.
- Do not fabricate realistic-looking production content.
- Use empty states when there is no data. Do not fill empty tables, cards, or feeds with fictional records to improve appearance.
- Keep placeholder conventions consistent and obvious. Do not mix placeholder names, real data, and generated data without clear distinction.

### R-39 — Accessible semantics and affordances

- Use native semantic elements: buttons for actions, anchors for navigation, labels for fields, and appropriate form controls.
- Every control must have an accessible name. Icon-only buttons need an accessible label or visually hidden text; decorative icons should be hidden from assistive technology.
- Every meaningful image needs appropriate alternative text. Decorative images use empty `alt` text.
- Every form field must have a programmatically associated visible label. Placeholder text is not a substitute for a label.
- Provide clear hover, focus-visible, active, selected, and disabled states where applicable. Do not communicate state through color alone.
- Use `cursor: pointer` for pointer-operated controls and `cursor: not-allowed` for disabled controls where appropriate. Do not apply pointer cursors to non-interactive decoration.
- Respect `prefers-reduced-motion`. Non-essential motion should stop or reduce when requested by the user's system preference. Motion lasting longer than five seconds must have a way to pause, stop, or hide it unless it is essential.
- ARIA must supplement native semantics, not contradict them. Do not add roles or states that misrepresent an element.
- For a complete HTML document, provide a valid document structure, meaningful unique `<title>`, correct document language, landmarks, logical heading hierarchy, and a viewport configuration that does not block user zoom.

### R-40 — Performance and layout stability

- Provide intrinsic `width` and `height` or a stable `aspect-ratio` for images, video, iframes, and other media where dimensions are known.
- Reserve space for content that loads later to prevent layout shifts.
- Do not lazy-load the primary above-the-fold image when it is the page's likely Largest Contentful Paint element. Use eager/high-priority loading when justified; lazy-load appropriate below-the-fold media.
- Defer or asynchronously load non-critical third-party scripts. Do not block first render with optional analytics, chat, or embed scripts.
- Avoid shipping unnecessary large libraries, duplicate frameworks, unused icons, or unneeded animation code.
- Never report a Lighthouse score or Core Web Vitals result that was not measured. Say "not measured" when no field or lab measurement exists.

### R-44 — Micro-interaction feedback and cross-component consistency

- Every meaningful user action must receive an immediate, perceivable acknowledgement and a truthful outcome. The response may be visual, textual, auditory, haptic where supported, or a combination appropriate to the platform; do not add feedback channels that the product does not need.
- Define the interaction contract for each meaningful control: trigger, immediate acknowledgement, transition, resulting state, failure/cancellation behavior, and accessible equivalent.
- Implement relevant states consistently: hover on hover-capable devices, focus-visible, pressed/active, selected/current, expanded/open, disabled, pending/loading, success, and error. Do not manufacture states that do not apply.
- The rendered appearance, accessible state, and application/backend state must agree. Never show success before the operation succeeds, fake progress, or leave a control visually active while its action is blocked.
- Keep shared motion tokens and interaction conventions across equivalent components and pages. Different components may have different choreography when their behavior or hierarchy genuinely differs.
- Do not animate every element or add motion to every action. Micro-interactions must clarify feedback, orientation, continuity, or responsiveness; decorative movement without a purpose fails the purpose test.
- Use existing CSS, framework transitions, and installed motion tools first. Avoid adding a dependency for a trivial hover or press state.
- Respect keyboard, touch, pointer, assistive-technology, and `prefers-reduced-motion` behavior. Reduced motion must preserve the same information, feedback, and task completion.
- For detailed component patterns and implementation guidance, consult `kurasi-ui/references/micro-interactions.md` when available. `kurasi-human` owns accessibility behavior; `kurasi-layoutmobile` owns responsive/touch adaptation; `kurasi-copywriting` owns interaction messages; `kurasi-qa-auto-suite` owns execution evidence.


## Group 2 — Purpose-Gate

The following techniques are allowed when they have a real purpose. They fail when used as automatic decoration, without an identifiable design or usability reason, or in excessive combinations.

### R-01 — Color and gradients

- Do not use blue-purple, blue-cyan, purple-pink, rainbow, neon, pastel, or glow-heavy gradients as the default identity without product or brand justification.
- A gradient is allowed when it belongs to the established brand or clearly supports hierarchy, state, or a specific visual goal.
- Do not apply the same gradient to every section or card.

### R-04 — Icons

- Choose icons by meaning and user recognition, not because an icon library is fashionable.
- Avoid generic sparkle, star, magic, lightning, diamond, robot, or orb imagery when it does not represent the feature.
- Follow the project's existing icon family. Do not mix multiple icon libraries randomly.
- If no icon clearly improves recognition, use text or no icon.

### R-06 — Typography

- Choose typefaces for brand character, readability, language coverage, and product context.
- Do not default to oversized monospace headings, extreme letter spacing, or all-caps labels for a generic technical aesthetic.
- Use a consistent, readable type scale. Do not choose a font merely because it is a common AI default.

### R-07 — Backgrounds and textures

- Grid patterns, dots, graph-paper lines, noise, blobs, and decorative textures are not defaults.
- Use a pattern only when it contributes to the product's identity, grouping, or content comprehension.
- Never add background decoration merely to fill empty space.

### R-08 — Arrows and directional decoration

- Arrows are not a default suffix for every button, link, or heading.
- Use directional indicators only when they clarify navigation, movement, expansion, or an external destination.
- Do not use arrows as decorative punctuation.

### R-09 — Badges, labels, chips, and status dots

- Badges and labels must communicate a meaningful state, classification, count, or action-relevant attribute.
- Do not add badges to headings, page titles, navigation groups, or cards merely to create visual interest.
- Do not repeat a title or adjacent text inside a badge.
- Do not use fake `NEW`, `LIVE`, `BETA`, `ONLINE`, `AI POWERED`, `POPULAR`, or `SECURE` labels.
- A colored dot must represent a real state. No decorative dot, glow, or endless pulse beside a heading or application name.
- Use semantic colors consistently and provide text or another cue where color alone would be ambiguous.
- The detailed header, branding, badge, and separator rules live in `kurasi-ui`.

### R-10 — Glassmorphism

- Glass effects are optional accents, not a default surface treatment.
- Do not apply blur to the navbar, sidebar, cards, dialogs, and overlays simultaneously.
- Use glass only when it improves layering or serves an established visual identity. Ensure legibility and performance.

### R-12 — Shadow and elevation

- Shadows communicate elevation and layering. They are not decoration for every container.
- Most content surfaces should not need a prominent shadow.
- Use a consistent elevation scale and reserve stronger shadows for elements that genuinely float above the page.

### R-13 — Glow

- Glow is not a substitute for contrast, focus indicators, or semantic state.
- Do not apply glow to every card, button, badge, icon, border, and background.
- If used, keep it restrained and tied to a clear brand or interaction purpose.

### R-14 — Feature cards and repeated containers

- Do not force all content into identical cards.
- Use cards when they provide grouping, separation, interaction, or scanability.
- Vary card size or treatment only when content importance or behavior justifies the difference.
- Prefer a direct list, table, section, or plain text over an unnecessary card.

### R-19 — Motion and animation

- Treat motion as a legitimate part of visual craft, not as decoration that must be removed to avoid AI slop.
- When the brief asks for a modern, lively, smooth, cinematic, expressive, or interactive experience, design a coherent motion system instead of shipping a static page by default.
- Choose motion that supports orientation, hierarchy, continuity, feedback, storytelling, or perceived responsiveness. Suitable techniques may include choreographed entrance sequences, section reveals, layered parallax, hover/press responses, shared-element transitions, animated navigation states, progress feedback, and deliberate media movement. Use only the techniques that fit the product.
- Avoid applying the same fade-up to every element. Vary timing, distance, scale, clipping, and trigger only when the composition benefits. Do not stack effects merely to make the page look animated.
- Avoid perpetual floating, pulsing, bouncing, shimmer, and auto-moving decorations unless they represent a real ongoing state or serve a clear experience.
- Motion must remain responsive, interruptible where appropriate, and consistent with the interaction model. Respect `prefers-reduced-motion`; provide a reduced or static alternative without removing necessary state feedback.
- Use the project's existing motion tools first. Do not add a large animation dependency for a few small transitions.

### R-22 — Illustrations and imagery

- Use imagery that belongs to the product, its users, or its content.
- Do not use generic illustrations or 3D blobs simply to make a page look finished.
- Prefer real product screenshots or diagrams when they are accurate and authorized. Otherwise use a deliberate placeholder or no image.

## Group 3 — Quality Locks

These rules preserve product fit and consistency. They do not mandate a universal style.

### R-05 — Layout and page structure

- Build each page around its actual content, user task, and decision flow.
- Do not default to a generic landing-page or dashboard template.
- Do not automatically choose a sidebar + topbar + four KPI cards + chart + table layout.
- Do not default to a bento mosaic, three-step process, three-column pricing layout, generic logo bar, fake terminal, or four-column footer.
- Do not force perfect symmetry: equal card sizes, mirrored columns, or evenly distributed sections must be justified by equivalent content or a real scanning benefit.
- Do not create arbitrary asymmetry to make the page look unconventional. Random offsets, overlapping cards, and inconsistent alignment are not design direction.
- Use grids to establish a stable structure, but let content importance determine span, order, and visual weight.
- Align related elements consistently. Vary composition only when it reflects hierarchy, workflow, content type, or a meaningful change in context.
- Section order must follow the user's work and the product's information architecture.
- Different page types (overview, list, detail, form, report, approval queue, settings) need not share the same content layout, but they must share the same design language.

### R-11 — Border radius

- Use a small, intentional radius scale and apply it consistently by component type.
- Do not make every input, button, card, dialog, and badge pill-shaped.
- Radius variation is allowed when it distinguishes component roles or reflects brand direction.

### R-15 — Calls to action

- Avoid generic calls to action as defaults, such as "Get Started", "Learn More", "Try Now", "Explore", or "Discover".
- Use concise, specific labels that describe the actual action, such as "Tambah Anggota", "Simpan Perubahan", or "Unduh Laporan".
- Primary action emphasis must reflect the actual importance of the action. Do not style every action as primary.

### R-16 — Copywriting and buzzwords

- Avoid vague promotional terms such as "AI Powered", "Next Generation", "Revolutionary", "Seamless", "Cutting Edge", "Intelligent", "Ultimate", "Powerful", and "Effortless" unless they are accurate, specific, and relevant.
- Use precise product language and terms users understand.
- Keep labels, statuses, dates, numbers, and terminology consistent across pages.

### R-20 — Visual identity

- The design must reflect the actual product, organization, audience, and workflows.
- Identity comes from considered use of brand assets, color, typography, composition, content, and interaction, not from decoration alone.
- A page should not look interchangeable with a generic template after its logo and product name are removed.
- Do not imitate a popular product's complete visual identity unless the user explicitly requests a close reference. Use references to understand qualities, not to copy blindly.

### R-21 — Theme selection

- Choose the default theme based on brand identity, product context, audience, environment, and existing product conventions.
- Do not choose dark mode merely because it appears technical or modern.
- Do not force a light/dark toggle when it is not required by the product or requested by the user.
- If multiple themes are part of the product, implement and verify all of them. Do not ship a broken or partially themed mode.

### R-29 — Color palette

- Establish a coherent palette with brand, neutral, and semantic roles.
- Keep the active brand palette restrained, generally 2-3 core brand colors plus a deliberate accent where needed.
- Success, warning, danger, and informational colors may exist as semantic tokens. Use them only for their meanings, not as arbitrary decoration.
- Avoid using many unrelated accent colors on the same screen without a clear data or status reason.
- Maintain accessible contrast and consistent color meaning across the product.

### R-30 — Do not clone popular products

- Do not reproduce the overall identity or distinctive layout of Linear, Vercel, Stripe, Notion, Apple, or another product unless explicitly asked.
- Visual references can inform specific qualities such as density, typography, navigation, or motion. They are not a license to copy unrelated branding and structure.
- Preserve the product's own brand, content model, and workflow.

### R-31 — Major decisions must be explainable

Before completion, be able to explain the reason for major decisions such as:

- Color and contrast
- Page structure and content order
- Typography and text hierarchy
- Spacing and alignment
- Cards, tables, and visualizations
- Icons, illustrations, and animation

A concise rationale is sufficient. Do not write a lengthy design essay for every small component. If a major decision has no defensible reason, revisit it.

---

### R-41 — Visual craft must be perceptible

- A page is not complete merely because it is clean, aligned, readable, and free of decorative clutter. It must also reach the level of visual finish requested by the user and appropriate to the product.
- When the brief asks for a modern, elegant, dynamic, premium, expressive, or highly polished result, deliver deliberate art direction: distinctive composition, strong typography, considered image treatment, purposeful depth, carefully tuned surfaces, coherent details, and refined interaction feedback.
- Do not confuse restraint with emptiness, professionalism with a default component-library skin, or consistency with identical cards and repeated section layouts.
- A framework or component library may provide structure and behavior, but its uncustomized default appearance is not a finished visual direction unless the user explicitly requests that look.
- Inspect the rendered page. Code that appears plausible in source is not evidence of visual craft.

### R-42 — Motion is part of the design when the brief calls for it

- If the user asks for motion, animation, smoothness, liveliness, cinematic presentation, or a dynamic interface, the result must include a deliberate motion system. Do not interpret anti-slop as a reason to remove motion.
- Plan motion as a coherent sequence: initial load, navigation feedback, section transitions, hover/press responses, state changes, and media behavior as applicable.
- Use varied but related timing and easing. Avoid a single generic reveal applied identically to every element.
- Motion must not obstruct reading, delay controls, cause layout instability, or hide essential content. Respect reduced-motion preferences and provide equivalent static states.
- Record what was actually implemented and tested. Do not claim animation quality from code inspection alone.

### R-43 — Before/after improvements must improve the intended quality

- In a controlled comparison, do not sabotage the `before` version or fabricate a defect merely to make the `after` look better. Keep the task, content, assets, viewport, and technical constraints comparable.
- The `after` version must demonstrate an observable improvement in the dimension the skill is intended to affect. A changed label, color, or badge alone is not sufficient when the intended outcome is better composition, motion, usability, documentation, code comments, or test quality.
- Do not expect non-visual skills to cause arbitrary visual redesign. Demonstrate their contribution using the correct artifact, such as documentation, source comments, a test matrix, or a QA report.
- Capture evidence from both versions under equivalent conditions and explain which differences are attributable to the skill and which are not.

### R-45 — No cosmetic substitution for real design improvement

- **FORBIDDEN:** treating a shape, color, radius, or border change as a complete redesign when the underlying layout, hierarchy, component anatomy, and interaction remain generic.
- A meaningless pill changed into a square badge, an identical card changed to a sharp rectangle, or a default button recolored is still the same design problem.
- Remove elements that have no purpose. Redesign the information architecture or component treatment when the underlying composition is weak.
- For a substantial UI task, customization must reach the layers relevant to the brief: art direction, composition, typography, surfaces, component anatomy, responsive behavior, interaction states, and motion.
- See `kurasi-ui/references/visual-craft-and-component-design.md` for the shared visual-quality standard.

### R-46 — Product-specific visual language is required

- Significant UI work must have a visual language derived from the product, audience, task, and supplied design direction. Do not silently ship an uncustomized framework or component-library demo as the final result.
- Frameworks and UI libraries may provide semantics, accessibility primitives, grid utilities, and behavior. Customize the visual experience and component variants so they belong to the product.
- Custom does not mean rebuilding every low-level control from scratch or inventing novelty. Preserve proven primitives and customize the composition, hierarchy, proportions, visual language, and relevant states.
- The design must remain maintainable: use shared tokens and reusable variants rather than scattered one-off CSS overrides.

### R-47 — Avoid boxification and repeated component templates

- **FORBIDDEN as a default:** wrapping every section, paragraph, metric, navigation label, feature, and metadata item in an identical rectangle or card.
- A card or panel must have a content, grouping, interaction, or state reason. A change of radius or border does not provide that reason.
- Use appropriate alternatives where they better communicate the content: open sections, typography, lists, ruled rows, tables, media compositions, timelines, diagrams, or direct page-surface layouts.
- Do not force all components into one shape language. Component consistency comes from shared design rules; component treatment can vary when role and content differ.
- A product that genuinely relies on cards may use them, but every card must earn its place and the page must still have clear hierarchy and a deliberate visual rhythm.

### R-48 — Render, refine, and prove the visual result

- Significant UI work requires a separate visual refinement pass after functional implementation.
- Inspect actual rendered pages at representative desktop, tablet, and mobile widths. Review important states and not only the initial screenshot.
- When the brief requests modern, elegant, dynamic, smooth, custom, or premium UI, evaluate composition, typography, component craft, surface/depth, media treatment, motion, and responsive composition.
- If visual rendering or browser inspection is unavailable, report visual craft as `NOT VERIFIED`. Do not infer polish from source code, a successful build, or a component catalog.
- Do not deliver a substantial visual redesign as complete when the rendered result remains a default framework skin, a superficial shape swap, or a repeated box template. Explain any constraint that prevents the required finish.

### R-49 — Enterprise dashboard craft floor

- For substantial dashboards, admin panels, ERP/SIM systems, management portals, and data-heavy applications, use `kurasi-ui/references/dashboard-and-enterprise-application-design.md` as an additional acceptance standard.
- The application shell, navigation hierarchy, global context, page heading/actions, information density, content composition, component anatomy, and data/empty states must be designed as one coherent product experience.
- **Reject as unfinished:** a plain header/sidebar followed by a long stack of visually identical white bordered panels, low-information full-width sections, and a wall of identical module tiles when the brief requests a polished or modern dashboard.
- A substantial dashboard must meet the reference's minimum visual quality gate using rendered evidence. Functional correctness, readable text, and a consistent green/blue accent do not by themselves meet the bar.
- Use the user's supplied benchmark as a craft-level reference, not a layout to clone. Never copy its branding, assets, text, or sample metrics, and never invent data to match its density.
- When data is unavailable, design a deliberate, proportionate empty/unavailable state with truthful context and a real next step. Do not replace missing metrics with fabricated charts or counts.


### R-50 — Component-level craft and contextual creativity are mandatory

- For substantial UI work, every key component family must be designed around its actual purpose, content anatomy, hierarchy, interaction contract, brand, and responsive transformation. Use `kurasi-ui/references/context-designed-component-craft.md`.
- Cards, forms, tables, buttons, filters, navigation, dialogs, charts, uploaders, and other controls must not default to a generic repeated anatomy. A card is not automatically an icon circle + heading + paragraph + badge; a form is not automatically a stack of identical full-width inputs.
- Creativity must be visible in meaningful component anatomy, proportions, typography, surfaces, media, and states. Do not confuse creativity with arbitrary decoration, random asymmetry, or inconsistent controls.
- Use shared design tokens and purposeful variants to preserve consistency without making every component look identical.
- When the brief requests professional, creative, polished, or premium UI, key component families require rendered evidence and must not fail the component-level quality gate.

### R-51 — Select the correct visual archetype for the product surface

- Distinguish operational/application interfaces from public-facing landing and marketing websites. They have different user goals, information density, narrative structure, and visual priorities.
- For enterprise dashboards and data-heavy applications, apply `kurasi-ui/references/dashboard-and-enterprise-application-design.md`.
- For landing pages, product websites, and marketing experiences, apply `kurasi-ui/references/landing-page-and-marketing-site-design.md`.
- Apply both relevant references when a product contains both surfaces. Do not force marketing-page decoration into operational screens or reduce a marketing website to an admin-dashboard composition.
- Classify each supplied reference as a target, a negative example, the current design or an asset. Extract desired qualities only from positive examples. For negative examples, identify what must visibly change and how to check it. Do not copy brand names, logos, text, assets, proprietary layouts, or sample metrics.
