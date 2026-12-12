[app]

# Métadonnées de l’application Android
title = Yeshoua Rapha
package.name = yeshouarapha
package.domain = org.yeshouarapha
source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas,json,db,txt,mp3,wav,ogg,m4a,flac
source.exclude_dirs = .git,.venv,__pycache__,tests,bin
version = 1.0.0
icon.filename = logo.png

# Kivy est l’interface Android; le moteur métier SQLite/JSON reste en Python.
requirements = python3,kivy==2.3.1

# Stockage privé : les données et archives ne nécessitent aucune permission média.
android.private_storage = True
android.api = 35
android.minapi = 23
android.ndk_api = 23
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = False
android.accept_sdk_license = True
android.debug_artifact = apk
android.release_artifact = apk
android.orientation = portrait
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
