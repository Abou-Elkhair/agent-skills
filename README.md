# Agent Skills

أربع مهارات لتصميم المنتجات الرقمية ومراجعتها. يمكنك استخدام كل مهارة بشكل مستقل، أو الجمع بينها للبحث عن فرص في السوق وتصميم الواجهات وتكييف محتواها مع جمهورك.

[التثبيت في Codex](#codex) · [التثبيت في Claude](#claude) · [التثبيت في Claude Code](#claude-code)

| متى تستخدمها؟ | المهارة |
| --- | --- |
| فهم المنافسين وتحديد الفرص | `ux-competitive-analysis` |
| بناء نظام التصميم وتطبيقه | `design-system-architect` |
| كتابة الواجهة وترجمتها | `ux-writing-localization` |
| مراجعة التصميم ومحاكاة استخدام النموذج الأولي | `ui-ux-qc` |

## [UI & UX Design QC](skills/ui-ux-qc/SKILL.md)

أرسل التصميم والمرجع المعتمد وحدّد المهمة الأساسية. تراجع المهارة المكوّنات والمتغيرات والحالات والأيقونات والطباعة والمسافات، وتقارن التصميم بالتنفيذ عند توفره. تشمل المراجعة مبادئ Nielsen العشرة، و٣٠ قانونًا ومفهومًا من Laws of UX، وفحوصًا لإمكانية الوصول وفق WCAG 2.2 ودعم العربية والإنجليزية.

تحصل على ملاحظات مرتبة حسب الخطورة، مع موضع المشكلة والدليل وأثرها والتعديل المقترح واختبار قبول. إذا أرسلت صورة فقط، تميّز المهارة بين ما يظهر في الصورة وما يحتاج لفحص الملف أو تجربة التفاعل.

### مراجعة التصميم

> `$ui-ux-qc` راجع شاشات QC باستخدام CAS وReports كمراجع فقط. افحص الأيقونات وحالات الجدول باللغتين، واكتب ملاحظات جاهزة للصق في Figma من غير تعديل الملف.

### محاكاة اختبار قابلية الاستخدام

> `$ui-ux-qc` جرّب [رابط البروتوتايب] من [شاشة البداية] كمراجع بيانات جديد على المنصة، يستخدم لابتوب وواجهة عربية بصلاحية قراءة فقط. اعثر على أحدث فحص فاشل، حدّد سبب الفشل، ثم ارجع لنفس النتائج. النجاح يعني معرفة السبب والاحتفاظ بالفلتر والترتيب. سجّل أول اختيار وأي تراجع وما توقّعته وما حدث بالفعل.

تبدأ المحاكاة قبل مراجعة المسار المثالي. يوضّح التقرير نتيجة كل مهمة لكل شخصية ويفصل سلوك النموذج المرصود عن ردود الفعل المفترضة. عند تعذّر التفاعل، تحصل على توقّعات وخطة اختبار. تتطلب معرفة سلوك المستخدمين الفعلي إجراء اختبار معهم.

[محاكاة المهام](skills/ui-ux-qc/references/persona.md) · [قوانين تجربة المستخدم](skills/ui-ux-qc/references/behavior.md) · [فحص الواجهة](skills/ui-ux-qc/references/inspection.md) · [التقرير وإعادة الاختبار](skills/ui-ux-qc/references/report.md)

## [UX Competitive Analysis](skills/ux-competitive-analysis/SKILL.md)

ابدأ بوصف المنتج والجمهور والقرار الذي تريد اتخاذه. تبحث المهارة عن منافسين محليين وإقليميين وعالميين، ثم تقارن خطوات إنجاز نفس المهمة في كل منتج. يستهدف البحث المتعمق ستة منافسين على الأقل عند توفر أدلة مناسبة.

- **المزايا وتجربة الاستخدام** — توضّح ما تفعله كل ميزة، وكيف يصل إليها المستخدم، وأين قد يتعثر. تربط الخطوات بلقطات حقيقية عند توفرها والسماح باستخدامها.
- **آراء المستخدمين** — تفصل تقييم التطبيق عن المراجعات الخاصة بكل ميزة، وتعرض المدح والشكاوى وحجم العينة وحدودها.
- **قرارات المنتج** — ترتّب فرص التحسين، وتقترح نطاق الإصدار الأول وهيكل المعلومات ومسارات الاستخدام، مع مصادر وتوصيات قابلة للاختبار.

### مثال تطبيقي

> نصمّم تطبيق حجوزات عيادات في مصر. قارن تغيير الموعد عند المنافسين. كيف يعرف المريض أن التغيير تأكد؟ اعرض الشاشات المتاحة وآراء المستخدمين، واقترح مسارًا يحافظ على الحجز الأصلي إذا تعذّر التعديل.

تشمل المخرجات الافتراضية تقرير HTML تفاعليًا ونسخة PDF وملف Excel وموجز تصميم `design-brief.md`. يتطلب البحث المباشر وصولًا إلى المصادر. يوضّح [دليل التصدير](skills/ux-competitive-analysis/references/delivery.md) متطلبات إنشاء الملفات.

[تحليل المزايا](skills/ux-competitive-analysis/references/features.md) · [تحليل الآراء](skills/ux-competitive-analysis/references/feedback.md) · [منهج التقييم](skills/ux-competitive-analysis/references/evaluation.md) · [قالب البحث](skills/ux-competitive-analysis/assets/study.json)

## [Design System Architect](skills/design-system-architect/SKILL.md)

استخدم هذه المهارة لبناء نظام تصميم جديد أو تحويل متطلبات المنتج إلى شاشات تعتمد على مكتبة المكوّنات الموجودة في مشروعك.

- **بناء نظام جديد** — تقارن ثلاثة اتجاهات بصرية على نفس المهمة. بعد اختيار الاتجاه، تحدّد الألوان والخطوط والمسافات وتعرض عيّنة تفاعلية للمراجعة قبل استكمال المكتبة.
- **تصميم شاشات بنظام معتمد** — تربط كل قاعدة عمل بالمكوّن المناسب وحالاته، وتحدّد ما يمكن إعادة استخدامه وأين تحتاج المكتبة إلى إضافة.
- **دعم منصات وهويات متعددة** — تضبط سلوك المكوّنات للويب وAndroid وiOS، وتفصل قيم الألوان والخطوط عن المكوّنات لتسهيل تخصيص الهوية لكل عميل.
- **مراجعة التنفيذ** — تقارن التصميم في Figma بالكود، وتراجع التباين والتنقّل بلوحة المفاتيح واتجاه الواجهة وحالات التحميل والخطأ.

### مثال تطبيقي

> استخدم مكتبة المشروع لتصميم شاشة تغيير موعد الحجز. يظلّ الموعد الحالي مؤكدًا حتى ينجح حجز الموعد الجديد. صمّم الشاشة بالعربية والإنجليزية.

تغطي النتيجة اختيار الموعد ومراجعة التغيير وانتظار التأكيد، وما يراه المستخدم إذا أصبح الموعد الجديد غير متاح. أرفق رابط مكتبة Figma أو حدّد مسارها في المشروع لمطابقة المكوّنات المعتمدة.

[تطبيق نظام موجود](skills/design-system-architect/references/apply.md) · [المكوّنات الأساسية](skills/design-system-architect/references/components.md) · [سيناريوهات الاختبار](tests/scenarios.md)

## [UX Writing & Localization](skills/ux-writing-localization/SKILL.md)

استخدم هذه المهارة لكتابة نصوص الواجهة من متطلبات المنتج، أو تحسين نص موجود، أو ترجمة شاشة كاملة بما يناسب جمهورها. تراعي المهارة وظيفة كل عنصر، والمساحة المتاحة، والمصطلحات المعتمدة في المشروع.

- **كتابة المحتوى ومراجعته** — تصيغ عناوين الشاشات والأزرار ورسائل الخطأ والتأكيد، وتوضّح للمستخدم ما حدث وما يمكنه فعله بعد ذلك.
- **ترجمة الشاشات** — تستخرج النصوص الظاهرة في لقطة الشاشة، بما فيها الجداول والرسوم البيانية والنصوص المساعدة، وتقدّم ترجمة كل عنصر في مربع مستقل جاهز للنسخ.
- **النقل الحرفي** — يحافظ طلب `Get Text` على النص بلغته الأصلية وترتيبه وأخطائه الإملائية، مع تحديد الأجزاء غير المقروءة.
- **توحيد المصطلحات** — تستخدم قاموسًا مستقلًا لكل مشروع، وتراجع مفاتيح ملفات الترجمة والمتغيّرات مثل `{userName}` حتى تظل صالحة للاستخدام في الكود.

### مثال تطبيقي

> عرّب شاشة تغيير الموعد للسوق السعودي. حافظ على رقم الحجز، واكتب كل عنصر في مربع منفصل. اقترح بديلًا أقصر لو مساحة الزر محدودة.

إذا ظهر في الشاشة نص يفيد بأن الموعد الجديد لم يعد متاحًا، وكان الحجز الأصلي ما زال مؤكدًا، يمكن أن تكون الصياغة كالتالي.

| العنصر | النص المقترح |
| ---: | ---: |
| العنوان | الموعد الجديد لم يعد متاحًا |
| الرسالة | حجزك الحالي ما زال مؤكدًا. اختر موعدًا آخر. |
| الزر | اختيار موعد آخر |

[ترجمة الشاشات](skills/ux-writing-localization/references/screens.md) · [قالب قاموس المصطلحات](skills/ux-writing-localization/assets/glossary.csv) · [فحص ملفات الترجمة](skills/ux-writing-localization/references/catalogs.md) · [سيناريوهات الاختبار](tests/copy-scenarios.md)

## تثبيت المهارات

يمكنك تثبيت مهارة واحدة أو أكثر. إذا كان المستودع خاصًا، استخدم حساب GitHub لديه صلاحية القراءة. لا تضع كلمة المرور أو رمز الوصول في المحادثة.

### Codex

انسخ رسالة المهارة المطلوبة إلى محادثة في Codex. لتثبيت عدة مهارات، أرسل كل رسالة على حدة.

**Design System Architect**

```text
$skill-installer
Install design-system-architect from the following GitHub folder for all my projects.
https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/design-system-architect
Keep existing skills unchanged and verify the installation.
```

**UX Writing & Localization**

```text
$skill-installer
Install ux-writing-localization from the following GitHub folder for all my projects.
https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/ux-writing-localization
Keep existing skills unchanged and verify the installation.
```

**UX Competitive Analysis**

```text
$skill-installer
Install ux-competitive-analysis from the following GitHub folder for all my projects.
https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/ux-competitive-analysis
Keep existing skills unchanged and verify the installation.
```

**UI & UX Design QC**

```text
$skill-installer
Install ui-ux-qc from the following GitHub folder for all my projects.
https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/ui-ux-qc
Keep existing skills unchanged and verify the installation.
```

**للتحقق**، افتح محادثة جديدة واكتب `$` ثم اختر اسم المهارة. جرّب أحد الطلبات التالية.

- `$design-system-architect` صمّم شاشة تغيير الموعد باستخدام مكوّنات المشروع.
- `$ux-writing-localization` عرّب الشاشة المرفقة للسوق السعودي، وضع كل نص في مربع مستقل.

- `$ux-competitive-analysis` قارن تجربة تعديل المواعيد في تطبيقات حجز العيادات في مصر.

- `$ui-ux-qc` جرّب تغيير الموعد كمستخدم جديد ثم راجع الأخطاء وحالات الاسترجاع.

### Claude

تعمل هذه الطريقة في المتصفح وتطبيق سطح المكتب. تحتاج إلى ملف ZIP مستقل لكل مهارة.

1. من أعلى صفحة المستودع في GitHub، اختر **Code → Download ZIP** ثم فكّ الضغط.
2. افتح مجلد `skills` واضغط مجلد المهارة المطلوب بالكامل. على الماك، انقر بزر الفأرة الأيمن على المجلد واختر **Compress**. تأكد من وجود `SKILL.md` داخل مجلد المهارة مباشرةً.
3. افتح [Claude Plugins](https://claude.ai/plugins) واختر **Add → Upload plugin**. إذا ظهرت لك واجهة **Customize**، اتبع **Customize → Skills → + → Create skill → Upload a skill**.
4. ارفع الملف المناسب من الجدول وفعّل المهارة. كرّر الخطوة لكل مهارة تريد استخدامها.

| المهارة | المجلد المطلوب ضغطه | الملف الذي ترفعه |
| --- | --- | --- |
| Design System Architect | `skills/design-system-architect` | `design-system-architect.zip` |
| UX Writing & Localization | `skills/ux-writing-localization` | `ux-writing-localization.zip` |
| UX Competitive Analysis | `skills/ux-competitive-analysis` | `ux-competitive-analysis.zip` |
| UI & UX Design QC | `skills/ui-ux-qc` | `ui-ux-qc.zip` |

**للتحقق**، ابحث عن المهارة ضمن **Your plugins** أو **Skills** واطلب استخدامها بالاسم في محادثة جديدة. إذا تعذّر تفعيلها، راجع **Settings → Capabilities** وتأكد من تفعيل **Create and edit files** أو **Code execution and file creation**.

### Claude Code

اكتب `/skills` أولًا. إذا وجدت المهارة ضمن `claude.ai sync`، يمكنك استخدامها مباشرةً. للتثبيت المحلي على macOS أو Linux، اتبع الخطوات التالية.

**١. افتح مجلد المستودع في الطرفية.** إذا لم تكن لديك نسخة محلية، نفّذ الأمرين مرة واحدة.

```sh
git clone https://github.com/Abou-Elkhair/agent-skills.git
cd agent-skills
```

**٢. من المجلد الرئيسي للمستودع، نفّذ أوامر المهارة المطلوبة.** تنشئ هذه الأوامر رابطًا محليًا يتيح استخدام المهارة في جميع مشاريعك على الجهاز. احتفظ بالمستودع في مكانه حتى يظل الرابط صالحًا.

**Design System Architect**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/design-system-architect/SKILL.md && ln -s "$PWD/skills/design-system-architect" "$HOME/.claude/skills/"
```

**UX Writing & Localization**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/ux-writing-localization/SKILL.md && ln -s "$PWD/skills/ux-writing-localization" "$HOME/.claude/skills/"
```

**UX Competitive Analysis**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/ux-competitive-analysis/SKILL.md && ln -s "$PWD/skills/ux-competitive-analysis" "$HOME/.claude/skills/"
```

**UI & UX Design QC**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/ui-ux-qc/SKILL.md && ln -s "$PWD/skills/ui-ux-qc" "$HOME/.claude/skills/"
```

**٣. تحقّق من التثبيت.** افتح Claude Code واكتب `/skills`، ثم استخدم `/design-system-architect` أو `/ux-writing-localization` أو `/ux-competitive-analysis` أو `/ui-ux-qc` متبوعًا بطلبك. إذا ظهر `File exists` أثناء الربط، تحقّق من النسخة الموجودة قبل إجراء أي تغيير.

**التحديثات** — لتحديث الروابط المحلية في Claude Code، نفّذ `git pull --ff-only` من مجلد المستودع. النسخ المثبّتة عبر رسائل Codex أو ملفات ZIP لا تتحدّث تلقائيًا عند تغيير المستودع.

[دليل Codex](https://developers.openai.com/codex/skills/) · [دليل Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [دليل Claude Code](https://code.claude.com/docs/en/skills)

## استخدام المكتبة وتطويرها

احتفظ بملفات كل مهارة ومراجعها وأدواتها داخل المجلد نفسه. يتطلب تعديل ملفات Figma مباشرةً صلاحية الكتابة على الملف المستهدف.

لتشغيل الاختبارات الآلية من المجلد الرئيسي للمستودع، استخدم Python 3.9 أو أحدث.

```sh
python3 -B -m unittest discover -s tests -v
```

## قريبًا

سنضيف مهارات جديدة إلى المكتبة لتغطية المزيد من مهام البحث والتصميم وتطوير المنتجات الرقمية.
