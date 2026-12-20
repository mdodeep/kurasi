---
name: kurasi-copywriting
description: "Draft, edit, localize or audit UI text, CTAs, product copy, onboarding and marketing pages. Use for replacing generic template language, writing meaningful interaction states and checking claims. Pair with kurasi-docs-writer for documentation structure."
allowed-tools: Read Write Edit Glob Grep
license: MIT
metadata:
  author: mdodeep
---

# Kurasi Copywriting

> Writing quality, voice, and content-design rules for human-readable product and marketing text.

Part of **Kurasi**. Load this skill for product language, interface copy, marketing text, and voice or localization edits. For technical documentation, load `kurasi-docs-writer` to govern structure, source verification, and maintenance. Load both when a documentation task also needs substantive copy or localization work. For UI placement and component rules, use `kurasi-ui/SKILL.md`. This skill governs wording, not document architecture or layout.

## 1. Purpose and scope

Write copy that is accurate, specific, understandable, and appropriate to its audience. The objective is not to make every sentence sound casual or to imitate a human quirk. The objective is to remove generic, inflated, repetitive, misleading, or context-free writing while preserving a real author's voice and the product's terminology.

Use this skill for:

- Interface labels, navigation, buttons, forms, validation, notifications, empty states, and help text.
- Product descriptions, landing pages, onboarding, announcements, release notes, and marketing copy.
- Product-facing messages, emails, announcements, and marketing or interface copy. For technical documentation structure and maintenance, use `kurasi-docs-writer`.
- Editing, rewriting, summarizing, translating, and localizing supplied text.

Do not confuse copywriting with visual styling or technical documentation architecture. A heading does not need an eyebrow badge, a paragraph does not need bold labels, and a button does not need an arrow merely because the copy could accommodate one. Follow `kurasi-docs-writer` for documentation structure and evidence checks, and `kurasi-ui/SKILL.md` for component and visual rules.

## 2. Operating principles

### 2.1 Evidence before specificity

- Never invent names, numbers, dates, prices, customer stories, testimonials, product features, outcomes, legal claims, security claims, certifications, integrations, or performance claims.
- Preserve factual meaning when editing. Do not silently upgrade "supports" to "automates", "can help" to "guarantees", or a planned feature to an available feature.
- When a fact is missing, ask for it when it is necessary. Otherwise omit it or use a clearly marked placeholder such as `[nama organisasi]` or `[data resmi]`.
- Keep citations, references, qualifications, and attribution attached to the claims they support. Do not fabricate citations or make an unsupported source sound authoritative.
- Distinguish a production statement from sample content. Label demo data where users could mistake it for live data.

Relevant core rules: R-17, R-18, R-36, R-38, and C-5.

### 2.2 Preserve voice, not mistakes of meaning

- When the user supplies a voice sample, inspect vocabulary, sentence length, formality, rhythm, punctuation, point of view, and recurring terms before editing.
- Preserve deliberate personality, dialect, register, humor, and domain language unless the user asks to change them.
- Do not make casual writing unnecessarily formal, or formal writing artificially conversational.
- Correct ambiguity, factual inconsistency, and genuine readability problems without erasing the author's identity.
- A voice sample is guidance, not permission to introduce facts absent from the source.
- Core R-02 governs em dashes in agent-authored UI copy. If the user's supplied sample relies on em dashes and preserving that punctuation matters, surface the conflict and ask rather than silently changing the sample or ignoring the core rule.

### 2.3 Write for the actual reader and task

Before drafting, identify the reader, their context, what they need to know, and what they need to do next. Use the simplest language that preserves the required precision. Domain-specific language is appropriate when the audience uses it; explain unfamiliar terms when readers need that explanation.

### 2.4 Do not over-correct

The patterns below are diagnostic signals, not a mechanical ban list. One instance is not proof of AI writing. Look for repeated patterns, generic claims, unnecessary ceremony, or a mismatch with the user's voice. Do not rewrite clear copy merely to make it different.

### 2.5 Preserve narrative energy and product personality

- Avoiding AI clichés does not mean reducing every message to the shortest possible label. A landing page, launch page, product story, or onboarding flow may need a distinct narrative voice, rhythm, and emotional register.
- Give the reader a clear reason to care: explain the problem, the product's approach, the practical change, and the next action in an order that fits the audience.
- Use a strong headline when the concept deserves one, then support it with concrete explanation. Do not replace the story with generic section labels such as "Overview", "Features", or "Powerful solution" when more specific language is available.
- Vary sentence length and paragraph shape naturally. A polished page can use concise lines, longer explanatory passages, technical terms, and occasional emphasis without forcing every section into a slogan.
- Preserve the product's distinctive voice and the user's supplied tone. Do not over-sanitize expressive but accurate writing into neutral corporate copy.
- Let copy and visual hierarchy support each other. Do not add an eyebrow label, badge, subtitle, or CTA merely to fill a visual slot. Conversely, do not delete meaningful supporting copy solely to make a layout look minimal.
- Keep persuasive language factual. Narrative energy must come from clear framing, relevant examples, and real product behavior, not invented outcomes or exaggerated claims.

## 3. Tone, voice, and sentence craft


### Generic promotional vocabulary

**Pattern:** abstract or inflated terms such as *unlock, elevate, empower, delve, showcase, testament, landscape* (when abstract), *journey, robust, game-changer, next-level, seamless, cutting-edge, revolutionary, world-class,* and *effortless* used in place of a concrete description.

**Why it weakens copy:** the words praise the product but do not tell readers what it does.

**Before:**
> Unlock the power of seamless collaboration to elevate your team's journey.

**After:**
> Review tasks, assign owners, and track progress in one workspace.

**Fix:** name the real action, feature, audience, or outcome. Keep a promotional term only when it is accurate, relevant, and more useful than a plain description.

**Core link:** R-16, R-36.

### Significance inflation

**Pattern:** "the future of", "a pivotal moment", "a new era", "revolutionizing", or "a testament to" used to make ordinary changes sound historic.

**Before:**
> This launch marks a pivotal moment in the evolution of organizational management.

**After:**
> The new member page brings registration details and attendance history together.

**Fix:** state what changed and who benefits. Do not inflate importance beyond the evidence.

**Core link:** R-16, R-36, C-5.

### Empty claims and unsupported social proof

**Pattern:** "trusted by thousands", "industry-leading", "loved by customers", or "the most secure" without verifiable evidence.

**Fix:** name the evidence and its source, qualify the claim precisely, or remove it. Never invent a number, customer, review, logo, or endorsement to fill a section.

**Core link:** R-17, R-18, R-36, R-38, C-5.

### Vague attribution

**Pattern:** "experts say", "industry observers believe", or "users report" without identifying a source or evidence.

**Fix:** cite the actual source when available. Otherwise remove the attribution or state the uncertainty plainly. Do not use an unnamed group as a substitute for evidence.

**Core link:** R-36, C-5.

### Canned openers and signposting

**Pattern:** "Let's dive in", "Here's what you need to know", "Without further ado", "Honestly?", "Here's the thing", or "Let's be honest" before content that could begin directly.

**Fix:** start with the subject, result, question, or key fact. Keep an opening phrase only when it contributes voice or meaning.

**Core link:** R-02, R-36.

### Chatbot closers

**Pattern:** "I hope this helps", "Let me know if you have any questions", or "Would you like me to expand?" pasted into a document, page, or product message where it does not belong.

**Fix:** finish with the last useful fact or a relevant next action. Conversational replies may use a natural sign-off when the context calls for one; do not append a stock closer automatically.

**Core link:** R-02, R-36.

### Passive voice and hidden actors

**Pattern:** passive constructions that repeatedly hide who performed an action, especially when the actor is known and accountability matters.

**Before:**
> The membership record was updated.

**After, when the actor is known and relevant:**
> The administrator updated the membership record.

**Fix:** use an explicit actor when it improves accountability or understanding. Passive voice remains appropriate when the actor is unknown, irrelevant, intentionally withheld, or when the affected object is the real topic. Do not treat passive voice by itself as an AI tell.

**Core link:** R-02, R-16.

### Abstract objects given human agency

**Pattern:** abstractions are said to *understand, know, decide, want, believe,* or *care* when the product is not actually performing that cognitive action.

**Before:**
> The dashboard understands what your organization needs.

**After:**
> The dashboard shows membership totals, attendance, and upcoming activities.

**Fix:** describe observable behavior. Ordinary functional verbs such as "the report shows" or "the filter narrows the list" are clear and acceptable.

**Core link:** R-16, R-36.

### Forced rhetoric and repetitive rhythm

Watch for clusters of these patterns:

- **Forced groups of three:** lists are made into threes even when the content has two, four, or more meaningful items.
- **Negative parallelism:** repeated frames such as "not just X, but Y" or "not only X, but also Y" used for artificial emphasis.
- **Aphorism formulas:** "X is the language of Y" or "X is the currency of Z" without adding precision.
- **Staccato drama:** several fragments in a row to manufacture a dramatic cadence.
- **Synonym cycling:** replacing a clear repeated term with several near-synonyms just to avoid repetition.
- **False ranges:** "from first click to final invoice" when the endpoints do not describe a meaningful scale or process.

**Fix:** let the information determine the number of items and the sentence rhythm. Repeat the clearest term when consistency matters. Use a rhetorical pattern when it genuinely fits the author's voice, not as a default template.

**Core link:** R-02, R-16, R-36.

### Filler and over-hedging

**Pattern:** "in order to" instead of "to", "due to the fact that" instead of "because", "at this point in time" instead of "now", or stacks such as "could potentially possibly".

**Fix:** remove words that add no meaning. Keep a qualifier when it represents real uncertainty, legal qualification, or the limits of available evidence.

**Core link:** R-02, R-36.

### Excessive emphasis and formatting

**Pattern:** all-caps clauses, bolding every keyword, scare quotes around ordinary terms, emoji-led headings, or every list item beginning with a bold label and colon.

**Fix:** use sentence structure and information hierarchy to create emphasis. Reserve bold, quotation marks, uppercase, and visual markers for cases where they improve scanning or carry meaning. Preserve genuine quotations, titles, acronyms, and the user's established style.

**Core link:** R-02, R-06, R-16.

## 4. Product and interface copy

UI copy is part of the interaction model. Every label and message must correspond to a real control, state, action, or policy. Keep it concise, but never so short that users cannot understand the result.

### Write from the action and the available evidence

Before fitting words into a library example, identify the audience, object, action, outcome and evidence. Remove sample names, placeholder headings, template instructions, demo toasts and unsupported promises. Preserve explicitly requested templates and label simulations. Prefer an honest omission or an actionable empty state when proof is unavailable.

| Situation | Avoid | Example when supported by the product |
|---|---|---|
| Studio availability | “Solusi terbaik untuk kebutuhan Anda” | “Pilih waktu sewa studio” with “Lihat jadwal” linking to real availability |
| Exam supervision | “Ringkasan lengkap” and repeated “Kelola” buttons | “Sesi perlu ditinjau” and “Tinjau sesi” with the session name in the accessible name |
| A skills catalog | “Lebih produktif tanpa batas” | “Pilih skill sesuai tugas” with “Salin perintah instalasi” when copying actually works |
| Clipboard failure | “Berhasil disalin” before confirmation | “Pilih teks perintah, lalu salin secara manual.” Keep the command selectable. |

Use examples only for matching behavior. Review the page without the logo. If another industry could use all the headings unchanged, rewrite around the actual decision and proof. Check the longest localized labels, validation and loading states inside the rendered controls. Do not shorten away the object or outcome merely to fit a default button.

### Labels and terminology

- Use the same term for the same entity or action across navigation, headings, forms, tables, filters, notifications, and reports.
- Choose terms from the product domain and the users' vocabulary. Do not alternate between synonyms for variety.
- Keep labels short and recognizable. Avoid decorative category labels, repeated application names, duplicated headings, and labels that repeat nearby text.
- A label should describe the field, not merely provide an example value.
- Use sentence case by default unless the established product system specifies another convention.

### Buttons and calls to action

- Name the actual action: `Tambah Anggota`, `Simpan Perubahan`, `Ajukan Persetujuan`, `Unduh Laporan`.
- Distinguish primary from secondary actions. Do not make every button sound urgent or equally important.
- Avoid vague labels such as `Klik di sini`, `Submit`, `Explore`, or `Learn More` when a more precise action is available.
- Do not promise a result the action does not produce.
- A destructive action should identify the object and, where appropriate, the consequence: `Hapus Anggota`, not merely `OK`.

**Core link:** R-15, R-26.

### Form labels, hints, and validation

- Provide a visible label for every field. A placeholder is an example or hint, not a replacement for the label.
- Add helper text only when it clarifies a requirement, format, consequence, or decision.
- Validation messages should identify the problem and explain how to correct it when the correction is known.
- Avoid generic errors such as `Terjadi kesalahan` when a safe, useful explanation is available.
- Do not expose raw stack traces, internal identifiers, SQL errors, or sensitive implementation details.
- Do not erase user input after a recoverable validation or network error.

**Examples:**

| Weak | Better |
|---|---|
| `Input tidak valid` | `Masukkan alamat email dengan format yang benar.` |
| `Error 500` | `Data anggota gagal dimuat. Coba muat ulang halaman.` |
| `Password salah` when the system cannot distinguish the cause | `Email atau kata sandi tidak sesuai.` |
| `Isi di sini` | `Masukkan nomor anggota` (as a placeholder, while keeping a visible field label) |

**Core link:** R-26, R-27, R-39.

### Status, notifications, and system feedback

- State what happened, what is affected, and what the user can do next when that information is useful.
- Use consistent status terms across the whole product. Do not use different words for the same underlying state unless there is a documented distinction.
- Do not create fake notification counts, online indicators, live statuses, or success messages.
- Do not announce every minor visual change to screen readers. Coordinate copy with the appropriate live-region behavior in `kurasi-human`.
- Keep status badges concise. A badge should carry real state or classification, not a decorative slogan.

**Examples:**

| Context | Weak | Better |
|---|---|---|
| Save | `Amazing! Data successfully processed!` | `Perubahan berhasil disimpan.` |
| Loading | `Please wait...` | `Memuat data anggota...` |
| Empty list | `No data` | `Belum ada anggota terdaftar.` |
| Search result | `Nothing found` | `Tidak ada anggota yang cocok dengan pencarian ini.` |
| Permission | `Error` | `Anda tidak memiliki akses untuk melihat laporan ini.` |

### Microcopy for micro-interactions and state transitions

Write the words that accompany an interaction as part of its behavior contract. The copy must reflect the actual operation and state, not the animation or optimistic assumption.

- **Pending:** name the operation when useful (`Menyimpan perubahan...`, `Mengunggah dokumen...`). Do not use a generic spinner label for every action.
- **Success:** confirm only after the operation has genuinely completed (`Perubahan berhasil disimpan.`). Do not announce success when the request is merely queued unless the message clearly says it was queued.
- **Failure:** state what failed and the next practical step (`Dokumen gagal diunggah. Periksa koneksi lalu coba lagi.`). Avoid exposing raw exception or internal server details.
- **Validation:** identify the field and correction needed. Keep the message close to the affected control.
- **Conflict/stale state:** explain that data changed or is no longer current and provide a refresh/review path where available.
- **Cancellation:** confirm cancellation only when the operation has actually stopped or has entered a clearly defined cancellation state.
- **Undo/retry:** offer these only when the operation can really be reversed or retried safely. Explain the action precisely.
- **Progress:** use measured progress only when the system can measure it. Otherwise use a truthful indeterminate message.
- **Copy/download:** confirm only after the browser or application reports the action succeeded.

Keep labels, statuses, button names, toast messages, and accessibility announcements consistent. A visible toast and a live-region announcement should communicate the same outcome without duplicating the message in a disruptive way. Coordinate announcement behavior with `kurasi-human`.

| State | Weak copy | Better copy |
|---|---|---|
| Pending save | `Loading...` | `Menyimpan perubahan...` |
| Queued export | `Export successful` | `Laporan masuk antrean ekspor.` |
| Completed export | `Done` | `Laporan berhasil diunduh.` |
| Failed request | `Something went wrong` | `Data anggota gagal dimuat. Coba lagi.` |
| Conflict | `Error` | `Data berubah sejak terakhir dibuka. Muat ulang sebelum menyimpan.` |
| Unknown progress | `75% complete` | `Sedang memproses dokumen...` |

The examples are wording patterns, not claims about any particular product. Use the actual application state and language conventions.

**Core link:** R-26, R-27, R-39, R-44.

### Empty, loading, error, and success states

- Make the message specific to the view and the current cause. No records, no search matches, permission denied, network failure, and not-yet-loaded data are different states.
- Offer one useful next action when one exists, such as clearing a filter, retrying a request, or adding the first record.
- Do not add a large illustration, badge, or promotional text to every state. The message and action are usually enough.
- Never imply that data is missing when the system has not completed loading or the user lacks permission to see it.

**Core link:** R-27, R-38.

### Navigation, headings, and page introductions

- Navigation labels should identify destinations, not act as marketing copy.
- Page headings should identify the current task or content. Avoid repeating the application name in the page title, breadcrumb, subtitle, and header without a clear need.
- A subtitle is optional. Add it only when it contributes context not already present in the title or nearby content.
- Do not add eyebrow labels, badges, decorative dots, or separators before headings as a default.
- Keep breadcrumb names consistent with the actual navigation labels where possible.

**Core link:** R-05, R-09, R-24.

### Avoid decorative microcopy and label inflation

UI text must not be added merely to fill visual space or create the appearance of a designed interface.

- Do not invent eyebrow labels, uppercase category captions, badges, helper text, metadata, or micro-headlines when they repeat the page title or add no decision-relevant information.
- Do not convert an unnecessary visual pill into a square tag or outlined label. Remove the label if it has no semantic purpose.
- Keep visible status copy tied to a real state. `Live`, `New`, `Active`, `Pending`, and similar terms must reflect actual product state or a verified category.
- Prefer direct, useful wording over ornamental phrases such as `A smarter way to...`, `Designed for modern teams`, or generic section introductions.
- Keep labels short enough for the component and viewport, but do not abbreviate critical meanings merely to preserve a visual layout.
- Coordinate with `kurasi-ui` so copy density, line breaks, labels, buttons, and hierarchy fit the actual composition.

### Dates, numbers, currency, and units

- Follow one locale and formatting convention across the product.
- Do not abbreviate values in ways that hide information users need. Make currency, units, timezone, and date range clear when they matter.
- Use relative dates only when the context supports them; provide exact dates for important deadlines, audit records, payments, and scheduled events.
- Never convert unknown values into zero or imply a total includes records that were filtered out.
- Keep pluralization, decimal separators, thousands separators, and date formats consistent.

## 5. Localization and language consistency

- Write in the language requested by the user or established by the product. Do not switch between Indonesian and English casually within one interface.
- Do not translate technical terms mechanically when the audience commonly uses the original term. Conversely, do not insert English terms merely to make the interface sound modern.
- Establish a terminology list for domain-specific names, roles, statuses, and actions. Keep the same translation throughout navigation, forms, tables, reports, and notifications.
- Respect regional conventions for dates, numbers, currency, addresses, honorifics, and formality.
- Preserve legal names, product names, official titles, and user-supplied terminology exactly unless asked to normalize them.
- When translating, preserve intent, constraints, factual detail, and tone rather than sentence structure word for word.
- If a term has no reliable translation, retain the original term and explain it once if needed.

## 6. Marketing and product claims

Before publishing a claim, ask:

1. Is it a factual statement, opinion, aspiration, or promise?
2. What evidence supports it?
3. Does the evidence apply to this product, audience, version, and date?
4. Is the wording narrower than or equal to what the evidence proves?
5. Could a reader reasonably interpret it as a guarantee?

Avoid fabricated scarcity, false urgency, manipulative guilt, fake countdowns, unsupported superlatives, and guarantees that the product cannot honor. Clearly distinguish current features from roadmap items and aspirations.

A claim such as "mempercepat proses pendaftaran" needs evidence if presented as a measured result. Without measurement, describe the mechanism instead: "Formulir pendaftaran dapat diisi secara daring."

**Core link:** R-17, R-18, R-36, R-38, C-5.

## 7. What not to flag or rewrite

Do not infer that a writer used AI from a single stylistic choice. Preserve:

- Correct, polished grammar and consistent style.
- Formal, technical, legal, academic, or domain-specific vocabulary when appropriate.
- Common transition words used naturally and sparingly.
- Repetition that improves precision or terminology consistency.
- A short emphatic sentence that fits the context.
- Passive voice when the actor is unknown, irrelevant, or deliberately withheld.
- Genuine quotations, titles, product names, acronyms, and source wording.
- Local idioms, regional expressions, dialect, and deliberate code-switching.
- The author's distinctive phrasing, including harmless irregularities, when the task is not to standardize the voice.

Look for clusters and context. Do not apply a phrase blacklist mechanically or replace a clear phrase with an awkward synonym just to avoid a suspected AI pattern.

## 8. Voice calibration

When a user supplies a writing sample:

1. Read the whole sample before editing.
2. Identify the audience, register, point of view, vocabulary, sentence rhythm, punctuation, and terminology.
3. Match its deliberate choices while preserving factual meaning.
4. Do not add quirks, errors, slang, or informality just to make the result appear human.
5. Apply the core's em-dash rule to agent-authored text. If the supplied sample's em-dash use creates a material conflict, ask before changing the author's text.

When there is no sample, infer tone from the task, audience, product, and surrounding content. If those are insufficient, use clear, neutral language rather than an exaggerated personality.

## 9. Draft, audit, and final workflow

### Draft

- Identify audience, purpose, language, format, and required facts.
- Review the source text, product terminology, and existing copy before writing.
- Draft directly. Do not add a preamble that merely announces the content.

### Audit

Read the draft aloud or review it as the intended reader. Ask:

- What does this sentence tell the reader that the previous sentence did not?
- Is any claim unsupported, exaggerated, ambiguous, or broader than its evidence?
- Is the wording specific to this product and audience?
- Are labels and terms consistent with the rest of the product?
- Is any text repeated in a heading, badge, breadcrumb, button, or nearby paragraph?
- Does the structure reflect the information, or is it forcing a template such as a three-part list or repeated bold-label bullets?
- Can the reader understand what happened and what to do next?
- Does the voice fit the user or brand rather than a generic assistant?

### Final

- Correct factual drift, redundancy, awkward translation, and unclear action labels.
- Check punctuation against core R-02, including agent-authored em dashes.
- Check terminology, capitalization, number/date/currency formatting, links, and accessibility-relevant labels.
- Do not report that copy is fact-checked, localized, or legally reviewed unless those checks were actually performed.

## 10. Copywriting checklist

Mark each applicable item `PASS`, `FAIL`, `NOT APPLICABLE`, or `NOT VERIFIED`. Provide evidence for factual checks.

- [ ] No fabricated facts, names, dates, numbers, testimonials, attributions, citations, features, or product claims. (R-17, R-18, R-36, R-38, C-5)
- [ ] The copy has a clear audience, purpose, language, and appropriate register.
- [ ] The author's or product's established voice and terminology are preserved where relevant.
- [ ] Buzzwords, inflated claims, canned openers, chatbot closers, and filler have been removed when they add no meaning. (R-16, R-36)
- [ ] Rhetorical patterns, lists, short sentences, and repetition follow the content rather than a mechanical formula.
- [ ] Agent-authored UI copy follows the em-dash requirement in R-02.
- [ ] CTAs describe real, specific actions. (R-15, R-26)
- [ ] Labels, headings, navigation, badges, and subtitles do not duplicate nearby information. (R-05, R-09, R-24)
- [ ] Form labels, hints, validation messages, and status copy are understandable and accessible. (R-27, R-39)
- [ ] Empty, loading, error, and success messages describe the actual state and a useful next action where available. (R-27)
- [ ] Pending, success, error, conflict, cancellation, retry, and progress messages match the real interaction state and do not promise an outcome prematurely. (R-44)
- [ ] Language, terminology, capitalization, dates, numbers, currency, and units are consistent.
- [ ] No content claims that an action, feature, metric, or integration exists when it does not.
- [ ] The copy is concise where the interface requires brevity, but not so terse that meaning is lost.
- [ ] The final text has been reviewed in its actual UI or document context where available.
