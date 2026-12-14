"""Génère la page produit TIA (/tia/, /en/tia/, /ar/tia/).

Appelé par build.py. L'en-tête, le contact et le pied de page viennent du gabarit du site ;
le contenu vient du catalogue tia-assets/TIA-catalogue.pdf.
"""
import os

import build
from api.questions import LANGS, SECTIONS

TIA_PATHS = {c: p + "tia/" for c, p in build.PATHS.items()}
FORM_PATHS = {c: p + "questionnaire/" for c, p in TIA_PATHS.items()}

Q = {
    "fr": {
        "title": "Découverte de votre entreprise | TIA par Overline",
        "h1": "Découverte de votre entreprise",
        "lead": "Quelques questions pour comprendre votre activité et votre organisation, afin de vous proposer la solution et l'installation adaptées. Ces réponses ne vous engagent pas.",
        "required": "Les champs marqués d'une étoile sont obligatoires. Répondez aux autres comme vous le pouvez.",
        "send": "Envoyer mes réponses",
        "error": "L'envoi n'a pas abouti. Vos réponses sont conservées : réessayez dans un instant, ou appelez-nous au +222 24 64 64 22.",
        "done_t": "Merci, vos réponses sont enregistrées.", "done_p": "Nous vous recontacterons rapidement.", "back": "Revenir à TIA",
        "cta_t": "Parlez-nous de votre entreprise", "cta_p": "Répondez à quelques questions : nous vous proposerons la formule et l'installation adaptées.", "cta": "Remplir le questionnaire",
    },
    "en": {
        "title": "Tell us about your company | TIA by Overline",
        "h1": "Tell us about your company",
        "lead": "A few questions to understand your business and how you are organised, so we can suggest the right solution and setup. Your answers do not commit you to anything.",
        "required": "Fields marked with a star are required. Answer the others as best you can.",
        "send": "Send my answers",
        "error": "Your answers could not be sent. They are still here: try again in a moment, or call us on +222 24 64 64 22.",
        "done_t": "Thank you, your answers have been saved.", "done_p": "We will get back to you shortly.", "back": "Back to TIA",
        "cta_t": "Tell us about your company", "cta_p": "Answer a few questions and we will suggest the right plan and setup.", "cta": "Fill in the questionnaire",
    },
    "ar": {
        "title": "التعرّف على مؤسستكم | TIA من Overline",
        "h1": "التعرّف على مؤسستكم",
        "lead": "بعض الأسئلة لفهم نشاطكم وتنظيمكم، حتى نقترح عليكم الحل والتركيب المناسبين. إجاباتكم لا تلزمكم بشيء.",
        "required": "الحقول المعلّمة بنجمة إلزامية. أجيبوا عن الباقي حسب استطاعتكم.",
        "send": "إرسال الإجابات",
        "error": "تعذّر الإرسال. إجاباتكم ما زالت محفوظة هنا: أعيدوا المحاولة بعد قليل، أو اتصلوا بنا على <bdi dir='ltr'>+222 24 64 64 22</bdi>.",
        "done_t": "شكرًا، تم حفظ إجاباتكم.", "done_p": "سنتواصل معكم قريبًا.", "back": "العودة إلى TIA",
        "cta_t": "حدّثونا عن مؤسستكم", "cta_p": "أجيبوا عن بعض الأسئلة وسنقترح عليكم الباقة والتركيب المناسبين.", "cta": "املأ الاستبيان",
    },
}

# Prix en nouvelles ouguiyas (MRU) ; 1 MRU = 10 anciennes ouguiyas.
PACKS = [  # nom, prix, abonnement mensuel conseillé
    ("Starter", 20000, 1500),
    ("Professional", 35000, 3000),
    ("Business", 60000, 5000),
    ("Enterprise", 100000, None),
]
SUBS = [("Connect", 1500), ("Intelligence", 3000), ("Intelligence Pro", 5000)]

C = {
    "fr": {
        "title": "TIA, logiciel de comptabilité et de gestion | Overline",
        "desc": "TIA, The Intelligent Accountant : comptabilité, gestion et intelligence artificielle. Formules, fonctionnalités et prix.",
        "h1": "Un système qui s'adapte à votre activité.",
        "lead": "TIA réunit la comptabilité, la gestion et l'intelligence artificielle. Multi-entreprises, multi-activités, multi-utilisateurs et multi-devises.",
        "demo": "Demander une démonstration", "catalog": "Télécharger le catalogue (en arabe)",
        "packs_t": "Quatre formules, un seul achat", "packs_p": "Vous achetez le système en une fois et choisissez la formule selon la taille de votre entreprise.",
        "once": "paiement unique", "from": "à partir de", "old": "soit {n} anciennes ouguiyas",
        "option": "Abonnement optionnel : {n} MRU / mois", "contract": "Services additionnels : selon le contrat",
        "subs_t": "Des abonnements à ajouter quand vous en avez besoin", "subs_p": "Des services intelligents et des intégrations, en option. En payant l'année d'avance, deux mois sont offerts.",
        "month": "MRU / mois", "year": "{n} MRU par an payé d'avance", "instead": "au lieu de {n}",
        "contact_t": "Voyez TIA sur votre activité", "contact_p": "Contactez-nous pour une démonstration et pour choisir la formule qui vous convient.",
        "logo_alt": "Logo TIA, The Intelligent Accountant",
        "packs": [
            ("Petits commerces et projets", ["Ventes et caisse", "Gestion de stock de base", "Dépenses et recettes", "Facturation", "Rapports financiers de base", "Produits et prix", "Utilisateurs et droits d'accès", "Sauvegarde", "Une succursale"]),
            ("Petites et moyennes entreprises", ["Tout Starter", "Comptabilité complète", "Gestion de stock avancée", "Gestion des employés", "Clients et fournisseurs", "Compte de résultat (profits et pertes)", "Marge par produit", "Suivi de l'entreprise depuis le téléphone", "Rapports financiers et de gestion avancés", "Droits d'accès avancés", "Fonctionnement hors connexion", "Synchronisation entre appareils", "Adaptation à votre activité"]),
            ("Grandes entreprises à plusieurs succursales", ["Tout Professional", "Gestion multi-succursales", "Tableau de bord central", "Gestion avancée des ressources humaines", "Comptabilité multi-succursales", "Comparaison des succursales", "Achats et fournisseurs", "Opérations internes", "Rapports sur mesure", "Interfaces et droits personnalisés", "Formation", "Support technique prioritaire"]),
            ("Grands comptes et projets spécifiques", ["Tout Business", "Développement d'un système sur mesure", "Processus de gestion et comptables adaptés", "Intégration avec vos autres systèmes", "Intelligence artificielle sur mesure", "Tableaux de bord pour la direction", "Cybersécurité à la demande", "Hébergement privé possible", "Contrat de support et de maintenance dédié", "Fonctions développées à la demande", "Conduite du projet avec Overline"]),
        ],
        "subs": [
            ["Menu numérique par QR code", "Fidélité client", "Avis des clients", "Réservation de table à distance", "Alertes WhatsApp", "Intégrations de base"],
            ["Tout Connect", "Assistant intelligent, à la voix et par écrit", "Prévision des ventes et des bénéfices", "Détection d'écarts financiers suspects", "Analyse de la performance des employés", "Prévision des heures de pointe", "Rapports mensuels automatiques"],
            ["Tout Intelligence", "Tarification intelligente", "Planning intelligent des employés", "Accès pour votre comptable externe", "Liaison avancée avec les fournisseurs", "Liaison avec les applications de livraison", "Limites d'usage de l'IA plus élevées"],
        ],
    },
    "en": {
        "title": "TIA, accounting and business management software | Overline",
        "desc": "TIA, The Intelligent Accountant: accounting, management and artificial intelligence. Plans, features and prices.",
        "h1": "A system that adapts to your business.",
        "lead": "TIA brings together accounting, management and artificial intelligence. Multi-company, multi-activity, multi-user and multi-currency.",
        "demo": "Request a demo", "catalog": "Download the catalogue (in Arabic)",
        "packs_t": "Four plans, bought once", "packs_p": "You buy the system once and pick the plan that matches the size of your business.",
        "once": "one-time payment", "from": "from", "old": "or {n} old ouguiyas",
        "option": "Optional subscription: MRU {n} / month", "contract": "Additional services: as agreed in the contract",
        "subs_t": "Subscriptions you add when you need them", "subs_p": "Optional smart services and integrations. Pay a year in advance and get two months free.",
        "month": "MRU / month", "year": "MRU {n} a year paid in advance", "instead": "instead of {n}",
        "contact_t": "See TIA on your own business", "contact_p": "Contact us for a demo and to choose the right plan.",
        "logo_alt": "TIA logo, The Intelligent Accountant",
        "packs": [
            ("Small shops and projects", ["Sales and point of sale", "Basic inventory", "Expenses and income", "Invoicing", "Basic financial reports", "Products and prices", "Users and permissions", "Backup", "One branch"]),
            ("Small and medium businesses", ["Everything in Starter", "Full accounting", "Advanced inventory", "Employee management", "Customers and suppliers", "Profit and loss", "Margin per product", "Follow your business from your phone", "Advanced financial and management reports", "Advanced permissions", "Works offline", "Sync across devices", "Adapted to your activity"]),
            ("Large, multi-branch companies", ["Everything in Professional", "Multi-branch management", "Central dashboard", "Advanced human resources", "Multi-branch accounting", "Branch performance comparison", "Purchasing and suppliers", "Internal operations", "Custom reports", "Custom screens and permissions", "Training", "Priority technical support"]),
            ("Major organisations and special projects", ["Everything in Business", "Custom system development", "Tailored management and accounting processes", "Integration with your other systems", "Custom artificial intelligence", "Executive dashboards", "Cybersecurity on request", "Private hosting option", "Dedicated support and maintenance agreement", "Features built on request", "Project run together with Overline"]),
        ],
        "subs": [
            ["QR code digital menu", "Customer loyalty", "Customer reviews", "Remote table booking", "WhatsApp alerts", "Basic integrations"],
            ["Everything in Connect", "Smart voice and text assistant", "Sales and profit forecasting", "Detection of suspicious financial gaps", "Employee performance analysis", "Peak-hour prediction", "Automatic monthly reports"],
            ["Everything in Intelligence", "Smart pricing", "Smart staff scheduling", "Access for your external accountant", "Advanced supplier integration", "Delivery app integration", "Higher AI usage limits"],
        ],
    },
    "ar": {
        "title": "TIA، برنامج المحاسبة وإدارة الأعمال | Overline",
        "desc": "TIA، المحاسب الذكي: المحاسبة والإدارة والذكاء الاصطناعي. الباقات والمميزات والأسعار.",
        "h1": "نظام يتكيّف مع أعمالك.",
        "lead": "يجمع TIA بين المحاسبة والإدارة والذكاء الاصطناعي. متعدد الشركات والأنشطة والمستخدمين والعملات.",
        "demo": "اطلب عرضًا تجريبيًا", "catalog": "حمّل دليل الباقات",
        "packs_t": "أربع باقات بدفعة واحدة", "packs_p": "تشتري النظام مرة واحدة وتختار الباقة المناسبة لحجم نشاطك.",
        "once": "دفعة واحدة", "from": "يبدأ من", "old": "أي {n} أوقية قديمة",
        "option": "اشتراك اختياري: {n} أوقية جديدة / شهريًا", "contract": "الخدمات الإضافية: حسب العقد",
        "subs_t": "اشتراكات تضيفها متى احتجت", "subs_p": "خدمات ذكية وتكاملات اختيارية. الدفع السنوي المقدّم يعطيك شهرين مجانًا.",
        "month": "أوقية جديدة / شهر", "year": "{n} أوقية جديدة سنويًا عند الدفع المقدّم", "instead": "بدل {n}",
        "contact_t": "شاهد TIA على نشاطك", "contact_p": "تواصل معنا لعرض تجريبي واختيار الباقة المناسبة.",
        "logo_alt": "شعار TIA، المحاسب الذكي",
        "packs": [
            ("المشاريع الصغيرة", ["إدارة المبيعات والكاشير", "إدارة المخزون الأساسية", "إدارة المصروفات والإيرادات", "إصدار الفواتير", "التقارير المالية الأساسية", "إدارة المنتجات والأسعار", "إدارة المستخدمين والصلاحيات", "النسخ الاحتياطي", "دعم فرع واحد"]),
            ("المؤسسات الصغيرة والمتوسطة", ["جميع خدمات Starter", "نظام محاسبي متكامل", "إدارة المخزون المتقدمة", "إدارة الموظفين", "إدارة العملاء والموردين", "حساب الأرباح والخسائر", "هامش الربح لكل منتج", "متابعة المؤسسة من الهاتف", "تقارير مالية وإدارية متقدمة", "صلاحيات متقدمة", "العمل دون اتصال", "المزامنة بين الأجهزة", "تخصيص النظام حسب النشاط"]),
            ("الشركات الكبيرة ومتعددة الفروع", ["جميع خدمات Professional", "إدارة الفروع المتعددة", "لوحة تحكم مركزية", "إدارة الموارد البشرية المتقدمة", "المحاسبة متعددة الفروع", "مقارنة أداء الفروع", "إدارة المشتريات والموردين", "إدارة العمليات الداخلية", "تقارير مخصصة", "تخصيص الواجهات والصلاحيات", "التدريب", "أولوية الدعم الفني"]),
            ("المؤسسات الكبرى والمشاريع الخاصة", ["جميع خدمات Business", "تطوير نظام مخصص", "تخصيص العمليات الإدارية والمحاسبية", "التكامل مع الأنظمة الخارجية", "ذكاء اصطناعي مخصص", "لوحات تحكم للإدارة العليا", "أمن سيبراني حسب الطلب", "إمكانية الاستضافة الخاصة", "اتفاقية دعم وصيانة خاصة", "تطوير وظائف حسب الطلب", "إدارة المشروع بالتعاون مع Overline"]),
        ],
        "subs": [
            ["قائمة الطعام الرقمية QR", "ولاء العملاء", "تقييمات العملاء", "حجز الطاولات عن بعد", "تنبيهات واتساب", "التكاملات الأساسية"],
            ["جميع خدمات Connect", "مساعد ذكي صوتي ونصي", "توقع المبيعات والأرباح", "اكتشاف الفروقات المالية المشبوهة", "تحليل أداء الموظفين", "التنبؤ بأوقات الذروة", "تقارير شهرية تلقائية"],
            ["جميع خدمات Intelligence", "التسعير الذكي", "جدولة الموظفين الذكية", "نسخة للمحاسب الخارجي", "الربط المتقدم مع الموردين", "الربط مع تطبيقات التوصيل", "حدود استخدام أعلى للذكاء الاصطناعي"],
        ],
    },
}


def num(code, n):
    s = f"{n:,}"
    return s.replace(",", " ") if code == "fr" else s


def items(features):
    return "".join(f"<li>{f}</li>" for f in features)


def content(code):
    c = C[code]

    packs = []
    for (name, price, option), (audience, features) in zip(PACKS, c["packs"]):
        prefix = c["from"] if option is None else c["once"]
        extra = c["contract"] if option is None else c["option"].format(n=num(code, option))
        packs.append(f"""          <li class="plan">
            <h3><bdi dir="ltr">{name}</bdi></h3>
            <p class="plan-for">{audience}</p>
            <p class="plan-label">{prefix}</p>
            <p class="plan-price"><bdi dir="ltr">{num(code, price)}</bdi> <span>MRU</span></p>
            <p class="plan-old">{c["old"].format(n=num(code, price * 10))}</p>
            <ul class="plan-list">{items(features)}</ul>
            <p class="plan-extra">{extra}</p>
          </li>""")

    subs = []
    for (name, price), features in zip(SUBS, c["subs"]):
        subs.append(f"""          <li class="plan">
            <h3><bdi dir="ltr">{name}</bdi></h3>
            <p class="plan-price"><bdi dir="ltr">{num(code, price)}</bdi> <span>{c["month"]}</span></p>
            <p class="plan-old">{c["year"].format(n=num(code, price * 10))}, {c["instead"].format(n=num(code, price * 12))}</p>
            <ul class="plan-list">{items(features)}</ul>
          </li>""")

    return f"""  <main id="contenu">
    <section class="tia-hero" id="top">
      <div class="wrap tia-hero-in">
        <div>
          <h1>{c["h1"]}</h1>
          <p class="tia-lead">{c["lead"]}</p>
          <div class="actions">
            <a class="btn tia-btn" href="#contact">{c["demo"]}</a>
            <a class="btn btn-line" href="/tia-assets/TIA-catalogue.pdf" download type="application/pdf">{c["catalog"]}</a>
          </div>
        </div>
        <img class="tia-logo" src="/tia-assets/logo.png" alt="{c["logo_alt"]}" width="734" height="760">
      </div>
    </section>

    <section class="section tia-packs" id="formules">
      <div class="wrap">
        <h2 class="section-title">{c["packs_t"]}</h2>
        <p class="tia-intro">{c["packs_p"]}</p>
        <ul class="plans plans-4">
{chr(10).join(packs)}
        </ul>
      </div>
    </section>

    <section class="section tia-subs" id="abonnements">
      <div class="wrap">
        <h2 class="section-title">{c["subs_t"]}</h2>
        <p class="tia-intro">{c["subs_p"]}</p>
        <ul class="plans plans-3">
{chr(10).join(subs)}
        </ul>
      </div>
    </section>

    <section class="section tia-cta" id="questionnaire">
      <div class="wrap">
        <h2 class="section-title">{Q[code]["cta_t"]}</h2>
        <p class="tia-intro">{Q[code]["cta_p"]}</p>
        <div class="actions"><a class="btn tia-btn" href="{FORM_PATHS[code]}">{Q[code]["cta"]}</a></div>
      </div>
    </section>

"""


def control(f, i):
    """Un champ du questionnaire ; i = rang de la langue."""
    fid, label = f["id"], f["label"][i]
    number = f'<span class="q-num">{f["number"]}.</span> ' if f["number"] else ""
    star = ' <span class="q-star" aria-hidden="true">*</span>' if f["required"] else ""
    req = " required" if f["required"] else ""
    if f["kind"] in ("one", "many"):
        kind = "radio" if f["kind"] == "one" else "checkbox"
        choices = "".join(
            f'<label class="q-choice"><input type="{kind}" name="{fid}" value="{key}"><span>{text[i]}</span></label>'
            for key, text in f["options"]
        )
        return f'<fieldset class="q-field"><legend>{number}{label}</legend><div class="q-choices">{choices}</div></fieldset>'
    if f["kind"] == "area":
        box = f'<textarea id="q-{fid}" name="{fid}" rows="3" maxlength="2000"{req}></textarea>'
    else:
        auto = {"company": "organization", "name": "name", "role": "organization-title", "phone": "tel"}.get(fid, "off")
        extra = ' dir="ltr"' if f["kind"] == "tel" else ""
        box = f'<input id="q-{fid}" name="{fid}" type="{f["kind"]}" maxlength="200" autocomplete="{auto}"{extra}{req}>'
    return f'<div class="q-field"><label for="q-{fid}">{number}{label}{star}</label>{box}</div>'


def form_content(code):
    q = Q[code]
    i = LANGS.index(code)
    blocks = "\n".join(
        f'          <section class="q-block">\n            <h2>{title[i]}</h2>\n'
        + "\n".join("            " + control(f, i) for f in fields)
        + "\n          </section>"
        for title, fields in SECTIONS
    )
    return f"""  <main id="contenu">
    <section class="tia-hero q-hero" id="top">
      <div class="wrap q-wrap">
        <h1>{q["h1"]}</h1>
        <p class="tia-lead">{q["lead"]}</p>
      </div>
    </section>

    <div class="section q-section">
      <div class="wrap q-wrap">
        <form id="questionnaire" novalidate-off>
          <p class="q-hint">{q["required"]}</p>
{blocks}
          <div class="q-trap" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
          <p class="q-error" id="q-error" role="alert" hidden>{q["error"]}</p>
          <button class="btn tia-btn" id="q-send" type="submit">{q["send"]}</button>
        </form>
        <div class="q-done" id="q-done" tabindex="-1" hidden>
          <h2>{q["done_t"]}</h2>
          <p>{q["done_p"]}</p>
          <a class="btn tia-btn" href="{TIA_PATHS[code]}">{q["back"]}</a>
        </div>
      </div>
    </div>
  </main>

""".replace(" novalidate-off", "")


def render(code, form=False):
    c = C[code]
    paths = FORM_PATHS if form else TIA_PATHS
    template = build.TEMPLATE
    head = template[: template.index('  <main id="contenu">')]
    if form:
        tail = template[template.index('  <footer class="footer">') :].replace(
            '<script src="/main.js"></script>', '<script src="/main.js"></script>\n  <script src="/form.js"></script>'
        )
        head = head.replace('href="#contact"', f'href="{TIA_PATHS[code]}#contact"')
    else:
        tail = template[template.index('    <section class="section contact" id="contact">') :]
    for anchor in ("poles", "produits", "realisations", "approche", "apropos"):
        head = head.replace(f'href="#{anchor}"', f'href="@@path@@#{anchor}"')
    head = head.replace(
        '<link rel="stylesheet" href="/styles.css">',
        '<link rel="stylesheet" href="/styles.css">\n  <link rel="stylesheet" href="/tia.css">',
    ).replace("<body>", '<body class="tia-page">')

    alts = [f'  <link rel="alternate" hreflang="{o}" href="{build.SITE}{paths[o]}">' for o in build.T]
    alts.append(f'  <link rel="alternate" hreflang="x-default" href="{build.SITE}{paths["fr"]}">')
    langs = "\n".join(
        '          <a href="{p}" hreflang="{o}" lang="{o}"{cur}>{n}</a>'.format(
            p=paths[o], o=o, n=build.LANG_NAMES[o], cur=' aria-current="true"' if o == code else ""
        )
        for o in build.T
    )
    values = dict(build.T[code])
    values.update(
        code=code, url=build.SITE + paths[code], path=build.PATHS[code],
        title=Q[code]["title"] if form else c["title"], desc=Q[code]["lead"] if form else c["desc"],
        og_title=Q[code]["title"] if form else c["title"], og_desc=Q[code]["lead"] if form else c["desc"],
        contact_title=c["contact_t"], contact_p=c["contact_p"],
        alternates="\n".join(alts), langs=langs, sprite=build.SPRITE,
        og_alt="\n".join(
            f'  <meta property="og:locale:alternate" content="{build.T[o]["locale"]}">' for o in build.T if o != code
        ),
    )
    out = head + (form_content(code) if form else content(code)) + tail
    for k, v in values.items():
        out = out.replace(f"@@{k}@@", v)
    assert "@@" not in out, "placeholder non remplacé"
    return out


def main(root):
    for code in build.T:
        for paths, form in ((TIA_PATHS, False), (FORM_PATHS, True)):
            folder = os.path.join(root, *paths[code].strip("/").split("/"))
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "index.html"), "w", encoding="utf-8", newline="\n") as f:
                f.write(render(code, form))
