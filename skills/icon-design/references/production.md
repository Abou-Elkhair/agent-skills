# Icon production guide

## Choose by intended use

| Request | Method | Editable source and delivery |
| --- | --- | --- |
| Outline / monoline | Shared grid, stroke width, end caps and joins | SVG primitives and paths, optional PNG densities |
| Solid / glyph | Design a filled silhouette with deliberate cutouts | Compound paths and explicit fill rule |
| Duotone / flat | Separate semantic foreground and secondary shapes | Named SVG layers, palette or theme mapping |
| Isometric / pixel | Consistent projection axes or integer grid, no arbitrary blur | Vector art or nearest-neighbor raster as appropriate |
| Clay / glass / metal | Model or render defined volume, lighting and surface response | Transparent raster for a still, native scene for relighting |
| Interactive 3D | Build actual depth and separate movable parts | Source scene, GLB when supported, poster and size budget |

### Optical construction

Start from the target grid. A 2-unit centered stroke needs at least one unit of clearance at the canvas edge. At 20px, compare 1.5 and 2-unit strokes with adjacent icons. Check pixel placement at 1× instead of snapping every coordinate. Let a circle slightly exceed the neighboring square's optical bounds as needed. Test diagonals for apparent weight. At 16px simplify folds, internal lines and badges. Do not shrink a complex illustration until its details merge.

Draw transparent by default. Avoid embedded bitmaps in a promised editable vector. Use currentColor for a single inline web tint, explicit preview colors for file imports and unique IDs when inlining multiple copies. Keep named paths until motion handoff. Check embedded resources, imported styles, clipping and duplicate IDs. For Figma supply editable strokes unless the user specifically wants outlined paths.

### Dimensional workflow

For a still, specify subject, camera angle, material roughness, edge softness, light direction, contact shadow, crop, exact brand colors, background and excluded decoration. Example: three cylindrical storage tiers, front three-quarter orthographic view, satin teal, thin warm-white seams, upper-left area light, subtle contact shading, no lettering or floor, transparent square. Compare against other members before changing the visual recipe.

For an editable model, establish world axes, consistent unit scale and a centered root. Block silhouette with simple geometry. Apply bevels in proportion to the object, correct normals and avoid intersecting shells. Separate base, movable detail and shadow. Use an orthographic or long focal-length camera for consistent sets. Match key, fill and rim across exports. Render an alpha pass, inspect dark and light backgrounds and check at intended size. For GLB export verify pivots, scale, materials and texture paths in the target viewer. Preserve native scene files for lights and unsupported material effects. Record what was baked.

### Meaning and accessibility

Mirror navigation and direction-dependent symbols with the interface. Preserve brand marks, checkmarks, playback controls and meaningful chart axes. Check locale-specific meaning for gestures and metaphors. An icon-only control needs an accessible action name on the control. Hide redundant decorative icons from accessibility APIs. Keep the semantic hit target independent of visible artwork. Test meaningful visual cues against adjacent backgrounds and include a non-color cue for status.

[WAI functional images](https://www.w3.org/WAI/tutorials/images/functional/) · [SVG 2](https://www.w3.org/TR/SVG2/) · [glTF specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)
