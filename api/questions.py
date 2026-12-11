"""Questionnaire « Découverte de votre entreprise ».

Source unique, utilisée par build_tia.py (formulaire) et par server.py (enregistrement et consultation).
Chaque texte est un tuple (français, anglais, arabe).
"""

LANGS = ("fr", "en", "ar")

YES = ("yes", ("Oui", "Yes", "نعم"))
NO = ("no", ("Non", "No", "لا"))
DISCUSS = ("discuss", ("À discuter", "To be discussed", "للنقاش"))
UNKNOWN = ("unknown", ("Je ne sais pas", "I don't know", "لا أعرف"))


def field(fid, label, kind="area", options=(), number=None, required=False):
    return {"id": fid, "label": label, "kind": kind, "options": list(options), "number": number, "required": required}


SECTIONS = [
    (("Vos coordonnées", "Your details", "بيانات التواصل"), [
        field("company", ("Entreprise", "Company", "المؤسسة"), "text", required=True),
        field("name", ("Votre nom", "Your name", "الاسم"), "text", required=True),
        field("role", ("Votre fonction", "Your position", "الوظيفة"), "text"),
        field("phone", ("Téléphone", "Phone", "الهاتف"), "tel", required=True),
    ]),
    (("Votre activité", "Your business", "نشاطكم"), [
        field("activity", ("Quelle est votre activité principale ?", "What is your main activity?", "ما هو نشاطكم الرئيسي؟"), number=1),
        field("employees", ("Combien d'employés avez-vous environ ?", "About how many employees do you have?", "كم عدد موظفيكم تقريبًا؟"), "text", number=2),
        field("payroll", ("Comment gérez-vous aujourd'hui le personnel et la paie (Sage, Excel, papier, autre) ?", "How do you manage staff and payroll today (Sage, Excel, paper, other)?", "كيف تديرون الموظفين والرواتب حاليًا (Sage، Excel، ورق، غير ذلك)؟"), number=3),
        field("problems", ("Qu'est-ce qui vous pose le plus de problèmes aujourd'hui ?", "What causes you the most trouble today?", "ما أكثر ما يسبب لكم مشاكل اليوم؟"), number=4),
    ]),
    (("Vos sites", "Your sites", "مواقعكم"), [
        field("sites_type", ("Où travaillez-vous ?", "Where do you work?", "أين تعملون؟"), "one", [
            ("one", ("Un seul site", "A single site", "موقع واحد")),
            ("several", ("Plusieurs sites", "Several sites", "عدة مواقع")),
            ("companies", ("Plusieurs sociétés", "Several companies", "عدة شركات")),
        ], number=5),
        field("sites_detail", ("Combien de sites, dans quelles villes, et combien d'employés sur chacun ?", "How many sites, in which cities, and how many employees at each?", "كم عدد المواقع، وفي أي مدن، وكم موظفًا في كل منها؟"), number=6),
        field("shared_data", ("Les sites doivent-ils partager les mêmes données en direct ?", "Do the sites need to share the same data live?", "هل يجب أن تتشارك المواقع نفس البيانات مباشرة؟"), "one", [YES, NO, DISCUSS], number=7),
        field("remote", ("Certains employés travaillent-ils à distance ou sur le terrain ?", "Do some employees work remotely or in the field?", "هل يعمل بعض الموظفين عن بعد أو ميدانيًا؟"), "one", [YES, NO], number=8),
    ]),
    (("Les utilisateurs", "Users", "المستخدمون"), [
        field("users", ("Combien de personnes utiliseront le système, et dans quels services ?", "How many people will use the system, and in which departments?", "كم شخصًا سيستخدم النظام، وفي أي أقسام؟"), number=9),
        field("devices", ("Depuis quels appareils ?", "From which devices?", "من أي أجهزة؟"), "many", [
            ("computer", ("Ordinateur", "Computer", "حاسوب")),
            ("phone", ("Téléphone", "Phone", "هاتف")),
            ("tablet", ("Tablette", "Tablet", "جهاز لوحي")),
        ], number=10),
        field("attendance", ("Comment les présences sont-elles suivies ?", "How is attendance tracked?", "كيف تتم متابعة الحضور؟"), "one", [
            ("clock", ("Pointeuse", "Time clock", "جهاز البصمة")),
            ("sheet", ("Feuille", "Paper sheet", "ورقة حضور")),
            ("none", ("Aucun suivi", "Not tracked", "لا توجد متابعة")),
        ], number=11),
    ]),
    (("Votre matériel et votre réseau", "Your equipment and network", "أجهزتكم وشبكتكم"), [
        field("server", ("Avez-vous un serveur ?", "Do you have a server?", "هل لديكم خادم (سيرفر)؟"), "one", [YES, NO], number=12),
        field("server_detail", ("Si oui, lequel ?", "If so, which one?", "إذا كان نعم، ما نوعه؟"), "text"),
        field("computers", ("Combien d'ordinateurs avez-vous ?", "How many computers do you have?", "كم عدد الحواسيب لديكم؟"), "text", number=13),
        field("os", ("Sous quel système ?", "Running which system?", "بأي نظام تشغيل؟"), "many", [
            ("windows", ("Windows", "Windows", "Windows")),
            ("mac", ("Mac", "Mac", "Mac")),
            ("linux", ("Linux", "Linux", "Linux")),
        ]),
        field("lan", ("Les ordinateurs sont-ils reliés par un réseau local ?", "Are the computers connected through a local network?", "هل الحواسيب مربوطة بشبكة محلية؟"), "one", [YES, NO, UNKNOWN], number=14),
        field("internet", ("Comment est la connexion Internet sur chaque site ?", "What is the internet connection like at each site?", "كيف هو اتصال الإنترنت في كل موقع؟"), "many", [
            ("fiber", ("Fibre", "Fibre", "ألياف ضوئية")),
            ("adsl", ("ADSL", "ADSL", "ADSL")),
            ("4g", ("4G", "4G", "4G")),
        ], number=15),
        field("internet_quality", ("La connexion est-elle stable ?", "Is the connection stable?", "هل الاتصال مستقر؟"), "one", [
            ("stable", ("Stable", "Stable", "مستقر")),
            ("outages", ("Coupures fréquentes", "Frequent outages", "انقطاعات متكررة")),
        ]),
        field("vpn", ("Les sites sont-ils déjà reliés entre eux (VPN) ?", "Are the sites already linked to each other (VPN)?", "هل المواقع مربوطة ببعضها حاليًا (VPN)؟"), "one", [YES, NO, UNKNOWN], number=16),
        field("power_cuts", ("Avez-vous des coupures de courant ?", "Do you have power cuts?", "هل تعانون من انقطاع الكهرباء؟"), "one", [
            ("rare", ("Rares", "Rarely", "نادرًا")),
            ("frequent", ("Fréquentes", "Often", "بشكل متكرر")),
        ], number=17),
        field("power_protection", ("Quelle protection avez-vous ?", "What protection do you have?", "ما وسائل الحماية لديكم؟"), "many", [
            ("ups", ("Onduleur", "UPS", "مزوّد طاقة احتياطي (UPS)")),
            ("generator", ("Groupe électrogène", "Generator", "مولد كهربائي")),
            ("none", ("Aucune", "None", "لا شيء")),
        ]),
    ]),
    (("Hébergement et sécurité", "Hosting and security", "الاستضافة والأمان"), [
        field("hosting", ("Où préférez-vous garder vos données ?", "Where would you rather keep your data?", "أين تفضلون حفظ بياناتكم؟"), "one", [
            ("onsite", ("Chez vous", "On your premises", "في مقركم")),
            ("online", ("En ligne", "Online", "على الإنترنت")),
            ("advise", ("À conseiller", "Advise me", "انصحونا")),
        ], number=18),
        field("backups", ("Faites-vous des sauvegardes aujourd'hui ?", "Do you make backups today?", "هل تقومون بالنسخ الاحتياطي حاليًا؟"), "one", [YES, NO], number=19),
        field("backups_detail", ("Si oui, comment ?", "If so, how?", "إذا كان نعم، كيف؟"), "text"),
        field("it_person", ("Qui s'occupe de l'informatique chez vous (employé ou prestataire) ?", "Who looks after your IT (an employee or a contractor)?", "من يتولى شؤون المعلوماتية لديكم (موظف أو متعاقد)؟"), number=20),
    ]),
    (("La suite", "Next steps", "الخطوة التالية"), [
        field("timing", ("Quand souhaiteriez-vous mettre le système en place ?", "When would you like to set up the system?", "متى ترغبون في تشغيل النظام؟"), number=21),
        field("decision", ("Qui participera à la décision ?", "Who will take part in the decision?", "من سيشارك في اتخاذ القرار؟"), number=22),
    ]),
]

FIELDS = [f for _, fields in SECTIONS for f in fields]
