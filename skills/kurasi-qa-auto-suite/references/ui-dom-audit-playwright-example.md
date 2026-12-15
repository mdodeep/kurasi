# Playwright DOM and computed-style inventory example

> Optional example only. Use it when Playwright is already installed and the
> application can be opened in a safe test environment. It does not install
> dependencies and does not replace visual inspection, interaction testing,
> accessibility testing, or source-code review.

## Purpose

This helper collects a browser snapshot of elements in the current document,
including hidden controls, semantic hints, bounding boxes, selected computed
styles, and `::before` / `::after` information. Use the output as an inventory
input, then assign stable `EL-###` identifiers in the UI inventory.

The helper does **not** calculate the true accessible name, inspect arbitrary
event-listener registrations, prove that controls work, or decide whether a
layout looks good. Verify those concerns with the appropriate browser,
accessibility, source, interaction, and human-review methods.

## Example helper

Call this function from an existing Playwright test or audit script after the
page has reached the state being inspected.

```javascript
async function collectUiDomInventory(page) {
  return page.locator("body").evaluate((body) => {
    const nodes = [...body.querySelectorAll("*")];

    return nodes.map((element, index) => {
      const style = window.getComputedStyle(element);
      const rect = element.getBoundingClientRect();
      const before = window.getComputedStyle(element, "::before");
      const after = window.getComputedStyle(element, "::after");
      const text = (element.innerText || element.textContent || "")
        .replace(/\s+/g, " ")
        .trim()
        .slice(0, 240);

      const isVisible =
        rect.width > 0 &&
        rect.height > 0 &&
        style.display !== "none" &&
        style.visibility !== "hidden" &&
        Number(style.opacity) !== 0;

      const pseudo = (pseudoStyle) => ({
        content: pseudoStyle.content,
        display: pseudoStyle.display,
        position: pseudoStyle.position,
        color: pseudoStyle.color,
        backgroundColor: pseudoStyle.backgroundColor,
        width: pseudoStyle.width,
        height: pseudoStyle.height,
      });

      return {
        domIndex: index,
        tag: element.tagName.toLowerCase(),
        id: element.id || null,
        className:
          typeof element.className === "string"
            ? element.className
            : null,
        role: element.getAttribute("role"),
        ariaLabel: element.getAttribute("aria-label"),
        ariaLabelledBy: element.getAttribute("aria-labelledby"),
        ariaDescribedBy: element.getAttribute("aria-describedby"),
        ariaHidden: element.getAttribute("aria-hidden"),
        tabIndex: element.getAttribute("tabindex"),
        name: element.getAttribute("name"),
        type: element.getAttribute("type"),
        href: element.getAttribute("href"),
        disabled:
          "disabled" in element ? Boolean(element.disabled) : null,
        text,
        isVisible,
        hiddenAttribute: element.hasAttribute("hidden"),
        bounds: {
          x: Math.round(rect.x * 100) / 100,
          y: Math.round(rect.y * 100) / 100,
          width: Math.round(rect.width * 100) / 100,
          height: Math.round(rect.height * 100) / 100,
        },
        computed: {
          display: style.display,
          position: style.position,
          boxSizing: style.boxSizing,
          width: style.width,
          height: style.height,
          minWidth: style.minWidth,
          maxWidth: style.maxWidth,
          minHeight: style.minHeight,
          maxHeight: style.maxHeight,
          overflow: style.overflow,
          overflowX: style.overflowX,
          overflowY: style.overflowY,
          margin: style.margin,
          padding: style.padding,
          gap: style.gap,
          alignItems: style.alignItems,
          justifyContent: style.justifyContent,
          gridTemplateColumns: style.gridTemplateColumns,
          fontFamily: style.fontFamily,
          fontSize: style.fontSize,
          fontWeight: style.fontWeight,
          lineHeight: style.lineHeight,
          letterSpacing: style.letterSpacing,
          color: style.color,
          backgroundColor: style.backgroundColor,
          border: style.border,
          borderRadius: style.borderRadius,
          boxShadow: style.boxShadow,
          outline: style.outline,
          zIndex: style.zIndex,
          opacity: style.opacity,
          visibility: style.visibility,
          transform: style.transform,
          transition: style.transition,
          animation: style.animation,
          cursor: style.cursor,
          whiteSpace: style.whiteSpace,
          textOverflow: style.textOverflow,
          overflowWrap: style.overflowWrap,
        },
        pseudoElements: {
          before: pseudo(before),
          after: pseudo(after),
        },
      };
    });
  });
}
```

## Example use

```javascript
const inventory = await collectUiDomInventory(page);

// Persist this JSON using the project's existing artifact/report convention.
// Do not commit snapshots containing personal data, tokens, or secrets.
console.log(JSON.stringify(inventory, null, 2));
```

## Required interpretation

1. Capture one inventory per screen, meaningful state, viewport, role, and
   fixture combination selected in the test plan.
2. Keep hidden menus, dialogs, disclosure panels, and controls in the inventory.
   A hidden element may be expected in the current state; verify its trigger and
   state behavior separately.
3. Review every record. Filter or group only after confirming why the records
   are equivalent. Do not discard records simply to shorten the report.
4. Assign stable `EL-###` IDs and link records to the screen, region, component,
   state, viewport, test case, and evidence.
5. Inspect anomalous dimensions, unexpected visibility, overflow, text wrapping,
   stacking, typography, color, and pseudo-element output in the browser.
6. Use a proper accessibility tool or manual review for accessible-name
   computation, name/role/value, keyboard order, focus, and screen-reader output.
7. Exercise every actionable element instance using the interaction matrix.
8. Compare the computed values with the project's relevant design tokens and
   component contract. There is no one universal correct radius, spacing, font,
   or layout value for every element.

## Limitations

- `domIndex` is only an index for this captured DOM order. It is not a stable ID
  across renders. Assign project-level `EL-###` identifiers in the report.
- `innerText` and `aria-label` do not compute the complete accessible name.
- Some controls live in shadow DOM, canvas, cross-origin iframes, portals, or
  browser-native UI. Inspect those through the relevant component, frame, or
  manual tool; record any inaccessible boundary.
- Event listeners cannot be reliably enumerated from ordinary page JavaScript.
  Trace handlers in source code and verify them through interaction.
- Pseudo-element and computed-style values can vary by browser, state, and
  viewport. Record the environment with every snapshot.
- The snapshot is evidence for inventory and anomaly discovery, not a PASS
  verdict and not a substitute for screenshots, visual review, or E2E tests.
