# Report and regression checks

Answer the decision first. When simulation was requested, present task outcomes and the timeline before expert findings.

1. Scope: artifact/version, reference, task, roles, sampled screens versus total, states, language, platform, method and limitations.
2. Decision for reviewed scope: hold for confirmed blockers, resolve material findings, no blocker observed in tested scope, or insufficient evidence. State unresolved release risks. Separate usability judgment from system compliance and accessibility. Never certify an entire product from a sample.
3. Prioritized register: ID, location, state, actual vs expected with evidence, user consequence, severity, confidence, principle or requirement, minimal fix, owner and acceptance test. Provide copy-ready Arabic or English comments for the top issues. Never post them automatically.
4. Coverage: per component and system rule, H1–H10 ledger, relevant UX principles and trade-offs, accessibility criteria, language and devices. Include evidence of good patterns to preserve. Keep technical detail after urgent fixes.
5. Retest: carry IDs across versions. Repeat with the same inputs, role, device and locale. Compare surrounding states and opposite direction. Mark fixed, partial, persists, regression or not retested. Never close an issue from a promise.

## Rating discipline

Use [Nielsen's severity scale](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/). Consider impact, frequency and persistence. Distinguish observed recurrence in components from actual user frequency, which may be unknown.

- S4 catastrophic: critical task impossible without recovery or credible serious irreversible harm. Recommend blocking release for affected scope.
- S3 major: substantial errors, repeated loss of work or serious barriers with difficult workaround.
- S2 minor: recoverable friction, avoidable effort or delay.
- S1 cosmetic: visual polish with no demonstrated task impairment.
- S0 no usability issue. Do not count as a defect.

Assign evidence confidence separately. A missing screen is unverified, not S4. Flag high-risk unknowns for prompt testing. Design system violations can have no demonstrated usability impact. Do not multiply severity by the number of principles cited.

Use pass, fail, unverified and not applicable with reasons. If useful calculate system compliance = passed / (passed + failed) and coverage = (passed + failed) / (passed + failed + unverified), excluding N/A. Define the unit as one applicable rule × instance × state and report counts, denominators and scope. Empty denominator means unknown. Do not turn UX theories into a composite score.

## Example only

QC-01 · Results → Details → Back · S2 if recoverable. Before: “Open”, page 3. After: all records, page 1. Approved behavior requires preserving filters. Users must reconstruct the query. H3/H6, working memory. Keep query and focus keyed to the originating row. Given a filtered, sorted page, when closing details by button or Escape, then restore filters, sorting, page, scroll position and focus. Retest in RTL and LTR. If only a screenshot is available, replace this finding with an unverified test.

Figma comment format: “[QC-01] الرجوع من التفاصيل بيشيل فلتر الحالة. احتفظ بالفلتر وترتيب النتائج، ورجّع التركيز للصف اللي فتحنا منه التفاصيل.”
