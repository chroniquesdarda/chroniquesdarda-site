# Pages « une question, une réponse ». Réponse d'abord, puis le détail.
# Paragraphes : HTML simple autorisé (<i>, <a>).

QUESTIONS = [
    {
        "slug": "pourquoi-les-aigles-n-ont-pas-emmene-frodon",
        "q": "Pourquoi les aigles n'ont-ils pas emmené Frodon au Mordor ?",
        "title": "Pourquoi les aigles n'ont pas emmené Frodon au Mordor ?",
        "desc": "La vraie réponse, d'après les livres de Tolkien : les Aigles ne sont pas des montures, Sauron surveille le ciel, et la quête ne pouvait réussir qu'en secret.",
        "img": "/assets/img/lore/thorondor-1600.webp", "img_alt": "Un aigle géant aux ailes dorées en plein vol",
        "answer": "Parce que les Aigles ne sont pas des montures au service des peuples libres : ce sont des messagers de Manwë qui n'interviennent que rarement. Et un vol direct vers le Mordor aurait été repéré : Sauron surveillait le ciel avec ses Nazgûl ailés, et la seule chance de la quête était de passer inaperçue.",
        "sections": [
            ("Qui sont les Aigles ?", [
                "Chez Tolkien, les grands Aigles ne sont pas de simples oiseaux géants. Ils servent Manwë, le roi des Valar, et veillent sur la Terre du Milieu depuis le Premier Âge. Leur roi Thorondor a emporté le corps de Fingolfin et griffé le visage de Morgoth : <a href=\"/glossaire/morgoth/\">voir la fiche Morgoth</a>. Ils agissent selon leur propre volonté et celle des Valar, pas sur commande.", ("img", "ainur-manwe", "Manwë sur sa montagne, un aigle à ses côtés", "Les Aigles sont les messagers de Manwë."), 
            ]),
            ("Pourquoi un vol vers le Mordor aurait échoué", [
                "La stratégie du Conseil d'Elrond repose sur le secret : Sauron imagine que ses ennemis veulent utiliser l'Anneau, pas le détruire. Un aigle traversant le ciel du Mordor aurait attiré l'Œil aussitôt. Les Nazgûl, montés sur leurs bêtes ailées, contrôlent l'air au-dessus du Mordor pendant la Guerre de l'Anneau : <a href=\"/glossaire/nazgul/\">voir la fiche Nazgûl</a>.",
                "Il y a aussi l'Anneau lui-même. Plus on approche de la Montagne du Destin, plus son pouvoir grandit. Celui qui le porte, ou l'aigle qui le transporte, pourrait être tenté de le garder. Seul un porteur humble, avançant à pied et caché, avait une chance.",
            ]),
            ("Et à la fin ?", [
                "Les Aigles interviennent bien, mais une fois l'Anneau détruit : Gwaihir vient chercher Frodon et Sam sur les pentes de la Montagne du Destin. À ce moment-là, Sauron est tombé et le ciel est libre. Tolkien expliquait dans ses lettres que les Aigles sont un ressort dangereux pour un récit, et qu'il les utilisait avec parcimonie.", ("img", "nazgul-fin", "Des bêtes ailées en flammes tombent au-dessus d'un volcan", "Les Nazgûl ailés périssent quand l'Anneau est détruit."), 
            ]),
        ],
        "related": ["/glossaire/nazgul/", "/histoires/gollum/", "/glossaire/gandalf/"],
        "sources": "Le Seigneur des Anneaux (« Le Conseil d'Elrond », « Le Champ de Cormallen ») ; Le Silmarillion ; Lettres de J.R.R. Tolkien, lettre 210.",
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "Le Conseil d'Elrond et le sauvetage final.")],
    },
    {
        "slug": "difference-entre-sauron-et-morgoth",
        "q": "Quelle différence entre Sauron et Morgoth ?",
        "title": "Morgoth vs Sauron : quelle différence ?",
        "desc": "Morgoth est le premier Seigneur des Ténèbres, l'égal des Valar. Sauron est son ancien lieutenant, un Maia moins puissant. La différence expliquée simplement.",
        "img": "/assets/img/lore/morgoth-silmarils-1600.webp", "img_alt": "Morgoth en armure noire tient les Silmarils brûlants",
        "answer": "Morgoth (Melkor) est le premier Seigneur des Ténèbres, l'un des Ainur les plus puissants, l'égal des Valar. Sauron est un Maia, un esprit de rang inférieur, qui fut son lieutenant au Premier Âge. Sauron ne devient le grand ennemi qu'après la chute de Morgoth, chassé hors du monde à la fin du Premier Âge.",
        "sections": [
            ("Morgoth, le maître", [
                "Melkor est le plus doué des Ainur, les esprits qui ont chanté le monde. Il veut tout dominer et tout détruire : il abat les Lampes, empoisonne les Arbres de Valinor, vole les Silmarils. Toute l'histoire du <i>Silmarillion</i> est la guerre contre lui. Il est vaincu à la Guerre de la Colère et jeté dans le Vide. <a href=\"/glossaire/morgoth/\">Lire la fiche Morgoth</a>.",
            ]),
            ("Sauron, le serviteur devenu maître", [
                "Sauron s'appelait Mairon, « l'Admirable », serviteur d'Aulë le forgeron. Séduit par Melkor, il devient son meilleur lieutenant. Après la chute de son maître, il reprend son œuvre à sa façon : moins de destruction pure, plus de domination organisée. C'est lui qui forge l'Anneau Unique au Second Âge. <a href=\"/histoires/sauron/\">Lire toute l'histoire de Sauron</a>.", ("img", "anneau-unique", "Une main noire tient l'Anneau Unique devant les flammes", "Sauron forge l'Anneau Unique."), 
            ]),
            ("En résumé", [
                "Morgoth veut abîmer le monde ; Sauron veut le gouverner. Morgoth est l'ennemi du <i>Silmarillion</i> ; Sauron est celui du <i>Seigneur des Anneaux</i>. Gandalf le rappelle lui-même : Sauron n'est qu'un serviteur, ou un émissaire, de l'ancien ennemi.",
            ]),
        ],
        "related": ["/glossaire/morgoth/", "/histoires/sauron/", "/glossaire/silmarils/"],
        "sources": "Le Silmarillion (« Valaquenta », « Quenta Silmarillion ») ; Le Seigneur des Anneaux.",
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "Morgoth au premier plan, Sauron dans son ombre.")],
    },
    {
        "slug": "qui-est-tom-bombadil",
        "q": "Qui est Tom Bombadil ?",
        "title": "Qui est Tom Bombadil ? Le mystère de Tolkien",
        "desc": "Tom Bombadil, « le Plus Ancien », sur qui l'Anneau n'a aucun pouvoir. Ce que disent les livres, les hypothèses des lecteurs et ce qu'en pensait Tolkien.",
        "img": "/assets/img/lore/bombadil-foret-1600.webp", "img_alt": "Un homme jovial en veste bleue et bottes jaunes chante dans une vieille forêt",
        "answer": "Tom Bombadil est un être mystérieux qui vit dans la Vieille Forêt, près de la Comté, avec son épouse Baie d'Or. Il se dit « le Plus Ancien » : il était là avant les rivières et les arbres. L'Anneau Unique n'a aucun pouvoir sur lui. Tolkien a voulu qu'il reste une énigme, et n'a jamais dit précisément ce qu'il était.",
        "sections": [
            ("Ce que racontent les livres", [
                "Dans <i>La Communauté de l'Anneau</i>, Tom sauve deux fois les hobbits : d'abord du Vieil Homme-Saule qui les a happés, puis des Spectres des Galgals dans les Hauts des Galgals. Il passe l'Anneau à son doigt sans disparaître, et le fait disparaître lui-même en riant. Il chante sans cesse, et rien de ce qui se passe hors de son pays ne semble l'atteindre.", ("img", "bombadil-maison", "Une dame blonde près de bols de nénuphars, quatre hobbits à table et un homme jovial au coin du feu", "Les hobbits chez Tom Bombadil et Baie d'Or."), 
            ]),
            ("Pourquoi ne pas lui confier l'Anneau ?", [
                "La question est posée au Conseil d'Elrond. Gandalf répond qu'il l'accepterait si on le lui demandait, mais qu'il l'oublierait ou le jetterait : l'Anneau n'a aucune importance pour lui. Et quand Sauron aurait conquis tout le reste, Tom tomberait le dernier.",
            ]),
            ("Les hypothèses", [
                "Les lecteurs y ont vu un Vala, un Maia, l'esprit de la terre elle-même, ou même Ilúvatar. Tolkien a écarté cette dernière idée dans ses lettres et a expliqué que toute histoire a besoin d'une énigme, volontaire. Il est absent des films, ce qui explique qu'il soit si peu connu.",
            ]),
        ],
        "related": ["/glossaire/anneaux-de-pouvoir/", "/glossaire/gandalf/", "/glossaire/"],
        "sources": "Le Seigneur des Anneaux (« La Vieille Forêt », « Dans la maison de Tom Bombadil », « Le Conseil d'Elrond ») ; Lettres de J.R.R. Tolkien, lettre 144.",
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "Les chapitres 6 à 8 du livre I."),
                  ("Les Aventures de Tom Bombadil", "aventures+de+tom+bombadil+tolkien", "Les poèmes que Tolkien lui a consacrés.")],
    },
    {
        "slug": "les-balrogs-ont-ils-des-ailes",
        "q": "Les Balrogs ont-ils des ailes ?",
        "title": "Les Balrogs ont-ils des ailes ? La réponse des livres",
        "desc": "Le débat le plus célèbre des lecteurs de Tolkien. Ce que dit exactement le texte sur le Balrog de la Moria, et pourquoi la question n'est pas tranchée.",
        "img": "/assets/img/lore/balrog-pont-1600.webp", "img_alt": "Un magicien en gris, bâton levé, face à un démon de feu sur un pont étroit",
        "answer": "Personne ne peut le dire avec certitude. Dans <i>Le Seigneur des Anneaux</i>, Tolkien décrit l'ombre du Balrog de la Moria qui s'étend « comme deux vastes ailes ». On ne sait pas si c'est une image ou une description réelle. Un détail joue contre les ailes : le Balrog tombe dans l'abîme du pont de Khazad-dûm sans voler.",
        "sections": [
            ("Qu'est-ce qu'un Balrog ?", [
                "Les Balrogs sont des Maiar, des esprits de feu, passés au service de Morgoth dès l'origine. Armés de fouets de flammes, ils sont parmi ses guerriers les plus terribles. Fëanor meurt sous leurs coups, et Gothmog, leur seigneur, tue Fingon. <a href=\"/glossaire/balrogs/\">Lire la fiche des Balrogs</a>.", ("img", "balrog-maiar", "Un esprit de lumière dorée se transforme en démon de flammes", "Des Maiar de feu devenus Balrogs."), 
            ]),
            ("Les arguments du débat", [
                "Pour les ailes : le texte parle deux fois d'ailes, au moment où le Balrog avance sur le pont. Contre : la phrase compare l'ombre à des ailes, et les Balrogs tombent souvent, au <i>Silmarillion</i>, sans jamais s'envoler pour se sauver. Tolkien a laissé l'image volontairement ouverte.",
            ]),
            ("Le Balrog de la Moria", [
                "Réveillé par les Nains qui creusaient trop profond à la recherche du mithril, il chasse le peuple de Durin de la Moria. Gandalf l'affronte sur le pont de Khazad-dûm, tombe avec lui et le tue au sommet d'une montagne, au prix de sa vie. <a href=\"/glossaire/gandalf/\">Lire la fiche Gandalf</a>.", ("img", "balrog-sommet", "Un magicien et un démon de feu s'affrontent au sommet d'une montagne sous l'orage", "Le combat au sommet du Zirakzigil."), 
            ]),
        ],
        "related": ["/glossaire/gandalf/", "/glossaire/morgoth/", "/glossaire/feanor/"],
        "sources": "Le Seigneur des Anneaux (« Le pont de Khazad-dûm ») ; Le Silmarillion.",
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "Le pont de Khazad-dûm, livre II.")],
    },
    {
        "slug": "pourquoi-arwen-devient-mortelle",
        "q": "Pourquoi Arwen devient-elle mortelle ?",
        "title": "Pourquoi Arwen devient-elle mortelle ? (Tolkien)",
        "desc": "Fille d'Elrond, Arwen a le choix entre le destin des Elfes et celui des Hommes. Par amour pour Aragorn, elle choisit d'être mortelle, comme Lúthien.",
        "img": "/assets/img/lore/aragorn-arwen-1600.webp", "img_alt": "Un rôdeur et une elfe aux cheveux noirs se tiennent les mains sur une colline fleurie",
        "answer": "Parce qu'Arwen est une demi-elfe, comme son père Elrond : les enfants d'Elrond peuvent choisir entre le destin des Elfes et celui des Hommes. Par amour pour Aragorn, elle choisit d'être mortelle et de rester en Terre du Milieu au lieu de partir vers l'Ouest. Elle répète ainsi le choix de son ancêtre Lúthien.",
        "sections": [
            ("Le choix des Peredhil", [
                "Les descendants de Beren et Lúthien et de Tuor et Idril ont reçu des Valar un privilège unique : choisir à quel peuple ils appartiennent. Elrond a choisi les Elfes, son frère jumeau Elros les Hommes et il est devenu le premier roi de Númenor. Les enfants d'Elrond, Elladan, Elrohir et Arwen, ont le même choix. <a href=\"/genealogie/elrond-et-aragorn/\">Voir l'arbre de la lignée d'Elrond</a>.", ("img", "elrond", "Un seigneur elfe aux cheveux noirs sur une terrasse face à une vallée de cascades", "Elrond, le père d'Arwen, à Fondcombe."), 
            ]),
            ("Le prix", [
                "Elrond accepte l'union à une condition : Aragorn devra être roi du Gondor et de l'Arnor réunis. En choisissant les Hommes, Arwen se sépare de son père pour toujours, au-delà même de la fin du monde. Elle épouse Aragorn après la Guerre de l'Anneau.", ("img", "aragorn-roi", "Un homme agenouillé reçoit une couronne d'argent des mains d'un magicien blanc", "Le couronnement d'Aragorn, roi du Gondor et de l'Arnor."), 
                "Après la mort d'Aragorn, au Quatrième Âge, Arwen se retire en Lothlórien, désormais déserte, et y meurt sur la colline de Cerin Amroth, là où ils s'étaient promis l'un à l'autre.",
            ]),
            ("L'écho de Lúthien", [
                "Arwen est appelée l'Étoile du Soir de son peuple et on dit d'elle que la beauté de Lúthien est revenue au monde. Comme Lúthien pour Beren, elle renonce à l'immortalité. <a href=\"/histoires/beren-et-luthien/\">Lire la légende de Beren et Lúthien</a>.", ("img", "arwen", "Une elfe aux cheveux noirs sur une colline fleurie au crépuscule, l'étoile du soir dans le ciel", "Arwen, l'Étoile du Soir de son peuple."), ("img", "earendil-ciel", "Des voyageurs contemplent un navire lumineux dans le ciel nocturne", "L'étoile d'Eärendil, l'ancêtre d'Arwen."), 
            ]),
        ],
        "related": ["/histoires/beren-et-luthien/", "/genealogie/elrond-et-aragorn/", "/glossaire/numenor/"],
        "sources": "Le Seigneur des Anneaux, appendice A, « Fragment de l'histoire d'Aragorn et d'Arwen » ; Le Silmarillion.",
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "L'histoire d'Aragorn et d'Arwen est dans l'appendice A.")],
    },
    {
        "slug": "gandalf-est-il-un-dieu",
        "q": "Gandalf est-il un dieu ?",
        "title": "Gandalf est-il un dieu ? Ce qu'il est vraiment",
        "desc": "Non : Gandalf est un Maia, un esprit au service des Valar, envoyé sous forme humaine. Ce que cela signifie, et pourquoi il ne peut pas tout faire.",
        "img": "/assets/img/lore/gandalf-olorin-1600.webp", "img_alt": "Un jeune homme encapuchonné dans un jardin lumineux",
        "answer": "Non. Gandalf est un Maia, un esprit créé par Ilúvatar avant le monde, de rang inférieur aux Valar. Il a été envoyé en Terre du Milieu sous l'apparence d'un vieil homme, avec l'interdiction de dominer les peuples par la force. Le seul dieu de l'univers de Tolkien est Eru Ilúvatar.",
        "sections": [
            ("La hiérarchie des êtres", [
                "Au sommet, Eru Ilúvatar, le créateur. Puis les Ainur, les esprits qu'il a créés : les plus puissants sont les Valar, que les Hommes appellent parfois des dieux, et les autres sont les Maiar. Gandalf, Saroumane, Sauron, Melian et les Balrogs sont des Maiar. <a href=\"/questions/qui-sont-les-valar/\">Qui sont les Valar ?</a>", ("img", "ainur-iluvatar", "Une lumière dorée éclatante entourée de figures lumineuses", "Ilúvatar et les Ainur, avant le monde."), 
            ]),
            ("Un pouvoir volontairement limité", [
                "Les Istari, les cinq magiciens, ont été envoyés « voilés » dans des corps humains, qui ont faim, froid et vieillissent. Leur mission est de conseiller et d'encourager ceux qui résistent à Sauron, pas de le combattre à leur place. C'est pourquoi Gandalf use si peu de magie spectaculaire. <a href=\"/glossaire/gandalf/\">Lire la fiche Gandalf</a>.",
            ]),
            ("Mort et retour", [
                "Après sa mort face au Balrog, Gandalf est renvoyé par une puissance supérieure, avec plus d'autorité : il devient Gandalf le Blanc. Ce retour vient d'au-delà des Valar eux-mêmes, ce qui montre qu'il reste un serviteur, pas un dieu.", ("img", "balrog-sommet", "Un magicien et un démon de feu au sommet d'une montagne sous l'orage", "Gandalf meurt en abattant le Balrog."), 
            ]),
        ],
        "related": ["/glossaire/gandalf/", "/glossaire/saroumane/", "/questions/qui-sont-les-valar/"],
        "sources": "Le Silmarillion, « Valaquenta » ; Contes et légendes inachevés, « Les Istari » ; Le Seigneur des Anneaux.",
        "books": [("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "Le texte « Les Istari » explique leur nature.")],
    },
    {
        "slug": "qui-sont-les-valar",
        "q": "Qui sont les Valar ?",
        "title": "Qui sont les Valar ? Les « dieux » de Tolkien",
        "desc": "Les Valar sont les quatorze puissances qui gouvernent le monde de Tolkien : Manwë, Varda, Ulmo, Aulë, Yavanna, Mandos… Qui ils sont et ce qu'ils font.",
        "img": "/assets/img/lore/ainur-manwe-1600.webp", "img_alt": "Manwë, seigneur en manteau bleu assis sur une montagne, un aigle à ses côtés",
        "answer": "Les Valar sont les plus puissants des Ainur, les esprits créés par Ilúvatar. Ils sont descendus dans le monde pour le façonner et le gouverner. Ils sont quatorze, sept seigneurs et sept reines, et vivent à Valinor, à l'extrême ouest. Melkor était l'un d'eux avant de devenir Morgoth.",
        "sections": [
            ("Les principaux Valar", [
                "<a href=\"/glossaire/valar/\">Voir la fiche détaillée des quatorze Valar</a>. Manwë, roi des Valar, seigneur des vents et du ciel, et Varda, son épouse, qui a allumé les étoiles. Ulmo, seigneur des eaux. Aulë, le forgeron, maître de la matière, créateur des Nains. Yavanna, qui a fait pousser les plantes et les Deux Arbres. Mandos, gardien des morts et juge. Oromë, le chasseur, qui a découvert les Elfes. Nienna, qui pleure les malheurs du monde et a enseigné la pitié à Gandalf.", ("img", "ainur-varda", "Une dame vêtue de lumière allume les étoiles", "Varda allume les étoiles."), ("img", "ainur-ulmo", "Un seigneur immense surgit des vagues", "Ulmo, seigneur des eaux."), ("img", "ainur-aule", "Un forgeron barbu façonne de petites silhouettes de pierre", "Aulë crée les Nains."), 
            ]),
            ("Leur rôle dans les histoires", [
                "Ils combattent Melkor à l'aube du monde, accueillent les Elfes à Valinor, puis se retirent. Ils ne reviennent en guerre qu'une fois, pour la Guerre de la Colère contre Morgoth. Au Troisième Âge, ils agissent de loin, en envoyant les Istari. <a href=\"/glossaire/musique-des-ainur/\">Lire la Musique des Ainur</a>.",
            ]),
            ("Des dieux ?", [
                "Les Hommes les appellent parfois ainsi, mais Tolkien les présente comme des puissances créées, au service du seul vrai dieu, Eru Ilúvatar. Ils sont l'équivalent, dans sa mythologie, des anges plutôt que des dieux grecs. <a href=\"/questions/gandalf-est-il-un-dieu/\">Gandalf est-il un dieu ?</a>",
            ]),
        ],
        "related": ["/glossaire/valar/", "/glossaire/maiar/", "/questions/gandalf-est-il-un-dieu/"],
        "sources": "Le Silmarillion, « Ainulindalë » et « Valaquenta ».",
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "La « Valaquenta » décrit chaque Vala.")],
    },
    {
        "slug": "pourquoi-les-elfes-partent-vers-l-ouest",
        "q": "Pourquoi les Elfes partent-ils vers l'Ouest ?",
        "title": "Pourquoi les Elfes quittent-ils la Terre du Milieu ?",
        "desc": "À la fin du Seigneur des Anneaux, les Elfes partent des Havres Gris vers Valinor. Le déclin de leur temps, l'appel de la mer et la fin des Trois Anneaux.",
        "img": "/assets/img/lore/earendil-rivage-1600.webp", "img_alt": "Un elfe vêtu de blanc sur une plage lumineuse de Valinor, un navire derrière lui",
        "answer": "Parce que leur temps en Terre du Milieu s'achève. Avec la destruction de l'Anneau Unique, les Trois Anneaux des Elfes perdent leur pouvoir, et ce qu'ils protégeaient, comme la Lothlórien, s'efface. Le Quatrième Âge est celui des Hommes. Les Elfes rejoignent Valinor, les Terres Immortelles, où ils sont chez eux.",
        "sections": [
            ("Un peuple qui s'efface", [
                "Les Elfes sont immortels, liés au monde tant qu'il dure. Mais en Terre du Milieu, ils déclinent depuis des milliers d'années, à mesure que les Hommes se multiplient. Ils ressentent une lassitude, et une nostalgie de la lumière de Valinor.",
            ]),
            ("La fin des Trois Anneaux", [
                "Nenya, Vilya et Narya permettaient à Galadriel, Elrond et Gandalf de préserver leurs royaumes du passage du temps. Liés à l'Unique, ils perdent leur pouvoir quand il est détruit. Galadriel le savait en refusant l'Anneau. <a href=\"/glossaire/anneaux-de-pouvoir/\">Lire la fiche des Anneaux de Pouvoir</a>.",
            ]),
            ("L'appel de la mer", [
                "Chez Tolkien, les Elfes qui entendent le cri des mouettes ne trouvent plus de repos : c'est le désir de la mer et de l'Ouest. Legolas le ressent à Pelargir. Les navires partent des Havres Gris, où Círdan le charpentier les construit. En 3021, Galadriel, Elrond, Gandalf, Bilbon et Frodon embarquent ensemble. <a href=\"/histoires/galadriel/\">Lire l'histoire de Galadriel</a>.", ("img", "gandalf-havres", "Trois hobbits sur un quai regardent des voyageurs embarquer sur un navire blanc", "Le départ des Havres Gris."), 
            ]),
        ],
        "related": ["/histoires/galadriel/", "/glossaire/anneaux-de-pouvoir/", "/chronologie-des-ages/"],
        "sources": "Le Seigneur des Anneaux (« Les Havres Gris », appendices A et B) ; Le Silmarillion.",
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "Le départ des Havres Gris, dernier chapitre.")],
    },
    {
        "slug": "qui-est-glorfindel",
        "q": "Qui est Glorfindel ?",
        "title": "Qui est Glorfindel ? L'Elfe revenu de la mort",
        "desc": "Glorfindel meurt à la chute de Gondolin en tuant un Balrog, puis réapparaît à Fondcombe des milliers d'années plus tard. L'explication de Tolkien.",
        "img": "/assets/img/lore/balrog-glorfindel-1600.webp", "img_alt": "Un elfe aux cheveux d'or combat un démon de feu au bord d'un précipice",
        "answer": "Glorfindel est un seigneur elfe de Gondolin, mort au Premier Âge en tuant un Balrog pour couvrir la fuite des survivants. Le Glorfindel de Fondcombe, dans <i>Le Seigneur des Anneaux</i>, est le même : selon Tolkien, il a été réincarné à Valinor puis renvoyé en Terre du Milieu, plus puissant encore.",
        "sections": [
            ("Le héros de Gondolin", [
                "Lors de la chute de Gondolin, Glorfindel, seigneur de la maison de la Fleur d'Or, protège la fuite d'Idril, de Tuor et du petit Eärendil. Dans un col de montagne, il affronte un Balrog ; ils tombent tous deux dans l'abîme. L'aigle Thorondor ramène son corps, et on lui élève un tombeau. <a href=\"/glossaire/gondolin/\">Lire l'histoire de Gondolin</a>.",
            ]),
            ("Le Glorfindel de Fondcombe", [
                "Au Troisième Âge, Glorfindel combat le Roi-Sorcier à Fornost et prédit qu'il ne tombera pas de la main d'un homme. En 3018, il porte secours à Frodon blessé et l'emmène au Gué de Bruinen, où les Nazgûl ne peuvent rien contre lui. <a href=\"/glossaire/nazgul/\">Lire la fiche Nazgûl</a>.", ("img", "nazgul-fornost", "Un seigneur elfe sur un cheval blanc charge un cavalier noir", "Glorfindel à la bataille de Fornost."), 
            ]),
            ("Une erreur devenue réincarnation", [
                "Tolkien avait d'abord réutilisé le nom sans y penser. Dans ses derniers écrits, il a décidé que c'était le même Elfe : après sa mort, son esprit a séjourné à Mandos, puis il a été renvoyé en Terre du Milieu, au Second Âge selon l'hypothèse que Tolkien privilégiait. C'est le seul Elfe dont Tolkien raconte clairement le retour.",
            ]),
        ],
        "related": ["/glossaire/nazgul/", "/questions/les-balrogs-ont-ils-des-ailes/", "/genealogie/elrond-et-aragorn/"],
        "sources": "Le Silmarillion, « De Tuor et de la chute de Gondolin » ; Le Seigneur des Anneaux (« Le Gué ») ; The Peoples of Middle-earth, « Glorfindel ».",
        "books": [("La Chute de Gondolin", "la+chute+de+gondolin+tolkien", "La version complète de la mort de Glorfindel.")],
    },
    {
        "slug": "pourquoi-frodon-n-a-pas-jete-l-anneau",
        "q": "Pourquoi Frodon n'a-t-il pas jeté l'Anneau ?",
        "title": "Pourquoi Frodon n'a-t-il pas jeté l'Anneau ?",
        "desc": "Au bord de la Crevasse du Destin, Frodon refuse de détruire l'Anneau. Pour Tolkien, aucun être n'aurait pu le faire : ce n'est pas un échec de Frodon.",
        "img": "/assets/img/gollum/montagne-du-destin-1600.webp", "img_alt": "Gollum, de dos, brandit l'Anneau devant la crevasse de feu",
        "answer": "Parce qu'au cœur de la Montagne du Destin, là où l'Anneau a été forgé, son pouvoir était devenu trop grand pour quiconque. Tolkien l'a expliqué dans ses lettres : aucun être, pas même Gandalf, n'aurait pu le jeter à cet endroit. L'Anneau est détruit grâce à la pitié qu'ont eue Bilbon puis Frodon pour Gollum.",
        "sections": [
            ("La scène", [
                "Le 25 mars 3019, Frodon atteint la Crevasse du Destin après des semaines de marche. Au bord du feu, il déclare qu'il ne fera pas ce pour quoi il est venu, passe l'Anneau à son doigt et le réclame pour lui. Gollum surgit, lui arrache le doigt et tombe avec l'Anneau. <a href=\"/histoires/gollum/\">Lire toute l'histoire de Gollum</a>.",
            ]),
            ("Un échec de Frodon ?", [
                "Non, selon Tolkien. Frodon a porté l'Anneau aussi loin qu'il était possible, ce qu'aucun autre n'aurait fait. Au dernier moment, la tâche dépassait toute force. Tolkien parle d'une forme de grâce : le salut vient de ce que Frodon et Bilbon ont épargné Gollum quand ils auraient pu le tuer.",
            ]),
            ("La leçon de Gandalf", [
                "Dès le début, Gandalf avait dit à Frodon que Gollum avait encore un rôle à jouer, en bien ou en mal, et qu'il ne fallait pas être trop pressé de juger qui mérite la mort. C'est la clé du livre : la pitié de Bilbon décide du sort du monde.", ("img_g", "enigmes", "Un hobbit tient une petite épée lumineuse face à deux yeux qui brillent dans le noir", "Bilbon épargne Gollum sous la montagne."), 
            ]),
        ],
        "related": ["/histoires/gollum/", "/glossaire/anneaux-de-pouvoir/", "/histoires/sauron/"],
        "sources": "Le Seigneur des Anneaux (« L'Ombre du passé », « La Montagne du Destin ») ; Lettres de J.R.R. Tolkien, lettres 191 et 246.",
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "« La Montagne du Destin », livre VI.")],
    },
]

# Arbres généalogiques. Nœuds : id -> (libellé, précision, x, y, lien ou None). Liens : (a, b, type) avec type "parent" ou "union".
TREES = [
    {
        "slug": "maison-de-finwe",
        "title": "La maison de Finwë : l'arbre généalogique des Noldor",
        "title_tag": "Arbre généalogique de la maison de Finwë (Noldor)",
        "h1": "La maison de Finwë", "h1_sub": "l'arbre généalogique des princes Noldor",
        "desc": "L'arbre généalogique des Noldor : Finwë, ses fils Fëanor, Fingolfin et Finarfin, et leurs descendants, de Galadriel à Eärendil.",
        "answer": "Finwë, premier roi des Noldor, a eu trois fils : Fëanor, de sa première épouse Míriel, puis Fingolfin et Finarfin, de sa seconde épouse Indis. De Fëanor descendent ses sept fils ; de Fingolfin, Fingon, Turgon et la lignée d'Eärendil ; de Finarfin, Finrod et Galadriel.",
        "w": 1300, "h": 560,
        "nodes": {
            "miriel": ("Míriel", "1re épouse", 330, 40, None),
            "finwe": ("Finwë", "roi des Noldor", 600, 40, "/personnages/finwe/"),
            "indis": ("Indis", "2e épouse", 870, 40, None),
            "feanor": ("Fëanor", "créateur des Silmarils", 105, 160, "/glossaire/feanor/"),
            "fingolfin": ("Fingolfin", "Haut-Roi, tué par Morgoth", 480, 160, "/personnages/fingolfin/"),
            "finarfin": ("Finarfin", "resté à Valinor", 1020, 160, "/personnages/finarfin/"),
            "fils": ("Ses sept fils", "Maedhros, Maglor, Celegorm, Caranthir, Curufin, Amrod, Amras", 105, 290, "/glossaire/silmarils/"),
            "celebrimbor": ("Celebrimbor", "petit-fils, forgeur des Trois", 105, 410, "/personnages/celebrimbor/"),
            "fingon": ("Fingon", "Haut-Roi", 305, 290, "/personnages/fingon/"),
            "turgon": ("Turgon", "roi de Gondolin", 480, 290, "/personnages/turgon/"),
            "aredhel": ("Aredhel", "mère de Maeglin", 660, 290, "/glossaire/gondolin/"),
            "idril": ("Idril", "épouse de Tuor", 480, 410, "/personnages/idril/"),
            "earendil": ("Eärendil", "porteur du Silmaril", 480, 520, "/glossaire/earendil/"),
            "finrod": ("Finrod", "roi de Nargothrond", 840, 290, "/personnages/finrod/"),
            "angaeg": ("Angrod et Aegnor", "morts en 455", 1200, 290, None),
            "galadriel": ("Galadriel", "Dame de la Lórien", 1020, 290, "/histoires/galadriel/"),
            "celebrian": ("Celebrían", "épouse d'Elrond", 1020, 410, "/personnages/elrond/"),
        },
        "links": [("miriel", "finwe", "union"), ("finwe", "indis", "union"),
                  ("finwe", "feanor", "parent"), ("finwe", "fingolfin", "parent"), ("finwe", "finarfin", "parent"),
                  ("feanor", "fils", "parent"), ("fils", "celebrimbor", "parent"),
                  ("fingolfin", "fingon", "parent"), ("fingolfin", "turgon", "parent"), ("fingolfin", "aredhel", "parent"),
                  ("turgon", "idril", "parent"), ("idril", "earendil", "parent"),
                  ("finarfin", "finrod", "parent"), ("finarfin", "angaeg", "parent"), ("finarfin", "galadriel", "parent"),
                  ("galadriel", "celebrian", "parent")],
        "notes": [
            "Fëanor est le demi-frère de Fingolfin et de Finarfin : leur rivalité, attisée par Melkor, mène à la révolte des Noldor. <a href=\"/glossaire/feanor/\">Lire la fiche Fëanor</a>.",
            "Celebrimbor, le forgeron des Trois Anneaux, est le fils de Curufin, cinquième fils de Fëanor.",
            "Galadriel est la nièce de Fëanor et la sœur de Finrod, qui meurt pour sauver Beren. Sa fille Celebrían épouse Elrond : Arwen est donc sa petite-fille.",
            "Eärendil, petit-fils de Turgon par sa mère Idril, est le père d'Elrond et d'Elros : la lignée de Finwë rejoint celle des rois des Hommes. Suite dans <a href=\"/genealogie/elrond-et-aragorn/\">l'arbre d'Elrond à Aragorn</a>.",
        ],
        "sources": "Le Silmarillion, chapitre 5 et tableaux généalogiques ; Contes et légendes inachevés.",
        "og": "feanor-forge", "imgs": [("feanor-forge", "Fëanor, fils aîné de Finwë"), ("fingolfin", "Fingolfin face à Morgoth"), ("gondolin-idril-earendil", "Idril, petite-fille de Fingolfin, et le petit Eärendil")],
    },
    {
        "slug": "elrond-et-aragorn",
        "title": "D'Elrond à Aragorn : l'arbre généalogique des Semi-Elfes",
        "title_tag": "Arbre généalogique : d'Elrond à Aragorn et Arwen",
        "h1": "D'Elrond à Aragorn", "h1_sub": "l'arbre généalogique des Semi-Elfes",
        "desc": "Comment Aragorn et Arwen sont-ils liés ? L'arbre de Beren et Lúthien à Elrond et Elros, puis des rois de Númenor jusqu'à Aragorn et Eldarion.",
        "answer": "Elrond et Aragorn descendent tous deux d'Eärendil et Elwing, et donc de Beren et Lúthien. Elrond choisit d'être Elfe ; son frère jumeau Elros choisit d'être Homme et devient le premier roi de Númenor. Aragorn descend d'Elros par les rois de Númenor, Élendil et Isildur. En épousant Arwen, il réunit les deux branches.",
        "w": 1000, "h": 640,
        "nodes": {
            "beren": ("Beren", "Homme", 120, 40, "/histoires/beren-et-luthien/"),
            "luthien": ("Lúthien", "fille de Thingol et Melian", 320, 40, "/histoires/beren-et-luthien/"),
            "tuor": ("Tuor", "Homme", 680, 40, "/personnages/tuor/"),
            "idril": ("Idril", "fille de Turgon", 880, 40, "/personnages/idril/"),
            "dior": ("Dior", "héritier de Thingol", 220, 150, "/personnages/dior/"),
            "elwing": ("Elwing", "garde le Silmaril", 320, 250, "/personnages/elwing/"),
            "earendil": ("Eärendil", "le Marin", 680, 250, "/glossaire/earendil/"),
            "elros": ("Elros", "1er roi de Númenor", 300, 370, "/personnages/elros/"),
            "elrond": ("Elrond", "choisit les Elfes", 700, 370, "/personnages/elrond/"),
            "celebrian": ("Celebrían", "fille de Galadriel", 900, 370, "/histoires/galadriel/"),
            "rois": ("Rois de Númenor", "jusqu'à Élendil", 300, 470, "/glossaire/numenor/"),
            "elendil": ("Élendil et Isildur", "rois de l'Arnor et du Gondor", 300, 560, "/glossaire/derniere-alliance/"),
            "jumeaux": ("Elladan et Elrohir", "fils d'Elrond", 640, 470, "/personnages/elrond/"),
            "arwen": ("Arwen", "choisit les Hommes", 820, 470, "/questions/pourquoi-arwen-devient-mortelle/"),
            "aragorn": ("Aragorn", "roi du Gondor et de l'Arnor", 560, 590, "/personnages/aragorn/"),
            "eldarion": ("Eldarion", "leur fils", 820, 590, "/personnages/aragorn/"),
        },
        "links": [("beren", "luthien", "union"), ("tuor", "idril", "union"),
                  ("luthien", "dior", "parent"), ("dior", "elwing", "parent"), ("idril", "earendil", "parent"),
                  ("elwing", "earendil", "union"),
                  ("earendil", "elros", "parent"), ("earendil", "elrond", "parent"),
                  ("elrond", "celebrian", "union"),
                  ("elros", "rois", "parent"), ("rois", "elendil", "parent"),
                  ("elrond", "jumeaux", "parent"), ("elrond", "arwen", "parent"),
                  ("elendil", "aragorn", "lignee"), ("aragorn", "arwen", "union"), ("arwen", "eldarion", "parent")],
        "notes": [
            "Les flèches pointillées résument des dizaines de générations : les rois de Númenor, puis, après Isildur, les rois de l'Arnor et les chefs des Dúnedain du Nord jusqu'à Aragorn.",
            "Elrond et Elros sont des Peredhil, des Semi-Elfes, à qui les Valar ont donné le choix de leur destin. <a href=\"/questions/pourquoi-arwen-devient-mortelle/\">Pourquoi Arwen devient-elle mortelle ?</a>",
            "Arwen et Aragorn sont donc parents très éloignés : Aragorn descend du frère jumeau de son beau-père.",
            "Par sa mère Celebrían, Arwen est la petite-fille de Galadriel. Par Lúthien, toute cette lignée descend aussi de la Maia Melian. <a href=\"/genealogie/maison-de-finwe/\">Voir l'arbre de la maison de Finwë</a>.",
        ],
        "sources": "Le Silmarillion ; Le Seigneur des Anneaux, appendice A ; Contes et légendes inachevés.",
        "og": "aragorn-arwen", "imgs": [("elrond", "Elrond, fils d'Eärendil"), ("arwen", "Arwen, fille d'Elrond"), ("aragorn-rodeur", "Aragorn, héritier d'Isildur"), ("aragorn-roi", "Le couronnement d'Aragorn")],
    },
]

QUESTIONS += [
    {
        "slug": "le-silmarillion-resume-chapitre-par-chapitre", "base": "/guides/",
        "q": "Le Silmarillion résumé chapitre par chapitre",
        "title": "Le Silmarillion : résumé chapitre par chapitre",
        "desc": "Le Silmarillion résumé chapitre par chapitre : la Musique des Ainur, les Valar, Fëanor et les Silmarils, Beren et Lúthien, Húrin, Gondolin et Númenor.",
        "img": "/assets/img/lore/feanor-silmarils-1600.webp", "img_alt": "Fëanor tient un Silmaril, les deux autres brillent sur son enclume",
        "answer": "Le Silmarillion raconte l'histoire du monde de Tolkien avant le Seigneur des Anneaux, de sa création jusqu'à la fin du Second Âge. Il compte cinq parties : l'Ainulindalë (la création par la musique), le Valaquenta (les Valar et les Maiar), le Quenta Silmarillion (24 chapitres sur la guerre des Elfes contre Morgoth pour reprendre les Silmarils), l'Akallabêth (la chute de Númenor) et « Les Anneaux de Pouvoir et le Troisième Âge ».",
        "sections": [
            ("Avant de commencer : comment lire le Silmarillion", [
                "Le livre a été publié en 1977, quatre ans après la mort de Tolkien, par son fils Christopher, à partir de textes écrits pendant près de soixante ans. Ce n'est pas un roman mais une chronique : beaucoup de noms, peu de dialogues. La bonne méthode est de lire d'abord les grands récits (Beren et Lúthien, Túrin, Gondolin), puis le livre en entier. Gardez à portée <a href=\"/glossaire/\">le glossaire</a>, <a href=\"/chronologie-des-ages/\">la chronologie</a> et <a href=\"/genealogie/maison-de-finwe/\">l'arbre de la maison de Finwë</a>.",
            ]),
            ("Ainulindalë : la Musique des Ainur", [
                "Eru Ilúvatar, le Dieu unique, crée les Ainur, des esprits, et leur propose un grand thème musical. Melkor, le plus puissant d'entre eux, y introduit sa propre discorde. Ilúvatar montre aux Ainur la vision du monde né de leur musique, puis lui donne l'existence : c'est Eä, le Monde qui est. Certains Ainur choisissent d'y descendre pour le façonner. <a href=\"/glossaire/musique-des-ainur/\">Lire la fiche de la Musique des Ainur</a>.",
                ("img", "ainur-chant", "Des esprits de lumière chantent dans le vide autour d'une clarté", "La Musique des Ainur."),
            ]),
            ("Valaquenta : les Valar et les Maiar", [
                "Cette courte partie présente les Ainur venus dans le monde. Les plus puissants sont les Valar : Manwë, roi d'Arda, Varda, qui allume les étoiles, Ulmo, seigneur des eaux, Aulë le forgeron, Yavanna, Mandos, Nienna, Oromë et les autres. Les Maiar sont des esprits moins puissants qui les servent : Eönwë, Ossë, Melian, Olórin (le futur Gandalf), mais aussi Sauron et les Balrogs, passés à Melkor. <a href=\"/glossaire/valar/\">Les Valar</a> et <a href=\"/glossaire/maiar/\">les Maiar</a>.",
            ]),
            ("Quenta Silmarillion, chapitres 1 à 6 : de la création aux Elfes", [
                "<strong>Chapitre 1, le commencement des jours.</strong> Les Valar façonnent la Terre, que Melkor ne cesse d'abîmer. Ils créent deux grandes Lampes ; Melkor les renverse. Les Valar se retirent alors à l'ouest, en Valinor, où Yavanna fait naître les Deux Arbres, Telperion d'argent et Laurelin d'or.",
                "<strong>Chapitre 2, Aulë et Yavanna.</strong> Impatient, Aulë fabrique en secret les sept pères des Nains. Ilúvatar leur accorde la vie, mais ils devront dormir jusqu'à l'éveil des Elfes. Yavanna obtient que les forêts aient leurs gardiens : les Ents.",
                "<strong>Chapitre 3, l'éveil des Elfes et la captivité de Melkor.</strong> Les Elfes s'éveillent sous les étoiles, au bord du lac de Cuiviénen. Pour les protéger, les Valar font la guerre à Melkor, le capturent et l'enchaînent trois âges à Mandos. Ils invitent les Elfes à venir en Valinor : c'est la Grande Marche.",
                "<strong>Chapitre 4, Thingol et Melian.</strong> Elwë, l'un des chefs des Elfes, rencontre dans une forêt Melian, une Maia. Il reste avec elle et ne rejoint jamais Valinor. Il devient Thingol, roi des Elfes gris de Doriath. Leur fille sera Lúthien.",
                "<strong>Chapitre 5, Eldamar et les princes des Elfes.</strong> Trois peuples arrivent en Valinor : les Vanyar, les Noldor de Finwë et les Teleri, qui bâtissent la cité portuaire d'Alqualondë. Finwë a trois fils : Fëanor, Fingolfin et Finarfin.",
                "<strong>Chapitre 6, Fëanor et la libération de Melkor.</strong> Fëanor est le plus doué des Noldor. Melkor, libéré après sa peine, feint le repentir et sème la discorde entre les fils de Finwë. <a href=\"/glossaire/feanor/\">Lire la fiche de Fëanor</a>.",
                ("img", "morgoth-arbres", "Une ombre géante s'abat sur deux arbres de lumière", "Morgoth et les Deux Arbres."),
            ]),
            ("Chapitres 7 à 12 : les Silmarils et la fuite des Noldor", [
                "<strong>Chapitre 7, les Silmarils et la révolte des Noldor.</strong> Fëanor forge les trois Silmarils, des joyaux qui renferment la lumière des Deux Arbres. Melkor attise sa jalousie ; Fëanor menace son demi-frère Fingolfin et est banni. <a href=\"/glossaire/silmarils/\">Lire la fiche des Silmarils</a>.",
                "<strong>Chapitre 8, l'obscurcissement de Valinor.</strong> Avec l'araignée Ungoliant, Melkor détruit les Deux Arbres. Le monde tombe dans le noir.",
                "<strong>Chapitre 9, la fuite des Noldor.</strong> Melkor tue Finwë et vole les Silmarils. Fëanor le nomme Morgoth, « le Noir Ennemi de la Terre », et prête avec ses sept fils un serment terrible : reprendre les Silmarils à quiconque les détiendra. Pour avoir des navires, les Noldor massacrent les Teleri à Alqualondë. Mandos les maudit. Fëanor brûle ensuite les navires à Losgar et abandonne Fingolfin, qui traverse les glaces du nord. <a href=\"/glossaire/morgoth/\">Lire la fiche de Morgoth</a>.",
                "<strong>Chapitre 10, les Sindar.</strong> Pendant ce temps, en Terre du Milieu, Thingol règne à Doriath. Melian entoure le royaume d'une protection magique, l'Anneau de Melian.",
                "<strong>Chapitre 11, le Soleil et la Lune.</strong> Des derniers fruits des Arbres, les Valar font la Lune et le Soleil. Puis ils cachent Valinor derrière des montagnes et des mers enchantées.",
                "<strong>Chapitre 12, les Hommes.</strong> Au premier lever du Soleil, les Hommes s'éveillent à l'est. Ils sont mortels : leur destin, au-delà de la mort, n'appartient qu'à Ilúvatar.",
                ("img", "losgar", "Des navires brûlent sur un rivage glacé dans la nuit", "Fëanor brûle les navires à Losgar."),
            ]),
            ("Chapitres 13 à 18 : les royaumes du Beleriand", [
                "<strong>Chapitre 13, le retour des Noldor.</strong> Fëanor écrase une armée d'Orques mais meurt, attaqué par des Balrogs. Son fils Maedhros est capturé, puis sauvé par Fingon. Fingolfin arrive à son tour, au premier lever de la Lune.",
                "<strong>Chapitres 14 et 15, le Beleriand et ses royaumes.</strong> Les Noldor fondent leurs royaumes : Fingolfin au nord, Finrod à Nargothrond, Turgon dans la cité cachée de Gondolin, les fils de Fëanor à l'est. Ils assiègent Angband pendant quatre siècles. <a href=\"/genealogie/maison-de-finwe/\">Voir l'arbre de la maison de Finwë</a>.",
                "<strong>Chapitre 16, Maeglin.</strong> Aredhel, sœur de Turgon, est piégée par l'Elfe noir Eöl. Leur fils Maeglin rejoint Gondolin, où il désire en secret sa cousine Idril.",
                "<strong>Chapitre 17, l'arrivée des Hommes.</strong> Finrod rencontre les premiers Hommes qui passent les montagnes. Trois maisons deviennent les alliées des Elfes : celles de Bëor, de Haleth et de Hador.",
                "<strong>Chapitre 18, la ruine du Beleriand et la mort de Fingolfin.</strong> Morgoth brise le siège par la Bataille de la Flamme soudaine. Fingolfin, désespéré, défie Morgoth seul en duel et lui inflige sept blessures avant de mourir. <a href=\"/personnages/fingolfin/\">Lire la fiche de Fingolfin</a>.",
                ("img", "morgoth-bragollach", "Des rivières de feu dévalent sur une plaine sous un ciel noir", "La Bataille de la Flamme soudaine."),
            ]),
            ("Chapitres 19 à 24 : les grands récits", [
                "<strong>Chapitre 19, Beren et Lúthien.</strong> Beren, un Homme, aime Lúthien, la fille de Thingol. Pour l'épouser, il doit rapporter un Silmaril de la couronne de Morgoth. Avec Finrod puis avec Lúthien et le chien Huan, il y parvient. <a href=\"/histoires/beren-et-luthien/\">Lire toute l'histoire de Beren et Lúthien</a>.",
                "<strong>Chapitre 20, la Bataille des Larmes innombrables.</strong> Maedhros rassemble Elfes et Hommes contre Morgoth. Trahis par des Hommes de l'Est, ils sont écrasés. Fingon meurt ; Húrin couvre la retraite de Turgon et est capturé.",
                "<strong>Chapitre 21, Túrin Turambar.</strong> Morgoth maudit Húrin et toute sa famille. Son fils Túrin fuit de malheur en malheur jusqu'au dragon Glaurung. <a href=\"/histoires/les-enfants-de-hurin/\">Lire toute l'histoire des Enfants de Húrin</a>.",
                "<strong>Chapitre 22, la ruine de Doriath.</strong> Thingol fait sertir le Silmaril par des Nains, qui le tuent pour le joyau. Doriath tombe ; Dior, fils de Beren et Lúthien, meurt sous les coups des fils de Fëanor. Sa fille Elwing s'enfuit avec le Silmaril. <a href=\"/personnages/dior/\">Lire la fiche de Dior</a>.",
                "<strong>Chapitre 23, Tuor et la chute de Gondolin.</strong> Guidé par Ulmo, Tuor rejoint Gondolin et épouse Idril. Maeglin trahit la cité ; Gondolin tombe, et Tuor et Idril fuient avec leur fils Eärendil. <a href=\"/glossaire/gondolin/\">Lire la fiche de Gondolin</a>.",
                "<strong>Chapitre 24, le voyage d'Eärendil et la Guerre de la Colère.</strong> Eärendil épouse Elwing. Grâce au Silmaril, il atteint Valinor et implore l'aide des Valar. Leur armée détruit Angband ; Morgoth est jeté hors du monde. Les deux derniers Silmarils finissent l'un dans la terre, l'autre dans la mer, et Eärendil navigue dans le ciel avec le troisième. <a href=\"/glossaire/earendil/\">Lire la fiche d'Eärendil</a>.",
                ("img", "earendil-ciel", "Un navire lumineux vogue parmi les étoiles", "Eärendil et le Silmaril dans le ciel."),
            ]),
            ("Akallabêth : la chute de Númenor", [
                "Pour récompenser les Hommes fidèles, les Valar leur donnent une île au milieu de la mer : Númenor, dont le premier roi est Elros, frère d'Elrond. Les Númenóréens deviennent le peuple le plus puissant du monde, mais ils finissent par craindre la mort et envier l'immortalité des Elfes. Sauron, captif, corrompt le roi Ar-Pharazôn, qui attaque Valinor. Ilúvatar engloutit l'île ; seuls les Fidèles d'Elendil s'échappent vers la Terre du Milieu. <a href=\"/glossaire/numenor/\">Lire l'histoire de Númenor</a>.",
                ("img", "numenor-meneltarma", "Une montagne sacrée domine une île verdoyante entourée de mer", "Le Meneltarma, au cœur de Númenor."),
            ]),
            ("Les Anneaux de Pouvoir et le Troisième Âge", [
                "La dernière partie fait le lien avec le Seigneur des Anneaux. Sauron trompe les forgerons d'Eregion, forge l'Anneau Unique, puis est vaincu par la Dernière Alliance des Elfes et des Hommes. Isildur garde l'Anneau et le perd. Au Troisième Âge viennent les magiciens, l'ombre de Dol Guldur, puis la Guerre de l'Anneau, racontée en quelques pages. <a href=\"/glossaire/anneaux-de-pouvoir/\">Les Anneaux de Pouvoir</a> et <a href=\"/histoires/sauron/\">toute l'histoire de Sauron</a>.",
            ]),
        ],
        "related": ["/histoires/beren-et-luthien/", "/histoires/les-enfants-de-hurin/", "/glossaire/silmarils/", "/chronologie-des-ages/"],
        "sources": "Le Silmarillion, édité par Christopher Tolkien (1977), traduction française chez Christian Bourgois.",
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "Le livre complet, dans l'édition illustrée ou de poche."),
                  ("Les Enfants de Húrin", "les+enfants+de+hurin+tolkien", "Le chapitre 21 en version longue, en roman."),
                  ("Beren et Lúthien", "beren+et+luthien+tolkien", "Toutes les versions du chapitre 19.")],
    },
    {
        "slug": "anneaux-de-pouvoir-saison-3-ce-que-disent-les-livres", "base": "/guides/",
        "q": "Les Anneaux de Pouvoir saison 3 : ce que racontent vraiment les livres",
        "title": "Anneaux de Pouvoir saison 3 : ce que disent les livres",
        "desc": "La saison 3 des Anneaux de Pouvoir face aux livres de Tolkien : la guerre des Elfes et de Sauron, l'Anneau Unique, Celebrimbor, les Neuf, les Sept et Númenor.",
        "img": "/assets/img/lore/anneau-unique-1600.webp", "img_alt": "Une main noire tient l'Anneau Unique devant les flammes",
        "answer": "Dans les livres, la saison 3 correspond à la Guerre des Elfes et de Sauron, entre 1693 et 1701 du Second Âge. Sauron a forgé l'Anneau Unique vers 1600, seul, dans la Montagne du Destin. Il ravage l'Eregion, tue Celebrimbor, reprend les Neuf et les Sept, puis est chassé par la flotte de Númenor. La série condense en quelques années des événements qui, chez Tolkien, s'étalent sur des siècles.",
        "sections": [
            ("La chronologie dans les livres", [
                "Vers 1200 du Second Âge, Sauron se présente aux Elfes sous le nom d'Annatar. Vers 1500, les forgerons d'Eregion commencent les Anneaux de Pouvoir ; vers 1590, Celebrimbor forge seul les Trois. Vers 1600, Sauron forge l'Unique. En 1693, la guerre commence ; en 1697, l'Eregion est détruite et Elrond fonde Fondcombe. En 1700, une flotte de Númenor débarque, et en 1701 Sauron est chassé d'Eriador. <a href=\"/chronologie-des-ages/\">Voir la chronologie complète</a>.",
                ("img", "annatar", "Annatar, de dos, face à un forgeron elfe méfiant", "Annatar en Eregion, vers 1200 du Second Âge."),
            ]),
            ("L'Anneau Unique", [
                "Dans les livres, Celebrimbor ne touche jamais à l'Unique. Sauron le forge seul, en secret, dans le feu de la Montagne du Destin, en y versant une grande part de sa propre puissance. Au moment où il le passe à son doigt, les Elfes l'entendent, comprennent qu'ils ont été trompés et retirent leurs anneaux. C'est ce qui déclenche la guerre. <a href=\"/questions/qui-a-forge-l-anneau-unique/\">Qui a forgé l'Anneau Unique ?</a>",
                ("img", "trahison", "Des forgerons elfes retirent leurs anneaux, effrayés", "Les Elfes découvrent la trahison."),
            ]),
            ("La chute de l'Eregion et la mort de Celebrimbor", [
                "Sauron envahit l'Eregion pour reprendre tous les anneaux. Il s'empare de la maison des forgerons, prend les Neuf et les anneaux moindres, et fait torturer Celebrimbor, qui révèle où sont les Sept mais jamais où sont les Trois. Celebrimbor meurt, et son corps est porté comme une bannière par les Orques. <a href=\"/questions/comment-meurt-celebrimbor/\">Comment meurt Celebrimbor ?</a>",
                ("img", "anneaux-guerre", "Un forgeron elfe captif entre deux orques, une silhouette noire se dresse dans la cité en flammes", "La chute de l'Eregion."),
            ]),
            ("Les Sept et les Neuf", [
                "Sauron distribue ensuite les anneaux qu'il a repris : les Neuf aux Hommes, qui deviendront les Nazgûl, et les Sept aux Nains. Selon les Nains de la lignée de Durin, l'anneau de leur roi ne venait pas de Sauron, mais des forgerons elfes eux-mêmes. <a href=\"/questions/que-deviennent-les-sept-anneaux-des-nains/\">Que deviennent les Sept Anneaux des Nains ?</a> et <a href=\"/glossaire/nazgul/\">la fiche des Nazgûl</a>.",
                ("img", "neuf-rois", "Un seigneur encapuchonné, de dos, tend un anneau d'or à neuf rois couronnés", "Les Neuf, offerts aux rois des Hommes."),
            ]),
            ("Galadriel, Celeborn et Elrond", [
                "Dans les livres, Galadriel et Celeborn sont mariés depuis le Premier Âge : ils se sont rencontrés à Doriath. Au Second Âge, ils vivent un temps en Eregion. Gil-galad envoie Elrond au secours de l'Eregion avec une armée ; il arrive trop tard, rassemble les survivants et fonde Fondcombe, qu'il tiendra jusqu'à la fin du Troisième Âge. <a href=\"/histoires/galadriel/\">Lire toute l'histoire de Galadriel</a> et <a href=\"/personnages/elrond/\">la fiche Elrond</a>.",
            ]),
            ("Númenor", [
                "C'est la flotte du roi Tar-Minastir qui sauve les Elfes en 1700 : les Númenóreens écrasent l'armée de Sauron, qui doit fuir. C'est la première fois que Númenor affronte Sauron. La rupture entre les Hommes du Roi et les Fidèles s'installe ensuite sur des siècles. Isildur, lui, ne naît qu'en 3209 du Second Âge, plus de quinze siècles après la chute de l'Eregion. <a href=\"/glossaire/numenor/\">Lire l'histoire de Númenor</a>.",
                ("img", "numenor-flotte-marins", "Des navires númenóréens approchent d'une côte rocheuse", "La flotte de Númenor."),
            ]),
            ("Ce que la série change", [
                "La série resserre en quelques années près de deux mille ans d'histoire, et fait se croiser des personnages qui, dans les livres, ne vivent pas à la même époque, comme Isildur et Celebrimbor. Halbrand est une invention de la série. Dans les livres, Celebrimbor forge seul les Trois, sans Sauron, ce qui les préserve de sa souillure. Et les cinq magiciens, dont Gandalf, n'arrivent en Terre du Milieu qu'au Troisième Âge, vers l'an 1000. <a href=\"/glossaire/maiar/\">Lire la fiche des Maiar</a>.",
            ]),
        ],
        "related": ["/glossaire/anneaux-de-pouvoir/", "/histoires/sauron/", "/personnages/celebrimbor/"],
        "sources": "Le Silmarillion, « Les Anneaux de Pouvoir et le Troisième Âge » ; Contes et légendes inachevés, « Histoire de Galadriel et de Celeborn » ; Le Seigneur des Anneaux, appendices A et B.",
        "books": [("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "Le récit le plus détaillé de la guerre en Eregion."),
                  ("Le Silmarillion", "le+silmarillion+tolkien", "« Les Anneaux de Pouvoir et le Troisième Âge »."),
                  ("La Chute de Númenor", "la+chute+de+numenor+tolkien", "Tous les textes de Tolkien sur le Second Âge, réunis en un volume.")],
    },
    {
        "slug": "comment-meurt-celebrimbor",
        "q": "Comment meurt Celebrimbor ?",
        "title": "Comment meurt Celebrimbor ? La réponse des livres",
        "desc": "Celebrimbor meurt en 1697 du Second Âge : capturé par Sauron, torturé, il refuse de révéler où sont les Trois Anneaux. Ce que racontent les livres de Tolkien.",
        "img": "/assets/img/lore/anneaux-guerre-1600.webp", "img_alt": "Un forgeron elfe captif entre deux orques, une silhouette noire se dresse dans la cité en flammes",
        "answer": "Celebrimbor meurt en 1697 du Second Âge, pendant la chute de l'Eregion. Capturé par Sauron, il est torturé : il révèle où sont les Sept Anneaux, mais refuse jusqu'au bout de dire où sont les Trois. Sauron le fait tuer, et son corps, criblé de flèches, est porté comme une bannière par les Orques.",
        "sections": [
            ("Le contexte", [
                "Celebrimbor, petit-fils de Fëanor, est le seigneur des forgerons d'Eregion. Trompé par Annatar, il a forgé avec lui les Anneaux de Pouvoir, puis seul les Trois. Quand Sauron forge l'Unique et que la trahison éclate, Celebrimbor cache les Trois et les confie à de grands Elfes. <a href=\"/personnages/celebrimbor/\">Lire la fiche Celebrimbor</a>.",
            ]),
            ("La fin", [
                "Sauron, furieux, envahit l'Eregion pour reprendre les anneaux. Il prend d'assaut la maison des forgerons, s'empare des Neuf, et fait torturer Celebrimbor. Celui-ci livre l'emplacement des Sept, mais pas celui des Trois, qui échappent à Sauron. Le seigneur de l'Eregion meurt, et ses ennemis brandissent son corps percé de flèches au bout d'une perche pendant la bataille.",
                ("img", "trois-anneaux", "Un forgeron elfe tient trois anneaux brillants", "Les Trois, que Celebrimbor n'a jamais livrés."),
            ]),
            ("Dans la série", [
                "La série raconte la mort de Celebrimbor à la fin de sa deuxième saison. Les livres insistent surtout sur un point : en refusant de livrer les Trois, Celebrimbor a sauvé les anneaux de Galadriel, d'Elrond et de Gandalf. <a href=\"/guides/anneaux-de-pouvoir-saison-3-ce-que-disent-les-livres/\">Ce que racontent les livres sur la saison 3</a>.",
            ]),
        ],
        "related": ["/personnages/celebrimbor/", "/glossaire/anneaux-de-pouvoir/", "/guides/anneaux-de-pouvoir-saison-3-ce-que-disent-les-livres/"],
        "sources": "Contes et légendes inachevés, « Histoire de Galadriel et de Celeborn » ; Le Silmarillion.",
        "books": [("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "Le récit de la chute de l'Eregion.")],
    },
    {
        "slug": "qui-a-forge-l-anneau-unique",
        "q": "Qui a forgé l'Anneau Unique ?",
        "title": "Qui a forgé l'Anneau Unique ? (Tolkien)",
        "desc": "Sauron a forgé seul l'Anneau Unique, vers l'an 1600 du Second Âge, dans le feu de la Montagne du Destin. Pourquoi, comment, et ce qu'il contient.",
        "img": "/assets/img/lore/anneau-unique-1600.webp", "img_alt": "Une main noire tient l'Anneau Unique devant les flammes",
        "answer": "Sauron a forgé l'Anneau Unique seul, vers l'an 1600 du Second Âge, dans le feu de la Montagne du Destin, au Mordor. Il y a versé une grande partie de sa propre puissance pour dominer les autres Anneaux de Pouvoir. C'est pourquoi l'Anneau ne peut être détruit que dans le feu où il est né.",
        "sections": [
            ("Pourquoi Sauron l'a forgé", [
                "Sous le nom d'Annatar, Sauron a appris aux forgerons d'Eregion l'art des anneaux. Son but : que tous les anneaux dépendent d'un seul, le sien, pour asservir ceux qui les porteraient. <a href=\"/glossaire/anneaux-de-pouvoir/\">Lire la fiche des Anneaux de Pouvoir</a>.",
                ("img", "forges", "Un forgeron elfe martèle un anneau rougeoyant sous le regard d'un homme en cape, vu de dos", "Les forges d'Eregion."),
            ]),
            ("Ce que contient l'Anneau", [
                "En le forgeant, Sauron y transfère une part de sa force. Tant que l'Anneau existe, Sauron ne peut pas être entièrement détruit ; quand il le porte, son pouvoir est immense. Sur l'Anneau est gravée une inscription en Noir Parler, la langue de Sauron, écrite en lettres elfiques, qui n'apparaît que dans le feu.",
            ]),
            ("Le destin de l'Anneau", [
                "Isildur le prend à Sauron en 3441, refuse de le détruire et le perd dans l'Anduin. Il passe à Déagol, à Gollum, à Bilbon, puis à Frodon, et il est détruit le 25 mars 3019 du Troisième Âge. <a href=\"/glossaire/derniere-alliance/\">La Dernière Alliance</a> et <a href=\"/histoires/gollum/\">l'histoire de Gollum</a>.",
            ]),
        ],
        "related": ["/histoires/sauron/", "/glossaire/anneaux-de-pouvoir/", "/questions/pourquoi-frodon-n-a-pas-jete-l-anneau/"],
        "sources": "Le Silmarillion, « Les Anneaux de Pouvoir et le Troisième Âge » ; Le Seigneur des Anneaux, « L'Ombre du passé ».",
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "Gandalf raconte l'histoire de l'Anneau dans « L'Ombre du passé ».")],
    },
    {
        "slug": "que-deviennent-les-sept-anneaux-des-nains",
        "q": "Que deviennent les Sept Anneaux des Nains ?",
        "title": "Que deviennent les Sept Anneaux des Nains ?",
        "desc": "Les Sept Anneaux des Nains n'ont pas asservi leurs porteurs : quatre ont été détruits par des dragons, trois repris par Sauron. L'histoire selon Tolkien.",
        "img": "/assets/img/lore/thror-moria-1600.webp", "img_alt": "Thrór, roi des Nains, porteur d'un des Sept, entre seul dans la Moria",
        "answer": "Les Sept Anneaux ont été donnés aux rois des Nains au Second Âge. Ils ne les ont pas rendus esclaves de Sauron, mais ont attisé leur amour de l'or. Quatre ont été consumés par des dragons ; les trois autres ont été repris par Sauron, le dernier en 2845 du Troisième Âge, au roi nain Thráin, prisonnier de Dol Guldur.",
        "sections": [
            ("Pourquoi les Nains ont résisté", [
                "Les Nains ont été façonnés par Aulë pour être durs et têtus. Les anneaux ne pouvaient pas les rendre invisibles ni les soumettre à la volonté de Sauron. Ils allumaient seulement en eux la soif de l'or et des trésors, et donc la colère et la jalousie. <a href=\"/glossaire/valar/#aule\">Aulë et la création des Nains</a>.",
            ]),
            ("Le destin des Sept", [
                "On dit que chacun des sept trésors des rois nains avait commencé par un anneau d'or. Mais les dragons convoitaient ces trésors : quatre anneaux ont été détruits dans leur feu. Sauron a récupéré les trois autres au fil des siècles.",
                "Le dernier est celui de la lignée de Durin. Thráin, père de Thorin Écu-de-Chêne, le porte quand il est capturé et emmené à Dol Guldur, où Sauron le lui prend. Gandalf le retrouve mourant, et Thráin lui confie la carte et la clé qui serviront à Thorin dans <i>Le Hobbit</i>. <a href=\"/glossaire/gandalf/\">Lire la fiche Gandalf</a>.",
                ("img", "gandalf-dol-guldur", "Un magicien entre dans une forteresse en ruine baignée de lumière verte", "Dol Guldur, où Thráin perd le dernier des Sept."),
            ]),
        ],
        "related": ["/glossaire/anneaux-de-pouvoir/", "/questions/qui-est-durin/", "/guides/anneaux-de-pouvoir-saison-3-ce-que-disent-les-livres/"],
        "sources": "Le Silmarillion, « Les Anneaux de Pouvoir et le Troisième Âge » ; Le Seigneur des Anneaux, appendice A, « Le peuple de Durin ».",
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "L'appendice A raconte l'histoire du peuple de Durin."),
                  ("Le Hobbit", "le+hobbit+tolkien", "Thorin, héritier de Thráin.")],
    },
    {
        "slug": "qui-est-durin",
        "q": "Qui est Durin ?",
        "title": "Qui est Durin ? Le roi des Nains de la Moria",
        "desc": "Durin l'Immortel est le premier des Pères des Nains, fondateur de Khazad-dûm, la Moria. Ses héritiers portent son nom, jusqu'à Durin VI, tué par le Balrog.",
        "img": "/assets/img/lore/balrog-moria-1600.webp", "img_alt": "Des nains effrayés devant une silhouette de feu dans les profondeurs de la Moria",
        "answer": "Durin l'Immortel est le plus ancien des sept Pères des Nains créés par Aulë. Il fonde Khazad-dûm, la Moria. Les Nains croient qu'il renaît dans certains de ses descendants, qui portent son nom : on compte sept Durin. Durin III règne au Second Âge, au temps des Anneaux ; Durin VI est tué par le Balrog en 1980 du Troisième Âge.",
        "sections": [
            ("Le premier des Nains", [
                "Aulë crée en secret les sept Pères des Nains ; Ilúvatar leur donne la vie mais les fait dormir jusqu'après l'éveil des Elfes. Durin s'éveille seul au mont Gundabad. Il marche jusqu'au lac du Miroir, y voit une couronne d'étoiles se refléter au-dessus de sa tête, et fonde à côté la cité de Khazad-dûm. Il vit si longtemps qu'on l'appelle l'Immortel.",
            ]),
            ("Durin au Second Âge", [
                "Au temps de l'Eregion, Khazad-dûm et le royaume des forgerons elfes sont alliés : c'est Celebrimbor qui grave les portes ouest de la Moria avec le nain Narvi. Selon les Nains, Durin III reçoit son anneau des forgerons elfes eux-mêmes, et non de Sauron. Pendant la guerre, les Nains ferment leurs portes. <a href=\"/guides/anneaux-de-pouvoir-saison-3-ce-que-disent-les-livres/\">Ce que racontent les livres sur la saison 3</a>.",
            ]),
            ("Le Fléau de Durin", [
                "En 1980 du Troisième Âge, les Nains creusent trop profond à la recherche du mithril et réveillent un Balrog. Il tue le roi Durin VI, puis son fils, et les Nains fuient la Moria. On appelle ce Balrog le Fléau de Durin ; Gandalf l'affronte sur le pont de Khazad-dûm. <a href=\"/glossaire/balrogs/\">Lire la fiche des Balrogs</a>.",
                ("img", "balrog-pont", "Un magicien en gris, bâton levé, face à un démon de feu sur un pont étroit", "Gandalf face au Fléau de Durin."),
            ]),
        ],
        "related": ["/glossaire/balrogs/", "/questions/que-deviennent-les-sept-anneaux-des-nains/", "/glossaire/valar/"],
        "sources": "Le Seigneur des Anneaux (« Un voyage dans le noir », appendice A) ; Le Silmarillion, « Des Aulë et Yavanna ».",
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "La Moria et l'appendice sur le peuple de Durin.")],
    },
]
