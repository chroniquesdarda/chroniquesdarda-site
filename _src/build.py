#!/usr/bin/env python3
"""Générateur statique du site Les Chroniques d'Arda.
Usage : python3 _src/build.py  (depuis la racine du dépôt)
Les pages sont écrites à la racine (index.html, histoires/..., etc.)."""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://chroniquesdarda.fr"
YT = "https://www.youtube.com/@LesChroniquesdArda"
TAG = "chroniquesdar-21"
DATE_BUILD = "2026-12-04"


def amazon(q):
    return f"https://www.amazon.fr/s?k={q}&tag={TAG}"


# ---------------------------------------------------------------- récits
STORIES = [
    {
        "slug": "les-enfants-de-hurin",
        "title": "Les Enfants de Húrin",
        "kicker": "Premier Âge",
        "seo_title": "Les Enfants de Húrin : l'histoire complète de Túrin (résumé)",
        "description": "Résumé complet des Enfants de Húrin de Tolkien : la malédiction de Morgoth, Beleg, Nargothrond, le dragon Glaurung et Nienor, avec la carte du voyage de Túrin.",
        "lede": "Túrin a tué le plus grand dragon de son temps. Il a aussi tué son meilleur ami, perdu le royaume qui l'avait accueilli et épousé sa propre sœur. Voici la plus tragique des légendes de Tolkien.",
        "card": "/assets/img/site/carte-hurin.webp",
        "card_pitch": "Maudit par Morgoth, Túrin détruit tout ce qu'il aime, jusqu'au ravin de Cabed-en-Aras.",
        "youtube": "ZLz_qdMrcug",
        "duration": "PT17M2S",
        "minutes": 17,
        "upload": "2026-12-10T18:00:00+01:00",
        "src": "hurin.md",
        "img_dir": "/assets/img/hurin/",
        "hero": "hero",
        "hero_alt": "Túrin croise le regard du dragon Glaurung",
        "books": [
            ("Les Enfants de Húrin", "les+enfants+de+hurin+tolkien", "Le récit complet, reconstitué par Christopher Tolkien (2007)."),
            ("Le Silmarillion", "le+silmarillion+tolkien", "Chapitre 21, « De Túrin Turambar », et tout le Premier Âge."),
        ],
        "map": "turin",
    },
    {"slug": None, "title": "Beren et Lúthien", "kicker": "Premier Âge", "card": "/assets/img/site/carte-beren.webp",
     "card_pitch": "Un mortel et une elfe arrachent un Silmaril à la couronne de Morgoth.", "youtube": "Z1C6b5-nqlo"},
    {"slug": None, "title": "Sauron", "kicker": "Les trois Âges", "card": "/assets/img/site/carte-sauron.webp",
     "card_pitch": "De Mairon, l'artisan admiré, à l'Œil de Mordor.", "youtube": "PbWE4yIYC0g"},
    {"slug": None, "title": "Galadriel", "kicker": "Les trois Âges", "card": "/assets/img/site/carte-galadriel.webp",
     "card_pitch": "Plus vieille que le soleil et la lune, de Valinor au dernier navire.", "youtube": "INv3MWFLKsg"},
    {"slug": None, "title": "S'endormir en Terre du Milieu", "kicker": "42 minutes, voix douce", "card": "/assets/img/site/carte-sommeil.webp",
     "card_pitch": "Trois légendes racontées lentement, sur une carte qui dérive dans la nuit.", "youtube": "mdtmrv7_mqY"},
]

# Carte du voyage de Túrin : coordonnées dans l'espace 1902 px de la carte peinte,
# recadrée sur x 660-1400, y 60-440.
MAPS = {
    "turin": {
        "img": "/assets/img/hurin/carte-turin.webp",
        "alt": "Carte peinte du Beleriand avec le trajet de Túrin",
        "box": (660, 60, 740, 380),
        "title": "Le voyage de Túrin",
        "stops": [
            ("Dor-lómin", 800, 112, "ch1", "Son enfance", "l"),
            ("Menegroth", 1356, 362, "ch2", "Exil en Doriath", "l"),
            ("Amon Rûdh", 838, 385, "ch3", "L'arc et le heaume", "r"),
            ("Taur-nu-Fuin", 1120, 200, "ch3", "Mort de Beleg", "r"),
            ("Eithel Ivrin", 706, 262, "ch3", "Les larmes", "r"),
            ("Nargothrond", 756, 402, "ch4", "L'Épée Noire", "r"),
            ("Dor-lómin", 800, 112, "ch5", "Le retour", None),
            ("Haudh-en-Elleth", 868, 298, "ch5", "Le tertre", "l"),
            ("Cabed-en-Aras", 893, 352, "ch6", "La fin", "r"),
        ],
        "extra": [("Angband", 1136, 95, "Húrin captif")],
    }
}

# ---------------------------------------------------------------- gabarits
FONTS = """<link rel="preload" href="/assets/fonts/ebgaramond.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/cinzel.woff2" as="font" type="font/woff2" crossorigin>"""


def head(title, desc, path, image, extra=""):
    url = SITE + path
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Les Chroniques d'Arda">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b2436">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="/assets/css/style.css">
{extra}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top">
  <a class="brand" href="/"><img src="/assets/img/site/logo-512.png" alt="" width="36" height="36"><span>Les Chroniques d'Arda</span></a>
  <nav aria-label="Navigation principale">
    <a href="/#recits">Les récits</a>
    <a href="{YT}" rel="noopener">La chaîne YouTube</a>
  </nav>
</header>
"""


FOOT = f"""<footer class="foot">
  <div class="foot-in">
    <p class="foot-brand">Les Chroniques d'Arda</p>
    <p>Les légendes de Tolkien racontées carte à l'appui, en vidéo sur <a href="{YT}" rel="noopener">YouTube</a>,
    <a href="https://www.tiktok.com/@chroniquesdarda" rel="noopener">TikTok</a> et
    <a href="https://www.instagram.com/leschroniquesdarda/" rel="noopener">Instagram</a>.</p>
    <p>Contact : <a href="mailto:contact@chroniquesdarda.fr">contact@chroniquesdarda.fr</a></p>
    <p class="small">Site de passionné, non affilié au Tolkien Estate ni à Middle-earth Enterprises. Illustrations générées par IA,
    cartes et textes originaux. Les liens vers Amazon sont des liens affiliés : la chaîne touche une petite commission sur les achats éligibles, sans surcoût pour vous.
    <a href="/mentions-legales/">Mentions légales</a></p>
  </div>
</footer>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
"""


def newsletter(source):
    return f"""<section class="letter" aria-labelledby="letter-t">
  <h2 id="letter-t">Recevoir la prochaine chronique</h2>
  <p>Un e-mail à chaque nouvelle légende, rien d'autre. Désinscription en un clic.</p>
  <form name="newsletter" method="POST" action="/merci/" data-netlify="true" netlify-honeypot="pot">
    <input type="hidden" name="form-name" value="newsletter">
    <input type="hidden" name="source" value="{source}">
    <p class="pot"><label>Ne pas remplir <input name="pot"></label></p>
    <label for="email-{source}">Votre adresse e-mail</label>
    <div class="row">
      <input id="email-{source}" type="email" name="email" required autocomplete="email" placeholder="vous@exemple.fr">
      <button type="submit">M'inscrire</button>
    </div>
  </form>
</section>
"""


def para(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"«\s*(.+?)\s*»", lambda m: "« " + m.group(1) + " »", t)
    return t


def fig(story, spec, first=False):
    name, alt, cap = spec.split("|")
    d = story["img_dir"]
    lazy = "" if first else ' loading="lazy" decoding="async"'
    return (f'<figure class="wide"><img src="{d}{name}-1600.webp" srcset="{d}{name}-800.webp 800w, {d}{name}-1600.webp 1600w" '
            f'sizes="(max-width: 900px) 100vw, 1100px" width="1600" height="900" alt="{html.escape(alt)}"{lazy}>'
            f'<figcaption>{html.escape(cap)}</figcaption></figure>')


def route_map(key):
    m = MAPS[key]
    x0, y0, w, h = m["box"]
    pts = [(x - x0, y - y0) for _, x, y, *_ in m["stops"]]
    # tracé adouci passant par chaque étape (Catmull-Rom converti en courbes de Bézier)
    d = f"M{pts[0][0]},{pts[0][1]} "
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        t = 0.18
        c1 = (p1[0] + (p2[0] - p0[0]) * t, p1[1] + (p2[1] - p0[1]) * t)
        c2 = (p2[0] - (p3[0] - p1[0]) * t, p2[1] - (p3[1] - p1[1]) * t)
        d += f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]},{p2[1]} "
    marks, items, n = [], [], 0
    for name, x, y, ch, what, side in m["stops"]:
        if side is None:
            continue
        n += 1
        cx, cy = x - x0, y - y0
        anchor = "end" if side == "l" else "start"
        dx = -12 if side == "l" else 12
        marks.append(f'<a href="#{ch}" class="stop"><circle cx="{cx}" cy="{cy}" r="9"/><text class="num" x="{cx}" y="{cy + 3.5}">{n}</text>'
                     f'<text class="lbl" x="{cx + dx}" y="{cy + 4}" text-anchor="{anchor}">{html.escape(name)}</text></a>')
        items.append(f'<li><a href="#{ch}"><span class="n">{n}</span> <b>{html.escape(name)}</b> {html.escape(what)}</a></li>')
    for name, x, y, what in m["extra"]:
        cx, cy = x - x0, y - y0
        marks.append(f'<g class="foe"><circle cx="{cx}" cy="{cy}" r="6"/><text class="lbl" x="{cx + 12}" y="{cy + 4}">{html.escape(name)}, {html.escape(what)}</text></g>')
    return f"""<figure class="map" id="carte">
  <figcaption class="map-t">{html.escape(m['title'])}</figcaption>
  <div class="map-frame">
    <img src="{m['img']}" width="1800" height="924" alt="{html.escape(m['alt'])}" loading="lazy" decoding="async">
    <svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" role="img" aria-label="Trajet de Túrin sur la carte">
      <path class="route" d="{d}" pathLength="1"/>
      {''.join(marks)}
    </svg>
  </div>
  <ol class="stops">{''.join(items)}</ol>
</figure>"""


def render_body(story):
    src = open(os.path.join(ROOT, "_src", story["src"]), encoding="utf-8").read()
    out, toc, first = [], [], True
    for block in re.split(r"\n\s*\n", src.strip()):
        b = block.strip()
        if b.startswith("## "):
            sid, _, title = b[3:].partition(" | ")
            if sid == "intro":
                continue
            toc.append((sid, title))
            out.append(f'<h2 id="{sid}">{html.escape(title)}</h2>')
        elif b.startswith("[[img:"):
            out.append(fig(story, b[6:-2], first=False))
        elif b == "[[map]]":
            out.append(route_map(story["map"]))
        elif b.startswith("> "):
            out.append(f'<p class="ask">{para(b[2:])}</p>')
        else:
            out.append(f"<p>{para(b)}</p>")
    return "\n".join(out), toc


def article(story):
    body, toc = render_body(story)
    path = f"/histoires/{story['slug']}/"
    hero = story["img_dir"] + story["hero"]
    yt = story["youtube"]
    ld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": story["seo_title"], "description": story["description"],
         "image": SITE + hero + "-1600.webp", "inLanguage": "fr", "datePublished": DATE_BUILD, "dateModified": DATE_BUILD,
         "author": {"@type": "Organization", "name": "Les Chroniques d'Arda", "url": SITE},
         "publisher": {"@type": "Organization", "name": "Les Chroniques d'Arda", "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/site/logo-512.png"}},
         "mainEntityOfPage": SITE + path},
        {"@context": "https://schema.org", "@type": "VideoObject", "name": story["title"] + " : l'histoire complète", "description": story["description"],
         "thumbnailUrl": SITE + story["img_dir"] + "video-poster.webp", "uploadDate": story["upload"], "duration": story["duration"],
         "embedUrl": f"https://www.youtube-nocookie.com/embed/{yt}", "contentUrl": f"https://www.youtube.com/watch?v={yt}"},
    ]
    extra = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    toc_html = "".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in toc)
    books = "".join(f'<li><a href="{amazon(q)}" rel="sponsored noopener">{html.escape(n)}</a><span>{html.escape(w)}</span></li>' for n, q, w in story["books"])
    others = "".join(card(s) for s in STORIES if s.get("slug") != story["slug"])
    page = head(story["seo_title"] + " | Les Chroniques d'Arda", story["description"], path, hero + "-1600.webp", extra)
    page += f"""<main id="contenu">
<article class="story">
  <header class="story-head">
    <img class="story-bg" src="{hero}-1600.webp" srcset="{hero}-800.webp 800w, {hero}-1600.webp 1600w" sizes="100vw" width="1600" height="900" alt="{html.escape(story['hero_alt'])}" fetchpriority="high">
    <div class="story-title">
      <p class="kicker">{html.escape(story['kicker'])}</p>
      <h1>{html.escape(story['title'])}</h1>
      <p class="lede">{html.escape(story['lede'])}</p>
    </div>
  </header>

  <div class="watch">
    <button class="yt" type="button" data-yt="{yt}" aria-label="Lire la vidéo {html.escape(story['title'])} ({story['minutes']} minutes)">
      <img src="{story['img_dir']}video-poster.webp" width="1280" height="720" alt="" loading="lazy">
      <span class="play" aria-hidden="true"></span>
      <span class="yt-note">Le récit en vidéo, {story['minutes']} min. La lecture charge le lecteur YouTube.</span>
    </button>
  </div>

  <nav class="toc" aria-label="Chapitres"><p>Chapitres</p><ol>{toc_html}</ol></nav>

  <div class="prose">
{body}
  </div>

  <aside class="books" aria-labelledby="books-t">
    <h2 id="books-t">Lire la légende</h2>
    <ul>{books}</ul>
    <p class="small">Liens affiliés Amazon : la chaîne touche une petite commission, sans surcoût pour vous. Choisissez l'édition qui vous plaît, poche, illustrée ou coffret.</p>
  </aside>
</article>
{newsletter(story['slug'])}
<section class="more" aria-labelledby="more-t">
  <h2 id="more-t">Les autres récits</h2>
  <div class="cards">{others}</div>
</section>
</main>
"""
    page += FOOT
    write(path, page)


def card(s):
    href = f"/histoires/{s['slug']}/" if s.get("slug") else f"https://www.youtube.com/watch?v={s['youtube']}"
    kind = "Lire le récit" if s.get("slug") else "Voir la vidéo"
    rel = "" if s.get("slug") else ' rel="noopener"'
    return (f'<a class="card" href="{href}"{rel}><img src="{s["card"]}" width="960" height="540" alt="" loading="lazy" decoding="async">'
            f'<span class="card-k">{html.escape(s["kicker"])}</span><span class="card-t">{html.escape(s["title"])}</span>'
            f'<span class="card-p">{html.escape(s["card_pitch"])}</span><span class="card-a">{kind}</span></a>')


def home():
    cards = "".join(card(s) for s in STORIES)
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "Les Chroniques d'Arda", "url": SITE + "/", "inLanguage": "fr",
          "sameAs": [YT, "https://www.tiktok.com/@chroniquesdarda", "https://www.instagram.com/leschroniquesdarda/"]}
    page = head("Les Chroniques d'Arda : les légendes de Tolkien racontées carte à l'appui",
                "Les grandes histoires de Tolkien racontées en entier, en vidéo et à lire : Les Enfants de Húrin, Beren et Lúthien, Sauron, Galadriel… avec des cartes du Beleriand et de la Terre du Milieu.",
                "/", "/assets/img/site/beleriand-1200.webp", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    page += f"""<main id="contenu">
<section class="hero">
  <img class="hero-map" src="/assets/img/site/beleriand-2400.webp" srcset="/assets/img/site/beleriand-1200.webp 1200w, /assets/img/site/beleriand-2400.webp 2400w" sizes="100vw" width="2400" height="1043" alt="Carte peinte du Beleriand : la mer à l'ouest, les montagnes et le volcan d'Angband au nord" fetchpriority="high">
  <div class="hero-text">
    <h1>Les Chroniques d'Arda</h1>
    <p>Les grandes légendes de Tolkien, racontées en entier et suivies sur la carte, du Premier Âge à la Guerre de l'Anneau.</p>
    <p class="cta"><a class="btn" href="#recits">Lire les récits</a> <a class="btn ghost" href="{YT}" rel="noopener">La chaîne YouTube</a></p>
  </div>
</section>
<section class="intro-home">
  <p>Chaque légende a sa vidéo et son récit écrit, avec la carte des voyages, les noms des lieux et la chronologie. De quoi retrouver une histoire du <i>Silmarillion</i> en dix minutes de lecture, ou la découvrir avant d'ouvrir le livre.</p>
</section>
<section class="recits" id="recits" aria-labelledby="recits-t">
  <h2 id="recits-t">Les récits</h2>
  <div class="cards">{cards}</div>
</section>
{newsletter('accueil')}
</main>
"""
    page += FOOT
    write("/", page)


def simple(path, title, inner, desc):
    page = head(title + " | Les Chroniques d'Arda", desc, path, "/assets/img/site/beleriand-1200.webp", '<meta name="robots" content="noindex">' if path == "/merci/" else "")
    page += f'<main id="contenu" class="plain"><h1>{html.escape(title)}</h1>{inner}</main>' + FOOT
    write(path, page)


def write(path, content):
    p = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)


def sitemap():
    urls = ["/"] + [f"/histoires/{s['slug']}/" for s in STORIES if s.get("slug")] + ["/mentions-legales/"]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{DATE_BUILD}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(xml)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    home()
    for s in STORIES:
        if s.get("slug"):
            article(s)
    simple("/merci/", "Inscription enregistrée",
           '<p>Merci ! Vous recevrez un e-mail à la sortie de la prochaine chronique.</p><p><a class="btn" href="/">Retour aux récits</a></p>',
           "Inscription à la lettre des Chroniques d'Arda.")
    simple("/mentions-legales/", "Mentions légales", f"""
<h2>Éditeur</h2><p>Les Chroniques d'Arda, site personnel non commercial édité par un particulier. Contact : <a href="mailto:contact@chroniquesdarda.fr">contact@chroniquesdarda.fr</a>.</p>
<h2>Hébergement</h2><p>Netlify, Inc., 512 2nd Street, Suite 200, San Francisco, CA 94107, États-Unis, <a href="https://www.netlify.com">netlify.com</a>.</p>
<h2>Propriété intellectuelle</h2><p>Les textes, cartes et mises en page sont originaux. Les illustrations sont générées par intelligence artificielle. Les œuvres de J.R.R. Tolkien appartiennent à leurs ayants droit ; ce site de passionné n'est affilié ni au Tolkien Estate, ni à Middle-earth Enterprises, ni aux éditeurs.</p>
<h2>Liens affiliés</h2><p>En tant que Partenaire Amazon, le site perçoit une commission sur les achats éligibles réalisés via les liens vers Amazon.fr, sans surcoût pour l'acheteur.</p>
<h2>Données personnelles</h2><p>Le site n'utilise ni cookie publicitaire ni outil de mesure d'audience. Les vidéos YouTube ne sont chargées qu'après un clic sur le bouton de lecture. L'adresse e-mail laissée dans le formulaire d'inscription sert uniquement à envoyer les nouvelles chroniques ; elle n'est ni vendue ni partagée. Pour la faire supprimer, écrivez à contact@chroniquesdarda.fr.</p>
""", "Mentions légales du site Les Chroniques d'Arda.")
    sitemap()
    print("ok")
