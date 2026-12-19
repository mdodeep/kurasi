---
name: kurasi-laravel
description: "Laravel application engineering skill for structuring, building, reviewing, refactoring, securing, testing, optimizing, and maintaining Laravel applications. Covers production backend engineering and a Tailwind-first preference for new Laravel frontends, while respecting existing stacks."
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

## 5. Architecture: Laravel first, complexity only when earned

### 5.1. Start with conventional Laravel architecture

For a straightforward application, use Laravel's conventional structure. A common starting point is:

```text
app/
├── Http/
│   ├── Controllers/
│   ├── Middleware/
│   ├── Requests/
│   └── Resources/
├── Models/
├── Policies/
├── Providers/
├── Jobs/             # Only when asynchronous work is needed
├── Events/           # Only for meaningful domain/application events
├── Listeners/        # Only when reacting to events is useful
├── Console/
│   └── Commands/
├── Actions/          # Optional: focused business operations
└── Services/         # Optional: reusable orchestration or domain services

database/
├── factories/
├── migrations/
└── seeders/
routes/
├── web.php
└── api.php            # Only when the API route file is used by this app
resources/
tests/
```

This is an orientation, not a mandatory directory checklist. Keep the project's existing structure if it is sound. Do not create empty folders or placeholder classes for every possible Laravel feature.

### 5.2. Choose architecture based on actual complexity

| Situation | Appropriate starting point |
|---|---|
| Simple CRUD or a small feature | Route, controller, Form Request when useful, Eloquent model, and view/API response. |
| Reusable validation or authorization | Form Request, Policy, or Gate. |
| A multi-step operation with meaningful business rules | A focused Action or Service. |
| Repeated workflow shared by several entry points | A reusable application operation with explicit inputs and outputs. |
| A large application with distinct business domains | Feature or domain-oriented modules, introduced incrementally. |
| Independently deployed services with real operational boundaries | Separate services only when ownership, scaling, deployment, or reliability needs justify them. |

Do not introduce microservices, CQRS, event sourcing, hexagonal architecture, a repository layer, or a generic framework of base classes merely because they are known patterns. Explain the concrete problem each abstraction solves before introducing it.

### 5.2.1. Assess complexity before choosing a project architecture

Complex applications need explicit boundaries and an architecture that can evolve. They do not automatically need microservices, repositories, CQRS, event sourcing, or a class for every operation. Start with a modular monolith when multiple business domains must evolve independently but can share one Laravel deployment and database safely. Split deployment or data ownership only when a real operational boundary requires it.

Before selecting a structure, map the project's actual complexity across these dimensions:

| Dimension | Questions to answer | Architectural consequence when material |
|---|---|---|
| Business domains | Are there distinct domains such as membership, finance, attendance, inventory, procurement, reporting, or HR? Do they have separate vocabulary and rules? | Define module boundaries and ownership. |
| Workflow/state complexity | Are there approvals, reversals, period closing, reconciliation, lifecycle transitions, or long-running jobs? | Model explicit state transitions and operation boundaries. |
| Roles and scope | Are access rules role-based, permission-based, organization-scoped, branch-scoped, or tenant-scoped? | Centralize authorization semantics and test scope isolation. |
| Data ownership | Which module owns each record and which modules only read or project it? | Prevent uncontrolled cross-module writes and cyclic dependencies. |
| Integrations | Are there payment gateways, banks, email/SMS providers, identity systems, external APIs, or webhooks? | Define adapters, timeouts, idempotency, retry, and failure boundaries only where needed. |
| Volume and reporting | Are there large imports, exports, aggregate reports, or expensive searches? | Plan indexes, pagination, async processing, and read models based on measured needs. |
| Audit and compliance | Must the system explain who changed what, when, why, and under which approval? | Design audit events, immutable records, retention, and access rules. |
| Teams and delivery | Do separate teams own different domains or need independent release schedules? | Define stable module APIs and ownership; consider separate services only if deployment independence is real. |
| Operations | Are backup, restore, RPO/RTO, availability, queue recovery, or deployment constraints defined? | Design and test operational procedures against explicit targets. |

Do not assign a numeric complexity score without a project-specific rubric. Use the dimensions to explain why a boundary or pattern is needed. Missing requirements must be recorded as unknowns, not silently invented.

### 5.2.2. Prefer a modular monolith for a complex single-product application

For a large SIM, financial information system, ERP-like application, or multi-feature management platform, a modular monolith is often a practical starting point when the product is one coordinated system. It provides domain separation without the deployment, network, data-consistency, and observability costs of premature microservices.

Use modules to group cohesive business capabilities, not merely technical file types. A possible starting structure is:

```text
app/
├── Modules/
│   ├── IdentityAccess/
│   │   ├── Actions/
│   │   ├── Models/
│   │   ├── Policies/
│   │   └── Queries/
│   ├── Membership/
│   │   ├── Actions/
│   │   ├── Data/
│   │   ├── Events/
│   │   ├── Exceptions/
│   │   ├── Models/
│   │   ├── Policies/
│   │   └── Queries/
│   ├── Finance/
│   │   ├── Actions/
│   │   ├── Data/
│   │   ├── Events/
│   │   ├── Exceptions/
│   │   ├── Models/
│   │   ├── Policies/
│   │   └── Queries/
│   ├── Attendance/
│   └── Reporting/
├── Shared/                 # Only genuinely shared concepts
└── Http/                   # Keep Laravel's HTTP boundary where the project expects it
```

This is an illustrative option, not a required Laravel directory structure. A project may instead use `app/Domain`, conventional `app/Models` with feature folders, or another existing modular convention. Choose one clear organization and apply it consistently. Do not create empty module folders or copy every technical subfolder into every module.

Module boundary rules:

- Give each module a clear business responsibility, vocabulary, and data ownership.
- Keep the module's workflows and invariants close to the domain that owns them.
- Avoid direct writes into another module's owned tables from unrelated modules.
- Expose cross-module operations through an explicit application action, service contract, event, or query interface when the boundary is meaningful.
- Avoid circular module dependencies. Shared code belongs in a small shared area only when multiple modules genuinely use the same stable concept.
- Keep Laravel HTTP concerns at the edge. Controllers should coordinate the use case rather than contain cross-domain business rules.
- Do not introduce a generic module framework, module registry, base repository, or service locator solely to support the folder layout.
- Keep migrations, factories, seeders, routes, and tests organized according to the existing project convention. If they are module-local, configure discovery and execution explicitly and test it.

### 5.2.3. Define domain ownership and cross-module contracts

Before building a feature that touches several modules, create a small domain map:

| Concern | Owner module | Allowed readers | Allowed writers | Contract / event |
|---|---|---|---|---|
| Membership status | Membership | Attendance, Finance, Reporting | Membership workflows | `MemberActivated`, query/action as needed |
| Payment transaction | Finance | Membership, Reporting | Finance workflows | `PaymentRecorded`, payment query |
| Attendance record | Attendance | Membership, Reporting | Attendance workflow | `AttendanceRecorded` |

The names are illustrative. Use the actual domain terms and boundaries. A module may expose read-only queries to other modules while keeping its write rules private. Events are for meaningful facts that have occurred, not a replacement for synchronous queries or a generic internal message bus.

When an operation spans multiple domains, decide whether it needs a single database transaction, an orchestrated workflow, or asynchronous coordination. Do not pretend a distributed operation is atomic merely because several methods are called in sequence.

### 5.2.4. Complexity-specific engineering for common enterprise domains

**Management and membership systems:** define entity lifecycle, status transitions, membership periods, organization/branch scope, duplicate identity rules, document retention, attendance relations, and role-specific actions. Keep historical records when the business requires history; do not overwrite history just to show the current state.

**Financial systems:** identify the actual accounting and payment requirements before designing tables. When the product is an accounting ledger, consider immutable journal entries and balanced debit/credit posting. When it is only a payment or expense tracker, do not force a full general ledger unnecessarily. In either case:

- Never use binary floating-point values for money. Use an exact decimal representation supported by the database and application, or integer minor units when the currency and calculation rules make that representation appropriate.
- Store currency explicitly and define precision, rounding, exchange-rate source/time, and rounding responsibility.
- Make posting, reversal, refund, correction, settlement, and reconciliation semantics explicit. Prefer compensating/reversal entries over silently rewriting posted financial history.
- Use database transactions and constraints for invariants such as unique transaction references and valid posting state.
- Protect against duplicate submissions and webhook retries with idempotency keys or provider event identifiers where appropriate.
- Define approval limits, segregation of duties, period closing, audit trails, and access restrictions when required by the real business/regulatory context.
- Never mark a payment successful merely because the browser returned from a provider page; verify the trusted provider callback or server-side status.

**Reporting and analytics:** define which module owns source facts, the report's time zone and cut-off rules, whether the report is live or a snapshot, and how corrections are reflected. Use aggregates, indexed queries, queued exports, or dedicated read models only when needed for scale or response time. Make reports reproducible when financial or audit decisions depend on them.

**Multi-organization or multi-tenant systems:** scope list, detail, update, delete, search, export, file access, background jobs, notifications, cache keys, and integrations to the correct tenant/organization. Do not rely on a UI filter or a global scope as the only protection. Enforce authorization and ownership at the application boundary and test cross-tenant access explicitly. Use composite unique constraints when uniqueness is tenant-scoped.

### 5.2.5. Feature blueprint for large modules

For a complex feature, prepare only the artifacts that materially reduce risk:

1. Requirement and acceptance criteria.
2. Actors, role/permission matrix, and ownership/scope rules.
3. Domain owner and affected module boundaries.
4. State machine or workflow transitions, including who can trigger each transition.
5. Data model, constraints, indexes, history, and migration plan.
6. Transaction boundary, idempotency, side effects, and asynchronous steps.
7. API/UI contracts, validation, error and recovery states.
8. Audit/observability needs and operational support.
9. Unit, feature, integration, security, concurrency, and regression scenarios.

Do not produce large diagrams or documents for a one-field CRUD change. Scale the design artifacts to the impact and complexity of the feature.

### 5.2.6. Example: keep a domain operation explicit and transactional

The following example illustrates a narrowly scoped approval operation. Adapt model names, status representation, authorization policy, audit requirements, and event dispatch to the actual project. It is not a requirement to create an Action class for every CRUD operation.

```php
<?php

namespace App\Modules\Membership\Actions;

use App\Models\User;
use App\Modules\Membership\Enums\MemberStatus;
use App\Modules\Membership\Models\Member;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Gate;
use DomainException;

final class ApproveMember
{
    public function handle(User $actor, int $memberId): Member
    {
        return DB::transaction(function () use ($actor, $memberId): Member {
            $member = Member::query()
                ->lockForUpdate()
                ->findOrFail($memberId);

            Gate::forUser($actor)->authorize('approve', $member);

            if ($member->status !== MemberStatus::Pending) {
                throw new DomainException('Only pending members can be approved.');
            }

            $member->status = MemberStatus::Active;
            $member->approved_by = $actor->getKey();
            $member->approved_at = now();
            $member->save();

            return $member;
        });
    }
}
```

The row lock only protects the selected database row within the transaction; the application still needs the correct database engine, indexes, authorization policy, and state-transition tests. Record an audit event and dispatch downstream notifications after commit using the mechanism supported by the installed Laravel version. Do not hold the transaction open while sending external messages.

### 5.2.7. Example: tenant-scoped reads and writes

A tenant boundary must apply to every relevant operation, not only the list page. A query can begin with an explicit scope such as:

```php
$members = Member::query()
    ->where('organization_id', $actor->organization_id)
    ->with('profile')
    ->latest()
    ->paginate(25);
```

This query is only one layer. Use policies or an equivalent authorization boundary for individual resources, enforce tenant ownership when assigning relationships, add tenant-aware unique constraints where appropriate, and test that another organization cannot read, update, export, or download the same resource. Do not trust an `organization_id` supplied by the browser.

### 5.2.8. Example: financial data must be exact and auditable

For a payment or accounting workflow, represent money using an exact format. A common approach is a database `DECIMAL` column with explicit precision/scale and decimal-safe arithmetic, or an integer minor-unit representation when the currency and domain rules support it. Do not use PHP floating-point values for financial calculations.

A conceptual posting flow might be:

```php
DB::transaction(function () use ($payment, $providerEventId): void {
    // The database must enforce uniqueness for the provider event/idempotency key.
    $event = ProviderEvent::query()
        ->where('provider_event_id', $providerEventId)
        ->lockForUpdate()
        ->firstOrFail();

    if ($event->processed_at !== null) {
        return; // A retry must not apply the same payment twice.
    }

    // Verify the trusted provider state and amount/currency before posting.
    // Create immutable payment/journal records according to the real domain rules.
    // Update the event as processed in the same transaction.
    $event->processed_at = now();
    $event->save();
});
```

This is a shape example, not a complete payment integration. Production code must also handle event-signature verification, unique constraints, provider retries, amount/currency matching, transaction status transitions, audit records, reversals, reconciliation, and failure recovery. Do not introduce a double-entry ledger unless the application's accounting requirements actually call for one.

### 5.3. Responsibility boundaries

Use these responsibilities as guidance, not mandatory class-per-operation rules:

| Component | Main responsibility |
|---|---|
| Route | Declare endpoint, HTTP method, name, and middleware boundary. |
| Controller | Coordinate the HTTP request and response. Keep it focused. |
| Form Request | Validate and, where appropriate, authorize incoming HTTP input. |
| Policy / Gate | Decide whether an actor may perform an operation on a resource or capability. |
| Model | Represent persistence, relationships, casts, scopes, and cohesive model behavior. |
| Action | Encapsulate one independently meaningful operation when it benefits from a named unit. |
| Service | Coordinate reusable business operations when the logic spans meaningful steps or callers. |
| Resource | Transform data into an explicit API representation. |
| Job | Execute work asynchronously or through a queue. |
| Event / Listener | Communicate and respond to meaningful application events when decoupling is useful. |
| DTO | Carry explicit typed data across a boundary when arrays or framework objects are insufficient. |
| Exception | Represent a meaningful failure that needs distinct handling. |

Do not move every controller method into a Service. Do not create an Action for a single trivial assignment. A controller calling Eloquent directly is acceptable for a small, clear CRUD operation when authorization, validation, and business rules remain understandable.

### 5.4. Repository pattern and abstractions

Do not add repositories around Eloquent by habit. Eloquent already provides an active-record persistence abstraction and query builder.

Consider a repository only when there is a demonstrated need such as:

- Several persistence sources behind one stable application contract.
- Complex query behavior that has multiple callers and needs a meaningful boundary.
- A domain that must not depend directly on Eloquent for a concrete reason.
- A tested persistence abstraction that reduces, rather than increases, coupling.

Do not create `BaseRepository`, `BaseService`, generic CRUD interfaces, or mirrored wrapper methods without a concrete benefit.

### 5.5. Dependency injection

- Use constructor injection for stable dependencies of a class.
- Use method injection for a dependency needed by one operation when that is clearer.
- Let Laravel's container resolve concrete dependencies where appropriate.
- Bind interfaces only when an abstraction or substitution is genuinely required.
- Avoid service-locator patterns and hidden global state in application code.
- Do not create an interface for every class automatically.

## 6. PHP engineering and code organization

- Follow the project's PHP version and coding standard. Use PSR-12 unless the project has a compatible established standard.
- Follow PSR-4 namespace and autoloading conventions.
- Declare parameter and return types where appropriate.
- Use nullable, union, intersection, and generic PHPDoc types only when they clarify real contracts and are supported by the PHP/tooling baseline.
- Use enums for finite, meaningful state sets when they improve safety and readability.
- Use readonly classes/properties or immutability when appropriate, not as decoration.
- Prefer clear control flow and named domain concepts over clever expressions.
- Avoid unnecessary nesting, duplicated rules, magic strings, hidden side effects, and overly broad exception catches.
- Keep class and method names aligned with business language.
- Use PHPDoc for information PHP types cannot express, not to repeat obvious signatures.
- Do not reformat unrelated files or run broad code modifications without an explicit reason.

## 7. Routing and HTTP layer

### 7.1. Routes

- Group routes by middleware, domain, prefix, and responsibility where it improves clarity.
- Use named routes consistently for application navigation and redirects.
- Use route model binding where it makes resource resolution clearer and safe.
- Apply authentication and authorization boundaries explicitly.
- Keep business workflows out of route closures.
- Avoid giant route files by organizing coherent route groups when the project benefits.
- Do not expose internal or sensitive endpoints unintentionally.
- Keep web and API semantics separate where their authentication, response, or middleware behavior differs.

Example:

```php
use App\Http\Controllers\MemberController;
use Illuminate\Support\Facades\Route;

Route::middleware('auth')
    ->prefix('members')
    ->name('members.')
    ->group(function (): void {
        Route::get('/', [MemberController::class, 'index'])->name('index');
        Route::post('/', [MemberController::class, 'store'])->name('store');
        Route::get('/{member}', [MemberController::class, 'show'])->name('show');
    });
```

Use the syntax and bootstrap conventions supported by the installed Laravel version.

### 7.2. Controllers

Controllers should primarily:

1. Receive the HTTP request.
2. Rely on validated input and authorization.
3. Invoke the relevant application operation.
4. Return an appropriate HTTP response.

Avoid controllers that contain unrelated workflows, long query construction, multiple side effects, and extensive business branching. Do not extract every one-line operation merely to make the controller appear thin.

### 7.3. Form Requests and validation

Use a Form Request when validation or authorization is reusable, substantial, or clearer outside the controller. Inline validation is acceptable for genuinely small, local cases.

Example:

```php
<?php

namespace App\Http\Requests;

use App\Models\Member;
use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;

final class StoreMemberRequest extends FormRequest
{
    public function authorize(): bool
    {
        return $this->user()?->can('create', Member::class) ?? false;
    }

    /** @return array<string, array<int, mixed>> */
    public function rules(): array
    {
        return [
            'name' => ['required', 'string', 'max:150'],
            'email' => ['required', 'email', 'max:255', Rule::unique('members', 'email')],
            'membership_number' => ['required', 'string', 'max:40', Rule::unique('members', 'membership_number')],
        ];
    }
}
```

Rules:

- Validate at the server boundary, regardless of frontend validation.
- Use `$request->validated()` or `$request->safe()` for writes.
- Never use `$request->all()` as an unrestricted persistence payload.
- Validate nested arrays, files, identifiers, dates, numeric ranges, and cross-field business rules explicitly.
- Validate ownership and tenant scope; a globally unique ID is not proof of permission.
- Normalize input deliberately. Do not silently transform values in ways that change business meaning.
- Keep validation messages and attribute names understandable to users.
- Do not duplicate the same validation rule in multiple layers without a clear reason.

### 7.4. Controllers and a simple CRUD example

For a straightforward create operation, direct Eloquent use can be perfectly maintainable:

```php
<?php

namespace App\Http\Controllers;

use App\Http\Requests\StoreMemberRequest;
use App\Models\Member;
use Illuminate\Http\RedirectResponse;
use Illuminate\View\View;

final class MemberController
{
    public function index(): View
    {
        $members = Member::query()
            ->latest()
            ->paginate(20);

        return view('members.index', compact('members'));
    }

    public function store(StoreMemberRequest $request): RedirectResponse
    {
        $member = Member::query()->create($request->validated());

        return to_route('members.show', $member)
            ->with('status', 'Member created.');
    }
}
```

This example assumes the model's mass-assignable fields, routes, policy, and view exist. Adapt the return type and response to the project's actual frontend approach. Do not add a Service solely because a controller calls `create()` once.

### 7.5. HTTP responses and errors

- Use status codes that match the operation and failure.
- Keep web redirects, JSON responses, and API resource responses consistent with their contracts.
- Distinguish validation errors, authentication failures, authorization failures, missing resources, conflicts, and unexpected server errors.
- Do not expose stack traces, SQL, secrets, or internal exception messages to end users.
- Preserve useful context in logs without leaking sensitive data.
- Use pagination for potentially large collections.

## 8. Models and Eloquent

### 8.1. Model responsibilities

Models should represent persistence and cohesive model-level behavior. Avoid turning models into giant service containers or hiding expensive queries and side effects in accessors.

- Define relationships with accurate return types where useful.
- Configure mass assignment intentionally.
- Use casts for dates, booleans, decimals, and enums where appropriate.
- Use scopes for reusable query constraints that have clear meaning.
- Use accessors and mutators when they provide a stable model-level representation.
- Avoid unexpected database queries during serialization.
- Use model events carefully; explicit application operations may be easier to reason about for important workflows.
- Do not put authorization solely in model methods or rely on UI visibility.

Example:

```php
<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\HasMany;

final class Member extends Model
{
    use HasFactory;

    protected $fillable = [
        'name',
        'email',
        'membership_number',
        'status',
    ];

    public function membershipPeriods(): HasMany
    {
        return $this->hasMany(MembershipPeriod::class);
    }
}
```

The example uses an explicit fillable list. Add only fields that the current use case is allowed to assign.

### 8.2. Relationships and eager loading

- Choose `belongsTo`, `hasOne`, `hasMany`, `belongsToMany`, morph relationships, and pivot attributes according to the real domain relationship.
- Define foreign keys and pivot uniqueness where needed.
- Use eager loading when a view or response needs related data for a collection.
- Select required columns carefully while retaining keys needed for relationship matching.
- Avoid accidental N+1 queries.
- Use aggregate queries (`withCount`, `withSum`, and suitable query expressions) instead of loading whole relations only to count or sum them.
- Paginate large lists and avoid unbounded `get()` calls.
- Enable lazy-loading prevention in suitable development/test environments when it helps catch mistakes; do not assume the same strict setting is appropriate for every runtime.

Example:

```php
$members = Member::query()
    ->with('membershipPeriods:id,member_id,starts_at,ends_at')
    ->withCount('membershipPeriods')
    ->latest()
    ->paginate(25);
```

Verify that the selected relation columns include the primary and foreign keys required by Eloquent.

### 8.3. Query construction

- Keep filters explicit and grouped correctly.
- Use query scopes only when they represent meaningful reusable concepts.
- Use parameter binding and safe query builder methods.
- Allowlist dynamic sort columns and directions; never interpolate arbitrary request values into SQL identifiers.
- Review the generated query and database plan before claiming performance improvements.
- Avoid fetching all records into memory for filtering, sorting, or aggregation that the database can perform.

## 9. Database schema, migrations, and data integrity

### 9.1. Schema design

- Choose column types that match the domain and database behavior.
- Define primary keys, foreign keys, unique constraints, check constraints where supported, and indexes intentionally.
- Decide nullability and defaults explicitly.
- Normalize repeated entities and relationships unless a measured read/write requirement justifies denormalization.
- Use decimal types for money, not floating point.
- Store timestamps and time zones consistently; distinguish an instant from a local date/time business concept.
- Model status transitions and historical records when auditability matters.
- Do not add columns, tables, JSON blobs, or polymorphic relations without a business need.

Example migration:

```php
<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration {
    public function up(): void
    {
        Schema::create('members', function (Blueprint $table): void {
            $table->id();
            $table->string('name', 150);
            $table->string('email')->unique();
            $table->string('membership_number', 40)->unique();
            $table->string('status', 24)->default('pending');
            $table->timestamps();

            $table->index(['status', 'created_at']);
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('members');
    }
};
```

Index examples must be adapted to real query patterns. Do not add every possible index; indexes consume storage and affect writes.

### 9.2. Migration discipline

- Make migrations deterministic and reviewable.
- Do not silently edit a migration that has already been applied in shared or deployed environments. Prefer a new migration for schema evolution.
- Check table size, lock behavior, database engine, and deployment order for potentially expensive changes.
- Plan backward-compatible expand/migrate/contract steps when old and new application versions may run simultaneously.
- Do not run `migrate:fresh`, destructive seeders, `db:wipe`, or data-deleting commands against production.
- Confirm backups and rollback/recovery procedures for risky production schema changes.
- Keep seeders safe and deterministic. Do not seed real credentials or production-like personal data without authorization.

### 9.3. Transactions and concurrency

Use a transaction when multiple database operations must succeed or fail as one business operation. Keep the transaction scope small and avoid slow network calls while holding locks.

Example of a justified multi-record operation. This example assumes the `membershipPeriods()` relationship shown in the model example and a matching `membership_periods` table/migration. Add that relationship and table only when membership periods are part of the actual business domain.

```php
<?php

namespace App\Actions\Members;

use App\Models\Member;
use Illuminate\Support\Facades\DB;

final class RegisterMember
{
    /** @param array{name: string, email: string, membership_number: string} $data */
    public function handle(array $data): Member
    {
        return DB::transaction(function () use ($data): Member {
            $member = Member::query()->create([
                'name' => $data['name'],
                'email' => $data['email'],
                'membership_number' => $data['membership_number'],
                'status' => 'pending',
            ]);

            $member->membershipPeriods()->create([
                'starts_at' => now()->toDateString(),
                'ends_at' => now()->addYear()->toDateString(),
            ]);

            return $member;
        });
    }
}
```

This Action is justified because one business operation creates related records atomically. If the real feature only creates one row, use a simpler controller or model operation.

For concurrency-sensitive operations:

- Use database constraints as the final guard against duplicates.
- Consider atomic updates or row locks when multiple requests can modify the same resource.
- Use `lockForUpdate()` only within a transaction and only for a concrete race condition.
- Consider idempotency keys for externally retried or financially sensitive operations.
- Understand the database isolation level and deadlock behavior.
- Do not assume a transaction alone prevents every race condition.

## 10. Authorization, authentication, and tenancy

### 10.1. Authentication

Use Laravel's supported authentication and session mechanisms that fit the application. Do not build password handling, session management, or token systems from scratch without a compelling requirement.

Choose among session-based authentication, Laravel starter kits, Sanctum, Passport, or another supported approach based on the actual client and API requirements. Do not add multiple authentication packages that solve the same problem.

Use secure password hashing, password reset flows, login throttling, session invalidation, cookie settings, verification, and multi-factor authentication where required by the product's threat model.

### 10.2. Authorization

Authentication does not imply permission. Enforce authorization on every protected server operation.

- Use Policies for model/resource abilities.
- Use Gates for broader capabilities.
- Use middleware for route-level boundaries.
- Re-check access in background jobs or service entry points when those can be invoked outside an already-authorized HTTP request.
- Do not rely on hiding buttons, links, or menu items in the frontend.
- Test both allowed and denied paths.

Example policy:

```php
<?php

namespace App\Policies;

use App\Models\Member;
use App\Models\User;

final class MemberPolicy
{
    public function create(User $user): bool
    {
        return $user->can('members.create');
    }

    public function view(User $user, Member $member): bool
    {
        return $user->organization_id === $member->organization_id;
    }

    public function update(User $user, Member $member): bool
    {
        return $user->organization_id === $member->organization_id
            && $user->can('members.update');
    }
}
```

This is an illustrative organization-scoped policy. It assumes both the user and member records expose a comparable `organization_id`. Add or use that tenant key only if the application has an organization boundary. Verify the actual user model, tenant relation, permission package, and policy registration/discovery behavior for the installed project.

### 10.3. Roles, permissions, and multi-tenancy

For systems with roles or organizations:

- Define role and permission semantics explicitly.
- Apply least privilege.
- Scope resource queries to the authenticated user's authorized tenant or organization.
- Validate tenant ownership on nested resources and relationship assignment.
- Avoid accepting tenant IDs blindly from the client.
- Prevent cross-tenant reads, updates, exports, file downloads, and background processing.
- Test horizontal and vertical privilege escalation scenarios.
- Keep permission checks centralized enough to avoid inconsistent business rules.

Do not introduce a role/permission package or tenancy package without assessing the existing solution and actual needs. A small, fixed role model may not need a general permission framework.

## 11. Application security

Security is part of feature design, not a final optional pass. Use Laravel's protections correctly and evaluate risks based on the actual input, data, and trust boundaries.

### 11.1. Input and query safety

- Treat request data, headers, cookies, uploaded files, webhook payloads, and external API responses as untrusted.
- Validate and authorize on the server.
- Use query builder bindings; never concatenate untrusted values into SQL.
- Allowlist dynamic column names, sort direction, filter operators, and identifiers.
- Protect against mass assignment with explicit `$fillable` or an intentional `$guarded` strategy.
- Persist only validated and authorized attributes.

### 11.2. Output and browser security

- Use escaped Blade output (`{{ }}`) by default.
- Use unescaped output (`{!! !!}`) only for trusted or correctly sanitized HTML with a clear reason.
- Consider context-appropriate encoding for JavaScript, HTML attributes, URLs, and JSON.
- Use CSRF protection for applicable state-changing browser requests. Do not disable it to bypass a broken integration.
- Configure cookie, session, HTTPS, and trusted proxy settings according to deployment topology.
- Use a suitable Content Security Policy and security headers when the application threat model and frontend stack require them.

### 11.3. File uploads and storage

- Validate file size, permitted extensions, and detected content type; do not trust the client filename or MIME header alone.
- Generate server-controlled storage names.
- Store private files on non-public disks or behind authorized download routes.
- Prevent path traversal and arbitrary file access.
- Restrict executable content and apply malware scanning when risk justifies it.
- Avoid exposing internal disk paths.
- Use temporary URLs only when the disk and access model support them.
- Handle partial uploads, storage failures, and cleanup explicitly.

### 11.4. Secrets and sensitive data

- Keep credentials in environment-managed configuration, not source code.
- Read environment values through Laravel config outside configuration files.
- Never commit secrets or expose `.env` values in logs, reports, screenshots, or examples.
- Avoid logging passwords, tokens, secrets, private documents, and unnecessary personal data.
- Redact sensitive fields from API responses and exception output.
- Rotate exposed credentials and treat accidental exposure as an incident.

### 11.5. Additional threat areas

Assess relevant risks such as XSS, SQL injection, CSRF, SSRF, IDOR, open redirects, privilege escalation, insecure deserialization, rate-limit abuse, session fixation, mass assignment, webhook replay, and resource exhaustion. Do not report a speculative weakness as a confirmed vulnerability without evidence.

## 12. API design and integration

### 12.1. API contracts

- Use clear resource-oriented route and field names.
- Apply appropriate HTTP methods and status codes.
- Validate every incoming payload.
- Authorize each resource operation.
- Use API Resources or an explicit response transformer where a stable response contract is required.
- Do not expose unrestricted Eloquent serialization as a public API contract.
- Provide pagination for large collections.
- Define filtering, sorting, field selection, and error response conventions deliberately.
- Document authentication, permissions, rate limits, and validation behavior.
- Consider versioning only when consumers and compatibility requirements justify it.

### 12.2. Example API Resource

```php
<?php

namespace App\Http\Resources;

use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\JsonResource;

final class MemberResource extends JsonResource
{
    /** @return array<string, mixed> */
    public function toArray(Request $request): array
    {
        return [
            'id' => $this->id,
            'name' => $this->name,
            'membership_number' => $this->membership_number,
            'status' => $this->status,
            'created_at' => $this->created_at?->toISOString(),
        ];
    }
}
```

Expose only fields the API consumer is allowed to see. Add relationships deliberately and avoid accidental N+1 queries.

### 12.3. External HTTP integrations

- Use Laravel's HTTP client or an established integration package when appropriate.
- Define connection and request timeouts.
- Handle non-2xx responses and malformed payloads.
- Retry only transient failures and use bounded backoff.
- Make retries safe for non-idempotent operations.
- Protect credentials and sensitive payloads.
- Log correlation identifiers and sanitized context.
- Test timeout, authentication failure, rate limit, unavailable service, and malformed response paths.
- Use sandbox or fake services during tests unless a real external test is explicitly authorized.

## 13. Services, Actions, events, and side effects

### 13.1. Service or Action decision

Create a Service or Action when it makes a real business operation easier to understand, reuse, or test. Good reasons include multiple coordinated writes, a workflow with meaningful branching, shared behavior used by several entry points, or an operation that has its own acceptance criteria.

Keep simple operations simple. A direct controller-to-model flow is not automatically bad architecture.

### 13.2. Events and listeners

Use events when an important occurrence needs multiple independent reactions or when decoupling is valuable. Do not create an event for every internal method call. Make listener ordering, failures, retries, and transaction timing explicit where they matter.

### 13.3. Side-effect boundaries

Identify all side effects: email, SMS, payment, file storage, external API, search indexing, webhook delivery, queue dispatch, and notifications. Decide which side effects must be synchronous, which can be asynchronous, and how failures are recovered.

Do not call slow external services while holding a database transaction open. Ensure jobs or events that depend on committed data are dispatched after commit using the API supported by the installed Laravel version and queue configuration.

## 14. Queues, jobs, notifications, and scheduling

Use queues for work that is slow, retryable, independent of the immediate response, or operationally better handled asynchronously.

For jobs:

- Keep payloads small and serialize stable identifiers rather than large mutable object graphs where practical.
- Re-fetch current records when execution requires current state.
- Make operations idempotent where duplicate execution is possible.
- Set retries, backoff, timeout, and maximum attempts intentionally.
- Handle permanent failures and failed jobs.
- Avoid dispatching before required transactions commit.
- Protect against duplicate jobs or webhook deliveries when needed.
- Monitor queue latency, throughput, and failures.

For notifications and scheduling:

- Select channels based on user preferences and requirements.
- Prevent duplicate or noisy notifications.
- Make timezone behavior explicit for scheduled tasks.
- Keep scheduled commands safe to run repeatedly where possible.
- Report delivery failures without logging secret content.

Do not introduce Horizon, Reverb, Redis, or another infrastructure dependency unless the project and workload require it.

## 15. Caching and performance

Optimize only after identifying a measurable cost or a well-understood workload constraint.

### 15.1. Database performance

- Look for N+1 queries and repeated queries.
- Use eager loading where data is actually needed.
- Use aggregates instead of loading records merely to count or sum.
- Select only necessary columns when it improves the query and preserves relationship keys.
- Paginate or chunk large datasets.
- Add indexes based on real where/order/join patterns.
- Inspect query plans for expensive queries.
- Avoid unbounded collection loading and per-row database calls in loops.

### 15.2. Cache design

- Define key naming and tenant/user scope.
- Set an appropriate TTL.
- Define invalidation or refresh behavior.
- Consider stale data and concurrent updates.
- Prevent cache stampedes for expensive values when needed.
- Use tags only if the selected store supports them.
- Do not share private user-specific data under an insufficiently scoped key.
- Do not cache mutable or permission-sensitive data without an invalidation strategy.

### 15.3. Measurement

Before and after optimization, measure relevant queries, response time, memory, throughput, or queue latency when tools permit. Do not claim performance gains from code appearance alone. Avoid premature optimization and broad caching.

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

This preference does not authorize an unrequested migration. If the project already uses Bootstrap, Tailwind v3, or another coherent design system, preserve it for local changes unless the user requests a migration or a concrete technical/design constraint justifies one. Do not load two competing global CSS systems without a migration plan.

Tailwind utilities are not the design itself. Build a product-specific application shell, page compositions, typography, tokens, component variants, data states, micro-interactions, and responsive behavior according to `kurasi-ui`. If the project is a dashboard, ERP, SIM, or multi-module portal, meet the dashboard quality floor in the shared UI reference.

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
