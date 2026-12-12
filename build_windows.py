"""Smoke-test and package the Windows application with PyInstaller."""

from pathlib import Path
import sqlite3
import struct
import subprocess
import sys
import tempfile
import tkinter as tk

import app
from modules.paths import AUDIO_EXTENSIONS


ROOT = Path(__file__).resolve().parent


def create_windows_icon(logo_path, icon_path):
    root = tk.Tk()
    root.withdraw()
    try:
        source = tk.PhotoImage(file=str(logo_path))
        factor = max(1, (max(source.width(), source.height()) + 255) // 256)
        resized = source.subsample(factor, factor)
        png_path = icon_path.with_suffix(".png")
        resized.write(str(png_path), format="png")
        png_data = png_path.read_bytes()
        png_path.unlink()

        width, height = resized.width(), resized.height()
        directory = struct.pack("<HHH", 0, 1, 1)
        entry = struct.pack(
            "<BBBBHHII",
            width if width < 256 else 0,
            height if height < 256 else 0,
            0,
            0,
            1,
            32,
            len(png_data),
            22,
        )
        icon_path.write_bytes(directory + entry + png_data)
    finally:
        root.destroy()


def create_release_database(source_path, target_path):
    """Copier la base initiale sans inclure de dossiers patients personnels."""
    source = sqlite3.connect(source_path)
    target = sqlite3.connect(target_path)
    try:
        source.backup(target)
        tables = {
            row[0] for row in target.execute(
                "SELECT name FROM sqlite_master WHERE type='table';"
            )
        }
        for table in ("ordonnances", "consultations", "patients"):
            if table in tables:
                target.execute(f"DELETE FROM {table};")
        target.commit()
        target.execute("VACUUM;")
    finally:
        target.close()
        source.close()


def main():
    if sys.platform != "win32":
        raise RuntimeError("Le build Windows doit être exécuté sur Windows avec Python Windows.")
    for chemin in (ROOT / "data" / "yeshoua_rapha.db", ROOT / "data" / "chants.json"):
        if not chemin.is_file():
            raise FileNotFoundError(f"Ressource initiale manquante : {chemin.relative_to(ROOT)}")

    window = app.YeshouaRaphaApp()
    window.update_idletasks()
    window.destroy()
    print("Vérification de app.py : OK")

    logo = ROOT / "logo.png"
    if logo.is_file() and logo.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
        icon = ROOT / "build" / "branding" / "yeshoua_rapha.ico"
        icon.parent.mkdir(parents=True, exist_ok=True)
        create_windows_icon(logo, icon)
    elif logo.exists():
        print("logo.png est vide ou invalide : le build continuera sans logo.")

    with tempfile.TemporaryDirectory(prefix="yeshoua_rapha_build_") as temporaire:
        base_initiale = Path(temporaire) / "yeshoua_rapha.db"
        create_release_database(ROOT / "data" / "yeshoua_rapha.db", base_initiale)
        command = [
            sys.executable,
            "-m",
            "PyInstaller",
            "--noconfirm",
            "--clean",
            "--onedir",
            "--windowed",
            "--specpath",
            str(ROOT / "build" / "spec"),
            "--name",
            "YeshouaRapha",
            "--collect-all",
            "customtkinter",
            "--collect-all",
            "pyttsx3",
            "--hidden-import",
            "pyttsx3.drivers.sapi5",
            "--hidden-import",
            "comtypes",
            "--hidden-import",
            "comtypes.client",
            "--add-data",
            f"{base_initiale};resources/data",
            "--add-data",
            f"{ROOT / 'data' / 'chants.json'};resources/data",
        ]
        for fichier_audio in sorted((ROOT / "audio").rglob("*")):
            if fichier_audio.is_file() and fichier_audio.suffix.casefold() in AUDIO_EXTENSIONS:
                relatif = fichier_audio.relative_to(ROOT / "audio")
                command.extend([
                    "--add-data",
                    f"{fichier_audio};resources/audio/{relatif.parent.as_posix()}",
                ])
        if logo.is_file() and logo.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
            command.extend(["--add-data", f"{logo};resources", "--icon", str(icon)])
        command.append("app.py")
        subprocess.run(command, cwd=ROOT, check=True)

    executable = ROOT / "dist" / "YeshouaRapha" / "YeshouaRapha.exe"
    if not executable.is_file():
        raise FileNotFoundError(f"Exécutable non généré : {executable}")
    print(f"Build PyInstaller terminé : {executable}")


if __name__ == "__main__":
    main()
