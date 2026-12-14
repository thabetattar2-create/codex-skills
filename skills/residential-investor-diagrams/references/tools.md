# استخدام الأدوات المرفقة

السكربت `scripts/diagram_tools.py` يساعد في ثلاث عمليات محددة. لا يبني هندسة المشروع، ولا يولد الرندرات، ولا يثبت دقتها المساحية. افحص الكاميرا والمصدر كما هو موضح في المهارة.

## الاعتماديات

Python3معPillowوNumPy؛ التسجيل فقط يحتاجOpenCVمعSIFT. استخدم بيئة افتراضية مناسبة إن لم تتوفر الحزم:

```text
python -m pip install Pillow numpy opencv-python-headless
```

قمرة المستخدم مرفق في `assets/fonts`. Blender وFFmpeg والنموذج السكني الأصلي غير مرفقة؛ استعمل الأدوات المتاحة في بيئة العمل.

## 1. تسجيل الخلفية

```text
python scripts/diagram_tools.py register --guide project/guides/context-only.png --generated project/plates/generated.png --exclude project/guides/site-mask.png --out project/plates/registered.jpg --record project/plates/registration.json
```

قناعExcludeأبيض داخل أرض المشروع وأسود خارجها، وبنسبة إطار الدليل نفسها. يُستبعد هذا الجزء من المعالم. يعاد تحجيم الخلفية أولاً لدقة الدليل، ويقدرTransformقريباً من الهوية؛ يُرفض التسجيل العددي إذا قل Inliersأو ساء الخطأ أو تركزت المعالم أو تحركت الأركان كثيراً. القيم الافتراضية نقاط بدء للوحة قريبة الإسقاط، لا حدود جودة عالمية. المراجعة البصرية باقية حتى عند نجاحه.

السجل يوضح أن التحويل من Generatedبعد تحجيمها إلىGuide. الناتج على دقةGuide؛ إذا احتجت دقة تسليم أعلى، ارفع حجم الدليل من الكاميرا نفسها أو وثّق تحجيم الطبقة لاحقاً. لا تطبّق مصفوفة هذه العملية علىCAD.

## 2. تركيب النموذج والقناع

```text
python scripts/diagram_tools.py compose --background project/plates/registered.jpg --model project/passes/model-lowrise.png --mask project/passes/mask-lowrise.png --out project/graphics/lowrise.jpg --record project/graphics/lowrise.json
```

النموذجRGBAوالقناع لهما المقاس نفسه. الخلفية يجب أن توافقه؛ لا تُحجّم إلا بخيارصريح `--allow-background-resize`مع ثبات نسبة الإطار. إذا كانت الخلفية معتمة ومصححة أصلاً، لا تمرر `--grade-night`مرة ثانية. الخيار الأخير يطبق تعتيماً فنياً مع حماية مصابيح دافئة، ويؤثر في الخلفية فقط.

المعاملات `--inactive 0.62` و`--halo 0.32`قيم مثال قابلة للتكييف. البرنامج يكتب سجلاً بالدقة الأصلية للطبقات ومعاملات التركيب. قيمةالقناع هي كثافة الإبراز؛ الأسودلايُبرز والأبيضكامل. حواف قناعObject-IDيجب أن تكون محسوبة في3Dقبل هذه الخطوة.

## 3. فحص سجل المشروع

```text
python scripts/diagram_tools.py validate --manifest examples/project.example.json
```

الفحص يتأكد من معادلة النسبة، عدم تكرار معرفات المجموعات إن أدرجت، وعدد الفريمات وتسلسل المقاطع، ومصدر الرقم. مثالJSONموسوم بأنه للحل55للتعلم، وليس بيانات المشروع الجديد. استبدله بمشروعك ولا تعتمد القيمة لمجرد نجاح التحقق.

الأداة ترفض الكتابة فوق مخرج موجود، إلا بخيار `--overwrite`. إخراج سجلفحص صحيح لا يثبت صحة الأصل أو موافقة المستخدم. استخدم ملفات جديدة للمراجعات.
