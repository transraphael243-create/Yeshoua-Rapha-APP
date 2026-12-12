"""Check that the frozen GUI executable stays running after launch."""

from pathlib import Path
import subprocess
import time


ROOT = Path(__file__).resolve().parent
EXE = ROOT / "dist" / "YeshouaRapha" / "YeshouaRapha.exe"
RESOURCE_DATA = ROOT / "dist" / "YeshouaRapha" / "_internal" / "resources" / "data"


def main():
    if not EXE.is_file():
        raise FileNotFoundError(f"Exécutable absent : {EXE}")
    for nom in ("yeshoua_rapha.db", "chants.json"):
        ressource = RESOURCE_DATA / nom
        if not ressource.is_file():
            raise FileNotFoundError(f"Ressource initiale absente du bundle : {ressource}")

    process = subprocess.Popen([str(EXE)], cwd=EXE.parent)
    try:
        time.sleep(4)
        result = process.poll()
        if result is not None:
            raise RuntimeError(f"L’application empaquetée s’est arrêtée au démarrage (code {result}).")
        print("Exécutable Windows lancé correctement (test de démarrage réussi).")
    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        print("Processus de test fermé.")


if __name__ == "__main__":
    main()
