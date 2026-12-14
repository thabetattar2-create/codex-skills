# الخلفية الليلية وخط قمرة — الوصفة التطبيقية

## الخلفية: كيف عملناها فعلياً

لم نأخذ رندر الحي كاملاً ثم نقص المباني منه بقناع عشوائي. كان لدينا نموذجCADمستقل، ومحيط حقيقي مرجعي، وكاميرا واحدة للدياغرام. أخفينا المشروع وأخرجنا دليل الجوار من الكاميرا نفسها، ثم رندرنا/ولّدنا الجوار الليلي منفصلاً. بعد تسجيله ركبنا فوقه تمريرات المشروع الشفافة.

1. ثبّت مصدر الموقع الحقيقي وحدوده. ضع الخريطة/صورة الدرون في النموذج كمرجع، لا كبديل عن هندسته.
2. اختر كاميرا الدياغرام واحفظ جميع إعداداتها. اعمل دليلين: مشروع+جوار، وجوار فقط مع المشروع مخفياً.
3. أرفق دليل الجوار للتشطيب، ومعه دليل كامل أو قناع يوضح مكان الأرض التي يجب أن تبقى صالحة للتركيب. اطلب محيطاً ليلياً دون دراسة سكنية مولدة أو كتابة.
4. افحص بقاء الشوارع والتقاطعات وأحجام المباني الموجودة ومواقعها. إذا بدّل المولد منظورها أو زاد مباني داخل الأرض، صحّح اللوحة بدلاً من تحريكCADليوافقها.
5. سجّل الخلفية الجديدة على دليل الجوار بمعالم خارج الأرض، ثم ركّب فوقها النموذجRGBA. راجع حدود الموقع والطرق عند أكثر من جهة، لا مركز الصورة فقط.
6. طبّق تعتيماً داكناً مع إضاءة شوارع دافئة. المصابيح تبقى حية، والأسقف والأرض لا تلمع بالبياض. النموذج غير النشط أهدأ، والنشط وحده يحتفظ بلونه وإضاءته.

![دليل الجوار دون نموذج المشروع](../assets/context-guide.jpg)

![الخلفية الليلية بعد التسجيل والتعريض](../assets/context-plate.jpg)

ملفات المثال الصور التوضيحية مصغرة للقراءة، وليست أصول التسجيل أو مشروعCAD. خوارزمية التسجيل في الأدوات تتطلب أدلة مشروعك الأصلي، لا لقطات هذه الوثيقة.

## برومبت خلفية قابل لإعادة التطبيق

النص التالي إعادة صياغة عملية مستخلصة من تنفيذنا، وليس ادعاء نقل حرفي لطلب توليد محفوظ. استخدمه مع دليل كاميرا مشروعك؛ لا يكفي وحده للحصول على تطابق هندسي:

> Create only the surrounding neighborhood context plate for this architectural diagram. Use the supplied context-only camera guide as the geometric reference, and preserve its exact framing, projection, road alignments, junctions, existing building footprints, scale and depth relationships. Keep the project parcel free of newly invented development so a separate CAD-derived model can be composited over it. Render a convincing calm nighttime scene: subdued blue-gray neighborhood materials, dark legible roofs, restrained warm street lamps and occasional warm windows. Keep street lighting plausible and varied, without repetitive glowing grids or broad white roof glare. No diagram, labels, text, logos, arrows, borders or invented landmarks. Do not rotate the view, redesign the site, widen roads or change adjacent buildings to improve the composition. Output a clean full-frame context plate in the same aspect ratio as the camera guide.

عند وجود مبانٍ أو تضاريس جديدة فعلاً في الأرض، حدّد ما يجب إخفاؤه أو إبقاؤه من الدليل. «أرض خالية» لا تعني مسح الجوار القائم. إذا كانت الكاميرا Perspectiveلا تفرضOrthographicفي البرومبت؛ سمّ الإسقاط الموجود فعلاً.

## التعريض اللوني الذي استخدمناه

الخلفية المولدة الأصلية1536×1024. جرى تسجيلها على دليل أقل من دقة اللوحة، ثم رفع طبقة الخلفية إلى3462×2308. عُزز التشبع بنسبة0.90من الأصل، ثم استُخدمت حماية مصابيح دافئة عند التعتيم:

```text
luma = .2126*R + .7152*G + .0722*B
warm_lamps = clamp((R-B-15)/45) * clamp((luma-75)/75)
background.rgb *= .64 + .28*warm_lamps
```

RGBهنا0..255وclampإلى0..1. يظل معظم المحيط أغمق، فيما تنخفض إضاءة المصابيح الدافئة أقل منه. ثم خُفّض النموذج غير النشط إلى0.62مع حفظ النشط؛ لا تضاعف هذه العملية على خلفية معتمة أصلاً. لا تطبق الأرقام آلياً على كل لقطة ليل؛ عدّلها بعد معاينة سطوع المواد والشوارع.

## قمرة: الملفات وطريقة تحميله

- `assets/fonts/Qomra-Regular.otf`
- `assets/fonts/Qomra-Bold.otf`

استخدمنا الاسم الداخلي `itf Qomra Arabic`فيASS. وجّهlibassلمجلد الخطوط عبر`fontsdir`؛ لا يلزم تثبيتها على نظام التشغيل لهذا المسار. عند استخدامHTMLحمّلها محلياً بـ`@font-face`، وحدد`direction:rtl`و`lang="ar"`، ثم انتظرتحميل الخط قبل التقاط الفريمات.

```css
@font-face {
  font-family: Qomra;
  src: url('../assets/fonts/Qomra-Regular.otf');
  font-weight: 400;
}
@font-face {
  font-family: Qomra;
  src: url('../assets/fonts/Qomra-Bold.otf');
  font-weight: 700;
}
.caption {
  font-family: Qomra, sans-serif;
  direction: rtl;
  color: #eee9df;
  text-shadow: 0 4px 8px rgba(0,0,0,.85);
}
.number { direction: ltr; unicode-bidi: isolate; }
```

## إعدادASSالفعلي فيV3

```text
PlayResX: 3462
PlayResY: 2308
ScaledBorderAndShadow: yes
Style: Default,itf Qomra Arabic,80,&H00DFE9EE,&H00DFE9EE,&H8008100C,&H18000000,-1,0,0,0,100,100,0,0,1,1.3,6,9,70,70,50,1
```

صيغةStyleهذه تتبعFormatالقياسي الموجود في `assets/qomra-example.ass`. الألوانASSبترتيبBGRمعAlpha؛ ليستHexRGBلـCSS. استخدمناShadow6وOutline1.3وBlur0.7، ثم أحجاماً موضعية للعناوين والأرقام عبرTags. الإطار3:2ولا يوجد قص لاحق للنص. الظل أقوى من النسخ المبكرة ليمنع اندماج الحروف مع الخلفية.

`\an9`يجعل المرساة أعلى يمين النص، و`\pos(x,y)`بوحداتلوحةASS. لا تعتمد هذه الإحداثيات حرفياً إذا تغيّر المقاس؛ أعد دراسة الفراغ، خصوصاً نهاية السطر السفلي. القيم المرجعية فيV3:عنوانالمشروع91px،عنوانالوظيفة108px،الرقم173px،والتفاصيل64–99px.

لـم²بدّل الخط على المحرف الناقص وحده:

```text
م{\fnArial}²{\fnitf Qomra Arabic}
```

Arialيؤخذ من نظام التشغيل إن كان متاحاً، وليس مرفقاً بالحزمة. يمكن خط متاح يدعم²بدلاً منه. افحص النتيجة في محركك؛ لا تعكس النص العربي يدوياً إذا كانlibassيدعم تشكيله واتجاهه. `%`تبقى علامة، والعدادLTRداخل كتلته.

مثالالأصول المرفق `qomra-example.ass`من فقرة الخضرة للحل55ويضم عنواناً وعداداً متسارعاً و%والوحدةوالظل. بياناته تعليمية؛ استبدلها بأرقام مشروعك. تصدير ساكن أو فيديو بـFFmpegمعlibass:

```text
ffmpeg -i input.mp4 -vf "ass=assets/qomra-example.ass:fontsdir=assets/fonts" -an output.mp4
```

شغّل الأمر من جذر المهارة على نسخة ملف عمل، واضبط الترميز والمقاس حسب التسليم. لا تكتب فوق مصدر الرندر. نجاح الأمر وحده لا يؤكد اختيار قمرة؛ راقب Fontselect وشاهد عينة النص، ثم افحص الملف النهائي.

في اختبار الحزمة اختير `itfQomraArabic-Bold` فعلاً للعربية، مع Arial للمحرف² وللفاصل الأوسط `·` الذي لا يوجد في نسخة قمرة المستخدمة. يمكن إسناد هذين المحرفين وحدهما لبديل، أو تغيير الفاصل إذا غيّر المحرك ارتفاعه. لا تغيّر العربية كلها بسبب محرف واحد.

![اختبار قمرة والظل والوحدة على الرندر](../assets/qomra-demo.jpg)
