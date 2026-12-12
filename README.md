# Yeshoua Rapha — installation et génération

## Cible actuellement prise en charge

La version livrable avec l’interface actuelle est **Windows x64**. L’application utilise CustomTkinter/Tkinter. Toutes les données modifiables sont stockées dans `%LOCALAPPDATA%\YeshouaRapha` (base de La Bible, chants, paramètres, audio importé, ordonnances et sauvegardes), séparément du programme installé. Ce dossier et ses sous-dossiers sont créés au premier lancement. Les anciennes données présentes dans les répertoires `data`, `audio`, `ordonnances` et `sauvegardes` de l’application sont copiées vers le nouvel emplacement sans écraser les fichiers déjà présents.

La base et `chants.json` embarqués servent de données initiales lors d’une première installation. Le build retire les lignes de patients, consultations et ordonnances de la copie distribuée de la base; les données utilisateur ne sont jamais ajoutées au bundle. Les fichiers audio portant une extension audio prise en charge sont intégrés au bundle depuis `audio/`. **Le dossier source `audio/` ne contient actuellement pas d’enregistrement audio**, donc aucun fichier de prière ne peut être inclus tant que les enregistrements ne sont pas fournis.

## Générer l’application et l’installeur Windows

À exécuter dans PowerShell, depuis le dossier du projet, sur Windows x64 avec Python 3.12 et Inno Setup 6 :

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-build.txt
python build_windows.py
python verify_bundle.py
```

Si Inno Setup 6 n’est pas installé, l’installer une fois :

```powershell
winget install --id JRSoftware.InnoSetup --exact --accept-source-agreements --accept-package-agreements
```

Puis générer l’installeur :

```powershell
python build_installer.py
```

Résultats :

- Application portable PyInstaller : `dist\YeshouaRapha\YeshouaRapha.exe` (garder le dossier complet `dist\YeshouaRapha`).
- Installeur Windows : `installer\Setup.exe`.

L’installeur est une installation utilisateur, sans privilèges administrateur. Les données restent sous `%LOCALAPPDATA%\YeshouaRapha` lors des mises à jour ou de la désinstallation.

## Android / APK

Une interface Android distincte est préparée dans `android_port/` avec Kivy. Elle contient les pages **Anatomie & Soins**, **Patients & Ordonnances**, **Fiche médicale**, **La Bible**, **Chants**, **À propos** et **Paramètres & Données**, et réutilise les fonctions métier SQLite/JSON partagées. La base et le recueil de chants inclus sont copiés lors du premier lancement vers le stockage privé de l’application; le build supprime les dossiers patients personnels de la base initiale. Le répertoire `audio/` est conservé comme emplacement réservé et les futurs fichiers audio compatibles seront inclus par le script de build. La lecture audio Android et l’import de fichiers audio depuis le téléphone restent à raccorder.

**L’APK n’a pas encore été compilé ni testé sur un téléphone.** La vérification de ce poste Windows n’a pas trouvé de distribution WSL utilisable; le script de build s’arrête explicitement sous Windows natif. Buildozer et python-for-android exigent Linux/WSL; ils ne compilent pas l’interface Tkinter Windows. La configuration ne demande aucune permission générale de stockage ou d’enregistrement audio : les données et archives restent dans l’espace privé de l’application et Android Backup est désactivé pour ne pas envoyer la base patients dans une sauvegarde système. Si un accès direct à la bibliothèque audio publique est ajouté plus tard, il faudra utiliser le sélecteur Android (SAF) ou demander la permission média appropriée selon la version Android.

### Préparer Ubuntu sous WSL depuis Windows

Dans PowerShell, vérifier les distributions déjà installées :

```powershell
wsl --list --verbose
```

S’il n’y a pas Ubuntu 22.04, ouvrir PowerShell en administrateur si Windows le demande, puis lancer :

```powershell
wsl --install -d Ubuntu-22.04
```

Redémarrer Windows si demandé. Ensuite, depuis PowerShell :

```powershell
wsl --set-default-version 2
wsl -d Ubuntu-22.04
```

Au premier lancement, créer le compte Linux demandé, puis copier les seuls fichiers nécessaires du disque Windows vers le système de fichiers Linux. Depuis le terminal Ubuntu :

```bash
mkdir -p "$HOME/Yeshoua-Rapha"
cp -a "/mnt/d/Yeshoua-Rapha APP/android_port" "$HOME/Yeshoua-Rapha/"
cp -a "/mnt/d/Yeshoua-Rapha APP/modules" "$HOME/Yeshoua-Rapha/"
cp -a "/mnt/d/Yeshoua-Rapha APP/data" "$HOME/Yeshoua-Rapha/"
cp -a "/mnt/d/Yeshoua-Rapha APP/audio" "$HOME/Yeshoua-Rapha/"
cp -a "/mnt/d/Yeshoua-Rapha APP/build_android.py" "/mnt/d/Yeshoua-Rapha APP/logo.png" "$HOME/Yeshoua-Rapha/"
cd "$HOME/Yeshoua-Rapha"
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip python3-venv python3-dev build-essential autoconf libtool pkg-config zlib1g-dev libncurses-dev libsqlite3-dev libbz2-dev liblzma-dev cmake libffi-dev libssl-dev libltdl-dev
python3 -m venv .venv-android
source .venv-android/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r android_port/requirements-build.txt
```

Compiler l’APK debug installable :

```bash
python build_android.py
```

Le script prépare un staging isolé, inclut les sources métier, la base initiale nettoyée, `chants.json` et les éventuels fichiers audio, puis appelle Buildozer. L’APK sera copié vers `installer/YeshouaRapha-android-debug.apk` dans la copie Linux du projet; Buildozer conserve aussi le résultat original dans `build/android_project/bin/`. Pour l’installer par USB avec Android Platform Tools (`adb` déjà configuré), depuis Ubuntu :

```bash
adb install -r installer/YeshouaRapha-android-debug.apk
```

Pour récupérer l’APK dans le dossier du projet Windows (toujours depuis Ubuntu/WSL) :

```bash
cp -f "$HOME/Yeshoua-Rapha/installer/YeshouaRapha-android-debug.apk" "/mnt/d/Yeshoua-Rapha APP/installer/YeshouaRapha-android-debug.apk"
```

Le premier build télécharge le SDK/NDK Android et peut prendre plusieurs minutes; une connexion Internet, de l’espace disque et l’acceptation des licences Android sont nécessaires. Si la copie Windows échoue, vérifier que le lecteur D: est monté sous `/mnt/d`; sinon ouvrir le dossier avec `explorer.exe "$HOME/Yeshoua-Rapha/installer"` et copier l’APK manuellement.

### État fonctionnel Android

Les écrans mobiles utilisent les fonctions existantes pour consulter/rechercher les données anatomiques, créer des patients et consultations, enregistrer des ordonnances, parcourir/modifier les fiches bibliques et gérer les chants. Les exports/restaurations sont prévus dans le stockage privé local de l’application. L’interface Android est une première version : les dialogues de sélection/partage de fichiers, l’impression, la synthèse vocale Windows et la lecture audio MCI ne sont pas repris; le lecteur audio Android doit être branché quand les fichiers seront fournis. Le build cible Android API 35, minimum API 23, architectures ARM64 et ARMv7.

## APK Android — méthode recommandée (sans Buildozer)

La compilation locale lourde a été remplacée par une méthode de packaging plus simple : une interface web mobile dans `mobile/`, emballée avec Capacitor, puis compilée automatiquement sur GitHub Actions.

### Solution la plus directe

1. Créez un dépôt GitHub et poussez le dossier `mobile/` ainsi que les fichiers `data/anatomie.json`, `data/chants.json` et `logo.png`.
2. Dans GitHub, ouvrez **Actions → Build Yeshoua Rapha APK** puis **Run workflow**.
3. Téléchargez l’artefact `YeshouaRapha-android-debug` et installez son fichier `.apk` sur Android.

Le workflow `.github/workflows/build-android.yml` utilise Ubuntu, Node.js, Java 17, Capacitor et Gradle. Il ne dépend donc ni de WSL Buildozer ni de python-for-android.

### Prévisualisation locale

Le contenu de `mobile/` peut être ouvert avec n’importe quel serveur HTTP. Cette validation ne produit pas encore l’APK :

```powershell
cd mobile
py -m http.server 8080
```

Puis ouvrir `http://localhost:8080` dans un navigateur.

### Packaging local optionnel

Si Android Studio est installé, Node.js suffit pour préparer le projet Gradle :

```powershell
cd mobile
npm install
npx cap add android
npx cap sync android
npx cap open android
```

Dans Android Studio, utilisez **Build → Build APK(s)**. Pour éviter toute infrastructure lourde sur le poste utilisateur, le workflow GitHub Actions reste la méthode privilégiée.
