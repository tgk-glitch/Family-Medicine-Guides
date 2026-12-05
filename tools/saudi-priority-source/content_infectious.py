"""Infectious Disease page: Hajj and Umrah health, Brucellosis.

DRAFT for editor review. Every clinical line carries a source marker; lines without one
are listed as "Inference" in REVIEW.md and need Dr. Albawab's sign-off.
"""
from h import B, D, c, ul, ol, para, table, block, box, section, sources

META = dict(
    file="infectious-disease.html", prefix="inf", tone="#7A3E3E", soft="#F6ECEC", line="#E2C6C6",
    guide_title="Infectious Disease",
    title="Infectious Disease | Family Medicine Guides",
    desc="Hajj and Umrah health requirements and brucellosis for family physicians in Saudi Arabia. Draft under editor review. English and Arabic.",
    eyebrow=("Infectious disease · Saudi priorities", "الأمراض المعدية · أولويات سعودية"),
    h1=("Two infections every Saudi clinic meets: the pilgrim and the raw-milk fever",
        "حالتان تمرّان على كل عيادة سعودية: الحاج، وحمّى الحليب غير المبستر"),
    intro=(
        "<p>This page covers the <b>pre-travel visit for Hajj and Umrah</b> and <b>brucellosis (Malta fever)</b>. "
        "Each part follows the same order: at a glance, red flags, what to do, prevention, what to tell the patient, and the Saudi context.</p>",
        "<p>تتناول هذه الصفحة <b>زيارة ما قبل الحج والعمرة</b> و<b>داء البروسيلات (الحمّى المالطية)</b>. "
        "يتبع كل جزء الترتيب نفسه: لمحة سريعة، علامات الخطر، ماذا تفعل، الوقاية، ماذا تقول للمريض، والسياق السعودي.</p>"),
    chips=[("hajj-umrah", "Hajj &amp; Umrah health", "صحة الحج والعمرة"),
           ("brucellosis", "Brucellosis", "داء البروسيلات"),
           ("sources", "Sources", "المراجع")],
    basis="Saudi MOH Hajj health requirements 1447H (2026); CDC brucellosis clinical overview (reviewed June 2026); WHO brucellosis fact sheet (2020); Ioannina recommendations (2007)",
    basis_ar="اشتراطات وزارة الصحة السعودية لحج 1447هـ (2026)&rlm;؛ نظرة CDC السريرية لداء البروسيلات (روجعت يونيو 2026)&rlm;؛ صحيفة وقائع منظمة الصحة العالمية (2020)&rlm;؛ توصيات يوانينا (2007)",
    next_review="when the 1448H (2027) Hajj requirements are published, and no later than February 2027",
    next_review_ar="عند صدور اشتراطات حج 1448هـ (2027)&rlm;، وفي موعد أقصاه فبراير 2027",
)

# ---------------------------------------------------------------- Hajj & Umrah
HAJJ = section(
    "hajj-umrah", ("Part 1", "الجزء 1"),
    ("Hajj &amp; Umrah health", "صحة الحج والعمرة"),
    ("The pre-travel visit: fitness, vaccines, and the advice that prevents most problems",
     "زيارة ما قبل السفر: اللياقة الصحية، واللقاحات، والنصائح التي تمنع أغلب المشكلات"),

    block("glance", "hajj-umrah-at-a-glance", ("At a glance", "لمحة سريعة"), ul([
        ("<b>Requirements change every season.</b> The Ministry of Health issues a new document for each Hajj. The latest one found is for <b>1447H (2026)</b>. The 1448H (2027) document was not found on 13 November 2026: check before you advise." + c(1),
         "<b>الاشتراطات تتغيّر كل موسم.</b> تصدر وزارة الصحة وثيقة جديدة لكل حج. أحدث وثيقة وُجدت هي لموسم <b>1447هـ (2026)</b>. لم توجد وثيقة 1448هـ (2027) بتاريخ 13 نوفمبر 2026: تحقّق قبل تقديم المشورة." + c(1)),
        ("<b>Three jobs in one visit:</b> confirm the person is fit to go, complete the vaccines in time, and prepare them for heat and crowds.",
         "<b>ثلاث مهام في زيارة واحدة:</b> التأكد من اللياقة الصحية، وإكمال اللقاحات في وقتها، وتهيئة الحاج للحرّ والزحام."),
        ("<b>The one vaccine required of everyone</b> is meningococcal ACYW, given at least <b>10 days</b> before arrival." + c(1),
         "<b>اللقاح المطلوب من الجميع</b> هو لقاح الحمّى الشوكية الرباعي (ACYW)، ويُعطى قبل الوصول بـ <b>10 أيام</b> على الأقل." + c(1)),
        ("<b>Pilgrims from inside the Kingdom</b> were asked for three vaccines in 1447H: meningococcal, COVID-19 and seasonal influenza, booked through the Sehhaty app and completed at least 10 days before Hajj." + c(2),
         "<b>حجاج الداخل</b> طُلبت منهم ثلاثة لقاحات في موسم 1447هـ: الحمّى الشوكية، وكوفيد-19، والإنفلونزا الموسمية، وتُحجز عبر تطبيق «صحتي» وتُستكمل قبل الحج بـ 10 أيام على الأقل." + c(2)),
        ("<b>Heat is the main seasonal danger.</b> See the <a href=\"heat-illness.html\">heat illness guide</a>.",
         "<b>الحرارة هي الخطر الموسمي الأول.</b> انظر <a href=\"heat-illness.html?lang=ar\">دليل الأمراض الحرارية</a>."),
    ])),

    box("flag", "hajj-umrah-red-flags", ("🚩 Act now", "🚩 تصرّف فورًا"), ul([
        ("<b>Fever with severe headache, neck stiffness, confusion or a rash that does not fade when pressed</b>, in a pilgrim or a close contact: treat as possible meningococcal disease. Call <b>997</b> or send to the emergency department.",
         "<b>حمّى مع صداع شديد أو تيبّس في الرقبة أو تشوّش أو طفح لا يختفي بالضغط</b> عند حاج أو مخالط قريب: تعامل معها كاشتباه بالحمّى الشوكية. اتصل بـ <b>997</b> أو حوّله إلى الطوارئ."),
        ("<b>Confusion, collapse or a seizure in the heat:</b> treat as heat stroke and start cooling. See <a href=\"heat-illness.html#heat-red-flags\">heat stroke</a>.",
         "<b>تشوّش أو سقوط أو تشنّج في الحرّ:</b> تعامل معها كضربة حرارية وابدأ التبريد. انظر <a href=\"heat-illness.html?lang=ar#heat-red-flags\">ضربة الحرارة</a>."),
    ])),

    block("dx", "hajj-umrah-fitness", ("Step 1: is the person fit to go?", "الخطوة 1: هل الحاج لائق صحيًا؟"),
        para("The 1447H document asks pilgrims to declare that they do <b>not</b> have any of the following." + c(1),
             "تطلب وثيقة 1447هـ من الحاج أن يقرّ بأنه <b>لا</b> يعاني أيًّا مما يلي." + c(1)),
        ul([
            ("<b>Major organ failure:</b> kidney failure on dialysis; heart failure with symptoms at rest or on minimal effort; chronic lung disease needing oxygen; liver cirrhosis with signs of liver failure.",
             "<b>فشل عضو رئيسي:</b> فشل كلوي يحتاج إلى غسيل؛ قصور قلب بأعراض عند الراحة أو مع أقل مجهود؛ مرض رئوي مزمن يحتاج إلى أكسجين؛ تليّف كبد مع علامات فشل كبدي."),
            ("<b>Severe neurological or psychiatric illness</b> that impairs cognition or comes with severe physical disability.",
             "<b>مرض عصبي أو نفسي شديد</b> يؤثر في الإدراك أو تصاحبه إعاقة جسدية شديدة."),
            ("<b>Old age with dementia.</b>", "<b>الشيخوخة المصحوبة بالخرف.</b>"),
            ("<b>Pregnancy</b> in the last three months, or a high-risk pregnancy at any stage.",
             "<b>الحمل</b> في أشهره الثلاثة الأخيرة، أو الحمل عالي الخطورة في أي مرحلة."),
            ("<b>Active infectious disease</b> that is a public health risk in crowds, such as open pulmonary tuberculosis.",
             "<b>مرض معدٍ نشط</b> يشكّل خطرًا على الصحة العامة في الزحام، مثل السل الرئوي المفتوح."),
            ("<b>Active cancer</b> on chemotherapy or other treatment that severely suppresses immunity.",
             "<b>سرطان نشط</b> تحت العلاج الكيميائي أو علاج آخر يثبّط المناعة بشدة."),
        ])),

    block("mx", "hajj-umrah-vaccines", ("Step 2: vaccines (1447H document)", "الخطوة 2: اللقاحات (وثيقة 1447هـ)"),
        table(
            [("Vaccine", "اللقاح"), ("Who", "لمن"), ("What counts", "ما المقبول"), ("Timing", "التوقيت")],
            [
                [("<b>Meningococcal</b>", "<b>الحمّى الشوكية</b>"),
                 ("<b>Required:</b> everyone coming for Hajj or seasonal work in the Hajj areas", "<b>إلزامي:</b> كل قادم للحج أو للعمل الموسمي في مناطق الحج"),
                 ("Quadrivalent (ACYW) conjugate or pentavalent (ACYWX) conjugate; or quadrivalent polysaccharide", "الرباعي المقترن (ACYW) أو الخماسي المقترن (ACYWX)؛ أو الرباعي عديد السكاريد"),
                 ("Conjugate: within the last <b>5 years</b>. Polysaccharide: within the last <b>3 years</b>. Both at least <b>10 days</b> before arrival. If the certificate does not name the type, it is treated as valid for 3 years." + c(1),
                  "المقترن: خلال آخر <b>5 سنوات</b>. عديد السكاريد: خلال آخر <b>3 سنوات</b>. وكلاهما قبل الوصول بـ <b>10 أيام</b> على الأقل. إذا لم يُذكر نوع اللقاح في الشهادة عُدّت صلاحيته 3 سنوات." + c(1))],
                [("<b>COVID-19</b>", "<b>كوفيد-19</b>"),
                 ("<b>Required for “specific groups”</b>; the document does not define them", "<b>إلزامي لـ «فئات محددة»</b>؛ ولم تعرّفها الوثيقة"),
                 ("One of: a dose of the updated 2025-2026 vaccine; a completed primary series (two or more doses in 2021 to 2024); or laboratory-confirmed infection and recovery during 2025", "أحد ما يلي: جرعة من اللقاح المحدَّث لموسم 2025-2026؛ أو إكمال السلسلة الأساسية (جرعتان أو أكثر بين 2021 و2024)؛ أو إصابة مؤكدة مخبريًا مع التعافي خلال 2025"),
                 ("Before travel" + c(1), "قبل السفر" + c(1))],
                [("<b>Seasonal influenza</b>", "<b>الإنفلونزا الموسمية</b>"),
                 ("<b>Recommended:</b> all pilgrims", "<b>موصى به:</b> جميع الحجاج"),
                 ("Updated 2025-2026 seasonal vaccine", "اللقاح الموسمي المحدَّث 2025-2026"),
                 ("Before travel" + c(1), "قبل السفر" + c(1))],
                [("<b>Polio</b>", "<b>شلل الأطفال</b>"),
                 ("<b>Required</b> for arrivals from the countries listed in the document", "<b>إلزامي</b> للقادمين من الدول المدرجة في الوثيقة"),
                 ("At least one dose of IPV or OPV, as the document sets out for each country list, whatever the age or earlier doses", "جرعة واحدة على الأقل من IPV أو OPV بحسب ما تحدده الوثيقة لكل قائمة دول، أيًّا كان العمر أو الجرعات السابقة"),
                 ("IPV within the last 12 months, OPV within the last 6 months; at least <b>4 weeks</b> before arrival" + c(1), "IPV خلال آخر 12 شهرًا، وOPV خلال آخر 6 أشهر؛ وقبل الوصول بـ <b>4 أسابيع</b> على الأقل" + c(1))],
                [("<b>Yellow fever</b>", "<b>الحمّى الصفراء</b>"),
                 ("<b>Required</b> for arrivals from the listed countries in Africa and South America, older than 9 months", "<b>إلزامي</b> للقادمين من الدول المدرجة في أفريقيا وأمريكا الجنوبية ممن تجاوزوا 9 أشهر"),
                 ("Vaccination certificate", "شهادة تطعيم"),
                 ("Certificate is valid for life, starting <b>10 days</b> after the dose" + c(1), "الشهادة صالحة مدى الحياة، ويبدأ سريانها بعد <b>10 أيام</b> من الجرعة" + c(1))],
                [("<b>Routine vaccines</b>", "<b>اللقاحات الروتينية</b>"),
                 ("<b>Advised:</b> all pilgrims", "<b>يُنصح بها:</b> جميع الحجاج"),
                 ("Up to date for diphtheria, tetanus, pertussis, polio, measles, mumps and chickenpox", "استكمال لقاحات الدفتيريا والكزاز والسعال الديكي وشلل الأطفال والحصبة والنكاف والجديري المائي"),
                 ("At the pre-travel visit" + c(1), "في زيارة ما قبل السفر" + c(1))],
            ]),
        para("<b>Pilgrims from inside the Kingdom (1447H):</b> the Ministry named three vaccines (meningococcal, COVID-19, seasonal influenza), to be completed no later than 10 days before the rites, booked at the adult vaccination clinic in the Sehhaty app. The Ministry stated they can be given together or separately." + c(2) + " Read this from a news report of the Ministry’s statement; the official circular was not retrieved.",
             "<b>حجاج الداخل (1447هـ):</b> حدّدت الوزارة ثلاثة لقاحات (الحمّى الشوكية، وكوفيد-19، والإنفلونزا الموسمية)، تُستكمل قبل بدء المناسك بـ 10 أيام على الأكثر تأخيرًا، وتُحجز في «عيادة التطعيم للكبار» بتطبيق «صحتي». وذكرت الوزارة أنه يمكن أخذها معًا أو متفرقة." + c(2) + " هذه المعلومة مأخوذة من خبر صحفي عن بيان الوزارة؛ ولم يُعثر على التعميم الرسمي.")),

    box("draft", "hajj-umrah-decisions", ("⚑ Decision needed: Dr. Albawab", "⚑ بحاجة إلى قرار: د. البواب"), ul([
        ("<b>Umrah.</b> The 1447H document covers Hajj and seasonal work in the Hajj areas and does not mention Umrah." + c(1) + " UK travel guidance states that proof of MenACWY vaccination is a visa requirement for Hajj <b>and Umrah</b> pilgrims." + c(4) + " The current Saudi rule for Umrah should be confirmed from an official Saudi source before this page states it.",
         "<b>العمرة.</b> وثيقة 1447هـ تخص الحج والعمل الموسمي في مناطق الحج ولا تذكر العمرة." + c(1) + " وتذكر إرشادات السفر البريطانية أن إثبات لقاح الحمّى الشوكية الرباعي شرط للتأشيرة لحجاج <b>ومعتمري</b> الخارج." + c(4) + " ينبغي تأكيد النظام السعودي الحالي للعمرة من مصدر سعودي رسمي قبل ذكره في هذه الصفحة."),
        ("<b>Meningococcal B.</b> A 2026 consensus from four Saudi medical societies supports adding MenB vaccination to the ACYW requirement, particularly for vulnerable groups." + c(3) + " It is <b>not</b> a Ministry requirement in the 1447H document." + c(1) + " Should the page recommend offering it?",
         "<b>الحمّى الشوكية من النمط B.</b> أيّد إجماع صادر عام 2026 عن أربع جمعيات طبية سعودية إضافة لقاح MenB إلى اشتراط ACYW، خصوصًا للفئات الأكثر عرضة." + c(3) + " وهو <b>ليس</b> اشتراطًا وزاريًا في وثيقة 1447هـ." + c(1) + " هل توصي الصفحة بعرضه؟"),
    ])),

    block("prevent", "hajj-umrah-advice", ("Step 3: advice that prevents most problems", "الخطوة 3: نصائح تمنع أغلب المشكلات"), ul([
        ("<b>Heat:</b> avoid direct sun during the rites and drink enough fluids, especially older pilgrims. Review medicines that worsen dehydration (for example diuretics) or affect heat regulation before travel." + c(1),
         "<b>الحرارة:</b> تجنّب الشمس المباشرة أثناء المناسك واشرب ما يكفي من السوائل، خصوصًا كبار السن. راجع قبل السفر الأدوية التي تزيد الجفاف (مثل مدرّات البول) أو تؤثر في تنظيم حرارة الجسم." + c(1)),
        ("<b>Chronic illness:</b> carry a medical summary and enough medicine in its original packaging." + c(1),
         "<b>الأمراض المزمنة:</b> احمل ملخصًا طبيًا وكمية كافية من الدواء في عبوته الأصلية." + c(1)),
        ("<b>Respiratory infection:</b> wash hands or use sanitiser, cover coughs with a tissue and bin it, wear a mask in crowds, avoid sharing personal items." + c(1),
         "<b>العدوى التنفسية:</b> اغسل يديك أو استخدم المعقّم، وغطِّ السعال بمنديل وتخلّص منه، والبس الكمامة في الزحام، وتجنّب مشاركة الأدوات الشخصية." + c(1)),
        ("<b>Camels:</b> avoid visits to and contact with camels on farms, in markets and in barns." + c(1),
         "<b>الإبل:</b> تجنّب زيارتها ومخالطتها في المزارع والأسواق والحظائر." + c(1)),
        ("<b>Food and water:</b> wash hands before eating and after the toilet; wash fruit and vegetables; eat fully cooked food; keep raw and cooked food apart; avoid unpasteurised milk and undercooked meat." + c(1),
         "<b>الطعام والماء:</b> اغسل يديك قبل الأكل وبعد استخدام دورة المياه؛ واغسل الفواكه والخضار؛ وكُل الطعام المطهوّ جيدًا؛ وافصل بين النيء والمطهوّ؛ وتجنّب الحليب غير المبستر واللحم غير الناضج." + c(1)),
        ("<b>Mosquitoes (dengue, Zika):</b> light-coloured clothing that covers the body, and a repellent containing DEET, IR3535 or icaridin, used as the label says." + c(1),
         "<b>البعوض (حمّى الضنك وزيكا):</b> ملابس فاتحة تغطي الجسم، وطارد حشرات يحتوي على DEET أو IR3535 أو icaridin يُستخدم بحسب تعليمات العبوة." + c(1)),
    ])),

    block("tell", "hajj-umrah-tell", ("What to tell the pilgrim", "ماذا تقول للحاج"), ul([
        ("“Book your vaccines early. They must be done at least 10 days before you travel.”", "«احجز لقاحاتك مبكرًا. يجب أن تُؤخذ قبل سفرك بعشرة أيام على الأقل.»"),
        ("“Carry an umbrella and water. If you feel dizzy, sick or have a headache in the heat, stop, go to shade and cool down with water.”", "«احمل مظلة وماء. إذا شعرت بدوخة أو غثيان أو صداع في الحرّ فتوقف، واذهب إلى الظل، وبرّد جسمك بالماء.»"),
        ("“Keep taking your regular medicines. Bring enough for the whole trip, in their boxes, with a note of your conditions.”", "«استمر على أدويتك المعتادة. أحضر ما يكفي للرحلة كلها في علبها، مع ورقة فيها أمراضك.»"),
        ("“If you get a fever with a bad headache or a stiff neck, go to the nearest clinic straight away.”", "«إذا أصابتك حمّى مع صداع شديد أو تيبّس في الرقبة فاذهب إلى أقرب مركز صحي فورًا.»"),
    ])),

    box("local", "hajj-umrah-local", ("⌖ Local context", "⌖ السياق المحلي"), ul([
        ("The 1447H document defines the Hajj areas as <b>Makkah, Madinah, Jeddah and Taif</b>, so seasonal workers in these cities fall under the same vaccine requirement." + c(1),
         "تعرّف وثيقة 1447هـ مناطق الحج بأنها <b>مكة المكرمة والمدينة المنورة وجدة والطائف</b>، ولذلك يخضع العاملون الموسميون في هذه المدن لاشتراط اللقاح نفسه." + c(1)),
        ("Vaccine appointments for pilgrims inside the Kingdom are booked through <b>Sehhaty</b>." + c(2),
         "تُحجز مواعيد لقاحات حجاج الداخل عبر تطبيق <b>«صحتي»</b>." + c(2)),
        ("Urgent numbers: <b>997</b> Red Crescent ambulance; <b>937</b> Ministry of Health advice line.",
         "أرقام الطوارئ: <b>997</b> إسعاف الهلال الأحمر؛ <b>937</b> خط استشارات وزارة الصحة."),
    ])),
)

# ---------------------------------------------------------------- Brucellosis
# Markers in this part are written 1-9 for readability and mapped to the page list (5-13).
def cb(*nums):
    return c(*[n + 4 for n in nums])

BRU = section(
    "brucellosis", ("Part 2", "الجزء 2"),
    ("Brucellosis (Malta fever)", "داء البروسيلات (الحمّى المالطية)"),
    ("A long fever with sweats and joint pain, and a history of raw milk or livestock",
     "حمّى طويلة مع تعرّق وآلام مفاصل، وتاريخ من شرب حليب غير مبستر أو مخالطة مواشٍ"),

    block("glance", "brucellosis-at-a-glance", ("At a glance", "لمحة سريعة"), ul([
        ("<b>What it is:</b> a bacterial infection passed from animals to people. Most cases come from <b>unpasteurised milk or cheese</b> from infected goats or sheep, or from direct contact with infected animals." + cb(2, 4),
         "<b>ما هو:</b> عدوى بكتيرية تنتقل من الحيوان إلى الإنسان. أغلب الحالات سببها <b>الحليب أو الجبن غير المبستر</b> من ماعز أو أغنام مصابة، أو المخالطة المباشرة لحيوانات مصابة." + cb(2, 4)),
        ("<b>Incubation:</b> usually 2 to 4 weeks (range 1 week to 2 months); the Ministry of Health gives 5 to 60 days, sometimes several months." + cb(2, 4),
         "<b>فترة الحضانة:</b> غالبًا من أسبوعين إلى 4 أسابيع (المدى من أسبوع إلى شهرين)؛ وتذكر وزارة الصحة من 5 إلى 60 يومًا، وأحيانًا عدة أشهر." + cb(2, 4)),
        ("<b>How it looks:</b> fever, sweats, tiredness, headache, muscle and joint pain, poor appetite or weight loss. The picture is non-specific, so it cannot be diagnosed on symptoms alone." + cb(1),
         "<b>كيف يظهر:</b> حمّى وتعرّق وإرهاق وصداع وآلام في العضلات والمفاصل وفقدان شهية أو وزن. الصورة غير نوعية، فلا يمكن التشخيص بالأعراض وحدها." + cb(1)),
        ("<b>Spread between people is very rare.</b> There is no vaccine for humans." + cb(2, 4),
         "<b>الانتقال من شخص إلى آخر نادر جدًا.</b> ولا يوجد لقاح للإنسان." + cb(2, 4)),
        ("<b>Treatment is always two antibiotics for at least 6 weeks.</b> One antibiotic alone is not enough because relapse is common." + cb(1, 3),
         "<b>العلاج دائمًا بمضادَّين حيويَّين لمدة 6 أسابيع على الأقل.</b> المضاد الواحد لا يكفي لأن الانتكاس شائع." + cb(1, 3)),
    ])),

    box("flag", "brucellosis-red-flags", ("🚩 Refer urgently", "🚩 حوّل بصفة عاجلة"), ul([
        ("<b>Suspected endocarditis, meningitis or bone and spine infection.</b> These are complicated disease: they need an added aminoglycoside and treatment for 4 to 6 months under specialist care." + cb(5),
         "<b>الاشتباه بالتهاب الشغاف أو السحايا أو عدوى العظام والعمود الفقري.</b> هذه حالات معقّدة: تحتاج إلى إضافة أمينوغليكوزيد وعلاج يمتد من 4 إلى 6 أشهر تحت رعاية تخصصية." + cb(5)),
        ("<b>Pregnancy, and children under 8 years.</b> The best regimen is not established; treatment should be specialist-led." + cb(2),
         "<b>الحمل، والأطفال دون 8 سنوات.</b> العلاج الأمثل غير محدد؛ ويكون العلاج بقيادة المختص." + cb(2)),
        ("<b>Symptoms returning after treatment.</b>", "<b>عودة الأعراض بعد العلاج.</b>"),
    ])),

    block("features", "brucellosis-suspect", ("When to suspect it", "متى تشتبه به"), ul([
        ("Fever that persists or comes and goes, with sweats and joint, muscle or back pain, <b>plus</b> an exposure." + cb(1, 4),
         "حمّى مستمرة أو متقطعة مع تعرّق وآلام في المفاصل أو العضلات أو الظهر، <b>مع</b> وجود تعرّض." + cb(1, 4)),
        ("<b>Ask about:</b> raw milk, fresh cheese made from raw milk, undercooked meat; work with livestock, in a slaughterhouse, as a vet, or in a laboratory; helping animals give birth." + cb(1, 4),
         "<b>اسأل عن:</b> الحليب غير المبستر، والجبن الطازج المصنوع منه، واللحم غير الناضج؛ والعمل مع المواشي أو في المسالخ أو في الطب البيطري أو المختبرات؛ والمساعدة في ولادة الحيوانات." + cb(1, 4)),
        ("<b>Possible complications if untreated:</b> arthritis, endocarditis, long-lasting fatigue, depression, and enlargement of the liver or spleen. Death is rare (no more than 2% of patients)." + cb(1),
         "<b>مضاعفات محتملة عند عدم العلاج:</b> التهاب المفاصل، والتهاب الشغاف، وإرهاق مزمن، واكتئاب، وتضخم الكبد أو الطحال. الوفاة نادرة (لا تتجاوز 2% من المرضى)." + cb(1)),
    ])),

    block("dx", "brucellosis-diagnosis", ("Diagnosis", "التشخيص"), ul([
        ("<b>Laboratory confirmation is required.</b> Let the exposure history guide the choice of test." + cb(1),
         "<b>التأكيد المخبري مطلوب.</b> واجعل تاريخ التعرّض يوجّه اختيار الفحص." + cb(1)),
        ("<b>Culture</b> of blood (or other fluid). <b>Tell the laboratory you suspect brucellosis</b> so staff can take precautions." + cb(1),
         "<b>مزرعة</b> الدم (أو سائل آخر). <b>أبلغ المختبر باشتباهك في داء البروسيلات</b> ليتخذ العاملون الاحتياطات." + cb(1)),
        ("<b>Serology.</b> Some tests need paired samples: the first within 7 days of symptom onset, the second 2 to 4 weeks later. A single sample can support a probable diagnosis." + cb(1),
         "<b>الفحوص المصلية.</b> بعضها يحتاج إلى عيّنتين: الأولى خلال 7 أيام من بدء الأعراض، والثانية بعد أسبوعين إلى 4 أسابيع. والعيّنة الواحدة قد تدعم تشخيصًا محتملًا." + cb(1)),
        ("<b>Antibodies can stay positive for more than a year after successful treatment</b>, so a positive titre alone does not prove relapse." + cb(5),
         "<b>قد تبقى الأجسام المضادة إيجابية أكثر من سنة بعد علاج ناجح</b>، ولذلك لا يثبت العيار الإيجابي وحده وجود انتكاس." + cb(5)),
        ("Interpret titres against the reporting laboratory’s reference range. This page gives no cut-off, because none was verified from a primary source.",
         "فسّر العيارات وفق المدى المرجعي للمختبر. لا تذكر هذه الصفحة حدًّا فاصلًا لأنه لم يُتحقق من أي حدّ من مصدر أولي."),
    ])),

    block("mx", "brucellosis-management", ("Management: adults, uncomplicated disease", "العلاج: البالغون، الحالات غير المعقّدة"),
        table(
            [("Regimen", "النظام العلاجي"), ("Doses and duration", "الجرعات والمدة"), ("Notes", "ملاحظات")],
            [
                [("<b>Doxycycline + streptomycin</b>", "<b>دوكسيسايكلين + ستربتومايسين</b>"),
                 ("Doxycycline 100 mg twice daily for 6 weeks (45 days) <b>plus</b> streptomycin 1 g once daily for 2 to 3 weeks (WHO: 15 days)" + cb(2, 3),
                  "دوكسيسايكلين 100 ملغ مرتين يوميًا لمدة 6 أسابيع (45 يومًا) <b>مع</b> ستربتومايسين 1 غ مرة يوميًا لمدة أسبوعين إلى 3 أسابيع (منظمة الصحة العالمية: 15 يومًا)" + cb(2, 3)),
                 ("WHO standard regimen. An earlier meta-analysis found it more effective than doxycycline with rifampicin. Needs injections." + cb(2, 3),
                  "النظام القياسي لدى منظمة الصحة العالمية. وجد تحليل تلوي سابق أنه أكثر فاعلية من دوكسيسايكلين مع ريفامبيسين. يحتاج إلى حقن." + cb(2, 3))],
                [("<b>Doxycycline + rifampicin</b>", "<b>دوكسيسايكلين + ريفامبيسين</b>"),
                 ("Doxycycline 100 mg twice daily <b>plus</b> rifampicin 600 to 900 mg daily (15 mg/kg/day), both for 6 weeks (45 days)" + cb(1, 2, 3),
                  "دوكسيسايكلين 100 ملغ مرتين يوميًا <b>مع</b> ريفامبيسين 600 إلى 900 ملغ يوميًا (15 ملغ/كغ/يوم)، وكلاهما لمدة 6 أسابيع (45 يومًا)" + cb(1, 2, 3)),
                 ("All oral. The regimen named by CDC. Rifampicin lowers doxycycline levels, and long rifampicin courses raise concern about tuberculosis resistance in the community." + cb(1, 3),
                  "كله عن طريق الفم. وهو النظام الذي تذكره CDC. يخفض الريفامبيسين مستوى الدوكسيسايكلين، ويثير طول استخدامه قلقًا من مقاومة السل في المجتمع." + cb(1, 3))],
                [("<b>Gentamicin in place of streptomycin</b>", "<b>جنتامايسين بدلًا من ستربتومايسين</b>"),
                 ("Gentamicin 5 mg/kg/day for 7 to 10 days, with doxycycline for 6 weeks" + cb(2, 3),
                  "جنتامايسين 5 ملغ/كغ/يوم لمدة 7 إلى 10 أيام، مع دوكسيسايكلين لمدة 6 أسابيع" + cb(2, 3)),
                 ("An accepted alternative; no direct comparison study with streptomycin." + cb(2, 3),
                  "بديل مقبول؛ ولا توجد دراسة مقارنة مباشرة مع ستربتومايسين." + cb(2, 3))],
            ]),
        ul([
            ("<b>Start treatment after laboratory confirmation.</b>" + cb(1), "<b>ابدأ العلاج بعد التأكيد المخبري.</b>" + cb(1)),
            ("<b>Do not use a single antibiotic.</b> Older studies of tetracycline alone reported relapse in 2% to 39%." + cb(3),
             "<b>لا تستخدم مضادًا حيويًا واحدًا.</b> سجّلت دراسات قديمة للتتراسيكلين وحده انتكاسًا بين 2% و39%." + cb(3)),
            ("<b>Recovery can take weeks to several months.</b>" + cb(1), "<b>قد يستغرق الشفاء من أسابيع إلى عدة أشهر.</b>" + cb(1)),
        ])),

    block("special", "brucellosis-special", ("Special situations", "حالات خاصة"), ul([
        ("<b>Complicated disease</b> (endocarditis, meningitis, osteomyelitis): consider an aminoglycoside with doxycycline and extend treatment to 4 to 6 months. Refer." + cb(5),
         "<b>الحالات المعقّدة</b> (التهاب الشغاف، التهاب السحايا، التهاب العظم): يُنظر في إضافة أمينوغليكوزيد إلى الدوكسيسايكلين وتمديد العلاج إلى 4 إلى 6 أشهر. حوّل المريض." + cb(5)),
        ("<b>Pregnancy, newborns and children under 8:</b> the optimal treatment has not been determined. Options described for children include co-trimoxazole with an aminoglycoside or rifampicin; CDC notes co-trimoxazole as an alternative in pregnancy or drug allergy. No doses are given here: specialist-led." + cb(1, 2),
         "<b>الحمل وحديثو الولادة والأطفال دون 8 سنوات:</b> لم يُحدَّد العلاج الأمثل. من الخيارات المذكورة للأطفال: كوتريموكسازول مع أمينوغليكوزيد أو ريفامبيسين؛ وتذكر CDC الكوتريموكسازول بديلًا في الحمل أو عند التحسس الدوائي. لا تُذكر هنا جرعات: العلاج بقيادة المختص." + cb(1, 2)),
        ("<b>Vaccine strain RB51</b> (rare; from cattle vaccine or raw milk): resistant to rifampicin, and not detected by serology." + cb(1),
         "<b>السلالة اللقاحية RB51</b> (نادرة؛ من لقاح الأبقار أو الحليب غير المبستر): مقاومة للريفامبيسين، ولا تكشفها الفحوص المصلية." + cb(1)),
    ])),

    box("draft", "brucellosis-decisions", ("⚑ Decision needed: Dr. Albawab", "⚑ بحاجة إلى قرار: د. البواب"), ul([
        ("<b>No Saudi national treatment guideline for brucellosis was found</b> in this search. The regimens above are WHO, CDC and the Ioannina consensus. If a Ministry protocol exists, it should lead this section.",
         "<b>لم يُعثر على دليل علاجي وطني سعودي لداء البروسيلات</b> في هذا البحث. الأنظمة أعلاه من منظمة الصحة العالمية وCDC وإجماع يوانينا. إن وُجد بروتوكول وزاري فينبغي أن يتصدّر هذا القسم."),
        ("<b>First-choice regimen for primary care.</b> WHO lists doxycycline with streptomycin as standard; CDC names doxycycline with rifampicin." + cb(1, 2) + " Which should the page present first?",
         "<b>النظام المفضّل في الرعاية الأولية.</b> تعدّ منظمة الصحة العالمية دوكسيسايكلين مع ستربتومايسين النظام القياسي؛ وتذكر CDC دوكسيسايكلين مع ريفامبيسين." + cb(1, 2) + " أيهما تعرضه الصفحة أولًا؟"),
        ("<b>Drug check not done.</b> SFDA registration and the SFDA and US FDA safety warnings for doxycycline, rifampicin, streptomycin and gentamicin were not checked in this draft.",
         "<b>لم يُجرَ التحقق الدوائي.</b> لم يُتحقق في هذه المسودة من تسجيل هيئة الغذاء والدواء السعودية ولا من تحذيرات السلامة لدى الهيئة وإدارة الغذاء والدواء الأمريكية لكلٍّ من دوكسيسايكلين وريفامبيسين وستربتومايسين وجنتامايسين."),
    ])),

    block("prevent", "brucellosis-prevention", ("Prevention", "الوقاية"), ul([
        ("Drink and eat only <b>pasteurised</b> milk and dairy, from cows, sheep, goats or camels alike. If milk is not pasteurised, boil it well." + cb(4),
         "لا تتناول إلا الحليب ومشتقاته <b>المبسترة</b>، سواء من الأبقار أو الأغنام أو الماعز أو الإبل. وإذا لم يكن الحليب مبسترًا فاغله جيدًا." + cb(4)),
        ("Cook meat thoroughly (63 to 74°C)." + cb(4), "اطهُ اللحم جيدًا (63 إلى 74 درجة مئوية)." + cb(4)),
        ("Wash hands before and after handling animals. Use protective barriers when handling afterbirths, carcasses and organs, and dispose of them safely." + cb(2, 4),
         "اغسل يديك قبل التعامل مع الحيوانات وبعده. واستخدم وسائل الحماية عند التعامل مع المشيمة والذبائح والأحشاء، وتخلّص منها بطريقة آمنة." + cb(2, 4)),
        ("Control in animals (vaccination of livestock, testing) is the root of prevention." + cb(2),
         "مكافحة المرض في الحيوانات (تحصين المواشي وفحصها) هي أساس الوقاية." + cb(2)),
    ])),

    block("tell", "brucellosis-tell", ("What to tell the patient", "ماذا تقول للمريض"), ul([
        ("“This infection came from an animal, most likely through raw milk or fresh cheese. It does not usually spread from you to your family.”", "«هذه العدوى مصدرها الحيوان، وغالبًا عن طريق حليب غير مبستر أو جبن طازج. وهي لا تنتقل منك إلى أهلك في العادة.»"),
        ("“You need two medicines for at least six weeks. Finish the whole course even when you feel well, or the fever can come back.”", "«تحتاج إلى دواءين لمدة ستة أسابيع على الأقل. أكمل العلاج كله حتى لو تحسّنت، وإلا قد تعود الحمّى.»"),
        ("“Anyone at home who drank the same milk and has a fever should be checked.”", "«من شرب من الحليب نفسه في البيت وعنده حمّى فعليه أن يراجع الطبيب.»"),
        ("“From now on: boiled or pasteurised milk only.”", "«من الآن: حليب مغليّ أو مبستر فقط.»"),
    ])),

    box("local", "brucellosis-local", ("⌖ Local context", "⌖ السياق المحلي"), ul([
        ("Brucellosis was the <b>most frequently reported bacterial infectious disease</b> in Saudi surveillance data for 2018 to 2021." + cb(6),
         "كان داء البروسيلات <b>أكثر الأمراض البكتيرية المعدية المبلَّغ عنها</b> في بيانات الترصّد السعودية بين 2018 و2021." + cb(6)),
        ("An incidence of <b>6.77 per 100,000</b> in 2020 is attributed to Ministry of Health data in a 2025 Saudi study. The Ministry’s own table was not retrieved, so treat this figure as a secondary citation." + cb(7),
         "تنسب دراسة سعودية عام 2025 إلى بيانات وزارة الصحة معدل إصابة قدره <b>6.77 لكل 100,000</b> في عام 2020. لم يُعثر على جدول الوزارة نفسه، فتُعامل هذه القيمة على أنها استشهاد ثانوي." + cb(7)),
        ("It is a <b>notifiable disease</b> in the Kingdom: report suspected and confirmed cases through the Ministry’s surveillance channel." + cb(8),
         "وهو <b>مرض واجب التبليغ</b> في المملكة: بلّغ عن الحالات المشتبهة والمؤكدة عبر قناة الترصّد لدى الوزارة." + cb(8)),
        ("In a 2023 survey of livestock farmers and meat handlers in Saudi Arabia, <b>34% reported drinking raw milk</b>: ask every patient with a long fever." + cb(9),
         "في استبيان عام 2023 لمربي المواشي والعاملين في اللحوم في السعودية، ذكر <b>34% أنهم يشربون الحليب غير المبستر</b>: اسأل كل مريض بحمّى طويلة." + cb(9)),
        ("The Ministry of Health patient page uses the name <b>Malta fever</b> (الحمّى المالطية)." + cb(4),
         "تستخدم صفحة وزارة الصحة للمرضى اسم <b>الحمّى المالطية</b>." + cb(4)),
    ])),
)

SOURCES = sources([
    # 1-4: Hajj and Umrah
    'Saudi Ministry of Health | Health Requirements and Recommendations for Travelers to Saudi Arabia for Hajj | 1447H (2026) | <a href="https://www.moh.gov.sa/HealthAwareness/Pilgrims-Health/Documents/Hajj-Health-Requirements-English-language.pdf" rel="noopener">link</a>',
    'Okaz newspaper | Report of the Ministry of Health statement on vaccines for domestic pilgrims, Hajj 1447H | 6 May 2026 | news report, not an official circular | <a href="https://www.okaz.com.sa/ampArticle/2247339" rel="noopener">link</a>',
    'Eastern Mediterranean Health Journal (WHO EMRO) | Preventing invasive meningococcal disease during Hajj in Saudi Arabia: consensus of four Saudi medical societies | 2026;32(7) | <a href="https://www.emro.who.int/emhj-volume-32-2026/volume-32-number-7/preventing-invasive-meningococcal-disease-during-hajj-in-saudi-arabia.html" rel="noopener">link</a>',
    'NaTHNaC TravelHealthPro (UK) | Saudi Arabia country information | accessed November 2026 | <a href="https://travelhealthpro.org.uk/countries/saudi-arabia" rel="noopener">link</a>',
    # 5-13: Brucellosis
    'US Centers for Disease Control and Prevention | Clinical Overview of Brucellosis | last reviewed 2 June 2026 | <a href="https://www.cdc.gov/brucellosis/hcp/clinical-overview/index.html" rel="noopener">link</a>',
    'World Health Organization | Brucellosis fact sheet | 29 July 2020 | <a href="https://www.who.int/news-room/fact-sheets/detail/brucellosis" rel="noopener">link</a>',
    'Ariza J, Bosilkovski M, Cascio A, et al. | Perspectives for the treatment of brucellosis in the 21st century: the Ioannina recommendations | <i>PLoS Med</i> 2007;4(12):e317 | <a href="https://journals.plos.org/plosmedicine/article/info:doi/10.1371/journal.pmed.0040317" rel="noopener">link</a>',
    'Saudi Ministry of Health | Health awareness: Brucellosis (Malta fever) | accessed November 2026 | <a href="https://www.moh.gov.sa/en/healthawareness/educationalcontent/diseases/infectious/pages/brucellosis.aspx" rel="noopener">link</a>',
    'US Centers for Disease Control and Prevention | CDC Yellow Book 2024: Brucellosis | 2024 | <a href="https://wwwnc.cdc.gov/travel/yellowbook/2024/infections-diseases/brucellosis" rel="noopener">link</a>',
    '<i>Infectious Diseases and Therapy</i> | Epidemiology of Reportable Bacterial Infectious Diseases in Saudi Arabia | 2024;13(4):667-684 | doi:10.1007/s40121-024-00942-1 | abstract and summary read, not the full text',
    '<i>Antibiotics</i> (MDPI) | Retrospective Saudi cohort of dual versus triple antibiotic therapy for brucellosis, 2015 to 2024; cites the Ministry of Health incidence for 2020 | 2025;14(3):265 | <a href="https://mdpi.com/2079-6382/14/3/265" rel="noopener">link</a>',
    '<i>Journal of Epidemiology and Global Health</i> | Trends of reported human cases of brucellosis, Kingdom of Saudi Arabia, 2004 to 2012 | 2016;6(1):11-18 | doi:10.1016/j.jegh.2015.09.001',
    '<i>Frontiers in Veterinary Science</i> | Knowledge, attitude and practice of livestock farmers and meat handlers regarding brucellosis in Saudi Arabia | 2024 | doi:10.3389/fvets.2024.1410330',
])
