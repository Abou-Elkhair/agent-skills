---
name: design-system-architect
description: "Create, extract, audit, migrate or extend a reusable design system, Figma component library or white-label theme for web, Android and iOS. Use for token architecture, bilingual components, interaction contracts and Figma-to-code parity. Apply an existing design system to a business brief, app or new screens. استخدم السيستم اللي بنيناه وابني التطبيق. Use also for targeted UI design, competitive research, UX writing, RTL, accessibility, motion, Figma and frontend tasks within a product system. ينطبق على بناء نظام تصميم، مكتبة مكونات، متغيرات فيجما وثيمات متعددة للعملاء."
---

# Design System Architect

Reply in the user's language. Preserve technical identifiers across locales. Use one entry point. For a focused request, read only the relevant guide below, deliver the requested change and stop. Skip the full build and approval gates for these tasks.

| Request | Guide and output |
| --- | --- |
| Screen or Arabic/English UX writing | [Content](references/content.md) — layout rationale or ready-to-use strings |
| UX research or competitive analysis | [Research](references/directions.md) — evidence matrix, gaps and hypotheses. Skip proposals unless requested. |
| RTL, motion or interaction | [Platforms](references/platforms.md) — localized behavior or transition contract |
| Figma, frontend, accessibility or UI audit | [Delivery](references/delivery.md) — relevant implementation or prioritized findings only |
| Theme or reusable component | [Foundations](references/foundations.md) and [components](references/components.md) — focused change and regression checks |

## Apply an approved system first

If the user wants an app, feature or screens built from an existing system, prioritize [Apply an existing system](references/apply.md) over a new build. Resolve the actual project source, map business rules to screens and reuse its components. Skip visual proposals and system approval gates. Never assume that having this skill gives access to previous projects.

## Establish the brief

1. Read approved brand guidance, product stories, existing components, token exports and target stack first. Record which source governs each decision. Preserve approved behavior and content. Flag conflicts between brand, accessibility and platform requirements with a compliant alternative.
2. Identify the main task, audience, platforms, languages, brand count, required modes, density and output destinations. Ask together only for missing decisions that change the work. State reversible assumptions. Distinguish native apps from mobile web.
3. Check Figma read/write access, available fonts, build targets and preview/test tools. Continue available work if something is unavailable. Never imply a design was written, rendered or tested without evidence.
4. Select the smallest applicable route.
   - **Create or redesign** — follow both approval points below.
   - **Extract or audit** — inventory repeated values, components and states. Report source locations, occurrence counts, severity, proposed consolidation and confidence. Mark behavior inferred from static images as unverified. Keep audits read-only.
   - **Extend or customize** — preserve public names and existing instances. Compare a proposed addition against current variants and slots first. For another brand, change the smallest token set and test the original alongside it.
   - **Migrate or maintain** — map old IDs to replacements, preview affected consumers, preserve aliases during transition and give rollback instructions. Verify two representative flows before broad replacement.
   - **Document** — record shipped behavior and label proposals separately.

## Run a new build

1. Follow [Research and directions](references/directions.md). Show three comparable visual proposals with a reasoned recommendation. **Pause for selection before production work.**
2. Define [foundations and themes](references/foundations.md). Build a vertical slice with a button, field, feedback and overlay on the same task. Apply [platform and motion rules](references/platforms.md). Show Arabic and English, default and alternate appearance, plus a failed action and recovery. **Pause for component approval before scaling.**
3. Complete the [core inventory](references/components.md) for each target. Add specialized patterns only where a workflow requires them. Reuse [the component template](assets/component.md).
4. Deliver Figma, code, documentation and tokens using [handoff and checks](references/delivery.md). Preserve explicit narrower requests. Report progress by implemented versus planned components for each platform.

Honor prior approvals. In explicit autonomous mode, record the choice and tradeoffs at each gate and continue. Do not publish shared libraries or change live products unless requested. Keep feedback project-local unless the user approves a library-wide change.

## Verify tokens

Run from this skill directory with Python 3.9+.

```sh
python3 scripts/check_tokens.py assets/example.tokens.json assets/contrast.json
```

Replace both paths with project files for each resolved theme. Follow the supported subset in [foundations](references/foundations.md). Run the project's full schema validator separately. Report skipped tests with the reason, environment and remaining verification.
