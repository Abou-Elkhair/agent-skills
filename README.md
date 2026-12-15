# Agent Skills

اثنتا عشرة مهارة لتصميم المنتجات الرقمية ومراجعتها، من فهم المشكلة إلى تسليم الواجهات. يمكنك استخدام كل مهارة بشكل مستقل، أو الجمع بينها للبحث عن فرص في السوق وتصميم الواجهات وتكييف محتواها مع جمهورك.

[التثبيت في Codex](#codex) · [التثبيت في Claude](#claude) · [التثبيت في Claude Code](#claude-code)

| متى تستخدمها؟ | المهارة |
| --- | --- |
| تحديد المشكلة واحتياجات المستخدم ومقاييس النجاح | [`ux-strategy`](skills/ux-strategy/SKILL.md) |
| تحديد نطاق الإصدار وقواعد العمل والصلاحيات | [`ux-scope`](skills/ux-scope/SKILL.md) |
| تنظيم المعلومات ومسارات المستخدم | [`ux-structure`](skills/ux-structure/SKILL.md) |
| بناء الوايرفريم والنموذج التفاعلي | [`ux-skeleton`](skills/ux-skeleton/SKILL.md) |
| تصميم الواجهات النهائية وتسليمها للتطوير | [`ux-surface`](skills/ux-surface/SKILL.md) |
| إدارة المراحل الخمس واستكمال مشروع قائم | [`ux-design-process`](skills/ux-design-process/SKILL.md) |
| فهم المنافسين وتحديد الفرص | `ux-competitive-analysis` |
| بناء نظام التصميم وتطبيقه | `design-system-architect` |
| كتابة الواجهة وترجمتها | `ux-writing-localization` |
| مراجعة التصميم ومحاكاة استخدام النموذج الأولي | `ui-ux-qc` |
| تصميم أيقونة أو مجموعة متناسقة من وصف وأسلوب بصري | `icon-design` |
| تحريك الأيقونات والعناصر وانتقالات الواجهة | `motion-design` |

## مراحل تجربة المستخدم

تستند المراحل الخمس إلى كتاب [The Elements of User Experience لجيسي جيمس غاريت](https://www.peachpit.com/content/images/9780321683687/samplepages/0321683684.pdf). أضفنا **UX Design Process** لتنسيق العمل بينها. يمكنك البدء من أي مرحلة إذا توفّرت مدخلاتها.

لكل مرحلة ملفاتها الخاصة وملف `handoff.json` يحمل معرّفات القرارات والمراجع والإصدار إلى المرحلة التالية. يحفظ المشروع هذه الملفات بجانب أعماله. إذا كانت الأداة تدعم المحادثة فقط، تعرض المهارة المحتوى داخل المحادثة وتوضّح ما لم يُنفّذ.

| المرحلة | ما الذي تستلمه؟ |
| --- | --- |
| Strategy | `strategy.md` · `evidence.csv` · `research-plan.md` |
| Scope | `prd.md` · `backlog.csv` · `permissions.csv` |
| Structure | `architecture.md` · `sitemap.mmd` · `flows.mmd` · `transitions.csv` |
| Skeleton | `screens.csv` · `wireframes.html` أو Figma · `interaction-notes.md` |
| Surface | `ui.html` أو Figma · `mapping.csv` · `handoff.md` |
| Design Process | `process.md` · `decisions.csv` · فحص تسلسل المراحل |

**مثال متصل** — نتابع طلب مراجعة تقرير من لحظة إعادته للمطوّر حتى ظهور سبب الإعادة في الواجهة.

### [UX Strategy](skills/ux-strategy/SKILL.md)

توازن بين هدف المشروع واحتياج كل فئة. تميّز الملاحظات الموثّقة عن الفرضيات وتقترح دراسة يمكنها تغيير القرار.

**المخرجات** — موجز استراتيجية، سجل أدلة، خطة بحث ومقاييس نجاح.

> `$ux-strategy` حلّل أسباب تكرار إرسال التقارير بعد إعادتها للتعديل. حدّد ما نعرفه وما نحتاج إلى اختباره.

[دليل العمل](skills/ux-strategy/references/guide.md) · [قالب التسليم](skills/ux-strategy/assets/template.md)

### [UX Scope](skills/ux-scope/SKILL.md)

تحوّل الاحتياجات إلى قصص مستخدمين ومتطلبات وظيفية ومحتوى. تحدّد أولويات الإصدار وتوثّق ما سيؤجّل وأسباب التأجيل.

**المخرجات** — وثيقة متطلبات المنتج، قائمة أعمال مرتّبة، مصفوفة صلاحيات ومعايير قبول.

> `$ux-scope` حدّد من يمكنه إعادة التقرير، ومتى يكون السبب إلزاميًا. اكتب اختبارات القبول وسجّل القرارات الناقصة.

[دليل العمل](skills/ux-scope/references/guide.md) · [قالب التسليم](skills/ux-scope/assets/template.md)

### [UX Structure](skills/ux-structure/SKILL.md)

تفصل بين خريطة أقسام المنتج وما يفعله المستخدم وكيف تتغيّر حالة الطلب عند انتقاله بين الأدوار.

**المخرجات** — هيكل معلومات، خرائط تنقّل وتدفّقات قابلة للتعديل، جدول انتقال الحالات.

> `$ux-structure` ارسم رحلة إعادة التقرير من المراجع إلى المطوّر. وضّح ما يحدث إذا تغيّرت النسخة أثناء المراجعة.

[دليل العمل](skills/ux-structure/references/guide.md) · [قالب التسليم](skills/ux-structure/assets/template.md)

### [UX Skeleton](skills/ux-skeleton/SKILL.md)

تحدّد ترتيب المحتوى وأماكن الإجراءات والتنقّل قبل اعتماد الشكل البصري. تربط الشاشات وتختبر الرجوع والأخطاء والحفاظ على بيانات المستخدم.

**المخرجات** — سجل الشاشات، وايرفريم تفاعلي قابل للتعديل في Figma أو HTML، وملاحظات تفاعل.

> `$ux-skeleton` ابنِ نموذجًا يفتح تفاصيل التقرير المعاد ثم يرجع للقائمة بنفس الفلاتر والترتيب.

[دليل العمل](skills/ux-skeleton/references/guide.md) · [قالب التسليم](skills/ux-skeleton/assets/template.md)

### [UX Surface](skills/ux-surface/SKILL.md)

تطبّق الهوية ونظام التصميم على الشاشات المعتمدة. تراجع التباين والنصوص الطويلة والحركة واتجاه الواجهة من دون إعادة فتح قرارات التدفق المعتمدة.

**المخرجات** — واجهات عالية الدقة، ربط المكوّنات بقيم التصميم، مواصفات الحركة والتسليم ونتائج المراجعة.

> `$ux-surface` طبّق مكتبة المشروع على شاشة التفاصيل بالعربية والإنجليزية مع حالات التحميل والخطأ.

[دليل العمل](skills/ux-surface/references/guide.md) · [قالب التسليم](skills/ux-surface/assets/template.md)

### [UX Design Process](skills/ux-design-process/SKILL.md)

تحدّد نقطة البداية من الملفات والقرارات المتاحة، وتربط كل مرحلة بالتي تليها. عند تغيّر متطلب، تحدّد الشاشات والاختبارات المتأثرة وتحتفظ بالنسخ المعتمدة.

**المخرجات** — فهرس للمخرجات، سجل للقرارات، تتبّع المتطلبات من الاحتياج إلى الواجهة، وتقرير بالفجوات المتبقية.

> `$ux-design-process` لدينا نطاق معتمد. ابدأ من هيكل المعلومات وتوقّف بعد النموذج التفاعلي. اترك الشاشات الحالية كما هي.

[دليل العمل](skills/ux-design-process/references/routing.md) · [قالب التسليم](skills/ux-design-process/assets/process.md)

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

## [Icon Design](skills/icon-design/SKILL.md)

حدّد الأسلوب البصري ووصف الأيقونة. أضف المقاس ومكان الاستخدام إن كانا معروفين. تضبط المهارة شكل الأيقونة ووزن الخط والفراغات لتظل واضحة بالحجم الفعلي. عند تصميم مجموعة، توحّد الزوايا والنسب، وفي الأسلوب ثلاثي الأبعاد تثبّت زاوية الكاميرا والخامات والإضاءة.

- **للواجهات** — «صمّم ٣ أيقونات خطية بمقاس 20×20 لحالات التقرير المعتمد والمرفوض وقيد المراجعة. عايز كل واحدة SVG بطبقات قابلة للتحريك».
- **للرسوم ثلاثية الأبعاد** — «صمّم محفظة مفتوحة بأسلوب 3D Clay بلون أخضر داكن وعملة ذهبية، بخلفية شفافة لشاشة الترحيب». حدّد إن كنت تحتاج صورة PNG أو نموذجًا قابلًا للدوران مثل GLB. يعتمد التصدير على الأدوات المتاحة.

![تقرير معتمد](skills/icon-design/assets/report-approved.svg) [ملف الأيقونة](skills/icon-design/assets/report-approved.svg) · [وصف الطبقات](skills/icon-design/assets/icon.json) · [دليل الإنتاج](skills/icon-design/references/production.md)

## [Motion Design](skills/motion-design/SKILL.md)

أرسل أيقونة أو صف الحركة المطلوبة في تصميمك، وحدّد متى تبدأ وماذا يرى المستخدم في النهاية. تضع المهارة تسلسل الحركة وتوقيتها، وتجهّز نسخة تراعي تفضيل تقليل الحركة. يمكنك استخدامها وحدها لانتقالات الواجهة والرسوم المتحركة، أو مع أيقونات المهارة السابقة.

> بعد تأكيد اعتماد التقرير، خلّي الورقة ثابتة واظهر الشارة الخضراء ثم ارسم علامة الصح مرة واحدة. لو المستخدم مفعّل تقليل الحركة، أظهر النتيجة فورًا.

نزّل [approval.html](skills/motion-design/assets/approval.html) وافتحه في المتصفح لتجربة إعادة التشغيل والعرض الثابت. راجع [قالب التوقيت](skills/motion-design/assets/timeline.md) و[دليل الحركة](skills/motion-design/references/motion.md) لتطبيق الفكرة على تصميم آخر.

## تثبيت المهارات

يمكنك تثبيت مهارة واحدة أو أكثر. إذا كان المستودع خاصًا، استخدم حساب GitHub لديه صلاحية القراءة. لا تضع كلمة المرور أو رمز الوصول في المحادثة.

### Codex

انسخ رسالة المهارة المطلوبة إلى محادثة في Codex. يمكنك أيضًا نسخ رسالة التثبيت المجمّع أدناه.

**تثبيت تصميم الأيقونات والحركة معًا**

```text
$skill-installer
Install skills/icon-design and skills/motion-design from Abou-Elkhair/agent-skills on main for all projects.
Preserve existing skills and verify both installations.
```

**تثبيت المراحل الخمس ومنسّقها معًا**

```text
$skill-installer
Install the following six skills for all projects from Abou-Elkhair/agent-skills on main:
skills/ux-strategy
skills/ux-scope
skills/ux-structure
skills/ux-skeleton
skills/ux-surface
skills/ux-design-process
Skip installed skills, preserve other skills and verify each installation.
```

<details>
<summary>تثبيت مهارة واحدة في Codex</summary>

**Icon Design**

```text
$skill-installer
Install https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/icon-design for all projects.
Preserve existing skills and verify installation.
```

**Motion Design**

```text
$skill-installer
Install https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/motion-design for all projects.
Preserve existing skills and verify installation.
```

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

**UX Strategy**

```text
$skill-installer
Install ux-strategy from the following GitHub folder for all my projects.
https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/ux-strategy
Keep existing skills unchanged and verify the installation.
```

**UX Scope**

```text
$skill-installer
Install ux-scope from the following GitHub folder for all my projects.
https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/ux-scope
Keep existing skills unchanged and verify the installation.
```

**UX Structure**

```text
$skill-installer
Install ux-structure from the following GitHub folder for all my projects.
https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/ux-structure
Keep existing skills unchanged and verify the installation.
```

**UX Skeleton**

```text
$skill-installer
Install ux-skeleton from the following GitHub folder for all my projects.
https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/ux-skeleton
Keep existing skills unchanged and verify the installation.
```

**UX Surface**

```text
$skill-installer
Install ux-surface from the following GitHub folder for all my projects.
https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/ux-surface
Keep existing skills unchanged and verify the installation.
```

**UX Design Process**

```text
$skill-installer
Install ux-design-process from the following GitHub folder for all my projects.
https://github.com/Abou-Elkhair/agent-skills/tree/main/skills/ux-design-process
Keep existing skills unchanged and verify the installation.
```

</details>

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
| UX Strategy | `skills/ux-strategy` | `ux-strategy.zip` |
| UX Scope | `skills/ux-scope` | `ux-scope.zip` |
| UX Structure | `skills/ux-structure` | `ux-structure.zip` |
| UX Skeleton | `skills/ux-skeleton` | `ux-skeleton.zip` |
| UX Surface | `skills/ux-surface` | `ux-surface.zip` |
| UX Design Process | `skills/ux-design-process` | `ux-design-process.zip` |
| Icon Design | `skills/icon-design` | `icon-design.zip` |
| Motion Design | `skills/motion-design` | `motion-design.zip` |

**للتحقق**، ابحث عن المهارة ضمن **Your plugins** أو **Skills** واطلب استخدامها بالاسم في محادثة جديدة. إذا تعذّر تفعيلها، راجع **Settings → Capabilities** وتأكد من تفعيل **Create and edit files** أو **Code execution and file creation**.

### Claude Code

اكتب `/skills` أولًا. إذا وجدت المهارة ضمن `claude.ai sync`، يمكنك استخدامها مباشرةً. للتثبيت المحلي على macOS أو Linux، اتبع الخطوات التالية.

**١. افتح مجلد المستودع في الطرفية.** إذا لم تكن لديك نسخة محلية، نفّذ الأمرين مرة واحدة.

```sh
git clone https://github.com/Abou-Elkhair/agent-skills.git
cd agent-skills
```

**٢. من المجلد الرئيسي للمستودع، نفّذ أوامر المهارة المطلوبة.** تنشئ هذه الأوامر رابطًا محليًا يتيح استخدام المهارة في جميع مشاريعك على الجهاز. احتفظ بالمستودع في مكانه حتى يظل الرابط صالحًا.

<details>
<summary>أوامر الربط المحلي لكل مهارة</summary>

**Icon Design**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/icon-design/SKILL.md && ln -s "$PWD/skills/icon-design" "$HOME/.claude/skills/"
```

**Motion Design**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/motion-design/SKILL.md && ln -s "$PWD/skills/motion-design" "$HOME/.claude/skills/"
```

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

**UX Strategy**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/ux-strategy/SKILL.md && ln -s "$PWD/skills/ux-strategy" "$HOME/.claude/skills/"
```

**UX Scope**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/ux-scope/SKILL.md && ln -s "$PWD/skills/ux-scope" "$HOME/.claude/skills/"
```

**UX Structure**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/ux-structure/SKILL.md && ln -s "$PWD/skills/ux-structure" "$HOME/.claude/skills/"
```

**UX Skeleton**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/ux-skeleton/SKILL.md && ln -s "$PWD/skills/ux-skeleton" "$HOME/.claude/skills/"
```

**UX Surface**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/ux-surface/SKILL.md && ln -s "$PWD/skills/ux-surface" "$HOME/.claude/skills/"
```

**UX Design Process**

```sh
mkdir -p "$HOME/.claude/skills"
test -f skills/ux-design-process/SKILL.md && ln -s "$PWD/skills/ux-design-process" "$HOME/.claude/skills/"
```

</details>

**٣. تحقّق من التثبيت.** افتح Claude Code واكتب `/skills`، ثم اختر اسم المهارة مسبوقًا بعلامة `/`، مثل `/ux-design-process`، واكتب طلبك. إذا ظهر `File exists` أثناء الربط، تحقّق من النسخة الموجودة قبل إجراء أي تغيير.

**التحديثات** — لتحديث الروابط المحلية في Claude Code، نفّذ `git pull --ff-only` من مجلد المستودع. النسخ المثبّتة عبر رسائل Codex أو ملفات ZIP لا تتحدّث تلقائيًا عند تغيير المستودع.

[دليل Codex](https://developers.openai.com/codex/skills/) · [دليل Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [دليل Claude Code](https://code.claude.com/docs/en/skills)

### أدوات أخرى

إذا كانت أداتك تدعم [معيار Agent Skills](https://agentskills.io/specification)، استورد مجلد المهارة بكامل محتوياته حسب تعليمات الأداة. تختلف إمكانات حفظ الملفات وتشغيل Python وتعديل Figma من تطبيق لآخر.

## استخدام المكتبة وتطويرها

للتحقق من ترابط المراحل، راجع [صيغة التسليم](skills/ux-design-process/references/contract.md) و[سيناريوهات الاختبار](tests/ux-planes.md). شغّل الأمر التالي من جذر المستودع بعد استبدال المسار بمجلد المشروع.

```sh
python3 skills/ux-design-process/scripts/check_handoffs.py /path/to/project/ux/*/handoff.json
```

يتحقق الفحص من وجود الملفات وترابط المعرّفات والإصدارات. أضف `--release` لفحص المراحل الخمس واعتماداتها المسجّلة قبل التسليم. تظل مراجعة المحتوى والتجربة الفعلية خطوة مستقلة.


احتفظ بملفات كل مهارة ومراجعها وأدواتها داخل المجلد نفسه. يتطلب تعديل ملفات Figma مباشرةً صلاحية الكتابة على الملف المستهدف.

لتشغيل الاختبارات الآلية من المجلد الرئيسي للمستودع، استخدم Python 3.9 أو أحدث.

```sh
python3 -B -m unittest discover -s tests -v
```

## قريبًا

سنضيف مهارات جديدة إلى المكتبة لتغطية المزيد من مهام البحث والتصميم وتطوير المنتجات الرقمية.
