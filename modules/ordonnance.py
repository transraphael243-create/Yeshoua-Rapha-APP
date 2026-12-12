from datetime import datetime
import os
import re
from pathlib import Path
from modules.database import ORDONNANCES_DIR, get_connection
from modules.patients import obtenir_patient


def _nettoyer_nom_fichier(texte):
    propre = re.sub(r"[^\w\-]+", "_", (texte or "ordonnance").strip())
    return propre.strip("_") or "ordonnance"


def _obtenir_maladie(maladie_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT m.id, m.categorie_id, c.nom AS categorie_nom,
               m.nom_maladie, m.symptomes, m.traitement_ordonne, m.precautions,
               m.verset_reference, m.verset_texte, m.priere_texte
        FROM maladies_traitements m
        JOIN categories_anatomiques c ON m.categorie_id = c.id
        WHERE m.id = ?;
        """,
        (maladie_id,),
    )
    r = cur.fetchone()
    conn.close()
    if not r:
        return None
    return {
        "id": r[0],
        "categorie_id": r[1],
        "categorie_nom": r[2],
        "nom_maladie": r[3],
        "symptomes": r[4],
        "traitement_ordonne": r[5],
        "precautions": r[6],
        "verset_reference": r[7],
        "verset_texte": r[8],
        "priere_texte": r[9],
    }


def creer_ordonnance(patient_id, maladie_id, prescriptions_personnalisees=""):
    patient = obtenir_patient(patient_id)
    if not patient:
        return None, "Patient introuvable."

    maladie = _obtenir_maladie(maladie_id)
    if not maladie:
        return None, "Maladie introuvable."

    prescriptions = (prescriptions_personnalisees or "").strip()
    if not prescriptions:
        prescriptions = maladie["traitement_ordonne"]

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO ordonnances (patient_id, maladie_id, prescriptions)
        VALUES (?, ?, ?);
        """,
        (patient_id, maladie_id, prescriptions),
    )
    ordonnance_id = cur.lastrowid
    conn.commit()
    conn.close()

    os.makedirs(ORDONNANCES_DIR, exist_ok=True)
    horodatage = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_nom = f"ordonnance_{ordonnance_id}_{_nettoyer_nom_fichier(patient['nom_complet'])}_{horodatage}"
    chemin_txt = os.path.join(ORDONNANCES_DIR, f"{base_nom}.txt")
    chemin_pdf = os.path.join(ORDONNANCES_DIR, f"{base_nom}.pdf")

    contenu = (
        "========================================\n"
        "YESHOUA RAPHA APP - ORDONNANCE\n"
        "========================================\n"
        f"N° Ordonnance : {ordonnance_id}\n"
        f"Date          : {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n"
        "--- PATIENT ---\n"
        f"Nom complet  : {patient['nom_affichage']}\n"
        f"Âge           : {patient['age'] if patient['age'] is not None else 'Non précisé'}\n"
        f"Téléphone     : {patient['telephone'] or 'Non précisé'}\n\n"
        "--- ORIENTATION ANATOMIQUE & AFFECTION ---\n"
        f"Zone / Catégorie : {maladie['categorie_nom']}\n"
        f"Affection        : {maladie['nom_maladie']}\n\n"
        "--- TRAITEMENT ORDONNÉ (TÊTE AUX PIEDS) ---\n"
        f"{prescriptions}\n\n"
        "--- PRÉCAUTIONS ---\n"
        f"{maladie['precautions']}\n\n"
        "--- PAROLE & PRIÈRE ---\n"
        f"Verset : {maladie['verset_reference']} — {maladie['verset_texte']}\n"
        f"Prière : {maladie['priere_texte']}\n"
    )

    with open(chemin_txt, "w", encoding="utf-8") as f:
        f.write(contenu)

    pdf_genere = False
    try:
        from fpdf import FPDF

        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 10, "YESHOUA RAPHA APP - ORDONNANCE", ln=True)
        pdf.set_font("Helvetica", "", 10)
        for ligne in contenu.splitlines()[3:]:
            ligne_safe = ligne.encode("latin-1", "replace").decode("latin-1")
            pdf.multi_cell(0, 6, ligne_safe)
        pdf.output(chemin_pdf)
        pdf_genere = True
    except Exception:
        chemin_pdf = None

    msg = f"Ordonnance #{ordonnance_id} enregistrée (.txt créé"
    msg += ", .pdf créé)." if pdf_genere else ", installez fpdf2 pour le .pdf)."
    return {
        "id": ordonnance_id,
        "chemin_txt": chemin_txt,
        "chemin_pdf": chemin_pdf,
    }, msg


def lister_ordonnances():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
         SELECT o.id, o.date_creation, p.nom_complet, m.nom_maladie,
             o.prescriptions, o.patient_id
        FROM ordonnances o
        JOIN patients p ON o.patient_id = p.id
        JOIN maladies_traitements m ON o.maladie_id = m.id
        ORDER BY o.id DESC;
        """
    )
    rows = cur.fetchall()
    conn.close()
    return [
        {
            "id": r[0],
            "date_creation": r[1],
            "patient_nom": r[2],
            "nom_maladie": r[3],
            "prescriptions": r[4],
            "patient_id": r[5],
        }
        for r in rows
    ]


def obtenir_ordonnance(ordonnance_id):
    conn = get_connection()
    row = conn.execute(
        """SELECT o.id, o.date_creation, o.patient_id, p.nom_complet, p.prenom,
                  p.age, p.telephone, m.nom_maladie, m.categorie_id,
                  o.prescriptions, m.precautions
           FROM ordonnances o
           JOIN patients p ON p.id=o.patient_id
           JOIN maladies_traitements m ON m.id=o.maladie_id
           WHERE o.id=?;""",
        (ordonnance_id,),
    ).fetchone()
    conn.close()
    if not row:
        return None
    return {
        "id": row[0], "date_creation": row[1], "patient_id": row[2],
        "patient_nom": " ".join(part for part in (row[4] or "", row[3]) if part),
        "age": row[5], "telephone": row[6] or "", "nom_maladie": row[7],
        "categorie_id": row[8], "prescriptions": row[9], "precautions": row[10],
    }


def supprimer_ordonnance(ordonnance_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM ordonnances WHERE id=?;", (ordonnance_id,))
    supprime = cur.rowcount > 0
    conn.commit()
    conn.close()
    if supprime:
        for extension in ("txt", "pdf"):
            for chemin in Path(ORDONNANCES_DIR).glob(
                f"ordonnance_{ordonnance_id}_*.{extension}"
            ):
                chemin.unlink(missing_ok=True)
    return supprime


def imprimer_ordonnance(ordonnance_id):
    """Envoyer le PDF de l'ordonnance vers l'action d'impression Windows."""
    if not hasattr(os, "startfile"):
        return False, "L'impression directe est disponible uniquement sous Windows."
    fichiers = sorted(
        Path(ORDONNANCES_DIR).glob(f"ordonnance_{ordonnance_id}_*.pdf"),
        key=lambda chemin: chemin.stat().st_mtime,
        reverse=True,
    )
    if not fichiers:
        return False, "Le PDF de cette ordonnance est introuvable."
    try:
        os.startfile(str(fichiers[0]), "print")
    except OSError as exc:
        return False, f"Impossible d'imprimer le document : {exc}"
    return True, "Document envoyé à l'imprimante par défaut."


def imprimer_texte(texte, nom_document="fiche_suivi"):
    """Créer un PDF lisible puis l'envoyer à l'imprimante Windows par défaut."""
    if not hasattr(os, "startfile"):
        return False, "L'impression directe est disponible uniquement sous Windows."
    try:
        from fpdf import FPDF

        nom = _nettoyer_nom_fichier(nom_document)
        cible = Path(ORDONNANCES_DIR) / f"{nom}_{datetime.now():%Y%m%d_%H%M%S}.pdf"
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()
        pdf.set_font("Helvetica", "", 10)
        for ligne in texte.splitlines():
            safe = ligne.encode("latin-1", "replace").decode("latin-1")
            pdf.multi_cell(0, 6, safe or " ")
        pdf.output(str(cible))
        os.startfile(str(cible), "print")
    except Exception as exc:
        return False, f"Impossible de préparer ou imprimer le document : {exc}"
    return True, "Fiche envoyée à l'imprimante par défaut."