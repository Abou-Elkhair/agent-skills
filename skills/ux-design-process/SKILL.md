---
name: ux-design-process
description: "Coordinate the five UX planes from a business idea to a tested design handoff, or resume a project after approvals or changed requirements. Manage stage outputs and traceability across strategy, scope, structure, skeleton and surface. إدارة مراحل تجربة المستخدم من الفكرة للتسليم واستكمال مشروع قائم."
---

# UX Design Process

Use this coordinator for cross-stage work. For a single focused task, use only the relevant stage. Answer in the user's language. Keep the project's terminology, approved requirements, visual references and protected files intact.

## Run or resume

1. Inspect the brief, decisions, project files and available tools. Identify the requested finish line, audience, languages, platforms and constraints. Choose the first uncertain decision using [routing and rework](references/routing.md). Prior work may already answer earlier questions.
2. Create or update a project index `ux/process.md` based on [the index](assets/process.md) and a [decision log](assets/decisions.csv). Record versioned artifact links, owners, real approvals and open questions. Do not mark a deliverable approved simply because it exists.
3. Load the matching stage by name if available. Where direct file access is allowed, read the corresponding SKILL.md and its own resources. No particular invocation syntax is required. If unavailable, follow the fallback contract in the routing guide and disclose which output could not be executed. Never claim a tool or another skill ran unless it did.
4. Produce the stage-specific files, assess evidence and present the decision with a recommended option and consequences. In guided mode pause for approval before committing to dependent work. Honor earlier decisions and explicit autonomous requests. In autonomous mode proceed with labeled reversible assumptions, leave approvals pending and pause only for a material blocker. Respect a narrower stopping point such as “flows only”.
5. Carry forward approved IDs, constraints, sample data boundaries and unresolved risks. Store a handoff next to each stage's actual files. Read [the handoff contract](references/contract.md). Run the checker below before delivery. If it flags rework, explain the impact, fix what is in scope and recheck.
6. Use ux-competitive-analysis for external comparisons, ux-writing-localization for copy, design-system-architect for system work and ui-ux-qc for reviews when available and relevant. Keep these supporting skills optional. Never repeat completed research or redesign a system for a copy-only task.
7. Deliver a linked index of actual stage artifacts, a decision summary, QA results, open gaps and the next decision. With no file tools, provide editable inline deliverables. Clearly distinguish files, previews, specifications, mock behavior, expert walkthroughs and verified user tests.

## Check a project

Run with Python 3.9+ using the paths for the chosen revisions. A partial run can start at any stage with declared external input IDs.

```sh
python3 scripts/check_handoffs.py ux/*/handoff.json
python3 scripts/check_handoffs.py --release ux/*/handoff.json
```

Use release mode only for a requested complete, approved chain. The script checks structural consistency. Inspect content, evidence, actual access, real approval and interaction quality separately. An unavailable script does not prevent manual review against the same contract.
