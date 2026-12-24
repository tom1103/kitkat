# 7.6.5 Réglages de démarrage (indice de menu 5.6)

### P 5.6.1 Temps de démarrage à vitesse nulle

Utiliser ce paramètre pour définir une temporisation du démarrage. Le variateur de fréquence démarre avec la sélection de la fonction au démarrage au P 5.6.2 Fonction au démar. Régler la durée précédant le début de l’accélération.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (0.0-25.5)|
|---|---|---|---|
|**Numéro de**|171|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

### P 5.6.2 Fonction au démar.

Utiliser ce paramètre pour sélectionner fonction au démarrage pendant retard du démarrage si une valeur non nulle est définie au P 5.6.1 Temps de démarrage à vitesse nulle.

|**Valeur par défaut :**|2 [Roue libre temporisé]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|172|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Tempo.maintien CC|Applique un courant de maintien CC (P 5.7.6 I maintien CC %) au<br>moteur pendant la temporisation du démarrage.|
|1|Tempo.frein CC|Applique un courant de frein CC (P 5.7.4 Courant frein CC %) au<br>moteur pendant la temporisation du démarrage.|
|2|Roue libre temporisé|Le moteur est mis en roue libre pendant cette temporisation du<br>démarrage (onduleur hors circuit).|

<span id="page-164"></span>

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|3|Vitesse de démarrage sens horaire|Possible uniquement avec VVC+. Indépendamment de la<br>valeur adoptée par le signal de référence, la fréquence de sortie<br>correspond au réglage de la vitesse de démarrage auP 5.6.4<br>Vit.de dém. [Hz]et le courant de sortie au réglage du courant<br>de démarrage auP 5.6.5 Courant Démar.Cette fonction est<br>généralement utilisée dans des applications de levage sans<br>contrepoids et particulièrement dans des applications équipées<br>d’un moteur avec induit conique, où le démarrage se fait dans le<br>sens horaire, suivi d’une rotation dans le sens de référence.|
|4|Fonction horizontale|Possible uniquement avec VVC+. Pour obtenir la fonction indiquée<br>aux paramètresP 5.6.4 Vit.de dém. [Hz]etP 5.6.5 Courant Démar.<br>pendant la temporisation du démarrage. Le moteur tourne dans<br>le sens de référence. Si le signal de référence est égal à 0, leP<br>5.6.4 Vit.de dém. [Hz]est ignoré et la fréquence de sortie est égale<br>à 0. Le courant de sortie correspond au réglage du courant de<br>démarrage auP 5.6.5 Courant Démar.|
|5|VVC+/Flux sens hor.|Le courant de démarrage est calculé automatiquement. Cette<br>fonction utilise la vitesse de démarrage pendant le retard de<br>démarrage.|

### P 5.6.3 Activer démarrage à la volée

Utiliser ce paramètre pour commander la fonction de démarrage à la volée. Cette fonction permet de rattraper un moteur, à la volée, p. ex. à cause d’une panne de courant.

|**Valeur par défaut :**|0 [Désactivé]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|173|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Pas de fonction.|
|1|Activé|Permettre au variateur de fréquence de rattraper et de contrôler<br>un moteur qui tourne à vide. Lorsque leP 5.6.3 Activer démarrage<br>à la voléeest activé, les paramètresP 5.6.1 Temps de démarrage à<br>vitesse nulleetP 5.6.2 Fonction au démar.ne fonctionnent pas.|
|2|Toujours activé|Permettre un démarrage à la volée à chaque ordre de démarrage.|
|3|Sens de référence activé|Permettre au variateur de fréquence de rattraper et de contrôler<br>un moteur qui tourne à vide. La recherche s’effectue uniquement<br>dans le sens de référence.|
|4|Sens de référence toujours activé|Permettre un démarrage à la volée à chaque ordre de démarrage.<br>La recherche s’effectue uniquement dans le sens de référence.|

<span id="page-165"></span>

### P 5.6.4 Vit.de dém. [Hz]

Utiliser ce paramètre pour définir la vitesse de démarrage du moteur. Après signal de démarrage, la fréquence de sortie se cale sur la valeur définie. Ce paramètre peut être utilisé pour les applications de déplacement vertical (p. ex. rotor conique). Régler la fonction au démarrage au P 5.6.2 Fonction au démar. sur [3] Vitesse de démarrage sens horaire, [4] Fonction horizontale ou [5] VVC+/Flux sens hor., puis définir une temporisation du démarrage au P 5.6.1 Temps de démarrage à vitesse nulle.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,0-500,0)|
|---|---|---|---|
|**Numéro de**|175|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.6.5 Courant Démar.

Utiliser ce paramètre pour définir le courant de boost du moteur. Certains moteurs, comme les moteurs à rotor conique p. ex., exigent un courant ou une vitesse de démarrage supplémentaire pour désengager le rotor. Pour cela, définir le courant requis au P 5.6.5 Courant Démar. Régler la vitesse de démarrage à l’aide du P 5.6.4 Vit.de dém. [Hz]. Régler le P 5.6.2 Fonction au démar. sur [3] Vitesse de démarrage sens horaire ou [4] Fonction horizontale, puis définir une temporisation du démarrage au P 5.6.1 Temps de démarrage à vitesse nulle.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,00-1000,00)|
|---|---|---|---|
|**Numéro de**|176|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

### P 5.6.6 Suralimentation du courant de décrochage

Utiliser ce paramètre pour définir la suralimentation du courant de décrochage. Le variateur de fréquence fournit un courant supérieur aux niveaux de courant normaux afin d’améliorer la capacité de couple de décrochage.

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|422|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Inactif|
|1|Actif|

### P 5.6.7 Vit. max. démar. [Hz]

Utiliser ce paramètre pour permettre un couple de démarrage élevé. Le temps qui s’écoule entre le signal de démarrage et le moment où la vitesse dépasse la vitesse définie dans ce paramètre devient une période de démarrage. Pendant la période de démarrage, la limite de courant et la limite de couple moteur sont réglées à leur valeur maximale pour la combinaison variateur de fréquence/moteur. Définir la valeur de paramètre sur 0 pour désactiver la fonction.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (0,0-500,00)|
|---|---|---|---|
|**Numéro de**|178|**Unité :**|Hz|
|**paramètre :**||||

![](../../_img/p0165-15.png){width=720px}

<span id="page-166"></span>

|**Type de données :**<br>uint16|**Type d’accès :**<br>Lecture/écriture|
|---|---|

### P 5.6.8 Tps max. démar. avant arrêt

Utiliser ce paramètre pour définir le temps de démarrage maximal. Le temps qui s’écoule entre le signal de démarrage et le moment où la vitesse dépasse la vitesse définie au P 5.6.7 Vit. max. démar. [Hz] ne doit pas dépasser le temps défini dans ce paramètre. Sinon, le variateur de fréquence s’arrête avec le défaut 18, Échec au démar.

|**Valeur par défaut :**|5,0|**Type de paramètre :**|Plage (0,0-10,0)|
|---|---|---|---|
|**Numéro de**|179|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

### P 5.6.9 Tps rampe accél. démar.

La rampe d’accélération de démarrage est le temps d’accélération nécessaire pour passer de 0 tr/min à la vitesse nominale du moteur définie sous P4.2.2.5 Vitesse nominale quand le couple de démarrage élevé est actif.

|**Valeur par défaut :**|15,00|**Type de paramètre :**|Plage (0,01-3600,00)|
|---|---|---|---|
|**Numéro de**|382|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

### P 5.6.11 Sync. mode démar. moteur

Utiliser ce paramètre pour sélectionner le mode de démarrage du moteur. Cela permet d’initialiser la commande VVC+ pour le moteur fonctionnant librement précédemment. Ce paramètre est actif pour les moteurs en VVC+ uniquement si le moteur est arrêté (ou tourne à faible vitesse).

|**Valeur par défaut :**|0 [Détection rotor]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|170|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

<span id="page-167"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Détection position rotor|Estime l’angle électrique du rotor et s’en sert comme point de<br>départ. Il s’agit de la sélection standard pour les applications<br>Automation Drive. Si le démarrage à la volée détecte que le<br>moteur tourne à faible vitesse ou est arrêté, le variateur peut<br>détecter la position du rotor (l’angle) et démarrer le moteur à<br>partir de cet angle.|
|1|Parking|La fonction Parking applique un courant CC dans l’enroulement<br>du stator et fait tourner le rotor jusqu’à sa position de zéro<br>électrique. Cette sélection s’applique généralement aux<br>applications de pompe et de ventilateur. Si le démarrage à la<br>volée détecte que le moteur tourne à faible vitesse ou est arrêté,<br>le variateur envoie un courant CC pour stationner le moteur à un<br>angle puis démarrer le moteur à partir de cette position.|
|3|Dernière position du rotor|Cette option exploite la dernière position du rotor à l’arrêt et<br>permet un démarrage rapide. Elle n’est utilisée qu’en cas d’arrêt<br>contrôlé, le variateur enregistre la dernière position du rotor à<br>l’arrêt et démarre le moteur directement sans détecter le rotor<br>et calculer l’angle. En cas d’arrêt non contrôlé et de cycle de<br>puissance, le variateur doit détecter la position du rotor. Cette<br>option peut être utilisée pour une application à redémarrage<br>rapide. Le démarrage peut échouer si la position du rotor a été<br>modifiée.|

### P 5.6.12 Sync. courant détection moteur %

Utiliser ce paramètre pour ajuster l’amplitude de l’impulsion d’essai pendant la détection de position au démarrage. Régler ce paramètre pour améliorer la mesure de position.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|146|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.6.13 Sync. temps de parking moteur

Utiliser ce paramètre pour définir la durée du courant de parking définie au P 5.6.14 Sync. courant de parking moteur %, une fois activé.

|**Valeur par défaut :**|3,0|**Type de paramètre :**|Plage (0,1-60,0)|
|---|---|---|---|
|**Numéro de**|207|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.6.14 Sync. courant de parking moteur %

Utiliser ce paramètre pour définir le courant en % du courant nominal du moteur, défini à l’aide du 4.2.2.3 Courant nominal. Utilisé lorsque [1] Parking est sélectionné au P 5.6.11 Sync. mode démar. moteur.

|**Valeur par défaut :**<br>100|**Type de paramètre :**|Plage (0-150)|
|---|---|---|

<span id="page-168"></span>

|**Numéro de**|206|**Unité :**|%|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.6.15 Sync. tps couple dém. élevé [s]

Utiliser ce paramètre pour définir le temps de couple de démarrage élevé pour un moteur PM en mode VVC+.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,00-60,00)|
|---|---|---|---|
|**Numéro de**|3020|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.6.16 Sync. courant couple dém. élevé [%]

Utiliser ce paramètre pour définir le courant de couple de démarrage élevé pour un moteur PM en mode VVC+.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,0-200,0)|
|---|---|---|---|
|**Numéro de**|3021|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint 32|**Type d’accès :**|Lecture/écriture|
