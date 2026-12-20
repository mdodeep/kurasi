# Persistence, authorization and services

Read the relevant sections for the declared scope. Paths starting with `references/` are relative to this skill directory. Other Kurasi skill paths start at the installed skills directory.

## Contents

- 8. Models and Eloquent
- 9. Database schema, migrations, and data integrity
- 10. Authorization, authentication, and tenancy
- 11. Application security
- 12. API design and integration
- 13. Services, Actions, events, and side effects
- 14. Queues, jobs, notifications, and scheduling
- 15. Caching and performance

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
