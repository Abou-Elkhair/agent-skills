# Design System Architect

مكتبة شخصية لتصميم المنتجات بالعربي والإنجليزي. استخدم نفس المهارة لبناء نظام جديد أو تطبيق نظام معتمد على مشروع. لو عندك نظام جاهز، حدّد مكانه في ملفات المشروع أو ابعت رابط فيجما بصلاحية قراءة.

[Skill](skills/design-system-architect/SKILL.md) · [Apply a system](skills/design-system-architect/references/apply.md) · [Core components](skills/design-system-architect/references/components.md) · [Test cases](tests/scenarios.md)

## One skill, different starting points

| Ask | Expected first output |
| --- | --- |
| ابني نظام تصميم لتطبيق حجوزات بالعربي والإنجليزي | Three researched directions, then wait for selection |
| استخدم مكتبة المشروع لبناء صفحة تعديل الحجز | Map business rules to existing components, then build the requested UI |
| راجع تباين الثيم الجديد | Scoped findings with evidence |
| حسّن رسالة الخطأ بس | Ready-to-use copy |

Version 0.1.0 includes one portable skill folder. Keep its references, scripts and assets together. Project libraries, user research, fonts, Figma access and build tools are separate inputs. No automatic account connection, publication or installation is configured.

## Maintenance

Run `python3 -B -m unittest discover -s tests -v` from the repository root with Python 3.9+. Rehearse [behavioral scenarios](tests/scenarios.md) separately after workflow changes. Keep real client material outside this repo. Describe changes and record which scenarios were actually run.
