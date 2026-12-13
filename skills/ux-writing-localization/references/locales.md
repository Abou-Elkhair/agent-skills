# Locale selection

Use the requested language and market. If only “عربي” is provided use neutral modern standard Arabic unless project evidence says otherwise. For unspecified English use clear international English. Do not silently convert currencies, calendars, time zones, units or ambiguous dates. Keep machine IDs and exact user-entered values intact.

## Arabic

- Prefer direct familiar verbs, short noun labels and plain status descriptions. Avoid filler such as “يرجى القيام بعملية”. Use neutral wording where the addressee's gender is unknown. Agree with the referent, e.g. “طلب معلّق” and “دفعة معلّقة”. Match the object's gender in a standalone status cell.
- For Saudi and UAE services preserve each authority's published service names. Verify against the project's market, not a neighboring country's terminology. Consult [Saudi DGA](https://dga.gov.sa/) and [UAE Design System](https://designsystem.gov.ae/guidelines) for government work. For Egypt use accessible standard Arabic unless brand voice or user specifies Egyptian colloquial. Example “حاول مرة أخرى” vs “جرّب تاني”.
- Use Arabic punctuation where appropriate (، ؛ ؟). Keep decimals, version dots, email and URLs intact. Follow product digit policy for labels and locale formatters for dynamic amounts. Keep leading zeros in IDs. Do not insert invisible direction controls into copy by default. Recommend isolation such as bdi for dynamic runs in implementation per [W3C bidi](https://www.w3.org/International/articles/inline-bidi-markup/index.en).
- Check cardinal categories with 0, 1, 2, 3, 11, 100 and 102 per [CLDR](https://cldr.unicode.org/index/cldr-spec/plural-rules). Example standalone count labels “لا توجد طلبات”, “طلب واحد”, “طلبان”, “٣ طلبات”, “١١ طلبًا”, “١٠٠ طلب”. Inflect dual forms for the sentence. Preserve the runtime argument and supply valid branches for the target framework. Avoid string fragments joined at runtime.

## English and other locales

Use sentence case unless a platform or approved brand specifies otherwise. Use consistent spelling by locale (US “canceled”, UK “cancelled”). Avoid idioms in global English. Prefer action verbs for CTAs, state labels for badges and complete sentences for instructions. Read the translation back as a user action and check actor and tense.

For any other target, establish script, market, register, pronouns, inflection, plural categories, line breaking and punctuation. Check [Microsoft localization resources](https://learn.microsoft.com/en-us/globalization/reference/microsoft-language-resources), CLDR and local platform guidance. Verify uncertain terms against relevant first-party terminology. If unresolved, give a clearly labeled provisional translation, flag the specific ambiguity outside copy blocks and recommend local review for regulated content. Do not present a generic translation as certified.
