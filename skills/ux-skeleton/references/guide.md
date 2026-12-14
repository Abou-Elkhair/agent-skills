# Wireframe decisions

## Pick the right container

Use inline disclosure for a short explanation tied to a row. Use a modal for a bounded decision with an unambiguous return target. Use a dedicated route for deep review, long forms, sharing or interruption. On a narrow screen, move secondary information below essential evidence before hiding it. Preserve critical comparison columns or provide a labeled alternate view.

## Example — returned submission

W1 Queue — show filter and sort above results. Each row identifies item, revision, status, update time and one clear details action. Include empty queue and filtered-empty variants. W2 Details — place revision, status, reviewer reason and permitted next action together. Show previous decisions below. If evidence is missing, identify it and avoid enabling an unsupported action.

Prototype task: filter to returned items → open v3 → identify the reason → return to the same list position. Keep the filter on return. On a stale deep link show current access state. For loading avoid replacing a usable previous result without explanation. For an unknown outcome prevent duplicate actions. Record actual route and focus observations.

## Interaction checks

- For dialogs follow [WAI-ARIA dialog guidance](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/). Set an accessible title, choose initial focus according to content, contain Tab, support appropriate dismissal and restore focus. Handle deleted triggers.
- Use [WAI form guidance](https://www.w3.org/WAI/tutorials/forms/). Keep persistent labels, visible constraints, error associations and retry data. Use native links for navigation and buttons for actions.
- Test long content at 320 CSS px, a representative tablet and desktop width for responsive web. Check text zoom and RTL order. Treat truly two-dimensional tables separately. On native use the intended operating system and text scale. Never claim native behavior from a browser-only simulation.
- In HTML use semantic controls, logical spacing, direction attributes, isolated mixed identifiers and a visible focus outline. Use CSS variables for neutral tones. Keep the prototype runnable offline when possible.

## Framework

Use [Jesse James Garrett, The Elements of User Experience](https://www.peachpit.com/content/images/9780321683687/samplepages/0321683684.pdf), chapter 6, as the conceptual foundation. The deliverables and validation conventions here are project practices.
