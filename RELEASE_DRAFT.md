# GitHub release draft

> Unreleased draft. The proposed tag is `v1.2.0`. No tag or release has been published by this update.

## Summary (GitHub Desktop)

feat: improve UI design and Tailwind guidance across Kurasi

## Description (GitHub Desktop)

Update all nine skills to plan layouts around real user decisions. Evaluate Tailwind CSS and compatible component libraries across web stacks while preserving existing design systems.

Add checks for placeholder copy, competing dashboard panels and repetitive landing pages. Verify responsive behavior, keyboard access and motion against rendered evidence. Move detailed procedures into references and update both README languages.

## Release Title

Kurasi v1.2.0 — Tailwind CSS Across Web Stacks and Product-Specific UI

## Release Notes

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

---

## Repository About

Nine AI agent skills for product UI/UX, Tailwind CSS and component selection, responsive layouts, accessibility, copywriting, documentation, code comments, Laravel and evidence-based QA.

## Local preview

From the extracted repository root, list the skills before installing.

```bash
npx skills add . --list
```

The default GitHub branch will serve these changes only after the update is merged.

## Maintainer verification

- Base snapshot from `mdodeep/kurasi` on `main` at `26cecd6784102fc984504af4490d37c4fa995412`. The archive contains repository files only.
- Skills CLI 1.11.0 found all nine skills in the local checkout. The frontmatter, local links, rule index and Markdown fences were checked. The contrast utility passed its nine reference cases.
- Temporary Vite builds used Tailwind CSS 4.3.5 and Chromium. The example button and responsive grid were exercised at 320, 390, 495, 496, 768, 1024 and 1440 CSS pixels. A separate React and Radix Dialog example checked keyboard and pointer behavior, portal styles, focus return and motion preferences at 320, 768 and 1440 pixels.
- Planning exercises covered a new booking UI, a Blade and Bootstrap workflow and a single-file offline schedule. These were planning checks only. The examples do not establish visual quality for every generated site or compatibility with every listed library. No production application was modified.
