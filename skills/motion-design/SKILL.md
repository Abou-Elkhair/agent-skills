---
name: motion-design
description: "Animate a supplied or original icon, logo, illustration, component or scene. Build UI microinteractions, transitions, loading states, motion graphics, 2D and 3D animation, playable previews and reduced-motion variants. تحريك الأيقونات والعناصر والواجهات وتصميم الحركة."
---

# Motion Design

Accept an asset plus a desired behavior, or a plain scene description. Create a working animation by default. For a specification-only request stay within that scope. Use the user's language.

## Direct the motion

1. Inspect the source and intended use. Read any icon manifest, SVG groups, scene hierarchy, design tokens, approved states and platform constraints. A static picture may need a vector reconstruction or a modeled scene. Never imply hidden layers or real depth are available from a flat export.
2. Establish what the viewer should notice, event, initial state, final state, repeat rule, cancellation and output target. Ask only about consequential ambiguity. If unspecified, make feedback event-driven and play once. Use a local replayable HTML preview with editable source and a static alternative. Preserve original files.
3. Read [motion techniques](references/motion.md). Sketch start, emphasis and settle poses. Split the timeline into beats with explicit offsets, pivots, durations and curves. Use brand motion rules before defaults. Keep copy and interactive targets legible and stable. Choose a renderer that supports the requested delivery.
4. Build actual animated layers. For approved status changes wait for the confirmed event. Do not tie business completion to a timer. For standalone graphics include canvas size, frame rate when relevant, background and loop seam. For 3D animate independent objects, camera or lights within a real scene. If source is missing, create original artwork from the brief or use icon-design when available.
5. Preview start, midpoint, final pose, repeat seam, rapid retrigger and reduced-motion behavior. Check clipping including shadows, timing consistency, back navigation, visibility and performance at the destination size. Confirm delivered files play or state exactly what remains unverified.

## Deliver

Provide the playable result, editable sources, final resting artwork, a short integration example and [motion notes](assets/timeline.md). Preserve transparency when requested. For formats requiring unsupported tooling, give a usable alternative and identify the missing render. Never rename a file to claim another format. A static poster alone is not a rendered animation.

For a runnable example open [the approval demo](assets/approval.html). For simple local SVG icons use `python3 scripts/animate.py icon.svg preview.html --layer badge --effect pop --duration 320`. The helper handles a conservative subset of SVG geometry, with pop, lift, turn or draw effects. For bespoke choreography author the timeline directly. This skill does not require another skill or a network connection.
