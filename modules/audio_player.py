from modules.spirituel import arreter_narrateur, lire_texte_narrateur


def arreter_audio():
    arreter_narrateur()


class AudioPlayer:
    def __init__(self):
        self._mode = None

    def lire(self, texte_narrateur=None):
        self.arreter()
        if texte_narrateur and texte_narrateur.strip():
            lire_texte_narrateur(texte_narrateur)
            self._mode = "narrateur"
            return True, "Lecture automatique par le narrateur..."

        return False, "Aucun contenu audio ou texte à lire."

    def basculer_pause(self):
        return "La pause n’est pas disponible pour le narrateur."

    def arreter(self):
        arreter_narrateur()
        self._mode = None
        return "Lecture arrêtée."