"""Prépare les fichiers du logo à partir de logo/original.png (logo sur fond bleu nuit).

Usage : python make_logo.py
Sortie : logo/mark.png, logo/wordmark.png, logo/full.png, logo/icon-512.png,
         logo/apple-touch-icon.png, favicon.ico, preview.png
"""
import base64
import io
import os

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(ROOT, "logo")
ORANGE = (255, 154, 0)

src = Image.open(os.path.join(LOGO, "original.png")).convert("RGB")
if src.size != (1254, 1254):
    src = src.resize((1254, 1254), Image.LANCZOS)
BG = src.getpixel((20, 20))


def cutout(box):
    """Découpe une zone et rend le fond transparent (le logo n'a que du blanc et de l'orange)."""
    part = src.crop(box)
    out = Image.new("RGBA", part.size)
    pi, po = part.load(), out.load()
    for y in range(part.height):
        for x in range(part.width):
            r, g, b = pi[x, y]
            # le rouge distingue nettement le fond (~0) du blanc et de l'orange (~255)
            a = max(0.0, min(1.0, (r - BG[0] - 12) / (255 - BG[0] - 30)))
            if a <= 0:
                continue
            # couleur la plus proche : blanc si le bleu est présent, sinon orange
            blue = (b - BG[2] * (1 - a)) / a
            color = (255, 255, 255) if blue > 140 else ORANGE
            po[x, y] = (*color, round(a * 255))
    return out.crop(out.getbbox())


mark = cutout((400, 285, 840, 645))
wordmark = cutout((165, 655, 1095, 850))
full = cutout((165, 285, 1095, 915))

mark.save(os.path.join(LOGO, "mark.png"), optimize=True)
wordmark.save(os.path.join(LOGO, "wordmark.png"), optimize=True)
full.save(os.path.join(LOGO, "full.png"), optimize=True)


def icon(size, radius):
    big = 1024
    base = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    ImageDraw.Draw(base).rounded_rectangle([0, 0, big - 1, big - 1], radius=radius, fill=(*BG, 255))
    m = mark.copy()
    m.thumbnail((820, 820), Image.LANCZOS)
    base.alpha_composite(m, ((big - m.width) // 2, (big - m.height) // 2))
    return base.resize((size, size), Image.LANCZOS)


icon(512, 200).save(os.path.join(LOGO, "icon-512.png"), optimize=True)
icon(96, 200).save(os.path.join(LOGO, "icon-96.png"), optimize=True)

# ancienne adresse /favicon.svg, encore connue de Google : elle doit montrer le nouveau logo
buf = io.BytesIO()
icon(96, 200).save(buf, "PNG", optimize=True)
with open(os.path.join(ROOT, "favicon.svg"), "w", encoding="utf-8", newline="\n") as f:
    f.write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96"><image width="96" height="96" '
        f'href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"/></svg>\n'
    )
icon(180, 0).save(os.path.join(LOGO, "apple-touch-icon.png"), optimize=True)
icon(256, 200).save(os.path.join(ROOT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])

card = Image.new("RGBA", (1200, 630), (*BG, 255))
f = full.copy()
f.thumbnail((760, 500), Image.LANCZOS)
card.alpha_composite(f, ((1200 - f.width) // 2, (630 - f.height) // 2))
card.convert("RGB").save(os.path.join(ROOT, "preview.png"), optimize=True)

print("mark", mark.size, "wordmark", wordmark.size, "full", full.size)
