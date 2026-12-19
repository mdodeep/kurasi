# GitHub Release Draft

> Status: Unreleased draft. No version tag has been assigned and this release has not been published.

## Summary

Strengthens Kurasi's visual quality standards for professional landing pages, enterprise applications, and purpose-built UI components, with separate rendered quality gates for each surface type.

## Description (GitHub About)

Nine modular AI agent skills for professional UI/UX, enterprise dashboards, distinctive landing pages, context-designed components, responsive design, accessibility, Tailwind-first Laravel, and evidence-based QA/QC.

## Release Title

Kurasi — Professional UI Craft, Landing Pages & Context-Designed Components

## Release Notes

### Added

- Added a professional landing-page and marketing-site design standard covering positioning, hero art direction, visitor narrative, credible proof, media direction, conversion flow, responsive composition, rendered scorecard, and explicit rejection tests.
- Added a context-designed component-craft standard for cards, forms, tables, buttons, navigation, filters, charts, dialogs, uploads, and other UI elements.
- Added Core rules R-50 and R-51 to require purpose-specific component anatomy and the correct visual archetype for application versus marketing surfaces.
- Added a dedicated landing-page craft-floor scenario and QA procedures for component-level rendered inspection.

### Changed

- Removed external reference-site names from dashboard documentation. Supplied visual references are now treated as anonymous quality benchmarks; only transferable design principles are used.
- Strengthened component requirements: a card must not default to an icon circle, heading, paragraph, and badge; a form must not default to a monotonous stack of identical fields; tables, actions, navigation, and specialized elements must be designed around their actual jobs.
- Added distinct acceptance standards for enterprise dashboards and public-facing landing pages. Products containing both surfaces must apply both standards without mixing their visual archetypes.
- Strengthened responsive guidance so hero art direction, section rhythm, and contextual component anatomy survive mobile and intermediate breakpoints.
- Updated the bilingual README, design guide, QA skill, scenario tests, repository metadata, and build prompt.

### Preserved

- All nine skill names, `mdodeep` author metadata, MIT licensing, and applicable third-party notices.
- Existing dashboard quality floor, Tailwind-first preference for new Laravel frontends without an established CSS stack, and compatibility-first behavior for existing projects.
- Accessibility, coherent micro-interactions, evidence-based QA, and truthful data/claims requirements.

### Install

Install all skills:

```bash
npx skills add mdodeep/kurasi --all
```

Install only the UI/design specialists:

```bash
npx skills add mdodeep/kurasi --skill kurasi
npx skills add mdodeep/kurasi --skill kurasi-ui
npx skills add mdodeep/kurasi --skill kurasi-layoutmobile
```

Install the Laravel skill when working on a Laravel project:

```bash
npx skills add mdodeep/kurasi --skill kurasi-laravel
```

Replace the relevant installed skill folders when using a manual installation. Start a new coding-agent session if the environment does not reload modified skill files automatically.
