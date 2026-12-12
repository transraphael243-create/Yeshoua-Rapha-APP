import os
from pathlib import Path
import webbrowser
from urllib.parse import urlparse
import customtkinter as ctk
from tkinter import messagebox

from modules.chant_audio import arreter_audio, audio_en_cours, lire_audio
from modules.chants import enregistrer_chant, lister_chants
from modules.sauvegarde import sauvegarde_locale_automatique
from ui.theme import COLORS


class VueChants(ctk.CTkFrame):
    """Recueil de chants avec recherche, édition, paroles et lecteur audio."""

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.chants = []
        self.chant_actif = None
        self._barres = []
        self._phase_audio = 0
        self._after_audio = None
        self._construire_ui()
        self.rafraichir()
        self.bind("<Destroy>", self._detruire)

    def _construire_ui(self):
        self.configure(fg_color=COLORS["background"])
        self.grid_columnconfigure(0, weight=1, uniform="chants")
        self.grid_columnconfigure(1, weight=2, uniform="chants")
        self.grid_rowconfigure(0, weight=1)

        gauche = ctk.CTkFrame(
            self, fg_color=COLORS["surface"], corner_radius=16,
            border_width=1, border_color=COLORS["border"],
        )
        gauche.grid(row=0, column=0, padx=(0, 8), pady=8, sticky="nsew")
        gauche.grid_columnconfigure(0, weight=1)
        gauche.grid_rowconfigure(3, weight=1)

        droite = ctk.CTkFrame(
            self, fg_color=COLORS["surface"], corner_radius=16,
            border_width=1, border_color=COLORS["border"],
        )
        droite.grid(row=0, column=1, padx=(8, 0), pady=8, sticky="nsew")
        droite.grid_columnconfigure(0, weight=1)
        droite.grid_rowconfigure(4, weight=1)

        ctk.CTkLabel(
            gauche, text="Recueil de chants", text_color=COLORS["text"],
            font=ctk.CTkFont(size=20, weight="bold"),
        ).grid(row=0, column=0, padx=14, pady=(14, 8), sticky="w")
        self.ent_recherche = ctk.CTkEntry(
            gauche, placeholder_text="Rechercher un numéro ou un titre…",
            fg_color=COLORS["surface_soft"], border_color=COLORS["border"],
            text_color=COLORS["text"], placeholder_text_color=COLORS["muted"],
        )
        self.ent_recherche.grid(row=1, column=0, padx=12, pady=4, sticky="ew")
        self.ent_recherche.bind("<KeyRelease>", lambda _event: self.rafraichir())
        ctk.CTkButton(
            gauche, text="＋ Ajouter", command=self._ouvrir_ajout,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
        ).grid(row=2, column=0, padx=12, pady=6, sticky="ew")
        self.liste_frame = ctk.CTkScrollableFrame(
            gauche, fg_color=COLORS["surface_soft"], corner_radius=12,
            scrollbar_button_color=COLORS["accent"],
        )
        self.liste_frame.grid(row=3, column=0, padx=10, pady=(3, 10), sticky="nsew")
        self.liste_frame.grid_columnconfigure(0, weight=1)

        self.lbl_titre = ctk.CTkLabel(
            droite, text="Sélectionnez un chant", text_color=COLORS["primary_dark"],
            font=ctk.CTkFont(size=24, weight="bold"), anchor="w", wraplength=680,
        )
        self.lbl_titre.grid(row=0, column=0, padx=18, pady=(16, 2), sticky="ew")
        self.btn_lien = ctk.CTkButton(
            droite, text="", command=self._ouvrir_lien, anchor="w",
            fg_color="transparent", hover_color=COLORS["accent"],
            text_color=COLORS["primary"], height=28,
        )
        self.btn_lien.grid(row=1, column=0, padx=14, pady=(0, 5), sticky="w")
        self.btn_lien.grid_remove()

        barre_audio = ctk.CTkFrame(
            droite, fg_color=COLORS["surface_soft"], corner_radius=10,
        )
        barre_audio.grid(row=2, column=0, padx=14, pady=6, sticky="ew")
        self.btn_play = ctk.CTkButton(
            barre_audio, text="▶ Play", width=94, command=self._lire,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
        )
        self.btn_play.pack(side="left", padx=(8, 4), pady=7)
        self.btn_stop = ctk.CTkButton(
            barre_audio, text="■ Stop", width=86, command=self._arreter,
            fg_color=COLORS["surface"], hover_color=COLORS["accent"],
            text_color=COLORS["primary_dark"], border_width=1,
            border_color=COLORS["border"],
        )
        self.btn_stop.pack(side="left", padx=4, pady=7)
        self.lbl_audio = ctk.CTkLabel(
            barre_audio, text="Audio arrêté", text_color=COLORS["muted"],
        )
        self.lbl_audio.pack(side="left", padx=(8, 4))
        self.equaliseur = ctk.CTkFrame(barre_audio, fg_color="transparent")
        self.equaliseur.pack(side="right", padx=10, pady=4)
        for _ in range(7):
            barre = ctk.CTkProgressBar(
                self.equaliseur, width=8, height=28, orientation="vertical",
                progress_color=COLORS["primary"], fg_color=COLORS["border"],
            )
            barre.pack(side="left", padx=2)
            barre.set(0.08)
            self._barres.append(barre)

        actions = ctk.CTkFrame(droite, fg_color="transparent")
        actions.grid(row=3, column=0, padx=14, pady=(0, 5), sticky="ew")
        self.lbl_instruction = ctk.CTkLabel(
            actions, text="Paroles", text_color=COLORS["primary_dark"],
            font=ctk.CTkFont(size=15, weight="bold"), anchor="w",
        )
        self.lbl_instruction.pack(side="left")
        self.btn_modifier = ctk.CTkButton(
            actions, text="Modifier", width=96, command=self._modifier_actif,
            fg_color=COLORS["accent"], hover_color="#B9D2C1",
            text_color=COLORS["primary_dark"],
        )
        self.btn_modifier.pack(side="right")

        cadre_paroles = ctk.CTkScrollableFrame(
            droite, fg_color=COLORS["surface_soft"], corner_radius=12,
            scrollbar_button_color=COLORS["accent"],
        )
        cadre_paroles.grid(row=4, column=0, padx=14, pady=(3, 14), sticky="nsew")
        cadre_paroles.grid_columnconfigure(0, weight=1)
        self.txt_paroles = ctk.CTkTextbox(
            cadre_paroles, wrap="word", fg_color="transparent",
            text_color=COLORS["text"], border_width=0,
            font=ctk.CTkFont(size=18),
        )
        self.txt_paroles.grid(row=0, column=0, padx=24, pady=24, sticky="nsew")
        self.txt_paroles.configure(state="disabled", height=440)
        self.txt_paroles.tag_config("center", justify="center")
        ctk.CTkLabel(
            cadre_paroles, text="", height=20, text_color=COLORS["text"],
        ).grid(row=1, column=0)

    def rafraichir(self):
        chant_id = self.chant_actif["id"] if self.chant_actif else None
        try:
            self.chants = lister_chants(self.ent_recherche.get())
        except ValueError as exc:
            messagebox.showerror("Fichier des chants", str(exc), parent=self)
            self.chants = []
        for widget in self.liste_frame.winfo_children():
            widget.destroy()
        for index, chant in enumerate(self.chants):
            label = f"{chant['numero']} — {chant['titre']}" if chant["numero"] else chant["titre"]
            ctk.CTkButton(
                self.liste_frame, text=label, anchor="w",
                fg_color=COLORS["surface"], text_color=COLORS["text"],
                hover_color=COLORS["accent"], border_width=1,
                border_color=COLORS["border"], corner_radius=9,
                command=lambda element=chant: self.afficher_chant(element),
            ).grid(row=index, column=0, padx=4, pady=3, sticky="ew")
        if not self.chants:
            ctk.CTkLabel(
                self.liste_frame,
                text="Aucun chant trouvé. Utilisez « Ajouter » pour créer une fiche.",
                text_color=COLORS["muted"], wraplength=280,
            ).grid(row=0, column=0, padx=8, pady=8, sticky="w")
            self.afficher_chant(None)
            return
        selection = next((chant for chant in self.chants if chant["id"] == chant_id), None)
        self.afficher_chant(selection or self.chants[0])

    def afficher_chant(self, chant):
        self.chant_actif = chant
        if chant is None:
            self.lbl_titre.configure(text="Aucun chant sélectionné")
            self.btn_lien.grid_remove()
            self.btn_modifier.configure(state="disabled")
            self._set_paroles("")
            return
        prefixe = f"N° {chant['numero']} — " if chant["numero"] else ""
        self.lbl_titre.configure(text=f"{prefixe}{chant['titre']}")
        if chant["lien"]:
            self.btn_lien.configure(text=f"↗ {chant['lien']}", state="normal")
            self.btn_lien.grid()
        else:
            self.btn_lien.grid_remove()
        self.btn_modifier.configure(state="normal")
        self._set_paroles(chant["paroles"])
        self._arreter(silencieux=True)

    def _set_paroles(self, paroles):
        self.txt_paroles.configure(state="normal")
        self.txt_paroles.delete("1.0", "end")
        self.txt_paroles.insert("1.0", paroles, "center")
        self.txt_paroles.configure(state="disabled")
        self.txt_paroles.yview_moveto(0)

    def _ouvrir_lien(self):
        if not self.chant_actif or not self.chant_actif["lien"]:
            return
        lien = self.chant_actif["lien"].strip()
        parsed = urlparse(lien)
        try:
            if parsed.scheme in ("http", "https"):
                webbrowser.open(lien)
            elif Path(lien).expanduser().is_file():
                os.startfile(str(Path(lien).expanduser().resolve()))
            else:
                messagebox.showinfo(
                    "Lien du chant", f"Référence enregistrée :\n{lien}", parent=self
                )
        except OSError as exc:
            messagebox.showerror("Ouverture du lien", str(exc), parent=self)

    def _lire(self):
        if not self.chant_actif:
            messagebox.showinfo("Lecteur audio", "Sélectionnez d’abord un chant.", parent=self)
            return
        self._arreter(silencieux=True)
        try:
            lire_audio(self.chant_actif["audio"])
        except (OSError, RuntimeError, ValueError) as exc:
            self.lbl_audio.configure(text="Lecture impossible")
            messagebox.showerror("Lecteur audio", str(exc), parent=self)
            return
        self.lbl_audio.configure(text="Lecture en cours")
        self._animer_audio()

    def _arreter(self, silencieux=False):
        if self._after_audio is not None:
            try:
                self.after_cancel(self._after_audio)
            except Exception:
                pass
            self._after_audio = None
        arreter_audio()
        for barre in self._barres:
            barre.set(0.08)
        self.lbl_audio.configure(text="Audio arrêté")
        if not silencieux:
            self._phase_audio = 0

    def _animer_audio(self):
        if not self.winfo_exists():
            return
        if not audio_en_cours():
            self._after_audio = None
            self.lbl_audio.configure(text="Lecture terminée")
            for barre in self._barres:
                barre.set(0.08)
            return
        self._phase_audio += 1
        for index, barre in enumerate(self._barres):
            hauteur = (0.18 + ((self._phase_audio * (index + 2)) % 9) / 10)
            barre.set(min(1.0, hauteur))
        self._after_audio = self.after(140, self._animer_audio)

    def _ouvrir_ajout(self):
        self._editer_chant()

    def _modifier_actif(self):
        if self.chant_actif:
            self._editer_chant(self.chant_actif)

    def _editer_chant(self, chant=None):
        fenetre = ctk.CTkToplevel(self)
        fenetre.title("Modifier le chant" if chant else "Ajouter un chant")
        fenetre.geometry("620x760")
        fenetre.minsize(520, 600)
        fenetre.transient(self.winfo_toplevel())
        fenetre.grab_set()
        fenetre.grid_columnconfigure(0, weight=1)
        fenetre.grid_rowconfigure(8, weight=1)
        style = {
            "fg_color": COLORS["surface_soft"], "border_color": COLORS["border"],
            "text_color": COLORS["text"], "placeholder_text_color": COLORS["muted"],
        }

        def ajouter_champ(ligne, etiquette, valeur, placeholder=""):
            ctk.CTkLabel(
                fenetre, text=etiquette, text_color=COLORS["text"],
                font=ctk.CTkFont(size=14, weight="bold"),
            ).grid(row=ligne, column=0, padx=16, pady=(10, 3), sticky="w")
            champ = ctk.CTkEntry(fenetre, placeholder_text=placeholder, **style)
            champ.insert(0, valeur)
            champ.grid(row=ligne + 1, column=0, padx=16, sticky="ew")
            return champ

        numero = ajouter_champ(0, "Numéro (facultatif)", chant["numero"] if chant else "", "Ex. 12")
        titre = ajouter_champ(2, "Titre du chant *", chant["titre"] if chant else "", "Saisir le titre")
        lien = ajouter_champ(4, "Lien ou référence (facultatif)", chant["lien"] if chant else "", "URL, fichier ou référence texte")
        audio = ajouter_champ(6, "Fichier ou lien audio (facultatif)", chant["audio"] if chant else "", "Chemin local ou URL audio")
        ctk.CTkLabel(
            fenetre, text="Paroles complètes *", text_color=COLORS["text"],
            font=ctk.CTkFont(size=14, weight="bold"),
        ).grid(row=8, column=0, padx=16, pady=(10, 3), sticky="w")
        paroles = ctk.CTkTextbox(
            fenetre, wrap="word", fg_color=COLORS["surface_soft"],
            text_color=COLORS["text"], border_color=COLORS["border"],
            border_width=1,
        )
        paroles.insert("1.0", chant["paroles"] if chant else "")
        paroles.grid(row=9, column=0, padx=16, pady=(0, 8), sticky="nsew")
        fenetre.grid_rowconfigure(9, weight=1)

        def enregistrer():
            try:
                result, message = enregistrer_chant(
                    numero.get(), titre.get(), lien.get(), audio.get(),
                    paroles.get("1.0", "end").strip(),
                    chant["id"] if chant else None,
                )
            except (OSError, ValueError) as exc:
                messagebox.showerror("Enregistrement impossible", str(exc), parent=fenetre)
                return
            if result is False:
                messagebox.showerror("Chant incomplet", message, parent=fenetre)
                return
            sauvegarde_id = titre.get().strip()
            sauvegarde_locale_automatique()
            fenetre.destroy()
            self.ent_recherche.delete(0, "end")
            self.rafraichir()
            actif = next(
                (element for element in self.chants if element["titre"] == sauvegarde_id),
                None,
            )
            if actif:
                self.afficher_chant(actif)

        ctk.CTkButton(
            fenetre, text="Enregistrer", command=enregistrer,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
        ).grid(row=10, column=0, padx=16, pady=(4, 16), sticky="ew")

    def _detruire(self, event):
        if event.widget is self:
            if self._after_audio is not None:
                try:
                    self.after_cancel(self._after_audio)
                except Exception:
                    pass
                self._after_audio = None
            arreter_audio()