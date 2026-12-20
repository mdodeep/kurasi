# General website design guide

> A reusable visual-quality guide for websites and web applications. Adapt it to
> the product, audience, content, brand, and existing codebase. It is not a
> fixed theme or a requirement to add decoration.

## 1. Purpose and boundaries

Use this guide when creating a new website or improving the visual quality of an
existing one. It covers visual direction, composition, typography, spacing,
color, imagery, video, interaction details, responsive behavior, accessibility,
and performance.

This file is intentionally general. It does not prescribe a universal palette,
font, framework, component library, or page template. A project's own
`DESIGN.md`, brand guide, design tokens, approved references, and existing
product interface take precedence for project-specific identity.

The objective is to make the website feel considered, relevant, and complete. Do
not add elements merely to make the page look busier, more modern, more
expensive, or more visually impressive.

### Decide how the interface should work before selecting a template

1. Identify the real action and what the visitor must see to take it. Classify screenshots by intent. Convert unwanted results into specific acceptance checks.
2. For open briefs compare two ways to present the content. Choose based on task, evidence and responsive behavior. Build the primary interaction in context first.
3. Consider Tailwind CSS for all web UI. Prefer it for compatible new work without a styling stack. Preserve established design systems and no-build or platform constraints. Evaluate compatible, accessible UI primitives before custom implementations. Theme them with the product's typography, density and feedback.
4. Review a rendered section and full-page composition. Locate the task without relying on the brand name. Fix repeated silhouettes, visible prompts, unhelpful whitespace and tiny supporting content. Recheck the primary interaction on a narrow screen.

Use the [stack guide](skills/kurasi-ui/references/tailwind-and-libraries.md) and [visual examples](skills/kurasi-ui/references/visual-direction.md) when the UI specialist is in scope.

## 2. Start with the product, not a template

Before changing the visuals, identify:

1. **Purpose:** What should the website help a visitor understand, decide, or
   do?
2. **Audience:** Who is visiting, what do they already know, and what concerns
   might they have?
3. **Content:** Which facts, features, proof points, media, and actions are
   actually available?
4. **Brand:** Which colors, fonts, logos, tone, and visual references are
   established?
5. **Constraints:** Which framework, dependencies, components, routes, assets,
   performance budgets, and accessibility requirements already exist?

Inspect the current implementation before choosing a solution. Review the page
structure, shared components, CSS, design tokens, image and video assets,
package manifest, and relevant project instructions.

Do not invent a brand identity when one already exists. Do not replace an
established design system just to make the page look different. When the
direction is missing, state the working assumptions and keep the result coherent
rather than pretending that an unapproved direction is final.

## 3. Define a visual direction

Write a short direction before implementation. It should explain the intended
character and the reason it fits the product. For example:

> Use a calm editorial direction for a professional service: clear typography, a
> restrained palette, generous but efficient spacing, and real project imagery.
> Keep the interface confident and readable rather than decorative.

The example is not a default theme. Choose a direction that fits the actual
product.

A useful direction identifies:

- **Character:** technical, editorial, institutional, playful, premium,
  practical, community-oriented, or another precise description.
- **Visual vocabulary:** typography, color behavior, surface treatment, imagery
  style, and icon language.
- **Hierarchy:** the most important message or action on each screen.
- **Composition rhythm:** where layouts should remain predictable and where
  meaningful variation helps the content.
- **Motion level:** none, subtle interaction feedback, or more expressive
  movement with a clear purpose.

Avoid combining unrelated visual trends. Glass effects, gradients, grain, grids,
glow, oversized type, and motion should not all be layered on the same page by
default.

## 4. Layout and composition

### 4.1 Build around content priority

- Give each screen or section a clear primary focus.
- Put the most useful information where the target audience can find it quickly.
- Group related content and separate unrelated content through hierarchy and
  spacing.
- Keep navigation, page content, and supporting actions visually distinct.
- Use a consistent alignment system, grid, and content width where they improve
  scanning.
- Let the content determine the number and order of sections. Do not add generic
  sections to fill a template.

### 4.2 Balance, symmetry, and asymmetry

Do not force every section into perfect symmetry. Do not introduce random
asymmetry to make the page appear creative.

Use symmetry when it improves comparison, predictability, scanning, or a sense
of order. Use asymmetry when different content has different importance, when
media and text have different roles, or when a deliberate focal point improves
the story.

A composition is balanced when its visual weight, alignment, spacing, and
hierarchy feel intentional. Balance does not require equal-sized columns or
identical cards. Variation must come from content priority, not arbitrary
offsets.

Good practices:

- Use a stable page grid and vary column spans only when the content warrants
  it.
- Align headings, body copy, media, and actions to a deliberate set of edges or
  baselines.
- Use different section compositions when they help distinguish different kinds
  of information.
- Keep repeated items consistent when users need to compare them.
- Use consistent card anatomy for repeated data, but do not turn every piece of
  content into a card.
- Avoid a page where every section is a centered heading followed by the same
  three-column card grid.
- Avoid bento layouts unless the content genuinely benefits from a mixed-size
  grid.
- Avoid arbitrary empty panels, overlapping elements, and decorative shapes that
  do not support content.

### 4.3 Header and hero composition

Distinguish the site header (brand and navigation) from the hero section (the
page's primary message and visual introduction).

The site header should make navigation and identity easy to understand. Keep it
compact and avoid placing large decorative media behind navigation by default.
Do not repeat the product name beside a logo that already contains the wordmark.
Do not add a subtitle, badge, dot, or separator unless it communicates necessary
information.

The hero may combine:

- A clear headline and supporting explanation.
- One primary action and, where useful, one secondary action.
- A relevant product screenshot, photograph, illustration, diagram, or video.
- A concise proof point only when it is real and verifiable.

Choose a split layout, centered composition, full-bleed image, or another
structure according to the content. Do not assume every website needs a giant
hero, two CTAs, or a full-screen background image.

## 5. Images and visual assets

Imagery should add information, context, atmosphere, or evidence. It should not
be a filler block added to occupy empty space.

### 5.1 Choose the right type of image

| Asset type | Appropriate use | Avoid when |
|---|---|---|
| Real product screenshot | Showing an actual interface, workflow, or result | The screenshot is outdated, fabricated, unreadable, or unrelated to the feature |
| Editorial or location photography | Establishing context, place, people, or atmosphere | The photo is generic stock imagery with no connection to the product |
| Original illustration | Explaining an abstract concept or creating a product-specific visual motif | The illustration is generic decoration or implies a feature that does not exist |
| Diagram or data visualization | Explaining architecture, process, relationships, or evidence | A simple sentence or list communicates the point more clearly |
| Customer or team photography | Showing real people and genuine customer context | The people, roles, endorsements, or permission are not verified |
| Texture or pattern | Supporting an established visual identity or separating a surface | It makes the background busy or competes with text |

Prefer assets supplied by the project or approved by the owner. Verify that
externally sourced assets have suitable usage rights and attribution
requirements. Do not use a logo, customer mark, portrait, testimonial, or
product screenshot as if it were authentic when it is not.

If a required asset is missing, use a clearly identified placeholder, build a
simple native diagram, ask for the asset, or obtain explicit permission to
create an original one. Do not disguise a placeholder as a real product image.

### 5.2 Use hero imagery deliberately

A hero image can make a page more memorable when it explains the product or
establishes a relevant visual context. Suitable options include:

- A genuine screenshot of the product in use.
- A close-up of the most important product workflow.
- An original illustration that explains the product's central idea.
- A relevant editorial photograph that reflects the audience or setting.
- A custom diagram that shows how the product's parts relate.

Do not add a random stock photo simply because the hero feels empty. If the
product is abstract or technical, a precise diagram or carefully composed
typographic treatment may be more useful than photography.

### 5.3 Place imagery in other sections only when it helps

Images can support a case study, process explanation, product feature, team
introduction, customer story, location detail, or editorial section. Use them
where they help a visitor understand or trust the information.

Avoid repeating the same image-card treatment in every section. Alternate
between media-led and text-led sections only when that improves the page's
narrative. Repeated content that needs comparison should keep a consistent
layout.

### 5.4 Image implementation

- Use appropriate source dimensions and modern formats when supported by the
  project.
- Set intrinsic `width` and `height`, or a stable `aspect-ratio`, to reduce
  layout shift.
- Use `object-fit` and `object-position` deliberately; inspect crops at all
  breakpoints.
- Provide useful alternative text for informative images. Use empty alt text
  (`alt=""`) for purely decorative images.
- Do not put essential text inside an image when real HTML text can be used.
- Load below-the-fold images lazily when appropriate. Do not lazy-load the
  primary above-the-fold image if it is the page's largest contentful element.
- Avoid oversized images, duplicate downloads, and unnecessarily high-resolution
  sources on small screens.
- Reserve space for images before they load.

## 6. Video and motion media

Video is optional. Use it when movement demonstrates a workflow, product
behavior, physical environment, or meaningful story that a still image cannot
communicate as well.

### 6.1 Video in a hero

A short hero video can work when it shows a real product interaction or a
relevant visual sequence. Prefer a short, focused clip with a clear poster
frame. Do not use a random looping video as wallpaper behind the headline.

When implementing a hero video:

- Keep the headline and primary action readable at every frame. Use an opaque or
  sufficiently stable text surface where needed.
- Provide a meaningful poster image so the layout and message remain clear
  before playback.
- If autoplay is used, it must be muted and must not carry essential information
  through sound.
- Provide a pause or stop mechanism for moving content that continues for more
  than five seconds, where required by applicable accessibility guidance.
- Respect `prefers-reduced-motion`; provide a still image or a non-moving
  alternative.
- Do not autoplay with sound.
- Avoid forcing a video to play on constrained networks or devices when a poster
  or static image is more appropriate.
- Provide captions or a transcript when the video contains meaningful speech or
  information conveyed through audio.
- Set stable dimensions or `aspect-ratio` to prevent layout shift.
- Consider `preload="none"` or `preload="metadata"` for non-critical video. Do
  not let a large video delay the page's main content.

### 6.2 Other video placements

Use video in demonstrations, tutorials, case studies, product walkthroughs, or
editorial stories when the motion adds useful detail. Keep controls discoverable
and keyboard accessible. Do not hide essential controls behind hover-only
interactions.

Do not use animated media to compensate for weak content or an unclear value
proposition. A static screenshot, diagram, or short written explanation may be
faster and easier to understand.

## 7. Typography and content hierarchy

- Choose typefaces that fit the product's audience, brand, language, and reading
  conditions.
- Use a small, consistent type scale for headings, body copy, labels, metadata,
  and code.
- Establish hierarchy through size, weight, spacing, and placement rather than
  making every heading oversized or uppercase.
- Keep paragraph measure comfortable for reading. Avoid very long lines on wide
  screens and unnecessarily narrow columns on mobile.
- Use sentence case by default unless the brand has a documented alternative.
- Keep labels concise and meaningful. Do not create eyebrow badges or uppercase
  micro-labels merely to decorate a heading.
- Use real HTML text for content, not images of text.
- Make sure line-height and text scaling remain comfortable at narrow widths and
  browser zoom.

## 8. Color, surfaces, and decorative effects

- Start with the project's brand palette and existing design tokens.
- Give colors clear roles: text, background, border, interactive accent, and
  semantic states.
- Keep neutral surfaces readable and use accent colors selectively.
- Use semantic colors consistently for success, warning, error, and
  informational states.
- Verify foreground/background contrast rather than judging by appearance alone.
- Use borders to define structure, not to outline every element.
- Use shadows only when elevation helps communicate layering or interaction.
- Use gradients, glass effects, blur, glow, grain, and patterns only when they
  have a product or hierarchy purpose.
- Avoid stacking several fashionable effects without a reason.
- Do not add colored stripes, glowing dots, pills, badges, or decorative
  separators to every card or heading.

## 9. Components and repeated patterns

Repeated components create familiarity. Their appearance and behavior should
remain predictable across the site.

- Reuse existing components and dependencies before creating replacements.
- Define consistent variants for buttons, inputs, cards, navigation, alerts, and
  status indicators.
- Keep primary, secondary, and destructive actions visually distinct.
- Use badges only for meaningful status, classification, or counts.
- Use icons only when the meaning is recognizable and the icon improves
  scanning. Give icon-only controls accessible names.
- Avoid duplicate logos, application names, page titles, breadcrumbs,
  descriptions, and metadata.
- Do not use a card when a heading and paragraph, list, table, or divider would
  be clearer.
- Keep controls and navigation consistent in placement, labeling, and behavior.
- Do not use a decorative component that looks interactive if it has no action.

## 10. Interaction and motion

- Provide visible hover, focus, active, disabled, and loading states where
  relevant.
- Ensure actions have clear labels and predictable results.
- Use motion to communicate state changes, continuity, or hierarchy, not as
  permanent background activity.
- Prefer short, restrained transitions for common interactions.
- Avoid endless pulses, floating effects, parallax, or scroll-jacking unless
  there is a strong and accessible reason.
- Respect `prefers-reduced-motion` and provide alternatives for essential
  animated information.
- Do not make important content or controls available only on hover.
- Keep focus visible and restore focus sensibly after dialogs or overlays close.

## 11. Responsive design

Responsive design is a change in composition, not simply a smaller desktop
layout.

- Let breakpoints follow content constraints, not a memorized list of device
  models.
- Reflow columns, navigation, media, and action groups when they stop fitting
  naturally.
- Keep readable line lengths and usable controls at narrow widths.
- Prevent accidental horizontal overflow and clipped information.
- Use responsive images and video sources where appropriate.
- Check portrait and landscape orientations when the interface depends on them.
- Ensure sticky headers, drawers, dialogs, and bottom bars do not obscure
  content or focus.
- Account for safe-area insets on devices that require them.
- Test intermediate widths, not only one phone and one desktop preset.

## 12. Accessibility and usability

Accessibility is part of design quality, not a final visual audit.

- Use semantic HTML and meaningful heading order.
- Make all interactive controls reachable and operable by keyboard.
- Provide accessible names, visible labels, clear instructions, and descriptive
  link text.
- Never rely on color alone to communicate status or validation.
- Verify text contrast and non-text contrast against the applicable standard.
- Use alternative text for meaningful images and captions or transcripts for
  media when needed.
- Provide keyboard alternatives to dragging and complex pointer gestures.
- Make errors specific and explain how to correct them.
- Ensure zoom and text resizing do not hide or truncate important information.
- Respect reduced-motion and other relevant system preferences.
- Test with keyboard navigation and, where possible, screen readers and
  automated accessibility tools.

Follow the dedicated accessibility guidance in `kurasi-human` when
that skill is available. Do not claim WCAG conformance from a single contrast
check or automated score.

## 13. Performance and media loading

Visual quality must not make the page unnecessarily slow or unstable.

- Reserve dimensions for images, video, embeds, and late-loading content.
- Prioritize the primary above-the-fold content and media.
- Lazy-load below-the-fold media when appropriate.
- Avoid large autoplay video backgrounds and multiple heavy third-party embeds.
- Use responsive image sources and modern formats when supported.
- Defer non-critical scripts and load third-party widgets only when necessary.
- Avoid shipping large libraries for small decorative effects.
- Measure performance before reporting performance scores or Web Vitals. Do not
  invent numbers.

## 14. Visual refinement workflow

Use this process when a page needs visual improvement:

1. **Inspect:** review the product, current page, brand assets, content,
   codebase, dependencies, and responsive behavior.
2. **Diagnose:** identify the actual weaknesses. Examples include unclear
   hierarchy, weak imagery, poor spacing, repetitive sections, inconsistent
   components, or missing states.
3. **Prioritize:** fix structural and information problems before adding
   decoration.
4. **Set direction:** write a short visual direction based on the product and
   its audience.
5. **Compose:** choose a layout and section rhythm that fit the content. Decide
   whether images, diagrams, or video add useful information.
6. **Implement:** use existing components and design tokens where appropriate.
   Keep media, typography, and interactions consistent.
7. **Verify:** inspect desktop, tablet, mobile, keyboard use, focus states,
   reduced motion, media loading, and console/build results.
8. **Report:** summarize the changes and distinguish tested behavior from visual
   inspection or unverified assumptions.

## 15. Visual craft: avoid both generic polish and sterile minimalism

A website can avoid obvious AI clichés and still feel unfinished. A small palette, clean grid, subtle border, and consistent radius are useful foundations, but they are not a complete art direction. The final result should have a visual point of view that fits its content and audience.

### 15.1 Establish a visual idea before arranging components

Write a short art-direction statement that identifies the page's character, focal point, visual vocabulary, section rhythm, and motion level. Derive it from the product, brand, audience, supplied references, and actual assets. Do not let a component library choose the entire visual identity by default.

### 15.2 Make the hero a composition, not a text overlay template

A hero should have a clear visual concept. Depending on the content, it may use:

- Full-bleed photography or video with carefully positioned foreground content.
- A split composition where typography and media have deliberate proportions.
- A product interface or screenshot integrated into a layered composition.
- An editorial crop, typographic treatment, diagram, or interactive visual.
- A combination of real media, layered panels, and supporting content.

Do not default to a single left-aligned text block over a darkened background video with no other compositional idea. That pattern can work, but only when the asset, focal point, typography, contrast, and foreground relationship are art-directed. The hero must also have a coherent responsive layout, accessible contrast, appropriate media controls, and a reduced-motion fallback.

### 15.3 Give sections different jobs and visual rhythms

A landing page may move between a cinematic hero, editorial explanation, side-by-side comparison, product screenshot, process diagram, capability catalogue, code example, and installation panel. These are options, not a mandatory sequence. Choose compositions because they help the reader understand the content. Avoid repeating centered heading plus identical three-card grid throughout the page.

For an application, visual richness can come from excellent data hierarchy, precise type, clear density, thoughtful chart treatments, meaningful empty states, and refined interactions. Do not apply marketing-page decoration to an operational tool.

### 15.4 Use depth and surface treatment with intention

A considered interface may use tonal layers, subtle gradients, translucent overlays, fine borders, textured media, shadows, image masks, or depth. These techniques are not forbidden. Select them as a related visual language, not as a stack of unrelated trends. Keep text contrast and control boundaries accessible.

### 15.5 Design motion as a system

When the brief asks for a lively or dynamic site, define a motion vocabulary instead of adding random animation. Consider a short entrance sequence, varied section reveals, meaningful hover/press feedback, navigation transitions, media movement, and scroll-linked storytelling where appropriate. Use timing and easing that feel related but not identical everywhere. Never delay interactions or obscure content. Respect reduced-motion settings with an equivalent static experience.

### 15.6 Frameworks provide structure, not finished art direction

Bootstrap, Tailwind, component libraries, and templates can speed up implementation. They do not determine the final design. Customize typography, color roles, spacing, proportions, borders, surfaces, component variants, navigation, and interaction states to fit the project. An uncustomized default component-library appearance is not sufficient when the brief requests a distinctive or high-fidelity result.

### 15.7 Run two refinement passes

1. **Structural pass:** content order, layout, responsive behavior, semantics, accessibility, real interactions, and state handling.
2. **Craft pass:** art direction, focal hierarchy, typography, imagery/crop, depth, surface detail, section rhythm, transitions, hover/press feedback, and visual alignment.

Inspect the rendered result at real viewport sizes after both passes. Do not confuse a successful build with a finished design.

## 16. Custom visual craft and the anti-boxification standard

A polished website is not a stack of cards with consistent corner radii. A cohesive design system can still be flat, monotonous, and template-like if every content block has the same container, hierarchy, and anatomy.

### 16.1 Customize the visual experience, not only its skin

When a project asks for a custom, modern, elegant, dynamic, expressive, or premium result, customization must reach the relevant design layers:

- Art direction and page-specific composition.
- Information hierarchy and content order.
- Typography roles, proportions, line breaks, and rhythm.
- Color roles and tonal relationships.
- Shape, edge, surface, depth, and material language.
- Component anatomy, density, and contextual variants.
- Media selection, crop, focal point, and integration.
- Interaction feedback, micro-interactions, and motion.
- Responsive re-composition and accessible state behavior.

Changing only the color, border radius, badge shape, or shadow is a cosmetic reskin, not a complete design improvement.

### 16.2 Do not make every element a box

Use a visible container when it clarifies a real group, object, action, selection, or state. Otherwise consider open content, editorial typography, lists, ruled rows, direct surface sections, timelines, media compositions, diagrams, tables, and whitespace.

Do not automatically:

- Place every paragraph or section in a card.
- Turn every feature into icon + title + description inside a box.
- Convert every label into a badge, capsule, outlined tag, or square chip.
- Repeat the same grid of cards throughout the page.
- Apply the same surface, border, shadow, and radius to every component.

If a label has no semantic meaning, remove it. If a card has no grouping or interaction purpose, remove the boundary. Do not replace one decorative shape with another.

### 16.3 Use a deliberate composition sequence

For a substantial multi-section page, plan how the visual rhythm evolves. Depending on the content, a page may move between an expressive hero, editorial introduction, full-bleed or contained media, open feature list, comparison, workflow diagram, data visualization, and focused CTA. The sequence should explain the product; it should not be a fixed template.

For application screens, composition must serve the user's operational task. A data-heavy management screen can be dense and restrained while still having distinctive typography, meaningful hierarchy, refined controls, carefully designed tables, and precise interaction feedback.

### 16.4 Components must belong to one system without becoming identical

Define shared tokens and component variants for typography, spacing, surfaces, controls, borders, icons, motion, and states. Vary treatment when content role, interaction, emphasis, or context differs. Avoid both random one-off styling and identical components forced onto different tasks.

### 16.5 Motion is part of the design when appropriate

Use interaction feedback and motion to clarify action, state, and continuity. Plan the duration, easing, distance, trigger, and reduced-motion equivalent. Do not animate every element or add perpetual motion to make a page feel alive. The goal is a responsive interface, not a moving wallpaper.

For implementation and scoring details, use `skills/kurasi-ui/references/visual-craft-and-component-design.md` and `skills/kurasi-ui/references/micro-interactions.md`.

## 17. Final design review


Before delivery, check the following:

- [ ] The design fits the actual product, audience, content, and brand.
- [ ] The page has a clear visual hierarchy and a deliberate focal point.
- [ ] The result has a recognizable art direction and sufficient visual finish for the brief, rather than stopping at a default framework skin.
- [ ] The hero is a deliberate composition, not merely text placed over generic media.
- [ ] Section rhythm varies according to content and narrative purpose.
- [ ] When motion is requested, a coherent motion system is visible in the rendered page and has a reduced-motion alternative.
- [ ] A structural pass and a separate craft/refinement pass have both been completed.
- [ ] Symmetry and asymmetry are both used intentionally, not imposed
  mechanically or added randomly.
- [ ] Every image, video, icon, badge, separator, and decorative effect has a
  reason to exist.
- [ ] Hero media, if present, is relevant, legible, responsive, and performant.
- [ ] No logo, brand name, title, metadata, or status label is needlessly
  repeated.
- [ ] Repeated components are visually and behaviorally consistent.
- [ ] Typography, spacing, colors, borders, and surfaces follow a coherent
  system.
- [ ] Mobile and intermediate widths reflow without clipping or accidental
  horizontal overflow.
- [ ] Keyboard use, visible focus, accessible names, text contrast, and reduced
  motion have been considered.
- [ ] Loading, empty, error, and success states are included where the interface
  needs them.
- [ ] No fake testimonials, customer logos, statistics, product screenshots, or
  performance claims were introduced.
- [ ] The build, relevant interactions, and available checks have been run or
  clearly marked as untested.

**Design principle:** improve the experience before decorating the page. Use
media, layout variation, and visual effects only when they make the product
easier to understand, trust, or use.


## 18. Dashboard and enterprise application quality

For admin panels, ERP/SIM systems, internal portals, management dashboards, and
data-heavy applications, do not use the generic pattern of a plain header,
narrow sidebar, and repeated full-width outlined panels as a finished design.
Design the application shell, navigation hierarchy, global context, page
heading/actions, first-viewport focal point, information density, and component
anatomy as one product experience. Use a mixture of open sections, metric
summaries, tables, charts, queues, and grouped module navigation only when each
pattern reflects a real task. Do not invent metrics or activity to fill space.

A polished admin reference is a benchmark for finish—not a template to copy.
Decompose its hierarchy, density, component treatment, and visual rhythm, then
translate those principles into the target product's identity and real data.
For the full application-shell patterns, page-type compositions, empty-state
requirements, responsive guidance, and mandatory visual quality gate, use
[`skills/kurasi-ui/references/dashboard-and-enterprise-application-design.md`](skills/kurasi-ui/references/dashboard-and-enterprise-application-design.md).

## 19. Professional landing-page and marketing-site quality

Public-facing marketing sites have a different job from operational applications. Build a persuasive visitor narrative with strong positioning, an authored hero composition, authentic media, credible proof, varied but coherent section rhythm, context-designed components, and a clear conversion path. A generic centered headline, one CTA, and repeated feature-card sections are only a starting skeleton. Review the complete page, including navigation, forms, lower sections, and footer. Use [`skills/kurasi-ui/references/landing-page-and-marketing-site-design.md`](skills/kurasi-ui/references/landing-page-and-marketing-site-design.md) and [`skills/kurasi-ui/references/context-designed-component-craft.md`](skills/kurasi-ui/references/context-designed-component-craft.md) for the mandatory quality standards.

A component system must stay coherent without making every card, form, table, button, and navigation element identical. Design each key component around its content, task, visual role, interaction states, and responsive behavior. See the component-craft reference for design briefs and rejection tests. Do not substitute gradients, shadows, badges, or arbitrary animation for original component anatomy.
