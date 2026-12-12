"""Compile the Inno Setup installer when ISCC is installed."""

import os
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parent


def find_iscc():
    found = shutil.which("ISCC.exe") or shutil.which("iscc")
    if found:
        return Path(found)

    candidates = (
        Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"))
        / "Inno Setup 6" / "ISCC.exe",
        Path(os.environ.get("ProgramFiles", r"C:\Program Files"))
        / "Inno Setup 6" / "ISCC.exe",
        Path(os.environ.get("LOCALAPPDATA", ""))
        / "Programs" / "Inno Setup 6" / "ISCC.exe",
    )
    return next((candidate for candidate in candidates if candidate.is_file()), None)


def main():
    compiler = find_iscc()
    if compiler is None:
        print("Inno Setup (ISCC.exe) est introuvable. Le script .iss est prêt.")
        print("Installe Inno Setup 6, puis relance build_installer.py.")
        return 2

    executable = ROOT / "dist" / "YeshouaRapha" / "YeshouaRapha.exe"
    if not executable.is_file():
        print("Bundle PyInstaller absent. Lance d'abord build_windows.py.")
        return 2
    resources = ROOT / "dist" / "YeshouaRapha" / "_internal" / "resources" / "data"
    if not all((resources / nom).is_file() for nom in ("yeshoua_rapha.db", "chants.json")):
        print("Ressources de démarrage absentes. Relance d'abord build_windows.py.")
        return 2

    subprocess.run([str(compiler), str(ROOT / "installateur.iss")], cwd=ROOT, check=True)
    setup = ROOT / "installer" / "Setup.exe"
    if not setup.is_file():
        raise FileNotFoundError(f"Installateur non généré : {setup}")
    print(f"Installateur créé : {setup}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
