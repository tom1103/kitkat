# 7.3 Conversion de puissance et bus CC (indice de menu 2)

## 7.3.1 État (indice de menu 2.1)

#### P 2.1.1 Tension bus CC

Afficher la tension du bus CC dans le variateur.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-65535)|
|---|---|---|---|
|**Numéro de**|1630|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 2.1.2 Thermique onduleur

Afficher le pourcentage de charge thermique du variateur de fréquence.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-255)|
|---|---|---|---|
|**Numéro de**|1635|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture|

#### P 2.1.3 Courant nominal de l’unité

Indiquer le courant nominal de l’onduleur, qui doit correspondre aux données de la plaque signalétique sur le moteur connecté. Les données sont utilisées pour le calcul du couple et de la protection du moteur contre la surcharge.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,00-655,35)|
|---|---|---|---|
|**Numéro de**|1636|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

#### P 2.1.5 Limite de courant de sortie

Indiquer le courant maximal de l’onduleur, qui doit correspondre aux données de la plaque signalétique sur le moteur connecté. Les données sont utilisées pour le calcul du couple et de la protection surcharge moteur.

|**Valeur par défaut :**<br>Dépend de la taille|**Type de paramètre :**|Plage (0,00-655,35)|
|---|---|---|

<span id="page-107"></span>

|**Numéro de**|1637|**Unité :**|A|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

#### P 2.1.9 Temp. radiateur

Indiquer la température du radiateur du variateur de fréquence.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-128-127)|
|---|---|---|---|
|**Numéro de**|1634|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|int8|**Type d’accès :**|Lecture|

#### P 2.1.10 Fréquence de commutation en temps réel

Afficher la fréquence de commutation réelle. La fréquence de commutation réelle ne peut pas être identique à la valeur définie au P 2.4.3 Fréquence de commutation en raison d’un déclassement interne.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-32)|
|---|---|---|---|
|**Numéro de**|1866|**Unité :**|kHz|
|**paramètre :**||||
|**Type de données :**|int8|**Type d’accès :**|Lecture|

## 7.3.2 Protection (indice de menu 2.3)

#### P 2.3.1 Activation du contrôleur de surtension

Sélectionner pour activer ou désactiver le contrôle de surtension (OVC) afin de réduire le risque d’arrêt du variateur de fréquence en raison d’une surtension sur le bus CC, provoquée par la puissance génératrice de la charge.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|217|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

<span id="page-108"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Aucune fonction OVC requise.|
|1|Activé (pas à l’arrêt)|Active la fonction OVC sauf en cas d’utilisation d’un signal d’arrêt<br>pour arrêter le variateur de fréquence.|
|2|Activer|Active la fonction OVC.|
|||**ATTENTION**|
|||BLESSURES ET DOMMAGES À L’ÉQUIPEMENT|
|||L’activation de la fonction OVC dans des applications de<br>levage peut endommager l’équipement et causer des<br>blessures.|
|||l NE PAS activer la fonction OVC dans les applications de<br>levage.|

#### P 2.3.2 Contrôleur de surtension Kp

Ce paramètre permet d’ajuster le gain de surtension pour P 2.3.1 Contrôle Surtension. Il n’est pas nécessaire de modifier ce paramètre pour des applications normales.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0-1000)|
|---|---|---|---|
|**Numéro de**|219|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P 2.3.6 Action perte de puissance

Sélectionner l’action du variateur de fréquence lorsque la tension réseau chute en dessous de la limite définie au P 2.3.7 Limite perte de puissance du contrôleur.

|**Valeur par défaut :**|0 [Pas de fonction]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1410|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Ce paramètre est généralement utilisé lors d’interruptions réseau (creux de tension) très brèves. À une charge totale et avec une brève interruption de la tension, la tension CC des condensateurs principaux chute rapidement. Pour les variateurs de fréquence plus puissants, cela ne prend que quelques millisecondes pour que le niveau CC baisse à environ 373 V CC et que les IGBT ne se déclenchent et ne perdent le contrôle du moteur. Lorsque l’alimentation réseau est rétablie et que les IGBT redémarrent, la fréquence de sortie et le vecteur de tension ne correspondent plus à la vitesse/fréquence du moteur ; il en résulte normalement une surtension ou un surcourant, qui déclenche une alarme verrouillée. P 2.3.6 Action perte de puissance peut être programmé pour éviter cette situation. Sélectionner la fonction avec laquelle le variateur de fréquence doit agir lorsque le seuil du P 2.3.6 Action perte de puissance au défaut réseau est atteint. Voici les sélections pour le paramètre.

<span id="page-109"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de fonction|Le variateur de fréquence ne compense pas une interruption du<br>réseau. La tension sur le bus CC chute rapidement et la commande<br>du moteur est perdue en quelques millisecondes ou secondes. On<br>obtient alors une alarme verrouillée.|
|1|Décélération ctrlée|Le variateur de fréquence garde le contrôle du moteur et effectue<br>une rampe de décélération contrôlée à partir duP 2.3.7 Limite<br>perte de puissance du contrôleur. La rampe suit le réglage duP<br>5.7.7 Temps rampe arrêt rapide. Cette sélection est utile dans<br>les applications de pompe, où l’inertie est faible et la friction<br>importante. Lorsque l’alimentation secteur est rétablie, la<br>fréquence de sortie accélère le moteur jusqu’à la vitesse de<br>référence (si la coupure secteur est prolongée, la rampe de<br>décélération contrôlée peut réduire la fréquence de sortie jusqu’à<br>0 tr/min, et au rétablissement du secteur, l’application accélère<br>de 0 tr/min à la vitesse de référence précédente via la rampe<br>d’accélération normale). Si l’énergie dans le bus CC disparaît avant<br>que le moteur ne décélère jusqu’à 0, le moteur passe en roue libre.|
|2|Décél. ctrlée&alarme|Cette sélection est identique à l’option[1] Décélération ctrlée, sauf<br>qu’avec l’option[2] Décél. ctrlée&alarme, un reset est nécessaire<br>pour démarrer après la mise sous tension.|
|3|Roue libre|Les centrifugeuses peuvent fonctionner pendant une heure sans<br>alimentation. Dans ces cas-là, il est possible de sélectionner une<br>fonction roue libre lors de l’interruption de réseau, associée à un|
|||démarrage à la volée au rétablissement du réseau.|

<span id="page-110"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|4|Sauvegarde cinétique|La sauvegarde cinétique garantit que le variateur de fréquence<br>continue de fonctionner tant qu’il reste de l’énergie dans le<br>système due à l’inertie issue du moteur et de la charge. Ceci est<br>permis par la conversion de l’énergie mécanique dans le circuit<br>intermédiaire CC et ainsi, par le maintien du contrôle du variateur<br>de fréquence et du moteur. L’exploitation contrôlée peut donc<br>être prolongée, en fonction de l’inertie dans le système. Pour<br>les ventilateurs, ce temps supplémentaire est généralement de<br>quelques secondes ; pour les pompes, il est de 2 secondes au<br>maximum ; pour les compresseurs, il ne s’agit que d’une fraction<br>de seconde. De nombreuses applications industrielles peuvent<br>prolonger l’exploitation contrôlée de plusieurs secondes, ce qui<br>suffit souvent au rétablissement du réseau.<br>Le niveau CC pendant[4] Sauvegarde cinétiqueest égal àP 2.3.7<br>Limite perte de puissance du contrôleurx 1,35. Si le réseau n’est<br>pas rétabli, UCC est maintenue aussi longtemps que possible<br>par une décélération jusqu’à 0 tr/min. Finalement, le variateur<br>de fréquence passe en roue libre. Si le réseau est rétabli pendant<br>la sauvegarde cinétique, UCC dépasseP 2.3.7 Limite perte de<br>puissance du contrôleurx 1,35. Ceci se détecte de l’une des façons<br>suivantes :<br>l<br>Si UCC >P 2.3.7 Limite perte de puissance du contrôleurx 1,35<br>x 1,05<br>l<br>Si la vitesse est supérieure à la référence. Ceci est pertinent si<br>le réseau est rétabli à un niveau inférieur au précédent, p. ex.<br>P 2.3.7 Limite perte de puissance du contrôleurx 1,35 x 1,02.<br>Cela ne répond pas au critère précédent, et le variateur de<br>fréquence essaie alors de réduire UCC àP 2.3.7 Limite perte de<br>puissance du contrôleurx 1,35 en augmentant la vitesse. Cela<br>ne peut pas fonctionner car le réseau ne peut pas être abaissé.<br>l<br>En mode moteur. Le même mécanisme qu’au point précédent,<br>mais avec l’inertie qui empêche la vitesse de dépasser la<br>vitesse de référence. Cela fait passer le moteur en mode<br>moteur jusqu’à ce que la vitesse dépasse la vitesse de<br>référence, auquel cas la situation ci-dessus survient. Au lieu<br>d’attendre cela, le critère présent se présente.|
|5<br>6|Sauvegarde cinétique, déclenchement<br>Défaut|La différence entre la sauvegarde cinétique avec ou sans arrêt<br>est que la dernière comporte toujours une décélération jusqu’à<br>0 tr/min, indépendamment du rétablissement de l’alimentation<br>réseau. La fonction est conçue de manière à ne pas détecter le<br>rétablissement du réseau. C’est pourquoi le niveau sur le circuit<br>intermédiaire CC est relativement élevé pendant la rampe de<br>décélération.|

<span id="page-111"></span>

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|7|Niveau récup. cinétique et arrêt avec<br>récupération :|La sauvegarde cinétique avec récupération combine les fonctions<br>de sauvegarde cinétique et de sauvegarde cinétique avec<br>arrêt. Elle permet de sélectionner l’une ou l’autre, selon une<br>vitesse de récupération qui peut être définie auP 2.3.8 Niveau<br>récup. Sauvegarde cin.&arrêtpour permettre la détection du<br>rétablissement du réseau. Si le réseau n’est pas rétabli, le variateur<br>de fréquence décélère jusqu’à 0 tr/min et s’arrête. Si le réseau<br>est rétabli alors que la sauvegarde cinétique est à une vitesse<br>supérieure à la valeur définie auP 2.3.8 Niveau récup. Sauvegarde<br>cin.&arrêt, le fonctionnement normal reprend. Cela équivaut à<br>[4] Sauvegarde cinétique. Le niveau CC pendant[7] Sauvegarde<br>cinétiqueestP 2.3.7 Limite perte de puissance du contrôleurx 1,35.<br>Si le réseau est rétabli alors que la sauvegarde cinétique est à une<br>vitesse inférieure auP 2.3.8 Niveau récup. Sauvegarde cin.&arrêt,<br>le variateur de fréquence décélère jusqu’à 0 tr/min en utilisant la<br>rampe, puis s’arrête.|
|10|Rampe de décélération rapide|L’objectif de cette fonction est de gérer la chute de tension<br>secteur dans les applications à faible inertie, où le variateur doit<br>continuer à fonctionner pour assurer une protection anti-panne,<br>en réduisant la vitesse jusqu’à ce que le réseau revienne à la<br>tension maximale. Pendant la chute de tension, la vitesse décélère<br>à l’aide duP 5.7.7 Temps rampe arrêt rapidejusqu’au retour de<br>la tension. Ensuite, la rampe d’accélération normale est utilisée.<br>Le bus CC n’est pas régulé, car cela n’est pas possible dans une<br>application à faible inertie sans puissance générative dans le<br>moteur/la charge. Pour s’assurer que la fonction est activée, régler<br>leP 2.3.7 Limite perte de puissance du contrôleurà une valeur<br>supérieure au niveau de chute de tension prévu. La rampe de<br>décélération rapide doit être réglée pour être assez rapide pour<br>résister à une chute de charge significative, de façon à permettre<br>au contrôle de fonctionner à une tension réduite ; elle doit en<br>outre être suffisamment lente pour - si possible - ne pas atteindre<br>l’arrêt avant le retour de la tension. Si la vitesse atteint 0, elle y<br>reste jusqu’à ce que la tension revienne, puis accélère en rampe. Si<br>un défaut est nécessaire à l’arrêt, il peut être programmé dans le<br>SLC.|

![](../_img/p0111-02.png){width=682px}

**Illustration 70: Sauvegarde cinétique**

<span id="page-112"></span>

![](../_img/p0112-01.png){width=682px}

**Illustration 71: Déclenchement sauvegarde cinétique**

#### P 2.3.7 Limite perte de puissance du contrôleur

Saisir la tension réseau à laquelle la fonction sélectionnée au P 2.3.6 Action perte de puissance est activée. Ce paramètre définit la tension seuil à laquelle la fonction sélectionnée au P 2.3.6 Action perte de puissance est activée. En fonction de la qualité de l’alimentation, considérer de sélectionner 90 % du réseau nominal comme niveau de détection. Pour une alimentation de 380 V, P 2.3.7 Limite perte de puissance du contrôleur doit être réglé sur 342 V. Il en résulte un niveau de détection CC de 462 V (P 2.3.7 Limite perte de puissance du contrôleur x 1,35).

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (100-800)|
|---|---|---|---|
|**Numéro de**|1411|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P 2.3.8 Niveau Backup Trip Recovery Level

Saisir le niveau de récupération après sauvegarde cinétique avec arrêt pour l’application. Ce niveau de récupération correspond à la vitesse minimale du moteur à laquelle le variateur de fréquence doit accélérer.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|1415|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

#### P 2.3.9 Niveau de perte de phase réseau rapide

Le réglage du paramètre sur une valeur inférieure rend la détection plus sensible, et le réglage du paramètre sur une valeur supérieure rend la détection moins sensible.

|**Valeur par défaut :**|300|**Type de paramètre :**|Plage (0-500)|
|---|---|---|---|
|**Numéro de**|1417|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P 2.3.10 Puissance min. de perte de phase réseau rapide

La détection rapide n’est pas activée si la puissance réelle est inférieure à la valeur spécifiée dans le paramètre.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0-100)|
|---|---|---|---|
|**Numéro de**|1418|**Unité :**|%|
|**paramètre :**||||

![](../_img/p0112-15.png){width=701px}

<span id="page-113"></span>

|**Type de données :**<br>uint16|**Type d’accès :**<br>Lecture/écriture|
|---|---|

#### P 2.3.13 Freinage CC auto

Fonction de protection contre les surtensions en roue libre dans un environnement de réseau IT. Ce paramètre est actif uniquement si [1] Actif est sélectionné dans ce paramètre et si les options de réseau IT sont sélectionnées au P 1.2.2 Type de réseau.

|**Valeur par défaut :**|1 [Actif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|7|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif|La fonction n’est pas active.|
|1|Actif|La fonction est active.|

#### P 2.3.14 Fréquence de sortie max.

Saisir la valeur de fréquence de sortie max. Le P 2.3.14 Fréquence de sortie max. spécifie la limite absolue de la fréquence de sortie du variateur de fréquence pour améliorer la sécurité dans des applications dans lesquelles une vitesse excessive accidentelle doit être évitée. Cette limite absolue s’applique à toutes les configurations, indépendamment du réglage du P 5.4.2 Mode Config.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0-500)|
|---|---|---|---|
|**Numéro de**|419|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche. La fréquence de sortie maximale ne doit pas dépasser 10 % de la fréquence de commutation de l’onduleur du P 2.4.3 Fréquence de commutation.

#### P 2.3.15 Action en cas de défaut de l’onduleur

Sélectionner comment le variateur de fréquence réagit en cas de surtension, de surcourant, de court-circuit ou de défaut de mise à la terre.

|**Valeur par défaut :**|1 [Avertissement]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1427|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Alarme|Désactiver les filtres de protection et arrêter au 1er défaut.|
|1|Avertissement|Exécuter les filtres de protection normalement.|

<span id="page-114"></span>

#### P 2.3.16 Fonct. en surcharge onduleur

Si le variateur de fréquence émet un avert. de surcharge onduleur, choisir entre continuer et probablement disjoncter le variateur ou déclasser le courant de sortie.

|**Valeur par défaut :**|0 [Arrêt]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1461|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|
|**Numéro de sélection**||**Nom de la sélection**||
|0||Alarme||
|1||Déclasser||

#### P 2.3.17 Avertissement température réglable

Ce paramètre permet d’avertir que la température du radiateur est élevée, c.-à-d. température ambiante élevée ou charge plus élevée. Un arrêt peut se produire si la condition n’est pas corrigée. Lorsque P 2.1.9 Température du radiateur plus la valeur définie dans le paramètre est supérieur à la valeur max., le bit 29 AVERTISSEMENT_NETTOYAGE_RADIATEUR est défini dans le P 5.1.10 Mot état élargi. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque la limite spécifiée au paramètre est atteinte.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (dépend de la taille)|
|---|---|---|---|
|**Numéro de**|442|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

## 7.3.3 Modulation (indice de menu 2.4)

#### P 2.4.2 Fréquence de commutation min.

Régler la fréquence de commutation min. permise par l’application.

|**Valeur par défaut :**<br>2 [2.0 kHz]|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**<br>1463|**Unité :**|–|
|**Type de données :**<br>enum|**Type d’accès :**|Lecture/écriture|
|**Numéro de sélection**|**Nom de la sélection**||
|2|2.0 kHz||
|3|3.0 kHz||
|4|4.0 kHz||
|5|5.0 kHz||
|6|6.0 kHz||
|7|8.0 kHz||
|8|10.0 kHz||
|9|12.0 kHz||
|10|16.0 kHz||

![](../_img/p0114-11.png){width=701px}

<span id="page-115"></span>

#### P 2.4.3 Fréquence de commutation

Régler la fréquence de commutation afin de trouver un juste équilibre entre le bruit acoustique du moteur et les pertes thermiques dans le variateur de fréquence. En augmentant la fréquence de commutation, le bruit est réduit mais les pertes thermiques sont accrues.

|**Valeur par défaut :**<br>4 [4.0 kHz]|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**<br>1401|**Unité :**|–|
|**Type de données :**<br>enum|**Type d’accès :**|Lecture/écriture|
|**Numéro de sélection**|**Nom de la sélection (dépe**|**nd de la taille)**|
|2|2.0 kHz||
|3|3.0 kHz||
|4|4.0 kHz||
|5|5.0 kHz||
|6|6.0 kHz||
|7|8.0 kHz||
|8|10.0 kHz||
|9|12.0 kHz||
|10|16.0 kHz||

**REMARQUE**

Le choix de la fréquence de commutation ouverte dépend du modèle de variateur.

#### P 2.4.5 Surmodulation

Utiliser ce paramètre pour activer ou désactiver la surmodulation de la tension de sortie. Sélectionner [1] Actif pour obtenir une tension du bus CC et un couple supplémentaires sur l’arbre moteur. Sélectionner [0] Off afin d’empêcher toute ondulation du couple sur l’arbre moteur.

Le variateur offre une fonction permettant d’améliorer l’efficacité du système en régulant la tension de sortie maximale à la valeur nominale du moteur. Cette fonction est essentielle car les variateurs peuvent être alimentés par différents réseaux d’alimentation. Si la tension appliquée dépasse la puissance nominale du moteur, par exemple en appliquant plus de 380 V à un moteur de 380 V, cela augmente les pertes fers, ce qui réduit l’efficacité du moteur et de l’ensemble du système. Sélectionner [3] Limit Output Voltage pour s’assurer que la tension de sortie du variateur ne dépasse pas la valeur spécifiée dans le réglage _Tension nominale du moteur_ .

|**Valeur par défaut :**|1 [Actif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1403|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

<span id="page-116"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif|Afin d’empêcher toute ondulation du couple sur l’arbre moteur,<br>sélectionner[0] Inactifpour que la tension de sortie ne soit pas<br>surmodulée. Cette fonction peut s’avérer judicieuse pour des<br>applications comme les rectifieuses.|
|1|Actif|Sélectionner[1] Actifpour activer la fonction de surmodulation<br>pour la tension de sortie. Sélectionner ce réglage lorsqu’il est<br>nécessaire d’avoir une tension de sortie supérieure à 95 % de<br>la tension d’entrée (typiquement en cas de fonctionnement<br>sursynchrone). La tension de sortie est augmentée selon le degré<br>de surmodulation.|
|||**REMARQUE**|
|||La surmodulation entraîne une ondulation du couple<br>accrue alors que les harmoniques augmentent.|
|3|Limit Output Voltage|Sélectionner[3] Limit Output Voltagepour s’assurer que la tension<br>de sortie du variateur ne dépasse pas la valeur spécifiée dans le<br>réglage_Tension nominale du moteur_.|

## 7.3.4 Contrôle du bus CC (indice de menu 2.5)

#### P 2.5.1 Facteur gain amort.

Coefficient d’amortissement pour la compensation de la tension du circuit intermédiaire. Voir P 2.5.2 Compensation bus CC.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0-100)|
|---|---|---|---|
|**Numéro de**|1408|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

#### P 2.5.2 Compensation bus CC

Activer la compensation du bus CC pour réduire les ondulations dans la tension du bus CC (recommandé pour la plupart des applications).

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1451|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|
|**Numéro de sélection**||**Nom de la sélection**||
|0||Inactif||
|1||On||

<span id="page-117"></span>

## 7.3.5 Limite de courant de sortie (indice de menu 2.7)

#### P 2.7.1 Limite de courant de sortie %

Saisir la limite de courant pour le fonctionnement en mode moteur et générateur. Le paramètre est modifié automatiquement si le P

4.2.2.3 Courant nominal du moteur est mis à jour.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0-1000)|
|---|---|---|---|
|**Numéro de**|418|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

Il s’agit d’une véritable fonction de limite de courant qui continue de s’exécuter dans la plage hypersynchrone. Cependant, en raison de l’affaiblissement de champ, le couple du moteur baisse en conséquence à la limite du courant, lorsque la tension cesse d’augmenter audessus de la vitesse synchronisée du moteur.

#### P 2.7.2 Limite de courant Kp

Saisir le gain proportionnel du contrôleur de limite de courant. Plus la valeur sélectionnée est élevée, plus le contrôleur réagit rapidement, mais cela peut réduire la stabilité.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0-500)|
|---|---|---|---|
|**Numéro de**|1430|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P 2.7.3 Limite de courant Ti

Saisir le temps d’intégration du contrôleur de la limite de courant. Plus la valeur sélectionnée est basse, plus le contrôleur réagit rapidement, mais cela peut réduire la stabilité.

|**Valeur par défaut :**|0,02|**Type de paramètre :**|Plage (0,002-2,000)|
|---|---|---|---|
|**Numéro de**|1431|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P 2.7.4 Ctrl.I limite, tps filtre

Saisir la période de temps de filtre pour le filtre passe-bas du contrôleur de limite de courant. Le filtre utilise la valeur moyenne sur toute la période. Le réglage d’une période plus courte permet au contrôleur de réagir plus vite aux variations de courant.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (1,0-100,0)|
|---|---|---|---|
|**Numéro de**|1432|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

#### P 2.7.5 Délais Al./Limit.C

Un avertissement se déclenche lorsque le courant de sortie atteint la limite de courant (P 2.7.1 Limite de courant de sortie %). Si cet avertissement de limite de courant est présent en permanence pour la période spécifiée dans ce paramètre, le variateur de fréquence s’arrête. Saisir 60 s = OFF (INACTIF) pour désactiver la fonction.

|**Valeur par défaut :**<br>60<br>**Type de paramètre :**|Plage (0-60)|
|---|---|

<span id="page-118"></span>

|**Numéro de**|1424|**Unité :**|s|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|
