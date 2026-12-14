"""Génère les trois versions du site (fr, en, ar) à partir d'un seul gabarit.

Usage : python build.py
Sortie : index.html (fr), en/index.html, ar/index.html, sitemap.xml
"""
import os

SITE = "https://overline.site"
PATHS = {"fr": "/", "en": "/en/", "ar": "/ar/"}

T = {
    "fr": {
        "dir": "ltr", "locale": "fr_FR",
        "title": "Overline — Solutions et services numériques et informatiques",
        "desc": "Overline, un groupe d'experts mauritaniens : développement d'applications, intelligence artificielle, cybersécurité, réseaux et fibre optique.",
        "og_title": "Overline — Solutions et services IT",
        "og_desc": "Un groupe d'experts, fils de la Mauritanie : logiciel, intelligence artificielle, cybersécurité, réseaux et systèmes.",
        "skip": "Aller au contenu", "menu": "Menu", "lang_label": "Langue",
        "brand_label": "Overline, accueil", "nav_label": "Navigation principale",
        "nav_poles": "Pôles", "nav_approche": "Approche", "nav_about": "À propos", "nav_contact": "Nous contacter",
        "h1_over": "Le numérique", "h1_rest": " des entreprises et des institutions, de l'application au câble.",
        "lead": "Nous développons vos applications, intégrons l'intelligence artificielle, protégeons vos données et installons vos réseaux.",
        "btn_contact": "Nous contacter", "btn_poles": "Voir nos pôles",
        "art_aria": "Schéma : Overline au centre de quatre métiers, développement logiciel, intelligence artificielle, cybersécurité, réseaux et systèmes.",
        "n_soft": "Logiciel", "n_ai1": "Intelligence", "n_ai2": "artificielle", "n_sec": "Cybersécurité", "n_net": "Réseaux",
        "poles_title": "Quatre métiers, une seule équipe",
        "p1_t": "Développement logiciel", "p1_d": "Conception et développement d'applications mobiles et web, de sites internet et de plateformes numériques.",
        "p2_t": "Intelligence artificielle", "p2_d": "Intégration de solutions d'IA dans les systèmes des entreprises et des institutions, pour améliorer leurs performances et automatiser leurs tâches.",
        "p3_t": "Cybersécurité", "p3_d": "Protection des données et des systèmes d'information, et sécurisation de l'infrastructure numérique de nos clients.",
        "p4_t": "Réseaux et systèmes", "p4_d": "Installation et administration des réseaux et systèmes informatiques, déploiement et raccordement des réseaux de fibre optique.",
        "app_title": "Pourquoi tout confier à un seul partenaire",
        "a1_t": "De l'application au câble", "a1_d": "Le logiciel, l'IA, la sécurité et le réseau sont conçus ensemble, par la même équipe, pour qu'ils fonctionnent ensemble.",
        "a2_t": "Sécurité dès la conception", "a2_d": "La protection des données n'est pas ajoutée à la fin : elle fait partie de chaque système que nous livrons.",
        "a3_t": "Un interlocuteur unique", "a3_d": "Un seul contact pour vos projets, de l'étude au déploiement et à l'administration au quotidien.",
        "about_title": "À propos",
        "about_lead": "Overline est un groupe d'experts, fils de la Mauritanie.",
        "about_p": "Société anonyme spécialisée dans la fourniture de solutions et de services numériques et informatiques, nous accompagnons les entreprises et les institutions, du développement de leurs outils jusqu'à la sécurité et à la connectivité de leur infrastructure.",
        "fiber_aria": "Coupe d'un câble à fibre optique",
        "contact_title": "Parlons de votre projet", "contact_p": "Décrivez-nous votre besoin, nous vous répondons rapidement.",
        "btn_mail": "Écrire un email", "btn_wa": "Écrire sur WhatsApp",
        "c_mail": "Email", "c_phone": "Téléphone", "c_wa": "WhatsApp", "c_loc": "Localisation",
        "foot": "Tous droits réservés.", "top": "Haut de page",
        "nav_products": "Produits", "pr_title": "Nos produits",
        "pr_intro": "Les logiciels que nous proposons.",
        "nav_work": "Réalisations", "wk_title": "Nos réalisations",
        "wk_intro": "Des applications que nous avons déjà conçues pour des métiers concrets.",
        "mx_more": "Découvrir MotiveX →", "mx_k": "Application Android", "mx_d": "Le tableau de bord intelligent de la voiture : jauges en direct, trajets, codes défaut et rapport de diagnostic par l'IA.",
        "tia_more": "Découvrir TIA →", "tia_k": "The Intelligent Accountant", "tia_d": "Application de comptabilité multi-entreprises, multi-activités, multi-utilisateurs et multi-devises.",
        "da_n": "Diagnostic Auto", "da_k": "Application Windows", "da_d": "Affiche en direct les données de la voiture et les voyants moteur (check engine). La version Pro efface les codes défaut et les analyse avec l'IA.",
        "mw_k": "Transport", "mw_d": "Application de transport avec chauffeur à Nouakchott : le client réserve sa course et voit le prix avant de commander.",
        "so_k": "Restaurants et cafés", "so_d": "Prise et suivi des commandes : menu intelligent, QR code et échanges en temps réel entre le serveur et le client.",
        "le_k": "Distribution de lait frais", "le_d": "Application mobile pour gérer la distribution du lait frais.",
        "ic_k": "Imprimeries", "ic_d": "Application pour tenir la comptabilité des imprimeries.",
        "bn_k": "Entreprises de nettoyage", "bn_d": "Application pour gérer une entreprise de nettoyage.",
        "br_title": "Téléchargez notre brochure",
        "br_p": "Nos métiers, nos produits, nos réalisations et nos coordonnées, en trois pages.",
        "br_btn": "Télécharger la brochure (PDF)", "br_alt": "Aussi disponible en :",
        "font": "",
    },
    "en": {
        "dir": "ltr", "locale": "en_US",
        "title": "Overline — Digital and IT solutions and services",
        "desc": "Overline, a group of Mauritanian experts: application development, artificial intelligence, cybersecurity, networks and fibre optics.",
        "og_title": "Overline — IT solutions and services",
        "og_desc": "A group of experts, sons of Mauritania: software, artificial intelligence, cybersecurity, networks and systems.",
        "skip": "Skip to content", "menu": "Menu", "lang_label": "Language",
        "brand_label": "Overline, home", "nav_label": "Main navigation",
        "nav_poles": "Services", "nav_approche": "Approach", "nav_about": "About", "nav_contact": "Contact us",
        "h1_over": "Digital technology", "h1_rest": " for businesses and institutions, from application to cable.",
        "lead": "We build your applications, integrate artificial intelligence, protect your data and install your networks.",
        "btn_contact": "Contact us", "btn_poles": "See our services",
        "art_aria": "Diagram: Overline at the centre of four disciplines: software development, artificial intelligence, cybersecurity, networks and systems.",
        "n_soft": "Software", "n_ai1": "Artificial", "n_ai2": "intelligence", "n_sec": "Cybersecurity", "n_net": "Networks",
        "poles_title": "Four disciplines, one team",
        "p1_t": "Software development", "p1_d": "Design and development of mobile and web applications, websites and digital platforms.",
        "p2_t": "Artificial intelligence", "p2_d": "Integration of AI solutions into the systems of businesses and institutions, to improve their performance and automate their tasks.",
        "p3_t": "Cybersecurity", "p3_d": "Protection of data and information systems, and securing our clients' digital infrastructure.",
        "p4_t": "Networks and systems", "p4_d": "Installation and administration of computer networks and systems, deployment and connection of fibre optic networks.",
        "app_title": "Why entrust everything to a single partner",
        "a1_t": "From application to cable", "a1_d": "Software, AI, security and networks are designed together, by the same team, so that they work together.",
        "a2_t": "Security by design", "a2_d": "Data protection is not added at the end: it is part of every system we deliver.",
        "a3_t": "A single point of contact", "a3_d": "One contact for your projects, from the study to deployment and day-to-day administration.",
        "about_title": "About",
        "about_lead": "Overline is a group of experts, sons of Mauritania.",
        "about_p": "A public limited company (SA) specialised in providing digital and IT solutions and services, we support businesses and institutions, from developing their tools to securing and connecting their infrastructure.",
        "fiber_aria": "Cross-section of a fibre optic cable",
        "contact_title": "Let's talk about your project", "contact_p": "Tell us what you need, we will reply quickly.",
        "btn_mail": "Send an email", "btn_wa": "Message on WhatsApp",
        "c_mail": "Email", "c_phone": "Phone", "c_wa": "WhatsApp", "c_loc": "Location",
        "foot": "All rights reserved.", "top": "Back to top",
        "nav_products": "Products", "pr_title": "Our products",
        "pr_intro": "The software we offer.",
        "nav_work": "Work", "wk_title": "Previous work",
        "wk_intro": "Applications we have already built for real trades.",
        "mx_more": "Discover MotiveX →", "mx_k": "Android app", "mx_d": "The smart car dashboard: live gauges, trips, fault codes and an AI diagnostic report.",
        "tia_more": "Discover TIA →", "tia_k": "The Intelligent Accountant", "tia_d": "Multi-company, multi-activity, multi-user and multi-currency accounting application.",
        "da_n": "Car Diagnostics", "da_k": "Windows application", "da_d": "Shows the car's live data and check engine warnings. The Pro version clears fault codes and analyses them with AI.",
        "mw_k": "Transport", "mw_d": "Ride-hailing application in Nouakchott: customers book their ride and see the price before ordering.",
        "so_k": "Restaurants and cafés", "so_d": "Order taking and tracking: smart menu, QR code and real-time interaction between waiter and customer.",
        "le_k": "Fresh milk distribution", "le_d": "Mobile application for managing the distribution of fresh milk.",
        "ic_k": "Printing businesses", "ic_d": "Application for keeping the accounts of printing businesses.",
        "bn_k": "Cleaning companies", "bn_d": "Application for managing a cleaning company.",
        "br_title": "Download our brochure",
        "br_p": "Our services, our products, our previous work and our contact details, in three pages.",
        "br_btn": "Download the brochure (PDF)", "br_alt": "Also available in:",
        "font": "",
    },
    "ar": {
        "dir": "rtl", "locale": "ar_AR",
        "title": "Overline — حلول وخدمات رقمية ومعلوماتية",
        "desc": "Overline مجموعة من الخبراء الموريتانيين: تطوير التطبيقات، الذكاء الاصطناعي، الأمن السيبراني، الشبكات والألياف الضوئية.",
        "og_title": "Overline — حلول وخدمات معلوماتية",
        "og_desc": "مجموعة من الخبراء، أبناء موريتانيا: البرمجيات، الذكاء الاصطناعي، الأمن السيبراني، الشبكات والأنظمة.",
        "skip": "انتقل إلى المحتوى", "menu": "القائمة", "lang_label": "اللغة",
        "brand_label": "Overline، الصفحة الرئيسية", "nav_label": "التنقل الرئيسي",
        "nav_poles": "تخصصاتنا", "nav_approche": "منهجنا", "nav_about": "من نحن", "nav_contact": "اتصل بنا",
        "h1_over": "التكنولوجيا الرقمية", "h1_rest": " للشركات والمؤسسات، من التطبيق إلى الكابل.",
        "lead": "نطوّر تطبيقاتكم، وندمج الذكاء الاصطناعي، ونحمي بياناتكم، ونركّب شبكاتكم.",
        "btn_contact": "اتصل بنا", "btn_poles": "اكتشف تخصصاتنا",
        "art_aria": "مخطط: Overline في قلب أربعة تخصصات: تطوير البرمجيات، الذكاء الاصطناعي، الأمن السيبراني، الشبكات والأنظمة.",
        "n_soft": "البرمجيات", "n_ai1": "الذكاء", "n_ai2": "الاصطناعي", "n_sec": "الأمن السيبراني", "n_net": "الشبكات",
        "poles_title": "أربعة تخصصات، فريق واحد",
        "p1_t": "تطوير البرمجيات", "p1_d": "تصميم وتطوير تطبيقات الهاتف والويب، والمواقع الإلكترونية والمنصات الرقمية.",
        "p2_t": "الذكاء الاصطناعي", "p2_d": "دمج حلول الذكاء الاصطناعي في أنظمة الشركات والمؤسسات لتحسين أدائها وأتمتة مهامها.",
        "p3_t": "الأمن السيبراني", "p3_d": "حماية البيانات وأنظمة المعلومات، وتأمين البنية التحتية الرقمية لعملائنا.",
        "p4_t": "الشبكات والأنظمة", "p4_d": "تركيب وإدارة الشبكات والأنظمة المعلوماتية، ونشر وربط شبكات الألياف الضوئية.",
        "app_title": "لماذا تُسند كل شيء إلى شريك واحد",
        "a1_t": "من التطبيق إلى الكابل", "a1_d": "البرمجيات والذكاء الاصطناعي والأمن والشبكات تُصمَّم معًا، على يد الفريق نفسه، لتعمل معًا.",
        "a2_t": "الأمن منذ التصميم", "a2_d": "حماية البيانات لا تُضاف في النهاية، بل هي جزء من كل نظام نسلّمه.",
        "a3_t": "محاور واحد", "a3_d": "جهة اتصال واحدة لمشاريعكم، من الدراسة إلى النشر والإدارة اليومية.",
        "about_title": "من نحن",
        "about_lead": "Overline مجموعة من الخبراء، أبناء موريتانيا.",
        "about_p": "شركة مساهمة متخصصة في تقديم حلول وخدمات رقمية ومعلوماتية، نرافق الشركات والمؤسسات من تطوير أدواتها إلى تأمين بنيتها التحتية وربطها.",
        "fiber_aria": "مقطع عرضي لكابل ألياف ضوئية",
        "contact_title": "لنتحدث عن مشروعكم", "contact_p": "صِفوا لنا حاجتكم، وسنردّ عليكم بسرعة.",
        "btn_mail": "راسلونا عبر البريد", "btn_wa": "راسلونا عبر واتساب",
        "c_mail": "البريد الإلكتروني", "c_phone": "الهاتف", "c_wa": "واتساب", "c_loc": "الموقع",
        "foot": "جميع الحقوق محفوظة.", "top": "أعلى الصفحة",
        "nav_products": "منتجاتنا", "pr_title": "منتجاتنا",
        "pr_intro": "البرمجيات التي نقدمها.",
        "nav_work": "أعمالنا", "wk_title": "أعمال سابقة",
        "wk_intro": "تطبيقات سبق أن أنجزناها لمهن واحتياجات ملموسة.",
        "mx_more": "اكتشف MotiveX ←", "mx_k": "تطبيق أندرويد", "mx_d": "لوحة القيادة الذكية للسيارة: عدّادات مباشرة، ورحلات، ورموز أعطال، وتقرير تشخيص بالذكاء الاصطناعي.",
        "tia_more": "اكتشف TIA ←", "tia_k": "The Intelligent Accountant", "tia_d": "تطبيق محاسبة متعدد الشركات والأنشطة والمستخدمين والعملات.",
        "da_n": "تشخيص السيارات", "da_k": "تطبيق ويندوز", "da_d": "يعرض بيانات السيارة مباشرة وأضواء تحذير المحرك (Check Engine). وتتيح النسخة الاحترافية مسح رموز الأعطال وتحليلها بالذكاء الاصطناعي.",
        "mw_k": "النقل", "mw_d": "تطبيق لنقل الركاب مع سائق في نواكشوط: يحجز الزبون رحلته ويرى السعر قبل الطلب.",
        "so_k": "المطاعم والمقاهي", "so_d": "تسجيل الطلبات ومتابعتها: قائمة طعام ذكية، ورمز QR، وتواصل فوري بين النادل والزبون.",
        "le_k": "توزيع الحليب الطازج", "le_d": "تطبيق للهاتف المحمول لإدارة توزيع الحليب الطازج.",
        "ic_k": "المطابع", "ic_d": "تطبيق لمسك محاسبة المطابع.",
        "bn_k": "شركات التنظيف", "bn_d": "تطبيق لإدارة شركة تنظيف.",
        "br_title": "حمّل كتيّبنا",
        "br_p": "تخصصاتنا ومنتجاتنا وأعمالنا السابقة وبيانات الاتصال بنا، في ثلاث صفحات.",
        "br_btn": "تحميل الكتيّب (PDF)", "br_alt": "متوفر أيضًا بـ:",
        "font": "&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700",
    },
}

LANG_NAMES = {"fr": "FR", "en": "EN", "ar": "عربي"}
LANG_FULL = {"fr": "Français", "en": "English", "ar": "العربية"}

SPRITE = """  <svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
    <defs>
      <symbol id="i-code" viewBox="0 0 24 24"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/><line x1="14" y1="4" x2="10" y2="20"/></symbol>
      <symbol id="i-ai" viewBox="0 0 24 24"><rect x="5" y="5" width="14" height="14" rx="3"/><circle cx="12" cy="12" r="2.2"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/></symbol>
      <symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><polyline points="9 12 11 14 15 10"/></symbol>
      <symbol id="i-network" viewBox="0 0 24 24"><circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="19" r="2.2"/><circle cx="19" cy="19" r="2.2"/><path d="M12 7.2V12m0 0l-5.7 5.2M12 12l5.7 5.2"/></symbol>
      <symbol id="i-layers" viewBox="0 0 24 24"><path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/></symbol>
      <symbol id="i-target" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/></symbol>
      <symbol id="i-mail" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><polyline points="3 7 12 13 21 7"/></symbol>
      <symbol id="i-phone" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/></symbol>
      <symbol id="i-download" viewBox="0 0 24 24"><path d="M12 3v12m0 0l-4-4m4 4l4-4M4 17v3h16v-3"/></symbol>
      <symbol id="i-car" viewBox="0 0 24 24"><path d="M3 13l2-5.5A2 2 0 016.900 6h10.2a2 2 0 011.9 1.500L21 13v5h-3v-2H6v2H3z"/><path d="M3 13h18"/></symbol>
      <symbol id="i-qr" viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM21 14v.01M14 21h.01M18 21h3v-3"/></symbol>
      <symbol id="i-milk" viewBox="0 0 24 24"><path d="M9 2h6v3l2 4v11a2 2 0 01-2 2H9a2 2 0 01-2-2V9l2-4z"/><path d="M9 5h6M7 13h10"/></symbol>
      <symbol id="i-printer" viewBox="0 0 24 24"><path d="M7 8V3h10v5"/><path d="M7 17H4v-7a2 2 0 012-2h12a2 2 0 012 2v7h-3"/><path d="M7 14h10v7H7z"/></symbol>
      <symbol id="i-sparkle" viewBox="0 0 24 24"><path d="M10 3l1.8 5.2L17 10l-5.2 1.8L10 17l-1.8-5.2L3 10l5.2-1.8z"/><path d="M18 15l.8 2.2L21 18l-2.2.8L18 21l-.8-2.2L15 18l2.2-.8z"/></symbol>
      <symbol id="i-calc" viewBox="0 0 24 24"><rect x="5" y="2" width="14" height="20" rx="2"/><path d="M8 6h8v4H8zM8 14h.01M12 14h.01M16 14h.01M8 18h.01M12 18h.01M16 18h.01"/></symbol>
      <symbol id="i-engine" viewBox="0 0 24 24"><path d="M8 5h6M11 5v3M6 8h9l3 3h1v-1h2v8h-2v-1h-1l-2 2H9l-3-3H4v-3H2m2-2v6m2-8v10"/></symbol>
      <symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s7-6 7-11a7 7 0 10-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></symbol>
      <symbol id="i-chat" viewBox="0 0 24 24"><path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 10c0 3 2 5 5 5l1-1.5-2-1-1 .5c-.8-.4-1.4-1-1.8-1.8l.5-1-1-2z"/></symbol>
    </defs>
  </svg>"""

TEMPLATE = """<!DOCTYPE html>
<html lang="@@code@@" dir="@@dir@@">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>@@title@@</title>
  <meta name="description" content="@@desc@@">
  <link rel="canonical" href="@@url@@">
@@alternates@@
  <meta property="og:title" content="@@og_title@@">
  <meta property="og:description" content="@@og_desc@@">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="@@locale@@">
@@og_alt@@
  <meta property="og:site_name" content="Overline">
  <meta property="og:url" content="@@url@@">
  <meta property="og:image" content="https://overline.site/preview.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Overline">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#0A1F2E">
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" href="/logo/icon-96.png" type="image/png" sizes="96x96">
  <link rel="icon" href="/logo/icon-512.png" type="image/png" sizes="512x512">
  <link rel="apple-touch-icon" href="/logo/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=Instrument+Sans:wght@400;500;600@@font@@&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css">
  <script type="application/ld+json">
  {"@context":"https://schema.org","@type":"Organization","name":"Overline","url":"https://overline.site/","logo":"https://overline.site/logo/icon-512.png","description":"@@desc@@","email":"overline.ofice@gmail.com","telephone":"+22222646424"}
  </script>
</head>
<body>
  <!-- Icônes (sprite) -->
@@sprite@@

  <a class="skip" href="#contenu">@@skip@@</a>

  <header class="header" id="header">
    <div class="wrap header-in">
      <a class="brand" href="@@path@@" aria-label="@@brand_label@@"><img class="brand-icon" src="/logo/mark.png" alt="" width="402" height="332"><img class="brand-name" src="/logo/wordmark.png" alt="" width="900" height="183"></a>
      <button class="menu-btn" id="menu-btn" aria-expanded="false" aria-controls="nav">@@menu@@</button>
      <nav class="nav" id="nav" aria-label="@@nav_label@@">
        <a href="#poles">@@nav_poles@@</a>
        <a href="#produits">@@nav_products@@</a>
        <a href="#realisations">@@nav_work@@</a>
        <a href="#approche">@@nav_approche@@</a>
        <a href="#apropos">@@nav_about@@</a>
        <div class="lang" role="group" aria-label="@@lang_label@@">
@@langs@@
        </div>
        <a href="#contact" class="btn btn-small">@@nav_contact@@</a>
      </nav>
    </div>
  </header>

  <main id="contenu">
    <section class="hero" id="top">
      <svg class="fibre" aria-hidden="true" preserveAspectRatio="none" viewBox="0 0 2 100">
        <line x1="1" y1="0" x2="1" y2="100" vector-effect="non-scaling-stroke" class="fibre-line"/>
      </svg>
      <div class="wrap hero-in">
        <div class="hero-text">
          <h1><span class="over">@@h1_over@@</span>@@h1_rest@@</h1>
          <p class="lead">@@lead@@</p>
          <div class="actions">
            <a class="btn btn-amber" href="#contact">@@btn_contact@@</a>
            <a class="btn btn-line" href="#poles">@@btn_poles@@</a>
          </div>
        </div>

        <svg class="hero-art" viewBox="0 0 480 460" role="img" aria-label="@@art_aria@@">
          <circle cx="240" cy="230" r="205" class="ring"/>
          <circle cx="240" cy="230" r="140" class="ring"/>
          <g class="links">
            <line x1="240" y1="230" x2="240" y2="62"/>
            <line x1="240" y1="230" x2="418" y2="230"/>
            <line x1="240" y1="230" x2="240" y2="398"/>
            <line x1="240" y1="230" x2="62" y2="230"/>
          </g>
          <circle cx="240" cy="230" r="46" class="hub"/>
          <text x="240" y="236" text-anchor="middle" class="hub-t">Overline</text>

          <g class="node" transform="translate(240 62)">
            <circle r="30"/><use href="#i-code" x="-14" y="-14" width="28" height="28"/>
            <text y="52" text-anchor="middle">@@n_soft@@</text>
          </g>
          <g class="node" transform="translate(418 230)">
            <circle r="30"/><use href="#i-ai" x="-14" y="-14" width="28" height="28"/>
            <text text-anchor="middle"><tspan x="0" y="52">@@n_ai1@@</tspan><tspan x="0" y="70">@@n_ai2@@</tspan></text>
          </g>
          <g class="node" transform="translate(240 398)">
            <circle r="30"/><use href="#i-shield" x="-14" y="-14" width="28" height="28"/>
            <text y="52" text-anchor="middle">@@n_sec@@</text>
          </g>
          <g class="node" transform="translate(62 230)">
            <circle r="30"/><use href="#i-network" x="-14" y="-14" width="28" height="28"/>
            <text y="52" text-anchor="middle">@@n_net@@</text>
          </g>
        </svg>
      </div>
    </section>

    <section class="section" id="poles">
      <div class="wrap">
        <h2 class="section-title">@@poles_title@@</h2>
        <ul class="poles">
          <li class="pole">
            <span class="ico" aria-hidden="true"><svg><use href="#i-code"/></svg></span>
            <h3>@@p1_t@@</h3>
            <p>@@p1_d@@</p>
          </li>
          <li class="pole">
            <span class="ico" aria-hidden="true"><svg><use href="#i-ai"/></svg></span>
            <h3>@@p2_t@@</h3>
            <p>@@p2_d@@</p>
          </li>
          <li class="pole">
            <span class="ico" aria-hidden="true"><svg><use href="#i-shield"/></svg></span>
            <h3>@@p3_t@@</h3>
            <p>@@p3_d@@</p>
          </li>
          <li class="pole">
            <span class="ico" aria-hidden="true"><svg><use href="#i-network"/></svg></span>
            <h3>@@p4_t@@</h3>
            <p>@@p4_d@@</p>
          </li>
        </ul>
      </div>
    </section>

    <section class="section products" id="produits">
      <div class="wrap">
        <h2 class="section-title">@@pr_title@@</h2>
        <p class="products-intro">@@pr_intro@@</p>
        <ul class="product-grid">
          <li class="product narrow linked">
            <img class="product-logo" src="/tia-assets/badge.png" alt="" width="360" height="360">
            <h3><a href="@@path@@tia/"><bdi dir="ltr">TIA</bdi></a></h3>
            <p class="product-kind"><bdi>@@tia_k@@</bdi></p>
            <p>@@tia_d@@</p>
            <span class="product-more" aria-hidden="true">@@tia_more@@</span>
          </li>
          <li class="product narrow">
            <span class="ico" aria-hidden="true"><svg><use href="#i-engine"/></svg></span>
            <h3>@@da_n@@</h3>
            <p class="product-kind"><bdi>@@da_k@@</bdi></p>
            <p>@@da_d@@</p>
          </li>
          <li class="product narrow linked">
            <img class="product-logo" src="/motivex-assets/badge.png" alt="" width="360" height="360">
            <h3><a href="@@path@@motivex/"><bdi dir="ltr">MotiveX</bdi></a></h3>
            <p class="product-kind"><bdi>@@mx_k@@</bdi></p>
            <p>@@mx_d@@</p>
            <span class="product-more" aria-hidden="true">@@mx_more@@</span>
          </li>
        </ul>
      </div>
    </section>

    <section class="section products work" id="realisations">
      <div class="wrap">
        <h2 class="section-title">@@wk_title@@</h2>
        <p class="products-intro">@@wk_intro@@</p>
        <ul class="product-grid">
          <li class="product wide">
            <span class="ico" aria-hidden="true"><svg><use href="#i-car"/></svg></span>
            <h3><bdi dir="ltr">Mechwar</bdi></h3>
            <p class="product-kind">@@mw_k@@</p>
            <p>@@mw_d@@</p>
          </li>
          <li class="product wide">
            <span class="ico" aria-hidden="true"><svg><use href="#i-qr"/></svg></span>
            <h3><bdi dir="ltr">SMART-ORDER</bdi></h3>
            <p class="product-kind">@@so_k@@</p>
            <p>@@so_d@@</p>
          </li>
          <li class="product narrow">
            <span class="ico" aria-hidden="true"><svg><use href="#i-milk"/></svg></span>
            <h3><bdi dir="ltr">LEMRAH</bdi></h3>
            <p class="product-kind">@@le_k@@</p>
            <p>@@le_d@@</p>
          </li>
          <li class="product narrow">
            <span class="ico" aria-hidden="true"><svg><use href="#i-printer"/></svg></span>
            <h3><bdi dir="ltr">IMPRI-COMPT</bdi></h3>
            <p class="product-kind">@@ic_k@@</p>
            <p>@@ic_d@@</p>
          </li>
          <li class="product narrow">
            <span class="ico" aria-hidden="true"><svg><use href="#i-sparkle"/></svg></span>
            <h3><bdi dir="ltr">BEIT-NADHIF</bdi></h3>
            <p class="product-kind">@@bn_k@@</p>
            <p>@@bn_d@@</p>
          </li>
        </ul>
      </div>
    </section>

    <section class="section approche" id="approche">
      <div class="wrap">
        <h2 class="section-title">@@app_title@@</h2>
        <div class="principles">
          <div class="principle">
            <span class="ico" aria-hidden="true"><svg><use href="#i-layers"/></svg></span>
            <h3>@@a1_t@@</h3>
            <p>@@a1_d@@</p>
          </div>
          <div class="principle">
            <span class="ico" aria-hidden="true"><svg><use href="#i-shield"/></svg></span>
            <h3>@@a2_t@@</h3>
            <p>@@a2_d@@</p>
          </div>
          <div class="principle">
            <span class="ico" aria-hidden="true"><svg><use href="#i-target"/></svg></span>
            <h3>@@a3_t@@</h3>
            <p>@@a3_d@@</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section about" id="apropos">
      <div class="wrap about-in">
        <div>
          <h2 class="section-title">@@about_title@@</h2>
          <p class="about-lead">@@about_lead@@</p>
          <p>@@about_p@@</p>
        </div>
        <svg class="about-art" viewBox="0 0 320 320" role="img" aria-label="@@fiber_aria@@">
          <circle cx="160" cy="160" r="150" class="c-gaine"/>
          <circle cx="160" cy="160" r="120" class="c-renfort"/>
          <circle cx="160" cy="160" r="92" class="c-tampon"/>
          <g class="c-fibres">
            <circle cx="160" cy="112" r="18"/><circle cx="202" cy="136" r="18"/><circle cx="202" cy="184" r="18"/>
            <circle cx="160" cy="208" r="18"/><circle cx="118" cy="184" r="18"/><circle cx="118" cy="136" r="18"/>
          </g>
          <g class="c-coeur">
            <circle cx="160" cy="112" r="6"/><circle cx="202" cy="136" r="6"/><circle cx="202" cy="184" r="6"/>
            <circle cx="160" cy="208" r="6"/><circle cx="118" cy="184" r="6"/><circle cx="118" cy="136" r="6"/>
          </g>
          <circle cx="160" cy="160" r="9" class="c-centre"/>
        </svg>
      </div>
    </section>

    <section class="section brochure" id="brochure">
      <div class="wrap brochure-in">
        <div>
          <h2 class="section-title">@@br_title@@</h2>
          <p>@@br_p@@</p>
        </div>
        <div class="br-actions">
          <a class="btn btn-ink" href="/brochure/Overline-brochure-@@code@@.pdf" download type="application/pdf"><svg class="br-ico" aria-hidden="true"><use href="#i-download"/></svg>@@br_btn@@</a>
          <p class="br-alt">@@br_alt@@ @@br_others@@</p>
        </div>
      </div>
    </section>

    <section class="section contact" id="contact">
      <div class="wrap contact-in">
        <h2 class="section-title">@@contact_title@@</h2>
        <p>@@contact_p@@</p>
        <div class="actions">
          <a class="btn btn-amber" id="mail-link" href="#contact" hidden>@@btn_mail@@</a>
          <a class="btn btn-line" id="wa-link" href="#contact" hidden>@@btn_wa@@</a>
        </div>
        <dl class="coords">
          <div><span class="ico ico-sm" aria-hidden="true"><svg><use href="#i-mail"/></svg></span><dt>@@c_mail@@</dt><dd><a href="mailto:overline.ofice@gmail.com">overline.ofice@gmail.com</a></dd></div>
          <div><span class="ico ico-sm" aria-hidden="true"><svg><use href="#i-phone"/></svg></span><dt>@@c_phone@@</dt><dd><a href="tel:+22222646424" dir="ltr">+222 22 64 64 24</a></dd></div>
          <div><span class="ico ico-sm" aria-hidden="true"><svg><use href="#i-chat"/></svg></span><dt>@@c_wa@@</dt><dd><a href="https://wa.me/22222646424" target="_blank" rel="noopener" dir="ltr">+222 22 64 64 24</a></dd></div>
          <div><span class="ico ico-sm" aria-hidden="true"><svg><use href="#i-pin"/></svg></span><dt>@@c_loc@@</dt><dd><a href="https://www.google.com/maps/search/?api=1&amp;query=18.144194,-15.934361" target="_blank" rel="noopener" dir="ltr">18°08'39.1"N 15°56'03.7"W</a></dd></div>
        </dl>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="wrap footer-in">
      <span>© <span id="year">2026</span> Overline SA. @@foot@@</span>
      <a href="#top">@@top@@</a>
    </div>
  </footer>

  <script src="/main.js"></script>
</body>
</html>
"""


def render(code):
    t = T[code]
    alts = [f'  <link rel="alternate" hreflang="{c}" href="{SITE}{PATHS[c]}">' for c in T]
    alts.append(f'  <link rel="alternate" hreflang="x-default" href="{SITE}/">')
    og_alt = "\n".join(
        f'  <meta property="og:locale:alternate" content="{T[c]["locale"]}">' for c in T if c != code
    )
    langs = "\n".join(
        '          <a href="{p}" hreflang="{c}" lang="{c}"{cur}>{n}</a>'.format(
            p=PATHS[c], c=c, n=LANG_NAMES[c], cur=' aria-current="true"' if c == code else ""
        )
        for c in T
    )
    values = dict(t)
    values.update(
        code=code, url=SITE + PATHS[code], path=PATHS[code],
        alternates="\n".join(alts), og_alt=og_alt, langs=langs, sprite=SPRITE,
        br_others=" ".join(
            f'<a href="/brochure/Overline-brochure-{c}.pdf" download type="application/pdf" hreflang="{c}" lang="{c}">{LANG_FULL[c]}</a>'
            for c in T if c != code
        ),
    )
    out = TEMPLATE
    for k, v in values.items():
        out = out.replace(f"@@{k}@@", v)
    assert "@@" not in out, "placeholder non remplacé"
    return out


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    for code in T:
        folder = root if code == "fr" else os.path.join(root, code)
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render(code))
    import build_tia

    build_tia.main(root)
    import build_motivex

    build_motivex.main(root)
    urls = "\n".join(
        f'  <url>\n    <loc>{SITE}{paths[c]}</loc>\n'
        + "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{o}" href="{SITE}{paths[o]}"/>' for o in T
        )
        + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{paths["fr"]}"/>\n  </url>'
        for paths in (PATHS, build_tia.TIA_PATHS, build_motivex.MX_PATHS)
        for c in T
    )
    with open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "\n</urlset>\n"
        )
    print("ok : accueil, pages TIA et MotiveX (fr, en, ar), sitemap.xml")


if __name__ == "__main__":
    main()
