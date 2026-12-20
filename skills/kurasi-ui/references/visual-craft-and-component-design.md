# Kurasi visual craft and custom component standard

> Shared visual-quality reference for all Kurasi UI work. Read with `kurasi/SKILL.md`, `kurasi-ui/SKILL.md`, and the relevant responsive, accessibility, copy, QA, or Laravel skill.

## 1. Purpose

This reference prevents a recurring failure: removing one obvious AI pattern but preserving the same generic composition in a different shape. A pill badge changed into a square label is still a meaningless label. A rounded card changed into a sharp rectangle is still a card-heavy template. A new accent color on the same default component grid is still a superficial reskin.

Kurasi requires a deliberate, product-specific visual system. The result may be quiet, expressive, editorial, technical, institutional, playful, cinematic, or utilitarian. It must not be visually generic by accident. When the brief asks for a modern, elegant, dynamic, polished, or premium result, the visual finish must be perceptibly elevated in the rendered interface.

This is not an instruction to add decoration to every screen, or to make every component bespoke from scratch. It is an instruction to customize the overall visual experience and the components that carry the product's identity, while preserving a coherent and maintainable system.

### Use the brief as the comparison point

Before the first render, record the primary decision, the artifact that proves it and the interaction that follows. Use [visual direction](visual-direction.md) to compare approaches for an open brief. When assessing a reference, identify which parts the user wants to change. A negative example must never become the target for a visual similarity score. Capture a matched baseline where possible and describe the observable difference on the final render.

## 2. The distinction between consistency and sameness

Consistency means shared rules for:

- Typography roles and hierarchy.
- Color roles and semantic states.
- Spacing scale and alignment logic.
- Component anatomy and variants.
- Icon family and sizing.
- Surface, border, and elevation language.
- Interaction states and motion tokens.
- Responsive behavior and accessibility.

Consistency does **not** mean:

- Every section uses the same two-column grid.
- Every content group becomes a rounded or rectangular card.
- Every item has an icon, title, description, and badge.
- Every heading has an eyebrow label.
- Every component has the same radius, border, fill, and shadow.
- Every page repeats the same hero, statistic row, card grid, chart, and table.

Reuse a design language; do not repeat a template without regard to content.

## 3. The anti-boxification rule

A page becomes visually flat when all information is placed inside the same bounded rectangle. Changing the radius, border color, shadow, or background does not solve the underlying composition problem.

### 3.1 Warning signs

Treat these as review triggers:

- Every section is a heading followed by a grid of boxed cards.
- Most paragraphs, metrics, features, or metadata are wrapped in separate panels without a real grouping need.
- Every card has the same padding, width, height, icon position, and footer treatment.
- Every label is converted into a badge, chip, capsule, bordered rectangle, or small colored box.
- A badge that has no semantic purpose is retained but changed from pill-shaped to square.
- The only visual variation is alternating background colors or changing border radius.
- The page has no open composition, editorial hierarchy, meaningful image treatment, or distinctive focal point where the content calls for one.
- A card is used because the framework makes it easy, not because the content is an independent, bounded unit.

### 3.2 Card and container justification test

Before wrapping content in a card, ask:

1. Does this content represent an independent object, task, record, or interactive unit?
2. Does the boundary help users understand grouping, ownership, selection, or interaction?
3. Would removing the visible box make the information harder to scan or operate?
4. Is the same boundary treatment being repeated merely for visual convenience?

Keep the card when the boundary has a real purpose. Otherwise use an open section, typographic grouping, whitespace, a divider, a list, a table, a timeline, a media-led composition, or direct content on the page surface.

As a review heuristic, if more than half of the main content groups on a screen are enclosed in visually identical boxes, perform a box audit. This is not a numerical prohibition: card-based products may legitimately need cards. The question is whether each boundary is justified and whether the whole screen has sufficient hierarchy and compositional variation.

### 3.3 Replace the composition, not just the shape

When a page feels box-heavy, do not only change `border-radius`. Reconsider:

- The information architecture and section order.
- Which content should be open, grouped, tabular, editorial, visual, or interactive.
- Relative scale and hierarchy.
- The relationship between text, imagery, data, and actions.
- Surface boundaries and page-level background planes.
- Component anatomy and interaction states.
- Responsive re-composition.

Remove meaningless labels rather than restyling them. A square badge is still a badge and still needs a reason to exist.

## 4. Customization depth: what “custom UI” means

When the user requests a custom, modern, elegant, dynamic, or distinctive interface, perform a complete visual-design pass across the following layers. Customize the layers that matter to the product; do not invent differences merely to satisfy a checklist.

| Layer | Required design decision | Superficial change that does not count |
|---|---|---|
| Art direction | Product-specific visual concept, audience, mood, and visual anchor | Choosing a trendy color palette only |
| Information architecture | Page-specific content order and hierarchy | Keeping the template and renaming sections |
| Composition | Deliberate page rhythm, alignment, scale, and visual focal points | Replacing round cards with square cards |
| Typography | Display, heading, body, metadata, and numeric roles with tuned line breaks | Changing only the font family |
| Color system | Brand, neutral, surface, accent, and semantic roles | Replacing one primary hex value |
| Shape and surface language | Purposeful use of open space, edges, layers, radii, borders, texture, and depth | Applying one radius value everywhere |
| Component anatomy | Context-specific structure, proportions, density, and variants | Keeping default component markup and changing its color |
| Media and imagery | Relevant asset selection, crop, focal point, masking, and foreground relationship | Adding an unrelated stock image to fill space |
| Interaction design | Meaningful states, action feedback, and recovery | Adding hover color only |
| Motion language | Coherent timing, easing, distance, sequencing, and reduced-motion behavior | Applying the same fade-up to everything |
| Responsive composition | Re-composition for actual content and device constraints | Shrinking the desktop grid |
| Finish and detail | Optical alignment, rhythm, edge treatment, transitions, and real rendered refinement | Declaring success after a build passes |

A full customization pass does not require replacing a working framework or component library. Keep its semantics, accessibility, and useful behavior; customize the visual design and component variants to suit the product.

## 5. Composition grammar: use more than one visual language

Choose composition patterns based on the content's role. These are options, not a checklist:

- **Editorial / typographic:** strong display type, deliberate line breaks, open text blocks, and clear reading measure.
- **Media-led / full-bleed:** photography, video, product imagery, or illustration with a carefully chosen focal point and text relationship.
- **Asymmetric split:** unequal columns when the content has unequal importance, with a stable alignment system.
- **Open list / ruled layout:** rows, dividers, grouped text, and aligned metadata without a card around every item.
- **Data-led:** charts, metrics, tables, or diagrams arranged around a question or decision.
- **Timeline / process:** sequential steps shown as a connected flow, editorial sequence, or progressive state rather than automatically as cards.
- **Comparison:** two or more states presented in a way that supports direct scanning and preserves evidence.
- **Interactive demonstration:** a real, working preview or stateful component when it helps explain the product.
- **Layered composition:** foreground and background planes, overlaps, masks, or depth when they clarify hierarchy and are responsive.

For a substantial landing page with several sections, use a meaningful change of composition between sections. Do not use the same centered heading plus identical card grid for the entire page. For an operational application, prioritize task efficiency and data scanning, but avoid enclosing every piece of information in a box.

## 6. Distinctive component design

Customize components as a system, not as unrelated one-off decorations.

### 6.1 Buttons and links

- Define clear primary, secondary, quiet, destructive, and contextual action roles where needed.
- Differentiate button hierarchy through scale, weight, placement, and interaction—not by making every action colorful.
- Use icons only when they improve recognition or clarify direction.
- Avoid decorative arrows on every action.
- Preserve visible focus, pressed, pending, disabled, and completion feedback.

### 6.2 Badges, labels, chips, and metadata

- Use a badge only for a real status, count, category, or compact state that benefits from emphasis.
- Use plain text for ordinary metadata and headings.
- Do not convert a meaningless pill into a square tag, outlined label, dot, or eyebrow. Remove it.
- Do not give every skill, section, menu item, or card a badge.
- Keep semantic status colors consistent and never invent counts or live indicators.

### 6.3 Cards and panels

- Keep cards for independent objects, selectable items, bounded summaries, or interactive modules.
- Use different card variants only when content roles differ.
- Do not put every sentence or section inside a card.
- Prefer open content, lists, table rows, editorial blocks, side annotations, or direct page sections when they suit the information better.

### 6.4 Tables, lists, and data views

- Let the data determine density, column hierarchy, row emphasis, and actions.
- Use row separators, grouped headings, pinned context, or detail expansion when these improve scanning.
- Do not surround each row or cell with an independent card.
- Keep status labels concise and meaningful.

### 6.5 Forms and controls

- Group fields by task and domain relationship, not by arbitrary visual tiles.
- Use persistent labels and context-specific help.
- Give validation, focus, pending, success, and error states a coherent visual treatment.
- Use custom select, date, upload, and autocomplete styling only when the existing component can support it accessibly.

### 6.6 Navigation and headers

- Establish a clear brand anchor, active-location treatment, and action hierarchy.
- Avoid duplicated logo/name, decorative labels, and excessive separators.
- Navigation may use an underline, shape, tonal plane, typography, or other product-specific indicator; it does not need a pill around every item.

## 7. Motion and micro-interaction as one system

Motion should make the interface feel responsive and continuous, not noisy. Define shared tokens and patterns in `micro-interactions.md` and adapt them to the task.

- Provide immediate acknowledgement for meaningful actions.
- Use pressed/active feedback that feels tactile but does not delay the action.
- Use a coherent set of durations and easing curves. Larger surfaces may take longer than small controls.
- Use entrance choreography selectively. Do not animate every heading, paragraph, card, icon, and image independently.
- Use scroll reveals only when they improve pacing or orientation; do not hide important content before a user scrolls.
- Use transform and opacity for most movement. Avoid expensive filters, large animated shadows, layout thrashing, and continuous JavaScript loops.
- Ensure state, DOM, accessible state, and visual feedback agree.
- Handle pending, success, error, cancellation, retry, and duplicate actions truthfully.
- Respect `prefers-reduced-motion`; preserve equivalent information and control without unnecessary movement.
- Do not add a motion library if CSS or the project's existing framework can implement the required motion cleanly.

## 8. Visual refinement workflow

A substantial page or redesign requires two distinct implementation passes and one evidence review.

### Pass 1: structure and behavior

- Confirm content, task flow, section order, responsive constraints, and real data.
- Build semantic components and functional interactions.
- Apply the design tokens and baseline component variants.
- Implement all relevant states.

### Pass 2: visual craft

Inspect the rendered page, then refine:

1. Hero/focal composition and opening viewport.
2. Typography scale, width, line breaks, and rhythm.
3. Composition changes between sections.
4. Box density and the justification for every major container.
5. Color planes, surface contrast, depth, borders, and shape language.
6. Component proportions, optical alignment, icon/media scale, and details.
7. Hover, focus, pressed, selected, expanded, pending, and result states.
8. Motion timing, easing, sequencing, and reduced-motion behavior.
9. Mobile re-composition, not only desktop shrinkage.

### Evidence review

- Capture screenshots at representative desktop, tablet, and mobile viewports.
- Inspect at least the initial viewport and the important content/interaction sections.
- Record the actual routes, states, browser, viewport, and assets used.
- Compare the rendered output against the requested direction and any supplied references.
- If browser rendering is unavailable, report visual craft as `NOT VERIFIED`.

## 9. Visual craft scorecard

For a substantial redesign or when the brief asks for elevated visual quality, score each dimension from 1 to 5 and attach evidence. The score is a structured review aid, not an objective measurement.

| Dimension | 1: weak | 3: acceptable | 5: highly considered |
|---|---|---|---|
| Art direction | Generic or absent | Coherent and product-appropriate | Distinctive and recognizably tailored |
| Composition | Repeated boxes and grids | Clear hierarchy with some variation | Strong pacing and well-judged composition |
| Typography | Default scale and awkward wrapping | Readable and consistent | Expressive, precise, and carefully set |
| Component craft | Default library appearance | Customized variants and states | Cohesive, refined component language |
| Surface and depth | Flat by accident or effects everywhere | Clear surface hierarchy | Nuanced, purposeful material/visual depth |
| Media treatment | Missing, generic, or poorly cropped | Relevant and correctly placed | Carefully art-directed and integrated |
| Motion | Static when motion was requested, or random | Useful and consistent | Responsive, coherent, polished, accessible |
| Responsive craft | Squeezed desktop or generic card stacking | Reflows correctly | Composition remains intentional at each width |

For a brief that explicitly requests modern, elegant, dynamic, or premium quality, do not deliver a result with a score below 3 in any applicable dimension or an average below 4 without explaining an unavoidable constraint. A missing browser/render environment means the visual score is `NOT VERIFIED`, not guessed.

## 10. Final no-substitution checklist

- [ ] The result is not the same template with a different palette.
- [ ] A pill was not merely changed into a square badge or outlined box.
- [ ] A card was not merely changed from rounded to sharp-cornered while the box-heavy composition remained.
- [ ] Unnecessary badges, labels, status dots, and decorative metadata were removed, not reskinned.
- [ ] Main content does not default to identical cards or panels.
- [ ] The page has a deliberate composition appropriate to its content and product.
- [ ] Customization reaches layout, typography, component anatomy, surfaces, states, and motion where relevant.
- [ ] The rendered page was inspected at real viewports.
- [ ] Any requested dynamic or animated behavior is visibly implemented and accessible.
- [ ] The same visual and interaction language is preserved across related pages without forcing identical layouts.

**Core test:** If colors, shadows, and border radii were removed, would the hierarchy, composition, typography, and component anatomy still feel intentionally designed for this product? If not, the design is relying on surface decoration instead of craft.
