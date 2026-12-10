"""Génère les brochures PDF (fr, en, ar) à partir des textes de build.py.

Usage : python build_brochure.py
Entrée : textes de build.py (T). Sortie : brochure-src/*.html et brochure/Overline-brochure-<langue>.pdf
Nécessite Microsoft Edge ou Google Chrome (impression PDF sans interface).
"""
import os
import subprocess
import sys
import time

import build

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "brochure-src")
OUT = os.path.join(ROOT, "brochure")
BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font: 10.5pt/1.6 "Instrument Sans", "Segoe UI", Tahoma, sans-serif; color: #0a1f2e; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
[dir=rtl] body { font-family: "IBM Plex Sans Arabic", "Segoe UI", Tahoma, sans-serif; line-height: 1.85; }
h1, h2, h3 { font-family: "Bricolage Grotesque", "Segoe UI", sans-serif; margin: 0; }
[dir=rtl] h1, [dir=rtl] h2, [dir=rtl] h3 { font-family: "IBM Plex Sans Arabic", "Segoe UI", Tahoma, sans-serif; letter-spacing: 0; }
p { margin: 0; }
.page { width: 210mm; height: 297mm; overflow: hidden; position: relative; page-break-after: always; break-after: page; }
.page:last-child { page-break-after: auto; break-after: auto; }
.ico svg, .ic { fill: none; stroke: currentColor; stroke-width: 1.75; stroke-linecap: round; stroke-linejoin: round; }

/* Couverture */
.cover { background: #0a1f2e; color: #e8eef2; padding: 26mm 22mm 22mm; display: flex; flex-direction: column; }
.cover .line { position: absolute; top: 0; bottom: 0; inset-inline-start: 11mm; width: 0.6mm; background: rgba(245,165,36,.5); }
.brand { display: flex; align-items: center; gap: 4mm; font: 700 22pt "Bricolage Grotesque", "Segoe UI", sans-serif; color: #fff; direction: ltr; align-self: flex-start; }
.brand img { height: 17mm; width: auto; display: block; }
.brand img.name { height: 9.5mm; }
.cover h1 { margin-top: 38mm; font-size: 36pt; line-height: 1.12; letter-spacing: -.02em; color: #fff; max-width: 150mm; }
[dir=rtl] .cover h1 { line-height: 1.4; }
.cover h1 .over { display: inline-block; border-top: 1.4mm solid #f5a524; padding-top: 3mm; }
.cover .lead { margin-top: 12mm; font-size: 13pt; color: #a9bac6; max-width: 140mm; }
.cover .group { margin-top: auto; border-top: 0.3mm solid rgba(255,255,255,.18); padding-top: 8mm; font: 700 15pt/1.4 "Bricolage Grotesque", "Segoe UI", sans-serif; color: #fff; max-width: 150mm; }
[dir=rtl] .cover .group { font-family: "IBM Plex Sans Arabic", "Segoe UI", Tahoma, sans-serif; }
.cover .motif { position: absolute; width: 78mm; height: 78mm; inset-inline-end: 18mm; bottom: 62mm; direction: ltr; }
.cover .site { margin-top: 5mm; color: #f5a524; font-weight: 600; direction: ltr; text-align: start; }

/* Page 2 */
.inside { background: #f2f5f7; padding: 14mm 20mm 0; display: flex; flex-direction: column; }
.inside h2 { font-size: 17pt; letter-spacing: -.01em; margin-bottom: 4.5mm; }
[dir=rtl] .inside h2 { letter-spacing: 0; }
.about { color: #3d5262; font-size: 10.2pt; margin-bottom: 7mm; max-width: 170mm; }
.poles { border-top: 0.45mm solid #0a1f2e; margin-bottom: 7mm; }
.pole { display: grid; grid-template-columns: 11.5mm 1fr 1.5fr; gap: 6mm; align-items: start; padding: 3.6mm 0; border-bottom: 0.25mm solid #c6d1d9; }
.ico { width: 11.5mm; height: 11.5mm; border-radius: 2.8mm; background: #0a1f2e; color: #f5a524; display: flex; align-items: center; justify-content: center; }
.ico svg { width: 6.5mm; height: 6.5mm; }
.pole h3 { font-size: 12.5pt; line-height: 1.25; }
.pole p { color: #3d5262; font-size: 9.3pt; line-height: 1.5; }
[dir=rtl] .pole p { line-height: 1.8; }
.approach { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0; margin-bottom: 0; }
.approach div { padding: 0 5mm; border-inline-start: 0.25mm solid #c6d1d9; }
.approach div:first-child { padding-inline-start: 0; border-inline-start: 0; }
.approach h3 { font-size: 10.4pt; margin: 2.4mm 0 1.2mm; line-height: 1.3; }
.approach p { color: #3d5262; font-size: 8.8pt; line-height: 1.45; }
[dir=rtl] .approach p { line-height: 1.75; }
.approach .ico { width: 10mm; height: 10mm; border-radius: 2.4mm; }
.approach .ico svg { width: 5mm; height: 5mm; }
.products { border-top: 0.45mm solid #0a1f2e; }
.product { display: grid; grid-template-columns: 14mm 1fr; gap: 6mm; padding: 6mm 0; border-bottom: 0.25mm solid #c6d1d9; }
.product .ico { width: 14mm; height: 14mm; border-radius: 3.2mm; }
.product .ico svg { width: 7mm; height: 7mm; }
.product h3 { font-size: 14pt; line-height: 1.25; text-align: start; }
.product small { display: block; color: #0e5e8c; font-weight: 600; font-size: 9.5pt; margin-bottom: 1mm; }
.product p { color: #3d5262; font-size: 10pt; }
.services { padding-top: 22mm; }
.services h2 { font-size: 20pt; margin-bottom: 7mm; }
.services .about { font-size: 11.5pt; margin-bottom: 15mm; }
.services .poles { margin-bottom: 15mm; }
.services .pole { padding: 7mm 0; }
.services .pole h3 { font-size: 13.5pt; }
.services .pole p { font-size: 10.2pt; }
.services .approach h3 { font-size: 11.4pt; }
.services .approach p { font-size: 9.8pt; }
.inside .work-title { margin-top: 9mm; }
.products.work { display: grid; grid-template-columns: 1fr 1fr; column-gap: 8mm; }
.work .product { grid-template-columns: 10mm 1fr; gap: 4mm; padding: 3.5mm 0; }
.work .product .ico { width: 10mm; height: 10mm; border-radius: 2.4mm; }
.work .product .ico svg { width: 5mm; height: 5mm; }
.work .product h3 { font-size: 11pt; }
.work .product small { font-size: 8.4pt; }
.work .product p { font-size: 8.6pt; line-height: 1.45; }
[dir=rtl] .work .product p { line-height: 1.7; }
.contact { position: absolute; inset-inline: 0; bottom: 0; background: #0a1f2e; color: #e8eef2; padding: 6.5mm 20mm 7mm; }
.contact h2 { color: #fff; font-size: 13.5pt; margin-bottom: 3mm; }
.contact .grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 2.4mm 8mm; }
.contact .item { display: flex; align-items: center; gap: 3.2mm; }
.contact .item .ico { width: 9mm; height: 9mm; border-radius: 2.2mm; background: rgba(245,165,36,.14); }
.contact .item .ico svg { width: 4.6mm; height: 4.6mm; }
.contact small { display: block; color: #a9bac6; font-size: 8pt; line-height: 1.2; }
.contact b { font-size: 10pt; font-weight: 600; color: #fff; direction: ltr; unicode-bidi: isolate; display: inline-block; }
.contact .url { margin-top: 3mm; color: #f5a524; font-weight: 600; direction: ltr; text-align: start; font-size: 10pt; }
"""

ICONS = {
    "code": "i-code", "ai": "i-ai", "shield": "i-shield", "network": "i-network",
    "layers": "i-layers", "target": "i-target", "mail": "i-mail", "phone": "i-phone",
    "chat": "i-chat", "pin": "i-pin",
}


def ico(name):
    return f'<span class="ico"><svg viewBox="0 0 24 24"><use href="#{ICONS[name]}"/></svg></span>'


def page(code):
    t = build.T[code]
    return f"""<!DOCTYPE html>
<html lang="{code}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<title>Overline — {t['og_title']}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=Instrument+Sans:wght@400;500;600{t['font']}&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
{build.SPRITE}
<section class="page cover">
  <div class="line"></div>
  <div class="brand"><img src="../logo/mark.png" alt=""><img class="name" src="../logo/wordmark.png" alt="Overline"></div>
  <h1><span class="over">{t['h1_over']}</span>{t['h1_rest']}</h1>
  <p class="lead">{t['lead']}</p>
  <svg class="motif" viewBox="0 0 300 300" aria-hidden="true">
    <circle cx="150" cy="150" r="128" fill="none" stroke="rgba(255,255,255,.12)" stroke-dasharray="2 7" stroke-linecap="round"/>
    <g stroke="rgba(245,165,36,.55)" stroke-width="1.5"><line x1="150" y1="150" x2="150" y2="40"/><line x1="150" y1="150" x2="260" y2="150"/><line x1="150" y1="150" x2="150" y2="260"/><line x1="150" y1="150" x2="40" y2="150"/></g>
    <circle cx="150" cy="150" r="30" fill="#f5a524"/>
    <g fill="#11344a" stroke="rgba(255,255,255,.28)" stroke-width="1.5"><circle cx="150" cy="40" r="20"/><circle cx="260" cy="150" r="20"/><circle cx="150" cy="260" r="20"/><circle cx="40" cy="150" r="20"/></g>
    <g fill="#f5a524"><circle cx="150" cy="40" r="5"/><circle cx="260" cy="150" r="5"/><circle cx="150" cy="260" r="5"/><circle cx="40" cy="150" r="5"/></g>
  </svg>
  <div class="group">{t['about_lead']}
    <div class="site">overline.site</div>
  </div>
</section>
<section class="page inside services">
  <h2>{t['about_title']}</h2>
  <p class="about">{t['about_p']}</p>
  <h2>{t['poles_title']}</h2>
  <div class="poles">
    <div class="pole">{ico('code')}<h3>{t['p1_t']}</h3><p>{t['p1_d']}</p></div>
    <div class="pole">{ico('ai')}<h3>{t['p2_t']}</h3><p>{t['p2_d']}</p></div>
    <div class="pole">{ico('shield')}<h3>{t['p3_t']}</h3><p>{t['p3_d']}</p></div>
    <div class="pole">{ico('network')}<h3>{t['p4_t']}</h3><p>{t['p4_d']}</p></div>
  </div>
  <div class="approach">
    <div>{ico('layers')}<h3>{t['a1_t']}</h3><p>{t['a1_d']}</p></div>
    <div>{ico('shield')}<h3>{t['a2_t']}</h3><p>{t['a2_d']}</p></div>
    <div>{ico('target')}<h3>{t['a3_t']}</h3><p>{t['a3_d']}</p></div>
  </div>
</section>
<section class="page inside">
  <h2>{t['pr_title']}</h2>
  <p class="about">{t['pr_intro']}</p>
  <div class="products">
{products(t, PRODUCTS)}
  </div>
  <h2 class="work-title">{t['wk_title']}</h2>
  <div class="products work">
{products(t, WORK)}
  </div>
  <div class="contact">
    <h2>{t['contact_title']}</h2>
    <div class="grid">
      <div class="item">{ico('mail')}<div><small>{t['c_mail']}</small><b>overline.ofice@gmail.com</b></div></div>
      <div class="item">{ico('phone')}<div><small>{t['c_phone']}</small><b>+222 22 64 64 24</b></div></div>
      <div class="item">{ico('chat')}<div><small>{t['c_wa']}</small><b>+222 22 64 64 24</b></div></div>
      <div class="item">{ico('pin')}<div><small>{t['c_loc']}</small><b>18°08'39.1"N 15°56'03.7"W</b></div></div>
    </div>
    <div class="url">overline.site</div>
  </div>
</section>
</body>
</html>
"""


PRODUCTS = [
    ("i-calc", "TIA", "tia"),
    ("i-engine", None, "da"),  # nom traduit : clé da_n
]
WORK = [
    ("i-car", "Mechwar", "mw"),
    ("i-qr", "SMART-ORDER", "so"),
    ("i-milk", "LEMRAH", "le"),
    ("i-printer", "IMPRI-COMPT", "ic"),
    ("i-sparkle", "BEIT-NADHIF", "bn"),
]


def products(t, items):
    return "\n".join(
        f'    <div class="product"><span class="ico"><svg viewBox="0 0 24 24"><use href="#{icon}"/></svg></span>'
        f'<div><h3><bdi>{name or t[key + "_n"]}</bdi></h3><small><bdi>{t[key + "_k"]}</bdi></small><p>{t[key + "_d"]}</p></div></div>'
        for icon, name, key in items
    )


def find_browser():
    for p in BROWSERS:
        if os.path.exists(p):
            return p
    sys.exit("Edge ou Chrome introuvable")


def wait_for(path, timeout=90):
    """Edge peut rendre la main avant la fin de l'écriture : attendre un fichier stable."""
    end, last = time.time() + timeout, -1
    while time.time() < end:
        if os.path.exists(path):
            size = os.path.getsize(path)
            if size > 0 and size == last:
                return
            last = size
        time.sleep(1.5)
    sys.exit(f"PDF non généré : {path}")


def main():
    os.makedirs(SRC, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    browser = find_browser()
    for code in build.T:
        html = os.path.join(SRC, f"brochure-{code}.html")
        pdf = os.path.join(OUT, f"Overline-brochure-{code}.pdf")
        with open(html, "w", encoding="utf-8", newline="\n") as f:
            f.write(page(code))
        if os.path.exists(pdf):
            os.remove(pdf)
        subprocess.run(
            [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             "--virtual-time-budget=15000", f"--print-to-pdf={pdf}", "file:///" + html.replace("\\", "/")],
            check=True, timeout=120, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        wait_for(pdf)
        print(code, os.path.getsize(pdf), "octets")


if __name__ == "__main__":
    main()
