"""Préparer les sources et lancer un build APK Buildozer sous Linux/WSL."""

from pathlib import Path
from contextlib import closing
import shutil
import sqlite3
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
STAGING = ROOT / "build" / "android_project"
ANDROID_SOURCE = ROOT / "android_port"
APK_EXPORT_DIR = ROOT / "installer"
AUDIO_EXTENSIONS = {".aac", ".flac", ".m4a", ".mp3", ".ogg", ".wav", ".wma"}


def _prepare_release_database(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(source)) as source_db, closing(
        sqlite3.connect(destination)
    ) as release_db:
        source_db.backup(release_db)
        tables = {
            row[0] for row in release_db.execute(
                "SELECT name FROM sqlite_master WHERE type='table';"
            )
        }
        for table in ("ordonnances", "consultations", "patients"):
            if table in tables:
                release_db.execute(f"DELETE FROM {table};")
        release_db.commit()
        release_db.execute("VACUUM;")


def _copy_backend() -> None:
    if STAGING.exists():
        shutil.rmtree(STAGING)
    STAGING.mkdir(parents=True)
    for name in ("main.py", "buildozer.spec"):
        shutil.copy2(ANDROID_SOURCE / name, STAGING / name)

    modules_destination = STAGING / "modules"
    modules_destination.mkdir()
    for source_file in (ROOT / "modules").rglob("*.py"):
        if "__pycache__" in source_file.parts:
            continue
        target = modules_destination / source_file.relative_to(ROOT / "modules")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_file, target)

    data_destination = STAGING / "data"
    data_destination.mkdir()
    _prepare_release_database(
        ROOT / "data" / "yeshoua_rapha.db",
        data_destination / "yeshoua_rapha.db",
    )
    shutil.copy2(ROOT / "data" / "chants.json", data_destination / "chants.json")

    audio_source = ROOT / "audio"
    audio_destination = STAGING / "audio"
    audio_destination.mkdir()
    for source_file in audio_source.rglob("*"):
        if source_file.is_file() and source_file.suffix.casefold() in AUDIO_EXTENSIONS:
            target = audio_destination / source_file.relative_to(audio_source)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, target)
    logo = ROOT / "logo.png"
    if logo.is_file():
        shutil.copy2(logo, STAGING / "logo.png")


def main() -> int:
    if not sys.platform.startswith("linux"):
        print(
            "Build Android indisponible sur Windows natif. Lance ce script dans Ubuntu sous WSL, "
            "depuis une copie du projet placée dans le système de fichiers Linux (ex. ~/Yeshoua-Rapha)."
        )
        return 2
    if str(ROOT).startswith("/mnt/"):
        print(
            "Déplace/copie le projet de /mnt/<lecteur> vers le système Linux WSL, "
            "par exemple ~/Yeshoua-Rapha, puis relance le script."
        )
        return 2
    if not shutil.which("buildozer"):
        print("Buildozer introuvable. Installe les paquets système et Buildozer selon README.md.")
        return 2
    if not (ROOT / "data" / "yeshoua_rapha.db").is_file() or not (ROOT / "data" / "chants.json").is_file():
        print("Données initiales manquantes : data/yeshoua_rapha.db et data/chants.json sont requis.")
        return 2

    _copy_backend()
    subprocess.run(["buildozer", "android", "debug"], cwd=STAGING, check=True)
    apks = sorted((STAGING / "bin").glob("*.apk"), key=lambda path: path.stat().st_mtime, reverse=True)
    if not apks:
        raise FileNotFoundError("Buildozer a terminé sans produire de fichier APK dans bin/.")
    APK_EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    destination = APK_EXPORT_DIR / "YeshouaRapha-android-debug.apk"
    shutil.copy2(apks[0], destination)
    print(f"APK compilé : {destination}")
    print("Installe-le sur un appareil ARM64 ou ARMv7 via USB/ADB ou le gestionnaire de fichiers Android.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError as exc:
        raise SystemExit(exc.returncode)
