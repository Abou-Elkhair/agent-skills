# Persona-based usability walkthrough

Label the exercise “محاكاة استخدام وفق الشخصية” or “Simulated usability walkthrough”. This is an expert prediction, not participant research. Use [task scenarios](https://www.nngroup.com/articles/task-scenarios-usability-testing/) as background. Never invent participant quotes, emotion, success rates, SUS, SEQ, eye tracking, human completion times or statistical confidence.

## Intake

Accept prose, a persona document, URL, flow ID, screenshots, recording or a task list. Reuse supplied details. Ask only for missing essentials. Offer this copyable intake if needed.

- الشخصية والدور والصلاحيات، الخبرة بالمجال وبالمنتج، اللغة واحتياجات الوصول
- الجهاز وطريقة الإدخال وسياق الاستخدام وأي قيود على الوقت أو الشبكة
- رابط البروتوتايب ونقطة البداية والبيانات التجريبية المتاحة
- لكل مهمة، الهدف والنتيجة اللي تثبت النجاح، وأي إجراءات ممنوعة
- اختياري بعد الجولة الأولى، المسار المتوقع أو معايير قبول إضافية

Record unknowns. Do not stereotype skills based on age, ethnicity or role. Define one starting state and observable success criterion per task. Preserve requested order and dependent tasks. If a prompt gives the answer (“click the funnel”), preserve the original and propose a goal-only equivalent. Label guided runs. If a known path, prior audit or earlier task reveals answers, disclose that exposure. Do not claim a blind test.

## Pass A — attempt first

1. Start from the actual presentation link or agreed screen. Use available authorized interactive controls. Use synthetic test data. Stay in a prototype or sandbox and stop before live submission, payment, deletion, external messaging or permission changes. Document the stop. Do not change Figma files or leave comments.
2. Base navigation on visible cues, keyboard focus or accessible controls appropriate to the persona. Avoid inspecting the wiring, layer names, source, hidden hotspots or reference path to find the answer. Record tool assistance if unavoidable. A screen reader walkthrough needs real assistive output to verify speech.
3. Before each action record the salient cue, selected control and expected outcome in brief observational terms. Capture the first action even when wrong. Perform one action and log the observed response, frame, input, detour, recovery and evidence. Keep hypothetical reactions in a separate column. Never supply private reasoning traces.
4. Try plausible alternate routes when stalled. Stop after two unsuccessful recovery attempts at the same obstacle unless the task specifies another limit. Record the last reachable state. Distinguish missing wire, permission wall, browser failure, unavailable data and confirmed UI behavior. A dead prototype link does not establish a production defect.
5. Confirm the end condition, including persistence and side effects. Reaching a confirmation screen alone may be insufficient. Reset independent tasks and personas. Record any state or knowledge carryover. For multiple personas compare matched conditions and avoid invented behavioral differences.

## Pass B — diagnose

Now inspect intended flows or documentation. Compare actual sequence against any valid solution. Do not penalize a successful alternative. Attribute friction to exact evidence. Map to H IDs, UX principles, system rules and applicable accessibility checks. Give one minimal correction and a retest from the same start. For each high-risk prediction, write a neutral prompt to test with real participants and the observable behavior that would disprove it.

## Return per persona × task

- Start, goal, device, permissions, assistance, task dependency and evidence mode.
- Timeline table with step, frame, visible cue, action, expected result, observed result, possible user interpretation and evidence ID. Link available safe captures or node IDs. Do not fabricate screenshots.
- Outcome: completed independently, completed with help, partial, failed, blocked by environment/prototype, or untested. Use failed only when usable interaction and evidence establish the goal was missed. Count observed actions, backtracks and retries for the agent run only. Report a first-action match only when a valid path is known. Separate guided rescue from unaided outcome.
- Include a brief first-person illustration explicitly labeled “توقع افتراضي” if requested. Never present it as testimony. Show recommendations after the attempt so the walkthrough remains distinct from expert advice.
- Static-only evidence: report a predicted first choice and next uncertainty. Mark execution untested. Do not count clicks or mark completion. A recording supports observations about that recording only.

Example: a reviewer opens an overdue case from a filtered list and returns. The prototype returns to an unfiltered list. Log both visible filter states. Possible impact: losing the remaining cases. Check whether the reset was specified or only a prototype limitation. Retest by verifying filter, sort, page and focus after return.
