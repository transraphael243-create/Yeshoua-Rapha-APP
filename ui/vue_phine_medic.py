import re

import customtkinter as ctk

from ui.theme import COLORS


TEXTE_FOURNI_PAR_UTILISATEUR = r'''### 1 à 10 : Fièvre, paludisme léger, infections & fatigue générale

1. **Accès fébrile / paludisme léger (accompagnement traditionnel)**

- **Plantes** : feuilles d'*Artemisia annua*, *Nauclea latifolia* (kilundu / mbengu) ou *Morinda lucida* (nsumba).
- **Préparation** : porter **250 ml** d'eau à ébullition douce avec **1 cuillère à soupe** (environ 3–5 g) de feuilles séchées ou **2 cuillères à soupe** de feuilles fraîches ciselées pendant **8 à 10 min** à couvert. Filtrer et laisser tiédir.
- **Dosage & durée** : **1 tasse (200–250 ml)**, **2 fois par jour** pendant **3 à 5 jours** maximum en attendant/accompagnant un avis médical.
2. **Fatigue générale et baisse de tonus**

- **Plantes** : feuilles de *Moringa oleifera* (moringa / longwa) ou *Hibiscus sabdariffa* (ngai-ngai / bissap).
- **Préparation** : verser **250 ml** d'eau frémissante sur **1 cuillère à café bombée** (environ 2–3 g) de poudre de moringa ou **1 cuillère à soupe** de feuilles sèches/calices d'hibiscus. Couvrir **8 min**, filtrer.
- **Dosage & durée** : **1 tasse** le matin ou en début d'après-midi, **1 à 2 fois par jour** pendant **7 à 14 jours**.
3. **Courbatures fébriles**

- **Plantes** : *Cymbopogon citratus* (citronnelle / siki) et feuilles de papayer (*Carica papaya* / dipapayi).
- **Préparation** : faire mijoter **1 cuillère à soupe** de citronnelle coupée + **1 petite feuille** de papayer coupée (ou 1 c. à café sèche) dans **300 ml** d'eau pendant **8 min** à couvert. Filtrer.
- **Dosage & durée** : **1 tasse tiède**, **2 fois par jour** pendant **3 à 4 jours**.
4. **Frissons et refroidissement**

- **Plantes** : rhizome de *Zingiber officinale* (gingembre / tangawisi) et jus/rondelle de citron.
- **Préparation** : faire frémir **3 à 4 fines tranches** (ou **1 c. à café** râpée) de gingembre frais dans **250 ml** d'eau pendant **7 à 10 min**. Retirer du feu, ajouter **1 cuillère à café** de jus de citron tiédi, filtrer.
- **Dosage & durée** : **1 tasse chaude**, **1 à 3 fois par jour** pendant **3 à 5 jours**.
5. **Convalescence après maladie**

- **Plantes** : feuilles de moringa + sésame ou miel pur (si > 1 an).
- **Préparation** : incorporer **1 cuillère à café** de poudre de moringa et **1 cuillère à café** de graines de sésame grillées moulues dans **250 ml** de bouillie ou tisane tiède (ajouter **1 cuillère à café** de miel en fin de refroidissement).
- **Dosage & durée** : **1 portion/tasse par jour** pendant **1 à 2 semaines**.
6. **Grippe / état grippal léger**

- **Plantes** : citronnelle, *Ocimum gratissimum* (basilic africain / ndunda) et gingembre.
- **Préparation** : verser **300 ml** d'eau frémissante sur **1 c. à café** de gingembre râpé + **1 cuillère à soupe** de citronnelle + **3–4 feuilles** de basilic africain. Couvrir **10 min**, filtrer.
- **Dosage & durée** : **1 tasse tiède**, **2 à 3 fois par jour** pendant **4 à 5 jours**.
7. **Infections urinaires légères (inconfort)**

- **Plantes** : stigmates/barbes de maïs (*Zea mays*) ou feuilles d'avocatier (*Persea americana*).
- **Préparation** : faire bouillir doucement **1 cuillère à soupe** de barbes de maïs séchées (ou **2 feuilles** d'avocatier coupées) dans **250 ml** d'eau pendant **10 min** à couvert. Filtrer.
- **Dosage & durée** : **1 tasse**, **2 fois par jour** pendant **3 à 5 jours**, avec bonne hydratation en eau (consulter si brûlures, fièvre ou douleur lombaire).
8. **Œdèmes légers liés à la rétention d'eau**

- **Plantes** : feuilles de *Phyllanthus amarus* ou calices d'hibiscus non sucrés.
- **Préparation** : infuser **1 cuillère à café rase** de *Phyllanthus* séché (ou **1 cuillère à soupe** d'hibiscus) dans **250 ml** d'eau chaude pendant **10 min**, filtrer.
- **Dosage & durée** : **1 tasse**, **1 à 2 fois par jour** pendant **3 à 5 jours** (avis médical indispensable en cas d'œdèmes persistants ou de maladie rénale/cardiaque).
9. **Anémie légère / manque de fer (soutien nutritionnel)**

- **Plantes** : feuilles cuites de *Vernonia amygdalina* (ndole / mululu), amarante ou moringa.
- **Préparation** : cuire **1 poignée** de feuilles fraîches lavées à la vapeur ou à l'eau peu abondante pendant **5 à 8 min** (éviter de jeter tout le jus riche en minéraux, ou consommer en accompagnement de repas).
- **Dosage & durée** : **1 portion de légumes/feuilles par jour** pendant **2 à 4 semaines** (en complément d'un bilan et traitement médical si anémie avérée).
10. **Transpiration nocturne légère**

- **Plantes** : *Ocimum gratissimum* (basilic africain) ou sauge.
- **Préparation** : infuser **1 cuillère à soupe** de feuilles fraîches ciselées (ou **1 c. à café** de feuilles sèches) dans **250 ml** d'eau chaude pendant **8 à 10 min**, filtrer.
- **Dosage & durée** : **1 tasse tiède** environ **1 heure avant le coucher** pendant **5 à 7 jours**.

### 11 à 20 : Appétit, chaleur corporelle, douleurs, circulation & prévention

1. **Perte d'appétit**

- **Plantes** : feuilles de *Vernonia amygdalina* (en infusion légère) ou gingembre.
- **Préparation** : infuser **1 cuillère à café** de feuilles de *Vernonia* séchées (ou **2 tranches** de gingembre) dans **200 ml** d'eau chaude pendant **8 min**, filtrer.
- **Dosage & durée** : **1/2 à 1 tasse** **15 à 20 minutes avant les repas**, **1 à 2 fois par jour** pendant **4 à 6 jours**.
2. **Corps chaud / sensation d'échauffement**

- **Plantes** : feuilles de *Mangifera indica* (manguier) ou *Psidium guajava* (goyavier).
- **Préparation** : faire bouillir **1 poignée** de feuilles fraîches dans **1 à 2 litres** d'eau pendant **10 min**, filtrer et diluer dans l'eau du bain jusqu'à température tiède/agréable.
- **Dosage & durée** : **1 bain tiède de 10 à 15 min**, **1 fois par jour** pendant **3 à 4 jours**.
3. **Douleurs articulaires diffuses légères**

- **Plantes** : huile de palmiste/ricin ou macérat huileux de gingembre et piment doux.
- **Préparation** : faire tiédir **1 à 2 cuillères à soupe** d'huile (sans brûler ; si macérat maison, filtrer soigneusement tout résidu irritant).
- **Dosage & durée** : masser doucement la zone articulaire pendant **5 min**, **1 à 2 fois par jour** pendant **5 à 7 jours** (éviter toute plaie ou muqueuse).
4. **Sensation de lourdeur générale**

- **Plantes** : feuilles d'*Eucalyptus globulus* et citronnelle.
- **Préparation** : verser **1 litre** d'eau très chaude dans un bol/bassine avec **1 poignée** de feuilles d'eucalyptus et **1 tige** de citronnelle coupée.
- **Dosage & durée** : **1 inhalation de vapeur de 5 à 8 min** (tête couverte d'une serviette à distance raisonnable, yeux fermés), **1 fois par jour** pendant **3 jours** (repos au chaud 15 min après).
5. **Défenses naturelles (soutien quotidien)**

- **Plantes** : moringa, citron et gingembre.
- **Préparation** : infuser **1 c. à café** de moringa + **2 tranches** de gingembre dans **250 ml** d'eau chaude pendant **8 min**, filtrer et ajouter **1 cuillère à café** de jus de citron.
- **Dosage & durée** : **1 tasse le matin**, **3 à 5 jours par semaine** en cure ponctuelle.
6. **Fièvre légère chez l'adulte (en attendant un avis médical)**

- **Plantes** : *Nauclea latifolia* ou citronnelle.
- **Préparation** : décoction/infusion de **1 cuillère à soupe** de feuilles dans **250 ml** d'eau pendant **8 à 10 min** à couvert, filtrer et laisser tiédir.
- **Dosage & durée** : **1 tasse**, **2 fois par jour** pendant **48 heures maximum** sans amélioration avant consultation médicale.
7. **Sensation de faiblesse après effort**

- **Plantes** : feuilles de moringa + fruit local (banane mûre).
- **Préparation** : mélanger **1 cuillère à café** de poudre de moringa dans **200–250 ml** d'eau tiède, tisane ou bouillie légère, accompagnée d'une banane mûre.
- **Dosage & durée** : **1 prise après l'effort** ou le matin, **1 fois par jour** pendant **3 à 5 jours**.
8. **Mauvaise circulation périphérique légère**

- **Plantes** : huile de ricin (*Ricinus communis*) ou huile de palme tiède.
- **Préparation** : faire tiédir **1 cuillère à soupe** d'huile végétale au bain-marie.
- **Dosage & durée** : masser des extrémités vers le cœur pendant **5 à 8 min**, **1 fois par jour** pendant **5 à 7 jours**.
9. **Stress physique et surmenage**

- **Plantes** : citronnelle ou *Lippia multiflora* (thé de savane).
- **Préparation** : infuser **1 cuillère à soupe** de feuilles dans **250 ml** d'eau frémissante pendant **8 à 10 min** à couvert, filtrer.
- **Dosage & durée** : **1 tasse en fin d'après-midi ou soirée**, **1 à 2 fois par jour** pendant **5 à 7 jours**.
10. **Prévention des coups de froid en saison des pluies**

- **Plantes** : gingembre, citronnelle et clou de girofle (*Syzygium aromaticum*).
- **Préparation** : faire frémir **3 tranches** de gingembre + **1 c. à café** de citronnelle + **2 clous de girofle** dans **250 ml** d'eau pendant **7 à 8 min** à couvert, filtrer.
- **Dosage & durée** : **1 tasse chaude**, **1 fois par jour** les jours frais ou humides (éviter l'excès de clou de girofle).'''

TEXTE_DIGESTIF_FOURNI_PAR_UTILISATEUR = r'''### 21 à 30 : Estomac, gaz, indigestion, diarrhée, constipation & foie

1. **Brûlures d'estomac légères**

- **Plantes** : rhizome de *Zingiber officinale* (gingembre / tangawisi) doux ou gel d'*Aloe vera* purifié (usage interne très prudent).
- **Préparation** : infuser **2 fines tranches** (ou **1/2 cuillère à café** râpée) de gingembre dans **250 ml** d'eau chaude pendant **7 à 8 min**, filtrer et laisser tiédir.
- **Dosage & durée** : **1/2 à 1 tasse tiède** après le repas, **1 à 2 fois par jour** pendant **3 à 5 jours** (éviter le gingembre fort si l'acidité augmente).
2. **Ballonnements et gaz intestinaux**

- **Plantes** : *Cymbopogon citratus* (citronnelle / siki), feuilles de menthe ou graines de fenouil/anis.
- **Préparation** : verser **250 ml** d'eau frémissante sur **1 cuillère à soupe** de citronnelle coupée ou **1 cuillère à café** de graines de fenouil/anis légèrement écrasées (ou **5–6 feuilles** de menthe). Couvrir **8 à 10 min**, filtrer.
- **Dosage & durée** : **1 tasse tiède** après les repas principaux, **1 à 3 fois par jour** pendant **3 à 5 jours**.
3. **Indigestion après repas lourd**

- **Plantes** : feuilles de papayer (*Carica papaya* / dipapayi) ou gingembre.
- **Préparation** : infuser **1 petite feuille** de papayer coupée (ou **1/2 cuillère à café** sèche) ou **3 tranches** de gingembre dans **250 ml** d'eau chaude pendant **8 min**, filtrer.
- **Dosage & durée** : **1 tasse tiède** **20 à 30 min après le repas**, **1 à 2 fois par jour** pendant **2 à 3 jours**.
4. **Diarrhée légère non sanglante**

- **Plantes** : jeunes feuilles de *Psidium guajava* (goyavier / mupela) ou pulpe/poudre de fruit de baobab (*Adansonia digitata* / mbu).
- **Préparation** : faire bouillir doucement **5 à 7 jeunes feuilles** de goyavier (ou **1 cuillère à soupe** de feuilles sèches) dans **250 ml** d'eau pendant **8 à 10 min**, filtrer et laisser tiédir. (Alternative : **1 à 2 cuillères à café** de poudre de fruit de baobab diluée dans **200 ml** d'eau ou bouillie).
- **Dosage & durée** : **1 tasse tiède**, **2 à 3 fois par jour** pendant **2 jours maximum** sans amélioration, avec réhydratation régulière (eau propre / solution de réhydratation).
5. **Constipation légère**

- **Plantes / aliments** : papaye mûre, feuilles de *Corchorus olitorius* (lalo / matembele doux) ou légumes verts feuillus + eau.
- **Préparation** : préparer **1 portion** de feuilles de *Corchorus* ou légumes verts cuits à l'eau avec un peu d'huile végétale et consommer **1 portion** de papaye mûre dans la journée.
- **Dosage & durée** : **1 à 2 portions par jour** accompagnées de **1,5 à 2 litres** d'eau saine répartis dans la journée pendant **3 à 7 jours**.
6. **Spasmes abdominaux légers**

- **Plantes** : huile de ricin (*Ricinus communis*) ou huile de coco tiède.
- **Préparation** : faire tiédir **1 cuillère à soupe** d'huile végétale au bain-marie.
- **Dosage & durée** : masser doucement le ventre dans le sens des aiguilles d'une montre pendant **5 à 8 min**, **1 à 2 fois par jour** pendant **2 à 4 jours** (ne pas masser fort en cas de douleur aiguë).
7. **Vers intestinaux (usage traditionnel chez l'adulte)**

- **Plantes** : graines de papaye séchées écrasées ou décoction traditionnelle (avec grande prudence et avis médical).
- **Préparation** : écraser **1/2 à 1 cuillère à café** de graines de papaye séchées et mélanger à **1 cuillère à café** de miel ou de bouillie/jus.
- **Dosage & durée** : **1 prise le matin**, **1 à 3 jours** chez l'adulte uniquement après avis médical (à éviter pendant la grossesse, l'allaitement et chez les jeunes enfants ; privilégier un vermifuge médical confirmé).
8. **Nausées légères**

- **Plantes** : rhizome de *Zingiber officinale* (gingembre frais).
- **Préparation** : infuser **2 à 3 tranches** de gingembre frais dans **200 ml** d'eau chaude pendant **6 à 8 min**, filtrer et laisser tiédir.
- **Dosage & durée** : **1/2 à 1 tasse** bue lentement par petites gorgées, **1 à 3 fois par jour** pendant **2 à 3 jours**.
9. **Lourdeur hépatique / excès alimentaire**

- **Plantes** : feuilles d'artichaut, *Phyllanthus amarus* ou *Vernonia amygdalina* en tisane légère.
- **Préparation** : infuser **1 cuillère à café rase** de plante sèche dans **250 ml** d'eau chaude pendant **8 à 10 min**, filtrer.
- **Dosage & durée** : **1 tasse** avant ou après le repas principal, **1 à 2 fois par jour** pendant **4 à 7 jours** maximum en cure courte.
10. **Gargouillements intestinaux**

- **Plantes** : *Ocimum gratissimum* (basilic africain / ndunda) ou feuilles de menthe.
- **Préparation** : infuser **4 à 5 feuilles** fraîches ciselées (ou **1 cuillère à café** sèche) dans **250 ml** d'eau chaude pendant **8 min**, filtrer.
- **Dosage & durée** : **1 tasse tiède**, **1 à 2 fois par jour** pendant **2 à 4 jours**.

### 31 à 40 : Aigreurs, transit, digestion des graisses, crampes & hygiène intestinale

1. **Aigreurs d'estomac passagères**

- **Plantes / aliments** : eau tiède, gingembre très doux ou banane mûre/plantain bien cuit.
- **Préparation** : infuser **1 à 2 fines tranches** de gingembre dans **250 ml** d'eau tiède pendant **5 à 6 min** et filtrer, ou consommer **1 banane mûre**.
- **Dosage & durée** : **1 prise** après le repas ou lors de la gêne, **1 à 2 fois par jour** pendant **2 à 4 jours**.
2. **Transit irrégulier**

- **Plantes / aliments** : graines de sésame ou bouillie de maïs complet + légumes verts.
- **Préparation** : moudre légèrement **1 cuillère à café** de graines de sésame grillées et ajouter à **1 bol** de bouillie ou de plat de légumes.
- **Dosage & durée** : **1 fois par jour** pendant **5 à 7 jours** avec une hydratation suffisante.
3. **Sensation de ventre gonflé**

- **Plantes** : citronnelle et gingembre.
- **Préparation** : infuser **1 cuillère à soupe** de citronnelle coupée + **2 tranches** de gingembre dans **250 ml** d'eau chaude pendant **8 à 10 min**, filtrer.
- **Dosage & durée** : **1 tasse tiède** après le repas, **1 à 2 fois par jour** pendant **3 à 4 jours**.
4. **Irritation digestive légère**

- **Plantes** : jeunes feuilles de goyavier ou gombo (*Abelmoschus esculentus* / dongi-dongi) en soupe/décoction légère.
- **Préparation** : cuire doucement **3 à 4 gombos** coupés (ou **4 feuilles** de goyavier) dans **250 ml** d'eau pendant **8 min**, filtrer ou consommer en soupe légère.
- **Dosage & durée** : **1 bol/tasse tiède**, **1 à 2 fois par jour** pendant **2 à 4 jours**.
5. **Manque de bile / digestion des graisses difficile**

- **Plantes** : feuilles de *Vernonia amygdalina* ou romarin.
- **Préparation** : infuser **1 cuillère à café** de feuilles sèches (ou **1 petite branche** de romarin) dans **250 ml** d'eau chaude pendant **8 à 10 min**, filtrer.
- **Dosage & durée** : **1 tasse** **15 min avant** ou juste après un repas riche, **1 à 2 fois par jour** pendant **4 à 6 jours**.
6. **Crampe d'estomac légère**

- **Plantes** : camomille/citronnelle ou compresse tiède.
- **Préparation** : infuser **1 cuillère à soupe** de citronnelle ou camomille dans **250 ml** d'eau chaude pendant **8 min**, filtrer ; imbiber un linge propre d'eau tiède.
- **Dosage & durée** : **1 tasse tiède** à boire lentement et **1 compresse tiède** de **10 min** sur le creux de l'estomac, **1 à 2 fois par jour** pendant **2 à 3 jours**.
7. **Selles molles passagères**

- **Plantes / aliments** : feuilles de goyavier (*Psidium guajava*) + riz ou banane bien cuite.
- **Préparation** : faire bouillir **5 jeunes feuilles** de goyavier dans **250 ml** d'eau pendant **8 min**, filtrer et laisser tiédir.
- **Dosage & durée** : **1 tasse tiède**, **2 fois par jour** pendant **2 jours maximum** sans amélioration, en buvant de l'eau régulièrement.
8. **Fatigue digestive après voyage**

- **Plantes** : citronnelle, menthe et gingembre.
- **Préparation** : infuser **1 cuillère à café** de citronnelle + **4 feuilles** de menthe + **2 tranches** de gingembre dans **250 ml** d'eau chaude pendant **8 min**, filtrer.
- **Dosage & durée** : **1 tasse tiède** après le repas, **1 à 2 fois par jour** pendant **2 à 3 jours**.
9. **Démangeaisons anales légères (sans lésion grave)**

- **Plantes** : feuilles de goyavier (*Psidium guajava*) en décoction refroidie/tiède pour toilette externe.
- **Préparation** : faire bouillir **1 poignée** de feuilles de goyavier dans **500 ml** d'eau pendant **10 min**, filtrer et laisser tiédir.
- **Dosage & durée** : toilette externe douce **1 à 2 fois par jour** pendant **3 à 5 jours**, bien sécher sans frotter (consulter si saignement, douleur vive ou lésion).
10. **Soutien intestinal au quotidien**

- **Plantes / aliments** : légumes feuilles locaux, fruits frais, fibres douces et eau saine.
- **Préparation** : intégrer **1 portion** de légumes feuilles cuits et **1 fruit** frais local par jour, accompagnés d'eau propre.
- **Dosage & durée** : habitude quotidienne régulière, ajustée selon la tolérance.'''

TEXTE_FOURNI_PAR_UTILISATEUR += "\n\n" + TEXTE_DIGESTIF_FOURNI_PAR_UTILISATEUR

TEXTE_RESPIRATOIRE_PEAU_FOURNI_PAR_UTILISATEUR = r'''### 41 à 55 : Voies respiratoires, gorge, nez & sinus

1. **Toux sèche d'irritation**

- **Plantes** : gingembre (*Zingiber officinale*), citron et miel pur (si > 1 an).
- **Préparation** : infuser **3 fines tranches** de gingembre dans **250 ml** d'eau chaude pendant **8 min**, filtrer, puis ajouter **1 cuillère à café** de jus de citron et **1 cuillère à café** de miel lorsque la boisson est tiède.
- **Dosage & durée** : **1 tasse tiède**, **2 à 3 fois par jour** pendant **4 à 5 jours**.
2. **Toux grasse / encombrement bronchique léger**

- **Plantes** : feuilles d'*Eucalyptus globulus*, citronnelle (*Cymbopogon citratus*) ou *Ocimum gratissimum* (basilic africain / ndunda).
- **Préparation** : faire frémir **1 cuillère à soupe** de feuilles coupées (eucalyptus + citronnelle ou basilic) dans **250 ml** d'eau pendant **8 à 10 min** à couvert, filtrer.
- **Dosage & durée** : **1 tasse tiède**, **2 fois par jour** pendant **4 à 5 jours**, avec bonne hydratation.
3. **Mal de gorge / pharyngite légère**

- **Plantes** : feuilles de goyavier (*Psidium guajava* / mupela) ou eau tiède légèrement salée.
- **Préparation** : faire bouillir **5 à 7 feuilles** de goyavier dans **250 ml** d'eau pendant **8 min**, filtrer et laisser tiédir (ou dissoudre **1/2 cuillère à café** de sel fin dans **200 ml** d'eau tiède).
- **Dosage & durée** : gargarisme pendant **20 à 30 secondes** (à recracher sans avaler), **2 à 3 fois par jour** pendant **3 à 4 jours**.
4. **Enrouement / extinction de voix légère**

- **Plantes** : gingembre, citron et miel (si > 1 an).
- **Préparation** : infuser **2 à 3 tranches** de gingembre dans **250 ml** d'eau chaude pendant **8 min**, filtrer, ajouter **1 cuillère à café** de jus de citron et **1 cuillère à café** de miel tiédi.
- **Dosage & durée** : **1 tasse tiède**, **2 fois par jour** pendant **3 à 4 jours**, en limitant la parole prolongée.
5. **Nez bouché / rhume**

- **Plantes** : feuilles d'eucalyptus ou de citronnelle.
- **Préparation** : verser **1 litre** d'eau très chaude dans un récipient avec **1 poignée** de feuilles d'eucalyptus ou **2 tiges** de citronnelle coupées.
- **Dosage & durée** : **1 inhalation de vapeur de 5 à 8 min** (tête couverte d'un linge, yeux fermés, à distance raisonnable pour éviter toute brûlure), **1 à 2 fois par jour** pendant **3 à 4 jours**.
6. **Sinusite légère / pression frontale**

- **Plantes** : *Ocimum gratissimum* (basilic africain) ou eucalyptus + gingembre.
- **Préparation** : préparer une inhalation de vapeur chaude avec **1 poignée** de feuilles de basilic africain ou d'eucalyptus dans **1 litre** d'eau, et une tisane de **3 tranches** de gingembre dans **250 ml** d'eau (**8 min** d'infusion).
- **Dosage & durée** : **1 inhalation de 5 min** + **1 tasse de tisane**, **1 à 2 fois par jour** pendant **3 à 5 jours**.
7. **Éternuements liés à la poussière ou au froid**

- **Plantes** : citronnelle et gingembre.
- **Préparation** : infuser **1 cuillère à soupe** de citronnelle coupée + **2 tranches** de gingembre dans **250 ml** d'eau chaude pendant **8 min**, filtrer.
- **Dosage & durée** : **1 tasse chaude**, **1 à 2 fois par jour** pendant **3 à 4 jours**.
8. **Irritation de la gorge par l'air sec ou la fumée**

- **Plantes** : miel et citron (si > 1 an) ou gombo (*Abelmoschus esculentus*).
- **Préparation** : mélanger **1 cuillère à café** de miel et **1/2 cuillère à café** de jus de citron dans **200 ml** d'eau tiède (ou faire mijoter **3 gombos** coupés dans **250 ml** d'eau **8 min** et filtrer).
- **Dosage & durée** : **1 tasse tiède**, **1 à 2 fois par jour** pendant **3 à 4 jours**.
9. **Bronchite légère (en complément d'un suivi médical)**

- **Plantes** : eucalyptus, citronnelle et gingembre.
- **Préparation** : infuser **1 cuillère à café** d'eucalyptus + **1 cuillère à café** de citronnelle + **2 tranches** de gingembre dans **250 ml** d'eau chaude pendant **10 min** à couvert, filtrer.
- **Dosage & durée** : **1 tasse tiède**, **2 fois par jour** pendant **4 à 5 jours** en complément d'un avis médical.
10. **Respiration un peu gênée par sécrétions**

- **Plantes** : citronnelle, gingembre et eau chaude.
- **Préparation** : infuser **1 cuillère à soupe** de citronnelle + **3 tranches** de gingembre dans **250 ml** d'eau chaude pendant **8 à 10 min**, filtrer.
- **Dosage & durée** : **1 tasse tiède**, **2 fois par jour** pendant **3 à 4 jours**, avec hydratation régulière.
11. **Picotement de la gorge le matin**

- **Plantes** : feuilles de goyavier (*Psidium guajava*).
- **Préparation** : infuser/faire bouillir doucement **4 à 5 feuilles** de goyavier dans **200 ml** d'eau pendant **6 à 8 min**, filtrer et laisser tiédir.
- **Dosage & durée** : gargarisme doux (à recracher) ou **1/2 tasse tiède** le matin pendant **3 à 4 jours**.
12. **Refroidissement thoracique**

- **Plantes** : huile de palme douce ou de ricin + gingembre/citronnelle.
- **Préparation** : faire tiédir **1 cuillère à soupe** d'huile végétale ; préparer en parallèle **1 tasse** d'infusion de gingembre et citronnelle (**8 min**).
- **Dosage & durée** : friction douce du thorax pendant **5 min** le soir + **1 tasse tiède**, pendant **3 à 4 jours**.
13. **Sensation de nez sec**

- **Plantes** : vapeur d'eau douce ou citronnelle légère.
- **Préparation** : verser **500 ml** d'eau chaude (non bouillante) dans un bol avec **1 tige** de citronnelle coupée.
- **Dosage & durée** : **1 inhalation douce de 4 à 5 min** à distance confortable, **1 à 2 fois par jour** pendant **3 jours**.
14. **Gêne laryngée après chants ou prise de parole**

- **Plantes** : gingembre doux et citron/miel (si > 1 an).
- **Préparation** : infuser **2 tranches** de gingembre dans **250 ml** d'eau chaude pendant **7 min**, filtrer et laisser tiédir.
- **Dosage & durée** : **1 tasse tiède** après l'effort vocal, **1 à 2 fois par jour** pendant **2 à 3 jours**.
15. **Soutien respiratoire en saison fraîche**

- **Plantes** : citronnelle, gingembre et citron.
- **Préparation** : infuser **1 cuillère à café** de citronnelle + **2 tranches** de gingembre dans **250 ml** d'eau chaude pendant **8 min**, filtrer et ajouter **1 cuillère à café** de jus de citron.
- **Dosage & durée** : **1 tasse chaude** le matin ou le soir, **3 à 5 jours par semaine** en période fraîche.

### 56 à 60 : Peau & soins externes (début)

1. **Plaies superficielles et écorchures légères**

- **Plantes** : gel d'*Aloe vera* purifié ou huile de coco/beurre de karité (*Vitellaria paradoxa*) propre.
- **Préparation** : nettoyer d'abord la plaie à l'eau propre et au savon doux ; prélever **1 petite noisette** de gel d'*Aloe vera* ou d'huile/karité propre.
- **Dosage & durée** : appliquer en couche fine sur la zone propre, **1 à 2 fois par jour** pendant **3 à 5 jours** (surveiller l'absence de rougeur qui s'étend, chaleur ou pus).
2. **Brûlures thermiques légères du 1er degré**

- **Plantes** : gel d'*Aloe vera* purifié ou beurre de karité (*Vitellaria paradoxa*).
- **Préparation** : refroidir d'abord sous l'eau fraîche (ou compresse fraîche) pendant **10 à 15 min** ; prélever **1 petite noisette** de gel d'*Aloe vera* frais ou de karité propre.
- **Dosage & durée** : appliquer délicatement en couche fine **2 à 3 fois par jour** pendant **3 à 6 jours** (ne jamais appliquer de corps gras ou plante sur une brûlure grave, cloque étendue ou plaie ouverte).
3. **Démangeaisons cutanées / urticaire légère**

- **Plantes** : gel d'*Aloe vera* ou feuilles de neem (*Azadirachta indica*) / goyavier.
- **Préparation** : appliquer **1 fine couche** de gel d'*Aloe vera* ; ou faire bouillir **1 poignée** de feuilles de neem/goyavier dans **500 ml** d'eau pendant **10 min**, filtrer et laisser refroidir/tiédir.
- **Dosage & durée** : application locale ou compresse/lotion douce **1 à 2 fois par jour** pendant **3 à 5 jours**.
4. **Mycoses superficielles de la peau (pied d'athlète, taches)**

- **Plantes** : macérat/huile de neem, ail écrasé très dilué ou jus de citron dilué.
- **Préparation** : diluer **1 cuillère à café** de jus de citron (ou **1 gousse** d'ail écrasée infusée) dans **2 cuillères à soupe** d'eau ou d'huile végétale pour ne pas brûler la peau.
- **Dosage & durée** : appliquer sur peau propre et sèche **1 à 2 fois par jour** pendant **7 à 14 jours** (arrêter immédiatement si irritation ou brûlure).
5. **Boutons d'acné / imperfections légères**

- **Plantes** : gel d'*Aloe vera* ou miel pur.
- **Préparation** : laver le visage à l'eau tiède et au savon doux ; prélever **1 goutte/noisette** de gel d'*Aloe vera* ou de miel pur.
- **Dosage & durée** : appliquer en couche légère le soir (rincer après **15–20 min** si miel), **1 fois par jour** pendant **5 à 7 jours**.'''

TEXTE_FOURNI_PAR_UTILISATEUR += "\n\n" + TEXTE_RESPIRATOIRE_PEAU_FOURNI_PAR_UTILISATEUR

TEXTE_PEAU_MUSCLES_FOURNI_PAR_UTILISATEUR = r'''### 61 à 75 : Peau, cheveux, bouche & soins externes (suite)

1. **Peau sèche et gerçures (mains, pieds, lèvres)**

- **Plantes** : beurre de karité (*Vitellaria paradoxa*), huile de coco ou huile de palme.
- **Préparation** : faire ramollir légèrement **1 noisette** de beurre de karité (ou prélever **1 cuillère à café** d'huile végétale) entre les mains propres.
- **Dosage & durée** : appliquer en couche fine sur peau légèrement humide ou propre **2 à 3 fois par jour** pendant **5 à 7 jours**.
2. **Talons fendillés**

- **Plantes** : beurre de karité ou huile de ricin (*Ricinus communis*).
- **Préparation** : faire tremper les pieds **10 à 15 min** dans l'eau tiède, sécher soigneusement ; réchauffer **1 cuillère à café** de beurre de karité ou d'huile de ricin.
- **Dosage & durée** : masser les talons le soir **1 fois par jour** (enfiler des chaussettes propres si possible) pendant **7 à 14 jours**.
3. **Chute de cheveux et cuir chevelu sec**

- **Plantes** : huile de ricin, huile de coco ou karité + infusion de *Moringa oleifera* (moringa).
- **Préparation** : tiédir **1 cuillère à soupe** d'huile végétale ; préparer en parallèle **1 décoction/infusion** de **1 cuillère à soupe** de feuilles de moringa dans **250 ml** d'eau (**10 min**), filtrer et laisser tiédir.
- **Dosage & durée** : masser le cuir chevelu **5 min** avec l'huile **2 fois par semaine** et rincer avec l'infusion tiède **1 fois par semaine** pendant **3 à 6 semaines**.
4. **Pellicules et démangeaisons du cuir chevelu**

- **Plantes** : feuilles de neem (*Azadirachta indica*), romarin ou citronnelle (*Cymbopogon citratus*).
- **Préparation** : faire bouillir **1 poignée** de feuilles de neem ou **1 cuillère à soupe** de romarin/citronnelle dans **500 ml** d'eau pendant **10 min**, filtrer et laisser refroidir/tiédir.
- **Dosage & durée** : appliquer en lotion de rinçage sur le cuir chevelu **2 à 3 fois par semaine** pendant **2 à 3 semaines** (éviter le contact direct avec les yeux).
5. **Aphtes et inflammation des gencives**

- **Plantes** : feuilles de goyavier (*Psidium guajava*) ou clou de girofle (*Syzygium aromaticum*).
- **Préparation** : faire bouillir **5 à 7 feuilles** de goyavier (ou infuser **2 à 3 clous de girofle** écrasés) dans **200 ml** d'eau pendant **8 à 10 min**, filtrer et laisser tiédir.
- **Dosage & durée** : bain de bouche pendant **30 secondes** (à recracher) **2 à 3 fois par jour** pendant **4 à 6 jours**.
6. **Rage de dents légère (en attendant le dentiste)**

- **Plantes** : clou de girofle ou feuilles de goyavier.
- **Préparation** : infuser **2 à 3 clous de girofle** ou faire bouillir **6 feuilles** de goyavier dans **200 ml** d'eau pendant **8 à 10 min**, filtrer et laisser tiédir.
- **Dosage & durée** : bain de bouche tiède (à recracher) **2 à 3 fois par jour** pendant **2 à 3 jours** maximum en attendant une consultation dentaire.
7. **Mauvaise haleine**

- **Plantes** : feuilles de menthe, goyavier ou clou de girofle / persil.
- **Préparation** : infuser **1 cuillère à café** de feuilles de menthe ou de goyavier dans **200 ml** d'eau chaude pendant **8 min**, filtrer et laisser tiédir.
- **Dosage & durée** : bain de bouche (à recracher) après le brossage **1 à 2 fois par jour** pendant **5 à 7 jours**.
8. **Piqûres d'insectes légères (moustiques, fourmis)**

- **Plantes** : gel d'*Aloe vera* ou jus de citron dilué.
- **Préparation** : laver la zone à l'eau et au savon doux ; prélever **1 petite noisette** de gel d'*Aloe vera* (ou diluer **1 cuillère à café** de citron dans **1 cuillère à café** d'eau).
- **Dosage & durée** : appliquer localement **2 à 3 fois par jour** pendant **2 à 3 jours**.
9. **Érythème / irritation après exposition au soleil**

- **Plantes** : gel d'*Aloe vera* ou beurre de karité.
- **Préparation** : appliquer une compresse d'eau fraîche **5 à 10 min**, puis prélever **1 noisette** de gel d'*Aloe vera* purifié ou de beurre de karité.
- **Dosage & durée** : étaler délicatement **2 à 3 fois par jour** pendant **3 à 5 jours**.
10. **Petites coupures de rasoir**

- **Plantes** : gel d'*Aloe vera* ou beurre de karité propre.
- **Préparation** : rincer à l'eau fraîche/propre et sécher sans frotter ; prélever **1 petite trace** de gel d'*Aloe vera* ou de karité.
- **Dosage & durée** : appliquer sur la petite coupure **1 à 2 fois par jour** pendant **2 à 3 jours**.
11. **Cuir chevelu sensible après coiffure serrée**

- **Plantes** : huile de coco ou beurre de karité fondu.
- **Préparation** : desserrer/retirer la coiffure et faire tiédir **1 cuillère à café** d'huile de coco ou de karité.
- **Dosage & durée** : masser très délicatement les zones sensibles **1 à 2 fois par jour** pendant **3 à 5 jours**.
12. **Peau terne / déshydratée**

- **Plantes** : beurre de karité ou huile de coco.
- **Préparation** : prélever **1 noisette** de beurre de karité ou **1 cuillère à café** d'huile de coco.
- **Dosage & durée** : appliquer sur la peau propre après la douche **1 à 2 fois par jour** pendant **7 à 14 jours**.
13. **Petite irritation des plis cutanés**

- **Plantes** : décoction légère de feuilles de goyavier ou gel d'*Aloe vera* sur peau bien sèche.
- **Préparation** : nettoyer à l'eau tiède, sécher parfaitement à l'air ou avec un linge propre, puis appliquer **1 fine trace** de gel d'*Aloe vera* ou de karité.
- **Dosage & durée** : **1 à 2 fois par jour** pendant **3 à 5 jours** en gardant le pli propre et sec.
14. **Ongles cassants et cuticules sèches**

- **Plantes** : huile de ricin ou huile de coco.
- **Préparation** : faire tiédir **1 cuillère à café** d'huile de ricin ou de coco.
- **Dosage & durée** : masser les ongles et cuticules pendant **3 à 5 min** **1 fois par jour** (de préférence le soir) pendant **2 à 4 semaines**.
15. **Soin réparateur après travail manuel**

- **Plantes** : beurre de karité ou huile végétale (coco, ricin, palme).
- **Préparation** : laver les mains à l'eau tiède et sécher ; réchauffer **1 cuillère à café** de beurre de karité ou d'huile.
- **Dosage & durée** : masser paumes, dos des mains et doigts pendant **5 min** **1 à 2 fois par jour** pendant **3 à 5 jours**.

### 76 à 80 : Muscles, articulations, dos & tête (début)

1. **Maux de tête de tension légère**

- **Plantes** : citronnelle (*Cymbopogon citratus*) ou huile de coco / menthe douce.
- **Préparation** : infuser **1 cuillère à soupe** de citronnelle coupée dans **250 ml** d'eau chaude pendant **8 min**, filtrer ; ou prélever **1 petite trace** d'huile de coco/menthe.
- **Dosage & durée** : **1 tasse tiède** à boire au calme ou massage léger des tempes pendant **3 à 5 min**, **1 à 2 fois par jour** pendant **2 à 3 jours**.
2. **Courbatures musculaires après effort**

- **Plantes** : huile de ricin, huile de palme ou macérat de gingembre.
- **Préparation** : faire tiédir **1 à 2 cuillères à soupe** d'huile végétale au bain-marie.
- **Dosage & durée** : masser les muscles endoloris pendant **5 à 10 min** **1 à 2 fois par jour** pendant **3 à 5 jours**.
3. **Lombalgie / mal de bas du dos léger**

- **Plantes** : huile de ricin ou macérat huileux de gingembre.
- **Préparation** : réchauffer **1 à 2 cuillères à soupe** d'huile au bain-marie.
- **Dosage & durée** : friction douce du bas du dos pendant **5 à 10 min** **1 à 2 fois par jour** pendant **4 à 7 jours**, avec repos relatif.
4. **Raideur de la nuque / torticolis léger**

- **Plantes** : huile végétale tiède (coco, ricin ou palme) + compresse tiède.
- **Préparation** : imbiber un linge propre d'eau tiède ou réchauffer **1 cuillère à soupe** d'huile.
- **Dosage & durée** : compresse tiède **10 min** suivie d'un massage doux de **5 min**, **1 à 2 fois par jour** pendant **2 à 4 jours**.
5. **Douleurs articulaires légères (genoux, épaules, doigts)**

- **Plantes** : huile de ricin ou macérat de gingembre / piment doux (bien filtré).
- **Préparation** : tiédir **1 cuillère à soupe** d'huile au bain-marie.
- **Dosage & durée** : masser délicatement l'articulation pendant **5 à 8 min** **1 à 2 fois par jour** pendant **5 à 7 jours**.'''

TEXTE_SANTE_QUOTIDIENNE_FOURNI_PAR_UTILISATEUR = r'''### 81 à 90 : Jambes, crampes, sommeil, nerfs & récupération

1. **Jambes lourdes et fatigue des mollets**

- **Plantes** : huile végétale douce (coco, ricin ou karité fondu).
- **Préparation** : réchauffer **1 à 2 cuillères à soupe** d'huile végétale au bain-marie.
- **Dosage & durée** : masser des chevilles vers les genoux pendant **5 à 8 min**, **1 fois par jour** le soir avec les jambes légèrement surélevées pendant **15 min**, sur **3 à 5 jours**.
2. **Crampes musculaires légères**

- **Plantes** : huile végétale tiède (ricin, coco ou palme) + eau.
- **Préparation** : réchauffer **1 cuillère à soupe** d'huile végétale ; préparer **1 verre** d'eau saine.
- **Dosage & durée** : étirer doucement le muscle et masser **5 min** à l'huile tiède lors de la crampe, avec hydratation régulière dans la journée pendant **3 à 5 jours**.
3. **Insomnie légère / difficultés d'endormissement**

- **Plantes** : citronnelle (*Cymbopogon citratus*), mélisse ou feuilles de *Lippia multiflora* (thé de savane).
- **Préparation** : infuser **1 cuillère à soupe** de feuilles coupées dans **250 ml** d'eau chaude pendant **8 à 10 min** à couvert, filtrer.
- **Dosage & durée** : **1 tasse tiède** **45 à 60 min avant le coucher**, **1 fois par jour** pendant **5 à 7 jours**.
4. **Anxiété / nervosité passagère**

- **Plantes** : citronnelle, fleur d'oranger ou mélisse.
- **Préparation** : infuser **1 cuillère à soupe** de plante dans **250 ml** d'eau frémissante pendant **8 à 10 min** à couvert, filtrer.
- **Dosage & durée** : **1 tasse tiède**, **1 à 2 fois par jour** pendant **5 à 7 jours**, associée à une respiration lente.
5. **Fatigue mentale / manque de concentration**

- **Plantes** : romarin ou citronnelle.
- **Préparation** : infuser **1 cuillère à café** de romarin ou **1 cuillère à soupe** de citronnelle dans **250 ml** d'eau chaude pendant **8 min**, filtrer.
- **Dosage & durée** : **1 tasse** le matin ou en début d'après-midi, **1 fois par jour** pendant **4 à 7 jours**.
6. **Sensation de tête lourde**

- **Plantes** : gingembre (*Zingiber officinale*), citron ou citronnelle.
- **Préparation** : infuser **2 à 3 tranches** de gingembre + **1 cuillère à café** de citronnelle dans **250 ml** d'eau chaude pendant **8 min**, filtrer et ajouter **1 cuillère à café** de jus de citron.
- **Dosage & durée** : **1 tasse tiède**, **1 à 2 fois par jour** pendant **2 à 4 jours** (consulter si fièvre, douleur intense ou raideur du cou).
7. **Raideur du coude ou du poignet après travail**

- **Plantes** : huile de ricin ou huile de coco tiède.
- **Préparation** : faire tiédir **1 cuillère à soupe** d'huile végétale au bain-marie.
- **Dosage & durée** : masser délicatement l'articulation pendant **5 min**, **1 à 2 fois par jour** pendant **3 à 5 jours**, avec repos des gestes répétitifs.
8. **Douleur entre les omoplates (tension posturale)**

- **Plantes** : huile de ricin, huile de palme ou macérat de gingembre.
- **Préparation** : réchauffer **1 à 2 cuillères à soupe** d'huile au bain-marie.
- **Dosage & durée** : friction douce entre les omoplates pendant **5 à 8 min**, **1 à 2 fois par jour** pendant **3 à 6 jours**.
9. **Fatigue des pieds après marche**

- **Plantes** : beurre de karité ou huile végétale (coco, ricin, karité).
- **Préparation** : tremper les pieds **10 à 15 min** dans l'eau tiède, sécher ; réchauffer **1 cuillère à café** de beurre de karité ou d'huile.
- **Dosage & durée** : masser la plante et les orteils pendant **5 min** le soir, **1 fois par jour** selon le besoin.
10. **Récupération après longue marche ou voyage**

- **Plantes** : citronnelle, gingembre et huile végétale douce.
- **Préparation** : infuser **1 cuillère à soupe** de citronnelle + **2 tranches** de gingembre dans **250 ml** d'eau chaude (**8 min**), filtrer ; tiédir **1 cuillère à soupe** d'huile.
- **Dosage & durée** : **1 tasse tiède** + **1 massage doux de 5 à 8 min** des jambes/pieds/dos le soir pendant **2 à 3 jours**.

### 91 à 100 : Santé féminine, métabolisme & prévention quotidienne

1. **Règles douloureuses légères (dysménorrhée modérée)**

- **Plantes** : gingembre, citronnelle ou cannelle.
- **Préparation** : infuser **3 tranches** de gingembre + **1 cuillère à café** de citronnelle (ou **1 petit bâtonnet/pincée** de cannelle) dans **250 ml** d'eau chaude pendant **8 à 10 min**, filtrer.
- **Dosage & durée** : **1 tasse chaude**, **2 fois par jour** pendant **2 à 3 jours** au début des règles, avec chaleur douce sur le bas-ventre (éviter les fortes doses en cas de règles très abondantes ou grossesse).
2. **Inconfort prémenstruel léger (ballonnements, tension)**

- **Plantes** : citronnelle ou gingembre.
- **Préparation** : infuser **1 cuillère à soupe** de citronnelle ou **2 tranches** de gingembre dans **250 ml** d'eau chaude pendant **8 min**, filtrer.
- **Dosage & durée** : **1 tasse tiède**, **1 à 2 fois par jour** pendant **3 à 5 jours** avant les règles.
3. **Soutien de la lactation chez la mère allaitante (avec suivi nutritionnel)**

- **Plantes / aliments** : feuilles de *Moringa oleifera* (moringa), sésame ou fenugrec/hibiscus en quantité modérée.
- **Préparation** : incorporer **1 cuillère à café** de poudre de moringa (ou **1 petite poignée** de feuilles cuites) et **1 cuillère à café** de sésame moulu dans **1 bol** de soupe, sauce ou bouillie.
- **Dosage & durée** : **1 portion par jour** pendant **1 à 2 semaines**, avec bonne hydratation (demander un avis médical avant d'utiliser du fenugrec).
4. **Pertes blanches légères sans douleur ni fièvre**

- **Plantes** : feuilles de goyavier (*Psidium guajava*) pour bain/toilette externe uniquement.
- **Préparation** : faire bouillir **1 poignée** de feuilles de goyavier dans **1 litre** d'eau pendant **10 min**, filtrer et laisser tiédir.
- **Dosage & durée** : toilette externe douce **1 fois par jour** pendant **3 à 5 jours** (ne jamais injecter à l'intérieur ; consulter si démangeaisons fortes, odeur inhabituelle, douleur ou fièvre).
5. **Fatigue liée aux variations hormonales légères**

- **Plantes** : moringa ou citronnelle.
- **Préparation** : infuser **1 cuillère à café** de poudre de moringa ou **1 cuillère à soupe** de citronnelle dans **250 ml** d'eau chaude pendant **8 min**, filtrer.
- **Dosage & durée** : **1 tasse**, **1 à 2 fois par jour** pendant **5 à 7 jours**.
6. **Soutien de l'équilibre glycémique (en complément d'un suivi médical)**

- **Plantes** : feuilles de *Vernonia amygdalina* (ndole / mululu) ou moringa.
- **Préparation** : infuser **1 cuillère à café rase** de feuilles séchées de *Vernonia* ou de poudre de moringa dans **250 ml** d'eau chaude pendant **8 min**, filtrer (ou consommer en légume cuit).
- **Dosage & durée** : **1 tasse**, **1 à 2 fois par jour** pendant **1 à 2 semaines** en accompagnement d'un suivi médical (surveiller la glycémie pour éviter toute baisse trop marquée si traitement hypoglycémiant).
7. **Soutien du profil lipidique / cholestérol léger (en complément médical)**

- **Plantes** : calices/feuilles d'*Hibiscus sabdariffa* (ngai-ngai / bissap) non sucrée, ail ou moringa.
- **Préparation** : infuser **1 cuillère à soupe** d'hibiscus séché ou **1 cuillère à café** de moringa dans **250 ml** d'eau chaude pendant **8 à 10 min**, filtrer sans excès de sucre.
- **Dosage & durée** : **1 tasse**, **1 à 2 fois par jour** pendant **1 à 2 semaines** en complément d'un suivi médical.
8. **Hygiène bucco-dentaire préventive**

- **Plantes** : feuilles de goyavier (*Psidium guajava*).
- **Préparation** : faire bouillir **5 à 6 feuilles** de goyavier dans **250 ml** d'eau pendant **8 min**, filtrer et laisser tiédir.
- **Dosage & durée** : bain de bouche (à recracher) **1 fois par jour** après le brossage, **3 à 5 jours par semaine**.
9. **Prévention de la déshydratation par forte chaleur**

- **Plantes / boissons** : eau saine + infusion légère de citronnelle ou hibiscus.
- **Préparation** : infuser **1 cuillère à café** de citronnelle ou d'hibiscus dans **250 ml** d'eau, filtrer et laisser refroidir ou tiédir (sans excès de sucre).
- **Dosage & durée** : **1 à 2 tasses** dans la journée en complément de l'eau potable lors des journées chaudes.
10. **Hygiène de vie préventive globale**

- **Plantes / habitudes** : moringa, citronnelle, gingembre, goyavier, karité + eau saine, sommeil et alimentation variée.
- **Préparation** : alterner selon le besoin **1 tasse** d'infusion douce (**1 cuillère à café à 1 cuillère à soupe** de plante pour **250 ml** d'eau, **8 à 10 min** d'infusion) et utiliser le karité/huiles pour le soin externe de la peau.
- **Dosage & durée** : cures courtes de **5 à 14 jours** ou usage ponctuel, avec consultation médicale dès l'apparition de symptômes persistants ou inhabituels.'''

TEXTE_FOURNI_PAR_UTILISATEUR += "\n\n" + TEXTE_PEAU_MUSCLES_FOURNI_PAR_UTILISATEUR
TEXTE_FOURNI_PAR_UTILISATEUR += "\n\n" + TEXTE_SANTE_QUOTIDIENNE_FOURNI_PAR_UTILISATEUR


class VuePhineMedic(ctk.CTkFrame):
    """Présente le texte fourni sous forme de fiches structurées."""

    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color=COLORS["background"], **kwargs)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        avertissement = ctk.CTkFrame(
            self,
            fg_color="#F3E2D6",
            corner_radius=12,
            border_width=1,
            border_color="#D9B6A1",
        )
        avertissement.grid(row=0, column=0, padx=8, pady=(8, 4), sticky="ew")
        ctk.CTkLabel(
            avertissement,
            text=(
                "ARCHIVE DU TEXTE FOURNI — non vérifiée médicalement et non destinée à guider un traitement. "
                "Pour le paludisme ou une fièvre, obtenir rapidement un test et un avis médical."
            ),
            text_color="#713B2E",
            font=ctk.CTkFont(size=15, weight="bold"),
            wraplength=1050,
            justify="left",
        ).pack(fill="x", padx=14, pady=10)

        self.fiches = ctk.CTkScrollableFrame(
            self,
            fg_color=COLORS["surface"],
            border_color=COLORS["border"],
            border_width=1,
            corner_radius=12,
            scrollbar_button_color=COLORS["accent"],
            scrollbar_button_hover_color=COLORS["primary"],
        )
        self.fiches.grid(row=1, column=0, padx=8, pady=(4, 8), sticky="nsew")
        self.fiches.grid_columnconfigure(0, weight=1)

        self.donnees_fiches = self._analyser_texte_fourni()
        self._afficher_fiches()

    @staticmethod
    def _nettoyer_formatage(texte):
        texte = re.sub(r"\*\*(.*?)\*\*", r"\1", texte)
        return re.sub(r"\*(.*?)\*", r"\1", texte).strip()

    @classmethod
    def _analyser_texte_fourni(cls):
        fiches = []
        parties = re.split(r"(?m)^###\s+", TEXTE_FOURNI_PAR_UTILISATEUR)
        for partie in parties:
            lignes = partie.splitlines()
            if not lignes:
                continue
            categorie = lignes[0].strip()
            contenu = "\n".join(lignes[1:])
            motifs = re.finditer(
                r"(?ms)^\d+\.\s+\*\*(.*?)\*\*\s*(.*?)"
                r"(?=^\d+\.\s+\*\*|\Z)",
                contenu,
            )
            for match in motifs:
                corps = match.group(2)
                champs = {}
                champs_bruts = list(
                    re.finditer(
                        r"(?ms)^-\s+\*\*(.*?)\*\*\s*:\s*(.*?)"
                        r"(?=^-\s+\*\*|\Z)",
                        corps,
                    )
                )
                for champ in champs_bruts:
                    cle = cls._nettoyer_formatage(champ.group(1)).casefold()
                    valeur = cls._nettoyer_formatage(champ.group(2))
                    champs[cle] = valeur
                cle_remede = next(
                    (cle for cle in champs if cle.startswith("plantes")), None
                )
                fiches.append(
                    {
                        "categorie": categorie,
                        "maladie": cls._nettoyer_formatage(match.group(1)),
                        "remede": champs.get(cle_remede, "—"),
                        "preparation": champs.get("préparation", "—"),
                        "dosage": champs.get("dosage & durée", "—"),
                    }
                )
        return fiches

    def _afficher_fiches(self):
        categorie_courante = None
        for index, fiche in enumerate(self.donnees_fiches):
            if fiche["categorie"] != categorie_courante:
                categorie_courante = fiche["categorie"]
                ctk.CTkLabel(
                    self.fiches,
                    text=categorie_courante,
                    text_color=COLORS["primary_dark"],
                    font=ctk.CTkFont(size=19, weight="bold"),
                    anchor="w",
                    justify="left",
                    wraplength=1000,
                ).grid(row=index * 2, column=0, padx=14, pady=(16, 8), sticky="ew")

            carte = ctk.CTkFrame(
                self.fiches,
                fg_color=COLORS["surface_soft"],
                corner_radius=12,
                border_width=1,
                border_color=COLORS["border"],
            )
            carte.grid(row=index * 2 + 1, column=0, padx=10, pady=6, sticky="ew")
            carte.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(
                carte,
                text=f"{index + 1:02d} · {fiche['maladie']}",
                text_color=COLORS["primary_dark"],
                font=ctk.CTkFont(size=18, weight="bold"),
                anchor="w",
                justify="left",
                wraplength=1000,
            ).grid(row=0, column=0, padx=14, pady=(12, 8), sticky="ew")

            for ligne, (libelle, cle) in enumerate(
                (
                    ("REMÈDE / PLANTES", "remede"),
                    ("PRÉPARATION", "preparation"),
                    ("DOSAGE & DURÉE", "dosage"),
                ),
                start=1,
            ):
                bloc = ctk.CTkFrame(carte, fg_color=COLORS["surface"], corner_radius=9)
                bloc.grid(row=ligne, column=0, padx=10, pady=4, sticky="ew")
                bloc.grid_columnconfigure(0, weight=1)
                ctk.CTkLabel(
                    bloc,
                    text=libelle,
                    text_color=COLORS["muted"],
                    font=ctk.CTkFont(size=12, weight="bold"),
                    anchor="w",
                ).grid(row=0, column=0, padx=10, pady=(8, 2), sticky="ew")
                ctk.CTkLabel(
                    bloc,
                    text=fiche[cle],
                    text_color=COLORS["text"],
                    font=ctk.CTkFont(size=15),
                    anchor="w",
                    justify="left",
                    wraplength=980,
                ).grid(row=1, column=0, padx=10, pady=(0, 8), sticky="ew")
