# 2.8 Structures de contrôle

## 2.8.1 Principe de contrôle

![](../_img/p0038-05.png){width=643px}

**Illustration 2.23 Structures de contrôle**

Le variateur de fréquence est un appareil haute performance destiné aux applications exigeantes. Il peut gérer divers types de principe de fonctionnement de moteur, tels que le mode spécial U/f et VVC<sup>plus</sup> , et il peut prendre en charge des moteurs asynchrones normaux à cage.

Le comportement relatif aux courts-circuits sur ce variateur de fréquence dépend des 3 transformateurs de courant dans les phases moteur.

Sélectionner un fonctionnement en boucle ouverte ou fermée avec le par. 1-00 Mode Config.

## 2.8.2 Structure de contrôle en boucle ouverte

![](../_img/p0038-11.png){width=641px}

*Illustration 2.24 Structure en boucle ouverte*

Dans la configuration représentée sur l'Illustration 2.24, le par.1-00 Mode Config. est réglé sur [0] Boucle ouverte. La référence résultante du système de gestion des références ou la référence locale est reçue et soumise à la limite de rampe et de vitesse avant d'être transmise au contrôle du moteur.

La sortie du contrôle du moteur est alors limitée par la limite de fréquence maximale.

<span id="page-39"></span>

## 2.8.3 Commande moteur PM/EC+

Le concept Danfoss EC+ offre la possibilité d'utiliser des moteurs PM à haute efficacité en taille de protection standard CEI commandés par des variateurs de fréquence Danfoss.

La procédure de mise en service est comparable à celle qui existe pour les moteurs asynchrones (à induction), utilisant la stratégie de commande PM Danfoss VVC<sup>plus</sup> .

## Avantages clients :

- Choix libre de la technologie du moteur (à aimant permanent ou à induction)

- Installation et fonctionnement identiques à ceux des moteurs à induction

- Choix des composants du système (p. ex. moteurs) indépendant du fabricant

- Efficacité supérieure du système en choisissant de meilleurs composants

- Mise à niveau possible des installations existantes

- Gamme de puissance : 1,1-22 kW

## 2.8.4 Dimensionnement du variateur de fréquence et du moteur PM

Les faibles inductances des moteurs PM peuvent provoquer des courants résiduels dans le variateur de fréquence.

Pour sélectionner le variateur de fréquence qui convient à un moteur PM donné, vérifier que :

- Le variateur de fréquence peut fournir la puissance et le courant requis dans toutes les conditions de fonctionnement.

- La puissance nominale du variateur de fréquence est égale ou supérieure à la puissance nominale du moteur.

- Dimensionner le variateur de fréquence pour une charge d'exploitation constante de 100 % avec une marge de sécurité suffisante.

Le courant (A) et la puissance nominale typique (kW) d'un moteur PM sont disponibles au chapitre chapitre 9.1 Tableaux d'alimentation secteur pour différentes tensions.

## Limites actuelles :

- Pour l'instant, prise en charge de 22 kW max.

- Pour l'instant, limité aux moteurs PM non saillants

- Filtres LC non pris en charge en combinaison avec les moteurs PM

- L'algorithme de contrôle de surtension n'est pas pris en charge en combinaison avec les moteurs PM

- L'algorithme de sauvegarde cinétique n'est pas pris en charge en combinaison avec les moteurs PM

- L'algorithme d'AMA n'est pas pris en charge en combinaison avec les moteurs PM

- Pas de détection de phase moteur manquante

- Pas de détection de blocage

- Pas de fonction ETR

<span id="page-40"></span>

## Exemples de dimensionnement pour une puissance nominale

## Exemple 1

- Taille du moteur PM : 1,5 kW/2,9 A

- Secteur : 3 x 400 V

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Variateur de fréquence</strong></th><th><strong>Typique [kW]</strong></th><th><strong>Typique [HP] à 460 V</strong></th><th><strong>Continu [A] (3 x 380-440 V)</strong></th><th><strong>Intermittent [A] (3 x 380-440 V)</strong></th><th><strong>Continu [A] (3 x 441-480 V)</strong></th><th><strong>Intermittent [A] (3 x 441-480 V)</strong></th></tr>
<tr><td>P1K1</td><td>1,1</td><td>1,5</td><td>3,0</td><td>3,3</td><td>2,7</td><td>3,0</td></tr>
<tr><td>P1K5</td><td>1,5</td><td>2,0</td><td>4,1</td><td>4,5</td><td>3,4</td><td>3,7</td></tr>
</table>
</div>

**Tableau 2.10 Données de dimensionnement de variateurs de fréquence 1,1 et 1,5 kW**

Le courant nominal du moteur PM (2,9 A) correspond au courant nominal du variateur de fréquence 1,1 kW (3 A à 400 V) et du variateur de fréquence 1,5 kW (4,1 A à 400 V). Cependant, comme la puissance nominale du moteur est de 1,5 kW, le variateur de fréquence 1,5 kW constitue le bon choix.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Moteur</strong></th><th><strong>Variateur de fréquence 1,5 kW</strong></th></tr>
<tr><td>Puissance</td><td>1,5 kW</td><td>1,5 kW</td></tr>
<tr><td>Courant</td><td>2,9 A</td><td>4,1 A à 400 V</td></tr>
</table>
</div>

**Tableau 2.11 Variateur de fréquence correctement dimensionné**

## Exemple 2

- Taille du moteur PM : 5,5 kW/12,5 A

- Secteur : 3 x 400 V

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Variateur de fréquence</strong></th><th><strong>Typique [kW]</strong></th><th><strong>Typique [HP] à 460 V</strong></th><th><strong>Continu [A] (3 x 380-440 V)</strong></th><th><strong>Intermittent [A] (3 x 380-440 V)</strong></th><th><strong>Continu [A] (3 x 441-480 V)</strong></th><th><strong>Intermittent [A] (3 x 441-480 V)</strong></th></tr>
<tr><td>P4K0</td><td>4,0</td><td>5,0</td><td>10,0</td><td>11,0</td><td>8,2</td><td>9,0</td></tr>
<tr><td>P5K5</td><td>5,5</td><td>7,5</td><td>13,0</td><td>14,3</td><td>11,0</td><td>12,1</td></tr>
</table>
</div>

**Tableau 2.12 Données de dimensionnement des variateurs de fréquence 4,0 et 5,5 kW**

Le courant nominal du moteur PM (12,5 A) correspond au courant nominal du variateur de fréquence 5,5 kW (13 A à 400 V), et non pas au courant nominal du variateur de fréquence 4,0 kW (10 A à 400 V). Comme le courant nominal du moteur est de 5,5 kW, le variateur de fréquence 5,5 kW constitue le bon choix.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Moteur</strong></th><th><strong>Variateur de fréquence 5,5 kW</strong></th></tr>
<tr><td>Puissance</td><td>5,5 kW</td><td>5,5 kW</td></tr>
<tr><td>Courant</td><td>12,5 A</td><td>13 A à 400 V</td></tr>
</table>
</div>

**Tableau 2.13 Variateur de fréquence correctement dimensionné**

## 2.8.5 Contrôle local (Hand On) et distant (Auto On)

Le variateur de fréquence peut être actionné manuellement via le panneau de commande locale (LCP) ou à distance via les entrées analogiques et digitales et le bus série.

Si l'autorisation est donnée aux par. 0-40 Touche [Hand on] sur LCP, 0-41 Touche [Off] sur LCP, 0-42 Touche [Auto on] sur LCP et 0-43 Touche [Reset] sur LCP, il est possible de démarrer et d'arrêter le variateur de fréquence via le LCP à l'aide des touches [Hand on] et [Off]. Les alarmes peuvent être réinitialisées via la touche [Reset]. Après avoir appuyé sur la touche [Hand On], le variateur de fréquence passe en mode local (par défaut) et suit la référence locale définie à l'aide des touches [▲] et [▼].

<span id="page-41"></span>

Après avoir appuyé sur la touche [Auto On], le variateur de fréquence passe en mode Auto et suit (par défaut) la référence distante. Dans ce mode, il est possible de contrôler le variateur via les entrées digitales et diverses interfaces série (RS-485, USB ou un bus de terrain en option). Consulter des informations complémentaires concernant le démarrage, l'arrêt, les rampes variables et les configurations de paramètres, etc. dans le groupe de paramètres 5-1* Entrées digitales ou le groupe de paramètres 8-5* Communication série.

![](../_img/p0041-04.png){width=319px}

**Illustration 2.25 Touches d'exploitation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Hand Off</strong><br><strong>Auto</strong><br><strong>Touches du LCP</strong></th><th><strong>3-13 Type référence</strong></th><th><strong>Référence active</strong></th></tr>
<tr><td>Hand</td><td>Mode hand/auto</td><td>Local</td></tr>
<tr><td>Hand ⇒ Off</td><td>Mode hand/auto</td><td>Local</td></tr>
<tr><td>Auto</td><td>Mode Hand/Auto</td><td>A distance</td></tr>
<tr><td>Auto ⇒ Off</td><td>Mode hand/auto</td><td>A distance</td></tr>
<tr><td>Toutes les touches</td><td>Local</td><td>Local</td></tr>
<tr><td>Toutes les touches</td><td>A distance</td><td>A distance</td></tr>
</table>
</div>

**Tableau 2.14 Conditions d'activation des références locales/distantes**

Le Tableau 2.14 indique les conditions dans lesquelles la référence locale ou distante est active. L'une d'elles est toujours active, mais les deux ne peuvent pas l'être en même temps.

La référence locale force le mode de configuration sur boucle ouverte, quel que soit le réglage du par. 1-00 Mode Config.

La référence locale est restaurée à la mise hors tension.

## 2.8.6 Structure de commande en boucle fermée

Le contrôleur interne permet au variateur de fréquence de devenir partie intégrante du système contrôlé. Le variateur de fréquence reçoit un signal de retour d'un capteur du système. Il compare ensuite ce retour à une valeur de référence du point de consigne et détermine l'erreur éventuelle entre ces deux signaux. Il ajuste alors la vitesse du moteur pour corriger cette erreur.

Prenons par exemple une application de pompage où la vitesse de la pompe doit être régulée afin que la pression statique dans la conduite soit constante. La valeur de la pression statique souhaitée est fournie au variateur de fréquence comme référence du point de consigne. Un capteur mesure la pression statique réelle dans la conduite et la communique au variateur de fréquence par un signal de retour. Si le signal de retour est supérieur à la référence du point de consigne, le variateur de fréquence décélère pour réduire la pression. De la même façon, si la pression de la conduite est inférieure à la référence du point de consigne, le variateur de fréquence accélère automatiquement pour augmenter la pression fournie par la pompe.

<span id="page-42"></span>

![](../_img/p0042-03.png){width=591px}

**Illustration 2.26 Schéma fonctionnel du contrôleur en boucle fermée**

Alors que les valeurs par défaut du contrôleur en boucle fermée du variateur de fréquence offrent souvent des performances satisfaisantes, le contrôle du système peut souvent être optimisé en ajustant certains paramètres du contrôleur en boucle fermée. Il est également possible de régler automatiquement les constantes PI.

## 2.8.7 Traitement du retour

![](../_img/p0042-07.png){width=641px}

**Illustration 2.27 Schéma fonctionnel du traitement du signal de retour**

Le traitement du retour peut être configuré pour fonctionner avec des applications nécessitant un contrôle avancé, comme des points de consigne et des retours multiples. Trois types de contrôle sont fréquents.

## Zone unique, point de consigne unique

Zone unique, point de consigne unique est une configuration de base. Le point de consigne 1 est ajouté à toute autre référence (le cas échéant, se reporter à Utilisation des références) et un signal de retour est sélectionné au par. 20-20 Fonction de retour.

<span id="page-43"></span>

## Multizones, une seule consigne

Cette configuration utilise deux ou trois capteurs de retour mais un seul point de consigne. Les retours peuvent être ajoutés, enlevés (uniquement retour 1 et 2) ou répartis. De plus, la valeur maximale ou minimale peut être utilisée. Le point de consigne 1 est utilisé exclusivement dans cette configuration.

Si [13] Min consigne multiple est sélectionné, la paire consigne/signal de retour avec la plus grande différence contrôle la vitesse du variateur de fréquence. [14] Max consigne multiple tente de maintenir toutes les zones à leur consigne respective ou en dessous, tandis que [13] Min consigne multiple tente de maintenir toutes les zones à leur consigne ou au-dessus.

## Exemple

Dans une application à deux zones et deux points de consigne, le point de consigne de la zone 1 est 15 bar et le retour est 5,5 bar. Le point de consigne de la zone 2 est 4,4 bar et le retour est 4,6 bar. Si [14] Max consigne multiple est sélectionné, la consigne et le signal de retour de la zone 1 sont envoyés au régulateur PID, puisque la différence est la plus petite (le signal de retour est supérieur à la consigne, entraînant une différence négative). Si [13] Min consigne multiple est sélectionné, la consigne et le signal de retour de la zone 2 sont envoyés au régulateur PID, puisque la différence est plus importante (le signal de retour est inférieur à la consigne, entraînant une différence positive).

## 2.8.8 Conversion du signal de retour

Dans certaines applications, la conversion du signal de retour peut être utile. Par exemple, on peut utiliser un signal de pression pour fournir un retour de débit. Puisque la racine carrée de la pression est proportionnelle au débit, la racine carrée du signal de pression donne une valeur proportionnelle au débit. Ceci est indiqué sur l'Illustration 2.28.

![](../_img/p0043-10.png){width=322px}

**Illustration 2.28 Conversion du signal de retour**

<span id="page-44"></span>

## 2.8.9 Utilisation des références

## Détails du fonctionnement en boucle ouverte ou fermée

![](../_img/p0044-05.png){width=643px}

**Illustration 2.29 Schéma du bloc présentant la référence distante**

<span id="page-45"></span>

La référence distante est composée de :

## 2.8.10 Exemple de régulateur PID en boucle fermée

- Références prédéfinies.

- Références externes (entrées analogiques, entrées de fréquence impulsionnelle, entrées du potentiomètre digital et références du bus de communication série).

- Référence relative prédéfinie.

- Point de consigne contrôlé par le retour.

Le variateur de fréquence permet de programmer jusqu'à 8 références prédéfinies. La référence prédéfinie active peut être sélectionnée à l'aide des entrées digitales ou du bus de communication série. La référence peut également être fournie de manière externe, le plus souvent depuis une entrée analogique. Cette source externe est sélectionnée par l'un des trois paramètres de source de référence (3-15 Source référence 1, 3-16 Source référence 2 et 3-17 Source référence 3). Digipot est un potentiomètre digital. Il est fréquemment appelé contrôle d'accélération/ décélération ou contrôle de point variable. Pour le configurer, une entrée digitale est programmée pour augmenter la référence alors qu'une autre entrée digitale est programmée pour diminuer la référence. Une troisième entrée digitale peut être utilisée pour remettre à zéro la référence du Digipot. Toutes les sources de référence et la référence du bus sont ajoutées pour produire la référence externe totale. La référence externe, la référence prédéfinie ou la somme des 2 peut être sélectionnée en tant que référence active. Finalement, cette référence peut être mise à l'échelle en utilisant le par. 3-14 Réf.prédéf.relative.

La référence externe est calculée comme suit :

Y Référence = X + X × 100

où X correspond à la référence externe, à la référence prédéfinie ou à la somme des deux et Y au par. 3-14 Réf.prédéf.relative en [%].

Si Y, 3-14 Réf.prédéf.relative, est réglé sur 0 %, la référence n'est pas affectée par la mise à l'échelle.

![](../_img/p0045-14.png){width=307px}

**Illustration 2.30 Contrôle en boucle fermée pour un système de ventilation**

Dans un système de ventilation, la température doit pouvoir être maintenue à une valeur constante. La température souhaitée est réglée entre -5 et +35 °C à l'aide du potentiomètre 0-10 V. Comme il s'agit d'une application de refroidissement, si la température est audessus de la valeur du point de consigne, la vitesse du ventilateur doit être augmentée pour fournir une circulation d'air refroidissant plus élevée. Le capteur de température présente une plage de -10 à +40 °C et utilise un transmetteur à 2 fils pour fournir un signal de 4-20 mA. La plage de fréquence de sortie du variateur de fréquence est 10 à 50 Hz.

1. Démarrage/arrêt via un commutateur raccordé entre les bornes 12 (+24 V) et 18.

2. Référence de température via un potentiomètre (-5 à +35 °C, 0-10 V) raccordé aux bornes 50 (+10 V), 53 (entrée) et 55 (commune).

3. Signal de retour de température via un transmetteur (-10 à 40 °C, 4 à 20 mA) raccordé à la borne 54. Commutateur S202 derrière le LCP réglé sur ON (entrée de courant).

<span id="page-46"></span>

## Présentation de VLT® HVAC D...

## Manuel de configuration

![](../_img/p0046-03.png){width=307px}

![](../_img/p0046-04.png){width=292px}

*Illustration 2.31 Exemple de régulateur PID en boucle fermée*

## 2.8.11 Ordre de programmation

**AVIS!**

**Dans cet exemple, on suppose qu'un moteur à induction est utilisé, c.-à-d. que le par. 1-10 Construction moteur = [0] Asynchrone.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td colspan="3">1) Veiller à ce que le moteur fonctionne correctement. Procéder comme suit :</td></tr>
<tr><td>Régler les paramètres du moteur conformément aux données de la plaque signalétique.</td><td>1-2*</td><td>Tel que spécifié par la plaque signalétique du moteur</td></tr>
<tr><td>Lancer une adaptation automatique au moteur.</td><td>1-29</td><td>[1] AMA activée compl., puis lancer la fonction AMA.</td></tr>
<tr><td colspan="3">2) Vérifier que le moteur tourne dans le bon sens.</td></tr>
<tr><td>Lancer un contrôle de la rotation du moteur.</td><td>1-28</td><td>Si le moteur tourne dans le mauvais sens, couper l'alimentation secteur temporairement et inverser deux des phases du moteur.</td></tr>
<tr><td colspan="3">3) Veiller à ce que les limites du variateur soient réglées sur des valeurs sûres.</td></tr>
</table>
</div>

![](../_img/p0046-09.png){width=313px}

**Tableau 2.15 Ordre de programmation**

<span id="page-47"></span>

## 2.8.12 Ajustement du contrôleur en boucle fermée du variateur de fréquence

Une fois le contrôleur en boucle fermée du variateur de fréquence configuré, sa performance doit être testée. Dans de nombreux cas, sa performance peut être acceptable en utilisant les valeurs par défaut des par. 20-93 Gain proportionnel PID et 20-94 Tps intégral PID. Cependant, dans certains cas, il est utile d'optimiser ces valeurs de paramètres pour fournir une réponse plus rapide du système tout en contrôlant le dépassement de la vitesse.

## 2.8.13 Réglage PID manuel

1. Démarrer le moteur.

2. Régler le par. 20-93 Gain proportionnel PID sur 0,3 et l'augmenter jusqu'à ce que le signal de retour commence à osciller. Si nécessaire, démarrer et arrêter le variateur de fréquence ou modifier progressivement la référence du point de consigne pour tenter de provoquer une oscillation. Réduire ensuite le gain proportionnel PID jusqu'à ce que le signal de retour se stabilise. Réduire ensuite le gain proportionnel de 40-60 %.

3. Régler le par. 20-94 Tps intégral PID sur 20 s et diminuer la valeur jusqu'à ce que le signal de retour commence à osciller. Si nécessaire, démarrer et arrêter le variateur de fréquence ou modifier progressivement la référence du point de consigne pour tenter de provoquer une oscillation. Augmenter ensuite le temps intégral PID jusqu'à la stabilisation du signal de retour. Augmenter ensuite le temps intégral de 15-50 %.

4. Le par. 20-95 Temps de dérivée du PID doit être utilisé uniquement pour les systèmes à action très rapide. La valeur caractéristique est égale à 25 % du par. 20-94 Tps intégral PID. La fonction différentielle doit uniquement être utilisée une fois que le réglage du gain proportionnel et du temps intégral a été entièrement optimisé. Veiller à ce que les oscillations du signal de retour soient suffisamment atténuées par le filtre passebas (par. 6-16, 6-26, 5-54 ou 5-59, selon les besoins).

<span id="page-48"></span>
