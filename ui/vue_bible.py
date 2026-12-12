import customtkinter as ctk
from tkinter import messagebox

from modules.bible import basculer_favori, enregistrer_fiche, lister_fiches
from modules.sauvegarde import sauvegarde_locale_automatique
from ui.theme import COLORS


class VueBible(ctk.CTkFrame):
    """Bibliothèque thématique avec recherche, favoris et édition locale."""

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.fiches = []
        self.fiche_active = None
        self.favoris_seulement = False
        self._construire_ui()
        self.rafraichir()

    def _construire_ui(self):
        self.configure(fg_color=COLORS["background"])
        self.grid_columnconfigure(0, weight=1, uniform="bible")
        self.grid_columnconfigure(1, weight=2, uniform="bible")
        self.grid_rowconfigure(0, weight=1)

        gauche = ctk.CTkFrame(
            self, fg_color=COLORS["surface"], corner_radius=16,
            border_width=1, border_color=COLORS["border"],
        )
        gauche.grid(row=0, column=0, padx=(0, 8), pady=8, sticky="nsew")
        gauche.grid_columnconfigure(0, weight=1)
        gauche.grid_rowconfigure(3, weight=1)
        droite = ctk.CTkScrollableFrame(
            self, fg_color=COLORS["surface"], corner_radius=16,
            border_width=1, border_color=COLORS["border"],
            scrollbar_button_color=COLORS["accent"],
        )
        droite.grid(row=0, column=1, padx=(8, 0), pady=8, sticky="nsew")
        droite.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            gauche, text="La Bible — thèmes", text_color=COLORS["text"],
            font=ctk.CTkFont(size=20, weight="bold"),
        ).grid(row=0, column=0, padx=14, pady=(14, 8), sticky="w")
        self.ent_recherche = ctk.CTkEntry(
            gauche, placeholder_text="Rechercher thème, référence, mot-clé…",
            fg_color=COLORS["surface_soft"], border_color=COLORS["border"],
            text_color=COLORS["text"], placeholder_text_color=COLORS["muted"],
        )
        self.ent_recherche.grid(row=1, column=0, padx=12, pady=4, sticky="ew")
        self.ent_recherche.bind("<KeyRelease>", lambda _event: self.rafraichir())
        barre = ctk.CTkFrame(gauche, fg_color="transparent")
        barre.grid(row=2, column=0, padx=8, pady=5, sticky="ew")
        barre.grid_columnconfigure(0, weight=1)
        self.btn_favoris = ctk.CTkButton(
            barre, text="☆ Tous les thèmes", command=self._basculer_filtre_favoris,
            fg_color=COLORS["accent"], hover_color="#B9D2C1",
            text_color=COLORS["primary_dark"],
        )
        self.btn_favoris.grid(row=0, column=0, padx=3, sticky="ew")
        ctk.CTkButton(
            barre, text="＋ Ajouter", command=lambda: self._editer_fiche(),
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
        ).grid(row=0, column=1, padx=3)
        self.liste_frame = ctk.CTkScrollableFrame(
            gauche, fg_color=COLORS["surface_soft"], corner_radius=12,
            scrollbar_button_color=COLORS["accent"],
        )
        self.liste_frame.grid(row=3, column=0, padx=10, pady=(3, 10), sticky="nsew")
        self.liste_frame.grid_columnconfigure(0, weight=1)

        self.lbl_theme = ctk.CTkLabel(
            droite, text="Sélectionnez un thème", text_color=COLORS["primary_dark"],
            font=ctk.CTkFont(size=24, weight="bold"), anchor="w", wraplength=680,
        )
        self.lbl_theme.grid(row=0, column=0, padx=18, pady=(18, 8), sticky="ew")
        self.btn_reference = ctk.CTkButton(
            droite, text="Référence biblique", command=self._afficher_reference,
            fg_color=COLORS["accent"], hover_color="#B9D2C1",
            text_color=COLORS["primary_dark"], anchor="w", height=38,
        )
        self.btn_reference.grid(row=1, column=0, padx=16, pady=5, sticky="ew")
        self.lbl_reference_info = ctk.CTkLabel(
            droite, text="Cliquer sur la référence pour afficher une indication.",
            text_color=COLORS["muted"], anchor="w", wraplength=660,
        )
        self.lbl_reference_info.grid(row=2, column=0, padx=18, pady=(0, 8), sticky="ew")
        self.txt_synthese = self._zone_texte(droite, "Verset / Synthèse reformulée", 4, 95)
        self.txt_chants = self._zone_texte(droite, "Paroles et chants (contenu original)", 6, 90)
        self.txt_conseils = self._zone_texte(droite, "Conseils et explications pratiques", 8, 130)
        actions = ctk.CTkFrame(droite, fg_color="transparent")
        actions.grid(row=10, column=0, padx=12, pady=(8, 16), sticky="ew")
        actions.grid_columnconfigure((0, 1), weight=1)
        ctk.CTkButton(
            actions, text="Modifier la fiche", command=self._modifier_active,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
        ).grid(row=0, column=0, padx=4, sticky="ew")
        self.btn_favori_actif = ctk.CTkButton(
            actions, text="☆ Ajouter aux favoris", command=self._favori_active,
            fg_color=COLORS["accent"], hover_color="#B9D2C1",
            text_color=COLORS["primary_dark"],
        )
        self.btn_favori_actif.grid(row=0, column=1, padx=4, sticky="ew")
        self.lbl_statut = ctk.CTkLabel(droite, text="", text_color=COLORS["text"])
        self.lbl_statut.grid(row=11, column=0, padx=16, pady=(0, 12), sticky="w")

    def _zone_texte(self, parent, titre, ligne, hauteur):
        bloc = ctk.CTkFrame(parent, fg_color=COLORS["surface_soft"], corner_radius=12)
        bloc.grid(row=ligne, column=0, padx=14, pady=6, sticky="ew")
        bloc.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            bloc, text=titre, text_color=COLORS["primary_dark"],
            font=ctk.CTkFont(size=15, weight="bold"), anchor="w",
        ).grid(row=0, column=0, padx=10, pady=(8, 2), sticky="w")
        zone = ctk.CTkTextbox(
            bloc, height=hauteur, wrap="word", fg_color=COLORS["surface"],
            text_color=COLORS["text"], border_color=COLORS["border"], border_width=1,
        )
        zone.grid(row=1, column=0, padx=8, pady=(2, 8), sticky="ew")
        zone.configure(state="disabled")
        return zone

    def _basculer_filtre_favoris(self):
        self.favoris_seulement = not self.favoris_seulement
        self.btn_favoris.configure(
            text="★ Favoris uniquement" if self.favoris_seulement else "☆ Tous les thèmes"
        )
        self.rafraichir()

    def rafraichir(self):
        selection_id = self.fiche_active["id"] if self.fiche_active else None
        self.fiches = lister_fiches(self.ent_recherche.get(), self.favoris_seulement)
        for widget in self.liste_frame.winfo_children():
            widget.destroy()
        for index, fiche in enumerate(self.fiches):
            carte = ctk.CTkFrame(self.liste_frame, fg_color=COLORS["surface"], corner_radius=10)
            carte.grid(row=index, column=0, padx=4, pady=4, sticky="ew")
            carte.grid_columnconfigure(0, weight=1)
            ctk.CTkButton(
                carte, text=f"{fiche['theme']}\n{fiche['reference']}",
                anchor="w", fg_color="transparent",
                text_color=COLORS["text"], hover_color=COLORS["accent"],
                command=lambda f=fiche: self.afficher_fiche(f),
            ).grid(row=0, column=0, padx=4, pady=3, sticky="ew")
            ctk.CTkButton(
                carte, text="★" if fiche["favori"] else "☆", width=34,
                command=lambda f=fiche: self._favori(f),
                fg_color=COLORS["accent"], hover_color="#B9D2C1",
                text_color=COLORS["primary_dark"],
            ).grid(row=0, column=1, padx=5, pady=5)
        if not self.fiches:
            ctk.CTkLabel(
                self.liste_frame, text="Aucune fiche pour cette recherche.",
                text_color=COLORS["muted"],
            ).grid(row=0, column=0, padx=8, pady=8, sticky="w")
        active = next((f for f in self.fiches if f["id"] == selection_id), None)
        if active:
            self.afficher_fiche(active)
        elif self.fiches:
            self.afficher_fiche(self.fiches[0])
        else:
            self.afficher_fiche(None)

    def afficher_fiche(self, fiche):
        self.fiche_active = fiche
        if fiche is None:
            self.lbl_theme.configure(text="Aucune fiche sélectionnée")
            self.btn_reference.configure(text="Référence biblique")
            self.lbl_reference_info.configure(text="")
            self._remplir(self.txt_synthese, "")
            self._remplir(self.txt_chants, "")
            self._remplir(self.txt_conseils, "")
            self.btn_favori_actif.configure(state="disabled", text="☆ Favori")
            return
        self.lbl_theme.configure(text=fiche["theme"])
        self.btn_reference.configure(text=f"Référence biblique : {fiche['reference']}")
        self.lbl_reference_info.configure(text="Cliquer sur la référence pour la déplier ou la replier.")
        self._remplir(self.txt_synthese, fiche["synthese"])
        self._remplir(self.txt_chants, fiche["paroles_chants"])
        self._remplir(self.txt_conseils, fiche["conseils"])
        self.btn_favori_actif.configure(
            state="normal",
            text="★ Retirer des favoris" if fiche["favori"] else "☆ Ajouter aux favoris",
        )

    @staticmethod
    def _remplir(zone, texte):
        zone.configure(state="normal")
        zone.delete("1.0", "end")
        zone.insert("1.0", texte or "")
        zone.configure(state="disabled")

    def _afficher_reference(self):
        if not self.fiche_active:
            return
        actuel = self.lbl_reference_info.cget("text")
        texte = self.fiche_active["synthese"] or "Aucune synthèse enregistrée."
        self.lbl_reference_info.configure(text="Référence : " + texte if actuel.startswith("Cliquer") else "")

    def _favori(self, fiche):
        basculer_favori(fiche["id"])
        sauvegarde_locale_automatique()
        self.rafraichir()

    def _favori_active(self):
        if self.fiche_active:
            self._favori(self.fiche_active)

    def _modifier_active(self):
        if self.fiche_active:
            self._editer_fiche(self.fiche_active)

    def _editer_fiche(self, fiche=None):
        fenetre = ctk.CTkToplevel(self)
        fenetre.title("Modifier une fiche biblique" if fiche else "Ajouter une fiche biblique")
        fenetre.geometry("560x700")
        fenetre.transient(self.winfo_toplevel())
        fenetre.grab_set()
        fenetre.grid_columnconfigure(0, weight=1)
        champs = {}
        definitions = (
            ("theme", "Thème *", fiche["theme"] if fiche else "", "entry"),
            ("reference", "Référence biblique *", fiche["reference"] if fiche else "", "entry"),
            ("synthese", "Verset / Synthèse reformulée", fiche["synthese"] if fiche else "", "text"),
            ("paroles_chants", "Paroles et chants — contenu original", fiche["paroles_chants"] if fiche else "", "text"),
            ("conseils", "Conseils et explications pratiques", fiche["conseils"] if fiche else "", "text"),
        )
        ligne = 0
        for cle, titre, valeur, genre in definitions:
            ctk.CTkLabel(
                fenetre, text=titre, text_color=COLORS["text"],
                font=ctk.CTkFont(size=14, weight="bold"),
            ).grid(row=ligne, column=0, padx=16, pady=(10, 3), sticky="w")
            ligne += 1
            if genre == "entry":
                widget = ctk.CTkEntry(
                    fenetre, fg_color=COLORS["surface_soft"], text_color=COLORS["text"],
                )
                widget.insert(0, valeur)
                widget.grid(row=ligne, column=0, padx=16, sticky="ew")
            else:
                widget = ctk.CTkTextbox(
                    fenetre, height=86, wrap="word", fg_color=COLORS["surface_soft"],
                    text_color=COLORS["text"],
                )
                widget.insert("1.0", valeur)
                widget.grid(row=ligne, column=0, padx=16, sticky="ew")
            champs[cle] = widget
            ligne += 1

        def lire(cle):
            widget = champs[cle]
            return widget.get("1.0", "end").strip() if isinstance(widget, ctk.CTkTextbox) else widget.get().strip()

        def enregistrer():
            fiche_id, message = enregistrer_fiche(
                lire("theme"), lire("reference"), lire("synthese"),
                lire("paroles_chants"), lire("conseils"),
                fiche["id"] if fiche else None,
            )
            if not fiche_id:
                messagebox.showerror("Fiche incomplète", message, parent=fenetre)
                return
            sauvegarde_locale_automatique()
            self.lbl_statut.configure(text=message)
            self.fiche_active = None
            fenetre.destroy()
            self.rafraichir()

        ctk.CTkButton(
            fenetre, text="Enregistrer la fiche", command=enregistrer,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
        ).grid(row=ligne, column=0, padx=16, pady=16, sticky="ew")
