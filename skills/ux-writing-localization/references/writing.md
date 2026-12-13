# Product writing decisions

Read the task as a transition. Who acts? What is true now? What changes immediately? What remains reversible? Which next step is actually available? Preserve distinctions such as pending, declined, canceled, expired and unknown. Never infer backend behavior from a red banner.

| Surface | Rule | Example |
| --- | --- | --- |
| Screen title | Name the user task or object. Keep it distinct from the subtitle. | Review transfer / مراجعة التحويل |
| Primary action | Use the precise outcome, including the object when ambiguity matters. | Schedule payment / جدولة الدفعة |
| Form | Keep a persistent label, use the hint for format or eligibility and the placeholder for a sample. | Request ID / رقم الطلب |
| Validation | State what needs fixing beside the relevant control. Include the real constraint only if supplied. | Enter a valid email address / أدخل عنوان بريد إلكتروني صالحًا |
| Empty | Distinguish first use, filtered results and lack of permission. Offer only supported actions. | No matching reports / لا توجد تقارير مطابقة |
| Destructive dialog | Name the object and consequence. Match button to action. Avoid vague yes/no decisions. | Remove access / إلغاء صلاحية الوصول |
| Success | State the confirmed result. Avoid claims about delivery or approval after mere submission. | Request submitted / أُرسل الطلب |
| Status unknown | Prevent repeated irreversible actions. Offer a verified status path if available. | We couldn't confirm the transfer / تعذّر تأكيد حالة التحويل |
| Accessibility | Make repeated controls distinguishable by context, retain the visible label in the accessible name, avoid color-only instructions. | Download March report / تنزيل تقرير مارس |

## Write from a story

Extract actor, triggers, constraints and confirmed states. Write only needed surfaces in task order. Keep button voice consistent. For a reviewer required to explain a rejection, use “سبب الرفض”, “أدخل سبب الرفض.” and “رفض الطلب”. If the product returns an unknown outcome, do not tell the reviewer to repeat the action. For an AI assistant distinguish a drafted instruction, a request for permission and a completed operation. Never imply an action ran because it was suggested.

## Audit

For each evidenced issue give location, current text, impact, replacement and one brief reason. Order by blocked or dangerous decisions, recoverable confusion, then polish. Assess clarity, consistency, cognitive load, terminology, market, tone, inclusivity, error prevention and next steps. Identify assumptions and separate observed clipping from predicted expansion. Use a table for audit unless copy blocks were requested. A screenshot alone cannot prove accessible names or announcements.

## Reference decisions

- [GOV.UK validation](https://design-system.service.gov.uk/patterns/validation/) for field-level recovery and error summaries.
- [Apple interface writing](https://developer.apple.com/videos/play/wwdc2025/404/) for succinct labels and action language.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for labels, instructions, error identification, suggestions and status messages.
- [Atlassian content](https://atlassian.design/content/) for consistent terminology and tone across workflows.
