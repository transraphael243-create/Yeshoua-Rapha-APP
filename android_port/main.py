"""Interface Android native en Kivy, réutilisant les modules métier partagés."""

from datetime import datetime
from pathlib import Path
import traceback

from kivy.app import App
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.screenmanager import Screen, ScreenManager, NoTransition
from kivy.uix.scrollview import ScrollView
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput
from kivy.utils import get_color_from_hex
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle

from modules.anatomie import (
    lister_categories,
    lister_maladies_par_categorie,
    rechercher_maladies,
)
from modules.bible import basculer_favori, enregistrer_fiche, lister_fiches
from modules.chants import enregistrer_chant, lister_chants
from modules.database import AUDIO_DIR, DB_PATH, init_db
from modules.maladies.liste_maladies import synchroniser_liste_maladies
from modules.ordonnance import creer_ordonnance, lister_ordonnances
from modules.parametres import charger_parametres, enregistrer_parametres
from modules.patients import (
    ajouter_consultation,
    ajouter_patient,
    lister_consultations,
    lister_patients,
)
from modules.paths import APP_DATA_DIR, DATA_DIR, prepare_user_data
from modules.sauvegarde import (
    FICHIER_CHANTS,
    exporter_donnees,
    obtenir_statut_donnees,
    restaurer_donnees,
    sauvegarde_locale_automatique,
)


PAGES = (
    "Anatomie & Soins",
    "Patients & Ordonnances",
    "Fiche médicale",
    "La Bible",
    "Chants",
    "À propos",
    "Paramètres & Données",
)
VERT = get_color_from_hex("#23745B")
VERT_FONCE = get_color_from_hex("#173F34")
FOND = get_color_from_hex("#E4EBE5")
SURFACE = get_color_from_hex("#FAFBF8")
TEXTE = get_color_from_hex("#17352B")
MUTED = get_color_from_hex("#465A50")
ROUGE = get_color_from_hex("#A64F49")


class AndroidYeshouaRapha(App):
    title = "Yeshoua Rapha"

    def build(self):
        prepare_user_data()
        init_db()
        synchroniser_liste_maladies()
        sauvegarde_locale_automatique()
        self.preferences = charger_parametres()
        self.dark_mode = self.preferences["theme"] == "Dark"
        self.scale = self.preferences["echelle"] / 1.1
        self.patient_id = None
        self.patient = None
        Window.clearcolor = get_color_from_hex("#202522") if self.dark_mode else FOND

        racine = BoxLayout(orientation="vertical", spacing=dp(6), padding=(dp(10), dp(8)))
        racine.add_widget(Label(
            text="YESHOUA RAPHA", size_hint_y=None, height=dp(42),
            color=VERT_FONCE, bold=True, font_size=sp(22),
        ))
        barre = ScrollView(size_hint_y=None, height=dp(54), do_scroll_y=False)
        navigation = BoxLayout(orientation="horizontal", size_hint=(None, 1), spacing=dp(5))
        navigation.bind(minimum_width=navigation.setter("width"))
        for nom_page in PAGES:
            bouton = Button(
                text=nom_page, size_hint=(None, 1), width=dp(max(125, len(nom_page) * 8)),
                background_normal="", background_color=VERT, color=(1, 1, 1, 1),
                font_size=sp(13),
            )
            bouton.bind(on_release=lambda _btn, p=nom_page: self.ouvrir_page(p))
            navigation.add_widget(bouton)
        barre.add_widget(navigation)
        racine.add_widget(barre)

        self.manager = ScreenManager(transition=NoTransition())
        self.pages = {}
        for nom_page in PAGES:
            screen = Screen(name=nom_page)
            self.pages[nom_page] = screen
            self.manager.add_widget(screen)
        racine.add_widget(self.manager)
        self.ouvrir_page(PAGES[0])
        return racine

    def ouvrir_page(self, nom_page):
        self.manager.current = nom_page
        constructeur = {
            "Anatomie & Soins": self.page_anatomie,
            "Patients & Ordonnances": self.page_patients,
            "Fiche médicale": self.page_fiche_medicale,
            "La Bible": self.page_bible,
            "Chants": self.page_chants,
            "À propos": self.page_a_propos,
            "Paramètres & Données": self.page_parametres,
        }[nom_page]
        screen = self.pages[nom_page]
        screen.clear_widgets()
        screen.add_widget(constructeur())

    def conteneur_page(self, titre):
        texte_couleur = (0.92, 0.94, 0.92, 1) if self.dark_mode else TEXTE
        wrapper = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(6))
        wrapper.add_widget(Label(
            text=titre, size_hint_y=None, height=dp(38), color=texte_couleur,
            bold=True, font_size=sp(19 * self.scale), halign="left",
        ))
        scroll = ScrollView(do_scroll_x=False)
        contenu = BoxLayout(
            orientation="vertical", spacing=dp(8), padding=(dp(2), dp(4)),
            size_hint_y=None,
        )
        contenu.bind(minimum_height=contenu.setter("height"))
        scroll.add_widget(contenu)
        wrapper.add_widget(scroll)
        return wrapper, contenu

    def label(self, texte, *, height=None, color=None, font_size=15, bold=False):
        if color is None:
            color = (0.92, 0.94, 0.92, 1) if self.dark_mode else TEXTE
        widget = Label(
            text=str(texte), size_hint_y=None,
            height=dp(height) if height else dp(24),
            color=color, font_size=sp(font_size * self.scale), halign="left", valign="middle",
        )
        widget.bind(size=lambda obj, _size: setattr(obj, "text_size", (obj.width, None)))
        if height is None:
            widget.bind(texture_size=lambda obj, size: setattr(obj, "height", size[1] + dp(8)))
        return widget

    def champ(self, hint, *, multiline=False, height=46, text=""):
        return TextInput(
            hint_text=hint, text=text, multiline=multiline,
            size_hint_y=None, height=dp(height if not multiline else max(height, 100)),
            background_color=SURFACE, foreground_color=TEXTE,
            cursor_color=VERT, padding=(dp(10), dp(10)), font_size=sp(15 * self.scale),
        )

    def bouton(self, texte, callback, *, couleur=VERT, hauteur=46):
        button = Button(
            text=texte, size_hint_y=None, height=dp(hauteur),
            background_normal="", background_color=couleur,
            color=(1, 1, 1, 1), font_size=sp(14 * self.scale),
        )
        button.bind(on_release=lambda _btn: callback())
        return button

    def fiche_carte(self, contenu, *, couleur=None):
        if couleur is None:
            couleur = get_color_from_hex("#303832") if self.dark_mode else SURFACE
        card = BoxLayout(
            orientation="vertical", spacing=dp(5), padding=dp(10),
            size_hint_y=None, height=dp(45),
        )
        with card.canvas.before:
            Color(*couleur)
            fond = RoundedRectangle(pos=card.pos, size=card.size, radius=[dp(10)])
        card.bind(
            pos=lambda widget, value: setattr(fond, "pos", value),
            size=lambda widget, value: setattr(fond, "size", value),
        )
        card.bind(minimum_height=lambda obj, value: setattr(obj, "height", value + dp(20)))
        card.add_widget(self.label(contenu))
        return card

    def alerte(self, titre, message):
        label = self.label(message)
        scroll = ScrollView(do_scroll_x=False)
        scroll.add_widget(label)
        Popup(
            title=titre, content=scroll,
            size_hint=(0.9, 0.42), auto_dismiss=True,
        ).open()

    def page_anatomie(self):
        page, contenu = self.conteneur_page("Anatomie & Soins")
        categories = lister_categories()
        if categories:
            choix = Spinner(
                text="Choisir une zone anatomique", values=[c["nom"] for c in categories],
                size_hint_y=None, height=dp(46),
            )
            contenu.add_widget(choix)
            def charger_zone(nom):
                categorie = next((c for c in categories if c["nom"] == nom), None)
                if not categorie:
                    return
                afficher_maladies(lister_maladies_par_categorie(categorie["id"]))
            choix.bind(text=lambda _obj, nom: charger_zone(nom))
        recherche = self.champ("Rechercher maladie, symptôme ou zone")
        contenu.add_widget(recherche)
        liste = BoxLayout(orientation="vertical", spacing=dp(5), size_hint_y=None)
        liste.bind(minimum_height=liste.setter("height"))
        contenu.add_widget(liste)

        def afficher_maladies(maladies):
            liste.clear_widgets()
            for maladie in maladies:
                liste.add_widget(self.bouton(
                    f"{maladie['nom_maladie']} — {maladie['chemin_anatomique']}",
                    lambda m=maladie: afficher_detail(m), hauteur=52,
                ))
            if not maladies:
                liste.add_widget(self.label("Aucun résultat.", height=38, color=MUTED))

        def afficher_detail(maladie):
            texte = (
                f"{maladie['chemin_anatomique']}\n\nSymptômes : {maladie['symptomes']}\n\n"
                f"Orientation de soins : {maladie['traitement_ordonne']}\n\n"
                f"Précautions : {maladie['precautions']}\n\n"
                f"Signes d’alerte : {maladie.get('signes_alerte') or '—'}\n\n"
                f"{maladie['verset_reference']} — {maladie['verset_texte']}\n\n"
                f"Prière : {maladie['priere_texte']}"
            )
            self.alerte(maladie["nom_maladie"], texte)

        def chercher(*_args):
            terme = recherche.text.strip()
            afficher_maladies(rechercher_maladies(terme, limite=50) if terme else [])

        recherche.bind(text=chercher)
        if categories:
            charger_zone(categories[0]["nom"])
        return page

    def page_patients(self):
        page, contenu = self.conteneur_page("Patients & Ordonnances")
        contenu.add_widget(self.label("Nouveau patient", height=30, bold=True))
        champs = {
            "nom": self.champ("Nom complet *"),
            "prenom": self.champ("Prénom"),
            "age": self.champ("Âge", height=44),
            "telephone": self.champ("Téléphone"),
            "antecedents": self.champ("Antécédents et allergies", multiline=True, height=70),
        }
        for champ in champs.values():
            contenu.add_widget(champ)
        def ajouter():
            resultat, message = ajouter_patient(
                champs["nom"].text, champs["age"].text, champs["telephone"].text,
                antecedents_allergies=champs["antecedents"].text,
                prenom=champs["prenom"].text,
            )
            self.alerte("Patient", message)
            if resultat:
                self.patient_id = resultat
                self.patient = next((p for p in lister_patients() if p["id"] == resultat), None)
                self.rafraichir_patient_liste(liste_patients)
        contenu.add_widget(self.bouton("Enregistrer le patient", ajouter))
        contenu.add_widget(self.label("Patients enregistrés — toucher pour sélectionner", height=38, bold=True))
        liste_patients = BoxLayout(orientation="vertical", spacing=dp(4), size_hint_y=None)
        liste_patients.bind(minimum_height=liste_patients.setter("height"))
        contenu.add_widget(liste_patients)
        contenu.add_widget(self.label("Ordonnances", height=36, bold=True))
        for ordonnance in lister_ordonnances()[:30]:
            contenu.add_widget(self.fiche_carte(
                f"#{ordonnance['id']} · {ordonnance['patient_nom']} · {ordonnance['nom_maladie']}\n"
                f"{ordonnance['date_creation']}\n{ordonnance['prescriptions']}"
            ))
        contenu.add_widget(self.label("Créer une ordonnance pour le patient sélectionné", height=38))
        recherche = self.champ("Rechercher une affection pour l’ordonnance")
        contenu.add_widget(recherche)
        resultats = BoxLayout(orientation="vertical", spacing=dp(4), size_hint_y=None)
        resultats.bind(minimum_height=resultats.setter("height"))
        contenu.add_widget(resultats)
        def chercher(*_args):
            resultats.clear_widgets()
            for maladie in rechercher_maladies(recherche.text, limite=8) if recherche.text.strip() else []:
                def creer(m=maladie):
                    if not self.patient_id:
                        self.alerte("Patient requis", "Sélectionnez d’abord un patient.")
                        return
                    resultat, message = creer_ordonnance(self.patient_id, m["id"])
                    self.alerte("Ordonnance", message)
                    if resultat:
                        self.ouvrir_page("Patients & Ordonnances")
                resultats.add_widget(self.bouton(maladie["nom_maladie"], creer, hauteur=42))
        recherche.bind(text=chercher)
        self.rafraichir_patient_liste(liste_patients)
        return page

    def rafraichir_patient_liste(self, conteneur):
        conteneur.clear_widgets()
        for patient in lister_patients():
            selection = "✓ " if patient["id"] == self.patient_id else ""
            def choisir(p=patient):
                self.patient = p
                self.patient_id = p["id"]
                self.ouvrir_page("Patients & Ordonnances")
            conteneur.add_widget(self.bouton(
                f"{selection}{patient['nom_affichage']} · {patient['age'] or 'âge —'} · {patient['telephone']}",
                choisir, hauteur=44,
            ))

    def page_fiche_medicale(self):
        page, contenu = self.conteneur_page("Fiche médicale / suivi")
        if not self.patient_id:
            contenu.add_widget(self.label("Sélectionnez un patient dans Patients & Ordonnances.", color=MUTED))
            contenu.add_widget(self.bouton("Ouvrir les patients", lambda: self.ouvrir_page("Patients & Ordonnances")))
            return page
        patient = self.patient or next((p for p in lister_patients() if p["id"] == self.patient_id), None)
        if not patient:
            self.patient_id = None
            return page
        contenu.add_widget(self.fiche_carte(
            f"{patient['nom_affichage']} · {patient['age'] or 'Âge non précisé'}\n"
            f"Sexe : {patient['sexe'] or '—'} · Téléphone : {patient['telephone'] or '—'}\n"
            f"Antécédents / allergies : {patient['antecedents_allergies'] or '—'}\nNotes : {patient['notes'] or '—'}"
        ))
        contenu.add_widget(self.label("Ajouter une consultation", height=32, bold=True))
        motif = self.champ("Motif *")
        notes = self.champ("Notes", multiline=True, height=80)
        rappel = self.champ("Date de rappel AAAA-MM-JJ (facultatif)")
        contenu.add_widget(motif)
        contenu.add_widget(notes)
        contenu.add_widget(rappel)
        def enregistrer():
            resultat, message = ajouter_consultation(self.patient_id, motif.text, notes.text, rappel.text)
            self.alerte("Consultation", message)
            if resultat:
                self.ouvrir_page("Fiche médicale")
        contenu.add_widget(self.bouton("Enregistrer la consultation", enregistrer))
        contenu.add_widget(self.label("Historique", height=32, bold=True))
        for consultation in lister_consultations(self.patient_id):
            contenu.add_widget(self.fiche_carte(
                f"{consultation['date_creation']} · {consultation['motif']}\n"
                f"{consultation['notes'] or '—'}\nRappel : {consultation['date_rappel'] or 'aucun'}"
            ))
        return page

    def page_bible(self):
        page, contenu = self.conteneur_page("La Bible")
        recherche = self.champ("Rechercher un thème ou une référence")
        contenu.add_widget(recherche)
        favoris = {"actif": False}
        liste = BoxLayout(orientation="vertical", spacing=dp(5), size_hint_y=None)
        liste.bind(minimum_height=liste.setter("height"))
        contenu.add_widget(self.bouton("☆ Afficher / masquer les favoris", lambda: basculer_filtre()))
        contenu.add_widget(self.bouton("＋ Ajouter une fiche biblique", lambda: editer_fiche()))
        contenu.add_widget(liste)
        def editer_fiche(fiche=None):
            champs = [
                self.champ("Thème *", text=fiche["theme"] if fiche else ""),
                self.champ("Référence *", text=fiche["reference"] if fiche else ""),
                self.champ("Synthèse", multiline=True, height=75, text=fiche["synthese"] if fiche else ""),
                self.champ("Paroles / chants", multiline=True, height=75, text=fiche["paroles_chants"] if fiche else ""),
                self.champ("Conseils", multiline=True, height=75, text=fiche["conseils"] if fiche else ""),
            ]
            bloc = BoxLayout(orientation="vertical", spacing=dp(6), padding=dp(8))
            scroll = ScrollView()
            inputs = BoxLayout(orientation="vertical", spacing=dp(5), size_hint_y=None)
            inputs.bind(minimum_height=inputs.setter("height"))
            for champ in champs:
                inputs.add_widget(champ)
            scroll.add_widget(inputs)
            bloc.add_widget(scroll)
            popup = Popup(title="Fiche biblique", content=bloc, size_hint=(0.95, 0.9))
            bloc.add_widget(self.bouton("Enregistrer", lambda: sauver()))
            def sauver():
                resultat, message = enregistrer_fiche(
                    *(champ.text for champ in champs), fiche_id=fiche["id"] if fiche else None
                )
                popup.dismiss()
                self.alerte("La Bible", message)
                charger()
            popup.open()
        def basculer_filtre():
            favoris["actif"] = not favoris["actif"]
            charger()
        def charger(*_args):
            liste.clear_widgets()
            for fiche in lister_fiches(recherche.text, favoris["actif"]):
                bloc = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(54), spacing=dp(4))
                bloc.add_widget(self.bouton(
                    f"{fiche['theme']} · {fiche['reference']}",
                    lambda f=fiche: editer_fiche(f), hauteur=50,
                ))
                bloc.add_widget(self.bouton(
                    "★" if fiche["favori"] else "☆",
                    lambda f=fiche: (basculer_favori(f["id"]), charger()),
                    couleur=VERT_FONCE, hauteur=50,
                ))
                liste.add_widget(bloc)
                liste.add_widget(self.label(fiche["synthese"], color=MUTED))
        recherche.bind(text=charger)
        charger()
        return page

    def page_chants(self):
        page, contenu = self.conteneur_page("Chants")
        recherche = self.champ("Rechercher un numéro ou un titre")
        contenu.add_widget(recherche)
        contenu.add_widget(self.bouton("＋ Ajouter un chant", lambda: editer_chant()))
        liste = BoxLayout(orientation="vertical", spacing=dp(6), size_hint_y=None)
        liste.bind(minimum_height=liste.setter("height"))
        contenu.add_widget(liste)
        def editer_chant(chant=None):
            champs = [
                self.champ("Numéro", text=chant["numero"] if chant else ""),
                self.champ("Titre *", text=chant["titre"] if chant else ""),
                self.champ("Lien web (facultatif)", text=chant["lien"] if chant else ""),
                self.champ("Fichier audio (facultatif)", text=chant["audio"] if chant else ""),
                self.champ("Paroles *", multiline=True, height=140, text=chant["paroles"] if chant else ""),
            ]
            bloc = BoxLayout(orientation="vertical", spacing=dp(6), padding=dp(8))
            scroll = ScrollView()
            inputs = BoxLayout(orientation="vertical", spacing=dp(6), size_hint_y=None)
            inputs.bind(minimum_height=inputs.setter("height"))
            for champ in champs:
                inputs.add_widget(champ)
            scroll.add_widget(inputs)
            bloc.add_widget(scroll)
            popup = Popup(title="Chant", content=bloc, size_hint=(0.95, 0.9))
            def sauver():
                resultat, message = enregistrer_chant(
                    *(champ.text for champ in champs), chant_id=chant["id"] if chant else None
                )
                popup.dismiss()
                self.alerte("Chants", message)
                charger()
            bloc.add_widget(self.bouton("Enregistrer", sauver))
            popup.open()
        def charger(*_args):
            liste.clear_widgets()
            for chant in lister_chants(recherche.text):
                liste.add_widget(self.bouton(
                    f"{chant['numero']} · {chant['titre']}",
                    lambda c=chant: afficher_chant(c), hauteur=48,
                ))
        def afficher_chant(chant):
            contenu_chant = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(12))
            contenu_chant.add_widget(self.label(
                f"{chant['titre']}\n\n{chant['paroles']}\n\nAudio local réservé : {AUDIO_DIR}",
                color=TEXTE,
            ))
            popup = Popup(title=chant["titre"], content=contenu_chant, size_hint=(0.94, 0.85))
            contenu_chant.add_widget(self.bouton("Modifier", lambda: (popup.dismiss(), editer_chant(chant))))
            contenu_chant.add_widget(self.bouton("Fermer", popup.dismiss, couleur=VERT_FONCE))
            popup.open()
        recherche.bind(text=charger)
        charger()
        return page

    def page_a_propos(self):
        page, contenu = self.conteneur_page("À propos")
        contenu.add_widget(self.fiche_carte(
            "PHINE NTAMBUE\nConcepteur de Yeshoua Rapha\n\n"
            "Un espace dédié à l’accompagnement, au suivi des patients et au bien-être."
        ))
        contenu.add_widget(self.label(
            "Les informations de soins sont des repères d’accompagnement et ne remplacent pas un avis médical.",
            color=MUTED,
        ))
        return page

    def page_parametres(self):
        page, contenu = self.conteneur_page("Paramètres & Données")
        choix_theme = Spinner(
            text=self.preferences["theme"], values=("Light", "Dark", "System"),
            size_hint_y=None, height=dp(46),
        )
        contenu.add_widget(self.label("Thème", height=30, bold=True))
        contenu.add_widget(choix_theme)
        choix_echelle = Spinner(
            text=f"{round(self.preferences['echelle'] * 100)} %",
            values=("90 %", "100 %", "110 %", "120 %"),
            size_hint_y=None, height=dp(46),
        )
        contenu.add_widget(self.label("Échelle d’affichage", height=30, bold=True))
        contenu.add_widget(choix_echelle)
        def sauver_preferences(*_args):
            echelle = int(choix_echelle.text.replace(" %", "")) / 100
            self.preferences = enregistrer_parametres(theme=choix_theme.text, echelle=echelle)
            self.dark_mode = choix_theme.text == "Dark"
            self.scale = echelle / 1.1
            Window.clearcolor = get_color_from_hex("#202522") if self.dark_mode else FOND
            self.ouvrir_page("Paramètres & Données")
            self.alerte("Affichage", "Préférences enregistrées.")
        contenu.add_widget(self.bouton("Enregistrer l’affichage", sauver_preferences))
        contenu.add_widget(self.bouton("Créer une sauvegarde ZIP locale", self.exporter_sauvegarde))
        archives = sorted(Path(APP_DATA_DIR, "sauvegardes").glob("*.zip"), reverse=True)
        if archives:
            contenu.add_widget(self.label("Restaurer une archive locale", height=34, bold=True))
            choix_archive = Spinner(
                text=archives[0].name, values=[f.name for f in archives],
                size_hint_y=None, height=dp(46),
            )
            contenu.add_widget(choix_archive)
            contenu.add_widget(self.bouton(
                "Restaurer cette sauvegarde",
                lambda: confirmer_restauration(
                    Path(APP_DATA_DIR, "sauvegardes", choix_archive.text)
                ),
                couleur=ROUGE,
            ))
        contenu.add_widget(self.bouton("Actualiser le statut des données", lambda: self.actualiser_statut(zone_statut)))
        zone_statut = BoxLayout(orientation="vertical", spacing=dp(6), size_hint_y=None)
        zone_statut.bind(minimum_height=zone_statut.setter("height"))
        contenu.add_widget(zone_statut)
        contenu.add_widget(self.label(f"Données : {APP_DATA_DIR}\nBase : {DB_PATH}\nChants : {FICHIER_CHANTS}\nAudio réservé : {AUDIO_DIR}", color=MUTED))
        self.actualiser_statut(zone_statut)

        def confirmer_restauration(archive):
            bloc = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(10))
            bloc.add_widget(self.label(
                "Cette action remplacera les données locales de la sauvegarde. Continuer ?"
            ))
            popup = Popup(title="Confirmer la restauration", content=bloc, size_hint=(0.9, 0.4))
            bloc.add_widget(self.bouton("Annuler", popup.dismiss, couleur=VERT_FONCE))
            bloc.add_widget(self.bouton(
                "Restaurer", lambda: (popup.dismiss(), self.restaurer_sauvegarde(archive)),
                couleur=ROUGE,
            ))
            popup.open()

        return page

    def actualiser_statut(self, zone):
        zone.clear_widgets()
        status = obtenir_statut_donnees()
        zone.add_widget(self.label(f"Base SQLite : {'OK' if status['base_ok'] else status['integrite']}", height=30))
        zone.add_widget(self.label(f"Chants JSON : {'OK' if status['chants_ok'] else status['erreur']}", height=30))
        zone.add_widget(self.label("Éléments : " + " · ".join(
            f"{nom} {compte}" for nom, compte in status["counts"].items()
        ), color=MUTED))

    def exporter_sauvegarde(self):
        destination = Path(APP_DATA_DIR, "sauvegardes", f"yeshoua_rapha_{datetime.now():%Y%m%d_%H%M%S}.zip")
        try:
            exporter_donnees(destination)
        except Exception as exc:
            self.alerte("Export", exc)
            return
        self.alerte("Export terminé", f"Archive enregistrée dans le stockage privé de l’application :\n{destination}")
        self.ouvrir_page("Paramètres & Données")

    def restaurer_sauvegarde(self, archive):
        try:
            sauvegarde_locale_automatique()
            restaurer_donnees(archive)
            init_db()
            synchroniser_liste_maladies()
            self.patient_id = None
            self.patient = None
        except Exception as exc:
            self.alerte("Restauration impossible", exc)
            return
        self.alerte("Restauration", "Données restaurées. Les vues seront rechargées.")
        self.ouvrir_page("Paramètres & Données")


def main():
    try:
        AndroidYeshouaRapha().run()
    except Exception:
        traceback.print_exc()
        raise


if __name__ == "__main__":
    main()
