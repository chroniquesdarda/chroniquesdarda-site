#!/usr/bin/env python3
"""Pose les noms français sur notre carte peinte (_src/carte-base.webp, sans texte).
Usage : python3 _src/carte.py -> assets/img/carte/terre-du-milieu-v2-{2400,1200}.webp
Coordonnées dans l'espace 1536 x 1024 de la carte peinte. link : page du lieu (zone cliquable)."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
W, H, S = 1536, 1024, 2400 / 1536
GOLD, PARCH, SEA, WATER = (246, 214, 142), (250, 244, 228), (6, 18, 28), (190, 226, 244)

# nom, x, y (centre du texte), genre, lien
LABELS = [
    # régions
    ("ERIADOR", 412, 362, "region", None), ("RHOVANION", 1290, 190, "region", None),
    ("ROHAN", 745, 655, "region", None), ("GONDOR", 640, 835, "region", None),
    ("MORDOR", 1180, 885, "mordor", "/lieux/mordor/"), ("LINDON", 178, 262, "small-region", None),
    ("ANGMAR", 655, 28, "small-region", None), ("EREGION", 588, 352, "small-region", None),
    ("RHÛN", 1450, 545, "small-region", None), ("ITHILIEN", 1010, 745, "small-region", None),
    # reliefs
    ("Montagnes Bleues", 112, 332, "relief", None), ("Monts Brumeux", 735, 175, "relief", None),
    ("Montagnes Blanches", 640, 752, "relief", None), ("Emyn Muil", 962, 606, "relief", None),
    # forêts et marais
    ("Forêt Noire", 1030, 225, "wood", None), ("Fangorn", 668, 598, "wood", "/lieux/fangorn/"),
    ("Marais Morts", 1100, 612, "wood", None),
    # eaux
    ("Belegaer, la Grande Mer", 150, 640, "sea", None), ("Mer de Rhûn", 1378, 410, "water", None),
    ("Anduin", 868, 345, "water", None), ("Brandevin", 372, 290, "water", None), ("Lac Evendim", 326, 131, "water", None),
    ("Gwathló", 420, 505, "water", None), ("Isen", 428, 618, "water", None),
    ("Entalluve", 745, 508, "water", None), ("Baie de Belfalas", 700, 945, "water", None),
    # lieux
    ("La Comté", 252, 196, "place", "/lieux/la-comte/"), ("Bree", 402, 232, "place", None),
    ("Mont Venteux", 522, 200, "place", None), ("Fondcombe", 622, 238, "place", "/lieux/fondcombe/"),
    ("Havres Gris", 172, 226, "place", "/lieux/les-havres-gris/"), ("Moria", 668, 392, "place", "/lieux/la-moria/"),
    ("Lothlórien", 765, 386, "place", "/lieux/la-lorien/"), ("Dol Guldur", 912, 398, "place", None),
    ("Isengard", 562, 578, "place", "/lieux/isengard/"), ("Gouffre de Helm", 520, 696, "place", None),
    ("Edoras", 700, 700, "place", None), ("Minas Tirith", 878, 808, "place", "/lieux/minas-tirith/"),
    ("Minas Morgul", 1062, 792, "place", None), ("Porte Noire", 1035, 655, "place", None),
    ("Montagne du Destin", 1312, 838, "place", None), ("Barad-dûr", 1448, 700, "place", None),
    ("Lac-Ville", 1128, 62, "place", None), ("↑ Erebor", 985, 18, "place", "/lieux/erebor/"),
    # hors cadre
    ("← Vers Númenor (engloutie)", 142, 800, "off", "/histoires/numenor/"),
    ("Vers le Harad et Umbar ↓", 1160, 1000, "off", None), ("Vers l'est →", 1470, 610, "off", None),
]
# points sur la carte pour les lieux dont le nom est décalé
DOTS = [(250, 212), (402, 246), (520, 214), (900, 412), (522, 710), (702, 714), (1000, 672), (985, 770), (690, 408)]
STYLE = {  # police, taille, couleur, espacement
    "region": ("cinzel.ttf", 27, PARCH, 7), "small-region": ("cinzel.ttf", 16, PARCH, 3), "mordor": ("cinzel.ttf", 27, (255, 176, 120), 7),
    "relief": ("ebgaramond-italic.ttf", 21, (235, 235, 240), 0), "wood": ("ebgaramond-italic.ttf", 21, (214, 240, 190), 0),
    "sea": ("ebgaramond-italic.ttf", 23, WATER, 0), "water": ("ebgaramond-italic.ttf", 18, WATER, 0),
    "place": ("cinzel.ttf", 16.5, GOLD, 0), "off": ("ebgaramond-italic.ttf", 19, PARCH, 0),
}


def _font(kind):
    n, size, _, _ = STYLE[kind]
    f = ImageFont.truetype(os.path.join(HERE, "fonts", n), round(size * S))
    if n == "cinzel.ttf":
        f.set_variation_by_axes([700])
    return f


def _width(f, t, sp):
    return f.getlength(t) + sp * S * (len(t) - 1)


def boxes():
    """Zones cliquables en pourcentage de l'image."""
    out = []
    for t, x, y, k, link in LABELS:
        if link:
            f = _font(k)
            w = _width(f, t, STYLE[k][3]) / S + 14
            out.append((t.strip("↑← "), link, (x - w / 2) / W * 100, (y - 17) / H * 100, w / W * 100, 34 / H * 100))
    return out


def _arrow(d, x, y, ch, col, z):
    dx, dy = {"↑": (0, -1), "↓": (0, 1), "←": (-1, 0), "→": (1, 0)}[ch]
    d.line((x - dx * z, y - dy * z, x + dx * z, y + dy * z), fill=col, width=4)
    for s in (-1, 1):
        d.line((x + dx * z, y + dy * z, x + dx * z * .2 + dy * s * z * .6, y + dy * z * .2 + dx * s * z * .6), fill=col, width=4)


def render():
    im = Image.open(os.path.join(HERE, "carte-base.webp")).convert("RGB").resize((2400, 1600), Image.LANCZOS)
    halo = Image.new("L", im.size, 0)
    txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
    dh, dt = ImageDraw.Draw(halo), ImageDraw.Draw(txt)
    for x, y in DOTS:
        x, y = x * S, y * S
        dh.ellipse((x - 11, y - 11, x + 11, y + 11), fill=255)
        dt.ellipse((x - 7, y - 7, x + 7, y + 7), fill=GOLD, outline=SEA, width=2)
    for t, x, y, k, _ in LABELS:
        f, col, sp = _font(k), STYLE[k][2], STYLE[k][3]
        cx = x * S - _width(f, t, sp) / 2
        for ch in t:
            w = f.getlength(ch) if ch not in "↑↓←→" else 26
            if ch in "↑↓←→":
                _arrow(dh, cx + 13, y * S, ch, 255, 14); _arrow(dt, cx + 13, y * S, ch, col, 11)
            else:
                dh.text((cx, y * S), ch, font=f, fill=255, anchor="lm", stroke_width=5)
                dt.text((cx, y * S), ch, font=f, fill=col, anchor="lm")
            cx += w + sp * S
    soft = halo.filter(ImageFilter.GaussianBlur(5)).point(lambda v: min(225, int(v * 1.35)))
    im = Image.composite(Image.new("RGB", im.size, SEA), im, soft)
    im.paste(txt, (0, 0), txt)
    d = os.path.join(ROOT, "assets/img/carte")
    os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, "terre-du-milieu-v2-2400.webp"), quality=82, method=6)
    im.resize((1200, 800), Image.LANCZOS).save(os.path.join(d, "terre-du-milieu-v2-1200.webp"), quality=82, method=6)


if __name__ == "__main__":
    render()
