# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path
from PyInstaller.utils.hooks import collect_all

ROOT = Path(SPECPATH).resolve()
ICON = ROOT / "build" / "branding" / "yeshoua_rapha.ico"
datas = [
    (str(ROOT / "data" / "yeshoua_rapha.db"), "resources/data"),
    (str(ROOT / "data" / "chants.json"), "resources/data"),
]
for audio_file in (ROOT / "audio").rglob("*"):
    if audio_file.is_file() and audio_file.suffix.casefold() in {
        ".aac", ".flac", ".m4a", ".mp3", ".ogg", ".wav", ".wma"
    }:
        target = Path("resources") / "audio" / audio_file.relative_to(ROOT / "audio").parent
        datas.append((str(audio_file), target.as_posix()))
logo = ROOT / "logo.png"
if logo.is_file():
    datas.append((str(logo), "resources"))

binaries = []
hiddenimports = ["pyttsx3.drivers.sapi5", "comtypes", "comtypes.client"]
for package in ("customtkinter", "pyttsx3"):
    collected = collect_all(package)
    datas += collected[0]
    binaries += collected[1]
    hiddenimports += collected[2]

a = Analysis(
    [str(ROOT / "app.py")],
    pathex=[str(ROOT)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, [], exclude_binaries=True, name="YeshouaRapha",
    debug=False, bootloader_ignore_signals=False, strip=False, upx=True,
    console=False, disable_windowed_traceback=False, argv_emulation=False,
    target_arch=None, codesign_identity=None, entitlements_file=None,
    icon=str(ICON) if ICON.is_file() else None,
)
coll = COLLECT(
    exe, a.binaries, a.datas, strip=False, upx=True, upx_exclude=[],
    name="YeshouaRapha",
)
