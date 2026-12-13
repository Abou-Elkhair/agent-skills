# From design to release

## Figma and MCP

Check available actions and destination file before writing. Read existing components and variables, then map stable IDs to names. If write capability is missing deliver a named build specification and mark the live file pending. Follow [Figma MCP documentation](https://developers.figma.com/docs/figma-mcp-server/write-to-canvas/).

Organize overview, foundations, variables, icons, shared components, platform differences, patterns, motion, examples and changelog. Reuse existing pages. Bind paints, dimensions and radii where supported. Use styles for composite text and effect settings. Separate brand and appearance collections. Verify final values on actual instances in each context.

Create Auto Layout with explicit hug/fill/fixed behavior and overflow rules. Use nested instances, text properties, booleans and swaps for optional content. Reserve variants for meaningful visual states. Prototype the states from the interaction table. Inspect an instance with overridden text before and after an update. Retain its overrides. Record node links and inspect exported frames for clipping in both languages.

## Implementation

Read package and build metadata. Reuse the current stack. Pick only requested targets. Keep token transforms deterministic and publish a mapping from public token to generated key.

- React or Next.js — scoped CSS properties, semantic controls and controlled/uncontrolled APIs as needed. Map Tailwind names to semantic variables when present. Keep server and client locale/theme consistent before hydration.
- React Native — expose a typed theme provider, native accessibility props and platform-specific interaction adapters. Test text scaling and keyboard avoidance.
- Flutter — generate ColorScheme and ThemeExtension mappings. Exercise Directionality, Semantics and widget tests.
- Compose — map roles to MaterialTheme and custom extensions. Verify semantics and state restoration on resize.
- SwiftUI — use semantic asset colors, text styles and environment values. Exercise accessibility sizes and layout direction in previews and device tests.

Document setup, token usage, component anatomy, API, examples, contraindications, motion, release notes and migration paths. When appropriate use [Storybook interaction tests](https://storybook.js.org/docs/writing-tests/interaction-testing) or the existing preview harness. A dedicated public documentation site requires its own publishing decision.

## Audit and release

For each issue report location, reproduction, expected and observed outcome, impact, fix and retest. Prioritize blocked tasks and data loss above friction and polish. Avoid assigning severity to unverified speculation.

1. Compare aliases and resolved tokens, component properties, text wrapping and bounds between Figma and code at matching dimensions, fonts and state. Investigate deltas before accepting visual snapshots.
2. Test the main flow and failure recovery in Arabic and English on each target. Cover light and dark, a brand switch, long labels, reduced motion, zoom, keyboard and touch. Record exact tested combinations. Exercise high-risk intersections such as Arabic + narrow + large text.
3. Use [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/) for web. Inspect names, roles, focus visibility and obstruction, non-color cues, labels, error associations and announcements. Check target size (24 CSS px minimum subject to exceptions), contrast and alternatives to dragging. Use [APG](https://www.w3.org/WAI/ARIA/apg/patterns/) for custom widget keys. Test with screen readers. Record native results separately.
4. Run build, interaction and regression tests available in the project. List pass, fail, blocked and untested with evidence. Never equate a token scan with full conformance.
5. Hand over Figma links, versioned tokens, code and documentation with their actual statuses. Note breaking changes, consumers, migration steps, rollback and unresolved risks.
