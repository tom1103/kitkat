# 7.5 Groupes d’événements

Les numéros de groupe d’événements sont basés sur les codes normalisés tels que stipulés dans la norme CEI 61800-7-201 avec quelques ajouts. Les groupes couvrent les catégories suivantes :

**Tableau 29: Groupes d’événements**

|**Numéro de groupe**|**Catégorie**|
|---|---|
|20FFh|Injection de courant de courte durée|
|2110h|Court-circuit/fuite à la terre|
|2212 h|Court-circuit|
|2221h, 2222h|Surcourant (côté secteur)|
|2310h, 2311h|Surcourant (côté moteur)|
|2330h|Fuite à la terre (côté moteur)|
|2340h|Court-circuit (côté moteur)|
|23FEh|Déséquilibre de courant entre unités|
|23FFh|Moteur déconnecté|
|3110h|Sous-tension secteur|
|3120h|Surtension secteur|
|3130h|Phase réseau absente|
|3140h|Fréquence réseaux|
|3211h, 3212h|Sous-tension CC|
|32FFh|Déséquilibre bus CC|
|4110h|Température - Ambiante haute|
|4210h, 4220h|Température – Hâcheur de freinage|
|4280h, 4281h, 42FFh|Température – Composant externe|

<span id="page-343"></span>

**Tableau 29: Groupes d’événements - (suite)**

|**Numéro de groupe**|**Catégorie**|
|---|---|
|4310h|Température – Unité – Haute|
|4320h|Température – Unité – Basse|
|4380h|Température - Module de refroidissement|
|43FEh|Température - Carte de commande|
|43FFh|Température - Déséquilibre|
|4480h|Température – Filtre externe|
|5100h|Alimentation 24 V externe|
|5112h, 5114h, 5118h|Tension d’alimentation - Basse|
|51FEh, 51FFh|Défaut de commande de gâchette|
|5210h|Mesures du circuit|
|5400h|Partie puissance|
|5480h|Défaut AFE|
|54FEh|STO activé ou défaut|
|54FFh|Défaut bus CC|
|5530h|Mémoire matérielle – EEPROM|
|6100h|Logiciel interne|
|6180h|Simulation d’événement|
|6181h|Sélection E/S inconnue|
|61F7h|Espace de stockage faible|
|61FBh|Erreur communication interne|
|61FCh|Défaut bus vitesse élevée|
|61FFh|Défaut de sécurité fonctionnelle|
|6320h|Erreur par.|
|7012 h|Retour moteur|
|7080h|Frein mécanique|
|70FFh|Défaut ventilateur|
|7110h|Hacheur de freinage|
|7113h|Hâcheur de freinage – Protection|
|7120h|Moteur|
|7122h|Moteur - Défaut|
|72FFh|Défaut option de retour|
|7310h|Capteur – Vitesse|
|7500h|Communication|
|7580h|Connexion perdue|
|8100h|Communication par bus de terrain|
|81FDh|Connexion du bus de terrain absente|

<span id="page-344"></span>

**Tableau 29: Groupes d’événements - (suite)**

|**Numéro de groupe**|**Catégorie**|
|---|---|
|81FEh|Connexion du bus de terrain perdue|
|81FFh|Temporisation des données de traitement du bus de terrain|
|8331h|Défaut de couple|
|8400h|Contrôleur de vitesse|
|8611h|Contrôleur de positionnement – Erreur de suivi|
|8612h|Contrôleur de positionnement – Limite de référence|
|9080h|Charge perdue|
|F004h|Estimation de l’inertie|
|FF01h|Exception externe|
|FF02h|Maintenance préventive|
|FF06h|Logique|

Plusieurs codes de défaut peuvent être affectés à chaque groupe. Les codes de défaut sont identifiés par un numéro unique. De plus amples détails sur chaque événement sont disponibles dans le tableau récapitulatif des événements.
