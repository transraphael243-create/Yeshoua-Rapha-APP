from modules.database import get_connection, init_db

CATEGORIES_ANATOMIQUES = [
    # 1. TÊTE
    {"cle": "tete", "nom": "Tête", "parent_cle": None, "ordre": 1},
    {"cle": "cheveux", "nom": "Cheveux & Cuir chevelu", "parent_cle": "tete", "ordre": 2},
    {"cle": "front", "nom": "Front & Tempes", "parent_cle": "tete", "ordre": 3},
    {"cle": "yeux", "nom": "Yeux & Sourcils", "parent_cle": "tete", "ordre": 4},
    {"cle": "nez", "nom": "Nez & Sinus", "parent_cle": "tete", "ordre": 5},
    {"cle": "bouche", "nom": "Bouche, Lèvres & Langue", "parent_cle": "tete", "ordre": 6},

    # 2. COU & GORGE
    {"cle": "cou", "nom": "Cou & Gorge", "parent_cle": None, "ordre": 7},
    {"cle": "nuque", "nom": "Nuque & Muscles du cou", "parent_cle": "cou", "ordre": 8},
    {"cle": "gorge_parties", "nom": "Pharynx, Larynx & Amygdales", "parent_cle": "cou", "ordre": 9},

    # 3. MEMBRES SUPÉRIEURS
    {"cle": "membres_sup", "nom": "Membres supérieurs", "parent_cle": None, "ordre": 10},
    {"cle": "epaules_bras", "nom": "Épaules, Bras & Coudes", "parent_cle": "membres_sup", "ordre": 11},
    {"cle": "poignets_mains", "nom": "Poignets, Mains & Doigts", "parent_cle": "membres_sup", "ordre": 12},

    # 4. POITRINE, TORSE & CŒUR
    {"cle": "poitrine", "nom": "Poitrine, Torse & Cœur", "parent_cle": None, "ordre": 13},
    {"cle": "thorax_poumons", "nom": "Thorax & Voies respiratoires", "parent_cle": "poitrine", "ordre": 14},
    {"cle": "coeur", "nom": "Cœur & Circulation thoracique", "parent_cle": "poitrine", "ordre": 15},

    # 5. VENTRE, ESTOMAC & REINS
    {"cle": "ventre", "nom": "Ventre, Estomac & Reins", "parent_cle": None, "ordre": 16},
    {"cle": "estomac", "nom": "Estomac & Digestion", "parent_cle": "ventre", "ordre": 17},
    {"cle": "abdomen_intestins", "nom": "Abdomen & Intestins", "parent_cle": "ventre", "ordre": 18},
    {"cle": "reins", "nom": "Reins & Voies urinaires", "parent_cle": "ventre", "ordre": 19},

    # 6. COLONNE VERTÉBRALE & DOS
    {"cle": "colonne", "nom": "Colonne vertébrale & Dos", "parent_cle": None, "ordre": 20},
    {"cle": "rachis_lombaires", "nom": "Rachis dorsal & Lombaires", "parent_cle": "colonne", "ordre": 21},

    # 7. MEMBRES INFÉRIEURS (JAMBES & PIEDS)
    {"cle": "membres_inf", "nom": "Membres inférieurs (Jambes & Pieds)", "parent_cle": None, "ordre": 22},
    {"cle": "cuisses_genoux", "nom": "Hanches, Cuisses & Genoux", "parent_cle": "membres_inf", "ordre": 23},
    {"cle": "jambes_mollets", "nom": "Jambes, Mollets & Chevilles", "parent_cle": "membres_inf", "ordre": 24},
    {"cle": "pieds", "nom": "Pieds, Talons & Orteils", "parent_cle": "membres_inf", "ordre": 25},
]

LISTE_MALADIES = [
    # --- TÊTE ---
    {
        "cat_cle": "cheveux",
        "nom_maladie": "Chute de cheveux et cuir chevelu sec",
        "symptomes": "Affinement capillaire, sécheresse du cuir chevelu, démangeaisons ou pellicules légères.",
        "traitement_ordonne": (
            "1. Huile végétale tiède (ricin, coco ou karité fondu) : masser le cuir chevelu 5 min, 2 à 3 fois/semaine.\n"
            "2. Infusion de plantes (moringa, romarin ou ortie) : rincer après lavage doux, 1 à 2 fois/semaine.\n"
            "3. Suivi : observer la diminution de la casse et l'apaisement sur 3 à 4 semaines."
        ),
        "precautions": "Éviter défrisages ou produits agressifs ; consulter si plaques chauves étendues, suintement ou plaies.",
        "verset_reference": "Luc 12:7",
        "verset_texte": "Dieu veille sur chaque détail de notre être, jusque dans les moindres cheveux de la tête.",
        "priere_texte": "Seigneur Yeshoua Rapha, fortifie et restaure, accorde la santé et la paix intérieure.",
        "audio_fichier": "priere_cheveux.mp3",
    },
    {
        "cat_cle": "front",
        "nom_maladie": "Céphalée de tension frontale et fatigue mentale",
        "symptomes": "Pesanteur ou barre sur le front et les tempes, fatigue oculaire ou nerveuse.",
        "traitement_ordonne": (
            "1. Huile / baume apaisant : application légère (coco ou baume doux) sur les tempes en évitant les yeux.\n"
            "2. Tisane relaxante : citronnelle, mélisse ou gingembre doux, 1 tasse tiède 1 à 2 fois/jour.\n"
            "3. Suivi : repos au calme, hydratation et évaluation de la douleur sur 48 heures."
        ),
        "precautions": "Consulter en urgence si douleur brutale intense, fièvre élevée, raideur de la nuque ou trouble visuel.",
        "verset_reference": "Psaume 4:8",
        "verset_texte": "Le repos et le sommeil paisible sont donnés par Dieu qui assure la sécurité.",
        "priere_texte": "Seigneur, apaise l'esprit et le front, donne le repos et la clarté.",
        "audio_fichier": "priere_front.mp3",
    },
    {
        "cat_cle": "yeux",
        "nom_maladie": "Irritation et desquamation des sourcils",
        "symptomes": "Rougeurs, démangeaisons ou petites squames sur la zone des sourcils.",
        "traitement_ordonne": (
            "1. Nettoyage doux : compresse d'eau tiède propre ou infusion douce refroidie.\n"
            "2. Soin local : fine couche d'huile végétale douce (coco ou karité pur) matin et soir hors de l'œil.\n"
            "3. Suivi : vérifier la disparition des squames en 5 à 7 jours."
        ),
        "precautions": "Ne pas mettre d'ingrédients irritants ou piquants près des yeux ; consulter si l'œil rougit, fait mal ou suppure.",
        "verset_reference": "Ésaïe 53:5",
        "verset_texte": "Par le sacrifice du Serviteur souffrant, la guérison et la paix nous sont acquises.",
        "priere_texte": "Seigneur Yeshoua Rapha, accorde la guérison, la paix intérieure et la fermeté de la foi.",
        "audio_fichier": "priere_sourcils.mp3",
    },
    {
        "cat_cle": "nez",
        "nom_maladie": "Congestion nasale et gêne sinusale légère",
        "symptomes": "Nez bouché, écoulement clair, sensation de lourdeur sous les pommettes ou au niveau du nez.",
        "traitement_ordonne": (
            "1. Inhalation vapeur : eau chaude avec feuilles d'eucalyptus, citronnelle ou basilic (5 à 8 min, yeux fermés).\n"
            "2. Boisson chaude : infusion gingembre + citron + miel (si plus d'un an), 2 fois/jour.\n"
            "3. Suivi : mouchage doux et surveillance pendant 4 à 5 jours."
        ),
        "precautions": "Rester au chaud quelques minutes après inhalation ; consulter si forte fièvre ou douleur faciale vive.",
        "verset_reference": "Psaume 103:3",
        "verset_texte": "Dieu pardonne les fautes et relève le corps de toutes ses maladies.",
        "priere_texte": "Seigneur, libère le souffle et apaise toute gêne respiratoire haute.",
        "audio_fichier": "priere_nez.mp3",
    },
    {
        "cat_cle": "bouche",
        "nom_maladie": "Inflammation buccale, aphtes ou gerçures des lèvres",
        "symptomes": "Petite lésion douloureuse dans la bouche, lèvres sèches ou langue sensible.",
        "traitement_ordonne": (
            "1. Bain de bouche : eau tiède légèrement salée ou infusion tiède de feuilles de goyavier/sauge (à recracher).\n"
            "2. Lèvres : beurre de karité ou huile de coco pure, plusieurs fois/jour.\n"
            "3. Suivi : observer la cicatrisation progressive en 5 à 7 jours."
        ),
        "precautions": "Éviter aliments très acides, pimentés ou brûlants ; consulter si la lésion persiste plus de 10 jours ou avec fièvre.",
        "verset_reference": "Proverbes 4:22",
        "verset_texte": "Les paroles de sagesse apportent la vie et la santé à tout le corps.",
        "priere_texte": "Seigneur, restaure les tissus et accorde une bouche et une parole en paix.",
        "audio_fichier": "priere_bouche.mp3",
    },

    # --- COU & GORGE ---
    {
        "cat_cle": "gorge_parties",
        "nom_maladie": "Pharyngite, enrouement et irritation des amygdales",
        "symptomes": "Mal de gorge, voix enrouée (larynx), gêne en avalant (pharynx) ou amygdales sensibles.",
        "traitement_ordonne": (
            "1. Gargarisme : infusion tiède de gingembre doux, citron ou feuilles de goyavier/sauge (recracher).\n"
            "2. Soin externe : compresse tiède ou huile douce sur l'avant du cou avec protection légère.\n"
            "3. Suivi : repos vocal, boissons tièdes et suivi sur 3 à 5 jours."
        ),
        "precautions": "Consulter rapidement en cas de gêne respiratoire, difficulté à avaler sa salive ou forte fièvre persistante.",
        "verset_reference": "Psaume 103:2-3",
        "verset_texte": "Bénir le Seigneur pour sa bonté et pour la guérison qu'il accorde.",
        "priere_texte": "Père, fortifie la gorge et le souffle, et donne une paix profonde dans le cœur.",
        "audio_fichier": "priere_gorge.mp3",
    },
    {
        "cat_cle": "nuque",
        "nom_maladie": "Raideur de la nuque et contracture cervicale",
        "symptomes": "Cou raide, douleur modérée en tournant la tête, tension musculaire cervicale.",
        "traitement_ordonne": (
            "1. Massage doux : huile tiède (huile végétale ou baume doux) massée lentement sur la nuque.\n"
            "2. Mobilité : mouvements lents sans forcer et oreiller adapté.\n"
            "3. Suivi : vérifier la souplesse sur 3 à 4 jours."
        ),
        "precautions": "Consulter immédiatement si raideur accompagnée de fièvre, céphalée sévère, fourmillements ou après un choc.",
        "verset_reference": "Matthieu 11:28",
        "verset_texte": "Le Seigneur invite ceux qui sont fatigués et chargés à venir trouver le repos.",
        "priere_texte": "Seigneur, délie les tensions et fortifie le corps dans le calme.",
        "audio_fichier": "priere_nuque.mp3",
    },

    # --- MEMBRES SUPÉRIEURS ---
    {
        "cat_cle": "epaules_bras",
        "nom_maladie": "Courbatures et fatigue des épaules, bras ou coudes",
        "symptomes": "Douleur musculaire après effort, raideur de l'épaule ou gêne au coude.",
        "traitement_ordonne": (
            "1. Friction : massage avec huile tiède (ricin, gingembre macéré ou huile douce) des épaules vers les bras.\n"
            "2. Détente : bain ou compresse tiède 10 à 15 min.\n"
            "3. Suivi : limiter les charges lourdes 48 à 72 h et évaluer la douleur."
        ),
        "precautions": "Consulter si gonflement important, chaleur/rougeur articulaire, perte de force ou chute.",
        "verset_reference": "Ésaïe 40:29",
        "verset_texte": "Dieu redonne de la force à celui qui est fatigué et augmente la vigueur.",
        "priere_texte": "Seigneur, renouvelle la force des bras et des épaules.",
        "audio_fichier": "priere_membres_sup.mp3",
    },
    {
        "cat_cle": "poignets_mains",
        "nom_maladie": "Raideur des poignets, mains sèches ou gerçures",
        "symptomes": "Peau des mains sèche ou gercée, raideur légère des poignets ou doigts.",
        "traitement_ordonne": (
            "1. Soin nourrissant : karité ou huile végétale tiède massée sur mains et poignets le soir.\n"
            "2. Bain tiède : trempage 10 min dans une eau tiède apaisante, puis séchage doux.\n"
            "3. Suivi : protéger les mains au travail et observer l'évolution sur 5 jours."
        ),
        "precautions": "Consulter si douleur articulaire persistante, gonflement marqué ou plaie infectée.",
        "verset_reference": "Psaume 90:17",
        "verset_texte": "Que la bienveillance de Dieu soutienne et affermisse l'ouvrage de nos mains.",
        "priere_texte": "Seigneur, bénis et fortifie les mains et accorde la guérison.",
        "audio_fichier": "priere_mains.mp3",
    },

    # --- POITRINE, TORSE & CŒUR ---
    {
        "cat_cle": "thorax_poumons",
        "nom_maladie": "Toux sèche ou encombrement bronchique léger",
        "symptomes": "Quintes de toux, picotement thoracique léger, sécrétions modérées sans gêne respiratoire.",
        "traitement_ordonne": (
            "1. Tisane pectorale : infusion chaude de gingembre, citron, thym ou citronnelle, 1 à 3 tasses/jour.\n"
            "2. Application douce : baume ou huile apaisante légère sur le torse (adaptée à l'âge).\n"
            "3. Suivi : bonne hydratation et suivi sur 3 à 5 jours."
        ),
        "precautions": "Consulter en urgence en cas d'essoufflement au repos, douleur thoracique, sang ou forte fièvre.",
        "verset_reference": "Psaume 118:17",
        "verset_texte": "La confiance en Dieu garde la vie et permet de témoigner de ses œuvres.",
        "priere_texte": "Seigneur, purifie et apaise la respiration et fortifie le souffle de vie.",
        "audio_fichier": "priere_thorax.mp3",
    },
    {
        "cat_cle": "coeur",
        "nom_maladie": "Oppression thoracique liée au stress / palpitations légères passagères",
        "symptomes": "Sensation de serrement léger lié au stress ou battements rapides brefs après émotion.",
        "traitement_ordonne": (
            "1. Apaisement : position assise calme, respiration lente (inspiration 4 s, expiration 6 s) et eau fraîche.\n"
            "2. Tisane relaxante : infusion douce (mélisse, citronnelle ou fleur d'oranger) hors prise de médicaments.\n"
            "3. Suivi : noter les déclencheurs et réduire le stress."
        ),
        "precautions": "URGENCE MÉDICALE si douleur thoracique forte, irradiation vers bras/mâchoire, sueurs froides, malaise ou essoufflement important.",
        "verset_reference": "Jean 14:27",
        "verset_texte": "La paix donnée par le Christ apaise le cœur et chasse la crainte.",
        "priere_texte": "Seigneur, apaise toute inquiétude, restaure la paix intérieure et renouvelle la foi.",
        "audio_fichier": "priere_poitrine.mp3",
    },

    # --- VENTRE, ESTOMAC & REINS ---
    {
        "cat_cle": "estomac",
        "nom_maladie": "Brûlures d'estomac, ballonnements et digestion difficile",
        "symptomes": "Pesanteur après repas, remontées acides légères, ballonnements ou gaz.",
        "traitement_ordonne": (
            "1. Infusion digestive : gingembre doux, menthe, citronnelle ou graines de fenouil/anis après les repas.\n"
            "2. Hygiène alimentaire : repas légers, mastication lente, ne pas se coucher juste après manger.\n"
            "3. Suivi : observer l'amélioration sur 3 à 5 jours."
        ),
        "precautions": "Éviter excès d'épices fortes, alcool, café fort ou plats très gras ; consulter si douleur vive, vomissements ou selles noires.",
        "verset_reference": "3 Jean 1:2",
        "verset_texte": "Le souhait d'une bonne santé physique accompagne l'équilibre et la prospérité de l'âme.",
        "priere_texte": "Seigneur, apaise l'estomac et accorde une digestion et une santé paisibles.",
        "audio_fichier": "priere_estomac.mp3",
    },
    {
        "cat_cle": "abdomen_intestins",
        "nom_maladie": "Spasmes abdominaux légers ou transit ralenti",
        "symptomes": "Crampes abdominales modérées, sensation de ventre gonflé ou constipation légère.",
        "traitement_ordonne": (
            "1. Hydratation & fibres : eau saine régulière et aliments riches en fibres (papaye, légumes verts).\n"
            "2. Massage abdominal : massage circulaire doux dans le sens horaire avec huile tiède.\n"
            "3. Suivi : surveiller le transit et l'hydratation sur 2 à 3 jours."
        ),
        "precautions": "Consulter rapidement si douleur abdominale intense/localisée, fièvre, vomissements répétés ou déshydratation.",
        "verset_reference": "Psaume 107:20",
        "verset_texte": "La parole de Dieu guérit et délivre de la détresse.",
        "priere_texte": "Seigneur, ramène l'équilibre et le soulagement dans tout l'organisme.",
        "audio_fichier": "priere_ventre.mp3",
    },
    {
        "cat_cle": "reins",
        "nom_maladie": "Soutien des reins et inconfort urinaire léger / prévention par hydratation",
        "symptomes": "Besoin de renforcer l'hydratation ou gêne lombaire basse légère sans fièvre ni douleur aiguë.",
        "traitement_ordonne": (
            "1. Hydratation : boire de l'eau saine répartie dans la journée selon les conseils reçus.\n"
            "2. Tisane douce : décoction légère traditionnelle (queues de cerises, hibiscus non sucré ou persil en petite quantité).\n"
            "3. Suivi : observer la clarté des urines et le confort sur 48 à 72 heures."
        ),
        "precautions": "Consulter un médecin en cas de douleur vive au flanc/dos, fièvre, brûlures urinaires marquées, sang dans les urines ou gonflements.",
        "verset_reference": "Psaume 139:14",
        "verset_texte": "L'être humain est façonné avec sagesse et merveille dans ses fonctions vitales.",
        "priere_texte": "Seigneur, garde et fortifie les fonctions vitales et accorde la sagesse du soin.",
        "audio_fichier": "priere_reins.mp3",
    },

    # --- COLONNE VERTÉBRALE & DOS ---
    {
        "cat_cle": "rachis_lombaires",
        "nom_maladie": "Lombalgie légère et fatigue de la colonne vertébrale",
        "symptomes": "Douleur sourde dans le bas du dos ou le long de la colonne après effort ou station prolongée.",
        "traitement_ordonne": (
            "1. Chaleur et friction : massage doux avec huile tiède (ricin, gingembre ou baume doux) le long du dos.\n"
            "2. Posture & repos : éviter les charges lourdes, garder le dos droit et marcher calmement.\n"
            "3. Suivi : évaluer l'évolution de la douleur sur 3 à 7 jours."
        ),
        "precautions": "Consulter rapidement si la douleur descend dans la jambe, avec fourmillements, perte de force ou après un choc.",
        "verset_reference": "Psaume 18:32",
        "verset_texte": "Dieu ceint de force et rend le chemin sûr et affermi.",
        "priere_texte": "Seigneur, soutiens la colonne et fortifie le dos avec douceur et stabilité.",
        "audio_fichier": "priere_colonne.mp3",
    },

    # --- MEMBRES INFÉRIEURS (JAMBES & PIEDS) ---
    {
        "cat_cle": "cuisses_genoux",
        "nom_maladie": "Raideur des genoux et fatigue des cuisses",
        "symptomes": "Gêne articulaire légère au genou ou lourdeur musculaire dans les cuisses.",
        "traitement_ordonne": (
            "1. Friction tiède : huile de massage ou huile végétale tiède autour du genou et sur la cuisse.\n"
            "2. Mouvement doux : mobiliser sans forcer et éviter les flexions brusques.\n"
            "3. Suivi : observer la souplesse et le confort sur 4 à 5 jours."
        ),
        "precautions": "Consulter si gonflement important, chaleur/rougeur, blocage articulaire ou traumatisme.",
        "verset_reference": "Hébreux 12:12",
        "verset_texte": "L'appel à relever et affermir les mains affaiblies et les genoux chancelants.",
        "priere_texte": "Seigneur, affermis les genoux et les jambes pour marcher en paix.",
        "audio_fichier": "priere_genoux.mp3",
    },
    {
        "cat_cle": "jambes_mollets",
        "nom_maladie": "Jambes lourdes et crampes légères du mollet",
        "symptomes": "Jambes lourdes en fin de journée ou légère crampe musculaire au mollet.",
        "traitement_ordonne": (
            "1. Élévation et massage : surélever légèrement les jambes au repos et masser du bas vers le haut avec une huile douce.\n"
            "2. Hydratation & apports : boire de l'eau et consommer des aliments riches en potassium/magnésium.\n"
            "3. Suivi : vérifier l'amélioration sur 3 à 5 jours."
        ),
        "precautions": "Consulter rapidement si une seule jambe gonfle, devient rouge, chaude ou douloureuse au mollet.",
        "verset_reference": "Psaume 119:105",
        "verset_texte": "La parole de Dieu éclaire la marche et guide sur le chemin.",
        "priere_texte": "Seigneur, allège la fatigue des jambes et dirige nos pas.",
        "audio_fichier": "priere_jambes.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Pieds fatigués, callosités ou sécheresse plantaire",
        "symptomes": "Échauffement sous la plante, peau sèche ou épaissie aux pieds et talons.",
        "traitement_ordonne": (
            "1. Bain de pieds : eau tiède (avec sel doux ou infusion apaisante) 10 à 15 min, puis séchage soigneux.\n"
            "2. Soin nourrissant : beurre de karité ou huile végétale sur plante et talons, avec chaussettes propres.\n"
            "3. Suivi : chaussures confortables et suivi sur 5 à 7 jours."
        ),
        "precautions": "Prudence accrue chez les personnes diabétiques : éviter tout instrument tranchant et consulter si plaie ou rougeur.",
        "verset_reference": "Psaume 18:36",
        "verset_texte": "Dieu élargit l'espace sous les pas afin que les pieds ne chancellent pas.",
        "priere_texte": "Seigneur, repose les pieds et garde chaque pas dans la paix.",
        "audio_fichier": "priere_pieds.mp3",
    },
]


def synchroniser_liste_maladies():
    init_db()
    conn = get_connection()
    cur = conn.cursor()

    cles_vers_id = {}

    for cat in CATEGORIES_ANATOMIQUES:
        parent_id = cles_vers_id.get(cat["parent_cle"]) if cat["parent_cle"] else None
        if parent_id is None:
            cur.execute(
                "SELECT id FROM categories_anatomiques WHERE nom = ? AND parent_id IS NULL;",
                (cat["nom"],),
            )
        else:
            cur.execute(
                "SELECT id FROM categories_anatomiques WHERE nom = ? AND parent_id = ?;",
                (cat["nom"], parent_id),
            )
        row = cur.fetchone()
        if row:
            cat_id = row[0]
            cur.execute(
                "UPDATE categories_anatomiques SET ordre_anatomique = ? WHERE id = ?;",
                (cat["ordre"], cat_id),
            )
        else:
            cur.execute(
                """
                INSERT INTO categories_anatomiques (nom, parent_id, ordre_anatomique)
                VALUES (?, ?, ?);
                """,
                (cat["nom"], parent_id, cat["ordre"]),
            )
            cat_id = cur.lastrowid

        cles_vers_id[cat["cle"]] = cat_id

    ajoutees = 0
    for item in LISTE_MALADIES:
        cat_id = cles_vers_id.get(item["cat_cle"])
        if not cat_id:
            continue
        texte_precautions = item["precautions"]
        segments_alerte = [
            segment.strip()
            for segment in texte_precautions.replace(" ; ", ";").split(";")
            if any(
                terme in segment.casefold()
                for terme in ("consulter", "urgence", "urgence médicale")
            )
        ]
        signes_alerte = " ".join(segments_alerte) or texte_precautions
        cur.execute("SELECT id FROM maladies_traitements WHERE nom_maladie = ?;", (item["nom_maladie"],))
        existante = cur.fetchone()
        if existante is not None:
            cur.execute(
                "UPDATE maladies_traitements SET signes_alerte=? WHERE id=?;",
                (signes_alerte, existante[0]),
            )
        else:
            cur.execute(
                """
                INSERT INTO maladies_traitements (
                    categorie_id, nom_maladie, symptomes, traitement_ordonne,
                    precautions, signes_alerte, verset_reference, verset_texte,
                    priere_texte, audio_fichier
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    cat_id,
                    item["nom_maladie"],
                    item["symptomes"],
                    item["traitement_ordonne"],
                    item["precautions"],
                    signes_alerte,
                    item["verset_reference"],
                    item["verset_texte"],
                    item["priere_texte"],
                    item["audio_fichier"],
                ),
            )
            ajoutees += 1

    conn.commit()
    conn.close()
    return len(CATEGORIES_ANATOMIQUES), ajoutees


if __name__ == "__main__":
    nb_cats, nb_mal = synchroniser_liste_maladies()
    print(f"Liste synchronisée : {nb_cats} catégories, {nb_mal} nouvelles maladies ajoutées.")# --- AJOUTS SUPPLÉMENTAIRES : TÊTE ---
    {
        "cat_cle": "cheveux",
        "nom_maladie": "Pellicules tenaces et démangeaisons du cuir chevelu",
        "symptomes": "Pellicules blanches ou jaunâtres, démangeaisons fréquentes sur le crâne.",
        "traitement_ordonne": (
            "1. Décoction / infusion : feuilles de neem, citronnelle ou romarin refroidie, appliquée en lotion sur le cuir chevelu 2 à 3 fois/semaine.\n"
            "2. Huile légère : quelques gouttes d'huile de coco ou d'olive massées doucement avant le lavage.\n"
            "3. Suivi : observer la diminution des pellicules sur 2 à 3 semaines."
        ),
        "precautions": "Éviter de gratter avec les ongles pour ne pas créer de plaies ; consulter si croûtes épaisses ou suintement.",
        "verset_reference": "Psaume 103:3",
        "verset_texte": "Dieu pardonne les fautes et relève le corps de toutes ses maladies.",
        "priere_texte": "Seigneur, purifie et apaise le cuir chevelu et accorde la santé complète.",
        "audio_fichier": "priere_pellicules.mp3",
    },
    {
        "cat_cle": "front",
        "nom_maladie": "Lourdeur frontale et sinusite légère",
        "symptomes": "Pression au-dessus des sourcils ou du front, gêne en baissant la tête.",
        "traitement_ordonne": (
            "1. Vapeur apaisante : inhalation de vapeur d'eau chaude avec feuilles d'eucalyptus ou de basilic (5 à 7 min, yeux fermés).\n"
            "2. Tisane chaude : infusion de gingembre et citron, 1 à 2 tasses/jour.\n"
            "3. Suivi : hydratation abondante et évaluation sur 3 à 5 jours."
        ),
        "precautions": "Consulter si fièvre élevée, douleur intense du visage ou troubles de la vue.",
        "verset_reference": "Psaume 4:8",
        "verset_texte": "Le repos et le sommeil paisible sont donnés par Dieu qui assure la sécurité.",
        "priere_texte": "Seigneur, soulage la tête et le front et donne le calme.",
        "audio_fichier": "priere_sinus_front.mp3",
    },
    {
        "cat_cle": "yeux",
        "nom_maladie": "Fatigue oculaire et paupières irritées",
        "symptomes": "Yeux fatigués après lecture ou écran, paupières lourdes ou légèrement irritées.",
        "traitement_ordonne": (
            "1. Compresse douce : compresse propre imbibée d'eau fraîche ou d'infusion refroidie posée sur les paupières fermées 5 à 10 min.\n"
            "2. Repos visuel : pause régulière loin des écrans et bon éclairage.\n"
            "3. Suivi : vérifier le confort visuel sur 2 à 3 jours."
        ),
        "precautions": "Ne jamais mettre de plante, citron, huile ou poudre directement dans l'œil ; consulter si douleur oculaire, baisse de vision ou écoulement.",
        "verset_reference": "Ésaïe 53:5",
        "verset_texte": "Par le sacrifice du Serviteur souffrant, la guérison et la paix nous sont acquises.",
        "priere_texte": "Seigneur Yeshoua Rapha, garde la clarté et le repos des yeux.",
        "audio_fichier": "priere_yeux_fatigue.mp3",
    },
    {
        "cat_cle": "nez",
        "nom_maladie": "Sécheresse nasale et petits saignements légers",
        "symptomes": "Muqueuse nasale sèche, croûtes légères ou petit saignement de nez bénin.",
        "traitement_ordonne": (
            "1. Arrêt doux : s'asseoir droit, pencher légèrement la tête en avant et pincer souplement l'aile du nez quelques minutes.\n"
            "2. Hydratation locale : très fine trace d'huile végétale douce (coco ou vaseline simple) à l'entrée des narines, 1 à 2 fois/jour.\n"
            "3. Suivi : éviter de se moucher fort pendant 24 h et observer sur 3 jours."
        ),
        "precautions": "Consulter rapidement si le saignement ne s'arrête pas après 15-20 minutes, est abondant ou survient après un choc.",
        "verset_reference": "Proverbes 4:22",
        "verset_texte": "Les paroles de sagesse apportent la vie et la santé à tout le corps.",
        "priere_texte": "Seigneur, protège et apaise les voies nasales dans la paix.",
        "audio_fichier": "priere_nez_sec.mp3",
    },
    {
        "cat_cle": "bouche",
        "nom_maladie": "Sensibilité des gencives et langue chargée",
        "symptomes": "Gencives sensibles au brossage, dépôt blanchâtre léger sur la langue, haleine chargée.",
        "traitement_ordonne": (
            "1. Bain de bouche : décoction tiède de feuilles de goyavier, clou de girofle très léger ou eau tiède légèrement salée (recracher).\n"
            "2. Hygiène douce : brossage souple des dents et nettoyage délicat de la langue.\n"
            "3. Suivi : observer l'amélioration sur 4 à 6 jours."
        ),
        "precautions": "Éviter les solutions trop concentrées qui brûlent la muqueuse ; consulter si saignement gingival abondant, douleur dentaire forte ou gonflement.",
        "verset_reference": "Psaume 103:2-3",
        "verset_texte": "Bénir le Seigneur pour sa bonté et pour la guérison qu'il accorde.",
        "priere_texte": "Seigneur, restaure la bouche et la langue et donne une santé durable.",
        "audio_fichier": "priere_gencives.mp3",
    },

    # --- AJOUTS SUPPLÉMENTAIRES : COU, POITRINE, VENTRE & DOS ---
    {
        "cat_cle": "nuque",
        "nom_maladie": "Torticolis léger et douleur latérale du cou",
        "symptomes": "Douleur localisée d'un côté du cou, difficulté à tourner la tête vers ce côté.",
        "traitement_ordonne": (
            "1. Chaleur & huile : massage très doux avec huile tiède (ricin, palme douce ou huile de massage) sans forcer.\n"
            "2. Repos cervical : éviter les mouvements brusques et maintenir la chaleur locale.\n"
            "3. Suivi : évaluer la mobilité sur 2 à 4 jours."
        ),
        "precautions": "Consulter en urgence si fièvre, maux de tête intenses, fourmillements dans le bras ou traumatisme.",
        "verset_reference": "Matthieu 11:28",
        "verset_texte": "Le Seigneur invite ceux qui sont fatigués et chargés à venir trouver le repos.",
        "priere_texte": "Seigneur, délie la contracture et ramène la souplesse dans le cou.",
        "audio_fichier": "priere_torticolis.mp3",
    },
    {
        "cat_cle": "thorax_poumons",
        "nom_maladie": "Encombrement thoracique et toux grasse légère",
        "symptomes": "Toux productive modérée, sensation d'encombrement dans le thorax sans essoufflement sévère.",
        "traitement_ordonne": (
            "1. Infusion respiratoire : décoction/infusion chaude de gingembre, citron, thym ou feuilles d'eucalyptus/citronnelle, 2 tasses/jour.\n"
            "2. Soin du torse : friction douce avec un baume ou huile tiède sur le thorax.\n"
            "3. Suivi : boire de l'eau et suivre l'évolution sur 3 à 5 jours."
        ),
        "precautions": "Consulter rapidement si difficulté à respirer, douleur thoracique, fièvre élevée ou toux avec sang.",
        "verset_reference": "Psaume 118:17",
        "verset_texte": "La confiance en Dieu garde la vie et permet de témoigner de ses œuvres.",
        "priere_texte": "Seigneur, allège la poitrine et fortifie la respiration.",
        "audio_fichier": "priere_toux_grasse.mp3",
    },
    {
        "cat_cle": "estomac",
        "nom_maladie": "Acidité gastrique et lourdeur après repas copieux",
        "symptomes": "Remontées acides, sensation de brûlure ou lourdeur haute dans l'estomac après manger.",
        "traitement_ordonne": (
            "1. Tisane digestive : infusion tiède de gingembre doux, camomille, menthe ou citronnelle après le repas.\n"
            "2. Alimentation : fractionner les repas, éviter les plats très épicés, gras ou acides le soir.\n"
            "3. Suivi : observer l'apaisement sur 3 à 5 jours."
        ),
        "precautions": "Consulter si douleurs gastriques récurrentes, vomissements, amaigrissement ou selles très foncées.",
        "verset_reference": "3 Jean 1:2",
        "verset_texte": "Le souhait d'une bonne santé physique accompagne l'équilibre et la prospérité de l'âme.",
        "priere_texte": "Seigneur, apaise l'estomac et donne la paix dans tout le corps.",
        "audio_fichier": "priere_acidite.mp3",
    },
    {
        "cat_cle": "abdomen_intestins",
        "nom_maladie": "Ballonnements abdominaux et gaz intestinaux",
        "symptomes": "Ventre tendu, gargouillements, ballonnements et inconfort digestif léger.",
        "traitement_ordonne": (
            "1. Plantes carminatives : infusion tiède de gingembre, fenouil, anis ou menthe, 1 à 2 fois/jour.\n"
            "2. Massage du ventre : mouvements circulaires doux dans le sens des aiguilles d'une montre avec huile tiède.\n"
            "3. Suivi : marcher un peu après les repas et vérifier sur 2 à 4 jours."
        ),
        "precautions": "Consulter si douleur abdominale forte, fièvre, vomissements ou arrêt des gaz/selles.",
        "verset_reference": "Psaume 107:20",
        "verset_texte": "La parole de Dieu guérit et délivre de la détresse.",
        "priere_texte": "Seigneur, apaise le ventre et rétablis le confort digestif.",
        "audio_fichier": "priere_ballonnements.mp3",
    },
    {
        "cat_cle": "rachis_lombaires",
        "nom_maladie": "Douleur dorsale et tension entre les omoplates",
        "symptomes": "Raideur ou douleur sourde au milieu du dos / omoplates après posture assise ou effort.",
        "traitement_ordonne": (
            "1. Massage & chaleur : friction douce avec huile tiède (ricin, gingembre ou baume doux) sur le dos.\n"
            "2. Posture : redresser les épaules, faire des pauses régulières et éviter les charges lourdes.\n"
            "3. Suivi : suivre l'évolution sur 3 à 6 jours."
        ),
        "precautions": "Consulter rapidement si douleur irradiant vers la poitrine, essoufflement, fièvre ou engourdissement.",
        "verset_reference": "Psaume 18:32",
        "verset_texte": "Dieu ceint de force et rend le chemin sûr et affermi.",
        "priere_texte": "Seigneur, soutiens le dos et fortifie chaque vertèbre dans la paix.",
        "audio_fichier": "priere_dos_omoplates.mp3",
    },# --- AJOUTS SUPPLÉMENTAIRES : GORGE, CŒUR, REINS, JAMBES & PIEDS ---
    {
        "cat_cle": "gorge_parties",
        "nom_maladie": "Sécheresse de la gorge et fatigue vocale",
        "symptomes": "Gorge sèche, picotements après avoir parlé longtemps, voix fatiguée.",
        "traitement_ordonne": (
            "1. Boisson adoucissante : infusion tiède de gingembre doux, citron ou feuilles de citronnelle/miel (si > 1 an), 1 à 2 tasses/jour.\n"
            "2. Gargarisme léger : eau tiède légèrement salée ou infusion de feuilles de goyavier (à recracher).\n"
            "3. Suivi : éviter de crier ou forcer la voix et observer sur 3 jours."
        ),
        "precautions": "Consulter si extinction de voix durable (> 1 semaine), douleur aiguë ou difficulté respiratoire.",
        "verset_reference": "Psaume 103:2-3",
        "verset_texte": "Bénir le Seigneur pour sa bonté et pour la guérison qu'il accorde.",
        "priere_texte": "Seigneur, apaise la gorge et restaure la clarté de la voix.",
        "audio_fichier": "priere_voix_gorge.mp3",
    },
    {
        "cat_cle": "coeur",
        "nom_maladie": "Fatigue nerveuse avec sensation de poids sur le torse",
        "symptomes": "Lourdeur thoracique légère associée au surmenage, manque de sommeil ou nervosité.",
        "traitement_ordonne": (
            "1. Respiration calme : s'asseoir, inspirer lentement sur 4 secondes et expirer sur 6 secondes pendant 5 minutes.\n"
            "2. Tisane calmante : infusion tiède de mélisse, citronnelle ou verveine en fin de journée.\n"
            "3. Suivi : prioriser le sommeil et évaluer le ressenti sur 3 à 5 jours."
        ),
        "precautions": "URGENCE MÉDICALE si douleur forte dans la poitrine, essoufflement, malaise, sueurs ou douleur vers le bras/mâchoire.",
        "verset_reference": "Jean 14:27",
        "verset_texte": "La paix donnée par le Christ apaise le cœur et chasse la crainte.",
        "priere_texte": "Seigneur, garde le cœur dans la paix et délivre de toute anxiété.",
        "audio_fichier": "priere_coeur_paix.mp3",
    },
    {
        "cat_cle": "reins",
        "nom_maladie": "Sensation de fatigue rénale et besoin d'hydratation",
        "symptomes": "Légère gêne lombaire basse après chaleur ou déshydratation, urines un peu foncées sans douleur aiguë.",
        "traitement_ordonne": (
            "1. Hydratation : boire de l'eau saine régulièrement dans la journée selon les conseils reçus.\n"
            "2. Infusion douce : décoction légère traditionnelle (queues de cerises, hibiscus non sucré ou persil en petite quantité), 1 tasse/jour.\n"
            "3. Suivi : surveiller la couleur des urines et le confort pendant 48 à 72 heures."
        ),
        "precautions": "Consulter un médecin si douleur vive au dos/flanc, fièvre, brûlures urinaires, sang dans les urines ou œdèmes.",
        "verset_reference": "Psaume 139:14",
        "verset_texte": "L'être humain est façonné avec sagesse et merveille dans ses fonctions vitales.",
        "priere_texte": "Seigneur, soutiens et protège les reins et accorde la sagesse du soin.",
        "audio_fichier": "priere_reins_hydratation.mp3",
    },
    {
        "cat_cle": "cuisses_genoux",
        "nom_maladie": "Douleur articulaire légère du genou après marche",
        "symptomes": "Tiraillement ou gêne au genou après marche prolongée ou montée d'escaliers.",
        "traitement_ordonne": (
            "1. Massage à l'huile : friction douce avec huile tiède (ricin, coco ou huile de massage) autour du genou.\n"
            "2. Repos articulaire : éviter les efforts brusques et poser les jambes au repos.\n"
            "3. Suivi : vérifier la gêne à la marche sur 3 à 5 jours."
        ),
        "precautions": "Consulter si gonflement important, rougeur/chaleur, blocage du genou ou chute.",
        "verset_reference": "Hébreux 12:12",
        "verset_texte": "L'appel à relever et affermir les mains affaiblies et les genoux chancelants.",
        "priere_texte": "Seigneur, fortifie les genoux et donne de marcher sans douleur.",
        "audio_fichier": "priere_genou_marche.mp3",
    },
    {
        "cat_cle": "jambes_mollets",
        "nom_maladie": "Contracture du mollet et fatigue des jambes",
        "symptomes": "Mollet tendu ou sensible après station debout ou effort physique.",
        "traitement_ordonne": (
            "1. Massage ascendant : masser délicatement le mollet avec huile tiède ou baume doux.\n"
            "2. Détente & hydratation : étirement très doux, surélévation légère des jambes et eau.\n"
            "3. Suivi : observer l'évolution sur 3 à 4 jours."
        ),
        "precautions": "Consulter rapidement si gonflement d'une seule jambe, chaleur/rougeur localisée ou douleur vive persistante.",
        "verset_reference": "Psaume 119:105",
        "verset_texte": "La parole de Dieu éclaire la marche et guide sur le chemin.",
        "priere_texte": "Seigneur, relâche les tensions des mollets et fortifie les jambes.",
        "audio_fichier": "priere_mollet.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Talons fendillés et sécheresse des pieds",
        "symptomes": "Peau sèche, rugueuse ou petites gerçures superficielles sur les talons et plantes des pieds.",
        "traitement_ordonne": (
            "1. Trempage doux : bain de pieds à l'eau tiède 10 à 15 min, puis séchage soigneux avec une serviette propre.\n"
            "2. Baume nourrissant : beurre de karité ou huile végétale (ricin/coco/karité) massée sur les talons le soir, avec chaussettes propres.\n"
            "3. Suivi : vérifier l'assouplissement des talons sur 5 à 7 jours."
        ),
        "precautions": "Prudence particulière chez les diabétiques : éviter tout outil tranchant et consulter en cas de plaie ou rougeur.",
        "verset_reference": "Psaume 18:36",
        "verset_texte": "Dieu élargit l'espace sous les pas afin que les pieds ne chancellent pas.",
        "priere_texte": "Seigneur, restaure la peau des pieds et garde chaque pas en paix.",
        "audio_fichier": "priere_talons.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Échauffement et transpiration des pieds",
        "symptomes": "Sensation de chaleur sous les pieds, humidité ou inconfort dans des chaussures fermées.",
        "traitement_ordonne": (
            "1. Lavage et aération : laver les pieds à l'eau fraîche ou tiède, bien sécher entre les orteils et aérer les pieds.\n"
            "2. Bain apaisant : eau tiède avec infusion légère de feuilles apaisantes ou sel doux, 10 min.\n"
            "3. Suivi : changer de chaussettes chaque jour et observer sur 4 à 5 jours."
        ),
        "precautions": "Consulter si démangeaisons entre les orteils qui s'étendent, fissures ou signes d'infection.",
        "verset_reference": "Psaume 18:36",
        "verset_texte": "Dieu élargit l'espace sous les pas afin que les pieds ne chancellent pas.",
        "priere_texte": "Seigneur, apaise l'échauffement des pieds et accorde le confort.",
        "audio_fichier": "priere_pieds_chauds.mp3",
    },
    {
        "cat_cle": "poignets_mains",
        "nom_maladie": "Fatigue des mains après travaux manuels",
        "symptomes": "Paumes sensibles, doigts un peu raides ou sécheresse après travail manuel.",
        "traitement_ordonne": (
            "1. Bain et massage : tremper les mains 10 min dans l'eau tiède, puis masser avec huile de coco, ricin ou karité.\n"
            "2. Repos : accorder des pauses régulières aux mains.\n"
            "3. Suivi : vérifier la souplesse sur 3 à 5 jours."
        ),
        "precautions": "Consulter si douleur vive, gonflement marqué, fourmillements persistants ou coupure profonde.",
        "verset_reference": "Psaume 90:17",
        "verset_texte": "Que la bienveillance de Dieu soutienne et affermisse l'ouvrage de nos mains.",
        "priere_texte": "Seigneur, repose et fortifie les mains après l'effort.",
        "audio_fichier": "priere_mains_fatigue.mp3",
    },# --- AJOUTS SUPPLÉMENTAIRES : TÊTE, GORGE, CŒUR, REINS, BRAS & PIEDS ---
    {
        "cat_cle": "bouche",
        "nom_maladie": "Langue sensible et légère irritation buccale après repas chaud",
        "symptomes": "Picotement sur le bout de la langue ou muqueuse buccale sensible après boisson/plat chaud.",
        "traitement_ordonne": (
            "1. Refroidissement et apaisement : rincer la bouche à l'eau fraîche ou tiède, puis faire un bain de bouche doux à l'infusion tiède de feuilles de goyavier ou camomille (recracher).\n"
            "2. Protection : éviter les aliments acides, pimentés ou croquants durs pendant 48 heures.\n"
            "3. Suivi : observer la cicatrisation de la langue sur 3 à 5 jours."
        ),
        "precautions": "Consulter si brûlure profonde, cloque importante, douleur qui s'aggrave ou difficulté à avaler.",
        "verset_reference": "Proverbes 4:22",
        "verset_texte": "Les paroles de sagesse apportent la vie et la santé à tout le corps.",
        "priere_texte": "Seigneur, apaise et restaure la langue et accorde la paix dans la parole.",
        "audio_fichier": "priere_langue_sensible.mp3",
    },
    {
        "cat_cle": "gorge_parties",
        "nom_maladie": "Picotement de la gorge au réveil et air sec",
        "symptomes": "Gorge un peu sèche ou irritée le matin, besoin de s'éclaircir la voix.",
        "traitement_ordonne": (
            "1. Hydratation matinale : boire un verre d'eau tiède ou une infusion douce (gingembre léger, citronnelle ou citron) au réveil.\n"
            "2. Gargarisme : gargarisme à l'eau tiède légèrement salée ou infusion tiède de sauge/goyavier (recracher).\n"
            "3. Suivi : aérer la pièce et observer l'évolution sur 3 à 4 jours."
        ),
        "precautions": "Consulter si fièvre, ganglions douloureux au cou, douleur forte ou gêne respiratoire.",
        "verset_reference": "Psaume 103:2-3",
        "verset_texte": "Bénir le Seigneur pour sa bonté et pour la guérison qu'il accorde.",
        "priere_texte": "Seigneur, garde la gorge douce et fortifie le souffle dès le matin.",
        "audio_fichier": "priere_gorge_matin.mp3",
    },
    {
        "cat_cle": "epaules_bras",
        "nom_maladie": "Gêne du coude et raideur de l'avant-bras",
        "symptomes": "Sensibilité sur l'extérieur ou l'intérieur du coude et tension de l'avant-bras lors de gestes répétés.",
        "traitement_ordonne": (
            "1. Friction tiède : masser le coude et l'avant-bras avec une huile tiède (ricin, coco ou huile de massage) pendant 5 min, 1 à 2 fois/jour.\n"
            "2. Repos relatif : limiter les mouvements répétitifs et le port de charges lourdes.\n"
            "3. Suivi : évaluer la douleur sur 4 à 7 jours."
        ),
        "precautions": "Consulter si gonflement chaud/rouge, blocage du coude, perte de force ou choc récent.",
        "verset_reference": "Ésaïe 40:29",
        "verset_texte": "Dieu redonne de la force à celui qui est fatigué et augmente la vigueur.",
        "priere_texte": "Seigneur, fortifie le coude et le bras et accorde le soulagement.",
        "audio_fichier": "priere_coude.mp3",
    },
    {
        "cat_cle": "coeur",
        "nom_maladie": "Tension émotionnelle et serrement thoracique léger passager",
        "symptomes": "Légère sensation de serrement au milieu du torse lors d'une contrariété ou d'une fatigue.",
        "traitement_ordonne": (
            "1. Calme et respiration : s'asseoir, pratiquer une respiration lente et profonde pendant 5 minutes et boire un peu d'eau.\n"
            "2. Infusion apaisante : tisane tiède de mélisse, citronnelle ou fleur d'oranger (hors prise de médicaments).\n"
            "3. Suivi : noter les moments de stress et favoriser le repos sur 3 à 5 jours."
        ),
        "precautions": "URGENCE MÉDICALE si douleur thoracique forte, pression qui serre fortement, douleur vers le bras/épaule/mâchoire, essoufflement ou sueurs froides.",
        "verset_reference": "Jean 14:27",
        "verset_texte": "La paix donnée par le Christ apaise le cœur et chasse la crainte.",
        "priere_texte": "Seigneur, dépose ta paix dans le cœur et apaise toute tension.",
        "audio_fichier": "priere_torse_paix.mp3",
    },
    {
        "cat_cle": "reins",
        "nom_maladie": "Inconfort urinaire léger et besoin de drainer en douceur",
        "symptomes": "Gêne légère sans fièvre ni douleur aiguë, urines concentrées par manque d'eau.",
        "traitement_ordonne": (
            "1. Hydratation régulière : boire de l'eau saine par petites prises dans la journée selon les conseils reçus.\n"
            "2. Décoction douce : infusion/décoction légère traditionnelle (queues de cerises, hibiscus non sucré ou persil en petite dose), 1 tasse/jour.\n"
            "3. Suivi : observer l'hydratation et l'évolution sur 48 à 72 heures."
        ),
        "precautions": "Consulter un médecin en cas de douleur vive au flanc/dos, fièvre, brûlures urinaires marquées, sang ou gonflements (visage, mains, pieds).",
        "verset_reference": "Psaume 139:14",
        "verset_texte": "L'être humain est façonné avec sagesse et merveille dans ses fonctions vitales.",
        "priere_texte": "Seigneur, veille sur les reins et donne la sagesse pour prendre soin du corps.",
        "audio_fichier": "priere_reins_doux.mp3",
    },
    {
        "cat_cle": "rachis_lombaires",
        "nom_maladie": "Raideur lombaire matinale et fatigue du bas du dos",
        "symptomes": "Bas du dos raide au lever ou après être resté assis longtemps.",
        "traitement_ordonne": (
            "1. Chaleur et massage : appliquer une compresse tiède ou masser le bas du dos avec une huile tiède (ricin, gingembre ou baume doux).\n"
            "2. Mouvement doux : marcher calmement quelques minutes et éviter de se pencher brusquement avec charge.\n"
            "3. Suivi : évaluer la raideur matinale sur 4 à 7 jours."
        ),
        "precautions": "Consulter rapidement si douleur irradiant dans la jambe, fourmillements, perte de force ou traumatisme.",
        "verset_reference": "Psaume 18:32",
        "verset_texte": "Dieu ceint de force et rend le chemin sûr et affermi.",
        "priere_texte": "Seigneur, assouplis et fortifie le bas du dos pour une journée paisible.",
        "audio_fichier": "priere_lombaires_matin.mp3",
    },
    {
        "cat_cle": "jambes_mollets",
        "nom_maladie": "Fatigue de la cheville et raideur après marche prolongée",
        "symptomes": "Cheville un peu raide ou tiraillement après longue marche ou station debout.",
        "traitement_ordonne": (
            "1. Repos et élévation : s'asseoir ou s'allonger en surélevant légèrement la cheville, puis masser doucement avec une huile végétale.\n"
            "2. Bain tiède : trempage doux 10 minutes si pas de gonflement chaud/rouge.\n"
            "3. Suivi : observer la souplesse de la cheville sur 3 à 5 jours."
        ),
        "precautions": "Consulter si entorse, gonflement important, douleur vive à l'appui ou rougeur/chaleur.",
        "verset_reference": "Psaume 119:105",
        "verset_texte": "La parole de Dieu éclaire la marche et guide sur le chemin.",
        "priere_texte": "Seigneur, affermis les chevilles et guide nos pas dans la sécurité.",
        "audio_fichier": "priere_cheville.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Peau rugueuse sous l'avant-pied et fatigue plantaire",
        "symptomes": "Rugasité sous la plante des pieds, légère sensibilité en marchant pieds nus ou sur sol dur.",
        "traitement_ordonne": (
            "1. Bain de pieds : eau tiède (avec infusion apaisante ou sel doux) pendant 10 à 15 min, puis séchage soigneux.\n"
            "2. Hydratation : masser avec du beurre de karité ou de l'huile de coco/ricin le soir et porter des chaussettes propres.\n"
            "3. Suivi : observer l'adoucissement de la peau sur 5 à 7 jours."
        ),
        "precautions": "Prudence particulière chez les personnes diabétiques : éviter tout objet tranchant et consulter si plaie, fissure profonde ou rougeur.",
        "verset_reference": "Psaume 18:36",
        "verset_texte": "Dieu élargit l'espace sous les pas afin que les pieds ne chancellent pas.",
        "priere_texte": "Seigneur, restaure et repose les pieds pour marcher avec assurance.",
        "audio_fichier": "priere_avant_pied.mp3",
    },# --- AJOUTS SUPPLÉMENTAIRES : CUIR CHEVELU, SINUS, GORGE, CŒUR, REINS, HANCHES & PIEDS ---
    {
        "cat_cle": "cheveux",
        "nom_maladie": "Cuir chevelu irrité après tressage serré ou traction",
        "symptomes": "Sensibilité ou petites bosses douloureuses sur le cuir chevelu après coiffure tirée.",
        "traitement_ordonne": (
            "1. Soulagement de la traction : desserrer ou retirer la coiffure qui tire afin de libérer les racines.\n"
            "2. Huile calmante : masser très doucement avec une huile végétale apaisante (coco, ricin ou karité fondu), 1 à 2 fois/jour.\n"
            "3. Suivi : vérifier la disparition de la sensibilité sur 3 à 5 jours."
        ),
        "precautions": "Éviter de refaire une coiffure serrée tant que la zone est sensible ; consulter si boutons purulents ou perte de cheveux localisée.",
        "verset_reference": "Luc 12:7",
        "verset_texte": "Dieu veille sur chaque détail de notre être, jusque dans les moindres cheveux de la tête.",
        "priere_texte": "Seigneur Yeshoua Rapha, apaise et restaure le cuir chevelu dans la douceur.",
        "audio_fichier": "priere_traction_cheveux.mp3",
    },
    {
        "cat_cle": "nez",
        "nom_maladie": "Éternuements fréquents et irritation nasale à la poussière",
        "symptomes": "Éternuements répétés, nez qui gratte ou coule clair après exposition à la poussière ou au vent.",
        "traitement_ordonne": (
            "1. Rinçage / vapeur douce : inhalation légère de vapeur d'eau tiède (avec citronnelle ou eucalyptus doux, 5 min) ou nettoyage doux à l'eau propre.\n"
            "2. Tisane : infusion tiède de gingembre et citron, 1 à 2 tasses/jour.\n"
            "3. Suivi : éviter l'exposition directe à la poussière et observer sur 3 à 5 jours."
        ),
        "precautions": "Consulter si gêne respiratoire, respiration sifflante ou symptômes qui persistent sans amélioration.",
        "verset_reference": "Psaume 103:3",
        "verset_texte": "Dieu pardonne les fautes et relève le corps de toutes ses maladies.",
        "priere_texte": "Seigneur, protège et apaise les voies nasales et le souffle.",
        "audio_fichier": "priere_nez_poussiere.mp3",
    },
    {
        "cat_cle": "gorge_parties",
        "nom_maladie": "Gorge irritée après exposition au froid ou à la poussière",
        "symptomes": "Sensation de brûlure légère ou grattement dans la gorge après air frais ou poussiéreux.",
        "traitement_ordonne": (
            "1. Gargarisme tiède : gargarisme avec eau tiède légèrement salée ou infusion tiède de feuilles de goyavier/sauge (recracher), 2 fois/jour.\n"
            "2. Boisson chaude : infusion tiède de gingembre, citron et citronnelle, 1 à 2 tasses/jour.\n"
            "3. Suivi : garder la gorge au chaud et suivre l'évolution sur 3 à 4 jours."
        ),
        "precautions": "Consulter rapidement en cas de difficulté à respirer, douleur forte en avalant ou forte fièvre.",
        "verset_reference": "Psaume 103:2-3",
        "verset_texte": "Bénir le Seigneur pour sa bonté et pour la guérison qu'il accorde.",
        "priere_texte": "Père, fortifie la gorge et garde la respiration paisible.",
        "audio_fichier": "priere_gorge_froid.mp3",
    },
    {
        "cat_cle": "coeur",
        "nom_maladie": "Palpitations légères après excès de caféine ou manque de sommeil",
        "symptomes": "Perception de battements du cœur un peu rapides ou irréguliers après café/thé fort ou nuit courte.",
        "traitement_ordonne": (
            "1. Arrêt des stimulants : éviter café, boissons énergisantes ou thé très fort et boire de l'eau calme.\n"
            "2. Respiration et repos : s'allonger ou s'asseoir au calme, respirer lentement et prendre une tisane douce (mélisse ou citronnelle).\n"
            "3. Suivi : récupérer un bon sommeil et observer sur 48 heures."
        ),
        "precautions": "URGENCE MÉDICALE si douleur thoracique, essoufflement, vertiges, malaise ou battements très rapides persistants.",
        "verset_reference": "Jean 14:27",
        "verset_texte": "La paix donnée par le Christ apaise le cœur et chasse la crainte.",
        "priere_texte": "Seigneur, ramène le calme dans le cœur et accorde un repos réparateur.",
        "audio_fichier": "priere_palpitations_calme.mp3",
    },
    {
        "cat_cle": "reins",
        "nom_maladie": "Lourdeur lombaire basse liée à une faible hydratation journalière",
        "symptomes": "Sensation de lourdeur dans le bas du dos/flancs en fin de journée quand on a peu bu d'eau.",
        "traitement_ordonne": (
            "1. Hydratation progressive : boire de l'eau saine régulièrement tout au long de la journée selon les conseils reçus.\n"
            "2. Infusion douce : décoction légère traditionnelle (queues de cerises, hibiscus non sucré ou persil en petite quantité), 1 tasse/jour.\n"
            "3. Suivi : surveiller l'hydratation et l'aisance lombaire sur 48 à 72 heures."
        ),
        "precautions": "Consulter un médecin en cas de douleur aiguë, fièvre, brûlures urinaires, sang dans les urines ou œdèmes.",
        "verset_reference": "Psaume 139:14",
        "verset_texte": "L'être humain est façonné avec sagesse et merveille dans ses fonctions vitales.",
        "priere_texte": "Seigneur, veille sur les reins et guide nos habitudes de santé.",
        "audio_fichier": "priere_reins_lombaire.mp3",
    },
    {
        "cat_cle": "cuisses_genoux",
        "nom_maladie": "Raideur de la hanche et tiraillement de la cuisse",
        "symptomes": "Gêne en levant la jambe ou tiraillement musculaire sur la cuisse après effort ou position assise prolongée.",
        "traitement_ordonne": (
            "1. Massage à l'huile tiède : masser la hanche et la cuisse avec une huile végétale tiède (ricin, coco ou huile de massage) pendant 5 à 8 min.\n"
            "2. Étirement et marche douce : marcher calmement sans forcer ni faire de mouvements brusques.\n"
            "3. Suivi : observer la souplesse sur 3 à 5 jours."
        ),
        "precautions": "Consulter si douleur vive soudaine, impossibilité de marcher, gonflement ou traumatisme.",
        "verset_reference": "Hébreux 12:12",
        "verset_texte": "L'appel à relever et affermir les mains affaiblies et les genoux chancelants.",
        "priere_texte": "Seigneur, fortifie les hanches et les cuisses pour un mouvement libre et paisible.",
        "audio_fichier": "priere_hanche_cuisse.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Fatigue des orteils et inconfort après chaussures serrées",
        "symptomes": "Orteils sensibles, légèrement comprimés ou échauffés après port de chaussures étroites.",
        "traitement_ordonne": (
            "1. Libération et bain tiède : retirer les chaussures serrées et tremper les pieds 10 à 15 min dans l'eau tiède.\n"
            "2. Soin doux : sécher soigneusement et masser les orteils avec du beurre de karité ou de l'huile végétale douce.\n"
            "3. Suivi : porter des chaussures larges et confortables et vérifier sur 3 à 5 jours."
        ),
        "precautions": "Prudence accrue chez les personnes diabétiques : éviter tout objet tranchant et consulter si rougeur, gonflement ou plaie.",
        "verset_reference": "Psaume 18:36",
        "verset_texte": "Dieu élargit l'espace sous les pas afin que les pieds ne chancellent pas.",
        "priere_texte": "Seigneur, apaise les orteils et garde la marche légère et sûre.",
        "audio_fichier": "priere_orteils.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Sécheresse des pieds en saison sèche ou poussiéreuse",
        "symptomes": "Peau des pieds terne, sèche ou qui pèle légèrement sous l'effet de la sécheresse ambiante.",
        "traitement_ordonne": (
            "1. Bain tiède : tremper les pieds 10 min dans l'eau tiède, puis sécher délicatement.\n"
            "2. Nourriture intense : appliquer du beurre de karité ou de l'huile de coco/ricin sur tout le pied et enfiler des chaussettes propres.\n"
            "3. Suivi : répéter le soin le soir et observer la souplesse sur 5 à 7 jours."
        ),
        "precautions": "Consulter si fissures profondes, saignements, démangeaisons sévères ou terrain diabétique.",
        "verset_reference": "Psaume 18:36",
        "verset_texte": "Dieu élargit l'espace sous les pas afin que les pieds ne chancellent pas.",
        "priere_texte": "Seigneur, restaure et protège la peau des pieds dans la paix.",
        "audio_fichier": "priere_pieds_secs.mp3",
    },# --- AJOUTS MASSIFS (+48 MALADIES) : DE LA TÊTE AUX PIEDS ---

    # 1. TÊTE (Cheveux, Front, Yeux, Nez, Bouche) — 12 maladies
    {
        "cat_cle": "cheveux",
        "nom_maladie": "Cheveux cassants et pointes fourchues sèches",
        "symptomes": "Pointes sèches qui se dédoublent, cheveux ternes et cassants au peignage.",
        "traitement_ordonne": (
            "1. Bain d'huile : appliquer huile de coco, ricin ou karité fondu tiède sur les longueurs et pointes 30 min avant le lavage, 2 fois/semaine.\n"
            "2. Rinçage : infusion tiède de feuilles de moringa ou d'hibiscus, 1 fois/semaine.\n"
            "3. Suivi : tailler légèrement les pointes très abîmées et observer sur 4 semaines."
        ),
        "precautions": "Éviter le brossage à sec trop vigoureux ; consulter si chute importante associée.",
        "verset_reference": "Luc 12:7",
        "verset_texte": "Dieu veille sur chaque détail de notre être, jusque dans les moindres cheveux de la tête.",
        "priere_texte": "Seigneur Yeshoua Rapha, restaure et fortifie la chevelure dans la paix.",
        "audio_fichier": "priere_cheveux_cassants.mp3",
    },
    {
        "cat_cle": "cheveux",
        "nom_maladie": "Cuir chevelu gras et démangeaisons légères",
        "symptomes": "Excès de sébum sur le cuir chevelu, cheveux qui regraissent vite, légères démangeaisons.",
        "traitement_ordonne": (
            "1. Infusion purifiante : rinçage avec infusion tiède de feuilles de citronnelle, romarin ou basilic, 2 fois/semaine.\n"
            "2. Huile légère : très petite quantité d'huile légère (coco ou jojoba) uniquement sur les pointes.\n"
            "3. Suivi : espacer progressivement les lavages doux et observer sur 2 à 3 semaines."
        ),
        "precautions": "Éviter les huiles lourdes en excès sur les racines ; consulter si rougeurs vives ou croûtes.",
        "verset_reference": "Psaume 103:3",
        "verset_texte": "Dieu pardonne les fautes et relève le corps de toutes ses maladies.",
        "priere_texte": "Seigneur, purifie et équilibre le cuir chevelu et accorde la santé.",
        "audio_fichier": "priere_cuir_gras.mp3",
    },
    {
        "cat_cle": "front",
        "nom_maladie": "Sensation de chaleur frontale et fatigue visuelle",
        "symptomes": "Front un peu chaud, yeux fatigués en fin de journée, besoin de repos.",
        "traitement_ordonne": (
            "1. Compresse fraîche : linge propre imbibé d'eau fraîche posé délicatement sur le front 5 à 10 min.\n"
            "2. Tisane : infusion tiède de citronnelle ou mélisse, 1 tasse.\n"
            "3. Suivi : réduire l'exposition aux écrans le soir et évaluer sur 48 heures."
        ),
        "precautions": "Consulter si fièvre élevée, maux de tête intenses ou raideur de la nuque.",
        "verset_reference": "Psaume 4:8",
        "verset_texte": "Le repos et le sommeil paisible sont donnés par Dieu qui assure la sécurité.",
        "priere_texte": "Seigneur, apaise le front et accorde un sommeil paisible et réparateur.",
        "audio_fichier": "priere_front_chaud.mp3",
    },
    {
        "cat_cle": "front",
        "nom_maladie": "Tension des tempes après exposition au soleil",
        "symptomes": "Pulses ou gêne légère aux tempes après être resté au soleil sans couvre-chef.",
        "traitement_ordonne": (
            "1. Mise à l'ombre & hydratation : s'installer à l'ombre fraîche et boire de l'eau saine par petites gorgées.\n"
            "2. Massage doux : huile végétale douce ou baume léger sur les tempes en évitant les yeux.\n"
            "3. Suivi : se reposer au calme et observer l'évolution sur 24 à 48 heures."
        ),
        "precautions": "Consulter en urgence si vertiges, confusion, vomissements, peau très chaude/sèche ou fièvre élevée.",
        "verset_reference": "Psaume 121:5-6",
        "verset_texte": "L'Éternel est celui qui te garde, l'Éternel est ton ombre à ta main droite.",
        "priere_texte": "Seigneur, sois notre abri et rafraîchis le corps et l'esprit.",
        "audio_fichier": "priere_tempes_soleil.mp3",
    },
    {
        "cat_cle": "yeux",
        "nom_maladie": "Paupières lourdes et picotements légers des yeux",
        "symptomes": "Picotements brefs, paupières lourdes par manque de sommeil ou poussière légère.",
        "traitement_ordonne": (
            "1. Compresse propre : compresse d'eau fraîche ou tiède propre sur paupières fermées 5 à 8 min.\n"
            "2. Repos : fermer les yeux quelques minutes et éviter de frotter avec les mains sales.\n"
            "3. Suivi : vérifier le confort sur 2 à 3 jours."
        ),
        "precautions": "Ne jamais introduire de produit ou plante dans l'œil ; consulter si douleur, baisse de vision, rougeur vive ou sécrétion épaisse.",
        "verset_reference": "Ésaïe 53:5",
        "verset_texte": "Par le sacrifice du Serviteur souffrant, la guérison et la paix nous sont acquises.",
        "priere_texte": "Seigneur Yeshoua Rapha, garde et repose les yeux dans la clarté.",
        "audio_fichier": "priere_paupieres.mp3",
    },
    {
        "cat_cle": "yeux",
        "nom_maladie": "Sourcils secs et légères démangeaisons locales",
        "symptomes": "Peau sèche sous ou entre les sourcils, démangeaison modérée.",
        "traitement_ordonne": (
            "1. Nettoyage doux : passer un linge doux imbibé d'eau tiède.\n"
            "2. Huile douce : fine trace d'huile de coco, d'olive ou de karité pur, 1 à 2 fois/jour hors de l'œil.\n"
            "3. Suivi : observer l'apaisement sur 4 à 6 jours."
        ),
        "precautions": "Éviter tout contact oculaire ; consulter si plaques rouges qui s'étendent ou suintent.",
        "verset_reference": "Proverbes 4:22",
        "verset_texte": "Les paroles de sagesse apportent la vie et la santé à tout le corps.",
        "priere_texte": "Seigneur, apaise et protège cette zone avec douceur.",
        "audio_fichier": "priere_sourcils_secs.mp3",
    },
    {
        "cat_cle": "nez",
        "nom_maladie": "Nez bouché la nuit et respiration buccale légère",
        "symptomes": "Gêne nasale en position allongée, nez partiellement obstrué la nuit.",
        "traitement_ordonne": (
            "1. Inhalation du soir : vapeur d'eau chaude avec feuilles d'eucalyptus, citronnelle ou menthe 5 min avant le coucher.\n"
            "2. Boisson tiède : infusion de gingembre et citron, 1 tasse tiède.\n"
            "3. Suivi : surélever légèrement la tête avec un oreiller et suivre sur 3 à 5 jours."
        ),
        "precautions": "Attention avec les vapeurs chaudes chez les enfants ; consulter si forte fièvre ou gêne respiratoire.",
        "verset_reference": "Psaume 103:3",
        "verset_texte": "Dieu pardonne les fautes et relève le corps de toutes ses maladies.",
        "priere_texte": "Seigneur, ouvre le souffle et accorde une nuit calme et paisible.",
        "audio_fichier": "priere_nez_nuit.mp3",
    },
    {
        "cat_cle": "nez",
        "nom_maladie": "Écoulement nasal clair de début de refroidissement",
        "symptomes": "Nez qui coule clair, petits frissons légers ou éternuements occasionnels.",
        "traitement_ordonne": (
            "1. Tisane chaude : infusion de gingembre, citronnelle et citron, 2 à 3 tasses/jour.\n"
            "2. Vapeur douce : inhalation tiède 5 min pour dégager.\n"
            "3. Suivi : repos, hydratation et surveillance sur 3 à 5 jours."
        ),
        "precautions": "Consulter si fièvre élevée persistante, essoufflement ou douleur thoracique.",
        "verset_reference": "Psaume 118:17",
        "verset_texte": "La confiance en Dieu garde la vie et permet de témoigner de ses œuvres.",
        "priere_texte": "Seigneur, fortifie l'organisme et apaise ce refroidissement.",
        "audio_fichier": "priere_nez_coule.mp3",
    },
    {
        "cat_cle": "bouche",
        "nom_maladie": "Lèvres gercées et desséchées par le vent ou le soleil",
        "symptomes": "Lèvres sèches, qui tiraillent ou pèlent légèrement.",
        "traitement_ordonne": (
            "1. Hydratation : boire de l'eau régulièrement et éviter de lécher souvent les lèvres.\n"
            "2. Baume naturel : beurre de karité, huile de coco ou miel pur en fine couche, 2 à 4 fois/jour.\n"
            "3. Suivi : vérifier la souplesse des lèvres sur 3 à 5 jours."
        ),
        "precautions": "Consulter si fissures profondes qui saignent, vésicules ou douleur persistante.",
        "verset_reference": "Proverbes 4:22",
        "verset_texte": "Les paroles de sagesse apportent la vie et la santé à tout le corps.",
        "priere_texte": "Seigneur, adoucis et restaure les lèvres dans la paix.",
        "audio_fichier": "priere_levres_gercees.mp3",
    },
    {
        "cat_cle": "bouche",
        "nom_maladie": "Mauvaise haleine matinale et dépôt léger sur la langue",
        "symptomes": "Haleine un peu chargée au réveil, langue légèrement blanchâtre.",
        "traitement_ordonne": (
            "1. Bain de bouche : eau tiède légèrement salée ou infusion tiède de feuilles de goyavier/menthe (à recracher).\n"
            "2. Hygiène : brossage doux des dents et nettoyage délicat de la langue matin et soir, plus eau dans la journée.\n"
            "3. Suivi : observer l'amélioration sur 4 à 7 jours."
        ),
        "precautions": "Consulter si douleur dentaire, gencives qui saignent abondamment ou troubles digestifs persistants.",
        "verset_reference": "Psaume 103:2-3",
        "verset_texte": "Bénir le Seigneur pour sa bonté et pour la guérison qu'il accorde.",
        "priere_texte": "Seigneur, purifie et bénis la bouche et la parole.",
        "audio_fichier": "priere_haleine_langue.mp3",
    },
    {
        "cat_cle": "bouche",
        "nom_maladie": "Aphte buccal isolé et gêne en mangeant",
        "symptomes": "Petite tache blanche ou jaune entourée d'un bord rouge à l'intérieur de la joue ou lèvre.",
        "traitement_ordonne": (
            "1. Bain de bouche apaisant : infusion tiède de feuilles de goyavier ou eau tiède légèrement salée (recracher), 2 à 3 fois/jour.\n"
            "2. Alimentation douce : plats tièdes et peu irritants.\n"
            "3. Suivi : la lésion s'atténue généralement en 5 à 7 jours."
        ),
        "precautions": "Consulter si l'aphte dure plus de 10-14 jours, s'agrandit beaucoup ou s'accompagne de fièvre.",
        "verset_reference": "3 Jean 1:2",
        "verset_texte": "Le souhait d'une bonne santé physique accompagne l'équilibre et la prospérité de l'âme.",
        "priere_texte": "Seigneur, apaise et guéris cette petite plaie buccale.",
        "audio_fichier": "priere_aphte.mp3",
    },
    {
        "cat_cle": "bouche",
        "nom_maladie": "Sécheresse buccale légère par déshydratation",
        "symptomes": "Bouche sèche, salive un peu épaisse, sensation de soif.",
        "traitement_ordonne": (
            "1. Réhydratation : boire de l'eau saine par petites gorgées régulières dans la journée.\n"
            "2. Infusion douce : tisane tiède ou eau citronnée légère (sans excès d'acide).\n"
            "3. Suivi : surveiller l'hydratation sur 24 à 48 heures."
        ),
        "precautions": "Consulter si sécheresse persistante inexpliquée, soif excessive ou fatigue inhabituelle.",
        "verset_reference": "Psaume 42:1-2",
        "verset_texte": "L'élan vers Dieu et la source de vie qui apaise et désaltère l'être.",
        "priere_texte": "Seigneur, désaltère et fortifie le corps dans la paix.",
        "audio_fichier": "priere_bouche_seche.mp3",
    },

    # 2. COU & GORGE (Nuque, Pharynx, Larynx, Amygdales) — 6 maladies
    {
        "cat_cle": "gorge_parties",
        "nom_maladie": "Enrouement léger après chants ou prise de parole prolongée",
        "symptomes": "Voix voilée ou rauque (larynx) après avoir beaucoup parlé ou chanté.",
        "traitement_ordonne": (
            "1. Repos de la voix : limiter les conversations longues et éviter de chuchoter fort ou crier.\n"
            "2. Boisson tiède : infusion de gingembre doux, citron ou citronnelle, 1 à 2 tasses/jour.\n"
            "3. Suivi : vérifier le retour de la voix sur 2 à 4 jours."
        ),
        "precautions": "Consulter si l'enrouement dépasse 1 à 2 semaines ou s'accompagne de douleur/gêne respiratoire.",
        "verset_reference": "Psaume 103:2-3",
        "verset_texte": "Bénir le Seigneur pour sa bonté et pour la guérison qu'il accorde.",
        "priere_texte": "Seigneur, restaure la voix et garde la gorge en paix.",
        "audio_fichier": "priere_enrouement.mp3",
    },
    {
        "cat_cle": "gorge_parties",
        "nom_maladie": "Gêne légère au pharynx et besoin de boire chaud",
        "symptomes": "Sensation de sécheresse ou picotement au fond de la gorge en avalant.",
        "traitement_ordonne": (
            "1. Gargarisme : infusion tiède de feuilles de goyavier ou eau tiède légèrement salée (recracher), 2 fois/jour.\n"
            "2. Infusion : gingembre + citron tiède, 1 à 2 tasses/jour.\n"
            "3. Suivi : suivre l'évolution sur 3 à 4 jours."
        ),
        "precautions": "Consulter rapidement si fièvre élevée, difficulté à avaler ou difficulté respiratoire.",
        "verset_reference": "Psaume 103:3",
        "verset_texte": "Dieu pardonne les fautes et relève le corps de toutes ses maladies.",
        "priere_texte": "Père, apaise le pharynx et accorde le soulagement.",
        "audio_fichier": "priere_pharynx.mp3",
    },
    {
        "cat_cle": "gorge_parties",
        "nom_maladie": "Amygdales sensibles et irritation légère de la gorge",
        "symptomes": "Sensibilité légère sur les côtés de la gorge en déglutissant, sans fièvre forte.",
        "traitement_ordonne": (
            "1. Gargarisme doux : décoction/infusion tiède de feuilles de goyavier, sauge ou eau tiède salée (recracher), 2 fois/jour.\n"
            "2. Compresse tiède : tissu tiède ou huile douce sur l'avant du cou.\n"
            "3. Suivi : observer sur 3 à 5 jours."
        ),
        "precautions": "Consulter un professionnel de santé si fièvre élevée, plaques blanches importantes, douleur vive ou difficulté à respirer/avaler.",
        "verset_reference": "Ésaïe 53:5",
        "verset_texte": "Par le sacrifice du Serviteur souffrant, la guérison et la paix nous sont acquises.",
        "priere_texte": "Seigneur Yeshoua Rapha, apaise et protège la gorge.",
        "audio_fichier": "priere_amygdales.mp3",
    },
    {
        "cat_cle": "nuque",
        "nom_maladie": "Fatigue de la nuque après lecture ou téléphone prolongé",
        "symptomes": "Nuque un peu lourde ou tendue après avoir baissé la tête longtemps.",
        "traitement_ordonne": (
            "1. Massage léger : huile tiède (coco, ricin ou huile de massage) massée lentement sur la nuque.\n"
            "2. Posture : lever l'écran/livre à hauteur des yeux et faire des pauses.\n"
            "3. Suivi : vérifier la détente sur 2 à 3 jours."
        ),
        "precautions": "Consulter si douleur vive, engourdissement ou fièvre.",
        "verset_reference": "Matthieu 11:28",
        "verset_texte": "Le Seigneur invite ceux qui sont fatigués et chargés à venir trouver le repos.",
        "priere_texte": "Seigneur, allège la nuque et donne le repos du corps.",
        "audio_fichier": "priere_nuque_ecran.mp3",
    },
    {
        "cat_cle": "nuque",
        "nom_maladie": "Contracture cervicale légère liée au courant d'air",
        "symptomes": "Raideur du cou après exposition à l'air frais ou courant d'air.",
        "traitement_ordonne": (
            "1. Chaleur locale : compresse tiède ou massage doux avec huile tiède (palme douce, ricin ou huile de massage).\n"
            "2. Protection : couvrir légèrement la nuque et éviter les mouvements brusques.\n"
            "3. Suivi : observer la souplesse sur 3 jours."
        ),
        "precautions": "Consulter en urgence si fièvre, céphalée sévère ou raideur marquée.",
        "verset_reference": "Psaume 18:32",
        "verset_texte": "Dieu ceint de force et rend le chemin sûr et affermi.",
        "priere_texte": "Seigneur, réchauffe et assouplis le cou dans la paix.",
        "audio_fichier": "priere_nuque_air.mp3",
    },
    {
        "cat_cle": "nuque",
        "nom_maladie": "Raideur du cou au réveil par mauvaise position de sommeil",
        "symptomes": "Cou un peu bloqué ou sensible au lever du lit.",
        "traitement_ordonne": (
            "1. Massage doux : friction tiède avec huile végétale ou baume doux.\n"
            "2. Mouvements lents : tourner doucement la tête sans forcer et ajuster l'oreiller.\n"
            "3. Suivi : suivre l'évolution sur 2 à 4 jours."
        ),
        "precautions": "Consulter si douleur persistante, douleur irradiant dans le bras ou fourmillements.",
        "verset_reference": "Psaume 4:8",
        "verset_texte": "Le repos et le sommeil paisible sont donnés par Dieu qui assure la sécurité.",
        "priere_texte": "Seigneur, restaure la liberté du mouvement dans le calme.",
        "audio_fichier": "priere_cou_reveil.mp3",
    },

    # 3. MEMBRES SUPÉRIEURS (Épaules, Bras, Coudes, Poignets, Mains, Doigts) — 6 maladies
    {
        "cat_cle": "epaules_bras",
        "nom_maladie": "Lourdeur de l'épaule après port de charge",
        "symptomes": "Épaule fatiguée ou légèrement douloureuse après avoir porté un sac ou un objet lourd.",
        "traitement_ordonne": (
            "1. Repos & huile tiède : mettre l'épaule au repos et masser avec huile tiède (ricin, gingembre macéré ou coco).\n"
            "2. Compresse tiède : 10 à 15 min pour détendre le muscle.\n"
            "3. Suivi : éviter les charges lourdes 48 à 72 h et évaluer."
        ),
        "precautions": "Consulter si douleur aiguë, impossibilité de lever le bras, gonflement ou traumatisme.",
        "verset_reference": "Ésaïe 40:29",
        "verset_texte": "Dieu redonne de la force à celui qui est fatigué et augmente la vigueur.",
        "priere_texte": "Seigneur, fortifie l'épaule et renouvelle la vigueur.",
        "audio_fichier": "priere_epaule_charge.mp3",
    },
    {
        "cat_cle": "epaules_bras",
        "nom_maladie": "Fatigue musculaire du bras après effort répétitif",
        "symptomes": "Bras un peu lourd ou sensible après bricolage, écriture ou travail manuel.",
        "traitement_ordonne": (
            "1. Massage : friction douce avec huile végétale tiède du poignet vers l'épaule.\n"
            "2. Détente : repos relatif et étirement léger.\n"
            "3. Suivi : observer sur 3 à 4 jours."
        ),
        "precautions": "Consulter si gonflement, rougeur, douleur vive ou fourmillements.",
        "verset_reference": "Psaume 90:17",
        "verset_texte": "Que la bienveillance de Dieu soutienne et affermisse l'ouvrage de nos mains.",
        "priere_texte": "Seigneur, repose et fortifie le bras dans la paix.",
        "audio_fichier": "priere_bras_effort.mp3",
    },
    {
        "cat_cle": "poignets_mains",
        "nom_maladie": "Raideur matinale légère des doigts et poignets",
        "symptomes": "Doigts un peu raides le matin qui se déverrouillent après quelques mouvements.",
        "traitement_ordonne": (
            "1. Bain tiède : tremper les mains 5 à 10 min dans l'eau tiède.\n"
            "2. Massage : karité ou huile végétale tiède massée sur poignets, paumes et doigts.\n"
            "3. Suivi : mobiliser doucement et observer sur 5 à 7 jours."
        ),
        "precautions": "Consulter si articulations gonflées, chaudes, douloureuses ou raideur persistante.",
        "verset_reference": "Hébreux 12:12",
        "verset_texte": "L'appel à relever et affermir les mains affaiblies et les genoux chancelants.",
        "priere_texte": "Seigneur, assouplis les mains et les doigts pour accomplir le bien.",
        "audio_fichier": "priere_doigts_raides.mp3",
    },
    {
        "cat_cle": "poignets_mains",
        "nom_maladie": "Peau des mains abîmée par l'eau ou les produits ménagers",
        "symptomes": "Mains rugueuses, sèches ou irritées après lavage fréquent ou travaux ménagers.",
        "traitement_ordonne": (
            "1. Protection : porter des gants si possible lors des tâches humides ou nettoyantes.\n"
            "2. Soin réparateur : beurre de karité, huile de coco ou d'olive le soir et après rinçage.\n"
            "3. Suivi : vérifier la réparation cutanée sur 5 jours."
        ),
        "precautions": "Consulter si crevasses profondes, suintement ou rougeur qui s'étend.",
        "verset_reference": "3 Jean 1:2",
        "verset_texte": "Le souhait d'une bonne santé physique accompagne l'équilibre et la prospérité de l'âme.",
        "priere_texte": "Seigneur, restaure et protège la peau des mains.",
        "audio_fichier": "priere_mains_abimees.mp3",
    },
    {
        "cat_cle": "poignets_mains",
        "nom_maladie": "Fatigue du poignet après frappe clavier ou outil",
        "symptomes": "Gêne légère au poignet lors de mouvements répétés.",
        "traitement_ordonne": (
            "1. Repos et soutien : reposer le poignet et éviter les gestes répétitifs brusques.\n"
            "2. Massage doux : huile tiède ou baume léger autour du poignet.\n"
            "3. Suivi : évaluer sur 3 à 5 jours."
        ),
        "precautions": "Consulter si douleur vive, gonflement ou fourmillements dans les doigts.",
        "verset_reference": "Psaume 90:17",
        "verset_texte": "Que la bienveillance de Dieu soutienne et affermisse l'ouvrage de nos mains.",
        "priere_texte": "Seigneur, apaise le poignet et fortifie le travail des mains.",
        "audio_fichier": "priere_poignet.mp3",
    },
    {
        "cat_cle": "epaules_bras",
        "nom_maladie": "Raideur des épaules liée au stress ou à la fatigue",
        "symptomes": "Épaules remontées ou tendues en période de fatigue ou d'inquiétude.",
        "traitement_ordonne": (
            "1. Respiration et relâchement : baisser doucement les épaules en expirant lentement.\n"
            "2. Friction tiède : massage avec huile douce ou baume léger sur les trapèzes/épaules.\n"
            "3. Suivi : pratiquer des pauses régulières et suivre sur 3 à 5 jours."
        ),
        "precautions": "Consulter si douleur persistante ou limitant les mouvements.",
        "verset_reference": "Matthieu 11:28",
        "verset_texte": "Le Seigneur invite ceux qui sont fatigués et chargés à venir trouver le repos.",
        "priere_texte": "Seigneur, dépose la paix et relâche toute tension des épaules.",
        "audio_fichier": "priere_epaules_stress.mp3",
    },

    # 4. POITRINE, TORSE & CŒUR — 6 maladies
    {
        "cat_cle": "thorax_poumons",
        "nom_maladie": "Irritation bronchique légère après air frais",
        "symptomes": "Picotement derrière le sternum et petite toux sèche après air froid ou climatisé.",
        "traitement_ordonne": (
            "1. Tisane chaude : infusion de gingembre, citron ou citronnelle, 1 à 2 tasses/jour.\n"
            "2. Chaleur douce : vêtement couvrant bien le thorax et boissons tièdes.\n"
            "3. Suivi : observer sur 3 à 4 jours."
        ),
        "precautions": "Consulter si essoufflement, fièvre ou toux qui s'aggrave.",
        "verset_reference": "Psaume 103:3",
        "verset_texte": "Dieu pardonne les fautes et relève le corps de toutes ses maladies.",
        "priere_texte": "Seigneur, protège les voies respiratoires et garde le souffle calme.",
        "audio_fichier": "priere_bronches_froid.mp3",
    },
    {
        "cat_cle": "thorax_poumons",
        "nom_maladie": "Besoin d'hydratation respiratoire et air sec",
        "symptomes": "Gorge/thorax un peu secs dans un air sec ou poussiéreux.",
        "traitement_ordonne": (
            "1. Hydratation : boire de l'eau saine et des infusions tièdes (citronnelle, gingembre léger).\n"
            "2. Aération : aérer la pièce aux heures douces.\n"
            "3. Suivi : vérifier le confort respiratoire sur 3 jours."
        ),
        "precautions": "Consulter en cas d'essoufflement ou douleur thoracique.",
        "verset_reference": "Psaume 118:17",
        "verset_texte": "La confiance en Dieu garde la vie et permet de témoigner de ses œuvres.",
        "priere_texte": "Seigneur, donne un souffle pur et paisible.",
        "audio_fichier": "priere_air_sec_thorax.mp3",
    },
    {
        "cat_cle": "coeur",
        "nom_maladie": "Apaisement du cœur face à l'inquiétude du quotidien",
        "symptomes": "Agitation intérieure ou sensation d'oppression légère liée aux soucis.",
        "traitement_ordonne": (
            "1. Prière et respiration lente : s'asseoir au calme, inspirer 4 s et expirer 6 s pendant quelques minutes.\n"
            "2. Tisane apaisante : infusion tiède de mélisse, citronnelle ou verveine.\n"
            "3. Suivi : partager ses soucis et rechercher un repos régulier."
        ),
        "precautions": "URGENCE MÉDICALE si douleur thoracique forte, douleur irradiant au bras/mâchoire, essoufflement ou malaise.",
        "verset_reference": "Jean 14:27",
        "verset_texte": "La paix donnée par le Christ apaise le cœur et chasse la crainte.",
        "priere_texte": "Seigneur, apaise le cœur et garde-le dans ta paix.",
        "audio_fichier": "priere_coeur_inquietude.mp3",
    },
    {
        "cat_cle": "coeur",
        "nom_maladie": "Repos cardiaque après effort physique soutenu",
        "symptomes": "Battements du cœur un peu rapides après marche rapide ou effort, revenant au calme au repos.",
        "traitement_ordonne": (
            "1. Récupération : s'asseoir au calme, respirer lentement et boire un peu d'eau fraîche.\n"
            "2. Dosage de l'effort : reprendre les activités progressivement sans brûler les étapes.\n"
            "3. Suivi : observer le retour au calme en quelques minutes."
        ),
        "precautions": "Consulter rapidement si essoufflement disproportionné, douleur thoracique, vertiges ou malaise.",
        "verset_reference": "Psaume 23:2-3",
        "verset_texte": "Le bon Berger conduit vers les eaux paisibles et restaure l'âme.",
        "priere_texte": "Seigneur, accorde la force mesurée et le repos du cœur.",
        "audio_fichier": "priere_coeur_effort.mp3",
    },
    {
        "cat_cle": "thorax_poumons",
        "nom_maladie": "Toux légère d'irritation après parole ou poussière",
        "symptomes": "Petite toux sèche passagère déclenchée par la poussière ou une irritation de gorge.",
        "traitement_ordonne": (
            "1. Infusion adoucissante : gingembre doux, citron ou citronnelle tiède, 1 à 2 tasses/jour.\n"
            "2. Éviter les irritants : fumée, poussière ou air très froid.\n"
            "3. Suivi : vérifier la diminution sur 3 à 5 jours."
        ),
        "precautions": "Consulter si toux persistante au-delà d'une semaine, fièvre ou essoufflement.",
        "verset_reference": "Psaume 103:3",
        "verset_texte": "Dieu pardonne les fautes et relève le corps de toutes ses maladies.",
        "priere_texte": "Seigneur, apaise l'irritation et garde la poitrine légère.",
        "audio_fichier": "priere_toux_irritation.mp3",
    },
    {
        "cat_cle": "coeur",
        "nom_maladie": "Soutien moral et calme intérieur lors d'une fatigue générale",
        "symptomes": "Fatigue morale et physique légère avec besoin de réconfort et de sérénité.",
        "traitement_ordonne": (
            "1. Temps calme : méditation de la Parole, prière et respiration lente.\n"
            "2. Tisane et repas simple : infusion tiède (citronnelle/mélisse) et alimentation équilibrée.\n"
            "3. Suivi : veiller au sommeil et à l'équilibre de vie sur une semaine."
        ),
        "precautions": "Consulter un professionnel de santé si fatigue extrême, douleur thoracique ou détresse importante.",
        "verset_reference": "Matthieu 11:28",
        "verset_texte": "Le Seigneur invite ceux qui sont fatigués et chargés à venir trouver le repos.",
        "priere_texte": "Seigneur Yeshoua Rapha, renouvelle les forces et la paix intérieure.",
        "audio_fichier": "priere_soutien_moral.mp3",
    },

    # 5. VENTRE, ESTOMAC, INTESTINS & REINS — 8 maladies
    {
        "cat_cle": "estomac",
        "nom_maladie": "Digestion lente après repas tardif ou riche",
        "symptomes": "Sensation de repas qui pèse sur l'estomac, lenteur digestive.",
        "traitement_ordonne": (
            "1. Infusion digestive : gingembre doux, menthe, citronnelle ou graines de fenouil après le repas.\n"
            "2. Marche légère : marcher calmement 10 à 15 min et éviter de se coucher aussitôt.\n"
            "3. Suivi : alléger le repas du soir et observer sur 3 jours."
        ),
        "precautions": "Consulter si douleurs gastriques vives, vomissements ou gêne fréquente.",
        "verset_reference": "3 Jean 1:2",
        "verset_texte": "Le souhait d'une bonne santé physique accompagne l'équilibre et la prospérité de l'âme.",
        "priere_texte": "Seigneur, facilite la digestion et apaise l'estomac.",
        "audio_fichier": "priere_digestion_lente.mp3",
    },
    {
        "cat_cle": "estomac",
        "nom_maladie": "Sensibilité de l'estomac au café ou aux épices fortes",
        "symptomes": "Brûlure ou inconfort gastrique après consommation de piment, café ou aliments acides.",
        "traitement_ordonne": (
            "1. Pause des irritants : suspendre café, piment fort, alcool et aliments très acides pendant quelques jours.\n"
            "2. Tisane douce : camomille, citronnelle ou gingembre très doux.\n"
            "3. Suivi : observer l'apaisement sur 3 à 5 jours."
        ),
        "precautions": "Consulter si douleur persistante, brûlures fréquentes ou selles noires.",
        "verset_reference": "Psaume 107:20",
        "verset_texte": "La parole de Dieu guérit et délivre de la détresse.",
        "priere_texte": "Seigneur, apaise et protège l'estomac.",
        "audio_fichier": "priere_estomac_epices.mp3",
    },
    {
        "cat_cle": "abdomen_intestins",
        "nom_maladie": "Transit intestinal lent par manque d'eau ou de fibres",
        "symptomes": "Selles peu fréquentes ou dures, sensation de lourdeur abdominale légère.",
        "traitement_ordonne": (
            "1. Eau et fibres : boire de l'eau saine régulièrement et consommer fruits (papaye, mangue, banane) et légumes verts.\n"
            "2. Massage abdominal : massage doux circulaire dans le sens des aiguilles d'une montre avec huile tiède.\n"
            "3. Suivi : bouger un peu chaque jour et vérifier le transit sur 3 à 4 jours."
        ),
        "precautions": "Consulter si douleur abdominale intense, vomissements, fièvre ou absence prolongée de selles.",
        "verset_reference": "Psaume 139:14",
        "verset_texte": "L'être humain est façonné avec sagesse et merveille dans ses fonctions vitales.",
        "priere_texte": "Seigneur, rétablis un rythme naturel et paisible dans le corps.",
        "audio_fichier": "priere_transit_lent.mp3",
    },
    {
        "cat_cle": "abdomen_intestins",
        "nom_maladie": "Gargouillements et inconfort abdominal léger passager",
        "symptomes": "Bruits intestinaux, légers gargouillements ou petite gêne passagère du ventre.",
        "traitement_ordonne": (
            "1. Tisane : infusion tiède de menthe, gingembre ou citronnelle, 1 tasse.\n"
            "2. Chaleur douce : compresse tiède ou massage doux sur l'abdomen.\n"
            "3. Suivi : manger lentement et suivre sur 2 à 3 jours."
        ),
        "precautions": "Consulter si douleur vive, diarrhée importante, fièvre ou déshydratation.",
        "verset_reference": "Psaume 107:20",
        "verset_texte": "La parole de Dieu guérit et délivre de la détresse.",
        "priere_texte": "Seigneur, calme et équilibre le ventre dans la paix.",
        "audio_fichier": "priere_gargouillements.mp3",
    },
    {
        "cat_cle": "reins",
        "nom_maladie": "Prévention rénale par bonne hydratation quotidienne",
        "symptomes": "Recherche d'une bonne hygiène d'hydratation et de prévention des reins au quotidien.",
        "traitement_ordonne": (
            "1. Eau régulière : boire de l'eau potable répartie sur la journée selon les besoins et avis médical.\n"
            "2. Tisane douce : décoction légère traditionnelle (queues de cerises, hibiscus non sucré ou persil en petite dose), 1 tasse/jour.\n"
            "3. Suivi : éviter l'excès de sel et observer l'hydratation."
        ),
        "precautions": "Consulter un médecin en cas de douleur lombaire aiguë, fièvre, brûlures urinaires, sang ou gonflements.",
        "verset_reference": "Psaume 139:14",
        "verset_texte": "L'être humain est façonné avec sagesse et merveille dans ses fonctions vitales.",
        "priere_texte": "Seigneur, garde et protège les reins et donne la sagesse au quotidien.",
        "audio_fichier": "priere_reins_prevention.mp3",
    },
    {
        "cat_cle": "reins",
        "nom_maladie": "Gêne lombaire basse après longue station assise",
        "symptomes": "Légère tension dans le bas du dos / zone rénale après être resté assis longtemps.",
        "traitement_ordonne": (
            "1. Mouvement et posture : se lever, marcher quelques minutes et s'asseoir avec un bon appui lombaire.\n"
            "2. Massage doux : friction légère avec huile tiède (ricin, coco ou huile de massage).\n"
            "3. Suivi : boire de l'eau et évaluer sur 3 jours."
        ),
        "precautions": "Consulter si douleur vive, fièvre, troubles urinaires ou douleur qui irradie.",
        "verset_reference": "Psaume 18:32",
        "verset_texte": "Dieu ceint de force et rend le chemin sûr et affermi.",
        "priere_texte": "Seigneur, soutiens et fortifie le corps dans le mouvement et le repos.",
        "audio_fichier": "priere_lombaire_assis.mp3",
    },
    {
        "cat_cle": "estomac",
        "nom_maladie": "Sensation de faim douloureuse ou estomac vide",
        "symptomes": "Tiraillement léger dans l'estomac lorsque le repas est trop espacé.",
        "traitement_ordonne": (
            "1. Repas régulier : prendre un repas simple, sain et digeste à heures régulières.\n"
            "2. Tisane douce : infusion tiède de gingembre doux ou camomille.\n"
            "3. Suivi : éviter de sauter les repas et observer sur 3 à 5 jours."
        ),
        "precautions": "Consulter si brûlures fréquentes, douleurs nocturnes ou antécédents gastriques.",
        "verset_reference": "3 Jean 1:2",
        "verset_texte": "Le souhait d'une bonne santé physique accompagne l'équilibre et la prospérité de l'âme.",
        "priere_texte": "Seigneur, pourvois et apaise le corps dans la paix.",
        "audio_fichier": "priere_estomac_vide.mp3",
    },
    {
        "cat_cle": "abdomen_intestins",
        "nom_maladie": "Ventre tendu après repas avec légumineuses ou féculents",
        "symptomes": "Sensation de ventre gonflé ou tendu après avoir mangé des aliments riches en fibres/féculents.",
        "traitement_ordonne": (
            "1. Tisane carminative : infusion tiède de gingembre, fenouil, anis ou menthe après le repas.\n"
            "2. Massage : massage circulaire doux du ventre avec huile tiède.\n"
            "3. Suivi : mâcher lentement et observer sur 2 à 3 jours."
        ),
        "precautions": "Consulter si douleur abdominale sévère, vomissements ou fièvre.",
        "verset_reference": "Psaume 107:20",
        "verset_texte": "La parole de Dieu guérit et délivre de la détresse.",
        "priere_texte": "Seigneur, allège et apaise l'abdomen.",
        "audio_fichier": "priere_ventre_tendu.mp3",
    },

    # 6. COLONNE VERTÉBRALE & DOS — 4 maladies
    {
        "cat_cle": "rachis_lombaires",
        "nom_maladie": "Fatigue du dos après port de charges lourdes",
        "symptomes": "Douleur sourde ou lourdeur le long de la colonne après avoir porté un poids.",
        "traitement_ordonne": (
            "1. Repos du dos : s'allonger quelques instants sur une surface ferme mais confortable et éviter tout port de charge.\n"
            "2. Friction tiède : masser doucement avec huile tiède (ricin, gingembre ou baume doux).\n"
            "3. Suivi : évaluer la douleur sur 3 à 5 jours."
        ),
        "precautions": "Consulter rapidement si douleur vive soudaine, fourmillements, faiblesse dans les jambes ou après un choc.",
        "verset_reference": "Psaume 18:32",
        "verset_texte": "Dieu ceint de force et rend le chemin sûr et affermi.",
        "priere_texte": "Seigneur, fortifie et protège la colonne vertébrale.",
        "audio_fichier": "priere_dos_charge.mp3",
    },
    {
        "cat_cle": "rachis_lombaires",
        "nom_maladie": "Raideur dorsale liée à une mauvaise posture de travail",
        "symptomes": "Tension dans le haut ou le milieu du dos après être resté penché en avant.",
        "traitement_ordonne": (
            "1. Redressement et pauses : se lever toutes les 45-60 min, étirer doucement et corriger la posture.\n"
            "2. Massage : friction légère à l'huile tiède ou compresse tiède.\n"
            "3. Suivi : vérifier la souplesse sur 3 à 6 jours."
        ),
        "precautions": "Consulter si douleur persistante ou s'accompagnant d'engourdissements.",
        "verset_reference": "Matthieu 11:28",
        "verset_texte": "Le Seigneur invite ceux qui sont fatigués et chargés à venir trouver le repos.",
        "priere_texte": "Seigneur, redresse et fortifie le dos dans la paix.",
        "audio_fichier": "priere_dos_posture.mp3",
    },
    {
        "cat_cle": "rachis_lombaires",
        "nom_maladie": "Douleur lombaire légère après trajet en véhicule ou moto",
        "symptomes": "Bas du dos un peu secoué ou sensible après un trajet prolongé.",
        "traitement_ordonne": (
            "1. Détente et chaleur : compresse tiède ou massage doux avec huile tiède (ricin, palme douce ou huile de massage).\n"
            "2. Repos : éviter les secousses et les efforts lourds pendant 24 à 48 h.\n"
            "3. Suivi : observer l'amélioration sur 3 à 4 jours."
        ),
        "precautions": "Consulter si douleur forte, douleur dans la jambe ou après un choc/chute.",
        "verset_reference": "Psaume 18:32",
        "verset_texte": "Dieu ceint de force et rend le chemin sûr et affermi.",
        "priere_texte": "Seigneur, apaise et affermis les lombaires après le voyage.",
        "audio_fichier": "priere_lombaire_trajet.mp3",
    },
    {
        "cat_cle": "rachis_lombaires",
        "nom_maladie": "Tension musculaire dorsale par froid ou humidité",
        "symptomes": "Dos sensible ou contracté par temps frais ou humide.",
        "traitement_ordonne": (
            "1. Chaleur et massage : friction avec huile tiède (gingembre macéré, ricin ou baume doux) et vêtement chaud.\n"
            "2. Infusion chaude : tisane de gingembre ou citronnelle.\n"
            "3. Suivi : suivre sur 3 à 5 jours."
        ),
        "precautions": "Consulter si fièvre ou douleur vive persistante.",
        "verset_reference": "Psaume 119:105",
        "verset_texte": "La parole de Dieu éclaire la marche et guide sur le chemin.",
        "priere_texte": "Seigneur, réchauffe et fortifie le dos dans la paix.",
        "audio_fichier": "priere_dos_froid.mp3",
    },

    # 7. MEMBRES INFÉRIEURS : CUISSES, GENOUX, JAMBES, MOLLETS, CHEVILLES & PIEDS — 12 maladies
    {
        "cat_cle": "cuisses_genoux",
        "nom_maladie": "Genou sensible après accroupissement prolongé",
        "symptomes": "Gêne ou raideur passagère du genou après être resté accroupi.",
        "traitement_ordonne": (
            "1. Mobilisation douce : tendre et plier lentement la jambe sans forcer.\n"
            "2. Massage : friction douce avec huile tiède autour du genou.\n"
            "3. Suivi : limiter les accroupissements prolongés et observer sur 3 jours."
        ),
        "precautions": "Consulter si gonflement, chaleur, blocage ou douleur vive.",
        "verset_reference": "Hébreux 12:12",
        "verset_texte": "L'appel à relever et affermir les mains affaiblies et les genoux chancelants.",
        "priere_texte": "Seigneur, fortifie les genoux et donne la souplesse.",
        "audio_fichier": "priere_genou_accroupi.mp3",
    },
    {
        "cat_cle": "cuisses_genoux",
        "nom_maladie": "Courbatures des cuisses après marche ou montée",
        "symptomes": "Cuisses sensibles ou raides le lendemain d'une longue marche ou montée.",
        "traitement_ordonne": (
            "1. Massage et chaleur : bain ou compresse tiède puis massage doux avec huile végétale.\n"
            "2. Hydratation : boire de l'eau et faire des étirements légers.\n"
            "3. Suivi : observer l'amélioration sur 2 à 4 jours."
        ),
        "precautions": "Consulter si douleur aiguë localisée, gonflement ou incapacité à s'appuyer.",
        "verset_reference": "Ésaïe 40:29",
        "verset_texte": "Dieu redonne de la force à celui qui est fatigué et augmente la vigueur.",
        "priere_texte": "Seigneur, renouvelle la force des cuisses et des jambes.",
        "audio_fichier": "priere_cuisses_courbatures.mp3",
    },
    {
        "cat_cle": "jambes_mollets",
        "nom_maladie": "Jambes fatiguées après longue station debout",
        "symptomes": "Sensation de jambes lourdes et fatiguées après avoir été debout longtemps.",
        "traitement_ordonne": (
            "1. Élévation : s'allonger en surélevant légèrement les jambes pendant 15 à 20 min.\n"
            "2. Massage : masser doucement des chevilles vers les genoux avec une huile douce.\n"
            "3. Suivi : faire des pauses assises quand possible et observer sur 3 à 5 jours."
        ),
        "precautions": "Consulter rapidement si gonflement d'une seule jambe, rougeur, chaleur ou douleur intense.",
        "verset_reference": "Psaume 119:105",
        "verset_texte": "La parole de Dieu éclaire la marche et guide sur le chemin.",
        "priere_texte": "Seigneur, allège la fatigue des jambes et soutiens nos pas.",
        "audio_fichier": "priere_jambes_debout.mp3",
    },
    {
        "cat_cle": "jambes_mollets",
        "nom_maladie": "Crampes nocturnes légères du mollet",
        "symptomes": "Contraction soudaine et brève du mollet pendant la nuit ou le repos.",
        "traitement_ordonne": (
            "1. Étirement doux et massage : étirer délicatement le mollet et masser avec une huile tiède.\n"
            "2. Hydratation : boire suffisamment d'eau dans la journée et manger des aliments riches en potassium/magnésium.\n"
            "3. Suivi : noter la fréquence sur une semaine."
        ),
        "precautions": "Consulter si les crampes sont très fréquentes, douloureuses ou accompagnées de gonflement.",
        "verset_reference": "Psaume 4:8",
        "verset_texte": "Le repos et le sommeil paisible sont donnés par Dieu qui assure la sécurité.",
        "priere_texte": "Seigneur, garde les nuits paisibles et délivre de toute crampe.",
        "audio_fichier": "priere_crampes_nuit.mp3",
    },
    {
        "cat_cle": "jambes_mollets",
        "nom_maladie": "Cheville un peu raide après faux pas léger sans gonflement",
        "symptomes": "Légère gêne ou raideur de la cheville après un faux pas sans gonflement ni douleur aiguë.",
        "traitement_ordonne": (
            "1. Repos et soutien : ménager la cheville et éviter les appuis brusques.\n"
            "2. Massage doux : friction légère avec huile végétale ou baume doux.\n"
            "3. Suivi : observer sur 2 à 4 jours."
        ),
        "precautions": "Consulter si gonflement, ecchymose, douleur forte ou impossibilité de poser le pied.",
        "verset_reference": "Psaume 18:36",
        "verset_texte": "Dieu élargit l'espace sous les pas afin que les pieds ne chancellent pas.",
        "priere_texte": "Seigneur, affermis les chevilles et assure chaque pas.",
        "audio_fichier": "priere_cheville_faux_pas.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Plante des pieds sensible après marche pieds nus ou sur sol dur",
        "symptomes": "Sous le pied sensible ou un peu douloureux après marche prolongée sur sol dur.",
        "traitement_ordonne": (
            "1. Bain de pieds tiède : tremper les pieds 10 à 15 min dans l'eau tiède, puis sécher soigneusement.\n"
            "2. Massage nourrissant : masser la plante du pied avec du beurre de karité ou de l'huile de coco/ricin.\n"
            "3. Suivi : porter des chaussures ou sandales amortissantes et observer sur 4 jours."
        ),
        "precautions": "Prudence accrue chez les personnes diabétiques : éviter tout objet tranchant et consulter si plaie ou rougeur.",
        "verset_reference": "Psaume 18:36",
        "verset_texte": "Dieu élargit l'espace sous les pas afin que les pieds ne chancellent pas.",
        "priere_texte": "Seigneur, apaise et repose la plante des pieds.",
        "audio_fichier": "priere_plante_pied.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Talons secs et rugueux en saison sèche",
        "symptomes": "Talons durs, secs ou légèrement blanchâtres.",
        "traitement_ordonne": (
            "1. Trempage et séchage : bain de pieds tiède 10 min, séchage doux avec serviette propre.\n"
            "2. Baume : appliquer du beurre de karité ou huile végétale (ricin/coco/karité) sur les talons et mettre des chaussettes propres.\n"
            "3. Suivi : répéter le soir et observer l'adoucissement sur 5 à 7 jours."
        ),
        "precautions": "Ne pas couper les peaux dures avec une lame ; consulter si fissures profondes ou diabète.",
        "verset_reference": "Psaume 18:36",
        "verset_texte": "Dieu élargit l'espace sous les pas afin que les pieds ne chancellent pas.",
        "priere_texte": "Seigneur, restaure et adoucis les talons dans la paix.",
        "audio_fichier": "priere_talons_secs.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Pieds froids et mauvaise sensation de chaleur locale",
        "symptomes": "Pieds souvent frais au toucher, besoin de réchauffement doux.",
        "traitement_ordonne": (
            "1. Bain tiède et chaussettes : tremper brièvement dans l'eau tiède, bien sécher et porter des chaussettes chaudes.\n"
            "2. Massage : friction douce des pieds et orteils avec une huile tiède (gingembre macéré ou huile végétale).\n"
            "3. Suivi : bouger régulièrement et observer sur 4 à 5 jours."
        ),
        "precautions": "Consulter si changement de couleur marqué, douleur ou terrain circulatoire/diabétique particulier.",
        "verset_reference": "Psaume 119:105",
        "verset_texte": "La parole de Dieu éclaire la marche et guide sur le chemin.",
        "priere_texte": "Seigneur, réchauffe et fortifie les pieds et garde nos pas.",
        "audio_fichier": "priere_pieds_froids.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Petite ampoule fermée ou frottement léger au pied",
        "symptomes": "Zone frottée ou petite ampoule non percée due à une chaussure.",
        "traitement_ordonne": (
            "1. Protection : laver délicatement à l'eau propre, sécher et protéger avec un pansement propre non compressif pour éviter les frottements.\n"
            "2. Changement de chaussure : porter des chaussures plus larges ou aérées.\n"
            "3. Suivi : surveiller la zone sur 3 à 5 jours."
        ),
        "precautions": "Éviter de percer l'ampoule si possible pour limiter l'infection ; consulter si rougeur qui s'étend, pus ou diabète.",
        "verset_reference": "Psaume 18:36",
        "verset_texte": "Dieu élargit l'espace sous les pas afin que les pieds ne chancellent pas.",
        "priere_texte": "Seigneur, protège et guéris la peau des pieds.",
        "audio_fichier": "priere_ampoule_pied.mp3",
    },
    {
        "cat_cle": "pieds",
        "nom_maladie": "Fatigue générale des pieds après journée active",
        "symptomes": "Pieds endoloris ou fatigués en fin de journée après marche et activités.",
        "traitement_ordonne": (
            "1. Bain apaisant : bain de pieds tiède (eau tiède + infusion douce ou sel doux) pendant 10 à 15 min.\n"
            "2. Massage et repos : masser voûte plantaire et orteils avec huile végétale ou karité, puis reposer les pieds.\n"
            "3. Suivi : apprécier le confort au réveil et répéter selon le besoin."
        ),
        "precautions": "Consulter si douleur persistante, gonflement inhabituel ou plaie.",
        "verset_reference": "Matthieu 11:28",
        "verset_texte": "Le Seigneur invite ceux qui sont fatigués et chargés à venir trouver le repos.",
        "priere_texte": "Seigneur, accorde le repos et la paix aux pieds après l'effort.",
        "audio_fichier": "priere_pieds_repos.mp3",
    },
    {
        "cat_cle": "jambes_mollets",
        "nom_maladie": "Tiraillement léger derrière le genou / haut du mollet",
        "symptomes": "Sensation de tiraillement léger à l'arrière du genou ou en haut du mollet.",
        "traitement_ordonne": (
            "1. Étirement doux et repos : étirer sans forcer et éviter les mouvements brusques.\n"
            "2. Massage tiède : friction douce avec huile végétale tiède.\n"
            "3. Suivi : vérifier l'évolution sur 3 à 5 jours."
        ),
        "precautions": "Consulter rapidement si gonflement, douleur importante ou chaleur locale.",
        "verset_reference": "Hébreux 12:12",
        "verset_texte": "L'appel à relever et affermir les mains affaiblies et les genoux chancelants.",
        "priere_texte": "Seigneur, fortifie et apaise les jambes dans la paix.",
        "audio_fichier": "priere_arriere_genou.mp3",
    },
    {
        "cat_cle": "cuisses_genoux",
        "nom_maladie": "Raideur articulaire légère par temps frais",
        "symptomes": "Genoux ou hanches un peu raides lorsque la température baisse.",
        "traitement_ordonne": (
            "1. Chaleur et massage : compresse tiède ou massage doux avec huile tiède (ricin, coco ou huile de massage).\n"
            "2. Mouvement régulier : marcher calmement pour entretenir la mobilité.\n"
            "3. Suivi : observer sur 4 à 6 jours."
        ),
        "precautions": "Consulter si douleur vive, gonflement ou raideur durable.",
        "verset_reference": "Psaume 18:32",
        "verset_texte": "Dieu ceint de force et rend le chemin sûr et affermi.",
        "priere_texte": "Seigneur, réchauffe et affermis les articulations dans la paix.",
        "audio_fichier": "priere_articulations_frais.mp3",
    },