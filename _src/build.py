#!/usr/bin/env python3
"""Générateur statique du site Les Chroniques d'Arda.
Usage : python3 _src/build.py  (depuis la racine du dépôt)
Les pages sont écrites à la racine (index.html, histoires/..., etc.)."""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://chroniquesdarda.fr"
YT = "https://www.youtube.com/@LesChroniquesdArda"
TAG = "chroniquesdar-21"
# Podcast (Spotify for Creators). Apple Podcasts et Amazon Music : à ajouter quand l'émission y sera validée.
PODCAST = [("Spotify", "https://open.spotify.com/show/7sJGSADaHwQPho7zvbRfig"),
           ("Apple Podcasts", "https://podcasts.apple.com/fr/podcast/id6844180414"),
           ("Deezer", "https://www.deezer.com/fr/show/1003843862"),
           ("Amazon Music", "https://music.amazon.fr/podcasts/8ce5ff29-a29a-4bff-9be0-ed26efae231a/les-chroniques-darda--les-lgendes-de-tolkien")]
PODCAST_RSS = "https://anchor.fm/s/11b1da300/podcast/rss"
PODCAST_EP = ["sauron", "beren-et-luthien", "galadriel", "les-enfants-de-hurin", "gollum"]


# Pages fortes (récits) et pages de soutien : chaque soutien renvoie vers sa page forte,
# chaque page forte liste ses soutiens (maillage en silo).
CLUSTERS = {
    "sauron": ["/glossaire/anneaux-de-pouvoir/", "/questions/qui-a-forge-l-anneau-unique/", "/questions/difference-entre-sauron-et-morgoth/",
               "/personnages/celebrimbor/", "/questions/comment-meurt-celebrimbor/", "/questions/que-deviennent-les-sept-anneaux-des-nains/",
               "/glossaire/numenor/", "/glossaire/derniere-alliance/", "/glossaire/nazgul/", "/glossaire/maiar/"],
    "beren-et-luthien": ["/glossaire/silmarils/", "/personnages/finrod/", "/personnages/dior/", "/glossaire/morgoth/", "/personnages/elwing/",
                         "/genealogie/maison-de-finwe/"],
    "les-enfants-de-hurin": ["/glossaire/morgoth/", "/personnages/fingon/", "/personnages/turgon/", "/personnages/tuor/", "/glossaire/gondolin/",
                             "/glossaire/balrogs/"],
    "galadriel": ["/personnages/finarfin/", "/personnages/finwe/", "/glossaire/feanor/", "/personnages/elrond/", "/questions/pourquoi-les-elfes-partent-vers-l-ouest/",
                  "/glossaire/valar/", "/questions/qui-sont-les-valar/", "/genealogie/elrond-et-aragorn/"],
    "gollum": ["/questions/pourquoi-frodon-n-a-pas-jete-l-anneau/", "/questions/pourquoi-les-aigles-n-ont-pas-emmene-frodon/", "/glossaire/gandalf/",
               "/questions/gandalf-est-il-un-dieu/", "/questions/qui-est-tom-bombadil/", "/questions/qui-est-glorfindel/", "/personnages/aragorn/",
               "/questions/pourquoi-arwen-devient-mortelle/"],
}


def pillar_of(path):
    from new_stories import NEW_CLUSTERS
    for k, v in {**NEW_CLUSTERS, **CLUSTERS}.items():
        if path in v:
            return k
    return None


def pillar_back(path):
    k = pillar_of(path)
    if not k:
        return ""
    st = next(x for x in STORIES if x.get("slug") == k)
    return (f'<p class="pillar-back">📖 Toute l\'histoire, carte à l\'appui : <a href="/histoires/{k}/">{html.escape(st["title"])} : le récit complet</a>'
            + (" (avec la vidéo)" if st.get("youtube") else "") + "</p>")


def cluster_box(slug):
    from new_stories import NEW_CLUSTERS
    urls = {**CLUSTERS, **NEW_CLUSTERS}.get(slug, [])
    if not urls:
        return ""
    li = "".join(f'<li><a href="{u}">{html.escape(title_of(u))}</a></li>' for u in urls)
    return (f'<nav class="cluster" aria-labelledby="cl-t"><h2 id="cl-t">Pour approfondir {html.escape(ABOUT[slug][0])}</h2><ul>{li}</ul></nav>')


def podcast_links(sep=" · "):
    return sep.join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in PODCAST)
DATE_BUILD = "2026-12-04"


def amazon(q):
    return f"https://www.amazon.fr/s?k={q}&tag={TAG}"


def aff(label, q):
    """Lien Amazon avec la mention d'affiliation juste à côté."""
    return f'<a href="{amazon(q)}" rel="sponsored noopener">{html.escape(label)}</a> <span class="aff">(lien affilié)</span>'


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
        "essentiel": [
            "Récit du Premier Âge, raconté et expliqué dans <i>Les Enfants de Húrin</i> (2007, édité par Christopher Tolkien) et résumé au chapitre 21 du <i>Silmarillion</i>.",
            "Húrin défie Morgoth à la Bataille des Larmes Innombrables (an 472). Capturé, il refuse de révéler où se cache Gondolin : Morgoth maudit toute sa famille et l'enchaîne au sommet du Thangorodrim pour qu'il voie tout.",
            "Son fils Túrin grandit en exil à Doriath, tue par erreur son meilleur ami Beleg, devient l'Épée Noire de Nargothrond, puis assiste impuissant à la chute de la cité face au dragon Glaurung (an 495).",
            "Privée de mémoire par Glaurung, sa sœur Nienor l'épouse sans le savoir. Túrin tue le dragon à Cabed-en-Aras ; en apprenant la vérité, Nienor se jette dans le ravin, et Túrin se donne la mort sur son épée.",
        ],
        "personnages": [
            ("Húrin", "Seigneur de Dor-lómin, de la Maison de Hador. Prisonnier de Morgoth pendant 28 ans."),
            ("Morwen Eledhwen", "Épouse de Húrin, mère de Túrin et de Nienor."),
            ("Túrin Turambar", "Fils de Húrin. Aussi appelé Neithan, Agarwaen, Mormegil (l'Épée Noire) et Turambar, « Maître du Destin »."),
            ("Nienor Níniel", "Sœur de Túrin, née après son départ. Glaurung lui retire la mémoire."),
            ("Beleg Cuthalion", "Le plus grand archer de Doriath, maître et ami de Túrin."),
            ("Gwindor", "Elfe de Nargothrond échappé des mines de Morgoth ; il conduit Túrin à Nargothrond."),
            ("Finduilas", "Fille du roi Orodreth de Nargothrond, amoureuse de Túrin."),
            ("Mîm", "Petit-Nain d'Amon Rûdh, qui trahit le repaire de Túrin aux orques."),
            ("Glaurung", "Le Père des Dragons, dragon sans ailes au service de Morgoth."),
            ("Brandir", "Chef boiteux des Hommes de Brethil, qui aime Níniel."),
        ],
        "faq": [
            ("Túrin a-t-il vraiment épousé sa sœur ?", "Oui, sans le savoir. Nienor, que Túrin n'avait jamais vue, perd la mémoire sous le regard de Glaurung. Túrin la recueille en Brethil, la nomme Níniel et l'épouse. Glaurung leur révèle la vérité en mourant."),
            ("Pourquoi Túrin tue-t-il Beleg ?", "Par erreur. Beleg vient de le délivrer des orques dans la forêt de Taur-nu-Fuin. En coupant ses liens avec l'épée noire Anglachel, il blesse Túrin, qui se réveille en pleine nuit, croit à une attaque d'orques et frappe."),
            ("Comment Túrin tue-t-il le dragon Glaurung ?", "Il l'attend accroché à la paroi du ravin de Cabed-en-Aras, sur la rivière Teiglin. Quand le dragon franchit le gouffre au-dessus de lui, Túrin lui plonge son épée Gurthang dans le ventre."),
            ("Que signifie le nom Turambar ?", "« Maître du Destin ». Túrin prend ce nom en Brethil, quand il veut tourner le dos à son passé et échapper à la malédiction de Morgoth."),
            ("Combien de temps Húrin reste-t-il prisonnier de Morgoth ?", "Vingt-huit ans. Morgoth le libère seulement après la mort de ses deux enfants, pour qu'il sème le malheur à son tour."),
            ("Dans quel livre lire l'histoire de Túrin ?", "Le récit complet se trouve dans <i>Les Enfants de Húrin</i> (2007), reconstitué par Christopher Tolkien à partir des textes de son père. <i>Le Silmarillion</i> en donne une version plus courte au chapitre 21."),
        ],
        "sources": "Les Enfants de Húrin (J.R.R. Tolkien, éd. Christopher Tolkien, 2007) ; Le Silmarillion, chapitre 21, « De Túrin Turambar ». Dates selon la chronologie du Silmarillion.",
    },
    {
        "slug": "beren-et-luthien", "title": "Beren et Lúthien", "kicker": "Premier Âge",
        "seo_title": "Beren et Lúthien : l'histoire complète (résumé du Silmarillion)",
        "description": "Résumé complet de Beren et Lúthien, la plus belle légende de Tolkien : l'anneau de Finrod, Huan, Sauron vaincu, le Silmaril arraché à Morgoth et le choix de Lúthien.",
        "lede": "Un homme mortel a marché jusqu'au trône du Seigneur des Ténèbres et en est revenu avec un Silmaril. Il l'a payé de sa main. Voici la légende que Tolkien a fait graver sur sa propre tombe.",
        "card": "/assets/img/site/carte-beren.webp", "card_pitch": "Un mortel et une elfe arrachent un Silmaril à la couronne de Morgoth.",
        "youtube": "Z1C6b5-nqlo", "duration": "PT17M37S", "minutes": 18, "upload": "2026-11-22T09:00:25-08:00",
        "src": "beren.md", "img_dir": "/assets/img/beren/", "hero": "hero", "hero_alt": "Les portes de fer d'Angband sous un ciel rouge",
        "books": [("Beren et Lúthien", "beren+et+luthien+tolkien", "Les versions successives du conte, réunies par Christopher Tolkien (2017)."),
                  ("Le Silmarillion", "le+silmarillion+tolkien", "Chapitre 19, « De Beren et de Lúthien », dans tout le contexte du Premier Âge.")],
        "essentiel": [
            "Légende centrale du Premier Âge, racontée au chapitre 19 du <i>Silmarillion</i> et dans <i>Beren et Lúthien</i> (2017).",
            "Beren, homme mortel dont le père Barahir a sauvé le roi elfe Finrod, rencontre Lúthien, fille du roi Thingol et de la Maia Melian, dans les bois de Doriath.",
            "Pour l'épouser, Thingol exige un Silmaril arraché à la couronne de Morgoth. Avec l'aide de Finrod puis du chien Huan, ils vainquent Sauron, entrent à Angband et Lúthien endort Morgoth par son chant.",
            "Beren arrache un Silmaril, perd sa main dans la gueule du loup Carcharoth et meurt en le chassant. Lúthien émeut Mandos : ils reviennent à la vie, au prix de son immortalité.",
        ],
        "personnages": [
            ("Beren", "Homme mortel, fils de Barahir. Surnommé Erchamion, « le Manchot », et Camlost, « Main-Vide »."),
            ("Lúthien Tinúviel", "Fille de Thingol et de Melian, la plus belle des Enfants d'Ilúvatar."),
            ("Thingol", "Roi elfe de Doriath, père de Lúthien."),
            ("Melian", "Reine de Doriath, une Maia, qui protège le royaume par sa Ceinture."),
            ("Barahir", "Père de Beren, qui sauva la vie du roi Finrod."),
            ("Finrod Felagund", "Roi de Nargothrond, qui tient sa promesse et meurt pour Beren."),
            ("Huan", "Lévrier de Valinor, qui ne parle que trois fois dans sa vie."),
            ("Celegorm et Curufin", "Fils de Fëanor, qui retiennent Lúthien prisonnière."),
            ("Sauron", "Lieutenant de Morgoth, maître de l'Île des Loups-Garous."),
            ("Carcharoth", "Le plus grand loup jamais né, nourri par Morgoth pour tuer Huan."),
        ],
        "faq": [
            ("Pourquoi Beren et Lúthien sont-ils gravés sur la tombe de Tolkien ?", "Tolkien voyait dans cette histoire un écho de son amour pour sa femme Edith. À sa mort, il fit graver « Lúthien » sous son nom ; quand il la rejoignit deux ans plus tard, on ajouta « Beren » sous le sien."),
            ("Qu'est-ce qu'un Silmaril ?", "L'un des trois joyaux forgés par Fëanor, qui contiennent la lumière des Deux Arbres de Valinor. Morgoth les a volés et les porte sur sa couronne de fer."),
            ("Comment Beren perd-il sa main ?", "En fuyant Angband, il brandit le Silmaril devant le loup Carcharoth, croyant l'effrayer. Le loup lui tranche la main d'un coup de mâchoire et avale la main avec le joyau."),
            ("Quel est le lien entre Lúthien et Arwen ?", "Arwen est une descendante de Lúthien : Elrond, son père, est l'arrière-petit-fils de Beren et Lúthien. Comme Lúthien, Arwen renonce à son immortalité par amour pour un homme, Aragorn."),
            ("Que devient le Silmaril de Beren ?", "Il passe à leur fils Dior, puis à sa petite-fille Elwing. Son époux Eärendil le porte dans le ciel, où il brille comme l'étoile du soir."),
            ("Où lire l'histoire de Beren et Lúthien ?", "Au chapitre 19 du <i>Silmarillion</i>, et dans <i>Beren et Lúthien</i> (2017), qui réunit les différentes versions écrites par Tolkien. Aragorn en chante aussi un passage dans <i>Le Seigneur des Anneaux</i>, au pied du Mont Venteux."),
        ],
        "sources": "Le Silmarillion, chapitre 19, « De Beren et de Lúthien » ; Beren et Lúthien (éd. Christopher Tolkien, 2017) ; Le Seigneur des Anneaux, « Un couteau dans le noir ».",
    },
    {
        "slug": "sauron", "title": "Sauron", "kicker": "Les trois Âges",
        "seo_title": "Sauron : toute son histoire, de Mairon à l'Œil (Tolkien)",
        "description": "L'histoire complète de Sauron selon Tolkien : Mairon serviteur d'Aulë, lieutenant de Morgoth, Annatar et les Anneaux de Pouvoir, la chute de Númenor, la Dernière Alliance et sa fin.",
        "lede": "Avant d'être un Œil de feu au sommet d'une tour, il était un artisan admiré. Voici comment Mairon, l'esprit né pour bâtir le monde, est devenu celui qui voulait l'asservir.",
        "card": "/assets/img/site/carte-sauron.webp", "card_pitch": "De Mairon, l'artisan admiré, à l'Œil de Mordor.",
        "youtube": "PbWE4yIYC0g", "duration": "PT13M17S", "minutes": 13, "upload": "2026-11-26T09:00:05-08:00",
        "src": "sauron.md", "img_dir": "/assets/img/sauron/", "hero": "hero", "hero_alt": "Une main noire tient l'Anneau Unique devant les flammes",
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "« Akallabêth » (Númenor) et « Les Anneaux de Pouvoir et le Troisième Âge »."),
                  ("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "La fin de Sauron, et ses appendices sur les Âges précédents."),
                  ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "Le Second Âge, Galadriel et l'histoire des Anneaux.")],
        "essentiel": [
            "Sauron est d'abord Mairon, « l'Admirable », un Maia au service d'Aulë le forgeron. Séduit par Melkor (Morgoth), il devient son lieutenant au Premier Âge.",
            "Au Second Âge, sous le nom d'Annatar, il aide les forgerons d'Eregion à créer les Anneaux de Pouvoir, puis forge en secret l'Anneau Unique dans la Montagne du Destin.",
            "Captif volontaire à Númenor, il en devient le conseiller et pousse le roi Ar-Pharazôn à attaquer les Valar : l'île est engloutie et Sauron perd sa belle apparence.",
            "Vaincu par la Dernière Alliance, il perd l'Anneau qu'Isildur lui prend. Il revient au Troisième Âge comme le Nécromancien, puis l'Œil de Mordor, et disparaît quand l'Anneau est détruit.",
        ],
        "personnages": [
            ("Sauron", "Aussi appelé Mairon, Annatar, le Nécromancien, l'Œil. Maia devenu Seigneur des Ténèbres."),
            ("Morgoth", "Melkor, le premier Seigneur des Ténèbres, maître de Sauron."),
            ("Aulë", "Le Vala forgeron, premier maître de Mairon."),
            ("Celebrimbor", "Seigneur des forgerons d'Eregion, petit-fils de Fëanor, créateur des Trois Anneaux."),
            ("Ar-Pharazôn", "Dernier roi de Númenor, qui ramène Sauron captif dans son île."),
            ("Élendil et Gil-galad", "Rois des Hommes et des Elfes, chefs de la Dernière Alliance."),
            ("Isildur", "Fils d'Élendil, qui prend l'Anneau et refuse de le détruire."),
            ("Gandalf", "L'un des cinq Istari, qui découvre le retour de Sauron à Dol Guldur."),
            ("Frodon et Gollum", "Le porteur de l'Anneau, et celui qui le fait tomber dans le feu."),
        ],
        "faq": [
            ("Qui était Sauron avant de devenir le Seigneur des Ténèbres ?", "Un Maia, un esprit de la création, nommé Mairon, « l'Admirable ». Il servait Aulë, le forgeron des Valar, avant d'être séduit par Melkor."),
            ("Sauron et Morgoth sont-ils la même personne ?", "Non. Morgoth (Melkor) est le premier Seigneur des Ténèbres, l'un des Valar. Sauron n'est que son lieutenant au Premier Âge ; il ne devient le grand ennemi qu'après la chute de Morgoth, au Second Âge."),
            ("Qui a forgé les Anneaux de Pouvoir ?", "Les forgerons elfes d'Eregion, menés par Celebrimbor, avec l'aide d'Annatar, c'est-à-dire Sauron. Celebrimbor forge seul les Trois Anneaux des Elfes. Sauron forge seul l'Anneau Unique, en Mordor."),
            ("Pourquoi Sauron est-il représenté comme un Œil ?", "Depuis la chute de Númenor, il ne peut plus prendre de belle apparence. Dans <i>Le Seigneur des Anneaux</i>, on ne le voit jamais : il est perçu comme un Œil sans paupière, l'image de son regard qui fouille le monde à la recherche de l'Anneau. Mais dans les livres, l'Œil est surtout un symbole : Sauron a bien un corps (Gollum parle de sa main noire à qui il manque un doigt). L'œil enflammé posé au sommet de la tour est une image des films."),
            ("Comment Sauron est-il vaincu ?", "Deux fois. À la fin du Second Âge, Isildur lui tranche le doigt qui porte l'Anneau. À la fin du Troisième Âge, l'Anneau est détruit dans la Montagne du Destin, et Sauron disparaît pour toujours."),
            ("Où lire l'histoire de Sauron ?", "Dans <i>Le Silmarillion</i> (« Akallabêth » et « Les Anneaux de Pouvoir et le Troisième Âge »), dans <i>Le Seigneur des Anneaux</i> et ses appendices, et dans <i>Contes et légendes inachevés</i>."),
        ],
        "sources": "Le Silmarillion (Valaquenta, « Akallabêth », « Les Anneaux de Pouvoir et le Troisième Âge ») ; Le Seigneur des Anneaux et ses appendices ; Contes et légendes inachevés.",
    },
    {
        "slug": "galadriel", "title": "Galadriel", "kicker": "Les trois Âges",
        "seo_title": "Galadriel : toute son histoire, de Valinor à l'Anneau (Tolkien)",
        "description": "L'histoire complète de Galadriel selon Tolkien : la lumière des Deux Arbres, la révolte des Noldor, Nenya et la Lothlórien, l'épreuve de l'Anneau et le dernier navire.",
        "lede": "Plus vieille que le soleil et la lune, elle a combattu Sauron pendant des milliers d'années. Un jour, on lui a tendu l'Anneau Unique, et elle a été tentée. Voici toute l'histoire de Galadriel.",
        "card": "/assets/img/site/carte-galadriel.webp", "card_pitch": "Plus vieille que le soleil et la lune, de Valinor au dernier navire.",
        "youtube": "INv3MWFLKsg", "duration": "PT9M5S", "minutes": 9, "upload": "2026-11-29T09:00:05-08:00",
        "src": "galadriel.md", "img_dir": "/assets/img/galadriel/", "hero": "hero", "hero_alt": "Un forgeron elfe tient trois anneaux brillants",
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "Les chapitres de la Lothlórien et le Miroir de Galadriel."),
                  ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "« Histoire de Galadriel et de Celeborn »."),
                  ("Le Silmarillion", "le+silmarillion+tolkien", "La révolte des Noldor et le Premier Âge.")],
        "essentiel": [
            "Galadriel est une princesse des Noldor, fille de Finarfin, née à Valinor à la lumière des Deux Arbres, avant le Soleil et la Lune.",
            "Elle quitte Valinor avec la révolte de Fëanor, sans prêter son serment, traverse la glace du Helcaraxë, puis vit à Doriath auprès de la reine Melian, où elle épouse Celeborn.",
            "Au Second Âge, elle se méfie d'Annatar (Sauron) et reçoit Nenya, l'un des Trois Anneaux des Elfes, grâce auquel elle protège la Lothlórien.",
            "Quand Frodon lui offre l'Anneau Unique, elle refuse : elle « passe l'épreuve ». À la fin du Troisième Âge, elle reprend la mer vers l'Ouest depuis les Havres Gris.",
        ],
        "personnages": [
            ("Galadriel", "Princesse des Noldor, la Dame de la Lórien. Porteuse de Nenya."),
            ("Celeborn", "Elfe de Doriath, son époux."),
            ("Finarfin", "Son père, fils du roi Finwë."),
            ("Fëanor", "Son oncle, créateur des Silmarils, meneur de la révolte des Noldor."),
            ("Finrod", "Son frère, roi de Nargothrond, mort pour sauver Beren."),
            ("Melian", "Reine de Doriath, une Maia, qui l'instruit."),
            ("Celebrimbor", "Forgeron d'Eregion, qui lui confie Nenya."),
            ("Frodon et Gimli", "Le porteur de l'Anneau qu'elle refuse, et le nain à qui elle offre trois cheveux."),
        ],
        "faq": [
            ("Quel âge a Galadriel ?", "Elle est née à Valinor au temps des Deux Arbres, avant que le Soleil et la Lune n'existent. Au moment du <i>Seigneur des Anneaux</i>, elle a plusieurs milliers d'années : elle est l'une des plus anciennes Elfes encore présentes en Terre du Milieu."),
            ("Pourquoi Galadriel a-t-elle quitté Valinor ?", "Par désir de voir les terres de l'Est et d'y régner sur un royaume à elle. Elle part avec la révolte de Fëanor, mais sans prêter son serment."),
            ("Quel anneau porte Galadriel ?", "Nenya, l'Anneau de Diamant, aussi appelé l'Anneau de l'Eau. C'est l'un des Trois Anneaux des Elfes, forgés par Celebrimbor sans l'intervention de Sauron."),
            ("Pourquoi Galadriel refuse-t-elle l'Anneau Unique ?", "Elle sait qu'avec lui elle deviendrait une reine adorée et crainte, aussi terrible que Sauron. Elle refuse en sachant ce qu'elle perd : si l'Anneau est détruit, Nenya perd son pouvoir et la Lothlórien s'efface."),
            ("Pourquoi Galadriel donne-t-elle trois cheveux à Gimli ?", "Gimli n'ose lui demander qu'un seul cheveu ; touchée par sa courtoisie, elle lui en donne trois. Selon certains récits, elle avait autrefois refusé une mèche à Fëanor lui-même."),
            ("Où lire l'histoire de Galadriel ?", "Dans <i>Le Seigneur des Anneaux</i> (la Lothlórien), dans <i>Le Silmarillion</i> et surtout dans <i>Contes et légendes inachevés</i>, qui contient une « Histoire de Galadriel et de Celeborn »."),
        ],
        "sources": "Le Seigneur des Anneaux (livre II, chapitres 6 à 8) ; Le Silmarillion ; Contes et légendes inachevés, « Histoire de Galadriel et de Celeborn ».",
    },
    {
        "slug": "gollum", "title": "Gollum", "kicker": "Troisième Âge",
        "seo_title": "Gollum : toute son histoire, de Sméagol à la Montagne du Destin (Tolkien)",
        "description": "L'histoire complète de Gollum selon Tolkien : Sméagol et Déagol, le meurtre, cinq siècles sous les Monts Brumeux, Bilbon, la traque, Frodon et la Montagne du Destin. Avant le film La Traque de Gollum (The Hunt for Gollum).",
        "lede": "Avant d'être Gollum, il avait un nom, une famille et une rivière. Voici comment Sméagol est devenu la créature du lac souterrain, et pourquoi, sans lui, l'Anneau n'aurait jamais été détruit.",
        "card": "/assets/img/site/carte-gollum.webp", "card_pitch": "De Sméagol, au bord du fleuve, au feu de la Montagne du Destin.",
        "youtube": "Gm_6GIZzn7c", "duration": "PT11M27S", "minutes": 11, "upload": "2026-12-23T18:00:00+01:00",
        "src": "gollum.md", "img_dir": "/assets/img/gollum/", "hero": "hero", "hero_alt": "Gollum accroupi dans l'ombre au bord d'un lac souterrain, un anneau d'or au creux de la main",
        "books": [("Le Hobbit", "le+hobbit+tolkien", "Le jeu des énigmes avec Bilbon, au chapitre 5."),
                  ("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "« L'Ombre du passé », puis le voyage avec Frodon et Sam."),
                  ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "« La traque de l'Anneau » : Gollum au Mordor.")],
        "essentiel": [
            "Gollum s'appelait Sméagol. Il appartenait aux Forts, un peuple apparenté aux Hobbits, qui vivait au bord de l'Anduin.",
            "Vers 2463 du Troisième Âge, il tue son ami Déagol, qui vient de trouver l'Anneau Unique dans le fleuve, puis se réfugie sous les Monts Brumeux, où il vit près de cinq cents ans.",
            "En 2941, Bilbon trouve l'Anneau et gagne le jeu des énigmes. Gollum part à sa recherche, est capturé au Mordor, où il révèle à Sauron le nom de « Sacquet », puis par Aragorn.",
            "Il guide Frodon et Sam jusqu'au Mordor, puis, le 25 mars 3019, arrache l'Anneau au doigt de Frodon et tombe avec lui dans la Crevasse du Destin.",
        ],
        "personnages": [
            ("Sméagol / Gollum", "Porteur de l'Anneau pendant près de cinq siècles."),
            ("Déagol", "Son ami, qui trouve l'Anneau dans l'Anduin."),
            ("Bilbon Sacquet", "Le hobbit qui trouve l'Anneau sous la montagne et épargne Gollum."),
            ("Gandalf", "Le magicien qui reconstitue l'histoire de l'Anneau en interrogeant Gollum."),
            ("Aragorn", "Le rôdeur qui traque et capture Gollum près des Marais Morts."),
            ("Frodon et Sam", "Les hobbits que Gollum guide jusqu'au Mordor."),
            ("Sauron", "Le Seigneur des Ténèbres, qui le fait torturer pour apprendre où est l'Anneau."),
            ("Arachne", "L'araignée géante vers laquelle Gollum conduit les hobbits."),
        ],
        "faq": [
            ("Gollum est-il un Hobbit ?", "Presque. Il appartenait aux Forts, l'une des trois branches dont descendent les Hobbits. Gandalf le dit lui-même à Frodon : son peuple était apparenté aux Hobbits."),
            ("Pourquoi s'appelle-t-il Gollum ?", "À cause du bruit de gorge qu'il faisait sans cesse, « gollum ». Son vrai nom est Sméagol."),
            ("Combien de temps Gollum a-t-il eu l'Anneau ?", "Près de cinq cents ans, de son meurtre de Déagol, vers 2463 du Troisième Âge, à sa rencontre avec Bilbon en 2941. L'Anneau prolonge sa vie bien au-delà de celle de son peuple."),
            ("Que raconte le film La Traque de Gollum (The Hunt for Gollum) ?", "Le film, annoncé en France pour le 15 décembre 2027 sous le titre provisoire <i>Le Seigneur des Anneaux : La Traque de Gollum</i>, raconte la traque de Gollum avant le départ de Frodon. Dans les livres, c'est Aragorn qui le capture près des Marais Morts en 3017, pour que Gandalf puisse l'interroger."),
            ("Gollum est-il un méchant ?", "Il est surtout la plus grande victime de l'Anneau. Il trahit Frodon, mais c'est grâce à lui que l'Anneau est détruit : Gandalf avait prédit qu'il avait encore un rôle à jouer."),
            ("Où lire l'histoire de Gollum ?", "Dans <i>Le Hobbit</i> (chapitre 5), dans <i>Le Seigneur des Anneaux</i>, notamment « L'Ombre du passé » et les livres IV et VI, et dans <i>Contes et légendes inachevés</i> (« La traque de l'Anneau »)."),
        ],
        "sources": "Le Hobbit, chapitre 5 ; Le Seigneur des Anneaux (« L'Ombre du passé », livres IV et VI, appendice B) ; Contes et légendes inachevés, « La traque de l'Anneau ».",
    },
]

# Carte du voyage de Túrin : coordonnées dans l'espace 1902 px de la carte peinte,
# recadrée sur x 660-1400, y 60-440.
from new_stories import NEW_STORIES, NEW_H1, NEW_ABOUT_2, NEW_CLUSTERS
_sleep = [x for x in STORIES if not x.get("slug")]
STORIES = [x for x in STORIES if x.get("slug")] + NEW_STORIES + _sleep
H1_SUB = {'les-enfants-de-hurin': 'le résumé complet de la légende', 'beren-et-luthien': 'le résumé complet de la légende', 'sauron': "toute son histoire, de Mairon à l'Œil", 'galadriel': "toute son histoire, de Valinor à l'Anneau", 'gollum': 'toute son histoire, de Sméagol à la Montagne du Destin'}

META = {'/': ("Les Chroniques d'Arda : les légendes de Tolkien", 'Les grandes légendes de Tolkien racontées et expliquées, en vidéo et à lire : Húrin, Beren et Lúthien, Sauron, Galadriel, Gollum… avec des cartes.'), '/histoires/les-enfants-de-hurin/': ('Les Enfants de Húrin : résumé complet avec carte', 'Résumé complet des Enfants de Húrin : la malédiction de Morgoth, Beleg, Nargothrond, le dragon Glaurung et Nienor, carte à l\'appui.'), '/histoires/beren-et-luthien/': ('Beren et Lúthien : résumé complet de la légende', "Résumé complet de Beren et Lúthien : l'anneau de Finrod, Huan, Sauron vaincu, le Silmaril arraché à Morgoth et le choix de Lúthien."), '/histoires/sauron/': ("Sauron : toute son histoire, de Mairon à l'Œil", "L'histoire complète de Sauron : Mairon, lieutenant de Morgoth, Annatar et les Anneaux, la chute de Númenor, la Dernière Alliance et sa fin."), '/histoires/galadriel/': ("Galadriel (Seigneur des Anneaux) : toute son histoire", "L'histoire complète de Galadriel selon Tolkien : les Deux Arbres, la révolte des Noldor, Nenya, la Lórien et le refus de l'Anneau."), '/histoires/gollum/': ("Gollum : toute son histoire avant La Traque de Gollum", "L'histoire de Gollum : Sméagol, le Mordor, la traque d'Aragorn, Frodon. Ce que racontent les livres avant le film La Traque de Gollum (2027)."), '/glossaire/morgoth/': ('Morgoth (Melkor) : le premier Seigneur des Ténèbres', 'Qui est Morgoth (Melkor) chez Tolkien : la discorde des Ainur, les Deux Arbres, le vol des Silmarils, Angband et sa chute dans le Vide.'), '/glossaire/feanor/': ('Fëanor : le créateur des Silmarils chez Tolkien', "Qui est Fëanor dans Le Silmarillion : les Silmarils, le serment, le massacre d'Alqualondë, les navires de Losgar et sa mort au Beleriand."), '/glossaire/silmarils/': ('Les Silmarils : les joyaux de Fëanor et leur destin', 'Que sont les Silmarils de Tolkien : les joyaux de Fëanor, leur vol par Morgoth, et leur destin dans le ciel, la terre et la mer.'), '/glossaire/anneaux-de-pouvoir/': ('Les Anneaux de Pouvoir : qui les a forgés et portés', "Les Anneaux de Pouvoir de Tolkien : les Trois, les Sept, les Neuf et l'Unique. Qui les a forgés, qui les porte, ce qu'ils deviennent."), '/glossaire/numenor/': ("Númenor : l'histoire de l'île engloutie de Tolkien", "L'histoire de Númenor : l'île offerte aux Hommes, Sauron conseiller d'Ar-Pharazôn, l'engloutissement, et l'origine d'Aragorn."), '/glossaire/nazgul/': ('Les Nazgûl : qui sont les Neuf Cavaliers Noirs ?', "Qui sont les Nazgûl : neuf rois asservis par Sauron, le Roi-Sorcier d'Angmar, Minas Morgul, la traque de Frodon et leur fin."), '/glossaire/gandalf/': ('Gandalf : qui est vraiment le magicien gris ?', "Qui est Gandalf : Olórin le Maia, l'un des cinq Istari, porteur de l'Anneau de Feu, mort face au Balrog et revenu en Gandalf le Blanc."), '/glossaire/saroumane/': ('Saroumane : comment le chef des magiciens a trahi', "L'histoire de Saroumane : chef des Istari, seigneur d'Orthanc, piégé par le palantír, vaincu par les Ents, tué dans la Comté."), '/glossaire/derniere-alliance/': ('La Dernière Alliance des Elfes et des Hommes', "La Dernière Alliance des Elfes et des Hommes : Dagorlad, le siège de Barad-dûr, le duel contre Sauron, Isildur et l'Anneau."), '/guides/par-ou-commencer-tolkien/': ("Par où commencer Tolkien ? L'ordre de lecture", 'Dans quel ordre lire Tolkien : Le Hobbit, Le Seigneur des Anneaux, Les Enfants de Húrin, Le Silmarillion… avec les traductions françaises.'), '/chronologie-des-ages/': ('Chronologie de Tolkien : les Âges de la Terre du Milieu', "La chronologie de Tolkien Âge par Âge : les Années des Arbres, Morgoth, Númenor, les Anneaux et la Guerre de l'Anneau, avec les dates clés."), '/glossaire/': ('Glossaire de Tolkien : les noms expliqués', "Les noms de l'univers de Tolkien expliqués simplement : Morgoth, Fëanor, Silmarils, Valar, Nazgûl, Gandalf… avec des fiches illustrées."), '/a-propos/': ("À propos des Chroniques d'Arda", "Qui sont Les Chroniques d'Arda : nos sources (les livres de Tolkien), notre méthode, et ce qui est fait avec l'IA sur la chaîne et le site.")}
META.update({
 "/glossaire/valar/": ("Les Valar : les quatorze puissances d'Arda (Tolkien)", "Les quatorze Valar de Tolkien un par un : Manwë, Varda, Ulmo, Aulë, Yavanna, Mandos, Nienna, Oromë, Tulkas, Irmo, Estë, Vairë, Vána et Nessa."),
 "/glossaire/maiar/": ("Les Maiar : Gandalf, Sauron, Melian et les autres", "Qui sont les Maiar de Tolkien : Eönwë, Ossë, Uinen, Melian, Arien, Tilion, les cinq magiciens, Sauron et les Balrogs."),
 "/glossaire/balrogs/": ("Les Balrogs : les démons de feu de Morgoth", "Qui sont les Balrogs : des Maiar de feu passés à Morgoth, Gothmog, Ecthelion et Glorfindel, le Fléau de Durin et le combat de Gandalf."),
 "/glossaire/gondolin/": ("Gondolin : la cité cachée et sa chute (Tolkien)", "L'histoire de Gondolin : la cité cachée de Turgon, Tuor et Idril, la trahison de Maeglin, l'assaut des dragons et la fuite d'Eärendil."),
 "/glossaire/earendil/": ("Eärendil : le marin devenu l'étoile du soir", "L'histoire d'Eärendil : fils de Tuor et d'Idril, il traverse la mer avec un Silmaril, obtient l'aide des Valar et devient l'étoile du soir."),
 "/lieux/mordor/": ("Mordor : signification, lieux et histoire du pays de Sauron", "Mordor veut dire « Pays Noir ». Où il se trouve, pourquoi Sauron s'y installe, la Porte Noire, Barad-dûr, la Montagne du Destin : l'essentiel."),
 "/personnages/celebrimbor/": ("Celebrimbor : le forgeron des Anneaux trahi par Sauron", "Qui est Celebrimbor : petit-fils de Fëanor, forgeron d'Eregion, il forge les Anneaux avec Annatar, cache les Trois et meurt sous les coups de Sauron."),
 "/personnages/fingolfin/": ("Fingolfin : le roi elfe qui a défié Morgoth en duel", "Qui est Fingolfin : fils de Finwë, demi-frère de Fëanor, il traverse le Helcaraxë, devient Haut-Roi des Noldor et blesse Morgoth sept fois en duel."),
 "/glossaire/musique-des-ainur/": ("La Musique des Ainur : la création selon Tolkien", "L'Ainulindalë expliqué : Ilúvatar, les Ainur et la Grande Musique, la discorde de Melkor, la Vision, et les Valar Manwë, Varda, Ulmo, Aulë."),
})
ABOUT = {'les-enfants-de-hurin': ('Les Enfants de Húrin', 'des Enfants de Húrin'), 'beren-et-luthien': ('Beren et Lúthien', 'de Beren et Lúthien'), 'sauron': ('Sauron', "de l'histoire de Sauron"), 'galadriel': ('Galadriel', "de l'histoire de Galadriel"), 'gollum': ('Gollum', "de l'histoire de Gollum"), 'morgoth': ('Morgoth', ''), 'feanor': ('Fëanor', ''), 'silmarils': ('les Silmarils', ''), 'anneaux-de-pouvoir': ('les Anneaux de Pouvoir', ''), 'numenor': ('Númenor', ''), 'balrogs': ('les Balrogs', ''), 'gondolin': ('Gondolin', ''), 'earendil': ('Eärendil', ''), 'musique-des-ainur': ('la Musique des Ainur', ''), 'valar': ('les Valar', ''), 'maiar': ('les Maiar', ''), 'nazgul': ('les Nazgûl', ''), 'gandalf': ('Gandalf', ''), 'saroumane': ('Saroumane', ''), 'derniere-alliance': ('la Dernière Alliance', '')}
H1_SUB.update(NEW_H1)
for _k, _v in NEW_ABOUT_2.items():
    ABOUT[_k] = (ABOUT.get(_k, (_k, ""))[0], _v)

OG = {}
import hashlib
ASSET_V = {k: hashlib.md5(open(os.path.join(ROOT, f), "rb").read()).hexdigest()[:8] for k, f in (("css", "assets/css/style.css"), ("js", "assets/js/site.js"))}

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


ORG = {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org", "name": "Les Chroniques d'Arda",
       "url": SITE + "/", "logo": SITE + "/assets/img/site/logo-512.png", "email": "contact@chroniquesdarda.fr",
       "description": "Chaîne YouTube et site francophones qui racontent et expliquent les légendes de J.R.R. Tolkien, avec des cartes des voyages.",
       "sameAs": [YT, "https://www.tiktok.com/@chroniquesdarda", "https://www.instagram.com/leschroniquesdarda/", "https://www.facebook.com/profile.php?id=61597556481162"]}


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'


def crumbs_nav(items):
    parts = [f'<a href="{u}">{html.escape(n)}</a>' for n, u in items[:-1]] + [f'<span aria-current="page">{html.escape(items[-1][0])}</span>']
    return '<nav class="crumbs" aria-label="Fil d\'Ariane">' + ' <span aria-hidden="true">›</span> '.join(parts) + '</nav>'


def crumbs(items):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]})


def head(title, desc, path, image, extra=""):
    extra = ld(ORG) + extra
    if path in META:
        title = META[path][0]
        desc = META[path][1] or desc
    image = OG.get(path, image)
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
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b2436">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="/assets/css/style.css?v={ASSET_V['css']}">
{extra}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top">
  <a class="brand" href="/"><img src="/assets/img/site/logo-512.png" alt="" width="36" height="36"><span>Les Chroniques d'Arda</span></a>
  <nav aria-label="Navigation principale">
    <a href="/histoires/">Récits</a>
    <a href="/personnages/">Personnages</a>
    <a href="/questions/">Questions</a>
    <a href="/guides/">Guides</a>
    <a href="/chronologie-des-ages/">Chronologie</a>
    <a href="/podcast/">Podcast</a>
  </nav>
</header>
"""


def foot():
    rec = "".join(f'<li><a href="/histoires/{x["slug"]}/">{html.escape(x["title"])}</a></li>' for x in STORIES if x.get("slug"))
    from lore_data import FICHES
    fic = "".join(f'<li><a href="/glossaire/{f["slug"]}/">{html.escape(f["name"])}</a></li>' for f in FICHES)
    return f"""<footer class="foot">
  <div class="foot-in">
    <div class="foot-id">
      <p class="foot-brand"><img src="/assets/img/site/logo-512.png" alt="" width="40" height="40" loading="lazy"> Les Chroniques d'Arda</p>
      <p>Les légendes de Tolkien racontées et expliquées, carte à l'appui. Une vidéo et un récit écrit par légende, d'après les livres.</p>
      <p><a class="btn" href="{YT}?sub_confirmation=1" rel="noopener">S'abonner sur YouTube</a></p>
    </div>
    <nav class="foot-col" aria-label="Les récits"><p class="foot-h">Les récits</p><ul><li><a href="/univers/seigneurs-des-tenebres/">Les Seigneurs des Ténèbres</a></li><li><a href="/univers/grandes-legendes/">Les grandes légendes</a></li><li><a href="/univers/heros-et-sages/">Les héros et les sages</a></li>{rec}</ul></nav>
    <nav class="foot-col" aria-label="Comprendre Tolkien"><p class="foot-h">Comprendre Tolkien</p><ul>
      <li><a href="/guides/par-ou-commencer-tolkien/">Livres de Tolkien : liste et ordre</a></li>
      <li><a href="/lieux/carte-terre-du-milieu/">Carte de la Terre du Milieu</a></li>
      <li><a href="/chronologie-des-ages/">Chronologie des Âges</a></li>
      <li><a href="/glossaire/">Glossaire</a></li>
      <li><a href="/guides/anneaux-de-pouvoir-saison-3-ce-que-disent-les-livres/">Anneaux de Pouvoir saison 3 : les livres</a></li>
      <li><a href="/questions/">Les questions sur Tolkien</a></li>
      <li><a href="/personnages/">Les personnages</a></li>
      <li><a href="/lieux/">Les lieux de la Terre du Milieu</a></li>
      <li><a href="/genealogie/maison-de-finwe/">Arbre de la maison de Finwë</a></li>
      <li><a href="/genealogie/elrond-et-aragorn/">Arbre d'Elrond à Aragorn</a></li>{fic}</ul></nav>
    <nav class="foot-col" aria-label="La chaîne"><p class="foot-h">Nous suivre</p><ul>
      <li><a href="{YT}" rel="noopener">YouTube</a></li>
      <li><a href="https://www.tiktok.com/@chroniquesdarda" rel="noopener">TikTok</a></li>
      <li><a href="https://www.instagram.com/leschroniquesdarda/" rel="noopener">Instagram</a></li>
      <li><a href="https://www.facebook.com/profile.php?id=61597556481162" rel="noopener">Facebook</a></li>
      <li><a href="/podcast/">Le podcast</a> ({podcast_links(", ")})</li>
      <li><a href="mailto:contact@chroniquesdarda.fr">contact@chroniquesdarda.fr</a></li>
      <li><a href="/guides/idees-cadeaux-tolkien/">Idées cadeaux Seigneur des Anneaux</a></li>
      <li><a href="/a-propos/">À propos</a></li>
      <li><a href="/a-propos/#methode">Notre méthode</a></li>
      <li><a href="/mentions-legales/">Mentions légales</a></li></ul></nav>
  </div>
  <p class="foot-legal small">Site de passionné, indépendant, non affilié au Tolkien Estate, à Middle-earth Enterprises, à Warner Bros. ni à Amazon. Résumés et commentaires rédigés avec nos propres mots : ce site ne reproduit pas les livres de Tolkien. Illustrations générées par IA, cartes et textes originaux.
  Les liens vers Amazon sont des liens affiliés : la chaîne touche une petite commission sur les achats éligibles, sans surcoût pour vous.</p>
</footer>
<script src="/assets/js/site.js?v={ASSET_V['js']}" defer></script>
</body>
</html>
"""


def newsletter(source):
    return f"""<section class="letter" aria-labelledby="letter-t">
  <p class="letter-h" id="letter-t">Recevoir la prochaine chronique</p>
  <p>Un e-mail à chaque nouvelle légende, rien d'autre. Désinscription en un clic.</p>
  <form name="newsletter" method="POST" action="/api/newsletter">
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
    from PIL import Image as _I
    w0, h0 = _I.open(os.path.join(ROOT, img_fix(f"{d}{name}-1600.webp").strip("/"))).size
    if h0 > w0:
        return (f'<figure class="tall"><img src="{d}{name}-1600.webp" srcset="{d}{name}-800.webp 800w, {d}{name}-1600.webp {w0}w" '
                f'sizes="(max-width: 700px) 100vw, 34rem" width="{w0}" height="{h0}" alt="{html.escape(alt)}" loading="lazy" decoding="async">'
                f'<figcaption>{html.escape(cap)}</figcaption></figure>')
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


AUTOLINK = [
    ("Anneaux de Pouvoir", "/glossaire/anneaux-de-pouvoir/"), ("Dernière Alliance", "/glossaire/derniere-alliance/"),
    ("Silmarils", "/glossaire/silmarils/"), ("Silmaril", "/glossaire/silmarils/"), ("Morgoth", "/glossaire/morgoth/"),
    ("Fëanor", "/glossaire/feanor/"), ("Númenor", "/glossaire/numenor/"), ("Nazgûl", "/glossaire/nazgul/"),
    ("Gandalf", "/glossaire/gandalf/"), ("Saroumane", "/glossaire/saroumane/"), ("Valar", "/glossaire/valar/"), ("Maiar", "/glossaire/maiar/"), ("Melian", "/glossaire/maiar/"),
    ("Gollum", "/histoires/gollum/"), ("Galadriel", "/histoires/galadriel/"), ("Lúthien", "/histoires/beren-et-luthien/"),
    ("Sauron", "/histoires/sauron/"), ("Finwë", "/personnages/finwe/"), ("Fingolfin", "/personnages/fingolfin/"), ("Finarfin", "/personnages/finarfin/"),
    ("Fingon", "/personnages/fingon/"), ("Turgon", "/personnages/turgon/"), ("Finrod", "/personnages/finrod/"), ("Celebrimbor", "/personnages/celebrimbor/"),
    ("Idril", "/personnages/idril/"), ("Tuor", "/personnages/tuor/"), ("Dior", "/personnages/dior/"), ("Elwing", "/personnages/elwing/"),
    ("Elros", "/personnages/elros/"), ("Elrond", "/personnages/elrond/"), ("Aragorn", "/personnages/aragorn/"), ("Glorfindel", "/questions/qui-est-glorfindel/"), ("Arwen", "/questions/pourquoi-arwen-devient-mortelle/"),
    ("Fondcombe", "/lieux/fondcombe/"), ("Minas Tirith", "/lieux/minas-tirith/"), ("Mordor", "/lieux/mordor/"), ("Moria", "/lieux/la-moria/"),
    ("Khazad-dûm", "/lieux/la-moria/"), ("Fangorn", "/lieux/fangorn/"), ("la Comté", "/lieux/la-comte/"),
    ("Lothlórien", "/lieux/la-lorien/"), ("la Lórien", "/lieux/la-lorien/"), ("Havres Gris", "/lieux/les-havres-gris/"), ("Isengard", "/lieux/isengard/"),
    ("Erebor", "/lieux/erebor/"), ("Montagne Solitaire", "/lieux/erebor/"),
]


def autolink(paras, self_path):
    """Relie la première mention de chaque nom à sa fiche (une seule fois par page, jamais vers la page elle-même)."""
    done = {self_path}
    for term, url in AUTOLINK:
        if url in done:
            continue
        for i, p in enumerate(paras):
            if not p.startswith("<p>"):
                continue
            # découpe hors balises et hors liens existants
            parts = re.split(r"(<a [^>]*>.*?</a>|<[^>]+>)", p)
            hit = False
            for j, part in enumerate(parts):
                if part.startswith("<"):
                    continue
                m = re.search(r"(?<![\wÀ-ÿ])" + re.escape(term) + r"(?![\wÀ-ÿ])", part)
                if m:
                    parts[j] = part[:m.start()] + f'<a href="{url}">{term}</a>' + part[m.end():]
                    hit = True
                    break
            if hit:
                paras[i] = "".join(parts)
                done.add(url)
                break
    return paras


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
    out = autolink(out, f"/histoires/{story['slug']}/")
    return "\n".join(out), toc


def strip_tags(t):
    return re.sub(r"<[^>]+>", "", t)


def faq_html(items, hid="faq", sujet=""):
    qa = "".join(f'<div class="qa"><h3>{html.escape(q)}</h3><p>{r}</p></div>' for q, r in items)
    h = "Questions fréquentes" + (f" sur {html.escape(sujet)}" if sujet else "")
    return f'<section class="faq" aria-labelledby="{hid}"><h2 id="{hid}">{h}</h2>{qa}</section>'


def faq_ld(items):
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(r)}} for q, r in items]})


def article(story):
    body, toc = render_body(story)
    path = f"/histoires/{story['slug']}/"
    hero = story["img_dir"] + story["hero"]
    yt = story["youtube"]
    lds = [
        {"@context": "https://schema.org", "@type": "Article", "headline": story["seo_title"], "description": story["description"],
         "image": SITE + hero + "-1600.webp", "inLanguage": "fr", "datePublished": DATE_BUILD, "dateModified": DATE_BUILD,
         "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path,
         "about": [{"@type": "Book", "name": n, "author": {"@type": "Person", "name": "J.R.R. Tolkien"}} for n, _, _ in story["books"]]},
    ]
    if yt:
        lds.append({"@context": "https://schema.org", "@type": "VideoObject", "name": story["title"] + " : l'histoire complète", "description": story["description"],
         "thumbnailUrl": SITE + story["img_dir"] + "video-poster.webp", "uploadDate": story["upload"], "duration": story["duration"],
         "embedUrl": f"https://www.youtube-nocookie.com/embed/{yt}", "contentUrl": f"https://www.youtube.com/watch?v={yt}"})
    srcmd = open(os.path.join(ROOT, "_src", story["src"]), encoding="utf-8").read()
    imgs = [{"@type": "ImageObject", "url": SITE + hero + "-1600.webp", "caption": story["hero_alt"]}]
    imgs += [{"@type": "ImageObject", "url": SITE + story["img_dir"] + n + "-1600.webp", "caption": c}
             for n, a, c in re.findall(r"\[\[img:([^|]+)\|([^|]+)\|([^\]]+)\]\]", srcmd)]
    lds[0]["image"] = imgs
    extra = "".join(ld(x) for x in lds) + crumbs([("Accueil", "/"), ("Les récits", "/histoires/"), (story["title"], path)])
    if story.get("faq"):
        extra += faq_ld(story["faq"])
    toc_html = "".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in toc)
    if story.get("personnages"):
        toc_html += '<li><a href="#personnages">Les personnages</a></li>'
    if story.get("faq"):
        toc_html += '<li><a href="#faq">Questions fréquentes</a></li>'
    books = "".join(f'<li><a href="{amazon(q)}" rel="sponsored noopener">{html.escape(n)}</a><span>{html.escape(w)}</span></li>' for n, q, w in story["books"])
    others = "".join(card(s) for s in STORIES if s.get("slug") != story["slug"])
    ess = ""
    if story.get("essentiel"):
        ess = f'<aside class="essentiel" aria-labelledby="ess-t"><h2 id="ess-t">L\'essentiel sur {html.escape(ABOUT[story["slug"]][0])}</h2><ul>' + "".join(f"<li>{x}</li>" for x in story["essentiel"]) + "</ul></aside>"
    pers = ""
    if story.get("personnages"):
        pers = f'<section class="cast" aria-labelledby="personnages"><h2 id="personnages">Les personnages {html.escape(ABOUT[story["slug"]][1])}</h2><dl>' + "".join(
            f"<dt>{html.escape(n)}</dt><dd>{html.escape(d)}</dd>" for n, d in story["personnages"]) + "</dl></section>"
    faq = faq_html(story["faq"], sujet=ABOUT[story["slug"]][0]) if story.get("faq") else ""
    src = f'<p class="sources small">Sources : {html.escape(story["sources"])}</p>' if story.get("sources") else ""
    pod = (f'\n    <p class="yt-alt small">🎧 À écouter aussi en podcast : {podcast_links()} (<a href="/podcast/">tous les épisodes</a>).</p>'
           if story["slug"] in PODCAST_EP else "")
    if yt:
        watch = f"""<div class="watch">
    <button class="yt" type="button" data-yt="{yt}" aria-label="Lire la vidéo {html.escape(story['title'])} ({story['minutes']} minutes)">
      <img src="{story['img_dir']}video-poster.webp" width="1280" height="720" alt="" loading="lazy">
      <span class="play" aria-hidden="true"></span>
      <span class="yt-note">Le récit en vidéo, {story['minutes']} min. La lecture charge le lecteur YouTube.</span>
    </button>
    <p class="yt-alt small"><a href="https://www.youtube.com/watch?v={yt}" rel="noopener">Regarder sur YouTube</a> et s'abonner à la chaîne pour les prochaines légendes.</p>{pod}
  </div>"""
    else:
        watch = f'<p class="soon">La version vidéo de ce récit arrive bientôt sur <a href="{YT}" rel="noopener">la chaîne YouTube</a>. Inscrivez-vous plus bas pour être prévenu.</p>'
        if story.get("teaser"):
            tn, tp, ty, tw = story["teaser"]
            watch += f'\n  <p class="yt-alt">▶ En attendant, regardez <a href="https://www.youtube.com/watch?v={ty}" rel="noopener">notre récit de {html.escape(tn)} en vidéo</a>, {html.escape(tw)} (et <a href="{tp}">à lire ici</a>).</p>'
    page = head(story["seo_title"] + " | Les Chroniques d'Arda", story["description"], path, hero + "-1600.webp", extra)
    page += f"""<main id="contenu">
<article class="story">
  <header class="story-head">
    <img class="story-bg" src="{hero}-1600.webp" srcset="{hero}-800.webp 800w, {hero}-1600.webp 1600w" sizes="100vw" width="1600" height="900" alt="{html.escape(story['hero_alt'])}" fetchpriority="high">
    <div class="story-title">
      {crumbs_nav([("Accueil", "/"), ("Les récits", "/histoires/"), (story["title"], path)])}
      <p class="kicker">{html.escape(story['kicker'])}</p>
      <h1>{html.escape(story['title'])}<span class="h1-sub">{html.escape(H1_SUB.get(story['slug'], ''))}</span></h1>
      <p class="lede">{html.escape(story['lede'])}</p>
    </div>
  </header>

  {ess}

  {watch}

  <nav class="toc" aria-label="Sommaire"><p>Sommaire</p><ol>{toc_html}</ol></nav>

  <div class="prose">
{body}
  </div>

  {pers}
  {faq}
  {cluster_box(story['slug'])}

  <aside class="books" aria-labelledby="books-t">
    <h2 id="books-t">Quel livre lire sur {html.escape(ABOUT[story['slug']][0])} ?</h2>
    <ul>{books}</ul>
    <p class="small">Liens affiliés Amazon : la chaîne touche une petite commission, sans surcoût pour vous. Quelle édition choisir : <a href="/guides/seigneur-des-anneaux-quelle-edition/">Le Seigneur des Anneaux</a>, <a href="/guides/silmarillion-quelle-edition/">Le Silmarillion</a>, <a href="/guides/hobbit-quelle-edition/">Le Hobbit</a>. Pas sûr de l'ordre ? Voir <a href="/guides/par-ou-commencer-tolkien/">par où commencer Tolkien</a>.</p>
    {src}
  </aside>
</article>
{newsletter(story['slug'])}
<section class="more" aria-labelledby="more-t">
  <h2 id="more-t">Les autres légendes de Tolkien</h2>
  <div class="cards">{others}</div>
</section>
</main>
"""
    page += foot()
    write(path, page)


def card(s):
    href = f"/histoires/{s['slug']}/" if s.get("slug") else f"https://www.youtube.com/watch?v={s['youtube']}"
    kind = "Lire le récit" if s.get("slug") else "Voir la vidéo"
    rel = "" if s.get("slug") else ' rel="noopener"'
    return (f'<a class="card" href="{href}"{rel}><img src="{s["card"]}" width="960" height="540" alt="" loading="lazy" decoding="async">'
            f'<span class="card-k">{html.escape(s["kicker"])}</span><span class="card-t">{html.escape(s["title"])}</span>'
            f'<span class="card-p">{html.escape(s["card_pitch"])}</span><span class="card-a">{kind}</span></a>')


UNIVERS = [
    {"slug": "seigneurs-des-tenebres", "title": "Les Seigneurs des Ténèbres", "img": "/assets/img/morgoth/hero",
     "names": "Morgoth · Sauron · les Balrogs · les Nazgûl · Saroumane", "pitch": "Les méchants qui ont façonné la Terre du Milieu.",
     "seo": "Les méchants de Tolkien : Morgoth, Sauron, Balrogs, Nazgûl, Saroumane",
     "desc": "Tous les méchants de Tolkien racontés et expliqués : Morgoth, Sauron, les Balrogs, les Nazgûl et Saroumane, d'après Le Silmarillion et Le Seigneur des Anneaux.",
     "intro": "Avant d'être des monstres, ils étaient presque tous des êtres de lumière. Morgoth, le plus puissant des Ainur ; Sauron, son serviteur devenu maître ; les Balrogs, esprits de feu corrompus ; les Nazgûl, rois changés en spectres ; Saroumane, le plus sage des magiciens. Voici comment ils sont tombés, et ce qu'ils ont fait à la Terre du Milieu.",
     "stories": ["morgoth", "sauron", "balrogs", "nazgul", "saroumane"],
     "more": ["/questions/difference-entre-sauron-et-morgoth/", "/questions/les-balrogs-ont-ils-des-ailes/", "/questions/qui-a-forge-l-anneau-unique/", "/glossaire/anneaux-de-pouvoir/", "/glossaire/maiar/"]},
    {"slug": "grandes-legendes", "title": "Les grandes légendes", "img": "/assets/img/feanor/hero",
     "names": "Beren et Lúthien · Húrin · Fëanor · Númenor", "pitch": "Les histoires du Silmarillion, racontées et expliquées.",
     "seo": "Les grandes légendes du Silmarillion racontées et expliquées",
     "desc": "Les grands récits du Silmarillion racontés et expliqués : Beren et Lúthien, les Enfants de Húrin, Fëanor et les Silmarils, la chute de Númenor.",
     "intro": "Le Silmarillion est une mythologie entière, des Silmarils de Fëanor à l'engloutissement de Númenor. Ses plus belles légendes se lisent comme des romans : un amour plus fort que la mort, une famille maudite, un serment qui déchire tout un peuple, un royaume englouti par l'orgueil. Les voici, racontées du début à la fin.",
     "stories": ["beren-et-luthien", "les-enfants-de-hurin", "feanor", "numenor"],
     "more": ["/guides/le-silmarillion-resume-chapitre-par-chapitre/", "/glossaire/silmarils/", "/glossaire/musique-des-ainur/", "/glossaire/gondolin/", "/glossaire/earendil/"]},
    {"slug": "heros-et-sages", "title": "Les héros et les sages", "img": "/assets/img/galadriel/havres-gris",
     "names": "Galadriel · Gandalf · Gollum · Elrond", "pitch": "Ceux qui ont résisté à l'Ombre, ou qui ont cédé.",
     "seo": "Les héros de Tolkien : Galadriel, Gandalf, Gollum, Elrond, Aragorn",
     "desc": "Les héros et les sages de Tolkien : Galadriel, Gandalf, Gollum, Elrond, Aragorn et les autres, leur histoire complète d'après les livres.",
     "intro": "Face à l'Ombre, il y a ceux qui résistent, et ceux qui cèdent. Galadriel refuse l'Anneau après des millénaires de lutte ; Gandalf se sacrifie sur le pont de Khazad-dûm ; Gollum, lui, a tout perdu, et sauve pourtant le monde. Leurs histoires traversent les trois Âges.",
     "stories": ["galadriel", "gollum"],
     "more": ["/glossaire/gandalf/", "/personnages/elrond/", "/personnages/aragorn/", "/questions/qui-est-tom-bombadil/", "/questions/qui-est-glorfindel/", "/questions/gandalf-est-il-un-dieu/"]},
]

HERO_SLIDES = [("/assets/img/site/beleriand-2400.webp", "Des Arbres de Valinor à la fin de l'Anneau, suivez chaque légende sur la carte."),
               ("/assets/img/balrogs/hero-1600.webp", "Les démons de feu de Morgoth, de Gondolin au pont de Khazad-dûm."),
               ("/assets/img/morgoth/hero-1600.webp", "Avant Sauron, il y avait un autre Seigneur des Ténèbres."),
               ("/assets/img/numenor/engloutissement-1600.webp", "Un royaume englouti en une seule nuit : l'Atlantide de Tolkien.")]

FOLLOW = [("YouTube", YT, "Une nouvelle légende chaque jeudi"),
          ("Instagram", "https://www.instagram.com/leschroniquesdarda/", "Reels et carrousels"),
          ("TikTok", "https://www.tiktok.com/@chroniquesdarda", "Les légendes en une minute"),
          ("Facebook", "https://www.facebook.com/profile.php?id=61597556481162", "Les nouveautés de la semaine"),
          ("Podcast", "/podcast/", "Spotify, Apple, Deezer, Amazon Music")]


def follow_strip():
    li = "".join(f'<a class="soc" href="{u}"{"" if u.startswith("/") else " rel=\"noopener\""}><strong>{n}</strong><span>{d}</span></a>' for n, u, d in FOLLOW)
    return f'<section class="follow" aria-labelledby="fol-t"><h2 id="fol-t">Suivez les Chroniques</h2><div class="socs">{li}</div></section>'


def door(u):
    return (f'<a class="door" href="/univers/{u["slug"]}/"><img src="{u["img"]}-800.webp" width="800" height="450" alt="" loading="lazy" decoding="async">'
            f'<span class="door-t">{html.escape(u["title"])}</span><span class="door-n">{html.escape(u["names"])}</span>'
            f'<span class="door-p">{html.escape(u["pitch"])}</span></a>')


def home():
    vids = [x for x in STORIES if x.get("youtube")]
    cards = "".join(card(x) for x in (vids + [x for x in STORIES if not x.get("youtube")])[:6])
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "Les Chroniques d'Arda", "url": SITE + "/", "inLanguage": "fr",
          "sameAs": [YT, "https://www.tiktok.com/@chroniquesdarda", "https://www.instagram.com/leschroniquesdarda/", "https://www.facebook.com/profile.php?id=61597556481162"]}
    slides = ""
    for i, (u, c) in enumerate(HERO_SLIDES):
        src = f'src="{u}" fetchpriority="high"' if i == 0 else f'data-src="{u}"'
        slides += f'<figure class="slide{" on" if i == 0 else ""}"><img {src} alt="" width="1600" height="900"><figcaption>{html.escape(c)}</figcaption></figure>'
    page = head("Les Chroniques d'Arda : les légendes de Tolkien racontées carte à l'appui",
                "Les grandes histoires de Tolkien racontées et expliquées, en vidéo et à lire : Morgoth, Sauron, les Balrogs, Beren et Lúthien, Galadriel… avec des cartes du Beleriand et de la Terre du Milieu.",
                "/", "/assets/img/site/beleriand-1200.webp", ld(site_ld))
    page += f"""<main id="contenu">
<section class="hero2" aria-label="Les Chroniques d'Arda">{slides}
  <div class="hero2-text">
    <h1>Les Chroniques d'Arda<span class="h1-sub">les légendes de Tolkien racontées et expliquées</span></h1>
    <p class="cta"><a class="btn" href="#univers">Entrer dans une légende</a></p>
  </div>
</section>
<section class="doors" id="univers" aria-labelledby="univ-t">
  <h2 id="univ-t">Choisissez votre porte d'entrée</h2>
  <p>Trois univers, une légende complète derrière chaque nom, en vidéo et à lire, carte à l'appui.</p>
  <div class="door-grid">{"".join(door(u) for u in UNIVERS)}</div>
</section>
<section class="recits" id="recits" aria-labelledby="recits-t">
  <h2 id="recits-t">Les dernières légendes</h2>
  <div class="cards">{cards}</div>
  <p><a class="btn ghost" href="/histoires/">Tous les récits, classés par Âge</a></p>
</section>
{follow_strip()}
{newsletter('accueil')}
</main>
"""
    page += foot()
    write("/", page)


def univers_page(u):
    path = f"/univers/{u['slug']}/"
    by = {x["slug"]: x for x in STORIES if x.get("slug")}
    cs = "".join(card(by[k]) for k in u["stories"] if k in by)
    more = "".join(f'<li><a href="{m}">{html.escape(title_of(m))}</a></li>' for m in u["more"])
    others = "".join(door(o) for o in UNIVERS if o["slug"] != u["slug"])
    extra = crumbs([("Accueil", "/"), (u["title"], path)])
    page = head(u["seo"] + " | Les Chroniques d'Arda", u["desc"], path, u["img"] + "-1600.webp", extra)
    page += f"""<main id="contenu">
<header class="story-head">
  <img class="story-bg" src="{u['img']}-1600.webp" srcset="{u['img']}-800.webp 800w, {u['img']}-1600.webp 1600w" sizes="100vw" width="1600" height="900" alt="" fetchpriority="high">
  <div class="story-title">
    {crumbs_nav([("Accueil", "/"), (u["title"], path)])}
    <h1>{html.escape(u['title'])}<span class="h1-sub">{html.escape(u['names'])}</span></h1>
    <p class="lede">{html.escape(u['intro'])}</p>
  </div>
</header>
<section class="recits" aria-labelledby="u-rec"><h2 id="u-rec">Les récits</h2><div class="cards">{cs}</div></section>
<nav class="cluster" aria-labelledby="u-more"><h2 id="u-more">Pour aller plus loin</h2><ul>{more}</ul></nav>
<section class="doors" aria-labelledby="u-oth"><h2 id="u-oth">Les autres univers</h2><div class="door-grid">{others}</div></section>
{follow_strip()}
{newsletter('univers')}
</main>"""
    page += foot()
    write(path, page)

AGES = [("Premier Âge", "Les guerres contre Morgoth pour les Silmarils, au Beleriand."),
        ("Second Âge", "Númenor, les Anneaux de Pouvoir et la Dernière Alliance."),
        ("Troisième Âge", "La Guerre de l'Anneau et ce qui la précède."),
        ("Les trois Âges", "Des personnages et des créatures qui traversent toute l'histoire de la Terre du Milieu.")]


def histoires_hub():
    path = "/histoires/"
    blocks = ""
    for k, d in AGES:
        cs = "".join(card(s) for s in STORIES if s.get("slug") and s["kicker"] == k)
        if cs:
            blocks += f'<section class="recits"><h2>{html.escape(k)}</h2><p>{html.escape(d)}</p><div class="cards">{cs}</div></section>'
    extra = crumbs([("Accueil", "/"), ("Les récits", path)])
    page = head("Les récits de Tolkien : toutes les légendes racontées et expliquées | Les Chroniques d'Arda",
                "Toutes les grandes légendes de Tolkien racontées et expliquées, en vidéo et à lire, avec la carte : Húrin, Beren et Lúthien, Sauron, Galadriel, Gollum…",
                path, "/assets/img/site/beleriand-1200.webp", extra)
    page += f"""<main id="contenu" class="plain hub">
{crumbs_nav([("Accueil", "/"), ("Les récits", path)])}
<h1>Les récits<span class="h1-sub">les légendes de Tolkien racontées et expliquées</span></h1>
<p>Chaque récit raconte une légende du début à la fin, d'après les livres, avec la carte des voyages, les personnages et sa vidéo. Nouveau récit chaque semaine, le jeudi.</p>
{blocks}
<p>Pour aller plus loin : <a href="/personnages/">les personnages</a>, <a href="/questions/">les questions</a>, <a href="/chronologie-des-ages/">la chronologie des Âges</a> et <a href="/podcast/">le podcast</a>.</p>
</main>{newsletter('histoires')}"""
    page += foot()
    write(path, page)


from achats_data import ACHATS, CARTE, LIVRES
GUIDES = [("/guides/par-ou-commencer-tolkien/", "Livres de Tolkien : liste et ordre de lecture", "Par où commencer, puis tous les principaux livres."),
          ("/lieux/carte-terre-du-milieu/", "Carte de la Terre du Milieu en français", "Où se trouve chaque lieu, et ce qui s'y passe.")] + [
          (a["path"], a["title"], a["card"]) for a in ACHATS] + [
          ("/guides/idees-cadeaux-tolkien/", "Cadeau Seigneur des Anneaux : nos idées", "Livres, cartes et jeux, du débutant au passionné."),
          ("/guides/le-silmarillion-resume-chapitre-par-chapitre/", "Le Silmarillion résumé chapitre par chapitre", "Le fil conducteur pour lire ou relire Le Silmarillion."),
          ("/guides/anneaux-de-pouvoir-saison-3-ce-que-disent-les-livres/", "Les Anneaux de Pouvoir saison 3 : ce que disent les livres", "Le Second Âge selon Tolkien, pour suivre la série."),
          ("/chronologie-des-ages/", "La chronologie des Âges", "Des Arbres de Valinor à la fin de l'Anneau."),
          ("/glossaire/", "Le glossaire de Tolkien", "Les noms du Silmarillion et du Seigneur des Anneaux.")]


def guides_hub():
    path = "/guides/"
    li = "".join(f'<li><a href="{u}"><strong>{html.escape(t)}</strong></a><br><span class="small">{html.escape(d)}</span></li>' for u, t, d in GUIDES)
    extra = crumbs([("Accueil", "/"), ("Guides", path)])
    page = head("Guides Tolkien : par où commencer, Silmarillion résumé, chronologie | Les Chroniques d'Arda",
                "Les guides pour lire et comprendre Tolkien : ordre de lecture, Silmarillion résumé chapitre par chapitre, Anneaux de Pouvoir, chronologie et glossaire.",
                path, "/assets/img/site/beleriand-1200.webp", extra)
    page += f"""<main id="contenu" class="plain">
{crumbs_nav([("Accueil", "/"), ("Guides", path)])}
<h1>Les guides<span class="h1-sub">pour lire et comprendre Tolkien</span></h1>
<ul class="guide-list">{li}</ul>
</main>"""
    page += foot()
    write(path, page)


def simple(path, title, inner, desc):
    page = head(title + " | Les Chroniques d'Arda", desc, path, "/assets/img/site/beleriand-1200.webp", '<meta name="robots" content="noindex">' if path in ("/merci/", "/404/") else "")
    page += f'<main id="contenu" class="plain"><h1>{html.escape(title)}</h1>{inner}</main>' + foot()
    write(path, page)


# ---------------------------------------------------------------- guide de lecture
READING = [
    ("Le Hobbit", "1937", "Facile", "le+hobbit+tolkien",
     "La porte d'entrée idéale : un conte d'aventure court et vif, où l'on rencontre Bilbon, Gandalf, Gollum et l'Anneau. Deux traductions françaises existent : <i>Le Hobbit</i> (Daniel Lauzon, 2012) et l'ancienne <i>Bilbo le Hobbit</i> (Francis Ledoux)."),
    ("Le Seigneur des Anneaux", "1954-1955", "Accessible", "le+seigneur+des+anneaux+tolkien+livre",
     "Le cœur de l'œuvre. Lisez aussi les appendices à la fin : chronologies, généalogies, histoire de Númenor et des rois. Traduction récente de Daniel Lauzon (2014-2016), ou traduction classique de Francis Ledoux."),
    ("Les Enfants de Húrin", "2007", "Accessible", "les+enfants+de+hurin+tolkien",
     "Le meilleur pont vers le Premier Âge : un vrai roman, complet et sombre, qui se lit sans connaître <i>Le Silmarillion</i>. Notre <a href=\"/histoires/les-enfants-de-hurin/\">récit illustré avec la carte</a> vous en donne un avant-goût."),
    ("Le Silmarillion", "1977", "Dense", "le+silmarillion+tolkien",
     "La mythologie de la Terre du Milieu : la création du monde, les Silmarils, la guerre contre Morgoth, la chute de Númenor et l'origine des Anneaux. Il se lit comme une chronique plus que comme un roman ; l'index des noms en fin de volume aide beaucoup. Notre <a href=\"/guides/le-silmarillion-resume-chapitre-par-chapitre/\">résumé chapitre par chapitre</a> sert de fil conducteur."),
    ("Beren et Lúthien et La Chute de Gondolin", "2017 et 2018", "Accessible", "beren+et+luthien+tolkien",
     "Deux des trois « grands contes » du Premier Âge, avec les versions successives écrites par Tolkien au fil des années. Idéal après <i>Le Silmarillion</i>, pour revivre ces histoires en détail."),
    ("Contes et légendes inachevés", "1980", "Pour curieux", "contes+et+legendes+inacheves+tolkien",
     "Des récits complets ou presque sur Númenor, Galadriel, les Istari (les magiciens) et la traque de l'Anneau par les Cavaliers Noirs, avec le rôle de Gollum. C'est là que l'on comprend le mieux le Second Âge."),
    ("Histoire de la Terre du Milieu", "1983-1996", "Pour passionnés", "histoire+de+la+terre+du+milieu+tolkien",
     "Les brouillons et versions successives publiés par Christopher Tolkien en douze volumes (en partie traduits en français). Passionnant pour voir l'œuvre se construire, mais à réserver aux lecteurs déjà conquis."),
]

GUIDE_FAQ = [
    ("Faut-il lire Le Silmarillion avant Le Seigneur des Anneaux ?", "Non. Même si son histoire se passe avant, <i>Le Silmarillion</i> est plus dense et se savoure mieux quand on connaît déjà la Terre du Milieu. Commencez par <i>Le Hobbit</i> et <i>Le Seigneur des Anneaux</i>, dans l'ordre de publication."),
    ("Quelle traduction du Seigneur des Anneaux choisir ?", "Celle de Daniel Lauzon (2014-2016), que reprennent les éditions vendues neuves aujourd'hui. Celle de Francis Ledoux, la version historique, se trouve surtout d'occasion. L'essentiel est de garder la même d'un tome à l'autre. Voir <a href=\"/guides/seigneur-des-anneaux-quelle-edition/\">quelle édition choisir</a>."),
    ("Le Hobbit est-il un livre pour enfants ?", "Tolkien l'a d'abord écrit pour ses enfants, et son ton est plus léger que celui du <i>Seigneur des Anneaux</i>. Mais il se lit à tout âge, et c'est la meilleure introduction pour un adulte comme pour un enfant à qui on le lit à voix haute."),
    ("Quel livre lire pour comprendre la série Les Anneaux de Pouvoir ?", "La série s'inspire du Second Âge. Les appendices du <i>Seigneur des Anneaux</i> en donnent le cadre ; <i>Le Silmarillion</i> (« Akallabêth » et « Les Anneaux de Pouvoir et le Troisième Âge ») et <i>Contes et légendes inachevés</i> racontent Númenor, Galadriel et la forge des Anneaux."),
    ("Peut-on écouter Tolkien en français ?", "Oui : <i>Le Hobbit</i> et <i>Le Seigneur des Anneaux</i> existent en version audio en français (<a href=\"https://www.amazon.fr/s?k=tolkien+version+audio&amp;tag=chroniquesdar-21\" rel=\"sponsored noopener\">voir les versions audio</a>, lien affilié). Vérifiez la traduction utilisée avant d'acheter. Pour les légendes plus anciennes, notre <a href=\"/podcast/\">podcast</a> raconte Sauron, Beren et Lúthien, Galadriel, Húrin et Gollum."),
    ("Que lire avant le film La Traque de Gollum ?", "Notre <a href=\"/histoires/gollum/\">récit de toute l'histoire de Gollum</a>, puis le chapitre « L'Ombre du passé » du <i>Seigneur des Anneaux</i>, où Gandalf raconte la capture de Gollum, et, dans <i>Contes et légendes inachevés</i>, le récit de la traque de l'Anneau, qui raconte notamment ce que Gollum a révélé sous la torture au Mordor."),
]


EDITIONS = {"Le Hobbit": ' · <a href="/guides/hobbit-quelle-edition/">Quelle édition choisir ?</a>',
            "Le Seigneur des Anneaux": ' · <a href="/guides/seigneur-des-anneaux-quelle-edition/">Quelle édition choisir ?</a>',
            "Le Silmarillion": ' · <a href="/guides/silmarillion-quelle-edition/">Quelle édition choisir ?</a>'}


def liste_livres():
    out = ""
    for h, items in LIVRES:
        tr = "".join(f"<tr><td><i>{html.escape(t)}</i></td><td>{y}</td><td>{html.escape(w)}</td><td>{aff('Voir', q)}</td></tr>" for t, y, w, q in items)
        out += f'<h3>{html.escape(h)}</h3><div class="tscroll"><table class="vtable"><thead><tr><th>Livre</th><th>Parution</th><th>De quoi ça parle</th><th>Éditions</th></tr></thead><tbody>{tr}</tbody></table></div>'
    return out


def guide():
    path = "/guides/par-ou-commencer-tolkien/"
    title = "Livres de Tolkien : liste et ordre de lecture"
    desc = "La liste des livres de Tolkien en français et l'ordre de lecture conseillé : par où commencer, quoi lire ensuite et quelles traductions choisir."
    META[path] = (title, desc)
    items = "".join(f"""<li class="book">
  <div class="book-head"><h3>{html.escape(t)}</h3><span class="book-meta">{y}, {lvl.lower()}</span></div>
  <p>{why}</p>
  <p><a class="book-link" href="{amazon(q)}" rel="sponsored noopener">Voir les éditions</a> <span class="aff">(lien affilié)</span>{EDITIONS.get(t, "")}</p>
</li>""" for t, y, lvl, q, why in READING)
    lds = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": "fr",
           "datePublished": DATE_BUILD, "dateModified": DATE_BUILD, "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
           "mainEntityOfPage": SITE + path, "image": SITE + "/assets/img/site/beleriand-1200.webp"}
    itemlist = {"@context": "https://schema.org", "@type": "ItemList", "name": "Livres de Tolkien : ordre de lecture conseillé",
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Book", "name": t, "author": {"@type": "Person", "name": "J.R.R. Tolkien"}}} for i, (t, *_ ) in enumerate(READING)]}
    extra = ld(lds) + ld(itemlist) + faq_ld(GUIDE_FAQ) + crumbs([("Accueil", "/"), ("Guides", "/guides/"), ("Livres de Tolkien", path)])
    page = head(title + " | Les Chroniques d'Arda", desc, path, "/assets/img/site/beleriand-1200.webp", extra)
    page += f"""<main id="contenu" class="guide">
<header class="guide-head">
  <img class="guide-bg" src="/assets/img/site/beleriand-1200.webp" width="1200" height="522" alt="" fetchpriority="high">
  <div class="guide-title">
    <h1>Livres de Tolkien<span class="h1-sub">liste et ordre de lecture</span></h1>
    <p class="lede">Commencez par <i>Le Hobbit</i>, puis <i>Le Seigneur des Anneaux</i>. Pour les grandes légendes des temps anciens, passez ensuite par <i>Les Enfants de Húrin</i>, plus facile d'accès, avant d'ouvrir <i>Le Silmarillion</i>.</p>
  </div>
</header>
<div class="prose">
  <p>Tolkien n'a pas écrit ses livres dans l'ordre de l'histoire de son monde. <i>Le Hobbit</i> et <i>Le Seigneur des Anneaux</i>, parus de son vivant, se déroulent à la fin du Troisième Âge ; les récits plus anciens, ceux du <i>Silmarillion</i>, ont été publiés après sa mort par son fils Christopher. D'où la question que se posent tous les nouveaux lecteurs. Voici le parcours que nous conseillons, du plus accessible au plus exigeant.</p>
  <h2 id="ordre">L'ordre de lecture conseillé</h2>
  <ol class="reading">{items}</ol>
  <p class="small">Les liens « Voir les éditions » mènent à Amazon et sont des liens affiliés : la chaîne touche une petite commission, sans surcoût pour vous. Tous ces livres sont publiés en français chez Christian Bourgois, souvent aussi en poche.</p>
  <h2 id="liste">La liste des livres de Tolkien</h2>
  <p>Voici ses principaux livres traduits en français, avec la date de l'édition originale. Beaucoup ont paru après sa mort, en 1973, grâce au travail de son fils Christopher. Vous n'avez pas besoin de tout lire : les quatre premiers livres du parcours ci-dessus donnent déjà l'essentiel.</p>
  {liste_livres()}
  <h2 id="chronologique">Ordre de publication ou ordre chronologique&nbsp;?</h2>
  <p>On peut lire Tolkien dans l'ordre des événements, en commençant par la création du monde dans <i>Le Silmarillion</i>. C'est tentant, mais c'est le livre le plus dense : beaucoup de lecteurs s'y découragent. L'ordre de publication fait l'inverse. Il part d'une aventure simple et ouvre peu à peu sur un passé immense, exactement comme les personnages découvrent les légendes au fil du <i>Seigneur des Anneaux</i>.</p>
  <h2 id="decouvrir">Découvrir les légendes avant de lire</h2>
  <p>Si une histoire du Premier Âge vous intimide, nos chroniques la résument et l'expliquent en un quart d'heure, carte à l'appui : <a href="/histoires/les-enfants-de-hurin/">Les Enfants de Húrin</a>, <a href="/histoires/beren-et-luthien/">Beren et Lúthien</a>, <a href="/histoires/sauron/">Sauron</a>, <a href="/histoires/galadriel/">Galadriel</a> et <a href="/histoires/gollum/">Gollum</a>. Pour vous repérer, gardez sous la main <a href="/chronologie-des-ages/">la chronologie des Âges</a> et <a href="/glossaire/">le glossaire</a>.</p>
</div>
{faq_html(GUIDE_FAQ, sujet="l'ordre de lecture de Tolkien")}
{newsletter('guide')}
</main>
"""
    page += foot()
    write(path, page)


# ---------------------------------------------------------------- guide cadeaux
CADEAUX = [
    ("Pour découvrir Tolkien", [
        ("Le Hobbit, édition illustrée", "le+hobbit+tolkien+illustre",
         "Le cadeau idéal pour un futur lecteur, enfant comme adulte : une aventure courte, et l'édition illustrée donne envie de l'ouvrir. Voir <a href=\"/guides/hobbit-quelle-edition/\">laquelle prendre selon l'âge</a>."),
        ("Le Seigneur des Anneaux, édition en un volume ou coffret", "le+seigneur+des+anneaux+tolkien+coffret",
         "Le classique à offrir à qui ne connaît que les films. Poche, illustré ou relié : voir <a href=\"/guides/seigneur-des-anneaux-quelle-edition/\">quelle édition choisir</a>."),
    ]),
    ("Pour ceux qui ont lu Le Seigneur des Anneaux", [
        ("Le Silmarillion", "le+silmarillion+tolkien",
         "Les légendes des temps anciens : Morgoth, les Silmarils, Beren et Lúthien, Númenor. Offrez-le avec notre <a href=\"/guides/le-silmarillion-resume-chapitre-par-chapitre/\">résumé chapitre par chapitre</a> pour ne pas s'y perdre."),
        ("Les Enfants de Húrin", "les+enfants+de+hurin+tolkien",
         "Un vrai roman du Premier Âge, sombre et complet, plus facile d'accès que Le Silmarillion. <a href=\"/histoires/les-enfants-de-hurin/\">Notre récit</a> en donne un avant-goût sans tout dévoiler."),
        ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien",
         "Pour les fans de Galadriel, de Númenor et des magiciens : c'est là que le Second Âge prend vie."),
    ]),
    ("Pour les passionnés", [
        ("La Chute de Númenor", "la+chute+de+numenor+tolkien",
         "Tous les textes de Tolkien sur le Second Âge réunis en un volume : l'île des Hommes, Sauron et les Anneaux de Pouvoir."),
        ("La Nature de la Terre du Milieu", "la+nature+de+la+terre+du+milieu+tolkien",
         "Les réflexions de Tolkien sur son propre monde : l'âge des Elfes, la réincarnation, la géographie. Pour ceux qui ont déjà tout lu."),
        ("Un atlas ou une carte de la Terre du Milieu", "atlas+terre+du+milieu",
         "Pour suivre les voyages de Frodon, de Túrin ou de Galadriel. Voir <a href=\"/lieux/carte-terre-du-milieu/\">notre carte et les ouvrages officiels</a>."),
    ]),
    ("Hors des livres", [
        ("Les films en version longue", "seigneur+des+anneaux+trilogie+version+longue",
         "En 4K, en Blu-ray ou en DVD, avec ou sans bonus : <a href=\"/guides/seigneur-des-anneaux-version-longue/\">quel coffret choisir</a>."),
        ("Jeux de société de la Terre du Milieu", "jeu+de+societe+seigneur+des+anneaux",
         "Jeux coopératifs, de cartes ou de stratégie : de quoi revivre la quête de l'Anneau autour d'une table."),
        ("Constructions et maquettes", "lego+seigneur+des+anneaux",
         "Les grandes maquettes à construire inspirées du Seigneur des Anneaux font des cadeaux spectaculaires pour les adultes fans."),
        ("Puzzles et calendriers", "puzzle+seigneur+des+anneaux",
         "Une valeur sûre et moins chère, pour un petit cadeau ou un complément."),
    ]),
    ("Pour Noël", [
        ("Lettres du Père Noël", "lettres+du+pere+noel+tolkien",
         "Les lettres illustrées que Tolkien écrivait chaque année à ses enfants au nom du Père Noël. À lire en famille en décembre."),
    ]),
]

CADEAUX_FAQ = [
    ("Quel livre de Tolkien offrir à quelqu'un qui n'a vu que les films ?", "<i>Le Hobbit</i> s'il veut une lecture courte et légère, <i>Le Seigneur des Anneaux</i> s'il a aimé les films et veut retrouver l'histoire en plus riche. Gardez <i>Le Silmarillion</i> pour plus tard : il est plus dense."),
    ("Quel cadeau offrir à un fan du Seigneur des Anneaux ?", "Pour un lecteur, une belle édition illustrée ou un livre qu'il n'a pas encore. Pour quelqu'un qui préfère les films, un coffret en version longue. Pour un passionné qui a tout lu, l'<i>Atlas de la Terre du Milieu</i>."),
    ("Quel livre offrir à un fan qui a déjà lu Le Seigneur des Anneaux ?", "<i>Les Enfants de Húrin</i> pour un vrai roman, <i>Le Silmarillion</i> pour toutes les légendes anciennes, ou <i>La Chute de Númenor</i> pour le Second Âge, celui de la série <i>Les Anneaux de Pouvoir</i>."),
    ("Que lire avant le film La Traque de Gollum ?", "Notre <a href=\"/histoires/gollum/\">récit de toute l'histoire de Gollum</a>, puis <i>Le Seigneur des Anneaux</i> et les <i>Contes et légendes inachevés</i>, qui racontent la traque de l'Anneau."),
]


def cadeaux():
    path = "/guides/idees-cadeaux-tolkien/"
    title = "Cadeau Seigneur des Anneaux : idées pour chaque fan"
    desc = "Quel cadeau pour un fan du Seigneur des Anneaux ? Livres, coffrets, atlas, jeux et maquettes, classés du débutant au passionné, pour toute occasion."
    META[path] = (title, desc)
    secs = []
    for h, items in CADEAUX:
        li = "".join(f"""<li class="book">
  <div class="book-head"><h3>{html.escape(t)}</h3></div>
  <p>{why}</p>
  <p><a class="book-link" href="{amazon(q)}" rel="sponsored noopener">Voir les offres</a> <span class="aff">(lien affilié)</span></p>
</li>""" for t, q, why in items)
        sid = re.sub(r"[^a-z]+", "-", h.lower().replace("é", "e").replace("è", "e")).strip("-")
        secs.append(f'<h2 id="{sid}">{html.escape(h)}</h2><ol class="reading">{li}</ol>')
    lds = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": "fr",
           "datePublished": "2026-12-14", "dateModified": "2026-12-26", "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
           "mainEntityOfPage": SITE + path, "image": SITE + "/assets/img/site/beleriand-1200.webp"}
    extra = ld(lds) + faq_ld(CADEAUX_FAQ) + crumbs([("Accueil", "/"), ("Guides", "/guides/"), ("Cadeau Seigneur des Anneaux", path)])
    page = head(title + " | Les Chroniques d'Arda", desc, path, "/assets/img/site/beleriand-1200.webp", extra)
    page += f"""<main id="contenu" class="guide">
<header class="guide-head">
  <img class="guide-bg" src="/assets/img/site/beleriand-1200.webp" width="1200" height="522" alt="" fetchpriority="high">
  <div class="guide-title">
    {crumbs_nav([("Accueil", "/"), ("Guides", "/guides/"), ("Cadeau Seigneur des Anneaux", path)])}
    <h1>Cadeau Seigneur des Anneaux<span class="h1-sub">nos idées, du débutant au passionné</span></h1>
    <p class="lede">Un anniversaire, une fête, ou l'envie de faire entrer quelqu'un en Terre du Milieu&nbsp;? Voici nos idées, du premier livre au cadeau de collectionneur.</p>
  </div>
</header>
<div class="prose">
  <p>Le bon cadeau dépend de ce que la personne connaît déjà. Pour un débutant, mieux vaut une histoire accessible qu'un livre dense ; pour un passionné, les textes moins connus du Premier et du Second Âge font plus d'effet qu'une énième édition du <i>Seigneur des Anneaux</i>. Nous avons classé nos idées dans cet ordre.</p>
  {''.join(secs)}
  <p class="small">Les liens « Voir les offres » mènent à Amazon et sont des liens affiliés : la chaîne touche une petite commission, sans surcoût pour vous. Nous n'avons pas testé les produits cités. Vérifiez le prix, la langue et le délai de livraison avant de commander.</p>
  <h2 id="decouvrir">Un cadeau qui ne coûte rien</h2>
  <p>Envoyez à la personne nos chroniques en vidéo et à lire, carte à l'appui : <a href="/histoires/beren-et-luthien/">Beren et Lúthien</a>, <a href="/histoires/sauron/">Sauron</a>, <a href="/histoires/galadriel/">Galadriel</a>, <a href="/histoires/les-enfants-de-hurin/">Les Enfants de Húrin</a> et <a href="/histoires/gollum/">Gollum</a>, ou <a href="/podcast/">le podcast</a> pour les écouter.</p>
</div>
{faq_html(CADEAUX_FAQ, sujet="les cadeaux Tolkien")}
{newsletter('guide')}
</main>
"""
    page += foot()
    write(path, page)


def about():
    body = f"""
<p class="lede-plain">Les Chroniques d'Arda résument et expliquent les grandes légendes de J.R.R. Tolkien, en français, en suivant les personnages sur la carte. Une vidéo et un récit écrit par légende, pour donner envie d'ouvrir les livres.</p>
<h2>Ce que nous faisons</h2>
<p>Chaque chronique reprend une légende, souvent tirée du <i>Silmarillion</i> ou des <i>Contes et légendes inachevés</i>, que beaucoup de lecteurs du <i>Seigneur des Anneaux</i> n'ont jamais ouverts : Beren et Lúthien, Túrin, la chute de Gondolin, l'histoire de Sauron ou de Galadriel. Le récit suit les déplacements sur une carte, avec les noms des lieux et les dates de la <a href="/chronologie-des-ages/">chronologie</a>.</p>
<h2 id="methode">Notre méthode</h2>
<ul>
<li><strong>Les livres d'abord.</strong> Nos sources sont les textes de Tolkien : <i>Le Hobbit</i>, <i>Le Seigneur des Anneaux</i> et ses appendices, <i>Le Silmarillion</i>, les <i>Contes et légendes inachevés</i> et les volumes édités par Christopher Tolkien. Jamais les films ni les séries. Quand les livres se contredisent ou ne disent rien, nous l'écrivons.</li>
<li><strong>Les noms français.</strong> Les noms suivent les traductions publiées chez Christian Bourgois (Bilbon, Fondcombe, Sylvebarbe…), avec le nom elfique quand il aide.</li>
<li><strong>Avec nos propres mots.</strong> Nous résumons et nous expliquons : aucun passage des livres n'est reproduit. Pour lire l'œuvre elle-même, il faut les livres, et nous indiquons lesquels en bas de chaque page.</li>
<li><strong>Des sources en bas de page.</strong> Chaque récit et chaque fiche indiquent les livres et chapitres d'où viennent les faits.</li>
<li><strong>Relu, puis corrigé.</strong> Les textes sont écrits avec l'aide d'outils d'IA, puis vérifiés contre les livres : dates, généalogies et lieux. Nous corrigeons dès qu'une erreur nous est signalée, et nous le notons ci-dessous.</li>
</ul>
<h2>Ce qui est fait avec l'intelligence artificielle</h2>
<p>Nous le disons clairement : la voix des vidéos est une voix de synthèse, et les illustrations sont générées par IA. Elles servent d'ambiance, pas de représentation officielle des personnages. Les cartes et les textes sont réalisés pour le projet. Aucune image des films, de la série ou d'illustrateurs connus n'est utilisée.</p>
<h2 id="corrections">Journal des corrections</h2>
<p>Une erreur repérée ? Écrivez-nous à <a href="mailto:contact@chroniquesdarda.fr">contact@chroniquesdarda.fr</a> ou en commentaire sous une vidéo : nous corrigeons et nous le notons ici.</p>
<ul>
<li><strong>10 décembre 2026</strong> : l'Œil de Sauron précisé : dans les livres, c'est surtout un symbole, Sauron ayant un corps ; l'œil enflammé au sommet de la tour est une image des films (merci au spectateur qui l'a signalé sur YouTube). Et aussi : la fondation de l'Arnor et du Gondor datée de 3320 (l'année suivant la chute de Númenor) ; Lúthien présentée comme fille de Thingol et de la Maia Melian ; la fondation de la Moria placée aux Jours Anciens ; la construction d'Isengard non datée, faute de date dans les livres ; Fangorn située à l'est d'Isengard.</li>
</ul>
<h2>Ce que nous ne sommes pas</h2>
<p>Un site de passionné, indépendant : nous ne sommes affiliés ni au Tolkien Estate, ni à Middle-earth Enterprises, ni aux éditeurs. Les liens vers Amazon sont des liens affiliés, signalés comme tels.</p>
<h2>Nous suivre et nous écrire</h2>
<p>Les vidéos sont sur <a href="{YT}" rel="noopener">YouTube</a>, les extraits sur <a href="https://www.tiktok.com/@chroniquesdarda" rel="noopener">TikTok</a> et <a href="https://www.instagram.com/leschroniquesdarda/" rel="noopener">Instagram</a>, les récits audio sur le <a href="/podcast/">podcast</a>. Une erreur dans un récit, une légende à proposer : <a href="mailto:contact@chroniquesdarda.fr">contact@chroniquesdarda.fr</a>.</p>
"""
    title = "À propos et notre méthode | Les Chroniques d'Arda"
    desc = "Qui sont Les Chroniques d'Arda : nos sources (les livres de Tolkien), notre méthode, ce qui est fait avec l'IA et le journal des corrections."
    META["/a-propos/"] = (title, desc)
    page = head(title, desc, "/a-propos/",
                "/assets/img/site/beleriand-1200.webp", ld({"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + "/a-propos/", "about": {"@id": SITE + "/#org"}}))
    page += f'<main id="contenu" class="plain"><h1>À propos et notre méthode</h1>{body}</main>' + foot()
    write("/a-propos/", page)


def llms():
    lines = ["# Les Chroniques d'Arda", "",
             "> Site et chaîne YouTube francophones qui racontent et expliquent les légendes de J.R.R. Tolkien (Le Silmarillion, Les Enfants de Húrin, Beren et Lúthien, Sauron, Galadriel…), avec des cartes des voyages et les dates de la chronologie. Sources : les livres de Tolkien, pas les films.", "",
             "Chaque récit commence par un résumé « L'essentiel », puis suit l'histoire chapitre par chapitre, avec une liste des personnages, une FAQ et les sources. Contenu en français.", "",
             "## Récits"]
    for st in STORIES:
        if st.get("slug"):
            lines.append(f"- [{st['title']}]({SITE}/histoires/{st['slug']}/): {st['description']}")
    lines += ["", "## Fiches du glossaire"] + [f"- [{f['name']}]({SITE}/glossaire/{f['slug']}/): {f['description']}" for f in FICHES]
    from questions_data import QUESTIONS as _Q, TREES as _T
    lines += ["", "## Questions fréquentes sur Tolkien"] + [f"- [{q['q']}]({SITE}{q.get('base', '/questions/')}{q['slug']}/): {q['desc']}" for q in _Q]
    from personnages_data import PERSONNAGES as _P
    lines += ["", "## Personnages"] + [f"- [Qui est {c['name']} ?]({SITE}/personnages/{c['slug']}/): {c['role']}." for c in _P]
    lines += ["", "## Arbres généalogiques"] + [f"- [{t['h1']}]({SITE}/genealogie/{t['slug']}/): {t['desc']}" for t in _T]
    lines += ["", "## Guides", f"- [Cadeau Seigneur des Anneaux]({SITE}/guides/idees-cadeaux-tolkien/): quels livres, cartes et jeux offrir à un fan de Tolkien ou à un débutant.", f"- [Livres de Tolkien : liste et ordre de lecture]({SITE}/guides/par-ou-commencer-tolkien/): quel livre de Tolkien lire en premier, l'ordre conseillé, la liste des livres et les traductions françaises."] + [f"- [{a['title']}]({SITE}{a['path']}): {a['desc']}" for a in ACHATS + [CARTE]] + [
              f"- [Chronologie des Âges]({SITE}/chronologie-des-ages/): les dates clés des Années des Arbres au Troisième Âge.",
              f"- [Glossaire de Tolkien]({SITE}/glossaire/): définitions courtes des noms de l'univers de Tolkien (Valar, Noldor, Silmarils, Nazgûl…).",
              "", "## Vidéos", f"- [Chaîne YouTube Les Chroniques d'Arda]({YT}): les mêmes légendes racontées en vidéo, carte à l'appui.",
              "", "## À propos", f"- [À propos]({SITE}/a-propos/): méthode, sources et usage de l'IA (voix et illustrations générées par IA, textes vérifiés contre les livres).",
              f"- Contact : contact@chroniquesdarda.fr", ""]
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines))


# Images corrigées (contrôle du 27/12/2026). Les fichiers sous /assets/ sont gardés un an en cache :
# une image corrigée porte un nouveau nom, et les anciens chemins sont redirigés ici.
IMG_FIX = {
    "galadriel/silmarils": "feanor/hero", "lore/feanor-silmarils": "feanor/hero",
    "lore/feanor-forge": "feanor/forge",
    "lore/nazgul-spectres": "lore/nazgul-spectres-9", "nazgul/hero": "lore/nazgul-spectres-9",
    "lore/ainur-aule": "lore/aule-sept-peres",
    "lore/nazgul-fin": "lore/nazgul-fin-8", "nazgul/fin": "lore/nazgul-fin-8",
    "lore/gondolin-tuor": "lore/tuor-idril", "lore/gondolin-maeglin": "lore/maeglin-captif",
    "lore/gondolin-idril-earendil": "lore/idril-passage", "lore/gondolin-miniature": "lore/gondolin-incendie",
    "feanor/serment": "lore/serment-sept-fils", "galadriel/serment": "lore/serment-sept-fils", "lore/feanor-serment": "lore/serment-sept-fils",
    "balrogs/feanor": "balrogs/feanor-encercle", "feanor/alqualonde": "feanor/alqualonde-nuit", "feanor/losgar": "feanor/losgar-nuit",
    "galadriel/alqualonde": "lore/alqualonde-nuit", "lore/alqualonde": "lore/alqualonde-nuit",
    "galadriel/losgar": "lore/losgar-nuit", "lore/losgar": "lore/losgar-nuit",
    "lore/fingolfin": "lore/fingolfin-duel", "morgoth/fingolfin": "lore/fingolfin-duel",
    "lore/saroumane-ents": "lore/ents-isengard", "saroumane/ents": "lore/ents-isengard", "saroumane/fin": "lore/saroumane-fin",
    "gollum/evasion": "gollum/evasion-arbre", "gollum/marais": "gollum/escalier",
    "lieux/mordor": "lieux/mordor-gorgoroth",
    # images régénérées le 28/12/2026
    "balrogs/gothmog": "balrogs/gothmog-ombre",
    "lore/balrog-miniature": "balrogs/gothmog-ombre",
    "balrogs/pont": "balrogs/pont-khazad-dum",
    "lore/balrog-pont": "balrogs/pont-khazad-dum",
    "balrogs/sommet": "balrogs/zirakzigil",
    "lore/balrog-sommet": "balrogs/zirakzigil",
    "feanor/cendres": "feanor/cendres-etoiles",
    "lore/feanor-cendres": "feanor/cendres-etoiles",
    "galadriel/annatar": "lore/annatar-de-dos",
    "lore/annatar": "lore/annatar-de-dos",
    "sauron/annatar": "lore/annatar-de-dos",
    "galadriel/havres-gris": "lore/depart-havres-gris",
    "lore/gandalf-havres": "lore/depart-havres-gris",
    "galadriel/video-poster": "galadriel/portrait",
    "site/carte-galadriel": "galadriel/portrait",
    "gollum/halls-elfes": "gollum/roi-des-elfes",
    "gollum/hero": "gollum/ombre",
    "site/carte-gollum": "gollum/ombre",
    "gollum/meurtre": "gollum/smeagol-deagol",
    "gollum/montagne-du-destin": "gollum/crevasse-du-destin",
    "sauron/montagne-du-destin": "gollum/crevasse-du-destin",
    "lieux/erebor": "lieux/erebor-dale",
    "lieux/minas-tirith": "lieux/minas-tirith-eperon",
    "lieux/moria": "lieux/moria-neuf-marcheurs",
    "lore/alliance-duel": "lore/duel-sauron",
    "sauron/duel": "lore/duel-sauron",
    "lore/alliance-isildur": "lore/isildur-narsil",
    "sauron/isildur": "lore/isildur-narsil",
    "lore/alliance-refus": "lore/isildur-refus",
    "lore/anneau-unique": "lore/anneau-main",
    "sauron/hero": "lore/anneau-main",
    "lore/anneaux-guerre": "lore/chute-eregion",
    "lore/forges": "lore/celebrimbor-forge",
    "sauron/forges-eregion": "lore/celebrimbor-forge",
    "lore/gandalf-portes": "lore/gandalf-roi-sorcier",
    "lore/gondolin-dragons-fer": "lore/gondolin-dragon-sans-ailes",
    "lore/nazgul-angmar": "lore/angmar-forteresse",
    "nazgul/angmar": "lore/angmar-forteresse",
    "lore/nazgul-eowyn": "lore/eowyn-roi-sorcier",
    "nazgul/eowyn": "lore/eowyn-roi-sorcier",
    "lore/nazgul-gue": "lore/gue-neuf-cavaliers",
    "nazgul/gue": "lore/gue-neuf-cavaliers",
    "lore/numenor-armenelos": "lore/armenelos-plaine",
    "numenor/armenelos": "lore/armenelos-plaine",
    "lore/saroumane-anneau-feu": "lore/cirdan-narya",
    "saroumane/anneau-feu": "lore/cirdan-narya",
    "lore/saroumane-arrivee": "lore/cinq-istari",
    "saroumane/arrivee": "lore/cinq-istari",
    "lore/saroumane-miniature": "lore/saroumane-multicolore",
    "nazgul/neuf-rois": "lore/neuf-rois-couronnes",
    "lore/nazgul-neuf-rois": "lore/neuf-rois-couronnes",
    "lore/neuf-rois": "lore/neuf-rois-couronnes",
    "nazgul/anneaux": "lore/neuf-rois-couronnes",
    "sauron/neuf-rois": "lore/neuf-rois-couronnes",
    "nazgul/racine": "nazgul/trois-hobbits",
    "lore/nazgul-cavalier-comte": "nazgul/trois-hobbits",
    "nazgul/cavalier": "nazgul/trois-hobbits",
    "numenor/temple": "numenor/temple-coupole",
    "saroumane/hero": "saroumane/palantir-robe",
    "sauron/video-poster": "sauron/mordor-carte",
    "site/carte-sauron": "sauron/mordor-carte",
    "lore/saroumane-gandalf-prisonnier": "saroumane/prisonnier",
}


def img_fix(s):
    return re.sub(r"/assets/img/([a-z]+/[a-z0-9-]+?)(-800|-1600|)\.webp",
                  lambda m: f"/assets/img/{IMG_FIX.get(m[1], m[1])}{m[2]}.webp", s)


def write(path, content):
    content = img_fix(content)
    p = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)


LASTMOD = {"/guides/par-ou-commencer-tolkien/": "2026-12-26", "/guides/idees-cadeaux-tolkien/": "2026-12-26", "/guides/": "2026-12-23", "/lieux/": "2026-12-26",
           CARTE["path"]: CARTE["date"], **{a["path"]: a["date"] for a in ACHATS}}


def sitemap():
    urls = (["/", "/guides/par-ou-commencer-tolkien/", "/guides/idees-cadeaux-tolkien/", "/chronologie-des-ages/", "/glossaire/"] + [f"/histoires/{s['slug']}/" for s in STORIES if s.get("slug")]
            + [f"/glossaire/{f['slug']}/" for f in FICHES] + ["/questions/"] + [f"{q.get('base', '/questions/')}{q['slug']}/" for q in QUESTIONS]
            + [f"/genealogie/{t['slug']}/" for t in TREES] + ["/personnages/"] + [f"/personnages/{c['slug']}/" for c in PERSONNAGES] + ["/histoires/", "/guides/"] + [f"/univers/{u['slug']}/" for u in UNIVERS] + ["/lieux/", CARTE["path"]] + [a["path"] for a in ACHATS] + [f"/lieux/{c['slug']}/" for c in LIEUX] + ["/podcast/", "/a-propos/", "/mentions-legales/"])
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
    for u in urls:
        p = os.path.join(ROOT, u.strip("/"), "index.html") if u != "/" else os.path.join(ROOT, "index.html")
        imgs = []
        for m in re.findall(r'<img[^>]+src="(/assets/img/(?:hurin|beren|sauron|galadriel|gollum|lore|lieux|carte|site/beleriand)[^"]+?(?:-1600|-2400)?\.webp)"', open(p, encoding="utf-8").read()):
            if m not in imgs and "-800" not in m:
                imgs.append(m)
        im = "".join(f"<image:image><image:loc>{SITE}{x}</image:loc></image:image>" for x in imgs)
        xml += f"  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD.get(u, DATE_BUILD)}</lastmod>{im}</url>\n"
    xml += "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(xml)
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User",
            "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot", "MistralAI-User"]
    rob = "# Robots des moteurs de recherche et des assistants IA : bienvenue.\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)
    rob += "User-agent: *\nAllow: /\nDisallow: /merci/\n\nSitemap: " + SITE + "/sitemap.xml\n"
    open(os.path.join(ROOT, "robots.txt"), "w").write(rob)


# ---------------------------------------------------------------- glossaire, fiches, chronologie
from lore_data import FICHES, GLOSSAIRE, CHRONO, CHRONO_FAQ
LORE_DIR = "/assets/img/lore/"


def lore_fig(name, alt, cap):
    return (f'<figure class="wide"><img src="{LORE_DIR}{name}-1600.webp" srcset="{LORE_DIR}{name}-800.webp 800w, {LORE_DIR}{name}-1600.webp 1600w" '
            f'sizes="(max-width: 900px) 100vw, 1100px" width="1600" height="900" alt="{html.escape(alt)}" loading="lazy" decoding="async">'
            f'<figcaption>{html.escape(cap)}</figcaption></figure>')


def link_of(slug):
    for f in FICHES:
        if f["slug"] == slug:
            return f"/glossaire/{slug}/", f["name"], LORE_DIR + f["hero"] + "-800.webp"
    for st in STORIES:
        if st.get("slug") == slug:
            return f"/histoires/{slug}/", st["title"], st["card"]


def fiche(f):
    path = f"/glossaire/{f['slug']}/"
    hero = LORE_DIR + f["hero"]
    body, toc, imgs = [], [], [{"@type": "ImageObject", "url": SITE + hero + "-1600.webp", "caption": f["hero_alt"]}]
    for i, (h, blocks) in enumerate(f["sections"]):
        sid = f.get("ids", {}).get(h, f"s{i + 1}")
        toc.append(f'<li><a href="#{sid}">{html.escape(h)}</a></li>')
        body.append(f'<h2 id="{sid}">{html.escape(h)}</h2>')
        for b in blocks:
            if isinstance(b, tuple) and b[0] == "html":
                body.append(b[1])
            elif isinstance(b, tuple):
                body.append(lore_fig(*b[1:]))
                imgs.append({"@type": "ImageObject", "url": SITE + LORE_DIR + b[1] + "-1600.webp", "caption": b[3]})
            else:
                body.append(f"<p>{b}</p>")
    body = autolink(body, path)
    toc.append('<li><a href="#faq">Questions fréquentes</a></li>')
    art = {"@context": "https://schema.org", "@type": "Article", "headline": f["seo_title"], "description": f["description"], "image": imgs,
           "inLanguage": "fr", "datePublished": DATE_BUILD, "dateModified": DATE_BUILD, "author": {"@id": SITE + "/#org"},
           "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path,
           "about": {"@type": "Thing", "name": f["name"], "description": strip_tags(f["essentiel"][0])}}
    extra = ld(art) + faq_ld(f["faq"]) + crumbs([("Accueil", "/"), ("Glossaire", "/glossaire/"), (f["name"], path)])
    ess = f'<aside class="essentiel" aria-labelledby="ess-t"><h2 id="ess-t">L\'essentiel sur {html.escape(ABOUT[f["slug"]][0])}</h2><ul>' + "".join(f"<li>{x}</li>" for x in f["essentiel"]) + "</ul></aside>"
    books = "".join(f'<li><a href="{amazon(q)}" rel="sponsored noopener">{html.escape(n)}</a><span>{html.escape(w)}</span></li>' for n, q, w in f["books"])
    rel = []
    for r in f["related"]:
        u, n, im = link_of(r)
        rel.append(f'<a class="mini" href="{u}"><img src="{im}" width="320" height="180" alt="" loading="lazy" decoding="async"><span>{html.escape(n)}</span></a>')
    page = head(f["seo_title"] + " | Les Chroniques d'Arda", f["description"], path, hero + "-1600.webp", extra)
    page += f"""<main id="contenu">
<article class="story">
  <header class="story-head">
    <img class="story-bg" src="{hero}-1600.webp" srcset="{hero}-800.webp 800w, {hero}-1600.webp 1600w" sizes="100vw" width="1600" height="900" alt="{html.escape(f['hero_alt'])}" fetchpriority="high">
    <div class="story-title">
      {crumbs_nav([("Accueil", "/"), ("Glossaire", "/glossaire/"), (f["name"], path)])}
      <p class="kicker">{html.escape(f['kicker'])}</p>
      <h1>{html.escape(f['name'])}<span class="h1-sub">{html.escape(f['h1_sub'])}</span></h1>
      <p class="lede">{html.escape(f['lede'])}</p>
    </div>
  </header>
  {ess}
  <div class="pb-wrap">{pillar_back(path)}</div>
  <nav class="toc" aria-label="Sommaire"><p>Sommaire</p><ol>{''.join(toc)}</ol></nav>
  <div class="prose">
{chr(10).join(body)}
  </div>
  {faq_html(f["faq"], sujet=ABOUT[f["slug"]][0])}
  <aside class="books" aria-labelledby="books-t">
    <h2 id="books-t">Quel livre lire sur {html.escape(ABOUT[f["slug"]][0])} ?</h2>
    <ul>{books}</ul>
    <p class="small">Liens affiliés Amazon : la chaîne touche une petite commission, sans surcoût pour vous. Pas sûr de l'ordre ? Voir <a href="/guides/par-ou-commencer-tolkien/">par où commencer Tolkien</a>.</p>
    <p class="sources small">Sources : {html.escape(f["sources"])}</p>
  </aside>
</article>
<section class="more" aria-labelledby="more-t">
  <h2 id="more-t">À lire ensuite sur Tolkien</h2>
  <div class="minis">{''.join(rel)}</div>
</section>
{newsletter(f['slug'])}
</main>
"""
    page += foot()
    write(path, page)


def glossaire():
    path = "/glossaire/"
    title = "Glossaire de Tolkien : les noms du Silmarillion et du Seigneur des Anneaux"
    desc = "Le glossaire des Chroniques d'Arda : Morgoth, Fëanor, les Silmarils, les Anneaux de Pouvoir, Númenor, les Valar, les Noldor… les noms de l'univers de Tolkien expliqués simplement, avec des fiches illustrées."
    feats = "".join(f'<a class="mini big" href="/glossaire/{f["slug"]}/"><img src="{LORE_DIR}{f["hero"]}-800.webp" width="800" height="450" alt="" loading="lazy" decoding="async">'
                    f'<span>{html.escape(f["name"])}</span><small>{html.escape(f["kicker"])}</small></a>' for f in FICHES)
    letters, rows = [], []
    for term, d, url, im in sorted(GLOSSAIRE, key=lambda x: x[0].replace("Â", "A").replace("É", "E")):
        anchor = re.sub(r"[^a-z0-9]+", "-", term.lower().translate(str.maketrans("âäàéèêëïîôöûüçú", "aaaeeeeiioouucu"))).strip("-")
        more = f' <a class="more-l" href="{url}">En savoir plus sur {html.escape(term)}</a>' if url else ""
        thumb = f'<img src="{LORE_DIR}{im}-800.webp" width="160" height="90" alt="" loading="lazy" decoding="async">' if im else ""
        rows.append(f'<div class="term" id="{anchor}">{thumb}<dt>{html.escape(term)}</dt><dd>{d}{more}</dd></div>')
    dts = {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": "Glossaire de l'univers de Tolkien", "url": SITE + path, "inLanguage": "fr",
           "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": strip_tags(d), **({"url": SITE + u} if u else {})} for t, d, u, _ in GLOSSAIRE]}
    extra = ld(dts) + crumbs([("Accueil", "/"), ("Glossaire", path)])
    page = head(title + " | Les Chroniques d'Arda", desc, path, LORE_DIR + "morgoth-silmarils-1600.webp", extra)
    page += f"""<main id="contenu" class="guide">
<div class="plain">
  <h1>Glossaire de Tolkien<span class="h1-sub">les noms du Silmarillion et du Seigneur des Anneaux</span></h1>
  <p class="lede-plain">Les noms qui reviennent sans cesse dans <i>Le Silmarillion</i> et <i>Le Seigneur des Anneaux</i>, expliqués en deux phrases. Les plus importants ont leur fiche illustrée.</p>
  <h2>Les fiches illustrées : personnages, lieux et objets</h2>
  <div class="minis">{feats}</div>
  <h2>Les noms de Tolkien de A à Z</h2>
  <dl class="gloss">{''.join(rows)}</dl>
  <p class="small">Les noms suivent les traductions françaises publiées chez Christian Bourgois. Pour situer les événements, voir <a href="/chronologie-des-ages/">la chronologie des Âges</a>.</p>
</div>
{newsletter('glossaire')}
</main>
"""
    page += foot()
    write(path, page)


def chrono():
    path = "/chronologie-des-ages/"
    title = "Chronologie de Tolkien : les Âges de la Terre du Milieu, des Arbres à l'Anneau"
    desc = "La chronologie de l'univers de Tolkien, Âge par Âge : les Années des Arbres, le Premier Âge et Morgoth, le Second Âge et Númenor, le Troisième Âge et la Guerre de l'Anneau. Dates clés et récits complets."
    secs = []
    for i, (name, sub, events) in enumerate(CHRONO):
        lis = "".join(f'<li><span class="yr">{y}</span><span class="ev">{t}{f" <a href=\"{u}\">Lire</a>" if u else ""}</span></li>' for y, t, u in events)
        secs.append(f'<section class="age" aria-labelledby="age{i}"><h2 id="age{i}">{html.escape(name)}</h2><p class="age-sub">{html.escape(sub)}</p><ol class="timeline">{lis}</ol></section>')
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": "fr",
           "datePublished": DATE_BUILD, "dateModified": DATE_BUILD, "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
           "mainEntityOfPage": SITE + path, "image": SITE + "/assets/img/site/beleriand-1200.webp"}
    extra = ld(art) + faq_ld(CHRONO_FAQ) + crumbs([("Accueil", "/"), ("Chronologie des Âges", path)])
    page = head(title + " | Les Chroniques d'Arda", desc, path, "/assets/img/site/beleriand-1200.webp", extra)
    page += f"""<main id="contenu" class="guide">
<header class="guide-head">
  <img class="guide-bg" src="/assets/img/site/beleriand-1200.webp" width="1200" height="522" alt="" fetchpriority="high">
  <div class="guide-title">
    <h1>La chronologie des Âges<span class="h1-sub">de la Terre du Milieu, des Arbres à l'Anneau</span></h1>
    <p class="lede">L'histoire de la Terre du Milieu tient en quatre grandes époques : les Années des Arbres, puis trois Âges qui durent en tout plus de sept mille ans. <i>Le Seigneur des Anneaux</i> n'en raconte que les deux dernières années.</p>
  </div>
</header>
<div class="prose">
  <p>Les années sont comptées depuis le début de chaque Âge. Une date comme « 3019 » renvoie donc au Troisième Âge, celle du <i>Seigneur des Anneaux</i>. Les événements les plus anciens n'ont pas de date précise dans les livres publiés. Chaque lien mène au récit complet ou à la fiche du glossaire.</p>
  {''.join(secs)}
</div>
{faq_html(CHRONO_FAQ, sujet="la chronologie de Tolkien")}
{newsletter('chronologie')}
</main>
"""
    page += foot()
    write(path, page)

# ---------------------------------------------------------------- questions et arbres
from questions_data import QUESTIONS, TREES


def title_of(url):
    for a in ACHATS:
        if url == a["path"]:
            return a["title"]
    fixes = {CARTE["path"]: "La carte de la Terre du Milieu", "/lieux/": "Les lieux de la Terre du Milieu",
             "/guides/par-ou-commencer-tolkien/": "Livres de Tolkien : liste et ordre de lecture", "/guides/idees-cadeaux-tolkien/": "Idées cadeaux Seigneur des Anneaux"}
    if url in fixes:
        return fixes[url]
    for q in QUESTIONS:
        if url == f"{q.get('base', '/questions/')}{q['slug']}/":
            return q["q"]
    for t in TREES:
        if url == f"/genealogie/{t['slug']}/":
            return t["h1"] + " : " + t["h1_sub"]
    for f in FICHES:
        if url == f"/glossaire/{f['slug']}/":
            return f["name"]
    for c in PERSONNAGES:
        if url == f"/personnages/{c['slug']}/":
            return f"Qui est {c['name']} ?"
    for c in LIEUX:
        if url == f"/lieux/{c['slug']}/":
            return f"{c['name']}, {c['kicker']}"
    for st in STORIES:
        if st.get("slug") and url == f"/histoires/{st['slug']}/":
            return st["title"] + " : le récit complet"
    for q in QUESTIONS:
        if url == f"{q.get('base', '/questions/')}{q['slug']}/":
            return q["q"]
    return {"/glossaire/": "Le glossaire de Tolkien", "/chronologie-des-ages/": "La chronologie des Âges", "/personnages/": "Tous les personnages"}.get(url, url)


def question(q):
    path = f"{q.get('base', '/questions/')}{q['slug']}/"
    secs = []
    for h, ps in q["sections"]:
        def blk(x):
            if isinstance(x, tuple):
                if x[0] == "img_g":
                    return lore_fig(*x[1:]).replace(LORE_DIR, "/assets/img/gollum/")
                return lore_fig(*x[1:])
            return f"<p>{x}</p>"
        secs.append(f"<h2>{html.escape(h)}</h2>" + "".join(blk(x) for x in ps))
    rel = "".join(f'<li><a href="{u}">{html.escape(title_of(u))}</a></li>' for u in q["related"])
    books = "".join(f'<li><a href="{amazon(b)}" rel="sponsored noopener">{html.escape(n)}</a><span>{html.escape(w)}</span></li>' for n, b, w in q["books"])
    art = {"@context": "https://schema.org", "@type": "Article", "headline": q["q"], "description": q["desc"], "inLanguage": "fr",
           "image": SITE + q["img"], "datePublished": DATE_BUILD, "dateModified": DATE_BUILD,
           "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": strip_tags(q["answer"])}}]}
    extra = ld(art) + ld(faq) + crumbs([("Accueil", "/"), ("Questions", "/questions/"), (q["q"], path)])
    META[path] = (q["title"], q["desc"])
    page = head(q["title"], q["desc"], path, q["img"], extra)
    page += f"""<main id="contenu" class="guide">
<article class="plain qpage">
  {crumbs_nav([("Accueil", "/"), ("Questions", "/questions/"), (q["q"], path)])}
  <h1>{html.escape(q['q'])}</h1>
  <div class="answer"><p class="answer-k">La réponse courte</p><p>{q['answer']}</p></div>
  {pillar_back(path)}
  <img class="q-img" src="{q['img']}" width="1600" height="900" alt="{html.escape(q['img_alt'])}" loading="lazy" decoding="async">
  <div class="prose">{''.join(secs)}</div>
  <aside class="books" aria-labelledby="books-t">
    <h2 id="books-t">Où le lire chez Tolkien ?</h2>
    <ul>{books}</ul>
    <p class="small">Liens affiliés Amazon : la chaîne touche une petite commission, sans surcoût pour vous.</p>
    <p class="sources small">Sources : {html.escape(q['sources'])}</p>
  </aside>
  <nav class="rel" aria-labelledby="rel-t"><h2 id="rel-t">Pour aller plus loin</h2><ul>{rel}<li><a href="/questions/">Toutes les questions sur Tolkien</a></li></ul></nav>
</article>
{newsletter('question')}
</main>
"""
    page += foot()
    write(path, page)


def questions_hub():
    path = "/questions/"
    title = "Les questions sur Tolkien, réponses d'après les livres"
    desc = "Les questions que tout le monde se pose sur Tolkien, avec des réponses courtes et sourcées : les aigles, Tom Bombadil, les Balrogs, Arwen, Gandalf, les Valar…"
    items = "".join(f'<li><a href="{q.get("base", "/questions/")}{q["slug"]}/">{html.escape(q["q"])}</a><p>{strip_tags(q["answer"]).split(". ")[0]}.</p></li>' for q in QUESTIONS)
    trees = "".join(f'<li><a href="/genealogie/{t["slug"]}/">{html.escape(t["h1"])}</a><p>{html.escape(t["h1_sub"].capitalize())}.</p></li>' for t in TREES)
    lst = {"@context": "https://schema.org", "@type": "ItemList", "name": "Questions sur Tolkien",
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}{q.get('base', '/questions/')}{q['slug']}/", "name": q["q"]} for i, q in enumerate(QUESTIONS)]}
    extra = ld(lst) + crumbs([("Accueil", "/"), ("Questions", path)])
    META[path] = (title, desc)
    page = head(title, desc, path, "/assets/img/site/beleriand-1200.webp", extra)
    page += f"""<main id="contenu" class="guide">
<div class="plain">
  {crumbs_nav([("Accueil", "/"), ("Questions", path)])}
  <h1>Les questions sur Tolkien<span class="h1-sub">des réponses courtes, d'après les livres</span></h1>
  <p class="lede-plain">Chaque page commence par la réponse en quelques lignes, puis donne le détail et les sources. Une question manque ? Posez-la en commentaire sur <a href="{YT}" rel="noopener">la chaîne YouTube</a>.</p>
  <h2>Les questions</h2>
  <ul class="qlist">{items}</ul>
  <h2>Les arbres généalogiques</h2>
  <ul class="qlist">{trees}</ul>
</div>
{newsletter('questions')}
</main>
"""
    page += foot()
    write(path, page)


def tree_svg(t):
    W, H = t["w"], t["h"]
    nw, nh = 170, 54
    out = [f'<svg class="tree-svg" viewBox="0 0 {W} {H + 20}" role="img" aria-labelledby="tree-t tree-d" xmlns="http://www.w3.org/2000/svg">',
           f'<title id="tree-t">{html.escape(t["h1"])}</title><desc id="tree-d">{html.escape(strip_tags(t["answer"]))}</desc>']
    N = t["nodes"]
    for a, b, kind in t["links"]:
        _, _, x1, y1, _ = N[a]; _, _, x2, y2, _ = N[b]
        if kind == "union":
            out.append(f'<line class="t-union" x1="{x1}" y1="{y1 + nh / 2}" x2="{x2}" y2="{y2 + nh / 2}"/>')
        else:
            my = (y1 + nh + y2) / 2
            cls = "t-line dash" if kind == "lignee" else "t-line"
            out.append(f'<path class="{cls}" d="M{x1} {y1 + nh} V{my} H{x2} V{y2}"/>')
    for k, (lab, sub, x, y, url) in N.items():
        box = (f'<rect x="{x - nw / 2}" y="{y}" width="{nw}" height="{nh}" rx="3"/>'
               f'<text class="t-name" x="{x}" y="{y + 22}">{html.escape(lab)}</text>'
               f'<text class="t-sub" x="{x}" y="{y + 41}">{html.escape(sub if len(sub) <= 30 else sub[:28] + "…")}</text>')
        if url:
            out.append(f'<a class="t-node link" href="{url}">{box}</a>')
        else:
            out.append(f'<g class="t-node">{box}</g>')
    out.append("</svg>")
    return "".join(out)


def tree_page(t):
    path = f"/genealogie/{t['slug']}/"
    people = "".join(f'<li><b>{html.escape(l)}</b> : {html.escape(s)}' + (f' (<a href="{u}">en savoir plus</a>)' if u else "") + "</li>" for l, s, _, _, u in t["nodes"].values())
    art = {"@context": "https://schema.org", "@type": "Article", "headline": t["title"], "description": t["desc"], "inLanguage": "fr",
           "datePublished": DATE_BUILD, "dateModified": DATE_BUILD, "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
           "mainEntityOfPage": SITE + path, "image": SITE + "/assets/img/site/beleriand-1200.webp"}
    extra = ld(art) + crumbs([("Accueil", "/"), ("Questions", "/questions/"), (t["h1"], path)])
    META[path] = (t["title_tag"], t["desc"])
    page = head(t["title_tag"], t["desc"], path, "/assets/img/site/beleriand-1200.webp", extra)
    page += f"""<main id="contenu" class="guide">
<article class="plain qpage tree-page">
  {crumbs_nav([("Accueil", "/"), ("Questions", "/questions/"), (t["h1"], path)])}
  <h1>{html.escape(t['h1'])}<span class="h1-sub">{html.escape(t['h1_sub'])}</span></h1>
  <div class="answer"><p class="answer-k">En bref</p><p>{t['answer']}</p></div>
</article>
<figure class="tree" aria-label="Arbre généalogique">
  <div class="tree-scroll">{tree_svg(t)}</div>
  <figcaption>Trait plein : parent et enfant. Trait horizontal : union. Les cases dorées mènent au récit ou à la fiche.</figcaption>
</figure>
<div class="plain qpage">
  <div class="prose"><h2>À retenir</h2>{''.join(f"<p>{n}</p>" for n in t['notes'])}
  {''.join(lore_fig(n, c, c) for n, c in t.get("imgs", []))}
  <h2>Les personnes de l'arbre</h2><ul class="people">{people}</ul></div>
  <p class="sources small">Sources : {html.escape(t['sources'])}</p>
</div>
{newsletter('genealogie')}
</main>
"""
    page += foot()
    write(path, page)


# ---------------------------------------------------------------- personnages
from personnages_data import PERSONNAGES


def short_desc(t, n=155):
    t = strip_tags(t)
    if len(t) <= n:
        return t
    cut = t[:n].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "…"


# ---------------------------------------------------------------- livres (affiliation) pour fiches courtes
B_SIL = ("Le Silmarillion", "le+silmarillion+tolkien", "le récit complet des Premier et Deuxième Âges")
B_SDA = ("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "le grand roman de la guerre de l'Anneau")
B_HOB = ("Le Hobbit", "le+hobbit+tolkien", "le voyage de Bilbon, le meilleur point d'entrée")
B_CLI = ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "les compléments sur Númenor, Galadriel et les Anneaux")
B_GON = ("La Chute de Gondolin", "la+chute+de+gondolin+tolkien", "toute l'histoire de Tuor et de la cité cachée")
B_BER = ("Beren et Lúthien", "beren+et+luthien+tolkien", "la légende de Beren et Lúthien en un volume")
B_HUR = ("Les Enfants de Húrin", "les+enfants+de+hurin+tolkien", "le destin de Túrin en un volume")
B_NUM = ("La Chute de Númenor", "la+chute+de+numenor+tolkien", "le Deuxième Âge réuni en un volume")
BOOKS_BY = {
    "finwe": [B_SIL], "fingolfin": [B_SIL, B_BER], "finarfin": [B_SIL], "fingon": [B_SIL, B_HUR],
    "turgon": [B_GON, B_SIL], "finrod": [B_BER, B_SIL], "celebrimbor": [B_CLI, B_NUM, B_SIL],
    "idril": [B_GON, B_SIL], "tuor": [B_GON, B_CLI], "dior": [B_SIL, B_BER], "elwing": [B_SIL],
    "elros": [B_NUM, B_SIL, B_CLI], "elrond": [B_SDA, B_HOB, B_SIL], "aragorn": [B_SDA, B_CLI],
    "la-comte": [B_HOB, B_SDA], "fondcombe": [B_HOB, B_SDA], "fangorn": [B_SDA], "minas-tirith": [B_SDA, B_CLI],
    "mordor": [B_SDA, B_NUM], "la-moria": [B_SDA, B_HOB], "la-lorien": [B_SDA, B_CLI], "les-havres-gris": [B_SDA, B_SIL],
    "isengard": [B_SDA, B_CLI], "erebor": [B_HOB, B_SDA],
}


def books_aside(slug, sujet):
    bs = BOOKS_BY.get(slug)
    if not bs:
        return ""
    li = "".join(f'<li><a href="{amazon(q)}" rel="sponsored noopener">{html.escape(n)}</a><span>{html.escape(w)}</span></li>' for n, q, w in bs)
    return f"""<aside class="books" aria-labelledby="books-t">
    <h2 id="books-t">Quel livre lire sur {html.escape(sujet)} ?</h2>
    <ul>{li}</ul>
    <p class="small">Liens affiliés Amazon : la chaîne touche une petite commission, sans surcoût pour vous. Pas sûr de l'ordre ? Voir <a href="/guides/par-ou-commencer-tolkien/">par où commencer Tolkien</a>.</p>
  </aside>"""


def personnage(c):
    path = f"/personnages/{c['slug']}/"
    title = f"Qui est {c['name']} ? {c['role'][0].upper() + c['role'][1:]}"
    if len(title) > 60:
        title = f"Qui est {c['name']} ? (Tolkien)"
    desc = short_desc(c["answer"])
    if path in META:
        title, desc = META[path]
    META[path] = (title, desc)
    body = []
    for x in c["paras"]:
        body.append(lore_fig(*x[1:]) if isinstance(x, tuple) else f"<p>{x}</p>")
    body = autolink(body, path)
    hero = (LORE_DIR + c["img"] + "-1600.webp") if c["img"] else None
    rel = "".join(f'<li><a href="{u}">{html.escape(title_of(u))}</a></li>' for u in c["related"])
    art = {"@context": "https://schema.org", "@type": "Article", "headline": f"Qui est {c['name']} ?", "description": desc, "inLanguage": "fr",
           "datePublished": DATE_BUILD, "dateModified": DATE_BUILD, "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
           "mainEntityOfPage": SITE + path, "about": {"@type": "Person", "name": c["name"], "description": c["role"]}}
    if hero:
        art["image"] = SITE + hero
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f"Qui est {c['name']} ?", "acceptedAnswer": {"@type": "Answer", "text": strip_tags(c["answer"])}}]}
    extra = ld(art) + ld(faq) + crumbs([("Accueil", "/"), ("Personnages", "/personnages/"), (c["name"], path)])
    img = f'<img class="q-img" src="{hero}" width="1600" height="900" alt="{html.escape(c["img_alt"])}" loading="lazy" decoding="async">' if hero else ""
    page = head(title, desc, path, hero or "/assets/img/site/beleriand-1200.webp", extra)
    page += f"""<main id="contenu" class="guide">
<article class="plain qpage">
  {crumbs_nav([("Accueil", "/"), ("Personnages", "/personnages/"), (c["name"], path)])}
  <h1>{html.escape(c['name'])}<span class="h1-sub">{html.escape(c['role'])}</span></h1>
  <div class="answer"><p class="answer-k">Qui est {html.escape(c['name'])} ?</p><p>{c['answer']}</p></div>
  {pillar_back(path)}
  {img}
  <div class="prose"><h2>L'histoire de {html.escape(c['name'])}</h2>{''.join(body)}</div>
  {books_aside(c['slug'], c['name'])}
  <nav class="rel" aria-labelledby="rel-t"><h2 id="rel-t">Pour aller plus loin</h2><ul>{rel}<li><a href="/personnages/">Tous les personnages</a></li></ul></nav>
</article>
{newsletter('personnage')}
</main>
"""
    page += foot()
    write(path, page)


def personnages_hub():
    path = "/personnages/"
    title = "Les personnages de Tolkien : qui est qui ?"
    desc = "Qui est qui dans l'univers de Tolkien : Finwë, Fingolfin, Turgon, Finrod, Celebrimbor, Tuor, Idril, Elwing, Elros, Elrond, Aragorn… en quelques lignes."
    META[path] = (title, desc)
    cards = []
    for c in PERSONNAGES:
        im = f'<img src="{LORE_DIR}{c["img"]}-800.webp" width="800" height="450" alt="" loading="lazy" decoding="async">' if c["img"] else '<img src="/assets/img/site/beleriand-1200.webp" width="800" height="450" alt="" loading="lazy">'
        cards.append(f'<a class="mini big" href="/personnages/{c["slug"]}/">{im}<span>{html.escape(c["name"])}</span><small>{html.escape(c["role"])}</small></a>')
    others = [("Fëanor", "/glossaire/feanor/"), ("Galadriel", "/histoires/galadriel/"), ("Gandalf", "/glossaire/gandalf/"), ("Saroumane", "/glossaire/saroumane/"),
              ("Sauron", "/histoires/sauron/"), ("Morgoth", "/glossaire/morgoth/"), ("Gollum", "/histoires/gollum/"), ("Eärendil", "/glossaire/earendil/"),
              ("Beren et Lúthien", "/histoires/beren-et-luthien/"), ("Túrin", "/histoires/les-enfants-de-hurin/"), ("Arwen", "/questions/pourquoi-arwen-devient-mortelle/"),
              ("Tom Bombadil", "/questions/qui-est-tom-bombadil/"), ("Glorfindel", "/questions/qui-est-glorfindel/")]
    oth = "".join(f'<li><a href="{u}">{html.escape(n)}</a></li>' for n, u in others)
    lst = {"@context": "https://schema.org", "@type": "ItemList", "name": "Personnages de Tolkien",
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/personnages/{c['slug']}/", "name": c["name"]} for i, c in enumerate(PERSONNAGES)]}
    extra = ld(lst) + crumbs([("Accueil", "/"), ("Personnages", path)])
    page = head(title, desc, path, LORE_DIR + "elrond-1600.webp", extra)
    page += f"""<main id="contenu" class="guide">
<div class="plain">
  {crumbs_nav([("Accueil", "/"), ("Personnages", path)])}
  <h1>Les personnages de Tolkien<span class="h1-sub">qui est qui, en quelques lignes</span></h1>
  <p class="lede-plain">Les noms qui reviennent dans <a href="/chronologie-des-ages/">la chronologie</a> et dans les arbres généalogiques (<a href="/genealogie/maison-de-finwe/">maison de Finwë</a>, <a href="/genealogie/elrond-et-aragorn/">d'Elrond à Aragorn</a>), expliqués simplement.</p>
  <div class="minis">{''.join(cards)}</div>
  <h2>Les grands personnages, en récit complet</h2>
  <ul class="cols">{oth}</ul>
</div>
{newsletter('personnages')}
</main>
"""
    page += foot()
    write(path, page)


# ---------------------------------------------------------------- lieux
from lieux_data import LIEUX
LIEUX_DIR = "/assets/img/lieux/"


def lieu(c):
    path = f"/lieux/{c['slug']}/"
    title = f"{c['name']} : situation et histoire (Tolkien)"
    desc = short_desc(c["answer"])
    if path in META:
        title, desc = META[path]
    META[path] = (title, desc)
    body = autolink([f"<p>{x}</p>" for x in c["paras"]], path)
    hero = LIEUX_DIR + c["img"] + "-1600.webp"
    rel = "".join(f'<li><a href="{u}">{html.escape(title_of(u))}</a></li>' for u in c["related"])
    place = {"@context": "https://schema.org", "@type": "Article", "headline": f"{c['name']} ({c['kicker']})", "description": desc, "inLanguage": "fr",
             "image": SITE + hero, "datePublished": DATE_BUILD, "dateModified": DATE_BUILD, "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
             "mainEntityOfPage": SITE + path, "about": {"@type": "Place", "name": c["name"], "description": c["where"]}}
    faqs = [(f"Qu'est-ce que {c['name'][0].lower() + c['name'][1:] if c['name'].startswith(('La ', 'Le ')) else c['name']} ?", c["answer"])] + c["faq"]
    extra = ld(place) + faq_ld(faqs) + crumbs([("Accueil", "/"), ("Lieux", "/lieux/"), (c["name"], path)])
    page = head(title, desc, path, hero, extra)
    page += f"""<main id="contenu" class="guide">
<article class="plain qpage">
  {crumbs_nav([("Accueil", "/"), ("Lieux", "/lieux/"), (c["name"], path)])}
  <h1>{html.escape(c['name'])}<span class="h1-sub">{html.escape(c['kicker'])}</span></h1>
  <div class="answer"><p class="answer-k">En bref</p><p>{c['answer']}</p></div>
  <p class="where"><strong>Où ?</strong> {html.escape(c['where'])}</p>
  <img class="q-img" src="{hero}" width="1600" height="900" alt="{html.escape(c['img_alt'])}" fetchpriority="high" decoding="async">
  <div class="prose"><h2>L'histoire de {html.escape(c['name'][0].lower() + c['name'][1:] if c['name'].startswith(('La ', 'Le ')) else c['name'])}</h2>{''.join(body)}</div>
  {faq_html(c['faq'], 'faq', c['name'])}
  {books_aside(c['slug'], c['name'][0].lower() + c['name'][1:] if c['name'].startswith(('La ', 'Le ')) else c['name'])}
  <nav class="rel" aria-labelledby="rel-t"><h2 id="rel-t">Pour aller plus loin</h2><ul>{rel}<li><a href="/lieux/">Tous les lieux</a></li></ul></nav>
</article>
{newsletter('lieu')}
</main>
"""
    page += foot()
    write(path, page)


def lieux_hub():
    path = "/lieux/"
    title = "Les lieux de la Terre du Milieu (Tolkien)"
    desc = "Les grands lieux de Tolkien expliqués : la Comté, Fondcombe, la Moria, la Lórien, Isengard, Minas Tirith, le Mordor… où ils sont et ce qui s'y passe."
    META[path] = (title, desc)
    cards = "".join(f'<a class="mini big" href="/lieux/{c["slug"]}/"><img src="{LIEUX_DIR}{c["img"]}-800.webp" width="800" height="450" alt="" loading="lazy" decoding="async"><span>{html.escape(c["name"])}</span><small>{html.escape(c["kicker"])}</small></a>' for c in LIEUX)
    lst = {"@context": "https://schema.org", "@type": "ItemList", "name": "Lieux de la Terre du Milieu",
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/lieux/{c['slug']}/", "name": c["name"]} for i, c in enumerate(LIEUX)]}
    extra = ld(lst) + crumbs([("Accueil", "/"), ("Lieux", path)])
    page = head(title, desc, path, LIEUX_DIR + "minas-tirith-1600.webp", extra)
    page += f"""<main id="contenu" class="guide">
<div class="plain">
  {crumbs_nav([("Accueil", "/"), ("Lieux", path)])}
  <h1>Les lieux de la Terre du Milieu<span class="h1-sub">où ils se trouvent, ce qui s'y passe</span></h1>
  <p class="lede-plain">De la Comté au Mordor, les lieux qui reviennent dans les récits, expliqués simplement. Pour suivre les voyages sur la carte, ouvrez <a href="/lieux/carte-terre-du-milieu/">la carte de la Terre du Milieu en français</a> ou lisez les <a href="/histoires/">récits complets</a> ; pour situer les événements dans le temps, la <a href="/chronologie-des-ages/">chronologie des Âges</a>.</p>
  <div class="minis">{cards}</div>
</div>
{newsletter('lieux')}
</main>
"""
    page += foot()
    write(path, page)


def buy_tables(t):
    """Tableaux d'achat : chaque cellule porte le nom de sa colonne, pour l'affichage en fiches sur mobile."""
    def one(m):
        tab = m.group(0)
        heads = re.findall(r"<th>(.*?)</th>", tab)
        if not heads[-1].startswith("Où l"):
            return tab
        def row(r):
            it = iter(heads)
            return re.sub(r"<td>", lambda _: f'<td data-l="{html.escape(next(it))}">', r.group(0))
        return re.sub(r"<tr><td>.*?</tr>", row, tab, flags=re.S).replace('class="vtable"', 'class="vtable buy"')
    return re.sub(r"<table.*?</table>", one, t, flags=re.S)


def aff_links(t):
    t = re.sub(r"(?<=[\w»]) ([?!:;])(?=[^<>]*</h[23]>)", "\u00a0\\1", buy_tables(t))
    return re.sub(r"\[\[aff:([^|\]]+)\|([^\]]+)\]\]", lambda m: aff(m.group(2), m.group(1)), t)


def page_achat(a, carte=False):
    """Guide d'achat, ou page de la carte (carte=True)."""
    path = a["path"]
    parent = ("Lieux", "/lieux/") if carte else ("Guides", "/guides/")
    name = "Carte de la Terre du Milieu" if carte else a["crumb"]
    META[path] = (a["title"], a["desc"])
    img = "/assets/img/carte/terre-du-milieu-2400.webp" if carte else a["img"] + "-1600.webp"
    trail = [("Accueil", "/"), parent, (name, path)]
    lds = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"], "inLanguage": "fr", "image": SITE + img,
           "datePublished": a["date"], "dateModified": a["date"], "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path}
    rel = "".join(f'<li><a href="{u}">{html.escape(title_of(u))}</a></li>' for u in a["related"])
    page = head(a["title"], a["desc"], path, img, ld(lds) + faq_ld(a["faq"]) + crumbs(trail))
    if carte:
        import carte as _c
        hot = "".join(f'<a href="{u}" aria-label="{html.escape(t.title() if t.isupper() else t)}" style="left:{x:.2f}%;top:{y:.2f}%;width:{w:.2f}%;height:{h:.2f}%"></a>' for t, u, x, y, w, h in _c.boxes())
        h1 = 'Carte de la Terre du Milieu<span class="h1-sub">en français, lieu par lieu</span>'
        top = f"""<figure class="mapfr"><div class="mapfr-in" tabindex="0" role="group" aria-label="Carte de la Terre du Milieu, défilable">
  <div class="mapfr-pan"><img src="/assets/img/carte/terre-du-milieu-1200.webp" srcset="/assets/img/carte/terre-du-milieu-1200.webp 1200w, /assets/img/carte/terre-du-milieu-2400.webp 2400w" sizes="(max-width:900px) 900px, 1200px" width="1200" height="800" alt="Carte de la Terre du Milieu en français : la Comté, Fondcombe, la Moria, la Lothlórien, le Rohan, le Gondor et le Mordor" fetchpriority="high" decoding="async">{hot}</div></div>
  <figcaption>Touchez un nom doré ou « Mordor » pour ouvrir la page du lieu, quand elle existe. Sur cette peinture, le Brandevin part d'une baie ; dans les livres, il naît au lac Evendim. <a href="/assets/img/carte/terre-du-milieu-2400.webp">Voir la carte en grand</a>.</figcaption></figure>"""
    else:
        h1 = f'{html.escape(a["h1"])}<span class="h1-sub">{html.escape(a["sub"])}</span>'
        top = ""
    page += f"""<main id="contenu" class="guide achat">
<article class="plain qpage">
  {crumbs_nav(trail)}
  <h1>{h1}</h1>
  <div class="answer"><p class="answer-k">En bref</p><p>{a['answer']}</p></div>
</article>
{top}
<article class="plain qpage suite">
  <div class="prose">{aff_links(a['body'])}</div>
  {faq_html(a['faq'])}
  <nav class="rel" aria-labelledby="rel-t"><h2 id="rel-t">Pour aller plus loin</h2><ul>{rel}</ul></nav>
</article>
{newsletter('lieu' if carte else 'guide')}
</main>
"""
    write(path, page + foot())


def build_og():
    import og
    def add(path, bg, title, sub=""):
        key = path.strip("/").replace("/", "-") or "accueil"
        fixed = img_fix(bg)
        OG[path] = og.make(ROOT, key + ("-3" if fixed != bg else ""), fixed, title, sub)
    add("/", "/assets/img/site/beleriand-2400.webp", "Les légendes de Tolkien racontées et expliquées", "Récits, cartes, glossaire et questions")
    for st in STORIES:
        if st.get("slug"):
            add(f"/histoires/{st['slug']}/", st["img_dir"] + st["hero"] + "-1600.webp", st["title"], H1_SUB.get(st["slug"], ""))
    for f in FICHES:
        add(f"/glossaire/{f['slug']}/", LORE_DIR + f["hero"] + "-1600.webp", f["name"], f["h1_sub"])
    for q in QUESTIONS:
        add(f"{q.get('base', '/questions/')}{q['slug']}/", q["img"], q["q"], "La réponse d'après les livres")
    for t in TREES:
        add(f"/genealogie/{t['slug']}/", LORE_DIR + t.get("og", "x") + "-1600.webp" if t.get("og") else "/assets/img/site/beleriand-2400.webp", t["h1"], t["h1_sub"])
    for c in PERSONNAGES:
        add(f"/personnages/{c['slug']}/", (LORE_DIR + c["img"] + "-1600.webp") if c["img"] else "/assets/img/site/beleriand-2400.webp", f"Qui est {c['name']} ?", c["role"])
    add("/personnages/", LORE_DIR + "elrond-1600.webp", "Les personnages de Tolkien", "Qui est qui, en quelques lignes")
    add("/glossaire/", LORE_DIR + "morgoth-silmarils-1600.webp", "Glossaire de Tolkien", "Les noms du Silmarillion et du Seigneur des Anneaux")
    add("/chronologie-des-ages/", "/assets/img/site/beleriand-2400.webp", "La chronologie des Âges", "Des Arbres de Valinor à la fin de l'Anneau")
    add("/questions/", LORE_DIR + "ainur-vision-1600.webp", "Les questions sur Tolkien", "Des réponses courtes, d'après les livres")
    add("/guides/par-ou-commencer-tolkien/", "/assets/img/site/beleriand-2400.webp", "Livres de Tolkien", "La liste et l'ordre de lecture")
    add("/guides/idees-cadeaux-tolkien/", "/assets/img/lieux/comte-1600.webp", "Cadeau Seigneur des Anneaux", "Nos idées, du débutant au passionné")
    for a in ACHATS:
        add(a["path"], a["img"] + "-1600.webp", a["h1"], a["sub"][0].upper() + a["sub"][1:])
    add(CARTE["path"], "/assets/img/carte/terre-du-milieu-2400.webp", "Carte de la Terre du Milieu", "En français, lieu par lieu")


if __name__ == "__main__":
    build_og()
    home()
    for s in STORIES:
        if s.get("slug"):
            article(s)
    simple("/merci/", "Inscription enregistrée",
           '<p>Merci ! Vous recevrez un e-mail à la sortie de la prochaine chronique.</p><p><a class="btn" href="/">Retour aux récits</a></p>',
           "Inscription à la lettre des Chroniques d'Arda.")
    simple("/404/", "Page introuvable",
           '<p>Cette page n\'existe pas ou a changé d\'adresse.</p><p><a class="btn" href="/histoires/">Voir tous les récits</a> <a class="btn" href="/">Retour à l\'accueil</a></p>',
           "Page introuvable.")
    import shutil
    shutil.copy(os.path.join(ROOT, "404", "index.html"), os.path.join(ROOT, "404.html"))
    shutil.rmtree(os.path.join(ROOT, "404"))
    simple("/mentions-legales/", "Mentions légales", f"""
<h2>Éditeur</h2><p>Les Chroniques d'Arda, site personnel non commercial édité par un particulier. Contact : <a href="mailto:contact@chroniquesdarda.fr">contact@chroniquesdarda.fr</a>.</p>
<h2>Hébergement</h2><p>Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis, <a href="https://www.cloudflare.com">cloudflare.com</a>.</p>
<h2>Propriété intellectuelle</h2><p>Les textes, cartes et mises en page sont originaux. Les illustrations sont générées par intelligence artificielle. Les œuvres de J.R.R. Tolkien appartiennent à leurs ayants droit ; ce site de passionné n'est affilié ni au Tolkien Estate, ni à Middle-earth Enterprises, ni aux éditeurs.</p>
<h2>Liens affiliés</h2><p>En tant que Partenaire Amazon, le site perçoit une commission sur les achats éligibles réalisés via les liens vers Amazon.fr, sans surcoût pour l'acheteur.</p>
<h2>Données personnelles</h2><p>Le site n'utilise ni cookie publicitaire ni outil de mesure d'audience. Les vidéos YouTube ne sont chargées qu'après un clic sur le bouton de lecture. L'adresse e-mail laissée dans le formulaire d'inscription sert uniquement à envoyer les nouvelles chroniques ; elle n'est ni vendue ni partagée. Pour la faire supprimer, écrivez à contact@chroniquesdarda.fr.</p>
""", "Mentions légales du site Les Chroniques d'Arda.")
    eps = "".join(f'<li><a href="/histoires/{x["slug"]}/">{html.escape(x["title"])}</a></li>' for x in STORIES if x.get("slug") in PODCAST_EP)
    simple("/podcast/", "Le podcast des Chroniques d'Arda", f"""
<p>Les grandes légendes de Tolkien racontées et expliquées, comme au coin du feu : une histoire complète par épisode, d'après les livres et sans jargon. Idéal en voiture, en marchant ou avant de dormir.</p>
<p><strong>Écouter sur :</strong> {podcast_links()}.</p>
<h2>Les épisodes</h2><ol>{eps}</ol>
<p>Chaque épisode a son récit écrit et illustré sur ce site, avec la carte des voyages et les personnages.</p>
<p class="small">Un nouvel épisode sort après chaque vidéo de <a href="{YT}" rel="noopener">la chaîne YouTube</a>. Flux RSS pour les autres applications : <a href="{PODCAST_RSS}" rel="noopener">{PODCAST_RSS}</a>. Narration réalisée avec une voix de synthèse.</p>
""", "Le podcast des Chroniques d'Arda : les légendes de Tolkien racontées et expliquées (Sauron, Beren et Lúthien, Galadriel, Húrin), sur Spotify, Apple Podcasts, Deezer et Amazon Music.")
    guide()
    cadeaux()
    histoires_hub()
    guides_hub()
    for u in UNIVERS:
        univers_page(u)
    for f in FICHES:
        fiche(f)
    glossaire()
    chrono()
    for q in QUESTIONS:
        question(q)
    questions_hub()
    for t in TREES:
        tree_page(t)
    for c in PERSONNAGES:
        personnage(c)
    personnages_hub()
    for c in LIEUX:
        lieu(c)
    lieux_hub()
    for a in ACHATS:
        page_achat(a)
    page_achat(CARTE, carte=True)
    about()
    llms()
    sitemap()
    print("ok")
