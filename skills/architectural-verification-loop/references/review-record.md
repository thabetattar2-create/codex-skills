# سجل المراجعة

استخدم سجل JSON عندما توجد قيود عديدة أو مراجعات متتابعة. يمكن الاكتفاء بجدول بشري للمهمة الصغيرة. البرنامج يفحص صدق البنية لا صدق محتواها؛ لا يفتح الصور ولا يقيس الهندسة.

## البنية

- project، revision، requested_output، scope: نصوص غير فارغة. scope يصرّح بدرجة المطابقة الممكنة، مثل visual_plan_only أو calibrated_2d.
- stage: pre_generation أو post_generation.
- sources: قائمة ملفات المصدر الحالية، لكل منها id، file، sha256.
- artifacts: قائمة المخرجات المراجعة الحالية، لكل منها id، file، sha256. قبل التوليد استخدم مخطط التحقق/استخراج القيود الحالي، وبعده الصورة أو النموذج الفعلي.
- checks: قائمة تحتوي على بند واحد على الأقل لكل مجموعة من المجموعات التسع أدناه. أضف بنودًا منفصلة لكل كتلة/رامب عند الحاجة، فلا تختزل مجموعة كاملة في نجاح بند واحد.

المجموعات: boundary، units_orientation، blocks، access، ramps، levels، site_registration، program، presentation.

لكل بند:

```json
{
  "id": "RAMP-01-mouth",
  "category": "ramps",
  "critical": true,
  "expected": "فم الرامب على الحد الأيسر من الصفحة متصل بالشارع المرسوم",
  "observed": "الرندر يظهر فمه على الحد السفلي",
  "source_ref": "S1: page 1, ramp detail, source coordinates recorded separately",
  "artifact_ref": "A1: lower edge entrance",
  "method": "visual position and connectivity comparison",
  "evidence_state": "confirmed",
  "status": "fail",
  "correction": "إعادة الفم إلى موضع المصدر مع تثبيت الكتل وبقية المداخل"
}
```

evidence_state: confirmed / derived / proposed / unknown / conflicting.
status: pass / fail / unknown / not_applicable.

يلزم reason للحالتين unknown وnot_applicable، وتصحيح correction عند fail. لا تضع pass لدليل proposed أو unknown أو conflicting. لا تستخدم not_applicable لتجاوز رامب غامض أو عنصر مخفي؛ غياب الدليل unknown، وعدم وجود رامب فعلًا يحتاج سببًا موثقًا. حدّد critical وفق أثر المجهول في **المخرج المطلوب**: غياب الموقع الجغرافي لا يمنع تصورًا علويًا محليًا، لكنه يمنع ادعاء مطابقة جغرافية.

## التشغيل والنتيجة

`python scripts/check_review.py /working/review.json`

- exit 2: سجل ناقص/غير صالح.
- exit 1: اختلاف قائم أو مجهول حرج.
- exit 0: اكتملت مراجعة السجل، مع حدود إذا بقي مجهول غير حرج.

نتيجة geometry_certified تكون false دائمًا. لا يعني exit 0 أن الصورة صحيحة، ولا يفحص البرنامج صدق بصمة الملف أو المراجع النصية تلقائيًا. تحقّق من البصمات والمراجع الحالية عند إنشاء السجل. يمكن إنهاء كل المطالب غير المنطبقة فقط بقراءة المصدر وإثبات عدم انطباقها، لا بحيلة لتمرير السجل.
