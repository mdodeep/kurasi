# Documentation style guide

This guide defines defaults for documentation in projects that do not have a more specific style guide. Project-specific conventions and explicit user instructions take precedence when they are compatible with accuracy, safety, and accessibility.

## 1. Core principles

1. **Clarity:** make the meaning easy to understand on the first read.
2. **Accuracy:** describe observed or documented behavior. Do not guess.
3. **Consistency:** use the same terms, formatting, and conventions for the same concepts.
4. **Findability:** organize content so readers can locate the answer they need.
5. **Usability:** give enough context to complete a task, verify the result, and recover from common failures.
6. **Accessibility:** use semantic structure, descriptive links, meaningful alternatives for media, and readable formatting.
7. **Maintainability:** keep instructions close to the feature or workflow they describe and avoid unnecessary duplication.

## 2. Audience, language, and voice

- Identify the intended reader: end user, administrator, developer, operator, contributor, or maintainer.
- Use the language requested by the project or the target document. Use standard US English for English documentation unless the project specifies another locale.
- Use a professional, direct, respectful tone. Be helpful without sounding promotional or overly familiar.
- Address the reader as "you" when direct instructions improve clarity. Use "we" only when it refers to the project team or a real maintainer action.
- Prefer present tense for current behavior and imperative verbs for instructions.
- Prefer active voice when the actor is known and relevant. Use passive voice when the actor is unknown, irrelevant, or when the affected object is the subject.
- Use contractions only when they fit the established voice. Do not force a conversational tone into formal policies or reference material.
- Avoid slang, idioms, jokes, marketing language, and exaggerated claims unless the audience and document purpose justify them.
- Do not use "please" repeatedly as a substitute for clear, respectful instructions. It is not prohibited when natural.
- Explain unfamiliar jargon at first use. Keep standard technical terms when replacing them would reduce precision.

## 3. Sentence and paragraph style

- Put the main point or action near the beginning of the sentence.
- Keep one primary idea per sentence where practical. Combine related details when splitting them would make the explanation choppy.
- Use concrete subjects and specific verbs.
- Remove filler such as "in order to" when "to" is sufficient, but preserve wording that contributes real nuance.
- Avoid repeated introductions such as "It is important to note that" when the information can be stated directly.
- Avoid unsupported superlatives, vague praise, and promotional claims.
- Vary sentence length naturally. Do not force every sentence to be short or every paragraph to have the same shape.
- Use paragraphs to group related ideas. Split a paragraph when it changes topic, purpose, or procedural phase.
- Do not add a summary or upbeat conclusion when the document already ends with the required information.

## 4. Headings and information architecture

- Use sentence case for headings unless the project has an established alternative.
- Make headings specific and meaningful out of context. Prefer "Configure database access" over "Configuration" when the section is procedural.
- Use a single top-level `#` title for a standalone document. Do not skip heading levels to obtain a visual size.
- Keep heading depth as shallow as the content allows. Split a long page when it has too many unrelated topics.
- Order content by reader need: overview, prerequisites, procedure or explanation, verification, troubleshooting, and related resources as appropriate.
- Avoid empty sections, duplicate introductions, and headings that exist only to create visual rhythm.
- Use the repository's existing navigation, sidebar, and index conventions.

## 5. Procedures and steps

- Introduce a sequence with a complete sentence that explains the goal.
- Use numbered steps when order matters. Use bullets when order does not matter.
- Start action steps with an imperative verb when appropriate: "Install the package", "Open the settings file", or "Run the test suite".
- State conditions and prerequisites before the action they affect.
- Identify the environment or working directory when it matters, such as a terminal, project root, cloud console, or operating system.
- Separate optional steps from required steps and label them clearly.
- Show expected results after important steps so readers can confirm progress.
- Include rollback or recovery guidance when an instruction can fail or cause a consequential change.

## 6. Lists, tables, and callouts

- Use bullets for unordered items, requirements, options, and short collections.
- Use numbered lists for ordered procedures or ranked items where order is meaningful.
- Keep list items grammatically parallel when practical.
- Use tables for comparisons, field definitions, compatibility matrices, or compact structured data.
- Do not use a table for long prose, a simple short list, or layout alone.
- Give tables a clear header row. Keep cells concise and avoid nesting long lists inside cells.
- Use note, warning, and tip callouts only when they add meaningful context.
- Reserve warnings for data loss, security exposure, irreversible operations, or other material risks.

## 7. Formatting and punctuation

- Use Markdown syntax consistently with the repository's renderer and lint configuration.
- Use `code font` for filenames, directory paths, commands, command options, environment variables, code identifiers, package names, and literal values.
- Use fenced code blocks for multi-line examples and specify the language when known, such as `bash`, `json`, `yaml`, `python`, or `text`.
- Keep code examples copyable. Do not include shell prompts such as `$` unless the project convention requires them.
- Use bold for UI labels or important terms only when it improves scanning. Do not bold every key noun or entire paragraphs.
- Use italics sparingly for emphasis or defined terms.
- Use standard punctuation for the document's locale. Avoid decorative punctuation and repeated exclamation marks.
- Use the serial comma in English unless the project has a different established convention.
- Use unambiguous dates. Prefer ISO 8601 (`2026-11-20`) for technical data, filenames, changelog metadata, and machine-readable contexts. Use the project's established human-readable date format in prose.
- Wrap prose at the repository's configured line length when one exists. An 80-character wrap is a reasonable default for plain Markdown, but do not force-wrap paragraphs if the project uses unwrapped Markdown. Do not wrap long URLs, tables, or code blocks in ways that damage readability or copyability.

## 8. Code, commands, and configuration examples

- Verify commands and options against the implementation, `--help` output, scripts, or official documentation for the exact version in use.
- State prerequisites, working directory, operating system, shell, and required permissions when these affect the result.
- Use realistic, descriptive variable and resource names. Avoid `foo`, `bar`, and `xxx` unless the example is specifically about placeholder syntax.
- Mark required substitutions clearly, for example `YOUR_API_TOKEN`, `PATH_TO_FILE`, or `[project-name]`. Explain what the reader must replace.
- Never include real credentials, private keys, personal data, production tokens, or private endpoints.
- Label illustrative output as example output. Do not present invented output as something verified from a real run.
- Keep examples minimal but complete enough to work in the stated context.
- Explain destructive commands before showing them. Prefer a preview or dry-run option when the tool supports one.
- Keep code comments in the code's language and style; this documentation skill does not govern source-code comment generation.

## 9. UI elements, links, and navigation

- Put literal interface labels in **bold** when the reader must find or select that exact label. Use `code` for keyboard keys, selectors, paths, and command names.
- Describe the action and destination in link text. Prefer "Configure project permissions" over "Click here" or "Read more".
- Use relative links for files within the same documentation repository when appropriate.
- Verify case-sensitive paths and heading anchors. Avoid links that depend on a page's current title if the documentation system supports stable anchors.
- Do not add navigation entries for pages that do not exist.
- Distinguish external links from internal documentation when that distinction matters to the reader.
- For screenshots, ensure the image shows the current interface and provide alt text that conveys the useful information. Do not use alt text to repeat the surrounding paragraph.

## 10. Images, diagrams, and other media

- Add media only when it explains a workflow, architecture, state, or result more effectively than text alone.
- Provide concise, meaningful alt text for informative images. Use empty alt text for purely decorative images when the format supports it.
- Keep source files for diagrams where practical and document how to regenerate them if the diagram is generated.
- Label diagrams with meaningful titles and explain non-obvious symbols.
- Use readable contrast, text size, and line weight in diagrams. Do not encode meaning through color alone.
- Avoid outdated screenshots, generic stock imagery, and decorative illustrations unrelated to the product.

## 11. Naming and terminology

- Use the official product, feature, command, and package names exactly as defined by the project.
- Use lowercase ASCII filenames with hyphens between words unless the repository has another convention.
- Keep terminology stable across pages. Do not rotate synonyms merely to avoid repeating a precise term.
- Define abbreviations at first use when readers may not know them. Keep common domain abbreviations when the audience expects them.
- Use "must" for requirements, "must not" for prohibitions, "should" for recommendations, and "may" for permission or possibility. Do not use these terms interchangeably.
- Preserve case-sensitive identifiers and literal UI text exactly.

## 12. Localization

- Preserve meaning, warnings, constraints, and technical detail when translating.
- Adapt dates, numbers, currency, address formats, and examples to the target locale where appropriate.
- Do not translate commands, code identifiers, environment variables, package names, filenames, API fields, or literal product labels unless they have an official localized form.
- Avoid literal translations of idioms. Use a natural equivalent or explain the meaning plainly.
- Keep links and code examples valid after translation.
- Follow the project's language selector, directory, and filename convention for translated pages.

## 13. Documentation accessibility

- Use semantic heading order and meaningful section titles.
- Ensure links remain understandable when read out of context.
- Provide text alternatives for informative images and diagrams.
- Use table headers and simple table structures. Avoid tables that require visual position alone to understand relationships.
- Do not rely on color, shape, position, or font styling as the only way to convey meaning.
- Make code blocks, tables, and embedded content usable at narrow viewport widths.
- Use descriptive titles for pages and meaningful labels for navigation items.

## 14. Review checklist

Before publishing, check the following:

- [ ] The document has a clear audience and purpose.
- [ ] The structure follows the reader's task or information need.
- [ ] Technical facts, commands, paths, defaults, and examples have evidence.
- [ ] Prerequisites and important risks appear before the affected steps.
- [ ] Terminology and tone match the project.
- [ ] Headings, lists, tables, and code fences are valid and consistent.
- [ ] Links and media paths are verified or explicitly marked unverified.
- [ ] Images and diagrams have appropriate text alternatives.
- [ ] No private information, real credentials, unsupported claims, or disguised placeholders are present.
- [ ] The documentation build, lint, or other applicable checks have been run and reported accurately.


## 10. Visual structure for documentation interfaces

When documentation is rendered through a website or documentation portal, keep its visual hierarchy purposeful without turning every paragraph into a card or callout.

- Use the site's established documentation theme and navigation before introducing custom styling.
- Let headings, typography, spacing, lists, tables, code blocks, diagrams, and page navigation provide the primary structure.
- Reserve callouts for real notes, warnings, prerequisites, or important constraints. Do not label ordinary paragraphs with decorative badges.
- Do not wrap every section, paragraph, example, or metadata item in a bordered panel. Use a bounded surface only when grouping, emphasis, or interaction requires it.
- Keep code blocks readable and copyable. Do not add unrelated backgrounds, shadows, or animation that reduce contrast or distract from code.
- If the task includes a custom docs-site interface, use `kurasi-ui` for design craft and `kurasi-human` for accessibility; preserve the information architecture and factual requirements defined by this skill.
