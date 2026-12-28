# Données des fiches illustrées, du glossaire et de la chronologie.
# Paragraphes : texte HTML simple (<i>, <a>). Images : ("img", nom, alt, légende).

FICHES = [
    {
        "slug": "morgoth", "name": "Morgoth", "kicker": "Le premier Seigneur des Ténèbres",
        "seo_title": "Morgoth (Melkor) : qui est le premier Seigneur des Ténèbres de Tolkien ?",
        "description": "Qui est Morgoth, ou Melkor, dans l'œuvre de Tolkien : la discorde dans la Musique des Ainur, la destruction des Deux Arbres, le vol des Silmarils, Angband et sa chute à la fin du Premier Âge.",
        "lede": "Le plus puissant des esprits créés par Ilúvatar, devenu l'ennemi du monde qu'il avait aidé à chanter. Sauron n'était que son serviteur.",
        "hero": "morgoth-silmarils", "hero_alt": "Morgoth, géant en armure noire, tient les Silmarils brûlants dans ses mains",
        "essentiel": [
            "Morgoth s'appelait d'abord Melkor : c'est le plus puissant des Ainur, les esprits créés par Ilúvatar avant le monde.",
            "Il sème la discorde dans la Musique de la création, détruit les Deux Lampes puis, avec l'araignée Ungoliant, les Deux Arbres de Valinor.",
            "Il tue le roi Finwë et vole les Silmarils : Fëanor le nomme alors Morgoth, « le Noir Ennemi du Monde ». Toute l'histoire du Premier Âge est la guerre contre lui.",
            "Vaincu pendant la Guerre de la Colère, il est jeté hors du monde, dans le Vide. Sauron, son lieutenant, prend sa suite.",
        ],
        "sections": [
            ("Melkor, la discorde dans la Musique", [
                "Avant le monde, Ilúvatar crée les Ainur et leur propose un thème de musique. Melkor, le plus doué de tous, veut chanter ses propres pensées pour augmenter sa gloire : sa musique entre en guerre avec celle des autres. De cette Musique naît le monde, Arda, et la part de Melkor y est déjà mêlée.",
                ("img", "morgoth-discorde", "Des courants de lumière dorée traversés par une veine rouge sombre", "La discorde de Melkor dans la Musique des Ainur."),
                "Quand les Valar descendent dans le monde pour le façonner, Melkor les combat et défait leur travail. Il abat les Deux Lampes qui éclairaient la Terre du Milieu, puis se retranche dans le nord, dans sa forteresse d'Utumno.",
                ("img", "morgoth-lampes", "Une immense tour de lumière s'effondre dans un océan de flammes, une silhouette noire en arrière-plan", "La chute des Deux Lampes."),
            ]),
            ("La nuit de Valinor", [
                "Capturé par les Valar après l'éveil des Elfes, Melkor passe trois âges enchaîné, puis feint le repentir. Libéré, il sème le mensonge parmi les Noldor, le peuple de Fëanor. Puis, avec l'aide de l'araignée géante Ungoliant, il frappe les Deux Arbres qui éclairent Valinor : leur lumière est bue jusqu'à la dernière goutte.",
                ("img", "morgoth-arbres", "Une silhouette noire frappe deux arbres immenses, l'un argenté et l'autre doré, enlacés de racines sombres", "Melkor et Ungoliant détruisent les Deux Arbres."),
                "Dans la même nuit, il tue le roi Finwë et vole les Silmarils, les joyaux de Fëanor. Fou de douleur, Fëanor le nomme Morgoth, le « Noir Ennemi du Monde ». Morgoth fixe les joyaux sur sa couronne de fer, qui lui brûlent les mains pour toujours.",
                ("img", "morgoth-silmarils", "Un roi géant en armure noire tient des joyaux brûlants entre ses mains noircies", "Les Silmarils sur la couronne de Morgoth."),
            ]),
            ("Angband et les guerres du Beleriand", [
                "Morgoth règne depuis Angband, sous les trois pics volcaniques du Thangorodrim. Pendant six siècles, les Elfes exilés et leurs alliés humains l'assiègent. En 455 du Premier Âge, il brise le siège en une nuit : c'est la Bataille de la Flamme Soudaine, la Dagor Bragollach.",
                ("img", "morgoth-bragollach", "Des fleuves de feu dévalent une plaine dans la nuit, des cavaliers fuient", "La Bataille de la Flamme Soudaine, en 455 du Premier Âge."),
                ("img", "angband", "Les portes de fer d'Angband sous des montagnes de feu", "Angband, la forteresse de fer."),
                "Désespéré, le grand roi Fingolfin chevauche seul jusqu'aux portes d'Angband et défie Morgoth en duel. Il le blesse sept fois avant de tomber. L'aigle Thorondor emporte son corps, et laisse au visage de Morgoth une balafre qui ne guérira jamais.",
                ("img", "fingolfin", "Un guerrier elfe aux cheveux noirs, bouclier bleu orné d'une étoile, esquive le marteau d'un géant noir couronné", "Le duel de Fingolfin et de Morgoth."),
                ("img", "thorondor", "Un aigle géant aux ailes dorées fond sur un seigneur en armure noire", "Thorondor, le roi des Aigles, marque le visage de Morgoth."),
                "Seuls Beren et Lúthien entreront dans sa salle du trône et en ressortiront : Lúthien l'endort par son chant, et Beren arrache un Silmaril de sa couronne. L'histoire est racontée dans <a href=\"/histoires/beren-et-luthien/\">notre récit de Beren et Lúthien</a>. Les malheurs de la famille de Húrin, qu'il a maudite, sont dans <a href=\"/histoires/les-enfants-de-hurin/\">Les Enfants de Húrin</a>.",
            ]),
            ("La Guerre de la Colère", [
                "À la fin du Premier Âge, le marin Eärendil traverse la mer jusqu'à Valinor, un Silmaril au front, pour demander l'aide des Valar. Leur armée débarque et ravage le nord. Morgoth lâche ses dragons ailés, menés par Ancalagon le Noir, le plus grand de tous. Eärendil l'abat en plein ciel, et sa chute brise les tours du Thangorodrim.",
                ("img", "ancalagon", "Des dragons ailés au-dessus de montagnes en flammes, des aigles et une étoile brillante dans le ciel", "Ancalagon le Noir face à Eärendil et aux Aigles."),
                "Morgoth est enchaîné, puis poussé par la Porte de la Nuit, hors des murs du monde, dans le Vide. Mais le mal qu'il a semé reste dans Arda, et son serviteur Sauron s'enfuit. Son histoire continue dans <a href=\"/histoires/sauron/\">la chronique de Sauron</a>.",
                ("img", "morgoth-vide", "Des figures de lumière poussent un géant enchaîné vers un tunnel de ténèbres", "Morgoth chassé dans le Vide."),
            ]),
        ],
        "faq": [
            ("Morgoth et Sauron, quelle différence ?", "Morgoth (Melkor) est l'un des Ainur les plus puissants, l'égal des Valar. Sauron est un Maia, un esprit moins puissant, qui fut son lieutenant au Premier Âge avant de devenir le Seigneur des Ténèbres du Second et du Troisième Âge."),
            ("Que veut dire Morgoth ?", "« Le Noir Ennemi du Monde ». C'est le nom que lui donne Fëanor après le meurtre de son père Finwë et le vol des Silmarils. Son nom d'origine, Melkor, signifie « celui qui se lève en puissance »."),
            ("Morgoth est-il dans Le Seigneur des Anneaux ?", "Pas directement : il a été chassé du monde des milliers d'années plus tôt. Mais il est évoqué, notamment par Aragorn, et les Balrogs, les dragons et les Orques sont ses créatures."),
            ("Comment Morgoth est-il vaincu ?", "Pendant la Guerre de la Colère, à la fin du Premier Âge, l'armée des Valar le vainc. Il est enchaîné et jeté hors du monde, dans le Vide."),
            ("Où lire l'histoire de Morgoth ?", "Dans <i>Le Silmarillion</i>, de la « Musique des Ainur » jusqu'au dernier chapitre du « Quenta Silmarillion »."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "Toute l'histoire de Melkor, de la création à la Guerre de la Colère.")],
        "sources": "Le Silmarillion (« Ainulindalë », « Valaquenta », « Quenta Silmarillion »).",
        "related": ["silmarils", "feanor", "sauron"],
    },
    {
        "slug": "feanor", "name": "Fëanor", "kicker": "Le plus grand des Noldor",
        "seo_title": "Fëanor : qui est le créateur des Silmarils chez Tolkien ?",
        "description": "Qui est Fëanor dans Le Silmarillion de Tolkien : le créateur des Silmarils, son serment, le massacre d'Alqualondë, les navires brûlés de Losgar et sa mort au Beleriand.",
        "lede": "L'Elfe le plus doué qui ait jamais vécu. Il a créé les trois joyaux les plus précieux du monde, et le serment qu'il a prêté pour eux a ruiné tout son peuple.",
        "hero": "feanor-serment", "hero_alt": "Fëanor et ses fils jurent leur serment, épées levées, à la lueur des torches",
        "essentiel": [
            "Fëanor est un prince des Noldor, fils aîné du roi Finwë. Il est le plus grand artisan elfe de tous les temps.",
            "Il crée les Silmarils, qui contiennent la lumière des Deux Arbres de Valinor.",
            "Quand Morgoth tue son père et vole les joyaux, Fëanor et ses sept fils jurent de les reprendre à quiconque les détiendra. Il entraîne les Noldor hors de Valinor.",
            "Il massacre les marins d'Alqualondë, brûle les navires à Losgar, et meurt peu après son arrivée en Terre du Milieu, blessé par des Balrogs.",
        ],
        "sections": [
            ("L'esprit de feu", [
                "Son nom signifie « esprit de feu ». Sa mère, Míriel, s'épuise en le mettant au monde et quitte la vie. Fëanor grandit fier, ardent, d'une habileté sans égale : on lui attribue l'écriture des Elfes, les premières gemmes faites de main d'Elfe et, selon la tradition, les palantíri, les pierres de vision.",
                ("img", "feanor-forge", "Un forgeron elfe aux cheveux noirs taille un joyau lumineux dans sa forge", "Fëanor, le plus grand artisan des Elfes."),
                "Son chef-d'œuvre, ce sont les Silmarils : trois joyaux d'une matière que lui seul connaît, qui enferment la lumière mêlée des Deux Arbres. Les Valar les bénissent, et ils brûlent toute main impure qui les touche.",
                ("img", "feanor-silmarils", "Trois joyaux lumineux éclairant le visage d'un forgeron elfe", "Fëanor et les Silmarils."),
            ]),
            ("Le serment", [
                "Melkor, libéré de sa captivité, empoisonne l'esprit de Fëanor. Fëanor menace son demi-frère Fingolfin de son épée et il est banni à Formenos. C'est là que Morgoth frappe, après avoir détruit les Arbres : il tue Finwë et emporte les Silmarils.",
                "Fëanor et ses sept fils prononcent alors un serment terrible : poursuivre de leur haine, jusqu'à la fin du monde, quiconque gardera un Silmaril, Vala, Elfe, Homme ou créature encore à naître. Ce serment pèsera sur tout le Premier Âge.",
                ("img", "feanor-serment", "Fëanor et ses fils lèvent leurs épées à la lumière des torches", "Le serment de Fëanor et de ses fils."),
            ]),
            ("Alqualondë et Losgar", [
                "Pour traverser la mer, Fëanor réclame les navires des Teleri, le peuple des marins. Ils refusent. Les Noldor les prennent par la force : c'est le massacre d'Alqualondë, le premier meurtre d'Elfes par des Elfes. Le Vala Mandos prononce alors la Malédiction des Noldor.",
                ("img", "alqualonde", "Des elfes armés s'emparent de navires blancs en forme de cygne", "Alqualondë, le premier meurtre entre Elfes."),
                "Arrivé sur l'autre rive avec ses fidèles, Fëanor brûle les navires à Losgar, abandonnant derrière lui Fingolfin et la plus grande partie du peuple. Ceux-ci traversent à pied la glace du Helcaraxë, Galadriel parmi eux. Son histoire est dans <a href=\"/histoires/galadriel/\">la chronique de Galadriel</a>.",
                ("img", "losgar", "Des navires en flammes sur un rivage nordique dans la nuit", "Losgar : Fëanor brûle les navires."),
            ]),
            ("La mort de Fëanor", [
                "À peine débarqué, Fëanor écrase une armée d'Orques lors de la Bataille sous les Étoiles. Emporté par sa fureur, il poursuit les fuyards jusqu'aux abords d'Angband, où les Balrogs l'encerclent. Ses fils le ramènent mortellement blessé. Il meurt en maudissant Morgoth, et son corps se consume en cendres, tant son esprit était ardent.",
                ("img", "feanor-balrogs", "Un guerrier elfe encerclé par des démons de feu", "Fëanor face aux Balrogs."),
                ("img", "feanor-cendres", "Des elfes en deuil autour de cendres incandescentes, sous un ciel étoilé", "Le corps de Fëanor se consume en cendres."),
                "Ses fils, liés par le serment, poursuivront les Silmarils jusqu'à la fin de l'Âge, quitte à attaquer d'autres Elfes. Le sort des trois joyaux est raconté dans <a href=\"/glossaire/silmarils/\">notre fiche sur les Silmarils</a>.",
            ]),
        ],
        "faq": [
            ("Pourquoi Fëanor est-il si important ?", "Parce que presque tout le <i>Silmarillion</i> découle de ses actes : les Silmarils qu'il crée, le serment qu'il prête, le départ des Noldor de Valinor et la malédiction qui pèse sur eux."),
            ("Fëanor est-il un méchant ?", "Non, c'est un personnage tragique. Il est le plus doué des Elfes, mais son orgueil et sa possessivité le poussent au crime. Il hait Morgoth plus que quiconque."),
            ("Combien de fils a Fëanor ?", "Sept : Maedhros, Maglor, Celegorm, Caranthir, Curufin, Amrod et Amras. Tous prêtent son serment."),
            ("Quel est le lien entre Fëanor et Galadriel ?", "Il est son demi-oncle. Selon certains récits, il lui demanda trois fois une mèche de ses cheveux, et elle refusa."),
            ("Où lire l'histoire de Fëanor ?", "Dans <i>Le Silmarillion</i>, chapitres 6 à 13 du « Quenta Silmarillion »."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "Les chapitres de Fëanor et de la fuite des Noldor.")],
        "sources": "Le Silmarillion, « Quenta Silmarillion », chapitres 6 à 13 ; Contes et légendes inachevés.",
        "related": ["silmarils", "morgoth", "galadriel"],
    },
    {
        "slug": "silmarils", "name": "Les Silmarils", "kicker": "Les joyaux de Fëanor",
        "seo_title": "Les Silmarils : que sont les joyaux de Fëanor et que deviennent-ils ?",
        "description": "Que sont les Silmarils de Tolkien : les trois joyaux de Fëanor qui enferment la lumière des Deux Arbres, leur vol par Morgoth, et le destin de chacun : le ciel, la terre et la mer.",
        "lede": "Trois joyaux qui contiennent la dernière lumière des Arbres de Valinor. Tout le Silmarillion porte leur nom, et ils finissent l'un dans le ciel, l'autre dans la terre, le dernier dans la mer.",
        "hero": "feanor-silmarils", "hero_alt": "Trois joyaux lumineux éclairant le visage d'un forgeron elfe",
        "essentiel": [
            "Les Silmarils sont trois joyaux créés par Fëanor, qui contiennent la lumière des Deux Arbres de Valinor.",
            "Morgoth les vole et les fixe sur sa couronne de fer. Leur reprise est le fil rouge du <i>Silmarillion</i>, dont le titre signifie « l'histoire des Silmarils ».",
            "Beren et Lúthien en reprennent un. Il passe à Eärendil, qui le porte dans le ciel : c'est l'étoile du soir.",
            "Les deux autres sont repris à la fin du Premier Âge : l'un finit dans un gouffre de feu, l'autre au fond de la mer.",
        ],
        "sections": [
            ("La lumière des Arbres", [
                "Avant le Soleil et la Lune, Valinor était éclairée par deux arbres, Telperion l'argenté et Laurelin le doré. Fëanor, le plus grand artisan des Elfes, enferme leur lumière mêlée dans trois joyaux d'une matière qu'il est seul à connaître. Varda les bénit : aucune main mortelle ou impure ne peut les toucher sans être brûlée.",
                ("img", "morgoth-arbres", "Deux arbres immenses, l'un argenté et l'autre doré, attaqués par une ombre", "Les Deux Arbres, dont la lumière vit dans les Silmarils."),
                "Quand Morgoth et Ungoliant détruisent les Arbres, les Silmarils deviennent la seule lumière qui en reste. Fëanor refuse de les briser pour rallumer les Arbres. La même nuit, Morgoth les vole.",
            ]),
            ("Sur la couronne de fer", [
                "Morgoth sertit les trois joyaux sur sa couronne. Ils lui brûlent les mains, qui restent noires pour toujours, mais il ne les quitte jamais. Fëanor et ses fils jurent de les reprendre, et ce serment entraîne guerres et massacres entre Elfes.",
                ("img", "morgoth-silmarils", "Un roi géant en armure noire tient des joyaux brûlants", "Morgoth et les Silmarils."),
                "Un seul est repris par la force de l'amour plutôt que des armes : Beren et Lúthien l'arrachent à la couronne dans la salle du trône d'Angband. C'est le cœur de <a href=\"/histoires/beren-et-luthien/\">la légende de Beren et Lúthien</a>.",
            ]),
            ("Le ciel, la terre et la mer", [
                "Le Silmaril de Beren passe à son fils Dior, que tuent les fils de Fëanor, puis à sa petite-fille Elwing. Avec lui, son époux Eärendil traverse la mer jusqu'à Valinor. Les Valar le placent dans le ciel avec son navire : il brille désormais comme l'étoile du soir.",
                "À la fin du Premier Âge, les deux derniers joyaux sont repris à Morgoth. Maedhros et Maglor, les deux derniers fils de Fëanor, les volent. Mais les joyaux leur brûlent les mains : ils ont perdu le droit de les porter. Maedhros se jette avec le sien dans un gouffre de feu. Maglor jette le sien dans la mer, et erre depuis sur les rivages en chantant sa peine.",
            ]),
        ],
        "faq": [
            ("Que signifie Silmaril ?", "Le mot vient de l'elfique et évoque une lumière pure et brillante. <i>Silmarillion</i> signifie « l'histoire des Silmarils »."),
            ("Combien y a-t-il de Silmarils ?", "Trois, tous créés par Fëanor."),
            ("Que deviennent les Silmarils ?", "L'un brille dans le ciel, au front d'Eärendil, comme l'étoile du soir. Un autre est au fond d'un gouffre de feu, dans la terre, avec Maedhros. Le dernier est au fond de la mer, jeté par Maglor."),
            ("Quel est le lien entre les Silmarils et Le Seigneur des Anneaux ?", "La lumière de l'étoile d'Eärendil, donc du Silmaril, est recueillie dans la fiole que Galadriel offre à Frodon. C'est elle qui repousse l'araignée Arachne."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "L'histoire complète des trois joyaux."),
                  ("Beren et Lúthien", "beren+et+luthien+tolkien", "La quête du Silmaril, dans toutes ses versions.")],
        "sources": "Le Silmarillion ; Le Seigneur des Anneaux, « L'Antre d'Arachne ».",
        "related": ["feanor", "morgoth", "beren-et-luthien"],
    },
    {
        "slug": "anneaux-de-pouvoir", "name": "Les Anneaux de Pouvoir", "kicker": "Le Second Âge",
        "seo_title": "Les Anneaux de Pouvoir : combien, qui les a forgés, qui les porte ? (Tolkien)",
        "description": "Les Anneaux de Pouvoir selon Tolkien : les Trois des Elfes, les Sept des Nains, les Neuf des Hommes et l'Anneau Unique. Qui les a forgés, qui les porte et ce qu'ils deviennent.",
        "lede": "Vingt anneaux, forgés au Second Âge par des Elfes trompés et par Sauron lui-même. Un seul les gouverne tous.",
        "hero": "anneau-unique", "hero_alt": "Une main noire tient l'Anneau Unique devant les flammes",
        "essentiel": [
            "Il y a vingt Anneaux de Pouvoir : trois pour les Elfes, sept pour les Nains, neuf pour les Hommes, et l'Anneau Unique de Sauron.",
            "Ils sont forgés en Eregion au Second Âge par les forgerons elfes menés par Celebrimbor, avec l'aide de Sauron déguisé en Annatar.",
            "Sauron forge seul l'Anneau Unique dans la Montagne du Destin, pour dominer les autres. Les Trois, faits par Celebrimbor seul, ne sont pas souillés par sa main.",
            "Les Neuf transforment les rois humains en Nazgûl. L'Unique est détruit en 3019 du Troisième Âge, et les Trois perdent leur pouvoir.",
        ],
        "sections": [
            ("Annatar, le Seigneur des Dons", [
                "Vers l'an 1200 du Second Âge, un être lumineux se présente aux Elfes sous le nom d'Annatar, « le Seigneur des Dons ». C'est Sauron. Gil-galad et Elrond se méfient, Galadriel aussi. Mais les forgerons d'Eregion, menés par Celebrimbor, petit-fils de Fëanor, l'accueillent.",
                ("img", "annatar", "Un visiteur en cape, vu de dos, face à un forgeron elfe méfiant", "Annatar en Eregion."),
                "Avec son aide, ils forgent pendant des siècles des anneaux de plus en plus puissants. Vers 1590, Celebrimbor forge seul les Trois, les plus beaux, sans qu'Annatar y touche.",
                ("img", "forges", "Un forgeron elfe martèle un anneau rougeoyant sous le regard d'un homme en cape, vu de dos", "Les forges d'Eregion."),
                ("img", "trois-anneaux", "Un forgeron elfe tient trois anneaux brillants", "Les Trois Anneaux des Elfes."),
            ]),
            ("L'Anneau Unique", [
                "Vers 1600, Sauron forge en secret, dans le feu de la Montagne du Destin, un anneau qui doit dominer tous les autres. Il y verse une grande part de sa propre puissance. Dès qu'il le passe à son doigt, les Elfes l'entendent et comprennent la trahison : ils retirent leurs anneaux.",
                ("img", "anneau-unique", "Une main noire tient l'Anneau Unique devant les flammes", "Sauron forge l'Anneau Unique."),
                ("img", "trahison", "Des forgerons elfes retirent leurs anneaux, effrayés", "Les Elfes découvrent la trahison."),
                "Sauron déclare la guerre pour reprendre les anneaux. L'Eregion est détruite, Celebrimbor torturé et tué. Mais les Trois ont été cachés à temps.",
                ("img", "anneaux-guerre", "Un forgeron elfe captif entre deux orques, une silhouette noire se dresse dans la cité en flammes", "La guerre des Elfes et de Sauron, et la chute de l'Eregion."),
            ]),
            ("Les Sept, les Neuf et les Trois", [
                "Les Sept sont donnés aux rois des Nains. Ils ne les asservissent pas, mais attisent leur soif d'or. Quatre sont détruits par des dragons, les autres repris par Sauron.",
                "Les Neuf sont offerts à des rois et des sorciers des Hommes. Ils leur donnent une vie sans fin, puis les rendent invisibles et esclaves de l'Unique : ils deviennent les Nazgûl, les Spectres de l'Anneau.",
                ("img", "neuf-rois", "Un seigneur encapuchonné, de dos, tend un anneau d'or à neuf rois couronnés", "Les Neuf, offerts aux rois des Hommes."),
                "Les Trois restent aux Elfes : Narya, l'Anneau de Feu, donné par Círdan à Gandalf ; Nenya, l'Anneau de l'Eau, porté par Galadriel ; Vilya, l'Anneau de l'Air, porté par Elrond. Ils servent à préserver, pas à dominer.",
            ]),
            ("Le destin de l'Unique", [
                "À la fin du Second Âge, Isildur coupe l'Anneau de la main de Sauron et refuse de le détruire. Il le perd dans l'Anduin, où il reste caché près de deux mille cinq cents ans. Déagol le retrouve, Sméagol le tue pour l'avoir, puis Bilbon le gagne sous la montagne. L'histoire est racontée dans <a href=\"/histoires/gollum/\">notre récit de Gollum</a> et dans <a href=\"/histoires/sauron/\">la chronique de Sauron</a>.",
                "En mars 3019 du Troisième Âge, l'Anneau tombe dans la Crevasse du Destin. Sauron disparaît, les Nazgûl avec lui, et les Trois perdent leur pouvoir. Vous regardez la série ? <a href=\"/guides/anneaux-de-pouvoir-saison-3-ce-que-disent-les-livres/\">Ce que racontent les livres sur la saison 3</a>.",
            ]),
        ],
        "faq": [
            ("Combien y a-t-il d'Anneaux de Pouvoir ?", "Vingt grands anneaux : trois pour les Elfes, sept pour les Nains, neuf pour les Hommes, et l'Anneau Unique. Les forgerons d'Eregion avaient aussi fait de nombreux anneaux moindres, à titre d'essai."),
            ("Qui a forgé les Anneaux de Pouvoir ?", "Les forgerons elfes d'Eregion, menés par Celebrimbor, avec l'aide de Sauron déguisé en Annatar. Celebrimbor forge seul les Trois, et Sauron forge seul l'Unique."),
            ("Qui porte les Trois Anneaux des Elfes ?", "Au Troisième Âge, Gandalf porte Narya, Galadriel Nenya et Elrond Vilya."),
            ("Pourquoi les Trois Anneaux perdent-ils leur pouvoir ?", "Ils ont été forgés grâce au savoir de Sauron et sont liés à l'Unique. Quand l'Unique est détruit, leur pouvoir s'éteint, et les Elfes qui les portent quittent la Terre du Milieu."),
            ("Quel livre lire sur les Anneaux de Pouvoir ?", "« Les Anneaux de Pouvoir et le Troisième Âge » dans <i>Le Silmarillion</i>, les appendices du <i>Seigneur des Anneaux</i>, et « Histoire de Galadriel et de Celeborn » dans <i>Contes et légendes inachevés</i>."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "« Les Anneaux de Pouvoir et le Troisième Âge »."),
                  ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "L'Eregion, Celebrimbor et Galadriel."),
                  ("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "La fin de l'Unique.")],
        "sources": "Le Silmarillion, « Les Anneaux de Pouvoir et le Troisième Âge » ; Le Seigneur des Anneaux et ses appendices ; Contes et légendes inachevés.",
        "related": ["sauron", "galadriel", "gollum"],
    },
    {
        "slug": "numenor", "name": "Númenor", "kicker": "Le Second Âge",
        "seo_title": "Númenor : l'histoire de l'île engloutie de Tolkien (l'Atlantide de la Terre du Milieu)",
        "description": "L'histoire de Númenor selon Tolkien : l'île offerte aux Hommes, ses rois, l'interdit des Valar, Sauron conseiller d'Ar-Pharazôn et l'engloutissement. D'où viennent Aragorn et le Gondor.",
        "lede": "Une île en forme d'étoile, offerte aux Hommes fidèles au milieu de la mer. Pendant plus de trois mille ans, le royaume le plus puissant du monde. Puis la vague.",
        "hero": "engloutissement", "hero_alt": "Une vague géante engloutit une cité de tours blanches",
        "essentiel": [
            "Númenor est une île offerte par les Valar aux Hommes qui ont combattu Morgoth, au début du Second Âge. Son premier roi est Elros, frère d'Elrond.",
            "Les Númenóreens vivent très longtemps, mais un interdit leur défend de naviguer vers l'Ouest, vers les Terres Immortelles.",
            "Le dernier roi, Ar-Pharazôn, ramène Sauron captif. Devenu son conseiller, Sauron le pousse à attaquer les Valar.",
            "En 3319 du Second Âge, l'île est engloutie. Élendil et ses fils fuient et fondent l'Arnor et le Gondor : Aragorn descend d'eux.",
        ],
        "sections": [
            ("Le don des Valar", [
                "Après la défaite de Morgoth, les Valar récompensent les Edain, les Hommes qui ont combattu à leurs côtés. Ils font surgir de la mer une île en forme d'étoile à cinq branches, à mi-chemin entre la Terre du Milieu et Valinor. Ils lui donnent le nom d'Andor, la Terre du Don ; on l'appelle Númenor, l'Ouistrenesse.",
                "Son premier roi est Elros, fils d'Eärendil, qui a choisi d'être mortel quand son frère jumeau Elrond choisissait de rester Elfe. Les Númenóreens vivent trois fois plus longtemps que les autres Hommes, deviennent de grands marins et de grands bâtisseurs. Une seule règle : ne jamais naviguer vers l'ouest au point de perdre de vue les côtes de l'île.",
                ("img", "numenor-ile-etoile", "Une île en forme d'étoile au milieu d'une mer étincelante, des navires au premier plan", "L'île en étoile de Númenor."),
                ("img", "numenor-meneltarma", "Des pèlerins vêtus de blanc au sommet d'une montagne sacrée, face à la mer", "Le Meneltarma, la montagne sacrée au centre de l'île."),
                ("img", "numenor-armenelos", "Une cité blanche au pied d'une haute montagne, au milieu d'une plaine verte", "Armenelos, la cité des rois."),
            ]),
            ("La peur de la mort", [
                "Au fil des siècles, les rois se mettent à envier l'immortalité des Elfes et à contester l'interdit. Le peuple se divise entre les Hommes du Roi et les Fidèles, restés amis des Elfes. En Terre du Milieu, les Númenóreens deviennent des conquérants qui lèvent des tributs.",
                ("img", "numenor-flotte-marins", "Des navires númenóréens en forme de cygne approchent d'une côte rocheuse", "Les grands marins de Númenor."),
                ("img", "numenor-peur-mort", "Un vieux roi alité entouré de ses proches dans une salle sombre", "La peur de la mort gagne les rois."),
                "En 3261, le roi Ar-Pharazôn le Doré, le plus puissant de tous, débarque en Terre du Milieu avec une armée si grande que les serviteurs de Sauron s'enfuient. Sauron vient lui-même s'humilier devant lui, et se laisse emmener captif à Númenor.",
                ("img", "reddition", "Sauron agenouillé devant un roi entouré d'une immense armée", "Sauron se rend à Ar-Pharazôn."),
            ]),
            ("Le conseiller", [
                "En peu d'années, le prisonnier devient le premier conseiller du roi. Sauron fait abattre l'Arbre Blanc, Nimloth, dont Isildur sauve un fruit au péril de sa vie. Il fait bâtir un temple à Melkor où l'on sacrifie des Fidèles. Et il souffle au roi vieillissant que la vie éternelle l'attend à l'Ouest, s'il ose la prendre.",
                ("img", "numenor-arbre-blanc", "Un jeune homme cueille de nuit le fruit d'un arbre blanc lumineux", "Isildur sauve un fruit de l'Arbre Blanc."),
                ("img", "numenor-temple", "Un immense temple à dôme noir d'où s'élève une fumée, une foule devant", "Le temple de Melkor."),
                ("img", "conseiller", "Sauron murmure à l'oreille du roi de Númenor dans une salle sombre", "Sauron, conseiller d'Ar-Pharazôn."),
            ]),
            ("L'engloutissement", [
                "En 3319, Ar-Pharazôn lance la plus grande flotte jamais vue vers les Terres Immortelles et débarque sur le rivage de Valinor. Les Valar renoncent à gouverner le monde et en appellent à Ilúvatar. La mer s'ouvre, la flotte est engloutie, et Númenor sombre sous une vague immense. Le monde devient rond, et le chemin vers l'Ouest se ferme aux Hommes.",
                ("img", "numenor-grand-armement", "Une immense flotte de navires noirs sous un ciel rouge", "Le Grand Armement d'Ar-Pharazôn."),
                ("img", "engloutissement", "Une vague géante engloutit une cité de tours blanches", "La chute de Númenor, l'Akallabêth."),
                "Neuf navires de Fidèles échappent à la catastrophe, menés par Élendil et ses fils Isildur et Anárion. Ils fondent en Terre du Milieu les royaumes d'Arnor et de Gondor. Sauron perd dans le naufrage son apparence séduisante et rentre au Mordor. La suite est dans <a href=\"/histoires/sauron/\">la chronique de Sauron</a>.",
                ("img", "numenor-neuf-navires", "Neuf navires ballottés par la tempête, un homme debout à la proue", "Les neuf navires d'Élendil."),
            ]),
        ],
        "faq": [
            ("Númenor est-elle inspirée de l'Atlantide ?", "Oui, Tolkien l'a dit lui-même : Númenor est sa version de la légende de l'Atlantide. Son nom elfique de l'île engloutie, Atalantë, signifie « la Chute »."),
            ("Quel est le lien entre Númenor et Aragorn ?", "Aragorn descend d'Élendil, chef des Fidèles qui échappèrent au naufrage, et, par lui, d'Elros, le premier roi de Númenor. C'est pourquoi il vit plus longtemps que les autres Hommes."),
            ("Pourquoi Númenor a-t-elle été détruite ?", "Parce que le roi Ar-Pharazôn, poussé par Sauron, a violé l'interdit des Valar et envahi les Terres Immortelles pour conquérir l'immortalité."),
            ("Où lire l'histoire de Númenor ?", "Dans « Akallabêth », la quatrième partie du <i>Silmarillion</i>, dans <i>Contes et légendes inachevés</i> (description de l'île et liste des rois) et dans l'appendice A du <i>Seigneur des Anneaux</i>."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "« Akallabêth », la chute de Númenor."),
                  ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "La géographie de l'île et ses rois.")],
        "sources": "Le Silmarillion, « Akallabêth » ; Contes et légendes inachevés, deuxième partie ; Le Seigneur des Anneaux, appendice A.",
        "related": ["sauron", "anneaux-de-pouvoir", "morgoth"],
    },
]

# Glossaire : (terme, définition, lien interne ou None, image du dossier lore ou None)
GLOSSAIRE = [
    ("Âges", "Les grandes époques de l'histoire d'Arda : les Années des Arbres, puis le Premier, le Second et le Troisième Âge. <i>Le Seigneur des Anneaux</i> se termine à la fin du Troisième.", "/chronologie-des-ages/", None),
    ("Ainur", "Les esprits créés par Ilúvatar avant le monde, qui l'ont chanté dans la Grande Musique. Les plus puissants sont les Valar, les autres les Maiar.", None, None),
    ("Alqualondë", "Le port des Teleri à Valinor. Fëanor y massacre les marins pour voler leurs navires : le premier meurtre entre Elfes.", "/glossaire/feanor/", "alqualonde"),
    ("Angband", "La forteresse de fer de Morgoth, au nord du Beleriand, sous les pics du Thangorodrim.", "/glossaire/morgoth/", "angband"),
    ("Annatar", "« Le Seigneur des Dons » : le nom et l'apparence lumineuse que prend Sauron pour tromper les forgerons d'Eregion.", "/glossaire/anneaux-de-pouvoir/", "annatar"),
    ("Anneau Unique", "L'anneau forgé par Sauron dans la Montagne du Destin pour dominer les autres Anneaux de Pouvoir. Détruit en 3019 du Troisième Âge.", "/glossaire/anneaux-de-pouvoir/", "anneau-unique"),
    ("Anneaux de Pouvoir", "Les vingt anneaux du Second Âge : trois pour les Elfes, sept pour les Nains, neuf pour les Hommes, et l'Unique.", "/glossaire/anneaux-de-pouvoir/", "trois-anneaux"),
    ("Arda", "Le nom elfique du monde, la Terre, dont la Terre du Milieu n'est qu'une partie.", None, None),
    ("Balrog", "Un Maia de feu passé au service de Morgoth. Gandalf en affronte un dans la Moria ; Fëanor meurt sous leurs coups.", None, None),
    ("Beleriand", "La région à l'ouest de la Terre du Milieu où se déroulent les légendes du Premier Âge. Elle est engloutie à la fin de cet Âge.", "/histoires/les-enfants-de-hurin/", None),
    ("Celebrimbor", "Seigneur des forgerons d'Eregion, petit-fils de Fëanor. Il forge les Trois Anneaux des Elfes.", "/personnages/celebrimbor/", "forges"),
    ("Deux Arbres", "Telperion l'argenté et Laurelin le doré, qui éclairaient Valinor avant le Soleil et la Lune. Détruits par Morgoth et Ungoliant.", "/glossaire/silmarils/", "morgoth-arbres"),
    ("Doriath", "Le royaume caché des Elfes de Thingol et Melian, protégé par une ceinture d'enchantement. Patrie de Lúthien.", "/histoires/beren-et-luthien/", None),
    ("Edain", "Les Hommes amis des Elfes, qui combattirent Morgoth au Premier Âge. Leurs descendants reçoivent Númenor.", "/glossaire/numenor/", None),
    ("Eregion", "Le pays des forgerons elfes, à l'ouest des Monts Brumeux, où furent forgés les Anneaux de Pouvoir.", "/glossaire/anneaux-de-pouvoir/", None),
    ("Eru Ilúvatar", "Le créateur, le Dieu unique de l'univers de Tolkien.", None, None),
    ("Fëanor", "Le plus grand artisan des Elfes, créateur des Silmarils, dont le serment entraîne les Noldor dans le malheur.", "/glossaire/feanor/", "feanor-serment"),
    ("Galadriel", "Princesse des Noldor, née à Valinor, Dame de la Lórien et porteuse de Nenya.", "/histoires/galadriel/", None),
    ("Gollum", "Sméagol, du peuple des Forts, transformé par l'Anneau Unique qu'il garde près de cinq cents ans.", "/histoires/gollum/", None),
    ("Helcaraxë", "Les Glaces Broyées, détroit gelé au nord, que traversent à pied Fingolfin et Galadriel après la trahison de Fëanor.", "/histoires/galadriel/", None),
    ("Istari", "Les cinq magiciens envoyés par les Valar au Troisième Âge pour s'opposer à Sauron, dont Gandalf et Saroumane.", None, None),
    ("Maiar", "Les esprits moins puissants que les Valar. Sauron, Gandalf, Melian et les Balrogs sont des Maiar.", None, None),
    ("Mordor", "Le pays de Sauron, au sud-est de la Terre du Milieu, avec la tour de Barad-dûr et la Montagne du Destin.", "/histoires/sauron/", None),
    ("Morgoth", "Melkor, le plus puissant des Ainur devenu le premier Seigneur des Ténèbres. Sauron fut son lieutenant.", "/glossaire/morgoth/", "morgoth-silmarils"),
    ("Nazgûl", "Les neuf Spectres de l'Anneau, rois humains asservis par les anneaux que leur offrit Sauron.", "/glossaire/anneaux-de-pouvoir/", "neuf-rois"),
    ("Noldor", "Le peuple elfe des savants et des artisans, celui de Fëanor et de Galadriel, qui se révolte et quitte Valinor.", "/glossaire/feanor/", None),
    ("Númenor", "L'île offerte aux Hommes au Second Âge, engloutie en 3319 après que son roi, conseillé par Sauron, a attaqué les Valar.", "/glossaire/numenor/", "engloutissement"),
    ("Silmarils", "Les trois joyaux de Fëanor qui enferment la lumière des Deux Arbres. Ils donnent son nom au <i>Silmarillion</i>.", "/glossaire/silmarils/", "feanor-silmarils"),
    ("Sauron", "Mairon, un Maia serviteur d'Aulë, devenu lieutenant de Morgoth puis Seigneur des Ténèbres et forgeur de l'Anneau Unique.", "/histoires/sauron/", None),
    ("Terre du Milieu", "Le continent où vivent les Elfes restés à l'est, les Hommes, les Nains et les Hobbits, entre la mer de l'Ouest et les terres inconnues.", None, None),
    ("Thingol", "Roi des Elfes de Doriath, époux de la Maia Melian et père de Lúthien.", "/histoires/beren-et-luthien/", None),
    ("Valar", "Les quatorze Ainur les plus puissants, venus façonner et gouverner le monde. On les appelle parfois les dieux.", None, None),
    ("Valinor", "Le pays des Valar, à l'extrême ouest, au-delà de la mer : les Terres Immortelles.", None, None),
]

CHRONO = [
    ("Les Années des Arbres", "Avant le Soleil et la Lune", [
        ("—", "Ilúvatar crée les Ainur ; Melkor sème la discorde dans leur Musique.", "/glossaire/morgoth/"),
        ("—", "Melkor détruit les Deux Lampes. Les Valar plantent les Deux Arbres à Valinor.", "/glossaire/morgoth/"),
        ("—", "Éveil des Elfes sous les étoiles de Varda ; Finwë conduit les Noldor vers Valinor.", "/personnages/finwe/"),
        ("—", "Fëanor crée les Silmarils.", "/glossaire/silmarils/"),
        ("—", "Morgoth et Ungoliant détruisent les Arbres ; vol des Silmarils, serment de Fëanor, fuite des Noldor.", "/glossaire/feanor/"),
    ]),
    ("Le Premier Âge", "Environ 590 ans : la guerre contre Morgoth", [
        ("1", "Premier lever du Soleil. Éveil des Hommes. Fingolfin et Galadriel arrivent par la glace du Helcaraxë.", "/personnages/fingolfin/"),
        ("455", "Bataille de la Flamme Soudaine : Morgoth brise le siège d'Angband.", "/glossaire/morgoth/"),
        ("456", "Fingolfin défie Morgoth en duel et meurt devant Angband.", "/personnages/fingolfin/"),
        ("vers 466", "Beren et Lúthien arrachent un Silmaril à la couronne de Morgoth.", "/histoires/beren-et-luthien/"),
        ("472", "Bataille des Larmes Innombrables ; Húrin est capturé et maudit par Morgoth.", "/histoires/les-enfants-de-hurin/"),
        ("501", "Mort de Túrin et de Nienor.", "/histoires/les-enfants-de-hurin/"),
        ("510", "Chute de Gondolin ; Idril, Tuor et Eärendil s'échappent.", "/glossaire/gondolin/"),
        ("fin de l'Âge", "Eärendil atteint Valinor ; Guerre de la Colère, Morgoth jeté dans le Vide, le Beleriand englouti.", "/glossaire/earendil/"),
    ]),
    ("Le Second Âge", "3 441 ans : Númenor et les Anneaux", [
        ("32", "Les Edain s'installent à Númenor ; Elros en devient le premier roi.", "/personnages/elros/"),
        ("vers 1200", "Sauron, sous le nom d'Annatar, se présente aux forgerons d'Eregion.", "/glossaire/anneaux-de-pouvoir/"),
        ("vers 1600", "Sauron forge l'Anneau Unique ; les Elfes retirent leurs anneaux.", "/glossaire/anneaux-de-pouvoir/"),
        ("1697", "Destruction de l'Eregion, mort de Celebrimbor ; Elrond fonde Fondcombe.", "/personnages/celebrimbor/"),
        ("3262", "Ar-Pharazôn emmène Sauron captif à Númenor.", "/glossaire/numenor/"),
        ("3319", "Chute de Númenor ; Élendil et ses fils gagnent la Terre du Milieu et fondent l'Arnor et le Gondor l'année suivante.", "/glossaire/numenor/"),
        ("3441", "La Dernière Alliance renverse Sauron ; Isildur prend l'Anneau.", "/glossaire/derniere-alliance/"),
    ]),
    ("Le Troisième Âge", "3 021 ans : jusqu'à la Guerre de l'Anneau", [
        ("2", "Isildur est tué aux Champs aux Iris ; l'Anneau se perd dans l'Anduin.", "/glossaire/derniere-alliance/"),
        ("vers 1000", "Arrivée des Istari, dont Gandalf et Saroumane.", "/glossaire/gandalf/"),
        ("vers 2463", "Déagol trouve l'Anneau ; Sméagol le tue.", "/histoires/gollum/"),
        ("2941", "Bilbon trouve l'Anneau sous les Monts Brumeux (<i>Le Hobbit</i>).", "/histoires/gollum/"),
        ("3018", "Frodon quitte la Comté avec l'Anneau ; Conseil d'Elrond à Fondcombe.", "/personnages/elrond/"),
        ("3019", "Le 25 mars, l'Anneau est détruit dans la Montagne du Destin.", "/histoires/gollum/"),
        ("3021", "Frodon, Bilbon, Gandalf, Elrond et Galadriel partent vers l'Ouest : début du Quatrième Âge.", "/histoires/galadriel/"),
    ]),
]

CHRONO_FAQ = [
    ("Combien de temps dure chaque Âge chez Tolkien ?", "Le Premier Âge dure environ 590 ans, le Second Âge 3 441 ans et le Troisième Âge 3 021 ans. Avant le Premier Âge viennent les Années des Arbres, d'une durée immense."),
    ("En quelle année se passe Le Seigneur des Anneaux ?", "Aux années 3018 et 3019 du Troisième Âge. Le Hobbit se déroule en 2941, soixante-dix-sept ans plus tôt."),
    ("Quand se passe Le Silmarillion ?", "Pour l'essentiel aux Années des Arbres et au Premier Âge. Ses dernières parties racontent aussi la chute de Númenor (Second Âge) et l'histoire des Anneaux jusqu'à la fin du Troisième Âge."),
    ("Quand se passe la série Les Anneaux de Pouvoir ?", "Au Second Âge, l'époque de Númenor et de la forge des Anneaux. La série en condense la chronologie, qui s'étend dans les livres sur plus de trois mille ans."),
]

FICHES += [
    {
        "slug": "nazgul", "name": "Les Nazgûl", "kicker": "Les Spectres de l'Anneau",
        "h1_sub": "qui sont les Neuf Cavaliers Noirs ?",
        "seo_title": "Les Nazgûl : qui sont les Neuf Cavaliers Noirs de Tolkien ?",
        "description": "Qui sont les Nazgûl selon Tolkien : neuf rois des Hommes asservis par les anneaux de Sauron, le Roi-Sorcier d'Angmar, Minas Morgul, la traque de Frodon et leur fin.",
        "lede": "Neuf rois des Hommes ont accepté un cadeau de Sauron. Ils ont obtenu la vie sans fin, et perdu tout le reste. Les voici, devenus ses serviteurs les plus terribles.",
        "hero": "nazgul-miniature", "hero_alt": "Le Roi-Sorcier encapuchonné, couronne sur la tête, lève une épée devant un ciel de feu",
        "essentiel": [
            "Les Nazgûl, ou Spectres de l'Anneau, sont neuf rois et sorciers humains à qui Sauron a offert les Neuf Anneaux au Second Âge.",
            "Les anneaux leur donnent une vie sans fin, puis les rendent invisibles et entièrement soumis à l'Anneau Unique.",
            "Leur chef, le Roi-Sorcier d'Angmar, détruit le royaume d'Arnor au Troisième Âge, puis prend Minas Ithil, qui devient Minas Morgul.",
            "En 3018, ils traquent Frodon jusqu'au Gué de Bruinen. Le Roi-Sorcier est tué par Éowyn et Merry ; les autres périssent quand l'Anneau est détruit.",
        ],
        "sections": [
            ("Neuf rois des Hommes", [
                "Après la forge de l'Anneau Unique, Sauron distribue les Neuf Anneaux à des hommes puissants : des rois, des sorciers, des guerriers, dont trois seigneurs de Númenor. Ils deviennent riches et redoutés. Mais leurs anneaux les consument lentement.",
                ("img", "nazgul-neuf-rois", "Un seigneur encapuchonné, de dos, tend un anneau d'or à neuf rois couronnés", "Les Neuf Anneaux offerts aux rois des Hommes."),
                "Un à un, ils deviennent invisibles, sauf aux yeux de ceux qui portent un anneau, et entrent dans le monde des ombres. Vers l'an 2251 du Second Âge, on les voit apparaître pour la première fois : les Úlairi, les Spectres de l'Anneau. Leur volonté n'est plus que celle de Sauron.",
                ("img", "nazgul-spectres", "Neuf rois couronnés qui s'effacent en ombres grises dans le brouillard", "Les rois deviennent des spectres."),
            ]),
            ("Le Roi-Sorcier d'Angmar", [
                "Le plus grand des Neuf, le Roi-Sorcier, fonde vers l'an 1300 du Troisième Âge le royaume d'Angmar, au nord des Monts Brumeux. Pendant des siècles, il fait la guerre aux héritiers d'Élendil, jusqu'à détruire en 1974 le dernier royaume du Nord, l'Arthedain.",
                ("img", "nazgul-angmar", "Une forteresse noire aux bannières sombres dans des montagnes enneigées", "L'Angmar, royaume du Roi-Sorcier."),
                "L'année suivante, l'armée du Gondor et les Elfes l'écrasent à la bataille de Fornost. L'Elfe Glorfindel prédit alors que le Roi-Sorcier ne tombera pas de la main d'un homme. Il s'enfuit vers le sud.",
                ("img", "nazgul-fornost", "Un seigneur elfe à cheval blanc charge un cavalier noir qui s'enfuit", "Glorfindel à la bataille de Fornost."),
                "En 2002, les Nazgûl prennent la cité gondorienne de Minas Ithil. Elle devient Minas Morgul, la Tour de la Sorcellerie, d'où le Roi-Sorcier menacera le Gondor pendant plus de mille ans.",
                ("img", "nazgul-minas-morgul", "Une cité fantomatique éclairée d'une lumière verte, une armée sur son pont", "Minas Morgul."),
            ]),
            ("La traque de l'Anneau", [
                "En 3018, Sauron apprend de Gollum que l'Anneau est chez un « Sacquet », dans la Comté. Il envoie les Neuf, vêtus de noir et montés sur des chevaux noirs. Ils arrivent dans la Comté le jour même où Frodon la quitte.",
                ("img", "nazgul-cavalier-comte", "Trois hobbits couchés dans l'herbe derrière un arbre, un cavalier noir arrêté sur le chemin", "Un Cavalier Noir dans la Comté."),
                "Au Mont Venteux, le Roi-Sorcier frappe Frodon d'une lame de Morgul, dont un éclat cherche son cœur. Au Gué de Bruinen, les Neuf sont emportés par une crue qu'Elrond déchaîne, ornée de chevaux d'écume blanche. Ils perdent leurs montures et doivent retourner au Mordor.",
                ("img", "nazgul-mont-venteux", "Des spectres armés d'épées encerclent des hobbits sur une colline en ruine", "L'attaque du Mont Venteux."),
                ("img", "nazgul-gue", "Une crue de vagues en forme de chevaux blancs emporte neuf cavaliers noirs", "Le Gué de Bruinen."),
            ]),
            ("La fin des Neuf", [
                "Pendant la Guerre de l'Anneau, les Nazgûl reviennent montés sur des bêtes ailées. Devant Minas Tirith, le Roi-Sorcier affronte Éowyn, nièce du roi Théoden, déguisée en guerrier. Merry le frappe d'une lame ancienne forgée contre Angmar, et Éowyn l'achève : ce n'est pas un homme qui le tue, mais une femme et un hobbit.",
                ("img", "nazgul-eowyn", "Une guerrière blonde au bouclier orné d'un cheval blanc fait face au Roi-Sorcier, un hobbit armé d'une dague à ses côtés", "Éowyn et Merry face au Roi-Sorcier."),
                "Le 25 mars 3019, quand l'Anneau tombe dans le feu, les huit derniers Nazgûl volent vers la Montagne du Destin. Ils sont pris dans l'éruption et disparaissent pour toujours.",
                ("img", "nazgul-fin", "Des bêtes ailées en flammes tombent au-dessus d'un volcan en éruption", "La fin des Nazgûl."),
            ]),
        ],
        "faq": [
            ("Qui sont les Nazgûl ?", "Neuf hommes, rois et sorciers, à qui Sauron a donné les Neuf Anneaux au Second Âge. Devenus invisibles et immortels, ils sont ses serviteurs les plus puissants, aussi appelés Spectres de l'Anneau ou Cavaliers Noirs."),
            ("Que veut dire Nazgûl ?", "« Spectre de l'Anneau » en Noir Parler, la langue créée par Sauron."),
            ("Qui est le chef des Nazgûl ?", "Le Roi-Sorcier d'Angmar, aussi appelé le Seigneur des Nazgûl. Son second est Khamûl, l'Oriental, qui tient Dol Guldur."),
            ("Qui tue le Roi-Sorcier ?", "Éowyn, aidée de Merry, à la bataille des Champs du Pelennor. La lame de Merry, forgée autrefois en Arnor contre Angmar, rompt le sortilège qui protège le Roi-Sorcier."),
            ("Les Nazgûl ont-ils un nom ?", "Tolkien n'en nomme que deux : le Roi-Sorcier et Khamûl. Les sept autres restent anonymes."),
        ],
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "La traque de Frodon et la bataille du Pelennor."),
                  ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "« La traque de l'Anneau » : les Nazgûl dans la Comté.")],
        "sources": "Le Silmarillion, « Les Anneaux de Pouvoir et le Troisième Âge » ; Le Seigneur des Anneaux et l'appendice A ; Contes et légendes inachevés, « La traque de l'Anneau ».",
        "related": ["anneaux-de-pouvoir", "sauron", "gandalf"],
    },
    {
        "slug": "gandalf", "name": "Gandalf", "kicker": "L'un des cinq Istari",
        "h1_sub": "qui est vraiment le magicien gris ?",
        "seo_title": "Gandalf : qui est-il vraiment ? Olórin, l'Istar et l'Anneau de Feu (Tolkien)",
        "description": "Qui est Gandalf selon Tolkien : Olórin le Maia, l'un des cinq Istari, porteur de Narya, l'Anneau de Feu, son combat contre Sauron, sa mort dans la Moria et son retour en Gandalf le Blanc.",
        "lede": "Un vieil homme au chapeau pointu, qui arrive toujours au bon moment. En réalité, un esprit plus ancien que le soleil, envoyé pour réveiller le courage de ceux qui résistent à Sauron.",
        "hero": "gandalf-miniature", "hero_alt": "Gandalf au chapeau pointu tient un bâton lumineux devant des flammes",
        "essentiel": [
            "Gandalf est un Maia, un esprit de la création, nommé Olórin à Valinor. Il est l'un des cinq Istari, les magiciens envoyés en Terre du Milieu vers l'an 1000 du Troisième Âge.",
            "Le marin elfe Círdan lui confie Narya, l'Anneau de Feu, l'un des Trois Anneaux des Elfes.",
            "Il découvre le retour de Sauron à Dol Guldur, envoie Bilbon dans l'aventure du <i>Hobbit</i>, puis guide la Communauté de l'Anneau.",
            "Il meurt en combattant un Balrog dans la Moria et revient en Gandalf le Blanc. Il part vers l'Ouest en 3021, sa mission accomplie.",
        ],
        "sections": [
            ("Olórin", [
                "À Valinor, Gandalf s'appelait Olórin. Il vivait dans les jardins de Lórien, le Vala des rêves, et rendait souvent visite à Nienna, qui lui a appris la pitié. Il était le plus sage des Maiar, mais aussi l'un des plus humbles.",
                ("img", "gandalf-olorin", "Un jeune homme encapuchonné dans un jardin lumineux plein de cascades", "Olórin dans les jardins de Lórien."),
            ]),
            ("Les cinq Istari", [
                "Vers l'an 1000 du Troisième Âge, les Valar envoient en Terre du Milieu cinq messagers, les Istari, sous l'apparence de vieillards. Ils ne doivent pas dominer les peuples par la force, mais les aider à résister à Sauron. Olórin hésite : il craint Sauron. Il part pourtant.",
                "Il y a Saroumane le Blanc, chef de l'ordre, Radagast le Brun, ami des bêtes et des oiseaux, et deux magiciens bleus qui partent vers l'Est et dont on n'entend plus parler. Gandalf arrive le dernier. À son débarquement aux Havres Gris, Círdan lui remet Narya, l'Anneau de Feu, au grand dépit de Saroumane.",
                ("img", "saroumane-anneau-feu", "Un vieil elfe barbu tend un anneau à pierre rouge à un magicien en gris", "Círdan confie Narya à Gandalf."),
                ("img", "gandalf-radagast", "Un magicien brun assis dans une forêt entouré d'animaux", "Radagast le Brun."),
                ("img", "gandalf-bleus", "Deux magiciens en bleu s'éloignent vers un soleil rouge à l'est", "Les deux magiciens bleus partent vers l'Est."),
            ]),
            ("Mithrandir, le Pèlerin Gris", [
                "Pendant deux mille ans, Gandalf voyage sans cesse, sans royaume ni maison. Les Elfes l'appellent Mithrandir, le Pèlerin Gris. Il entre deux fois dans la forteresse de Dol Guldur pour découvrir qui est le Nécromancien. La seconde fois, en 2850, il en a la certitude : c'est Sauron.",
                ("img", "gandalf-dol-guldur", "Un magicien entre dans une forteresse en ruine baignée de lumière verte", "Gandalf à Dol Guldur."),
                "En 2941, il pousse Bilbon dans l'aventure du <i>Hobbit</i>. Soixante-dix-sept ans plus tard, il comprend que l'anneau de Bilbon est l'Anneau Unique, grâce à ce que lui apprend Gollum. Son histoire est dans <a href=\"/histoires/gollum/\">notre récit de Gollum</a>. Il envoie Frodon vers Fondcombe, et affronte seul les Neuf au Mont Venteux.",
                ("img", "gandalf-feux", "Un magicien lance des éclairs contre des cavaliers noirs sur une colline en ruine", "Gandalf contre les Nazgûl au Mont Venteux."),
            ]),
            ("Gandalf le Blanc", [
                "Dans la Moria, sur le pont de Khazad-dûm, Gandalf affronte un Balrog pour sauver la Communauté. Ils tombent ensemble dans l'abîme et combattent jusqu'au sommet d'une montagne, où Gandalf meurt après l'avoir vaincu. Il est renvoyé, plus puissant, en Gandalf le Blanc.",
                ("img", "gandalf-gripoil", "Un magicien blanc chevauche un cheval blanc au galop dans les plaines", "Gandalf le Blanc sur Gripoil."),
                "Il chasse Saroumane de l'ordre, défend Minas Tirith et, seul sur son cheval, tient tête au Roi-Sorcier devant la porte brisée de la cité. En 3021, sa mission accomplie, il embarque aux Havres Gris avec Frodon, Bilbon, Elrond et Galadriel. Ce n'est qu'à ce moment qu'il montre Narya à son doigt.",
                ("img", "gandalf-portes", "Un magicien en blanc à cheval, vu de dos, fait face à un cavalier noir couronné devant une porte brisée", "Gandalf face au Roi-Sorcier, à la porte de Minas Tirith."),
                ("img", "gandalf-havres", "Trois hobbits sur un quai regardent des voyageurs embarquer sur un navire blanc au coucher du soleil", "Le départ des Havres Gris."),
            ]),
        ],
        "faq": [
            ("Qui est vraiment Gandalf ?", "Un Maia nommé Olórin, un esprit de la création venu des Terres Immortelles. Il a pris la forme d'un vieil homme pour aider les peuples de la Terre du Milieu à résister à Sauron."),
            ("Combien y a-t-il de magiciens chez Tolkien ?", "Cinq Istari : Saroumane le Blanc, Gandalf le Gris, Radagast le Brun et les deux magiciens bleus, Alatar et Pallando, partis vers l'Est."),
            ("Gandalf porte-t-il un anneau ?", "Oui, Narya, l'Anneau de Feu, l'un des Trois Anneaux des Elfes. Círdan le lui a donné à son arrivée en Terre du Milieu."),
            ("Pourquoi Gandalf devient-il blanc ?", "Après sa mort face au Balrog, il est renvoyé en Terre du Milieu avec plus de pouvoir, pour prendre la place que Saroumane a trahie à la tête de l'ordre."),
            ("Quel âge a Gandalf ?", "En tant que Maia, il existe depuis avant la création du monde. Il a passé environ deux mille ans en Terre du Milieu, de l'an 1000 du Troisième Âge à son départ en 3021."),
        ],
        "books": [("Le Hobbit", "le+hobbit+tolkien", "Gandalf lance Bilbon dans l'aventure."),
                  ("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "De la Comté aux Havres Gris."),
                  ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "« Les Istari » : l'origine des magiciens.")],
        "sources": "Le Seigneur des Anneaux ; Le Silmarillion, « Valaquenta » et « Les Anneaux de Pouvoir et le Troisième Âge » ; Contes et légendes inachevés, « Les Istari ».",
        "related": ["saroumane", "anneaux-de-pouvoir", "nazgul"],
    },
    {
        "slug": "saroumane", "name": "Saroumane", "kicker": "L'un des cinq Istari",
        "h1_sub": "comment le chef des magiciens a trahi",
        "seo_title": "Saroumane : comment le chef des magiciens a trahi (Tolkien)",
        "description": "L'histoire de Saroumane selon Tolkien : chef des Istari et du Conseil Blanc, seigneur d'Orthanc, piégé par le palantír, traître à Gandalf, vaincu par les Ents, et sa fin misérable dans la Comté.",
        "lede": "Le plus grand des magiciens, envoyé pour combattre Sauron. Il a voulu l'Anneau pour lui-même, et il a fini sous les coups de son propre serviteur, sur le seuil d'un trou de hobbit.",
        "hero": "saroumane-miniature", "hero_alt": "Saroumane, longue barbe blanche, robe aux couleurs changeantes, un bâton de bois à la main",
        "essentiel": [
            "Saroumane est un Maia, Curunír de son nom elfique, chef des cinq Istari envoyés pour s'opposer à Sauron au Troisième Âge.",
            "Il dirige le Conseil Blanc et s'installe dans la tour d'Orthanc, en Isengard. Par le palantír de la tour, il tombe sous l'emprise de Sauron.",
            "Il cherche l'Anneau pour lui-même, emprisonne Gandalf et lève une armée d'Uruk-hai. Les Ents détruisent l'Isengard, et Gandalf brise son bâton.",
            "Réfugié dans la Comté, il la ravage, puis il est tué par son serviteur Gríma Langue de Serpent.",
        ],
        "sections": [
            ("Le chef de l'ordre", [
                "Saroumane arrive le premier des Istari, vers l'an 1000 du Troisième Âge, vêtu de blanc. Il vient du peuple d'Aulë le forgeron, comme Sauron autrefois. Il est le plus savant des magiciens, et le plus fier.",
                ("img", "saroumane-arrivee", "Cinq magiciens, un en blanc, un en gris, un en brun et deux en bleu, débarquent devant un elfe barbu", "L'arrivée des Istari aux Havres Gris."),
                "Quand le Conseil Blanc se réunit en 2463 pour lutter contre l'ombre, c'est lui qu'on choisit pour le présider, contre l'avis de Galadriel, qui aurait préféré Gandalf.",
                ("img", "saroumane-conseil", "Un magicien blanc debout parle devant des seigneurs elfes assis autour d'une table", "Saroumane préside le Conseil Blanc."),
            ]),
            ("Orthanc et le palantír", [
                "En 2759, l'intendant du Gondor lui confie les clés d'Orthanc, la tour noire de l'Isengard. Saroumane étudie l'art des Anneaux, et cherche en secret l'Anneau Unique près des Champs aux Iris. Il découvre dans la tour un palantír, une pierre de vision des anciens rois.",
                ("img", "saroumane-orthanc", "Un magicien blanc regarde une tour noire au milieu d'une vallée verdoyante", "Orthanc, au cœur de l'Isengard."),
                "Par cette pierre, il veut espionner Sauron. Mais Sauron possède une autre pierre et il est le plus fort : Saroumane croit rester libre, et il devient peu à peu son instrument.",
                ("img", "saroumane-palantir", "Un magicien penché sur un globe sombre où brille un œil de feu", "Le palantír d'Orthanc."),
            ]),
            ("La trahison", [
                "Saroumane abat les arbres de l'Isengard pour nourrir ses forges et lève une armée d'Orques et d'Uruk-hai. En 3018, Gandalf vient lui demander conseil. Saroumane lui propose de s'allier au pouvoir qui monte. Gandalf refuse : il est enfermé au sommet d'Orthanc, d'où l'aigle Gwaihir finit par le sauver.",
                ("img", "saroumane-isengard", "Un magicien blanc contemple une vallée transformée en forges fumantes autour d'une tour", "L'Isengard devenu forge de guerre."),
                ("img", "saroumane-gandalf-prisonnier", "Un aigle gigantesque descend vers un magicien en gris seul au sommet d'une tour noire", "Gandalf prisonnier d'Orthanc."),
                "Pendant que son armée attaque le Rohan au Gouffre de Helm, les Ents, menés par Sylvebarbe, détruisent l'Isengard et le noient sous les eaux de l'Isen. Enfermé dans sa tour, Saroumane refuse la dernière chance que lui offre Gandalf, qui brise son bâton et le chasse de l'ordre.",
                ("img", "saroumane-ents", "Des arbres géants marchent et détruisent les murs de l'Isengard inondé", "Les Ents détruisent l'Isengard."),
                ("img", "saroumane-baton-brise", "Un magicien blanc tend la main vers un autre au balcon d'une tour", "Gandalf brise le bâton de Saroumane."),
            ]),
            ("La fin dans la Comté", [
                "Libéré par les Ents, Saroumane gagne la Comté avant le retour des hobbits. Il y installe des bandits, rase les arbres et construit des ateliers enfumés. Frodon, Sam, Merry et Pippin soulèvent les hobbits et le chassent.",
                ("img", "saroumane-comte", "Un magicien appuyé à la porte ronde d'un trou de hobbit, des bandits et une cheminée d'usine", "Saroumane dans la Comté."),
                "Frodon l'épargne. Mais Gríma, son serviteur humilié, lui tranche la gorge devant Cul-de-Sac. Un brouillard gris s'élève de son corps et se tourne vers l'Ouest ; un vent froid le disperse. Il n'y aura pas de retour pour lui.",
                ("img", "saroumane-fin", "Une forme de brume s'élève d'un corps couvert d'un drap devant un trou de hobbit", "La fin de Saroumane."),
            ]),
        ],
        "faq": [
            ("Pourquoi Saroumane a-t-il trahi ?", "Par orgueil et par désir de pouvoir. Il voulait l'Anneau pour imposer l'ordre à sa façon. En utilisant le palantír pour espionner Sauron, il est tombé sous son influence."),
            ("Saroumane est-il plus puissant que Gandalf ?", "Au départ, il est le chef de l'ordre et le plus savant. Mais après son retour en Gandalf le Blanc, Gandalf est plus puissant que lui et peut briser son bâton."),
            ("Qui est Gríma Langue de Serpent ?", "Le conseiller du roi Théoden du Rohan, secrètement au service de Saroumane. Il le suit jusqu'à la Comté, où il finit par le tuer."),
            ("Comment Saroumane meurt-il ?", "Dans la Comté, à la fin du <i>Seigneur des Anneaux</i>, Gríma lui tranche la gorge."),
        ],
        "books": [("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "La trahison, la chute de l'Isengard et le « Nettoyage de la Comté »."),
                  ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "« Les Istari » et « Les palantíri ».")],
        "sources": "Le Seigneur des Anneaux (« Le Conseil d'Elrond », « La Voix de Saroumane », « Le Nettoyage de la Comté », appendice B) ; Contes et légendes inachevés.",
        "related": ["gandalf", "anneaux-de-pouvoir", "sauron"],
    },
    {
        "slug": "derniere-alliance", "name": "La Dernière Alliance", "kicker": "La fin du Second Âge",
        "h1_sub": "des Elfes et des Hommes contre Sauron",
        "seo_title": "La Dernière Alliance des Elfes et des Hommes : la guerre qui vainquit Sauron (Tolkien)",
        "description": "La Dernière Alliance selon Tolkien : Gil-galad et Élendil contre Sauron, la bataille de Dagorlad, le siège de Barad-dûr, le duel final, Isildur et l'Anneau, et le désastre des Champs aux Iris.",
        "lede": "La plus grande armée jamais réunie contre Sauron. Elle a gagné. Et pourtant, un seul refus, au pied de la Montagne du Destin, a tout remis en jeu pour trois mille ans.",
        "hero": "alliance-duel", "hero_alt": "Gil-galad et Élendil affrontent Sauron sur les pentes d'un volcan",
        "essentiel": [
            "La Dernière Alliance unit les Elfes de Gil-galad et les Hommes d'Élendil contre Sauron, à la fin du Second Âge (3430).",
            "Après la victoire de Dagorlad, l'Alliance assiège Barad-dûr pendant sept ans.",
            "En 3441, Sauron sort combattre : il tue Gil-galad et Élendil, mais Isildur lui coupe l'Anneau du doigt. Sauron est vaincu.",
            "Isildur refuse de détruire l'Anneau. Il le perd deux ans plus tard aux Champs aux Iris, où il est tué.",
        ],
        "sections": [
            ("Le pacte", [
                "Après la chute de Númenor, Sauron rentre au Mordor et attaque le jeune royaume de Gondor, fondé par Élendil et ses fils. Élendil et Gil-galad, le Haut-Roi des Elfes, comprennent qu'aucun ne peut le vaincre seul. En 3430 du Second Âge, ils forment la Dernière Alliance des Elfes et des Hommes.",
                ("img", "alliance-pacte", "Un roi humain et un roi elfe se serrent la main devant leurs armées", "Le pacte de Gil-galad et d'Élendil."),
            ]),
            ("Dagorlad et le siège", [
                "En 3434, leur armée affronte celle de Sauron sur la plaine de Dagorlad, devant le Mordor. Toutes les créatures de la Terre du Milieu se battent, d'un côté ou de l'autre, sauf les Elfes. La victoire est à l'Alliance, et la plaine devient les Marais Morts, où les morts brillent encore sous l'eau au temps de Frodon.",
                ("img", "alliance-dagorlad", "Deux immenses armées face à face sur une plaine devant des montagnes en feu", "La bataille de Dagorlad."),
                "L'Alliance entre au Mordor et assiège Barad-dûr, la tour de Sauron. Le siège dure sept ans. Anárion, fils d'Élendil, y est tué par une pierre lancée de la tour.",
                ("img", "alliance-siege", "Un camp militaire et des machines de siège devant une tour noire", "Le siège de Barad-dûr."),
            ]),
            ("Le duel", [
                "En 3441, Sauron sort lui-même combattre sur les pentes de la Montagne du Destin. Il tue Gil-galad et Élendil, dont l'épée Narsil se brise sous lui. Mais Sauron est vaincu à son tour, et Isildur, avec le tronçon de l'épée de son père, lui tranche le doigt qui porte l'Anneau.",
                ("img", "alliance-duel", "Un roi elfe armé d'une lance et un roi des Hommes armé d'une épée face à une silhouette noire et brûlante", "Gil-galad et Élendil face à Sauron."),
                ("img", "alliance-isildur", "Isildur agenouillé, une épée brisée dans une main, l'Anneau dans l'autre", "Isildur prend l'Anneau."),
            ]),
            ("Le refus et les Champs aux Iris", [
                "Elrond et Círdan, présents à ses côtés, le pressent de jeter l'Anneau dans le feu tout proche. Isildur refuse : il le garde en compensation de la mort de son père et de son frère. Sauron n'est pas détruit, seulement privé de son corps et de sa puissance.",
                ("img", "alliance-refus", "Elrond et Círdan face à Isildur, le poing serré contre lui, sur le champ de bataille", "Isildur refuse de détruire l'Anneau."),
                "Deux ans plus tard, en l'an 2 du Troisième Âge, Isildur et ses fils tombent dans une embuscade d'Orques aux Champs aux Iris. Il passe l'Anneau, devient invisible et plonge dans l'Anduin. L'Anneau glisse de son doigt, et les Orques le tuent. L'Anneau reste au fond du fleuve près de deux mille cinq cents ans, jusqu'à ce que Déagol le trouve. La suite est dans <a href=\"/histoires/gollum/\">notre récit de Gollum</a>.",
                ("img", "alliance-iris", "Isildur blessé dans le fleuve, l'Anneau s'éloignant de sa main", "Les Champs aux Iris."),
            ]),
        ],
        "faq": [
            ("Qu'est-ce que la Dernière Alliance ?", "L'union des Elfes de Gil-galad et des Hommes d'Élendil contre Sauron, à la fin du Second Âge. C'est la dernière fois que les Elfes et les Hommes combattent ensemble avec une telle force."),
            ("Qui tue Sauron à la fin du Second Âge ?", "Gil-galad et Élendil le vainquent au prix de leur vie, et Isildur lui coupe l'Anneau du doigt. Sauron perd son corps, mais il n'est pas détruit, puisque l'Anneau existe toujours."),
            ("Pourquoi Isildur n'a-t-il pas détruit l'Anneau ?", "Il l'a gardé comme réparation de la mort de son père et de son frère, et parce que l'Anneau l'avait déjà séduit. Elrond, témoin de la scène, le raconte au Conseil d'Elrond."),
            ("Combien de temps a duré le siège de Barad-dûr ?", "Sept ans, de 3434 à 3441 du Second Âge."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "« Les Anneaux de Pouvoir et le Troisième Âge »."),
                  ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "« Le désastre des Champs aux Iris ».")],
        "sources": "Le Silmarillion, « Les Anneaux de Pouvoir et le Troisième Âge » ; Le Seigneur des Anneaux, « Le Conseil d'Elrond » et appendice B ; Contes et légendes inachevés, « Le désastre des Champs aux Iris ».",
        "related": ["sauron", "anneaux-de-pouvoir", "numenor"],
    },
]

# Sous-titres de H1 des premières fiches
for _f in FICHES:
    _f.setdefault("h1_sub", {
        "morgoth": "le premier Seigneur des Ténèbres",
        "feanor": "le créateur des Silmarils",
        "silmarils": "les joyaux de Fëanor et leur destin",
        "anneaux-de-pouvoir": "combien, qui les a forgés, qui les porte",
        "numenor": "l'île engloutie du Second Âge",
    }.get(_f["slug"], ""))

GLOSSAIRE += [
    ("Gandalf", "Olórin, un Maia, l'un des cinq Istari, porteur de Narya, l'Anneau de Feu.", "/glossaire/gandalf/", "gandalf-miniature"),
    ("Saroumane", "Le chef des Istari, seigneur d'Orthanc, qui trahit pour s'emparer de l'Anneau.", "/glossaire/saroumane/", "saroumane-miniature"),
    ("Dernière Alliance", "L'union des Elfes de Gil-galad et des Hommes d'Élendil qui vainquit Sauron en 3441 du Second Âge.", "/glossaire/derniere-alliance/", "alliance-pacte"),
    ("Isildur", "Fils d'Élendil, qui coupa l'Anneau de la main de Sauron et refusa de le détruire.", "/glossaire/derniere-alliance/", "alliance-isildur"),
    ("Roi-Sorcier", "Le chef des Nazgûl, ancien roi d'Angmar, tué par Éowyn et Merry devant Minas Tirith.", "/glossaire/nazgul/", "nazgul-angmar"),
    ("Orthanc", "La tour noire de l'Isengard, où vit Saroumane.", "/glossaire/saroumane/", "saroumane-orthanc"),
    ("Palantír", "Une pierre de vision des anciens rois. Saroumane et Denethor sont trompés par celles que Sauron contrôle.", "/glossaire/saroumane/", "saroumane-palantir"),
]
# liens mis à jour
GLOSSAIRE[:] = [(t, d, ("/glossaire/nazgul/" if t == "Nazgûl" else ("/glossaire/gandalf/" if t == "Istari" else u)), im) for t, d, u, im in GLOSSAIRE]

FICHES += [
    {
        "slug": "balrogs", "name": "Les Balrogs", "kicker": "Les démons de feu de Morgoth", "h1_sub": "les démons de feu de Morgoth",
        "seo_title": "Les Balrogs : qui sont les démons de feu de Tolkien ?",
        "description": "Qui sont les Balrogs : des Maiar de feu passés à Morgoth, Gothmog, Ecthelion et Glorfindel, le Fléau de Durin dans la Moria, et le combat de Gandalf.",
        "lede": "Des esprits de feu qui ont choisi l'ombre avant même la création du monde. Il en a fallu un seul pour vider la plus grande cité des Nains.",
        "hero": "balrog-miniature", "hero_alt": "Un démon d'ombre à la crinière de flammes brandit une épée ardente devant des elfes",
        "essentiel": [
            "Les Balrogs sont des Maiar, des esprits de feu, séduits par Melkor dès l'origine du monde. Ils deviennent ses guerriers les plus redoutés.",
            "Armés de fouets de flammes et entourés d'ombre, ils tuent Fëanor et le roi Fingon au Premier Âge. Leur seigneur s'appelle Gothmog.",
            "À la chute de Gondolin, Ecthelion tue Gothmog et Glorfindel tue un autre Balrog, chacun au prix de sa vie.",
            "Un Balrog survivant, réveillé dans la Moria, devient le Fléau de Durin. Gandalf l'affronte sur le pont de Khazad-dûm et le tue au sommet d'une montagne.",
        ],
        "sections": [
            ("Des Maiar de feu", [
                "Au commencement, Melkor attire à lui des Maiar, des esprits de rang inférieur aux Valar. Les plus terribles sont des esprits de feu qu'il transforme en démons de terreur : les Valaraukar, que les Elfes appellent Balrogs. Ils sont peu nombreux, mais chacun vaut une armée.",
                ("img", "balrog-maiar", "Un esprit de lumière dorée se transforme en démon de flammes et d'ombre", "Des Maiar de feu deviennent des Balrogs."),
                "Quand Morgoth est attaqué par Ungoliant après la destruction des Arbres, ce sont ses Balrogs qui surgissent des profondeurs pour le sauver. <a href=\"/glossaire/morgoth/\">Lire la fiche Morgoth</a>.",
            ]),
            ("Les guerres du Premier Âge", [
                "Fëanor, poursuivant seul les Orques jusqu'aux portes d'Angband, est encerclé par des Balrogs et mortellement blessé par Gothmog, leur seigneur. Gothmog tue aussi le Haut-Roi Fingon à la Bataille des Larmes Innombrables.",
                ("img", "feanor-balrogs", "Un guerrier elfe encerclé par des démons de feu", "Fëanor face aux Balrogs."),
                "À la chute de Gondolin, en 510, les Balrogs attaquent la cité avec les dragons de Morgoth. Ecthelion de la Fontaine affronte Gothmog et l'entraîne avec lui dans le bassin du roi, où ils se noient tous deux. Pendant la fuite, Glorfindel tue un autre Balrog dans un col de montagne et tombe avec lui. <a href=\"/questions/qui-est-glorfindel/\">Qui est Glorfindel ?</a>",
                ("img", "balrog-ecthelion", "Un guerrier elfe en armure argentée affronte un démon de feu près d'une fontaine", "Ecthelion contre Gothmog, à Gondolin."),
                ("img", "balrog-glorfindel", "Un elfe aux cheveux d'or combat un démon de feu au bord d'un précipice enneigé", "Glorfindel et le Balrog du col de Cirith Thoronath."),
            ]),
            ("Le Fléau de Durin", [
                "La plupart des Balrogs périssent pendant la Guerre de la Colère. Quelques-uns se cachent au plus profond de la terre. Au Troisième Âge, les Nains de la Moria creusent trop profond à la recherche du mithril et réveillent l'un d'eux. Il tue le roi Durin, et les Nains fuient leur cité : on l'appelle le Fléau de Durin.",
                ("img", "balrog-moria", "Des nains effrayés devant une immense silhouette de feu dans les profondeurs de la Moria", "Le Balrog se réveille dans la Moria."),
                "En janvier 3019, la Communauté de l'Anneau traverse la Moria. Sur le pont étroit de Khazad-dûm, Gandalf se dresse face au Balrog pour couvrir la fuite des autres. Le pont se brise, le Balrog tombe et entraîne Gandalf avec lui. Ils combattent jusqu'au sommet du Zirakzigil, où Gandalf le jette à bas avant de mourir. <a href=\"/glossaire/gandalf/\">Lire la fiche Gandalf</a>.",
                ("img", "balrog-pont", "Un magicien en gris se dresse sur un pont étroit face à un démon de feu", "Gandalf sur le pont de Khazad-dûm."),
                ("img", "balrog-sommet", "Un magicien et un démon de feu s'affrontent au sommet d'une montagne enneigée sous l'orage", "Le combat au sommet du Zirakzigil."),
            ]),
        ],
        "faq": [
            ("Qu'est-ce qu'un Balrog ?", "Un Maia de feu, un esprit de la création, passé au service de Morgoth. Les Balrogs sont ses guerriers les plus puissants, armés de fouets de flammes et enveloppés d'ombre."),
            ("Combien y a-t-il de Balrogs ?", "Peu. Dans ses derniers écrits, Tolkien indique qu'ils n'étaient sans doute pas plus de sept, alors que ses premières versions en imaginaient des centaines."),
            ("Les Balrogs ont-ils des ailes ?", "Le texte n'est pas tranché. Voir notre réponse détaillée : <a href=\"/questions/les-balrogs-ont-ils-des-ailes/\">Les Balrogs ont-ils des ailes ?</a>"),
            ("Qui a tué un Balrog ?", "Ecthelion (Gothmog, à Gondolin), Glorfindel (pendant la fuite de Gondolin) et Gandalf (le Fléau de Durin). Tous trois sont morts dans le combat, et Glorfindel comme Gandalf sont revenus."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "Les Balrogs du Premier Âge."),
                  ("La Chute de Gondolin", "la+chute+de+gondolin+tolkien", "Ecthelion et Glorfindel face aux Balrogs."),
                  ("Le Seigneur des Anneaux", "le+seigneur+des+anneaux+tolkien+livre", "Le pont de Khazad-dûm.")],
        "sources": "Le Silmarillion ; La Chute de Gondolin ; Le Seigneur des Anneaux (« Le pont de Khazad-dûm », « Le Cavalier blanc ») ; Morgoth's Ring.",
        "related": ["gandalf", "morgoth", "gondolin"],
    },
    {
        "slug": "gondolin", "name": "Gondolin", "kicker": "La cité cachée du Premier Âge", "h1_sub": "la cité cachée et sa chute",
        "seo_title": "Gondolin : l'histoire de la cité cachée et de sa chute (Tolkien)",
        "description": "L'histoire de Gondolin : la cité cachée de Turgon, l'arrivée de Tuor, la trahison de Maeglin, l'assaut des dragons et des Balrogs et la fuite d'Idril et d'Eärendil.",
        "lede": "La plus belle cité des Elfes en Terre du Milieu, cachée pendant près de quatre siècles dans un cercle de montagnes. Il a suffi d'un traître pour que Morgoth la trouve.",
        "hero": "gondolin-miniature", "hero_alt": "Une cité blanche en flammes dans la nuit",
        "essentiel": [
            "Gondolin est la cité cachée du roi elfe Turgon, fils de Fingolfin, bâtie sur les conseils d'Ulmo dans une vallée entourée de montagnes.",
            "Pendant près de quatre cents ans, Morgoth ignore où elle se trouve. Tuor, un Homme envoyé par Ulmo, y arrive et épouse Idril, la fille du roi. Leur fils est Eärendil.",
            "Maeglin, neveu du roi, jaloux de Tuor, est capturé par Morgoth et lui révèle l'emplacement de la cité.",
            "En 510 du Premier Âge, Gondolin tombe sous l'assaut des dragons et des Balrogs. Idril, Tuor et Eärendil s'échappent par un passage secret.",
        ],
        "sections": [
            ("La cité cachée", [
                "Le Vala Ulmo guide Turgon jusqu'à la vallée de Tumladen, encerclée de montagnes. Turgon y bâtit en secret une cité de pierre blanche, sur le modèle de Tirion, la ville des Elfes à Valinor. Personne ne peut y entrer, et personne n'a le droit d'en sortir.",
                ("img", "gondolin-cite-cachee", "Une cité blanche aux tours élancées au milieu d'une vallée verte entourée de montagnes", "Gondolin, dans la vallée de Tumladen."),
            ]),
            ("Tuor et Idril", [
                "Ulmo envoie à Gondolin un Homme, Tuor, cousin de Túrin, pour avertir Turgon que la cité est condamnée. Turgon refuse de partir, mais accueille Tuor, qui épouse sa fille Idril. Leur fils Eärendil naît dans la cité. <a href=\"/genealogie/elrond-et-aragorn/\">Voir l'arbre généalogique d'Eärendil</a>.",
                ("img", "gondolin-tuor", "Un homme aux cheveux blonds et une elfe voilée se tiennent les mains lors de leur mariage", "Le mariage de Tuor et d'Idril."),
            ]),
            ("La trahison de Maeglin", [
                "Maeglin, fils d'Aredhel, la sœur du roi, aime Idril sans espoir et hait Tuor. Capturé par les Orques alors qu'il sort de la cité, il est conduit devant Morgoth et achète sa vie en révélant le chemin de Gondolin. Il rentre comme si de rien n'était.",
                ("img", "gondolin-maeglin", "Un elfe aux cheveux noirs, ligoté, emmené par des orques loin d'une cité blanche", "Maeglin capturé par les Orques."),
            ]),
            ("La chute", [
                "En 510, une nuit de fête, Morgoth lance sur Gondolin des dragons de feu et des créatures de fer, menés par des Balrogs. La cité brûle. Ecthelion tue Gothmog, le seigneur des Balrogs, et meurt avec lui ; Turgon meurt dans sa tour. <a href=\"/glossaire/balrogs/\">Lire la fiche des Balrogs</a>.",
                ("img", "gondolin-dragons-fer", "Un dragon de feu sans ailes brise le rempart d'une cité blanche", "L'assaut des dragons de Morgoth."),
                "Idril avait fait creuser en secret un passage sous la montagne. Avec Tuor et le petit Eärendil, elle mène les survivants hors de la cité. Dans le col de Cirith Thoronath, Glorfindel se sacrifie pour les protéger d'un Balrog. Les rescapés atteignent les bouches du Sirion.",
                ("img", "gondolin-idril-earendil", "Une femme elfe blonde, torche levée, guide un enfant et des réfugiés dans un tunnel", "Idril et le petit Eärendil dans le passage secret."),
                ("img", "gondolin-fuite", "Des réfugiés montent un sentier de montagne enneigé avec des lanternes, la cité brûle derrière eux", "La fuite des survivants dans la montagne."),
            ]),
        ],
        "faq": [
            ("Qui a fondé Gondolin ?", "Turgon, fils de Fingolfin, sur les conseils du Vala Ulmo, au début du Premier Âge."),
            ("Pourquoi Gondolin est-elle tombée ?", "Parce que Maeglin, neveu du roi, a révélé à Morgoth le chemin de la cité pour sauver sa vie et dans l'espoir d'obtenir Idril."),
            ("Quand Gondolin tombe-t-elle ?", "En 510 du Premier Âge, après près de quatre siècles de secret."),
            ("Où lire l'histoire de Gondolin ?", "Au chapitre 23 du <i>Silmarillion</i>, dans <i>Contes et légendes inachevés</i> (« De Tuor et de sa venue à Gondolin ») et dans <i>La Chute de Gondolin</i> (2018), qui réunit toutes les versions."),
        ],
        "books": [("La Chute de Gondolin", "la+chute+de+gondolin+tolkien", "Toutes les versions de la légende, par Christopher Tolkien."),
                  ("Le Silmarillion", "le+silmarillion+tolkien", "Chapitre 23, « De Tuor et de la chute de Gondolin ».")],
        "sources": "Le Silmarillion, chapitres 15 et 23 ; Contes et légendes inachevés ; La Chute de Gondolin.",
        "related": ["balrogs", "earendil", "morgoth"],
    },
    {
        "slug": "earendil", "name": "Eärendil", "kicker": "Le Marin, l'étoile du soir", "h1_sub": "le marin devenu l'étoile du soir",
        "seo_title": "Eärendil : le marin devenu étoile, l'histoire complète (Tolkien)",
        "description": "L'histoire d'Eärendil : fils de Tuor et d'Idril, époux d'Elwing, il traverse la mer avec un Silmaril, obtient l'aide des Valar et devient l'étoile du soir.",
        "lede": "Un demi-Elfe né à Gondolin, qui a fait ce que personne n'avait réussi : traverser la mer jusqu'aux Valar pour sauver la Terre du Milieu. Il navigue depuis dans le ciel.",
        "hero": "earendil-miniature", "hero_alt": "Un navire blanc vogue dans le ciel nocturne, une étoile brillante à sa proue",
        "essentiel": [
            "Eärendil est le fils de Tuor, un Homme, et d'Idril, fille du roi de Gondolin. Il survit enfant à la chute de la cité.",
            "Il épouse Elwing, qui garde le Silmaril de Beren et Lúthien. Ils ont deux fils, Elrond et Elros.",
            "Avec le Silmaril, il traverse la mer jusqu'à Valinor et obtient que les Valar fassent la guerre à Morgoth.",
            "Les Valar placent son navire dans le ciel : le Silmaril à son front, il devient l'étoile du soir. Il abat le dragon Ancalagon pendant la Guerre de la Colère.",
        ],
        "sections": [
            ("Le marin", [
                "Après la chute de Gondolin, Eärendil grandit aux bouches du Sirion, parmi les derniers Elfes libres. Il devient le plus grand marin de son temps. Avec l'aide de Círdan, il construit Vingilot, l'Écume-Fleur, et cherche la route de Valinor pour implorer l'aide des Valar.",
                ("img", "earendil-navire", "Un marin construit un navire blanc à la proue en forme de cygne au bord de la mer", "Eärendil et Vingilot."),
                "Il épouse Elwing, petite-fille de Beren et Lúthien, qui garde le Silmaril. Leurs fils sont les jumeaux Elrond et Elros. <a href=\"/genealogie/elrond-et-aragorn/\">Voir l'arbre généalogique</a>.",
            ]),
            ("Elwing et le Silmaril", [
                "Pendant qu'Eärendil est en mer, les fils de Fëanor attaquent les Havres du Sirion pour reprendre le Silmaril. Plutôt que de le leur livrer, Elwing se jette à la mer avec le joyau. Ulmo la change en grand oiseau blanc, et elle rejoint son époux au large, le Silmaril sur la poitrine.",
                ("img", "earendil-elwing", "Un grand oiseau blanc portant une lumière vole vers un navire dans la tempête", "Elwing, changée en oiseau, rejoint Eärendil."),
            ]),
            ("Devant les Valar", [
                "Guidé par la lumière du Silmaril, Eärendil franchit enfin les mers enchantées et met le pied à Valinor, le premier des mortels. Il plaide pour les Elfes et pour les Hommes. Les Valar entendent sa prière : leur armée prend la mer vers la Terre du Milieu.",
                ("img", "earendil-rivage", "Un homme vêtu de blanc marche sur une plage lumineuse, un navire derrière lui", "Eärendil débarque à Valinor."),
                ("img", "earendil-ost", "Une flotte de navires blancs aux voiles ornées d'étoiles traverse la mer", "L'armée des Valar prend la mer."),
            ]),
            ("L'étoile du soir", [
                "Les Valar ne permettent pas à Eärendil de revenir parmi les vivants. Ils consacrent son navire et le placent dans le ciel. Chaque soir, Eärendil le traverse, le Silmaril au front : c'est l'étoile du soir, que les Elfes appellent Gil-Estel, l'Étoile de l'Espérance. <a href=\"/glossaire/silmarils/\">Lire la fiche des Silmarils</a>.",
                ("img", "earendil-ciel", "Des voyageurs contemplent un navire lumineux dans le ciel nocturne", "L'étoile de l'Espérance apparaît dans le ciel."),
                "Pendant la Guerre de la Colère, Morgoth lâche ses dragons ailés. Eärendil, avec les Aigles, les combat toute une nuit dans le ciel et abat Ancalagon le Noir, dont la chute brise les tours du Thangorodrim. Le Beleriand, ravagé, s'enfonce ensuite sous la mer.",
                ("img", "earendil-colere", "Une armée lumineuse combat sous un ciel en feu au pied de montagnes noires", "La Guerre de la Colère."),
                ("img", "earendil-engloutissement", "Des vagues immenses submergent un pays de montagnes, un navire à l'horizon", "Le Beleriand englouti."),
            ]),
        ],
        "faq": [
            ("Qui est Eärendil ?", "Un demi-Elfe, fils de Tuor et d'Idril, le plus grand marin du Premier Âge. Il traverse la mer pour obtenir l'aide des Valar contre Morgoth, et devient l'étoile du soir."),
            ("Quel est le lien entre Eärendil et Elrond ?", "Eärendil est le père d'Elrond et d'Elros, et donc l'ancêtre d'Arwen et d'Aragorn."),
            ("Qu'est-ce que la fiole de Galadriel ?", "Une fiole qui contient la lumière de l'étoile d'Eärendil, donc du Silmaril. Galadriel l'offre à Frodon, et Sam s'en sert contre l'araignée Arachne."),
            ("Pourquoi Tolkien a-t-il créé Eärendil ?", "Eärendil est l'un des premiers personnages de Tolkien : un poème de 1914, inspiré d'un vers anglo-saxon qui salue « Earendel » comme le plus brillant des anges."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "Chapitre 24, « Du voyage d'Eärendil et de la Guerre de la Colère »."),
                  ("La Chute de Gondolin", "la+chute+de+gondolin+tolkien", "L'enfance d'Eärendil.")],
        "sources": "Le Silmarillion, chapitre 24 ; Le Seigneur des Anneaux ; La Chute de Gondolin.",
        "related": ["silmarils", "gondolin", "morgoth"],
    },
    {
        "slug": "musique-des-ainur", "name": "La Musique des Ainur", "kicker": "La création du monde", "h1_sub": "comment Tolkien raconte la création du monde",
        "seo_title": "La Musique des Ainur : la création du monde selon Tolkien",
        "description": "L'Ainulindalë expliqué simplement : Ilúvatar, les Ainur et la Grande Musique, la discorde de Melkor, la Vision, puis les Valar Manwë, Varda, Ulmo et Aulë.",
        "lede": "Chez Tolkien, le monde n'a pas été fabriqué : il a été chanté. Voici le premier récit du Silmarillion, celui qui explique tout le reste.",
        "hero": "ainur-miniature", "hero_alt": "Un monde bleu et vert naît au milieu de courants de lumière dorée",
        "essentiel": [
            "Au commencement, Eru Ilúvatar crée les Ainur, des esprits, et leur propose des thèmes de musique.",
            "De leur chant, la Grande Musique, naît le monde. Melkor y introduit sa propre discorde, qui est aussi la source du mal dans le monde.",
            "Ilúvatar montre aux Ainur la Vision de ce qu'ils ont chanté, puis lui donne l'existence : c'est Eä, le monde qui est.",
            "Certains Ainur descendent dans le monde pour le façonner : ce sont les Valar, comme Manwë, Varda, Ulmo et Aulë.",
        ],
        "sections": [
            ("Ilúvatar et les Ainur", [
                "Avant toute chose, il y a Eru, que les Elfes appellent Ilúvatar, le Père de Tout. Il crée d'abord, à partir de sa pensée, les Ainur, les Saints. Il leur propose des thèmes de musique, et chacun chante d'abord seul, puis ils chantent ensemble.",
                ("img", "ainur-iluvatar", "Une lumière dorée éclatante au centre de courants de lumière, entourée de figures", "Ilúvatar et les Ainur."),
                ("img", "ainur-chant", "Des esprits lumineux vêtus de blanc chantent au milieu de rubans de lumière", "La Grande Musique."),
            ]),
            ("La discorde de Melkor", [
                "Melkor, le plus doué des Ainur, veut augmenter sa propre gloire. Il mêle à la Musique des pensées qui ne viennent que de lui, et la discorde gagne autour de lui. Par trois fois, Ilúvatar lance un nouveau thème ; par trois fois, Melkor tente de le couvrir. Ilúvatar arrête alors la Musique et déclare que tout ce que Melkor croit inventer contre lui servira au final une plus grande beauté. <a href=\"/glossaire/morgoth/\">Lire la fiche Morgoth</a>.",
                ("img", "morgoth-discorde", "Des courants de lumière dorée traversés par une veine rouge sombre", "La discorde de Melkor."),
            ]),
            ("La Vision et le monde", [
                "Ilúvatar montre aux Ainur la Vision de ce qu'ils ont chanté : un monde, au milieu du Vide, et son histoire. Ils y voient venir les Enfants d'Ilúvatar, les Elfes et les Hommes, auxquels ils n'ont pas pensé. Puis Ilúvatar dit « Eä », « Que cela soit », et le monde existe.",
                ("img", "ainur-vision", "Des esprits lumineux contemplent un monde bleu et vert qui apparaît devant eux", "La Vision d'Arda."),
            ]),
            ("Les Valar descendent dans le monde", [
                "Certains Ainur choisissent d'entrer dans le monde pour le préparer à l'arrivée des Enfants. Les plus puissants sont les Valar. Manwë, roi d'Arda, règne sur les vents. Ulmo règne sur toutes les eaux. Aulë façonne la terre et crée en secret les Nains. Varda allume les étoiles, sous lesquelles les Elfes s'éveilleront. <a href=\"/questions/qui-sont-les-valar/\">Qui sont les Valar ?</a>",
                ("img", "ainur-manwe", "Un seigneur en manteau bleu assis sur une montagne, un aigle à ses côtés", "Manwë, roi des Valar."),
                ("img", "ainur-ulmo", "Un seigneur immense surgit des vagues, une conque à la main", "Ulmo, seigneur des eaux."),
                ("img", "ainur-aule", "Un forgeron barbu penché sur sept Nains de pierre endormis", "Aulë crée les Nains."),
                ("img", "ainur-varda", "Une dame vêtue de lumière allume les étoiles dans le ciel", "Varda allume les étoiles."),
                ("img", "ainur-reveil", "Des elfes s'éveillent au bord d'un lac et lèvent les yeux vers les étoiles", "L'éveil des Elfes sous les étoiles."),
            ]),
        ],
        "faq": [
            ("Qu'est-ce que l'Ainulindalë ?", "La « Musique des Ainur », le premier texte du <i>Silmarillion</i>, qui raconte la création du monde par le chant des Ainur."),
            ("Qui est Ilúvatar ?", "Eru Ilúvatar est le créateur, le Dieu unique de l'univers de Tolkien. Les Valar sont ses créatures, pas des dieux."),
            ("D'où vient le mal chez Tolkien ?", "De la discorde de Melkor dans la Grande Musique : en voulant chanter pour sa propre gloire, il introduit dans le monde, dès son origine, ce qui le corrompt."),
            ("Où lire la Musique des Ainur ?", "Au tout début du <i>Silmarillion</i>. Le texte fait une dizaine de pages et se lit très bien seul."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "L'« Ainulindalë » et la « Valaquenta », au début du livre.")],
        "sources": "Le Silmarillion, « Ainulindalë » et « Valaquenta ».",
        "related": ["morgoth", "gandalf", "silmarils"],
    },
]

GLOSSAIRE += [
    ("Gondolin", "La cité cachée du roi Turgon, détruite par Morgoth en 510 du Premier Âge.", "/glossaire/gondolin/", "gondolin-cite-cachee"),
    ("Eärendil", "Le Marin, fils de Tuor et d'Idril, père d'Elrond, devenu l'étoile du soir.", "/glossaire/earendil/", "earendil-ciel"),
    ("Ainulindalë", "La Musique des Ainur : le récit de la création du monde au début du <i>Silmarillion</i>.", "/glossaire/musique-des-ainur/", "ainur-vision"),
]
GLOSSAIRE[:] = [(t, d, ("/glossaire/balrogs/" if t == "Balrog" else ("/glossaire/musique-des-ainur/" if t in ("Ainur", "Eru Ilúvatar") else u)),
                 ("balrog-miniature" if t == "Balrog" else ("ainur-iluvatar" if t == "Eru Ilúvatar" else im))) for t, d, u, im in GLOSSAIRE]

GLOSSAIRE += [
    ("Aragorn", "Héritier d'Isildur, rôdeur du Nord devenu roi du Gondor et de l'Arnor, époux d'Arwen.", "/personnages/aragorn/", "aragorn-rodeur"),
    ("Arwen", "Fille d'Elrond, l'Étoile du Soir, qui choisit de devenir mortelle pour épouser Aragorn.", "/questions/pourquoi-arwen-devient-mortelle/", "arwen"),
    ("Elrond", "Fils d'Eärendil, seigneur de Fondcombe, porteur de Vilya. Il choisit le destin des Elfes.", "/personnages/elrond/", "elrond"),
    ("Tom Bombadil", "« Le Plus Ancien », maître de la Vieille Forêt, sur qui l'Anneau n'a aucun pouvoir.", "/questions/qui-est-tom-bombadil/", "bombadil-foret"),
]

GLOSSAIRE += [
    ("Finwë", "Premier roi des Noldor, père de Fëanor, Fingolfin et Finarfin, tué par Morgoth.", "/personnages/finwe/", "morgoth-arbres"),
    ("Fingolfin", "Haut-Roi des Noldor, mort en duel contre Morgoth en 456 du Premier Âge.", "/personnages/fingolfin/", "fingolfin"),
    ("Finarfin", "Fils de Finwë, père de Galadriel, revenu à Valinor après Alqualondë.", "/personnages/finarfin/", None),
    ("Fingon", "Haut-Roi des Noldor, sauveur de Maedhros, tué par le Balrog Gothmog.", "/personnages/fingon/", None),
    ("Turgon", "Roi de Gondolin, la cité cachée, père d'Idril.", "/personnages/turgon/", "gondolin-cite-cachee"),
    ("Finrod Felagund", "Roi de Nargothrond, frère de Galadriel, mort pour sauver Beren.", "/personnages/finrod/", None),
    ("Idril", "Fille de Turgon, épouse de Tuor, mère d'Eärendil.", "/personnages/idril/", "gondolin-idril-earendil"),
    ("Tuor", "Homme envoyé par Ulmo à Gondolin, père d'Eärendil.", "/personnages/tuor/", "gondolin-tuor"),
    ("Dior", "Fils de Beren et Lúthien, roi de Doriath, tué pour le Silmaril.", "/personnages/dior/", None),
    ("Elwing", "Fille de Dior, épouse d'Eärendil, mère d'Elrond et d'Elros.", "/personnages/elwing/", "earendil-elwing"),
    ("Elros", "Frère jumeau d'Elrond, premier roi de Númenor.", "/personnages/elros/", "numenor-ile-etoile"),
]

_VALAR = [
    # (id, nom, domaine, époux/épouse, texte, image)
    ("manwe", "Manwë", "roi des Valar, les vents et le ciel", "Varda",
     "Manwë Súlimo est le roi d'Arda, le plus noble des Valar et le plus proche de la pensée d'Ilúvatar. Dans l'esprit d'Ilúvatar, il est le frère de Melkor. Il règne sur les airs et les vents depuis son palais au sommet du Taniquetil, la plus haute montagne du monde. Les Aigles sont ses messagers : ce sont eux qui sauvent Maedhros, Beren, Gandalf et Frodon. Il ne comprend pas le mal, ce qui explique qu'il ait cru au repentir de Melkor.",
     ("ainur-manwe", "Un seigneur en manteau bleu assis sur une montagne, un aigle à ses côtés", "Manwë sur le Taniquetil.")),
    ("varda", "Varda", "la lumière et les étoiles", "Manwë",
     "Varda Elentári, la Reine des Étoiles, est la plus aimée des Elfes, qui l'appellent Elbereth Gilthoniel. Elle allume les étoiles avant l'éveil des Elfes, et c'est sous ses étoiles qu'ils ouvrent les yeux. Melkor la craint plus que tout autre. Dans <i>Le Seigneur des Anneaux</i>, Frodon et Sam invoquent son nom, Elbereth, contre les Nazgûl et contre l'araignée Arachne.",
     ("ainur-varda", "Une dame vêtue de lumière allume les étoiles", "Varda allume les étoiles.")),
    ("ulmo", "Ulmo", "les eaux, les mers et les rivières", "aucun",
     "Ulmo, le Seigneur des Eaux, vit seul dans l'Océan extérieur et parle à travers toutes les eaux du monde. Il est le Vala qui n'a jamais abandonné la Terre du Milieu : c'est lui qui guide Turgon jusqu'à la vallée de Gondolin, qui apparaît à Tuor sortant de la mer, et qui change Elwing en oiseau. Ses grandes conques, les Ulumúri, font entendre la voix de la mer. <a href=\"/glossaire/gondolin/\">Lire l'histoire de Gondolin</a>.",
     ("ainur-ulmo", "Un seigneur immense surgit des vagues, une conque à la main", "Ulmo, seigneur des eaux.")),
    ("aule", "Aulë", "la matière, la terre et l'artisanat", "Yavanna",
     "Aulë le forgeron façonne les terres et les montagnes. Impatient de voir naître les Enfants d'Ilúvatar, il crée en secret les Nains ; Ilúvatar accepte de leur donner la vie, mais les fait dormir jusqu'après l'éveil des Elfes. Les Noldor, peuple d'artisans, sont ses élèves. Deux de ses Maiar tourneront mal : Sauron, autrefois appelé Mairon, et Saroumane. <a href=\"/histoires/sauron/\">Lire l'histoire de Sauron</a>.",
     ("ainur-aule", "Un forgeron barbu penché sur sept Nains de pierre endormis", "Aulë crée les Nains.")),
    ("yavanna", "Yavanna", "tout ce qui pousse sur la terre", "Aulë",
     "Yavanna Kementári, la Reine de la Terre, est à l'origine des plantes et des arbres. C'est son chant qui fait naître les Deux Arbres de Valinor, Telperion et Laurelin. Inquiète pour ses forêts face aux Nains d'Aulë, elle obtient d'Ilúvatar des gardiens pour les arbres : les Ents. Elle supplie Fëanor de briser les Silmarils pour rallumer les Arbres, et il refuse. <a href=\"/glossaire/silmarils/\">Lire la fiche des Silmarils</a>.",
     ("morgoth-arbres", "Deux arbres immenses, l'un argenté et l'autre doré", "Les Deux Arbres, chantés par Yavanna.")),
    ("mandos", "Mandos (Námo)", "le destin et les morts", "Vairë",
     "Námo, que l'on appelle Mandos du nom de sa demeure, est le juge des Valar et le gardien des Cavernes des morts. Il connaît le destin du monde et ne parle que sur l'ordre de Manwë. C'est lui qui prononce la Malédiction des Noldor après Alqualondë, et que Lúthien émeut par son chant au point qu'il accorde à Beren de revenir à la vie, la seule fois où il fut ému. <a href=\"/histoires/beren-et-luthien/\">Lire Beren et Lúthien</a>.", None),
    ("nienna", "Nienna", "le deuil, la pitié et l'espérance", "aucun",
     "Nienna est la sœur de Mandos et d'Irmo. Elle pleure toutes les blessures que Melkor inflige au monde, mais ses larmes guérissent et donnent la sagesse. Ses larmes aident à faire renaître les Deux Arbres pour donner le Soleil et la Lune. Elle a enseigné la pitié à Olórin, le futur Gandalf. <a href=\"/glossaire/gandalf/\">Lire la fiche Gandalf</a>.",
     ("gandalf-olorin", "Un jeune homme encapuchonné dans un jardin lumineux", "Olórin, l'élève de Nienna.")),
    ("orome", "Oromë", "la chasse et les forêts", "Vána",
     "Oromë, le grand chasseur, est le Vala qui aime le plus la Terre du Milieu. Chevauchant Nahar, son cheval blanc, il traque les créatures de Melkor dans les forêts obscures, au son de son cor, le Valaróma. C'est lui qui découvre les Elfes à leur éveil, au bord du lac de Cuiviénen, et les invite à Valinor. On dit que les Mearas, les chevaux du Rohan comme Gripoil, descendent de sa lignée.",
     ("ainur-reveil", "Des elfes s'éveillent au bord d'un lac et lèvent les yeux vers les étoiles", "L'éveil des Elfes à Cuiviénen, où Oromë les découvre.")),
    ("tulkas", "Tulkas", "la force et le combat", "Nessa",
     "Tulkas l'Intrépide arrive le dernier dans Arda, pour aider les Valar dans la première guerre contre Melkor, qui s'enfuit devant sa force et son rire. Il est le plus fort des Valar et n'a besoin d'aucune arme. C'est lui qui lutte contre Melkor et l'enchaîne avec la chaîne Angainor.", None),
    ("irmo", "Irmo (Lórien)", "les rêves et les visions", "Estë",
     "Irmo, appelé Lórien du nom de ses jardins, est le maître des rêves et des visions. Ses jardins de Lórien, à Valinor, sont le plus beau lieu du monde ; les Valar eux-mêmes viennent s'y reposer. C'est dans ces jardins que vivait le Maia Olórin. La Lothlórien de Galadriel tient son nom de ces jardins.", None),
    ("este", "Estë", "la guérison et le repos", "Irmo",
     "Estë la Douce soigne les blessures et la fatigue. Elle dort le jour sur une île du lac de Lorellin, dans les jardins de Lórien, et c'est d'elle que viennent le repos et la guérison de ceux qui y séjournent.", None),
    ("vaire", "Vairë", "la mémoire du monde", "Mandos",
     "Vairë la Tisseuse tisse toutes les choses qui ont existé dans le Temps sur des tapisseries qui couvrent les murs des Cavernes de Mandos, et qui ne cessent de s'étendre.", None),
    ("vana", "Vána", "la jeunesse et le printemps", "Oromë",
     "Vána la Toujours-Jeune est la sœur cadette de Yavanna. Les fleurs s'ouvrent et les oiseaux chantent sur son passage.", None),
    ("nessa", "Nessa", "la danse et la vitesse", "Tulkas",
     "Nessa est la sœur d'Oromë. Agile et rapide, elle aime les cerfs, qui la suivent dans les forêts, et danse sur les gazons toujours verts de Valimar.", None),
]


def _valar_sections():
    rows = "".join(f'<tr><td><a href="#{i}">{n}</a></td><td>{d}</td><td>{e}</td></tr>' for i, n, d, e, _, _ in _VALAR)
    table = ('<table class="vtable"><thead><tr><th>Vala</th><th>Domaine</th><th>Époux ou épouse</th></tr></thead><tbody>'
             + rows + "</tbody></table>")
    secs = [("Les quatorze Valar en un coup d'œil", [
        "Les Valar sont sept seigneurs et sept reines, les Valier. Les huit plus puissants sont appelés les Aratar : Manwë, Varda, Ulmo, Yavanna, Aulë, Mandos, Nienna et Oromë. Melkor, à l'origine le plus puissant de tous, n'est plus compté parmi eux. <a href=\"/glossaire/morgoth/\">Lire la fiche Morgoth</a>.",
        ("html", table)])]
    for i, n, d, e, txt, img in _VALAR:
        blk = [txt]
        if img:
            blk.append(("img",) + img)
        secs.append((n, blk))
    return secs


FICHES += [
    {
        "slug": "valar", "name": "Les Valar", "kicker": "Les puissances d'Arda", "h1_sub": "les quatorze puissances qui gouvernent le monde",
        "ids": {n: i for i, n, *_ in _VALAR},
        "seo_title": "Les Valar : les quatorze puissances d'Arda, une par une (Tolkien)",
        "description": "Les quatorze Valar de Tolkien expliqués un par un : Manwë, Varda, Ulmo, Aulë, Yavanna, Mandos, Nienna, Oromë, Tulkas, Irmo, Estë, Vairë, Vána et Nessa.",
        "lede": "Manwë, Varda, Ulmo, Aulë… Les quatorze Valar sont les esprits qui ont façonné le monde de Tolkien et qui le gouvernent depuis Valinor. Voici qui ils sont, un par un.",
        "hero": "ainur-manwe", "hero_alt": "Manwë, seigneur en manteau bleu assis sur une montagne, un aigle à ses côtés",
        "essentiel": [
            "Les Valar sont les plus puissants des Ainur, les esprits créés par Ilúvatar avant le monde. Ils sont quatorze : sept seigneurs et sept reines.",
            "Les huit plus puissants, les Aratar, sont Manwë, Varda, Ulmo, Yavanna, Aulë, Mandos, Nienna et Oromë.",
            "Ils vivent à Valinor, à l'extrême ouest. Melkor, qui était l'un d'eux, est devenu Morgoth, l'ennemi du monde.",
            "Chaque Vala a des Maiar à son service, des esprits moins puissants, comme Gandalf, Saroumane ou Sauron.",
        ],
        "sections": _valar_sections(),
        "faq": [
            ("Combien y a-t-il de Valar ?", "Quatorze : Manwë, Varda, Ulmo, Aulë, Yavanna, Mandos, Nienna, Oromë, Tulkas, Irmo, Estë, Vairë, Vána et Nessa. Melkor en faisait partie à l'origine."),
            ("Qui est le roi des Valar ?", "Manwë, seigneur des vents et des airs, qui siège au sommet du Taniquetil avec son épouse Varda."),
            ("Les Valar sont-ils des dieux ?", "Les Hommes les appellent parfois ainsi, mais ce sont des créatures d'Ilúvatar, le seul Dieu. Voir notre réponse : <a href=\"/questions/gandalf-est-il-un-dieu/\">Gandalf est-il un dieu ?</a>"),
            ("Qui est Elbereth ?", "C'est le nom elfique de Varda, la Reine des Étoiles. Frodon et Sam l'invoquent contre les Nazgûl et contre Arachne."),
            ("Quelle différence entre Valar et Maiar ?", "Les Valar sont les quatorze plus puissants des Ainur venus dans le monde. Les Maiar sont des esprits du même ordre, mais moins puissants, à leur service. <a href=\"/glossaire/maiar/\">Lire la fiche des Maiar</a>."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "La « Valaquenta » décrit chaque Vala et ses Maiar.")],
        "sources": "Le Silmarillion, « Ainulindalë » et « Valaquenta » ; Le Seigneur des Anneaux.",
        "related": ["musique-des-ainur", "maiar", "morgoth"],
    },
    {
        "slug": "maiar", "name": "Les Maiar", "kicker": "Les esprits au service des Valar", "h1_sub": "de Gandalf à Sauron, les esprits au service des Valar",
        "seo_title": "Les Maiar : Gandalf, Sauron, Melian et les autres (Tolkien)",
        "description": "Qui sont les Maiar de Tolkien : des esprits au service des Valar. Eönwë, Ossë, Uinen, Melian, Arien, Tilion, les cinq magiciens, Sauron et les Balrogs.",
        "lede": "Gandalf, Saroumane, Sauron, les Balrogs : tous sont des Maiar, des esprits de la création venus avec les Valar. Certains servent la lumière, d'autres ont choisi l'ombre.",
        "hero": "ainur-chant", "hero_alt": "Des esprits lumineux vêtus de blanc chantent au milieu de rubans de lumière",
        "essentiel": [
            "Les Maiar sont des Ainur, des esprits créés par Ilúvatar, de même nature que les Valar mais moins puissants. Ils les servent et les assistent.",
            "Parmi les plus connus : Eönwë, héraut de Manwë ; Ossë et Uinen, esprits de la mer ; Melian, reine de Doriath ; Arien et Tilion, qui guident le Soleil et la Lune.",
            "Les cinq magiciens envoyés au Troisième Âge, dont Gandalf et Saroumane, sont des Maiar.",
            "Certains Maiar ont suivi Melkor : Sauron et les Balrogs.",
        ],
        "sections": [
            ("Les Maiar des Valar", [
                "<b>Eönwë</b> est le héraut de Manwë et le plus puissant de ses serviteurs au combat. C'est lui qui mène l'armée des Valar pendant la Guerre de la Colère et qui reçoit la reddition de Sauron, avant que celui-ci ne s'enfuie. <b>Ilmarë</b> est la servante de Varda.",
                ("img", "earendil-colere", "Une armée lumineuse combat sous un ciel en feu", "L'armée d'Eönwë pendant la Guerre de la Colère."),
                "<b>Ossë</b> et <b>Uinen</b> servent Ulmo : Ossë règne sur les vagues des côtes, Uinen sur les eaux calmes. Les marins de Númenor vénéraient Uinen. Ossë a appris aux Elfes de la côte à construire des navires.",
            ]),
            ("Melian, reine de Doriath", [
                "Melian est une Maia des jardins de Lórien. En Terre du Milieu, le roi elfe Thingol tombe amoureux d'elle dans la forêt de Nan Elmoth ; ils règnent ensemble sur Doriath, qu'elle protège par une barrière d'enchantement, la Ceinture de Melian. Leur fille est Lúthien : toute la lignée d'Elrond et d'Aragorn descend donc d'une Maia. <a href=\"/histoires/beren-et-luthien/\">Lire Beren et Lúthien</a>.",
            ]),
            ("Arien et Tilion", [
                "Quand les Deux Arbres meurent, Yavanna obtient une dernière fleur et un dernier fruit. Les Valar en font la Lune et le Soleil. Tilion, chasseur au service d'Oromë, guide le vaisseau de la Lune ; Arien, une Maia de feu, guide celui du Soleil.",
            ]),
            ("Les cinq magiciens", [
                "Au Troisième Âge, les Valar envoient cinq Maiar en Terre du Milieu sous l'apparence de vieillards : Curumo (Saroumane), serviteur d'Aulë ; Olórin (Gandalf), qui vivait à Lórien ; Aiwendil (Radagast), serviteur de Yavanna ; et les deux magiciens bleus, Alatar et Pallando, serviteurs d'Oromë. <a href=\"/glossaire/gandalf/\">Lire la fiche Gandalf</a>.",
                ("img", "saroumane-arrivee", "Cinq magiciens, un en blanc, un en gris, un en brun et deux en bleu, débarquent devant un elfe barbu", "L'arrivée des magiciens aux Havres Gris."),
            ]),
            ("Les Maiar de l'ombre", [
                "Dès l'origine, Melkor attire à lui des Maiar. Le plus grand est Mairon, serviteur d'Aulë, qui devient Sauron. D'autres, des esprits de feu, deviennent les Balrogs. <a href=\"/histoires/sauron/\">Lire l'histoire de Sauron</a> et <a href=\"/glossaire/balrogs/\">la fiche des Balrogs</a>.",
                ("img", "balrog-maiar", "Un esprit de lumière dorée se transforme en démon de flammes", "Des Maiar passés à Melkor."),
            ]),
        ],
        "faq": [
            ("Gandalf est-il un Maia ?", "Oui. Gandalf s'appelait Olórin à Valinor : c'est un Maia envoyé en Terre du Milieu sous forme humaine."),
            ("Sauron est-il un Maia ?", "Oui. Sauron était Mairon, un Maia serviteur d'Aulë, avant d'être séduit par Melkor."),
            ("Combien y a-t-il de Maiar ?", "Tolkien ne donne pas de nombre. Il dit seulement qu'ils sont nombreux, et n'en nomme qu'une petite partie."),
            ("Qui est Melian ?", "Une Maia, épouse du roi elfe Thingol et mère de Lúthien. Elle protège le royaume de Doriath par son enchantement."),
        ],
        "books": [("Le Silmarillion", "le+silmarillion+tolkien", "La « Valaquenta » présente les principaux Maiar."),
                  ("Contes et légendes inachevés", "contes+et+legendes+inacheves+tolkien", "« Les Istari » : les cinq magiciens.")],
        "sources": "Le Silmarillion, « Valaquenta » et chapitres 4, 11 et 24 ; Contes et légendes inachevés, « Les Istari ».",
        "related": ["valar", "gandalf", "balrogs"],
    },
]

GLOSSAIRE[:] = [(t, d, ("/glossaire/valar/" if t == "Valar" else ("/glossaire/maiar/" if t == "Maiar" else u)), im) for t, d, u, im in GLOSSAIRE]
GLOSSAIRE += [(n.split(" (")[0], f"Vala : {d}.", f"/glossaire/valar/#{i}", None) for i, n, d, e, _, _ in _VALAR if i in ("manwe", "varda", "ulmo", "aule", "yavanna", "mandos", "nienna", "orome", "tulkas")]
GLOSSAIRE += [("Melian", "Maia, reine de Doriath, épouse de Thingol et mère de Lúthien.", "/glossaire/maiar/", None),
              ("Elbereth", "Nom elfique de Varda, la Reine des Étoiles.", "/glossaire/valar/#varda", "ainur-varda")]
