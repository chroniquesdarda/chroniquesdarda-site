"""Images de partage 1200x630 (Open Graph) à partir des illustrations du site."""
import os, hashlib, json
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "fonts")
GOLD, PARCH, MIST, SEA = (217, 178, 106), (239, 230, 210), (169, 188, 198), (11, 36, 54)


def _font(name, size, wght=None):
    f = ImageFont.truetype(os.path.join(F, name), size)
    if wght:
        try:
            f.set_variation_by_axes([wght])
        except Exception:
            pass
    return f


def _wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def make(root, key, bg, title, sub=""):
    out_rel = f"/assets/og/{key}.jpg"
    out = os.path.join(root, out_rel.strip("/"))
    sig = hashlib.md5(json.dumps([bg, title, sub, 4]).encode()).hexdigest()[:10]
    sigf = out + ".sig"
    if os.path.exists(out) and os.path.exists(sigf) and open(sigf).read() == sig:
        return out_rel
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im = Image.open(os.path.join(root, bg.strip("/"))).convert("RGB")
    W, H = 1200, 630
    r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    x0 = (im.width - W) // 2; y0 = (im.height - H) // 3
    im = im.crop((x0, y0, x0 + W, y0 + H))
    # dégradé de gauche
    grad = Image.new("L", (W, 1))
    for x in range(W):
        grad.putpixel((x, 0), int(max(0, 250 - max(0, x - 380) * 0.36)))
    grad = grad.resize((W, H))
    shade = Image.new("RGB", (W, H), SEA)
    im = Image.composite(shade, im, grad)
    # bas
    bot = Image.new("L", (1, H))
    for y in range(H):
        bot.putpixel((0, y), int(max(0, (y - 380) * 0.8)))
    im = Image.composite(shade, im, bot.resize((W, H)))
    d = ImageDraw.Draw(im)
    brand = _font("cinzel.ttf", 26, 600)
    d.text((64, 52), "LES CHRONIQUES D'ARDA", font=brand, fill=GOLD)
    d.line((64, 92, 150, 92), fill=GOLD, width=2)
    size = 72
    while size > 40:
        tf = _font("cinzel.ttf", size, 700)
        lines = _wrap(d, title, tf, 700)
        if len(lines) <= 3:
            break
        size -= 6
    y = 150
    for ln in lines:
        d.text((67, y + 3), ln, font=tf, fill=(4, 14, 24))
        d.text((64, y), ln, font=tf, fill=PARCH)
        y += int(size * 1.15)
    if sub:
        sf = _font("ebgaramond-italic.ttf", 34)
        for ln in _wrap(d, sub, sf, 760)[:2]:
            d.text((64, y + 14), ln, font=sf, fill=MIST)
            y += 42
    d.text((64, H - 64), "chroniquesdarda.fr", font=_font("ebgaramond.ttf", 28), fill=GOLD)
    im.save(out, "JPEG", quality=84, optimize=True, progressive=True)
    open(sigf, "w").write(sig)
    return out_rel
