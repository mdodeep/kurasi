# File workflows, testing and delivery

Read the relevant sections for the declared scope. Paths starting with `references/` are relative to this skill directory. Other Kurasi skill paths start at the installed skills directory.

## Contents

- 17. File processing and data workflows
- 18. Testing and quality assurance
- 19. Error handling, logging, and observability
- 20. Configuration and dependency management
- 21. Static analysis and code quality
- 22. Deployment and production readiness
- 23. Refactoring and legacy applications
- 24. Common Laravel anti-patterns

## 17. File processing and data workflows

For import, export, document generation, image processing, and bulk operations:

- Validate file structure, encoding, size, and content.
- Define row-level and file-level validation behavior.
- Handle duplicates and partial failures explicitly.
- Use transactions where atomicity is required and practical.
- Use batching and queued processing for large workloads.
- Make imports idempotent when users may retry.
- Provide a useful summary of accepted, rejected, and skipped records.
- Avoid loading an entire large file into memory without a reason.
- Protect private exports and generated documents with authorization.
- Clean up temporary files and expired artifacts.

Do not add a spreadsheet or PDF package before inspecting the existing dependencies and requirements.

## 18. Testing and quality assurance

Use the test framework already present in the project. Laravel applications commonly use PHPUnit or Pest; do not add or migrate frameworks solely for preference.

### 18.1. Test layers

- **Unit tests:** isolated calculations, domain rules, value objects, and focused operations.
- **Feature tests:** HTTP endpoints, validation, authentication, authorization, database behavior, and application workflows.
- **Integration tests:** interactions between application components, storage, queues, mail, and external clients.
- **Browser/E2E tests:** critical workflows that must be verified through an actual browser when the project has browser test tooling.
- **Security tests:** unauthorized access, cross-tenant access, mass assignment, input abuse, and protected operations.
- **Workflow and domain integration tests:** cross-module transitions, approval boundaries, reversal/correction paths, tenant scoping, idempotency, queue retries, and financial/data invariants when these exist.

Choose the smallest level that provides credible evidence. Do not write a browser test for every internal method or a unit test that only mocks the behavior being claimed.

### 18.2. Test data and isolation

- Use factories and seeders designed for the test environment.
- Use database refresh/transaction traits appropriate to the test runner and connection.
- Keep test data isolated and deterministic.
- Fake external services when the external provider is not the target of the test.
- Do not use production credentials or production data.
- Do not make real payments, send live messages, or trigger destructive operations during ordinary automated tests.
- Use a dedicated testing database and verify the environment before destructive setup.

### 18.3. Example feature test using Pest

Use this only if Pest is already installed and configured. Adapt factories, policies, routes, and field names to the project:

```php
<?php

use App\Models\Member;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;

uses(RefreshDatabase::class);

test('an authorized user can register a member', function (): void {
    $user = User::factory()->create();

    $this->actingAs($user)
        ->post(route('members.store'), [
            'name' => 'Ayu Pratama',
            'email' => 'ayu@example.test',
            'membership_number' => 'MEM-0001',
        ])
        ->assertRedirect();

    $this->assertDatabaseHas('members', [
        'email' => 'ayu@example.test',
        'membership_number' => 'MEM-0001',
    ]);
});
```

Add separate tests for denied authorization, invalid input, duplicate values, tenant boundaries, and relevant side effects. One happy-path test does not fully verify a feature.

### 18.4. Test quality rules

- Assert observable outcomes and business invariants.
- Avoid dummy assertions and assertions that merely repeat implementation details.
- Do not weaken expectations or remove a failing test to obtain a green suite.
- Do not mark an unexecuted test as passed.
- Investigate flaky behavior instead of hiding it with arbitrary retries or sleeps.
- Record commands, results, failures, skipped tests, blocked tests, and coverage outputs accurately.

For a full application audit, use `kurasi-qa-auto-suite`. It has broader feature and UI inventory requirements.

## 19. Error handling, logging, and observability

- Handle expected domain failures explicitly.
- Use exceptions for exceptional failures, not as ordinary control flow.
- Keep user-facing messages actionable and free of internal details.
- Preserve context in logs while redacting personal and secret data.
- Use appropriate log levels.
- Include useful identifiers for tracing requests, jobs, and integrations when beneficial.
- Monitor failed jobs, integration failures, slow queries, and application exceptions.
- Avoid catch-all exception blocks that silently swallow errors.
- Do not log tokens, passwords, private document contents, or full sensitive request payloads.

## 20. Configuration and dependency management

Before adding a Composer or frontend package:

1. Check whether Laravel already provides the capability.
2. Inspect existing dependencies and current package versions.
3. Confirm support for the installed Laravel and PHP versions.
4. Check maintenance status, release activity, security advisories, and license.
5. Review transitive dependency and operational cost.
6. Explain the concrete gap that the package solves.

Use `composer require` only after compatibility checks and only when package installation is part of the task. Update `composer.lock` intentionally. Do not run broad Composer updates without a reason.

Configuration rules:

- Keep environment-specific values in environment configuration.
- Read environment values through `config()` in application code.
- Keep `env()` calls in configuration files.
- Never commit real `.env` secrets.
- Use separate local, testing, staging, and production settings.
- Validate required configuration during deployment or startup where appropriate.

## 21. Static analysis and code quality

Use tools already configured by the project. Common tools include Laravel Pint, PHPStan/Larastan, PHPUnit, Pest, Composer validation, and dependency security auditing.

Examples, only when the commands are installed and configured:

```bash
composer validate
composer audit
php artisan about
php artisan route:list
php artisan test
vendor/bin/pint --test
```

Static analysis example:

```bash
vendor/bin/phpstan analyse
```

Do not claim a tool passed if it was not available or not executed. Do not run a formatter in write mode during a read-only review. Avoid formatting unrelated files.

## 22. Deployment and production readiness

### 22.1 Production engineering for large, multi-module applications

For systems with many modules, users, workflows, or financial/data-integrity requirements, production readiness must include operational ownership and failure recovery, not just a successful local test run.

Assess and document the requirements that actually apply:

- Domain/module ownership and dependency boundaries.
- Centralized authentication and consistent authorization policies.
- Tenant/organization isolation across HTTP, jobs, files, caches, exports, and reporting.
- Audit trail for sensitive or regulated operations, including actor, action, target, timestamp, reason, and correlation identifiers where needed.
- Idempotency and duplicate protection for payments, imports, webhooks, approvals, and other retryable operations.
- Queue retry, backoff, timeout, failed-job handling, and operational replay procedures.
- Transaction boundaries, deadlock behavior, concurrency, and data reconciliation.
- Backup retention and a tested restore procedure; a backup that has never been restored is not verified recovery.
- Migration rollout and rollback strategy for large tables and zero/low-downtime deployments where required.
- Monitoring of errors, slow queries, queue lag, storage failures, external integration health, and resource consumption.
- Explicit availability, recovery, performance, and retention targets supplied by product/operations owners. Do not invent SLO, RPO, or RTO values.
- Release and environment separation, secret management, access review, and post-deployment smoke checks.

Introduce separate services, read replicas, dedicated reporting storage, event outbox, distributed locks, or other infrastructure only when measured load, consistency requirements, deployment boundaries, or failure isolation justify the additional operating cost.



Production readiness depends on the application's infrastructure and operating model. Review the relevant concerns before release:

- PHP runtime and required extensions.
- Composer platform requirements.
- Database engine and version.
- Storage and filesystem permissions.
- HTTPS, trusted proxies, and cookie security.
- `APP_ENV` and `APP_DEBUG` configuration.
- Application key management.
- Cache, session, queue, and mail drivers.
- Queue workers and scheduler operation.
- File storage visibility and backups.
- Migration order, locking, and rollback strategy.
- Health checks and monitoring.
- Error reporting and log retention.

Common deployment optimization commands may include:

```bash
php artisan config:cache
php artisan route:cache
php artisan view:cache
php artisan event:cache
```

Run only commands supported by the actual version and application. Review route closures, providers, environment behavior, and deployment tooling before enabling caches. Never run production-changing commands without an authorized deployment plan.

## 23. Refactoring and legacy applications

Refactor incrementally and preserve established contracts.

Before refactoring:

1. Identify current behavior and callers.
2. Inspect tests and integrations.
3. Identify database and API contracts.
4. Identify permissions and tenant boundaries.
5. Record the problem the refactor is intended to solve.
6. Define regression checks.

Do not rewrite working modules just to impose a preferred architecture. Preserve route names, API response shapes, database meaning, queued payload compatibility, and user workflows unless a breaking change is explicitly requested and planned.

A refactor should improve a measurable or clearly explained quality: duplication, coupling, readability, testability, reliability, security, or performance. Moving files without improving a problem is not sufficient.

## 24. Common Laravel anti-patterns

Avoid these unless the project has a documented, justified exception:

- Fat controllers with unrelated workflows.
- Business logic inside route closures or Blade templates.
- One Service class for every controller method.
- Repository interfaces that simply mirror Eloquent calls.
- Unnecessary DTOs, interfaces, base classes, managers, factories, or wrappers.
- God models or God services.
- Unrestricted `$request->all()` persistence.
- Missing policies or tenant scoping.
- Frontend-only authorization or validation.
- N+1 queries and unbounded collection loading.
- Dynamic SQL identifiers from untrusted input.
- External network calls inside long database transactions.
- Non-idempotent jobs for retryable operations.
- Model observers hiding critical business side effects without clear visibility.
- `env()` access scattered through application code.
- Destructive migrations or seeders without safeguards.
- Broad Composer updates during unrelated tasks.
- Suppressed exceptions and false-success responses.
- Tests that assert only a status code when business outcomes matter.
- Premature microservices, CQRS, event sourcing, or multi-layer architecture.
