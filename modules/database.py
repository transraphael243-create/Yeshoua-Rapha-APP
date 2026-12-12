import os
import sqlite3

from modules.paths import (
    APP_DATA_DIR,
    AUDIO_DIR as USER_AUDIO_DIR,
    DATA_DIR as USER_DATA_DIR,
    ORDONNANCES_DIR as USER_ORDONNANCES_DIR,
    prepare_user_data,
)


BASE_DIR = str(APP_DATA_DIR)
DATA_DIR = str(USER_DATA_DIR)
AUDIO_DIR = str(USER_AUDIO_DIR)
ORDONNANCES_DIR = str(USER_ORDONNANCES_DIR)
DB_PATH = os.path.join(DATA_DIR, "yeshoua_rapha.db")


def get_connection():
    prepare_user_data()
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS categories_anatomiques (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            parent_id INTEGER,
            ordre_anatomique INTEGER NOT NULL,
            FOREIGN KEY (parent_id) REFERENCES categories_anatomiques(id)
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS maladies_traitements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            categorie_id INTEGER NOT NULL,
            nom_maladie TEXT NOT NULL,
            symptomes TEXT NOT NULL,
            traitement_ordonne TEXT NOT NULL,
            precautions TEXT NOT NULL,
            verset_reference TEXT NOT NULL,
            verset_texte TEXT NOT NULL,
            priere_texte TEXT NOT NULL,
            audio_fichier TEXT DEFAULT '',
            FOREIGN KEY (categorie_id) REFERENCES categories_anatomiques(id)
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom_complet TEXT NOT NULL,
            prenom TEXT NOT NULL DEFAULT '',
            sexe TEXT NOT NULL DEFAULT '',
            age INTEGER,
            telephone TEXT,
            notes TEXT,
            antecedents_allergies TEXT NOT NULL DEFAULT ''
        );
    """)

    colonnes_patients = {
        row[1] for row in cur.execute("PRAGMA table_info(patients);").fetchall()
    }
    for nom_colonne, definition in (
        ("prenom", "TEXT NOT NULL DEFAULT ''"),
        ("sexe", "TEXT NOT NULL DEFAULT ''"),
        ("antecedents_allergies", "TEXT NOT NULL DEFAULT ''"),
    ):
        if nom_colonne not in colonnes_patients:
            cur.execute(f"ALTER TABLE patients ADD COLUMN {nom_colonne} {definition};")

    cur.execute("""
        CREATE TABLE IF NOT EXISTS consultations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            date_creation TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            motif TEXT NOT NULL,
            notes TEXT NOT NULL DEFAULT '',
            date_rappel TEXT NOT NULL DEFAULT '',
            FOREIGN KEY (patient_id) REFERENCES patients(id)
        );
    """)
    colonnes_consultations = {
        row[1] for row in cur.execute("PRAGMA table_info(consultations);").fetchall()
    }
    if "date_rappel" not in colonnes_consultations:
        cur.execute("ALTER TABLE consultations ADD COLUMN date_rappel TEXT NOT NULL DEFAULT '';")

    cur.execute("""
        CREATE TABLE IF NOT EXISTS fiches_bibliques (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            theme TEXT NOT NULL,
            reference TEXT NOT NULL,
            synthese TEXT NOT NULL DEFAULT '',
            paroles_chants TEXT NOT NULL DEFAULT '',
            conseils TEXT NOT NULL DEFAULT '',
            favori INTEGER NOT NULL DEFAULT 0,
            date_modification TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS ordonnances (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            maladie_id INTEGER NOT NULL,
            prescriptions TEXT NOT NULL,
            date_creation TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (patient_id) REFERENCES patients(id),
            FOREIGN KEY (maladie_id) REFERENCES maladies_traitements(id)
        );
    """)

    colonnes_maladies = {
        row[1] for row in cur.execute("PRAGMA table_info(maladies_traitements);").fetchall()
    }
    if "signes_alerte" not in colonnes_maladies:
        cur.execute("ALTER TABLE maladies_traitements ADD COLUMN signes_alerte TEXT NOT NULL DEFAULT '';")

    cur.execute("SELECT COUNT(*) FROM categories_anatomiques;")
    if cur.fetchone()[0] == 0:
        cur.execute(
            "INSERT INTO categories_anatomiques (nom, parent_id, ordre_anatomique) VALUES (?, ?, ?);",
            ("Tête", None, 1),
        )
        tete_id = cur.lastrowid

        cur.execute(
            "INSERT INTO categories_anatomiques (nom, parent_id, ordre_anatomique) VALUES (?, ?, ?);",
            ("Yeux", tete_id, 1),
        )
        yeux_id = cur.lastrowid

        cur.execute(
            "INSERT INTO categories_anatomiques (nom, parent_id, ordre_anatomique) VALUES (?, ?, ?);",
            ("Sourcils", yeux_id, 1),
        )
        sourcils_id = cur.lastrowid

        cur.execute(
            "INSERT INTO categories_anatomiques (nom, parent_id, ordre_anatomique) VALUES (?, ?, ?);",
            ("Cou", None, 2),
        )
        cou_id = cur.lastrowid

        cur.execute(
            "INSERT INTO categories_anatomiques (nom, parent_id, ordre_anatomique) VALUES (?, ?, ?);",
            ("Gorge", cou_id, 1),
        )
        gorge_id = cur.lastrowid

        cur.execute(
            "INSERT INTO categories_anatomiques (nom, parent_id, ordre_anatomique) VALUES (?, ?, ?);",
            ("Poitrine", None, 3),
        )
        poitrine_id = cur.lastrowid

        exemples = [
            (
                sourcils_id,
                "Irritation et desquamation des sourcils",
                "Rougeurs, démangeaisons ou petites squames sur la zone des sourcils.",
                "1. Tête / Sourcils : nettoyer délicatement avec une compresse tiède propre.\n2. Zone locale : appliquer un soin doux non irritant.\n3. Descendre progressivement selon les consignes médicales.",
                "Éviter de gratter ou d'appliquer des produits agressifs près des yeux.",
                "Ésaïe 53:5",
                "Et c'est par ses meurtrissures que nous sommes guéris.",
                "Seigneur Yeshoua Rapha, accorde la guérison, la paix intérieure et la fermeté de la foi.",
                "priere_sourcils.mp3",
            ),
            (
                gorge_id,
                "Irritation et mal de gorge",
                "Gêne à la déglutition, gorge sèche ou irritée.",
                "1. Tête / Nez-bouche : maintenir une bonne hydratation.\n2. Cou / Gorge : gargarisme tiède apaisant et repos vocal.\n3. Poitrine : surveiller la respiration si une toux accompagne l'irritation.",
                "Consulter un professionnel de santé en cas de fièvre élevée ou de gêne respiratoire.",
                "Psaume 103:2-3",
                "Mon âme, bénis l'Éternel... C'est lui qui guérit toutes tes maladies.",
                "Père, fortifie la gorge et le souffle, et donne une paix profonde dans le cœur.",
                "priere_gorge.mp3",
            ),
            (
                poitrine_id,
                "Tension thoracique légère liée au stress",
                "Sensation de serrement léger au niveau de la poitrine sans douleur aiguë.",
                "1. Tête : respiration lente et calme, repos mental.\n2. Cou / Épaules : relâcher les tensions musculaires.\n3. Poitrine : respiration diaphragmatique posée au calme.",
                "En cas de douleur thoracique forte, irradiante ou d'essoufflement, consulter en urgence.",
                "Jean 14:27",
                "Je vous laisse la paix, je vous donne ma paix ; je ne vous la donne pas comme le monde la donne.",
                "Seigneur, apaise toute inquiétude, restaure la paix intérieure et renouvelle la foi.",
                "priere_poitrine.mp3",
            ),
        ]

        cur.executemany(
            """
            INSERT INTO maladies_traitements (
                categorie_id, nom_maladie, symptomes, traitement_ordonne,
                precautions, verset_reference, verset_texte, priere_texte, audio_fichier
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
            """,
            exemples,
        )

    cur.execute("SELECT COUNT(*) FROM fiches_bibliques;")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            """INSERT INTO fiches_bibliques
               (theme, reference, synthese, paroles_chants, conseils)
               VALUES (?, ?, ?, ?, ?);""",
            [
                (
                    "Prière & Situation difficile", "Philippiens 4:6-7",
                    "Le texte invite à présenter ses demandes à Dieu avec reconnaissance ; la paix de Dieu est décrite comme une garde du cœur et des pensées.",
                    "Paroles originales : « Dans le calme, je dépose mes craintes ; que la paix guide mes pas aujourd’hui. »",
                    "Nommer ce qui préoccupe, demander du soutien à une personne de confiance et avancer par petites étapes. Cette méditation ne remplace pas un accompagnement professionnel si la détresse persiste.",
                ),
                (
                    "Espérance & Courage", "Psaume 23",
                    "Image poétique d’un accompagnement fidèle dans les périodes paisibles comme dans les passages difficiles.",
                    "Paroles originales : « Sur le chemin, une lumière m’accompagne ; je reprends souffle et courage. »",
                    "Lire le psaume lentement, noter une phrase qui apporte du réconfort et la partager avec un proche ou un groupe de soutien.",
                ),
                (
                    "Sagesse & Décisions", "Jacques 1:5",
                    "Le passage encourage à demander la sagesse nécessaire pour discerner une décision.",
                    "Paroles originales : « Donne-moi la sagesse de choisir avec paix et bienveillance. »",
                    "Écrire les options, recueillir des avis fiables et prendre le temps de réfléchir avant une décision importante.",
                ),
            ],
        )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print("Base initialisée dans :", DB_PATH)