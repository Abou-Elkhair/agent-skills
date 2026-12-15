---
name: icon-design
description: "Create or refine original icons and cohesive icon sets from a style and description. Use for editable 2D SVG, outline, solid, duotone, isometric, clay, glass, rendered or modeled 3D icons, Figma assets and animation-ready layers. تصميم أيقونة أو مجموعة أيقونات ثنائية أو ثلاثية الأبعاد."
---

# Icon Design

Treat **style + description** as a sufficient starting brief. Answer in the user's language. Deliver usable artwork by default. If asked only for ideas or a prompt, stay within that scope.

## Interpret and make

1. Identify the action, object or status, context, requested style, minimum display size, palette, destination and output. Use supplied assets, design tokens and icon family as authority. Ask only if ambiguity changes the meaning or required file type. Otherwise state the few defaults that affect the output.
2. Read [art direction and production](references/production.md). Reduce the description to one dominant silhouette and at most one secondary cue at UI scale. Distinguish similar concepts within a set. For example a report awaiting review and an approved report can share a document body but have different badges. Avoid text embedded in geometry.
3. Pick the medium. For a simple editable UI icon draw actual vector geometry. For painterly, clay or polished 3D-style imagery use an available image generator with the requested background. For rotatable, relightable or genuinely modeled assets build geometry in a 3D tool. Label the delivered medium accurately. A rendered PNG is not an editable mesh. If a requested renderer is absent provide usable source where feasible and identify unrendered work.
4. For a family, establish one reference icon first. Lock grid, weight, radii, camera, materials, lighting and footprint before creating siblings. Preserve requested size such as 20×20. In the absence of direction default to a transparent 24×24 outline SVG with rounded terminals and a 2-unit stroke for interface use. For a rendered illustration default to a transparent square PNG with generous antialiasing at the target scale.
5. Keep meaningful parts separate and named. For an animated result, prepare stable IDs, pivots and resting states using [the handoff template](assets/icon.json). Use motion-design when available or transfer the same contract to another motion tool. Never require a second skill for static output.

## Delivery and checks

- Deliver separate, clearly named editable files, target-size previews and a contact sheet for a set. Include a manifest for a series or animation handoff. Output SVG source inline when file creation is unavailable. Return a visual preview when possible. Do not output only a description when artwork was requested.
- Test at the smallest requested size on light and dark surfaces. Inspect silhouettes, equivalent weight, clipping, joins, negative space, contrast, RTL meaning and transparent edges. Compare against supplied neighbors. Fix visible defects and render again.
- For SVG run `python3 scripts/check_svg.py path/to/icon.svg` when possible. This is a structural check for simple UI artwork. Inspect the rendering separately. See [the layered example](assets/report-approved.svg).
- For a requested Figma edit verify destination, fonts and permissions. Preserve unrelated layers. Deliver an importable asset if no write access exists. Report exact files, dimensions, format and unverified checks. Never claim import or a successful render without evidence.
