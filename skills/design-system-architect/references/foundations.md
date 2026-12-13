# Foundations and themes

Use [DTCG format](https://www.designtokens.org/tr/2025.10/format/) and [resolver](https://www.designtokens.org/tr/2025.10/resolver/) where supported. Declare one editable source and version generated outputs. If Figma is authoritative, export stable IDs before transformation. Otherwise generate Figma mappings from the token source. Compare changes before overwriting divergent edits.

## Model the dependencies

- Primitive values hold scales. Semantic aliases express intent. Component aliases isolate decisions that can vary by component. Keep shared semantics shared.
- Example chain in [the fixture](../assets/example.tokens.json) runs from palette.ink through action.fill to button.fill. Change brand values upstream. Keep brand names out of component APIs.
- Resolve base → selected brand → appearance → explicit exceptions. Define which keys each layer owns. Fail on unapproved collisions. Keep platform typography, density and locale independent of color. Avoid generating every permutation as a Figma variant.
- Start with one brand and an override interface. Test a temporary contrasting brand without shipping imaginary customers. Verify switching A → B → A restores exact values and does not leak brand assets, persisted preferences or state across tenants.
- Record for each token its path, type, source, resolved value per context, Figma variable/style ID, implementation key and consumers. Flag missing references, cycles, type changes and unused public tokens before removal.

## Build scales from use

1. Preserve exact supplied brand values. Derive tunable ramps in OKLCH, gamut-map for target displays, then test final rendered foreground/background pairs. Separate surface, raised surface, overlay, text, action, link, focus, border, status and chart roles. For dark mode tune hierarchy and shadows separately. Never infer contrast from a shade number.
2. Define display, title, body, label, caption and tabular number roles. Specify font file, weight, size, line height and fallback per script. Compare Arabic marks, baselines and clipping at large text sizes. Avoid tracking connected Arabic letters.
3. Derive spacing steps from observed layouts. If no constraints exist, try 4-unit increments and an 8-unit layout rhythm. Measure gutters, content maximums, density, radii, borders, elevation, opacity, icon sizes and layering on real screens. Keep hit areas independent from visual density.
4. Define chart series and semantic status separately. Pair each status with text or shape. Verify high contrast, grayscale and alternate themes. Document logo, font and icon licenses.

## Local check scope

Supply one precomposed JSON token tree per context with explicit or inherited $type and whole-value {path} aliases. Use an array of [foreground path, background path, minimum ratio] rows. Check opaque sRGB colors after compositing. Use 4.5 for normal text and 3 for qualifying large text or required non-text indicators under WCAG AA. Compare unrounded ratios.

The helper checks alias existence, cycles, declared type agreement and the listed pairs. It does not resolve $extends, JSON pointers, embedded references, composite values, transparency or all DTCG type constraints. Normalize those first or use a full resolver. Do not infer accessibility from a passing token check.
