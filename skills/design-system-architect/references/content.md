# Interface design and bilingual writing

Start with the user's decision and the information needed to make it. Order heading, key evidence, action and recovery by task. Use alignment and spacing before adding cards, shadows or decoration. Preserve supplied components and hierarchy. Verify the screen with real long strings and at its narrowest target.

For a copy-only request, return ready-to-paste strings in the requested language. Preserve placeholders, product terminology, legal meaning and line limits. Default to plain formal Arabic for product UI unless a locale or tone is specified. Use a verb and object for actions. State the cause only if known. Explain what is safe to do next. Never promise saved data or successful submission without confirmation.

| Situation | Arabic | English |
| --- | --- | --- |
| Filter hides all rows | لا توجد نتائج تطابق عوامل التصفية الحالية. | No results match these filters. |
| Recovery | مسح عوامل التصفية | Clear filters |
| Required field | أدخل اسم الشركة. | Enter the company name. |
| Submission outcome unknown | تعذّر تأكيد الإرسال. تحقّق من حالة الطلب قبل المحاولة مرة أخرى. | We couldn't confirm submission. Check the request status before trying again. |

For counts use locale-aware plural rules. Test 0, 1, 2, 3, 11 and 100 in Arabic. Never build a sentence by joining individually translated fragments. Check action meaning in isolation with a screen reader.
