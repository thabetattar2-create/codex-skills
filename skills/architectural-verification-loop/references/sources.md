# مصادر المنهج وحدود الاستفادة

راجعت المصادر التالية عند إنشاء المهارة في 2026-09-24. هذه تعليمات أصلية مركبة للمهمة؛ لم تُنسخ أدوات خارجية أو تُثبّت مهارات الجهات الأخرى. أمثلة المهارات المنشورة لا تعني اعتمادًا هندسيًا أو إثبات أداء مضمون.

| المصدر | الاستفادة المحدودة | الحدود |
|---|---|---|
| [Anthropic — Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | تصميم مهارة قصيرة بموارد حسب الحاجة واختبارها على مهام ثم تعديلها | منهج بناء مهارات، وليس تحققًا معماريًا |
| [SkillsBench — Architectural DXF Extraction](https://github.com/benchflow-ai/skillsbench/blob/main/tasks/ada-bathroom-plan-repair/environment/skills/architectural-dxf-extraction/SKILL.md) | جرد الطبقات، استخراج primitives، وحدات ومعرّفات ثابتة، عدم اختراع معلومات رأسية | مثال متخصص بمخطط حمام؛ لا ننقل قواعده الخاصة بالغرف أو ADA إلى ماستر بلان |
| [svd-ai-lab — Floorplan Digitization](https://github.com/svd-ai-lab/sim-skills/blob/main/floorplan-digitization/SKILL.md) | مرجع هندسي ثنائي الأبعاد، فصل اليقين، معايرة وتراكب قبل الانتقال إلى 3D | مثال مفتوح المصدر؛ لا نتبنى قيود موافقة بشرية آلية أو فرضيات غرفه لكل مشروع |
| [buildingSMART — IDS](https://github.com/buildingSMART/IDS) | التعبير الصريح عن متطلبات معلومات قابلة للفحص | IDS مخصص أساسًا لمعلومات IFC؛ سجلنا JSON ليس تطبيقًا مطابقًا لمعيار IDS |
| [IfcOpenShell — IfcTester](https://docs.ifcopenshell.org/ifctester.html) | فصل تعريف المتطلبات عن فحص البيانات وتقرير النتائج | لا يثبت مطابقة JPG أو الصورة المولدة ولا يُشغّل هنا دون IFC مناسب |
| [ezdxf — DXF Units](https://ezdxf.readthedocs.io/en/stable/concepts/units.html) | قراءة الوحدات وفهم علاقة وحدات البلوكات والتحويلات | لا يثبت صدق إدخال المستخدم أو هوية حدود الأرض |
| [ezdxf — Bounding Box](https://ezdxf.readthedocs.io/en/stable/bbox.html) | فهم حدود الحساب وعناصره غير المدعومة | extents ليست حد ملكية، والجرد المرفق لا يستخدمها لتحديد الأرض |
| [PyMuPDF — Drawing and Graphics](https://pymupdf.readthedocs.io/en/latest/recipes-drawing-and-graphics.html) | استخراج المسارات من PDF | استخراج مسارات لا يعني معرفة دلالة المبنى أو المقياس |
| [QGIS — Georeferencer](https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/georeferencer.html) | اختيار التحويل ونقاط الربط ومراجعة البواقي في تسجيل الموقع | الملاءمة البصرية ليست شهادة مساحية أو ملكية |

إيقاف التوليد عند غموض حرج، ترك الجغرافيا غير مثبتة عند غياب الدليل، عدد محاولات التصحيح، وتصنيف المخالفات هي قرارات سير عمل لهذه المهارة؛ ليست متطلبات كود بناء أو ضمانات من المصادر أعلاه. عند سؤال هندسي تنفيذي أو تنظيمي، ابحث عن المصدر المحلي الرسمي الحالي المناسب للمشروع.
