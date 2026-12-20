# Application architecture and HTTP

Read the relevant sections for the declared scope. Paths starting with `references/` are relative to this skill directory. Other Kurasi skill paths start at the installed skills directory.

## Contents

- 5. Architecture: Laravel first, complexity only when earned
- 6. PHP engineering and code organization
- 7. Routing and HTTP layer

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
