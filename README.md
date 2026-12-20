# Kurasi

**Nine modular agent skills for crafted product UI/UX, enterprise dashboards, responsive design, accessibility, product writing, technical documentation, code quality, Laravel engineering, and evidence-based QA.**

- **Author and maintainer:** [`mdodeep`](https://github.com/mdodeep)
- **Repository:** <https://github.com/mdodeep/kurasi>
- **License:** MIT, with retained notices for material that carries separate
  license obligations. See [`LICENSE`](LICENSE) and
  [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- **Distribution:** GitHub repository, installable with the Agent Skills CLI.
- **Package type:** Markdown-based agent instructions with a small optional
  Python utility. Kurasi is not an npm package, UI component library, CSS
  framework, test runner, or application runtime.

Kurasi is a collection of focused instructions for AI coding agents. It helps
an agent inspect the real project, understand the requested work, follow the
project's conventions, make decisions for a reason, preserve existing behavior,
and verify results before reporting completion.

The collection is modular. Install all skills for a broad workflow, or install
only the specialists relevant to the task. Each skill has its own `SKILL.md`
and can be selected by name. The visual-design guidance explicitly aims beyond
sterile minimalism: when the brief calls for a modern, dynamic, or expressive
result, agents must produce deliberate art direction, refined composition,
considered media treatment, and a coherent motion system, then verify the
rendered page. Enterprise dashboards additionally have a dedicated quality
floor for application shells, information density, module composition, and
truthful data states. Public-facing landing pages have a separate narrative,
art-direction, and conversion quality floor. Key cards, forms, tables, and other
components must use context-designed anatomy rather than generic repeated
patterns. Kurasi evaluates Tailwind CSS and component libraries across web
projects. It prefers Tailwind for compatible new frontends without an
established styling layer and preserves existing systems for scoped changes.

> **Quick navigation:** [English documentation](#english) ·
> [Dokumentasi Bahasa Indonesia](#bahasa-indonesia) ·
> [Installation](#4-installation) · [Skill catalog](#3-skill-catalog) ·
> [Tutorials](#6-tutorials-and-practical-workflows) · [Repository structure](#8-repository-structure)

---

# English

## 1. What Kurasi is

Kurasi provides reusable operating instructions for AI coding agents. Its goal
is to improve the quality and reliability of work across the software delivery
lifecycle, especially where an agent must make changes in an existing project
rather than generate an isolated example.

Kurasi helps agents:

1. Inspect the repository before choosing an implementation approach.
2. Identify the actual framework, runtime, dependencies, conventions, and
   constraints instead of assuming a stack.
3. Separate project requirements from assumptions and mark unknowns honestly.
4. Keep visual, interaction, content, documentation, and code-comment decisions
   consistent with the product and its existing conventions.
5. Test features and interface elements at the appropriate level.
6. Protect development and production data while running tests.
7. Record evidence, limitations, and unresolved findings rather than inventing
   successful results.

Kurasi does not prescribe one visual style, programming language, framework,
test runner, or documentation format. It does not require every skill to be
loaded for every task. Its instructions are selected according to the work.

## 2. What Kurasi is not

Kurasi is not:

- A UI component library or prebuilt admin template.
- A CSS framework, theme, design-token package, or frontend runtime.
- A replacement for a project's architecture, requirements, coding standards,
  test strategy, or security policy.
- A guarantee that software is bug-free, secure, accessible, or compliant.
- A substitute for real browser testing, production monitoring, authorized
  security assessment, or human review where those are required.
- A command that automatically changes an application just because the skills
  have been installed.

An agent must still inspect the target project and execute the appropriate
checks. Instructions alone are not evidence that a task was completed.

## 3. Skill catalog

The repository contains nine independently installable skills.

| Skill | Responsibility | Use it for |
|---|---|---|
| [`kurasi`](skills/kurasi/SKILL.md) | Core workflow, design direction, purpose checks, quality tiers, and delivery gate for interface work. | Planning, building, editing, or reviewing websites, web apps, dashboards, and other product interfaces. |
| [`kurasi-ui`](skills/kurasi-ui/SKILL.md) | Art direction, Tailwind CSS and library choices, component design, motion and rendered checks for dashboards and landing pages. | Creating distinctive product interfaces, enterprise applications, and professional marketing websites with rendered visual evidence. |
| [`kurasi-layoutmobile`](skills/kurasi-layoutmobile/SKILL.md) | Responsive composition, content-driven breakpoints, reflow, touch micro-interactions, mobile navigation, and overflow. | Making interfaces work across phone, tablet, laptop, and desktop while preserving interaction feedback and visual quality. |
| [`kurasi-human`](skills/kurasi-human/SKILL.md) | Accessibility and human interaction, including WCAG guidance, keyboard access, focus, semantics, forms, accessible micro-interactions, reduced motion, zoom, and contrast checking. | Implementing or auditing interaction that remains perceivable and operable across input methods and assistive technologies. |
| [`kurasi-copywriting`](skills/kurasi-copywriting/SKILL.md) | Product voice, UI microcopy, interaction-state messages, localization, calls to action, factual claims, and writing quality. | Writing or editing product copy and truthful pending, success, error, conflict, retry, and recovery messages. |
| [`kurasi-docs-writer`](skills/kurasi-docs-writer/SKILL.md) | Technical documentation architecture, source verification, Markdown, tutorials, guides, README files, maintenance, and interactive behavior documentation. | Creating, reviewing, translating, or maintaining technical documentation and user-facing workflow guides. |
| [`kurasi-code-comments`](skills/kurasi-code-comments/SKILL.md) | Source comments, docblocks, docstrings, API documentation comments, TODO markers, tooling directives, and non-obvious interaction lifecycle notes. | Writing or reviewing comments embedded in source code while preserving executable behavior. |
| [`kurasi-qa-auto-suite`](skills/kurasi-qa-auto-suite/SKILL.md) | Evidence-based QA/QC across features, UI screens, individual elements, visuals, micro-interactions, motion, styles, scripts, backend, APIs, databases, security, and regression. | Planning, implementing, executing, and reporting comprehensive application tests with element-level evidence. |
| [`kurasi-laravel`](skills/kurasi-laravel/SKILL.md) | Laravel engineering for production systems, plus a Tailwind-first preference for new Laravel frontends when no styling stack exists. | Building, securing, testing, and maintaining production Laravel applications and their user interfaces. |

### 3.1. How the skills relate

The skills have separate responsibilities. A task may need one skill or a
combination of skills.

| Task | Suggested skills |
|---|---|
| Build or redesign a website | `kurasi` + `kurasi-ui` |
| Build a responsive application | `kurasi` + `kurasi-ui` + `kurasi-layoutmobile` |
| Review keyboard access, contrast, semantics, or screen readers | `kurasi-human`, plus the relevant UI or layout skill when needed |
| Write product copy or UI messages | `kurasi-copywriting`; add `kurasi-ui` when copy placement affects the interface |
| Write a README, tutorial, or technical guide | `kurasi-docs-writer` |
| Review JSDoc, PHPDoc, docstrings, or source comments | `kurasi-code-comments` |
| Run a complete application QA/QC audit | `kurasi-qa-auto-suite`; use UI, layout, and Human references for deeper criteria when available |
| Audit a production interface before release | `kurasi` + `kurasi-ui` + `kurasi-human` + `kurasi-layoutmobile` + `kurasi-qa-auto-suite` |
| Update code comments and a user guide in one task | `kurasi-code-comments` + `kurasi-docs-writer` |
| Design a consistent micro-interaction system | `kurasi-ui` + `kurasi-human` + `kurasi-layoutmobile` |
| Test hover, focus, pressed, pending, success, error, and reduced-motion states | `kurasi-qa-auto-suite` + `kurasi-human` |
| Build or maintain a complex Laravel management or financial system | `kurasi-laravel` + `kurasi-qa-auto-suite` and relevant UI specialists |
| Build or maintain a Laravel backend | `kurasi-laravel` |
| Build a Laravel application with a user interface | `kurasi-laravel` + the relevant UI, responsive, accessibility, and copy skills |
| QA a Laravel application | `kurasi-laravel` + `kurasi-qa-auto-suite` |

The QA Auto Suite can work independently. If the application has a user
interface, UI screens, rendered component instances, visual states, responsive
behavior, accessibility, style sources, and UI-affecting scripts remain part of
the declared QA scope. Specialist skills add criteria; they do not replace the
QA inventory or its execution evidence.

Do not load unrelated skills simply to increase the number of instructions in
context. Choose them according to the task's actual scope.

### 3.2. Shared micro-interaction standard

Kurasi treats micro-interactions as part of product behavior and visual craft. A micro-interaction is a small response to user input or a meaningful system-state change. It should make the interface feel responsive and explain what happened, without turning every component into an animation.

The shared interaction contract is:

1. **Trigger:** the click, tap, keyboard action, input, navigation, or system event.
2. **Immediate acknowledgement:** prompt feedback that the action was received.
3. **Transition:** a visual change that helps explain continuity or state, when motion is useful.
4. **Outcome:** the actual navigation, selection, persisted value, expanded content, or completed operation.
5. **Recovery:** accurate pending, error, cancellation, conflict, retry, or undo behavior where applicable.
6. **Accessible equivalent:** keyboard, touch, screen-reader, focus, and reduced-motion behavior.

Equivalent controls must use a consistent state vocabulary and shared motion tokens. The actual visual, accessible, and backend states must agree. Never show success before an operation completes or invent progress. Not every control needs animation; some feedback should be immediate and static.

The detailed component patterns, timing guidance, CSS examples, lifecycle rules, and test checklist are in [`skills/kurasi-ui/references/micro-interactions.md`](skills/kurasi-ui/references/micro-interactions.md). Specialist ownership is divided as follows:

- `kurasi-ui`: component interaction design, motion tokens, visual feedback, and frontend implementation.
- `kurasi-layoutmobile`: touch behavior, responsive movement, and input-method adaptation.
- `kurasi-human`: focus, keyboard, screen-reader announcements, target size, and reduced-motion equivalence.
- `kurasi-copywriting`: truthful state messages and recovery microcopy.
- `kurasi-docs-writer`: documenting meaningful interactive contracts and workflows.
- `kurasi-code-comments`: documenting non-obvious interaction lifecycles, races, cancellation, and constraints.
- `kurasi-qa-auto-suite`: testing each interaction instance, state, motion behavior, and recovery path with evidence.
- `kurasi-laravel`: exposing truthful backend states for pending, queued, completed, rejected, and retryable operations.


## 3.3. Custom visual craft: beyond flat cards and cosmetic reskins

Kurasi UI is not a request to make every page minimal, square, rounded, dark, or animated. It requires a product-specific visual language and a visible refinement pass. A clean page can still be generic if all sections use the same card grid, all labels become badges, and the only customization is a new color or border radius.

For substantial visual work, Kurasi requires meaningful customization across the layers relevant to the brief:

- Page composition and information hierarchy.
- Typography roles, scale, line breaks, and reading rhythm.
- Surface, shape, edge, depth, and color relationships.
- Component anatomy, proportions, density, and contextual variants.
- Image, video, screenshot, and illustration treatment.
- Micro-interactions, motion timing, easing, and truthful state feedback.
- Responsive re-composition and accessible alternatives.

### Avoid boxification

Do not put every section, feature, statistic, or paragraph inside the same rectangle. Cards are appropriate for independent records, bounded summaries, selectable items, and interactive modules. Open content, editorial layouts, lists, ruled rows, timelines, diagrams, comparison stages, and media-led compositions are often better for other content types.

A pill changed into a square badge, or a rounded card changed into a sharp rectangle, is not a redesign. Remove labels that have no semantic meaning. Change the composition and component treatment when those are the actual problems.

### Two-pass visual implementation

1. Build the correct structure, content, and working behavior.
2. Inspect the rendered result and refine typography, composition, surface language, component anatomy, media, motion, and responsive details.

Use the shared reference [`visual-craft-and-component-design.md`](skills/kurasi-ui/references/visual-craft-and-component-design.md). If browser rendering is unavailable, report visual quality as `NOT VERIFIED` rather than claiming the page is polished.

### 3.4. Choosing a stack and a visual direction

- **R-52.** Inspect the renderer, workspace, CSS entry, lockfile and design system. For a new web interface, consider Tailwind before writing utilities from scratch. For existing projects, reuse the current stack. Compare accessible primitives for complex controls. The [implementation guide](skills/kurasi-ui/references/tailwind-and-libraries.md) covers Vite, PostCSS, Tailwind v3 and v4, React, Vue, Svelte, Angular, Laravel and constrained environments.
- **R-53.** Identify the user's decision and the real evidence that supports it. For an open brief, compare two layouts that lead with different information or interactions. Build one working section before repeating it. See [visual direction](skills/kurasi-ui/references/visual-direction.md).
- **R-54.** Classify unwanted references, then verify the rendered page and the primary action. Match widths, states and data before comparing. Fix observable problems and recheck. Leave untested visual quality unscored.

**Example prompt**

> Use Kurasi during. Redesign the exam monitor so an invigilator can find the session needing attention, inspect it and return with filters intact. The screenshot shows what I want to improve. Keep the simulation label and existing UI stack. Show the evidence at phone and desktop widths.

**Updating a manual installation.** Replace complete skill folders, including `references/`. Detailed rules R-01 through R-51 now live in the [core reference](skills/kurasi/references/rules.md). The nine entry names are unchanged. Installing Kurasi does not add packages to your application.

## 4. Installation

### 4.1. Requirements

- Node.js and npm, to run `npx`.
- Git access to this public repository.
- A coding agent supported by the Agent Skills CLI.
- Python 3 for the optional Human skill contrast checker.
- Python package dependencies only if you choose to run the optional MCP server.

The CLI's supported agents, requirements, and flags can change. Check the
[official Skills CLI documentation](https://github.com/vercel-labs/skills) if a
command behaves differently from the examples here.

### 4.2. List available skills without installing

Run:

```bash
npx skills add mdodeep/kurasi --list
```

This lists the skills the CLI discovers in the repository. It does not install
them.

### 4.3. Install interactively

Run this command in a terminal:

```bash
npx skills add mdodeep/kurasi
```

The CLI asks which skills and coding agents to use. Review the selection before
confirming. The CLI can install to the current project or to a user-level
location, depending on the option you choose.

### 4.4. Install all skills

To install every skill to all agents detected or supported by the CLI without
interactive selection:

```bash
npx skills add mdodeep/kurasi --all
```

Use this when you want the full Kurasi collection available to your agents.
For a narrower context, install only the specialists you need.

### 4.5. Install selected skills

Install the core and the UI-related specialists:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi \
  --skill kurasi-ui \
  --skill kurasi-layoutmobile \
  --skill kurasi-human
```

Install documentation, code-comment, and QA skills only:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi-docs-writer \
  --skill kurasi-code-comments \
  --skill kurasi-qa-auto-suite
```

Install only the code-comment skill:

```bash
npx skills add mdodeep/kurasi --skill kurasi-code-comments
```

Install only the QA skill:

```bash
npx skills add mdodeep/kurasi --skill kurasi-qa-auto-suite
```

Install only the Laravel engineering skill:

```bash
npx skills add mdodeep/kurasi --skill kurasi-laravel
```

Install Laravel engineering with application QA:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi-laravel \
  --skill kurasi-qa-auto-suite
```

You can repeat `--skill` to select multiple skills. Use the exact skill name
shown in the catalog and in each skill's frontmatter.

### 4.6. Install for a specific agent

Use `--agent` with an identifier supported by the current CLI. For example:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi \
  --skill kurasi-ui \
  --agent claude-code
```

To target more than one agent, repeat the option when supported by the CLI:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi \
  --agent claude-code \
  --agent cursor
```

If you do not know the agent identifier, omit `--agent` and use the interactive
selection.

### 4.7. Install globally

A project-scoped installation is generally preferable for team projects because
the skill files can be managed with the project. Use `--global` when you want
the skills available across your own projects.

Install all skills globally:

```bash
npx skills add mdodeep/kurasi --all --global
```

Install selected skills globally:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi \
  --skill kurasi-code-comments \
  --global
```

### 4.8. Copy files instead of using symlinks

The CLI may offer a symlink or copy installation method. Symlinks keep one
canonical copy and simplify updates. Use copy mode if symlinks are unavailable
or unsuitable in your environment:

```bash
npx skills add mdodeep/kurasi --skill kurasi --copy
```

### 4.9. Install a tagged release

If the repository has a published Git tag, install that exact tag:

```bash
npx skills add mdodeep/kurasi@v1.0.0 --all
```

Replace `v1.0.0` with a tag that actually exists. A tag example does not mean
that a release has already been published.

## 5. Verify, update, and remove skills

### 5.1. List installed skills

```bash
npx skills list
```

Use this to inspect the installed skills and their installation scope. The
available filters depend on the CLI version; consult `npx skills list --help`
or the official command reference when needed.

### 5.2. Check for updates

```bash
npx skills check
```

This checks installed skills for available updates. An update check is not the
same as applying an update.

### 5.3. Update installed skills

Update interactively:

```bash
npx skills update
```

Update project-scoped skills:

```bash
npx skills update --project
```

Update globally installed skills:

```bash
npx skills update --global
```

Update a named skill:

```bash
npx skills update kurasi-code-comments
```

### 5.4. Remove skills

Remove one skill:

```bash
npx skills remove kurasi-code-comments
```

Remove all skills interactively, or use the CLI's documented all-skills option
after reviewing its scope and confirmation behavior:

```bash
npx skills remove
```

Do not use a destructive all-skills option unless you intend to remove every
matching installation in the selected scope.

### 5.5. Start a fresh agent session

Some agents load skills only when a session starts. After installing or
updating, start a new agent session if the changes are not visible. Follow the
agent's own reload behavior where available.

## 6. Tutorials and practical workflows

### Tutorial 1: Build a new interface

1. Install `kurasi` and `kurasi-ui`.
2. Add `kurasi-layoutmobile` when the page needs to adapt across viewport sizes.
3. Add `kurasi-human` when implementing forms, controls, navigation, focus,
   contrast, or assistive-technology behavior.
4. Ask the agent to inspect the existing application, framework, dependencies,
   design tokens, and established components before creating anything.
5. Provide the relevant product requirements and design direction.
6. Ask the agent to implement the requested interface without introducing
   unrelated components or dependencies.
7. Define shared interaction states and motion tokens. Add only the micro-interactions that improve feedback, continuity, or orientation.
8. Ask for a verification report covering build status, each important interaction state, reduced-motion behavior, responsive behavior, and accessibility checks that were actually performed.

Example prompt:

```text
Use kurasi and kurasi-ui. Also use kurasi-layoutmobile and kurasi-human
where relevant. Inspect the existing project before editing. Reuse the
current design tokens and installed components. Implement the requested
page with a coherent micro-interaction system. Test pointer, keyboard, and touch states, pending/success/error outcomes, and reduced-motion behavior where applicable. Report only checks actually run. Do not invent product data or claim unverified results.
```

### Tutorial 2: Review an existing interface

1. Install `kurasi`, `kurasi-ui`, and the relevant responsive/accessibility
   specialists.
2. Identify the pages and states included in the review.
3. Ask the agent to inspect branding, navigation, hierarchy, layout, spacing,
   component reuse, typography, colors, badges, and interaction states.
4. Require each finding to include a location, evidence, user impact, and
   recommended correction.
5. Review the findings before allowing broad changes.
6. Recheck the affected pages after implementation.

Example prompt:

```text
Audit the existing interface with kurasi and kurasi-ui. Do not redesign
randomly. Identify duplicate branding, meaningless labels, inconsistent
components, arbitrary spacing, broken hierarchy, unnecessary decoration,
and non-functional controls. Report file paths and rendered locations with
screenshots where available. Separate objective defects from design
recommendations. Do not edit files until I approve the proposed changes.
```

### Tutorial 3: Audit and test an entire application

1. Install `kurasi-qa-auto-suite`.
2. Inspect the architecture, runtime, dependencies, database configuration,
   existing tests, and Git working tree.
3. Confirm that the test environment is isolated from production.
4. Inventory the features and create the feature coverage matrix.
5. If the app has a UI, inventory every in-scope screen, rendered component
   instance, visible element, interactive control, state, style source, and
   UI-affecting script.
6. Plan unit, integration, API, browser, security, database, and regression
   checks according to the project stack and risk.
7. Implement or improve meaningful tests without weakening assertions.
8. Run the relevant suites and capture actual output.
9. Update each feature and element status from its evidence.
10. Report PASS, FAIL, BLOCKED, NOT TESTED, and N/A accurately.

Example prompt:

```text
Use kurasi-qa-auto-suite for a full-scope QA/QC audit. Inspect the project
and establish a safe non-production test environment. Inventory features
and every in-scope UI screen and rendered element instance. Test meaningful
interactions individually, review visual quality and responsive states,
trace styles and UI scripts, and test backend, API, database, authorization,
and integration behavior. Use the existing stack. Do not fabricate data,
logs, coverage, screenshots, or PASS results. Record blocked and untested
areas explicitly. Run regression tests after fixes and produce an evidence-
based report.
```

### Tutorial 4: Write or improve technical documentation

1. Install `kurasi-docs-writer`.
2. Locate the source implementation and existing documentation.
3. Read the project's contribution guide and style guide if available.
4. Verify commands, configuration, paths, examples, API behavior, and version
   requirements against the current source.
5. Draft the documentation in the project's intended language and structure.
6. Update navigation, indexes, and related links when the documentation site
   requires them.
7. Validate Markdown, code fences, internal links, and examples.

Example prompt:

```text
Use kurasi-docs-writer. Review the current implementation and existing
conventions before editing the README. Produce a clear tutorial with
prerequisites, exact steps, expected outcomes, troubleshooting, and verified
commands. Do not invent options or claim a command was tested if it was not.
```

### Tutorial 5: Review code comments and docblocks

1. Install `kurasi-code-comments`.
2. Identify the language, comment syntax, docblock convention, and tooling
   requirements.
3. Inspect each comment in the context of its implementation and callers.
4. Classify comments as KEEP, UPDATE, REMOVE, ADD, PROTECT, or REVIEW.
5. Preserve public API contracts, type annotations, tool directives, generated
   markers, legal notices, and meaningful constraints.
6. Do not impose a one-line rule on docblocks. Include parameter, return,
   exception, side-effect, security, concurrency, and lifecycle details when
   the contract requires them.
7. Review the diff to confirm that executable code was not changed.

Example prompt:

```text
Use kurasi-code-comments to audit the selected source files. Improve comments
that are misleading, redundant, stale, or unclear. Preserve useful rationale,
public API docblocks, docstrings, type annotations, tool directives, and legal
notices. Do not modify executable code, imports, signatures, or behavior.
Report each non-trivial change and verify that the diff is comment-only.
```

### Tutorial 6: Improve product copy

1. Install `kurasi-copywriting`.
2. Identify the audience, context, language, tone, and action the reader needs
   to take.
3. Preserve accurate product terminology and existing voice.
4. Remove vague claims, repetitive wording, and unnecessary filler.
5. Verify all numbers, dates, testimonials, feature claims, and references.
6. Check that labels and messages remain consistent across the product.

Example prompt:

```text
Use kurasi-copywriting to revise the supplied product copy. Preserve its
meaning and intended voice. Make the wording specific and easy to understand.
Do not invent features, numbers, claims, customer names, or outcomes.
```

### Tutorial 7: Combine skills without conflicting responsibilities

When a task spans several areas, identify the concern each skill owns. For
example, adding a new member-registration workflow may require:

- `kurasi-ui` for form layout and component consistency.
- `kurasi-human` for labels, keyboard support, validation feedback, and
  accessibility.
- `kurasi-layoutmobile` for small-screen form behavior.
- `kurasi-copywriting` for field labels, hints, and error messages.
- `kurasi-qa-auto-suite` for field-by-field interaction, validation,
  authorization, persistence, responsive, and regression testing.
- `kurasi-docs-writer` if the workflow needs user or maintainer documentation.

Do not ask every skill to rewrite the same aspect. Assign each concern to the
skill responsible for it and use the QA skill to verify the integrated result.

### Tutorial 8: Build or maintain a Laravel application

1. Install `kurasi-laravel`. Add `kurasi-qa-auto-suite` for broader testing.
2. If the task changes the user interface, add the relevant `kurasi-ui`,
   `kurasi-layoutmobile`, `kurasi-human`, or `kurasi-copywriting` skills.
3. Ask the agent to inspect `composer.json`, `composer.lock`, PHP and Laravel
   versions, routes, models, migrations, policies, frontend stack, and tests.
4. State the business workflow, actors, permissions, data ownership, validation,
   expected outcomes, failure cases, and external side effects.
5. For a complex system, map bounded business domains, module ownership, roles/permissions, state transitions, cross-module contracts, integrations, audit needs, and operational recovery. Prefer a modular monolith when the application is one coordinated product; justify any separate service boundary.
6. Ask the agent to use conventional Laravel components first. Require a clear reason before adding a Service, Action, Repository, DTO, package, or module.
7. Review proposed migrations, authorization boundaries, and dependency changes
   before applying risky or irreversible operations.
8. Require tests for successful behavior, invalid input, denied access, data
   integrity, and important edge cases. Run tests in an isolated environment.
9. Ask for the actual commands and results, the final diff, deployment notes,
   and limitations that remain unverified.

Example prompt:

```text
Use kurasi-laravel for this Laravel task. Inspect the actual Laravel and PHP
versions, Composer dependencies, project structure, routes, models, migrations,
policies, frontend stack, and tests before editing. Follow the project's existing
conventions and Laravel-native capabilities. Implement the requested workflow
with explicit validation, authorization, data integrity, and error handling.
Do not add repositories, services, DTOs, packages, or architectural layers unless
the concrete requirement justifies them. For large domains, define clear ownership, tenant boundaries, workflow invariants, transaction/idempotency rules, and recovery operations before implementation. Add meaningful tests, run the relevant
checks in a safe non-production environment, and report exact evidence and
limitations. If the task changes the UI, use the relevant Kurasi UI specialists.
```

#### Additional guidance for complex Laravel systems

For a large management information system, financial information system, or multi-domain application, do not start by generating a large folder tree or adding every known architecture pattern. First map business domains, record ownership, workflows, role and organizational scope, integrations, audit requirements, reporting volume, and operational constraints. Prefer a modular monolith when the application is one coordinated product and independent deployment is not a real requirement. Define module boundaries and cross-module contracts, then add queues, idempotency, reconciliation, immutable financial records, or separate infrastructure only where the business rules require them. Record unknown requirements instead of inventing them.

For financial workflows, define currency, precision, rounding, transaction lifecycle, reversal/refund, reconciliation, approval separation, and duplicate protection before implementing tables or UI. Never use binary floating-point values for money. A payment tracker does not automatically require a full double-entry ledger; model the accounting obligations that the product actually has.

### Tutorial 9: Design and verify a micro-interaction system

1. Install `kurasi`, `kurasi-ui`, and `kurasi-human`. Add `kurasi-layoutmobile` when touch or responsive behavior is in scope and `kurasi-qa-auto-suite` when the result must be tested.
2. Inspect the existing component library, design tokens, frontend framework, and motion dependencies. Do not install a new animation package before checking what the project already uses.
3. Inventory meaningful controls and dynamic states. For each, define the trigger, immediate acknowledgement, transition, actual outcome, failure/recovery behavior, and accessible equivalent.
4. Define shared duration/easing tokens and apply them to equivalent components. Use movement only when it improves feedback, orientation, or continuity.
5. Implement relevant hover, focus-visible, pressed, selected, expanded, pending, success, error, and disabled states. Do not invent states that do not apply.
6. Verify the actual result of every important action. A copy button must copy, a menu must open and close, and a pending request must not display success prematurely.
7. Test touch and keyboard paths, `prefers-reduced-motion`, component cleanup, and responsive behavior. Capture rendered evidence for important states.

Example prompt:

```text
Use Kurasi and the relevant UI, Human, Layout Mobile, Copywriting, and QA
skills. Design a coherent micro-interaction system for the requested interface.
Inspect the existing stack first. Define shared motion tokens, implement only
purposeful feedback and transitions, keep visual/application/accessible states
in sync, and provide truthful pending/success/error/recovery messages. Test each
important control with pointer, keyboard, and touch where applicable. Verify
reduced motion and report actual browser/test evidence. Do not animate every
element or add a dependency for trivial transitions.
```

### Tutorial 10: refine a UI beyond a framework default

Use `kurasi`, `kurasi-ui`, and the relevant responsive/accessibility skills. Ask the agent to inspect the rendered page, identify repeated card grids and meaningless labels, define a product-specific composition, customize typography and component anatomy, implement the relevant motion states, and capture screenshots after a separate visual refinement pass. Require a report that distinguishes structural changes from cosmetic changes. For a substantial admin dashboard, read `skills/kurasi-ui/references/dashboard-and-enterprise-application-design.md`; for a landing page, read `skills/kurasi-ui/references/landing-page-and-marketing-site-design.md`; for cards, forms, tables, navigation, and other elements, read `skills/kurasi-ui/references/context-designed-component-craft.md`. Require the appropriate rendered scorecard and evidence. Treat visual references as craft benchmarks, not templates to copy.

## 7. Repository resources

The repository contains supporting resources that are not separately
installable skills unless they have their own `SKILL.md`.

### `skills/kurasi-ui/references/micro-interactions.md`

The shared, framework-neutral reference for interaction contracts, component feedback, motion timing/easing tokens, asynchronous states, recovery behavior, reduced motion, responsive input methods, implementation examples, and testing. It is the detailed implementation companion to core rule R-44.

### `skills/kurasi-ui/references/visual-craft-and-component-design.md`

Shared standards for custom composition, component craftsmanship, anti-boxification, visual refinement, and a visual quality scorecard.

### `skills/kurasi-ui/references/dashboard-and-enterprise-application-design.md`

Mandatory design reference for substantial dashboards, admin panels, ERP/SIM systems, and multi-module portals. It defines application-shell hierarchy, page composition, data density, differentiated module anatomy, truthful empty states, responsive behavior, a rendered dashboard scorecard, and rejection tests for generic admin layouts.

### `skills/kurasi-ui/references/landing-page-and-marketing-site-design.md`

Mandatory design reference for public-facing landing pages, product websites, campaign pages, and service websites. It defines positioning, hero art direction, visitor narrative, authentic proof, media treatment, conversion flow, responsive art direction, a rendered landing-page scorecard, and rejection tests for generic marketing layouts.

### `skills/kurasi-ui/references/context-designed-component-craft.md`

Mandatory component-level standard for cards, forms, tables, buttons, navigation, filters, charts, dialogs, uploads, and other UI elements. It requires purpose-specific anatomy, clear content hierarchy, meaningful variants, complete interaction states, responsive behavior, and rendered evidence. It explicitly rejects generic repeated component recipes.

### `skills/kurasi-laravel/references/laravel-tailwind-frontend.md`

Tailwind-first preference for new Laravel frontends, with compatibility-first stack inspection, current-version verification, Laravel/Vite setup, frontend primitive choices, and a UI quality gate. Existing project stacks are not migrated silently.

### `RELEASE_DRAFT.md`

The current publication draft containing the update summary, GitHub About description, release title, and factual release notes. Refresh it for every repository update and keep it aligned with the actual changelog.

### `design.md`

A general-purpose website design reference. It covers design direction,
composition, page structure, imagery, video, typography, color, spacing,
surfaces, interaction, responsiveness, accessibility, and performance. It is
not a universal brand preset. A target project's approved brand guide and design
tokens take precedence.

### `test-prompt.md`

An English test prompt for asking a coding agent to build a landing page for
Kurasi. It exercises the core and relevant specialist skills and includes
acceptance checks for functional controls, responsive behavior, accessibility,
content accuracy, and implementation quality. It also contains an explicit
conversation-asset protocol: the agent must inspect attachments and their
instructions, create an asset manifest, use files in the locations the user
specifies, and verify image/video rendering, responsive crops, fallbacks, and
reduced-motion behavior. For example, a user can attach `vid.mp4` and instruct
the agent to use it as a full-screen hero background.

### `scenario-test.md`

An Indonesian test plan for evaluating Kurasi itself. It defines controlled
experiments with and without skills and `design.md`, then proposes individual
skill tests, evaluation criteria, evidence recording, and a comparison report.
Use it to compare outputs under consistent conditions rather than judging a
single generated page in isolation.

### `build-kurasi-landing.md`

A detailed build prompt for producing a Kurasi landing-page experiment set. It
organizes each skill category into separate `before/` and `after/` outputs,
comparison pages, manifests, screenshots, and reports. It includes media-asset
inspection, the `bg.mp4`/`bg.jpg` hero rule, before/after screenshot assets,
component inventories, interaction requirements, and a visual-craft bar. The
`after` variant must be visibly improved in the dimensions addressed by the
skill; non-visual skills are evaluated through the artifacts they actually
change rather than arbitrary visual redesign.

### QA templates


The QA Auto Suite includes reusable templates for:

- Feature coverage matrix.
- QA/QC report.
- UI screen and element inventory.
- UI interaction matrix.
- Visual and UX audit.
- Style and UI-script inventory.
- Playwright DOM and computed-style inventory example.

These templates help structure evidence. They do not replace executing tests,
inspecting the rendered application, reviewing screenshots, or verifying
behavior with real assertions.

### Human skill contrast checker

The Human skill contains a Python utility for checking contrast between two
solid sRGB hexadecimal colors:

```bash
python3 skills/kurasi-human/contrast-check.py "#FFFFFF" "#777777"
python3 skills/kurasi-human/contrast-check.py "#FFFFFF" "#666666" --size both --json
python3 skills/kurasi-human/contrast-check.py --selftest
```

The checker evaluates the color values supplied to it. It does not inspect
rendered CSS, alpha compositing, gradients, images, overlays, focus indicators,
or the complete page. A passing pair is not proof of WCAG conformance. Use the
Human skill for the full accessibility review. Its optional MCP server requires
the dependencies listed in `skills/kurasi-human/requirements-mcp.txt`.

## 8. Repository structure

```text
kurasi/
├── .gitignore
├── README.md
├── CHANGELOG.md
├── LICENSE
├── THIRD_PARTY_NOTICES.md
├── CONTRIBUTING.md
├── GITHUB_METADATA.md
├── RELEASE_DRAFT.md
├── DESCRIPTION.txt
├── design.md
├── test-prompt.md
├── build-kurasi-landing.md
├── scenario-test.md
└── skills/
    ├── kurasi/
    │   ├── SKILL.md
    │   └── references/
    │       ├── design-diagnostics.md
    │       └── rules.md
    ├── kurasi-code-comments/
    │   ├── README.md
    │   └── SKILL.md
    ├── kurasi-copywriting/
    │   └── SKILL.md
    ├── kurasi-docs-writer/
    │   ├── SKILL.md
    │   └── references/
    │       └── style-guide.md
    ├── kurasi-human/
    │   ├── contrast-check.py
    │   ├── contrast_core.py
    │   ├── LICENSE-accessibility-reference
    │   ├── mcp_server.py
    │   ├── README.md
    │   ├── requirements-mcp.txt
    │   ├── SKILL.md
    │   └── references/
    │       ├── A11Y-PATTERNS.md
    │       └── WCAG.md
    ├── kurasi-laravel/
    │   ├── SKILL.md
    │   └── references/
    │       ├── application-architecture.md
    │       ├── data-and-services.md
    │       ├── laravel-tailwind-frontend.md
    │       └── testing-and-delivery.md
    ├── kurasi-layoutmobile/
    │   ├── SKILL.md
    │   └── references/
    │       └── responsive-patterns.md
    ├── kurasi-qa-auto-suite/
    │   ├── SKILL.md
    │   └── references/
    │       ├── feature-coverage-matrix-template.md
    │       ├── qa-report-template.md
    │       ├── scope-and-strategy.md
    │       ├── test-execution.md
    │       ├── ui-audit.md
    │       ├── ui-dom-audit-playwright-example.md
    │       ├── ui-element-inventory-template.md
    │       ├── ui-interaction-matrix-template.md
    │       ├── ui-style-script-inventory-template.md
    │       └── ui-visual-audit-template.md
    └── kurasi-ui/
        ├── SKILL.md
        └── references/
            ├── component-catalog.md
            ├── context-designed-component-craft.md
            ├── dashboard-and-enterprise-application-design.md
            ├── implementation-checks.md
            ├── landing-page-and-marketing-site-design.md
            ├── micro-interactions.md
            ├── tailwind-and-libraries.md
            ├── visual-craft-and-component-design.md
            └── visual-direction.md
```

Keep each specialist’s references beside its entry point. Follow the linked procedures for the task at hand.

## 9. Author, maintenance, and contribution

Kurasi is authored and maintained by **mdodeep**. Each skill manifest records
`mdodeep` in its author metadata.

To propose a change:

1. Read `CONTRIBUTING.md`.
2. Identify the skill responsible for the behavior being changed.
3. Describe the concrete problem and the expected improvement.
4. Keep the change within the skill's responsibility.
5. Avoid duplicating rules that already exist in the core or another specialist.
6. Verify frontmatter, Markdown links, file paths, examples, scripts, and any
   affected installation instructions.
7. Report checks that were run and mark unverified checks honestly.

For a new skill, use a unique, lowercase, hyphen-separated folder name under
`skills/`, place its instructions in `SKILL.md`, and use the same value for the
frontmatter `name`. Add `metadata.author: mdodeep`, a concise description, and a
license field. Add supporting files only when the skill needs them. Update both
language sections in this README, the repository metadata, and the contribution
guide when the skill catalog or structure changes.

## 10. License and notices

Kurasi uses the MIT License. Read [`LICENSE`](LICENSE) before redistributing or
modifying the repository. Some inherited materials have additional notice
requirements; those notices are documented in
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). Keep all applicable notices
with redistributed copies.

**Project author and maintainer:** `mdodeep`. The legal notices identify
copyright holders for separately licensed material; they do not change the
project's maintainer identity or imply endorsement.

## 11. Troubleshooting

### The CLI does not find the skills

- Confirm that the repository is public or that GitHub authentication is
  configured for a private repository.
- Confirm that each skill is under `skills/<skill-name>/SKILL.md`.
- Confirm that the `name` in frontmatter matches the intended skill name.
- Run `npx skills add mdodeep/kurasi --list` and inspect the discovered names.
- Check the current CLI documentation if repository discovery behavior changes.

### A skill is installed but the agent does not use it

- Confirm that the skill is installed for the agent you are using.
- Run `npx skills list` and inspect project/global scope.
- Start a new agent session if the agent only loads skills at session start.
- Mention the exact skill name in the task when explicit selection is needed.

### The update command does not change a skill

- Run `npx skills check` to see whether an update is available.
- Confirm whether the skill is installed project-wide or globally.
- Use `npx skills update --project` or `npx skills update --global` for the
  intended scope.
- For a pinned tag, install or update from the tag that you intend to use.

### A command or example differs from your environment

Commands and framework examples are illustrative unless explicitly identified
as executed in a target project. Check the actual runtime, package manager,
framework version, lockfile, and installed tooling before using them. Do not
copy a command that would modify or delete data without first checking its
impact.

## 12. Support and issue reports

Use the repository's GitHub Issues for bug reports and improvement proposals.
Include the skill name, relevant file or section, agent and version, task prompt,
expected behavior, observed behavior, and a minimal reproducible example.
Remove access tokens, passwords, private customer data, and confidential source
code before posting. Never publish production credentials or private logs.

## Project links

- Repository: <https://github.com/mdodeep/kurasi>
- Author and maintainer: <https://github.com/mdodeep>
- Agent Skills CLI: <https://github.com/vercel-labs/skills>
- CLI command reference: <https://github.com/vercel-labs/skills/blob/main/docs/commands.md>
- Contributing guide: [`CONTRIBUTING.md`](CONTRIBUTING.md)
- License: [`LICENSE`](LICENSE)
- Third-party notices: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)

---

# Bahasa Indonesia

## 1. Apa itu Kurasi

Kurasi adalah kumpulan instruksi modular untuk AI coding agent. Tujuannya
membantu agent mengerjakan proyek perangkat lunak dengan lebih terarah,
konsisten, akurat, dan dapat diverifikasi. Instruksi ini dirancang terutama
untuk pekerjaan pada proyek yang sudah ada, sehingga agent harus memahami
implementasi, konvensi, dependency, dan batasan proyek sebelum melakukan
perubahan.

Kurasi membantu agent untuk:

1. Memeriksa repository sebelum menentukan pendekatan implementasi.
2. Mengidentifikasi bahasa pemrograman, framework, runtime, dependency, dan
   konvensi yang benar-benar digunakan.
3. Membedakan kebutuhan proyek, fakta yang ditemukan, dan asumsi yang belum
   terbukti.
4. Menjaga konsistensi desain antarmuka, interaksi, konten, dokumentasi, dan
   komentar kode.
5. Menguji fitur serta elemen antarmuka pada tingkat pengujian yang sesuai.
6. Melindungi database dan layanan production saat menjalankan tes.
7. Melaporkan bukti pemeriksaan, keterbatasan, dan temuan yang belum selesai
   tanpa mengarang hasil.

Kurasi tidak menetapkan satu gaya visual, bahasa pemrograman, framework, test
runner, atau format dokumentasi. Semua skill bersifat modular. Gunakan hanya
skill yang sesuai dengan pekerjaan. Dashboard enterprise memiliki quality
floor khusus untuk application shell, hierarki informasi, kepadatan data, dan
komposisi modul. Landing page memiliki quality floor tersendiri untuk
positioning, hero, alur narasi, media, bukti, dan konversi. Card, form, tabel,
navigasi, serta elemen lain harus memiliki anatomi yang dirancang sesuai fungsi
dan konteksnya, bukan pola generik yang diulang. Kurasi mempertimbangkan Tailwind CSS dan pustaka komponen di setiap
proyek web. Tailwind menjadi pilihan awal untuk antarmuka web baru yang
kompatibel dan belum memiliki sistem styling. Proyek yang sudah berjalan
tetap menggunakan sistem yang sesuai dengan kebutuhannya.

## 2. Hal yang bukan bagian dari Kurasi

Kurasi bukan:

- Library komponen UI atau template admin siap pakai.
- Framework CSS, paket tema, design token, atau runtime frontend.
- Pengganti arsitektur, requirement, coding standard, strategi pengujian, atau
  kebijakan keamanan proyek.
- Jaminan bahwa software bebas bug, aman, aksesibel, atau telah memenuhi semua
  standar.
- Pengganti browser testing, monitoring production, security assessment yang
  berizin, atau review manusia ketika hal tersebut diperlukan.
- Perintah otomatis yang mengubah aplikasi hanya karena skill telah dipasang.

Agent tetap harus memeriksa proyek sasaran dan menjalankan pengujian yang
sesuai. Keberadaan instruksi bukan bukti bahwa pekerjaan telah selesai.

## 3. Daftar skill

Repository ini menyediakan sembilan skill yang dapat diinstal secara terpisah.

| Skill | Tanggung jawab | Gunakan untuk |
|---|---|---|
| [`kurasi`](skills/kurasi/SKILL.md) | Alur kerja utama, arah desain, pengujian tujuan, tingkat kualitas, dan delivery gate untuk pekerjaan antarmuka. | Merencanakan, membangun, mengubah, atau meninjau website, web app, dashboard, dan antarmuka produk. |
| [`kurasi-ui`](skills/kurasi-ui/SKILL.md) | Arah visual, pemilihan Tailwind CSS dan pustaka, desain komponen, animasi, serta pemeriksaan dashboard dan landing page setelah dirender. | Membuat antarmuka produk, aplikasi enterprise, dan website marketing profesional yang khas dengan bukti visual hasil render. |
| [`kurasi-layoutmobile`](skills/kurasi-layoutmobile/SKILL.md) | Komposisi responsif, breakpoint berdasarkan konten, reflow, interaksi sentuh, navigasi mobile, dan overflow. | Menyesuaikan antarmuka untuk ponsel, tablet, laptop, dan desktop. |
| [`kurasi-human`](skills/kurasi-human/SKILL.md) | Aksesibilitas dan interaksi manusia, termasuk WCAG, keyboard, focus, semantik, form, motion, zoom, dan contrast checker. | Membuat atau mengaudit interaksi dan konten yang aksesibel. |
| [`kurasi-copywriting`](skills/kurasi-copywriting/SKILL.md) | Voice produk, microcopy UI, pesan produk, lokalisasi, CTA, klaim faktual, dan kualitas tulisan. | Menulis atau menyunting copy produk, landing page, label, pesan, serta teks untuk pengguna. |
| [`kurasi-docs-writer`](skills/kurasi-docs-writer/SKILL.md) | Arsitektur dokumentasi teknis, verifikasi sumber, Markdown, tutorial, panduan, README, dan pemeliharaan dokumentasi. | Membuat, meninjau, menerjemahkan, atau memelihara dokumentasi teknis. |
| [`kurasi-code-comments`](skills/kurasi-code-comments/SKILL.md) | Komentar sumber kode, docblock, docstring, komentar API, TODO, dan direktif tooling. | Menulis atau meninjau komentar di dalam kode tanpa mengubah perilaku executable. |
| [`kurasi-qa-auto-suite`](skills/kurasi-qa-auto-suite/SKILL.md) | QA/QC berbasis bukti untuk fitur, screen UI, setiap instance elemen, visual, interaksi, style, script, backend, API, database, keamanan, dan regresi. | Merencanakan, menerapkan, menjalankan, dan melaporkan pengujian aplikasi secara menyeluruh. |
| [`kurasi-laravel`](skills/kurasi-laravel/SKILL.md) | Engineering Laravel sesuai versi proyek, mencakup backend production dan preferensi Tailwind-first untuk frontend Laravel baru jika belum ada styling stack. | Membangun, meninjau, mengamankan, menguji, serta memelihara aplikasi Laravel dan antarmukanya. |

### 3.1. Hubungan antar-skill

Setiap skill memiliki tanggung jawab tersendiri. Satu pekerjaan dapat
menggunakan satu atau beberapa skill.

| Pekerjaan | Skill yang disarankan |
|---|---|
| Membangun atau mendesain ulang website | `kurasi` + `kurasi-ui` |
| Membangun aplikasi responsif | `kurasi` + `kurasi-ui` + `kurasi-layoutmobile` |
| Meninjau keyboard, kontras, semantik, atau screen reader | `kurasi-human`, ditambah skill UI atau layout jika diperlukan |
| Menulis copy produk atau pesan UI | `kurasi-copywriting`; tambahkan `kurasi-ui` jika penempatan copy memengaruhi antarmuka |
| Menulis README, tutorial, atau panduan teknis | `kurasi-docs-writer` |
| Meninjau JSDoc, PHPDoc, docstring, atau komentar kode | `kurasi-code-comments` |
| Melakukan audit QA/QC seluruh aplikasi | `kurasi-qa-auto-suite`; gunakan panduan UI, layout, dan Human untuk kriteria lebih mendalam |
| Mengaudit antarmuka sebelum rilis | `kurasi` + `kurasi-ui` + `kurasi-human` + `kurasi-layoutmobile` + `kurasi-qa-auto-suite` |
| Memperbarui komentar kode dan panduan pengguna | `kurasi-code-comments` + `kurasi-docs-writer` |
| Merancang sistem micro-interaction yang konsisten | `kurasi-ui` + `kurasi-human` + `kurasi-layoutmobile` |
| Menguji state hover, focus, pressed, pending, sukses, error, dan reduced motion | `kurasi-qa-auto-suite` + `kurasi-human` |
| Membangun sistem manajemen atau keuangan Laravel yang kompleks | `kurasi-laravel` + `kurasi-qa-auto-suite` dan spesialis UI yang relevan |
| Membangun atau memelihara backend Laravel | `kurasi-laravel` |
| Membangun aplikasi Laravel dengan antarmuka pengguna | `kurasi-laravel` + skill UI, responsif, aksesibilitas, dan copy yang relevan |
| Melakukan QA aplikasi Laravel | `kurasi-laravel` + `kurasi-qa-auto-suite` |

QA Auto Suite dapat digunakan secara mandiri. Jika aplikasi memiliki
antarmuka, screen, instance komponen yang dirender, state visual, perilaku
responsif, aksesibilitas, sumber style, dan script yang memengaruhi UI tetap
termasuk dalam cakupan QA yang harus dideklarasikan. Skill spesialis menambah
kriteria, bukan menggantikan inventarisasi dan bukti eksekusi QA.

Jangan memuat semua skill yang tidak berkaitan hanya untuk memperbesar konteks.
Pilih skill sesuai cakupan pekerjaan yang sebenarnya.

### 3.2. Standar micro-interaction bersama

Kurasi memperlakukan micro-interaction sebagai bagian dari perilaku produk dan kualitas visual. Micro-interaction adalah respons kecil terhadap input pengguna atau perubahan state sistem yang bermakna. Tujuannya membuat antarmuka terasa responsif dan menjelaskan apa yang terjadi, bukan membuat semua elemen bergerak.

Kontrak interaksi bersama terdiri dari:

1. **Trigger:** klik, tap, keyboard, input, navigasi, atau event sistem yang memulai aksi.
2. **Acknowledgement:** feedback awal bahwa aksi diterima.
3. **Transition:** perubahan visual yang membantu pengguna memahami perpindahan state, jika motion memang berguna.
4. **Outcome:** navigasi, pilihan, data tersimpan, konten terbuka, atau operasi selesai yang benar-benar terjadi.
5. **Recovery:** perilaku pending, error, pembatalan, konflik, retry, atau undo jika relevan.
6. **Accessible equivalent:** alternatif keyboard, touch, screen reader, focus, dan reduced motion.

Komponen sejenis harus memakai kosakata state dan token motion yang konsisten. Visual state, accessible state, dan backend state harus sesuai. Jangan tampilkan sukses sebelum operasi selesai atau mengarang progress. Tidak semua kontrol membutuhkan animasi; sebagian feedback harus langsung dan statis.

Panduan implementasi, pola komponen, token timing/easing, contoh CSS, lifecycle, dan checklist tersedia pada [`skills/kurasi-ui/references/micro-interactions.md`](skills/kurasi-ui/references/micro-interactions.md). Pembagian tanggung jawab spesialis:

- `kurasi-ui`: desain interaksi komponen, token motion, visual feedback, dan implementasi frontend.
- `kurasi-layoutmobile`: adaptasi touch dan responsivitas.
- `kurasi-human`: focus, keyboard, screen reader, target size, dan reduced motion.
- `kurasi-copywriting`: pesan state yang akurat dan microcopy pemulihan.
- `kurasi-docs-writer`: dokumentasi kontrak interaksi dan workflow yang bermakna.
- `kurasi-code-comments`: catatan lifecycle, race condition, cancellation, dan constraint yang tidak sepele.
- `kurasi-qa-auto-suite`: pengujian setiap instance interaksi, state, motion, dan recovery berdasarkan bukti.
- `kurasi-laravel`: kontrak backend yang menjelaskan state pending, queued, completed, rejected, dan retryable secara benar.


## 3.3. Custom visual craft: lebih dari sekadar card dan ganti bentuk

Kurasi UI bukan instruksi untuk membuat semua halaman minimalis, kotak, rounded, gelap, atau penuh animasi. Kurasi mewajibkan bahasa visual yang sesuai dengan produk dan tahap penyempurnaan visual yang benar-benar diperiksa. Halaman yang bersih tetap bisa generik apabila semua section memakai grid card yang sama, semua label dijadikan badge, dan satu-satunya kustomisasi hanya warna atau border-radius.

Untuk pekerjaan visual yang substansial, lakukan kustomisasi yang nyata pada lapisan yang relevan:

- Komposisi halaman dan hierarki informasi.
- Peran typography, skala, line break, dan ritme membaca.
- Surface, bentuk, edge, depth, dan hubungan warna.
- Anatomy, proporsi, density, dan variant komponen sesuai konteks.
- Perlakuan gambar, video, screenshot, dan ilustrasi.
- Micro-interaction, timing, easing, dan feedback state yang jujur.
- Re-komposisi responsive dan alternatif yang accessible.

### Hindari boxification

Jangan memasukkan setiap section, fitur, statistik, atau paragraf ke dalam rectangle yang sama. Card tepat untuk record independen, ringkasan yang memang dibatasi, item yang dapat dipilih, atau modul interaktif. Konten terbuka, layout editorial, list, baris dengan divider, timeline, diagram, comparison, dan komposisi berbasis media sering lebih sesuai untuk jenis konten lain.

Pill yang diganti menjadi badge kotak, atau card rounded yang diganti menjadi rectangle bersudut tajam, bukan redesign. Hapus label yang tidak memiliki makna semantik. Ubah komposisi dan perlakuan komponen ketika itulah masalah sebenarnya.

### Implementasi visual dua tahap

1. Bangun struktur, konten, dan perilaku yang benar-benar berfungsi.
2. Periksa hasil render, lalu sempurnakan typography, komposisi, surface language, anatomy komponen, media, motion, dan detail responsive.

Gunakan reference bersama [`visual-craft-and-component-design.md`](skills/kurasi-ui/references/visual-craft-and-component-design.md). Jika browser tidak dapat dijalankan, laporkan kualitas visual sebagai `NOT VERIFIED`, bukan mengklaim halaman sudah polished.

### 3.4. Memilih teknologi dan arah visual

- **R-52.** Periksa framework, berkas CSS utama, lockfile, komponen dan tema yang sudah ada. Untuk proyek web baru, pertimbangkan Tailwind sebelum menulis utilitas CSS sendiri. Pilih pustaka yang membantu interaksi kompleks dan aksesibilitas. [Panduan implementasi](skills/kurasi-ui/references/tailwind-and-libraries.md) membahas Vite, PostCSS, Tailwind v3 dan v4, React, Vue, Svelte, Angular, Laravel, serta proyek dengan batasan khusus.
- **R-53.** Tentukan keputusan pengguna dan informasi yang membantunya. Jika desain masih terbuka, bandingkan dua susunan yang menonjolkan informasi atau interaksi berbeda. Uji satu bagian yang berfungsi sebelum menerapkan polanya ke bagian lain. Lihat [contoh arah visual](skills/kurasi-ui/references/visual-direction.md).
- **R-54.** Tandai contoh yang ingin dihindari. Periksa hasil render dan jalankan tindakan utama. Bandingkan pada lebar, data, dan kondisi yang sama. Perbaiki masalah yang terlihat lalu uji kembali. Jangan memberi skor visual tanpa bukti tampilan.

**Contoh permintaan**

> Pakai Kurasi mode during. Rancang ulang tampilan pemantauan ujian agar pengawas bisa menemukan sesi bermasalah, membuka detail, lalu kembali tanpa kehilangan filter. Gambar terlampir menunjukkan masalah yang ingin diperbaiki. Pertahankan label simulasi dan sistem UI yang ada. Sertakan bukti tampilan ponsel dan desktop.

**Pembaruan manual.** Ganti folder skill secara utuh, termasuk `references/`. Rincian R-01 sampai R-51 kini ada di [referensi inti](skills/kurasi/references/rules.md). Kesembilan nama skill tetap sama. Instalasi Kurasi tidak memasang paket apa pun ke aplikasi Anda.

## 4. Instalasi

### 4.1. Persyaratan

- Node.js dan npm untuk menjalankan `npx`.
- Akses Git ke repository publik ini.
- Coding agent yang didukung oleh Agent Skills CLI.
- Python 3 jika ingin menggunakan contrast checker dari skill Human.
- Dependency Python tambahan jika ingin menjalankan MCP server opsional.

Daftar agent yang didukung, persyaratan, dan opsi CLI dapat berubah. Periksa
[dokumentasi resmi Skills CLI](https://github.com/vercel-labs/skills) apabila
perintah berbeda dari contoh di bawah.

### 4.2. Melihat daftar skill tanpa menginstal

Jalankan:

```bash
npx skills add mdodeep/kurasi --list
```

Perintah ini menampilkan skill yang ditemukan dalam repository. Perintah ini
tidak menginstal skill.

### 4.3. Instalasi interaktif

Jalankan perintah berikut di terminal:

```bash
npx skills add mdodeep/kurasi
```

CLI akan meminta pilihan skill dan coding agent. Periksa pilihan sebelum
mengonfirmasi. CLI dapat memasang skill pada proyek saat ini atau pada lokasi
pengguna, bergantung pada opsi yang dipilih.

### 4.4. Menginstal semua skill

Untuk menginstal seluruh skill ke semua agent yang dideteksi atau didukung CLI
tanpa pemilihan interaktif:

```bash
npx skills add mdodeep/kurasi --all
```

Gunakan opsi ini jika ingin seluruh koleksi Kurasi tersedia untuk agent yang
digunakan. Jika hanya membutuhkan sebagian fungsi, instal skill yang relevan
saja.

### 4.5. Menginstal skill tertentu

Menginstal core dan spesialis UI:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi \
  --skill kurasi-ui \
  --skill kurasi-layoutmobile \
  --skill kurasi-human
```

Menginstal dokumentasi, komentar kode, dan QA saja:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi-docs-writer \
  --skill kurasi-code-comments \
  --skill kurasi-qa-auto-suite
```

Menginstal skill komentar kode saja:

```bash
npx skills add mdodeep/kurasi --skill kurasi-code-comments
```

Menginstal skill QA saja:

```bash
npx skills add mdodeep/kurasi --skill kurasi-qa-auto-suite
```

Menginstal skill engineering Laravel saja:

```bash
npx skills add mdodeep/kurasi --skill kurasi-laravel
```

Menginstal Laravel engineering bersama QA aplikasi:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi-laravel \
  --skill kurasi-qa-auto-suite
```

Opsi `--skill` dapat diulang untuk memilih beberapa skill. Gunakan nama yang
sama persis seperti pada katalog dan frontmatter setiap skill.

### 4.6. Menginstal untuk agent tertentu

Gunakan `--agent` dengan identifier yang didukung CLI. Contoh untuk Claude
Code:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi \
  --skill kurasi-ui \
  --agent claude-code
```

Untuk lebih dari satu agent, ulangi opsi `--agent` jika didukung oleh versi CLI
yang digunakan:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi \
  --agent claude-code \
  --agent cursor
```

Jika belum mengetahui identifier agent, hilangkan `--agent` dan gunakan menu
interaktif.

### 4.7. Instalasi global

Instalasi pada proyek umumnya lebih tepat untuk pekerjaan tim karena pilihan
skill dapat dikelola bersama proyek. Gunakan `--global` jika ingin skill
tersedia di beberapa proyek milik pengguna yang sama.

Menginstal semua skill secara global:

```bash
npx skills add mdodeep/kurasi --all --global
```

Menginstal skill tertentu secara global:

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi \
  --skill kurasi-code-comments \
  --global
```

### 4.8. Menyalin file, bukan menggunakan symlink

CLI dapat menawarkan metode instalasi symlink atau copy. Symlink menjaga satu
salinan utama sehingga pembaruan lebih mudah. Gunakan mode copy jika symlink
tidak tersedia atau tidak sesuai dengan lingkungan:

```bash
npx skills add mdodeep/kurasi --skill kurasi --copy
```

### 4.9. Menginstal versi release tertentu

Jika repository sudah memiliki Git tag, instal tag tersebut secara spesifik:

```bash
npx skills add mdodeep/kurasi@v1.0.0 --all
```

Ganti `v1.0.0` dengan tag yang benar-benar tersedia. Contoh ini tidak berarti
repository sudah menerbitkan release tersebut.

## 5. Memeriksa, memperbarui, dan menghapus skill

### 5.1. Melihat skill yang sudah terpasang

```bash
npx skills list
```

Gunakan perintah ini untuk memeriksa skill yang terpasang dan scope
instalasinya. Filter yang tersedia bergantung pada versi CLI. Periksa bantuan
CLI jika memerlukan filter tertentu.

### 5.2. Memeriksa pembaruan

```bash
npx skills check
```

Perintah ini memeriksa apakah skill yang terpasang memiliki pembaruan. Pemeriksaan
pembaruan tidak sama dengan menerapkan pembaruan.

### 5.3. Memperbarui skill

Pembaruan interaktif:

```bash
npx skills update
```

Memperbarui instalasi proyek:

```bash
npx skills update --project
```

Memperbarui instalasi global:

```bash
npx skills update --global
```

Memperbarui satu skill berdasarkan nama:

```bash
npx skills update kurasi-code-comments
```

### 5.4. Menghapus skill

Menghapus satu skill:

```bash
npx skills remove kurasi-code-comments
```

Untuk memilih skill yang akan dihapus secara interaktif:

```bash
npx skills remove
```

Jangan menggunakan opsi penghapusan seluruh skill sebelum memastikan scope dan
cakupan penghapusan sesuai kebutuhan.

### 5.5. Memulai sesi agent baru

Sebagian agent hanya memuat skill ketika sesi dimulai. Setelah instalasi atau
pembaruan, mulai sesi baru jika perubahan belum terlihat. Ikuti mekanisme reload
agent jika tersedia.

## 6. Tutorial dan alur kerja praktis

### Tutorial 1: Membangun antarmuka baru

1. Instal `kurasi` dan `kurasi-ui`.
2. Tambahkan `kurasi-layoutmobile` jika halaman harus menyesuaikan berbagai
   ukuran viewport.
3. Tambahkan `kurasi-human` jika pekerjaan mencakup form, kontrol, navigasi,
   focus, kontras, atau aksesibilitas.
4. Minta agent memeriksa aplikasi, framework, dependency, design token, dan
   komponen yang telah tersedia.
5. Berikan kebutuhan produk dan arah desain yang relevan.
6. Minta agent membangun halaman tanpa menambah komponen atau dependency yang
   tidak berkaitan.
7. Tetapkan state interaksi dan token motion bersama. Tambahkan hanya micro-interaction yang meningkatkan feedback, continuity, atau orientasi pengguna.
8. Minta laporan build, state interaksi penting, reduced-motion, responsivitas, dan aksesibilitas yang benar-benar diuji.

Contoh prompt:

```text
Gunakan kurasi dan kurasi-ui. Gunakan juga kurasi-layoutmobile dan
kurasi-human jika relevan. Periksa proyek sebelum mengubah file. Gunakan
kembali design token dan komponen yang sudah tersedia. Buat halaman yang
diminta, pastikan kontrol yang terlihat berfungsi, lalu laporkan pemeriksaan
yang benar-benar dijalankan. Jangan mengarang data produk atau hasil tes.
```

### Tutorial 2: Meninjau antarmuka yang sudah ada

1. Instal `kurasi`, `kurasi-ui`, dan spesialis responsif atau aksesibilitas yang
   relevan.
2. Tentukan halaman dan state yang termasuk dalam cakupan review.
3. Minta agent memeriksa branding, navigasi, hierarki, layout, spacing,
   penggunaan ulang komponen, typography, warna, badge, dan state interaksi.
4. Minta setiap temuan menyertakan lokasi, bukti, dampak pengguna, dan saran
   perbaikan.
5. Tinjau temuan sebelum mengizinkan perubahan besar.
6. Periksa kembali halaman yang terdampak setelah implementasi.

Contoh prompt:

```text
Audit antarmuka yang ada dengan kurasi dan kurasi-ui. Jangan mengubah desain
secara acak. Temukan branding ganda, label tanpa makna, komponen tidak
konsisten, spacing sembarangan, hierarki yang buruk, dekorasi yang tidak
perlu, dan kontrol yang tidak berfungsi. Sertakan path file dan lokasi hasil
render beserta screenshot jika tersedia. Pisahkan defect objektif dari
rekomendasi desain. Jangan edit file sebelum saya menyetujui temuan.
```

### Tutorial 3: Audit dan pengujian seluruh aplikasi

1. Instal `kurasi-qa-auto-suite`.
2. Periksa arsitektur, runtime, dependency, konfigurasi database, test existing,
   dan kondisi Git.
3. Pastikan environment pengujian terisolasi dari production.
4. Inventarisasi fitur dan buat feature coverage matrix.
5. Jika aplikasi memiliki UI, inventarisasi setiap screen, instance komponen
   yang dirender, elemen terlihat, kontrol interaktif, state, sumber style, dan
   script yang memengaruhi antarmuka.
6. Rencanakan unit test, integration test, API test, browser test, security
   test, database test, dan regression test sesuai stack serta risiko.
7. Implementasikan atau perbaiki tes yang memiliki assertion bermakna.
8. Jalankan suite dan simpan output aktual.
9. Perbarui status setiap fitur dan elemen berdasarkan bukti.
10. Laporkan PASS, FAIL, BLOCKED, NOT TESTED, dan N/A secara akurat.

Contoh prompt:

```text
Gunakan kurasi-qa-auto-suite untuk audit QA/QC menyeluruh. Periksa proyek
serta pastikan environment pengujian aman dan bukan production. Inventarisasi
fitur dan setiap screen serta instance elemen UI dalam cakupan. Uji interaksi
setiap kontrol, tinjau kualitas visual dan state responsif, telusuri style dan
script UI, lalu uji backend, API, database, authorization, dan integrasi.
Gunakan stack yang sudah ada. Jangan mengarang data, log, coverage, screenshot,
atau status PASS. Catat area yang terblokir dan belum diuji. Jalankan regresi
setelah perbaikan dan buat laporan berdasarkan bukti.
```

### Tutorial 4: Menulis atau memperbaiki dokumentasi teknis

1. Instal `kurasi-docs-writer`.
2. Temukan implementasi sumber dan dokumentasi yang sudah ada.
3. Baca panduan kontribusi dan style guide proyek jika tersedia.
4. Verifikasi perintah, konfigurasi, path, contoh, perilaku API, serta kebutuhan
   versi berdasarkan source saat ini.
5. Tulis dokumentasi sesuai bahasa dan struktur yang dituju.
6. Perbarui navigasi, indeks, dan tautan terkait jika dokumentasi menggunakan
   sistem navigasi.
7. Validasi Markdown, code fence, internal link, dan contoh.

Contoh prompt:

```text
Gunakan kurasi-docs-writer. Periksa implementasi dan konvensi yang tersedia
sebelum menyunting README. Buat tutorial yang jelas dengan prasyarat, langkah
tepat, hasil yang diharapkan, troubleshooting, dan perintah yang telah
diverifikasi. Jangan mengarang opsi atau menyatakan perintah sudah diuji jika
belum dijalankan.
```

### Tutorial 5: Meninjau komentar kode dan docblock

1. Instal `kurasi-code-comments`.
2. Identifikasi bahasa, sintaks komentar, konvensi docblock, dan kebutuhan
   tooling.
3. Periksa komentar dalam konteks implementasi dan pemanggilnya.
4. Kelompokkan komentar menjadi KEEP, UPDATE, REMOVE, ADD, PROTECT, atau REVIEW.
5. Pertahankan kontrak API publik, anotasi tipe, direktif tooling, generated
   marker, pemberitahuan legal, dan constraint yang bermakna.
6. Jangan memaksakan aturan satu baris pada docblock. Tambahkan informasi
   parameter, return, exception, side effect, keamanan, concurrency, dan
   lifecycle ketika kontrak membutuhkannya.
7. Periksa diff untuk memastikan kode executable tidak berubah.

Contoh prompt:

```text
Gunakan kurasi-code-comments untuk mengaudit file sumber yang dipilih.
Perbaiki komentar yang menyesatkan, berulang, kedaluwarsa, atau tidak jelas.
Pertahankan alasan teknis, docblock API publik, docstring, anotasi tipe,
direktif tooling, dan pemberitahuan legal yang berguna. Jangan mengubah kode
executable, import, signature, atau perilaku. Laporkan perubahan penting dan
verifikasi bahwa diff hanya mengubah komentar.
```

### Tutorial 6: Memperbaiki copy produk

1. Instal `kurasi-copywriting`.
2. Identifikasi audiens, konteks, bahasa, tone, dan tindakan yang perlu
   dilakukan pembaca.
3. Pertahankan istilah produk dan voice yang akurat.
4. Perbaiki klaim yang samar, pengulangan, dan kalimat pengisi.
5. Verifikasi angka, tanggal, testimoni, klaim fitur, dan referensi.
6. Pastikan label dan pesan konsisten di seluruh produk.

Contoh prompt:

```text
Gunakan kurasi-copywriting untuk memperbaiki copy yang saya berikan.
Pertahankan makna dan voice yang dituju. Buat bahasa lebih spesifik dan mudah
dipahami. Jangan mengarang fitur, angka, klaim, nama pelanggan, atau hasil.
```

### Tutorial 7: Menggabungkan skill tanpa tumpang tindih

Satu pekerjaan dapat menyentuh beberapa bidang. Contohnya, penambahan alur
registrasi anggota dapat memerlukan:

- `kurasi-ui` untuk layout form dan konsistensi komponen.
- `kurasi-human` untuk label, keyboard, validasi, dan aksesibilitas.
- `kurasi-layoutmobile` untuk perilaku form pada layar kecil.
- `kurasi-copywriting` untuk label field, hint, dan pesan kesalahan.
- `kurasi-qa-auto-suite` untuk menguji setiap field, validasi, otorisasi,
  penyimpanan, responsivitas, dan regresi.
- `kurasi-docs-writer` jika alur membutuhkan dokumentasi pengguna atau
  maintainer.

Jangan meminta setiap skill menulis ulang bagian yang sama. Tetapkan tanggung
jawab tiap skill, lalu gunakan QA untuk memverifikasi hasil integrasinya.

### Tutorial 8: Membangun atau memelihara aplikasi Laravel

1. Instal `kurasi-laravel`. Tambahkan `kurasi-qa-auto-suite` untuk pengujian
   aplikasi yang lebih luas.
2. Jika pekerjaan mengubah antarmuka, tambahkan `kurasi-ui`,
   `kurasi-layoutmobile`, `kurasi-human`, atau `kurasi-copywriting` sesuai
   kebutuhan.
3. Minta agent memeriksa `composer.json`, `composer.lock`, versi PHP dan
   Laravel, routes, models, migrations, policies, frontend stack, serta tests.
4. Jelaskan alur bisnis, aktor, permission, kepemilikan data, validasi, hasil
   yang diharapkan, kondisi gagal, dan side effect eksternal.
5. Untuk sistem kompleks, petakan domain bisnis, kepemilikan modul, role/permission, transisi workflow, kontrak antar-modul, integrasi, kebutuhan audit, dan pemulihan operasi. Gunakan modular monolith bila aplikasi merupakan satu produk yang terkoordinasi; setiap pemisahan service harus mempunyai alasan operasional.
6. Minta agent memulai dari komponen Laravel konvensional. Setiap penambahan Service, Action, Repository, DTO, package, atau module harus memiliki alasan teknis yang jelas.
7. Tinjau migration, batas otorisasi, dan perubahan dependency sebelum
   menjalankan operasi yang berisiko atau sulit dibatalkan.
8. Minta test untuk alur sukses, input tidak valid, akses ditolak, integritas
   data, dan edge case penting. Jalankan test di environment terisolasi.
9. Minta daftar perintah dan hasil aktual, final diff, catatan deployment, serta
   keterbatasan yang belum dapat diverifikasi.

Contoh prompt:

```text
Gunakan kurasi-laravel untuk pekerjaan Laravel ini. Periksa versi Laravel dan
PHP, dependency Composer, struktur proyek, routes, models, migrations, policies,
frontend stack, dan tests sebelum mengubah file. Ikuti konvensi proyek dan
kemampuan native Laravel. Implementasikan alur yang diminta dengan validasi,
otorisasi, integritas data, dan error handling yang jelas. Jangan menambahkan
repository, service, DTO, package, atau layer arsitektur kecuali kebutuhan nyata
membenarkannya. Untuk domain besar, definisikan ownership, batas tenant, invariant workflow, aturan transaksi/idempotency, dan recovery operation sebelum implementasi. Tambahkan test bermakna, jalankan pemeriksaan di environment
non-production yang aman, dan laporkan bukti serta keterbatasan secara akurat.
Jika task mengubah UI, gunakan spesialis Kurasi UI yang relevan.
```

#### Panduan tambahan untuk sistem Laravel yang kompleks

Untuk sistem informasi manajemen berskala besar, sistem informasi keuangan, atau aplikasi dengan banyak domain, jangan mulai dengan membuat pohon direktori yang besar atau memasang semua pola arsitektur yang dikenal. Petakan terlebih dahulu domain bisnis, kepemilikan data, workflow, role dan cakupan organisasi, integrasi, kebutuhan audit, volume laporan, serta batasan operasional. Gunakan modular monolith ketika aplikasi merupakan satu produk terpadu dan tidak ada kebutuhan nyata untuk deployment mandiri. Tetapkan batas modul dan kontrak lintas modul, lalu tambahkan queue, idempotency, reconciliation, catatan keuangan immutable, atau infrastruktur terpisah hanya ketika aturan bisnis memang membutuhkannya. Catat persyaratan yang belum diketahui, jangan mengarangnya.

Untuk workflow keuangan, tetapkan mata uang, presisi, pembulatan, siklus transaksi, reversal/refund, rekonsiliasi, pemisahan persetujuan, dan pencegahan duplikasi sebelum merancang tabel atau UI. Jangan menggunakan binary floating-point untuk nilai uang. Aplikasi pencatatan pembayaran tidak otomatis membutuhkan general ledger double-entry penuh; implementasikan kewajiban akuntansi yang benar-benar diperlukan produk.

### Tutorial 9: Merancang dan menguji sistem micro-interaction

1. Instal `kurasi`, `kurasi-ui`, dan `kurasi-human`. Tambahkan `kurasi-layoutmobile` jika pekerjaan mencakup touch atau responsivitas, serta `kurasi-qa-auto-suite` untuk pengujian.
2. Periksa component library, design token, frontend framework, dan dependency motion yang sudah tersedia. Jangan memasang library animasi baru sebelum memeriksa stack proyek.
3. Inventarisasi kontrol dan state dinamis yang bermakna. Untuk setiap kontrol, tentukan trigger, acknowledgement awal, transition, outcome aktual, error/recovery behavior, dan accessible equivalent.
4. Tetapkan token durasi/easing bersama dan gunakan secara konsisten pada komponen sejenis. Gunakan motion hanya jika meningkatkan feedback, orientasi, atau continuity.
5. Implementasikan state hover, focus-visible, pressed, selected, expanded, pending, sukses, error, dan disabled sesuai kebutuhan. Jangan membuat state palsu.
6. Verifikasi hasil setiap aksi penting. Tombol copy harus benar-benar menyalin, menu harus bisa dibuka dan ditutup, dan request pending tidak boleh menampilkan status sukses sebelum selesai.
7. Uji touch, keyboard, `prefers-reduced-motion`, cleanup komponen, dan responsivitas. Simpan bukti hasil render untuk state penting.

Contoh prompt:

```text
Gunakan Kurasi serta skill UI, Human, Layout Mobile, Copywriting, dan QA yang
relevan. Rancang sistem micro-interaction yang koheren. Periksa stack yang ada,
tetapkan motion token bersama, implementasikan feedback dan transisi yang
memiliki tujuan, samakan visual/application/accessible state, dan gunakan pesan
pending/sukses/error/recovery yang sesuai kondisi sebenarnya. Uji kontrol penting
melalui pointer, keyboard, dan touch jika relevan. Periksa reduced motion dan
laporkan bukti browser/test yang benar-benar diperoleh. Jangan menganimasikan
semua elemen atau menambah dependency untuk transisi sederhana.
```

### Tutorial 10: menyempurnakan UI melampaui tampilan default framework

Gunakan `kurasi`, `kurasi-ui`, serta skill responsive dan accessibility yang relevan. Minta agent memeriksa halaman hasil render, menemukan grid card berulang dan label tanpa makna, menetapkan komposisi spesifik produk, mengustomisasi typography dan anatomi komponen, menerapkan state motion yang diperlukan, lalu mengambil screenshot setelah visual refinement pass terpisah. Minta laporan yang membedakan perubahan struktural dari perubahan kosmetik. Untuk dashboard admin, baca `skills/kurasi-ui/references/dashboard-and-enterprise-application-design.md`; untuk landing page, baca `skills/kurasi-ui/references/landing-page-and-marketing-site-design.md`; untuk card, form, tabel, navigasi, dan elemen lain, baca `skills/kurasi-ui/references/context-designed-component-craft.md`. Wajibkan scorecard dan bukti hasil render sesuai tipe halaman. Referensi visual adalah benchmark craft, bukan template untuk disalin.

## 7. Sumber daya repository

Repository menyediakan sumber daya pendukung yang tidak otomatis menjadi skill
tersendiri kecuali memiliki `SKILL.md`.

### `skills/kurasi-ui/references/micro-interactions.md`

Referensi bersama yang netral framework untuk kontrak interaksi, feedback komponen, token timing/easing, state asynchronous, recovery behavior, reduced motion, input responsif, contoh implementasi, dan pengujian. File ini menjadi panduan rinci untuk aturan core R-44.

### `skills/kurasi-ui/references/visual-craft-and-component-design.md`

Standar bersama untuk komposisi custom, craft komponen, anti-boxification, visual refinement, dan visual quality scorecard.

### `skills/kurasi-ui/references/dashboard-and-enterprise-application-design.md`

Referensi desain wajib untuk dashboard, admin panel, ERP/SIM, dan portal multi-modul yang substansial. Isinya mencakup hierarki application shell, komposisi halaman, kepadatan data, anatomi modul yang berbeda, empty state yang jujur, perilaku responsive, scorecard dashboard hasil render, dan rejection test untuk layout admin generik.


### `skills/kurasi-ui/references/landing-page-and-marketing-site-design.md`

Standar wajib untuk landing page publik, website produk, campaign, dan website layanan. Mengatur positioning, art direction hero, narasi pengunjung, proof yang valid, media, alur konversi, responsive art direction, scorecard hasil render, dan penolakan layout marketing yang generik.

### `skills/kurasi-ui/references/context-designed-component-craft.md`

Standar wajib tingkat komponen untuk card, form, tabel, button, navigasi, filter, chart, dialog, upload, dan elemen UI lainnya. Mewajibkan anatomi sesuai fungsi, hierarki konten, varian yang bermakna, state interaksi lengkap, perilaku responsif, dan bukti hasil render. Menolak pola komponen generik yang diulang tanpa konteks.

### `skills/kurasi-laravel/references/laravel-tailwind-frontend.md`

Preferensi Tailwind-first untuk frontend Laravel baru, termasuk pemeriksaan kompatibilitas stack, verifikasi versi terbaru, setup Laravel/Vite, pilihan komponen frontend, dan quality gate UI. Stack proyek yang sudah ada tidak dimigrasikan secara diam-diam.

### `RELEASE_DRAFT.md`

Draft publikasi terkini yang memuat summary pembaruan, description GitHub About, release title, dan release notes berbasis perubahan aktual. Perbarui file ini setiap kali repository berubah dan jaga agar isinya sesuai dengan changelog.

### `design.md`

Panduan desain website yang bersifat umum. Isinya mencakup arah visual,
komposisi, struktur halaman, gambar, video, typography, warna, spacing,
surface, interaksi, responsivitas, aksesibilitas, dan performa. File ini tidak
menetapkan satu brand preset. Brand guide dan design token proyek sasaran tetap
menjadi acuan utama.

### `test-prompt.md`

Prompt pengujian berbahasa Inggris untuk meminta coding agent membangun landing
page Kurasi. Prompt ini menguji core dan skill spesialis yang relevan serta
memuat kriteria penerimaan untuk kontrol fungsional, responsivitas,
aksesibilitas, akurasi konten, dan kualitas implementasi. Prompt ini juga
memiliki protokol aset percakapan: agent wajib memeriksa lampiran beserta
instruksinya, membuat asset manifest, menggunakan file pada lokasi yang
ditentukan pengguna, lalu memverifikasi rendering gambar/video, crop responsif,
fallback, dan perilaku reduced motion. Contohnya, pengguna dapat melampirkan
`vid.mp4` dan meminta agent menggunakannya sebagai latar hero fullscreen.

### `scenario-test.md`

Rencana pengujian Kurasi dalam Bahasa Indonesia. File ini menjelaskan eksperimen
terkontrol dengan dan tanpa skills serta `design.md`, dilanjutkan dengan
pengujian tiap skill, kriteria evaluasi, pencatatan bukti, dan laporan
perbandingan. Gunakan file ini untuk membandingkan hasil dalam kondisi yang
konsisten, bukan menilai satu hasil generasi secara terpisah.

### `build-kurasi-landing.md`

Prompt terperinci untuk membangun kumpulan eksperimen landing page Kurasi.
Setiap kategori skill ditempatkan pada folder `before/` dan `after/` tersendiri,
dengan halaman perbandingan, manifest, screenshot, dan laporan. Prompt ini
memuat pemeriksaan aset media, aturan penggunaan `bg.mp4`/`bg.jpg` pada hero,
aset screenshot before/after, inventaris komponen, interaksi, serta standar
visual craft. Varian `after` wajib memperlihatkan peningkatan pada aspek yang
memang ditangani skill. Skill non-visual dinilai melalui artefak yang benar-benar
diperbaikinya, bukan melalui perubahan visual yang tidak relevan.

### Template QA


QA Auto Suite menyediakan template yang dapat digunakan kembali:

- Feature coverage matrix.
- Laporan QA/QC.
- Inventaris screen dan elemen UI.
- Matriks interaksi UI.
- Audit visual dan UX.
- Inventaris style dan script UI.
- Contoh inventaris DOM dan computed style dengan Playwright.

Template membantu menyusun bukti. Template tidak menggantikan eksekusi tes,
pemeriksaan hasil render, review screenshot, atau verifikasi perilaku melalui
assertion yang benar.

### Contrast checker dari skill Human

Skill Human menyertakan utilitas Python untuk memeriksa kontras antara dua
warna solid sRGB hexadecimal:

```bash
python3 skills/kurasi-human/contrast-check.py "#FFFFFF" "#777777"
python3 skills/kurasi-human/contrast-check.py "#FFFFFF" "#666666" --size both --json
python3 skills/kurasi-human/contrast-check.py --selftest
```

Checker mengevaluasi nilai warna yang diberikan. Checker tidak memeriksa CSS
hasil render, alpha compositing, gradient, gambar, overlay, focus indicator,
atau seluruh halaman. Pasangan warna yang lolos bukan bukti bahwa website telah
memenuhi WCAG. Gunakan skill Human untuk audit aksesibilitas menyeluruh. MCP
server opsional memerlukan dependency pada
`skills/kurasi-human/requirements-mcp.txt`.

## 8. Struktur repository

```text
kurasi/
├── .gitignore
├── README.md
├── CHANGELOG.md
├── LICENSE
├── THIRD_PARTY_NOTICES.md
├── CONTRIBUTING.md
├── GITHUB_METADATA.md
├── RELEASE_DRAFT.md
├── DESCRIPTION.txt
├── design.md
├── test-prompt.md
├── build-kurasi-landing.md
├── scenario-test.md
└── skills/
    ├── kurasi/
    │   ├── SKILL.md
    │   └── references/
    │       ├── design-diagnostics.md
    │       └── rules.md
    ├── kurasi-code-comments/
    │   ├── README.md
    │   └── SKILL.md
    ├── kurasi-copywriting/
    │   └── SKILL.md
    ├── kurasi-docs-writer/
    │   ├── SKILL.md
    │   └── references/
    │       └── style-guide.md
    ├── kurasi-human/
    │   ├── contrast-check.py
    │   ├── contrast_core.py
    │   ├── LICENSE-accessibility-reference
    │   ├── mcp_server.py
    │   ├── README.md
    │   ├── requirements-mcp.txt
    │   ├── SKILL.md
    │   └── references/
    │       ├── A11Y-PATTERNS.md
    │       └── WCAG.md
    ├── kurasi-laravel/
    │   ├── SKILL.md
    │   └── references/
    │       ├── application-architecture.md
    │       ├── data-and-services.md
    │       ├── laravel-tailwind-frontend.md
    │       └── testing-and-delivery.md
    ├── kurasi-layoutmobile/
    │   ├── SKILL.md
    │   └── references/
    │       └── responsive-patterns.md
    ├── kurasi-qa-auto-suite/
    │   ├── SKILL.md
    │   └── references/
    │       ├── feature-coverage-matrix-template.md
    │       ├── qa-report-template.md
    │       ├── scope-and-strategy.md
    │       ├── test-execution.md
    │       ├── ui-audit.md
    │       ├── ui-dom-audit-playwright-example.md
    │       ├── ui-element-inventory-template.md
    │       ├── ui-interaction-matrix-template.md
    │       ├── ui-style-script-inventory-template.md
    │       └── ui-visual-audit-template.md
    └── kurasi-ui/
        ├── SKILL.md
        └── references/
            ├── component-catalog.md
            ├── context-designed-component-craft.md
            ├── dashboard-and-enterprise-application-design.md
            ├── implementation-checks.md
            ├── landing-page-and-marketing-site-design.md
            ├── micro-interactions.md
            ├── tailwind-and-libraries.md
            ├── visual-craft-and-component-design.md
            └── visual-direction.md
```

Simpan referensi setiap skill bersama berkas utamanya. Buka panduan yang sesuai dengan tugas yang sedang dikerjakan.

## 9. Author, pemeliharaan, dan kontribusi

Kurasi ditulis dan dipelihara oleh **mdodeep**. Metadata setiap skill mencatat
`mdodeep` sebagai author.

Untuk mengusulkan perubahan:

1. Baca `CONTRIBUTING.md`.
2. Tentukan skill yang bertanggung jawab atas perilaku yang akan diubah.
3. Jelaskan masalah konkret dan perbaikan yang diharapkan.
4. Jaga perubahan tetap sesuai tanggung jawab skill.
5. Hindari aturan duplikat yang sudah tersedia di core atau spesialis lain.
6. Periksa frontmatter, tautan Markdown, path file, contoh, script, dan petunjuk
   instalasi yang terdampak.
7. Laporkan pemeriksaan yang dijalankan dan tandai pemeriksaan yang belum dapat
   diverifikasi.

Untuk membuat skill baru, gunakan nama folder unik dengan huruf kecil dan
pemisah tanda hubung di dalam `skills/`. Simpan instruksi pada `SKILL.md` dan
gunakan nama yang sama pada frontmatter `name`. Tambahkan `metadata.author:
mdodeep`, deskripsi singkat, dan field lisensi. Tambahkan file pendukung hanya
jika dibutuhkan. Perbarui kedua bagian bahasa pada README, metadata repository,
dan panduan kontribusi ketika katalog atau struktur berubah.

## 10. Lisensi dan pemberitahuan

Kurasi menggunakan MIT License. Baca [`LICENSE`](LICENSE) sebelum
mendistribusikan atau memodifikasi repository. Sebagian materi yang diwarisi
memiliki kewajiban pemberitahuan tambahan. Pemberitahuan tersebut dicatat pada
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). Pertahankan seluruh
pemberitahuan yang berlaku ketika mendistribusikan salinan.

**Author dan maintainer proyek:** `mdodeep`. Pemberitahuan legal mencatat
pemegang hak cipta untuk materi yang memiliki lisensi terpisah. Pemberitahuan
tersebut tidak mengubah identitas maintainer proyek dan tidak menyiratkan
endorsement.

## 11. Troubleshooting

### CLI tidak menemukan skill

- Pastikan repository bersifat public atau autentikasi GitHub telah dikonfigurasi
  jika repository private.
- Pastikan setiap skill berada di `skills/<nama-skill>/SKILL.md`.
- Pastikan nilai `name` pada frontmatter sesuai nama skill yang dimaksud.
- Jalankan `npx skills add mdodeep/kurasi --list` dan periksa nama yang ditemukan.
- Periksa dokumentasi CLI terbaru jika perilaku discovery repository berubah.

### Skill sudah terpasang tetapi tidak digunakan agent

- Pastikan skill terpasang untuk agent yang sedang digunakan.
- Jalankan `npx skills list` dan periksa scope project/global.
- Mulai sesi agent baru jika skill hanya dimuat saat sesi dimulai.
- Sebut nama skill secara eksplisit dalam prompt jika diperlukan.

### Perintah update tidak mengubah skill

- Jalankan `npx skills check` untuk melihat apakah tersedia pembaruan.
- Pastikan scope instalasi skill, apakah project atau global.
- Gunakan `npx skills update --project` atau `npx skills update --global`
  sesuai scope yang dimaksud.
- Jika menggunakan Git tag, pastikan tag yang dipilih memang tersedia.

### Perintah atau contoh berbeda dari lingkungan Anda

Contoh perintah dan framework bersifat ilustratif kecuali secara eksplisit
dinyatakan telah dijalankan pada proyek sasaran. Periksa runtime, package
manager, versi framework, lockfile, dan tooling aktual sebelum menggunakannya.
Jangan menyalin perintah yang mengubah atau menghapus data tanpa memeriksa
dampaknya terlebih dahulu.

## 12. Dukungan dan pelaporan masalah

Gunakan GitHub Issues repository untuk melaporkan bug atau mengusulkan
perbaikan. Sertakan nama skill, file atau bagian yang terkait, agent dan versi,
prompt yang digunakan, perilaku yang diharapkan, perilaku aktual, dan contoh
minimal yang dapat direproduksi.
Hapus token akses, password, data pelanggan privat, dan source code rahasia
sebelum membuat issue. Jangan mempublikasikan kredensial production atau log
privat.

## Tautan proyek

- Repository: <https://github.com/mdodeep/kurasi>
- Author dan maintainer: <https://github.com/mdodeep>
- Agent Skills CLI: <https://github.com/vercel-labs/skills>
- Referensi perintah CLI: <https://github.com/vercel-labs/skills/blob/main/docs/commands.md>
- Panduan kontribusi: [`CONTRIBUTING.md`](CONTRIBUTING.md)
- Lisensi: [`LICENSE`](LICENSE)
- Pemberitahuan pihak ketiga: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)
