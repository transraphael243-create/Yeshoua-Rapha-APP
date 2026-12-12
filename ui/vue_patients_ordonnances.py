import customtkinter as ctk
from tkinter import filedialog, messagebox

from modules.ordonnance import (
    creer_ordonnance,
    imprimer_ordonnance,
    imprimer_texte,
    lister_ordonnances,
    supprimer_ordonnance,
)
from modules.patients import (
    ajouter_consultation,
    ajouter_patient,
    lister_consultations,
    lister_patients,
    lister_rappels_echus,
    modifier_patient,
    supprimer_consultation,
    supprimer_patient,
)
from modules.sauvegarde import (
    DOSSIER_SAUVEGARDES,
    exporter_donnees,
    sauvegarde_locale_automatique,
)
from ui.theme import COLORS


class VuePatientsOrdonnances(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.patients = []
        self.patient_selectionne = None
        self.maladie_courante = None
        self._rappels_signales = set()
        self._construire_ui()
        self.rafraichir_patients()
        self.rafraichir_ordonnances()
        self.after(5000, self._verifier_rappels)

    def definir_maladie_courante(self, maladie):
        self.maladie_courante = maladie
        if maladie:
            self.lbl_maladie_active.configure(
                text=f"Affection sélectionnée : {maladie['nom_maladie']} ({maladie['categorie_nom']})"
            )
            self.txt_prescriptions.delete("1.0", "end")
            self.txt_prescriptions.insert("1.0", maladie["traitement_ordonne"])
        else:
            self.lbl_maladie_active.configure(
                text="Aucune affection active — sélectionnez une fiche anatomique."
            )
            self.txt_prescriptions.delete("1.0", "end")

    def _construire_ui(self):
        self.configure(fg_color=COLORS["background"])
        self.grid_columnconfigure((0, 1), weight=1, uniform="patients")
        self.grid_rowconfigure(0, weight=1)

        gauche = ctk.CTkScrollableFrame(
            self, fg_color=COLORS["surface"], corner_radius=16,
            border_width=1, border_color=COLORS["border"],
            scrollbar_button_color=COLORS["accent"],
        )
        gauche.grid(row=0, column=0, padx=(0, 8), pady=8, sticky="nsew")
        gauche.grid_columnconfigure(0, weight=1)
        droite = ctk.CTkFrame(
            self, fg_color=COLORS["surface"], corner_radius=16,
            border_width=1, border_color=COLORS["border"],
        )
        droite.grid(row=0, column=1, padx=(8, 0), pady=8, sticky="nsew")
        droite.grid_columnconfigure(0, weight=1)
        droite.grid_rowconfigure(8, weight=1)

        style = {
            "fg_color": COLORS["surface_soft"], "border_color": COLORS["border"],
            "text_color": COLORS["text"], "placeholder_text_color": COLORS["muted"],
            "corner_radius": 9,
        }
        ctk.CTkLabel(
            gauche, text="Patients et consultations", text_color=COLORS["text"],
            font=ctk.CTkFont(size=19, weight="bold"),
        ).grid(row=0, column=0, padx=14, pady=(14, 8), sticky="w")

        ligne_identite = ctk.CTkFrame(gauche, fg_color="transparent")
        ligne_identite.grid(row=1, column=0, padx=8, sticky="ew")
        ligne_identite.grid_columnconfigure((0, 1), weight=1)
        self.ent_prenom = ctk.CTkEntry(ligne_identite, placeholder_text="Prénom", **style)
        self.ent_prenom.grid(row=0, column=0, padx=4, pady=4, sticky="ew")
        self.ent_nom = ctk.CTkEntry(ligne_identite, placeholder_text="Nom *", **style)
        self.ent_nom.grid(row=0, column=1, padx=4, pady=4, sticky="ew")

        ligne_age_sexe = ctk.CTkFrame(gauche, fg_color="transparent")
        ligne_age_sexe.grid(row=2, column=0, padx=8, sticky="ew")
        ligne_age_sexe.grid_columnconfigure((0, 1), weight=1)
        self.ent_age = ctk.CTkEntry(ligne_age_sexe, placeholder_text="Âge", **style)
        self.ent_age.grid(row=0, column=0, padx=4, pady=4, sticky="ew")
        self.combo_sexe = ctk.CTkComboBox(
            ligne_age_sexe, values=["Non précisé", "Femme", "Homme", "Autre"],
            border_color=COLORS["border"], button_color=COLORS["primary"],
            text_color=COLORS["text"],
        )
        self.combo_sexe.set("Non précisé")
        self.combo_sexe.grid(row=0, column=1, padx=4, pady=4, sticky="ew")
        self.ent_tel = ctk.CTkEntry(gauche, placeholder_text="Contact / téléphone", **style)
        self.ent_tel.grid(row=3, column=0, padx=12, pady=4, sticky="ew")
        self.txt_antecedents = ctk.CTkTextbox(
            gauche, height=62, wrap="word", fg_color=COLORS["surface_soft"],
            text_color=COLORS["text"], border_color=COLORS["border"], border_width=1,
        )
        self.txt_antecedents.grid(row=4, column=0, padx=12, pady=4, sticky="ew")
        self.btn_ajouter = ctk.CTkButton(
            gauche, text="＋ Enregistrer le patient", command=self._enregistrer_patient,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"], height=36,
        )
        self.btn_ajouter.grid(row=5, column=0, padx=12, pady=(6, 8), sticky="ew")
        self.ent_recherche = ctk.CTkEntry(gauche, placeholder_text="Rechercher un patient…", **style)
        self.ent_recherche.grid(row=6, column=0, padx=12, pady=4, sticky="ew")
        self.ent_recherche.bind("<KeyRelease>", lambda _event: self.rafraichir_patients())
        self.liste_patients_frame = ctk.CTkFrame(gauche, fg_color="transparent")
        self.liste_patients_frame.grid(row=7, column=0, padx=8, pady=4, sticky="ew")
        self.liste_patients_frame.grid_columnconfigure(0, weight=1)
        self.lbl_patient_actif = ctk.CTkLabel(
            gauche, text="Patient sélectionné : Aucun", text_color=COLORS["primary_dark"],
            fg_color=COLORS["accent"], corner_radius=8, anchor="w", wraplength=420,
        )
        self.lbl_patient_actif.grid(row=8, column=0, padx=12, pady=(6, 4), sticky="ew")
        actions_patient = ctk.CTkFrame(gauche, fg_color="transparent")
        actions_patient.grid(row=9, column=0, padx=8, pady=2, sticky="ew")
        actions_patient.grid_columnconfigure((0, 1), weight=1)
        ctk.CTkButton(
            actions_patient, text="Modifier l’identité", command=self._ouvrir_modification_patient,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
        ).grid(row=0, column=0, padx=4, sticky="ew")
        ctk.CTkButton(
            actions_patient, text="Supprimer patient", command=self._supprimer_patient,
            fg_color=COLORS["danger"], hover_color="#873D38",
        ).grid(row=0, column=1, padx=4, sticky="ew")

        ctk.CTkLabel(
            gauche, text="Nouvelle consultation", text_color=COLORS["text"],
            font=ctk.CTkFont(size=15, weight="bold"),
        ).grid(row=10, column=0, padx=12, pady=(12, 4), sticky="w")
        self.ent_motif = ctk.CTkEntry(gauche, placeholder_text="Motif de consultation *", **style)
        self.ent_motif.grid(row=11, column=0, padx=12, pady=4, sticky="ew")
        self.ent_date_rappel = ctk.CTkEntry(
            gauche, placeholder_text="Date de rappel (AAAA-MM-JJ, facultative)", **style,
        )
        self.ent_date_rappel.grid(row=12, column=0, padx=12, pady=4, sticky="ew")
        ctk.CTkLabel(
            gauche, text="Notes d’évolution des symptômes / observations",
            text_color=COLORS["text"], anchor="w",
        ).grid(row=13, column=0, padx=12, pady=(4, 0), sticky="w")
        self.txt_notes_consultation = ctk.CTkTextbox(
            gauche, height=64, wrap="word", fg_color=COLORS["surface_soft"],
            text_color=COLORS["text"], border_color=COLORS["border"], border_width=1,
        )
        self.txt_notes_consultation.grid(row=14, column=0, padx=12, pady=4, sticky="ew")
        ctk.CTkButton(
            gauche, text="＋ Enregistrer la consultation", command=self._ajouter_consultation,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
        ).grid(row=15, column=0, padx=12, pady=4, sticky="ew")
        ctk.CTkLabel(
            gauche, text="Consultations du patient", text_color=COLORS["text"],
            font=ctk.CTkFont(size=14, weight="bold"),
        ).grid(row=16, column=0, padx=12, pady=(10, 4), sticky="w")
        self.liste_consultations_frame = ctk.CTkFrame(gauche, fg_color="transparent")
        self.liste_consultations_frame.grid(row=17, column=0, padx=8, pady=(0, 12), sticky="ew")
        self.liste_consultations_frame.grid_columnconfigure(0, weight=1)

        barre_titre = ctk.CTkFrame(droite, fg_color="transparent")
        barre_titre.grid(row=0, column=0, padx=12, pady=(12, 4), sticky="ew")
        barre_titre.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            barre_titre, text="Ordonnances et sauvegardes", text_color=COLORS["text"],
            font=ctk.CTkFont(size=18, weight="bold"),
        ).grid(row=0, column=0, sticky="w")
        ctk.CTkButton(
            barre_titre, text="Sauvegarder / Exporter", width=170,
            command=self._exporter_donnees, fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
        ).grid(row=0, column=1, padx=(6, 0))
        self.lbl_maladie_active = ctk.CTkLabel(
            droite, text="Aucune affection active — sélectionnez une fiche anatomique.",
            anchor="w", wraplength=480, text_color=COLORS["text"],
        )
        self.lbl_maladie_active.grid(row=1, column=0, padx=14, pady=(4, 6), sticky="ew")
        ctk.CTkLabel(
            droite, text="Traitement / soin à enregistrer (à valider par un professionnel) :",
            text_color=COLORS["text"], font=ctk.CTkFont(size=14, weight="bold"),
        ).grid(row=2, column=0, padx=14, pady=(4, 2), sticky="w")
        self.txt_prescriptions = ctk.CTkTextbox(
            droite, height=120, wrap="word", fg_color=COLORS["surface_soft"],
            border_color=COLORS["border"], border_width=1,
            text_color=COLORS["text"], corner_radius=10,
        )
        self.txt_prescriptions.grid(row=3, column=0, padx=14, pady=4, sticky="ew")
        ligne_modeles = ctk.CTkFrame(droite, fg_color="transparent")
        ligne_modeles.grid(row=4, column=0, padx=12, pady=3, sticky="ew")
        ligne_modeles.grid_columnconfigure(0, weight=1)
        self.combo_modele = ctk.CTkComboBox(
            ligne_modeles,
            values=["Soin de la fiche sélectionnée", "Suivi et observation", "Orientation vers un professionnel"],
            text_color=COLORS["text"], border_color=COLORS["border"],
        )
        self.combo_modele.set("Soin de la fiche sélectionnée")
        self.combo_modele.grid(row=0, column=0, padx=3, sticky="ew")
        ctk.CTkButton(
            ligne_modeles, text="Appliquer le modèle", command=self._appliquer_modele,
            fg_color=COLORS["accent"], hover_color="#B9D2C1",
            text_color=COLORS["primary_dark"],
        ).grid(row=0, column=1, padx=3)
        ctk.CTkButton(
            droite, text="✓ Générer et enregistrer l’ordonnance",
            command=self._generer_ordonnance, fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"], height=38,
        ).grid(row=5, column=0, padx=14, pady=6, sticky="ew")
        self.lbl_statut_ord = ctk.CTkLabel(
            droite, text="", text_color=COLORS["text"], wraplength=480,
        )
        self.lbl_statut_ord.grid(row=6, column=0, padx=14, pady=(0, 4), sticky="w")
        ctk.CTkLabel(
            droite, text="Ordonnances enregistrées (patient sélectionné)",
            text_color=COLORS["text"], font=ctk.CTkFont(size=14, weight="bold"),
        ).grid(row=7, column=0, padx=14, pady=(6, 2), sticky="w")
        self.liste_ordonnances_frame = ctk.CTkScrollableFrame(
            droite, height=260, fg_color=COLORS["surface_soft"], corner_radius=10,
        )
        self.liste_ordonnances_frame.grid(row=8, column=0, padx=12, pady=(2, 8), sticky="nsew")
        self.liste_ordonnances_frame.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            droite,
            text=f"Sauvegarde automatique locale : {DOSSIER_SAUVEGARDES}",
            text_color=COLORS["muted"], wraplength=480, anchor="w",
        ).grid(row=9, column=0, padx=14, pady=(0, 10), sticky="ew")

    def _enregistrer_patient(self):
        sexe = self.combo_sexe.get()
        if sexe == "Non précisé":
            sexe = ""
        patient_id, message = ajouter_patient(
            nom_complet=self.ent_nom.get(), prenom=self.ent_prenom.get(),
            sexe=sexe, age=self.ent_age.get(), telephone=self.ent_tel.get(),
            antecedents_allergies=self.txt_antecedents.get("1.0", "end").strip(),
        )
        self.lbl_statut_ord.configure(text=message)
        if patient_id:
            sauvegarde_locale_automatique()
            for entry in (self.ent_prenom, self.ent_nom, self.ent_age, self.ent_tel):
                entry.delete(0, "end")
            self.txt_antecedents.delete("1.0", "end")
            self.combo_sexe.set("Non précisé")
            self.rafraichir_patients(selectionner_id=patient_id)

    def rafraichir_patients(self, selectionner_id=None):
        self.patients = lister_patients(self.ent_recherche.get())
        for widget in self.liste_patients_frame.winfo_children():
            widget.destroy()
        if not self.patients:
            ctk.CTkLabel(
                self.liste_patients_frame, text="Aucun patient enregistré.",
                text_color=COLORS["muted"],
            ).grid(row=0, column=0, padx=5, pady=5, sticky="w")
            self.patient_selectionne = None
            self.lbl_patient_actif.configure(text="Patient sélectionné : Aucun")
            self.rafraichir_consultations()
            self.rafraichir_ordonnances()
            return
        for index, patient in enumerate(self.patients):
            age = f" · {patient['age']} ans" if patient["age"] is not None else ""
            bouton = ctk.CTkButton(
                self.liste_patients_frame,
                text=f"{patient['nom_affichage']}{age} · {patient['telephone'] or 'Sans contact'}",
                anchor="w", fg_color=COLORS["surface"], text_color=COLORS["text"],
                hover_color=COLORS["accent"], border_width=1, border_color=COLORS["border"],
                command=lambda p=patient: self._selectionner_patient(p),
            )
            bouton.grid(row=index, column=0, padx=3, pady=2, sticky="ew")
        cible = None
        if selectionner_id is not None:
            cible = next((p for p in self.patients if p["id"] == selectionner_id), None)
        elif self.patient_selectionne:
            cible = next((p for p in self.patients if p["id"] == self.patient_selectionne["id"]), None)
        self._selectionner_patient(cible or self.patients[0])

    def selectionner_patient_par_id(self, patient_id):
        patient = next((p for p in lister_patients() if p["id"] == patient_id), None)
        if patient:
            self.ent_recherche.delete(0, "end")
            self.ent_recherche.insert(0, patient["nom_affichage"])
            self.rafraichir_patients(selectionner_id=patient_id)

    def _selectionner_patient(self, patient):
        self.patient_selectionne = patient
        age = f" · {patient['age']} ans" if patient["age"] is not None else ""
        sexe = f" · {patient['sexe']}" if patient["sexe"] else ""
        contact = f" · {patient['telephone']}" if patient["telephone"] else ""
        self.lbl_patient_actif.configure(
            text=f"Patient sélectionné : {patient['nom_affichage']}{age}{sexe}{contact}"
        )
        self.rafraichir_consultations()
        self.rafraichir_ordonnances()

    def _ouvrir_modification_patient(self):
        patient = self.patient_selectionne
        if not patient:
            messagebox.showinfo("Patient", "Sélectionnez d’abord un patient.", parent=self)
            return
        fenetre = ctk.CTkToplevel(self)
        fenetre.title("Modifier l’identité du patient")
        fenetre.geometry("480x560")
        fenetre.transient(self.winfo_toplevel())
        fenetre.grab_set()
        fenetre.grid_columnconfigure(0, weight=1)
        style = {"fg_color": COLORS["surface_soft"], "text_color": COLORS["text"]}
        champs = {}
        for index, (cle, etiquette, valeur) in enumerate((
            ("prenom", "Prénom", patient["prenom"]),
            ("nom", "Nom *", patient["nom_complet"]),
            ("age", "Âge", patient["age"] or ""),
            ("telephone", "Contact / téléphone", patient["telephone"]),
        )):
            ctk.CTkLabel(fenetre, text=etiquette, text_color=COLORS["text"]).grid(
                row=index * 2, column=0, padx=18, pady=(10, 2), sticky="w"
            )
            champ = ctk.CTkEntry(fenetre, **style)
            champ.insert(0, str(valeur))
            champ.grid(row=index * 2 + 1, column=0, padx=18, sticky="ew")
            champs[cle] = champ
        ctk.CTkLabel(fenetre, text="Sexe", text_color=COLORS["text"]).grid(
            row=8, column=0, padx=18, pady=(10, 2), sticky="w"
        )
        sexe = ctk.CTkComboBox(
            fenetre, values=["Non précisé", "Femme", "Homme", "Autre"],
            text_color=COLORS["text"],
        )
        sexe.set(patient["sexe"] or "Non précisé")
        sexe.grid(row=9, column=0, padx=18, sticky="ew")
        ctk.CTkLabel(fenetre, text="Antécédents et allergies", text_color=COLORS["text"]).grid(
            row=10, column=0, padx=18, pady=(10, 2), sticky="w"
        )
        antecedents = ctk.CTkTextbox(fenetre, height=80, **style)
        antecedents.insert("1.0", patient["antecedents_allergies"])
        antecedents.grid(row=11, column=0, padx=18, sticky="ew")

        def enregistrer():
            if not messagebox.askyesno(
                "Confirmer la modification",
                "Enregistrer les modifications de l’identité et du dossier patient ?",
                parent=fenetre,
            ):
                return
            sexe_value = "" if sexe.get() == "Non précisé" else sexe.get()
            ok, message = modifier_patient(
                patient["id"], champs["nom"].get(), champs["prenom"].get(),
                sexe_value, champs["age"].get(), champs["telephone"].get(),
                antecedents.get("1.0", "end").strip(), patient["notes"],
            )
            if not ok:
                messagebox.showerror("Modification impossible", message, parent=fenetre)
                return
            sauvegarde_locale_automatique()
            fenetre.destroy()
            self.lbl_statut_ord.configure(text=message)
            self.rafraichir_patients(selectionner_id=patient["id"])

        ctk.CTkButton(
            fenetre, text="Enregistrer les modifications", command=enregistrer,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
        ).grid(row=12, column=0, padx=18, pady=16, sticky="ew")

    def _supprimer_patient(self):
        patient = self.patient_selectionne
        if not patient:
            return
        confirme = messagebox.askyesno(
            "Confirmer la suppression",
            f"Supprimer {patient['nom_affichage']} ainsi que ses consultations et ordonnances ? Cette action est irréversible.",
            parent=self,
        )
        if not confirme:
            return
        supprimer_patient(patient["id"])
        sauvegarde_locale_automatique()
        self.patient_selectionne = None
        self.lbl_statut_ord.configure(text="Patient et données associées supprimés.")
        self.rafraichir_patients()

    def _ajouter_consultation(self):
        if not self.patient_selectionne:
            messagebox.showinfo("Consultation", "Sélectionnez d’abord un patient.", parent=self)
            return
        consultation_id, message = ajouter_consultation(
            self.patient_selectionne["id"], self.ent_motif.get(),
            self.txt_notes_consultation.get("1.0", "end").strip(),
            self.ent_date_rappel.get(),
        )
        self.lbl_statut_ord.configure(text=message)
        if consultation_id:
            sauvegarde_locale_automatique()
            self.ent_motif.delete(0, "end")
            self.ent_date_rappel.delete(0, "end")
            self.txt_notes_consultation.delete("1.0", "end")
            self.rafraichir_consultations()

    def rafraichir_consultations(self):
        if not hasattr(self, "liste_consultations_frame"):
            return
        for widget in self.liste_consultations_frame.winfo_children():
            widget.destroy()
        patient = self.patient_selectionne
        consultations = lister_consultations(patient["id"]) if patient else []
        if not consultations:
            ctk.CTkLabel(
                self.liste_consultations_frame, text="Aucune consultation enregistrée.",
                text_color=COLORS["muted"],
            ).grid(row=0, column=0, sticky="w", padx=4, pady=4)
            return
        for index, consultation in enumerate(consultations):
            ligne = ctk.CTkFrame(
                self.liste_consultations_frame, fg_color=COLORS["surface_soft"], corner_radius=8,
            )
            ligne.grid(row=index, column=0, padx=3, pady=3, sticky="ew")
            ligne.grid_columnconfigure(0, weight=1)
            ctk.CTkLabel(
                ligne,
                text=(
                    f"{consultation['date_creation']} · {consultation['motif']}"
                    + (f"\nRappel : {consultation['date_rappel']}" if consultation["date_rappel"] else "")
                    + (f"\nÉvolution : {consultation['notes']}" if consultation["notes"] else "")
                ),
                text_color=COLORS["text"], anchor="w", wraplength=260,
            ).grid(row=0, column=0, padx=6, pady=5, sticky="w")
            ctk.CTkButton(
                ligne, text="Imprimer", width=66,
                command=lambda c=consultation: self._imprimer_consultation(c),
                fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
            ).grid(row=0, column=1, padx=2)
            ctk.CTkButton(
                ligne, text="Supprimer", width=72,
                command=lambda c=consultation: self._supprimer_consultation(c),
                fg_color=COLORS["danger"], hover_color="#873D38",
            ).grid(row=0, column=2, padx=(2, 5))

    def _supprimer_consultation(self, consultation):
        if not messagebox.askyesno(
            "Confirmer la suppression",
            f"Supprimer la consultation « {consultation['motif']} » ?",
            parent=self,
        ):
            return
        supprimer_consultation(consultation["id"])
        sauvegarde_locale_automatique()
        self.rafraichir_consultations()
        self.lbl_statut_ord.configure(text="Consultation supprimée.")

    def _imprimer_consultation(self, consultation):
        patient = self.patient_selectionne or {}
        contenu = (
            "YESHOUA RAPHA — FICHE DE SUIVI\n\n"
            f"Patient : {patient.get('nom_affichage', 'Non précisé')}\n"
            f"Date : {consultation['date_creation']}\n"
            f"Motif : {consultation['motif']}\n\n"
            f"Notes d’évolution :\n{consultation['notes'] or 'Aucune note'}\n"
            f"Rappel : {consultation['date_rappel'] or 'Non planifié'}\n"
        )
        ok, message = imprimer_texte(contenu, f"suivi_{consultation['id']}")
        self.lbl_statut_ord.configure(text=message)

    def _generer_ordonnance(self):
        if not self.patient_selectionne:
            self.lbl_statut_ord.configure(text="Sélectionnez ou enregistrez d’abord un patient.")
            return
        if not self.maladie_courante:
            self.lbl_statut_ord.configure(text="Sélectionnez d’abord une affection dans Anatomie.")
            return
        result, message = creer_ordonnance(
            self.patient_selectionne["id"], self.maladie_courante["id"],
            self.txt_prescriptions.get("1.0", "end").strip(),
        )
        self.lbl_statut_ord.configure(text=message)
        if result:
            sauvegarde_locale_automatique()
            self.rafraichir_ordonnances()

    def _appliquer_modele(self):
        modele = self.combo_modele.get()
        if modele == "Soin de la fiche sélectionnée":
            contenu = self.maladie_courante["traitement_ordonne"] if self.maladie_courante else "Sélectionnez une fiche anatomique pour charger son soin."
        elif modele == "Suivi et observation":
            contenu = (
                "Conseil de suivi : noter l’évolution des symptômes et les soins déjà utilisés.\n"
                "Recontacter le patient à la date de rappel convenue.\n"
                "Faire valider toute conduite thérapeutique par un professionnel de santé."
            )
        else:
            contenu = (
                "Orientation : demander l’avis d’un professionnel de santé qualifié.\n"
                "En cas de signe d’urgence ou d’aggravation, contacter sans délai les services d’urgence locaux."
            )
        self.txt_prescriptions.delete("1.0", "end")
        self.txt_prescriptions.insert("1.0", contenu)

    def _verifier_rappels(self):
        rappels = [r for r in lister_rappels_echus() if r["id"] not in self._rappels_signales]
        if rappels:
            resume = "\n".join(
                f"• {r['date_rappel']} — {r['patient_nom']} : {r['motif']}"
                for r in rappels[:12]
            )
            self._rappels_signales.update(r["id"] for r in rappels)
            messagebox.showinfo("Rappels de suivi", resume, parent=self)
        self.after(60000, self._verifier_rappels)

    def rafraichir_ordonnances(self):
        if not hasattr(self, "liste_ordonnances_frame"):
            return
        for widget in self.liste_ordonnances_frame.winfo_children():
            widget.destroy()
        ordonnances = lister_ordonnances()
        patient_id = self.patient_selectionne["id"] if self.patient_selectionne else None
        ordonnances = [o for o in ordonnances if patient_id and o["patient_id"] == patient_id]
        if not ordonnances:
            ctk.CTkLabel(
                self.liste_ordonnances_frame, text="Aucune ordonnance pour ce patient.",
                text_color=COLORS["muted"],
            ).grid(row=0, column=0, padx=6, pady=6, sticky="w")
            return
        for index, ordonnance in enumerate(ordonnances):
            ligne = ctk.CTkFrame(
                self.liste_ordonnances_frame, fg_color=COLORS["surface"], corner_radius=8,
            )
            ligne.grid(row=index, column=0, padx=3, pady=3, sticky="ew")
            ligne.grid_columnconfigure(0, weight=1)
            ctk.CTkLabel(
                ligne,
                text=f"#{ordonnance['id']} · {ordonnance['date_creation']}\n{ordonnance['nom_maladie']}",
                text_color=COLORS["text"], anchor="w", justify="left", wraplength=260,
            ).grid(row=0, column=0, padx=6, pady=5, sticky="w")
            ctk.CTkButton(
                ligne, text="Imprimer", width=66,
                command=lambda o=ordonnance: self._imprimer_ordonnance(o),
                fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
            ).grid(row=0, column=1, padx=2)
            ctk.CTkButton(
                ligne, text="Supprimer", width=72,
                command=lambda o=ordonnance: self._supprimer_ordonnance(o),
                fg_color=COLORS["danger"], hover_color="#873D38",
            ).grid(row=0, column=2, padx=(2, 5))

    def _imprimer_ordonnance(self, ordonnance):
        ok, message = imprimer_ordonnance(ordonnance["id"])
        self.lbl_statut_ord.configure(text=message)

    def _supprimer_ordonnance(self, ordonnance):
        if not messagebox.askyesno(
            "Confirmer la suppression",
            f"Supprimer l’ordonnance #{ordonnance['id']} ({ordonnance['nom_maladie']}) ?",
            parent=self,
        ):
            return
        supprimer_ordonnance(ordonnance["id"])
        sauvegarde_locale_automatique()
        self.rafraichir_ordonnances()
        self.lbl_statut_ord.configure(text="Ordonnance supprimée.")

    def _exporter_donnees(self):
        destination = filedialog.asksaveasfilename(
            parent=self, title="Exporter les données Yeshoua Rapha",
            initialfile="yeshoua_rapha_export.zip", defaultextension=".zip",
            filetypes=[("Archive ZIP (base + documents)", "*.zip")],
        )
        if not destination:
            return
        try:
            chemin = exporter_donnees(destination)
        except (OSError, ValueError) as exc:
            messagebox.showerror("Export impossible", str(exc), parent=self)
            return
        self.lbl_statut_ord.configure(text=f"Export terminé : {chemin}")
