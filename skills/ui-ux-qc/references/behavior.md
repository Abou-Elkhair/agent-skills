# Behavioral review

Apply [Nielsen's 10 heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) once. For each give a status and evidence or the missing test. Evaluate a specific task and state, not general design quality.

| ID | Principle | Probe |
|---|---|---|
| H1 | Visibility of system status | After Apply, can I tell which filter is active, what is pending, and whether the count is current? |
| H2 | Match with the real world | Do names, units, dates, order and verbs match the role's vocabulary and workflow? |
| H3 | User control and freedom | Can I back out, undo or recover without losing unrelated selections, sort, page or work? |
| H4 | Consistency and standards | Does one icon mean one action throughout? Check platform conventions as well as library rules. |
| H5 | Error prevention | Try incompatible dates, duplicate submits, wrong-record actions and accidental deletion. Are consequences visible before commitment? |
| H6 | Recognition rather than recall | Can I compare current and proposed values without remembering another screen? Are selected records visible? |
| H7 | Flexibility and efficiency | Can novices discover the task and frequent users repeat it efficiently? Test keyboard and safe bulk operations. |
| H8 | Aesthetic and minimalist design | Which competing item obscures the decision? Preserve critical context and useful expert density. |
| H9 | Recognize, diagnose and recover from errors | Trigger an error safely. Check specific cause, repair, retained input and retry. |
| H10 | Help and documentation | For ambiguous or risky steps, can I find concise, contextual instructions with an example? |

## Laws of UX

Use the [Laws of UX collection](https://lawsofux.com/) as reasoning prompts. These include principles, effects and heuristics with different evidence strength. They are not universal pass/fail standards. For each applicable concern show stimulus → predicted difficulty → design change → way to test. No arbitrary menu limits, conversion estimates or latency claims.

| Principle | Inspect and test |
|---|---|
| Fitts | Compare hit area, travel, adjacent risks and reach from the previous action. Test mis-taps independently of glyph size. |
| Hick | Compare competing decisions, familiarity and grouping. Measure time to choose correctly, including extra navigation. |
| Jakob | Compare familiar controls and gestures with conventions on this platform. Test first-click expectations. |
| Miller | Count values users must remember across steps. Keep comparisons visible. Never impose seven menu items. |
| Doherty threshold | Observe real input feedback and long waits under realistic conditions. Separate acknowledgment from completion. |
| Tesler | Identify work the system can safely automate. Leave consequential choices visible and correctable. |
| Postel | Accept benign input variations. Show normalized output. Confirm ambiguous dates, identity and amounts. |
| Parkinson | Inspect open-ended work and deadlines. Offer progress, save and resume rather than artificial urgency. |
| Proximity | Is a label closer to its field than a neighbor? Test row-to-action attribution. |
| Common region | Check whether borders and surfaces group the right filters, totals and records. |
| Similarity | Check that look-alike controls behave alike and different states can be distinguished. |
| Uniform connectedness | Follow lines and connectors in steppers and trees. Do they imply a false dependency? |
| Prägnanz | At a glance can people parse the main shape, hierarchy and path without decoding ornament? |
| Chunking | Group related fields around meaningful subgoals. Test scanning and correction. |
| Cognitive load | Identify competing tasks, repeated conversions and avoidable context switches. |
| Working memory | Check if interruptions erase essential values or the user's place. |
| Choice overload | Compare recommendations, grouping and search while keeping expert options accessible. |
| Mental model | Ask what users expect to change locally, globally or permanently. Compare with actual scope. |
| Selective attention | Test whether alerts remain visible during the primary task and at zoom. |
| Von Restorff effect | Check whether distinct styling isolates the important event or promotes a distraction. |
| Serial position effect | Test discoverability of important middle items instead of assuming people overlook them. |
| Aesthetic-usability effect | Check task success separately from perceived polish. |
| Goal-gradient effect | Confirm remaining effort is truthful and tracks real progress. |
| Peak-end rule | Inspect the most stressful step and final receipt, next action and recovery. |
| Zeigarnik effect | Check unfinished tasks, return cues and drafts without coercive prompts. |
| Flow | Trace interruptions, forced resets and focus loss during repeated work. |
| Paradox of the active user | Test whether the first useful action is discoverable without reading a tour. |
| Cognitive bias | Inspect defaults, framing and unequal choices for misleading pressure. |
| Occam's razor | Compare simpler paths against loss of clarity, control and safeguards. |
| Pareto principle | Use analytics to identify frequent work if available. Do not assume an 80/20 split or ignore rare risks. |

When principles conflict, state the trade-off. A dense table may aid expert comparison. Test grouped inline actions versus an overflow menu by first-click accuracy, completion, errors and keyboard effort. Never hide essential safeguards for fewer clicks.
