# Manuel d'utilisation

```{admonition} Document d'origine
:class: note

- **Gamme** : iC2
- **Type** : Manuel
- **Langue** : Français
- **Pages** : 2
- **PDF officiel Danfoss** : <https://assets.danfoss.com/documents/latest/600731/document.pdf>
```

## Manuel d'utilisation

<span id="page-1"></span>

## *130R1215*

![](_img/p0001-03.png){width=66px}

##### M00330

AQ379331704297fr-010601Manuel d’utilisation

## Variateurs de fréquence iC2-Micro

### 1 Présentation

Ce manuel d’utilisation contient les informations nécessaires à l’installation et à la mise en service du variateur par du personnel qualifié. Lire et suivre les consignes pour utiliser le variateur en toute sécurité et de manière professionnelle.

Ne pas jeter d’équipement contenant des composants électriques avec les ordures ménagères. Un tel équipement doit être collecté séparément conformément à la législation locale en vigueur.

### 2 Sécurité

Faire particulièrement attention aux consignes de sécurité et aux avertissements d’ordre général afin d’éviter tout risque de décès, de blessures graves et de dégâts matériels.

**AVERTISSEMENT**

##### HAUTE TENSION

Les variateurs contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation réseau CA, à l’alimentation CC ou à la répartition de la charge.

 Pour éviter tout choc électrique, le variateur IP20 doit être installé dans une armoire ou avec un kit de conversion IP21. **DÉMARRAGE IMPRÉVU**

Le moteur peut démarrer à tout moment à partir du panneau de commande, des entrées E/S, du bus de terrain ou de MyDrive® Insight, lorsque le variateur est relié à l’alimentation de réseau CA, à l’alimentation CC ou aux bornes de répartition de charge.

**TEMPS DE DÉCHARGE**

Le variateur contient des condensateurs de bus CC qui peuvent rester chargés même lorsque le variateur n’est pas alimenté. Une haute tension peut être présente même lorsque les voyants d’avertissement sont éteints.

 Arrêter le moteur, couper le réseau CA et les moteurs à aimant permanent. Supprimer les alimentations du bus CC, y compris les batteries de secours, les alimentations UPS et les connexions du bus CC à d’autres variateurs.  Attendre que les condensateurs soient complètement déchargés et le vérifier par une mesure avant de procéder à un entretien ou à une réparation.

 Le temps d’attente minimum est de 4 minutes pour les variateurs MA01c–MA02c et MA01a–MA03a et de 15 minutes pour les variateurs MA04a–MA05a.

##### COURANT DE FUITE

Les courants de fuite du variateur dépassent 3,5 mA. S’assurer que la taille minimale du conducteur de terre est conforme aux réglementations de sécurité locales relatives aux équipements à courant de contact élevé.

### 3 Installation

#### 3.1 Encombrement

|Taille du<br>boîtier<br>de pro-|Hauteur<br>[mm (po)]|||Largeur<br>[mm (po)]||Profondeur<br>[mm (po)]<sup>(1)</sup>|Trous de<br>fixation<br>[mm (po)]|W<br>w<br>Ø A|
|---|---|---|---|---|---|---|---|---|
|tection|H|H1<sup>(2)</sup>|h|L|l|P|A|D|
|MA01c|150 (5,9)|216 (8,5)|140,4 (5,5)|70 (2,8)|55 (2,2)|143 (5,6)|4,5 (0,18)||
|MA02c|176 (6,9)|232,2 (9,1)|150,5 (5,9)|75 (3,0)|59 (2,3)|157 (6,2)|4,5 (0,18)|hH|
|MA01a|150 (5,9)|202,5 (8,0)|140,4 (5,5)|70 (2,8)|55 (2,2)|158 (6,2)|4,5 (0,18)||
|MA02a|186 (7,3)|240 (9,4)|176,4 (6,9)|75 (3,0)|59 (2,3)|175 (6,9)|4,5 (0,18)||
|MA03a|238,5 (9,4)|291 (11,5)|226 (8,9)|90 (3,5)|69 (2,7)|200 (7,9)|5,5 (0,22)||
|MA04a|292 (11,5)|365,5 (14,4)|272,4 (10,7)|125 (4,9)|97 (3,8)|244,5 (9,6)|7,0 (0,28)|e30bv012.10|
|MA05a|335 (13,2)|396,5 (15,6)|315 (12,4)|165 (6,5)|140 (5,5)|248 (9,8)|7,0 (0,28)||

_1) Le potentiomètre sur le panneau de commande local dépasse de 6,5 mm (0,26 pouces) du variateur._

_2) plaque de connexion à la terre incluse._

|3.2 Dégagement|||
|---|---|---|
|**Taille du boîtier de protection**|**Dégagement minimum [température maximum : 50 °C (122 °F)]**||
|Toutes les tailles de boîtier|En haut et en bas : 100 mm (3,9 po)||
|MA01a–MA05a, MA02c|Côtés : 0 mm (0 po)||
|MA01c (refroidissement naturel)|Côtés : 0 mm (0po)pour 40 °C (104 °F), 10 mm (0,39po) etplus|pour 50 °C (122 °F)|
|3.3 Raccordement au réseau<br>l Raccorder les fils de terre à la born<br>l Connecter le moteur aux bornes U|et au moteur<br>e PE.<br>, V et W.|**bv011.10**|
|l Raccorder l'alimentation secteur a<br>(monophasée) et serrer.|ux bornes L1/L, L2 et L3/N (triphasée) ou L1/L et L3/N|**e30**|

![](_img/p0001-29.png){width=106px}

- Pour connaître le couple de serrage maximum requis, voir à l’arrière de la protection borniers.

#### 3.4 Répartition de la charge/frein

**Répartition de la charge** -UDC et +UDC/+BR **Freinage** -BR et +UDC/+BR  Pour les variateurs MA01a, MA02a et MA03a, câble avec connecteur recommandé (Réceptacles et languettes FASTON totalement isolés Ultra-Pod, 521366-2, TE Connectivity).  Pour les autres tailles de boîtier, raccorder les câbles sur la borne correspondante et serrer. Pour connaître le couple de serrage maximum requis, voir à l’arrière de la protection borniers.

 Pour plus d’informations, contacter Danfoss ou se reporter au Manuel de configuration du variateur.

**REMARQUE**

Noter la présence possible d’un niveau de tension aux bornes +UDC/+BR et -UDC pouvant atteindre 850 V CC. Non protégé contre les courts-circuits.

#### 3.5 Bornes de commande

l Toutes les bornes des câbles de commande sont placées sous la protection borniers à l’avant du variateur.

l Voir à l’arrière de la protection borniers la disposition des bornes de commande et des commutateurs.

![](_img/p0001-39.png){width=474px}

**Illustration 1: Dégagement de la Illustration 2: Vue d’ensemble des bornes de commande en configuration PNP protection borniers à l'aide d'un et réglage d’usine (mode de commande de vitesse) tournevis**

#### 3.6 Port RJ45 et commutateur de terminaison RS-485

![](_img/p0001-42.png){width=487px}

**REMARQUE**

 Le port RJ45 prend en charge jusqu’à 3 m (9,8 pi) de câble blindé CAT5e, qui n’est **PAS** utilisé pour connecter directement le variateur à un PC. Le non-respect de cette consigne endommagera le PC.

 Le commutateur de terminaison RS-485 doit être réglé sur **ON** si le variateur se trouve à l’extrémité du bus de terrain.  Ne pas actionner le commutateur de terminaison RS-485 lorsque le variateur est sous tension.

### 4 Programmation

#### 4.1 Panneau de commande

![](_img/p0001-48.png){width=508px}

*Tableau 1: Voyants d’état et de fonctionnement*

*Tableau 2: Voyant de fonctionnement*

**ST2 Inactif Actif Clignotement Clignotement rapide** Process actuel<sup>(1)</sup> Proc. 1 Proc. 2 Proc. 1 Proc. 2 Programmationprocess<sup>(2)</sup> Proc. 1 Proc. 2 Proc. 2 Proc. 1 _1) Sélectionner le process actif au paramètre_ P6.6.1 Process actif _._

_2) Sélectionner la programmation process au paramètre_ P6.6.2 Programmation process _._

#### 4.2 Fonctionnement avec le panneau de commande

Après la mise sous tension du variateur, appuyer sur le bouton [ _Home/Menu_ ] pour basculer entre l’affichage d’état et le menu

principal. Utiliser les boutons [ _Haut/Bas_ ] pour sélectionner les éléments, puis appuyer sur le bouton [ _OK_ ] pour valider.

![](_img/p0001-54.png){width=456px}

#### 4.3 Adaptation automatique au moteur (AMA)

l Grâce à l’exécution d’une AMA en mode VVC+, le variateur construit un modèle mathématique du moteur afin d’optimiser la compatibilité entre le variateur et le moteur et d’améliorer ainsi la performance de contrôle du moteur.

l Il est parfois impossible d’effectuer une version complète du test sur certains moteurs. Dans ce cas, sélectionner [2] Activer AMA réduite au paramètre P 4.2.1.3 Mode AMA.

l L’AMA se termine en 5 minutes. Pour de meilleurs résultats, exécuter la procédure suivante sur un moteur froid.

1. Régler les données du moteur conformément à la plaque signalétique du moteur.

2. Si nécessaire, définir la longueur du câble moteur dans le paramètre P 4.2.1.4 Longueur câble moteur.

3. Définir [1] Activer AMA complète ou [2] Activer AMA réduite pour le paramètre P 4.2.1.3 Mode AMA. L’écran principal affiche _Démarrage de l’AMA_ .

4. Appuyer sur le bouton [ _Start_ ]. Le test s’effectue automatiquement, puis l’écran principal indique qu’il est terminé.

5. Une fois l’AMA terminée, appuyer sur n’importe quel bouton pour quitter et revenir au mode de fonctionnement normal.

|Dé|marrage de l’AMA||AMA a|ctive|AMA terminée<br>e3|
|---|---|---|---|---|---|
|5 Dépa<br>**Tableau 4:**|nnage<br>**Résumé des événemen**|**ts d’avertiss**|**ement et**|**de défa**|**ut**|
|**Numéro**|**Description**|**Avertisse**<br>**ment**|**Défaut**|**Alarme**<br>**verrouil**<br>**lée**|**Cause**|
|2|Déf.zéro signal|X|X|–|Le signal sur la borne 33 ou 34 équivaut à moins de 50 %<br>de la valeur définie aux paramètresP 9.5.2.3 Ech.min.U/<br>born.33,P 9.5.2.5 Ech.min.I/born.33,P 9.5.3.3 Ech.min.U/<br>born.34, etP 9.5.3.5 Ech.min.I/born.34.|
|3|Pas de moteur|X|X|–|Aucun moteur n’a été connecté à la sortie du variateur.|
|4|Perte phase secteur(1)<sup>(1)</sup>|X|X|X|Absence de l’une des phases côté alimentation ou dés-<br>équilibre trop important de la tension. Vérifier la tension<br>d’alimentation.|
|7|Surtension CC<sup>(1)</sup>|X|X|–|La tension du bus CC dépasse la limite.|

<span id="page-2"></span>

|**Tableau 4**<br>**Numéro**|**: Résumé des événemen**<br>**Description**|**ts d’avertiss**<br>**Avertisse**<br>**ment**|**ement et**<br>**Défaut**|**de défa**<br>**Alarme**<br>**verrouil**|**ut- (suite)**<br>**Cause**|
|---|---|---|---|---|---|
|8|Sous-tension CC<sup>(1)</sup>|X|X|**lée**<br>–|La tension du bus CC est inférieure à la limite<br>d’avertissement tension basse.|
|9|Surcharge onduleur|X|X|–|<br>Durée trop longue de charge supérieure à 100 %.|
|10|Surtempérature mo-<br>teur ETR|X|X|–|Le moteur est trop chaud en raison d’une charge de plus<br>de 100 % trop longue.|
|11|Surtempérature ther-<br>mistance moteur|X|X|–|<br>La thermistance ou la liaison de la thermistance est inter-<br>rompue, ou le moteur est trop chaud.|
|12|Limite de couple|X|X|–|<br>Le couple dépasse la valeur définie auP 5.10.1 Limite<br>couple moteurou auP 5.10.2 Limite couple régénérateur.|
|13|Surcourant|X|X|X|La limite de courant de pointe de l’onduleur est dépassée.<br>Si ce défaut survient lors de la mise sous tension, vérifier si<br>les câbles de puissance ne sont pas connectés par erreur<br>aux bornes du moteur|
|14|Défaut terre|X|X|X|.<br>Présence de fuite à la terre d’une phase de sortie.|
|16|Court-circuit|–|X|X|Court-circuit dans le moteur ou aux bornes du moteur.|
|17<br>18|Tempo. mot ctrl<br>Échec au démar.|X<br>–|X<br>X|–<br>–|Pas de communication avec le variateur.<br>Peut être provoqué par un moteur bloqué.|
|25|Court-circuit rés. frein.|–|X|X|<br>Court-circuit résistance de freinage et fonction de freinage<br>déconnectée.|
|26|Frein surcharge|X|X|–|La puissance transmise à la résistance de freinage lors des<br>120 dernières s dépasse la limite. Corrections possibles :<br>Réduire l’énergie de freinage en diminuant la vitesse ou<br>llt l t d|
|27|Court-circuit IGBT<br>frein/hacheur de frei-<br>nage|–|X|X|en aongean e emps e rampe.<br>Transistor de freinage court-circuité et fonction de frei-<br>nage déconnectée.|
|28|Contrôle freinage|–|X|X|La résistance de freinage n’est pas connectée/ne marche<br>as|
|30<br>|Perte de phase U<br>|–|X<br>|X<br>|p.<br>Phase moteur U absente. Vérifier la phase.<br>|
|31<br>32|Perte de phase V<br>Perte de phase W|–<br>–|X<br>X|X<br>X|Phase moteur V absente. Vérifier la phase.<br>Phase moteur W absente. Vérifier la phase.|
|36|Panne secteur|X|X|–|Cet avertissement/ce défaut n’est actif que si la tension|
||||||d’alimentation du variateur est inférieure à la valeur défi-<br>nie auP 2.3.7 Limite perte de puissance du contrôleur, et si<br>leP 2.3.6 Action perte de puissancen’est PAS réglé sur[0]<br>Pas de fonction.|
|38|Défaut interne|–|X|X|Contacter le fournisseur local.|
|40|Surcharge T15|X|–|–|Vérifier la charge connectée à la borne 15 ou supprimer le<br>court-circuit|
|46|Défaut de tension de<br>|–|X|X|.<br>–|
||commande de gâ-<br>h|||||
|47|cette<br>Alim. 24 V bas.|X|X|X|L’alimentation 24 V CC peut être surchargée.|
|50|L’étalonnage AMA a<br>échoué|–|X|–|Une erreur d’étalonnage s’est produite.|
|51|AMA, vérifier Unomet<br>I|–|X|–|Configuration erronée pour la tension et/ou le courant du<br>moteur|
|52|nom<br>AMA Inombas|–|X|–|.<br>Le courant du moteur est trop bas. Vérifier les réglages.<br>|
|53|AMA gros moteur|–|X|–|La puissance du moteur est trop importante pour que<br>l’AMA puisse fonctionner.|
|54|AMA petit moteur|–|X|–|La puissance du moteur est trop faible pour que l’AMA<br>puisse fonctionner.|
|55|Plage de paramètres<br>AMA|–|X|–|<br>Les valeurs des paramètres du moteur sont hors de la<br>plage admissible. L’AMA ne fonctionne pas.|
|56<br>|AMA interrompue<br>|–|X<br>|–|<br>L’AMA est interrompue.|
|57<br>|Dépas. tps AMA<br>|–|X<br>|–|–<br>|
|58|AMA interne|–|X|–|Contacter le fournisseur local.|
|59<br>60<br>61|Limite de courant<br>Verrouillage externe<br>E t|X<br>–<br>X|X<br>X<br>X|–<br>–<br>|Le variateur est en surcharge.<br>Fonction de verrouillage externe activée.<br>|
|63|rreur reour<br>Frein mécanique bas|–|X|–<br>–|–<br>Le courant du moteur réel n’a pas dépassé le courant<br>d’activation du frein au cours de l’intervalle « Temporisa-<br>ti d dé|
|69|T carte puis.|X|X|X|on u marrage ».<br>La température de déclenchement de la carte de puis-<br>sance a dépassé la limite supérieure.|
|80|Init. variateur|–|X|–|<br>Tous les réglages des paramètres sont initialisés aux ré-<br>glages par défaut|
|87|Freinage CC auto|X|–|–|.<br>Se produit sur un réseau IT lorsque le variateur lâche le<br>moteur et que la tension CC est supérieure à 830 V sur<br>les unités 400 V ou à 425 V sur les unités 200 V. Le moteur<br>consomme de l’énergie sur le bus CC. Cette fonction peut<br>être activée/désactivée auP 2.3.13 Freinage CC auto|
|95|Détection perte de<br>|X|X|–|.<br>–|
|99|charge<br>Rotor bloqué|–|X|–|Le rotor est bloqué.|
|126<br>127|Moteur en rotation<br>FCEM trop élevée|–<br>X|X<br>–|–<br>–|Le moteur PM tourne lors de l’AMA.<br>La FCEM du moteur PM est trop élevée avant le démar-<br>rae|
|Err. 89|Paramètre en lecture<br>seule|–|–|–|g.<br>Impossible de modifier les paramètres.|
|Err. 95|Pas en fonction.|–|–|–|Les paramètres ne peuvent être modifiés qu’avec le mo-<br>teur à l’arrêt|
|Err. 96|Saisie d’un mot de<br>|–|–|–|.<br>Se produit lors de l’utilisation d’un mot de passe erroné<br>|
|_1) Ces pann_|passe erroné<br>_es peuvent provenir de perturb_|_ations du secte_|_ur. L’install_|_ation d’un f_|pour modifier unparamètreprotégépar mot depasse.<br>_iltre de ligne peut rectifier ce problème._|

### 6 Spécifications

|6 Spécifications<br>|||||||**Humidité relative**<br><sup>(1)</sup>||5 à 95 %, sans con<br>S dél|densation pen<br>|dant le fonctionnement.<br>i A dél       i à|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Tableau 5: Alimentation réseau 1 x**<br>|**100-120 V C**<br>|**(surcharge**|**normale de**|**50 % pendant 1**<br>|**minute)**||**Altitude**||ans casseme<br>4 000 m (13 123 p|t : 1 000 m (3 2<br>i), déclasser le c|0 p). vec cassement : 1 000 m (3 280 p)<br>ourant de sortie de 1 % tous les 100 m (328 pi).|
|Variateur de fréquence<br>Sortie d’arbre typique [kW (HP)]|02A4<br>0,37 (0,|5)||04A8<br>1,1 (1,5)|||**Degré de contamina**<br>**tion**|Stockage<br>Transport<br>**-**|<br>CEI 60721-3-1, Cla<br>CEI 60721-3-2 Cl|<br>sse 1C2 (gaz ag<br>sse 2C2 (gaz a|<br>ressifs), Classe 1S11 (poussière/sable).<br>ressifs) Classe 2S5 (poussière/sable)|
|Taille du boîtier de protection<br>|MA01c|||MA02c||||Fonctionne-|,<br>CEI 60721-3-3, Cla|<br>sse C4 (gaz agr|,   .<br>essifs), Classe 3S6 (poussière/sable).|
|**Courant de sortie**||||||||ment||||
|Continu (3 x 200-240 V CA) [A]|2,4|||4,8|||**Conditions méca-**|Stockage|CEI 60721-3-1, Cla|sse 1M11.||
|Intermittent (3 x 200-240 V CA) [A]|3,6|||7,2|||**niues**||<br>|<br>||
|<br>|||||||**q**|Transport|CEI 60721-3-2, Cl|sse 2M4.||
|**Section maximum du câble**(secte<br>moteur) [mm<sup>2</sup>/AWG]|r,|||4/10||||Exploitation|CEI 60721-3-3, Cla|sse 3M11.||
|<br>**Courant d’entrée maximum**<br>Continu (1 x 100-120 V) [A]|116|||256|||_1) En ce qui concerne la co_<br>_une altitude comprise e_|_nformité à la norme C_<br>_ntre 2 000 m (6 562 pi)_|_EI 61800-5-1, l’altitude m_<br>_et 4 000 m (13 123 pi), co_|_aximale par défau_<br>_ntacter Danfoss p_|_t est de 2 000 m (6 562 pi). Si le site d’installation se trouve_<br>_our plus d’informations._|
|<br>Intermittent (1 x 100-120 V) [A]|,<br>17,4|||,<br>38,4|||8 Compatibilit|é CEM et lon|gueur du câble|moteur||
|<br>Type de filtre CEM||||C4|||l Le variateur avec fi|ltre CEM intégré r|especte les limites d’|émissions rayon|nées C2.|
|**Tableau 6: Alimentation réseau 1 x**|**200-240 V CA**|**(surcharge**|**normale de 1**|**50 % pendant 1**|**minute)**||l Le variateur équip|é d’un filtre CEM n|on intégré répond au|x exigences C4|d’émissions conduites/rayonnées.|
|Variateur de fréquence|02A2||04A2|06A8||09A6|l Le variateur est co<br>|nçu pour fonction<br> <br>|ner avec des perform|ances optimale|s dans les longueurs de câble moteur maximal|
|Sortie d’arbre typique [kW (HP)]|0,37 (0,|5)|0,75 (1,0)|1,5 (2,0)||2,2 (3,0)|définies dansTabl<br>**Tbl  Ci**|eau<br>11<br>.<br>**ilié CEM L**|**d âbl**|||
|Taille du boîtier de protection<br>**Courant de sortie**|MA01c||MA01c|MA02c||MA02a|**aeau 10: ompat**<br>**Variateur avec filtre C**|**t  ongu**<br>**EM intégré**|**ur u ce moteur**<br>**Longueur max. du**|<br>**câble moteur (**|**blindé), à 4 kHz**|
|Continu (3 x 200-240 V CA) [A]|2,2||4,2|6,8||9,6|||**C1 (conduite)**<br>||**C2 (conduite)**|
|Intermittent (3 x 200-240 V CA) [A]|3,3||6,3|10,2||14,4|1x200-240 V||5 m (16,4 pi)||–|
|<br>**Section maximum du câble**(secte|ur,|||4/10|||3 x 400-480 V||–||15 m (49,2pi)|
|moteur) [mm<sup>2</sup>/AWG]<br>**’**|||||||**Tableau 11: Longueu**|**r maximale du câ**|**ble moteur**|||
|**Courant dentrée maximum**<br>Continu (1 x 200-240 V) [A]|61||116|187||264|**Longueur max. du câ**<br>|**ble moteur (blindé**|**)**|**Longueur m**<br>|**ax. du câble moteur (non blindé)**<br>|
|<br>Intermittent (1 x 200-240 V) [A]|,<br>8,3||,<br>15,6|,<br>26,4||,<br>37|50 m (164pi)|||75 m (246p|i)|
|Type de filtre CEM||||C1/C4|||9 Fusibles et d|isjoncteurs||||
|**Tableau 7: Alimentation réseau 3 x**|**200-240 V CA**|**(surcharge**|**normale 150**|**% pendant 1 min**|**ute)**||**Tableau 12: Fusibles**|**et disjoncteurs**||||
|<br>Variateur de fréquence|<br>02A4|<br>04A2|<br>07A8<br>1|<br>1A0<br>15A2|<br>24A2|31A0<br>46A2|**iC2-Micro**|**Hors armoire**||**Installé dans**|**une armoire**|
|Sortie d’arbre typique [kW (HP)]|0,37 (0,|5)<br>0,75 (1,0)|1,5 (2,0)<br>2,|2 (3,0)<br>3,7 (5,0)|5,5 (7,5)|7,5 (10)<br>11 (15)||**Fusibles UL**|**Fusibles CE**|**Disjoncteur**<br>|**Disjoncteur**<br><br>**Taille de l’armoire**<br> <br>**Volume**<br>|
|Taille du boîtier de protection|MA01a|MA01a|MA02a<br>M|A03a<br>MA03a|MA04a|MA04a<br>MA05a||||**UL**|**CE**<br>**de test**<br> <br>**mini-**<br>|
|<br>**Courant de sortie**|||||||**kW (HP)**|**RK1**<br>**T**<br>**J**|**CC**<br>**gG**|**ABB MS165**<br>|**Eaton Ni-**<br> <br>**[hauteur x largeur x**<br>**profondeur]**<br>**mum de**<br>**l’armoir**|
|Continu (3 x 200-240 V CA) [A]|2,4|4,2|7,8<br>1|1<br>15,2|24,2|31<br>46,2||||**Seuil de dé-**<br>**clenchemen**|**t**<br>**veau de dé-**<br>**clenchement**<br><br>**[mm (po)]**<br><br>**[L]**|
|Intermittent (3 x 200-240 V CA) [A]|3,6|6,3|11,7<br>1|6,5<br>22,8|36,3|46,5<br>69,3||||**maximal**|**maximum**|
|**Section maximum du câble**(secte<br>|ur,||4/10|||16/6|SCCR minimal|5 kA<br>5 kA|1 kA/3 kA(1)<sup>(1)</sup>|5 kA|1 kA/3 kA<sup>(1)</sup>|
|moteur) [mm<sup>2</sup>/AWG]<br>**Courant d’entrée maximum**|||||||Courant de court-cir-<br>cuit maximal|<br>–<br>100 kA|<br>5 kA|65 kA<sup>(2)</sup>|<br>5 kA|
|Continu (3 x 200-240 V) [A]|3,8|6,7|12,5<br>1|7,7<br>24,3|33|42<br>42|<br>**1 x 100-120 V CA**|||||
|Intermittent (3 x 200-240 V) [A]<br>|5,7|8,3|18,8<br>2|6,6<br>35,3<br>|49,5|63<br>63|0,37 (0,5)|25 A|25 A|25 A|PKZM4-25<br>500 x 400 x 260<br>52|
|Type de filtre CEM||||C4|||1,1 (1,5)|35 A|50 A|42 A|PKZM4-50<br>(19,7 x 15,7 x 10,2)|
|**Tableau 8: Alimentation réseau 3 x**|**380-480 V CA**|**(surcharge**|**normale de 1**|**50 % pendant 1**|**minute), M**|**A01a–MA02a**|<br>**1 x 200-240 V CA**<br>0,37-0,75 (0,5-1,0)|25 A|25 A|25 A|PKZM4-25<br>500 x 400 x 260<br>52|
|Variateur de fréquence|01A2|02A2|03A7|05A3|07A2|09A0|1,5 (2,0)|35 A|35 A|32 A|PKZM4-32<br>(19,7 x 15,7 x 10,2)|
|<br>Sortie d’arbre typique [kW (HP)]|0,37 (0,5)|0,75 (1,0)|1,5 (2,0)|2,2 (3,0)|3,0 (4,0)|<br>4,0 (5,5)|2,2 (3,0)|40 A|50 A|42 A|PKZM4-50|
|<br>Taille du boîtier de protection|MA01a|MA01a|MA01a|MA02a|MA02a|MA02a|**3 x 200-240 V CA**|||||
|**Courant de sortie**|||||||0,37-0,75 (0,5-1,0)|15 A|16 A|16 A|PKZM0-16<br>500 x 400 x 260<br>52|
|<br>Continu (3 x 380-440 V) [A]|1,2|2,2|3,7|5,3|7,2|9,0|<br>1,5 (2,0)|<br>30 A|<br>32 A|<br>32 A|PKZM4-32<br> <br>(19,7 x 15,7 x 10,2)<br>|
|Intermittent (3 x 380-440 V) [A]|18|33|56|80|108|137|22-37 (30-50)|40 A|40 A|42 A|PKZM4-40|
|<br>Continu (3 x 440-480 V) [A]|,<br>11|,<br>21|,<br>34|,<br>48|,<br>63|,<br>82|,, ,,<br>5,5-7,5 (7,5-10)|<br>60 A|<br>63 A|<br>65 A|PKZM4-63<br>800 x 400 x 300<br>96|
|<br>Intermittent (3 x 440-480 V) [A]|,<br>1,7|,<br>3,2|,<br>5,1|,<br>7,2|,<br>9,5|,<br>12,3|<br>11 (15)|60 A|63 A (80 A(3)<sup>(3)</sup>)|80 A|NZMN1-A80<br>(31,5 x 15,7 x 11,8)|
|**Section maximum du câble**(sec-<br>||||4/10|||**3x380-480 V**|||||
|teur, moteur) [mm<sup>2</sup>/AWG]|||||||037-15 (05-20)|15 A|16 A|16 A|PKZM0-16<br>500 x 400 x 260<br>52|
|**Courant d’entrée maximum**|||||||,, ,,<br>2,2-4,0 (3,0-5,5)|<br>30 A|<br>32 A|<br>32 A|PKZM4-32<br> <br>(19,7 x 15,7 x 10,2)<br>|
|Continu (3 x 380-440 V) [A]|1,9|3,5|5,9|8,5|11,5|14,4|<br>5575 7510|40 A|40 A|42 A|PKZM440|
|Intermittent (3 x 380-440 V) [A]|2,6|4,7|8,7|12,6|16,8|20,2|,-, (,-)<br>11-15 (15-20)|<br>60 A|<br>63 A|<br>65 A|-<br>PKZM4-63<br>800 x 400 x 300<br>96|
|Continu (3 x 440-480 V) [A]|17|30|51|73|99|124|<br>|<br>|<br>|<br>|<br> <br>|
|<br>Intermittent (3 x 440-480 V) [A]|,<br>2,3|,<br>4,0|,<br>7,5|,<br>10,8|,<br>14,4|,<br>17,5|18,5-22 (25-30)|60 A|63 A (80 A<sup>(3)</sup>)|80 A|NZMN1-A80<br>(31,5 x 15,7 x 11,8)|
|<br>Type de filtre CEM||||C2/C4|||_1) La valeur nominale est_<br>_supérieur à 16 A._|_de 1 kA pour un coura_|_nt d’entrée continu maxi_|_mal allant jusqu’à 1_|_6 A et de 3 kA pour un courant d’entrée continu maximal_|
|**Tableau 9: Alimentation réseau 3 x**|**380-480 V CA**|**(surcharge**|**normale de 1**|**50 % pendant 1**|**minute), M**|**A03a–MA05a**|<br>_2) Les dimensionnements_<br>_(25 HP) et 22 kW (30 HP_|_puissance du variateu_<br>_) snt de 50 kA lrs’_|_r jusqu’à 15 kW (20 HP) s_<br>_ls snt rtéés r n C_|_ont de 65 kA lorsqu’_<br>_MC de te E_|_ils sont protégés par un CMC de type E, et ceux de 18,5 kW_|

_1) En ce qui concerne la conformité à la norme CEI 61800-5-1, l’altitude maximale par défaut est de 2 000 m (6 562 pi). Si le site d’installation se trouve à une altitude comprise entre 2 000 m (6 562 pi) et 4 000 m (13 123 pi), contacter Danfoss pour plus d’informations._

l Le variateur est conçu pour fonctionner avec des performances optimales dans les longueurs de câble moteur maximales définies dans Tableau 11.

|**Tableau 10: Compatib**|**ilité CEM**|**Longueur**|**du câble moteur**|||||
|---|---|---|---|---|---|---|---|
|**Variateur avec filtre CE**|**M intégr**|**é**|**Longueur max. du**|**câble moteur (bl**|**indé), à 4 kHz**|||
||||**C1 (conduite)**||**C2 (con**|**duite)**||
|1x200-240 V|||5 m (16,4 pi)||–|||
|3 x 400-480 V|||–||15 m (4|9,2pi)||
|**Tableau 11: Longueur**|**maxima**|**le du câble**|**moteur**|||||
|**Longueur max. du câb**|**le moteu**|**r (blindé)**||**Longueur ma**|**x. du câble mot**|**eur (non blindé)**||
|50 m (164pi)||||75 m (246pi)||||
|9 Fusibles et di<br>**Tableau 12: Fusibles e**<br>|sjonct<br>**t disjon**<br>|eurs<br>**cteurs**<br>||||||
|**iC2-Micro**|**Hors a**|**rmoire**||**Installé dans**|**une armoire**|||
||**Fusibl**|**es UL**|**Fusibles CE**|**Disjoncteur**<br>**UL**|**Disjoncteur**<br>**CE**|**Taille de l’armoire**<br>**de test**<br>|**Volume**<br>**mini-**<br>|
|**kW (HP)**|**RK1**|**T**<br>**J**<br>**CC**|**gG**|**ABB MS165**<br>**Seuil de dé-**<br>**clenchement**<br>**maximal**|**Eaton Ni-**<br>**veau de dé-**<br>**clenchement**<br>**maximum**|**[hauteur x largeur x**<br>**profondeur]**<br>**[mm (po)]**|**mum de**<br>**l’armoire**<br>**[L]**|
|SCCR minimal|5 kA|5 kA|1 kA/3 kA(1)<sup>(1)</sup>|5 kA|1 kA/3 kA<sup>(1)</sup>|||
|Courant de court-cir-<br>cuit maximal|–|100 kA|5 kA|65 kA<sup>(2)</sup>|5 kA|||
|**1 x 100-120 V CA**||||||||
|0,37 (0,5)|25 A||25 A|25 A|PKZM4-25|500 x 400 x 260<br>|52|
|1,1 (1,5)|35 A||50 A|42 A|PKZM4-50|(19,7 x 15,7 x 10,2)||
|**1 x 200-240 V CA**||||||||
|0,37-0,75 (0,5-1,0)|25 A||25 A|25 A|PKZM4-25|500 x 400 x 260<br>|52|
|1,5 (2,0)|35 A||35 A|32 A|PKZM4-32|(19,7 x 15,7 x 10,2)||
|2,2 (3,0)|40 A||50 A|42 A|PKZM4-50|||
|**3 x 200-240 V CA**||||||||
|0,37-0,75 (0,5-1,0)|15 A||16 A|16 A|PKZM0-16|500 x 400 x 260|52|
|1,5 (2,0)|30 A||32 A|32 A|PKZM4-32|(19,7 x 15,7 x 10,2)||
|2,2-3,7 (3,0-5,0)|40 A||40 A|42 A|PKZM4-40|||
|5,5-7,5 (7,5-10)|60 A||63 A|65 A|PKZM4-63|800 x 400 x 300<br>|96|
|11 (15)|60 A||63 A (80 A(3)<sup>(3)</sup>)|80 A|NZMN1-A80|(31,5 x 15,7 x 11,8)||
|**3x380-480 V**||||||||
|0,37-1,5 (0,5-2,0)|15 A||16 A|16 A|PKZM0-16|500 x 400 x 260|52|
|2,2-4,0 (3,0-5,5)|30 A||32 A|32 A|PKZM4-32|(19,7 x 15,7 x 10,2)||
|5,5-7,5 (7,5-10)|40 A||40 A|42 A|PKZM4-40|||
|11-15 (15-20)|60 A||63 A|65 A|PKZM4-63|800 x 400 x 300<br>|96|
|18,5-22 (25-30)|60 A||63 A (80 A<sup>(3)</sup>)|80 A|NZMN1-A80|(31,5 x 15,7 x 11,8)||
|_1) La valeur nominale est d_|_e 1 kA pou_|_r un courant d_|_’entrée continu maxim_|_al allant jusqu’à 16_|_A et de 3 kA pour u_|_n courant d’entrée continu_|_maximal_|

_2) Les dimensionnements puissance du variateur jusqu’à 15 kW (20 HP) sont de 65 kA lorsqu’ils sont protégés par un CMC de type E, et ceux de 18,5 kW (25 HP) et 22 kW (30 HP) sont de 50 kA lorsqu’ils sont protégés par un CMC de type E._

_3) En cas d’utilisation d’un fusible de 80 A, le variateur doit être installé dans une armoire._

|Variateur de fréquence|12A0|15A5|23A0|31A0|37A0|43A0|
|---|---|---|---|---|---|---|
|Sortie d’arbre typique [kW]|5,5 (7,5)|7,5 (10)|11 (15)|15 (20)|18,5 (25)|22 (30)|
|Taille du boîtier de protection|MA03a|MA03a|MA04a|MA04a|MA05a|MA05a|
|**Courant de sortie**|||||||
|Continu (3 x 380-440 V) [A]|12|15,5|23|31|37|43|
|Intermittent (3 x 380-440 V) [A]|18|23,5|34,5|46,5|55,5|64,5|
|Continu (3 x 440-480 V) [A]|11|14|21|27|34|40|
|Intermittent (3 x 440-480 V) [A]|16,5|21,3|31,5|40,5|51|60|
|**Section maximum du câble**(sec-<br>teur, moteur) [mm<sup>2</sup>/AWG]||4/10|||16/6||
|**Courant d’entrée maximum**|||||||
|Continu (3 x 380-440 V) [A]|19,2|24,8|33|42|34,7|41,2|
|Intermittent (3 x 380-440 V) [A]|27,4|36,3|47,5|60|49|57,6|
|Continu (3 x 440-480 V) [A]|16,6|21,4|29|36|31,5|37,5|
|Intermittent (3 x 440-480 V) [A]|23,6|30,1|41|52|44|53|
|Type de filtre CEM||||C2/C4|||
|7 Conditions ambiantes<br>|||||||
|**Classe de protection**|IP20/|Type ouvert (kit|de conversio|n IP21/Type 1|en option).||
|**Température de fonctionnement**<br>**Température durant le stockage/tr**<br>**port**|-20 °C<br>**ans-**<br>-25 °C|...+55 °C (-4 °F..<br>...+65/+70 °C (-|.+131 °F), -10<br>13 °F...+149/|°C...+50 °C (+1<br>+158 °F).|4 °F...+131 °F) san|s déclassement.|

### 10 Documentation technique

Scanner le QR Code pour accéder à d’autres documents techniques concernant le variateur. Ou, après avoir scanné le QR code, cliquer sur **Global English** (anglais international) sur le site Internet pour sélectionner le site Internet de votre région, et rechercher **Variateurs de fréquence iC2-Micro** pour trouver les documents dans votre langue.

###### Danfoss A/S

Ulsnaes 1, DK-6300 Graasten                                                                                                                                                       drives.danfoss.com

![](_img/p0002-14.png){width=104px}

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.
