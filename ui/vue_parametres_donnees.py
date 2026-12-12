"""Interface de réglages visuels et de gestion des données locales."""

import customtkinter as ctk
from tkinter import filedialog, messagebox

from modules.parametres import charger_parametres, enregistrer_parametres
from modules.sauvegarde import (
    DOSSIER_SAUVEGARDES,
    exporter_donnees,
    obtenir_statut_donnees,
    restaurer_donnees,
    sauvegarde_locale_automatique,
)
from ui.theme import COLORS


class VueParametresDonnees(ctk.CTkFrame):
    """Paramètres visuels, sauvegarde/restauration et diagnostic des fichiers."""

    def __init__(self, master, on_reload=None, **kwargs):
        super().__init__(master, **kwargs)
        self.on_reload = on_reload
        self.parametres = charger_parametres()
        self._construire_ui()
        self.actualiser_statut()

    def _construire_ui(self):
        self.configure(fg_color=COLORS["background"])
        self.grid_columnconfigure((0, 1), weight=1, uniform="settings")
        self.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            self,
            text="Paramètres & Données",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=24, weight="bold"),
        ).grid(row=0, column=0, columnspan=2, padx=14, pady=(8, 12), sticky="w")

        apparence = self._carte(0, 1, "Apparence / Affichage")
        apparence.grid_columnconfigure(1, weight=1)
        ctk.CTkLabel(apparence, text="Thème", text_color=COLORS["text"]).grid(
            row=1, column=0, padx=14, pady=8, sticky="w"
        )
        self.menu_theme = ctk.CTkOptionMenu(
            apparence, values=["Light", "Dark", "System"],
            command=self._changer_theme, fg_color=COLORS["primary"],
            button_color=COLORS["primary_dark"], button_hover_color=COLORS["primary_hover"],
        )
        self.menu_theme.grid(row=1, column=1, padx=14, pady=8, sticky="ew")
        self.menu_theme.set(self.parametres["theme"])
        ctk.CTkLabel(apparence, text="Échelle d’affichage", text_color=COLORS["text"]).grid(
            row=2, column=0, padx=14, pady=8, sticky="w"
        )
        self.menu_echelle = ctk.CTkOptionMenu(
            apparence, values=["90 %", "100 %", "110 %", "120 %"],
            command=self._changer_echelle, fg_color=COLORS["primary"],
            button_color=COLORS["primary_dark"], button_hover_color=COLORS["primary_hover"],
        )
        self.menu_echelle.grid(row=2, column=1, padx=14, pady=8, sticky="ew")
        self.menu_echelle.set(f"{round(self.parametres['echelle'] * 100)} %")
        self.lbl_apparence = ctk.CTkLabel(
            apparence, text="Les modifications s’appliquent à l’interface.",
            text_color=COLORS["muted"], wraplength=430, justify="left",
        )
        self.lbl_apparence.grid(row=3, column=0, columnspan=2, padx=14, pady=(4, 12), sticky="w")

        sauvegarde = self._carte(1, 1, "Sauvegarde & Restauration")
        sauvegarde.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            sauvegarde,
            text="L’export ZIP contient la base (dont La Bible et les patients), chants.json et les documents joints.",
            text_color=COLORS["muted"], wraplength=480, justify="left",
        ).grid(row=1, column=0, padx=14, pady=(8, 12), sticky="w")
        ctk.CTkButton(
            sauvegarde, text="Exporter une sauvegarde complète…",
            command=self._exporter, fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
        ).grid(row=2, column=0, padx=14, pady=5, sticky="ew")
        ctk.CTkButton(
            sauvegarde, text="Créer une sauvegarde locale maintenant",
            command=self._sauvegarder_local, fg_color=COLORS["accent"],
            hover_color="#B9D2C1", text_color=COLORS["primary_dark"],
        ).grid(row=3, column=0, padx=14, pady=5, sticky="ew")
        ctk.CTkButton(
            sauvegarde, text="Restaurer depuis une sauvegarde ZIP…",
            command=self._restaurer, fg_color=COLORS["danger"], hover_color="#893E39",
        ).grid(row=4, column=0, padx=14, pady=(5, 14), sticky="ew")

        statut = self._carte(0, 2, "Vérification des données")
        statut.grid_configure(columnspan=2)
        statut.grid_columnconfigure(0, weight=1)
        self.lbl_statut = ctk.CTkLabel(
            statut, text="Vérification…", text_color=COLORS["text"],
            justify="left", anchor="nw", wraplength=500,
        )
        self.lbl_statut.grid(row=1, column=0, padx=14, pady=(8, 6), sticky="new")
        self.lbl_chemins = ctk.CTkLabel(
            statut, text="", text_color=COLORS["muted"], justify="left",
            anchor="nw", wraplength=500,
        )
        self.lbl_chemins.grid(row=2, column=0, padx=14, pady=6, sticky="new")
        ctk.CTkButton(
            statut, text="Recharger les fichiers et actualiser l’état",
            command=self._recharger, fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
        ).grid(row=3, column=0, padx=14, pady=(6, 14), sticky="ew")

        ctk.CTkLabel(
            self, text=f"Sauvegardes automatiques : {DOSSIER_SAUVEGARDES}",
            text_color=COLORS["muted"], anchor="w", wraplength=1000,
        ).grid(row=3, column=0, columnspan=2, padx=8, pady=(5, 2), sticky="ew")

    def _carte(self, colonne, ligne, titre):
        carte = ctk.CTkFrame(
            self, fg_color=COLORS["surface"], corner_radius=16,
            border_width=1, border_color=COLORS["border"],
        )
        carte.grid(row=ligne, column=colonne, padx=7, pady=7, sticky="nsew")
        ctk.CTkLabel(
            carte, text=titre, text_color=COLORS["primary_dark"],
            font=ctk.CTkFont(size=17, weight="bold"),
        ).grid(row=0, column=0, padx=14, pady=(14, 4), sticky="w")
        return carte

    def _changer_theme(self, theme):
        self.parametres = enregistrer_parametres(theme=theme)
        ctk.set_appearance_mode(theme)

    def _changer_echelle(self, valeur):
        echelle = int(valeur.replace(" %", "")) / 100
        self.parametres = enregistrer_parametres(echelle=echelle)
        ctk.set_widget_scaling(echelle)
        self.lbl_apparence.configure(
            text="Échelle appliquée. Certains éléments déjà affichés peuvent nécessiter un redémarrage."
        )

    def _exporter(self):
        destination = filedialog.asksaveasfilename(
            parent=self, title="Exporter les données", defaultextension=".zip",
            filetypes=[("Sauvegarde Yeshoua Rapha", "*.zip")],
            initialfile="yeshoua_rapha_sauvegarde.zip",
        )
        if not destination:
            return
        try:
            archive = exporter_donnees(destination)
        except (OSError, ValueError) as exc:
            messagebox.showerror("Export impossible", str(exc), parent=self)
            return
        messagebox.showinfo("Sauvegarde créée", f"Sauvegarde complète créée :\n{archive}", parent=self)

    def _sauvegarder_local(self):
        try:
            destination = sauvegarde_locale_automatique()
        except (OSError, ValueError) as exc:
            messagebox.showerror("Sauvegarde impossible", str(exc), parent=self)
            return
        messagebox.showinfo(
            "Sauvegarde locale créée",
            f"Copie de la base créée :\n{destination}\n\nUtilisez l’export ZIP pour inclure aussi chants.json et les documents joints.",
            parent=self,
        )

    def _restaurer(self):
        source = filedialog.askopenfilename(
            parent=self, title="Choisir une sauvegarde ZIP",
            filetypes=[("Sauvegarde Yeshoua Rapha", "*.zip"), ("Toutes les archives ZIP", "*.zip")],
        )
        if not source:
            return
        confirme = messagebox.askyesno(
            "Confirmer la restauration",
            "La restauration remplacera les données locales correspondantes. Une sauvegarde de la base actuelle est créée avant de continuer.\n\nContinuer ?",
            icon="warning", parent=self,
        )
        if not confirme:
            return
        try:
            sauvegarde_locale_automatique()
            restaurer_donnees(source)
        except (OSError, ValueError) as exc:
            messagebox.showerror("Restauration impossible", str(exc), parent=self)
            self.actualiser_statut()
            return
        self._recharger()
        messagebox.showinfo(
            "Restauration terminée",
            "Les données de la sauvegarde ont été restaurées. La base, La Bible et les vues ont été rechargées.",
            parent=self,
        )

    def _recharger(self):
        try:
            if self.on_reload:
                self.on_reload()
            self.actualiser_statut()
        except (OSError, ValueError, RuntimeError) as exc:
            messagebox.showerror("Rechargement impossible", str(exc), parent=self)
            self.actualiser_statut()
            return
        messagebox.showinfo("Données actualisées", "Les fichiers locaux et les vues ont été rechargés.", parent=self)

    def actualiser_statut(self):
        statut = obtenir_statut_donnees()
        etat_base = "OK" if statut["base_ok"] else f"À vérifier — {statut['integrite']}"
        etat_chants = "OK" if statut["chants_ok"] else "À vérifier / absent"
        lignes = [
            f"Base de données : {etat_base}",
            f"Fichier des chants : {etat_chants}",
            "Éléments : " + " · ".join(
                f"{libelle} {nombre}" for libelle, nombre in statut["counts"].items()
            ),
        ]
        if statut["erreur"]:
            lignes.append(f"Détail : {statut['erreur']}")
        self.lbl_statut.configure(text="\n".join(lignes))
        self.lbl_chemins.configure(
            text=f"Dossier des données : {statut['chemin']}\n"
            f"Base : {statut['base']}\nChants : {statut['chants']}"
        )
