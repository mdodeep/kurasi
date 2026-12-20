# Changelog

## Unreleased — Product-specific UI and Tailwind CSS across web stacks

### Added

- R-52 guides Tailwind CSS and component library decisions across web stacks, including projects with existing styles or no build step.
- R-53 compares distinct layout options for open briefs and starts with the most important user decision.
- R-54 checks the rendered result against the brief, including examples the user wants to avoid.
- Added seven regression scenarios covering landing pages, an exam dashboard, offline HTML, Tailwind v3 and v4, and non-UI work.

### Changed

- Updated all nine skills. Moved detailed procedures into focused references and refreshed the English and Indonesian documentation.
- Replaced project-specific package lists with selection guidance for accessible primitives, icons, tables, charts and motion.
- Extended QA templates to record the styling decision, production behavior, visible changes and retest evidence.

### Fixed

- Corrected reversed pass conditions in the delivery checklist.
- Clarified how to handle placeholder copy, repeated page sections, competing dashboard panels and missing browser evidence.

### Compatibility and upgrade

- All nine skill names remain unchanged. Existing CSS stacks stay in place unless a migration is authorized. No UI dependency is installed automatically.
- For manual updates, replace each complete skill folder, including its `references/` directory. Keep any local customizations separately.
- The MIT license and existing third-party notices are preserved.

## v1.1.0 — Landing-page craft and context-designed component overhaul

### Added

- Added `skills/kurasi-ui/references/landing-page-and-marketing-site-design.md` with a professional landing-page quality floor, positioning, hero art direction, narrative flow, credible proof, conversion design, responsive art direction, a rendered scorecard, and explicit rejection tests for generic marketing layouts.
- Added `skills/kurasi-ui/references/context-designed-component-craft.md` with design briefs and quality gates for cards, forms, tables, actions, navigation, and specialized UI elements.
- Added core rules R-50 and R-51 for component-level craft and selecting the correct visual archetype for application versus public marketing surfaces.
- Added QA procedures for full landing-page review and rendered component-level craft inspection.
- Added a landing-page craft-floor scenario test alongside the dashboard scenario.

### Changed

- Removed external reference-site naming from the dashboard quality documentation. Reference pages are treated as anonymous craft benchmarks; only transferable principles are documented.
- Strengthened `kurasi-ui` so cards, forms, tables, navigation, actions, and specialized components receive purpose-specific anatomy rather than a generic repeated recipe.
- Clarified separate visual standards for enterprise applications and public-facing landing pages; use both when a product contains both surfaces.
- Expanded responsive guidance to preserve landing-page art direction and purpose-specific component anatomy at mobile and intermediate widths.
- Updated the root design guide, build prompt, scenario tests, bilingual README, repository description, and GitHub release metadata.

### Preserved

- All nine skills, author metadata (`mdodeep`), MIT license terms, and applicable third-party notices.
- Tailwind-first preference for new Laravel frontends without an established styling stack; no silent migration of existing stacks.
- The existing dashboard quality gate, anti-boxification rules, accessibility guidance, motion system, and truthful-data requirements.

## Earlier development notes

These entries preserve the original development history. The earlier draft labels do not identify published tags.

### Dashboard craft floor and Laravel Tailwind-first guidance

#### Added

- Added `skills/kurasi-ui/references/dashboard-and-enterprise-application-design.md` as a mandatory quality reference for substantial dashboards, admin panels, ERP/SIM systems, role-based portals, and data-heavy applications.
- Added a dashboard scorecard and explicit rejection tests for repeated low-information panels, generic module-tile walls, weak application shells, and surface-only redesigns.
- Added `skills/kurasi-laravel/references/laravel-tailwind-frontend.md` with a Tailwind-first preference for new Laravel frontends, version verification, Laravel/Vite setup, and stack-compatible component selection.
- Added dashboard-specific QA evidence fields and a controlled dashboard quality scenario.

#### Changed

- Strengthened the Kurasi core with R-49, requiring substantial admin/dashboard work to pass a rendered, evidence-based craft floor.
- Strengthened `kurasi-ui` and `kurasi-layoutmobile` with explicit application-shell, first-viewport hierarchy, information-density, module-anatomy, and responsive enterprise-layout requirements.
- Updated `kurasi-laravel` to prefer current stable Tailwind CSS for new Laravel UI work while preserving established project stacks and prohibiting silent migrations.
- Updated QA criteria so visual quality is assessed separately from functional correctness and dashboard craft cannot be inferred from DOM inspection or a successful build.

#### Preserved

- All nine skill names, author metadata (`mdodeep`), existing skill responsibilities, license terms, and third-party notices.
- Existing project conventions and compatibility-first guidance; Tailwind-first applies to new Laravel frontends without an established styling system.

### Visual craft and anti-boxification overhaul

#### Added

- Shared `kurasi-ui/references/visual-craft-and-component-design.md` with product-specific visual craft, custom component treatment, composition grammar, anti-boxification checks, visual refinement workflow, and scorecard.
- Core rules R-45 through R-48 for non-superficial customization, product-specific visual language, anti-boxification, and rendered visual verification.
- Explicit checks for cosmetic shape substitution, repeated box templates, default framework skins, and unverified visual claims.
- Responsive guidance for preserving visual identity and composition rather than stacking every region into identical cards.
- Documentation guidance against unnecessary callouts and boxed sections.
- QA audit criteria for distinguishing structural redesign from color/radius/badge-only reskins.

#### Changed

- Strengthened `kurasi-ui` to require meaningful customization of composition, typography, component anatomy, surfaces, media treatment, interaction, motion, and responsive behavior when the brief requests elevated visual quality.
- Clarified that a coherent design system must not force every component into the same shape or container.
- Strengthened `design.md`, `test-prompt.md`, `build-kurasi-landing.md`, and `scenario-test.md` with the anti-boxification standard and visual evidence requirements.
- Updated Human, Copywriting, Docs Writer, QA Auto Suite, and Laravel to follow the same cross-skill visual principles within their respective responsibilities.
- Expanded the bilingual README with the custom visual craft standard and an additional practical tutorial.

#### Preserved

- All nine skill names and their `mdodeep` author metadata.
- Existing dependency policy, micro-interaction contract, accessibility guidance, Laravel engineering rules, and evidence-based QA model.
- Existing third-party license and attribution notices.

### micro-interaction system and enterprise Laravel guidance

- Added a shared micro-interaction and motion reference for component feedback, timing/easing tokens, async states, recovery behavior, reduced motion, and testing.
- Updated the Kurasi core with R-44 so meaningful controls provide prompt, truthful, consistent feedback across visual, application, and accessible states.
- Expanded Kurasi UI, Layout Mobile, Human, Copywriting, Docs Writer, Code Comments, and QA Auto Suite with specialist-specific micro-interaction responsibilities.
- Extended QA matrices and reports to track micro-interaction contracts, reduced-motion behavior, and input-method equivalence.
- Expanded Kurasi Laravel for complex production systems, including complexity assessment, modular monolith guidance, domain ownership, cross-module contracts, multi-tenant boundaries, financial data integrity, workflow lifecycle, auditability, operations, and frontend state contracts.
- Updated the general design guide, landing-page prompts, scenario tests, bilingual README, metadata, and contribution guidance to use one consistent interaction vocabulary.


### Laravel engineering skill

- Added `kurasi-laravel` for version-aware Laravel application architecture, implementation, database, Eloquent, authorization, security, APIs, queues, testing, performance, refactoring, and deployment.
- Added Laravel-first, complexity-aware guidance that discourages unnecessary repositories, service layers, DTOs, packages, and premature architecture.
- Added practical examples for routes, Form Requests, controllers, models, policies, migrations, transactional Actions, API Resources, and Pest feature tests.
- Updated the bilingual README, installation examples, repository metadata, landing-page prompt, and skill scenario tests to include the ninth skill.

### visual craft overhaul

- Clarified that anti-slop does not mean sterile minimalism, static pages, or default component-library styling.
- Added core rules for perceptible visual craft, requested motion, and fair before/after comparisons.
- Expanded Kurasi UI with art direction, a dedicated visual refinement pass, page-type craft levels, and a coherent motion system.
- Updated responsive guidance to preserve visual identity, section rhythm, media, and appropriate motion on mobile.
- Clarified that accessibility should provide reduced-motion alternatives without removing useful motion for every user.
- Updated copywriting and documentation guidance to avoid over-sanitizing voice or forcing every document into the same structure.
- Clarified code-comment guidance around documentation depth and docblock completeness.
- Expanded QA Auto Suite with an evidence-led visual craft rubric, motion review, and fair before/after comparison protocol.
- Updated `design.md`, `test-prompt.md`, `build-kurasi-landing.md`, `scenario-test.md`, and README references.
