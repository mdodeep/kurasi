# WCAG 2.2 Reference for Kurasi Human

This is a practical index for interface work, not a substitute for the normative W3C specification or a complete conformance evaluation. Use the official [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/) and [Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/) for full wording, definitions, exceptions, and sufficient techniques.

## 1. Core contrast rules

### Text contrast: WCAG 1.4.3 (Level AA)

| Text category | Definition | AA minimum | AAA minimum (1.4.6) |
|---|---|---:|---:|
| Normal text | Smaller than large-scale text | 4.5:1 | 7:1 |
| Large-scale text | At least 18 pt regular (about 24 CSS px) or 14 pt bold (about 18.67 CSS px) | 3:1 | 4.5:1 |

The contrast value is compared before rounding. The large-scale definition refers to the rendered font size/weight, not a loose visual judgment. Text in logos, inactive controls, and purely decorative content may be excepted as specified by WCAG.

### Non-text contrast: WCAG 1.4.11 (Level AA)

Meaningful visual information needed to identify UI components and states, and meaningful graphical objects, generally need **3:1 against adjacent colors**. Inactive components and user-agent-controlled appearances are among the exceptions. Not every decorative border or separator is subject to this criterion.

### Current sRGB relative luminance formula

For each 8-bit sRGB channel:

1. Normalize the channel: `c = channel / 255`.
2. Linearize it:
   - If `c <= 0.04045`, use `c_linear = c / 12.92`.
   - Otherwise, use `c_linear = ((c + 0.055) / 1.055) ^ 2.4`.
3. Relative luminance: `L = 0.2126R + 0.7152G + 0.0722B`.
4. Contrast ratio: `(L_lighter + 0.05) / (L_darker + 0.05)`.

The threshold is tested against the unrounded ratio. The `0.04045` breakpoint is the current W3C value; `0.03928` is an older value and has no practical effect on ordinary 8-bit sRGB values, but this reference uses the current definition.

### Reference pairs

| Pairing (foreground on background) | Ratio | Normal AA (4.5) | Large AA (3.0) |
|---|---:|---|---|
| Black on white | 21.00 | PASS | PASS |
| White on black | 21.00 | PASS | PASS |
| White on #333333 | 12.63 | PASS | PASS |
| White on #666666 | 5.74 | PASS | PASS |
| #777777 on white | 4.48 | FAIL | PASS |
| #777777 on #070707 | 4.50 | FAIL | PASS |
| White on #888888 | 3.54 | FAIL | PASS |
| White on #999999 | 2.85 | FAIL | FAIL |
| #555555 on black | 2.82 | FAIL | FAIL |

`#777777` on `#070707` is a near-threshold example: its raw ratio is about `4.4983:1`, so it fails 4.5:1 even though the two-decimal display reads `4.50:1`.

## 2. Selected WCAG 2.2 success criteria for product interfaces

The table below highlights common criteria for dashboards and web applications. It is not exhaustive.

| Criterion | Level | Practical subject |
|---|---|---|
| 1.1.1 Non-text Content | A | Text alternatives for informative images and non-text content |
| 1.2.1 Audio-only and Video-only (Prerecorded) | A | Alternatives for prerecorded audio-only or video-only media |
| 1.2.2 Captions (Prerecorded) | A | Captions for prerecorded synchronized media |
| 1.2.3 Audio Description or Media Alternative (Prerecorded) | A | Alternative for visual information in prerecorded media |
| 1.2.4 Captions (Live) | AA | Captions for live synchronized media |
| 1.2.5 Audio Description (Prerecorded) | AA | Audio description for prerecorded video |
| 1.3.1 Info and Relationships | A | Programmatically determinable structure and relationships |
| 1.3.2 Meaningful Sequence | A | Logical reading order |
| 1.3.3 Sensory Characteristics | A | Instructions do not rely only on shape, color, position, or sound |
| 1.3.4 Orientation | AA | No unjustified orientation restriction |
| 1.3.5 Identify Input Purpose | AA | Programmatic identification of common user-data fields |
| 1.4.1 Use of Color | A | Color is not the only visual means of conveying information |
| 1.4.2 Audio Control | A | Controls for automatically playing audio under the criterion's conditions |
| 1.4.3 Contrast (Minimum) | AA | Text contrast |
| 1.4.4 Resize Text | AA | Text can be resized to 200% without loss |
| 1.4.5 Images of Text | AA | Avoid images of text when equivalent text presentation is possible |
| 1.4.10 Reflow | AA | Reflow at 320 CSS px for vertically scrolling content, subject to exceptions |
| 1.4.11 Non-text Contrast | AA | Meaningful controls, states, and graphical objects contrast |
| 1.4.12 Text Spacing | AA | User-applied text spacing does not cause loss |
| 1.4.13 Content on Hover or Focus | AA | Additional content is dismissible, hoverable, and persistent as applicable |
| 2.1.1 Keyboard | A | Functionality available from a keyboard |
| 2.1.2 No Keyboard Trap | A | Focus can leave components |
| 2.1.4 Character Key Shortcuts | A | Single-character shortcuts can be disabled, remapped, or limited |
| 2.2.1 Timing Adjustable | A | Time limits can be adjusted under the criterion's conditions |
| 2.2.2 Pause, Stop, Hide | A | Controls for qualifying moving, blinking, scrolling, or auto-updating content |
| 2.3.1 Three Flashes or Below Threshold | A | Avoid seizure-inducing flashing |
| 2.4.1 Bypass Blocks | A | Skip links or equivalent mechanisms |
| 2.4.2 Page Titled | A | Descriptive page title |
| 2.4.3 Focus Order | A | Logical focus order |
| 2.4.4 Link Purpose (In Context) | A | Link purpose is determinable |
| 2.4.5 Multiple Ways | AA | More than one way to locate pages, with exceptions |
| 2.4.6 Headings and Labels | AA | Descriptive headings and labels |
| 2.4.7 Focus Visible | AA | Visible keyboard focus |
| 2.4.11 Focus Not Obscured (Minimum) | AA | Focused component is not entirely hidden by author-created content |
| 2.5.1 Pointer Gestures | A | Alternatives for multipoint or path-based gestures |
| 2.5.2 Pointer Cancellation | A | Avoid unintended activation on pointer-down |
| 2.5.3 Label in Name | A | Accessible name contains the visible label text |
| 2.5.4 Motion Actuation | A | Alternatives to motion-triggered functionality |
| 2.5.7 Dragging Movements | AA | Single-pointer alternative to dragging |
| 2.5.8 Target Size (Minimum) | AA | 24 × 24 CSS px target or a defined exception |
| 3.1.1 Language of Page | A | Programmatically identified page language |
| 3.1.2 Language of Parts | AA | Programmatically identified language changes |
| 3.2.1 On Focus | A | Focus does not trigger an unexpected context change |
| 3.2.2 On Input | A | Input does not trigger an unexpected context change |
| 3.2.3 Consistent Navigation | AA | Navigation repeated across pages is consistent |
| 3.2.4 Consistent Identification | AA | Components with the same function are identified consistently |
| 3.2.6 Consistent Help | A | Repeated help mechanisms appear consistently |
| 3.3.1 Error Identification | A | Input errors are identified in text |
| 3.3.2 Labels or Instructions | A | Labels or instructions for user input |
| 3.3.3 Error Suggestion | AA | Known error corrections are suggested |
| 3.3.4 Error Prevention (Legal, Financial, Data) | AA | Review, confirmation, or reversibility for covered submissions |
| 3.3.7 Redundant Entry | A | Do not require re-entering information already supplied in the same process, subject to exceptions |
| 3.3.8 Accessible Authentication (Minimum) | AA | Authentication does not require an impermissible cognitive-function test, subject to exceptions |
| 4.1.2 Name, Role, Value | A | Programmatic name, role, and state/value of UI components |
| 4.1.3 Status Messages | AA | Status messages are programmatically determinable without moving focus |

### Relevant AAA enhancements

| Criterion | Level | Practical subject |
|---|---|---|
| 1.2.6 Sign Language (Prerecorded) | AAA | Sign-language interpretation for prerecorded synchronized media |
| 1.2.7 Extended Audio Description (Prerecorded) | AAA | Extended description when pauses are insufficient for normal audio description |
| 1.2.8 Media Alternative (Prerecorded) | AAA | Comprehensive text alternative for prerecorded synchronized media |
| 1.2.9 Audio-only (Live) | AAA | Text alternative for live audio-only content |
| 1.3.6 Identify Purpose | AAA | Programmatic identification of purpose for regions and components |
| 1.4.6 Contrast (Enhanced) | AAA | 7:1 normal text, 4.5:1 large text |
| 1.4.7 Low or No Background Audio | AAA | Limits background audio relative to foreground speech |
| 1.4.8 Visual Presentation | AAA | User control over aspects of visual presentation |
| 1.4.9 Images of Text (No Exception) | AAA | No images of text |
| 2.1.3 Keyboard (No Exception) | AAA | Keyboard operation without exceptions |
| 2.2.3 No Timing | AAA | No time limits |
| 2.2.4 Interruptions | AAA | Interruptions can be postponed or suppressed |
| 2.2.5 Re-authenticating | AAA | User data is preserved on re-authentication |
| 2.2.6 Timeouts | AAA | Warn users about inactivity timeouts that may cause data loss |
| 2.3.2 Three Flashes | AAA | No content flashes more than three times per second |
| 2.3.3 Animation from Interactions | AAA | Non-essential interaction-triggered motion can be disabled |
| 2.4.8 Location | AAA | User location within a set of pages is available |
| 2.4.9 Link Purpose (Link Only) | AAA | Link purpose is clear from the link text alone |
| 2.4.10 Section Headings | AAA | Section headings organize content |
| 2.4.12 Focus Not Obscured (Enhanced) | AAA | No part of the focused component is hidden by author-created content |
| 2.4.13 Focus Appearance | AAA | Focus indicator has defined minimum area and 3:1 change contrast |
| 2.5.5 Target Size (Enhanced) | AAA | 44 × 44 CSS px targets, subject to exceptions |
| 2.5.6 Concurrent Input Mechanisms | AAA | Do not restrict input modalities |
| 3.1.3 Unusual Words | AAA | Definitions for unusual words |
| 3.1.4 Abbreviations | AAA | Expanded forms or explanation for abbreviations |
| 3.1.5 Reading Level | AAA | Supplemental explanation for difficult content |
| 3.1.6 Pronunciation | AAA | Pronunciation guidance where meaning is ambiguous |
| 3.2.5 Change on Request | AAA | Context changes initiated by user request |
| 3.3.5 Help | AAA | Context-sensitive help |
| 3.3.6 Error Prevention (All) | AAA | Review, confirmation, or reversibility for all covered submissions |
| 3.3.9 Accessible Authentication (Enhanced) | AAA | Stronger accessible-authentication requirement |

## 3. Interpretation notes

- WCAG 2.2 removed success criterion 4.1.1 Parsing. Do not report it as a current WCAG 2.2 criterion.

- The WCAG level belongs to a success criterion, not to a test tool or a component library.
- WCAG conformance is assessed for a complete page or process and its applicable states. Passing one criterion or one automated scan does not establish overall conformance.
- A criterion may have exceptions and defined scope. Read the full W3C text before recording a conformance failure.
- A design recommendation can be valuable even when it is not a normative WCAG requirement. Label it as a recommendation, not as a WCAG failure.
- For text over imagery, transparency, gradients, or theme tokens, inspect final rendered colors; a simple hex-pair checker cannot inspect these automatically.

## 4. Sources

- [W3C: Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/)
- [W3C: WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/)
- [W3C: Understanding Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- [W3C: Understanding Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- [W3C: Understanding Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum)
- [W3C: Understanding Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements)
- [W3C: Understanding Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum)
- [W3C: Understanding Focus Appearance](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance)
