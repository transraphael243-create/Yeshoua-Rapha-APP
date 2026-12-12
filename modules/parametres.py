"""Préférences d’affichage conservées localement, sans toucher aux données métier."""

import json
import os
import tempfile
from pathlib import Path

from modules.database import DATA_DIR
from modules.paths import prepare_user_data


FICHIER_PARAMETRES = Path(DATA_DIR) / "parametres.json"
VALEURS_PAR_DEFAUT = {"theme": "Light", "echelle": 1.1}
THEMES_AUTORISES = {"Light", "Dark", "System"}
ECHELLES_AUTORISEES = {0.9, 1.0, 1.1, 1.2}


def charger_parametres():
    """Charger les préférences locales, ou fournir des valeurs sûres par défaut."""
    prepare_user_data()
    try:
        donnees = json.loads(FICHIER_PARAMETRES.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        donnees = {}
    if not isinstance(donnees, dict):
        donnees = {}
    theme = donnees.get("theme")
    echelle = donnees.get("echelle")
    return {
        "theme": theme if theme in THEMES_AUTORISES else VALEURS_PAR_DEFAUT["theme"],
        "echelle": echelle if echelle in ECHELLES_AUTORISEES else VALEURS_PAR_DEFAUT["echelle"],
    }


def enregistrer_parametres(theme=None, echelle=None):
    """Enregistrer de façon atomique les préférences d’affichage autorisées."""
    parametres = charger_parametres()
    if theme in THEMES_AUTORISES:
        parametres["theme"] = theme
    if echelle in ECHELLES_AUTORISEES:
        parametres["echelle"] = echelle
    FICHIER_PARAMETRES.parent.mkdir(parents=True, exist_ok=True)
    temporaire = None
    try:
        with tempfile.NamedTemporaryFile(
            "w", encoding="utf-8", dir=FICHIER_PARAMETRES.parent,
            delete=False, suffix=".tmp",
        ) as fichier:
            temporaire = fichier.name
            json.dump(parametres, fichier, ensure_ascii=False, indent=2)
            fichier.write("\n")
        os.replace(temporaire, FICHIER_PARAMETRES)
    except OSError:
        if temporaire and os.path.exists(temporaire):
            os.unlink(temporaire)
        raise
    return parametres
