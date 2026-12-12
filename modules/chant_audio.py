"""Contrôles audio Windows via MCI, sans dépendance Python externe."""

import ctypes
from ctypes import wintypes
import os
from pathlib import Path
import tempfile
from urllib.parse import urlparse
from urllib.request import urlopen
import uuid

from modules.database import AUDIO_DIR
from modules.paths import PROJECT_ROOT, prepare_user_data, resource_path


_MCI = None
_ALIAS = None
_TEMP_AUDIO = None


def _mci_send(commande):
    global _MCI
    if os.name != "nt":
        raise RuntimeError("La lecture audio intégrée est disponible sous Windows.")
    if _MCI is None:
        _MCI = ctypes.WinDLL("winmm")
        _MCI.mciSendStringW.argtypes = [
            wintypes.LPCWSTR, wintypes.LPWSTR, wintypes.UINT, wintypes.HWND
        ]
        _MCI.mciSendStringW.restype = wintypes.UINT
        _MCI.mciGetErrorStringW.argtypes = [wintypes.UINT, wintypes.LPWSTR, wintypes.UINT]
        _MCI.mciGetErrorStringW.restype = wintypes.BOOL
    retour = ctypes.create_unicode_buffer(512)
    code = _MCI.mciSendStringW(commande, retour, len(retour), None)
    if code:
        erreur = ctypes.create_unicode_buffer(512)
        _MCI.mciGetErrorStringW(code, erreur, len(erreur))
        raise RuntimeError(erreur.value or f"Erreur MCI {code}.")
    return retour.value


def _obtenir_fichier(source):
    global _TEMP_AUDIO
    source = (source or "").strip()
    if not source:
        raise ValueError("Aucun fichier ou lien audio n’est renseigné pour ce chant.")
    parse = urlparse(source)
    if parse.scheme in ("http", "https"):
        extension = Path(parse.path).suffix or ".mp3"
        temporaire = tempfile.NamedTemporaryFile(delete=False, suffix=extension)
        try:
            with urlopen(source, timeout=20) as flux, temporaire:
                while bloc := flux.read(1024 * 128):
                    temporaire.write(bloc)
        except Exception:
            temporaire.close()
            Path(temporaire.name).unlink(missing_ok=True)
            raise
        _TEMP_AUDIO = temporaire.name
        return _TEMP_AUDIO
    if parse.scheme == "file":
        from urllib.request import url2pathname
        chemin = Path(url2pathname(parse.path))
    else:
        chemin = Path(source).expanduser()
        if not chemin.is_absolute():
            prepare_user_data()
            relatif = Path(*chemin.parts[1:]) if chemin.parts and chemin.parts[0].casefold() == "audio" else chemin
            candidats = (
                Path(AUDIO_DIR) / relatif,
                resource_path("audio", relatif),
                resource_path(*chemin.parts),
                PROJECT_ROOT / chemin,
            )
            chemin = next((candidat for candidat in candidats if candidat.is_file()), chemin)
    if not chemin.is_file():
        raise FileNotFoundError(f"Fichier audio introuvable : {chemin}")
    return str(chemin.resolve())


def lire_audio(source):
    global _ALIAS
    arreter_audio()
    chemin = _obtenir_fichier(source)
    alias = "yr" + uuid.uuid4().hex[:12]
    extension = Path(urlparse(chemin).path).suffix.casefold()
    types = ("waveaudio", "mpegvideo") if extension == ".wav" else ("mpegvideo", "waveaudio")
    derniere_erreur = None
    for type_audio in types:
        try:
            _mci_send(f'open "{chemin}" type {type_audio} alias {alias}')
            _ALIAS = alias
            _mci_send(f"play {alias}")
            return
        except RuntimeError as exc:
            derniere_erreur = exc
            try:
                _mci_send(f"close {alias}")
            except RuntimeError:
                pass
    arreter_audio()
    raise RuntimeError(f"Format audio non pris en charge : {derniere_erreur}")


def arreter_audio():
    global _ALIAS, _TEMP_AUDIO
    if _ALIAS:
        try:
            _mci_send(f"stop {_ALIAS}")
            _mci_send(f"close {_ALIAS}")
        except RuntimeError:
            pass
        _ALIAS = None
    if _TEMP_AUDIO:
        Path(_TEMP_AUDIO).unlink(missing_ok=True)
        _TEMP_AUDIO = None


def audio_en_cours():
    if not _ALIAS:
        return False
    try:
        return _mci_send(f"status {_ALIAS} mode").casefold() == "playing"
    except RuntimeError:
        return False
