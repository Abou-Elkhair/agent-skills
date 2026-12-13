# Feature, screenshot and flow protocol

Build a common vocabulary from user jobs. Keep the original product labels. Include every shortlisted competitor × key feature combination in the same scope. Use one record per product, market, platform and feature. For multiple versions or tiers split cohorts or annotate restrictions.

| Status | Required evidence |
| --- | --- |
| available | Supported outcome in the stated scope |
| partial | Identify the specific supported subset and remaining handoff |
| unavailable | Explicit exclusion for that plan, market or release |
| unknown | No decisive evidence. Explain what was checked. |

Record paid access, region, account type, rollout or version separately. Never mark a feature absent solely because it was not found. Keep the proposed product in a separate requirements column or decision log.

## Collect actual screens

1. Try official feature docs, public demos, localized App Store/Google Play galleries, authorized app sessions, then licensed Mobbin, Page Flows, Screenlane or Refero material, and timestamped walkthroughs. Follow access and reproduction conditions. Do not bypass paywalls, use private data or initiate real transactions. Use an approved sandbox for state-changing flows.
2. Inspect each asset. Classify observed capture, official marketing, third-party walkthrough, or concept. Keep inspiration separate. Exclude unrelated screenshots and invented reconstructions. Do not infer production availability from a concept.
3. Capture the entry, key decision, confirmation and failure where observable. Save approved redacted PNG/JPEG/WebP files under screens/ near the study. Preserve uncropped context where permitted. Use one record per step with feature ID, source ID, capture date, screen, step, alt text, type and evidence-based annotation. For link-only permission omit the image, cite the original and state why. Explicitly state each missing capture reason.
4. Explain what the screen shows, which action it enables, feedback, possible confusion, and what cannot be seen. Verify platform and market. A still does not establish motion timing, contrast compliance, working accessibility labels or exact design tokens.

## Walk the same task

Record entry → inputs → decision → confirmation → completion and failure recovery. Annotate screen changes, taps, required fields, choices and irreversible actions separately. State login assumptions. For recordings cite timestamps, distinguish edits and never estimate elapsed task time from stills. Mark partial flows. A shorter flow that conceals consequences may be worse.

Audit hierarchy, alignment, typography, density, colors and status cues, icons, navigation, tables/charts, copy, RTL, light/dark treatment, trust cues, feedback and transitions. Check long Arabic labels, mixed IDs, large text and handoff to native controls. Use [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/), [Material](https://m3.material.io/) and [WCAG 2.2](https://www.w3.org/TR/WCAG22/) as applicable. Document what requires a device, keyboard or screen reader.
