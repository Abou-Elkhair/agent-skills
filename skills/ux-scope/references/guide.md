# Requirements workshop

## Prioritization discipline

Use the [Agile Alliance user story guidance](https://agilealliance.org/glossary/user-stories/) for small value-bearing slices and [Intercom RICE](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/) for optional ranking. A Must is a release blocker with a named consequence. A Should has a viable workaround. A Could is the first cut when constrained. Won't applies to this release.

RICE = reach in a common period × impact × confidence as a fraction / effort in person-months. Example only: 200 affected users × 2 × 0.5 / 4 = 50. Hold the window and scale fixed. If effort is unknown, omit the number. Qualitative urgency and mandatory requirements remain visible independently. Test whether uncertain estimates change the order.

## Worked example

N1 → R1. As the author, I need to see the reason linked to my returned revision so I can correct the right work. Assume the supplied policy allows only the assigned reviewer to return a pending version with a reason.

| ID | Given | When | Then |
|---|---|---|---|
| AC1 | Assigned reviewer and pending v3 | Return with a reason | Version v3 becomes returned and author sees the same reason |
| AC2 | Required reason and only spaces | Submit | No state change, preserve draft and focus error |
| AC3 | Other reviewer already processed v3 | Submit stale decision | Show updated state, prevent overwrite and allow inspection |
| AC4 | Viewer without decision permission | Attempt action | Enforce denial and do not expose restricted data |

These are illustrative conditions. If resubmission or terminal rejection is unspecified, leave it open. Never collapse return and rejection simply because both have comments.

## Content contract

For every important status define internal value, display text by locale, responsible role, timestamp semantics, next action and missing-data fallback. Separate missing values from zero. List audit, privacy, performance and accessibility criteria with measurable evidence or an open question. Do not invent legal obligations or service-level targets.

## Framework

Use [Jesse James Garrett, The Elements of User Experience](https://www.peachpit.com/content/images/9780321683687/samplepages/0321683684.pdf), chapter 4, as the conceptual foundation. The deliverables and validation conventions here are project practices.
