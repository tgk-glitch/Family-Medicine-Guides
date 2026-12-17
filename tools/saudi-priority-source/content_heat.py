"""Heat illness page (Urgent Care). DRAFT for editor review."""
from h import B, D, c, ul, ol, para, table, block, box, section, sources

META = dict(
    file="heat-illness.html", prefix="ht", tone="#B0392C", soft="#FBEEEC", line="#EBC5BE",
    guide_title="Heat Illness",
    title="Heat Illness | Family Medicine Guides",
    desc="Heat exhaustion and heat stroke: recognition, cooling, and prevention for Hajj season and Saudi summers. Draft under editor review. English and Arabic.",
    eyebrow=("Urgent care · Hajj season", "الرعاية العاجلة · موسم الحج"),
    h1=("Heat illness: cool first, then transport", "الأمراض الحرارية: برِّد أولًا، ثم انقل المريض"),
    intro=(
        "<p>Heat illness runs from swollen ankles and cramps to <b>heat stroke</b>, which kills. The line between heat exhaustion and heat stroke is the <b>brain</b>: once a hot patient is confused, fitting or unconscious, treat as heat stroke and cool immediately.</p>",
        "<p>تتدرّج الأمراض الحرارية من تورّم الكاحلين والتشنّجات العضلية إلى <b>ضربة الحرارة</b> القاتلة. والحدّ الفاصل بين الإنهاك الحراري وضربة الحرارة هو <b>الدماغ</b>: متى ظهر على مريض ساخن تشوّش أو تشنّج أو فقدان وعي فتعامل معه كضربة حرارة وبرّده فورًا.</p>"),
    chips=[("heat", "Heat illness", "الأمراض الحرارية"), ("sources", "Sources", "المراجع")],
    basis="Wilderness Medical Society heat illness guideline, 2024 update (read through the AAFP 2025 summary and the MSD Manual 2025; full text not accessed); Saudi MOH Hajj guidance 2025 to 2026",
    basis_ar="دليل جمعية طب البراري للأمراض الحرارية، تحديث 2024 (قُرئ عبر ملخص AAFP 2025 ودليل MSD 2025؛ ولم يُطّلع على النص الكامل)&rlm;؛ إرشادات وزارة الصحة السعودية للحج 2025 إلى 2026",
    next_review="February 2027 (before the 1448H Hajj season)",
    next_review_ar="فبراير 2027 (قبل موسم حج 1448هـ)",
)

HEAT = section(
    "heat", ("Urgent care", "رعاية عاجلة"),
    ("Heat illness", "الأمراض الحرارية"),
    ("Heat exhaustion and heat stroke in the clinic, the field and the Hajj season",
     "الإنهاك الحراري وضربة الحرارة في العيادة والميدان وموسم الحج"),

    block("glance", "heat-at-a-glance", ("At a glance", "لمحة سريعة"), ul([
        ("<b>Heat stroke</b> = core temperature above <b>40°C</b> with <b>brain dysfunction</b> (confusion, seizures or coma)." + c(2),
         "<b>ضربة الحرارة</b> = حرارة مركزية أعلى من <b>40 درجة مئوية</b> مع <b>اضطراب في وظائف الدماغ</b> (تشوّش أو تشنّجات أو غيبوبة)." + c(2)),
        ("<b>Heat exhaustion</b> = mild to moderate illness (thirst, weakness, discomfort) with a core temperature <b>below 40°C</b> and a normal mental state." + c(2),
         "<b>الإنهاك الحراري</b> = حالة خفيفة إلى متوسطة (عطش وضعف وانزعاج) مع حرارة مركزية <b>أقل من 40 درجة مئوية</b> وحالة ذهنية طبيعية." + c(2)),
        ("<b>Do not wait for a thermometer.</b> If you suspect heat stroke, treat it as heat stroke even when the core temperature is unknown." + c(2),
         "<b>لا تنتظر ميزان الحرارة.</b> إذا اشتبهت بضربة حرارة فعالجها على هذا الأساس حتى لو كانت الحرارة المركزية غير معروفة." + c(2)),
        ("<b>Cooling is the treatment.</b> Whole-body cold water immersion is the preferred method." + c(2) + " Aim for a core temperature below 39°C within 30 minutes." + c(3),
         "<b>التبريد هو العلاج.</b> والغمر الكامل للجسم في ماء بارد هو الطريقة المفضّلة." + c(2) + " والهدف حرارة مركزية أقل من 39 درجة مئوية خلال 30 دقيقة." + c(3)),
        ("<b>Why it matters:</b> heat stroke carries about 5% mortality, and about 16% of survivors are left with a poor neurological outcome (United States data)." + c(2),
         "<b>لماذا يهمّ:</b> تبلغ وفيات ضربة الحرارة نحو 5%، ويبقى نحو 16% من الناجين بنتيجة عصبية سيئة (بيانات من الولايات المتحدة)." + c(2)),
    ])),

    box("flag", "heat-red-flags", ("🚩 Heat stroke: act now", "🚩 ضربة الحرارة: تصرّف فورًا"), ul([
        ("<b>Any confusion, odd behaviour, seizure or loss of consciousness in a person exposed to heat.</b> Sweating may be present or absent." + c(2, 3),
         "<b>أي تشوّش أو تصرّف غير معتاد أو تشنّج أو فقدان وعي عند شخص تعرّض للحرارة.</b> وقد يكون التعرّق موجودًا أو غائبًا." + c(2, 3)),
        ("<b>Call 997, and start cooling while you wait.</b> Do not delay cooling for transport.",
         "<b>اتصل بـ 997، وابدأ التبريد أثناء الانتظار.</b> لا تؤخّر التبريد من أجل النقل."),
        ("<b>Low blood pressure with heat illness</b> is a danger sign: mortality rises to about 33%." + c(2),
         "<b>انخفاض ضغط الدم مع المرض الحراري</b> علامة خطر: ترتفع الوفيات إلى نحو 33%." + c(2)),
    ])),

    block("features", "heat-spectrum", ("The spectrum", "طيف الحالات"),
        table(
            [("Condition", "الحالة"), ("How it presents", "كيف تظهر"), ("Core temperature", "الحرارة المركزية")],
            [
                [("Heat oedema", "الوذمة الحرارية"), ("Benign swelling of the feet and ankles", "تورّم حميد في القدمين والكاحلين"), ("Normal", "طبيعية")],
                [("Heat cramps", "التشنّجات الحرارية"), ("Involuntary contractions of large muscles with exertion in the heat", "تقلّصات لا إرادية في العضلات الكبيرة مع المجهود في الحرّ"), ("Normal", "طبيعية")],
                [("Heat syncope", "الإغماء الحراري"), ("Brief loss of consciousness that recovers quickly with rest, fluids and a cooler place", "فقدان وعي قصير يزول سريعًا بالراحة والسوائل والمكان الأبرد"), ("Normal", "طبيعية")],
                [("<b>Heat exhaustion</b>", "<b>الإنهاك الحراري</b>"), ("Thirst, weakness, discomfort; the Ministry of Health lists headache, dizziness, heavy sweating, intense thirst and nausea" + c(4), "عطش وضعف وانزعاج؛ وتذكر وزارة الصحة الصداع والدوخة والتعرّق الغزير والعطش الشديد والغثيان" + c(4)), ("Below 40°C", "أقل من 40 درجة مئوية")],
                [("<b>Heat stroke</b>", "<b>ضربة الحرارة</b>"), ("Confusion, seizures or coma. <b>Classic:</b> passive exposure to a hot environment. <b>Exertional:</b> during strenuous effort", "تشوّش أو تشنّجات أو غيبوبة. <b>الكلاسيكية:</b> تعرّض سلبي لبيئة حارة. <b>الجهدية:</b> أثناء مجهود شديد"), ("Above 40°C", "أعلى من 40 درجة مئوية")],
            ]),
        para("Definitions from the Wilderness Medical Society guideline as summarised by the AAFP." + c(1, 2),
             "التعريفات من دليل جمعية طب البراري كما لخّصته AAFP." + c(1, 2))),

    block("mx", "heat-exhaustion-management", ("Heat exhaustion: what to do", "الإنهاك الحراري: ماذا تفعل"), ol([
        ("<b>Stop and move to shade</b> or a cooler place." + c(4), "<b>أوقف النشاط وانقل المريض إلى الظل</b> أو مكان أبرد." + c(4)),
        ("<b>Cool the body with water.</b>" + c(4), "<b>برّد الجسم بالماء.</b>" + c(4)),
        ("<b>Give fluids to drink.</b>" + c(4), "<b>أعطه سوائل ليشربها.</b>" + c(4)),
        ("<b>Watch the mental state.</b> Any confusion means heat stroke: go to the next box.", "<b>راقب الحالة الذهنية.</b> أي تشوّش يعني ضربة حرارة: انتقل إلى المربع التالي."),
    ])),

    block("mx", "heat-stroke-management", ("Heat stroke: cool first", "ضربة الحرارة: برِّد أولًا"),
        ol([
            ("<b>Airway, breathing, circulation,</b> and call 997. Resuscitation and cooling go on together." + c(3),
             "<b>مجرى الهواء والتنفس والدورة الدموية،</b> واتصل بـ 997. الإنعاش والتبريد يسيران معًا." + c(3)),
            ("<b>Best: immerse the body in cold or iced water.</b> It gives the lowest illness and death rates and is the treatment of choice when available." + c(2, 3),
             "<b>الأفضل: غمر الجسم في ماء بارد أو مثلّج.</b> يحقق أقل معدلات مرض ووفاة، وهو العلاج المختار متى توفر." + c(2, 3)),
            ("<b>If immersion is not possible: spray with tepid water and fan strongly</b> (evaporative cooling)." + c(3),
             "<b>إذا تعذّر الغمر: رشّ المريض بماء فاتر مع تهوية قوية بالمراوح</b> (التبريد بالتبخير)." + c(3)),
            ("<b>Cold packs or wet iced towels only add</b> to these methods; they are not enough alone." + c(3),
             "<b>الكمادات الباردة أو المناشف المبلّلة المثلّجة مجرد إضافة</b> إلى هذه الطرق؛ ولا تكفي وحدها." + c(3)),
            ("<b>Target:</b> core temperature below 39°C within 30 minutes. <b>Stop active cooling at about 39°C</b> to avoid overcooling." + c(3),
             "<b>الهدف:</b> حرارة مركزية أقل من 39 درجة مئوية خلال 30 دقيقة. <b>أوقف التبريد النشط عند نحو 39 درجة مئوية</b> لتجنّب التبريد المفرط." + c(3)),
            ("<b>Intravenous fluids</b> and transfer to hospital for supportive care." + c(3),
             "<b>سوائل وريدية</b> ونقل إلى المستشفى للرعاية الداعمة." + c(3)),
        ]),
        ul([
            ("<b>Do not give paracetamol or other antipyretics.</b> They do not treat the cause and may add liver or kidney injury. <b>Dantrolene is not recommended.</b>" + c(3),
             "<b>لا تعطِ باراسيتامول ولا غيره من خافضات الحرارة.</b> فهي لا تعالج السبب وقد تزيد أذى الكبد أو الكلى. <b>ولا يُنصح بالدانترولين.</b>" + c(3)),
            ("<b>Shivering</b> slows cooling; a benzodiazepine can be used to control it in a monitored setting." + c(3),
             "<b>الارتجاف</b> يبطئ التبريد؛ ويمكن استخدام بنزوديازيبين للسيطرة عليه في مكان مراقَب." + c(3)),
            ("<b>Expect in hospital:</b> rhabdomyolysis, acute kidney injury and clotting problems." + c(3),
             "<b>توقّع في المستشفى:</b> انحلال الربيدات، وإصابة كلوية حادة، واضطرابات التخثر." + c(3)),
        ])),

    block("ddx", "heat-differential", ("If the picture does not fit", "إذا لم تتطابق الصورة"), ul([
        ("When the diagnosis is not obvious, or the patient is confused but the core temperature is below 40°C, consider other causes of a high temperature with brain dysfunction." + c(3),
         "إذا لم يكن التشخيص واضحًا، أو كان المريض متشوّشًا والحرارة المركزية أقل من 40 درجة مئوية، ففكّر في أسباب أخرى لارتفاع الحرارة مع اضطراب الدماغ." + c(3)),
        ("Check the blood glucose in any confused patient.", "افحص سكر الدم عند أي مريض متشوّش."),
    ])),

    block("special", "heat-risk", ("Who is at higher risk", "من هم الأكثر عرضة"), ul([
        ("<b>Older pilgrims,</b> and people on medicines that worsen dehydration (for example diuretics) or affect heat regulation. Review these with the treating doctor before Hajj." + c(5),
         "<b>الحجاج كبار السن،</b> ومن يتناولون أدوية تزيد الجفاف (مثل مدرّات البول) أو تؤثر في تنظيم الحرارة. راجعها مع الطبيب المعالج قبل الحج." + c(5)),
        ("<b>Significant medical conditions and predisposing medicines:</b> screen for them." + c(2),
         "<b>الأمراض المهمة والأدوية المهيِّئة:</b> ابحث عنها." + c(2)),
        ("<b>Raised body mass index.</b> <b>A previous heat injury.</b>" + c(2),
         "<b>ارتفاع مؤشر كتلة الجسم.</b> <b>إصابة حرارية سابقة.</b>" + c(2)),
        ("<b>Recent sunburn:</b> it impairs sweating for about 7 days." + c(2),
         "<b>حرق شمس حديث:</b> يضعف التعرّق نحو 7 أيام." + c(2)),
    ])),

    block("prevent", "heat-prevention", ("Prevention", "الوقاية"), ul([
        ("<b>Shade and an umbrella.</b> The Ministry of Health advises umbrella use at the holy sites to reduce heat exhaustion, heat stroke and dehydration." + c(6),
         "<b>الظل والمظلة.</b> تنصح وزارة الصحة باستخدام المظلة في المشاعر المقدسة للحدّ من الإنهاك الحراري وضربة الحرارة والجفاف." + c(6)),
        ("<b>Avoid direct sun during the rites and drink enough fluids.</b>" + c(5),
         "<b>تجنّب الشمس المباشرة أثناء المناسك واشرب ما يكفي من السوائل.</b>" + c(5)),
        ("<b>During activity, drink to thirst.</b>" + c(2), "<b>أثناء النشاط، اشرب بحسب العطش.</b>" + c(2)),
        ("<b>Acclimatise.</b> About 80% of adaptation to heat is gained in 7 days of moderate effort in the heat for 1 to 2 hours a day." + c(2),
         "<b>تأقلم مع الحرّ.</b> يتحقق نحو 80% من التأقلم خلال 7 أيام من مجهود متوسط في الحرّ لمدة ساعة إلى ساعتين يوميًا." + c(2)),
        ("<b>Act on the first symptoms:</b> headache, dizziness, heavy sweating, intense thirst or nausea mean stop, shade, water." + c(4),
         "<b>تحرّك عند أول الأعراض:</b> الصداع أو الدوخة أو التعرّق الغزير أو العطش الشديد أو الغثيان تعني: توقّف، ظل، ماء." + c(4)),
    ])),

    box("draft", "heat-decisions", ("⚑ Decision needed: Dr. Albawab", "⚑ بحاجة إلى قرار: د. البواب"), ul([
        ("<b>Saudi clinical guideline not read.</b> The Ministry of Health published a guideline on the management of heat illnesses in 2016 and an interim update for healthcare workers in 2019 that was not released publicly." + c(7) + " If you can supply it, it should lead the management section and this page should be checked against it.",
         "<b>لم يُطّلع على الدليل السريري السعودي.</b> نشرت وزارة الصحة دليلًا لتدبير الأمراض الحرارية عام 2016 وتحديثًا مرحليًا للممارسين الصحيين عام 2019 لم يُنشر للعموم." + c(7) + " إن أمكن توفيره فينبغي أن يتصدّر قسم العلاج وأن تُراجع هذه الصفحة عليه."),
        ("<b>The 2024 guideline full text was not accessed.</b> Its content here comes from the AAFP summary and the MSD Manual, which cites it." + c(1, 2, 3) + " Evidence grades are therefore not shown.",
         "<b>لم يُطّلع على النص الكامل لدليل 2024.</b> محتواه هنا مأخوذ من ملخص AAFP ومن دليل MSD الذي يستشهد به." + c(1, 2, 3) + " ولذلك لا تُعرض درجات الدليل."),
        ("<b>Clinic-level cooling.</b> Which cooling method should the page recommend for a primary care centre without an immersion bath?",
         "<b>التبريد على مستوى المركز الصحي.</b> أي طريقة تبريد توصي بها الصفحة لمركز رعاية أولية لا يتوفر فيه حوض غمر؟"),
    ])),

    block("tell", "heat-tell", ("What to tell the patient", "ماذا تقول للمريض"), ul([
        ("“Carry an umbrella and water, and rest in the shade often.”", "«احمل مظلة وماء، واسترح في الظل كثيرًا.»"),
        ("“Headache, dizziness, feeling sick or very thirsty in the heat means stop now, go to shade, and cool your head and neck with water.”", "«الصداع أو الدوخة أو الغثيان أو العطش الشديد في الحرّ معناه: توقّف الآن، واذهب إلى الظل، وبرّد رأسك ورقبتك بالماء.»"),
        ("“If someone becomes confused or collapses in the heat, call 997 and pour water over them while you wait. Do not give tablets for the temperature.”", "«إذا تشوّش أحد أو سقط في الحرّ فاتصل بـ 997 وصبّ عليه الماء أثناء الانتظار. ولا تعطه حبوبًا لخفض الحرارة.»"),
        ("“Ask your doctor before Hajj whether any of your medicines need adjusting for the heat.”", "«اسأل طبيبك قبل الحج هل تحتاج أدويتك إلى تعديل بسبب الحرّ.»"),
    ])),

    box("local", "heat-local", ("⌖ Local context", "⌖ السياق المحلي"), ul([
        ("In Hajj 2016, <b>267 pilgrims</b> had heat-related illness, with <b>7.1% mortality among those with heat stroke</b>." + c(7),
         "في حج 2016 أُصيب <b>267 حاجًا</b> بأمراض حرارية، وبلغت <b>الوفيات بين مصابي ضربة الحرارة 7.1%</b>." + c(7)),
        ("In 2025 the Ministry of Health reported more than 34 field units near the holy sites equipped with designated beds for rapid care, in its statement on heat exhaustion." + c(4),
         "في 2025 ذكرت وزارة الصحة وجود أكثر من 34 وحدة ميدانية قرب المشاعر المقدسة مجهّزة بأسرّة مخصصة للرعاية السريعة، وذلك في بيانها عن الإنهاك الحراري." + c(4)),
        ("Pre-travel advice for pilgrims is in the <a href=\"infectious-disease.html#hajj-umrah\">Hajj and Umrah health</a> guide.",
         "نصائح ما قبل السفر للحجاج في دليل <a href=\"infectious-disease.html?lang=ar#hajj-umrah\">صحة الحج والعمرة</a>."),
        ("Urgent numbers: <b>997</b> Red Crescent ambulance; <b>937</b> Ministry of Health advice line.",
         "أرقام الطوارئ: <b>997</b> إسعاف الهلال الأحمر؛ <b>937</b> خط استشارات وزارة الصحة."),
    ])),
)

SOURCES = sources([
    'Eifling KP, Gaudio FG, Dumke C, et al. | Wilderness Medical Society Clinical Practice Guidelines for the Prevention and Treatment of Heat Illness: 2024 Update | <i>Wilderness Environ Med</i> 2024;35(1 suppl):112S-127S | doi:10.1177/10806032241227924 | full text not accessed; read through sources 2 and 3',
    'Nelson M | Prevention and Treatment of Heat Illness: Guidelines From the Wilderness Medical Society (Practice Guidelines) | <i>Am Fam Physician</i> 2025;112(6):700-702 | <a href="https://www.aafp.org/pubs/afp/issues/2025/1200/practice-guidelines-heat-illness.html" rel="noopener">link</a> | open preview read',
    'MSD Manual Professional Version | Heatstroke | full review May 2025 | <a href="https://www.msdmanuals.com/professional/injuries-poisoning/heat-illness/heatstroke" rel="noopener">link</a>',
    'Saudi Ministry of Health | MoH Urges Pilgrims to Take Preventive Measures Against Heat Exhaustion | 3 June 2025 | <a href="https://www.moh.gov.sa/en/ministry/mediacenter/news/pages/news-2025-06-3-001.aspx" rel="noopener">link</a>',
    'Saudi Ministry of Health | Health Requirements and Recommendations for Travelers to Saudi Arabia for Hajj | 1447H (2026) | <a href="https://www.moh.gov.sa/HealthAwareness/Pilgrims-Health/Documents/Hajj-Health-Requirements-English-language.pdf" rel="noopener">link</a>',
    'Saudi Ministry of Health | MoH Urges Umbrella Use to Prevent Heat Exhaustion | 24 May 2026 | <a href="https://www.moh.gov.sa/en/ministry/mediacenter/news/pages/news-2026-05-24-003.aspx" rel="noopener">link</a>',
    'Almuzaini Y, Abdulmalek N, Ghallab S, et al. | Adherence of Healthcare Workers to Saudi Management Guidelines of Heat-Related Illnesses during Hajj Pilgrimage | 2021 | PMID 33525576, PMCID PMC7908601 | abstract and introduction read',
])
