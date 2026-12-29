# 7.3 Conversion de puissance et bus CC (indice de menu 2)

## 7.3.1 État (indice de menu 2.1)

#### P 2.1.1 Tension bus CC

Afficher la tension du bus CC dans le variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-65535)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1630</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 2.1.2 Thermique onduleur

Afficher le pourcentage de charge thermique du variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-255)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1635</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 2.1.3 Courant nominal de l’unité

Indiquer le courant nominal de l’onduleur, qui doit correspondre aux données de la plaque signalétique sur le moteur connecté. Les données sont utilisées pour le calcul du couple et de la protection du moteur contre la surcharge.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-655,35)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1636</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 2.1.5 Limite de courant de sortie

Indiquer le courant maximal de l’onduleur, qui doit correspondre aux données de la plaque signalétique sur le moteur connecté. Les données sont utilisées pour le calcul du couple et de la protection surcharge moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-655,35)</td></tr>
</table>
</div>

<span id="page-107"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>1637</td><td><strong>Unité :</strong></td><td>A</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 2.1.9 Temp. radiateur

Indiquer la température du radiateur du variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-128-127)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1634</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int8</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

#### P 2.1.10 Fréquence de commutation en temps réel

Afficher la fréquence de commutation réelle. La fréquence de commutation réelle ne peut pas être identique à la valeur définie au P 2.4.3 Fréquence de commutation en raison d’un déclassement interne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-32)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1866</td><td><strong>Unité :</strong></td><td>kHz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int8</td><td><strong>Type d’accès :</strong></td><td>Lecture</td></tr>
</table>
</div>

## 7.3.2 Protection (indice de menu 2.3)

#### P 2.3.1 Activation du contrôleur de surtension

Sélectionner pour activer ou désactiver le contrôle de surtension (OVC) afin de réduire le risque d’arrêt du variateur de fréquence en raison d’une surtension sur le bus CC, provoquée par la puissance génératrice de la charge.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>217</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-108"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Aucune fonction OVC requise.</td></tr>
<tr><td>1</td><td>Activé (pas à l’arrêt)</td><td>Active la fonction OVC sauf en cas d’utilisation d’un signal d’arrêt pour arrêter le variateur de fréquence.</td></tr>
<tr><td>2</td><td>Activer</td><td>Active la fonction OVC.<br><strong>ATTENTION</strong><br>BLESSURES ET DOMMAGES À L’ÉQUIPEMENT<br>L’activation de la fonction OVC dans des applications de levage peut endommager l’équipement et causer des blessures.<br>• NE PAS activer la fonction OVC dans les applications de levage.</td></tr>
</table>
</div>

#### P 2.3.2 Contrôleur de surtension Kp

Ce paramètre permet d’ajuster le gain de surtension pour P 2.3.1 Contrôle Surtension. Il n’est pas nécessaire de modifier ce paramètre pour des applications normales.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>219</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.3.6 Action perte de puissance

Sélectionner l’action du variateur de fréquence lorsque la tension réseau chute en dessous de la limite définie au P 2.3.7 Limite perte de puissance du contrôleur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Pas de fonction]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1410</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Ce paramètre est généralement utilisé lors d’interruptions réseau (creux de tension) très brèves. À une charge totale et avec une brève interruption de la tension, la tension CC des condensateurs principaux chute rapidement. Pour les variateurs de fréquence plus puissants, cela ne prend que quelques millisecondes pour que le niveau CC baisse à environ 373 V CC et que les IGBT ne se déclenchent et ne perdent le contrôle du moteur. Lorsque l’alimentation réseau est rétablie et que les IGBT redémarrent, la fréquence de sortie et le vecteur de tension ne correspondent plus à la vitesse/fréquence du moteur ; il en résulte normalement une surtension ou un surcourant, qui déclenche une alarme verrouillée. P 2.3.6 Action perte de puissance peut être programmé pour éviter cette situation. Sélectionner la fonction avec laquelle le variateur de fréquence doit agir lorsque le seuil du P 2.3.6 Action perte de puissance au défaut réseau est atteint. Voici les sélections pour le paramètre.

<span id="page-109"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de fonction</td><td>Le variateur de fréquence ne compense pas une interruption du réseau. La tension sur le bus CC chute rapidement et la commande du moteur est perdue en quelques millisecondes ou secondes. On obtient alors une alarme verrouillée.</td></tr>
<tr><td>1</td><td>Décélération ctrlée</td><td>Le variateur de fréquence garde le contrôle du moteur et effectue une rampe de décélération contrôlée à partir du P 2.3.7 Limite perte de puissance du contrôleur. La rampe suit le réglage du P 5.7.7 Temps rampe arrêt rapide. Cette sélection est utile dans<br>les applications de pompe, où l’inertie est faible et la friction importante. Lorsque l’alimentation secteur est rétablie, la fréquence de sortie accélère le moteur jusqu’à la vitesse de référence (si la coupure secteur est prolongée, la rampe de décélération contrôlée peut réduire la fréquence de sortie jusqu’à 0 tr/min, et au rétablissement du secteur, l’application accélère de 0 tr/min à la vitesse de référence précédente via la rampe d’accélération normale). Si l’énergie dans le bus CC disparaît avant que le moteur ne décélère jusqu’à 0, le moteur passe en roue libre.</td></tr>
<tr><td>2</td><td>Décél. ctrlée&amp;alarme</td><td>Cette sélection est identique à l’option [1] Décélération ctrlée, sauf qu’avec l’option [2] Décél. ctrlée&amp;alarme, un reset est nécessaire pour démarrer après la mise sous tension.</td></tr>
<tr><td>3</td><td>Roue libre</td><td>Les centrifugeuses peuvent fonctionner pendant une heure sans alimentation. Dans ces cas-là, il est possible de sélectionner une fonction roue libre lors de l’interruption de réseau, associée à un démarrage à la volée au rétablissement du réseau.</td></tr>
</table>
</div>

<span id="page-110"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>4</td><td>Sauvegarde cinétique</td><td>La sauvegarde cinétique garantit que le variateur de fréquence continue de fonctionner tant qu’il reste de l’énergie dans le système due à l’inertie issue du moteur et de la charge. Ceci est permis par la conversion de l’énergie mécanique dans le circuit intermédiaire CC et ainsi, par le maintien du contrôle du variateur de fréquence et du moteur. L’exploitation contrôlée peut donc être prolongée, en fonction de l’inertie dans le système. Pour<br>les ventilateurs, ce temps supplémentaire est généralement de quelques secondes ; pour les pompes, il est de 2 secondes au maximum ; pour les compresseurs, il ne s’agit que d’une fraction de seconde. De nombreuses applications industrielles peuvent prolonger l’exploitation contrôlée de plusieurs secondes, ce qui suffit souvent au rétablissement du réseau.<br>Le niveau CC pendant [4] Sauvegarde cinétique est égal à P 2.3.7 Limite perte de puissance du contrôleur x 1,35. Si le réseau n’est pas rétabli, UCC est maintenue aussi longtemps que possible<br>par une décélération jusqu’à 0 tr/min. Finalement, le variateur<br>de fréquence passe en roue libre. Si le réseau est rétabli pendant la sauvegarde cinétique, UCC dépasse P 2.3.7 Limite perte de puissance du contrôleur x 1,35. Ceci se détecte de l’une des façons suivantes :<br>• Si UCC &gt; P 2.3.7 Limite perte de puissance du contrôleur x 1,35 x 1,05<br>• Si la vitesse est supérieure à la référence. Ceci est pertinent si le réseau est rétabli à un niveau inférieur au précédent, p. ex. P 2.3.7 Limite perte de puissance du contrôleur x 1,35 x 1,02. Cela ne répond pas au critère précédent, et le variateur de fréquence essaie alors de réduire UCC à P 2.3.7 Limite perte de puissance du contrôleur x 1,35 en augmentant la vitesse. Cela ne peut pas fonctionner car le réseau ne peut pas être abaissé.<br>• En mode moteur. Le même mécanisme qu’au point précédent, mais avec l’inertie qui empêche la vitesse de dépasser la vitesse de référence. Cela fait passer le moteur en mode moteur jusqu’à ce que la vitesse dépasse la vitesse de référence, auquel cas la situation ci-dessus survient. Au lieu d’attendre cela, le critère présent se présente.</td></tr>
<tr><td>5</td><td>Sauvegarde cinétique, déclenchement</td><td>La différence entre la sauvegarde cinétique avec ou sans arrêt<br>est que la dernière comporte toujours une décélération jusqu’à<br>0 tr/min, indépendamment du rétablissement de l’alimentation réseau. La fonction est conçue de manière à ne pas détecter le rétablissement du réseau. C’est pourquoi le niveau sur le circuit intermédiaire CC est relativement élevé pendant la rampe de décélération.</td></tr>
<tr><td>6</td><td>Défaut</td><td></td></tr>
</table>
</div>

<span id="page-111"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>7</td><td>Niveau récup. cinétique et arrêt avec récupération :</td><td>La sauvegarde cinétique avec récupération combine les fonctions de sauvegarde cinétique et de sauvegarde cinétique avec<br>arrêt. Elle permet de sélectionner l’une ou l’autre, selon une vitesse de récupération qui peut être définie au P 2.3.8 Niveau récup. Sauvegarde cin.&amp;arrêt pour permettre la détection du rétablissement du réseau. Si le réseau n’est pas rétabli, le variateur de fréquence décélère jusqu’à 0 tr/min et s’arrête. Si le réseau<br>est rétabli alors que la sauvegarde cinétique est à une vitesse supérieure à la valeur définie au P 2.3.8 Niveau récup. Sauvegarde cin.&amp;arrêt, le fonctionnement normal reprend. Cela équivaut à [4] Sauvegarde cinétique. Le niveau CC pendant [7] Sauvegarde cinétique est P 2.3.7 Limite perte de puissance du contrôleur x 1,35. Si le réseau est rétabli alors que la sauvegarde cinétique est à une vitesse inférieure au P 2.3.8 Niveau récup. Sauvegarde cin.&amp;arrêt, le variateur de fréquence décélère jusqu’à 0 tr/min en utilisant la rampe, puis s’arrête.</td></tr>
<tr><td>10</td><td>Rampe de décélération rapide</td><td>L’objectif de cette fonction est de gérer la chute de tension secteur dans les applications à faible inertie, où le variateur doit continuer à fonctionner pour assurer une protection anti-panne, en réduisant la vitesse jusqu’à ce que le réseau revienne à la tension maximale. Pendant la chute de tension, la vitesse décélère à l’aide du P 5.7.7 Temps rampe arrêt rapide jusqu’au retour de<br>la tension. Ensuite, la rampe d’accélération normale est utilisée. Le bus CC n’est pas régulé, car cela n’est pas possible dans une application à faible inertie sans puissance générative dans le moteur/la charge. Pour s’assurer que la fonction est activée, régler le P 2.3.7 Limite perte de puissance du contrôleur à une valeur supérieure au niveau de chute de tension prévu. La rampe de décélération rapide doit être réglée pour être assez rapide pour résister à une chute de charge significative, de façon à permettre au contrôle de fonctionner à une tension réduite ; elle doit en outre être suffisamment lente pour - si possible - ne pas atteindre l’arrêt avant le retour de la tension. Si la vitesse atteint 0, elle y reste jusqu’à ce que la tension revienne, puis accélère en rampe. Si un défaut est nécessaire à l’arrêt, il peut être programmé dans le SLC.</td></tr>
</table>
</div>

![](../_img/p0111-02.png){width=682px}

**Illustration 70: Sauvegarde cinétique**

<span id="page-112"></span>

![](../_img/p0112-01.png){width=682px}

**Illustration 71: Déclenchement sauvegarde cinétique**

#### P 2.3.7 Limite perte de puissance du contrôleur

Saisir la tension réseau à laquelle la fonction sélectionnée au P 2.3.6 Action perte de puissance est activée. Ce paramètre définit la tension seuil à laquelle la fonction sélectionnée au P 2.3.6 Action perte de puissance est activée. En fonction de la qualité de l’alimentation, considérer de sélectionner 90 % du réseau nominal comme niveau de détection. Pour une alimentation de 380 V, P 2.3.7 Limite perte de puissance du contrôleur doit être réglé sur 342 V. Il en résulte un niveau de détection CC de 462 V (P 2.3.7 Limite perte de puissance du contrôleur x 1,35).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (100-800)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1411</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.3.8 Niveau Backup Trip Recovery Level

Saisir le niveau de récupération après sauvegarde cinétique avec arrêt pour l’application. Ce niveau de récupération correspond à la vitesse minimale du moteur à laquelle le variateur de fréquence doit accélérer.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1415</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.3.9 Niveau de perte de phase réseau rapide

Le réglage du paramètre sur une valeur inférieure rend la détection plus sensible, et le réglage du paramètre sur une valeur supérieure rend la détection moins sensible.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>300</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-500)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1417</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.3.10 Puissance min. de perte de phase réseau rapide

La détection rapide n’est pas activée si la puissance réelle est inférieure à la valeur spécifiée dans le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1418</td><td><strong>Unité :</strong></td><td>%</td></tr>
</table>
</div>

![](../_img/p0112-15.png){width=701px}

<span id="page-113"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.3.13 Freinage CC auto

Fonction de protection contre les surtensions en roue libre dans un environnement de réseau IT. Ce paramètre est actif uniquement si [1] Actif est sélectionné dans ce paramètre et si les options de réseau IT sont sélectionnées au P 1.2.2 Type de réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Actif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>La fonction n’est pas active.</td></tr>
<tr><td>1</td><td>Actif</td><td>La fonction est active.</td></tr>
</table>
</div>

#### P 2.3.14 Fréquence de sortie max.

Saisir la valeur de fréquence de sortie max. Le P 2.3.14 Fréquence de sortie max. spécifie la limite absolue de la fréquence de sortie du variateur de fréquence pour améliorer la sécurité dans des applications dans lesquelles une vitesse excessive accidentelle doit être évitée. Cette limite absolue s’applique à toutes les configurations, indépendamment du réglage du P 5.4.2 Mode Config.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-500)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>419</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche. La fréquence de sortie maximale ne doit pas dépasser 10 % de la fréquence de commutation de l’onduleur du P 2.4.3 Fréquence de commutation.

#### P 2.3.15 Action en cas de défaut de l’onduleur

Sélectionner comment le variateur de fréquence réagit en cas de surtension, de surcourant, de court-circuit ou de défaut de mise à la terre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Avertissement]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1427</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Alarme</td><td>Désactiver les filtres de protection et arrêter au 1er défaut.</td></tr>
<tr><td>1</td><td>Avertissement</td><td>Exécuter les filtres de protection normalement.</td></tr>
</table>
</div>

<span id="page-114"></span>

#### P 2.3.16 Fonct. en surcharge onduleur

Si le variateur de fréquence émet un avert. de surcharge onduleur, choisir entre continuer et probablement disjoncter le variateur ou déclasser le courant de sortie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Arrêt]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1461</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Alarme</td></tr>
<tr><td>1</td><td>Déclasser</td></tr>
</table>
</div>

#### P 2.3.17 Avertissement température réglable

Ce paramètre permet d’avertir que la température du radiateur est élevée, c.-à-d. température ambiante élevée ou charge plus élevée. Un arrêt peut se produire si la condition n’est pas corrigée. Lorsque P 2.1.9 Température du radiateur plus la valeur définie dans le paramètre est supérieur à la valeur max., le bit 29 AVERTISSEMENT_NETTOYAGE_RADIATEUR est défini dans le P 5.1.10 Mot état élargi. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque la limite spécifiée au paramètre est atteinte.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (dépend de la taille)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>442</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.3.3 Modulation (indice de menu 2.4)

#### P 2.4.2 Fréquence de commutation min.

Régler la fréquence de commutation min. permise par l’application.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2 [2.0 kHz]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1463</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>2</td><td>2.0 kHz</td></tr>
<tr><td>3</td><td>3.0 kHz</td></tr>
<tr><td>4</td><td>4.0 kHz</td></tr>
<tr><td>5</td><td>5.0 kHz</td></tr>
<tr><td>6</td><td>6.0 kHz</td></tr>
<tr><td>7</td><td>8.0 kHz</td></tr>
<tr><td>8</td><td>10.0 kHz</td></tr>
<tr><td>9</td><td>12.0 kHz</td></tr>
<tr><td>10</td><td>16.0 kHz</td></tr>
</table>
</div>

![](../_img/p0114-11.png){width=701px}

<span id="page-115"></span>

#### P 2.4.3 Fréquence de commutation

Régler la fréquence de commutation afin de trouver un juste équilibre entre le bruit acoustique du moteur et les pertes thermiques dans le variateur de fréquence. En augmentant la fréquence de commutation, le bruit est réduit mais les pertes thermiques sont accrues.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4 [4.0 kHz]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1401</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection (dépend de la taille)</strong></th></tr>
<tr><td>2</td><td>2.0 kHz</td></tr>
<tr><td>3</td><td>3.0 kHz</td></tr>
<tr><td>4</td><td>4.0 kHz</td></tr>
<tr><td>5</td><td>5.0 kHz</td></tr>
<tr><td>6</td><td>6.0 kHz</td></tr>
<tr><td>7</td><td>8.0 kHz</td></tr>
<tr><td>8</td><td>10.0 kHz</td></tr>
<tr><td>9</td><td>12.0 kHz</td></tr>
<tr><td>10</td><td>16.0 kHz</td></tr>
</table>
</div>

**REMARQUE**

Le choix de la fréquence de commutation ouverte dépend du modèle de variateur.

#### P 2.4.5 Surmodulation

Utiliser ce paramètre pour activer ou désactiver la surmodulation de la tension de sortie. Sélectionner [1] Actif pour obtenir une tension du bus CC et un couple supplémentaires sur l’arbre moteur. Sélectionner [0] Off afin d’empêcher toute ondulation du couple sur l’arbre moteur.

Le variateur offre une fonction permettant d’améliorer l’efficacité du système en régulant la tension de sortie maximale à la valeur nominale du moteur. Cette fonction est essentielle car les variateurs peuvent être alimentés par différents réseaux d’alimentation. Si la tension appliquée dépasse la puissance nominale du moteur, par exemple en appliquant plus de 380 V à un moteur de 380 V, cela augmente les pertes fers, ce qui réduit l’efficacité du moteur et de l’ensemble du système. Sélectionner [3] Limit Output Voltage pour s’assurer que la tension de sortie du variateur ne dépasse pas la valeur spécifiée dans le réglage _Tension nominale du moteur_ .

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Actif]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1403</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre :

<span id="page-116"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td>Afin d’empêcher toute ondulation du couple sur l’arbre moteur, sélectionner [0] Inactif pour que la tension de sortie ne soit pas surmodulée. Cette fonction peut s’avérer judicieuse pour des applications comme les rectifieuses.</td></tr>
<tr><td>1</td><td>Actif</td><td>Sélectionner [1] Actif pour activer la fonction de surmodulation pour la tension de sortie. Sélectionner ce réglage lorsqu’il est nécessaire d’avoir une tension de sortie supérieure à 95 % de<br>la tension d’entrée (typiquement en cas de fonctionnement sursynchrone). La tension de sortie est augmentée selon le degré de surmodulation.<br><strong>REMARQUE</strong><br>La surmodulation entraîne une ondulation du couple<br>accrue alors que les harmoniques augmentent.</td></tr>
<tr><td>3</td><td>Limit Output Voltage</td><td>Sélectionner [3] Limit Output Voltage pour s’assurer que la tension de sortie du variateur ne dépasse pas la valeur spécifiée dans le réglage Tension nominale du moteur.</td></tr>
</table>
</div>

## 7.3.4 Contrôle du bus CC (indice de menu 2.5)

#### P 2.5.1 Facteur gain amort.

Coefficient d’amortissement pour la compensation de la tension du circuit intermédiaire. Voir P 2.5.2 Compensation bus CC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1408</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.5.2 Compensation bus CC

Activer la compensation du bus CC pour réduire les ondulations dans la tension du bus CC (recommandé pour la plupart des applications).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1451</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td></tr>
<tr><td>1</td><td>On</td></tr>
</table>
</div>

<span id="page-117"></span>

## 7.3.5 Limite de courant de sortie (indice de menu 2.7)

#### P 2.7.1 Limite de courant de sortie %

Saisir la limite de courant pour le fonctionnement en mode moteur et générateur. Le paramètre est modifié automatiquement si le P

4.2.2.3 Courant nominal du moteur est mis à jour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>418</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Il s’agit d’une véritable fonction de limite de courant qui continue de s’exécuter dans la plage hypersynchrone. Cependant, en raison de l’affaiblissement de champ, le couple du moteur baisse en conséquence à la limite du courant, lorsque la tension cesse d’augmenter audessus de la vitesse synchronisée du moteur.

#### P 2.7.2 Limite de courant Kp

Saisir le gain proportionnel du contrôleur de limite de courant. Plus la valeur sélectionnée est élevée, plus le contrôleur réagit rapidement, mais cela peut réduire la stabilité.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-500)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1430</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.7.3 Limite de courant Ti

Saisir le temps d’intégration du contrôleur de la limite de courant. Plus la valeur sélectionnée est basse, plus le contrôleur réagit rapidement, mais cela peut réduire la stabilité.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,02</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,002-2,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1431</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.7.4 Ctrl.I limite, tps filtre

Saisir la période de temps de filtre pour le filtre passe-bas du contrôleur de limite de courant. Le filtre utilise la valeur moyenne sur toute la période. Le réglage d’une période plus courte permet au contrôleur de réagir plus vite aux variations de courant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (1,0-100,0)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1432</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 2.7.5 Délais Al./Limit.C

Un avertissement se déclenche lorsque le courant de sortie atteint la limite de courant (P 2.7.1 Limite de courant de sortie %). Si cet avertissement de limite de courant est présent en permanence pour la période spécifiée dans ce paramètre, le variateur de fréquence s’arrête. Saisir 60 s = OFF (INACTIF) pour désactiver la fonction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>60</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-60)</td></tr>
</table>
</div>

<span id="page-118"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>1424</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
