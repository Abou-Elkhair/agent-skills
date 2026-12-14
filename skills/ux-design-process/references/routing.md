# Routing and rework

The five planes follow [Jesse James Garrett](https://www.peachpit.com/content/images/9780321683687/samplepages/0321683684.pdf). Coordination is an additional workflow. Use iterative discovery and delivery as in the [Design Council framework](https://www.designcouncil.org.uk/resources/framework-for-innovation/). Work can overlap when assumptions are cheap to revisit.

| Decision still open | Route and folder | Minimum independent fallback and review |
|---|---|---|
| Who benefits and how will we know? | ux-strategy · 01-strategy | strategy.md, evidence.csv, research-plan.md. Identify need, alternative, disconfirming evidence, metric definition and guardrail. Verify assumptions are labeled. |
| Which promises belong in this release? | ux-scope · 02-scope | prd.md, backlog.csv, permissions.csv. Link needs to requirements, roles, content and Given/When/Then including failure. Check exclusions and dependencies. |
| How do roles navigate and change state? | ux-structure · 03-structure | architecture.md, sitemap.mmd, flows.mmd, transitions.csv. Model success, denial, back, conflict and uncertain outcomes. Check reachability and ownership. |
| How is the task organized on each screen? | ux-skeleton · 04-skeleton | screens.csv, wireframes.html or linked editable prototype, interaction-notes.md. Wire actions using local mock state. Test focus, narrow layout, RTL and recovery. |
| What should the approved structure look and feel like? | ux-surface · 05-surface | ui.html or editable design, mapping.csv, handoff.md and previews. Reuse brand components, measure contrast and test states, motion and zoom. |

Do not impose duplicate formats. An authoritative Figma artifact can use a local manifest listing verified node links and revision. If the request is chat only, provide the relevant content without creating files.

## Change example

Developer needs to see why v3 came back (N1). The author can inspect the reason (R1). The queue opens the versioned details (F1). The layout pairs the reason with revision (W1). The final design preserves status and focus (V1).

- “Change the approved shade” → review surface and contrast, preserve prior scope.
- “Only the assigned reviewer can see the reason” → contradicts R1. Reopen scope, identify who resolves this conflict, mark affected flows and screens stale. Do not silently grant access. Revisit strategy if the author no longer has a way to act.
- “Content only, no Figma changes” → provide revised text with screen IDs and stop. Preserve the live file.
- “Start with approved wireframes” → read the design reference and jump to surface. Use their original IDs as external inputs when no internal handoff exists.

Keep earlier approved files intact. Increment the changed revision, record the reason and mark dependent records for review. Recheck unchanged branches against actual diffs. Never bump a dependency number without inspecting the affected work.
