# Component catalog

## Contents

- 4.1 Application structure and navigation
- 4.2 Dashboard and data overview
- 4.3 Cards and content containers
- 4.4 Forms and input controls
- 4.5 Data tables and information display
- 4.6 Feedback and overlays
- 4.7 Charts, reports, and specialized modules
- 4.8 Account, administration, and settings
- 4.9 Extended component and element reference

## 4. Component catalog: available patterns, not a shopping list

Use existing project components first. The lists below describe the available component vocabulary; they do not mean a page should contain all of them.

### 4.1 Application structure and navigation

- App shell, page shell, main content, content container, responsive container
- Header, topbar, footer, sidebar, collapsible sidebar, mobile drawer
- Primary navigation, secondary navigation, nested menu, menu group, menu item
- Breadcrumb, tabs, vertical tabs, segmented navigation, pagination, stepper
- Page title, page actions, section heading, section description

### 4.2 Dashboard and data overview

- KPI/metric card, statistic summary, trend indicator, progress indicator
- Recent activity, recent transaction, upcoming event, task summary
- Quick action, insight panel, report summary, dashboard widget
- Chart panel, table panel, activity feed, status overview

Only use metrics that are real or explicitly identified as sample/demo values. A dashboard does not automatically need four statistic cards, a chart, and a table.

### 4.3 Cards and content containers

- Basic card, information card, profile card, document card, event card, task card
- Card header, card body, card footer, card actions
- List container, detail panel, section panel, expandable panel

Do not wrap every piece of content in a card. Use plain sections, headings, lists, and table rows when those are more appropriate.

### 4.4 Forms and input controls

- Form, fieldset, form section, form row, field label, helper text, validation message
- Text input, textarea, password, email, number, telephone, search, masked input
- Checkbox, radio group, switch, select, multi-select, autocomplete, combobox, tag input
- Date picker, time picker, date-time picker, range picker
- File input, upload zone, image picker, signature pad
- Input group, prefix/suffix, character count, form actions, multi-step form

Use explicit labels. Do not use placeholder text as the only label. Do not add input icons, prefixes, or suffixes unless they improve recognition or input behavior.

### 4.5 Data tables and information display

- Table, data grid, table toolbar, filter panel, search field, sort control
- Column selector, row selection, bulk action, row action, pagination, page-size selector
- Status badge, tag, chip, avatar, avatar group, key-value list, description list
- Timeline, activity history, progress bar, rating, metadata

Choose columns around the user's decisions. Avoid decorative columns, duplicate information, and meaningless row actions.

### 4.6 Feedback and overlays

- Alert, toast, snackbar, notification center, notification item
- Modal, confirmation dialog, drawer, popover, tooltip, dropdown, context menu
- Loading indicator, spinner, skeleton, empty state, error state, success state
- Confirmation, validation feedback, offline state, permission-denied state

Use the least disruptive feedback pattern that adequately communicates the state. Do not turn every action into a modal or toast.

### 4.7 Charts, reports, and specialized modules

- Line, area, bar, stacked bar, column, pie, donut, scatter, heatmap, funnel, gauge
- Chart legend, tooltip, filter, drilldown, export action
- Report viewer, report builder, print preview, PDF/Excel export
- Calendar, agenda, timeline, Gantt, kanban, workflow, approval history
- File manager, PDF viewer, media gallery, map, QR scanner, signature capture

A visualization must answer a real question. Use a sentence or table when it communicates the information more clearly than a chart.

### 4.8 Account, administration, and settings

- User profile, account menu, user directory, role selector, permission matrix
- Login, registration, password reset, OTP verification, session management
- User/role/organization/member management, audit log, activity log
- System settings, appearance settings, notification settings, access settings

Only expose administrative controls that match the current user's role and the actual product features.

### 4.9 Extended component and element reference

This extended index consolidates the component vocabulary discussed for the SIM/admin-dashboard use case. It is a reference for discovery and reuse, **not a requirement to place every item on a screen**. Prefer an existing project component; build only what the current workflow needs.

**Layout and structure:** app shell, dashboard shell, admin layout, main content, content wrapper, container, fluid container, grid, flex row/column, split pane, multi-column layout, section, subsection, panel, divider, spacer, sticky region, fixed region, fullscreen region, responsive container, safe-area container.

**Navigation:** navbar, top navigation, sidebar, mini sidebar, collapsible sidebar, nested navigation, mega menu, menu group, menu item, submenu, breadcrumb, tabs, vertical tabs, pill navigation, segmented navigation, navigation drawer, bottom navigation, mobile navigation, pagination, stepper, wizard navigation, anchor navigation, back navigation.

**Dashboard and overview:** dashboard header, KPI/metric, summary, statistic, comparison, trend, progress, performance indicator, quick action, quick link, insight panel, recent activity, recent transaction, recent user, upcoming event, task overview, calendar overview, status overview, dashboard widget, customizable widget grid, report summary.

**Cards and content surfaces:** basic card, statistic card, analytics card, profile card, user card, information card, product card, document card, notification card, activity card, event card, schedule card, task card, report card, chart card, image card, video card, expandable card, collapsible card, card header, card body, card footer, card action.

**Text and typography:** display text, heading, subheading, paragraph, body text, caption, overline, label, helper text, description, metadata, blockquote, inline code, code block, rich text, markdown viewer, text highlight, link, external link, truncated text, read-more control.

**Actions:** primary, secondary, tertiary, outline, ghost, text, link, icon, floating action, split, dropdown, toggle, grouped, loading, disabled, block, submit, reset, save, cancel, confirm, delete, edit, copy, download, upload, print, share, refresh, expand, collapse, fullscreen buttons.

**Forms and selection:** form, fieldset, form section, form row, form column, field label, text input, textarea, password, email, number, search, URL, telephone, hidden, read-only, masked, currency, percentage, OTP, PIN, input group, prefix, suffix, floating label, character counter, word counter, checkbox, checkbox group, radio, radio group, switch, toggle, native select, custom select, searchable select, multi-select, combobox, autocomplete, listbox, dual listbox, transfer list, segmented control, tag selector, tree select, cascading select, color picker, rating input, repeater field, conditional field, multi-step form.

**Date and time:** date picker, date range picker, time picker, time range picker, date-time picker, calendar picker, month picker, year picker, week picker, schedule picker, timezone selector, duration input, countdown, clock, calendar grid, calendar toolbar, calendar event, agenda, month view, week view, day view, list view.

**Tables and data grids:** simple table, data table, data grid, responsive table, expandable table, nested table, editable table, selectable table, tree table, pivot table, master-detail table, table header/body/footer, row, cell, column, column selector, column resizing, column reordering, sorting, multi-sort, row selection, bulk selection, bulk action, inline edit, row expansion, row action, filter builder, filter chip, saved filter, table search, pagination, page-size selector, sticky header, fixed column, virtual scroll, export/import, empty/loading table state.

**Charts and visualization:** line, area, bar, stacked bar, horizontal bar, column, pie, donut, radar, polar, scatter, bubble, heatmap, treemap, sunburst, funnel, waterfall, candlestick, box plot, histogram, gauge, radial, progress, sparkline, mixed chart, comparison, timeline, Gantt, Sankey, flowchart, organizational chart, hierarchy chart, network graph, legend, tooltip, toolbar, filter, zoom, drilldown, export.

**Data display:** badge, status badge, state indicator, tag, chip, pill, avatar, avatar group, icon, list, ordered list, unordered list, description list, definition list, key-value list, timeline, activity timeline, history timeline, progress bar, circular progress, progress ring, rating, star rating, counter, number display, data label, data value, user presence, online/offline indicator.

**Overlay and feedback:** modal, dialog, confirmation dialog, alert dialog, fullscreen dialog, drawer, side drawer, bottom drawer, popover, tooltip, hover card, dropdown overlay, context menu, command palette, lightbox, image viewer, file preview, PDF preview, video modal, search overlay, sheet, floating panel, alert, inline alert, banner, toast, snackbar, notification center, notification list, notification item, spinner, skeleton, page loader, progress loader, overlay loader, empty state, error state, success state, offline state, no-results state, maintenance state, 404/403/500 state.

**Files and media:** file input, file upload, multi-file upload, drag-and-drop upload, file manager, file explorer, file browser, file list, file grid, file card, file preview, file details, file metadata, upload progress, upload queue, download manager, image upload, image preview, image cropper, image editor, image gallery, image lightbox, image zoom, avatar upload, audio player, video player, PDF viewer, document viewer, spreadsheet viewer, document editor, media gallery, QR generator, QR scanner, barcode scanner, signature pad.

**Search and filtering:** global search, search bar, search overlay, search suggestions, autocomplete, search history, recent searches, advanced search, faceted search, result list, result item, filter panel, filter sidebar, filter dropdown, filter chips, filter builder, saved filters, sort selector, search pagination.

**Account, administration, and security:** user profile, profile header, profile details, profile settings, account settings, account preferences, user menu, user dropdown, user list, user directory, user activity, role selector, role badge, permission matrix, access control, login, registration, forgot password, reset password, change password, two-factor authentication, OTP verification, email verification, session management, active sessions, trusted devices, security settings, audit log, access log, change history.

**Workflow and collaboration:** kanban board, kanban column, kanban card, task board, task list, task detail, Gantt view, workflow builder, workflow step, approval flow, approval step, approval history, activity feed, comment section, comment thread, discussion panel, mention input, reaction button, sortable list, reorderable items, resizable panel, accordion, disclosure panel, command menu, keyboard shortcuts, undo/redo, autosave indicator.

**Maps and location:** interactive map, map marker, marker cluster, map popup, map tooltip, map controls, map toolbar, map layers, layer selector, location search, address autocomplete, geolocation indicator, route display, route planner, distance indicator, location picker, coordinate input, geofence, polygon, map legend.

**Rich content and reports:** rich text editor, editor toolbar, WYSIWYG editor, markdown editor, code editor, HTML editor, JSON editor, rich text viewer, document composer, email composer, comment editor, emoji picker, link preview, embed preview, code snippet, syntax highlighting, table editor, report dashboard, report builder, report viewer, report preview, report parameters, report summary, print preview, print layout, PDF export, Excel export, CSV export, document template, document generator, invoice template, receipt template, certificate template, official letter template, QR verification, document approval.

**Utility and customization:** tooltip, popover, accordion, carousel, slider, range slider, image slider, infinite scroll, lazy loading, scroll-to-top, scroll indicator, sticky element, fullscreen toggle, theme switcher, dark-mode toggle, language switcher, timezone switcher, currency switcher, color-theme picker, layout switcher, density switcher, font-size control, accessibility toolbar, keyboard-shortcut guide, help widget, feedback widget, support widget, guided tour, onboarding flow.

**Responsive and mobile:** mobile header, mobile sidebar, mobile drawer, mobile menu, mobile search, mobile action sheet, touch menu, swipe gesture, pull-to-refresh, responsive table, responsive card grid, responsive form, responsive modal, responsive chart, sticky mobile footer, mobile floating action button.

**States and accessibility:** default, hover, focus-visible, active, selected, disabled, loading, pending, success, error, warning, empty, expanded, collapsed, read-only, validation, offline, permission-denied, focus indicator, skip link, ARIA label, screen-reader text, keyboard navigation, focus management, focus trap, accessible dialog, accessible dropdown, reduced motion, high contrast, touch target, color contrast, semantic HTML.
