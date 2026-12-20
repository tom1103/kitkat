# 7.6.6 Réglages d’arrêt (indice de menu 5.7)

### P 5.7.1 Fonction à l’arrêt

Utiliser ce paramètre pour sélectionner la fonction du variateur après un ordre d’arrêt ou lorsque la vitesse suit la rampe de décélération jusqu’au niveau défini au P 5.7.2 Vit. min. pour fonct. à l’arrêt [Hz].

|**Valeur par défaut :**|0 [Roue libre]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|180|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Roue libre|Laisse le moteur en fonctionnement libre.|
|1|Tempo.maintien CC|Applique au moteur un courant continu de maintien (voirP 5.7.6 I<br>maintien CC %).|

<span id="page-169"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Prémagnétisation|Crée un champ magnétique dans le moteur arrêté. Cela<br>permet au moteur de produire un couple rapidement selon les<br>ordres (moteurs à induction uniquement). Cette fonction de<br>prémagnétisation n’intervient pas au premier ordre de démarrage.<br>Deux solutions différentes sont disponibles pour prémagnétiser la<br>machine pour le premier ordre de démarrage :<br>**Solution 1 :**<br>l<br>1. Démarrer le variateur de fréquence avec une référence de 0<br>tr/min.<br>l<br>2. Attendre 2 à 4 constantes de temps du rotor (voir la formule<br>suivante) avant d’augmenter la référence de vitesse.<br>**Solution 2 :**<br>l<br>1. RéglerP 5.6.1 Temps de démarrage à vitesse nullesur le<br>temps de prémagnétisation (2-4 constantes de temps du<br>rotor).|
|||l<br>2. RéglerP 5.6.2 Fonction au démar.sur[0] Maintien CC.<br>l<br>3. Régler l’amplitude du courant de maintien CC (P 5.7.6 I<br>maintien CC %) pour qu’elle corresponde à Ipre-mag = Unom/<br>(1,73 x Xh).<br>Exemples de constantes de temps du rotor = (Xh+X2)/<br>(6,3*Fréq_nom*Rr) 1 kW = 0,2 s 10 kW = 0,5 s 100 kW = 1,7 s.|
|10|Roue libre avec arrêt réf. basse|Lorsqu’un ordre d’arrêt est donné ou qu’un ordre de démarrage<br>est supprimé et que la référence est inférieure auP 5.7.2 Vit. min.<br>pour fonct. à l’arrêt [Hz], le moteur est déconnecté du variateur.|
|11|Maintien CC avec arrêt réf. basse|Lorsqu’un ordre d’arrêt est donné ou qu’un ordre de démarrage<br>est supprimé et que la référence est inférieure auP 5.7.2 Vit. min.<br>pour fonct. à l’arrêt [Hz], le moteur est mis sous tension avec un<br>courant de maintien CC (voirP 5.7.6 Courant maintien CC %).|

### P 5.7.2 Vit. min. pour fonct. à l’arrêt [Hz]

Utiliser ce paramètre pour définir la fréquence de sortie à laquelle le P 5.7.1 Fonction à l’arrêt est activé.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|182|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.7.3 Temps de freinage CC

Régler la durée du courant de freinage CC défini au P 5.7.4 Courant frein CC %, une fois le freinage activé.

|**Valeur par défaut :**|10,0|**Type de paramètre :**|Plage (0,0-60,0)|
|---|---|---|---|
|**Numéro de**|202|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

<span id="page-170"></span>

### P 5.7.4 Courant frein CC %

Utiliser ce paramètre pour saisir une valeur de courant exprimée en % du courant nominal du moteur. Voir P 4.2.2.3 Courant nominal. Lorsque la vitesse est inférieure à la limite définie au P 5.7.5 Fréquence frein CC ou lorsque la fonction Frein NF-CC est active (dans le groupe de paramètres 9.4.1. Entrées digitales, définie sur [5] Frein NF-CC ; ou via le port série), un courant de freinage CC est appliqué sur un ordre d’arrêt. Voir P 5.7.3 Temps de freinage CC pour connaître la durée.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (0-150)|
|---|---|---|---|
|**Numéro de**|201|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

**REMARQUE**

### MOTEUR EN SURCHAUFFE

La valeur maximale dépend du courant nominal du moteur. Pour éviter d’endommager le moteur à cause d’une surchauffe, ne pas faire fonctionner à 100 % pendant trop longtemps.

### P 5.7.5 Fréquence frein CC

Utiliser ce paramètre pour définir la vitesse d’application du frein CC afin d’activer le courant de freinage CC défini au P 5.7.4 Courant frein CC avec un ordre d’arrêt.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|204|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.7.6 I maintien CC %

Utiliser ce paramètre pour définir le courant de maintien en % du courant nominal du moteur (voir P 4.2.2.3 Courant nominal). Le paramètre permet de maintenir le fonctionnement du moteur (couple de maintien) ou de le préchauffer. Ce paramètre est actif si le maintien CC est sélectionné au P 5.6.2 Fonction au démar. comme [0] Tempo. maintien CC ou au P 5.7.1 Fonction à l’arrêt comme [1] Maintien/préchauf. mot. CC.

|**Valeur par défaut :**|50|**Type de paramètre :**|Plage (0-160)|
|---|---|---|---|
|**Numéro de**|200|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

**REMARQUE**

La valeur maximale dépend du courant nominal du moteur. Éviter un courant de 100 % pendant trop longtemps. sous peine d’endommager le moteur.

### P 5.7.7 Temps rampe arrêt rapide

Utiliser ce paramètre pour saisir le temps de rampe de décélération à arrêt rapide, c.-à-d. le temps de décélération de la vitesse nominale du moteur à 0 tr/min. S’assurer qu’aucune surtension consécutive ne se produit dans l’onduleur suite au fonctionnement en mode régénérateur du moteur nécessaire pour réaliser le temps de rampe de décélération donné. S’assurer également que le courant généré nécessaire pour effectuer le temps de rampe de décélération donné ne dépasse pas la limite de courant (définie au P 2.7.1 Limite de courant). Activer l’arrêt rapide à l’aide d’un signal sur une entrée digitale sélectionnée ou via le port de communication série.

<span id="page-171"></span>

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,01-3600,00)|
|---|---|---|---|
|**Numéro de**|381|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|
