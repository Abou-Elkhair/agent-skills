# Evaluation and design decisions

Run a cognitive walkthrough at each task step. Would the user know the next action, recognize the control, connect it to the goal and understand the result? Apply [Nielsen's heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) to observed problems. Check status, familiar language, user control, consistency, prevention, recognition, efficiency, minimalism, recovery and help. Use grouping, choice load and target size to explain specific findings. Avoid diagnosing intent.

For each finding record location, observed fact, likely consequence, alternative interpretation, source, proposed change and validation task. Severity 0 no issue, 1 cosmetic, 2 friction with easy recovery, 3 major disruption, 4 blocked critical task or serious harm. Consider impact, frequency and persistence. State what is unknown. A predicted problem is not evidence that real users experienced it.

## Scoring

Freeze criteria before scoring. The supplied weights are adjustable per study and sum to 100. Define scenario-specific success for each criterion. Score 1 blocked, 2 major workaround, 3 core task achieved with friction, 4 smooth with minor gaps, 5 clear completion and verified recovery. Require evidence and rationale for every score. For feedback, abstain if the sample is weak. Rate observed accessibility indicators only and disclose untested checks. Keep trust-critical failures visible regardless of score.

Coverage = sum of assessed weights. Score out of five = sum(weight × rating) / coverage. Example with only usability 20 at 4 and feature quality 15 at 3 gives 125/35 = 3.57 with 35% coverage. Never replace missing observations with zero. Do not rank different subsets, different task cohorts or coverage below 80%. The threshold is an editorial safeguard. Recalculate on common criteria and test weight sensitivity before making a ranking claim. Report ties when the order depends on uncertain inputs.

## Synthesis

Build a short evidence-linked SWOT per relevant product. Treat internal strengths/weaknesses separately from external opportunities/threats. Group unmet needs by missing capability, poor execution, trust, localization and access. Distinguish a market gap from missing research. Include an alternative explanation and disconfirming evidence.

For each recommendation link pain → feature evidence → desired outcome → interaction → success measure. Assign impact, business value, effort estimate, risk and confidence with rationale. Mark unconfirmed cost as an estimate. Map impact vs effort and assign Must, Should, Could or Won't this release. Keep dependencies and excluded items visible. Competitor prevalence alone is insufficient for MVP scope.

Deliver an ordered MVP and later roadmap, sitemap and navigation, priority task flows including failure and handoff, UI and content rules, assumptions, research questions and falsifiable tests. For example, test whether users can distinguish an initiated transfer from a completed one before retrying. Avoid invented benchmarks. Label every proposed threshold as a target. Include source IDs in the brief to support design handoff.
