# Styling and UI libraries across stacks

Resolve R-52 before styling a web surface. On small fixes, read only the applicable branch. Reuse the answer across screens sharing the same stack. These candidates neither grant permission to install packages nor describe what the project has installed.

## Choose the styling layer

1. Respect explicit constraints first. Identify the renderer, CSS entry, actual imports, build scripts, lockfile, browser targets, approved UI kit, licenses and deployment environment. A dependency in a lockfile may belong to a different workspace.
2. For a new web interface with no styling system, **prefer compatible stable Tailwind CSS**. Use its layout, typography, spacing, responsive and state utilities to avoid rebuilding a utility layer. Reuse accessible components for behavior. This applies equally to SPAs, SSR, static sites, server templates and full-stack projects.
3. For established Tailwind, keep the installed major, plugin conventions, tokens and component API. For an established alternative such as Bootstrap, Material, CSS Modules or a maintained custom system, extend it. If a gap warrants migration, separate the proposal, scope, reset conflicts and rollback from the requested feature. Only migrate when requested or authorized.
4. For a strict no-build/no-dependency page, check for precompiled styles first. If absent, use a small tokenized stylesheet and native controls. For native apps, email and other constrained renderers, choose supported platform components and styling. Do not import a web runtime for visual similarity. Backend-only, copy-only, documentation and review tasks require no stack changes.
5. Record one line in existing task notes or handoff for a material choice. Example for a project with an established stack — “Keep the Vue kit and theme. Its date picker covers range selection. Extend the selected-day style and test keyboard range changes.” A minor edit needs no procurement report.

## Match the build to the project

| Situation | Implementation and verification |
|---|---|
| Fresh Vite project with compatible Tailwind v4 | Add `tailwindcss` and `@tailwindcss/vite` with the existing package manager. Import the plugin, append `tailwindcss()` to existing plugins and load the CSS entry below once. Preserve framework plugins and entry points. |
| PostCSS integration such as Next.js with v4 | Use `tailwindcss`, `postcss` and `@tailwindcss/postcss` in the framework's supported configuration. Register the dedicated PostCSS plugin. Choose one compilation path per entry. |
| Static markup with a build step | Consider the matching `@tailwindcss/cli` for v4. Serve compiled CSS. The browser Play CDN is development-only. |
| Existing v3 | Keep its config, `content` globs, plugins and `@tailwind` directives. Do not paste v4 directives or run an upgrade for a design change. |
| Another major or unknown environment | Verify current official instructions, peer ranges, runtime and browser support. If unavailable, work with verified local APIs and report uncertainty. Never guess the latest release. |

Check official [Vite](https://tailwindcss.com/docs/installation/using-vite), [PostCSS](https://tailwindcss.com/docs/installation/using-postcss), [CLI](https://tailwindcss.com/docs/installation/tailwind-cli), [browser targets and upgrades](https://tailwindcss.com/docs/upgrade-guide), [v3](https://v3.tailwindcss.com/docs/installation) and [Laravel](https://tailwindcss.com/docs/installation/framework-guides/laravel/vite) instructions for the target. Check resets, CSS order, selector collisions and portal styling before touching a shared entry. Keep the lockfile consistent with the package manager.

### A small v4 example for a new theme

Use the product's own values. This example shows how a token, a state and a complete class name meet. Keep custom CSS for art direction or interactions that are clearer outside utility classes.

```css
@import "tailwindcss";
@theme {
  --color-action: #1749a0;
  --color-on-action: #ffffff;
  --color-action-hover: #113677;
}
```

```html
<button type="submit"
  class="inline-flex min-h-11 items-center rounded-md bg-action px-4 font-medium text-on-action hover:bg-action-hover focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-action motion-safe:transition-colors disabled:cursor-not-allowed">
  Simpan jadwal
</button>
```

Bind to a real form and supply the relevant pending, disabled, success and failure behavior. Check focus contrast against the actual surrounding surface. For multiple themes, map existing semantic variables once and inspect each theme, including portals. See [theme variables](https://tailwindcss.com/docs/theme).

Tailwind scans text. Map finite states to **complete literal utilities** such as `{ approved: "text-emerald-800", pending: "text-amber-900" }`, never interpolated class fragments. Pair each color with text. For other runtime values use validated variables or supported styles. Include non-discovered shared component sources with targeted v4 `@source` paths relative to the CSS file or the v3 content configuration. Check production output for a lazy route and a non-default state. See [source detection](https://tailwindcss.com/docs/detecting-classes-in-source-files).

## Choose behavior and visual assets

First inspect the installed kit and native controls. For a gap, actively compare a maintained, compatible primitive or component with an in-house implementation. Prefer library behavior when it improves focus handling, interaction quality, responsive behavior, visual consistency or maintenance. Pick only the capabilities used.

| Need | Candidates to check | Product-specific work |
|---|---|---|
| React dialogs, menus or complex inputs | [Radix Primitives](https://www.radix-ui.com/primitives/docs/overview/accessibility) or [React Aria Components](https://react-aria.adobe.com/). Consider [shadcn/ui](https://ui.shadcn.com/docs) for editable source components. | Inspect generated dependencies, imports and diffs. Keep one owner for focus, portals and escape. Define density, typography, button priority, empty results and error recovery. |
| Vue or Nuxt | [Reka UI](https://www.reka-ui.com/) or the product's Vue kit | Keep Vue bindings, slots and SSR behavior. Verify client hydration and dialog focus return. |
| Svelte or SvelteKit | [Bits UI](https://www.bits-ui.com/) or existing Svelte components | Bind state once. Check transitions, keyboard operation and route cleanup. |
| Angular | Existing Material components or [CDK](https://material.angular.dev/cdk/categories) primitives | Match the Angular major. Verify overlay positioning, focus and theme inheritance. |
| Blade, Livewire or server HTML | Existing Blade components, compatible Flux components for Livewire, native disclosure/dialog or a maintained HTML enhancement | Keep server validation and progressive navigation. Check reinitialization after partial updates. Avoid a second SPA just for controls. |
| Dense filtering and sorting | [TanStack Table](https://tanstack.com/table/latest) with a matching adapter if complexity warrants it | Design the table, semantics and sort labels. Assign pagination and filtering to one data owner. Keep a simple table native. |
| Data visualization | Existing chart system, [Chart.js](https://www.chartjs.org/) or [Apache ECharts](https://echarts.apache.org/) | Choose a comparison users need to make. Include units, readable labels, accessible values and a path from an anomaly to its record. |
| Iconography and motion | A coherent set such as [Lucide](https://lucide.dev/), CSS transitions, or [Motion](https://motion.dev/) for coordinated sequences | Import only needed icons. Label actions, hide decorative SVGs from assistive tech and preserve the outcome when motion is reduced. |

Check package provenance, maintenance, license and paid features, peer compatibility, supported platforms, hydration, bundle cost and accessibility. Use project-local or authorized assets. Do not fetch or execute arbitrary registry snippets. Review generator diffs for overwritten files, alias changes and global resets. Remove unused code introduced by the change. Avoid competing libraries for the same job.

## Prove the integration

Run the repository's production build when applicable. Inspect actual computed styles and behavior on a representative component at rest, on focus and after activation. Test a narrow container, a supported theme, reduced motion, keyboard dismissal and an error or empty result where relevant. Check duplicate listeners after navigation. Record evidence separately for compilation, visual fit and interaction. If rendering is unavailable, mark visual quality `NOT VERIFIED`.
