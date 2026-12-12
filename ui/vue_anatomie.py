import customtkinter as ctk
from modules.anatomie import (
    lister_categories,
    lister_maladies_par_categorie,
    obtenir_chemin_categorie,
)
from modules.spirituel import construire_bloc_spirituel
from ui.theme import COLORS


class VueAnatomie(ctk.CTkFrame):
    def __init__(self, master, audio_player, on_select_maladie=None, **kwargs):
        super().__init__(master, **kwargs)
        self.audio_player = audio_player
        self.on_select_maladie = on_select_maladie

        self.categories_principales = []
        self.sous_categories = []
        self.maladies_courantes = []
        self.maladie_selectionnee = None
        self._chargement_selection = False

        self._construire_ui()
        self._charger_categories_principales()

    def _construire_ui(self):
        self.configure(fg_color=COLORS["background"])
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2, uniform="anatomie")
        self.grid_columnconfigure(0, uniform="anatomie")
        self.grid_rowconfigure(0, weight=1)

        # Colonne gauche : Navigation tête aux pieds + maladies
        gauche = ctk.CTkFrame(
            self, fg_color=COLORS["surface"], corner_radius=16,
            border_width=1, border_color=COLORS["border"],
        )
        gauche.grid(row=0, column=0, padx=(0, 8), pady=8, sticky="nsew")
        gauche.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            gauche,
            text="Navigation Anatomique (Tête → Pieds)",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=16, weight="bold"),
        ).grid(row=0, column=0, padx=16, pady=(16, 8), sticky="w")

        ctk.CTkLabel(gauche, text="ZONE PRINCIPALE", text_color=COLORS["muted"],
                     font=ctk.CTkFont(size=13, weight="bold")).grid(
            row=1, column=0, padx=16, pady=(6, 2), sticky="w"
        )
        self.combo_zone = ctk.CTkComboBox(
            gauche, values=[], command=self._sur_changement_zone,
            border_color=COLORS["border"], button_color=COLORS["primary"],
            button_hover_color=COLORS["primary_hover"],
        )
        self.combo_zone.grid(row=2, column=0, padx=16, pady=(0, 10), sticky="ew")

        ctk.CTkLabel(gauche, text="SOUS-ZONE / PRÉCISION", text_color=COLORS["muted"],
                     font=ctk.CTkFont(size=13, weight="bold")).grid(
            row=3, column=0, padx=16, pady=(2, 2), sticky="w"
        )
        self.combo_sous_zone = ctk.CTkComboBox(
            gauche, values=[], command=self._sur_changement_sous_zone,
            border_color=COLORS["border"], button_color=COLORS["primary"],
            button_hover_color=COLORS["primary_hover"],
        )
        self.combo_sous_zone.grid(row=4, column=0, padx=16, pady=(0, 8), sticky="ew")

        self.lbl_chemin = ctk.CTkLabel(
            gauche, text="Chemin : —", text_color=COLORS["muted"],
            wraplength=300, justify="left",
        )
        self.lbl_chemin.grid(row=5, column=0, padx=16, pady=(0, 12), sticky="w")

        ctk.CTkLabel(
            gauche, text="Affections / Maladies :", text_color=COLORS["text"],
            font=ctk.CTkFont(size=16, weight="bold"),
        ).grid(row=6, column=0, padx=16, pady=(4, 4), sticky="w")

        self.ent_recherche_maladie = ctk.CTkEntry(
            gauche, placeholder_text="Rechercher maladie ou symptôme…",
            fg_color=COLORS["surface_soft"], border_color=COLORS["border"],
            text_color=COLORS["text"], placeholder_text_color=COLORS["muted"],
        )
        self.ent_recherche_maladie.grid(row=7, column=0, padx=12, pady=(0, 6), sticky="ew")
        self.ent_recherche_maladie.bind("<KeyRelease>", self._filtrer_maladies)

        self.liste_maladies_frame = ctk.CTkScrollableFrame(
            gauche, height=260, fg_color=COLORS["surface_soft"],
            corner_radius=12, scrollbar_button_color=COLORS["accent"],
            scrollbar_button_hover_color=COLORS["primary"],
        )
        self.liste_maladies_frame.grid(row=8, column=0, padx=12, pady=(0, 12), sticky="nsew")
        self.liste_maladies_frame.grid_columnconfigure(0, weight=1)
        gauche.grid_rowconfigure(8, weight=1)

        # Colonne droite : Fiche maladie + Dimension spirituelle & narrateur
        droite = ctk.CTkScrollableFrame(
            self, fg_color=COLORS["surface"], corner_radius=16,
            border_width=1, border_color=COLORS["border"],
            scrollbar_button_color=COLORS["accent"],
            scrollbar_button_hover_color=COLORS["primary"],
        )
        droite.grid(row=0, column=1, padx=(8, 0), pady=8, sticky="nsew")
        droite.grid_columnconfigure(0, weight=1)

        self.lbl_titre_maladie = ctk.CTkLabel(
            droite,
            text="Sélectionnez une maladie",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=22, weight="bold"),
            anchor="w",
        )
        self.lbl_titre_maladie.grid(row=0, column=0, padx=18, pady=(18, 8), sticky="ew")

        self.txt_details = ctk.CTkTextbox(
            droite, height=250, wrap="word", fg_color=COLORS["surface_soft"],
            border_color=COLORS["border"], border_width=1,
            text_color=COLORS["text"], corner_radius=12,
        )
        self.txt_details.grid(row=1, column=0, padx=14, pady=6, sticky="ew")
        self.txt_details.configure(state="disabled")

        cadre_spirituel = ctk.CTkFrame(
            droite, fg_color=COLORS["accent"], corner_radius=14,
        )
        cadre_spirituel.grid(row=2, column=0, padx=14, pady=(8, 16), sticky="ew")
        cadre_spirituel.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            cadre_spirituel,
            text="Dimension Biblique & Prière (Narrateur)",
            text_color=COLORS["primary_dark"],
            font=ctk.CTkFont(size=17, weight="bold"),
        ).grid(row=0, column=0, padx=14, pady=(12, 6), sticky="w")

        self.txt_spirituel = ctk.CTkTextbox(
            cadre_spirituel, height=130, wrap="word", fg_color=COLORS["surface"],
            border_color=COLORS["border"], border_width=1,
            text_color=COLORS["text"], corner_radius=12,
        )
        self.txt_spirituel.grid(row=1, column=0, padx=12, pady=4, sticky="ew")
        self.txt_spirituel.configure(state="disabled")

        barre_audio = ctk.CTkFrame(cadre_spirituel, fg_color="transparent")
        barre_audio.grid(row=2, column=0, padx=10, pady=(6, 10), sticky="ew")

        self.btn_lire = ctk.CTkButton(
            barre_audio, text="▶  Lire le texte", width=140, command=self._lire_audio,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
            corner_radius=9,
        )
        self.btn_lire.pack(side="left", padx=(0, 6))

        self.btn_pause = ctk.CTkButton(
            barre_audio,
            text="Pause / Reprendre",
            width=140,
            command=self._pause_audio,
            fg_color=COLORS["surface"], text_color=COLORS["primary_dark"],
            hover_color="#B9D2C1", border_width=1, border_color=COLORS["border"],
            corner_radius=9,
        )
        self.btn_pause.pack(side="left", padx=(0, 6))

        self.btn_stop = ctk.CTkButton(
            barre_audio,
            text="Arrêter",
            width=90,
            fg_color=COLORS["surface"], text_color=COLORS["danger"],
            hover_color="#F6E8E6", border_width=1, border_color=COLORS["border"],
            command=self._stop_audio,
            corner_radius=9,
        )
        self.btn_stop.pack(side="left")

        self.lbl_statut_audio = ctk.CTkLabel(
            cadre_spirituel, text="", text_color=COLORS["muted"]
        )
        self.lbl_statut_audio.grid(
            row=3, column=0, padx=14, pady=(0, 10), sticky="w"
        )

    def _charger_categories_principales(self):
        self.categories_principales = lister_categories(parent_id=None)
        noms = [c["nom"] for c in self.categories_principales]
        self.combo_zone.configure(values=noms)
        if noms:
            self.combo_zone.set(noms[0])
            self._sur_changement_zone(noms[0])

    def _sur_changement_zone(self, nom_zone):
        cat = next(
            (c for c in self.categories_principales if c["nom"] == nom_zone), None
        )
        if not cat:
            return
        self._effacer_fiche_selectionnee()
        self.sous_categories = lister_categories(parent_id=cat["id"])
        options = ["Toutes les sous-zones"] + [sc["nom"] for sc in self.sous_categories]
        self.combo_sous_zone.configure(values=options)
        self.combo_sous_zone.set(options[0])
        self._charger_maladies_pour_selection(cat["id"], None)

    def _sur_changement_sous_zone(self, nom_sous_zone):
        cat = next(
            (c for c in self.categories_principales if c["nom"] == self.combo_zone.get()),
            None,
        )
        if not cat:
            return
        self._effacer_fiche_selectionnee()
        if nom_sous_zone == "Toutes les sous-zones":
            self._charger_maladies_pour_selection(cat["id"], None)
        else:
            sc = next(
                (s for s in self.sous_categories if s["nom"] == nom_sous_zone), None
            )
            if sc:
                self._charger_maladies_pour_selection(sc["id"], sc["id"])

    def _charger_maladies_pour_selection(self, cat_cible_id, sous_cat_id):
        chemin = obtenir_chemin_categorie(sous_cat_id or cat_cible_id)
        self.lbl_chemin.configure(text=f"Chemin : {chemin or '—'}")

        self.maladies_courantes = lister_maladies_par_categorie(
            cat_cible_id, inclure_sous_categories=(sous_cat_id is None)
        )
        self._afficher_liste_maladies(self.maladies_courantes)

    def _filtrer_maladies(self, _event=None):
        terme = self.ent_recherche_maladie.get().strip().casefold()
        resultats = [
            maladie for maladie in self.maladies_courantes
            if terme in maladie["nom_maladie"].casefold()
            or terme in maladie["symptomes"].casefold()
            or terme in maladie["chemin_anatomique"].casefold()
        ] if terme else self.maladies_courantes
        self._afficher_liste_maladies(resultats)

    def _afficher_liste_maladies(self, maladies):

        for widget in self.liste_maladies_frame.winfo_children():
            widget.destroy()

        if not maladies:
            ctk.CTkLabel(
                self.liste_maladies_frame,
                text="Aucune fiche ne correspond à cette sélection.",
                text_color=COLORS["muted"],
            ).grid(row=0, column=0, padx=6, pady=8, sticky="w")
            self._effacer_fiche_selectionnee(notifier=True)
            return

        for idx, m in enumerate(maladies):
            btn = ctk.CTkButton(
                self.liste_maladies_frame,
                text=f"{m['nom_maladie']} ({m['categorie_nom']})",
                anchor="w",
                fg_color=COLORS["surface"],
                text_color=COLORS["text"],
                hover_color=COLORS["accent"],
                border_width=1,
                border_color=COLORS["border"],
                corner_radius=9,
                command=lambda maladie=m: self._afficher_maladie(maladie),
            )
            btn.grid(row=idx, column=0, padx=5, pady=4, sticky="ew")

        if self.maladie_selectionnee and any(
            m["id"] == self.maladie_selectionnee["id"] for m in maladies
        ):
            return
        self._afficher_maladie(maladies[0])

    def _effacer_fiche_selectionnee(self, notifier=False):
        self.maladie_selectionnee = None
        self.lbl_titre_maladie.configure(text="Aucune fiche pour cette sélection")
        self.txt_details.configure(state="normal")
        self.txt_details.delete("1.0", "end")
        self.txt_details.insert("1.0", "Aucune affection enregistrée pour la zone et la sous-zone choisies.")
        self.txt_details.configure(state="disabled")
        self.txt_spirituel.configure(state="normal")
        self.txt_spirituel.delete("1.0", "end")
        self.txt_spirituel.insert("1.0", "Sélectionnez une fiche pour afficher le contenu associé.")
        self.txt_spirituel.configure(state="disabled")
        if notifier and callable(self.on_select_maladie):
            self.on_select_maladie(None)

    def selectionner_maladie(self, maladie):
        """Synchroniser les deux sélecteurs avec une fiche issue de la recherche globale."""
        categorie_id = maladie["categorie_id"]
        zone = None
        sous_zone = None
        for principale in self.categories_principales:
            enfants = lister_categories(parent_id=principale["id"])
            if principale["id"] == categorie_id:
                zone = principale
                break
            enfant = next((item for item in enfants if item["id"] == categorie_id), None)
            if enfant:
                zone, sous_zone = principale, enfant
                break
        if zone:
            self.combo_zone.set(zone["nom"])
            self._sur_changement_zone(zone["nom"])
            if sous_zone:
                self.combo_sous_zone.set(sous_zone["nom"])
                self._sur_changement_sous_zone(sous_zone["nom"])
            self._afficher_maladie(maladie)

    def _afficher_maladie(self, maladie):
        self.maladie_selectionnee = maladie
        self.lbl_titre_maladie.configure(text=maladie["nom_maladie"])

        texte_fiche = (
            f"Chemin anatomique : {maladie['chemin_anatomique']}\n\n"
            f"SYMPTÔMES :\n{maladie['symptomes']}\n\n"
            f"SIGNES D’ALERTE :\n{maladie.get('signes_alerte') or maladie['precautions']}\n\n"
            f"TRAITEMENT ORDONNÉ (TÊTE AUX PIEDS) :\n{maladie['traitement_ordonne']}\n\n"
            f"PRÉCAUTIONS :\n{maladie['precautions']}"
            "\n\nInformation générale uniquement : ne remplace pas un diagnostic ni l’avis d’un professionnel de santé."
        )
        self.txt_details.configure(state="normal")
        self.txt_details.delete("1.0", "end")
        self.txt_details.insert("1.0", texte_fiche)
        self.txt_details.configure(state="disabled")

        bloc = construire_bloc_spirituel(maladie)
        texte_sp = (
            f"Verset : {bloc['verset_formate']}\n\n"
            f"Prière : {bloc['priere']}"
        )
        self.txt_spirituel.configure(state="normal")
        self.txt_spirituel.delete("1.0", "end")
        self.txt_spirituel.insert("1.0", texte_sp)
        self.txt_spirituel.configure(state="disabled")

        if callable(self.on_select_maladie):
            self.on_select_maladie(maladie)

    def _lire_audio(self):
        if not self.maladie_selectionnee:
            return
        bloc = construire_bloc_spirituel(self.maladie_selectionnee)
        _, msg = self.audio_player.lire(
            texte_narrateur=bloc["texte_narrateur"],
        )
        self.lbl_statut_audio.configure(text=msg)

    def _pause_audio(self):
        msg = self.audio_player.basculer_pause()
        self.lbl_statut_audio.configure(text=msg)

    def _stop_audio(self):
        msg = self.audio_player.arreter()
        self.lbl_statut_audio.configure(text=msg)