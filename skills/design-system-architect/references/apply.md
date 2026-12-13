# Apply an existing design system to a product brief

Trigger on “استخدم السيستم اللي بنيناه وابني التطبيق” or an equivalent reference to an approved system. Skip discovery of new visual directions and system creation. Keep product design and implementation within the requested scope.

1. Resolve the system from the current conversation, project instructions, design manifest, package lock, Figma node or referenced documentation. Keep projects isolated. Inspect actual exports, stories, tokens and Figma instances. Record version and active brand. Distinguish approved design from shipped behavior. If sources conflict, surface the specific delta.
2. If no source is available, ask once for the library link, package or export. Continue mapping the business flow. Mark any wireframe provisional. Do not fabricate component names, infer exact tokens from memory or claim a match.
3. Translate each explicit business rule to a role, trigger, decision, visible outcome and acceptance check. Identify missing permissions or destructive rules that change the flow. Separate proposals from requirements. Preserve supplied terminology, validations and data.
4. Map tasks to screens and transitions. Use existing templates → patterns → components → semantic tokens. Document component IDs or import paths, props and states. Prefer composition to new variants. Explain a genuine gap and propose the smallest extension locally. Do not silently modify shared libraries.
5. Deliver the requested UI in Figma or code, or both for a full build. When the user asks to build an app, connect navigation, state, validation and available data services. Label mocked data and missing endpoints. For design-only work, link the interactions and explain handoff. Use the requested platform conventions and localized content.
6. Walk the happy path and recovery. Verify permissions, stale data, back navigation, focus, RTL, long values, narrow layout and theme switching where relevant. Return actual artifact links, component reuse and exceptions, matched business requirements and remaining gaps.

## Worked example

Brief — “المراجع يقدر يرفض طلب بعد كتابة السبب. لما يرجع للقائمة يلاقي نفس الفلاتر.” Assume the inspected example library includes a filtered list, existing dialog, multiline input and destructive button.

| Rule | Composition | Evidence |
| --- | --- | --- |
| Reviewer opens a request | List action opens the existing details pattern | Back returns to same filter query, sort and row focus |
| Reason is mandatory | Dialog with “سبب الرفض” and “رفض الطلب” | Whitespace-only input blocks the call and focuses “أدخل سبب الرفض.” |
| Confirm rejection | Pending state guards double activation | One request, success updates the row or removes it from a pending-only view |
| Failure | Reuse inline feedback | Draft reason survives a confirmed failure. For unknown outcome check status before retry. |

Confirm authorization on the server when implementing. Flag absent backend enforcement. If no dialog exists, assess the approved inline edit pattern before proposing a new component. These names and rules are illustrative only.
