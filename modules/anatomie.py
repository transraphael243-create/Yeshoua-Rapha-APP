from modules.database import get_connection


def lister_categories(parent_id=None):
    conn = get_connection()
    cur = conn.cursor()
    if parent_id is None:
        cur.execute(
            """
            SELECT id, nom, parent_id, ordre_anatomique
            FROM categories_anatomiques
            WHERE parent_id IS NULL
            ORDER BY ordre_anatomique ASC, id ASC;
            """
        )
    else:
        cur.execute(
            """
            SELECT id, nom, parent_id, ordre_anatomique
            FROM categories_anatomiques
            WHERE parent_id = ?
            ORDER BY ordre_anatomique ASC, id ASC;
            """,
            (parent_id,),
        )
    rows = cur.fetchall()
    conn.close()
    return [
        {"id": r[0], "nom": r[1], "parent_id": r[2], "ordre": r[3]}
        for r in rows
    ]


def lister_toutes_categories_ordonnees():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT id, nom, parent_id, ordre_anatomique
        FROM categories_anatomiques
        ORDER BY ordre_anatomique ASC, id ASC;
        """
    )
    rows = cur.fetchall()
    conn.close()
    return [
        {"id": r[0], "nom": r[1], "parent_id": r[2], "ordre": r[3]}
        for r in rows
    ]


def obtenir_chemin_categorie(categorie_id):
    conn = get_connection()
    cur = conn.cursor()
    noms = []
    courant_id = categorie_id
    while courant_id is not None:
        cur.execute(
            "SELECT nom, parent_id FROM categories_anatomiques WHERE id = ?;",
            (courant_id,),
        )
        row = cur.fetchone()
        if not row:
            break
        noms.append(row[0])
        courant_id = row[1]
    conn.close()
    noms.reverse()
    return " > ".join(noms)


def _collecter_ids_descendants(categorie_id, cur):
    ids = [categorie_id]
    cur.execute(
        "SELECT id FROM categories_anatomiques WHERE parent_id = ?;",
        (categorie_id,),
    )
    enfants = [r[0] for r in cur.fetchall()]
    for enf_id in enfants:
        ids.extend(_collecter_ids_descendants(enf_id, cur))
    return ids


def lister_maladies_par_categorie(categorie_id, inclure_sous_categories=True):
    conn = get_connection()
    cur = conn.cursor()
    if inclure_sous_categories:
        ids = _collecter_ids_descendants(categorie_id, cur)
    else:
        ids = [categorie_id]

    placeholders = ",".join("?" for _ in ids)
    cur.execute(
        f"""
        SELECT m.id, m.categorie_id, c.nom AS categorie_nom, c.ordre_anatomique,
               m.nom_maladie, m.symptomes, m.traitement_ordonne, m.precautions,
               m.signes_alerte,
               m.verset_reference, m.verset_texte, m.priere_texte, m.audio_fichier
        FROM maladies_traitements m
        JOIN categories_anatomiques c ON m.categorie_id = c.id
        WHERE m.categorie_id IN ({placeholders})
        ORDER BY c.ordre_anatomique ASC, m.id ASC;
        """,
        ids,
    )
    rows = cur.fetchall()
    conn.close()

    resultats = []
    for r in rows:
        resultats.append(
            {
                "id": r[0],
                "categorie_id": r[1],
                "categorie_nom": r[2],
                "ordre_anatomique": r[3],
                "chemin_anatomique": obtenir_chemin_categorie(r[1]),
                "nom_maladie": r[4],
                "symptomes": r[5],
                "traitement_ordonne": r[6],
                "precautions": r[7],
                "signes_alerte": r[8] or "",
                "verset_reference": r[9],
                "verset_texte": r[10],
                "priere_texte": r[11],
                "audio_fichier": r[12],
            }
        )
    return resultats


def rechercher_maladies(terme, limite=50):
    terme = (terme or "").strip()
    if not terme:
        return []
    motif = f"%{terme}%"
    conn = get_connection()
    rows = conn.execute(
        """WITH RECURSIVE chemin(id, chemin) AS (
               SELECT id, nom FROM categories_anatomiques WHERE parent_id IS NULL
               UNION ALL
               SELECT c.id, chemin.chemin || ' > ' || c.nom
               FROM categories_anatomiques c JOIN chemin ON c.parent_id=chemin.id
           )
           SELECT m.id, m.categorie_id, c.nom, c.ordre_anatomique,
                  m.nom_maladie, m.symptomes, m.traitement_ordonne, m.precautions,
                  m.signes_alerte, m.verset_reference, m.verset_texte,
                  m.priere_texte, m.audio_fichier, chemin.chemin
           FROM maladies_traitements m
           JOIN categories_anatomiques c ON c.id=m.categorie_id
           JOIN chemin ON chemin.id=c.id
           WHERE m.nom_maladie LIKE ? OR m.symptomes LIKE ? OR chemin.chemin LIKE ?
           ORDER BY c.ordre_anatomique, m.nom_maladie LIMIT ?;""",
        (motif, motif, motif, limite),
    ).fetchall()
    conn.close()
    return [
        {
            "id": r[0], "categorie_id": r[1], "categorie_nom": r[2],
            "ordre_anatomique": r[3], "nom_maladie": r[4], "symptomes": r[5],
            "traitement_ordonne": r[6], "precautions": r[7],
            "signes_alerte": r[8] or "", "verset_reference": r[9],
            "verset_texte": r[10], "priere_texte": r[11],
            "audio_fichier": r[12], "chemin_anatomique": r[13],
        }
        for r in rows
    ]