---
name: kurasi-code-comments
description: "Write, review or remove inline code comments, docblocks, docstrings, tooling directives and TODOs. Preserve executable behavior, licenses and generated-code boundaries. Use for non-obvious UI integration constraints and other source comments. Route standalone guides to kurasi-docs-writer."
license: MIT
metadata:
  author: mdodeep
---

# Kurasi Code Comments

> A practical standard for writing and maintaining comments that explain intent, contracts, constraints, and non-obvious behavior without duplicating the code.

## 1. Mission and scope

Use this skill when creating, reviewing, editing, or removing comments embedded in source code, including:

- Line comments and block comments.
- Docblocks and API documentation comments.
- Function, method, class, module, package, and file documentation.
- Python docstrings and equivalent language-native documentation strings.
- Type and contract annotations written in documentation syntax.
- `TODO`, `FIXME`, `HACK`, `NOTE`, and deprecation notes.
- Comments consumed by compilers, type checkers, linters, test tools, bundlers, documentation generators, or other tooling.
- SQL, shell, infrastructure, configuration, template, markup, and migration comments.

This skill governs comments and documentation embedded in code. It does not govern README files, user guides, architecture documents, or standalone technical documentation. Use `kurasi-docs-writer` for those. Use both skills when a task spans source comments and standalone documentation.

### Default scope guardrail

**The default scope is comment-only editing. Do not modify executable code.** Unless the user explicitly requests code changes, do not change:

- Statements, expressions, declarations, signatures, identifiers, imports, or exports.
- Control flow, runtime behavior, data structures, or business logic.
- Tests, configuration values, dependency versions, or build settings.
- Formatting or whitespace outside the comment text being edited.

A comment edit may require indentation changes inside the comment block itself. Keep those changes limited to the comment. If a comment is wrong because the code is wrong, do not silently change the code. Report the code issue separately and ask for authorization when a code change is necessary.

Before editing, inspect the surrounding implementation and relevant callers. A comment cannot be evaluated accurately in isolation.

## 2. Core decision: what information does this comment add?

A useful comment gives the reader information that is difficult or impossible to infer from the nearby code. It may explain:

- **Why:** the reason for a decision, workaround, restriction, or unusual implementation.
- **Contract:** what callers may rely on, what inputs mean, and what outputs guarantee.
- **Constraint:** a platform, protocol, compatibility, performance, security, or operational limit.
- **Invariant:** a condition that must remain true for correctness.
- **Side effect:** state mutation, I/O, network access, persistence, emitted events, or other external effects.
- **Failure behavior:** expected exceptions, error codes, retries, fallback behavior, or recovery requirements.
- **Concurrency:** locking, ordering, idempotency, race prevention, or thread-safety assumptions.
- **Domain meaning:** a business rule or domain concept whose meaning is not clear from the code alone.
- **Tooling contract:** information required by a compiler, static analyzer, documentation generator, test runner, or framework.

A comment usually does not help when it only restates the next line, repeats a clear identifier, announces an obvious section, or describes syntax that the reader can already see.

Do not apply a mechanical comment quota. Some files need very few comments; public libraries, security-sensitive routines, protocol implementations, and complex algorithms may need substantial documentation.

## 3. Comment types and when to use them

### 3.1 Inline and line comments

Use a line comment near the relevant statement when the information applies to one operation or a small group of operations.

Good reasons include:

- A surprising branch preserves a business invariant.
- A seemingly redundant operation is required for compatibility.
- A value uses a non-obvious unit, timezone, encoding, rounding rule, or boundary convention.
- A retry, timeout, lock, or ordering decision prevents a specific failure.
- A security-sensitive operation has a constraint that future maintainers must not remove.

Prefer a concise explanation of the reason or constraint. Do not narrate each statement in a sequence.

### 3.2 Block comments

Use a block comment when a logical section needs context that cannot be expressed clearly in a single line. A block comment can explain a multi-step algorithm, protocol exchange, complex invariant, or a deliberate implementation trade-off.

Keep the explanation near the code it governs. Do not turn a block comment into a second implementation of the function. Link to a durable design document or issue when the detail is extensive and the reference is stable.

### 3.3 Section comments

Section comments are allowed when they materially improve navigation in a long file or separate distinct responsibilities. Use a plain, descriptive heading such as:

```ts
// Webhook signature verification
```

Avoid ornamental banners made from repeated characters, arbitrary uppercase labels, emoji, or headings that add no navigation value. Do not remove a useful section heading merely because it is a comment.

### 3.4 TODO, FIXME, HACK, and NOTE

Use these markers according to their meaning and according to the repository's established convention:

- `TODO`: a known, unfinished task with a concrete next action.
- `FIXME`: a known defect or incorrect behavior that remains unresolved.
- `HACK`: an intentional workaround that carries a maintenance risk and needs careful replacement.
- `NOTE`: context that a maintainer could otherwise miss.

A useful work marker states the affected behavior and the remaining work. Add an issue or ticket reference when one exists. Add an owner or target date only when the project uses those fields. Never invent ticket IDs, owners, dates, or promised work.

Weak:

```js
// TODO: Improve validation later.
```

Actionable:

```js
// TODO(KUR-142): Reject Unicode control characters before normalizing the username.
```

Do not convert every observation into a TODO. If the code is already correct and only needs explanation, write a normal comment. If the task is obsolete or completed, verify that before removing the marker.

### 3.3.1 Match the comment depth to the maintenance risk

Comment length is not a quality metric. The right amount of documentation is the amount needed for a future maintainer, caller, reviewer, or tool to use the code safely and correctly.

- A short inline note is enough for one local constraint.
- A multi-paragraph block comment can be appropriate for a protocol, algorithm, compatibility matrix, security boundary, concurrency model, or non-obvious invariant.
- A public API docblock may need a complete summary, parameter semantics, return contract, exceptions, examples, side effects, lifecycle constraints, and deprecation information.
- A docstring for a module or class may explain responsibilities, supported inputs, external effects, resource ownership, or lifecycle behavior that cannot be understood from its name.
- Do not delete required `@param`, `@return`, `@throws`, generic, template, deprecation, or tooling tags merely because the type is visible in source. Follow the language, framework, analyzer, and repository conventions.
- Do not invent detail to make a docblock look complete. Verify each statement against implementation and callers.
- Avoid repetitive prose, but preserve precise documentation even when it takes more than two lines. The test is usefulness and accuracy, not a fixed line count.

## 4. Docblocks, docstrings, and API documentation


Docblocks are not decorative comments. They are part of the interface contract for maintainers, callers, IDEs, static analyzers, documentation generators, and sometimes runtime introspection. Do not remove or shorten them merely because they are longer than a line comment.

### 4.1 When documentation blocks are appropriate

Add or maintain a docblock/docstring when one or more of the following apply:

- The symbol is public, exported, or part of a package's supported API.
- The project convention or toolchain requires documentation for exported symbols.
- The function, method, class, module, event, configuration option, command, or schema has non-obvious behavior.
- The contract includes constraints that are not expressed by the type system.
- Inputs have units, formats, ranges, normalization rules, ownership, mutability, or special null semantics.
- Return values have domain meaning, ordering, partial-result behavior, or lifecycle constraints.
- The operation can throw, reject, return errors, mutate state, perform I/O, emit events, or have other side effects callers need to know.
- The function has security, authorization, privacy, concurrency, idempotency, transaction, or performance implications.
- A compatibility requirement, deprecation, migration path, or known limitation affects callers.
- The documentation is consumed by a tool or exposed in IDE help or generated API documentation.

A private helper with an obvious name and implementation may not need a docblock. Add one when it captures a non-obvious rule or contract, not merely because every function exists.

### 4.2 What to include

Document only the parts that matter to a caller or maintainer. Depending on the language and API, include:

1. **Summary:** the observable purpose of the symbol, not a restatement of its name.
2. **Parameters:** meaning, constraints, accepted formats, units, defaults, mutability, and nullability where these are not already clear.
3. **Return value:** what the result represents, ordering guarantees, empty-result behavior, ownership, or lifecycle where relevant.
4. **Errors and exceptions:** conditions that cause failure and the error types or codes callers can handle.
5. **Side effects:** database writes, file access, network requests, cache changes, emitted events, global state, or mutations.
6. **Preconditions and permissions:** required state, role, capability, transaction, or caller responsibility.
7. **Concurrency and idempotency:** locking, retry safety, ordering, duplicate handling, and thread-safety constraints.
8. **Examples:** a small, valid example when it reduces ambiguity or documents an important usage pattern.
9. **Lifecycle tags:** version, deprecation, replacement, or compatibility information when verified and required by project conventions.

Do not mechanically add every possible tag. A short docblock can be complete when the contract is simple. A longer docblock is appropriate when the public contract genuinely has more to explain.

### 4.3 Avoid duplicating the type system

When a language or project already expresses types in the signature, do not repeat them in prose without a reason. Use documentation tags for additional semantics, constraints, or tool compatibility.

For example, `userId: string` may make the type obvious, but it may not explain whether the ID is a database primary key, an external identity-provider subject, or an organization-scoped identifier. Document the distinction if it matters.

Do not add incorrect or stale type declarations to a docblock. If the type system and documentation disagree, inspect the implementation and report or correct the comment according to the authorized scope.

### 4.4 JavaScript and TypeScript: JSDoc and TSDoc

Follow the project's existing convention and the documentation toolchain. TypeScript signatures usually provide parameter and return types, so comments should focus on behavior and contract. JSDoc tags may still be required for generated documentation, overloads, examples, deprecation, or tooling.

```ts
/**
 * Creates an invitation for a member of the current organization.
 *
 * The caller must have the `members.invite` permission. Active invitations
 * for the same normalized email address are not duplicated.
 *
 * @param input - Invitee email address and requested organization role.
 * @returns The persisted invitation, including its expiry timestamp.
 * @throws {PermissionDeniedError} If the caller cannot invite members.
 * @throws {InvitationAlreadyExistsError} If an active invitation exists.
 */
export async function createInvitation(
  input: CreateInvitationInput,
): Promise<Invitation> {
  // Implementation remains unchanged by a comment-only task.
}
```

Use `@remarks`, `@example`, `@deprecated`, `@see`, or other tags only when they are supported by the project's documentation tooling and add useful information. Prefer TSDoc-compatible syntax when the project uses TSDoc validation.

Do not add `@param` text such as `@param userId The user ID` when the parameter name already conveys everything. Explain the domain meaning or constraints instead.

### 4.5 PHP: PHPDoc

Follow the project's PHP version, framework conventions, and static-analysis requirements. Native types should remain the source of truth where available. PHPDoc can still be essential for generics, collection shapes, array structures, templates, refined types, magic properties, and framework-specific contracts.

```php
/**
 * Resolve the member's effective permissions for one organization.
 *
 * Direct user grants are combined with the assigned role, then restricted
 * by the organization's active policy.
 *
 * @param  Member  $member  Member whose access is being evaluated.
 * @param  Organization  $organization  Organization that owns the resource.
 * @return Collection<int, Permission> Effective permissions in stable key order.
 */
public function resolvePermissions(
    Member $member,
    Organization $organization,
): Collection {
    // Implementation remains unchanged by a comment-only task.
}
```

Do not add `@param`, `@return`, `@throws`, or generic annotations blindly. Preserve annotations required by PHPStan, Psalm, IDEs, Laravel tooling, or the project's API documentation generator.

### 4.6 Python: docstrings

Use the project's established convention, such as Google, NumPy, or reStructuredText style. Do not mix styles within the same package without a reason. Public modules, classes, and functions often need docstrings; private helpers need them when behavior is non-obvious or project policy requires them.

```python
def calculate_due_date(issued_at, business_calendar):
    """Calculate the due date using the organization's business calendar.

    Args:
        issued_at: Timezone-aware issue timestamp.
        business_calendar: Calendar defining working days and holidays.

    Returns:
        A timezone-aware due timestamp in the organization's configured zone.

    Raises:
        ValueError: If ``issued_at`` is naive or the calendar is invalid.
    """
```

Document timezone assumptions, units, mutation, I/O, and exceptions when callers need them. Do not claim a function is pure, deterministic, or side-effect-free unless the implementation confirms it.

### 4.7 Other language conventions

Use the native documentation form and project conventions:

- **Go:** document exported identifiers with comments that begin with the identifier name when required by Go conventions. Explain package behavior and concurrency contracts where relevant.
- **Rust:** use `///` for item documentation and `//!` for module or crate documentation. Preserve intra-doc links and compile-tested examples where the project uses doctests.
- **Java:** use JavaDoc for public API contracts, parameter meaning, return behavior, exceptions, thread-safety, and deprecation. Keep tags aligned with the method signature.
- **C#:** preserve XML documentation comments such as `<summary>`, `<param>`, `<returns>`, `<exception>`, and `<remarks>` when required by compiler settings or API consumers.
- **Ruby:** follow the project's YARD or RDoc convention when used by its tooling.
- **Kotlin:** use KDoc when public API documentation or generated reference output requires it.
- **Swift:** use Swift documentation comments and markup in line with the package's documentation conventions.
- **SQL:** explain non-obvious business rules, data assumptions, destructive migration intent, lock behavior, and query hints. Do not remove optimizer or migration directives.
- **Shell and configuration:** explain required environment, side effects, ordering, quoting constraints, and security-sensitive settings. Do not turn comments into a duplicate user manual.

Do not impose a language-specific format on a project that uses a different established convention.

## 5. Tooling directives and special comments

Some comments change how tools compile, lint, test, bundle, document, or interpret code. They are not ordinary prose and must be treated as functional source metadata.

Examples include:

- `@ts-check`, `@ts-ignore`, `@ts-expect-error`, `eslint-disable`, `prettier-ignore`, `istanbul ignore`, `c8 ignore`, `coverage`, `noinspection`, `# noqa`, `# type: ignore`, `# fmt: off`, build tags, compiler pragmas, bundler annotations, and framework directives.
- Generated-file markers such as `Code generated ... DO NOT EDIT`.
- License, copyright, attribution, and SPDX identifiers.
- SQL optimizer hints, migration markers, template directives, and shell shebangs.
- Documentation tags consumed by API generators, IDEs, test runners, or static analyzers.

**Never delete, rewrite, relocate, or normalize a special comment unless the task explicitly includes that directive and its behavior has been checked.** A directive may look like a normal comment but affect execution or tooling.

When editing a suppression directive, require a concrete explanation of why the suppression is necessary and keep its scope as narrow as the tool allows. Do not add a blanket file-level or project-wide suppression to silence a real issue.

## 6. Comment patterns to improve

These patterns are review signals, not automatic deletion rules. Inspect the code, purpose, project convention, and downstream tooling before changing them.

### 6.1 Decorative banners and empty headings

**Problem:** repeated punctuation, box drawing, emoji, or all-caps banners dominate the file without helping navigation.

**Action:** replace with a plain descriptive heading when a section heading is useful, or remove it when the section is already clear. Preserve meaningful section comments in long or generated files.

### 6.2 Obvious narration

**Problem:** comments repeat syntax or identifiers, such as `// Increment count` above `count++`.

**Action:** remove only when no additional context is lost. Keep a comment if the operation's reason, boundary behavior, or domain meaning is not obvious.

### 6.3 Step-by-step narration

**Problem:** comments announce `Step 1`, `Next`, and `Finally` while simply restating visible control flow.

**Action:** remove redundant narration. If the process itself is non-obvious, describe the invariant or reason for the sequence rather than narrating each line.

### 6.4 Generic labels

**Problem:** headings such as `Main logic`, `Helper function`, or `Important note` identify no specific information.

**Action:** replace them with a useful subject when the heading supports navigation, otherwise remove them.

### 6.5 Vague TODOs

**Problem:** `TODO: improve this`, `TODO: optimize`, or `TODO: add validation` provides no actionable scope.

**Action:** make the unresolved behavior and next action specific, attach a real issue when available, or remove an obsolete marker after verifying it is no longer relevant.

### 6.6 Signature echoes

**Problem:** docblocks repeat names and types without adding contract information.

**Action:** retain documentation required by standards or tooling. Otherwise describe semantics, constraints, side effects, exceptions, examples, or remove only the redundant prose.

### 6.7 Overlong or over-compressed comments

**Problem:** a comment may either bury the key constraint in a lengthy historical explanation or omit essential details because someone imposed an arbitrary one-line limit.

**Action:** keep the information needed by the next maintainer. Use a short note for a local constraint and a structured docblock for a public contract or complex algorithm. There is no universal maximum line count.

### 6.8 Formal, loud, or promotional wording

**Problem:** all-caps labels, exaggerated language, emoji, or long formal statements obscure the technical point.

**Action:** use the team's normal engineering voice. State the constraint precisely. Preserve established terminology and non-English comments when that is the project's convention.

## 6.9 Interaction, animation, and micro-interaction code

Comments around UI interactions are useful when they preserve a non-obvious behavioral contract. They are not required for every event handler, CSS transition, hover state, or animation declaration.

Keep or add a comment when it explains:

- Why an interaction must wait for server confirmation before presenting success.
- Why a pending action disables repeat submission or uses an idempotency key.
- How a cancellation token prevents a stale request from overwriting newer UI state.
- Why a timer, observer, event listener, animation frame, or subscription must be cleaned up during component teardown.
- Why an animation uses a particular reduced-motion fallback or avoids a layout-affecting property.
- Why a state transition has a specific ordering, focus change, live-region announcement, or keyboard behavior.
- A race condition, browser/platform constraint, concurrency rule, or lifecycle dependency that is not obvious from the implementation.

Do not add comments such as `// Animate the button on hover` above an obvious CSS rule or `// Handle click` above a plainly named handler. Do not duplicate a design token's name and value in every component comment. Document the central token or unusual constraint at its source.

For a reusable interaction hook, public component, or state machine, document its contract when useful: accepted inputs, emitted states/events, cleanup requirements, cancellation semantics, side effects, error behavior, and accessibility guarantees. Do not mechanically add every possible JSDoc/PHPDoc tag when the type signature and implementation already make the contract clear.

The executable behavior remains outside this skill's editing scope. Unless the user explicitly changes the scope, modify comments only and verify that functional code is unchanged.

### 6.10 Utility CSS, headless components and generated source

Comment only an invariant a future editor could reasonably break. Confirm it in configuration, code, a test or a documented upstream constraint. Prefer a descriptive name when that is enough.

- Explain why complete class strings must stay in a mapping when a compiler scans source text. Avoid narrating each spacing, color or breakpoint utility.
- For portal roots, hydration, controlled state or focus restoration, name the specific failure avoided. Verify that the library version and local wrapper still require the workaround. Include a removal condition for temporary workarounds.
- Keep tool-recognized comments, attribution and generation markers intact. For generated code, locate its maintained source. Avoid edits that will disappear on regeneration.
- In a comments-only task, leave imports, CSS directives, class maps, dependencies and focus behavior unchanged. Flag a discovered bug separately.

Example if the build actually scans this map for utilities:

```ts
// Keep complete class names here so the production scanner sees every status.
const tone = { pending: "text-amber-900", approved: "text-emerald-800" }
```

Check the resulting diff for changed tokens outside comments and unintended changes to documentation generators, conditional compilation or test directives.

## 7. What must be preserved

Do not remove or weaken comments that explain or enforce:

- Business rules, domain invariants, or regulatory constraints.
- Security boundaries, permissions, privacy, and threat mitigations.
- Architectural decisions and intentional coupling.
- Performance trade-offs and complexity assumptions.
- Concurrency, locking, ordering, idempotency, and transaction behavior.
- Protocol details, serialization, encoding, and compatibility behavior.
- API contracts, public interfaces, error semantics, and lifecycle guarantees.
- Workarounds, platform bugs, browser differences, and vendor limitations.
- Edge cases, assumptions, boundary conditions, and data migrations.
- Generated code, licensing, legal notices, compiler, test, or lint directives.
- Examples that are verified and important to correct usage.

A comment can be essential even when it is long. Its value depends on the contract or context it preserves, not on its length or visual style.

Example worth keeping:

```js
// Webhook deliveries may be retried after a timeout. Store the provider event
// ID before processing so a duplicate delivery cannot apply the payment twice.
```

The wording can be improved, but the retry and idempotency constraint must remain.

## 8. Review and editing workflow

Follow this process for every comment-maintenance task.

### Step 1: Establish scope

- Identify the requested files, languages, and comment types.
- Confirm whether the task is comment-only or explicitly includes code changes.
- Inspect the repository's contribution guide, lint rules, docblock conventions, and documentation tooling where relevant.
- Check the working tree and preserve unrelated user changes.

### Step 2: Inspect context

- Read the surrounding function, class, module, and relevant callers.
- Trace the actual behavior before documenting it.
- Identify whether comments are consumed by tooling.
- Check existing tests, type declarations, generated docs, and API contracts where relevant.
- Do not infer behavior from a function name alone.

### Step 3: Classify each comment

For each comment, choose one action:

- `KEEP`: accurate and useful as written.
- `UPDATE`: useful but inaccurate, unclear, stale, or incomplete.
- `REMOVE`: redundant or misleading, with no tooling or contract dependency.
- `ADD`: required context or API documentation is missing.
- `PROTECT`: a tooling directive, legal notice, generated marker, or other functional comment that must not be casually altered.
- `REVIEW`: insufficient evidence to decide safely.

Record a short rationale for non-trivial changes. Do not perform broad find-and-replace deletion based on comment syntax or keywords.

### Step 4: Edit comments only

- Preserve executable tokens and runtime behavior exactly.
- Preserve required docblock tags and tooling directives.
- Use the appropriate language and project style.
- Add only facts verified from the implementation or supplied by an authoritative source.
- Keep multi-line documentation when the contract requires it.
- Update references and examples only when their target or behavior is verified.

### Step 5: Verify

- Review the diff and confirm every changed line is comment/documentation text, except whitespace needed inside a comment block.
- Check that comments agree with the actual implementation and signatures.
- Run relevant lint, type-check, doc generation, or documentation validation when comments affect those tools and the commands are safe.
- Compile or run focused tests if special directives or examples could affect behavior.
- Do not claim tests passed if they were not executed.

### Step 6: Report

Summarize files reviewed, comments kept/updated/added/removed/protected, and any unresolved items. Confirm whether executable code changed. If any code change was needed but not authorized, list it separately without applying it.

## 9. Output and evidence format

For a substantial audit, provide a comment inventory such as:

| File and location | Comment type | Decision | Reason | Verification |
|---|---|---|---|---|
| `src/auth/session.ts:42` | Inline | KEEP | Explains token rotation constraint | Compared with caller behavior |
| `src/api/invite.ts:18` | TSDoc | UPDATE | Missing permission and duplicate semantics | Checked implementation and tests |
| `src/utils/count.ts:9` | Line | REMOVE | Repeats the expression only | Executable code unchanged |

Use actual paths and line numbers. Do not invent review entries or claim every comment was examined if only selected files were in scope.

For a focused change, a concise summary is sufficient. For a repository-wide audit, include the inventory and the verification evidence.

## 10. Quality checklist

Mark each item `PASS`, `FAIL`, `BLOCKED`, `NOT TESTED`, or `N/A`, and include evidence for important claims.

- [ ] The task scope is clear and executable code was not changed without authorization.
- [ ] Each reviewed comment was judged in its actual implementation context.
- [ ] Useful rationale, contracts, invariants, security notes, edge cases, and workarounds were preserved.
- [ ] Public API docblocks/docstrings follow the language and repository conventions.
- [ ] Documentation depth matches API complexity, maintenance risk, and tooling requirements; no arbitrary one-line/two-line limit was applied.
- [ ] Parameter, return, exception, side-effect, and lifecycle documentation is included where it adds contract value or is required by tooling.
- [ ] Types and prose do not conflict or redundantly duplicate the type system without a reason.
- [ ] Tooling directives, generated markers, legal notices, and license headers remain intact.
- [ ] TODO/FIXME/HACK markers are actionable, current, and consistent with repository conventions.
- [ ] Interaction and motion comments explain non-obvious state, lifecycle, cancellation, timing, or accessibility constraints instead of narrating trivial handlers and transitions.
- [ ] No comments claim behavior, guarantees, dates, issues, or constraints that were not verified.
- [ ] The diff contains only authorized comment changes and any necessary whitespace inside comment blocks.
- [ ] Relevant lint, type, documentation, or test checks were run when applicable; unrun checks are reported honestly.
- [ ] The final report states what changed, what was preserved, and what remains uncertain.
