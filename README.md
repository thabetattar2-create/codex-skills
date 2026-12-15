# مكتبة مهاراتنا في Codex

مجموعة المهارات الخاصة التي طوّرناها لأعمالنا، مع ملفات الإرشادات والمراجع والأمثلة والبرامج المصاحبة الموجودة داخل كل مهارة. كل مجلد في `skills/` يمثل مهارة مستقلة يبدأ تعريفها بملف `SKILL.md`.

## فهرس المهارات

| المهارة | الاستخدام |
| --- | --- |
| [arabic-story-montage](skills/arabic-story-montage/SKILL.md) | إخراج الحكاية بصوت الراوي ومزامنة الكلمات العربية وعودة اللون على طريقة فيلم الوعد. |
| [arabic-traffic-motion](skills/arabic-traffic-motion/SKILL.md) | إخراج سلسلة توعية مرورية عمودية وتثبيت تتابع المركبات والمقدم والتعليق. |
| [architectural-banners](skills/architectural-banners/SKILL.md) | البانرات والبطاقات المعمارية الاستثمارية. |
| [architectural-diagrams](skills/architectural-diagrams/SKILL.md) | الدياغرامات المعمارية ومزج نموذج المشروع مع الخلفية. |
| [architectural-investment-script](skills/architectural-investment-script/SKILL.md) | كتابة ومراجعة السكربت المعماري الاستثماري. |
| [architectural-investor-montage](skills/architectural-investor-montage/SKILL.md) | إنتاج ومراجعة مونتاج المشاريع الاستثمارية. |
| [architectural-project-series](skills/architectural-project-series/SKILL.md) | تخطيط وتنفيذ حزمة أفلام مشاريع استثمارية مترابطة. |
| [cinematic-national-invitation](skills/cinematic-national-invitation/SKILL.md) | أفلام الدعوات السينمائية العمودية. |
| [hama-noria-reference-network](skills/hama-noria-reference-network/SKILL.md) | ربط أدلة ومراجع وأفلام بحث نواعير حماة. |
| [investment-map-tour](skills/investment-map-tour/SKILL.md) | جولات خرائط الاستثمار وحركة الكاميرا وبطاقات المشاريع. |
| [outfit-on-model](skills/outfit-on-model/SKILL.md) | تنسيق الملابس على عارضة وصور إعلانية. |
| [pixel-story-director](skills/pixel-story-director/SKILL.md) | إخراج أفلام البيكسل القصصية مع [لوحة بصرية محلية](skills/pixel-story-director/references/atlas.html) وفحص تتابع الحركة والتوقيت. |
| [residential-diagrams](skills/residential-diagrams/SKILL.md) | دياغرامات المشاريع السكنية والخدمات والحركة. |
| [residential-investor-diagrams](skills/residential-investor-diagrams/SKILL.md) | الدياغرامات السكنية الموجهة للمستثمر. |
| [survey-to-architectural-tour](skills/survey-to-architectural-tour/SKILL.md) | توثيق الوضع الراهن وربط المسح والصور بنموذج مراجعة وجولة معمارية. |
| [urban-expansion-map-film](skills/urban-expansion-map-film/SKILL.md) | أفلام حدود المدن والتوسع العمراني بالخرائط. |

## مهارات مسترجعة من مرفقات ChatGPT

| المهارة | الاستخدام |
| --- | --- |
| [architectural-brain](skills/architectural-brain/SKILL.md) | تنسيق مراحل المشروع المعماري وتثبيت القرارات وتسليم المهام. |
| [architectural-verification-loop](skills/architectural-verification-loop/SKILL.md) | تدقيق مطابقة التصورات للمخططات والقيود المعمارية. |
| [landscape-masterplanner](skills/landscape-masterplanner/SKILL.md) | تخطيط الحدائق والمواقع وتوزيع الوظائف والمسارات. |
| [lock-architectural-geometry](skills/lock-architectural-geometry/SKILL.md) | المحافظة على هندسة المبنى عند تعديل التصورات. |
| [study-gardens](skills/study-gardens/SKILL.md) | دراسة الحدائق والمخططات العامة للمواقع. |

هذه نسخ من مرفقات محادثات ChatGPT، وقد لا تكون أحدث نسخ المهارات. راجع [تفاصيل المصادر والنسخ](CHATGPT-SKILLS-PROVENANCE.md)، و[دليل المهارات الخارجية](EXTERNAL-SKILLS-GUIDE.md).

## الاستخدام

يمكن طلب المهارة باسمها ضمن Codex بعد إضافتها إلى مجلد المهارات، أو فتح ملف `SKILL.md` للاطلاع على تعليماتها. لإضافة مهارة واحدة في Windows PowerShell، من داخل نسخة المستودع المحلية:

```powershell
$skillName = 'architectural-banners'  # غيّر الاسم إلى المهارة المطلوبة
$skillsHome = Join-Path $env:USERPROFILE '.codex\skills'
$target = Join-Path $skillsHome $skillName
if (Test-Path -LiteralPath $target) { throw "المهارة موجودة مسبقاً: $target" }
New-Item -ItemType Directory -Path $skillsHome -Force | Out-Null
Copy-Item -LiteralPath (Join-Path (Join-Path (Get-Location) 'skills') $skillName) -Destination $target -Recurse
```

أعد فتح Codex إذا لم تظهر المهارة فوراً. لا يستبدل المثال مهارة موجودة؛ راجع الاختلافات وخذ نسخة احتياطية قبل أي تحديث يدوي.

## المراجع والتبعيات

- ملفات المراجع والصور والفيديو والخطوط الموجودة أصلاً داخل المهارات مضمّنة. بعض المهارات تشير أيضاً إلى ملفات مشاريع ومسارات محلية أو برامج وخطوط ومكونات إضافية خارج هذه المكتبة؛ يجب توفيرها أو تحديث مساراتها على الجهاز الجديد، ولا يضمن نسخ المهارة وحده توفرها.
- راجع `SKILL.md` والمراجع المتعلقة بكل مهارة قبل الاستخدام. قد تتضمن أمثلة سابقة بيانات مشاريع، ولا تحل محل دراسة المشروع الحالي أو تحقق المصادر.
- تضم المكتبة المهارات المخصصة الموجودة في مجلد Codex والمهارات المسترجعة من المرفقات المبينة أعلاه، ولا تشمل مهارات النظام أو مهارات الإضافات الجاهزة. استُبعدت ملفات Python المؤقتة من نسخة مجلد Codex.
- حقوق الصور والخطوط والمواد المرجعية تبقى لأصحابها. وجودها هنا لا يمنح تلقائياً ترخيصاً لإعادة توزيعها أو نشرها؛ تحقق من أذونات استخدامها قبل مشاركة المستودع أو جعله عاماً.

