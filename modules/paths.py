"""Résolution des ressources et stockage local portable de l’application."""

import os
from pathlib import Path
import shutil
import sys


APP_FOLDER_NAME = "YeshouaRapha"
AUDIO_EXTENSIONS = {".aac", ".flac", ".m4a", ".mp3", ".ogg", ".wav", ".wma"}
PROJECT_ROOT = Path(__file__).resolve().parent.parent


def resource_root():
    """Retourner le dossier des ressources source ou embarquées par PyInstaller."""
    android_argument = os.environ.get("ANDROID_ARGUMENT")
    if android_argument:
        android_root = Path(android_argument)
        if android_root.is_dir():
            return android_root
    frozen_root = getattr(sys, "_MEIPASS", None)
    if frozen_root:
        base = Path(frozen_root)
        bundled_resources = base / "resources"
        return bundled_resources if bundled_resources.is_dir() else base
    return PROJECT_ROOT


def resource_path(*parts):
    """Construire un chemin vers une ressource fournie avec l’application."""
    return resource_root().joinpath(*parts)


def application_data_root():
    """Choisir un dossier de données utilisateur adapté au système courant."""
    if os.environ.get("ANDROID_PRIVATE"):
        # python-for-android fournit déjà le répertoire privé persistant de l’application.
        base = Path(os.environ["ANDROID_PRIVATE"])
    elif os.name == "nt":
        base = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
    else:
        base = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    return base / APP_FOLDER_NAME


APP_DATA_DIR = application_data_root()
DATA_DIR = APP_DATA_DIR / "data"
AUDIO_DIR = APP_DATA_DIR / "audio"
ORDONNANCES_DIR = APP_DATA_DIR / "ordonnances"
SAUVEGARDES_DIR = APP_DATA_DIR / "sauvegardes"


def _legacy_roots():
    """Emplacements des anciennes installations dont les données sont à migrer."""
    roots = []
    if getattr(sys, "frozen", False):
        executable_dir = Path(sys.executable).resolve().parent
        bundle_dir = Path(getattr(sys, "_MEIPASS", executable_dir)).resolve()
        roots.extend((
            bundle_dir,
            executable_dir / "_internal",
            executable_dir,
        ))
    else:
        roots.append(PROJECT_ROOT)
    roots.append(resource_root())
    result = []
    for root in roots:
        resolved = root.resolve()
        if resolved not in result:
            result.append(resolved)
    return result


def _copy_missing_tree(source, destination, *, audio_only=False):
    if not source.is_dir():
        return
    destination.mkdir(parents=True, exist_ok=True)
    for item in source.rglob("*"):
        if not item.is_file():
            continue
        if audio_only and item.suffix.casefold() not in AUDIO_EXTENSIONS:
            continue
        relative = item.relative_to(source)
        target = destination / relative
        if target.exists():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, target)


def prepare_user_data():
    """Créer le stockage utilisateur et migrer les fichiers existants sans écraser."""
    for directory in (APP_DATA_DIR, DATA_DIR, AUDIO_DIR, ORDONNANCES_DIR, SAUVEGARDES_DIR):
        directory.mkdir(parents=True, exist_ok=True)

    legacy_roots = _legacy_roots()
    data_sources = [root / "data" for root in legacy_roots]
    audio_sources = [root / "audio" for root in legacy_roots]
    documents_sources = [root / "ordonnances" for root in legacy_roots]
    backups_sources = [root / "sauvegardes" for root in legacy_roots]

    # Prefer the old writable bundle, then use packaged/source files as first-run defaults.
    for source in data_sources:
        _copy_missing_tree(source, DATA_DIR)
    for source in audio_sources:
        _copy_missing_tree(source, AUDIO_DIR, audio_only=True)
    for source in documents_sources:
        _copy_missing_tree(source, ORDONNANCES_DIR)
    for source in backups_sources:
        _copy_missing_tree(source, SAUVEGARDES_DIR)

    return APP_DATA_DIR
