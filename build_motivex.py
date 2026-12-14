"""Génère la page produit MotiveX (/motivex/, /en/motivex/, /ar/motivex/).

Appelé par build.py. L'en-tête, le contact et le pied de page viennent du gabarit du site ;
le contenu décrit l'application Android MotiveX (tableau de bord OBD2).
"""
import os

import build

MX_PATHS = {c: p + "motivex/" for c, p in build.PATHS.items()}

# (icône du sprite, titre, texte) : six fonctions, dans l'ordre d'affichage.
C = {
    "fr": {
        "title": "MotiveX, le tableau de bord intelligent de votre voiture | Overline",
        "desc": "MotiveX : application Android qui affiche en direct les données de la voiture, lit les codes défaut et rédige un rapport de diagnostic par intelligence artificielle.",
        "tag": "Intelligent Automotive Technology",
        "h1": "Votre voiture, en direct sur votre téléphone.",
        "lead": "MotiveX transforme un simple adaptateur Bluetooth en tableau de bord numérique : jauges en temps réel, codes défaut expliqués et rapport de diagnostic rédigé par l'intelligence artificielle.",
        "demo": "Demander une démonstration", "more": "Voir les fonctions",
        "logo_alt": "Logo MotiveX",
        "feat_t": "Tout ce qu'il faut pour comprendre votre voiture",
        "feat_p": "Une application Android en français et en arabe, pensée pour être lue d'un coup d'œil.",
        "feats": [
            ("i-engine", "Jauges en direct", "Vitesse, régime, charge moteur, papillon, température du liquide et tension de la batterie, sur des cadrans clairs et animés."),
            ("i-car", "Trajets enregistrés", "Distance, durée, vitesses moyenne et maximale, régime max, consommation estimée, accélérations et freinages brusques, avec la courbe de vitesse."),
            ("i-shield", "Codes défaut", "État du voyant moteur et lecture des codes. Après réparation, effacement des codes avec une confirmation avant de continuer."),
            ("i-ai", "Rapport par l'IA", "L'intelligence artificielle explique le code, les causes probables et ce qu'il faut vérifier en premier. Le rapport se partage en PDF."),
            ("i-target", "Identité du véhicule", "Marque, modèle, numéro de châssis (VIN) et protocole de communication, pour que le diagnostic parte des bonnes informations."),
            ("i-chat", "Français et arabe", "L'application suit la langue du téléphone, et la langue se change à tout moment, sans quitter l'écran."),
        ],
        "soon": "Bientôt : les garages et stations à proximité, avec le GPS du téléphone.",
        "how_t": "Prête en trois gestes",
        "steps": [
            ("Branchez", "Enfichez un adaptateur Bluetooth ELM327 sur la prise OBD2 de la voiture, contact mis."),
            ("Connectez", "Ouvrez MotiveX et appuyez sur Connecter. Le mode Simulation permet d'essayer sans voiture."),
            ("Diagnostiquez", "Suivez les jauges, enregistrez un trajet, lisez les codes et demandez le rapport."),
        ],
        "why_t": "Pensée pour les voitures de tous les jours",
        "why": [
            ("Toutes les marques", "Compatible avec les voitures OBD2 : environ 2001 en essence, 2004 en diesel."),
            ("Un matériel qui ne coûte presque rien", "Un adaptateur ELM327 du commerce suffit, sans boîtier propriétaire."),
            ("Un rapport que le client comprend", "Le mécanicien explique la panne, le particulier sait quoi demander."),
        ],
        "contact_t": "Voyez MotiveX sur votre voiture", "contact_p": "Contactez-nous pour une démonstration, pour équiper un garage ou une flotte.",
    },
    "en": {
        "title": "MotiveX, the smart dashboard for your car | Overline",
        "desc": "MotiveX: an Android app that shows live car data, reads fault codes and writes an artificial intelligence diagnostic report.",
        "tag": "Intelligent Automotive Technology",
        "h1": "Your car, live on your phone.",
        "lead": "MotiveX turns a simple Bluetooth adapter into a digital dashboard: live gauges, fault codes explained, and a diagnostic report written by artificial intelligence.",
        "demo": "Request a demo", "more": "See the features",
        "logo_alt": "MotiveX logo",
        "feat_t": "Everything you need to understand your car",
        "feat_p": "An Android app in French and Arabic, designed to be read at a glance.",
        "feats": [
            ("i-engine", "Live gauges", "Speed, engine speed, engine load, throttle, coolant temperature and battery voltage, on clear animated dials."),
            ("i-car", "Recorded trips", "Distance, duration, average and top speed, peak engine speed, estimated consumption, harsh acceleration and braking, with the speed curve."),
            ("i-shield", "Fault codes", "Check-engine light status and code reading. After a repair, clear the codes, with a confirmation before it goes ahead."),
            ("i-ai", "AI report", "Artificial intelligence explains the code, the likely causes and what to check first. The report can be shared as a PDF."),
            ("i-target", "Vehicle identity", "Make, model, vehicle identification number (VIN) and communication protocol, so the diagnosis starts from the right facts."),
            ("i-chat", "French and Arabic", "The app follows the phone's language, and you can switch at any time without leaving the screen."),
        ],
        "soon": "Coming soon: nearby garages and fuel stations, using the phone's GPS.",
        "how_t": "Ready in three steps",
        "steps": [
            ("Plug in", "Fit a Bluetooth ELM327 adapter into the car's OBD2 socket, ignition on."),
            ("Connect", "Open MotiveX and tap Connect. Simulation mode lets you try it without a car."),
            ("Diagnose", "Watch the gauges, record a trip, read the codes and ask for the report."),
        ],
        "why_t": "Built for everyday cars",
        "why": [
            ("Every make", "Works with OBD2 cars: roughly 2001 and later for petrol, 2004 and later for diesel."),
            ("Hardware that costs almost nothing", "Any off-the-shelf ELM327 adapter will do, with no proprietary box."),
            ("A report the customer understands", "The mechanic can explain the fault, and car owners know what to ask for."),
        ],
        "contact_t": "See MotiveX on your own car", "contact_p": "Contact us for a demo, or to equip a garage or a fleet.",
    },
    "ar": {
        "title": "MotiveX، لوحة القيادة الذكية لسيارتك | Overline",
        "desc": "MotiveX: تطبيق أندرويد يعرض بيانات السيارة مباشرة، ويقرأ رموز الأعطال، ويكتب تقرير تشخيص بالذكاء الاصطناعي.",
        "tag": "Intelligent Automotive Technology",
        "h1": "سيارتك مباشرة على هاتفك.",
        "lead": "يحوّل MotiveX محوّل بلوتوث بسيطًا إلى لوحة قيادة رقمية: عدّادات مباشرة، وشرح لرموز الأعطال، وتقرير تشخيص يكتبه الذكاء الاصطناعي.",
        "demo": "اطلب عرضًا تجريبيًا", "more": "اكتشف المزايا",
        "logo_alt": "شعار MotiveX",
        "feat_t": "كل ما تحتاجه لتفهم سيارتك",
        "feat_p": "تطبيق أندرويد بالعربية والفرنسية، مصمَّم ليُقرأ بنظرة واحدة.",
        "feats": [
            ("i-engine", "عدّادات مباشرة", "السرعة ودوران المحرك وحمل المحرك والخانق ودرجة حرارة السائل وجهد البطارية، على عدّادات واضحة ومتحركة."),
            ("i-car", "تسجيل الرحلات", "المسافة والمدة ومتوسط السرعة وأقصاها وأقصى دوران والاستهلاك التقديري والتسارع والكبح المفاجئان، مع منحنى السرعة."),
            ("i-shield", "رموز الأعطال", "حالة ضوء المحرك وقراءة الرموز. بعد الإصلاح يمكن مسح الرموز مع طلب تأكيد قبل المتابعة."),
            ("i-ai", "تقرير بالذكاء الاصطناعي", "يشرح الذكاء الاصطناعي الرمز والأسباب المحتملة وما يجب فحصه أولًا. ويمكن مشاركة التقرير بصيغة PDF."),
            ("i-target", "هوية السيارة", "العلامة والطراز ورقم الهيكل (VIN) وبروتوكول الاتصال، ليبدأ التشخيص من معلومات صحيحة."),
            ("i-chat", "العربية والفرنسية", "يتبع التطبيق لغة الهاتف، ويمكن تغيير اللغة في أي وقت دون مغادرة الشاشة."),
        ],
        "soon": "قريبًا: الورشات ومحطات الوقود القريبة منك، عبر نظام تحديد المواقع في الهاتف.",
        "how_t": "جاهز في ثلاث خطوات",
        "steps": [
            ("وصّل", "ركّب محوّل بلوتوث ELM327 في مقبس OBD2 بالسيارة والمحرك في وضع التشغيل."),
            ("اتصل", "افتح MotiveX واضغط «اتصال». وضع المحاكاة يتيح التجربة دون سيارة."),
            ("شخّص", "تابع العدّادات، وسجّل رحلة، واقرأ الرموز، واطلب التقرير."),
        ],
        "why_t": "مصمَّم لسيارات الاستعمال اليومي",
        "why": [
            ("جميع العلامات", "يعمل مع سيارات OBD2: من نحو 2001 للبنزين ومن 2004 للديزل."),
            ("عتاد شبه مجاني", "يكفي أي محوّل ELM327 من السوق، دون علبة خاصة."),
            ("تقرير يفهمه الزبون", "يشرح الميكانيكي العطل، ويعرف صاحب السيارة ما يطلبه."),
        ],
        "contact_t": "شاهد MotiveX على سيارتك", "contact_p": "تواصل معنا لعرض تجريبي أو لتجهيز ورشة أو أسطول سيارات.",
    },
}


def icon(name):
    return f'<span class="ico" aria-hidden="true"><svg><use href="#{name}"/></svg></span>'


def content(code):
    c = C[code]
    feats = "\n".join(
        f'          <li class="mx-card">{icon(i)}<h3>{t}</h3><p>{p}</p></li>' for i, t, p in c["feats"]
    )
    steps = "\n".join(
        f'          <li class="mx-step"><span class="mx-n" aria-hidden="true">{n}</span><h3>{t}</h3><p>{p}</p></li>'
        for n, (t, p) in enumerate(c["steps"], 1)
    )
    why = "\n".join(f'          <li><h3>{t}</h3><p>{p}</p></li>' for t, p in c["why"])
    return f"""  <main id="contenu">
    <section class="mx-hero" id="top">
      <div class="wrap mx-hero-in">
        <div>
          <p class="mx-tag" dir="ltr">{c["tag"]}</p>
          <h1>{c["h1"]}</h1>
          <p class="mx-lead">{c["lead"]}</p>
          <div class="actions">
            <a class="btn mx-btn" href="#contact">{c["demo"]}</a>
            <a class="btn btn-line" href="#fonctions">{c["more"]}</a>
          </div>
        </div>
        <img class="mx-logo" src="/motivex-assets/logo.png" alt="{c["logo_alt"]}" width="900" height="502">
      </div>
    </section>

    <section class="section mx-feats" id="fonctions">
      <div class="wrap">
        <h2 class="section-title">{c["feat_t"]}</h2>
        <p class="mx-intro">{c["feat_p"]}</p>
        <ul class="mx-grid">
{feats}
        </ul>
        <p class="mx-soon">{c["soon"]}</p>
      </div>
    </section>

    <section class="section mx-how" id="usage">
      <div class="wrap">
        <h2 class="section-title">{c["how_t"]}</h2>
        <ol class="mx-steps">
{steps}
        </ol>
      </div>
    </section>

    <section class="section mx-why">
      <div class="wrap">
        <h2 class="section-title">{c["why_t"]}</h2>
        <ul class="mx-why-list">
{why}
        </ul>
      </div>
    </section>

"""


def render(code):
    c = C[code]
    template = build.TEMPLATE
    head = template[: template.index('  <main id="contenu">')]
    tail = template[template.index('    <section class="section contact" id="contact">') :]
    for anchor in ("poles", "produits", "realisations", "approche", "apropos"):
        head = head.replace(f'href="#{anchor}"', f'href="@@path@@#{anchor}"')
    head = head.replace(
        '<link rel="stylesheet" href="/styles.css">',
        '<link rel="stylesheet" href="/styles.css">\n  <link rel="stylesheet" href="/motivex.css">',
    ).replace("<body>", '<body class="mx-page">')
    # Police de la charte MotiveX (Exo 2) pour les titres latins
    head = head.replace("&display=swap", "&family=Exo+2:wght@600;700;800&display=swap", 1)

    alts = [f'  <link rel="alternate" hreflang="{o}" href="{build.SITE}{MX_PATHS[o]}">' for o in build.T]
    alts.append(f'  <link rel="alternate" hreflang="x-default" href="{build.SITE}{MX_PATHS["fr"]}">')
    langs = "\n".join(
        '          <a href="{p}" hreflang="{o}" lang="{o}"{cur}>{n}</a>'.format(
            p=MX_PATHS[o], o=o, n=build.LANG_NAMES[o], cur=' aria-current="true"' if o == code else ""
        )
        for o in build.T
    )
    values = dict(build.T[code])
    values.update(
        code=code, url=build.SITE + MX_PATHS[code], path=build.PATHS[code],
        title=c["title"], desc=c["desc"], og_title=c["title"], og_desc=c["desc"],
        contact_title=c["contact_t"], contact_p=c["contact_p"],
        alternates="\n".join(alts), langs=langs, sprite=build.SPRITE,
        og_alt="\n".join(
            f'  <meta property="og:locale:alternate" content="{build.T[o]["locale"]}">' for o in build.T if o != code
        ),
    )
    out = head + content(code) + tail
    for k, v in values.items():
        out = out.replace(f"@@{k}@@", v)
    assert "@@" not in out, "placeholder non remplacé"
    return out


def main(root):
    for code in build.T:
        folder = os.path.join(root, *MX_PATHS[code].strip("/").split("/"))
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render(code))
