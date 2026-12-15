# Accessibility code patterns

Use these as starting points, not as copy-paste proof of conformance. Adapt them to the framework and component library already used by the project. Test the rendered result.

## 1. Pointer affordance convention

`cursor: pointer` is a project interaction convention, not a WCAG success criterion. Apply it to genuine pointer-operated controls after the CSS reset. Do not apply it to inert decoration or plain text.

```css
:where(a[href], button, summary, select, [role="button"], [role="link"], [role="tab"], [role="switch"], input[type="checkbox"], input[type="radio"], input[type="file"], input[type="submit"], input[type="button"], input[type="reset"], input[type="range"], input[type="color"]) {
  cursor: pointer;
}

:where(button, input, select, textarea):disabled,
[aria-disabled="true"] {
  cursor: not-allowed;
}

/* Text entry remains an insertion cursor. */
input:not([type]),
input[type="text"],
input[type="email"],
input[type="password"],
input[type="search"],
input[type="tel"],
input[type="url"],
input[type="number"],
textarea,
[contenteditable="true"] {
  cursor: text;
}
```

Do not use `aria-disabled="true"` without also preventing the action in application logic. Native `disabled` is preferable when supported.

## 2. Visible keyboard focus

```css
:where(a, button, input, select, textarea, summary, [tabindex]):focus-visible {
  outline: 2px solid var(--focus-ring, currentColor);
  outline-offset: 2px;
}

@media (forced-colors: active) {
  :where(a, button, input, select, textarea, summary, [tabindex]):focus-visible {
    outline: 2px solid Highlight;
    outline-offset: 2px;
  }
}
```

Choose a focus color that remains visible against the actual adjacent surfaces and themes. This example is a baseline, not a guarantee that the chosen color meets every applicable contrast requirement. Avoid styling non-focusable elements into the tab sequence.

## 3. Skip link and main landmark

```html
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
  <header><!-- site header --></header>
  <nav aria-label="Primary"><!-- primary navigation --></nav>
  <main id="main-content">
    <h1>Page title</h1>
    <!-- page content -->
  </main>
</body>
```

```css
.skip-link {
  position: absolute;
  inset-block-start: 0;
  inset-inline-start: 0;
  z-index: 1000;
  transform: translateY(-150%);
  padding: 0.75rem 1rem;
  background: Canvas;
  color: CanvasText;
}

.skip-link:focus {
  transform: translateY(0);
}
```

Give the target `tabindex="-1"` only when needed to make programmatic focus possible. Check that sticky headers do not obscure it.

## 4. Prefer native dialog

```html
<button type="button" id="open-dialog">Edit member</button>

<dialog id="edit-dialog" aria-labelledby="edit-dialog-title">
  <h2 id="edit-dialog-title">Edit member</h2>
  <form method="dialog">
    <button type="submit">Close</button>
  </form>
</dialog>
```

```javascript
const dialog = document.querySelector('#edit-dialog');
const opener = document.querySelector('#open-dialog');

opener.addEventListener('click', () => dialog.showModal());

dialog.addEventListener('close', () => opener.focus());
```

Native modal dialogs provide built-in modal focus behavior in modern browsers. Add explicit initial-focus behavior when the default focus target is not appropriate. If the project requires a custom modal, use an existing tested focus-trap utility rather than the simplified hand-written trap pattern often found in snippets. Verify Escape behavior, focus restoration, nested content, and screen-reader announcements.

## 5. Explicit form labels and help text

```html
<div class="field">
  <label for="member-email">Email address</label>
  <input
    id="member-email"
    name="email"
    type="email"
    autocomplete="email"
    aria-describedby="member-email-help"
    required
  >
  <p id="member-email-help">Use an address that the member can access.</p>
</div>
```

Do not use a placeholder as the only label. Use one consistent required-field convention and expose the field's actual required state.

## 6. Field error association

```html
<div class="field">
  <label for="member-email">Email address</label>
  <input
    id="member-email"
    name="email"
    type="email"
    aria-invalid="true"
    aria-describedby="member-email-error"
  >
  <p id="member-email-error">Enter a valid email address.</p>
</div>
```

Only add `aria-invalid="true"` while the field is invalid. Keep the error text visible and associated with the input. Do not rely on a red border alone.

For a submitted form with multiple errors, a concise summary can receive focus or be announced once. Avoid putting `role="alert"` around every field and every keystroke; that creates noisy announcements.

## 7. Status messages

```html
<!-- Routine progress or success update -->
<p id="save-status" role="status" aria-atomic="true"></p>

<!-- Urgent error that needs immediate attention -->
<div id="critical-error" role="alert"></div>
```

```javascript
function announceSaveStatus(message) {
  const status = document.querySelector('#save-status');
  status.textContent = message;
}
```

Use polite status updates for routine events such as “Changes saved”. Use assertive alerts sparingly. Do not move focus for ordinary toast notifications.

## 8. Tabs: follow the ARIA Authoring Practices

Use native buttons and implement the complete tab keyboard model: Left/Right Arrow for horizontal tablists, Up/Down Arrow for vertical tablists, Home/End where supported, and correct `aria-selected`, `aria-controls`, `aria-labelledby`, `tabindex`, and panel visibility. Do not use `role="tab"` on a control that does not implement tab behavior.

```html
<div role="tablist" aria-label="Member details">
  <button id="tab-profile" role="tab" aria-selected="true"
          aria-controls="panel-profile" tabindex="0">Profile</button>
  <button id="tab-history" role="tab" aria-selected="false"
          aria-controls="panel-history" tabindex="-1">History</button>
</div>
<section id="panel-profile" role="tabpanel" aria-labelledby="tab-profile">
  <!-- profile content -->
</section>
<section id="panel-history" role="tabpanel" aria-labelledby="tab-history" hidden>
  <!-- history content -->
</section>
```

This is only the markup skeleton. Add and test the keyboard behavior. For a simple set of in-page links that show/hide content, a disclosure or navigation pattern may be more appropriate than tabs.

## 9. Dragging alternative

```html
<ul aria-label="Priority order">
  <li>
    <span>Registration review</span>
    <button type="button" aria-label="Move Registration review up">Move up</button>
    <button type="button" aria-label="Move Registration review down">Move down</button>
  </li>
  <li>
    <span>Member verification</span>
    <button type="button" aria-label="Move Member verification up">Move up</button>
    <button type="button" aria-label="Move Member verification down">Move down</button>
  </li>
</ul>
```

Wire the buttons to the same reorder operation as drag-and-drop. Also ensure keyboard operation. A keyboard-only alternative does not automatically satisfy WCAG 2.5.7; the criterion requires a single-pointer alternative that does not require dragging.

## 10. Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    scroll-behavior: auto !important;
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

Use this as a broad fallback only after checking whether the product contains essential motion or timed feedback that must remain understandable. A component-level reduced-motion treatment is often better than globally disabling all transitions. Do not override the user's preference for decorative effects.

## 11. Screen-reader-only text

```css
.visually-hidden:not(:focus):not(:active) {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}
```

Use this only for concise text needed by assistive technology, such as a button name. Do not hide essential instructions or important content from sighted users.

## 12. Media alternatives

```html
<video controls width="960" height="540" poster="preview.jpg">
  <source src="training.mp4" type="video/mp4">
  <track kind="captions" src="captions-en.vtt" srclang="en" label="English" default>
</video>
<p><a href="transcript.html">Read the transcript</a></p>
```

Provide the alternatives required by the media type and applicable WCAG criteria. A transcript alone does not automatically replace captions or audio description in every situation.
