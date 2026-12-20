# Contributing to Kurasi

Kurasi is maintained by `mdodeep`. Contributions should make its instructions
more accurate, actionable, consistent, and useful to coding agents.

## Skill ownership and boundaries

- Core workflow, shared principles, and interface delivery rules belong in
  `skills/kurasi/`.
- UI/UX, visual composition, components, design systems, dependency selection,
  and frontend interaction belong in `skills/kurasi-ui/`.
- Responsive layout, breakpoints, reflow, mobile navigation, and touch behavior
  belong in `skills/kurasi-layoutmobile/`.
- Shared component interaction patterns, visual feedback, motion tokens, and frontend micro-interaction implementation belong in `skills/kurasi-ui/` and its `references/micro-interactions.md`.
- Accessibility, semantics, contrast, keyboard, screen-reader, form, and focus
  behavior belong in `skills/kurasi-human/`.
- Product voice, UI microcopy, copy quality, and localization belong in
  `skills/kurasi-copywriting/`.
- Standalone technical documentation, Markdown conventions, tutorials, and
  documentation maintenance belong in `skills/kurasi-docs-writer/`.
- Source comments, docblocks, docstrings, API documentation comments, and
  tooling directives belong in `skills/kurasi-code-comments/`.
- Accessibility equivalence for motion, focus, keyboard, touch, and screen-reader feedback belongs in `skills/kurasi-human/`.
- Responsive/touch adaptation of motion and interaction belongs in `skills/kurasi-layoutmobile/`.
- State-aware interaction wording belongs in `skills/kurasi-copywriting/`.
- Feature inventory, UI element inventory, micro-interaction verification, test strategy, test implementation,
  execution evidence, regression, and QA/QC reporting belong in
  `skills/kurasi-qa-auto-suite/`.

Laravel-specific architecture, data access, frontend integration and runtime verification belong in `skills/kurasi-laravel/`. Shared styling and component choices belong in `skills/kurasi-ui/references/tailwind-and-libraries.md`. Keep the rule index in `skills/kurasi/SKILL.md` aligned with the full definitions. Preserve the relative paths when moving guidance into a specialist reference.

## Contribution guidelines

1. Describe the concrete user problem, failure mode, or missing instruction.
2. Identify the skill that owns the concern before editing.
3. Keep each change within that skill's responsibility. Cross-skill changes are
   acceptable when they are required for consistency; update all affected
   references together.
4. Prefer observable, testable instructions over broad subjective wording.
5. Do not turn a project-specific preference into a universal requirement.
6. Do not weaken safety, evidence, accessibility, or verification requirements
   merely to make a checklist easier to pass.
7. Preserve third-party notices where existing material carries separate
   license obligations. Do not remove required notices without replacing the
   affected material with independently authored content and reviewing the
   licensing implications.
8. Verify frontmatter, folder names, Markdown links, code fences, scripts,
   examples, commands, and installation instructions affected by the change.
9. Report exactly which checks were run. Mark unavailable or unrun checks as
   `NOT TESTED` or `BLOCKED`, not as passed.

## Adding a skill

1. Create a lowercase, hyphen-separated directory under `skills/`.
2. Add a `SKILL.md` file in that directory.
3. Set the frontmatter `name` to the directory's skill name.
4. Add a concise description, a license field, and `metadata.author: mdodeep`.
5. Add references or scripts only when the skill needs them.
6. Define the skill's scope and state what it does not own.
7. Update both language sections in `README.md`, this contribution guide, and
   `GITHUB_METADATA.md` when the skill catalog changes.
8. Test the local checkout with `npx skills add . --list` and the published branch with `npx skills add mdodeep/kurasi --list` when network and
   CLI access are available.

## Pull request contents

Include:

- A concise summary of the change.
- The affected skill names and files.
- The problem the change solves.
- Any compatibility or migration impact.
- Commands and checks actually run, with results.
- Known limitations and checks that were not run.

## Repository resources

- Keep `README.md` bilingual and update both language sections when commands,
  skill names, scope, or repository structure change.
- Keep `design.md` general and reusable. Project-specific brand direction belongs
  in the target project's own design guide.
- Keep `test-prompt.md` aligned with the current product name, repository URL,
  skill names, installation commands, and acceptance criteria.
- Keep code-comment guidance separate from standalone documentation guidance.
- Keep QA templates aligned with the current QA Auto Suite and its status model.

## Preparing every Kurasi update for publication

Every repository update must include four publication fields, based on the actual diff:

1. **Summary** — one concise statement of what the update changes.
2. **Description** — the GitHub Desktop commit body describing intent, affected areas and compatibility. Keep repository About text separate in `DESCRIPTION.txt` and the metadata files.
3. **Release Title** — a clear title for the update or release.
4. **Release Notes** — factual Added / Changed / Fixed / Preserved details, relevant compatibility notes, and verified installation guidance.

Maintain these fields in `GITHUB_METADATA.md` and `RELEASE_DRAFT.md`. Do not claim features, tests, version tags, compatibility, or release publication that have not been verified. Use `Unreleased` when no release version has been assigned. Keep release notes tied to the actual change set; do not turn the full repository feature list into a misleading changelog.
