import customtkinter as ctk
from datetime import datetime
from tkinter import PhotoImage, TclError

from modules.audio_player import AudioPlayer
from modules.anatomie import rechercher_maladies
from modules.database import init_db
from modules.maladies.liste_maladies import synchroniser_liste_maladies
from modules.parametres import charger_parametres
from modules.patients import lister_patients
from modules.paths import resource_path
from modules.sauvegarde import sauvegarde_locale_automatique
from ui.theme import COLORS
from ui.vue_anatomie import VueAnatomie
from ui.vue_bible import VueBible
from ui.vue_chants import VueChants
from ui.vue_phine_medic import VuePhineMedic
from ui.vue_patients_ordonnances import VuePatientsOrdonnances
from ui.vue_parametres_donnees import VueParametresDonnees


class YeshouaRaphaApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.parametres = charger_parametres()
        ctk.set_appearance_mode(self.parametres["theme"])
        ctk.set_default_color_theme("green")
        ctk.set_widget_scaling(self.parametres["echelle"])

        self.title("Yeshoua Rapha App — Navigation Anatomique, Soins & Ordonnances")
        self.geometry("1280x820")
        self.minsize(1020, 680)
        self.configure(fg_color=COLORS["background"])
        self.audio_player = AudioPlayer()
        self._logo_bandeau = None
        self._logo_fenetre = None
        self._appliquer_logo()

        init_db()
        synchroniser_liste_maladies()
        sauvegarde_locale_automatique()

        self._construire_ui()
        self.protocol("WM_DELETE_WINDOW", self._fermer_application)

    def _construire_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        bandeau = ctk.CTkFrame(
            self,
            fg_color=COLORS["primary_dark"],
            corner_radius=18,
            border_width=1,
            border_color=COLORS["primary_dark"],
        )
        bandeau.grid(row=0, column=0, padx=18, pady=(16, 8), sticky="ew")
        colonne_titre = 1 if self._logo_bandeau else 0
        colonne_recherche = colonne_titre + 1
        colonne_date = colonne_titre + 2
        bandeau.grid_columnconfigure(colonne_titre, weight=1)
        bandeau.grid_columnconfigure(colonne_recherche, weight=0)

        if self._logo_bandeau:
            ctk.CTkLabel(
                bandeau,
                text="",
                image=self._logo_bandeau,
            ).grid(row=0, column=0, rowspan=2, padx=(18, 10), pady=8)

        ctk.CTkLabel(
            bandeau,
            text="YESHOUA RAPHA",
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=25, weight="bold"),
        ).grid(row=0, column=colonne_titre, padx=22, pady=(15, 2), sticky="w")

        ctk.CTkLabel(
            bandeau,
            text="Espace de suivi des soins, des patients et du bien-être spirituel",
            text_color="#D4E8DE",
            font=ctk.CTkFont(size=15),
        ).grid(row=1, column=colonne_titre, padx=22, pady=(0, 15), sticky="w")

        self.ent_recherche_rapide = ctk.CTkEntry(
            bandeau,
            width=300,
            placeholder_text="Recherche maladie, symptôme, zone, patient…",
            fg_color=COLORS["surface"],
            border_color=COLORS["border"],
            text_color=COLORS["text"],
            placeholder_text_color=COLORS["muted"],
        )
        self.ent_recherche_rapide.grid(
            row=0, column=colonne_recherche, rowspan=2, padx=12, pady=12, sticky="ew"
        )
        self.ent_recherche_rapide.bind("<KeyRelease>", self._recherche_rapide)
        self._popup_recherche = None

        self.lbl_date_heure = ctk.CTkLabel(
            bandeau,
            text="",
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=15, weight="bold"),
            justify="right",
        )
        self.lbl_date_heure.grid(row=0, column=colonne_date, rowspan=2, padx=22, sticky="e")

        self.onglets = ctk.CTkTabview(self)
        self.onglets.grid(row=1, column=0, padx=18, pady=(4, 16), sticky="nsew")

        onglet_anatomie = self.onglets.add("Anatomie & Soins")
        onglet_patients = self.onglets.add("Patients & Ordonnances")
        onglet_bible = self.onglets.add("La Bible")
        onglet_chants = self.onglets.add("Chants")
        onglet_phine_medic = self.onglets.add("Phine Medic")
        onglet_apropos = self.onglets.add("À propos")
        onglet_parametres = self.onglets.add("Paramètres & Données")
        self.onglets.configure(
            fg_color=COLORS["background"],
            segmented_button_fg_color=COLORS["accent"],
            segmented_button_selected_color=COLORS["primary"],
            segmented_button_selected_hover_color=COLORS["primary_hover"],
            segmented_button_unselected_color=COLORS["accent"],
            segmented_button_unselected_hover_color="#B9D2C1",
            text_color=COLORS["text"],
            corner_radius=14,
        )
        self.onglets.set("Anatomie & Soins")

        onglet_anatomie.grid_columnconfigure(0, weight=1)
        onglet_anatomie.grid_rowconfigure(0, weight=1)

        onglet_patients.grid_columnconfigure(0, weight=1)
        onglet_patients.grid_rowconfigure(0, weight=1)
        onglet_bible.grid_columnconfigure(0, weight=1)
        onglet_bible.grid_rowconfigure(0, weight=1)
        onglet_chants.grid_columnconfigure(0, weight=1)
        onglet_chants.grid_rowconfigure(0, weight=1)
        onglet_phine_medic.grid_columnconfigure(0, weight=1)
        onglet_phine_medic.grid_rowconfigure(0, weight=1)
        onglet_apropos.grid_columnconfigure(0, weight=1)
        onglet_apropos.grid_rowconfigure(0, weight=1)
        onglet_parametres.grid_columnconfigure(0, weight=1)
        onglet_parametres.grid_rowconfigure(0, weight=1)

        self.vue_patients = VuePatientsOrdonnances(onglet_patients)
        self.vue_patients.grid(row=0, column=0, sticky="nsew")

        self.vue_bible = VueBible(onglet_bible)
        self.vue_bible.grid(row=0, column=0, sticky="nsew")

        self.vue_chants = VueChants(onglet_chants)
        self.vue_chants.grid(row=0, column=0, sticky="nsew")

        self.vue_anatomie = VueAnatomie(
            onglet_anatomie,
            audio_player=self.audio_player,
            on_select_maladie=self._on_maladie_selectionnee,
        )
        self.vue_anatomie.grid(row=0, column=0, sticky="nsew")

        self.vue_phine_medic = VuePhineMedic(onglet_phine_medic)
        self.vue_phine_medic.grid(row=0, column=0, sticky="nsew")

        self._construire_page_apropos(onglet_apropos)
        self.vue_parametres = VueParametresDonnees(
            onglet_parametres, on_reload=self._recharger_donnees
        )
        self.vue_parametres.grid(row=0, column=0, padx=8, pady=8, sticky="nsew")
        self._actualiser_date_heure()

    def _recharger_donnees(self):
        """Recharger les vues à partir des fichiers et de la base locaux."""
        init_db()
        synchroniser_liste_maladies()
        self.vue_bible.rafraichir()
        self.vue_chants.rafraichir()
        self.vue_patients.rafraichir_patients()
        self.vue_patients.rafraichir_consultations()
        self.vue_patients.rafraichir_ordonnances()
        self.vue_anatomie._charger_categories_principales()

    def _appliquer_logo(self):
        chemin_logo = resource_path("logo.png")
        if not chemin_logo.is_file():
            return

        try:
            image = PhotoImage(file=str(chemin_logo))
        except TclError:
            return
        facteur = max(1, (max(image.width(), image.height()) + 63) // 64)
        if facteur > 1:
            image = image.subsample(facteur, facteur)
        self._logo_bandeau = image
        self._logo_fenetre = image
        self.iconphoto(True, self._logo_fenetre)

    def _construire_page_apropos(self, parent):
        page = ctk.CTkFrame(parent, fg_color=COLORS["background"])
        page.grid(row=0, column=0, padx=8, pady=8, sticky="nsew")
        page.grid_columnconfigure(0, weight=1)
        page.grid_rowconfigure(0, weight=1)

        carte = ctk.CTkFrame(
            page,
            fg_color=COLORS["surface"],
            corner_radius=20,
            border_width=1,
            border_color=COLORS["border"],
        )
        carte.grid(row=0, column=0, padx=24, pady=24, sticky="nsew")
        carte.grid_columnconfigure(0, weight=1)
        carte.grid_rowconfigure(0, weight=1)
        carte.grid_rowconfigure(5, weight=1)

        ctk.CTkLabel(
            carte,
            text="À PROPOS DU CONCEPTEUR",
            text_color=COLORS["muted"],
            font=ctk.CTkFont(size=15, weight="bold"),
        ).grid(row=1, column=0, padx=24, pady=(20, 10))

        ctk.CTkLabel(
            carte,
            text="PHINE NTAMBUE",
            text_color=COLORS["primary_dark"],
            font=ctk.CTkFont(size=32, weight="bold"),
        ).grid(row=2, column=0, padx=24, pady=8)

        ctk.CTkLabel(
            carte,
            text="Concepteur de Yeshoua Rapha",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=19),
        ).grid(row=3, column=0, padx=24, pady=(2, 8))

        ctk.CTkLabel(
            carte,
            text="Un espace dédié à l’accompagnement, au suivi des patients et au bien-être.",
            text_color=COLORS["muted"],
            font=ctk.CTkFont(size=16),
            wraplength=680,
            justify="center",
        ).grid(row=4, column=0, padx=24, pady=(4, 20))

    def _actualiser_date_heure(self):
        maintenant = datetime.now()
        jours = (
            "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"
        )
        mois = (
            "janvier", "février", "mars", "avril", "mai", "juin",
            "juillet", "août", "septembre", "octobre", "novembre", "décembre"
        )
        date_texte = (
            f"{jours[maintenant.weekday()].capitalize()} {maintenant.day} "
            f"{mois[maintenant.month - 1]} {maintenant.year}"
        )
        self.lbl_date_heure.configure(
            text=f"{date_texte}\n{maintenant.strftime('%H:%M:%S')}"
        )
        self.after(1000, self._actualiser_date_heure)

    def _on_maladie_selectionnee(self, maladie):
        self.vue_patients.definir_maladie_courante(maladie)

    def _recherche_rapide(self, _event=None):
        terme = self.ent_recherche_rapide.get().strip()
        self._fermer_popup_recherche()
        if len(terme) < 2:
            return
        maladies = rechercher_maladies(terme, limite=6)
        patients = lister_patients(terme)[:6]
        if not maladies and not patients:
            return

        popup = ctk.CTkToplevel(self)
        self._popup_recherche = popup
        popup.overrideredirect(True)
        popup.configure(fg_color=COLORS["surface"])
        popup.attributes("-topmost", True)
        largeur = max(self.ent_recherche_rapide.winfo_width(), 320)
        x = self.ent_recherche_rapide.winfo_rootx()
        y = self.ent_recherche_rapide.winfo_rooty() + self.ent_recherche_rapide.winfo_height()
        popup.geometry(f"{largeur}x320+{x}+{y}")
        resultat = ctk.CTkScrollableFrame(
            popup, fg_color=COLORS["surface"], corner_radius=10,
            scrollbar_button_color=COLORS["accent"],
        )
        resultat.pack(fill="both", expand=True, padx=4, pady=4)
        resultat.grid_columnconfigure(0, weight=1)
        ligne = 0
        if maladies:
            ctk.CTkLabel(
                resultat, text="AFFECTIONS / ZONES", text_color=COLORS["primary_dark"],
                font=ctk.CTkFont(size=12, weight="bold"),
            ).grid(row=ligne, column=0, padx=8, pady=(6, 2), sticky="w")
            ligne += 1
            for maladie in maladies:
                bouton = ctk.CTkButton(
                    resultat,
                    text=f"{maladie['nom_maladie']}\n{maladie['chemin_anatomique']}",
                    anchor="w", height=42, fg_color=COLORS["surface"],
                    text_color=COLORS["text"], hover_color=COLORS["accent"],
                    command=lambda m=maladie: self._choisir_maladie_recherchee(m),
                )
                bouton.grid(row=ligne, column=0, padx=4, pady=2, sticky="ew")
                ligne += 1
        if patients:
            ctk.CTkLabel(
                resultat, text="PATIENTS", text_color=COLORS["primary_dark"],
                font=ctk.CTkFont(size=12, weight="bold"),
            ).grid(row=ligne, column=0, padx=8, pady=(8, 2), sticky="w")
            ligne += 1
            for patient in patients:
                bouton = ctk.CTkButton(
                    resultat, text=f"{patient['nom_affichage']} · {patient['telephone'] or 'Sans contact'}",
                    anchor="w", height=34, fg_color=COLORS["surface"],
                    text_color=COLORS["text"], hover_color=COLORS["accent"],
                    command=lambda p=patient: self._choisir_patient_recherche(p),
                )
                bouton.grid(row=ligne, column=0, padx=4, pady=2, sticky="ew")
                ligne += 1

    def _fermer_popup_recherche(self):
        if self._popup_recherche and self._popup_recherche.winfo_exists():
            self._popup_recherche.destroy()
        self._popup_recherche = None

    def _choisir_maladie_recherchee(self, maladie):
        self._fermer_popup_recherche()
        self.onglets.set("Anatomie & Soins")
        self.vue_anatomie.selectionner_maladie(maladie)

    def _choisir_patient_recherche(self, patient):
        self._fermer_popup_recherche()
        self.onglets.set("Patients & Ordonnances")
        self.vue_patients.selectionner_patient_par_id(patient["id"])

    def _fermer_application(self):
        self.audio_player.arreter()
        self.destroy()


if __name__ == "__main__":
    app = YeshouaRaphaApp()
    app.mainloop()