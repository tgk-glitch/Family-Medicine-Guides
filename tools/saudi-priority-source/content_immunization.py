"""Saudi childhood immunization schedule page (Pediatrics). DRAFT for editor review."""
from h import B, D, c, ul, ol, para, table, block, box, section, sources

META = dict(
    file="immunization.html", prefix="im", tone="#C98A2C", soft="#FBF3E4", line="#EBD6AC",
    guide_title="Saudi Immunization Schedule",
    title="Saudi Immunization Schedule | Family Medicine Guides",
    desc="The Saudi national childhood immunization schedule by age, from birth to 18 years, with practical notes for the clinic. Draft under editor review. English and Arabic.",
    eyebrow=("Pediatrics · prevention", "طب الأطفال · الوقاية"),
    h1=("The Saudi childhood immunization schedule", "جدول التطعيمات الأساسية للأطفال في السعودية"),
    intro=(
        "<p>The national schedule from <b>birth to 18 years</b>, set out by visit, with the practical points parents ask about. The table follows the schedule as published by the Saudi Food and Drug Authority in August 2022, checked against the Ministry of Health schedule.</p>",
        "<p>الجدول الوطني من <b>الولادة حتى 18 سنة</b> مرتبًا بحسب الزيارة، مع النقاط العملية التي يسأل عنها الأهل. يتبع الجدول ما نشرته الهيئة العامة للغذاء والدواء في أغسطس 2022، مع مطابقته بجدول وزارة الصحة.</p>"),
    chips=[("schedule", "Schedule by age", "الجدول بحسب العمر"), ("sources", "Sources", "المراجع")],
    basis="SFDA Basic Vaccination Schedule in the Kingdom of Saudi Arabia (August 2022); Saudi MOH National Immunization Schedule (print file dated December 2019)",
    basis_ar="جدول التطعيمات الأساسية في المملكة العربية السعودية، الهيئة العامة للغذاء والدواء (أغسطس 2022)&rlm;؛ جدول التطعيمات الوطني، وزارة الصحة (ملف الطباعة مؤرخ ديسمبر 2019)",
    next_review="February 2027, or sooner if the Ministry of Health revises the schedule",
    next_review_ar="فبراير 2027، أو قبل ذلك إذا عدّلت وزارة الصحة الجدول",
)


def row(age, vax):
    return [("<b>%s</b>" % age[0], "<b>%s</b>" % age[1]), vax]


SCHEDULE = section(
    "schedule", ("Pediatrics", "طب الأطفال"),
    ("Schedule by age", "الجدول بحسب العمر"),
    ("What is due at each visit, from birth to 18 years", "ما المستحق في كل زيارة، من الولادة حتى 18 سنة"),

    block("glance", "schedule-at-a-glance", ("At a glance", "لمحة سريعة"), ul([
        ("<b>Twelve visits:</b> birth; 2, 4, 6, 9, 12, 18 and 24 months; school entry (4 to 6 years); 11, 12 and 18 years." + c(1),
         "<b>اثنتا عشرة زيارة:</b> عند الولادة؛ ثم بعمر 2 و4 و6 و9 و12 و18 و24 شهرًا؛ ثم عند دخول المدرسة (4 إلى 6 سنوات)؛ ثم بعمر 11 و12 و18 سنة." + c(1)),
        ("<b>Different from many other countries:</b> a single measles dose and a meningococcal conjugate dose at <b>9 months</b>, and BCG in infancy." + c(1),
         "<b>يختلف عن دول كثيرة:</b> جرعة حصبة مفردة وجرعة من لقاح الحمّى الشوكية المقترن بعمر <b>9 أشهر</b>، ولقاح الدرن (BCG) في سن الرضاعة." + c(1)),
        ("<b>A mild illness is not a reason to postpone.</b> A child with a mild illness or mild fever, or who is on antibiotics, can still be vaccinated." + c(4),
         "<b>المرض الخفيف ليس سببًا للتأجيل.</b> الطفل المصاب بمرض خفيف أو حمّى خفيفة أو الذي يتناول مضادًا حيويًا يمكن تطعيمه." + c(4)),
        ("<b>Missed a dose?</b> Check the record and book as soon as possible; the provider works out what is still needed." + c(4),
         "<b>فاتت جرعة؟</b> راجع سجل التطعيم واحجز في أقرب وقت؛ ويحدّد مقدّم الرعاية ما بقي من الجرعات." + c(4)),
    ])),

    block("mx", "schedule-table", ("The schedule", "الجدول"),
        table(
            [("Age", "العمر"), ("Vaccines due", "اللقاحات المستحقة")],
            [
                row(("Birth", "عند الولادة"), ("Hepatitis B", "الالتهاب الكبدي (ب)")),
                row(("2 months", "شهران"), ("IPV, DTaP, Hepatitis B, Hib, PCV, Rotavirus", "IPV، وDTaP، والالتهاب الكبدي (ب)، وHib، وPCV، والروتا")),
                row(("4 months", "4 أشهر"), ("IPV, DTaP, Hepatitis B, Hib, PCV, Rotavirus", "IPV، وDTaP، والالتهاب الكبدي (ب)، وHib، وPCV، والروتا")),
                row(("6 months", "6 أشهر"), ("IPV, DTaP, Hepatitis B, Hib, PCV, OPV, Rotavirus, BCG", "IPV، وDTaP، والالتهاب الكبدي (ب)، وHib، وPCV، وOPV، والروتا، وBCG")),
                row(("9 months", "9 أشهر"), ("Measles (single antigen), MCV4", "الحصبة المفردة، وMCV4")),
                row(("12 months", "12 شهرًا"), ("OPV, MMR, PCV, MCV4", "OPV، وMMR، وPCV، وMCV4")),
                row(("18 months", "18 شهرًا"), ("OPV, DTaP, Hib, MMR, Varicella, Hepatitis A", "OPV، وDTaP، وHib، وMMR، والجديري المائي، والالتهاب الكبدي (أ)")),
                row(("24 months", "24 شهرًا"), ("Hepatitis A", "الالتهاب الكبدي (أ)")),
                row(("4 to 6 years (school entry)", "4 إلى 6 سنوات (دخول المدرسة)"), ("OPV, DTaP, MMR, Varicella", "OPV، وDTaP، وMMR، والجديري المائي")),
                row(("11 years", "11 سنة"), ("Tetanus, diphtheria and pertussis booster (see the decision box), HPV for girls", "جرعة منشطة للكزاز والدفتيريا والسعال الديكي (انظر مربع القرار)، وHPV للإناث")),
                row(("12 years", "12 سنة"), ("HPV for girls", "HPV للإناث")),
                row(("18 years", "18 سنة"), ("MCV4", "MCV4")),
            ], wide=False),
        para("Source: SFDA, August 2022." + c(1) + " The number of doses of each vaccine matches the Ministry of Health schedule file." + c(2),
             "المصدر: الهيئة العامة للغذاء والدواء، أغسطس 2022." + c(1) + " وعدد جرعات كل لقاح مطابق لملف جدول وزارة الصحة." + c(2)),
        table(
            [("Short name", "الاختصار"), ("Protects against", "يقي من")],
            [
                [("IPV / OPV", "IPV / OPV"), ("Polio (injected / oral)", "شلل الأطفال (حقن / فموي)")],
                [("DTaP", "DTaP"), ("Diphtheria, tetanus, whooping cough", "الدفتيريا والكزاز والسعال الديكي")],
                [("Hib", "Hib"), ("<i>Haemophilus influenzae</i> type b", "المستدمية النزلية من النوع (ب)")],
                [("PCV", "PCV"), ("Pneumococcal disease", "البكتيريا العقدية الرئوية")],
                [("BCG", "BCG"), ("Tuberculosis", "الدرن (السل)")],
                [("MCV4", "MCV4"), ("Meningococcal disease (four types, conjugate)", "الحمّى الشوكية (الرباعي المقترن)")],
                [("MMR", "MMR"), ("Measles, mumps, rubella", "الحصبة والنكاف والحصبة الألمانية")],
                [("HPV", "HPV"), ("Human papillomavirus", "فيروس الورم الحليمي البشري")],
            ], wide=False)),

    box("draft", "schedule-decisions", ("⚑ Decision needed: Dr. Albawab", "⚑ بحاجة إلى قرار: د. البواب"), ul([
        ("<b>Is August 2022 still the current schedule?</b> The Ministry of Health schedule web page was last updated on 14 June 2026, but its linked file could only be read as a 2019 print file." + c(2, 3) + " No later revision was found; this is not proof that none exists. Please confirm against the schedule your centre uses now.",
         "<b>هل جدول أغسطس 2022 هو المعتمد حاليًا؟</b> آخر تحديث لصفحة الجدول في موقع وزارة الصحة كان في 14 يونيو 2026، لكن الملف المرتبط بها لم يُقرأ إلا كملف طباعة من 2019." + c(2, 3) + " لم يُعثر على تعديل أحدث؛ وهذا ليس دليلًا على عدم وجوده. يُرجى التأكيد من الجدول المستخدم حاليًا في مركزك."),
        ("<b>The 11-year booster.</b> The SFDA text reads “DTaP” at 11 years; the Ministry of Health file lists <b>Tdap</b> among the childhood vaccines." + c(1, 2) + " The table above names the diseases, not the product, until you confirm.",
         "<b>الجرعة المنشطة بعمر 11 سنة.</b> يذكر نص الهيئة «DTaP» بعمر 11 سنة؛ ويدرج ملف وزارة الصحة <b>Tdap</b> ضمن لقاحات الأطفال." + c(1, 2) + " يذكر الجدول أعلاه الأمراض لا اسم المنتج إلى حين تأكيدك."),
        ("<b>BCG timing.</b> The SFDA 2022 schedule lists BCG at <b>6 months</b>." + c(1) + " Please confirm, since BCG has been given at birth in earlier Saudi schedules.",
         "<b>توقيت لقاح الدرن.</b> يدرج جدول الهيئة 2022 لقاح BCG بعمر <b>6 أشهر</b>." + c(1) + " يُرجى التأكيد، إذ كان يُعطى عند الولادة في جداول سعودية سابقة."),
        ("<b>PCV footnote.</b> PCV at 6 months carries an asterisk in the SFDA document whose footnote could not be read." + c(1),
         "<b>حاشية PCV.</b> يحمل لقاح PCV بعمر 6 أشهر علامة نجمة في وثيقة الهيئة لم تُقرأ حاشيتها." + c(1)),
        ("<b>HPV.</b> Listed for girls only in both documents." + c(1, 2) + " Confirm whether this has changed.",
         "<b>لقاح HPV.</b> مدرج للإناث فقط في الوثيقتين." + c(1, 2) + " يُرجى تأكيد ما إذا تغيّر ذلك."),
    ])),

    block("special", "schedule-postpone", ("When to postpone, and when not to", "متى يؤجَّل التطعيم ومتى لا يؤجَّل"), ul([
        ("<b>Postpone</b> for a high temperature, a severe illness, or immunosuppressive treatment such as chemotherapy or radiotherapy." + c(4),
         "<b>يؤجَّل</b> عند ارتفاع الحرارة الشديد، أو المرض الشديد، أو العلاج المثبّط للمناعة مثل العلاج الكيميائي أو الإشعاعي." + c(4)),
        ("<b>Do not postpone</b> for a mild illness, a mild fever, or a course of antibiotics." + c(4),
         "<b>لا يؤجَّل</b> بسبب مرض خفيف أو حمّى خفيفة أو تناول مضاد حيوي." + c(4)),
    ])),

    block("follow", "schedule-after", ("After the vaccine", "بعد التطعيم"), ul([
        ("<b>Common and short-lived:</b> fever; pain, redness or swelling where the injection was given; sleepiness; a mild rash. These usually last 12 to 24 hours." + c(4),
         "<b>شائعة وقصيرة:</b> حمّى؛ وألم أو احمرار أو تورّم في موضع الحقن؛ ونعاس؛ وطفح خفيف. وتستمر عادة من 12 إلى 24 ساعة." + c(4)),
        ("<b>Rare:</b> a severe allergic reaction, which may begin within minutes." + c(4),
         "<b>نادرة:</b> تفاعل تحسسي شديد قد يبدأ خلال دقائق." + c(4)),
        ("<b>Report a suspected side effect</b> to the SFDA: unified call centre <b>19999</b>, or its electronic reporting system." + c(1),
         "<b>بلّغ عن أي أثر جانبي مشتبه</b> إلى الهيئة العامة للغذاء والدواء: مركز الاتصال الموحّد <b>19999</b>، أو نظام التبليغ الإلكتروني." + c(1)),
        ("<b>Before leaving:</b> book the next visit and keep the vaccination record safe; bring it to every visit." + c(4),
         "<b>قبل المغادرة:</b> احجز الزيارة التالية واحفظ سجل التطعيم في مكان آمن؛ وأحضره في كل زيارة." + c(4)),
    ])),

    block("tell", "schedule-tell", ("What to tell the parent", "ماذا تقول للأهل"), ul([
        ("“A cold or a mild fever is not a reason to delay. If you are unsure, bring your child and we will decide together.”", "«الزكام أو الحمّى الخفيفة ليسا سببًا للتأجيل. وإذا لم تكن متأكدًا فأحضر طفلك ونقرّر معًا.»"),
        ("“A little fever or a sore leg for a day is expected. Come back if your child seems very unwell.”", "«قليل من الحرارة أو ألم في الساق ليوم واحد أمر متوقع. وراجعنا إذا بدا الطفل متعبًا جدًا.»"),
        ("“If you missed a visit, do not start again. Bring the card and we will continue from where you stopped.”", "«إذا فاتتك زيارة فلا تبدأ من جديد. أحضر البطاقة ونكمل من حيث توقفت.»"),
    ])),

    box("local", "schedule-local", ("⌖ Local context", "⌖ السياق المحلي"), ul([
        ("The basic vaccinations run from birth to the first primary school grade; the Ministry of Health states the aims of keeping the Kingdom polio-free and eliminating measles, rubella and mumps." + c(3),
         "تمتد التطعيمات الأساسية من الولادة حتى الصف الأول الابتدائي؛ وتذكر وزارة الصحة من أهدافها إبقاء المملكة خالية من شلل الأطفال والقضاء على الحصبة والحصبة الألمانية والنكاف." + c(3)),
        ("The meningococcal conjugate doses in infancy and at 18 years sit alongside the Hajj requirement. See <a href=\"infectious-disease.html#hajj-umrah\">Hajj and Umrah health</a>.",
         "جرعات لقاح الحمّى الشوكية المقترن في الرضاعة وعند 18 سنة تتكامل مع اشتراط الحج. انظر <a href=\"infectious-disease.html?lang=ar#hajj-umrah\">صحة الحج والعمرة</a>."),
        ("Adult immunization is a separate planned guide.", "تطعيمات البالغين دليل مستقل قيد الإعداد."),
    ])),
)

SOURCES = sources([
    'Saudi Food and Drug Authority, Drug Sector, Executive Directorate of Pharmacovigilance | Basic Vaccination Schedule in the Kingdom of Saudi Arabia | August 2022 | <a href="https://www.sfda.gov.sa/sites/default/files/2022-08/012-000.pdf" rel="noopener">link</a>',
    'Saudi Ministry of Health | National Immunization Schedule (children and adults) | print file dated December 2019 | <a href="https://www.moh.gov.sa/en/HealthAwareness/EducationalContent/HealthTips/Documents/Immunization-Schedule.pdf" rel="noopener">link</a> | dose counts read; the table layout could not be read',
    'Saudi Ministry of Health | Immunization Schedule (web page) | last update 14 June 2026 | <a href="https://www.moh.gov.sa/en/healthawareness/educationalcontent/vaccination/pages/vaccination1.aspx" rel="noopener">link</a>',
    'Saudi Ministry of Health | Child health: Vaccination | last update 7 October 2026 | <a href="https://www.moh.gov.sa/en/awarenessplateform/childshealth/pages/vaccination.aspx" rel="noopener">link</a>',
])
