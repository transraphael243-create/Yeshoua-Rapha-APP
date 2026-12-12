"""Accès aux fiches thématiques bibliques enregistrées localement."""

from modules.database import get_connection


THEMES_COMPLEMENTAIRES = (
    (
        "Peur, angoisse et nuits agitées",
        "Psaume 4:8 / Psaume 34:4",
        "Le psalmiste exprime la confiance qui permet de se coucher en paix et raconte avoir cherché le Seigneur pour être délivré de ses frayeurs.",
        "Paroles originales : « Dans le silence de la nuit, je dépose mes craintes ; que la paix m’accompagne jusqu’au matin. »",
        "Éviter de ressasser les problèmes juste avant le sommeil, respirer calmement, déposer ses craintes avant de dormir et demander de l'aide en cas d'angoisse persistante.",
    ),
    (
        "Découragement et perte d'espoir",
        "Lamentations 3:21-23 / Romains 15:13",
        "Le souvenir de la fidélité et de la compassion renouvelées nourrit l'espérance ; le texte de Romains évoque une joie et une paix qui soutiennent l'espérance.",
        "Paroles originales : « Même aujourd’hui, un pas reste possible ; que l’espérance et la paix éclairent mon chemin. »",
        "Faire le point sur une seule étape à la fois, ne pas s'isoler, rappeler les petits appuis reçus et garder une espérance réaliste.",
    ),
    (
        "Douleur physique, maladie et patience",
        "Psaume 41:3 / 2 Corinthiens 12:9",
        "Le psaume parle de soutien dans la maladie ; la lettre rappelle une grâce suffisante et une force qui peut se manifester dans la faiblesse.",
        "Paroles originales : « Pour aujourd’hui, donne-moi patience et courage ; que la bienveillance m’entoure dans l’épreuve. »",
        "Suivre sérieusement les soins et avis médicaux, respecter le repos du corps, éviter les excès et s'entourer avec bienveillance.",
    ),
    (
        "Paix intérieure face au tumulte",
        "Jean 14:27 / Psaume 46:1-2",
        "Jésus présente une paix qui demeure au milieu des inquiétudes ; le psaume décrit Dieu comme un refuge et un secours lorsque tout semble vaciller.",
        "Paroles originales : « Au milieu du bruit, je retrouve un souffle paisible et un pas après l’autre. »",
        "Couper quelques minutes les sources de bruit et d'agitation, respirer lentement et recentrer l'attention sur l'essentiel du moment.",
    ),
    (
        "Pardon et libération du cœur",
        "Matthieu 6:14-15 / Éphésiens 4:31-32",
        "Ces passages invitent à laisser la compassion et le pardon remplacer l'amertume, à l'exemple de la grâce reçue.",
        "Paroles originales : « Je choisis la douceur sans nier ma blessure ; que mon cœur se libère de l’amertume. »",
        "Poser des limites saines si nécessaire tout en refusant de nourrir l'amertume qui ronge de l'intérieur.",
    ),
    (
        "Solitude et sentiment d'abandon",
        "Deutéronome 31:6 / Psaume 27:10",
        "Les textes rappellent une présence fidèle et un accueil qui ne s'effacent pas lorsque les liens humains semblent manquer.",
        "Paroles originales : « Même dans le silence, une présence m’accompagne ; j’ouvre doucement la porte au lien. »",
        "Faire un petit pas vers un proche ou une communauté de confiance, même par un simple message, et garder une routine quotidienne.",
    ),
    (
        "Deuil, perte et chagrin",
        "Psaume 34:18 / Matthieu 5:4",
        "Ces passages évoquent la proximité auprès des cœurs brisés et le réconfort accordé à ceux qui pleurent.",
        "Paroles originales : « Mes larmes ont leur place ; que le réconfort vienne à son rythme et m’entoure. »",
        "Autoriser les larmes et le temps du deuil sans se presser ni se juger, et accepter le soutien concret autour de soi.",
    ),
    (
        "Manque de sagesse devant un choix important",
        "Jacques 1:5 / Proverbes 3:5-6",
        "La sagesse peut être demandée avec confiance ; les textes encouragent à chercher une direction avec humilité et discernement.",
        "Paroles originales : « Éclaire mon discernement ; aide-moi à choisir avec calme, vérité et sagesse. »",
        "Lister les avantages, les risques et les conséquences à moyen terme avant de trancher, et demander conseil à des personnes avisées.",
    ),
    (
        "Colère, irritation et maîtrise de soi",
        "Jacques 1:19-20 / Proverbes 16:32",
        "Les textes valorisent l'écoute patiente et la maîtrise de soi plutôt qu'une réaction précipitée sous l'effet de la colère.",
        "Paroles originales : « J’accorde une pause à mes mots ; que l’écoute ouvre un chemin plus doux. »",
        "Faire une pause avant de répondre ou d'agir à chaud, identifier ce qui a blessé ou frustré et parler calmement.",
    ),
    (
        "Culpabilité et besoin de relèvement",
        "1 Jean 1:9 / Psaume 103:10-12",
        "La reconnaissance sincère de ses torts ouvre un chemin de pardon ; le psaume évoque une compassion qui dépasse la faute.",
        "Paroles originales : « J’apprends de mes erreurs, je répare ce qui est possible et je me relève avec humilité. »",
        "Reconnaître honnêtement l'erreur, réparer ce qui peut l'être, puis accepter d'avancer sans rester figé dans la honte.",
    ),
    (
        "Doute et vacillement de la foi",
        "Marc 9:24 / Jude 1:22",
        "Un appel à l'aide peut coexister avec le doute ; les textes encouragent à accueillir avec compassion ceux qui hésitent.",
        "Paroles originales : « J’apporte mes questions telles qu’elles sont ; un pas de confiance peut grandir aujourd’hui. »",
        "Exprimer ses questions avec sincérité au lieu de les cacher, relire les repères solides et avancer pas à pas.",
    ),
    (
        "Manque d'argent et difficultés matérielles",
        "Matthieu 6:31-33 / Philippiens 4:19",
        "Les passages invitent à ne pas laisser l'inquiétude gouverner toute la vie et à chercher d'abord ce qui est essentiel, dans la confiance.",
        "Paroles originales : « Pour aujourd’hui, je fais un pas utile ; que la solidarité et la sagesse m’accompagnent. »",
        "Prioriser les besoins vitaux, éviter les dépenses impulsives et chercher des pistes concrètes de revenu ou d'entraide.",
    ),
    (
        "Tensions familiales et incompréhensions",
        "Colossiens 3:13-14 / Proverbes 15:1",
        "Les textes encouragent le pardon, l'amour qui rassemble et une réponse douce qui peut apaiser un échange tendu.",
        "Paroles originales : « Que nos paroles construisent un pont ; que l’écoute garde nos liens vivants. »",
        "Privilégier l'écoute avant de vouloir avoir raison, choisir des mots apaisants et fixer un moment calme pour dialoguer.",
    ),
    (
        "Conflits au travail ou dans les responsabilités",
        "Colossiens 3:23 / Romains 12:18",
        "Ces passages encouragent à agir avec sincérité et à rechercher la paix dans la mesure de ce qui dépend de soi.",
        "Paroles originales : « Je travaille avec droiture et cherche une issue juste, sans perdre ma bienveillance. »",
        "Rester professionnel, factuel et intègre, documenter les points clés et rechercher une issue constructive quand c'est possible.",
    ),
    (
        "Jalousie, comparaison et envie",
        "Galates 5:26 / 1 Timothée 6:6",
        "Les textes mettent en garde contre la rivalité et rappellent la valeur d'une vie nourrie par le contentement et la gratitude.",
        "Paroles originales : « Je respecte mon propre chemin et transforme l’envie en élan pour grandir. »",
        "Revenir à son propre chemin et à ses propres capacités, cultiver la gratitude et transformer l'envie en motivation saine.",
    ),
    (
        "Tentation et besoin de fermeté",
        "1 Corinthiens 10:13 / Jacques 4:7",
        "Les passages encouragent à chercher une voie pour résister à l'épreuve et à tenir ferme dans ce qui est juste.",
        "Paroles originales : « Je choisis aujourd’hui ce qui me fortifie et demande du soutien pour tenir bon. »",
        "Éviter les lieux, habitudes ou déclencheurs qui fragilisent, mettre en place des garde-fous simples et s'entourer.",
    ),
    (
        "Attente longue et impatience",
        "Psaume 37:7 / Galates 6:9",
        "Ces textes invitent à patienter avec confiance et à ne pas se lasser de faire le bien, même lorsque les résultats tardent.",
        "Paroles originales : « Dans l’attente, je prépare ce qui dépend de moi et garde un rythme de paix. »",
        "Utiliser le temps d'attente pour préparer ce qui dépend de soi (compétences, organisation, santé) plutôt que de s'épuiser en vain.",
    ),
    (
        "Rejet, injustice et critique",
        "Psaume 37:5-6 / 1 Pierre 2:23",
        "Les textes encouragent à confier sa cause à Dieu et à ne pas répondre au tort par la vengeance.",
        "Paroles originales : « Je garde ma dignité et réponds avec mesure ; la vérité peut avancer sans haine. »",
        "Trier ce qui est juste dans la remarque de ce qui est injuste, garder sa dignité et ne pas répondre à la méchanceté par la méchanceté.",
    ),
    (
        "Gratitude et reconnaissance au quotidien",
        "1 Thessaloniciens 5:18 / Psaume 103:2",
        "Les passages invitent à cultiver la reconnaissance et à se rappeler les bienfaits reçus au fil des jours.",
        "Paroles originales : « Je remarque les petites lumières du jour et leur laisse une place dans mon cœur. »",
        "Noter chaque jour deux ou trois éléments positifs ou grâces reçues pour entraîner l'esprit à voir au-delà des manques.",
    ),
    (
        "Courage pour commencer ou recommencer",
        "Josué 1:9 / 2 Timothée 1:7",
        "Les textes encouragent à avancer avec courage et rappellent que la peur n'a pas à diriger chaque décision.",
        "Paroles originales : « Je commence là où je suis ; le courage grandit au fil des pas. »",
        "Commencer petit dès aujourd'hui plutôt que d'attendre des conditions parfaites, et accepter l'apprentissage des débuts.",
    ),
    (
        "Protection dans les déplacements et les journées",
        "Psaume 121:7-8 / Proverbes 3:23-26",
        "Ces passages expriment la confiance en une garde tout au long des allées et venues et un chemin parcouru sans crainte.",
        "Paroles originales : « Que mes pas soient attentifs et paisibles, du départ jusqu’au retour. »",
        "Garder prudence, vigilance et bon sens dans chaque déplacement et chaque tâche quotidienne.",
    ),
    (
        "Unité, fraternité et esprit d'équipe",
        "Psaume 133:1 / Éphésiens 4:2-3",
        "Les textes célèbrent la joie de vivre ensemble et encouragent patience, humilité et maintien de l'unité.",
        "Paroles originales : « Chacun apporte sa part ; ensemble, nous avançons avec respect et bienveillance. »",
        "Clarifier les rôles de chacun, parler avec franchise et bienveillance, et privilégier l'intérêt commun.",
    ),
    (
        "Espérance tournée vers l'avenir",
        "Jérémie 29:11 / Romains 8:28",
        "Les passages orientent vers une espérance et un avenir, tout en rappelant que les expériences peuvent contribuer à un bien plus vaste.",
        "Paroles originales : « Je garde un cap d’espérance et accueille le jour présent, un pas après l’autre. »",
        "Garder un cap clair et positif tout en restant ancré dans le présent, un jour après l'autre.",
    ),
    (
        "Convalescence et reprise des forces après une maladie",
        "Psaume 30:2-3 / 3 Jean 1:2",
        "Ces passages expriment la reconnaissance après le relèvement et le souhait d'une bonne santé, dans le corps comme dans la vie intérieure.",
        "Paroles originales : « Chaque jour, un peu de force revient ; j’avance à mon rythme avec patience. »",
        "Reprendre les activités progressivement, écouter les signaux de fatigue et ne pas brûler les étapes de récupération.",
    ),
    (
        "Accompagner un proche malade ou souffrant",
        "Galates 6:2 / Proverbes 17:17",
        "Les textes encouragent à porter les fardeaux les uns des autres et à rester présent avec fidélité dans les moments difficiles.",
        "Paroles originales : « Je reste près de toi avec douceur ; tu n’as pas à traverser cette heure seul. »",
        "Offrir une présence simple et rassurante, respecter le rythme du malade et éviter les jugements hâtifs.",
    ),
    (
        "Insomnie, agitation mentale et pensées répétitives",
        "Psaume 63:6-7 / Proverbes 3:24",
        "Ces passages évoquent le souvenir médité dans le calme et le repos paisible lorsque vient la nuit.",
        "Paroles originales : « Je laisse la nuit ralentir mes pensées ; mon souffle s’apaise et le repos peut venir. »",
        "Écrire les préoccupations sur papier avant de se coucher pour libérer l'esprit, limiter les écrans et adopter une respiration lente.",
    ),
    (
        "Peur de l'avenir et incertitude du lendemain",
        "Matthieu 6:34 / Proverbes 16:9",
        "Les textes invitent à ne pas porter aujourd'hui tout le poids du lendemain et à avancer avec humilité dans ses projets.",
        "Paroles originales : « Je prends soin du jour présent ; demain se construira pas à pas. »",
        "Concentrer son énergie sur les actions utiles d'aujourd'hui et accepter de ne pas tout contrôler à l'avance.",
    ),
    (
        "Estime de soi blessée et sentiment d'infériorité",
        "Psaume 139:13-14 / Éphésiens 2:10",
        "Ces passages présentent chaque personne comme précieuse et façonnée avec soin, appelée à accomplir des œuvres bonnes.",
        "Paroles originales : « Ma valeur ne se résume pas à mes résultats ; je grandis avec mes dons et mes limites. »",
        "Cesser de se mesurer uniquement aux réussites extérieures, reconnaître ses talents réels et se parler avec justice et respect.",
    ),
    (
        "Pression des responsabilités et surcharge mentale",
        "Matthieu 11:28-30 / Exode 18:17-18",
        "Jésus invite les personnes fatiguées à trouver du repos ; le conseil de Jéthro rappelle qu'une charge trop lourde doit être partagée.",
        "Paroles originales : « Je peux demander de l’aide et faire une pause ; tout ne repose pas sur moi seul. »",
        "Déléguer ce qui peut l'être, hiérarchiser les priorités urgentes et s'accorder de vraies pauses de récupération.",
    ),
    (
        "Échec, erreur et besoin de rebondir",
        "Proverbes 24:16 / Michée 7:8",
        "Ces passages évoquent la possibilité de se relever après une chute et de retrouver la lumière après une période sombre.",
        "Paroles originales : « Une erreur n’est pas toute mon histoire ; je me relève et j’apprends le prochain pas. »",
        "Analyser objectivement ce qui n'a pas fonctionné pour en tirer une leçon, sans confondre une erreur ponctuelle avec sa valeur.",
    ),
    (
        "Trahison, déception humaine et confiance brisée",
        "Psaume 55:12-14 / Psaume 62:7-8",
        "Les psaumes nomment la douleur d'une confiance blessée et invitent à chercher un refuge sûr pour déposer son cœur.",
        "Paroles originales : « Je prends le temps de guérir ; ma confiance se reconstruira avec discernement. »",
        "Laisser le temps à la blessure de cicatrider, ajuster son niveau de confiance avec discernement et ne pas généraliser à tous.",
    ),
    (
        "Solitude affective et besoin d'amour vrai",
        "Psaume 68:6 / 1 Jean 4:16",
        "Ces textes évoquent une place pour chacun au sein d'une communauté et présentent l'amour comme une demeure où grandir.",
        "Paroles originales : « Je mérite des liens sincères ; je m’ouvre avec patience à une affection respectueuse. »",
        "Cultiver des amitiés saines et sincères, rester ouvert aux rencontres positives et ne pas se précipiter dans des relations fragiles.",
    ),
    (
        "Éducation des enfants et transmission de repères",
        "Proverbes 22:6 / Éphésiens 6:4",
        "Les passages soulignent l'importance d'une éducation attentive et d'un accompagnement qui ne décourage pas l'enfant.",
        "Paroles originales : « Par l’exemple, l’écoute et la constance, nous semons des repères qui aident à grandir. »",
        "Allier fermeté claire, écoute attentive et exemple concret au quotidien plutôt que la colère ou l'incohérence.",
    ),
    (
        "Mariage, couple et dialogue apaisé",
        "Éphésiens 4:26 / 1 Corinthiens 13:4-7",
        "Ces textes invitent à traiter les désaccords sans laisser la colère s'installer et décrivent un amour patient et bienveillant.",
        "Paroles originales : « Nous nous parlons avec respect et cherchons ensemble un chemin de compréhension. »",
        "Parler avec respect et écoute active, régler les malentendus rapidement et protéger l'espace de dialogue du couple.",
    ),
    (
        "Perte d'emploi ou instabilité professionnelle",
        "Psaume 90:17 / Proverbes 14:23",
        "Le psaume exprime le souhait que le travail porte du fruit ; les Proverbes rappellent la valeur d'un effort concret et persévérant.",
        "Paroles originales : « Mes compétences gardent leur valeur ; je prépare avec courage la prochaine étape. »",
        "Structurer une routine de recherche ou de création d'activité, valoriser ses compétences acquises et solliciter son réseau.",
    ),
    (
        "Tentation de la vengeance et désir de justice",
        "Romains 12:19-21 / Proverbes 20:22",
        "Les textes déconseillent la vengeance personnelle et encouragent à répondre au mal par le bien, sans renoncer à la justice.",
        "Paroles originales : « Je cherche une voie juste et ferme, sans laisser la rancune choisir mes actes. »",
        "Choisir une réponse ferme mais maîtrisée, s'appuyer sur des voies justes et ne pas laisser la rancune diriger ses actes.",
    ),
    (
        "Manque de discernement face aux faux conseils",
        "1 Thessaloniciens 5:21 / Proverbes 11:14",
        "Ces passages recommandent d'examiner ce qui est entendu et rappellent la valeur de conseils nombreux et avisés.",
        "Paroles originales : « J’examine avec calme, je vérifie les faits et je choisis ce qui porte de bons fruits. »",
        "Vérifier les faits, comparer plusieurs avis fiables et observer les fruits concrets d'une parole ou d'une proposition.",
    ),
    (
        "Joie perdue et sécheresse intérieure",
        "Néhémie 8:10 / Psaume 51:12",
        "Ces textes évoquent une joie qui peut soutenir et la demande d'un cœur renouvelé lorsque l'élan intérieur faiblit.",
        "Paroles originales : « Une petite joie peut renaître ; j’accueille la lumière simple de ce jour. »",
        "Revenir aux habitudes simples qui font du bien, partager un temps fraternel et accueillir la joie même dans la simplicité.",
    ),
    (
        "Humilité face au succès ou à la reconnaissance",
        "Proverbes 16:18 / 1 Pierre 5:5-6",
        "Les passages mettent en garde contre l'orgueil et invitent à recevoir la reconnaissance avec humilité et gratitude.",
        "Paroles originales : « Je remercie celles et ceux qui ont contribué ; le succès se partage avec humilité. »",
        "Remercier ceux qui ont contribué au chemin parcouru, rester attentif aux besoins des autres et garder les pieds sur terre.",
    ),
    (
        "Persévérance dans une prière qui semble sans réponse",
        "Luc 18:1 / Hébreux 10:35-36",
        "Ces passages encouragent à ne pas se décourager, à persévérer et à garder patience lorsque l'attente se prolonge.",
        "Paroles originales : « Je garde une parole sincère et reste attentif aux chemins qui s’ouvrent avec le temps. »",
        "Garder une prière sincère et constante tout en restant attentif aux chemins ouverts et aux leçons du temps d'attente.",
    ),
    (
        "Peur du jugement des autres et regard critique",
        "Galates 1:10 / Proverbes 29:25",
        "Les textes distinguent la recherche d'approbation humaine d'une conduite fidèle à ses convictions et rappellent que la crainte peut piéger.",
        "Paroles originales : « Je choisis la droiture plutôt que l’approbation de tous ; mes valeurs guident mes pas. »",
        "Clarifier ses propres valeurs et objectifs, accepter de ne pas plaire à tout le monde et avancer avec droiture.",
    ),
    (
        "Préparation d'un nouveau départ ou d'un projet",
        "Proverbes 16:3 / Ésaïe 43:18-19",
        "Les passages encouragent à confier ses projets et à rester attentif aux possibilités nouvelles qui peuvent apparaître.",
        "Paroles originales : « Je prépare un chemin réaliste et reste ouvert aux commencements possibles. »",
        "Poser un plan réaliste étape par étape, vérifier les ressources disponibles et laisser derrière soi les blocages inutiles.",
    ),
    (
        "Reconnaissance pour la guérison et le relèvement",
        "Psaume 103:1-4 / Luc 17:15-16",
        "Ces textes expriment la gratitude pour les bienfaits reçus et invitent à prendre le temps de remercier après une délivrance.",
        "Paroles originales : « Avec gratitude, j’accueille les forces retrouvées et partage à mon tour l’encouragement. »",
        "Prendre le temps de remercier, prendre soin de sa santé retrouvée et encourager à son tour ceux qui traversent une épreuve.",
    ),
)


def lister_fiches(recherche="", favoris_seulement=False):
    clauses = []
    valeurs = []
    terme = (recherche or "").strip()
    if terme:
        motif = f"%{terme}%"
        clauses.append("(theme LIKE ? OR reference LIKE ? OR synthese LIKE ? OR paroles_chants LIKE ? OR conseils LIKE ?)")
        valeurs.extend([motif] * 5)
    if favoris_seulement:
        clauses.append("favori = 1")
    where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    conn = get_connection()
    cur = conn.cursor()
    for theme, reference, synthese, paroles_chants, conseils in THEMES_COMPLEMENTAIRES:
        cur.execute(
            "SELECT id FROM fiches_bibliques WHERE theme=? OR reference=? LIMIT 1;",
            (theme, reference),
        )
        if cur.fetchone() is None:
            cur.execute(
                """INSERT INTO fiches_bibliques
                   (theme, reference, synthese, paroles_chants, conseils)
                   VALUES (?, ?, ?, ?, ?);""",
                (theme, reference, synthese, paroles_chants, conseils),
            )
    rows = conn.execute(
        f"""SELECT id, theme, reference, synthese, paroles_chants, conseils,
                   favori, date_modification
            FROM fiches_bibliques {where}
            ORDER BY favori DESC, theme COLLATE NOCASE, id DESC;""",
        valeurs,
    ).fetchall()
    conn.commit()
    conn.close()
    return [
        {
            "id": row[0], "theme": row[1], "reference": row[2],
            "synthese": row[3], "paroles_chants": row[4],
            "conseils": row[5], "favori": bool(row[6]),
            "date_modification": row[7],
        }
        for row in rows
    ]


def obtenir_fiche(fiche_id):
    return next((fiche for fiche in lister_fiches() if fiche["id"] == fiche_id), None)


def enregistrer_fiche(theme, reference, synthese, paroles_chants, conseils, fiche_id=None):
    donnees = tuple((valeur or "").strip() for valeur in (theme, reference, synthese, paroles_chants, conseils))
    if not donnees[0] or not donnees[1]:
        return None, "Le thème et la référence biblique sont obligatoires."
    conn = get_connection()
    cur = conn.cursor()
    if fiche_id is None:
        cur.execute(
            """INSERT INTO fiches_bibliques
               (theme, reference, synthese, paroles_chants, conseils)
               VALUES (?, ?, ?, ?, ?);""",
            donnees,
        )
        resultat_id = cur.lastrowid
    else:
        cur.execute(
            """UPDATE fiches_bibliques SET theme=?, reference=?, synthese=?,
               paroles_chants=?, conseils=?, date_modification=CURRENT_TIMESTAMP
               WHERE id=?;""",
            (*donnees, fiche_id),
        )
        resultat_id = fiche_id if cur.rowcount else None
    conn.commit()
    conn.close()
    return resultat_id, "Fiche biblique enregistrée." if resultat_id else "Fiche introuvable."


def basculer_favori(fiche_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE fiches_bibliques SET favori=CASE favori WHEN 1 THEN 0 ELSE 1 END, "
        "date_modification=CURRENT_TIMESTAMP WHERE id=?;",
        (fiche_id,),
    )
    resultat = cur.rowcount > 0
    conn.commit()
    conn.close()
    return resultat
