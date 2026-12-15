# Motion techniques

## Select a renderer

| Target | Implementation | Check |
| --- | --- | --- |
| Product UI | CSS for simple transitions, Web Animations API for reversible timelines, existing framework tools when present | Keyboard, touch, interruption and platform motion preferences |
| Vector icon | Inline SVG groups with stable IDs and local pivots | Distinct IDs per instance, exact path length and final geometry |
| Lottie or Rive | Use a compatible exporter or author supported primitives with the target runtime | Validate in the target player, inspect unsupported masks, fonts and effects |
| Product illustration or hero | Layered vector, Canvas or WebGL as appropriate | Responsive crop, poster, offscreen pause, frame budget |
| 3D product or icon | Native scene, object hierarchy, physically plausible easing and contact shadows | Inspect multiple angles, silhouette, proper normals and material response |
| Recorded animation | Export frames with deterministic time then encode requested GIF, WebM, MP4 or image sequence | Inspect decoded frame count, alpha support, duration and seam |

For editable Figma prototypes map named matching layers across variants, specify interaction, easing and transition and verify actual playback when possible. A static SVG imported into Figma may need its motion rebuilt using prototype states. Never promise an editable animation from an image alone.

## Choreography recipes

- **Confirmed action.** Keep the base stable. Reveal the badge over 180–240 ms and draw the check from about 110 ms over 200–280 ms. Finish fully opaque. Trigger once per confirmed operation. Reverse or cancel obsolete work when the state changes. Never announce success while still pending.
- **Hover or press.** Try 100–160 ms, 1–2 px lift at normal button scale, and faster return. Keep focus styling separate. No essential information on hover alone. Prefer direct manipulation feedback while dragging.
- **Connecting surfaces.** Preserve the viewer's point of reference. Use small translations from logical start or end, matching direction to the task. Animate only changing regions. Cancel on reversal and resume from the current pose. Maintain DOM order, focus and announcements.
- **Waiting.** Show determinate progress only with actual measurements. For unknown duration use a gentle repeat and descriptive text. Stop on completion, failure or navigation. Never loop an error or success for decoration.
- **Continuous scene.** Plan a closed trajectory with matching position and velocity. At 30 fps for two seconds render frames 0 through 59 with time i/30, excluding the duplicate endpoint. Supply pause/stop controls for ongoing nonessential movement. Pause when hidden.
- **Dimensional motion.** Place pivots at physical hinges or the center of mass. Anchor stationary parts. Tune acceleration and settling to material and scale. For a rotating object animate its actual mesh and inspect parallax, occlusion and light changes. Use real perspective for camera orbits. Avoid flattening artwork to simulate a true model.

Timings are starting values. Inspect at normal speed and slow playback. Prefer composited opacity and transform where suitable. For SVG line drawing use a stroked path with a normalized pathLength or measured geometry. Never draw an outline around a filled mark unless requested.

## Accessibility and acceptance

Respect reduced motion on initial load and when settings change. Provide the equivalent final state without travel, zoom, parallax or endless rotation. Keep essential status in accessible text and avoid flashes. Provide play/pause or static alternatives as applicable. Preserve user focus and enable interaction even when a transition is canceled. Check on target devices before claiming smooth playback.

[MDN reduced motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) · [SVG path length](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pathLength) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [Apple motion](https://developer.apple.com/design/human-interface-guidelines/motion)
