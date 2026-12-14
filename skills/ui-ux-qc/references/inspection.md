# Inspection playbook

## System contract and parity

Build a lookup of approved source, version, component, state, platform, theme, size, density, direction and documented exceptions. Prefer explicit requirements and approved library contracts over inferred patterns. Report conflicts rather than silently choosing a winner. Without an approved source, state “consistency only” and list candidate patterns. Never impose an 8px grid, a universal icon size or personal taste.

Compare semantic role → component token → alias chain → primitive → resolved value in the same mode. Record expected and actual paths, value, unit, delta, source location and affected instances. Check hardcoded matches, detached copies, outdated variants, nested overrides, inconsistent slot use, spacing, type, shape, border, elevation, motion and direction. A visual match does not prove binding. Separate approved exceptions and system gaps from violations. When one source component causes many failures, report it once with reach and instance examples.

For build parity match viewport, pixel ratio, fonts, OS, locale, zoom, data, theme, scroll and interaction state. Align landmarks and compare bounding boxes, baseline, wrap, component state and action outcome. Mask variable data only when disclosed. Distinguish antialiasing from layout drift. Use approved tolerances or report raw deltas with no invented threshold.

## Component sweep

| Area | Checks |
|---|---|
| Composition | First decision, scanning order, alignment, spacing rhythm, text density, whitespace, grouping, hierarchy, primary vs dangerous actions, clipping and sticky overlap |
| Typography | Actual family/fallback, scale, weight, baseline, line height, truncation, Arabic joining, diacritics, wrapping, numerals and expanded labels |
| Color | Semantic role across brands and light/dark modes, disabled vs read-only, state pairs, contrast on actual composited background, color-independent cues |
| Icons | Inventory meaning, source family, regular/filled style, optical weight, stroke width, caps, joins, corner radii, viewBox, padding, clipping, alignment with label, raster sharpness and consistency at rendered size |
| Icon actions | Compare glyph, container and hit rectangle separately. Test ambiguous metaphors, destructive adjacency, tooltip by focus and hover, accessible name, visible alternatives and decorative icons hidden from AT. Never infer meaning from a layer name alone. |
| Buttons and links | Verb and object, hierarchy, navigation vs action, feedback, repeated taps, pending state, undo or confirmation |
| Forms | Persistent labels, required clues, examples, format, paste and input mode, dependent controls, touched vs submitted errors, error summary, focus and preserving values |
| Navigation | Current location, deep links, browser back, sidebars, tabs, breadcrumbs, unsaved changes and return position |
| Tables | Row identity, units, alignment, sorting direction, keyboard paths, applied filters, clear-all, selection scope across pages, bulk action risks and zero results |
| Dashboards | Date range, source, freshness, thresholds, denominator, missing vs zero, misleading axes, accessible chart summary and drill-down continuity |
| Dialogs | Name, entry focus, modal containment, Escape where appropriate, obvious exit, safe defaults, focus return and retained context |
| States | Default, hover, pressed, focus, selected, disabled, read-only, loading, empty, no matches, partial, stale, offline, error, success, permissions and retry when relevant |
| Motion | Cause and effect, interruptions, reduced motion, flashing, unnecessary loops, waiting feedback and layout shifts |

For each relevant component build a state grid. Mark absent documentation separately from runtime absence. Stress test short and long strings, large values, two-line labels, narrow and wide views, zoom, on-screen keyboard, scroll boundaries and slow responses.

## Arabic and English

Test a real mixed string such as “التقرير Q4-2026 / ١٢٣” plus phone, currency, date and negative value. Check logical order, bidirectional isolation, punctuation, ellipsis, alignment, pluralization, localized labels and search. Mirror direction-dependent navigation where appropriate. Preserve logos, text within images and other intrinsic directions. Verify dates, charts and media controls against platform conventions. Check visual order, reading order and tab order separately.

## Accessibility

For web use [WCAG 2.2 A and AA](https://www.w3.org/TR/WCAG22/) as default scope. Cite exact criteria and exceptions. This checklist is selective, not certification. Use platform-specific guidance for native apps and never equate CSS px, dp, pt and screenshot pixels.

- 1.4.3 text contrast 4.5:1, large text 3:1 at 18pt or 14pt bold and above. 1.4.11 required non-text indicators 3:1 against relevant adjacent colors. Verify applicability including inactive exceptions. Use unrounded ratios, check alpha, gradients and all actionable states. For opaque hex pairs use [contrast utility](../scripts/contrast.py) with the applicable category.
- 1.4.1 color, 1.4.4 text resize to 200%, 1.4.10 reflow at 320 CSS px for vertical content with two-dimensional exceptions, 1.4.12 spacing overrides, 1.4.13 hover/focus content.
- 2.1.1 keyboard, 2.1.2 no trap, 2.4.3 order, 2.4.7 visible focus, 2.4.11 not entirely obscured. Test forward, reverse and exit. Verify role-specific controls with [APG patterns](https://www.w3.org/WAI/ARIA/apg/patterns/).
- 2.5.3 label in name, 2.5.7 dragging alternative, [2.5.8 target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) normally 24×24 CSS px or an applicable exception including adequate spacing. Check the actual clickable area. A 20px glyph inside a 40px button is not a failure on size alone.
- 1.1.1 alternatives, 1.3.1 relationships, 3.3.1–3.3.4 error handling as applicable, 3.3.7 redundant entry, 3.3.8 accessible authentication, 4.1.2 name/role/value and 4.1.3 status announcements. Record which checks need DOM, keyboard, screen reader or real device evidence.
