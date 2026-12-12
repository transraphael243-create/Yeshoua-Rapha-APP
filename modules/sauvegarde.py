"""Sauvegarde, export et restauration des données locales de l’application."""

from datetime import datetime
from contextlib import closing
import json
import os
from pathlib import Path
import shutil
import sqlite3
import tempfile
import zipfile

from modules.database import DATA_DIR, DB_PATH, ORDONNANCES_DIR


BASE_DIR = Path(DB_PATH).resolve().parent.parent
DOSSIER_SAUVEGARDES = BASE_DIR / "sauvegardes"
FICHIER_CHANTS = Path(DATA_DIR) / "chants.json"


def sauvegarder_base(destination):
    """Créer une copie cohérente de la base SQLite à l'emplacement demandé."""
    cible = Path(destination)
    cible.parent.mkdir(parents=True, exist_ok=True)
    source = sqlite3.connect(DB_PATH)
    copie = sqlite3.connect(str(cible))
    try:
        source.backup(copie)
    finally:
        copie.close()
        source.close()
    return cible


def sauvegarde_locale_automatique():
    """Conserver une copie locale actualisée après chaque sauvegarde réussie."""
    DOSSIER_SAUVEGARDES.mkdir(parents=True, exist_ok=True)
    cible = DOSSIER_SAUVEGARDES / f"yeshoua_rapha_{datetime.now():%Y-%m-%d}.db"
    temporaire = cible.with_suffix(".tmp")
    sauvegarder_base(temporaire)
    temporaire.replace(cible)
    return cible


def exporter_donnees(destination):
    """Exporter la base, le recueil de chants et les documents en archive ZIP."""
    archive_path = Path(destination)
    if archive_path.suffix.lower() != ".zip":
        archive_path = archive_path.with_suffix(".zip")
    archive_path.parent.mkdir(parents=True, exist_ok=True)
    temp_db = archive_path.with_name(f"{archive_path.stem}_export.db")
    try:
        sauvegarder_base(temp_db)
        with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.write(temp_db, arcname="yeshoua_rapha.db")
            if FICHIER_CHANTS.is_file():
                archive.write(FICHIER_CHANTS, arcname="data/chants.json")
            dossier_ordonnances = Path(ORDONNANCES_DIR)
            if dossier_ordonnances.is_dir():
                for document in dossier_ordonnances.rglob("*"):
                    if document.is_file():
                        archive.write(
                            document,
                            arcname=str(Path("ordonnances") / document.relative_to(dossier_ordonnances)),
                        )
    finally:
        if temp_db.exists():
            temp_db.unlink()
    return archive_path


def obtenir_statut_donnees():
    """Fournir un aperçu des fichiers locaux et des principaux volumes de données."""
    statut = {
        "chemin": str(BASE_DIR),
        "base": str(Path(DB_PATH)),
        "chants": str(FICHIER_CHANTS),
        "base_ok": False,
        "integrite": "Indisponible",
        "counts": {},
        "chants_ok": False,
        "erreur": "",
    }
    try:
        with closing(sqlite3.connect(DB_PATH)) as connexion:
            integrite = connexion.execute("PRAGMA integrity_check;").fetchone()[0]
            statut["integrite"] = str(integrite)
            tables = {
                "patients": "Patients",
                "ordonnances": "Ordonnances",
                "fiches_bibliques": "Fiches bibliques",
                "maladies_traitements": "Affections",
            }
            for table, libelle in tables.items():
                existe = connexion.execute(
                    "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?;",
                    (table,),
                ).fetchone()
                statut["counts"][libelle] = (
                    connexion.execute(f"SELECT COUNT(*) FROM {table};").fetchone()[0]
                    if existe else 0
                )
            statut["base_ok"] = integrite == "ok"
    except (OSError, sqlite3.Error) as exc:
        statut["erreur"] = f"Base de données : {exc}"

    try:
        if FICHIER_CHANTS.is_file():
            with FICHIER_CHANTS.open("r", encoding="utf-8") as fichier:
                chants = json.load(fichier)
            if not isinstance(chants, list):
                raise ValueError("le contenu JSON doit être une liste")
            statut["counts"]["Chants"] = sum(
                isinstance(chant, dict) and isinstance(chant.get("titre"), str)
                for chant in chants
            )
            statut["chants_ok"] = True
        else:
            statut["counts"]["Chants"] = 0
            statut["erreur"] = "Le fichier chants.json est absent."
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        statut["erreur"] = f"Fichier des chants : {exc}"
    return statut


def restaurer_donnees(source):
    """Restaurer une archive ZIP exportée par l’application après validation."""
    archive_path = Path(source)
    if not zipfile.is_zipfile(archive_path):
        raise ValueError("Sélectionnez une archive ZIP de sauvegarde valide.")

    with tempfile.TemporaryDirectory(prefix="yeshoua_rapha_restore_", dir=BASE_DIR) as temporaire:
        staging = Path(temporaire)
        base_staging = staging / "yeshoua_rapha.db"
        chants_staging = staging / "chants.json"
        documents_staging = staging / "ordonnances"
        documents_presents = False

        with zipfile.ZipFile(archive_path, "r") as archive:
            fichiers = {}
            for membre in archive.infolist():
                nom = membre.filename.replace("\\", "/")
                parties = Path(nom).parts
                if Path(nom).is_absolute() or ".." in parties:
                    raise ValueError("L’archive contient un chemin de fichier non sécurisé.")
                if membre.is_dir():
                    continue
                if nom == "yeshoua_rapha.db":
                    fichiers["base"] = membre
                elif nom == "data/chants.json":
                    fichiers["chants"] = membre
                elif nom.startswith("ordonnances/"):
                    relative = Path(*Path(nom).parts[1:])
                    if not relative.parts or any(part in ("", ".", "..") for part in relative.parts):
                        raise ValueError("L’archive contient un chemin de document non sécurisé.")
                    cible = documents_staging / relative
                    cible.parent.mkdir(parents=True, exist_ok=True)
                    with archive.open(membre) as entree, cible.open("wb") as sortie:
                        shutil.copyfileobj(entree, sortie)
                    documents_presents = True

            if "base" not in fichiers:
                raise ValueError("Cette archive ne contient pas la base de données.")
            with archive.open(fichiers["base"]) as entree, base_staging.open("wb") as sortie:
                shutil.copyfileobj(entree, sortie)
            if "chants" in fichiers:
                with archive.open(fichiers["chants"]) as entree:
                    try:
                        chants = json.loads(entree.read().decode("utf-8"))
                    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                        raise ValueError("Le fichier chants.json de la sauvegarde est invalide.") from exc
                if not isinstance(chants, list) or any(not isinstance(chant, dict) for chant in chants):
                    raise ValueError("Le fichier chants.json doit contenir une liste d’éléments JSON.")
                chants_staging.write_text(
                    json.dumps(chants, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
                )

        try:
            with closing(sqlite3.connect(base_staging)) as connexion:
                integrite = connexion.execute("PRAGMA integrity_check;").fetchone()[0]
                tables = {
                    ligne[0] for ligne in connexion.execute(
                        "SELECT name FROM sqlite_master WHERE type='table';"
                    )
                }
            if integrite != "ok" or not {"patients", "fiches_bibliques"}.issubset(tables):
                raise ValueError("La base de données de la sauvegarde est invalide ou incomplète.")
        except sqlite3.Error as exc:
            raise ValueError(f"Impossible de vérifier la base de la sauvegarde : {exc}") from exc

        base_path = Path(DB_PATH)
        chants_path = FICHIER_CHANTS
        base_backup = staging / "base_avant_restauration.db"
        chants_backup = staging / "chants_avant_restauration.json"
        documents_backup = staging / "ordonnances_avant_restauration"
        base_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(base_path, base_backup)
        chants_existaient = chants_path.is_file()
        if chants_existaient:
            shutil.copy2(chants_path, chants_backup)
        documents_path = Path(ORDONNANCES_DIR)
        documents_existaient = documents_path.is_dir()
        try:
            os.replace(base_staging, base_path)
            if chants_staging.exists():
                os.replace(chants_staging, chants_path)
            if documents_presents:
                if documents_existaient:
                    shutil.move(str(documents_path), str(documents_backup))
                shutil.move(str(documents_staging), str(documents_path))
        except OSError:
            if base_backup.exists():
                os.replace(base_backup, base_path)
            if chants_backup.exists():
                os.replace(chants_backup, chants_path)
            elif not chants_existaient and chants_path.exists():
                chants_path.unlink()
            if documents_backup.exists():
                if documents_path.exists():
                    shutil.rmtree(documents_path)
                shutil.move(str(documents_backup), str(documents_path))
            raise
    return obtenir_statut_donnees()


def copier_sauvegarde(destination):
    """Créer un export autonome de la base SQLite, sans documents joints."""
    cible = Path(destination)
    if cible.suffix.lower() != ".db":
        cible = cible.with_suffix(".db")
    return sauvegarder_base(cible)
