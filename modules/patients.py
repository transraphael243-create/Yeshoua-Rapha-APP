from datetime import datetime
from pathlib import Path

from modules.database import ORDONNANCES_DIR, get_connection


def ajouter_patient(
    nom_complet, age=None, telephone="", notes="", prenom="", sexe="",
    antecedents_allergies="",
):
    nom_propre = (nom_complet or "").strip()
    if not nom_propre:
        return None, "Le nom complet du patient est obligatoire."

    age_val = None
    if age is not None and str(age).strip() != "":
        try:
            age_val = int(age)
            if age_val < 0 or age_val > 130:
                raise ValueError
        except ValueError:
            return None, "L'âge doit être un nombre entier entre 0 et 130."

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO patients (
            nom_complet, prenom, sexe, age, telephone, notes, antecedents_allergies
        ) VALUES (?, ?, ?, ?, ?, ?, ?);
        """,
        (
            nom_propre, (prenom or "").strip(), (sexe or "").strip(), age_val,
            (telephone or "").strip(), (notes or "").strip(),
            (antecedents_allergies or "").strip(),
        ),
    )
    patient_id = cur.lastrowid
    conn.commit()
    conn.close()
    return patient_id, "Patient enregistré avec succès."


def lister_patients(recherche=""):
    conn = get_connection()
    cur = conn.cursor()
    terme = f"%{(recherche or '').strip()}%"
    if (recherche or "").strip():
        cur.execute(
            """
                 SELECT id, nom_complet, prenom, sexe, age, telephone, notes,
                     antecedents_allergies
            FROM patients
                      WHERE nom_complet LIKE ? OR prenom LIKE ?
                          OR (prenom || ' ' || nom_complet) LIKE ? OR telephone LIKE ?
            ORDER BY id DESC;
            """,
                      (terme, terme, terme, terme),
        )
    else:
        cur.execute(
            """
                 SELECT id, nom_complet, prenom, sexe, age, telephone, notes,
                     antecedents_allergies
            FROM patients
            ORDER BY id DESC;
            """
        )
    rows = cur.fetchall()
    conn.close()
    return [
        {
            "id": r[0], "nom_complet": r[1], "prenom": r[2] or "",
            "sexe": r[3] or "", "age": r[4], "telephone": r[5] or "",
            "notes": r[6] or "", "antecedents_allergies": r[7] or "",
            "nom_affichage": " ".join(part for part in (r[2] or "", r[1]) if part),
        }
        for r in rows
    ]


def obtenir_patient(patient_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
         SELECT id, nom_complet, prenom, sexe, age, telephone, notes,
             antecedents_allergies
        FROM patients
        WHERE id = ?;
        """,
        (patient_id,),
    )
    r = cur.fetchone()
    conn.close()
    if not r:
        return None
    return {
        "id": r[0], "nom_complet": r[1], "prenom": r[2] or "",
        "sexe": r[3] or "", "age": r[4], "telephone": r[5] or "",
        "notes": r[6] or "", "antecedents_allergies": r[7] or "",
        "nom_affichage": " ".join(part for part in (r[2] or "", r[1]) if part),
    }


def modifier_patient(
    patient_id, nom_complet, prenom="", sexe="", age=None, telephone="",
    antecedents_allergies="", notes="",
):
    nom = (nom_complet or "").strip()
    if not nom:
        return False, "Le nom du patient est obligatoire."
    age_val = None
    if age is not None and str(age).strip():
        try:
            age_val = int(age)
            if age_val < 0 or age_val > 130:
                raise ValueError
        except ValueError:
            return False, "L'âge doit être un nombre entier entre 0 et 130."
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """UPDATE patients SET nom_complet=?, prenom=?, sexe=?, age=?, telephone=?,
           antecedents_allergies=?, notes=? WHERE id=?;""",
        (
            nom, (prenom or "").strip(), (sexe or "").strip(), age_val,
            (telephone or "").strip(), (antecedents_allergies or "").strip(),
            (notes or "").strip(), patient_id,
        ),
    )
    conn.commit()
    modifie = cur.rowcount > 0
    conn.close()
    return modifie, "Identité du patient mise à jour." if modifie else "Patient introuvable."


def supprimer_patient(patient_id):
    """Supprimer les données liées dans une transaction cohérente."""
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("BEGIN IMMEDIATE;")
        ordonnance_ids = [
            row[0] for row in cur.execute(
                "SELECT id FROM ordonnances WHERE patient_id=?;", (patient_id,)
            ).fetchall()
        ]
        cur.execute("DELETE FROM consultations WHERE patient_id=?;", (patient_id,))
        cur.execute("DELETE FROM ordonnances WHERE patient_id=?;", (patient_id,))
        cur.execute("DELETE FROM patients WHERE id=?;", (patient_id,))
        supprime = cur.rowcount > 0
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
    for ordonnance_id in ordonnance_ids:
        for extension in ("txt", "pdf"):
            for chemin in Path(ORDONNANCES_DIR).glob(
                f"ordonnance_{ordonnance_id}_*.{extension}"
            ):
                chemin.unlink(missing_ok=True)
    return supprime


def ajouter_consultation(patient_id, motif, notes="", date_rappel=""):
    motif = (motif or "").strip()
    if not motif:
        return None, "Le motif de consultation est obligatoire."
    rappel, erreur = _valider_date_rappel(date_rappel)
    if erreur:
        return None, erreur
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO consultations (patient_id, motif, notes, date_rappel) VALUES (?, ?, ?, ?);",
        (patient_id, motif, (notes or "").strip(), rappel),
    )
    consultation_id = cur.lastrowid
    conn.commit()
    conn.close()
    return consultation_id, "Consultation enregistrée."


def _valider_date_rappel(date_rappel):
    valeur = (date_rappel or "").strip()
    if not valeur:
        return "", None
    try:
        datetime.strptime(valeur, "%Y-%m-%d")
    except ValueError:
        return None, "La date de rappel doit respecter le format AAAA-MM-JJ."
    return valeur, None


def lister_consultations(patient_id):
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, date_creation, motif, notes, date_rappel FROM consultations "
        "WHERE patient_id=? ORDER BY id DESC;",
        (patient_id,),
    ).fetchall()
    conn.close()
    return [
        {
            "id": row[0], "date_creation": row[1], "motif": row[2],
            "notes": row[3], "date_rappel": row[4] or "",
        }
        for row in rows
    ]


def lister_rappels_echus():
    conn = get_connection()
    rows = conn.execute(
        """SELECT c.id, c.date_rappel, c.motif, p.prenom, p.nom_complet
           FROM consultations c JOIN patients p ON p.id=c.patient_id
           WHERE c.date_rappel <> '' AND c.date_rappel <= date('now', 'localtime')
           ORDER BY c.date_rappel, c.id;"""
    ).fetchall()
    conn.close()
    return [
        {
            "id": row[0], "date_rappel": row[1], "motif": row[2],
            "patient_nom": " ".join(part for part in (row[3] or "", row[4]) if part),
        }
        for row in rows
    ]


def supprimer_consultation(consultation_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM consultations WHERE id=?;", (consultation_id,))
    supprime = cur.rowcount > 0
    conn.commit()
    conn.close()
    return supprime