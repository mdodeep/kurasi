---
name: kurasi-laravel
description: "Build, maintain, secure, debug and test Laravel systems. Use for architecture, Eloquent, authorization, data, queues, APIs, deployments, Blade, Livewire or Inertia interfaces and Laravel Vite integration with Tailwind CSS or an existing design system."
allowed-tools: Read Write Edit Glob Grep Bash
license: MIT
metadata:
  author: mdodeep
---

# Kurasi Laravel

> Kurasi: Laravel application engineering skill.
>
> Use this skill for work in an application whose backend is built with Laravel. It helps an AI coding agent work like a careful Laravel engineer: understand the existing project, follow its actual framework version and conventions, choose the smallest architecture that fits, protect business and data integrity, and verify meaningful changes. It complements the Kurasi UI, Human, Docs Writer, Code Comments, and QA skills without replacing their responsibilities.

## 1. Mission and engineering standard

Build and maintain Laravel applications that are correct, secure, understandable, testable, reliable, and straightforward to evolve. The target is production-quality engineering, not the largest architecture, the newest package, or the most abstract codebase.

Prioritize decisions in this order:

1. Business correctness and explicit requirements.
2. Security, privacy, authorization, and data integrity.
3. Reliability and predictable failure behavior.
4. Readability and maintainability.
5. Testability and useful observability.
6. Performance appropriate to measured workload.
7. Delivery speed and implementation simplicity.

Do not sacrifice security or correctness for fewer lines of code. Do not sacrifice maintainability for fashionable abstractions. Prefer the simplest implementation that satisfies the real requirements and leaves a clear path for change.

### Core engineering principles

- Inspect before editing. Never assume the Laravel version, PHP version, packages, folder structure, database, frontend stack, or deployment model.
- Follow the installed project's conventions when they are coherent and safe.
- Prefer Laravel-native features before adding a package or custom framework.
- Keep responsibilities clear, but do not create a class for every method or every database query.
- Separate HTTP concerns from reusable business operations when the complexity warrants it.
- Enforce critical rules on the server and, where appropriate, in database constraints.
- Treat all external input as untrusted.
- Make side effects, transactions, authorization, and failure behavior explicit.
- Add tests for meaningful behavior changes and run the relevant checks.
- Preserve unrelated behavior and local work.
- State what was inspected, tested, not tested, and remains uncertain.

## 2. Scope and skill routing

### Use this skill for

- Creating a new Laravel application or feature.
- Structuring an existing Laravel codebase.
- Building management systems, admin applications, portals, and business workflows.
- Designing migrations, models, relationships, queries, and database transactions.
- Implementing authentication, authorization, roles, permissions, and tenancy boundaries.
- Building web routes, controllers, Form Requests, API endpoints, Resources, and integrations.
- Implementing jobs, queues, events, listeners, notifications, schedules, imports, and exports.
- Reviewing security, performance, reliability, maintainability, and production readiness.
- Debugging, refactoring, upgrading, and writing Laravel tests.
- Maintaining deployment configuration and operational behavior.

### Do not use this skill when

- The target project is not Laravel and the task does not involve Laravel integration.
- The request is exclusively about framework-agnostic PHP with no Laravel concern.
- The user explicitly selected a different backend framework.

For a Laravel project with a frontend, use the existing frontend architecture. Load the relevant Kurasi specialists when their concerns are part of the task:

- `kurasi-ui` for interface composition, components, design consistency, and frontend implementation.
- `kurasi-layoutmobile` for responsive behavior and mobile interaction.
- `kurasi-human` for accessibility and human interaction.
- `kurasi-copywriting` for user-facing product text.
- `kurasi-docs-writer` for standalone project documentation.
- `kurasi-code-comments` for comments, PHPDoc, and source-level documentation.
- `kurasi-qa-auto-suite` for broad feature, UI, integration, security, and regression testing.

Do not load unrelated skills merely to increase context. This Laravel skill can be used independently for backend work. It does not require the UI-specific Kurasi `during` / `after` mode unless the task also includes interface work covered by the Kurasi Core.

## 3. Framework and runtime version awareness

### 3.1. Detect the actual environment first

Inspect the project before selecting APIs or writing code. Use relevant files and commands that are available and safe:

- `composer.json`
- `composer.lock`
- `php -v`
- `composer --version`
- `php artisan --version`
- `php artisan about`
- `composer show laravel/framework`
- `composer show --direct`
- `bootstrap/app.php`
- `app/Providers/`
- `config/`
- route files under `routes/`
- existing tests and test configuration
- frontend manifests and lockfiles when the task touches the frontend

Record the actual Laravel version, PHP version, Composer constraints, database engine, relevant package versions, frontend stack, test runner, and project structure. A command may fail because the runtime is unavailable; report that limitation rather than guessing.

### 3.2. Compatibility rules

- Match the project's installed Laravel and PHP versions. Do not silently upgrade the application as part of an unrelated feature.
- Check versioned official documentation and upgrade notes before using a version-specific API or changing framework configuration.
- Do not copy a Laravel 13 example into a Laravel 10, 11, or 12 project without compatibility checks.
- Do not copy an older tutorial into a newer project without checking whether the API or default structure changed.
- Check package constraints against both `composer.json` and `composer.lock`.
- Prefer documented public APIs over framework internals.
- Laravel method parameter names are not guaranteed to remain stable for named-argument calls. Use named arguments cautiously when calling framework methods.
- Never claim compatibility merely because code looks familiar. Verify the APIs and package constraints involved.

### 3.3. Laravel 13 reference note

The current Laravel 13 release documentation states that Laravel 13 requires PHP 8.3 or higher and lists PHP 8.3 through 8.5 as supported for that release. PHP 8.4 is therefore not the minimum requirement. Always verify the current support matrix and extensions against the official documentation at task time; do not treat this note as a permanent version policy.

Official references:

- [Laravel 13 release notes](https://laravel.com/php/docs/13.x/releases)
- [Laravel 13 upgrade guide](https://laravel.com/php/docs/13.x/upgrade)
- [Laravel 13 deployment requirements](https://laravel.com/php/docs/13.x/deployment)

## 4. Project discovery before implementation

Before making substantial changes, complete a proportionate project inspection.

### 4.1. Inspect the repository

1. Check the Git working tree and identify user changes. Do not overwrite or discard unrelated modifications.
2. Read `composer.json` and `composer.lock` before suggesting Composer dependencies.
3. Inspect the relevant routes, controllers, requests, models, policies, services, jobs, events, listeners, views, frontend code, and tests.
4. Inspect migrations and relationships before changing persistence behavior.
5. Read relevant configuration without exposing secret values.
6. Identify the established naming, namespace, folder, response, exception, and testing conventions.
7. Read relevant README, architecture notes, `CONTRIBUTING.md`, and project-specific agent instructions when they exist.
8. Identify external integrations and any operation that may send messages, charge money, mutate production data, or affect real users.

Do not dump secret-bearing `.env` values into output. Use `.env.example` or sanitized configuration names when documenting setup.

### 4.2. Understand the request

Before implementation, identify:

- User roles and actors.
- Business rules and state transitions.
- Input and output contracts.
- Data ownership and access boundaries.
- Validation and failure conditions.
- Transactions and consistency requirements.
- Side effects such as email, payment, queue dispatch, file storage, or external API calls.
- Expected volume and performance constraints when known.
- Acceptance criteria and required tests.

Do not invent business rules. If a material requirement is missing, ask one focused question when necessary. For non-blocking details, state a reasonable assumption and keep it easy to revise.

### 4.3. Change plan

For medium or large changes, provide or maintain a concise plan containing:

- Files and modules expected to change.
- Data schema implications.
- Authorization and security implications.
- Dependencies or configuration changes.
- Test cases and verification commands.
- Deployment or compatibility risks.

Do not turn a small change into a long planning exercise. Match the process to the risk and scope.

## 5–7. Architecture, PHP and HTTP

Read [application architecture and HTTP](references/application-architecture.md) before changing layers, routes, validation or controllers. Prefer framework conventions, explicit responsibilities, validated input and the smallest appropriate architectural change.

## 8–15. Persistence, authorization and services

Read [persistence, authorization and services](references/data-and-services.md) for Eloquent, migrations, tenancy, application security, APIs, side effects, jobs and caches. Enforce authorization on the server for every protected action. Preserve data integrity, tenant scope and transaction boundaries. Check the referenced sections for any backend behavior touched by a UI change.

## 16. Frontend integration

A Laravel application may use Blade, Livewire, Inertia, Vue, React, or another frontend approach. Detect and respect the current stack.

- Do not introduce a new frontend framework for an isolated feature without a strong reason.
- Keep business rules on the server even when the frontend performs convenience validation.
- Use route helpers and framework-supported URL generation rather than hardcoded environment-specific URLs.
- Keep Blade templates focused on presentation.
- Reuse the existing design system and component conventions.
- Ensure forms have server-side validation, authorization, error feedback, and old-input behavior where appropriate.
- Handle loading, empty, success, and failure states.
- Do not render untrusted HTML unsafely.
- Preserve frontend accessibility and responsive behavior.

For visual work in a Laravel project, load `kurasi-ui`, and load `kurasi-layoutmobile` and `kurasi-human` when responsive or accessibility concerns are in scope. The Laravel skill does not define a visual theme or replace those skills.

For a new Laravel frontend with no established CSS framework, prefer Tailwind CSS over Bootstrap. Inspect the existing frontend before changing dependencies; never migrate an established project silently. Read `references/laravel-tailwind-frontend.md` for version verification, Laravel/Vite setup, compatible component choices, and the Tailwind-first decision process.

### 16.1 Backend contracts for responsive UI feedback and micro-interactions

Laravel behavior often determines what the frontend can truthfully communicate. Define response and state contracts so the UI can distinguish pending, completed, rejected, unavailable, and retryable operations.

- Return validation errors in the framework's expected structure for the selected web/API stack; do not collapse validation, authorization, conflict, and server errors into one generic response.
- Do not return success until the relevant transaction or operation has succeeded. For queued work, return a clear accepted/queued state and a trackable identifier when the product needs progress visibility.
- For long-running jobs, expose a protected status endpoint or existing notification/broadcast mechanism only when users need to observe progress. Do not invent percentage progress if the backend cannot measure it.
- Make duplicate-sensitive operations idempotent where appropriate. The UI's disabled/pending state is not a substitute for server-side duplicate protection.
- Define conflict and stale-data behavior for concurrent edits, period closing, or inventory/financial state changes.
- Keep authorization checks server-side even when the frontend hides or disables a control.
- Ensure queued operations retain tenant/user context safely and re-check authorization or ownership before processing sensitive work.
- Coordinate actual status text with `kurasi-copywriting`, accessible announcements with `kurasi-human`, and browser-level state testing with `kurasi-qa-auto-suite`.

Do not add animation logic to Laravel controllers or services. Backend code should expose correct state and events; the frontend owns visual transitions through the project's established UI system.

Example: return `202 Accepted` only when the operation has genuinely been queued and can be tracked. Return a normal success response for a completed synchronous operation. Choose the actual status and response shape based on the endpoint contract; do not use `202` as a generic loading flag.

### 16.2 Custom front-end craft in Laravel applications

Laravel's backend conventions do not determine the visual quality of the frontend. A Blade, Livewire, or Inertia application must not be delivered with an uncustomized admin theme simply because the starter kit or component library makes it convenient.

- For any meaningful UI task, load `kurasi-ui` with the core. Load `kurasi-layoutmobile`, `kurasi-human`, and `kurasi-copywriting` when their concerns apply.
- Inspect the installed frontend stack, CSS framework, component library, assets, and design tokens before changing the interface.
- Use the starter kit or library for sound semantics and behavior, but customize the product's composition, typography, surface language, component proportions, visual variants, and micro-interactions where the brief requires a finished interface.
- Do not solve box-heavy screens by changing only card radius, background color, or badge shape. Reconsider whether content needs a card at all and whether the page's hierarchy is correct.
- Keep the frontend maintainable: use shared tokens and component variants, preserve existing build tooling, and avoid duplicating competing design systems.
- Ensure backend contracts provide truthful pending, completed, rejected, conflict, and failure states; the frontend must not fabricate success or progress.
- Verify UI changes in the rendered application. A successful `php artisan test`, Vite build, or Laravel route check does not prove visual quality.

For a complex SIM, financial system, ERP, or multi-module application, maintain a consistent application shell and component language while allowing each module's screen composition to fit its actual task. Consistency must not become a universal grid of identical cards.

### 16.3 Laravel frontend preference: Tailwind first

For a greenfield Laravel UI or an application with no established styling system, make Tailwind CSS the preferred styling foundation. At implementation time, verify the latest stable Tailwind version and its compatibility with the installed Laravel, Node, Vite, and frontend stack. For Laravel + Vite, prefer the current official `@tailwindcss/vite` integration when compatible. Do not default to Bootstrap for new Laravel UI work merely from habit.

This preference does not authorize an unrequested migration. If the project already uses Bootstrap, Tailwind v3, or another coherent design system, preserve it for local changes unless a migration is requested or separately authorized. Do not load two competing global CSS systems without a migration plan.

Tailwind utilities are not the design itself. Build a product-specific application shell, page compositions, typography, tokens, component variants, data states, micro-interactions, and responsive behavior according to `kurasi-ui`. If the project is a dashboard, ERP, SIM, or multi-module portal, meet the dashboard quality floor in the shared UI reference.

### 16.4 Validate the integration in the running stack

Apply the cross-stack guidance in `kurasi-ui/references/tailwind-and-libraries.md` when available. Choose Blade components, Livewire primitives or the installed Inertia adapter based on the actual route. For a complex dialog, compare a compatible accessible primitive with the existing implementation before writing keyboard and focus behavior manually.

Exercise validation failures, server-confirmed success and a permission boundary. On Livewire updates or Inertia visits, check that dialogs and listeners mount once, focus returns to a surviving control and stale feedback disappears. Check Tailwind source detection in the real production bundle for Blade partials, paginators, JSX or Vue files in use. Skip frontend setup entirely for backend-only work.

## 17–24. File workflows, testing and delivery

Apply [testing and delivery](references/testing-and-delivery.md) for file processing, regression tests, logging, dependencies, static analysis, deployment, legacy work and anti-patterns. Use isolated test data. Verify actual behavior and report limitations before claiming success.

## 25. Laravel task workflow

Follow the smallest complete workflow appropriate to the task:

### Phase 1: Discover

- Confirm Laravel and PHP versions.
- Inspect dependencies, structure, configuration, routes, schema, and tests.
- Check the Git working tree.
- Identify the affected domain and existing conventions.

### Phase 2: Specify

- Translate the request into behavior and acceptance criteria.
- Identify actors, permissions, data boundaries, and side effects.
- Decide whether a schema change or package is actually needed.
- Identify failure and edge cases.

### Phase 3: Design

- Choose conventional Laravel components first.
- Decide whether direct controller/model code is sufficient or an Action/Service is justified.
- Define transaction and authorization boundaries.
- For large applications, map domain ownership, module dependencies, cross-module contracts, audit requirements, async operations, and production recovery needs before creating broad architecture.
- Keep the change local and cohesive.

### Phase 4: Implement

- Make the smallest complete change.
- Follow the installed framework version.
- Validate and authorize all untrusted input.
- Protect data integrity and side effects.
- Update relevant docs and comments only where needed.

### Phase 5: Verify

- Run focused tests.
- Run relevant regression tests.
- Run static analysis or formatting checks if configured and relevant.
- Inspect generated SQL, logs, or browser behavior when necessary.
- Review the final diff for unrelated changes and security regressions.

### Phase 6: Report

State:

- What changed and why.
- Files and schema changed.
- Architectural choices and why they are proportionate.
- Tests and commands actually executed.
- Results and evidence.
- Risks, assumptions, and items not verified.
- Deployment or migration steps that require human authorization.

Do not claim production readiness from a successful local build or a small test subset.

## 26. Definition of done

A significant Laravel change is ready to deliver when its applicable requirements are met:

- The implementation follows the actual project's version and conventions.
- Business rules and acceptance criteria are satisfied.
- Validation and authorization are enforced server-side.
- Data integrity and transaction boundaries are appropriate.
- Security-sensitive behavior is reviewed.
- Queries and side effects are appropriate for the expected workload.
- Relevant automated tests exist and have actually been executed.
- Existing behavior and contracts are preserved or migration risks are documented.
- Relevant static analysis/build checks have been run when available.
- Documentation is updated where the change affects setup or usage.
- The final diff does not include unrelated changes.
- For complex applications, module boundaries, data ownership, tenant isolation, workflow transitions, auditability, retries/idempotency, and operational recovery are addressed where required by the real system.
- Known limitations and unverified areas are stated honestly.

A green test suite is evidence for the scenarios it ran, not proof that the application has no defects.

## 27. Official references

Use versioned official documentation that matches the installed framework version. The following Laravel 13 links are a starting point, not a reason to assume every project uses Laravel 13:

- [Laravel release notes](https://laravel.com/php/docs/13.x/releases)
- [Installation](https://laravel.com/php/docs/13.x/installation)
- [Directory structure](https://laravel.com/php/docs/13.x/structure)
- [Routing](https://laravel.com/php/docs/13.x/routing)
- [Controllers](https://laravel.com/php/docs/13.x/controllers)
- [Requests and validation](https://laravel.com/php/docs/13.x/validation)
- [Authentication](https://laravel.com/php/docs/13.x/authentication)
- [Authorization](https://laravel.com/php/docs/13.x/authorization)
- [Eloquent ORM](https://laravel.com/php/docs/13.x/eloquent)
- [Database and transactions](https://laravel.com/php/docs/13.x/database)
- [Migrations](https://laravel.com/php/docs/13.x/migrations)
- [API Resources](https://laravel.com/php/docs/13.x/eloquent-resources)
- [Queues](https://laravel.com/php/docs/13.x/queues)
- [File storage](https://laravel.com/php/docs/13.x/filesystem)
- [Cache](https://laravel.com/php/docs/13.x/cache)
- [Testing](https://laravel.com/php/docs/13.x/testing)
- [Deployment](https://laravel.com/php/docs/13.x/deployment)
- [PHP documentation](https://www.php.net/docs.php)
- [PHP-FIG standards](https://www.php-fig.org/psr/)

Also consult the installed packages' official documentation when the feature depends on them. Prefer official documentation and upgrade guides over old blog posts or copied snippets.

## 28. Final engineering principle

Work as an engineer responsible for a real Laravel application that another team must understand and maintain.

Do not optimize for the shortest code, the largest number of abstractions, or the fastest initial implementation. Optimize for correct business behavior, secure data access, predictable operations, clear code, appropriate architecture, useful tests, and a system that can be maintained without unnecessary complexity.
