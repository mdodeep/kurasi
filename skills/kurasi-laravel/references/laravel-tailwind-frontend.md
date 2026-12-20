# Laravel frontend preference: Tailwind first

> Read when creating or substantially redesigning a Laravel user interface. This reference complements `kurasi-laravel/SKILL.md`, `kurasi-ui/SKILL.md`, and `kurasi-layoutmobile/SKILL.md`.

## 1. Default preference

For a **new Laravel frontend** or a Laravel project whose frontend styling stack is not yet established, prefer **Tailwind CSS** over Bootstrap as the default styling foundation.

This is a preference for new work, not permission to replace a project's existing stack without a migration plan. Inspect `composer.json`, `composer.lock`, `package.json`, the JavaScript lockfile, `vite.config.*`, CSS entrypoints, Blade/Livewire/Inertia structure, and installed components first.

Decision order:

1. Keep a coherent existing Tailwind installation and update it only when the task and compatibility allow.
2. If the project already uses Bootstrap or another established CSS system, follow it for localized work unless the user requests or approves a migration.
3. If a new Laravel frontend has no established CSS framework, choose the latest stable Tailwind CSS release compatible with the project's Laravel, PHP, Node, Vite, and build-tool versions.
4. Do not introduce Bootstrap into a greenfield Laravel frontend by habit when Tailwind is the better fit for the project.
5. Do not add both Tailwind and Bootstrap as competing global systems without a deliberate migration/containment plan.

Tailwind is a styling foundation, **not** an art direction or finished design system. Its utilities must implement the product-specific design established by `kurasi-ui`; utility classes alone do not satisfy the visual quality gate.

## 2. Version verification

Never hardcode a version as "latest" without checking it at implementation time.

- Check the `latest` distribution tag for `tailwindcss` in the package registry and read the matching official installation and upgrade documentation.
- Check whether the project is on Tailwind v3 or v4 before writing configuration. Do not mix v3 directives/config patterns with v4's CSS-first setup.
- Check the official framework integration for the installed build tool. For Laravel + Vite, use the current `@tailwindcss/vite` integration where compatible.
- Review Node/Vite/PostCSS compatibility and the current lockfile before upgrading. Do not upgrade transitive packages blindly.
- If the user explicitly asks for the latest stable release, report the exact version checked and the date checked.

Record the actual package versions from the target workspace and lockfile. If registry access is unavailable, keep the installed versions and mark the latest release as unverified. See [the cross-stack guide](../../kurasi-ui/references/tailwind-and-libraries.md) if the UI specialist is installed.

## 3. Laravel + Vite setup for Tailwind CSS v4

Use the official Tailwind CSS Laravel + Vite guide and adapt paths to the real repository. The typical v4 integration is:

For a compatible npm project explicitly targeting v4, run the following once if absent. Preserve existing locked versions and use the repository’s package manager.

```bash
npm install tailwindcss@4 @tailwindcss/vite@4
```

Configure the Vite plugin in the existing `vite.config.js` or `vite.config.ts` without removing the Laravel Vite plugin or other required plugins:

```js
import { defineConfig } from 'vite';
import laravel from 'laravel-vite-plugin';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
    plugins: [
        laravel({
            input: ['resources/css/app.css', 'resources/js/app.js'],
            refresh: true,
        }),
        tailwindcss(),
    ],
});
```

The CSS entry typically imports Tailwind and identifies relevant Blade/JS source paths:

```css
@import "tailwindcss";

@source "../../vendor/laravel/framework/src/Illuminate/Pagination/resources/views/*.blade.php";
@source "../../storage/framework/views/*.php";
@source "../**/*.blade.php";
@source "../**/*.js";
```

Adapt source paths to the actual file location, framework package paths, and frontend structure. Do not paste paths blindly. If the project uses Inertia/Vue/React, ensure its source files are scanned. If a package provides Blade views or components, include those paths only when the installed package requires them.

For v4 theme tokens, use the current CSS-first `@theme` workflow where appropriate. Keep design tokens centralized and semantic. Avoid duplicating a second CSS variable system or scattering slightly different values through unrelated files.

After configuration, run the repository's real build command (normally `npm run build`) and inspect the compiled/rendered page. A successful Vite build does not establish visual quality.

## 4. Choose UI primitives according to the real Laravel stack

Use the component layer that matches the installed frontend runtime; do not mix these ecosystems simply because they appear in a current starter kit:

- Blade without Livewire: Blade components and a small, reusable Tailwind component layer may be sufficient.
- Livewire: reuse installed Flux UI or existing Blade components when appropriate; do not replace them with React/Vue components.
- Inertia + React: use the existing React stack and existing shadcn/ui setup when present.
- Inertia + Vue: use the existing Vue stack and shadcn-vue setup when present.
- Another stack: preserve the project's actual integration and choose compatible primitives.

For new Laravel applications, check the official starter kits for the target release and inspect the generated stack before adding any packages. Verify licensing for premium components and confirm that the selected kit covers the required interaction.

Evaluate a compatible library for complex controls, consistent visual variants and accessible behavior. Prefer reuse over rebuilding. Check the actual interaction, license, bundle cost and maintenance burden before adding a dependency. Customize the visible hierarchy and feedback to the domain.

## 5. Build a real product UI on top of Tailwind

- Define an application shell, page composition, navigation hierarchy, type scale, color roles, spacing scale, surfaces, component variants, and motion tokens before creating many page-level classes.
- Prefer shared Blade components, Livewire components, or React/Vue components according to the actual runtime. Keep the public API small and the markup semantic.
- Use named variants for repeated patterns. Avoid dynamic string-concatenation of class fragments when it prevents the build tool from detecting required classes; use complete class names or an explicit supported source/safelist strategy.
- Keep custom CSS for authored interactions, complex visual treatments, and shared abstractions that are clearer as CSS. Do not create giant one-off CSS overrides for every page.
- Do not expose business rules or authorization only in frontend components. The backend remains authoritative.
- Keep loading, empty, error, permission, success, and pending states consistent with actual backend outcomes.
- Verify keyboard focus, contrast, reduced motion, mobile navigation, intermediate breakpoints, overflow, and realistic content lengths.

## 6. Laravel UI quality gate

For a substantial Laravel interface, require all of the following:

- The existing stack and compatibility have been inspected before installing or upgrading packages.
- Tailwind is the default for a new frontend when no established CSS framework exists, unless a concrete compatibility or product reason supports another choice.
- No unrequested framework migration or competing CSS system was introduced.
- The application shell, page layouts, component anatomy, and states are product-specific rather than a copy of an unmodified starter kit or admin theme.
- Shared tokens and reusable variants keep the implementation maintainable.
- The dashboard-specific quality gate in `kurasi-ui/references/dashboard-and-enterprise-application-design.md` is passed when the application is an admin, ERP, SIM, or data-heavy portal.
- The interface is inspected in a real browser at representative desktop, tablet, mobile, and intermediate widths.

## 7. Official references

- [Tailwind CSS: Install with Laravel + Vite](https://tailwindcss.com/docs/installation/framework-guides/laravel/vite)
- [Tailwind CSS documentation](https://tailwindcss.com/docs)
- [Tailwind CSS package registry](https://www.npmjs.com/package/tailwindcss)
- [Laravel 13 Starter Kits](https://laravel.com/docs/13.x/starter-kits)
- [Laravel Frontend](https://laravel.com/docs/13.x/frontend)

Check current documentation when the project uses a newer Laravel release or when an integration detail has changed.
