import os
import threading
import pyttsx3
from modules.database import AUDIO_DIR
from modules.paths import resource_path

_engine_lock = threading.Lock()
_engine = None

VERSETS_REFERENCE = [
    {
        "theme": "Guérison",
        "reference": "Exode 15:26",
        "texte": "Car je suis l'Éternel, qui te guérit.",
    },
    {
        "theme": "Guérison",
        "reference": "Ésaïe 53:5",
        "texte": "Et c'est par ses meurtrissures que nous sommes guéris.",
    },
    {
        "theme": "Foi",
        "reference": "Marc 11:24",
        "texte": "Tout ce que vous demanderez en priant, croyez que vous l'avez reçu, et vous le verrez s'accomplir.",
    },
    {
        "theme": "Paix intérieure",
        "reference": "Jean 14:27",
        "texte": "Je vous laisse la paix, je vous donne ma paix ; je ne vous la donne pas comme le monde la donne.",
    },
]


def _get_engine():
    global _engine
    if _engine is None:
        _engine = pyttsx3.init()
        _engine.setProperty("rate", 160)
        for voice in _engine.getProperty("voices"):
            if "french" in voice.name.lower() or "fr" in voice.id.lower():
                _engine.setProperty("voice", voice.id)
                break
    return _engine


def lire_texte_narrateur(texte):
    if not texte or not texte.strip():
        return

    def _parler():
        with _engine_lock:
            engine = _get_engine()
            engine.say(texte.strip())
            engine.runAndWait()

    threading.Thread(target=_parler, daemon=True).start()


def arreter_narrateur():
    with _engine_lock:
        if _engine is not None:
            try:
                _engine.stop()
            except Exception:
                pass


def obtenir_chemin_audio(nom_fichier):
    if not nom_fichier:
        return None
    candidats = (
        os.path.join(AUDIO_DIR, nom_fichier),
        str(resource_path("audio", nom_fichier)),
    )
    for chemin in candidats:
        if os.path.isfile(chemin):
            return chemin
    return None


def construire_bloc_spirituel(maladie_dict):
    verset_ref = (maladie_dict.get("verset_reference") or "").strip()
    verset_texte = (maladie_dict.get("verset_texte") or "").strip()
    priere = (maladie_dict.get("priere_texte") or "").strip()
    audio_nom = (maladie_dict.get("audio_fichier") or "").strip()
    chemin_audio = obtenir_chemin_audio(audio_nom)
    texte_complet = f"{verset_ref}. {verset_texte}. Prière : {priere}".strip(" .")

    return {
        "verset_formate": f"{verset_ref} — « {verset_texte} »".strip(" —"),
        "priere": priere,
        "texte_narrateur": texte_complet,
        "audio_nom": audio_nom,
        "chemin_audio": chemin_audio,
        "audio_disponible": bool(chemin_audio),
    }


def lister_versets_par_theme(theme=None):
    if not theme:
        return VERSETS_REFERENCE
    return [v for v in VERSETS_REFERENCE if v["theme"].lower() == theme.lower()]