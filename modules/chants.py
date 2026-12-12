"""Lecture et enregistrement local des chants de l’application."""

import json
import os
import tempfile

from modules.database import DATA_DIR
from modules.paths import prepare_user_data


FICHIER_CHANTS = os.path.join(DATA_DIR, "chants.json")


def lister_chants(recherche=""):
    prepare_user_data()
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.isfile(FICHIER_CHANTS):
        _ecrire_chants([])
    try:
        with open(FICHIER_CHANTS, "r", encoding="utf-8") as fichier:
            chants = json.load(fichier)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Impossible de lire le fichier des chants : {exc}") from exc
    if not isinstance(chants, list):
        raise ValueError("Le fichier des chants doit contenir une liste JSON.")
    terme = (recherche or "").strip().casefold()
    resultats = []
    for index, chant in enumerate(chants):
        if not isinstance(chant, dict) or not isinstance(chant.get("titre"), str):
            continue
        chant_normalise = {
            "id": index,
            "numero": str(chant.get("numero", "") or "").strip(),
            "titre": chant["titre"].strip(),
            "lien": str(chant.get("lien", "") or "").strip(),
            "audio": str(chant.get("audio", "") or "").strip(),
            "paroles": str(chant.get("paroles", "") or ""),
        }
        texte_recherche = f"{chant_normalise['numero']} {chant_normalise['titre']}".casefold()
        if not terme or terme in texte_recherche:
            resultats.append(chant_normalise)
    return sorted(
        resultats,
        key=lambda chant: (not bool(chant["numero"]), chant["numero"].casefold(), chant["titre"].casefold()),
    )


def enregistrer_chant(numero, titre, lien, audio, paroles, chant_id=None):
    numero = str(numero or "").strip()
    titre = (titre or "").strip()
    lien = (lien or "").strip()
    audio = (audio or "").strip()
    paroles = (paroles or "").strip()
    if not titre:
        return False, "Le titre du chant est obligatoire."
    if not paroles:
        return False, "Les paroles du chant sont obligatoires."
    chants = _lire_chants_bruts()
    for index, chant in enumerate(chants):
        if index == chant_id:
            continue
        titre_existant = str(chant.get("titre", "")).casefold()
        numero_existant = str(chant.get("numero", "")).strip().casefold()
        if titre_existant == titre.casefold():
            return False, "Un chant portant déjà ce titre existe."
        if numero and numero_existant and numero_existant == numero.casefold():
            return False, "Ce numéro de chant est déjà utilisé."
    nouveau = {
        "numero": numero,
        "titre": titre,
        "lien": lien,
        "audio": audio,
        "paroles": paroles,
    }
    if chant_id is None:
        chants.append(nouveau)
        resultat = len(chants) - 1
    elif 0 <= chant_id < len(chants):
        chants[chant_id] = nouveau
        resultat = chant_id
    else:
        return False, "Chant introuvable."
    _ecrire_chants(chants)
    return resultat, "Chant enregistré dans data/chants.json."


def ajouter_chant(titre, paroles):
    """Compatibilité avec l’ancienne interface d’ajout à deux champs."""
    return enregistrer_chant("", titre, "", "", paroles)


def _lire_chants_bruts():
    prepare_user_data()
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.isfile(FICHIER_CHANTS):
        _ecrire_chants([])
    try:
        with open(FICHIER_CHANTS, "r", encoding="utf-8") as fichier:
            chants = json.load(fichier)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Impossible de lire le fichier des chants : {exc}") from exc
    if not isinstance(chants, list):
        raise ValueError("Le fichier des chants doit contenir une liste JSON.")
    return [chant for chant in chants if isinstance(chant, dict)]


def _ecrire_chants(chants):
    os.makedirs(DATA_DIR, exist_ok=True)
    dossier = os.path.dirname(FICHIER_CHANTS)
    temporaire = None
    try:
        with tempfile.NamedTemporaryFile(
            "w", encoding="utf-8", dir=dossier, delete=False, suffix=".tmp"
        ) as fichier:
            temporaire = fichier.name
            json.dump(chants, fichier, ensure_ascii=False, indent=2)
            fichier.write("\n")
        os.replace(temporaire, FICHIER_CHANTS)
    except OSError:
        if temporaire and os.path.exists(temporaire):
            os.unlink(temporaire)
        raise
