# VLT® AQUA Drive FC 202

<span id="page-1"></span>

### Manuel d’utilisation

**VLT® AQUA Drive FC 202** 355-800 kW, Enclosure Sizes E1h-E4h

![](_img/p0001-02.png){width=312px}

<span id="page-2"></span>

<span id="page-3"></span>

<span id="page-4"></span>

<span id="page-5"></span>

<span id="page-6"></span>

<span id="page-7"></span>

<span id="page-8"></span>

<span id="page-9"></span>

<span id="page-10"></span>

![](_img/p0010-03.png){width=68px}

## 1 Introduction

## 1.1 Objet de ce manuel d’utilisation

Ce manuel d’utilisation contient des informations sur l’installation et la mise en service sûres du variateur de fréquence. Il est réservé à du personnel qualifié. Lire et suivre les consignes pour utiliser le variateur en toute sécurité et de manière professionnelle. Faire particulièrement attention aux consignes de sécurité et aux avertissements d’ordre général. Garder ce manuel d’utilisation à proximité du variateur, à tout moment.

## 1.2 Ressources supplémentaires

D’autres ressources sont disponibles pour bien comprendre les fonctions avancées et la programmation des variateurs.

- Le guide de programmation offre de plus amples détails sur la gestion des paramètres et donne de nombreux exemples d’applications.

- Le manuel de configuration détaille les possibilités et les fonctionnalités pour configurer des systèmes de contrôle de moteurs.

- Le manuel d'utilisation de la fonction Safe Torque Off contient les spécifications, les exigences et les consignes d'installation de la fonction Safe Torque Off.

- Des publications et des manuels supplémentaires sont disponibles auprès de Danfoss .

- Voir https://www.danfoss.com/en/search/?filter=type%3Adocumentation.

## 1.3 Version de manuel et de logiciel

Ce manuel est régulièrement révisé et mis à jour. Toutes les suggestions d’amélioration sont les bienvenues.

**Tableau 1: Version de manuel et de logiciel**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version de manuel</strong></th><th><strong>Remarques</strong></th><th><strong>Version log-icielle</strong></th></tr>
<tr><td>AQ275652274277xx-xx01-01</td><td>Mise à jour des pertes de puissance dans le tableau Données électriques. Création du chapitre Démarrage du variateur en combinant les chapitres Mise en service et Liste de vériﬁcation avant le démarrage.</td><td>3.40</td></tr>
<tr><td>MG22A2xx</td><td>Version antérieure.</td><td>2.70</td></tr>
</table>
</div>

## 1.4 Marques

VLT<sup>®</sup> est une marque déposée de Danfoss A/S.

## 1.5 Homologations et certifications

![](_img/p0010-21.png){width=315px}

**Illustration 1: Homologations et certifications**

D’autres homologations et certifications sont disponibles. Contacter le partenaire ou le bureau Danfoss local. Les variateurs de tension T7 (525-690 V) sont homologués UL uniquement pour 525-600 V.

Exigence de sauvegarde de la capacité thermique

Le variateur est conforme aux exigences de sauvegarde de la capacité thermique de la norme UL 61800-5-1. Pour plus d’informations, se reporter à la section Protection thermique du moteur du manuel de configuration du produit.

|**R E M A R Q U E**|
|---|

#### LIMITE FRÉQUENCE DE SORTIE

À partir de la version logicielle 1.99, la fréquence de sortie du variateur est limitée à 590 Hz, compte tenu des réglementations sur le contrôle d’exportation.

<span id="page-11"></span>

![](_img/p0011-02.png){width=68px}

### Manuel d’utilisation

#### Conformité à ADN

Pour plus d’informations sur la conformité à l’accord européen relatif au transport international des marchandises dangereuses par voies de navigation intérieures (ADN), se reporter à la section Installation conforme à ADN dans le manuel de configuration du produit.

## 1.6 Mise au rebut

Ne pas jeter d’équipement contenant des composants électriques avec les ordures ménagères. Un tel équipement doit être collecté séparément conformément aux règlementations locales en vigueur.

<span id="page-12"></span>

![](_img/p0012-03.png){width=68px}

## 2 Sécurité

## 2.1 Symboles de sécurité

Les symboles suivants sont utilisés dans ce manuel :

## D A N G E R

Indique une situation dangereuse qui, si elle n’est pas évitée, entraînera des blessures graves ou le décès.

## A V E R T I S S E M E N T

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures graves ou le décès.

## A T T E N T I O N

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures superficielles à modérées.

## R E M A R Q U E

Donne des informations considérées comme importantes, mais non liées à un danger (p. ex. des messages concernant les dégâts matériels).

## 2.2 Personnel qualifié

Pour assurer un fonctionnement en toute sécurité et sans problème de l’unité, cet équipement ne peut être transporté, stocké, assemblé, installé, programmé, mis en service, entretenu et mis hors service que par un personnel qualifié aux compétences éprouvées.

Les personnes aux compétences éprouvées :

- sont des ingénieurs électriciens qualifiés ou des personnes ayant été formées par des ingénieurs électriciens qualifiés et possédant l’expérience adéquate pour exploiter des dispositifs, des systèmes, une installation ou des machines conformément aux lois et règlementations pertinentes ;

- maîtrisent les réglementations de base concernant la santé et la sécurité, et la prévention des accidents ;

- ont lu et compris les consignes de sécurité fournies dans tous les manuels fournis avec l’unité, en particulier les instructions données dans le manuel d’utilisation ;

- ont une bonne connaissance des normes générales et spécialisées applicables à l’application spécifique.

## 2.3 Précautions de sécurité

Prendre les précautions de sécurité suivantes lors de l’installation, du démarrage et de la maintenance/de l’entretien du variateur.

## A V E R T I S S E M E N T

#### HAUTE TENSION

Les variateurs de fréquence contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation de réseau CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

- L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

<span id="page-13"></span>

![](_img/p0013-02.png){width=68px}

### Manuel d’utilisation

## A T T E N T I O N

#### SURFACES CHAUDES

Le variateur contient des composants métalliques qui restent chauds même après la mise hors tension du variateur. Le non-respect du symbole de température élevée (triangle jaune) sur le variateur peut entraîner des brûlures graves.

- Garder à l'esprit que les composants internes, tels que les jeux de barres, peuvent être extrêmement chauds même après la mise hors tension du variateur.

- Ne pas toucher les zones extérieures qui sont indiquées par le symbole de température élevée (triangle jaune). Ces zones sont chaudes lorsque le variateur est en cours d'utilisation et juste après sa mise hors tension.

## A V E R T I S S E M E N T

#### TEMPS DE DÉCHARGE (40 MINUTES)

Le variateur contient des condensateurs de bus CC qui peuvent rester chargés même lorsque le variateur n’est pas alimenté. Une haute tension peut être présente même lorsque les voyants d’avertissement sont éteints.

Le non-respect du délai de 40 minutes spécifié après la mise hors tension avant un entretien ou une réparation expose à un risque de décès ou de blessures graves.

- Arrêter le moteur.

- Déconnecter le réseau CA, les moteurs à magnétisation permanente et les alimentations à distance du bus CC, y compris les batteries de secours, les alimentations sans interruption et les connexions du bus CC à d’autres variateurs.

- Attendre au moins 40 minutes que les condensateurs soient complètement déchargés avant de réaliser l’entretien ou les réparations.

- Mesurer le niveau de tension pour garantir une décharge complète.

## A V E R T I S S E M E N T

#### DÉMARRAGE IMPRÉVU

Lorsque le variateur est relié au réseau CA, à l’alimentation CC ou à la répartition de la charge, le moteur peut démarrer à tout moment, ce qui peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré en actionnant un commutateur externe, un ordre du bus de terrain, un signal de référence d’entrée à partir du LCP ou du LOP, par commande à distance à l’aide du logiciel de programmation MCT 10 ou suite à la suppression d’une condition de panne.

- Appuyer sur [Off] sur le LCP avant de programmer les paramètres.

- Débrancher le variateur du réseau si la sécurité des personnes l’exige, afin d’éviter un démarrage imprévu du moteur.

- Vérifier que le variateur, le moteur et tout équipement entraîné soient prêts à fonctionner.

## A V E R T I S S E M E N T

#### MACHINES TOURNANTES

Tout contact avec les arbres tournants et les matériels électriques peut entraîner des blessures graves voire mortelles.

- L’installation, le démarrage et la maintenance doivent être effectués par du personnel qualifié uniquement.

- Veiller à ce que tous les travaux électriques soient conformes aux réglementations électriques locales et nationales.

- Suivre les procédures décrites dans ce manuel.

## A V E R T I S S E M E N T

#### RISQUE DE COURANT DE FUITE

Les courants de fuite à la terre dépassent 3,5 mA. Le fait de ne pas mettre le variateur à la terre peut entraîner le décès ou des blessures graves.

- L’équipement doit être correctement mis à la terre par un installateur électrique certifié.

<span id="page-14"></span>

![](_img/p0014-03.png){width=68px}

## A T T E N T I O N

#### DANGER DE PANNE INTERNE

Une panne interne dans le variateur peut entraîner des blessures graves si le variateur n’est pas correctement fermé.

- Avant d’appliquer de la puissance, s’assurer que tous les caches de sécurité sont en place et fermement fixés.

## R E M A R Q U E

#### OPTION DE SÉCURITÉ DE BLINDAGE RÉSEAU

Une option de blindage réseau est disponible pour les boîtiers de protection nominale IP21/IP54 (Type 1/Type 12). Le blindage réseau est un cache Lexan installé dans le boîtier en guise de protection contre le contact accidentel avec les bornes de puissance, conformément à BGV A2, VBG 4.

<span id="page-15"></span>

![](_img/p0015-03.png){width=68px}

## 3 Vue d’ensemble des produits

## 3.1 Utilisationprévue

## R E M A R Q U E

#### LIMITE FRÉQUENCE DE SORTIE

Compte tenu des réglementations sur le contrôle d’exportation, la fréquence de sortie du variateur est limitée à 590 Hz. Pour les demandes dépassant les 590 Hz, contacter Danfoss .

Le variateur est un contrôleur de moteur électronique qui convertit l’entrée de réseau CA en une sortie de forme d’onde CA variable. La fréquence et la tension de la sortie sont régulées pour contrôler la vitesse ou le couple du moteur. Le variateur est destiné à :

- réguler la vitesse du moteur en réagissant au signal de retour du système ou à des ordres distants venant de contrôleurs externes ;

- surveiller le système et l’état du moteur ;

- fournir une protection du moteur contre la surcharge.

En fonction de la configuration, le variateur peut être utilisé dans des applications autonomes ou intégré à un plus vaste système ou une plus grande installation.

Le variateur est destiné à une utilisation dans des environnements industriels et commerciaux conformément aux lois et normes locales. Ne pas utiliser le variateur dans des applications qui ne sont pas conformes aux conditions d’exploitation et aux environnements spécifiés.

## 3.2 Dimensionnements puissance, poids et dimensions des coffrets E1h–E4h

**Tableau 2: Dimensionnements puissance, poids et dimensions des coffrets E1h–E4h (configurations standard)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Taille de coﬀret</strong></th><th><strong>E1h</strong></th><th><strong>E2h</strong></th><th><strong>E3h</strong></th><th><strong>E4h</strong></th></tr>
<tr><td><strong>Puissance nominale à 380-480 V [kW (HP)]</strong></td><td>355–450 (500–600)</td><td>500–560 (650–750)</td><td>355–450 (500–600)</td><td>500–560 (650–750)</td></tr>
<tr><td><strong>Puissance nominale à 525-690 V [kW (HP)]</strong></td><td>450–6 300 (450–650)</td><td>710–800 (750–950)</td><td>450–630 (450–650)</td><td>710–800 (750–950)</td></tr>
<tr><td><strong>Protection nominale<sup>(1)</sup></strong></td><td>IP21/Type 1 IP54/Type 12</td><td>IP21/Type 1 IP54/Type 12</td><td>IP20/Châssis</td><td>IP20/Châssis</td></tr>
<tr><td colspan="5"><strong>Dimensions de l’unité</strong></td></tr>
<tr><td>Hauteur [mm (po)]</td><td>2 043 (80,4)</td><td>2 043 (80,4)</td><td>1 578 (62,1)</td><td>1 578 (62,1)</td></tr>
<tr><td>Largeur [mm (po)]</td><td>602 (23,7)</td><td>698 (27,5)</td><td>506 (19,9)</td><td>604 (23,89)</td></tr>
<tr><td>Profondeur [mm (po)]</td><td>513 (20,2)</td><td>513 (20,2)</td><td>482 (19,0)</td><td>482 (19,0)</td></tr>
<tr><td>Poids [kg (lb)]</td><td>295 (650)</td><td>318 (700)</td><td>272 (600)</td><td>295 (650)</td></tr>
<tr><td colspan="5"><strong>Dimensions lors de l’expédition</strong></td></tr>
<tr><td>Hauteur [mm (po)]</td><td>2 191 (86,3)</td><td>2 191 (86,3)</td><td>1 759 (69,3)</td><td>1 759 (69,3)</td></tr>
<tr><td>Largeur [mm (po)]</td><td>768 (30,2)</td><td>768 (30,2)</td><td>746 (29,4)</td><td>746 (29,4)</td></tr>
<tr><td>Profondeur [mm (po)]</td><td>870 (34,3)</td><td>870 (34,3)</td><td>794 (31,3)</td><td>794 (31,3)</td></tr>
<tr><td>Poids [kg (lb)]</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
</table>
</div>

> **1** Type 1 et Type 12 sont des désignations UL.

<span id="page-16"></span>

![](_img/p0016-03.png){width=68px}

## 3.3 Vue intérieure des boîtiers E1h/E2h

![](_img/p0016-05.png){width=636px}

**Illustration 2: Vue intérieure du boîtier E1h (le boîtier E2h est identique)**

<span id="page-17"></span>

![](_img/p0017-02.png){width=68px}

### Vue d’ensemble des produits

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Platine de contrôle (voir l’Illustration 4)</td><td>7</td><td>Carte de puissance du ventilateur</td></tr>
<tr><td>2</td><td>Support du panneau de commande local (LCP)</td><td>8</td><td>Appareil de chauﬀage (en option)</td></tr>
<tr><td>3</td><td>Filtre RFI (en option)</td><td>9</td><td>Sectionneur réseau (en option)</td></tr>
<tr><td>4<br>5<br>6</td><td>Fusibles réseau (recommandés pour la conformité<br>UL, sinon en option)<br>Bornes réseau<br>Terminaison du blindage RFI</td><td>10<br>11<br>12</td><td>Bornes de freinage/régénération (en option)<br>Bornes du moteur<br>Bornes de mise à la terre</td></tr>
</table>
</div>

<span id="page-18"></span>

![](_img/p0018-03.png){width=68px}

## 3.4 Vue intérieure des boîtiers E3h/E4h

![](_img/p0018-05.png){width=628px}

**Illustration 3: Vue intérieure du boîtier E3h (le boîtier E4h est identique)**

<span id="page-19"></span>

![](_img/p0019-02.png){width=68px}

### Vue d’ensemble des produits

- 1 Bornes de répartition de la charge/régénération (en 8 Terminaison du blindage RFI (en option, mais de séroption) ie en cas de commande de filtre RFI)

- 2 Platine de contrôle (voirl’Illustration 4)9 Ventilateurs (pour refroidir la façade du boîtier) 3 Support du panneau de commande local (LCP) 10 Carte de puissance du ventilateur 4 Filtre RFI (en option) 11 Appareil de chauffage (en option) 5 Fusibles réseau (en option) 12 Bornes de freinage (en option) 6 Bornes réseau 13 Bornes du moteur

- 6 Bornes réseau 7 Bornes de mise à la terre

## 3.5 Platine de contrôle

![](_img/p0019-07.png){width=641px}

**Illustration 4: Vue de la platine de contrôle**

<span id="page-20"></span>

![](_img/p0020-01.png){width=68px}

### Manuel d’utilisation

### Vue d’ensemble des produits

- 1 Support du LCP (LCP non illustré) 8 Platine de contrôle 2 Commutateur de terminaison du bus (voir 5.11.8.29 Port USBConfiguration de la communication série RS485)10 Commutateurs d’entrée analogique A53/A54 (voir

- 3 Bornes de communication série (voir le Tableau 10) 5.11.13 Sélection du signal d’entrée de tension/ courant)

- 4 Bornes d’entrée/sortie digitale (voir le Tableau 11)11 Bornes d’entrée/sortie analogique (voir le Tableau

- 5 Étriers de serrage/CEM12)6 Relais 1 et 2 (voir 5.11.4 Bornes de relais)12 Bornes de résistance de freinage, 104-106 (sur la carte de puissance sous la platine de contrôle)

- 7 Carte de commande (sous le LCP et les bornes de commande) 13 Carte de puissance (sous la platine de contrôle)

## 3.6 Panneau de commande local (LCP)

![](_img/p0020-06.png){width=322px}

**Illustration 5: Panneau de commande local graphique (LCP)**

Le panneau de commande local (LCP) correspond à l’ensemble composé d’un écran et d’un clavier à l’avant du variateur. Le LCP sert à :

- commander le variateur et le moteur ;

- accéder aux paramètres du variateur et programmer celui-ci ;

- afficher des données d’exploitation, l’état du variateur et des avertissements.

Un panneau de commande local numérique (NLCP) est disponible en option. Le NLCP fonctionne de la même manière que le LCP, mais avec quelques différences. Pour savoir comment utiliser le NLCP, consulter le guide de programmation spécifique au produit.

A. Zone d’affichage

Chaque lecture d’affichage a un paramètre qui lui est associé. Voir Tableau 3.L’information affichée sur le LCP peut être personnalisée pour des applications spécifiques. Se reporter à Mon menu personnel dans la section Menu du LCP.

<span id="page-21"></span>

![](_img/p0021-02.png){width=68px}

### Vue d’ensemble des produits

**Tableau 3: Zone d’affichage du LCP**

|**Numéro**|**Paramètre**|**Réglage par défaut**|
|---|---|---|
|A1.1|Paramètre 0-20 Affich. ligne 1.1 petit|Reference [Unit] (Réf. [unité])|
|A1.2|Paramètre 0-21 Affich. ligne 1.2 petit|Analog input 53 [V] (Entrée ANA 53 [V])|
|A1.3|Paramètre 0-22 Affich. ligne 1.3 petit|Motor current [A] (Courant du moteur [A])|
|A2|Paramètre 0-23 Affich. ligne 2 grand|Frequency [Hz] (Fréquence [Hz])|
|A3|Paramètre 0-24 Affich. ligne 3 grand|Feedback [Unit] (Signal de retour [Unité])|

B. Touches de menu

Les touches de menu servent à l’accès aux menus, à la configuration des paramètres, à la navigation parmi les modes d’affichage d’état lors du fonctionnement normal et à la visualisation des données de la mémoire des défauts.

**Tableau 4: Touches de menu du LCP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Touche</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>B1</td><td>Status (État)</td><td>Indique les informations d’exploitation.</td></tr>
<tr><td>B2</td><td>Quick Menu (Menu rapide)</td><td>Permet d’accéder aux paramètres pour des réglages de base. Fournit également les étapes d’application détaillées. Se reporter à Mode menu rapide dans la section Menu du LCP.</td></tr>
<tr><td>B3</td><td>Menu principal</td><td>Permet d’accéder à tous les paramètres. Se reporter à Mode menu principal dans la section Menu du LCP.</td></tr>
<tr><td>B4</td><td>Journal d'Alarme</td><td>Aﬃche une liste des avertissements actuels et les 10 dernières alarmes.</td></tr>
</table>
</div>

#### C. Touches de navigation

Les touches de navigation servent à programmer des fonctions et à déplacer le curseur à l’écran. Elles peuvent aussi permettre de commander la vitesse en mode local (Hand). La luminosité de l’affichage peut être réglée en appuyant sur [Status] et [▵]/[▿].

**Tableau 5: Touches de navigation du LCP**

|**Numéro**|**Touche**|**Fonction**|
|---|---|---|
|C1|Back|Renvoie à l’étape ou à la liste du niveau précédent de la structure de menu.|
|C2|Cancel|Annule la dernière modification ou le dernier ordre tant que le mode d’affichage n’a pas été modifié.|
|C3|Info|Donne une définition de la fonction affichée.|
|C4|OK|Donne accès aux groupes de paramètres ou active une option.|
|C5|[▵][▹] [▿] [◃]|Navigue entre les options du menu.|

D. Voyants

Les voyants identifient l’état du variateur et fournissent une notification visuelle des conditions d’avertissement ou de panne.

**Tableau 6: Voyants du LCP**

|**Numéro**|**Voyant**|**LED**|**Fonction**|
|---|---|---|---|
|D1|On|Vert|S’allume lorsque le variateur est alimenté par la tension réseau ou une alimentation externe 24 V.|
|D2|Warn.|Jaune|S’allume lorsque les conditions d’avertissement sont actives. Un texte s’affiche pour identifier le<br>problème.|
|D3|Alarme|Rouge|S’allume pendant une condition de panne. Un texte s’affiche pour identifier le problème.|

E. Touches d’exploitation et Reset

Les touches d’exploitation se trouvent en bas du panneau de commande local.

<span id="page-22"></span>

![](_img/p0022-03.png){width=68px}

**Tableau 7: Touches d’exploitation du LCP et Reset**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Touche</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>E1</td><td>[Hand On]</td><td>Démarre le variateur en commande locale. Un signal d’arrêt externe via une entrée de commande ou la communication série annule la commande locale [Hand On].</td></tr>
<tr><td>E2</td><td>Oﬀ</td><td>Arrête le moteur, mais ne coupe pas la tension appliquée au variateur.</td></tr>
<tr><td>E3</td><td>Réinitialisation alarme</td><td>Réinitialise le variateur manuellement après qu’une panne a été corrigée.</td></tr>
<tr><td>E4</td><td>Auto On</td><td>Met le système en mode d’exploitation à distance aﬁn qu’il puisse répondre à un ordre de démar-rage externe par les bornes de commande ou par communication série.</td></tr>
</table>
</div>

## 3.7 Menu du LCP

#### Menus rapides

Le mode Quick Menus (Menus rapides) propose une liste de menus servant à configurer et à utiliser le variateur. Sélectionner le mode Quick Menus (Menus rapides) à l’aide de la touche [Quick Menus]. L’affichage correspondant apparaît sur l’écran du LCP.

![](_img/p0022-09.png){width=313px}

**Illustration 6: Affichage du menu rapide**

#### Q1 My Personal Menu (Mon menu personnel)

Le Menu personnel permet de définir ce qui apparaît dans la zone d’affichage. Se reporter au 3.6 Panneau de commande local (LCP).Ce menu peut aussi afficher jusqu’à 50 paramètres préprogrammés. Ces 50 paramètres sont saisis manuellement au paramètre 0-25 Mon menu personnel.

#### Q2 Config. rapide

Les paramètres disponibles dans Q2 Config. rapide comportent les données de base du système et du moteur qui sont toujours nécessaires à la configuration du variateur. Voir la section 6.3.3 Saisie des informations du système pour les étapes de configuration.

Q3 Régl. fonction

Les paramètres disponibles dans Q3 Régl. fonction contiennent les données des fonctions de ventilateur, de compresseur et de pompe. Le menu comporte également les paramètres d’affichage du LCP, des vitesses digitales prédéfinies, de mise à l’échelle des références analogiques, des applications en boucle fermée zone unique et zones multiples.

#### Q4 Smart Setup (Configuration intelligente)

Q4 Smart Setup (Configuration intelligente) guide l’utilisateur parmi les réglages types des paramètres utilisés pour configurer l’une des quatre applications suivantes :

- Pompe/moteur unique

- Alternance des moteurs

- Maître/suiveur

- Cascade de base

La touche [Info] permet d’accéder aux informations d’aide relatives à des sélections, réglages et messages.

Q5 Changes Made (Modif. effectuées)

Sélectionner Q5 Changes Made (Modif. effectuées) pour obtenir des informations concernant :

- les 10 dernières modifications ;

- les modifications faites par rapport au réglage par défaut.

<span id="page-23"></span>

![](_img/p0023-03.png){width=68px}

#### Q6 Loggings (Enregistrements)

Utiliser Q6 Loggings (Enregistrements) pour rechercher une erreur. Sélectionner Loggings (Enregistrements) pour obtenir des informations concernant les lignes d’affichage. Les informations apparaissent sous forme graphique. Seuls les paramètres sélectionnés entre le paramètre 0-20 Affich. ligne 1.1 petit et le paramètre 0-24 Affich. ligne 3 grand peuvent être visualisés. Il est possible de mémoriser jusqu’à 120 exemples à des fins de référence ultérieure.

**Tableau 8: Exemples de paramètre dans Enregistrements**

|**Q6 Loggings (Enregistrements)**||
|---|---|
|Paramètre 0-20 Affich. ligne 1.1 petit|Reference [Unit] (Réf. [unité])|
|Paramètre 0-21 Affich. ligne 1.2 petit|Analog input 53 [V] (Entrée ANA 53 [V])|
|Paramètre 0-22 Affich. ligne 1.3 petit|Motor current [A] (Courant du moteur [A])|
|Paramètre 0-23 Affich. ligne 2 grand|Frequency [Hz] (Fréquence [Hz])|
|Paramètre 0-24 Affich. ligne 3 grand|Feedback [Unit] (Signal de retour [Unité])|

#### Q7 Eau et pompes

Les paramètres disponibles dans Q7 Eau et pompes contiennent les données élémentaires nécessaires à la configuration des applications de pompe à eau.

Main Menu (Menu principal)

Le mode Main Menu (Menu principal) est utilisé pour :

- Répertorier tous les groupes de paramètres disponibles pour le variateur et les options de variateur.

- Modifier les valeurs des paramètres.

![](_img/p0023-14.png){width=312px}

**Illustration 7: Affichage du menu principal**

<span id="page-24"></span>

![](_img/p0024-03.png){width=68px}

## 4 Installation mécanique

## 4.1 Éléments fournis

Les éléments fournis peuvent varier en fonction de la configuration du produit.

- Vérifier que les éléments fournis et les informations disponibles sur la plaque signalétique correspondent à ceux de la confirmation de la commande.

- Vérifier visuellement l’emballage et le variateur pour s’assurer de l’absence de dommages dus à une mauvaise manipulation pendant le transport. Signaler tout dommage auprès du transporteur. Conserver les pièces endommagées à des fins de clarification.

![](_img/p0024-09.png){width=269px}

**Illustration 8: Plaque signalétique du coffret E2h (exemple)**

- 1 Code de type

   - 4 Tension d’alimentation, fréquence et courant d’entrée (à basse/haute tension)

- 2 Référence et numéro de série

- 3 Dimensionnement puissance

- 5 Tension de sortie, fréquence et courant de sortie (à basse/haute tension)

- 6 Temps de décharge

## R E M A R Q U E

#### GARANTIE

Le retrait de la plaque signalétique du variateur est susceptible d’entraîner une perte de garantie.

## 4.2 Outils requis

Réception/déchargement

- Poutre en I et crochets prévus pour soulever le poids du variateur. Se reporter à la section Dimensionnements puissance, poids et dimensions.

- Grue ou autre dispositif de levage pour mettre l’unité en place.

#### Installation

- Perceuse avec foret de 10 ou 12 mm.

- Mètre-ruban.

- Diverses tailles de tournevis cruciformes et plats.

- Clé avec douilles métriques (7-17 mm).

<span id="page-25"></span>

![](_img/p0025-03.png){width=68px}

- Extensions pour clé.

- Tournevis Torx (T25 et T50).

- Poinçon pour tôle pour plaque d’entrée des câbles.

## 4.3 Stockage du variateur

Stocker le variateur dans un endroit sec. Garder l’équipement étanche dans son emballage jusqu’à l’installation. Se reporter à la section Conditions ambiantes pour la température ambiante recommandée.

Aucun réveil périodique des condensateurs (charge du condensateur) n’est nécessaire pendant le stockage tant qu’il ne dure pas plus de 12 mois.

## 4.4 Environnement d’exploitation

## 4.4.1 Vue d’ensemble

Dans des environnements exposés à des liquides, à des particules ou à des gaz corrosifs en suspension dans l’air, s’assurer que la protection nominale IP/NEMA de l’équipement correspond à l’environnement d’installation. Se reporter à la section Conditions ambiantes.

## R E M A R Q U E

#### CONDENSATION

L’humidité peut se condenser sur les composants électroniques et provoquer des courts-circuits.

- Éviter toute installation dans des endroits exposés au gel.

- Installer un appareil de chauffage en option lorsque l’unité est plus froide que l’air ambiant.

- Le fonctionnement en mode veille réduit le risque de condensation tant que la dissipation de puissance maintient le circuit au sec.

## R E M A R Q U E

#### CONDITIONS AMBIANTES EXTRÊMES

Des températures hautes ou basses compromettent la performance et la longévité de l’unité.

- Ne pas utiliser dans des environnements où la température ambiante dépasse 55 °C (131 °F).

- L’unité peut fonctionner à des températures allant jusqu’à -10 °C (14 °F). Cependant, le fonctionnement correct à charge nominale est garanti à 0 °C (32 °F) ou plus uniquement. Par ailleurs, le signal de retour de température ne s’affiche pas lorsque les températures sont inférieures à 0 °C (32 °F).

- Fournir une climatisation supplémentaire pour l’armoire ou le site d’installation lorsque la température dépasse les limites de température ambiante.

## 4.4.2 Gaz

Les gaz agressifs, tels que le sulfure d’hydrogène, le chlore ou l’ammoniac, peuvent endommager les composants électriques et mécaniques. L’unité utilise des cartes électroniques tropicalisées pour réduire les effets des gaz agressifs.

Pour connaître les valeurs nominales et les spécifications des classes de tropicalisation conformes, se reporter à la section Conditions ambiantes.

## 4.4.3 Poussière

Lors de l’installation de l’unité dans un environnement poussiéreux, veiller à ce que de la poussière ne s’accumule pas sur les éléments suivants :

- composants électroniques ;

- radiateur ;

- ventilateurs.

Veiller à ce qu’il n’y ait pas d’accumulation de poussière sur le radiateur et les ventilateurs. Lorsque la poussière s’accumule sur les composants électroniques, elle crée une couche d’isolation. Cette couche réduit la capacité de refroidissement des composants, ils deviennent ainsi plus chauds. L’environnement plus chaud diminue la durée de vie des composants électroniques. La poussière peut également s’accumuler sur les pales du ventilateur et causer un déséquilibre qui empêchera le ventilateur de refroidir l’unité

<span id="page-26"></span>

![](_img/p0026-02.png){width=68px}

### Installation mécanique

correctement. L’accumulation de poussière peut aussi endommager les paliers du ventilateur et entraîner une panne précoce de celui-ci.

Pour plus d’informations, se reporter à la section Maintenance et entretien.

## 4.4.4 Atmosphèrespotentiellement explosives

## A V E R T I S S E M E N T

#### EXPLOSIVE ATMOSPHERE

Installing the drive in a potentially explosive atmosphere can lead to death, personal injury, or property damage.

- Install the unit in a cabinet outside of the potentially explosive area.

- Use a motor with an appropriate ATEX protection class.

- Install a PTC temperature sensor to monitor the motor temperature.

- Install short motor cables.

- Use sine-wave output filters when shielded motor cables are not used.

Conformément à la directive européenne 2014/34/UE, tous les dispositifs électriques ou électroniques destinés à être utilisés dans un mélange potentiellement explosif d’air, de gaz inflammables ou de poussière doivent avoir la certification ATEX. Les systèmes fonctionnant dans cet environnement doivent satisfaire aux conditions particulières suivantes pour être conformes à la classe de protection ATEX :

- La classe d spécifie qu’en cas d’étincelles, elle sera confinée dans un espace protégé.

- La classe e interdit toute étincelle.

Moteurs avec protection de classe d

Ne nécessitent pas d’approbation. Des câblages et un confinement spéciaux sont nécessaires.

Moteurs avec protection de classe e ou n

Associée à un dispositif de surveillance PTC agréé ATEX tel que le VLT<sup>®</sup> PTC Thermistor Card MCB 112, l’installation n’a pas besoin d’homologation individuelle par un organisme agréé.

Moteurs avec protection de classe d/e

Le moteur lui-même présente une classe de protection contre l’inflammation e, alors que le câblage du moteur et l’environnement de connexion sont compatibles avec la classe de protection d. Pour atténuer le pic de tension élevé, utiliser un filtre sinus à la sortie du variateur.

## R E M A R Q U E

#### SURVEILLANCE PAR CAPTEUR DE LA THERMISTANCE DU MOTEUR

Les unités équipées de l’option VLT<sup>®</sup> PTC Thermistor Card MCB 112 ont la certification PTB pour les atmosphères potentiellement explosives.

## 4.5 Conditions de l’installation

## R E M A R Q U E

#### SURCHAUFFE

Toute mauvaise installation peut entraîner une surchauffe et une réduction des performances.

- Installer le variateur conformément aux exigences d’installation et de refroidissement.

- Placer l’unité le plus près possible du moteur. Se reporterà 9.5 Spécifications du câble pour la longueur maximale de câble moteur.

- Assurer la stabilité de l’unité en la montant sur une surface solide.

- Les boîtiers E3h et E4h peuvent être montés :

<span id="page-27"></span>

![](_img/p0027-03.png){width=68px}

   - verticalement sur la plaque arrière du panneau (installation classique) ;

   - verticalement dans le sens inverse sur la plaque arrière du panneau. Consulter l’usine ;

   - horizontalement sur le dos, sur la plaque arrière du panneau. Consulter l’usine ;

   - horizontalement sur le côté, sur la base du panneau. Consulter l’usine.

- Veiller à ce que l’emplacement d’installation soit suffisamment résistant pour supporter le poids de l’unité.

- S’assurer que l’espace autour de l’unité permet un refroidissement adéquat. Se reporter au 9.9 Débit d’air dans le boîtier.

- Garantir que l’accès est suffisant pour ouvrir la porte.

- Garantir l’entrée du câble par le bas.

## 4.6 Critères de refroidissement

## R E M A R Q U E

#### SURCHAUFFE

Toute mauvaise installation peut entraîner une surchauffe et une réduction des performances.

- Installer le variateur conformément aux critères d’installation et de refroidissement.

- S’assurer qu’un dégagement en haut et en bas est prévu pour le refroidissement. Exigence relative au dégagement : 225 mm (9 po).

- Prévoir un débit d’air suffisant. Voir 4.7 Débits d’air nominaux E1h-E4h.

- Le déclassement doit être envisagé pour des températures comprises entre 45 °C (113 °F) et 55 °C (131 °F) et une altitude de 1 000 m (3 300 pi) au-dessus du niveau de la mer. Pour plus d’informations, se reporter au manuel de configuration du produit.

Le variateur utilise un concept de refroidissement par canal arrière qui élimine l’air de refroidissement du radiateur. Environ 90 % de la chaleur du canal arrière du variateur est évacuée. Rediriger l’air du canal arrière du panneau ou de l’enceinte en utilisant l’un des dispositifs ci-dessous :

- Refroidissement par gaine.

- Refroidissement par l’arrière.

#### Refroidissement par gaine

Des kits de refroidissement par canal arrière sont disponibles pour évacuer l’air de refroidissement du radiateur hors du panneau lorsque des variateurs IP20/châssis sont installés dans un boîtier Rittal. L’utilisation de ces kits réduit la chaleur dans le panneau et des ventilateurs de porte plus petits peuvent être spécifiés.

Refroidissement par l’arrière

L’installation de couvercles supérieur et inférieur sur l’unité permet à l’air de refroidissement par canal arrière d’être évacué hors de l’enceinte.

## 4.7 Débits d’air nominaux E1h-E4h

Pour les boîtiers E3h et E4h (IP20/châssis), il faut au moins un ventilateur de porte sur le boîtier pour éliminer la chaleur non prise en charge par le canal arrière du variateur. Cela permet aussi d’éliminer les pertes supplémentaires générées par d’autres composants à l’intérieur du variateur. Pour sélectionner la taille de ventilateur adéquate, calculer le débit d’air total requis, comme indiqué dans leTableau 9.

**Tableau 9: Débits d’air nominaux**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Variateur</strong></th><th><strong>Ventilateur de porte/ventilateur supérieur [m³/h (cfm)]</strong></th><th><strong>Ventilateur de radiateur [m³/h (cfm)]</strong></th></tr>
<tr><td>E1h</td><td>510 (300)</td><td>994 (585)</td></tr>
<tr><td>E2h</td><td>552 (325)</td><td>1 053–1 206 (620–710)</td></tr>
<tr><td>E3h</td><td>595 (350)</td><td>994 (585)</td></tr>
<tr><td>E4h</td><td>629 (370)</td><td>1 053–1 206 (620–710)</td></tr>
</table>
</div>

<span id="page-28"></span>

![](_img/p0028-03.png){width=68px}

## 4.8 Levage du variateur

## A V E R T I S S E M E N T

#### LEVAGE DE CHARGE LOURDE

Le variateur est lourd, et le non-respect des réglementations de sécurité locales en matière de levage de charges lourdes peut entraîner la mort, des blessures graves ou des dégâts matériels.

- S’assurer que l’équipement de levage est en état de fonctionner.

- Vérifier le poids du variateur et veiller à ce que l’équipement de levage puisse soulever le poids en toute sécurité.

- Diamètre maximum de la barre de levage : 20 mm (0,8 po).

- Angle de la partie supérieure du variateur au câble de levage : 60° ou plus.

- Tester le levage du variateur sur environ 610 mm (24 po) pour vérifier le centre de gravité du point de levage. Repositionner le point de levage si l’unité n’est pas de niveau.

Toujours lever le variateur à l’aide d’une barre de levage introduite dans les anneaux de levage. Voirl’Illustration 9.

![](_img/p0028-14.png){width=113px}

![](_img/p0028-15.png){width=121px}

![](_img/p0028-16.png){width=8px}

**Illustration 9: Méthode de levage recommandée**

## 4.9 Installation mécanique E1h/E2h

Les boîtiers de taille E1h et E2h ne sont prévus que pour des installations au sol et sont fournis avec un socle et une plaque d’entrée des câbles. Il est nécessaire d’installer le socle et la plaque d’entrée des câbles pour que l’installation soit correcte.

Le socle mesure 200 mm (7,9 po) et comporte une ouverture à l’avant pour assurer le débit d’air nécessaire au refroidissement des composants de puissance du variateur.

La plaque d’entrée des câbles est nécessaire pour assurer le refroidissement des composants de commande du variateur via le ventilateur de porte, et pour garantir la protection nominale IP21/Type 1 ou IP54/Type 12.

## 4.9.1 Fixation du socle au sol

#### Procédure

**1.** Déterminer l’emplacement adéquat de l’unité, en tenant compte des conditions de fonctionnement et de l’accès aux câbles.

**2.** Ôter le panneau avant du socle pour accéder aux trous de fixation.

**3.** Installer le socle sur le sol et le fixer à l’aide de 6 boulons dans les trous de fixation.

<span id="page-29"></span>

![](_img/p0029-03.png){width=68px}

#### Exemple

![](_img/p0029-05.png){width=297px}

![](_img/p0029-06.png){width=10px}

**Illustration 10: Points de fixation du socle au sol (entourés)**

## 4.9.2 Fixation d’un boîtier E1h/E2h sur le socle

Le socle doit être fixé au sol à l’aide de 6 boulons avant d’installer le boîtier.

#### Procédure

**1.** Soulever le variateur et le placer sur le socle. Deux boulons situés à l’arrière du socle coulissent dans les deux trous ovalisés à l’arrière du boîtier. Positionner le variateur en ajustant les boulons vers le haut ou le bas. Fixer de façon lâche à l’aide de 2 écrous M10 et de supports de verrouillage. Voirl'Illustration 11.

**2.** Vérifier qu’il y a un dégagement de 225 mm (9 po) en haut pour l’évacuation d’air.

**3.** Vérifier que l’entrée d’air au bas de la façade de l’unité n’est pas obstruée.

**4.** Au niveau du haut du socle, fixer le boîtier à l’aide de 6 fixations M10 x 30. Voirl’Illustration 12.Fixer de façon lâche chaque boulon jusqu’à ce que tous les boulons soient installés.

**5.** Fixer chaque boulon fermement et serrer à un couple de 19 Nm (169 po-lb).

**6.** Serrer les 2 écrous M10 situés à l’arrière du boîtier à un couple de 19 Nm (169 po-lb).

#### Exemple

![](_img/p0029-18.png){width=316px}

**Illustration 11: Points de fixation du socle à l’arrière du boîtier**

<span id="page-30"></span>

![](_img/p0030-01.png){width=68px}

### Manuel d’utilisation

### Installation mécanique

   - 4 Trou ovalisé dans le boîtier

- 1 Boîtier 4 Trou ovalisé dans le boîtier 2 Socle 5 Boulon à l’arrière du socle 3 Écrou M10 6 Support de verrouillage

   - 5 Boulon à l’arrière du socle

![](_img/p0030-07.png){width=287px}

![](_img/p0030-08.png){width=290px}

**Illustration 12: Points de fixation du socle au boîtier**

![](_img/p0030-10.png){width=623px}

## 4.9.3 Création d’ouvertures pour les câbles pour un boîtier E1h/E2h

La plaque d’entrée des câbles est une tôle munie de goujons le long du bord extérieur. Elle fournit des points d’entrée et de terminaison des câbles, et doit être installée afin de garantir la protection nominale IP21/IP54 (Type 1/Type 12). La plaque est placée entre le boîtier du variateur et le socle. En fonction de l’orientation des goujons, la plaque peut être installée depuis l’intérieur du boîtier ou du socle. Pour les dimensions de la plaque d’entrée des câbles, se reporterà 9.8.1 Dimensions extérieures E1h et 9.8.2 Dimen-sions extérieures E2h.

#### Procédure

**1.** Créer des orifices d’entrée de câble dans la plaque d’entrée des câbles à l’aide d’un poinçon pour tôle.

**2.** Insérer la plaque d’entrée des câbles selon l’une des méthodes suivantes :

   - Pour insérer la plaque d’entrée des câbles à travers le socle, la faire coulisser dans la fente (4) à l’avant du socle.

   - Pour insérer la plaque d’entrée des câbles à travers le boîtier, l’incliner jusqu’à ce qu’elle puisse être coulissée sous les supports ovalisés.

**3.** Aligner les goujons de la plaque d’entrée des câbles sur les trous du socle et les fixer à l’aide de 10 écrous M5 (2).

**4.** Serrer chaque écrou au couple de 2,3 Nm (20 po-lb).

<span id="page-31"></span>

![](_img/p0031-03.png){width=68px}

#### Exemple

![](_img/p0031-05.png){width=291px}

![](_img/p0031-06.png){width=298px}

**Illustration 13: Installation de la plaque d’entrée des câbles**

![](_img/p0031-08.png){width=484px}

## 4.10 Installation mécanique E3h/E4h

Les boîtiers de taille E3h et E4h sont prévus pour un montage sur un mur ou sur un panneau dans un boîtier. Une plaque d’entrée des câbles en plastique est installée sur le boîtier. Elle sert à empêcher tout accès non intentionnel aux bornes dans une unité IP20/ châssis protégé.

## R E M A R Q U E

#### OPTION RÉGÉNÉRATION/RÉPARTITION DE LA CHARGE

À cause des bornes exposées au-dessus du boîtier, les unités munies de l’option régénération/répartition de la charge présentent une protection nominale IP00.

## 4.10.1 Fixation du boîtier E3h/E4h sur une plaque de montage ou sur un mur

#### Procédure

**1.** Percer les trous de fixation en fonction de la taille du boîtier. Se reporterà 9.8.3 Dimensions extérieures E3h et 9.8.4 Dimen-sions extérieures E4h.

**2.** Fixer le haut du boîtier du variateur sur la plaque de montage ou sur le mur.

**3.** Fixer le bas du boîtier du variateur sur la plaque de montage ou sur le mur.

## 4.10.2 Création d’ouvertures pour les câbles pour un boîtier E3h/E4h

La plaque d’entrée des câbles recouvre la partie inférieure du boîtier du variateur et doit être installée afin de garantir la protection nominale IP20/châssis. Elle est composée de carrés en plastique qui peuvent être découpés afin de permettre le passage des câbles vers les bornes. Voirl’Illustration 14.

#### Procédure

**1.** Retirer le panneau inférieur et la protection borniers. Voirl’Illustration 15.

   - **a.** Détacher le panneau inférieur en ôtant 4 vis T25.

<span id="page-32"></span>

![](_img/p0032-03.png){width=68px}

   - **b.** Retirer les 5 vis T20 reliant le bas du variateur et le haut de la protection borniers, puis ôter la protection borniers en tirant tout droit.

**2.** Déterminer la taille et la position des câbles moteur, réseau et de terre. Noter leur position et leurs mesures.

**3.** En fonction des mesures et de la position des câbles, créer des ouvertures dans la plaque d’entrée des câbles en plastique en découpant les carrés requis.

**4.** Faire coulisser la plaque d’entrée des câbles en plastique (7) sur les rails inférieurs de la protection borniers.

**5.** Incliner l’avant de la protection borniers vers le bas jusqu’à ce que les points de fixation (8) reposent sur les supports de variateur rainurés (6).

**6.** S’assurer que les panneaux latéraux de la protection borniers se trouvent sur la glissière extérieure (5).

**7.** Enfoncer la protection borniers jusqu’à ce qu’elle soit insérée dans le support de variateur rainuré.

**8.** Incliner l’avant de la protection borniers vers le haut jusqu’à ce que le trou de fixation au bas du variateur soit aligné avec l’ouverture en forme de serrure (9) dans la protection borniers. Fixer à l’aide de 2 vis T25 et serrer au couple de 2,3 Nm (20 po-lb).

**9.** Fixer le panneau inférieur à l’aide de 3 vis T25 et serrer au couple de 2,3 Nm (20 po-lb).

#### Exemple

![](_img/p0032-14.png){width=294px}

**Illustration 14: Plaque d’entrée des câbles en plastique**

- 1 Carré en plastique

- 2 Carrés ôtés pour le passage des câbles

<span id="page-33"></span>

![](_img/p0033-02.png){width=68px}

### Installation mécanique

![](_img/p0033-04.png){width=295px}

![](_img/p0033-05.png){width=10px}

**Illustration 15: Assemblage de la plaque d’entrée des câbles et de la protection borniers**

<span id="page-34"></span>

![](_img/p0034-01.png){width=68px}

### Manuel d’utilisation

### Installation mécanique

|1|Bornes de répartition de la charge/régén. (en op-|6<br>Support rainuré du variateur|
|---|---|---|
||tion)|7<br>Plaque d’entrée des câbles en plastique (installée)|
|2|Panneau inférieur|8<br>Point de fixation|
|3|Protection borniers|9<br>Ouverture en forme de serrure|
|4|Trou passe-fils pour le câblage de commande||
|5|Glissière||

## 4.10.3 Installation des bornes de répartition de la charge/régén. sur un boîtier E3h/E4h

Les bornes de répartition de la charge/régén., situées en haut du variateur, ne sont pas installées en usine afin d’éviter les dommages pendant le transport.

#### Procédure

**1.** Enlever la plaque de montage des bornes, 2 bornes, l’étiquette et les fixations du sac d’accessoires fourni avec le variateur.

**2.** Retirer le couvercle de l’ouverture de répartition de la charge/régén. en haut du variateur. Réserver les 2 fixations M5 pour les réutiliser ultérieurement.

**3.** Retirer le support en plastique et installer la plaque de montage des bornes sur l’ouverture de répartition de la charge/ régén. Fixer à l’aide de 2 fixations M5 et serrer au couple de 2,3 Nm (20 po-lb).

**4.** Installer les deux bornes sur la plaque de montage des bornes à l’aide d’une fixation M10 par borne. Serrer au couple de 19 Nm (169 po-lb).

**5.** Installer l’étiquette à l’avant des bornes comme indiqué surl’Illustration 16.Fixer à l’aide de 2 vis M4 et serrer au couple de 1,2 Nm (10 po-lb).

#### Exemple

![](_img/p0034-14.png){width=316px}

**Illustration 16: Bornes de répartition de la charge/régén.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1 Fixation d’étiquette, M4<br>2 Étiquette<br>3 Borne de répartition de la charge/régén.</td><td>4 Fixation de borne, M10<br>5 Plaque de montage des bornes munie de 2 ouver-tures</td></tr>
</table>
</div>

<span id="page-35"></span>

![](_img/p0035-03.png){width=68px}

## 5 Installation électrique

## 5.1 Consignes de sécurité

Voir la section Précautions de sécurité pour connaître les avertissements de sécurité généraux.

## R E M A R Q U E

#### CHALEUR EXCESSIVE ET DÉGÂTS MATÉRIELS

Un surcourant peut produire une chaleur excessive dans le variateur. Si une protection contre les surcourants n’est pas prévue, cela peut entraîner un risque d’incendie et des dégâts matériels.

- Un équipement de protection supplémentaire, tel qu’une protection contre les courts-circuits ou une protection thermique du moteur entre le variateur et le moteur, est requis pour les applications à moteurs multiples.

- Des fusibles d’entrée sont nécessaires pour assurer une protection contre les courts-circuits et les surcourants. S’ils ne sont pas installés en usine, les fusibles doivent être fournis par l’installateur. Voir les valeurs nominales maximales des fusibles au chapitre Spécifications.

## R E M A R Q U E

#### CARACTÉRISTIQUES ET TYPES DE CÂBLES

L’ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante. Pour les raccordements électriques, un fil de cuivre prévu pour 75 °C (167 °F) minimum est recommandé. Se reporter au chapitre Spécifications.

## A V E R T I S S E M E N T

#### TENSION INDUITE

La tension induite des câbles du moteur de sortie de divers variateurs acheminés ensemble peut charger les condensateurs de l’équipement, même lorsque ce dernier est hors tension et verrouillé. Le fait de ne pas acheminer les câbles du moteur de sortie séparément ou de ne pas utiliser de câbles blindés peut entraîner la mort ou des blessures graves.

- Acheminer séparément les câbles du moteur de sortie ou utiliser des câbles blindés.

- Verrouiller tous les variateurs en même temps.

## A V E R T I S S E M E N T

#### RISQUE DE CHOC ÉLECTRIQUE

Le variateur peut entraîner un courant CC dans le conducteur PE. Si un relais de protection différentielle (RCD) de type B n’est pas utilisé, il se peut que le RCD ne fournisse pas la protection prévue, ce qui peut entraîner la mort ou des blessures graves.

- Lorsqu'un RCD est utilisé comme protection contre les chocs électriques, seul un dispositif de type B est autorisé du côté alimentation.

## R E M A R Q U E

#### DÉGÂTS MATÉRIELS

Le réglage par défaut ne prévoit pas de protection contre la surcharge du moteur. Pour le marché nord-américain, la fonction ETR assure la protection de classe 20 contre la surcharge du moteur, en conformité avec NEC. En l’absence de réglage de la fonction ETR, la protection du moteur contre la surcharge n’est pas assurée et des dommages matériels peuvent survenir en cas de surchauffe du moteur.

- Activer la fonction ETR en réglant le paramètre 1-90 Protect. thermique mot. sur [ETR Alarme] ou [ETR Avertis.].

## 5.2 Installation conforme aux critères CEM

Pour que l’installation soit conforme aux critères CEM, se reporter au schéma de câblage et suivre les instructions concernant :

<span id="page-36"></span>

![](_img/p0036-03.png){width=68px}

- Raccordement du moteur.

- Raccordement au réseau CA.

- Raccordement à la terre.

- Câblage de commande.

Ne pas oublier d’effectuer ce qui suit :

- En cas d’utilisation de relais, de câbles de commande, d’une interface signal, d’un bus de terrain ou d’un frein, raccorder le blindage au boîtier aux deux extrémités. Si le chemin de mise à la terre présente une impédance élevée, est bruyant ou est porteur de courant, rompre le raccordement du blindage à 1 extrémité pour éviter des boucles de courant à la terre.

- Réacheminer les courants vers l’unité à l’aide d’une plaque de montage métallique. Assurer un bon contact électrique à partir de la plaque de montage à travers les vis de montage et jusqu’au châssis du variateur.

- Utiliser des câbles blindés pour les câbles de sortie du moteur. Il est aussi possible d’utiliser des câbles moteur non blindés au sein d’un conduit métallique.

- Veiller à utiliser des câbles moteur et du frein aussi courts que possible pour réduire le niveau d’interférences émises par le système dans son ensemble.

- Éviter de placer les câbles moteur et du frein à côté de câbles sensibles aux perturbations.

- Pour les lignes de communication et de commande/d’ordre, suivre les normes du protocole de communication spécifique. Par exemple, pour la connexion USB, il convient d’utiliser des câbles blindés, mais pour la connexion RS485/Ethernet, des câbles UTP blindés ou non blindés peuvent être utilisés.

- S’assurer que toutes les connexions de borne de commande sont PELV.

## R E M A R Q U E

#### EXTRÉMITÉS BLINDÉES TORSADÉES (QUEUES DE COCHON)

Les extrémités blindées torsadées (queues de cochon) augmentent l’impédance du blindage à des fréquences élevées, ce qui réduit l’effet du blindage et accroît le courant de fuite.

- Utiliser des étriers de blindage intégrés au lieu d’extrémités blindées torsadées.

## R E M A R Q U E

#### CÂBLES BLINDÉS

Si ni câbles blindés ni conduits métalliques ne sont utilisés, l’unité et l’installation ne satisfont pas aux limites réglementaires relatives aux niveaux d’émission de radiofréquence (RF).

## R E M A R Q U E

#### INTERFÉRENCES CEM

Toute mauvaise isolation des câbles d’alimentation, moteur et de commande risque de provoquer une baisse des performances ou un comportement inattendu.

- Utiliser des câbles blindés pour le câblage du moteur et le câblage de commande.

- Utiliser des câbles séparés pour le câblage d’entrée réseau, du moteur et de commande.

- Prévoir au moins 200 mm (7,9 po) de séparation entre les câbles d’entrée réseau, les câbles moteur et les câbles de commande.

## R E M A R Q U E

#### INSTALLATION À HAUTE ALTITUDE

Il existe un risque de surtension. L’isolation entre les composants et les pièces critiques peut s’avérer insuffisante et ne pas satisfaire aux exigences PELV.

- Utiliser des dispositifs de protection externe ou une isolation galvanique. Pour les installations au-dessus de 2 000 m (6 500 pi) d’altitude, contacter Danfoss concernant la norme PELV.

<span id="page-37"></span>

![](_img/p0037-02.png){width=68px}

### Installation électrique

## R E M A R Q U E

#### CONFORMITÉ PELV

Éviter les électrocutions en utilisant une alimentation électrique de type PELV (très basse tension de protection) et en respectant les réglementations PELV locales et nationales.

![](_img/p0037-07.png){width=645px}

**Illustration 17: Exemple d’installation conforme aux exigences CEM**

<span id="page-38"></span>

![](_img/p0038-01.png){width=68px}

### Manuel d’utilisation

### Installation électrique

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>PLC</td><td>10</td><td>Câble réseau (non blindé)</td></tr>
<tr><td>2</td><td>Câble d’égalisation de 16 mm² (6 AWG) minimum</td><td>11</td><td>Contacteur de sortie, etc.</td></tr>
<tr><td>3</td><td>Câbles de commande</td><td>12</td><td>Isolation de câble dénudée</td></tr>
<tr><td>4<br>5<br>6<br>7<br>8<br>9</td><td>Au moins 200 mm (7,9 po) entre les câbles de com-mande, moteur et réseau.<br>Alimentation réseau<br>Surface nue (non peinte)<br>Rondelles éventail<br>Câble du frein (blindé)<br>Câble moteur (blindé)</td><td>13<br>14<br>15<br>16<br>17<br>18</td><td>Barre bus de mise à la terre commune. Respecter les réglementations nationales et locales relatives à la mise à la terre d’armoire.<br>Résistance de freinage<br>Boîtier métallique<br>Raccordement au moteur<br>Moteur<br>Presse-étoupe CEM</td></tr>
</table>
</div>

<span id="page-39"></span>

![](_img/p0039-03.png){width=68px}

## 5.3 Schéma de câblage

![](_img/p0039-05.png){width=566px}

**Illustration 18: Schéma de câblage de base**

- 1 La borne 37 (en option) est utilisée pour la fonction Safe Torque Off. Pour obtenir les instructions d’installation, se reporter au manuel d’utilisation de la fonction Safe Torque Off de la série FC de VLT®.

## 5.4 Raccordement du moteur

## A V E R T I S S E M E N T

#### TENSION INDUITE

La tension induite des câbles moteurs de sortie acheminés ensemble peut charger les condensateurs de l’équipement, même lorsque l’équipement est hors tension et verrouillé. Le fait de ne pas acheminer les câbles du moteur de sortie séparément ou de ne pas utiliser de câbles blindés peut entraîner le décès ou des blessures graves.

- Acheminer séparément les câbles du moteur de sortie ou utiliser des câbles blindés.

- Verrouiller tous les variateurs en même temps.

<span id="page-40"></span>

![](_img/p0040-03.png){width=68px}

- Respecter les réglementations locales et nationales pour les tailles de câble. Pour les tailles de câble maximales, consulter la section Données électriques.

- Respecter les exigences de câblage spécifiées par le fabricant du moteur.

- Des caches amovibles pour câbles moteur ou des panneaux d’accès sont prévus sur le socle des unités IP21/IP54 (Type 1/Type 12).

- Ne pas câbler un dispositif de démarrage ou à pôles commutables (p. ex. un moteur Dahlander ou un moteur à bagues à induction) entre le variateur et le moteur.

#### Procédure

**1.** Dénuder une section de l’isolation extérieure du câble.

**2.** Établir une fixation mécanique et un contact électrique entre le blindage du câble et la terre en plaçant le fil dénudé sous l’étrier de serrage.

**3.** Raccorder le fil de terre à la borne de mise à la terre la plus proche conformément aux instructions de mise à la terre fournies dans 5.6 Raccordement à la terre.

**4.** Raccorder le câblage du moteur triphasé aux bornes 96 (U), 97 (V) et 98 (W). Voirl’Illustration 19.

**5.** Serrer les bornes conformément aux spécifications indiquées dans 9.10 Couples de serrage nominaux.

<span id="page-41"></span>

![](_img/p0041-02.png){width=68px}

### Manuel d’utilisation

#### Exemple

![](_img/p0041-05.png){width=8px}

![](_img/p0041-06.png){width=561px}

**Illustration 19: Bornes de moteur CA (E1h illustré).**

## 5.5 Raccordement au réseau CA

- Dimensionner les câbles selon le courant d’entrée du variateur. Pour les tailles de câble maximales, consulter la section Données électriques.

- Respecter les réglementations locales et nationales pour les tailles de câble.

## R E M A R Q U E

#### CONTACTEUR DE SORTIE

Danfoss ne recommande pas d’utiliser un contacteur de sortie pour les variateurs 525-690 V reliés à un réseau IT.

#### Procédure

**1.** Dénuder une section de l’isolation extérieure du câble.

<span id="page-42"></span>

![](_img/p0042-03.png){width=68px}

**2.** Établir une fixation mécanique et un contact électrique entre le blindage du câble et la terre en plaçant le fil dénudé sous l’étrier de serrage.

**3.** Raccorder le fil de terre à la borne de mise à la terre la plus proche conformément aux instructions de mise à la terre fournies dans 5.6 Raccordement à la terre.

**4.** Raccorder le câblage d’alimentation d’entrée CA triphasée aux bornes R, S et T. Voirl’Illustration 20.

**5.** Serrer les bornes conformément aux spécifications indiquées dans 9.10 Couples de serrage nominaux.

**6.** Lorsque l’alimentation provient d’une source de réseau isolé (réseau IT ou triangle isolé de la terre) ou d’un réseau TT/TN-S avec triangle mis à la terre, s’assurer que le paramètre 14-50 Filtre RFI est réglé sur [0] Inactif afin d’éviter tout dommage au bus CC et de réduire les courants à effet de masse.

#### Exemple

![](_img/p0042-10.png){width=119px}

![](_img/p0042-12.png){width=339px}

**Illustration 20: Bornes réseau CA (E1h illustré).**

<span id="page-43"></span>

![](_img/p0043-03.png){width=68px}

## 5.6 Raccordement à la terre

## A V E R T I S S E M E N T

#### RISQUE DE COURANT DE FUITE

Les courants de fuite à la terre dépassent 3,5 mA. Le fait de ne pas mettre le variateur à la terre peut entraîner le décès ou des blessures graves.

- L’équipement doit être correctement mis à la terre par un installateur électrique certifié.

Pour la sécurité électrique :

- Mettre le variateur à la terre conformément aux normes et directives en vigueur.

- Utiliser un fil de terre séparé pour l’alimentation d’entrée, la puissance du moteur et le câblage de commande.

- Ne pas mettre à la terre plusieurs variateurs en guirlande.

- Raccourcir au maximum les liaisons de mise à la terre.

- Respecter les exigences de câblage spécifiées par le fabricant du moteur.

- Section de câble minimum : 10 mm<sup>²</sup> (6 AWG) (ou 2 fils de terre nominaux à la terminaison séparée).

- Serrer les bornes en respectant les informations fournies dans 9.10 Couples de serrage nominaux.

Pour une installation conforme aux critères CEM :

- Établir un contact électrique entre le blindage du câble et le boîtier du variateur à l’aide de presse-étoupes métalliques ou des brides fournies avec l’équipement.

- Utiliser un câble à plusieurs brins pour réduire les rafales transitoires.

- Ne pas utiliser d’extrémités blindées torsadées (queues de cochon).

## R E M A R Q U E

#### ÉGALISATION DE POTENTIEL

Il y a un risque de rafales transitoires lorsque le potentiel de la terre entre le variateur et le système de commande est différent.

- Installer des câbles d’égalisation entre les composants du système. Section de câble recommandée : 16 mm<sup>²</sup> (5 AWG).

<span id="page-44"></span>

![](_img/p0044-03.png){width=68px}

#### Exemple

![](_img/p0044-05.png){width=622px}

**Illustration 21: Bornes de terre (E1h illustré).**

<span id="page-45"></span>

![](_img/p0045-02.png){width=68px}

### Installation électrique

## 5.7 Dimensions des bornes E1h

![](_img/p0045-05.png){width=662px}

*Illustration 22: Dimensions des bornes E1h (vue de face)*

<span id="page-46"></span>

![](_img/p0046-02.png){width=68px}

### Installation électrique

![](_img/p0046-04.png){width=638px}

**Illustration 23: Dimensions des bornes E1h (vues latérales)**

<span id="page-47"></span>

![](_img/p0047-02.png){width=68px}

### Installation électrique

## 5.8 Dimensions des bornes E2h

![](_img/p0047-05.png){width=628px}

**Illustration 24: Dimensions des bornes E2h (vue de face)**

- 1 Bornes réseau

   - 3 Bornes du moteur

- 2 Bornes de freinage ou régén.

- 4 Bornes de mise à la terre, écrou M10

<span id="page-48"></span>

![](_img/p0048-02.png){width=68px}

### Installation électrique

![](_img/p0048-04.png){width=641px}

**Illustration 25: Dimensions des bornes E2h (vues latérales)**

<span id="page-49"></span>

![](_img/p0049-02.png){width=68px}

### Installation électrique

## 5.9 Dimensions des bornes E3h

![](_img/p0049-05.png){width=662px}

*Illustration 26: Dimensions des bornes E3h (vue de face)*

<span id="page-50"></span>

![](_img/p0050-03.png){width=68px}

![](_img/p0050-04.png){width=636px}

**Illustration 27: Dimensions des bornes réseau, moteur et de terre E3h (vues latérales)**

<span id="page-51"></span>

![](_img/p0051-02.png){width=68px}

### Installation électrique

![](_img/p0051-04.png){width=645px}

**Illustration 28: Dimensions des bornes de répartition de la charge/régén. E3h (vues latérales)**

<span id="page-52"></span>

![](_img/p0052-02.png){width=68px}

### Installation électrique

## 5.10 Dimensions des bornes E4h

![](_img/p0052-05.png){width=662px}

*Illustration 29: Dimensions des bornes E4h (vue de face)*

<span id="page-53"></span>

![](_img/p0053-03.png){width=68px}

![](_img/p0053-04.png){width=645px}

**Illustration 30: Dimensions des bornes réseau, moteur et de terre E4h (vues latérales)**

<span id="page-54"></span>

![](_img/p0054-03.png){width=68px}

![](_img/p0054-04.png){width=644px}

![](_img/p0054-05.png){width=376px}

**Illustration 31: Dimensions des bornes de répartition de la charge/régén. E4h (vues latérales)**

## 5.11 Câblage de commande

## 5.11.1 Accès aux câbles de commande

Toutes les bornes vers les câbles de commande sont à l’intérieur du variateur sous le LCP. Pour y accéder, ouvrir la porte ou retirer le panneau avant.

## 5.11.2 Passage des câbles de commande

#### Procédure

**1.** Fixer et acheminer tous les câbles de commande sur le côté gauche du boîtier. Voirl’Illustration 32.

**2.** Isoler les câbles de commande des câbles de puissance élevée du variateur.

**3.** Connecter correctement les blindages pour assurer une immunité électrique optimale.

**4.** Si le variateur est connecté à une thermistance, s’assurer que le câble de commande de la thermistance est blindé et renforcé/doublement isolé. Une alimentation de 24 V CC est recommandée.

<span id="page-55"></span>

![](_img/p0055-03.png){width=68px}

**5.** Connecter les câbles de commande conformément aux options concernées de la carte de commande. Pour plus de détails, voir les instructions sur le bus de terrain concerné. Le câble de bus de terrain doit être attaché et acheminé avec les autres câbles de commande dans l’unité.

#### Exemple

![](_img/p0055-06.png){width=261px}

**Illustration 32: Passage du câble de la carte de commande**

## 5.11.3 Types de bornes de commande

![](_img/p0055-10.png){width=285px}

**Illustration 33: Emplacement des bornes de commande**

<span id="page-56"></span>

![](_img/p0056-02.png){width=68px}

### Manuel d’utilisation

![](_img/p0056-04.png){width=324px}

**Illustration 34: Numéros des bornes situés sur les connecteurs**

|1<br>Bornes de communication série|3<br>Bornes d’entrée/sortie analogique|
|---|---|

- 2 Bornes d’entrée/sortie digitale

**Tableau 10: Bornes de communication série**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par dé-faut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>61</td><td>–</td><td>–</td><td>Filtre RC intégré pour le blindage de câble. UNIQUEMENT pour la connexion du blindage en cas de problèmes de CEM.</td></tr>
<tr><td>68</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td><td rowspan="2">Interface RS485. Un commutateur (BUS TER.) est prévu sur la carte de commande pour la résistance de terminaison du bus. Voir l’Illustration 39.</td></tr>
<tr><td>69</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td></tr>
</table>
</div>

**Tableau 11: Descriptions des bornes d’entrée/sortie digitale**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par dé-faut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>12, 13</td><td>–</td><td>+24 V CC</td><td>Tension d’alimentation 24 V CC des entrées digitales et des transforma-teurs externes. Le courant de sortie maximal est de 200 mA pour toutes les charges de 24 V.</td></tr>
<tr><td>18</td><td>Paramètre 5-10 E.dig-it.born.18</td><td>[8] Démarrage</td><td rowspan="4">Entrées digitales.</td></tr>
<tr><td>19</td><td>Paramètre 5-11 E.dig-it.born.19</td><td>[10] Inversion</td></tr>
<tr><td>32</td><td>Paramètre 5-14 E.dig-it.born.32</td><td>[0] Inactif</td></tr>
<tr><td>33</td><td>Paramètre 5-15 E.dig-it.born.33</td><td>[0] Inactif</td></tr>
<tr><td>27</td><td>Paramètre 5-12 E.dig-it.born.27</td><td>[2] Lâchage</td><td rowspan="2">Pour entrée ou sortie digitale. Le réglage par défaut est Entrée.</td></tr>
<tr><td>29</td><td>Paramètre 5-13 E.dig-it.born.29</td><td>[14] Jogging</td></tr>
<tr><td>20</td><td>–</td><td>–</td><td>Borne commune pour les entrées digitales et potentiel de 0 V pour l’ali-mentation 24 V.</td></tr>
<tr><td>37</td><td>–</td><td>STO</td><td>Lorsque la fonctionnalité STO en option n’est pas utilisée, un cavalier est nécessaire entre la borne 12 (ou 13) et la borne 37. Cela permet au</td></tr>
</table>
</div>

<span id="page-57"></span>

![](_img/p0057-01.png){width=68px}

### Manuel d’utilisation

### Installation électrique

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par dé-faut</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td></td><td>variateur de fonctionner avec les valeurs de programmation de prérég-lage usine.</td></tr>
</table>
</div>

**Tableau 12: Descriptions des bornes d’entrée/sortie analogique**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par dé-faut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>39</td><td>–</td><td>–</td><td>Commun pour la sortie analogique.</td></tr>
<tr><td>42</td><td>Paramètre 6-50 S.born.42</td><td>[0] Inactif</td><td>Sortie analogique programmable. 0-20 mA ou 4-20 mA à un maxi-mum de 500 Ω.</td></tr>
<tr><td>50</td><td>–</td><td>+10 V CC</td><td>Tension d’alimentation analogique de 10 V CC pour un potentio-mètre ou une thermistance. 15 mA maximum.</td></tr>
<tr><td>53</td><td>Groupe de paramètres 6-1* Entrée ANA 1</td><td>Référence</td><td rowspan="2">Entrée analogique. Pour tension (V) ou courant (mA).</td></tr>
<tr><td>54</td><td>Groupe de paramètres 6-2* Entrée ANA 2</td><td>Signal de retour</td></tr>
<tr><td>55</td><td>–</td><td>–</td><td>Commun pour l’entrée analogique.</td></tr>
</table>
</div>

## 5.11.4 Bornes de relais

- Les relais 1 et 2 sont des bornes de relais standard incluses sur tous les variateurs. L’emplacement des sorties dépend de la configuration du variateur. Voir la section Platine de contrôle.

- Si un variateur est configuré avec un équipement intégré en option, d’autres bornes peuvent être incluses. Se reporter au manuel fourni avec l’équipement en option.

![](_img/p0057-10.png){width=175px}

**Illustration 35: Bornes des relais 1 et 2**

**Tableau 13: Descriptions des bornes de relais**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par dé-faut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>01, 02, 03</td><td>Paramètre 5-40 Fonction re-lais [0]</td><td>[0] Inactif</td><td rowspan="2">Sortie relais en forme de C. Pour tension CA ou CC et des charg-es résistives ou inductives.</td></tr>
<tr><td>04, 05, 06</td><td>Paramètre 5-40 Fonction re-lais [1]</td><td>[0] Inactif</td></tr>
</table>
</div>

## 5.11.5 Raccordement du câble de commande aux bornes de commande

Les bornes de commande se trouvent près du LCP. Les connecteurs des bornes de commande peuvent être débranchés du variateur pour faciliter le câblage, comme indiqué surl’Illustration 33.Des fils solides ou flexibles peuvent être branchés aux bornes de commande. Pour la section maximum et minimum des câbles de commande, voir 9.5 Spécifications du câble.

## R E M A R Q U E

#### RAFALE

Raccourcir au maximum les fils de commande et les séparer des câbles de puissance élevée afin de minimiser les interférences.

<span id="page-58"></span>

![](_img/p0058-03.png){width=68px}

#### Procédure

**1.** Dénuder 10 mm (0,4 po) de couche en plastique extérieure de l’extrémité du fil.

**2.** Insérer le fil de commande dans la borne.

   - Dans le cas d’un fil solide, enfoncer le fil dénudé dans le contact.

   - Dans le cas d’un fil flexible, ouvrir le contact en insérant un petit tournevis dans la fente entre les orifices de la borne et pousser le tournevis vers l’intérieur. Ensuite, insérer le fil dénudé dans le contact et retirer le tournevis.

**3.** Tirer légèrement sur le fil pour s’assurer que le contact est bien établi.

Un câble de commande mal serré peut être à l’origine de pannes ou d’une baisse de performance.

#### Exemple

![](_img/p0058-12.png){width=156px}

**Illustration 36: Raccordement d’un câble de commande solide au bornier**

![](_img/p0058-14.png){width=180px}

**Illustration 37: Raccordement d’un câble de commande flexible au bornier**

## 5.11.6 Débranchement du câble de commande des bornes de commande

#### Procédure

**1.** Pour ouvrir le contact, insérer un petit tournevis dans la fente entre les orifices de la borne et pousser le tournevis vers l’intérieur.

**2.** Tirer légèrement sur le fil pour le libérer du contact de borne de commande.

## 5.11.7 Activation du fonctionnement du moteur

Si la ligne d’état en bas du LCP affiche AUTO A DISTANCE ROUE LIBRE, l’unité est prête à fonctionner, mais il lui manque un signal d’entrée sur la borne 27. La borne d’entrée digitale 27 est conçue pour recevoir un ordre de verrouillage externe de 24 V CC qui permet au variateur de fonctionner avec les valeurs de programmation de préréglage usine.

## R E M A R Q U E

#### ÉQUIPEMENT OPTIONNEL INSTALLÉ EN USINE

Ne pas retirer le câblage installé en usine à la borne 27. Si le variateur ne fonctionne pas, se reporter à la documentation concernant l’équipement en option relié à la borne 27.

<span id="page-59"></span>

![](_img/p0059-03.png){width=68px}

#### Procédure

**1.** Si aucun dispositif de verrouillage n’est utilisé, installer un cavalier entre la borne de commande 12 (recommandée) ou 13 et la borne 27.

Ce cavalier fournit un signal 24 V interne sur la borne 27. Le variateur est prêt à fonctionner.

## 5.11.8 Configuration de la communication série RS485

## 5.11.8.1 Caractéristiques de RS485

RS485 est une interface de bus à deux fils compatible avec une topologie de réseau multipoints. Cette interface contient les caractéristiques suivantes :

- Les protocoles de communication Danfoss FC ou Modbus RTU peuvent être utilisés.

- Les fonctions peuvent être programmées à distance à l’aide du logiciel de protocole et de la connexion RS485 ou dans le groupe de paramètres 8-** Comm. et options.

- La sélection d’un protocole de communication spécifique modifie de nombreux réglages de paramètres par défaut pour s’adapter aux spécifications du protocole et rend disponibles des paramètres spécifiques au protocole supplémentaires.

- Il existe des cartes d’option pour le variateur, offrant des protocoles de communication supplémentaires. Consulter la documentation de la carte d’option pour connaître les instructions d’installation et d’utilisation.

- Un commutateur (BUS TER.) est prévu sur la carte de commande pour la résistance de terminaison du bus.

## 5.11.8.2 Configuration de la communication série RS485

#### Procédure

**1.** Raccorder le câblage de la communication série RS485 aux bornes (+) 68 et (-) 69.

   - **a.** Utiliser un câble de communication série blindé (recommandé).

   - **b.** Voir la section Raccordement à la terre pour réaliser correctement la mise à la terre.

**2.** Sélectionner les réglages des paramètres suivants :

   - **a.** Type de protocole au paramètre 8-30 Protocole.

   - **b.** Adresse du variateur au paramètre 8-31 Adresse. **c.** Vitesse de transmission au paramètre 8-32 Vit. Trans. port FC.

#### Exemple

![](_img/p0059-24.png){width=316px}

**Illustration 38: Schéma de câblage de la communication série**

## 5.11.9 Câblage de Safe Torque Off (STO)

La fonction Safe Torque Off (STO) est un composant du système de contrôle de la sécurité. La fonction STO empêche l’unité de générer la tension requise pour faire tourner le moteur. Pour activer la fonction STO, un câblage supplémentaire du variateur est nécessaire. Se reporter au manuel d’utilisation de la fonction Safe Torque Off de la série VLT<sup>®</sup> FC.

## 5.11.10 Câblage d’appareil de chauffage

L’appareil de chauffage est une option destinée à empêcher la formation de condensation dans le boîtier lorsque l’unité est éteinte. Il est mis à la terre et contrôlé par un système de gestion HVAC.

<span id="page-60"></span>

![](_img/p0060-03.png){width=68px}

Spécifications :

- Tension nominale : 100–240

- Taille des fils : 12–24 AWG (4–0,25 mm²)

## 5.11.11 Câblage de contact auxiliaire pour sectionneurs

Le sectionneur est une option installée en usine. Les contacts auxiliaires, qui sont des accessoires de signaux utilisés avec le sectionneur, ne sont pas installés en usine afin d’offrir plus de flexibilité pendant l’installation. Les contacts s’emboîtent sans qu’aucun outil ne soit nécessaire.

Les contacts doivent être installés à des endroits spécifiques du sectionneur selon leurs fonctions. Se reporter à la fiche technique comprise dans le sac d’accessoires fourni avec le variateur.

Spécifications :

- Ui/[V] : 690

- Uimp/[kV] : 4

- Degré de pollution : 3

- Ith/[A] : 16

- Taille de câble : 1...2 x 18...14 AWG (0,75...2,5 mm²)

- Taille maximale des fusibles : 16 A/gG

- NEMA : A600, R300, taille des fils : 18–14 AWG (0,75–2,5 mm²), 1(2)

## 5.11.12 Câblage de la sonde de température de la résistance de freinage

Le bornier de la résistance de freinage se trouve sur la carte de puissance et permet le raccordement d’une sonde de température externe de la résistance de freinage. La sonde peut être configurée comme normalement fermée ou normalement ouverte. Si l’entrée change, un signal fait arrêter le variateur et affiche l’alarme 27, Panne hacheur de freinage sur l’écran du LCP. En même temps, le variateur arrête de freiner et le moteur se met en roue libre.

**1.** Repérer le bornier de la résistance de freinage (bornes 104-106) sur la carte de puissance. Voir la section Schéma de câblage.

**2.** Enlever les vis M3 maintenant le cavalier sur la carte de puissance.

**3.** Ôter le cavalier et connecter la sonde de température de la résistance de freinage de l’une des manières suivantes :

   - Normalement fermée. Connecter aux bornes 104 et 106.

   - Normalement ouverte. Connecter aux bornes 104 et 105.

**4.** Fixer les câbles de la sonde à l’aide des vis M3. Les serrer au couple de 0,5-0,6 Nm (5 po-lb).

## 5.11.13 Sélection du signal d’entrée de tension/courant

Les bornes d’entrées analogiques 53 et 54 permettent de régler le signal d’entrée de tension (0-10 V) ou de courant (0/4-20 mA).

- Borne 53 : signal de référence de vitesse en boucle ouverte (voir le paramètre 16-61 Régl.commut.born.53).

- Borne 54 : signal de retour en boucle fermée (voir le paramètre 16-63 Régl.commut.born.54).

#### Procédure

**1.** Mettre le variateur hors tension.

**2.** Retirer le LCP (panneau de commande local). Voir la section Panneau de commande local (LCP).

**3.** Retirer tout équipement facultatif couvrant les commutateurs.

**4.** Régler les commutateurs A53 et A54 pour sélectionner le type de signal (U = tension, I = courant). Voirl’Illustration 39.

<span id="page-61"></span>

![](_img/p0061-03.png){width=68px}

#### Exemple

![](_img/p0061-05.png){width=285px}

**Illustration 39: Emplacement des commutateurs A53 et A54**

<span id="page-62"></span>

![](_img/p0062-03.png){width=68px}

## 6 Démarrage du variateur

## 6.1 Liste de vérification avant le démarrage

**Tableau 14: Liste de vérification avant le démarrage**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Inspecter</strong></td><td>✓</td><td><strong>Vériﬁer</strong></td></tr>
<tr><td rowspan="2">Moteur</td><td></td><td>Contrôler la continuité du moteur en mesurant les valeurs en ohms aux bornes U-V (96-97), V-W (97-98) et W-U (98-96).</td></tr>
<tr><td></td><td>Contrôler que la tension d’alimentation correspond bien à la tension du variateur et du moteur.</td></tr>
<tr><td>Commutateurs</td><td></td><td>Vériﬁer que les paramètres du commutateur et du sectionneur sont réglés correctement.</td></tr>
<tr><td rowspan="4">Équipement auxiliaire</td><td></td><td>Rechercher les équipements auxiliaires, commutateurs, sectionneurs ou fusibles d’entrée/disjonc-teurs qui se trouvent du côté de la puissance d’entrée du variateur ou du côté sortie du moteur. S’assurer qu’ils sont prêts pour une exploitation à plein régime.</td></tr>
<tr><td></td><td>Vériﬁer la fonction et l’installation des capteurs utilisés pour transmettre un signal de retour au variateur.</td></tr>
<tr><td></td><td>Retirer les condensateurs de correction du facteur de puissance du moteur.</td></tr>
<tr><td></td><td>Ajuster les bouchons de correction du facteur de puissance du côté réseau et s’assurer qu’ils sont protégés par une self.</td></tr>
<tr><td rowspan="2">Passage des câbles</td><td></td><td>Vériﬁer que tous les presse-étoupes sont bien serrés.</td></tr>
<tr><td></td><td>Vériﬁer que les câbles moteur, les câbles de freinage (le cas échéant) et les câbles de commande sont séparés, blindés ou placés dans 3 conduits métalliques distincts pour obtenir une isolation des interférences haute fréquence.</td></tr>
<tr><td rowspan="4">Câbles de commande</td><td></td><td>Rechercher d’éventuels ﬁls cassés ou endommagés et des branchements desserrés.</td></tr>
<tr><td></td><td>Vériﬁer que le câblage de commande est isolé du câblage forte puissance pour l’immunité au bruit.</td></tr>
<tr><td></td><td>Vériﬁer la source de tension des signaux si nécessaire.</td></tr>
<tr><td></td><td>Utiliser un câble blindé ou une paire torsadée et vériﬁer que le blindage est correctement terminé.</td></tr>
<tr><td rowspan="2">Câbles d’entrée/sortie</td><td></td><td>Rechercher d’éventuelles connexions desserrées.</td></tr>
<tr><td></td><td>Vériﬁer que les câbles moteur et réseau passent par des conduits ou des câbles blindés séparés.</td></tr>
<tr><td rowspan="2">Mise à la terre</td><td></td><td>Vériﬁer que les mises à la terre sont correctes, étanches et exemptes d’oxydation.</td></tr>
<tr><td></td><td>La mise à la terre vers un conduit ou le montage du panneau arrière sur une surface métallique n’est pas adaptée.</td></tr>
<tr><td rowspan="2">Fusibles et disjoncteurs</td><td></td><td>Vériﬁer que les fusibles et les disjoncteurs sont adaptés.</td></tr>
<tr><td></td><td>Vériﬁer que tous les fusibles sont correctement insérés et en bon état et que tous les disjoncteurs (le cas échéant) sont en position ouverte.</td></tr>
<tr><td rowspan="2">Refroidissement</td><td></td><td>Rechercher d’éventuels obstacles dans le circuit de débit d’air.</td></tr>
<tr><td></td><td>Veiller à ce que le dégagement en haut et en bas du variateur soit adéquat pour assurer le débit d’air à des ﬁns de refroidissement. Voir la section Critères de refroidissement.</td></tr>
<tr><td>Conditions ambiantes</td><td></td><td>Vériﬁer que les critères des conditions ambiantes sont respectés. Voir la section Conditions am-biantes.</td></tr>
<tr><td>Intérieur du variateur</td><td></td><td>Vériﬁer que l’intérieur de l’unité est exempt de saletés, de particules métalliques, d’humidité et de corrosion.</td></tr>
</table>
</div>

<span id="page-63"></span>

![](_img/p0063-01.png){width=68px}

### Manuel d’utilisation

### Démarrage du variateur

|**Inspecter**|✓<br>**Vérifier**|
|---|---|
||Vérifier qu’aucun des outils utiles à l’installation n’est resté à l’intérieur de l’unité.|
||Pour les boîtiers E3h et E4h, vérifier que l’unité est montée sur une surface métallique non peinte.|
|Vibration|Vérifier que l’unité est montée solidement ou que des supports amortisseurs sont utilisés si néc-<br>essaire.|
||Rechercher tout niveau de vibrations inhabituel.|

## 6.2 Mise sous tension du variateur

## A V E R T I S S E M E N T

#### HAUTE TENSION

Les variateurs de fréquence contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation de réseau CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

- L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

## A V E R T I S S E M E N T

#### DÉMARRAGE IMPRÉVU

Lorsque le variateur est relié au réseau CA, à l’alimentation CC ou à la répartition de la charge, le moteur peut démarrer à tout moment, ce qui peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré en actionnant un commutateur externe, un ordre du bus de terrain, un signal de référence d’entrée à partir du LCP ou du LOP, par commande à distance à l’aide du logiciel de programmation MCT 10 ou suite à la suppression d’une condition de panne.

- Appuyer sur [Off] sur le LCP avant de programmer les paramètres.

- Débrancher le variateur du réseau si la sécurité des personnes l’exige, afin d’éviter un démarrage imprévu du moteur.

- Vérifier que le variateur, le moteur et tout équipement entraîné soient prêts à fonctionner.

## R E M A R Q U E

#### SIGNAL MANQUANT

Si la ligne d’état en bas du LCP affiche AUTO A DISTANCE ROUE LIBRE ou si l’alarme 60, Verrouilla ext. apparaît, cela indique que l’unité est prête à fonctionner, mais qu’il lui manque un signal d’entrée, par exemple sur la borne 27.

- Voir le 5.11.7 Activation du fonctionnement du moteur pour plus de précisions.

#### Procédure

**1.** Avant de mettre le variateur sous tension, vérifier que le variateur et tous les équipements liés sont prêts à fonctionner. Se reporter à la Liste de vérification avant le démarrage.

**2.** Veiller à ce que tous les dispositifs en service soient réglés sur la position OFF.

**3.** S’assurer que l’alimentation d’entrée de l’unité est désactivée et verrouillée. Ne pas compter sur les interrupteurs-sectionneurs du variateur pour l’isolation de l’alimentation d’entrée.

**4.** Vérifier l’absence de tension aux bornes d’entrée L1 (91), L2 (92) et L3 (93), phase-phase et phase-terre.

**5.** Vérifier l’absence de tension aux bornes de sortie 96 (U), 97 (V) et 98 (W), phase-phase et phase-terre. **6.** S’assurer que le câblage des équipements optionnels est adapté aux exigences de l’installation. **7.** Fermer et fixer tous les couvercles et toutes les portes du variateur.

**8.** S’assurer que la tension d’entrée est équilibrée avec une marge de 3 %. Si ce n’est pas le cas, corriger le déséquilibre de la tension d’entrée avant de continuer. Répéter la procédure après avoir corrigé la tension.

**9.** Mettre l’unité sous tension, mais ne pas démarrer le variateur. Pour les unités munies d’un interrupteur-sectionneur, utiliser la position ON pour mettre le variateur sous tension.

<span id="page-64"></span>

![](_img/p0064-03.png){width=68px}

## 6.3 Programmation du variateur

## 6.3.1 Vue d’ensemble des paramètres

Les paramètres incluent différents réglages servant à configurer et à utiliser le variateur et le moteur. Ces réglages des paramètres sont programmés dans le panneau de commande local (LCP) à l’aide de différents menus du LCP. Pour de plus amples informations sur les paramètres, consulter le guide de programmation.

Une valeur par défaut est attribuée à chacun de ces paramètres en usine, mais ils peuvent être configurés en fonction de chaque application. Chaque paramètre a un nom et un numéro qui restent les mêmes quel que soit le mode de programmation.

En mode Menu principal, les paramètres sont répartis en groupes. Le premier chiffre du numéro de paramètre (en partant de la gauche) indique le numéro de groupe de paramètres. Le groupe de paramètres est ensuite divisé en sous-groupes, si nécessaire. Par exemple :

**Tableau 15: Exemple de hiérarchie de groupe de paramètres**

|**Exemple**|**Description**|
|---|---|
|0–** Fonction./Affichage|Groupe de paramètres|
|0–0* Réglages de base|Sous-groupe de paramètres|
|Paramètre 0-01 Langue|Paramètre|
|Paramètre 0-02 Unité vit. mot.|Paramètre|
|Paramètre 0-03 Réglages régionaux|Paramètre|

## 6.3.2 Navigation parmi les différents paramètres

Utiliser les touches suivantes du LCP pour naviguer parmi les paramètres.

- Appuyer sur [▲] [▼] pour défiler vers le haut ou le bas.

- Appuyer sur [◄] [►] pour se déplacer d’un espace vers la droite ou la gauche de la virgule décimale lors de la modification d’une valeur de paramètre décimale.

- Appuyer sur [OK] pour accepter la modification.

- Appuyer sur [Cancel] pour ignorer le changement et quitter le mode de modification.

- Appuyer deux fois sur [Back] pour revenir à l’écran d’état.

- Appuyer sur [Main Menu] une fois pour revenir au menu principal.

## 6.3.3 Saisie des informations du système

Pour saisir les informations de base du système dans le variateur, suivre les étapes ci-après. Les réglages des paramètres recommandés sont prévus à des fins de démarrage et de vérification. Les réglages de l’application peuvent varier.

Bien que ces étapes supposent l’utilisation d’un moteur à induction, un moteur à magnétisation permanente peut être utilisé. Pour plus d’informations sur les types de moteur spécifiques, se reporter au guide de programmation du produit.

## R E M A R Q U E

#### TÉLÉCHARGER LE LOGICIEL

Pour une mise en service via un PC, installer le logiciel de programmation VLT<sup>®</sup> Motion Control Tool MCT 10. Une version de base, convenant à la plupart des applications, est disponible au téléchargement. Une version avancée, qui peut mettre en service plusieurs variateurs à la fois, peut être commandée.

- Voir https://www.danfoss.com/en/service-and-support/downloads/?sort=title_asc&filter=download-type%3Dtools.

#### Procédure

**1.** Appuyer sur [Main Menu] sur le LCP.

**2.** Sélectionner 0–** Fonction./Affichage et appuyer sur [OK].

**3.** Sélectionner 0–0* Réglages de base et appuyer sur [OK].

**4.** Sélectionner le paramètre 0-03 Réglages régionaux et appuyer sur [OK].

<span id="page-65"></span>

![](_img/p0065-02.png){width=68px}

### Manuel d’utilisation

**5.** Sélectionner [0] International ou [1] Amérique Nord en fonction et appuyer sur [OK]. (Cela modifie les réglages par défaut de plusieurs paramètres de base.)

**6.** Appuyer sur [Quick Menus] sur le LCP, puis sélectionner 02 Config. rapide.

**7.** Au besoin, modifier les réglages des paramètres suivants. Les données du moteur se trouvent sur la plaque signalétique du moteur.

   - **a.** Paramètre 0-01 Langue (Anglais) **b.** Paramètre 1-20 Puissance moteur [kW] (4.00 kW (4,00 kW))

   - **c.** Paramètre 1-22 Tension moteur (400 V) **d.** Paramètre 1-23 Fréq. moteur (50 Hz) **e.** Paramètre 1-24 Courant moteur (9.00 A (9,00 A)) **f.** Paramètre 1-25 Vit.nom.moteur (1420 RPM (1 420 tr/min))

   - **g.** Paramètre 5-12 E.digit.born.27 (Lâchage) **h.** Paramètre 3-02 Référence minimale (0.000 RPM (0,000 tr/min))

   - **i.** Paramètre 3-03 Réf. max. (1500.000 RPM (1 500,000 tr/min)) **j.** Paramètre 3-41 Temps d'accél. rampe 1 (3.00 s (3,00 s)) **k.** Paramètre 3-42 Temps décél. rampe 1 (3.00 s (3,00 s)) **l.** Paramètre 3-13 Type référence (Mode hand/auto) **m.** Paramètre 1-29 Adaptation auto. au moteur (AMA) (Inactif)

## 6.3.4 Configuration de l’optimisation automatique de l’énergie

La fonction d’optimisation automatique de l’énergie (AEO) est une procédure qui minimise la tension du moteur, réduit la consommation d’énergie, la chaleur et le bruit.

#### Procédure

**1.** Appuyer sur [Main Menu].

**2.** Sélectionner 1-** Load and Motor (Charge et moteur) et appuyer sur [OK].

**3.** Sélectionner 1-0* General Settings (Réglages généraux) et appuyer sur [OK].

**4.** Sélectionner le paramètre 1-03 Torque Characteristics (Caract.couple) et appuyer sur [OK].

**5.** Sélectionner [2] Auto Energy Optim CT (Optim.AUTO énergie CT) ou [3] Auto Energy Optim VT (Optim.AUTO énergie VT) et appuyer sur [OK].

## 6.3.5 Configuration de l’adaptation automatique au moteur

L’adaptation automatique au moteur (AMA) est une procédure qui optimise la compatibilité entre le variateur et le moteur. Le variateur construit un modèle mathématique du moteur pour la régulation du courant de sortie du moteur. La procédure teste également l’équilibre des phases d’entrée de l’alimentation électrique. Elle compare les caractéristiques du moteur aux données saisies dans les paramètres 1–20 à 1–25.

## R E M A R Q U E

#### CERTAINS MOTEURS NE PEUVENT PAS EFFECTUER UNE VERSION COMPLÈTE DU TEST ET CELA DÉCLENCHE UNE ALARME.

- Si c’est le cas ou si un filtre de sortie est raccordé au moteur, sélectionner [2] AMA activée réduite.

#### Procédure

**1.** Appuyer sur [Main Menu]. **2.** Sélectionner 1-** Charge et moteur et appuyer sur [OK].

**3.** Sélectionner 1–2* Données moteur et appuyer sur [OK].

**4.** Sélectionner le paramètre 1-29 Adaptation auto. au moteur (AMA) et appuyer sur [OK].

**5.** Sélectionner [1] AMA activée compl. et appuyer sur [OK].

**6.** Appuyer sur [Hand On] puis sur [OK].

Le test s’effectue automatiquement, puis un message indique la fin du test.

<span id="page-66"></span>

![](_img/p0066-03.png){width=68px}

## 6.4 Tests avant le démarrage du système

## A V E R T I S S E M E N T

#### DÉMARRAGE DU MOTEUR

Si le moteur, le système et tous les autres équipements reliés ne sont pas prêts à démarrer, les utilisateurs s’exposent à des risques de blessures ou à des dommages matériels. Avant le démarrage,

- S’assurer que l’équipement est prêt à fonctionner dans toutes les conditions.

- S’assurer que le moteur, le système et tous les équipements reliés sont prêts à démarrer.

## 6.4.1 Tests de rotation du moteur

## R E M A R Q U E

#### ROTATION INCORRECTE DU MOTEUR

Si le moteur tourne dans le mauvais sens, cela peut endommager l’équipement.

- Avant de faire fonctionner l’unité, vérifier la rotation du moteur en le faisant tourner brièvement.

#### Procédure

**1.** Appuyer sur [Hand On]. **2.** Déplacer le curseur gauche sur la gauche de la virgule à l’aide de la flèche gauche.

**3.** Saisir une valeur de tr/min qui fait tourner lentement le moteur et appuyer sur [OK].

   - Le moteur fonctionne un court instant à 5 Hz ou à la fréquence minimum réglée au paramètre 4-12 Vitesse moteur limite basse [Hz].

**4.** Si le sens de rotation du moteur est erroné, régler le paramètre 1-06 Sens horaire sur [1] Inverse (Inversé).

## 6.4.2 Test de rotation du codeur

Utiliser cette procédure si le retour du codeur est utilisé. Pour plus d’informations sur l’option codeur, se référer au manuel de l’option.

#### Procédure

**1.** Sélectionner [0] Boucle ouverte vit. dans le paramètre 1-00 Mode Config.

**2.** Sélectionner [1] Codeur 24 V dans le paramètre 7-00 PID vit.source ret..

**3.** Appuyer sur [Hand On].

**4.** Appuyer sur [►] pour définir une référence de vitesse positive (paramètre 1-06 Sens horaire sur [0] Normal).

**5.** Vérifier le signal de retour au paramètre 16-57 Feedback [RPM] (Retour [tr/min]).

   - - Si le signal de retour est positif, le test est réussi.

   - - Si le signal de retour est négatif, le raccordement du codeur est erroné. Utiliser le paramètre 5-71 Sens cod.born.32 33 ou le paramètre 17-60 Sens de rotation positif du codeur pour inverser le sens ou les câbles du codeur. Le paramètre 17-60 Sens de rotation positif du codeur n’est disponible qu’avec l’option VLT<sup>®</sup> Encoder Input MCB 102.

## 6.5 Premier démarrage du variateur

La procédure décrite dans cette partie exige que le câblage d’installation et la programmation de l’application soient terminés. La procédure suivante est recommandée une fois la configuration de l’application terminée.

**A V E R T I S S E M E N T**

#### DÉMARRAGE DU MOTEUR

Le démarrage du variateur peut entraîner le démarrage du moteur. Si le moteur, le système et tous les autres équipements reliés ne sont pas prêts à démarrer, les utilisateurs s'exposent à des risques de blessures ou à des dommages matériels.

- S'assurer que l'équipement est prêt à fonctionner dans toutes les conditions.

- S'assurer que le moteur, le système et tous les équipements reliés sont prêts à démarrer.

<span id="page-67"></span>

![](_img/p0067-03.png){width=68px}

**1.** Appuyer sur [Auto On].

Si des avertissements ou des alarmes se produisent, se reporter à la section Avertissements et alarmes.

**2.** Appliquer un ordre de marche externe. Voici des exemples d’ordre de marche externe : un commutateur, une touche ou un contrôleur logique programmable (PLC).

**3.** Ajuster la référence de vitesse dans la plage de vitesse.

**4.** Vérifier les niveaux sonores et de vibration du moteur afin de garantir que le système fonctionne comme prévu. **5.** Arrêter l’ordre de marche externe.

## 6.6 Réglage des paramètres

## 6.6.1 Vue d’ensemble du réglage des paramètres

Les paramètres sont des réglages opérationnels auxquels il est possible d’accéder via le LCP et qui servent à configurer et à utiliser le variateur et le moteur pour des applications spécifiques.

Certains paramètres présentent des réglages par défaut différents pour l’international ou l’Amérique du Nord. Pour une liste des différentes valeurs par défaut, voir la section Réglages des paramètres par défaut selon International/Amérique Nord.

Les réglages des paramètres sont enregistrés en interne dans le variateur, ce qui offre les avantages suivants :

- Les réglages des paramètres peuvent être chargés dans la mémoire du LCP et conservés comme sauvegarde.

- Il est possible de programmer rapidement plusieurs unités en raccordant le LCP à l’unité et en téléchargeant les réglages de paramètres sauvegardés.

- Les réglages enregistrés dans le LCP ne sont pas modifiés à la restauration des réglages d’usine par défaut.

- Les changements au niveau des réglages par défaut et les variables de paramètre sont enregistrés et peuvent être consultés dans le menu rapide. Voir la section Menu du LCP.

## 6.6.2 Chargement et téléchargement des réglages des paramètres

Le variateur fonctionne à l’aide des paramètres enregistrés sur la carte de commande située dans le variateur. Les fonctions de chargement et téléchargement déplacent les paramètres entre la carte de commande et le LCP.

#### Procédure

**1.** Appuyer sur [Off]. **2.** Aller au paramètre 0-50 Copie LCP et appuyer sur [OK].

**3.** Sélectionner l’une des actions suivantes :

      - Pour charger les données de la carte de commande vers le LCP, sélectionner [1] Lect.PAR.LCP.

   - - Pour télécharger les données du LCP vers la carte de commande, sélectionner [2] Ecrit.PAR. LCP.

**4.** Appuyer sur [OK].

Une barre de progression indique l’avancement du chargement ou du téléchargement.

**5.** Appuyer sur [Hand On] ou [Auto On].

## 6.6.3 Restauration des réglages d’usine par défaut via l’initialisation recommandée

## R E M A R Q U E

#### PERTE DE DONNÉES

La restauration des réglages par défaut entraîne une perte de la programmation, des données moteur, de la localisation et des dossiers de surveillance.

- Pour réaliser une sauvegarde, charger les données vers le LCP avant l’initialisation. Voir 6.6.2 Chargement et téléchargement des réglages des paramètres.

**1.** Appuyer deux fois sur [Main Menu] pour accéder aux paramètres.

**2.** Aller au paramètre 14-22 Mod. exploitation et appuyer sur [OK].

   - Le paramètre 14-22 Mod. exploitation ne réinitialise pas les réglages suivants :

   - heures de fonctionnement ;

<span id="page-68"></span>

![](_img/p0068-03.png){width=68px}

   - options de communication série ;

   - réglages du menu personnel ;

   - mémoire des défauts, journal des alarmes et autres fonctions de surveillance.

**3.** Aller jusqu’à Initialisation et appuyer sur [OK].

**4.** Mettre l’unité hors tension et attendre que l’affichage s’éteigne.

**5.** Mettre l’unité sous tension. Les réglages des paramètres par défaut sont restaurés lors du démarrage. Le démarrage prend un peu plus de temps que d’habitude.

**6.** Après l’apparition de l’alarme 80, Init. variateur, appuyer sur [Reset].

## 6.6.4 Restauration des réglages d’usine par défaut via l’initialisation manuelle

## R E M A R Q U E

#### PERTE DE DONNÉES

La restauration des réglages par défaut entraîne une perte de la programmation, des données moteur, de la localisation et des dossiers de surveillance.

Pour réaliser une sauvegarde, charger les données vers le LCP avant l’initialisation. Voir 6.6.2 Chargement et téléchargement des réglages des paramètres.

#### Procédure

**1.** Mettre l’unité hors tension et attendre que l’affichage s’éteigne.

**2.** Appuyer simultanément sur [Status], [Main Menu] et [OK] lors de la mise sous tension de l’unité (environ 5 s ou jusqu’à ce qu’un clic retentisse et que le ventilateur démarre).

   - L’initialisation manuelle ne réinitialise pas les réglages des paramètres suivants :

   - Paramètre 15-00 Heures mises ss tension

   - Paramètre 15-03 Mise sous tension

   - Paramètre 15-04 Surtemp.

   - • Paramètre 15-05 Surtension

Le démarrage prend un peu plus de temps que d’habitude.

<span id="page-69"></span>

![](_img/p0069-03.png){width=68px}

## 7 Exemples de configuration de câblage

## 7.1 Exemples d’applications

Les exemples de cette partie servent de référence rapide pour les applications courantes.

- Les réglages des paramètres correspondent aux valeurs régionales par défaut sauf indication contraire (sélection au paramètre 0-03 Réglages régionaux).

- Les paramètres associés aux bornes et leurs réglages sont indiqués à côté des dessins.

- Le réglage des commutateurs des bornes analogiques A53 ou A54 est aussi représenté.

## 7.1.1 Configuration de câblage pour l’adaptation automatique au moteur (AMA)

**Tableau 16: Configuration de câblage pour l’AMA avec borne 27 connectée**

||||**Paramètres**||
|---|---|---|---|---|
|Drive||11|**Fonction**|**Réglage**|
|+24 V<br>|12|bb929.|Paramètre 1-29 Adaptation auto. au moteur (AMA)|[1] AMA activée compl.|
|+24 V<br>D IN|13<br>18|e30|Paramètre 5-12 E.digit.born.27|[2]* Lâchage|
|D IN<br>COM|19<br>20||* = valeur par défaut||
|D IN|27||**Remarques/commentaires :**||
|D IN<br>D IN<br>D IN|29<br>32<br>33||Régler legroupe de paramètres 1-2* Données moteuren<br>moteur.|fonction de la plaque signalétique du|
|D IN|37||||
|+10  V|50||||
|A IN|53||||
|A IN|54||||
|COM|55||||
|A OUT|42||||
|COM|39||||

<span id="page-70"></span>

![](_img/p0070-02.png){width=68px}

### Manuel d’utilisation

## 7.1.2 Configuration de câblage pour l’adaptation automatique au moteur sans borne 27

**Tableau 17: AMA sans borne 27 connectée**

![](_img/p0070-06.png){width=663px}

## 7.1.3 Configuration de câblage : Vitesse

**Tableau 18: Référence de vitesse analogique (tension)**

![](_img/p0070-09.png){width=663px}

<span id="page-71"></span>

![](_img/p0071-02.png){width=68px}

### Manuel d’utilisation

**Tableau 19: Référence de vitesse analogique (courant)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="7">Drive e30bb927.11<br>+10 V 50<br>+<br>A IN 53<br>A IN 54<br>COM 55<br>-<br>A OUT 42 4-20mA<br>COM 39<br>U - I<br>A53</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramètre 6-12 Ech.min.I/born.53</td><td>4 mA*</td></tr>
<tr><td>Paramètre 6-13 Ech.max.I/born.53</td><td>20 mA*</td></tr>
<tr><td>Paramètre 6-14 Val.ret./Réf.bas.born.53</td><td>0 Hz</td></tr>
<tr><td>Paramètre 6-15 Val.ret./Réf.haut.born. 53</td><td>50 Hz</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>D IN 37 est une option.</td></tr>
</table>
</div>

**Tableau 20: Référence de vitesse (à l’aide d’un potentiomètre manuel)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="7">Drive e30bb683.11<br>+10 V 50<br>A IN 53 ≈ 5kΩ<br>A IN 54<br>COM 55<br>A OUT 42<br>COM 39<br>U - I<br>A53</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramètre 6-10 Ech.min.U/born.53</td><td>0.07 V* (0,07 V)</td></tr>
<tr><td>Paramètre 6-11 Ech.max.U/born.53</td><td>10 V*</td></tr>
<tr><td>Paramètre 6-14 Val.ret./Réf.bas.born.53</td><td>0 Hz</td></tr>
<tr><td>Paramètre 6-15 Val.ret./Réf.haut.born. 53</td><td>50 Hz</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>D IN 37 est une option.</td></tr>
</table>
</div>

**Tableau 21: Accélération/décélération**

![](_img/p0071-08.png){width=154px}

|**Paramètre**||
|---|---|
|**Fonction**|**Réglage**|
|Paramètre 5-10 E.digit.born.18|[8] Démarrage*|
|Paramètre 5-12 E.digit.born.27|[19] Gel référence|
|Paramètre 5-13 E.digit.born.29|[21] Accélération|
|Paramètre 5-14 E.digit.born.32|[22] Décélération|
|* = valeur par défaut||
|**Remarques/commentaires :**||
|D IN 37 est une option.||

<span id="page-72"></span>

![](_img/p0072-03.png){width=68px}

![](_img/p0072-04.png){width=63px}

![](_img/p0072-05.png){width=351px}

**Illustration 40: Accélération/décélération**

## 7.1.4 Configuration de câblage : Signal de retour

**Tableau 22: Transducteur de retour de courant analogique (2 fils)**

![](_img/p0072-09.png){width=663px}

<span id="page-73"></span>

![](_img/p0073-02.png){width=68px}

### Manuel d’utilisation

**Tableau 23: Transducteur de retour de tension analogique (3 fils)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="7">Drive e30bb676.11<br>+24 V 12<br>+24 V 13<br>D IN 18<br>D IN 19<br>COM 20<br>D IN 27<br>D IN 29<br>D IN 32<br>D IN 33<br>D IN 37<br>+10 V 50<br>+<br>A IN 53<br>A IN 54<br>COM 55<br>-<br>A OUT 42 0-10 V<br>COM 39<br>U - I<br>A54</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramètre 6-20 Ech.min.U/born.54</td><td>0.07 V* (0,07 V*)</td></tr>
<tr><td>Paramètre 6-21 Ech.max.U/born.54</td><td>10 V*</td></tr>
<tr><td>Paramètre 6-24 Val.ret./Réf.bas.born.54</td><td>0*</td></tr>
<tr><td>Paramètre 6-25 Val.ret./Réf.haut.born. 54</td><td>50*</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>D IN 37 est une option.</td></tr>
</table>
</div>

**Tableau 24: Transducteur de retour de tension analogique (4 fils)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="7">Drive e30bb677.11<br>+24 V 12<br>+24 V 13<br>D IN 18<br>D IN 19<br>COM 20<br>D IN 27<br>D IN 29<br>D IN 32<br>D IN 33<br>D IN 37<br>+10 V 50<br>+<br>A IN 53<br>A IN 54<br>COM 55<br>A OUT 42 -<br>COM 39 0-10 V<br>U - I<br>A54</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramètre 6-20 Ech.min.U/born.54</td><td>0.07 V* (0,07 V*)</td></tr>
<tr><td>Paramètre 6-21 Ech.max.U/born.54</td><td>10 V*</td></tr>
<tr><td>Paramètre 6-24 Val.ret./Réf.bas.born.54</td><td>0*</td></tr>
<tr><td>Paramètre 6-25 Val.ret./Réf.haut.born. 54</td><td>50*</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>D IN 37 est une option.</td></tr>
</table>
</div>

<span id="page-74"></span>

![](_img/p0074-03.png){width=68px}

## 7.1.5 Configuration de câblage : marche/arrêt

**Tableau 25: Ordre de marche/arrêt avec verrouillage externe**

|||**Paramètre**||
|---|---|---|---|
||1|**Fonction**|**Réglage**|
|Driv|b680.1<br>e|Paramètre 5-10 E.digit.born.18|[8] Démarrage*|
||e30b|Paramètre 5-12 E.digit.born.27|[7] Verrouillage sécu.|
|+24 V<br>+24 V|12<br>13|* = valeur par défaut||
|D IN<br>D IN<br>COM|18<br>19<br>20|**Remarques/commentaires :**<br>D IN 37 est une option.||
|D IN|27|||
|D IN|29|||
|D IN|32|||
|D IN|33|||
|D IN|37|||
|+10 V|50|||
|A IN|53|||
|A IN|54|||
|COM|55|||
|A OUT|42|||
|COM|39|||

<span id="page-75"></span>

![](_img/p0075-03.png){width=68px}

**Tableau 26: Ordre de marche/arrêt sans verrouillage externe**

||||**Paramètre**||
|---|---|---|---|---|
||||**Fonction**|**Réglage**|
|Drive||681.11|Paramètre 5-10 E.digit.born.18|[8] Démarrage*|
|||e30bb|Paramètre 5-12 E.digit.born.27|[7] Verrouillage sécu.|
|+24 V<br>+24 V|12<br>13||* = valeur par défaut||
|D IN<br>D IN<br>D IN<br>COM|18<br>19<br>20<br>27||**Remarques/commentaires :**<br>Si leparamètre 5-12 E.digit.born.27est rég<br>borne 27.|lé sur[0] Inactif, aucun cavalier n’est requis sur la|
|<br>D IN|29||D IN 37 est une option.||
|D IN|32||||
|D IN|33||||
|D IN|37||||
|+10 V|50||||
|A IN|53||||
|A IN|54||||
|COM|55||||
|A OUT|42||||
|COM|39||||
||01||||
|R1|02<br>03||||
|R2|04<br>05<br>06||||

<span id="page-76"></span>

![](_img/p0076-03.png){width=68px}

**Tableau 27: Autorisation de marche**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètre</strong></th></tr>
<tr><td rowspan="7">Drive e30bb684.11<br>+24 V 12<br>+24 V 13<br>D IN 18<br>D IN 19<br>COM 20<br>D IN 27<br>D IN 29<br>D IN 32<br>D IN 33<br>D IN 37<br>+10 V 50<br>A IN 53<br>A IN 54<br>COM 55<br>A OUT 42<br>COM 39<br>01<br>R1 02<br>03<br>04<br>R2 05<br>06</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramètre 5-10 E.digit.born.18</td><td>[8] Démarrage*</td></tr>
<tr><td>Paramètre 5-11 E.digit.born.19</td><td>[52] Run permissive (Autorisation de marche)</td></tr>
<tr><td>Paramètre 5-12 E.digit.born.27</td><td>[7] Verrouillage sécu.</td></tr>
<tr><td>Paramètre 5-40 Fonction relais</td><td>[167] Start command act. (Ordre dém. actif)</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>D IN 37 est une option.</td></tr>
</table>
</div>

## 7.1.6 Configuration de câblage : Marche/arrêt

**Tableau 28: Ordre de démarrage/arrêt avec option Safe Torque Off**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètre</strong></th></tr>
<tr><td rowspan="6">Drive e30bb802.12 +24 V 12<br>+24 V 13<br>D IN 18<br>D IN 19<br>COM 20<br>D IN 27<br>D IN 29<br>D IN 32<br>D IN 33<br>D IN 37</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramètre 5-10 E.digit.born.18</td><td>[Démarrage]*</td></tr>
<tr><td>Paramètre 5-12 E.digit.born.27</td><td>[0] Inactif</td></tr>
<tr><td>Paramètre 5-19 Arrêt de sécurité borne 37</td><td>[1] Arrêt sécurité alarme</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>Si le paramètre 5-12 E.digit.born.27 est réglé sur [0] Inactif, aucun cavalier n’est requis sur la borne 27.<br>D IN 37 est une option.</td></tr>
</table>
</div>

<span id="page-77"></span>

![](_img/p0077-02.png){width=68px}

### Manuel d’utilisation

![](_img/p0077-04.png){width=659px}

**Illustration 41: Ordre de démarrage/arrêt avec Safe Torque Off**

**Tableau 29: Impulsion de démarrage/d’arrêt**

|||**Paramètre**||
|---|---|---|---|
|||**Fonction**|**Réglage**|
|Drive|b803.10<br>|Paramètre 5-10 E.digit.born.18|[9] Impulsion démarrage|
|+24 V|12<br>e30b|Paramètre 5-12 E.digit.born.27|[6] Arrêt NF|
|<br>+24 V|13|* = valeur par défaut||
|D IN<br>D IN|18<br>19|**Remarques/commentaires :**||
|COM|20|Si leparamètre 5-12 E.digit.born.27est rég<br>|lé sur[0] Inactif, aucun cavalier n’est requis sur la|
|D IN|27|borne 27.||
|D IN|29|D IN 37 est une option.||
|D IN|32|||
|D IN|33|||
|D IN|37|||
|+10 V|50|||
|A IN|53|||
|A IN|54|||
|COM|55|||
|A OUT|42|||
|COM|39|||

![](_img/p0077-08.png){width=214px}

*Illustration 42: Démarrage par impulsion/arrêt*

<span id="page-78"></span>

![](_img/p0078-02.png){width=68px}

### Manuel d’utilisation

**Tableau 30: Démarrage/arrêt avec inversion et 4 vitesses prédéfinies**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="9">Drive +24 V +24 V<br>D IN<br>D IN COM<br>D IN<br>D IN<br>D IN<br>D IN<br>+10 V<br>A IN<br>A IN COM<br>A OUT COM</td><td rowspan="9">e30bb934.11<br>12<br>13<br>18<br>19<br>20<br>27<br>29<br>32<br>33<br>50<br>53<br>54<br>55<br>42<br>39</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramètre 5-10 E.digit.born.18</td><td>[8] Démarrage</td></tr>
<tr><td>Paramètre 5-11 E.digit.born.19</td><td>[10] Inversion*</td></tr>
<tr><td>Paramètre 5-12 E.digit.born.27</td><td>[0] Inactif</td></tr>
<tr><td>Paramètre 5-14 E.digit.born.32</td><td>[16] Réf prédéﬁnie bit 0</td></tr>
<tr><td>Paramètre 5-15 E.digit.born.33</td><td>[17] Réf prédéﬁnie bit 1</td></tr>
<tr><td>Paramètre 3-10 Réf.prédéﬁnie<br>Réf.prédéﬁnie 0<br>Réf.prédéﬁnie 1<br>Réf.prédéﬁnie 2<br>Réf.prédéﬁnie 3</td><td>25% (25 %)<br>50% (50 %)<br>75% (75 %)<br>100% (100 %)</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>D IN 37 est une option.</td></tr>
</table>
</div>

## 7.1.7 Configuration de câblage : Réinitialisation d’alarme externe

**Tableau 31: Réinitialisation d’alarme externe**

||Drive||e30bb928.12|**Paramètre**<br>**Fonction**<br>Paramètre 5-11 E.digit.born.19<br>* = valeur par défaut|**Réglage**<br>[1] Réinitialisation alarme|
|---|---|---|---|---|---|
|+24 V||12||||
|+24 V||13||**Remarques/commentaires :**||
|D IN||18||D IN 37 est une option.||
|D IN||19||||
|COM||20||||
|D IN||27||||
|D IN||29||||
|D IN||32||||
|D IN||33||||
|D IN||37||||
|+10 V||50||||
|A IN||53||||
|A IN||54||||
|COM||55||||
|A OUT||42||||
|COM||39||||

<span id="page-79"></span>

![](_img/p0079-03.png){width=68px}

## 7.1.8 Configuration de câblage : RS485

**Tableau 32: Raccordement du réseau RS485**

||||**Paramètre**||
|---|---|---|---|---|
|||11|**Fonction**|**Réglage**|
|Drive||0bb685.|Paramètre 8-30 Protocole|FC*|
|+24 V|12|e3|Paramètre 8-31 Adresse|1*|
|+24 V<br>|13<br>||Paramètre 8-32 Vit. Trans. port FC|9 600*|
|D IN|18||*||
|D IN|19||= valeur par défaut||
|D IN<br>COM|20<br>27||**Remarques/commentaires :**||
|D IN|29||Sélectionner le protocole, l’adresse et la vite<br>|sse de transmission dans les paramètres men-|
|D IN|32||tionnés ci-dessus.||
|D IN|33||D IN 37 est une option.||
|D IN|37||||
|+10 V|50||||
|A IN|53||||
|A IN|54||||
|COM|55||||
|A OUT|42||||
|COM|39||||
|R1|01<br>02<br>03||||
||04||||
|R2|05<br>06|RS485|||
||61<br>68<br>69|-<br>+|||

## 7.1.9 Configuration de câblage : Thermistance du moteur

## A T T E N T I O N

#### ISOLATION THERMISTANCE

Risque de blessures ou de dommages à l’équipement.

- Pour satisfaire aux exigences d’isolation PELV, utiliser uniquement des thermistances à isolation renforcée ou double.

<span id="page-80"></span>

![](_img/p0080-03.png){width=68px}

**Tableau 33: Thermistance du moteur**

|||**Paramètres**||
|---|---|---|---|
||3|**Fonction**|**Réglage**|
|Driv|b686.1<br>e|Paramètre 1-90 Protect. thermique mot.|[2] Arrêt thermistance|
|2 V|e30b<br>12|Paramètre 1-93 Source Thermistance|[1] Entrée ANA 53|
|+4<br>+24 V|13|* = valeur par défaut||
|D IN<br>D IN<br>COM|18<br>19<br>20|Si seul un avertissement est nécessaire, régler<br>Avertis. Thermist..|leparamètre 1-90 Protect. thermique mot.sur[1]|
|D IN|27|D IN 37 est une option.||
|D IN|29|||
|D IN|32|||
|D IN|33|||
|D IN|37|||
|+10 V|50|||
|A IN|53|||
|A IN|54|||
|COM|55|||
|A OUT|42|||
|COM|39|||
|A53<br>U - I||||

## 7.1.10 Câblage pour régén.

**Tableau 34: Régén.**

||||**Paramètres**||
|---|---|---|---|---|
|||1|**Fonction**|**Réglage**|
|Drive||d667.1|Paramètre 1-90 Protect. thermique mot.|100 %*|
|+24 V|12|e30b|* = valeur par défaut||
|+24 V|13||||
|D IN|18||||
|D IN|19||||
|COM|20||||
|D IN|27||||
|D IN|29||||
|D IN|32||||
|D IN|33||||
|D IN|37||||
|+10 V|50||||
|A IN|53||||
|A IN|54||||
|COM|55||||
|A OUT|42||||
|COM|39||||

<span id="page-81"></span>

![](_img/p0081-02.png){width=68px}

### Manuel d’utilisation

**Paramètres** Pour désactiver la régén., diminuer le paramètre 1-90 Protect. thermique mot. à 0 %. Si l’application utilise la puissance de freinage du moteur et que la régén. n’est pas activée, l’unité s’arrête.

## 7.1.11 Configuration de câblage pour une configuration de relais avec contrôle logique avancé

**Tableau 35: Configuration de câblage pour une configuration de relais avec contrôle logique avancé**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="17">Drive 130BB839.10 +24 V 12<br>+24 V 13<br>D IN 18<br>D IN 19<br>COM 20<br>D IN 27<br>D IN 29<br>D IN 32<br>D IN 33<br>D IN 37<br>+10 V 50<br>A IN 53<br>A IN 54<br>COM 55<br>A OUT 42<br>COM 39<br>01<br>R 1 02<br>03<br>04<br>R 2 05<br>06</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramètre 4-30 Fonction perte signal de retour moteur</td><td>[1] Avertissement</td></tr>
<tr><td>Paramètre 4-31 Erreur vitesse signal de retour moteur</td><td>100 RPM (100 tr/min)</td></tr>
<tr><td>Paramètre 4-32 Fonction tempo. signal de retour moteur</td><td>5 s</td></tr>
<tr><td>Paramètre 7-00 PID vit.source ret.</td><td>[2] MCB 102</td></tr>
<tr><td>Paramètre 17-11 Résolution (PPR)</td><td>1024*</td></tr>
<tr><td>Paramètre 13-00 Mode contr. log avancé</td><td>[1] Actif</td></tr>
<tr><td>Paramètre 13-01 Événement de démarrage</td><td>[19] Avertissement</td></tr>
<tr><td>Paramètre 13-02 Événement d’arrêt</td><td>[44] Touche Reset</td></tr>
<tr><td>Paramètre 13-10 Opérande comparateur</td><td>[21] N° avertiss.</td></tr>
<tr><td>Paramètre 13-11 Opérateur comparateur</td><td>[1] ≈ (égal)*</td></tr>
<tr><td>Paramètre 13-12 Valeur comparateur</td><td>90</td></tr>
<tr><td>Paramètre 13-51 Événement contr. log avancé</td><td>[22] Comparateur 0</td></tr>
<tr><td>Paramètre 13-52 Action contr. logique avancé</td><td>[32] Déf. sort. dig. A bas</td></tr>
<tr><td>Paramètre 5-40 Fonction relais</td><td>[80] Sortie digitale A</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>Si la limite dans le dispositif de surveillance de signal de retour est dépassée, l’avertissement 90, Surv. codeur apparaît. Le SLC surveille l’avertissement 90, Surv. codeur et, s’il devient VRAI, le relais 1 est déclenché. L’équipement externe peut nécessiter un entretien. Si l’erreur de signal de re-tour redescend sous la limite en moins de 5 s, le variateur continue à fonctionner et l’avertisse-ment disparaît. Réinitialiser le relais 1 en appuyant sur [Reset] sur le LCP.</td></tr>
</table>
</div>

## 7.1.12 Configuration de câblage pour une pompe submersible

Le système est constitué d’une pompe submersible commandée par un VLT<sup>®</sup> AQUA Drive de Danfoss et un transmetteur de pression. Le transmetteur donne un signal de retour de 4-20 mA au variateur, ce qui maintient une pression constante en contrôlant la vitesse de la pompe. Pour configurer un variateur pour une application de pompe submersible, quelques aspects importants doivent être pris en compte. Sélectionner le variateur selon le courant du moteur.

- Le moteur à stator chemisé possède une chemise en acier inoxydable entre le rotor et le stator, contenant un entrefer plus grand, avec une résistance magnétique plus élevée que sur un moteur normal. En raison de ce champ plus faible, le moteur est conçu avec un courant nominal plus élevé qu’un moteur normal avec une puissance nominale identique. Le moteur à stator

<span id="page-82"></span>

![](_img/p0082-03.png){width=68px}

chemisé spécial est utilisé en raison des conditions d’humidité de l’installation. Configurer le système en fonction du courant de sortie afin de pouvoir faire tourner le moteur à la puissance nominale.

- La pompe comporte des paliers de butée qui sont endommagés en cas de fonctionnement en dessous de la vitesse minimale, laquelle est normalement de 30 Hz.

- La réactance du moteur est non linéaire sur les moteurs de pompe submersible et l’adaptation automatique au moteur (AMA) n’est pas toujours possible. Généralement, les pompes submersibles fonctionnent avec des câbles de moteur longs qui contribuent à éliminer la réactance non linéaire du moteur et permettre au variateur de réaliser une AMA. Si l’AMA échoue, les données moteur peuvent être saisies dans le groupe de paramètres 1-3*. Données av. moteur(voir la fiche technique du moteur). Si l’AMA réussit, le variateur compense la chute de tension dans les câbles de moteur longs. Si les données de moteur avancées sont réglées manuellement, la longueur du câble du moteur doit être prise en compte pour optimiser la performance du système.

- Il est important que le système en fonctionnement entraîne une usure minimale de la pompe et du moteur. Un filtre sinus Danfoss peut réduire la contrainte d’isolation du moteur et augmenter la durée de vie (vérifier l’isolation réelle du moteur et les spécifications dU/dt du variateur). La plupart des fabricants de pompes submersibles requièrent l’utilisation de filtres de sortie.

- La performance CEM peut être difficile à obtenir car le câble de pompe spécial, capable de supporter les conditions d’humidité du puits, est normalement non blindé. Une solution pourrait être d’utiliser un câble blindé au-dessus du puits et de fixer le blindage au tuyau du puits en acier. Un filtre sinus réduit également les interférences électromagnétiques des câbles de moteur non blindés.

Pour éviter l’endommagement des paliers de butée de la pompe et pour garantir de façon rapide le refroidissement suffisant du moteur, il est important de faire accélérer la pompe de l’arrêt à la vitesse min. le plus vite possible. La plupart des fabricants de pompes submersibles recommandent que la pompe atteigne la vitesse min. (30 Hz) en 2 à 3 secondes maximum. Le VLT<sup>®</sup> AQUA Drive FC 202 est conçu avec une rampe initiale et finale pour ces applications. Les rampes initiale et finale sont deux rampes individuelles : la rampe initiale, si elle est activée, fait accélérer le moteur de l’arrêt à la vitesse min. et passe automatiquement à la rampe normale lorsque la vitesse min. est atteinte. La rampe finale fait l’inverse de la vitesse min. à l’arrêt dans une situation d’arrêt. Envisager également d’activer la gestion avancée de la vitesse minimum.

Pour obtenir une protection supplémentaire de la pompe, utiliser la détection de fonctionnement à sec. Pour plus d’informations, se reporter au guide de programmation.

Le mode de remplissage des tuyaux peut être activé pour éviter les coups de bélier. Le variateur VLT<sup>®</sup> peut remplir des tuyaux verticaux à l’aide du contrôleur du PID pour faire monter lentement la pression avec un taux spécifié par l’utilisateur (unités/seconde). S’il est activé, le variateur entre en mode de remplissage des tuyaux lorsqu’il atteint la vitesse minimum après le démarrage. La pression augmente lentement jusqu’à atteindre une consigne remplie définie par l’utilisateur, après cela le variateur désactive automatiquement le mode de remplissage des tuyaux et continue en fonctionnement normal en boucle fermée.

![](_img/p0082-12.png){width=364px}

**Illustration 43: Câblage de l’application de pompe submersible**

## R E M A R Q U E

Régler le format de l’entrée analogique 2 (borne 54) en mA (commutateur 202).

#### Réglage des paramètres

**Tableau 36: Paramètres pertinents de l’application de pompe submersible**

#### Paramètre

Paramètre 1-20 Puissance moteur [kW]/paramètre 1-21 Puissance moteur [CV]

<span id="page-83"></span>

![](_img/p0083-02.png){width=68px}

### Manuel d’utilisation

|**Paramètre**|
|---|

Paramètre 1-22 Tension moteur Paramètre 1-24 Courant moteur

Paramètre 1-28 Ctrl rotation moteur

Paramètre 1-29 Adaptation auto. au moteur (AMA) = [2] AMA activée réduite

**Tableau 37: Exemple de réglages de la pompe submersible**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>Paramètre 3-02 Référence minimale</td><td>L’unité de référence minimale correspond à l’unité au paramètre 20-12 Unité réf-érence/retour</td></tr>
<tr><td>Paramètre 3-03 Réf. max.</td><td>L’unité de référence maximale correspond à l’unité au paramètre 20-12 Unité référence/retour</td></tr>
<tr><td>Paramètre 3-84 Tps rampe initial</td><td>(2 s)</td></tr>
<tr><td>Paramètre 3-88 Tps de rampe ﬁnal</td><td>(2 s)</td></tr>
<tr><td>Paramètre 3-41 Temps d’accél. rampe 1</td><td>(8 s selon la taille)</td></tr>
<tr><td>Paramètre 3-42 Temps décél. rampe 1</td><td>(8 s selon la taille)</td></tr>
<tr><td>Paramètre 4-11 Vit. mot., limite infér. [tr/min]</td><td>(30 Hz)</td></tr>
<tr><td>Paramètre 4-13 Vit. mot., limite supér. [tr/min]</td><td>(50/60 Hz)</td></tr>
</table>
</div>

Pour définir les réglages du signal de retour du contrôleur du PID, utiliser l’assistant Boucle fermée dans Quick Menu (Menu rapide), Régl. fonction.

**Tableau 38: Exemple de réglages du mode de remplissage des tuyaux**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>Paramètre 29-00 Pipe Fill Enable (Activer rempliss. tuyau)</td><td>Désactivé</td></tr>
<tr><td>Paramètre 29-04 Pipe Fill Rate (Taux remplissage tuyau)</td><td>(unités de retour)</td></tr>
<tr><td>Paramètre 29-05 Filled Setpoint (Consigne de remplissage)</td><td>(unités de retour)</td></tr>
</table>
</div>

Performance

![](_img/p0083-14.png){width=431px}

**Illustration 44: Courbe de performance du mode de remplissage des tuyaux**

<span id="page-84"></span>

![](_img/p0084-03.png){width=68px}

## 7.1.13 Configuration de câblage pour un contrôleur de cascade

Voir un exemple de contrôleur de cascade de base intégré, avec une pompe à vitesse variable (principale) et deux pompes à vitesse fixe, un transmetteur 4-20 mA et un verrouillage de sécurité du système, dans Illustration 45.

![](_img/p0084-06.png){width=641px}

**Illustration 45: Schéma de câblage du contrôleur de cascade**

<span id="page-85"></span>

![](_img/p0085-03.png){width=68px}

## 7.1.14 Configuration de câblage pour une pompe à vitesse fixe/variable

![](_img/p0085-05.png){width=362px}

**Illustration 46: Schéma de câblage de la pompe à vitesse variable/fixe**

## 7.1.15 Configuration de câblage pour une alternance de pompe principale

![](_img/p0085-08.png){width=419px}

**Illustration 47: Schéma de câblage d’alternance de pompe principale**

Chaque pompe doit être connectée à deux contacteurs (K1/K2 et K3/K4) à l'aide d'un verrouillage mécanique. Appliquer des relais thermiques ou d'autres dispositifs de protection du moteur contre la surcharge, conformément à la réglementation locale et/ou aux exigences particulières.

<span id="page-86"></span>

![](_img/p0086-03.png){width=68px}

- Les relais 1 (R1) et 2 (R2) sont les relais intégrés au variateur.

- Quand tous les relais sont hors tension, le 1<sup>er</sup> relais intégré actif enclenche le contacteur correspondant à la pompe contrôlée par le relais. Par exemple, le relais 1 démarre le contacteur K1, qui devient la pompe principale.

- K1 bloque K2 via le verrouillage mécanique, évitant que le secteur ne soit connecté à la sortie du variateur (via K1).

- Le contact normalement fermé auxiliaire sur K1 empêche K3 de démarrer.

- Le relais 2 contrôle le contacteur K4 pour le contrôle on/off de la pompe à vitesse fixe.

- Lors de l’alternance, les deux relais sont hors tension et c’est désormais le relais 2 qui est mis sous tension en tant que 1<sup>er</sup> relais.

Pour obtenir une description détaillée de la mise en service d’une pompe mixte et d’applications maître/esclave, consulter le manuel d’utilisation de VLT<sup>®</sup> Cascade Controller Options MCO 101/102.

<span id="page-87"></span>

![](_img/p0087-03.png){width=68px}

## 8 Maintenance, diagnostic et dépannage

## 8.1 Maintenance et service

Dans des conditions de fonctionnement normal et avec des profils de charge normaux, le variateur ne nécessite aucune maintenance tout au long de sa durée de vie. Pour éviter pannes, dangers et dommages, vérifier à intervalles réguliers que le variateur ne présente aucune connexion desserrée sur les bornes, aucune accumulation excessive de poussière, etc. Remplacer les pièces usées ou endommagées par des pièces agréées par Danfoss . Pour l’entretien et l’assistance, contacter le fournisseur local Danfoss .

## A V E R T I S S E M E N T

#### DÉMARRAGE IMPRÉVU

Lorsque le variateur est relié au réseau CA, à l’alimentation CC ou à la répartition de la charge, le moteur peut démarrer à tout moment, ce qui peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré en actionnant un commutateur externe, un ordre du bus de terrain, un signal de référence d’entrée à partir du LCP ou du LOP, par commande à distance à l’aide du logiciel de programmation MCT 10 ou suite à la suppression d’une condition de panne.

- Appuyer sur [Off] sur le LCP avant de programmer les paramètres.

- Débrancher le variateur du réseau si la sécurité des personnes l’exige, afin d’éviter un démarrage imprévu du moteur.

- Vérifier que le variateur, le moteur et tout équipement entraîné soient prêts à fonctionner.

## 8.2 Entretien du radiateur

## 8.2.1 Panneau d’accès au radiateur

Le variateur peut être commandé avec un panneau d’accès en option à l’arrière de l’unité. Ce panneau d’accès permet d’atteindre le radiateur et de le nettoyer de toute accumulation de poussière.

## 8.2.2 Dépoussiérage du radiateur

## R E M A R Q U E

#### DOMMAGES AU RADIATEUR

L’utilisation de fixations plus longues que celles fournies à l’origine avec le panneau du radiateur risque d’endommager les ailettes de refroidissement du radiateur.

#### Procédure

**1.** Mettre le variateur hors tension et attendre 40 minutes que les condensateurs soient complètement déchargés. Se reporter au 2.3 Précautions de sécurité.

**2.** Placer le variateur afin que l’arrière du variateur soit complètement accessible.

**3.** Retirer les 8 fixations M5 raccordant le panneau d’accès à l’arrière du boîtier à l’aide d’une clé à tête hexagonale de 3 mm.

**4.** Inspecter le bord avant du radiateur pour détecter tout signe de dommage ou tout débris.

**5.** Éliminer les matières ou les débris à l’aide d’un aspirateur.

**6.** Réinstaller le panneau et le fixer à l’arrière du boîtier à l’aide des 8 fixations. Serrer les fixations conformément au 9.10 Cou-ples de serrage nominaux.

<span id="page-88"></span>

![](_img/p0088-03.png){width=68px}

#### Exemple

![](_img/p0088-05.png){width=191px}

**Illustration 48: Panneau d’accès au radiateur retiré de l’arrière du variateur**

## 8.3 Messages d’état

## 8.3.1 Vue d’ensemble des messages d’état

Lorsque le variateur est en mode d’état, les messages d’état apparaissent automatiquement sur la ligne inférieure de l’écran du LCP. Voirl’Illustration 49.

![](_img/p0088-10.png){width=287px}

**Illustration 49: Écran d’état**

<span id="page-89"></span>

![](_img/p0089-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1 Mode d’exploitation. Se reporter au 8.3.2 Messages d’état – Mode d’exploitation.<br>2 Emplacement de la référence. Se reporter au 8.3.3 Messages d’état – Emplacement de la référence.</td><td>3 État d’exploitation. Se reporter au 8.3.4 Messages d’état – État d’exploitation.</td></tr>
</table>
</div>

## 8.3.2 Messages d’état – Mode d’exploitation

**Tableau 39: Mode d’exploitation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Mode d’ex-ploitation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Oﬀ</td><td>Le variateur ne réagit à aucun signal de commande jusqu’à ce que l’on appuie sur [Auto On] ou [Hand On].</td></tr>
<tr><td>Auto</td><td>Le variateur nécessite des ordres externes pour réaliser les fonctions. Les ordres de démarrage/arrêt sont envoyés via les bornes de commande et/ou la communication série.</td></tr>
<tr><td>Hand</td><td>Les touches de navigation sur le LCP peuvent servir à commander le variateur. Les ordres d’arrêt, les réinitialisa-tions, l’inversion, le freinage CC et d’autres signaux appliqués aux bornes de commande peuvent annuler la com-mande locale.</td></tr>
</table>
</div>

## 8.3.3 Messages d’état – Emplacement de la référence

**Tableau 40: Emplacement de la référence**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Emplacement de la référence</strong></th><th><strong>Description</strong></th></tr>
<tr><td>À distance</td><td>La référence de vitesse est fournie par :<br>• des signaux externes ;<br>• la communication série ;<br>• des références prédéﬁnies internes.</td></tr>
<tr><td>Local</td><td>Le variateur utilise les valeurs de référence du LCP.</td></tr>
</table>
</div>

## 8.3.4 Messages d’état – État d’exploitation

**Tableau 41: État d’exploitation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>État d’exploi-tation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Freinage CA</td><td>Le freinage CA a été sélectionné au paramètre 2-10 Fonction Frein et Surtension. Le freinage CA surmagnétise le moteur pour obtenir un ralentissement contrôlé.</td></tr>
<tr><td>Fin AMA OK</td><td>L’adaptation automatique au moteur (AMA) a été menée avec succès.</td></tr>
<tr><td>AMA prêt</td><td>L’AMA est prête à commencer. Pour commencer, appuyer sur [Hand On].</td></tr>
<tr><td>AMA active</td><td>Le processus d’AMA est en cours.</td></tr>
<tr><td>Freinage</td><td>Le hacheur de freinage est en fonctionnement. La résistance de freinage absorbe l’énergie génératrice.</td></tr>
<tr><td>Freinage max.</td><td>Le hacheur de freinage est en fonctionnement. La limite de puissance pour la résistance de freinage déﬁnie au paramètre 2-12 P. kW Frein Res. est atteinte.</td></tr>
<tr><td>Roue libre</td><td>• [2] Lâchage a été sélectionné comme fonction d’une entrée digitale (groupe de paramètres 5-1* Entrées digi-tales). La borne correspondante n’est pas raccordée.<br>• Roue libre activée via la communication série.</td></tr>
</table>
</div>

<span id="page-90"></span>

![](_img/p0090-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>État d’exploi-tation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Décélération ctrlée</td><td>[1] Décélération ctrlée a été sélectionné au paramètre 14-10 Panne secteur.<br>• La tension réseau est inférieure à la valeur réglée au paramètre 14-11 Tension secteur si panne secteur.<br>• Le variateur fait décélérer le moteur de manière contrôlée.</td></tr>
<tr><td>Courant haut</td><td>Le courant de sortie du variateur est au-dessus de la limite déﬁnie au paramètre 4-51 Avertis. courant haut.</td></tr>
<tr><td>Courant bas</td><td>Le courant de sortie du variateur est en dessous de la limite déﬁnie au paramètre 4-52 Avertis. vitesse basse.</td></tr>
<tr><td>Maintien CC</td><td>Maintien-CC est sélectionné au paramètre 1-80 Fonction à l'arrêt et un ordre d’arrêt est actif. Le moteur est main-tenu par un courant CC réglé au paramètre 2-00 I maintien CC.</td></tr>
<tr><td>Arrêt inj.CC</td><td>Le moteur est maintenu par un courant CC (paramètre 2-01 Courant frein CC pendant un temps spéciﬁé (paramè-tre 2-02 Temps frein CC).<br>• Le freinage CC est activé au paramètre 2-03 Vitesse frein CC [tr/min] et un ordre d’arrêt est actif.<br>• DC brake (inverse) (Frein CC (NF)) est sélectionné comme fonction pour une entrée digitale (groupe de para-mètres 5-1* Entrées digitales). La borne correspondante n’est pas active.<br>• Le freinage CC est activé via la communication série.</td></tr>
<tr><td>Signal de re-tour haut</td><td>La somme de tous les signaux de retour actifs est supérieure à la limite de signal de retour déﬁnie au paramètre 4-57 Avertis.retour haut.</td></tr>
<tr><td>Signal de re-tour bas</td><td>La somme de tous les signaux de retour actifs est inférieure à la limite de signal de retour déﬁnie au paramètre 4-56 Avertis.retour bas.</td></tr>
<tr><td>Gel sortie</td><td>La référence distante est active et maintient la vitesse actuelle.<br>• [20] Gel sortie a été sélectionné comme fonction pour une entrée digitale (groupe de paramètres 5-1* Entrées digitales). La borne correspondante est active. La commande de vitesse n’est possible que via les fonctions de borne Accélération et Décélération.<br>• La rampe de maintien est activée via la communication série.</td></tr>
<tr><td>Demande gel sortie</td><td>Un ordre de gel sortie a été donné, mais le moteur reste arrêté jusqu’à la réception d’un signal d’autorisation de marche.</td></tr>
<tr><td>Gel référence</td><td>[19] Gel référence a été sélectionné comme fonction pour une entrée digitale (groupe de paramètres 5-1* Entrées digitales). La borne correspondante est active. Le variateur enregistre la référence eﬀective. Le changement de référence n’est possible que via les fonctions de borne Accélération et Décélération.</td></tr>
<tr><td>Demande de jogging</td><td>Un ordre de jogging a été donné, mais le moteur reste arrêté jusqu’à la réception d’un signal d’autorisation de marche via une entrée digitale.</td></tr>
<tr><td>Jogging</td><td>Le moteur fonctionne selon la programmation du paramètre 3-19 Fréq.Jog. [tr/min].<br>• [14] Jogging a été sélectionné comme fonction pour une entrée digitale (groupe de paramètres 5-1* Entrées digitales). La borne correspondante (p. ex. borne 29) est active.<br>• La fonction Jogging est activée via la communication série.<br>• La fonction Jogging a été sélectionnée en tant que réaction pour une fonction de surveillance (p. ex. Pas de signal). La fonction de surveillance est active.</td></tr>
<tr><td>Test moteur</td><td>Au paramètre 1-80 Fonction à l’arrêt, [2] Test moteur a été sélectionné. Un ordre d’arrêt est actif. Pour s’assurer qu’un moteur est connecté au variateur, un courant de test permanent est appliqué au moteur.</td></tr>
<tr><td>Contrôle de surtension OVC</td><td>Le contrôle de surtension est activé par [2] Activé au paramètre 2-17 Contrôle Surtension. Le moteur raccordé four-nit une énergie génératrice au variateur. Le contrôle de surtension ajuste le rapport V/Hz pour faire tourner le moteur en mode contrôlé et pour empêcher le variateur de s’arrêter.</td></tr>
</table>
</div>

<span id="page-91"></span>

![](_img/p0091-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>État d’exploi-tation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Module de puissance hors tension</td><td>(Uniquement pour les variateurs avec alimentation externe 24 V installée). L’alimentation réseau du variateur est coupée, mais la carte de commande est alimentée par l’alimentation 24 V externe.</td></tr>
<tr><td>Mode pro-tect.</td><td>Le mode de protection est actif. L’unité a détecté un état critique (surcourant ou surtension).<br>• Pour éviter un arrêt, la fréquence de commutation est réduite à 1,5 kHz si le paramètre 14-55 Filtre de sortie est réglé sur [2] Filtre sinus ﬁxe. Sinon, la fréquence de commutation est réduite à 1,0 kHz.<br>• Si cela est possible, le mode de protection se termine après environ 10 s.<br>• Le mode de protection peut être restreint au paramètre 14-26 Temps en U limit..</td></tr>
<tr><td>Arrêt rapide</td><td>Le moteur décélère en utilisant le paramètre 3-81 Temps rampe arrêt rapide.<br>• [4] Quick stop inverse (Arrêt rapide NF) a été sélectionné comme fonction pour une entrée digitale (groupe de paramètres 5-1* Entrée digitales). La borne correspondante n’est pas active.<br>• La fonction d’arrêt rapide a été activée via la communication série.</td></tr>
<tr><td>Marche rampe</td><td>Le moteur accélère/décélère à l’aide de la rampe d’accélération/décélération active. La référence, une valeur lim-ite ou un arrêt n’a pas encore été atteint.</td></tr>
<tr><td>Réf. haute</td><td>La somme de toutes les références actives est supérieure à la limite de référence déﬁnie au paramètre 4-55 Aver-tis. référence haute.</td></tr>
<tr><td>Réf. basse</td><td>La somme de toutes les références actives est inférieure à la limite de référence déﬁnie au paramètre 4-54 Avertis. référence basse.</td></tr>
<tr><td>F.sur réf</td><td>Le variateur fonctionne dans la plage de référence. La valeur du signal de retour correspond à la valeur de con-signe.</td></tr>
<tr><td>Demande de fct</td><td>Un ordre de démarrage a été donné, mais le moteur est arrêté jusqu’à la réception d’un signal d’autorisation de marche via une entrée digitale.</td></tr>
<tr><td>Fonctionne-ment</td><td>Le variateur entraîne le moteur.</td></tr>
<tr><td>Mode veille</td><td>La fonction d’économie d’énergie est activée. Cela signiﬁe que le moteur est actuellement arrêté, mais qu’il redé-marrera automatiquement lorsque nécessaire.</td></tr>
<tr><td>Vit. haute</td><td>La vitesse du moteur est supérieure à la valeur déﬁnie au paramètre 4-53 Avertis. vitesse haute.</td></tr>
<tr><td>Vit. basse</td><td>La vitesse du moteur est inférieure à la valeur déﬁnie au paramètre 4-52 Avertis. vitesse basse.</td></tr>
<tr><td>En attente</td><td>En mode Auto On, le variateur démarre le moteur avec un signal de démarrage via une entrée digitale ou la com-munication série.</td></tr>
<tr><td>Retard dé-mar.</td><td>Au paramètre 1-71 Retard démar., une temporisation pour le démarrage est déﬁnie. Un ordre de démarrage est activé et le moteur démarre une fois que la temporisation du démarrage expire.</td></tr>
<tr><td>Démar. av./ar.</td><td>[12] Marche sens hor. et [13] Marche sens antihor. ont été sélectionnés comme fonctions pour 2 entrées digitales diﬀérentes (groupe de paramètres 5-1* Entrées digitales). Le moteur démarre en avant ou en arrière selon la borne correspondante qui est activée.</td></tr>
<tr><td>Arrêt</td><td>Le variateur a reçu un ordre d’arrêt de l’un des éléments suivants :<br>• LCP ;<br>• entrée digitale ;<br>• la communication série ;</td></tr>
<tr><td>Alarme</td><td>Une alarme s’est produite et le moteur est arrêté. Une fois que la cause de l’alarme est éliminée, réinitialiser le variateur de l’une des manières suivantes :</td></tr>
</table>
</div>

<span id="page-92"></span>

![](_img/p0092-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>État d’exploi-tation</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td>• en appuyant sur [Reset] ;<br>• à distance par les bornes de commande ;<br>• via la communication série.</td></tr>
<tr><td>Alarme verr.</td><td>Une alarme s’est produite et le moteur est arrêté. Une fois que la cause de l’alarme est éliminée, le variateur de fréquence doit être éteint puis rallumé. Réinitialiser le variateur manuellement de l’une des manières suivantes :<br>• en appuyant sur [Reset] ;<br>• à distance par les bornes de commande ;<br>• via la communication série.</td></tr>
</table>
</div>

## 8.4 Avertissements et alarmes

## 8.4.1 Types d’avertissement et d’alarme

#### Alarme

Une alarme signale une erreur qui nécessite une attention particulière immédiatement. Le défaut déclenche toujours un arrêt ou une alarme verrouillée. Réinitialiser le variateur après une alarme à l’aide d’une des méthodes suivantes :

- appuyer sur [Reset]/[Off/Reset] ;

- Ordre de réinitialisation via une entrée digitale ;

- Ordre de réinitialisation via la communication série ;

- Reset automatique.

**Avertissement**

État résultant de situations de panne, p. ex. en cas de surchauffe du variateur ou lorsque celui-ci protège le moteur, le process ou le mécanisme. Le variateur empêche tout redémarrage tant que l’origine de la panne n’a pas été résolue. Pour annuler l’état d’alarme, redémarrer le variateur. Ne pas utiliser l’état d’alarme à des fins de sécurité des personnes.

#### Alarme

En cas de d’arrêt, le variateur cesse de fonctionner afin d’éviter tout endommagement du variateur et des autres équipements. Lors d’un déclenchement, le moteur s’arrête en roue libre. La logique du variateur continue à fonctionner et à surveiller l’état du variateur. Une fois que la cause de la panne est supprimée, le variateur peut être réinitialisé.

#### Alarme verr.

En situations de panne, le variateur entre dans cet état afin de se protéger. Le variateur nécessite une intervention physique, p. ex. en cas de court-circuit sur la sortie. Une alarme verrouillée ne peut être annulée que par coupure de l’alimentation réseau, résolution de l’origine de la panne et reconnexion du variateur. Le redémarrage est impossible tant que l’état d’arrêt n’a pas été annulé par un reset ou, dans certains cas, grâce à un reset programmé automatiquement. Ne pas utiliser l’état d’alarme verrouillée à des fins de sécurité des personnes.

#### Notification du LCP

Lorsqu’un défaut se déclenche, le LCP indique le type de défaut (alarme, avertissement ou alarme verrouillée) et indique le numéro d’alarme ou d’avertissement sur l’écran.

![](_img/p0092-21.png){width=308px}

**Illustration 50: Voyants d’état**

<span id="page-93"></span>

![](_img/p0093-02.png){width=68px}

### Manuel d’utilisation

**Tableau 42: Types de défaut**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de défaut</strong></th><th><strong>Voyant d’avertissement</strong></th><th><strong>Voyant d’alarme</strong></th></tr>
<tr><td>Avertissement</td><td>Allumé</td><td>Éteint</td></tr>
<tr><td>Alarme</td><td>Éteint</td><td>Allumé (clignotant)</td></tr>
<tr><td>Alarme verr.</td><td>Allumé</td><td>Allumé (clignotant)</td></tr>
</table>
</div>

**Illustration 51: Exemple d’alarme**

## 8.4.2 AVERTISSEMENT 1, 10 V bas

#### Cause

La tension de la carte de commande est inférieure à 10 V à partir de la borne 50. Réduire la charge de la borne 50, puisque l’alimentation 10 V est en surcharge. Maximum 15 mA ou minimum 590 Ω.

Un court-circuit dans un potentiomètre connecté ou un câblage incorrect du potentiomètre peut être à l’origine de ce problème. Dépannage

- Retirer le câble de la borne 50. Si l’avertissement s’efface, le problème vient du câblage. Si l’avertissement persiste, remplacer la carte de commande.

## 8.4.3 AVERTISSEMENT/ALARME 2, Déf.zéro signal

#### Cause

Cet avertissement ou cette alarme n’apparaît que s’il/si elle est programmé(e) au paramètre 6-01 Fonction/Tempo60. Le signal sur l’une des entrées analogiques est inférieur à 50 % de la valeur minimale programmée pour cette entrée. Cette condition peut provenir d’un câblage rompu ou d’un dispositif défectueux qui envoie le signal.

Dépannage

- Vérifier les connexions de toutes les bornes réseau analogiques.

   - Bornes de la carte de commande 53 et 54 pour les signaux, borne 55 commune.

   - Bornes 11 et 12 du VLT<sup>®</sup> General Purpose I/O MCB 101 pour les signaux, borne 10 commune.

      - Bornes 1 et 3 et 5 du VLT<sup>®</sup> Analog I/O Option MCB 109 pour les signaux, bornes 2, 4 et 6 communes.

- Vérifier que la programmation du variateur et les réglages du commutateur correspondent au type de signal analogique.

- Effectuer un test de signal des bornes d’entrée.

## 8.4.4 AVERTISSEMENT/ALARME 3, No Motor (Pas de moteur)

#### Cause

Aucun moteur n’est connecté à la sortie du variateur.

## 8.4.5 AVERTISSEMENT/ALARME 4, Perte phase s.

#### Cause

Une phase manque du côté de l’alimentation ou le déséquilibre de la tension réseau est trop élevé. Ce message apparaît aussi en cas de panne du redresseur d’entrée. Les options sont programmées au paramètre 14-12 Fonct.sur désiqui.réseau. Dépannage

- Contrôler la tension et les courants d’alimentation vers le variateur.

<span id="page-94"></span>

![](_img/p0094-03.png){width=68px}

## 8.4.6 AVERTISSEMENT 5, DC Link Voltage High (Tension continue circuit intermédiaire élevée)

#### Cause

La tension du circuit intermédiaire (CC) est plus élevée que la limite d'avertissement haute tension. La limite dépend de la tension nominale du variateur. Unité encore active.

## 8.4.7 AVERTISSEMENT 6, DC Link Voltage Low (Tension continue circuit intermédiaire basse)

#### Cause

La tension du circuit intermédiaire (CC) est inférieure à la limite d'avertissement basse tension. La limite dépend de la tension nominale du variateur. Unité encore active.

## 8.4.8 AVERTISSEMENT/ALARME 8, DC Undervoltage (Sous-tension CC)

#### Cause

Si la tension du circuit intermédiaire tombe en dessous de la limite de sous-tension, le variateur vérifie si une alimentation 24 V CC de secours est connectée. Si aucune alimentation 24 V CC de secours n'est raccordée, le variateur disjoncte après une durée déterminée. La durée est fonction de la taille de l’unité.

Dépannage

- Contrôler que la tension d’alimentation correspond à la tension du variateur.

- Effectuer un test de la tension d’entrée.

- Effectuer un test du circuit de faible charge.

## 8.4.9 AVERTISSEMENT/ALARME 9, Inverter Overload (Surcharge onduleur)

#### Cause

La surcharge du variateur est supérieure à 100 % pendant une durée trop longue ; le variateur est sur le point de s'arrêter. Le compteur de la protection thermique électronique de l'onduleur émet un avertissement à 98 % et s'arrête à 100 % avec une alarme. Le variateur ne peut être remis à zéro tant que le compteur n'est pas inférieur à 90 %.

Dépannage

- Comparer le courant de sortie indiqué sur le LCP avec le courant nominal du variateur.

- Comparer le courant de sortie indiqué sur le LCP avec le courant du moteur mesuré.

- Afficher la charge thermique du variateur sur le LCP et contrôler la valeur. Si la valeur dépasse le courant continu nominal du variateur, le compteur augmente. Si la valeur est inférieure au courant continu nominal du variateur, le compteur diminue.

## 8.4.10 AVERTISSEMENT/ALARME 10, Surch.ETR mot.

#### Cause

La protection thermique électronique (ETR) signale que le moteur est trop chaud. Sélectionner l’une de ces options :

- Le variateur émet un avertissement ou une alarme lorsque le compteur est > 90 % si le paramètre 1-90 Protect. thermique mot. est réglé sur des options d’avertissement.

- Le variateur s’arrête lorsque le compteur atteint 100 % si le paramètre 1-90 Protect. thermique mot. est réglé sur des options d’arrêt.

La panne survient lors d’une surcharge de moteur à plus de 100 % pendant trop longtemps.

Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que le courant du moteur réglé au paramètre 1-24 Courant moteur est correct.

- Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées.

- Si une ventilation externe est utilisée, vérifier qu’elle est bien sélectionnée dans le paramètre 1-91 Ventil. ext. mot..

- L’exécution d’une AMA au paramètre 1-29 Adaptation auto. au moteur (AMA) adapte plus précisément le variateur au moteur et réduit la charge thermique.

## 8.4.11 AVERTISSEMENT/ALARME 11, Surt.therm.mot

La thermistance du moteur indique que la température du moteur est trop élevée.

<span id="page-95"></span>

![](_img/p0095-02.png){width=68px}

### Manuel d’utilisation

Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si la thermistance est bien branchée.

- Vérifier si le moteur est en surcharge mécanique.

- En cas d’utilisation de la borne 53 ou 54, vérifier que la thermistance est correctement connectée entre la borne 53 ou 54 (entrée de tension analogique) et la borne 50 (alimentation +10 V). Vérifier aussi que le commutateur des bornes 53 et 54 est réglé sur tension. Vérifier que le paramètre 1-93 Source Thermistance est sur 53 ou 54.

- En cas d’utilisation des bornes 18, 19, 31, 32 ou 33 (entrées digitales), vérifier que la thermistance est correctement connectée entre la borne d’entrée digitale utilisée (seulement PNP entrée digitale) et la borne 50. Sélectionner la borne à utiliser au paramètre 1-93 Source Thermistance.

## 8.4.12 AVERTISSEMENT/ALARME 12, Limite couple

Cause

Le couple est supérieur à la valeur du paramètre 4-16 Mode moteur limite couple ou du paramètre 4-17 Mode générateur limite couple. Le paramètre 14-25 Délais Al./C.limit ? peut être utilisé pour modifier cela en passant d’une condition d’avertissement uniquement à un avertissement suivi d’une alarme.

Dépannage

- Si la limite de couple moteur est dépassée pendant la rampe d’accélération, rallonger le temps de rampe d’accélération.

- Si la limite du couple générateur est dépassée pendant la rampe de décélération, rallonger le temps de rampe de décélération.

- Si la limite de couple est atteinte pendant le fonctionnement, augmenter la limite de couple. S’assurer que le système peut fonctionner de manière sûre à un couple plus élevé.

- Examiner l’application pour chercher d’éventuels appels de courant excessifs sur le moteur.

## 8.4.13 ALARME 14, Earth (Ground) Fault (Défaut terre (masse))

#### Cause

Présence d’un courant de la phase de sortie à la terre, dans le câble entre le variateur et le moteur ou dans le moteur lui-même. Les transformateurs de courant détectent le défaut de mise à la terre en mesurant le courant qui sort du variateur et le courant qui arrive dans le variateur depuis le moteur. Un défaut de mise à la terre est émis si l’écart entre les deux courants est trop important. Le courant sortant du variateur doit être identique à celui qui y entre.

#### Dépannage

- Mettre le variateur hors tension et réparer le défaut de mise à la terre.

- Rechercher les défauts de mise à la terre dans le moteur en mesurant la résistance à la terre des fils du moteur et du moteur à l’aide d’un mégohmmètre.

- Réinitialiser tout décalage potentiel dans les 3 transformateurs de courant du variateur. Effectuer une initialisation manuelle ou une AMA complète. Cette méthode est plus pertinente après modification de la carte de puissance.

## 8.4.14 ALARME 15, Hardware Mismatch (HW incomp.)

#### Cause

Une option installée n’est pas compatible avec le matériel ou le logiciel actuel de la carte de commande.

Dépannage

Noter la valeur des paramètres suivants et contacter Danfoss :

- Paramètre 15-40 FC Type (Type. FC)

- Paramètre 15-41 Power Section (Partie puiss.)

- Paramètre 15-42 Voltage (Tension)

- Paramètre 15-43 Software Version (Version logiciel)

- Paramètre 15-45 Actual Typecode String (Code composé var)

- Paramètre 15-49 SW ID Control Card (N°logic.carte ctrl.)

- Paramètre 15-50 SW ID Power Card (N°logic.carte puis)

- Paramètre 15-60 Option Mounted (Option montée)

- Paramètre 15-61 Option SW Version (Version logicielle option) (pour chaque emplacement)

<span id="page-96"></span>

![](_img/p0096-03.png){width=68px}

## 8.4.15 ALARME 16, Court-circuit

Cause

Il y a un court-circuit dans le moteur ou le câblage du moteur.

Dépannage

## A V E R T I S S E M E N T

#### HAUTE TENSION

Les variateurs de fréquence contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation de réseau CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

- L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

- Déconnecter la tension avant de commencer.

- Mettre le variateur hors tension et réparer le court-circuit.

## 8.4.16 AVERTISSEMENT/ALARME 17, Control Word Timeout (Dép.tps.mot ctrl)

Cause

Pas de communication avec le variateur. L’avertissement est uniquement actif si le paramètre 8-04 Control Word Timeout Function (Mot de ctrl.Fonct.dépas.tps) n’est PAS réglé sur [0] Off (Désactivé).

Si le paramètre 8-04 Control Word Timeout Function (Mot de ctrl.Fonct.dépas.tps) est réglé sur [5] Stop and trip (Arrêt et alarme), un avertissement apparaît et le variateur suit la rampe de décélération jusqu’à ce qu’il s’arrête, en émettant une alarme. Dépannage

- Vérifier les connexions sur le câble de communication série.

- Augmenter le paramètre 8-03 Control Word Timeout Time (Mot de ctrl.Action dépas.tps).

- Vérifier le fonctionnement de l’équipement de communication.

- Vérifier que l’installation a été effectuée conformément aux exigences CEM.

## 8.4.17 AVERTISSEMENT/ALARME 20, Temp. Input Error (Erreur entrée temp.)

Cause

Le capteur de température n'est pas connecté.

## 8.4.18 AVERTISSEMENT/ALARME 21, Parameter Error (Erreur par.)

#### Cause

Paramètre hors gamme. Le numéro du paramètre est affiché à l'écran.

Dépannage

- Régler le paramètre concerné sur une valeur valide.

## 8.4.19 AVERTISSEMENT/ALARME 22, Hoist Mechanical Brake (Frein levage act)

#### Cause

La valeur de cet avertissement/alarme indique le type d'avertissement/alarme.

0 = réf. du couple non atteinte avant temporisation (paramètre 2-27 Torque Ramp Up Time (Tps rampe acc. couple)).

1 = retour de frein attendu non reçu avant temporisation (paramètre 2-23 Activate Brake Delay (Activation retard frein), paramètre 2-25 Brake Release Time (Tps déclchment frein)).

## 8.4.20 AVERTISSEMENT 23, Ventil. int.

#### Cause

La fonction d’avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L’avertissement du ventilateur peut être désactivé au paramètre 14-53 Surveillance ventilateur (réglé sur [0] Désactivé).

Les variateurs munis de ventilateurs CC comportent un capteur de retour monté dans le ventilateur. Si le ventilateur reçoit un ordre de marche et qu’il n’y a pas de retour du capteur, cette alarme apparaît. Pour les variateurs à ventilateurs CA, la tension en direction du ventilateur est contrôlée.

<span id="page-97"></span>

![](_img/p0097-03.png){width=68px}

Dépannage

- Vérifier que le ventilateur fonctionne correctement.

- Mettre le variateur hors tension puis sous tension et vérifier que le ventilateur fonctionne brièvement au démarrage.

- Vérifier les capteurs sur la carte de commande.

## 8.4.21 AVERTISSEMENT 24, Ventil. ext.

#### Cause

La fonction d’avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L’avertissement du ventilateur peut être désactivé au paramètre 14-53 Surveillance ventilateur (réglé sur [0] Désactivé).

Les variateurs munis de ventilateurs CC comportent un capteur de retour monté dans le ventilateur. Si le ventilateur reçoit un ordre de marche et qu’il n’y a pas de retour du capteur, cet avertissement apparaît. Pour les variateurs à ventilateurs CA, la tension en direction du ventilateur est contrôlée.

Dépannage

- Vérifier que le ventilateur fonctionne correctement.

- Mettre le variateur hors tension puis sous tension et vérifier que le ventilateur fonctionne brièvement au démarrage.

- Vérifier les capteurs sur le radiateur.

## 8.4.22 AVERTISSEMENT 25, Brake Resistor Short Circuit (Court-circuit résistance de freinage)

Cause

La résistance de freinage est contrôlée en cours de fonctionnement. En cas de court-circuit, la fonction de freinage est désactivée et un avertissement est émis. Le variateur continue de fonctionner, mais sans la fonction de freinage.

Dépannage

- Mettre le variateur hors tension et remplacer la résistance de freinage (voir le paramètre 2-15 Brake Check (Contrôle freinage)).

## 8.4.23 AVERTISSEMENT/ALARME 26, Limite puissance résistance freinage

#### Cause

La puissance transmise à la résistance de freinage est calculée comme une valeur moyenne portant sur les 120 dernières secondes de fonctionnement. Le calcul s’appuie sur la tension du bus CC et sur la valeur de la résistance de freinage définie au paramètre 2-16 Courant max. frein CA. L’avertissement est actif lorsque la puissance de freinage dissipée est supérieure à 90 % de la puissance de la résistance de freinage. Si l’option [2] Alarme est sélectionnée au paramètre 2-13 Frein Res Therm, le variateur s’arrête lorsque la puissance de freinage dissipée atteint 100 %.

## 8.4.24 AVERTISSEMENT/ALARME 27, Panne hacheur de freinage

#### Cause

Le transistor de freinage est contrôlé en cours de fonctionnement ; en cas de court-circuit, la fonction de freinage est désactivée et un avertissement est émis. Le variateur est toujours opérationnel mais puisque le transistor de freinage a été court-circuité, une puissance élevée sera transmise à la résistance de freinage même si elle est inactive.

Dépannage

- Mettre le variateur hors tension et ôter la résistance de freinage.

## 8.4.25 AVERTISSEMENT/ALARME 28, Brake Check Failed (Échec contrôle freinage)

#### Cause

La résistance de freinage n'est pas connectée ou ne marche pas.

Dépannage

- Vérifier le paramètre 2-15 Brake Check (Contrôle freinage).

## 8.4.26 ALARME 29, Heat Sink Temp (Température dissipateur de chaleur)

#### Cause

La température maximale du dissipateur de chaleur est dépassée. L’erreur de température n’est pas réinitialisée tant que la température ne tombe pas en dessous d’une température de dissipateur de chaleur définie. Les points de déclenchement et de réinitialisation diffèrent selon la puissance du variateur.

#### Dépannage

Vérifier les conditions suivantes :

<span id="page-98"></span>

![](_img/p0098-03.png){width=68px}

- la température ambiante est trop élevée ;

- les câbles du moteur sont trop longs ;

- le dégagement pour le débit d’air au-dessus et en dessous du variateur est inapproprié ;

- le débit d’air est entravé autour du variateur ;

- le ventilateur du dissipateur de chaleur est endommagé ;

- le dissipateur de chaleur est sale.

## 8.4.27 ALARME 30, Phase U abs.

Cause

La phase U moteur entre le variateur et le moteur est absente.

Dépannage

## A V E R T I S S E M E N T

#### HAUTE TENSION

Les variateurs de fréquence contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation de réseau CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

- L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

- Déconnecter la tension avant de commencer.

- Mettre le variateur hors tension et vérifier la phase U moteur.

## 8.4.28 ALARME 31, Phase V abs.

Cause

La phase V moteur entre le variateur et le moteur est absente.

Dépannage

## A V E R T I S S E M E N T

#### HAUTE TENSION

Les variateurs de fréquence contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation de réseau CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

- L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

- Déconnecter la tension avant de commencer.

- Mettre le variateur hors tension et vérifier la phase V moteur.

## 8.4.29 ALARME 32, Phase W abs.

Cause

La phase W moteur entre le variateur et le moteur est absente.

Dépannage

## A V E R T I S S E M E N T

#### HAUTE TENSION

Les variateurs de fréquence contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation de réseau CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

- L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

- Déconnecter la tension avant de commencer.

- Mettre le variateur hors tension et vérifier la phase W moteur.

<span id="page-99"></span>

![](_img/p0099-03.png){width=68px}

## 8.4.30 ALARME 33, Erreur charge

#### Cause

Trop de mises sous tension se sont produites dans une courte période.

Dépannage

- Laisser l’unité refroidir jusqu’à la température de fonctionnement.

- Vérifier les pannes potentielles de mise à la terre du bus CC.

## 8.4.31 AVERTISSEMENT/ALARME 34, Défaut communication bus

Cause

Le bus de terrain sur la carte d’option communication ne fonctionne pas.

## 8.4.32 AVERTISSEMENT/ALARME 35, Option Fault (Erreur option)

#### Cause

Une alarme d'option est reçue. L'alarme est spécifique à l'option. La cause la plus vraisemblable de l'alarme est un défaut de mise sous tension ou de communication.

## 8.4.33 AVERTISSEMENT/ALARME 36, Panne secteur

#### Cause

Cet avertissement/alarme n’est actif que si la tension d’alimentation du variateur est perdue et si le paramètre 14-10 Panne secteur n’est pas réglé sur [0] Pas de fonction.

Dépannage

- Vérifier les fusibles vers le variateur et l’alimentation réseau vers l’unité.

## 8.4.34 ALARME 37, Phase Imbalance (Déséquilibre tension alim.)

Cause

Déséquilibre actuel entre les unités de puissance.

## 8.4.35 ALARME 38, Internal Fault (Erreur interne)

lorsque

Cause

Lorsqu’une erreur interne se produit, un numéro de code défini dans Tableau 43 s’affiche. Dépannage

- Mettre hors tension puis sous tension.

- Vérifier que l’option est correctement installée.

- Rechercher d’éventuels câbles desserrés ou manquants.

Il peut être nécessaire de contacter le fournisseur Danfoss ou le service technique. Noter le numéro de code pour faciliter le dépannage ultérieur.

**Tableau 43: Codes d’erreur interne**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Texte</strong></th></tr>
<tr><td>0</td><td>Impossible d’initialiser le port série. Contacter le fournisseur Danfoss ou le service technique Danfoss .</td></tr>
<tr><td>256-258</td><td>Les données EEPROM de puissance sont incorrectes ou obsolètes. Remplacer la carte de puissance.</td></tr>
<tr><td>512-519</td><td>Erreur interne. Contacter le fournisseur Danfoss ou le service technique Danfoss .</td></tr>
<tr><td>783</td><td>Valeur du paramètre hors limites min./max.</td></tr>
<tr><td>1024-1284</td><td>Erreur interne. Contacter le fournisseur Danfoss ou le service technique Danfoss .</td></tr>
<tr><td>1299</td><td>Logiciel option A trop ancien.</td></tr>
<tr><td>1300</td><td>Logiciel option B trop ancien.</td></tr>
<tr><td>1302</td><td>Logiciel option C1 trop ancien.</td></tr>
</table>
</div>

<span id="page-100"></span>

![](_img/p0100-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Texte</strong></th></tr>
<tr><td>1315</td><td>Logiciel option A non pris en charge/non autorisé.</td></tr>
<tr><td>1316</td><td>Logiciel option B non pris en charge/non autorisé.</td></tr>
<tr><td>1318</td><td>Logiciel option C1 non pris en charge/non autorisé.</td></tr>
<tr><td>1379-2819</td><td>Erreur interne. Contacter le fournisseur Danfoss ou le service technique Danfoss .</td></tr>
<tr><td>1792</td><td>Réinitialisation matérielle du processeur de signal numérique.</td></tr>
<tr><td>1793</td><td>Paramètres dérivés du moteur non transférés correctement au processeur de signal numérique.</td></tr>
<tr><td>1794</td><td>Données de puissance non transférées correctement au processeur de signal numérique lors de la mise sous ten-sion.</td></tr>
<tr><td>1795</td><td>Le processeur de signal numérique a reçu trop de télégrammes SPI inconnus. Le variateur de fréquence utilise aussi ce code de défaut si le MCO ne s’allume pas correctement. Cette situation peut survenir en raison d’une mauvaise protection CEM ou d’une mise à la terre inadéquate.</td></tr>
<tr><td>1796</td><td>Erreur copie RAM.</td></tr>
<tr><td>2561</td><td>Remplacer la carte de commande.</td></tr>
<tr><td>2820</td><td>Dépassement de pile LCP.</td></tr>
<tr><td>2821</td><td>Dépassement port série.</td></tr>
<tr><td>2822</td><td>Dépassement port USB.</td></tr>
<tr><td>3072-5122</td><td>Valeur de paramètre hors limites.</td></tr>
<tr><td>5123</td><td>Option A : matériel incompatible avec celui de la carte de commande.</td></tr>
<tr><td>5124</td><td>Option B : matériel incompatible avec celui de la carte de commande.</td></tr>
<tr><td>5125</td><td>Option C0 : matériel incompatible avec celui de la carte de commande.</td></tr>
<tr><td>5126</td><td>Option C1 : matériel incompatible avec celui de la carte de commande.</td></tr>
<tr><td>5376-6231</td><td>Erreur interne. Contacter le fournisseur Danfoss ou le service technique Danfoss .</td></tr>
</table>
</div>

## 8.4.36 ALARME 39, Capteur radiat

Cause

Pas de retour du capteur de température du radiateur.

Le signal du capteur thermique IGBT n’est pas disponible sur la carte de puissance. Le problème peut provenir de la carte de puissance, de la carte de commande de gâchette ou du câble plat entre la carte de puissance et la carte de commande de gâchette.

## 8.4.37 AVERTISSEMENT 40, Overload of Digital Output Terminal 27 (Surcharge borne sortie digitale 27)

Dépannage

- Vérifier la charge connectée à la borne 27 ou supprimer le raccordement en court-circuit.

- Vérifier le paramètre 5-00 Digital I/O Mode (Mode E/S digital) et le paramètre 5-01 Terminal 27 Mode (Mode born.27).

## 8.4.38 AVERTISSEMENT 41, Overload of Digital Output Terminal 29 (Surcharge borne sortie digitale 29)

Dépannage

- Vérifier la charge connectée à la borne 29 ou supprimer le raccordement en court-circuit.

- Vérifier le paramètre 5-00 Digital I/O Mode (Mode E/S digital) et le paramètre 5-02 Terminal 29 Mode (Mode born29).

<span id="page-101"></span>

![](_img/p0101-03.png){width=68px}

## 8.4.39 AVERTISSEMENT 42, Ovrld X30/6-7 (Surcharge X30/6-7)

Dépannage

Pour la borne X30/6 :

- Vérifier la charge connectée à la borne, ou supprimer le raccordement en court-circuit.

- Vérifier le paramètre 5-32 Term X30/6 Digi out (MCB 101) (S.digit.born. X30/6 (MCB 101)) (VLT<sup>®</sup> General Purpose I/O MCB 101).

- Pour la borne X30/7 :

- Vérifier la charge connectée à la borne, ou supprimer le raccordement en court-circuit.

- Vérifier le paramètre 5-33 Term X30/7 Digi out (MCB 101) (S.digit.born. X30/7 (MCB 101)) (VLT<sup>®</sup> General Purpose I/O MCB 101).

## 8.4.40 ALARME 43, Ext. Supply (Alim. ext.)

Connecter une alimentation externe 24 V CC ou spécifier qu’aucune alimentation externe n’est utilisée via le paramètre 14-80 Option Supplied by External 24VDC (Option alimentée par 24 V CC ext.), [0] No (Non). Toute modification de ce paramètre nécessite un cycle de mise hors/sous tension.

#### Cause

Le VLT<sup>®</sup> Extended Relay Option MCB 113 est monté sans alimentation 24 V CC.

Dépannage

Choisir l’une des actions suivantes :

- Connecter une alimentation externe 24 V CC.

- Spécifier qu’aucune alimentation externe n’est utilisée via le paramètre paramètre 14-80 Option Supplied by External 24VDC (Option alimentée par 24 V CC ext.), [0] No (Non). Toute modification de ce paramètre nécessite un cycle de mise hors/sous tension.

## 8.4.41 ALARME 45, Earth Fault 2 (Défaut terre 2)

Cause

Défaut de mise à la terre.

Dépannage

- S'assurer que la mise à la terre est correcte et rechercher d'éventuelles connexions desserrées.

- Vérifier que la taille des câbles est adaptée.

- Examiner les câbles du moteur pour chercher d'éventuels courts-circuits ou courants de fuite.

## 8.4.42 ALARME 46, Power Card Supply (Alim. carte puissance)

#### Cause

Alimentation de la carte de puissance hors plage. Autre raison potentielle : ventilateur du dissipateur de chaleur défectueux. Il existe 3 alimentations générées par l'alimentation du mode de commutation (SMPS) de la carte de puissance :

- 24 V

- 5 V

- ± 18 V

Lorsque l’alimentation est fournie par le VLT<sup>®</sup> 24 V DC Supply MCB 107, seules les alimentations 24 V et 5 V sont surveillées. Lorsqu'elles sont alimentées par une tension secteur triphasée, les 3 alimentations sont surveillées.

Dépannage

- Rechercher une éventuelle carte de puissance défectueuse.

- Rechercher une éventuelle carte de commande défectueuse.

- Rechercher une éventuelle carte d’option défectueuse.

- Si une alimentation 24 V CC est utilisée, vérifier qu’elle est correcte.

- Vérifier l'état du ventilateur du dissipateur de chaleur.

## 8.4.43 AVERTISSEMENT 47, 24 V Supply Low (Alim. 24 V bas)

Cause

Alimentation de la carte de puissance hors plage.

Il existe 3 alimentations générées par l'alimentation du mode de commutation (SMPS) de la carte de puissance :

<span id="page-102"></span>

![](_img/p0102-02.png){width=68px}

### Manuel d’utilisation

- 24 V

- 5 V

- ±18 V

Dépannage

- Rechercher une éventuelle carte de puissance défectueuse.

## 8.4.44 AVERTISSEMENT 48, 1.8 V Supply Low (Alim. 1,8 V bas)

Cause

L'alimentation 1,8 V CC utilisée sur la carte de commande se situe en dehors des limites admises. L'alimentation est mesurée sur la carte de commande.

Dépannage

- Rechercher une éventuelle carte de commande défectueuse.

- Si une carte d'option est montée, rechercher une éventuelle surtension.

## 8.4.45 AVERTISSEMENT 49, Speed Limit (Vit. limite)

Cause

L’avertissement s’affiche lorsque la vitesse ne se trouve pas dans la plage spécifiée au paramètre 4-11 Motor Speed Low Limit [RPM] (Vit. mot. limite basse [tr/min]) et au paramètre 4-13 Motor Speed High Limit [RPM] (Vit.mot. limite haute [tr/min]). Si la vitesse est inférieure à la limite spécifiée au paramètre 1-86 Trip Speed Low [RPM] (Arrêt vit. basse [tr/min]) (sauf lors du démarrage ou de l’arrêt), le variateur s’arrête.

## 8.4.46 ALARME 50, Étalonnage AMA

Dépannage

- Contacter le fournisseur Danfoss ou le service technique.

## 8.4.47 ALARME 51, AMA Check Unom and Inom (AMA Unom et Inom)

Cause

Les réglages de la tension, du courant et de la puissance du moteur sont erronés. Dépannage

- Vérifier les réglages des paramètres 1-20 à 1-25.

## 8.4.48 ALARME 52, AMA Low Inom (AMA I nominal bas)

#### Cause

Le courant moteur est trop bas. Dépannage

- Vérifier les réglages du paramètre 1-24 Motor Current (Courant moteur).

## 8.4.49 ALARME 53, AMA Motor Too Big (AMAgrosmoteur)

Cause

Le moteur est trop gros pour réaliser l'AMA.

## 8.4.50 ALARME 54, AMA Motor Too Small (AMA-petit mot)

Cause

Le moteur utilisé est trop petit pour réaliser l'AMA.

## 8.4.51 ALARME 55, Parameter Out of Range (AMA hors gam.)

Cause

L'AMA ne peut pas fonctionner car les valeurs des paramètres du moteur sont hors de la plage admissible.

## 8.4.52 ALARME 56, AMA Interrupted by User (AMA interrompue par l'utilisateur)

Cause

L'AMA est interrompue manuellement.

<span id="page-103"></span>

![](_img/p0103-03.png){width=68px}

## 8.4.53 ALARME 57, AMA Internal Fault (Erreur interne AMA)

Cause

Essayer de relancer l'AMA. Des tentatives successives peuvent surchauffer le moteur.

## 8.4.54 ALARME 58, AMA Internal Fault (Erreur interne AMA)

Dépannage

Contacter le fournisseur Danfoss .

## 8.4.55 AVERTISSEMENT 59, Current Limit (I limite)

Cause

Le courant est supérieur à la valeur programmée au paramètre 4-18 Current Limit (Limite courant).

Dépannage

- Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées.

- Augmenter la limite de courant si nécessaire. S’assurer que le système peut fonctionner de manière sûre à une limite supérieure.

## 8.4.56 AVERTISSEMENT 60, Verrouillage externe

Cause

Un signal d’entrée digitale indique une condition de panne extérieure au variateur. Un verrouillage externe a ordonné au variateur de s’arrêter.

Dépannage

- Supprimer la condition de panne externe.

- Pour reprendre un fonctionnement normal, appliquer 24 V CC à la borne programmée pour le verrouillage externe.

- Réinitialiser le variateur.

## 8.4.57 AVERTISSEMENT/ALARME 61, Err. traînée

Cause

Erreur entre la vitesse calculée et la mesure de vitesse provenant du dispositif de retour.

Dépannage

- Vérifier les réglages pour l’avertissement/l’alarme/la désactivation au paramètre 4-30 Fonction perte signal de retour moteur.

- Définir l’erreur acceptable au paramètre 4-31 Erreur vitesse signal de retour moteur.

- Définir le temps de perte du signal de retour acceptable au paramètre 4-32 Fonction tempo. signal de retour moteur.

## 8.4.58 AVERTISSEMENT 62, Output Frequency at Maximum Limit (Limite max. fréquence de sortie)

#### Cause

La fréquence de sortie atteint la valeur définie au paramètre 4-19 Max Output Frequency (Frq.sort.lim.hte). Dépannage

- Rechercher les causes possibles dans l'application.

- Augmenter la limite de fréquence de sortie. S'assurer que le système peut fonctionner de manière sûre avec une fréquence de sortie supérieure.

L'avertissement s'efface lorsque la sortie descend sous la limite maximale.

## 8.4.59 ALARME 63, Mechanical Brake Low (Frein mécanique bas)

Cause

Le courant moteur effectif n'a pas dépassé le courant d'activation du frein au cours de la temporisation du démarrage.

## 8.4.60 AVERTISSEMENT 64, Voltage Limit (Limite tension)

Cause

La combinaison charge et vitesse exige une tension moteur supérieure à la tension du circuit intermédiaire CC réelle.

## 8.4.61 AVERTISSEMENT/ALARME 65, Ctrl T° carte

#### Cause

La température de déclenchement de la carte de commande a dépassé la limite supérieure.

<span id="page-104"></span>

![](_img/p0104-03.png){width=68px}

Dépannage

- Vérifier que la température ambiante de fonctionnement est dans les limites.

- Rechercher d’éventuels filtres bouchés.

- Vérifier le fonctionnement du ventilateur.

- Vérifier la carte de commande.

## 8.4.62 AVERTISSEMENT 66, Heat Sink Temperature Low (Temp. dissipateur de chaleur basse)

Cause

Le variateur est trop froid pour fonctionner. Cet avertissement repose sur le capteur de température du module IGBT.

Dépannage

- Augmenter la température ambiante de l’unité.

- Fournir une faible quantité de courant au variateur chaque fois que le moteur est arrêté en réglant le paramètre 2-00 DC Hold/ Preheat Current (I maintien/préchauff.CC) sur 5 % et le paramètre 1-80 Function at Stop (Fonction à l'arrêt).

## 8.4.63 ALARME 67, Option Module Configuration has Changed (La configuration du module d’options a changé)

Cause

Une ou plusieurs options ont été ajoutées ou supprimées depuis la dernière mise hors tension.

Dépannage

- Vérifier que le changement de configuration est intentionnel et réinitialiser l'unité.

## 8.4.64 ALARME 68, Arrêt sécurité

Cause

La fonction Safe Torque Off (STO) a été activée.

Dépannage

- Pour reprendre le fonctionnement normal, appliquer 24 V CC à la borne 37, puis envoyer un signal de réinitialisation (via le bus, digitale ou en appuyant sur [Reset]).

## 8.4.65 ALARME 69, T° carte puis.

#### Cause

Le capteur de température de la carte de puissance est trop chaud ou trop froid. Dépannage

- Vérifier que la température ambiante de fonctionnement est dans les limites.

- Rechercher d’éventuels filtres bouchés.

- Vérifier le fonctionnement du ventilateur.

- Examiner la carte de puissance.

## 8.4.66 ALARME 70, Illegal FC Configuration (Configuration FC illégale)

#### Cause

La carte de commande et la carte de puissance sont incompatibles.

Dépannage

- Contacter le fournisseur Danfoss avec le code de type indiqué sur la plaque signalétique de l’unité et les références des cartes pour vérifier la compatibilité.

## 8.4.67 ALARME 71, Arrêt de sécu PTC 1

#### Cause

Étant donné que le moteur est trop chaud, le VLT<sup>®</sup> PTC Thermistor Card MCB 112 a activé Safe Torque Off (STO). Dépannage

- Une fois que la température du moteur atteint un niveau acceptable et que l’entrée digitale provenant de la MCB 112 est désactivée, réaliser l’une des opérations suivantes :

   - envoyer un signal de reset via le bus ou l’E/S digitale ;

   - appuyer sur [Reset].

<span id="page-105"></span>

![](_img/p0105-03.png){width=68px}

## 8.4.68 ALARME 72, Panne danger

#### Cause

Safe Torque Off (STO) avec alarme verrouillée.

#### Dépannage

Une combinaison inattendue d’ordres de STO s’est produite :

- Le VLT<sup>®</sup> PTC Thermistor Card MCB 112 active la borne X44/10, mais la fonction STO n’est pas activée.

- Le MCB 112 est le seul dispositif utilisant la fonction STO (spécifié via le choix [4] Alarme PTC 1 ou [5] Avertis. PTC 1 au paramètre 5-19 Arrêt de sécurité borne 37). La fonction STO est activée, mais la borne X44/10 ne l’est pas.

## 8.4.69 AVERTISSEMENT 73, Arrêtredém. auto

Cause

La fonction STO est activée.

Dépannage

- Avec l’activation du redémarrage automatique, le moteur peut démarrer à la suppression de la panne.

## 8.4.70 ALARME 74, Thermistce PTC

Cause

La thermistance PTC ne fonctionne pas. L’alarme est liée au VLT<sup>®</sup> PTC Thermistor Card MCB 112.

## 8.4.71 ALARME 75, Illegal Profile Sel. (Sél. profil illégal)

#### Cause

Ne pas écrire la valeur du paramètre lorsque le moteur est en marche.

Dépannage

- Arrêter le moteur avant d’écrire le profil MCO au paramètre 8-10 Control Word Profile (Profil mot contrôle).

## 8.4.72 Avertissement 76, Config alim.

#### Cause

Le nombre requis de modules de puissance ne correspond pas au nombre détecté de modules de puissance actifs. Dépannage

- Lors du remplacement d’un module de châssis de taille F, cela se produit si les données spécifiques de puissance dans la carte de puissance du module ne correspondent pas avec le reste du variateur. Confirmer que la pièce détachée et sa carte de puissance correspondent au numéro de code qui convient.

## 8.4.73 AVERTISSEMENT 77, Reduced Power Mode (Mode puissance réduite)

#### Cause

Le variateur fonctionne en puissance réduite (c’est-à-dire à un niveau inférieur au nombre autorisé de sections d’onduleur). L’avertissement est émis et reste actif lors du cycle de mise hors/sous tension du variateur avec moins d’onduleurs.

## 8.4.74 ALARME 78, Tracking Error (Err. traînée)

#### Cause

La différence entre la valeur de consigne et la valeur effective dépasse la valeur du paramètre 4-35 Tracking Error (Err. traînée). Dépannage

- Désactiver la fonction ou sélectionner une alarme ou un avertissement au paramètre 4-34 Tracking Error Function (Fonction err. traînée).

- Examiner la mécanique autour de la charge et du moteur. Vérifier les raccordements du signal de retour du codeur moteur vers le variateur.

- Sélectionner la fonction de retour du moteur au paramètre 4-30 Motor Feedback Loss Function (Fonction perte signal de retour moteur).

- Ajuster l’intervalle d’erreur de traînée au paramètre 4-35 Tracking Error (Erreur de traînée) et au paramètre 4-37 Tracking Error Ramping (Erreur de trainée pendant la rampe).

<span id="page-106"></span>

![](_img/p0106-03.png){width=68px}

## 8.4.75 ALARM 79, Illegal Power Section Configuration (ConfigPSprohib)

Cause

Référence incorrecte ou absence de la carte de mise à l’échelle. Le connecteur MK102 n'a pas pu être installé sur la carte de puissance.

## 8.4.76 ALARME 80, Drive Initialized to Default Value (Variateur initialisé à val. défaut)

#### Cause

Les réglages des paramètres sont initialisés aux réglages par défaut après un reset manuel. Réinitialiser l'unité pour supprimer l'alarme.

## 8.4.77 ALARME 81, CSIV Corrupt (CSIV corrompu)

Cause

Erreurs de syntaxe dans le fichier CSIV.

## 8.4.78 ALARME 82, CSIV Parameter Error (Erreur par. CSIV)

Cause

Échec CSIV pour lancer un paramètre.

## 8.4.79 ALARME 83, Illegal Option Combination (Combinaison d'options illégale)

Cause

Les options installées ne sont pas compatibles.

## 8.4.80 ALARME 84, Pas d’option de sécurité

Cause

L’option de sécurité a été supprimée sans appliquer de réinitialisation générale.

Dépannage

Reconnecter l’option de sécurité.

## 8.4.81 ALARME 85, Dang Fail PB (Danger PB)

Cause

Erreur PROFIBUS/PROFIsafe.

## 8.4.82 ALARME 88, Option Detection (Détection option)

Cause

Un changement au niveau de la disposition des options est détecté. Le paramètre 14-89 Option Detection (Détection option) est réglé sur [0] Frozen configuration (Config. gelée) et la disposition des options a été modifiée.

Dépannage

- Pour appliquer le changement, activer les changements de disposition des options au paramètre 14-89 Option Detection (Détection option).

- Il est aussi possible de restaurer la configuration correcte des options.

## 8.4.83 AVERTISSEMENT 89, Mechanical Brake Sliding (Frein mécanique coulissant)

Cause

Le dispositif de surveillance du frein de levage détecte une vitesse de moteur supérieure à 10 tr/min.

## 8.4.84 ALARME 90, Feedback Monitor (Surveillance codeur)

Dépannage

- Vérifier la connexion de l’option codeur/résolveur et, le cas échéant, remplacer le VLT<sup>®</sup> Encoder Input MCB 102 ou le VLT<sup>®</sup> Resolver Input MCB 103.

## 8.4.85 ALARME 91, Analog Input 54 Wrong Settings (Réglages incorrects entrée analogique 54)

#### Dépannage

- Désactiver le commutateur S202 (entrée tension) en présence d'un capteur KTY connecté à la borne d'entrée analogique 54.

<span id="page-107"></span>

![](_img/p0107-03.png){width=68px}

## 8.4.86 ALARME 99, Rotor verrouillé

#### Cause

Le rotor est verrouillé.

Dépannage

- Vérifier si l’arbre moteur est verrouillé.

- Vérifier si le courant de démarrage déclenche la limite de courant définie au paramètre 4-18 Limite courant.

- Vérifier si cela augmente la valeur du paramètre 30-23 Tps détect° rotor bloqué [s].

## 8.4.87 AVERTISSEMENT/ALARME 104, Défaut ventilateur mélange

#### Cause

Le ventilateur ne fonctionne pas. La surveillance du ventilateur contrôle que le ventilateur tourne à la mise sous tension ou à chaque fois que le ventilateur de mélange est activé. L’erreur liée au ventilateur de mélange peut être configurée comme un avertissement ou une alarme au paramètre 14-53 Surveillance ventilateur.

Dépannage

- Mettre le variateur hors tension, puis sous tension afin de déterminer si l’avertissement/alarme revient.

## 8.4.88 AVERTISSEMENT/ALARME 122, Mot. Rotat. Unexp. (Rot. mot. inattendue)

#### Cause

Le variateur réalise une fonction qui nécessite l'arrêt du moteur, par exemple, maintien CC pour moteurs PM.

## 8.4.89 AVERTISSEMENT 163, ATEX ETR Cur.Lim.Warning (Avert. lim. courant ETR ATEX)

#### Cause

Le variateur a dépassé la courbe caractéristique pendant plus de 50 s. L'avertissement est activé à 83 % et désactivé à 85 % de la surcharge thermique autorisée.

## 8.4.90 ALARME 164, ATEX ETR Cur.Lim.Alarm (Alarm.lim.cour. ETR ATEX)

#### Cause

Un fonctionnement au-dessus de la courbe caractéristique pendant plus de 60 s sur une période de 600 s active l’alarme et le variateur s’arrête.

## 8.4.91 AVERTISSEMENT 165, ATEX ETR Freq.Lim.Warning (Avert.lim.frq. ETR ATEX)

#### Cause

Le variateur a fonctionné plus de 50 s en dessous de la fréquence minimale autorisée (paramètre 1-98 ATEX ETR Interpol. Points Freq. (Frq. pts interp. ETR ATEX)).

## 8.4.92 ALARME 166, ATEX ETR Freq.Lim.Alarm (Alarme lim. fréq. ETR ATEX)

Le variateur a fonctionné plus de 60 s (au cours d'une période de 600 s) en dessous de la fréquence minimale autorisée (paramètre 1-98 ATEX ETR Interpol. Points Freq. (Frq. pts interp. ETR ATEX)).

## 8.4.93 ALARME 244, Heat Sink Temperature (Temp. dissipateur de chaleur)

#### Cause

La température maximum du dissipateur de chaleur a été dépassée. L’erreur de température ne peut pas être réinitialisée tant que la température ne tombe pas en dessous de la température de dissipateur de chaleur définie. Les points de déclenchement et de réinitialisation diffèrent selon la puissance. Cette alarme équivaut à l’alarme 29, Heat Sink Temp (Temp. dissipateur de chaleur).

Dépannage

Vérifier les points suivants :

- la température ambiante est trop élevée ;

- le câble du moteur est trop long ;

- le dégagement pour le débit d’air au-dessus ou en dessous du variateur de fréquence est inapproprié ;

- le débit d’air est entravé autour de l’unité ;

- le ventilateur du dissipateur de chaleur est endommagé ;

- le dissipateur de chaleur est sale.

<span id="page-108"></span>

![](_img/p0108-03.png){width=68px}

## 8.4.94 AVERTISSEMENT 251, New Typecode (Nouv. code type)

#### Cause

La carte de puissance ou d’autres composants ont été remplacés, et le code de type a changé.

## 8.4.95 ALARME 421, Erreur température

#### Cause

Une panne causée par le capteur de température intégré est détectée sur la carte de puissance du ventilateur.

Dépannage

- Vérifier le câblage.

- Vérifier le capteur de température intégré.

- Remplacer la carte de puissance du ventilateur.

## 8.4.96 ALARME 423, FPC Updating (Mise à jour FPC)

#### Cause

L'alarme est générée lorsque la carte de puissance du ventilateur (FPC) signale un PUD non valide. La carte de commande tente de mettre à jour le PUD. Une alarme peut en résulter en fonction de la mise à jour. Voir alarme 424, FPC Update Successful (Mise à jour FPC réussie) et alarme 425 FPC Update Failure (Échec mise à jour FPC).

## 8.4.97 ALARME 424, FPC Update Successful (Mise à jour FPC réussie)

#### Cause

Cette alarme est générée lorsque la carte de commande a réussi la mise à jour du PUD de la carte de puissance du ventilateur. Dépannage

- Appuyer sur [Reset] pour arrêter l'alarme.

## 8.4.98 ALARME 425, FPC Update Failure (Échec mise à jour FPC)

#### Cause

Cette alarme est générée après l'échec de mise à jour du PUD de la carte de puissance du ventilateur par la carte de commande. Dépannage

- Vérifier le câblage de la carte de puissance du ventilateur.

- Remplacer la carte de puissance du ventilateur.

- Contacter le fournisseur.

## 8.4.99 ALARME 426, Config. FPC

Cause

Le nombre de cartes de puissance de ventilateur détectées ne correspond pas au nombre de cartes de puissance de ventilateur configurées. Voir, dans le groupe de paramètres 15-6* Identif.Option, le nombre de cartes de puissance de ventilateur configurées. Dépannage

- Vérifier le câblage de la carte de puissance du ventilateur.

- Remplacer la carte de puissance du ventilateur.

## 8.4.100 ALARME 427, Alimentation FPC

#### Cause

Panne de tension d’alimentation (5 V, 24 V ou 48 V) détectée sur la carte de puissance du ventilateur.

Dépannage

- Vérifier le câblage de la carte de puissance du ventilateur.

- Remplacer la carte de puissance du ventilateur.

## 8.5 Dépannage

**Tableau 44: Dépannage**

|**Symptôme**|**Cause possible**|**Test**|**Solution**|
|---|---|---|---|
|Affichage ob-|Défaut d’alimentation d’en-|Rechercher d’éventuelles connex-|Vérifier la source de l’alimentation|
|scur/inactif|trée|ions desserrées.|d’entrée.|

<span id="page-109"></span>

![](_img/p0109-02.png){width=68px}

### Manuel d’utilisation

|**Symptôme**|**Cause possible**|**Test**|**Solution**|
|---|---|---|---|
||Fusibles ouverts ou man-<br>quants|VoirFusibles de puissance ouverts<br>dans ce tableau pour connaître les<br>causes possibles.|Suivre les recommandations four-<br>nies.|
||LCP non alimenté|Vérifier que le câble du LCP est bien<br>raccordé et intact.|Remplacer le LCP ou le câble de con-<br>nexion défectueux.|
||Court-circuit de la tension de<br>commande (borne 12 ou 50)<br>ou au niveau des bornes de<br>commande|Vérifier l’alimentation de commande<br>24 V des bornes 12/13 à 20-39 ou<br>10 V pour les bornes 50 à 55.|Câbler les bornes correctement.|
||LCP incompatible (LCP du<br>VLT<sup>®</sup>2800 ou<br>5000/6000/8000/ FCD ou<br>FCM)|–|Utiliser uniquement le LCP 101 (P/N<br>130B1124) ou le LCP 102 (P/N<br>130B1107).|
||Mauvais réglage du contraste|–|Pour ajuster le contraste, appuyer sur<br>[Status] + [▲]/[▼].|
||L’affichage (LCP) est défec-<br>tueux|Faire un test en utilisant un LCP dif-<br>férent.|Remplacer le LCP ou le câble de con-<br>nexion défectueux.|
||Panne de l’alimentation de la<br>tension interne ou SMPS dé-<br>fectueuse|–|Contacter le fournisseur.|
|Affichage inter-<br>mittent|Alimentation (SMPS) en sur-<br>charge en raison d’un câ-<br>blage de commande incor-<br>rect ou d’une panne dans le<br>variateur de fréquence|Pour remédier à un problème lié au<br>câblage de commande, débrancher<br>tous les câbles de commande en re-<br>tirant les borniers.|Si l’affichage reste allumé, le prob-<br>lème provient du câblage de com-<br>mande. Inspecter le câblage pour<br>détecter des courts-circuits ou des<br>branchements incorrects. Si l’affich-<br>age continue à clignoter, suivre la<br>procédure indiquée pourAffichage<br>obscur/inactif.|
|Moteur ne fonc-<br>tionnant pas|Interrupteur réseau ouvert ou<br>raccordement du moteur<br>manquant|–|Raccorder le moteur et inspecter l’in-<br>terrupteur réseau.|
||Pas de puissance réseau avec<br>la carte d’option 24 V CC|–|Appliquer une puissance réseau.|
||Arrêt LCP|–|Selon le mode d’exploitation, appuy-<br>er sur [Auto On] ou [Hand On].|
||Signal de démarrage absent<br>(veille)|–|Appliquer un signal de démarrage<br>valide.|
||Signal de roue libre du mo-<br>teur actif (en roue libre)|–|Appliquer 24 V à la borne 27 ou pro-<br>grammer cette borne sur[0] Inactif.|
||Source du signal de référence<br>erronée|•<br>•<br>•<br>•<br>Vérifier le signal de référence :<br>Local<br>Référence distante ou bus ?<br>Référence prédéfinie active ?<br>Connexion des bornes correcte ?|Programmer les réglages corrects.<br>Vérifier leparamètre 3-13 Type référ-<br>ence. Régler la référence prédéfinie<br>active dans legroupe de paramètres<br>3-1* Consignes. Vérifier que le câ-<br>blage est correct. Vérifier la mise à<br>l’échelle des bornes. Vérifier le signal<br>de référence.|

<span id="page-110"></span>

![](_img/p0110-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Symptôme</strong></th><th><strong>Cause possible</strong></th><th><strong>Test</strong></th><th><strong>Solution</strong></th></tr>
<tr><td></td><td></td><td>• Mise à l’échelle des bornes cor-recte ?<br>• Signal de référence disponible ?</td><td></td></tr>
<tr><td rowspan="3">Moteur tournant dans le mauvais sens</td><td>Limite de rotation du moteur</td><td>Vériﬁer que le paramètre 4-10 Direc-tion vit. moteur est programmé cor-rectement.</td><td>Programmer les réglages corrects.</td></tr>
<tr><td>Signal d’inversion actif</td><td>Vériﬁer si un ordre d’inversion est programmé pour la borne au groupe de paramètres 5-1* Entrées digitales.</td><td>Désactiver le signal d’inversion.</td></tr>
<tr><td>Connexion des phases mo-teur incorrecte</td><td>–</td><td>Connexion des phases moteur cor-recte ou régler le paramètre 1-06 Sens horaire sur [1] Inverse (Inversé).</td></tr>
<tr><td rowspan="2">Moteur n’atteig-nant pas la vi-tesse maximum</td><td>Limites de fréquence mal ré-glées</td><td>Vériﬁer les limites de sortie dans le paramètre 4-13 Vit.mot., limite supér. [tr/min], le paramètre 4-14 Vitesse moteur limite haute [Hz] et le para-mètre 4-19 Frq.sort.lim.hte.</td><td>Programmer des limites correctes.</td></tr>
<tr><td>Signal d’entrée de référence incorrectement mis à l’échelle</td><td>Vériﬁer la mise à l’échelle du signal d’entrée de référence dans le groupe de paramètres 6-0* Mode E/S ana. et le groupe de paramètres 3-1* Con-signes.</td><td>Programmer les réglages corrects.</td></tr>
<tr><td>Vitesse du mo-teur instable</td><td>Réglages des paramètres éventuellement incorrects</td><td>Vériﬁer les réglages de tous les para-mètres du moteur, y compris tous les réglages de compensation du moteur. Pour le fonctionnement en boucle fermée, contrôler les réglag-es du PID.</td><td>Vériﬁer les réglages du groupe de par-amètres 1-6* Proc.dépend. charge. Pour le fonctionnement en boucle fermée, contrôler les réglages du groupe de paramètres 20-0* Feedback (Retour).</td></tr>
<tr><td>Le moteur tourne de façon irrégulière</td><td>Surmagnétisation possible</td><td>Rechercher les réglages incorrects du moteur dans tous les paramètres du moteur.</td><td>Vériﬁer les réglages du moteur dans les groupes de paramètres 1-2* Don-nées moteur, 1-3* Données av. moteur et 1-5* Proc.indép.charge.</td></tr>
<tr><td>Le moteur ne freine pas</td><td>Éventuels réglages incorrects au niveau des paramètres de freinage. Il est possible que les rampes de décélération soient trop courtes.</td><td>Vériﬁer les paramètres de freinage. Vériﬁer les réglages du temps de rampe.</td><td>Vériﬁer les groupes de paramètres 2-0* Frein-CC et 3-0* Limites de réf..</td></tr>
<tr><td rowspan="2">Fusibles de puis-sance ouverts</td><td>Court-circuit entre phases</td><td>Court-circuit entre phases du mo-teur ou du panneau. Rechercher de possibles courts-circuits sur les pha-ses du moteur et du panneau.</td><td>Éliminer les courts-circuits détectés.</td></tr>
<tr><td>Surcharge moteur</td><td>Le moteur est en surcharge pour l’application.</td><td>Eﬀectuer un test de démarrage et vériﬁer que le courant du moteur ﬁg-ure dans les spéciﬁcations. Si le cou-rant du moteur dépasse le courant de pleine charge de la plaque sig-nalétique, le moteur ne peut fonc-tionner qu’avec une charge réduite. Examiner les spéciﬁcations pour l’ap-plication.</td></tr>
</table>
</div>

<span id="page-111"></span>

![](_img/p0111-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Symptôme</strong></th><th><strong>Cause possible</strong></th><th><strong>Test</strong></th><th><strong>Solution</strong></th></tr>
<tr><td></td><td>Connexions desserrées</td><td>Procéder à une vériﬁcation avant le démarrage pour rechercher les éventuelles connexions desserrées.</td><td>Serrer les connexions desserrées.</td></tr>
<tr><td rowspan="2">Déséquilibre du courant réseau supérieur à 3 %</td><td>Problème lié à la puissance réseau (voir la description de l’alarme 4, Perte phase s.).</td><td>Décaler les ﬁls d’alimentation d’en-trée d’une position : A vers B, B vers C, C vers A.</td><td>Si le déséquilibre de la colonne suit le ﬁl, il s’agit d’un problème de puis-sance. Contrôler l’alimentation ré-seau.</td></tr>
<tr><td>Problème lié au variateur de fréquence</td><td>Décaler les ﬁls d’alimentation d’en-trée d’une position sur le variateur de fréquence : A vers B, B vers C, C vers A.</td><td>Si le déséquilibre de colonne reste sur la même borne d’entrée, il s’agit d’un problème dans le variateur de fréquence. Contacter le fournisseur.</td></tr>
<tr><td rowspan="2">Déséquilibre du courant du mo-teur supérieur à 3 %</td><td>Problème avec le moteur ou le câblage du moteur</td><td>Décaler les câbles du moteur de sor-tie d’une position : U vers V, V vers W, W vers U.</td><td>Si le déséquilibre de la colonne suit le ﬁl, le problème se trouve dans le moteur ou le câblage du moteur. Vériﬁer le moteur et le câblage du moteur.</td></tr>
<tr><td>Problème lié au variateur de fréquence</td><td>Décaler les câbles du moteur de sor-tie d’une position : U vers V, V vers W, W vers U.</td><td>Si le déséquilibre de la colonne reste sur la même borne de sortie, il existe un problème dans l’unité. Contacter le fournisseur.</td></tr>
<tr><td>Le variateur de fréquence pré-sente des prob-lèmes d’accéléra-tion</td><td>Les données du moteur n’ont pas été correctement saisies</td><td>Si des avertissements ou des alarmes se produisent, se reporter à la section Avertissements et alarmes. Vériﬁer que les données du moteur ont été correctement saisies.</td><td>Augmenter la rampe d’accélération au paramètre 3-41 Temps d'accél. rampe 1. Augmenter la limite de cou-rant au paramètre 4-18 Limite cou-rant. Augmenter la limite de couple au paramètre 4-16 Mode moteur limite couple.</td></tr>
<tr><td>Le variateur de fréquence pré-sente des prob-lèmes de décél-ération</td><td>Les données du moteur n’ont pas été correctement saisies</td><td>Si des avertissements ou des alarmes se produisent, se reporter à la section Avertissements et alarmes. Vériﬁer que les données du moteur ont été correctement saisies.</td><td>Augmenter la rampe de décélération au paramètre 3-42 Temps décél. rampe 1. Activer le contrôle de surtension au paramètre 2-17 Contrôle Surten-sion.</td></tr>
</table>
</div>

<span id="page-112"></span>

![](_img/p0112-03.png){width=68px}

## 9 Spécifications

## 9.1 Données électriques

## 9.1.1 Données électriques, 380-480 V CA

**Tableau 45: Données électriques, alimentation réseau 3 x 380-480 V CA**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>FC 202</strong></th><th colspan="2"><strong>N355</strong></th><th colspan="2"><strong>N400</strong></th><th colspan="2"><strong>N450</strong></th></tr>
<tr><td><strong>Surcharge élevée/normale</strong><br>Surcharge élevée (HO) = couple de 150 ou de 160 % pendant 60 s. Surcharge normale (NO) = couple de<br>110 % pendant 60 s.</td><td><strong>HO</strong></td><td><strong>NO</strong></td><td><strong>HO</strong></td><td><strong>NO</strong></td><td><strong>HO</strong></td><td><strong>NO</strong></td></tr>
<tr><td>Sortie d’arbre typique à 400 V [kW]</td><td>315</td><td>355</td><td>355</td><td>400</td><td>400</td><td>450</td></tr>
<tr><td>Sortie d’arbre typique à 460 V [HP]</td><td>450</td><td>500</td><td>500</td><td>550</td><td>550</td><td>600</td></tr>
<tr><td>Sortie d’arbre typique à 500 V [kW]</td><td>355</td><td>400</td><td>400</td><td>500</td><td>500</td><td>530</td></tr>
<tr><td><strong>Taille de coﬀret</strong></td><td colspan="2">E1h/E3h</td><td colspan="2">E1h/E3h</td><td colspan="2">E1h/E3h</td></tr>
<tr><td colspan="7"><strong>Courant de sortie (triphasé)</strong></td></tr>
<tr><td>Continu (à 400 V) [A]</td><td>600</td><td>658</td><td>658</td><td>745</td><td>695</td><td>800</td></tr>
<tr><td>Intermittent (surcharge 60 s) (à 400 V) [A]</td><td>900</td><td>724</td><td>987</td><td>820</td><td>1 043</td><td>880</td></tr>
<tr><td>Continu (à 460/480 V) [A]</td><td>540</td><td>590</td><td>590</td><td>678</td><td>678</td><td>730</td></tr>
<tr><td>Intermittent (surcharge 60 s) (à 460/480 V) [A]</td><td>810</td><td>649</td><td>885</td><td>746</td><td>1 017</td><td>803</td></tr>
<tr><td>kVA continu (à 400 V) [kVA]</td><td>416</td><td>456</td><td>456</td><td>516</td><td>482</td><td>554</td></tr>
<tr><td>kVA continu (à 460 V) [kVA]</td><td>430</td><td>470</td><td>470</td><td>540</td><td>540</td><td>582</td></tr>
<tr><td>kVA continu (à 480 V) [kVA]</td><td>449</td><td>491</td><td>491</td><td>564</td><td>564</td><td>607</td></tr>
<tr><td colspan="7"><strong>Courant d’entrée maximal</strong></td></tr>
<tr><td>Continu (à 400 V) [A]</td><td>578</td><td>634</td><td>634</td><td>718</td><td>670</td><td>771</td></tr>
<tr><td>Continu (à 460/480 V) [A]</td><td>520</td><td>569</td><td>569</td><td>653</td><td>653</td><td>704</td></tr>
<tr><td colspan="7"><strong>Nombre et taille de câbles maximum par phase (E1h)</strong></td></tr>
<tr><td>- Réseau et moteur sans frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">5 x 240 (5 x 500 mcm)</td><td colspan="2">5 x 240 (5 x 500 mcm)</td><td colspan="2">5 x 240 (5 x 500 mcm)</td></tr>
<tr><td>- Réseau et moteur avec frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">4 x 240 (4 x 500 mcm)</td><td colspan="2">4 x 240 (4 x 500 mcm)</td><td colspan="2">4 x 240 (4 x 500 mcm)</td></tr>
<tr><td>- Freinage ou régén. [mm<sup>2</sup> (AWG)]</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td></tr>
<tr><td colspan="7"><strong>Nombre et taille de câbles maximum par phase (E3h)</strong></td></tr>
<tr><td>- Réseau et moteur [mm<sup>2</sup> (AWG)]</td><td colspan="2">6 x 240 (6 x 500 mcm)</td><td colspan="2">6 x 240 (6 x 500 mcm)</td><td colspan="2">6 x 240 (6 x 500 mcm)</td></tr>
<tr><td>- Frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td></tr>
<tr><td>- Répartition de la charge ou régén. [mm<sup>2</sup> (AWG)]</td><td colspan="2">4 x 185 (4 x 350 mcm)</td><td colspan="2">4 x 185 (4 x 350 mcm)</td><td colspan="2">4 x 185 (4 x 350 mcm)</td></tr>
<tr><td>Fusibles réseau externes max. [A]<strong><sup>(1)</sup></strong></td><td colspan="2">800</td><td colspan="2">800</td><td colspan="2">800</td></tr>
<tr><td>Perte de puissance estimée à 400 V [W]<strong><sup>(2)(3)</sup></strong></td><td>6 178</td><td>6 928</td><td>6 851</td><td>8 036</td><td>7 297</td><td>8 783</td></tr>
<tr><td>Perte de puissance estimée à 460 V [W]<strong><sup>(2)(3)</sup></strong></td><td>5 322</td><td>5 910</td><td>5 846</td><td>6 933</td><td>7 240</td><td>7 969</td></tr>
</table>
</div>

<span id="page-113"></span>

![](_img/p0113-01.png){width=68px}

### Manuel d’utilisation

### Spécifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>FC 202</strong></th><th><strong>N355</strong></th><th><strong>N400</strong></th><th><strong>N450</strong></th></tr>
<tr><td>Rendement<strong><sup>(3)</sup></strong></td><td>0,98</td><td>0,98</td><td>0,98</td></tr>
<tr><td>Fréquence de sortie [Hz]</td><td>0-590</td><td>0-590</td><td>0-590</td></tr>
<tr><td>Arrêt surtempérature radiateur [°C (°F)]</td><td>110 (230)</td><td>110 (230)</td><td>110 (230)</td></tr>
<tr><td>Arrêt surtempérature carte de commande [°C (°F)]</td><td>80 (176)</td><td>80 (176)</td><td>80 (176)</td></tr>
<tr><td>Arrêt surtempérature carte de puissance [°C (°F)]</td><td>85 (185)</td><td>85 (185)</td><td>85 (185)</td></tr>
<tr><td>Arrêt surtempérature carte de puissance du ventilateur [°C (°F)]</td><td>85 (185)</td><td>85 (185)</td><td>85 (185)</td></tr>
<tr><td>Arrêt surtempérature carte d’appel active [°C (°F)]</td><td>85 (185)</td><td>85 (185)</td><td>85 (185)</td></tr>
</table>
</div>

> **1** Pour les calibres des fusibles, voir 9.7 Fusibles.

> **2** La perte de puissance typique, mesurée dans des conditions normales, doit être de ±15 % (la tolérance est liée à la variété des conditions de tension et de câblage). Ces valeurs s’appuient sur le rendement typique d’un moteur (limite IE/IE3). Les moteurs de moindre rendement augmentent la perte de puissance du variateur. S’applique au dimensionnement du refroidissement du variateur. Si la fréquence de commutation est supérieure au réglage par défaut, les pertes de puissance peuvent augmenter. Les puissances consommées par le LCP et la carte de commande sont incluses. Pour les données des pertes de puissance selon la norme EN 50598-2, consulter le site www.danfoss.com/vltenergyefficiency. Des options et une charge client peuvent accroître les pertes de 30 W max., bien que l’on ne compte généralement que 4 W pour une carte de commande à pleine charge ou des options pour les emplacements A et B.

> **3** Mesuré avec des câbles moteur blindés de 5 m (16,4 pi) à la charge et à la fréquence nominales. Rendement mesuré au courant nominal. Pour connaître la classe d’efficacité énergétique, se reporter à la section 9.4 Conditions ambiantes.Pour les pertes de charge partielles, consulter www.danfoss.com/vltenergyefficiency.

**Tableau 46: Données électriques, alimentation réseau 3 x 380-480 V CA**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>FC 202</strong></th><th colspan="2"><strong>N500</strong></th><th colspan="2"><strong>N560</strong></th></tr>
<tr><td><strong>Surcharge élevée/normale</strong>Surcharge élevée (HO) = couple de 150 ou de 160 % pendant 60 s. Surcharge normale (NO) = couple de 110 % pendant 60 s.</td><td><strong>HO</strong></td><td><strong>NO</strong></td><td><strong>HO</strong></td><td><strong>NO</strong></td></tr>
<tr><td>Sortie d’arbre typique à 400 V [kW]</td><td>450</td><td>500</td><td>500</td><td>560</td></tr>
<tr><td>Sortie d’arbre typique à 460 V [HP]</td><td>600</td><td>650</td><td>650</td><td>750</td></tr>
<tr><td>Sortie d’arbre typique à 480 V [kW]</td><td>530</td><td>560</td><td>560</td><td>630</td></tr>
<tr><td><strong>Taille de coﬀret</strong></td><td colspan="2">E2h/E4h</td><td colspan="2">E2h/E4h</td></tr>
<tr><td colspan="5"><strong>Courant de sortie (triphasé)</strong></td></tr>
<tr><td>Continu (à 400 V) [A]</td><td>800</td><td>880</td><td>880</td><td>990</td></tr>
<tr><td>Intermittent (surcharge 60 s) (à 400 V) [A]</td><td>1 200</td><td>968</td><td>1 320</td><td>1 089</td></tr>
<tr><td>Continu (à 460/480 V) [A]</td><td>730</td><td>780</td><td>780</td><td>890</td></tr>
<tr><td>Intermittent (surcharge 60 s) (à 460/480 V) [A]</td><td>1 095</td><td>858</td><td>1 170</td><td>979</td></tr>
<tr><td>kVA continu (à 400 V) [kVA]</td><td>554</td><td>610</td><td>610</td><td>686</td></tr>
<tr><td>kVA continu (à 460 V) [kVA]</td><td>582</td><td>621</td><td>621</td><td>709</td></tr>
<tr><td>kVA continu (à 480 V) [kVA]</td><td>607</td><td>648</td><td>648</td><td>740</td></tr>
<tr><td colspan="5"><strong>Courant d’entrée maximal</strong></td></tr>
<tr><td>Continu (à 400 V) [A]</td><td>771</td><td>848</td><td>848</td><td>954</td></tr>
<tr><td>Continu (à 460/480 V) [A]</td><td>704</td><td>752</td><td>752</td><td>858</td></tr>
</table>
</div>

<span id="page-114"></span>

![](_img/p0114-01.png){width=68px}

### Manuel d’utilisation

### Spécifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>FC 202</strong></th><th colspan="2"><strong>N500</strong></th><th colspan="2"><strong>N560</strong></th></tr>
<tr><td colspan="5"><strong>Nombre et taille de câbles maximum par phase (E2h)</strong></td></tr>
<tr><td>- Réseau et moteur sans frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">6 x 240 (6 x 500 mcm)</td><td colspan="2">6 x 240 (6 x 500 mcm)</td></tr>
<tr><td>- Réseau et moteur avec frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">5 x 240 (4 x 500 mcm)</td><td colspan="2">5 x 240 (4 x 500 mcm)</td></tr>
<tr><td>- Freinage ou régén. [mm<sup>2</sup> (AWG)]</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td></tr>
<tr><td colspan="5"><strong>Nombre et taille de câbles maximum par phase (E4h)</strong></td></tr>
<tr><td>- Réseau et moteur [mm<sup>2</sup> (AWG)]</td><td colspan="2">6 x 240 (6 x 500 mcm)</td><td colspan="2">6 x 240 (6 x 500 mcm)</td></tr>
<tr><td>- Frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td></tr>
<tr><td>- Répartition de la charge ou régén. [mm<sup>2</sup> (AWG)]</td><td colspan="2">4 x 185 (4 x 350 mcm)</td><td colspan="2">4 x 185 (4 x 350 mcm)</td></tr>
<tr><td>Fusibles réseau externes max. [A]<strong><sup>(1)</sup></strong></td><td colspan="2">1 200</td><td colspan="2">1 200</td></tr>
<tr><td>Perte de puissance estimée à 400 V [W]<strong><sup>(2)(3)</sup></strong></td><td>8 352</td><td>9 473</td><td>9 449</td><td>11 102</td></tr>
<tr><td>Perte de puissance estimée à 460 V [W]<strong><sup>(2)(3)</sup></strong></td><td>7 182</td><td>7 809</td><td>7 771</td><td>9 236</td></tr>
<tr><td>Rendement<strong><sup>(3)</sup></strong></td><td colspan="2">0,98</td><td colspan="2">0,98</td></tr>
<tr><td>Fréquence de sortie [Hz]</td><td colspan="2">0-590</td><td colspan="2">0-590</td></tr>
<tr><td>Arrêt surtempérature radiateur [°C (°F)]</td><td colspan="2">110 (230)</td><td colspan="2">100 (212)</td></tr>
<tr><td>Arrêt surtempérature carte de commande [°C (°F)]</td><td colspan="2">80 (176)</td><td colspan="2">80 (176)</td></tr>
<tr><td>Arrêt surtempérature carte de puissance [°C (°F)]</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td></tr>
<tr><td>Arrêt surtempérature carte de puissance du ventilateur [°C (°F)]</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td></tr>
<tr><td>Arrêt surtempérature carte d’appel active [°C (°F)]</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td></tr>
</table>
</div>

> **1** Pour les calibres des fusibles, voir 9.7 Fusibles.

> **2** La perte de puissance typique, mesurée dans des conditions normales, doit être de ±15 % (la tolérance est liée à la variété des conditions de tension et de câblage). Ces valeurs s’appuient sur le rendement typique d’un moteur (limite IE/IE3). Les moteurs de moindre rendement augmentent la perte de puissance du variateur. S’applique au dimensionnement du refroidissement du variateur. Si la fréquence de commutation est supérieure au réglage par défaut, les pertes de puissance peuvent augmenter. Les puissances consommées par le LCP et la carte de commande sont incluses. Pour les données des pertes de puissance selon la norme EN 50598-2, consulter le site www.danfoss.com/vltenergyefficiency. Des options et une charge client peuvent accroître les pertes de 30 W max., bien que l’on ne compte généralement que 4 W pour une carte de commande à pleine charge ou des options pour les emplacements A et B.

> **3** Mesuré avec des câbles moteur blindés de 5 m (16,4 pi) à la charge et à la fréquence nominales. Rendement mesuré au courant nominal. Pour connaître la classe d’efficacité énergétique, se reporter à la section 9.4 Conditions ambiantes.Pour les pertes de charge partielles, consulter www.danfoss.com/vltenergyefficiency.

## 9.1.2 Données électriques, 525-690 V CA

**Tableau 47: Données électriques, alimentation réseau 3 x 525-690 V CA**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>FC 202</strong></th><th colspan="2"><strong>N450</strong></th><th colspan="2"><strong>N500</strong></th><th colspan="2"><strong>N560</strong></th></tr>
<tr><td><strong>Surcharge élevée/normale</strong><br>Surcharge élevée (HO) = couple de 150 ou de 160 % pendant 60 s. Surcharge normale (NO) = couple de<br>110 % pendant 60 s.</td><td><strong>HO</strong></td><td><strong>NO</strong></td><td><strong>HO</strong></td><td><strong>NO</strong></td><td><strong>HO</strong></td><td><strong>NO</strong></td></tr>
<tr><td>Sortie d’arbre typique à 525 V [kW]</td><td>315</td><td>355</td><td>355</td><td>400</td><td>400</td><td>450</td></tr>
<tr><td>Sortie d’arbre typique à 575 V [HP]</td><td>400</td><td>450</td><td>400</td><td>500</td><td>500</td><td>600</td></tr>
</table>
</div>

<span id="page-115"></span>

![](_img/p0115-01.png){width=68px}

### Manuel d’utilisation

### Spécifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>FC 202</strong></th><th colspan="2"><strong>N450</strong></th><th colspan="2"><strong>N500</strong></th><th colspan="2"><strong>N560</strong></th></tr>
<tr><td>Sortie d’arbre typique à 690 V [kW]</td><td>355</td><td>450</td><td>400</td><td>500</td><td>500</td><td>560</td></tr>
<tr><td><strong>Taille de coﬀret</strong></td><td colspan="2">E1h/E3h</td><td colspan="2">E1h/E3h</td><td colspan="2">E1h/E3h</td></tr>
<tr><td colspan="7"><strong>Courant de sortie (triphasé)</strong></td></tr>
<tr><td>Continu (à 525 V) [A]</td><td>395</td><td>470</td><td>429</td><td>523</td><td>523</td><td>596</td></tr>
<tr><td>Intermittent (surcharge 60 s) (à 525 V) [A]</td><td>593</td><td>517</td><td>644</td><td>575</td><td>785</td><td>656</td></tr>
<tr><td>Continu (à 575/690 V) [A]</td><td>380</td><td>450</td><td>410</td><td>500</td><td>500</td><td>570</td></tr>
<tr><td>Intermittent (surcharge 60 s) (à 575/690 V) [A]</td><td>570</td><td>495</td><td>615</td><td>550</td><td>750</td><td>627</td></tr>
<tr><td>kVA continu à 525 V [kVA]</td><td>359</td><td>427</td><td>390</td><td>476</td><td>476</td><td>542</td></tr>
<tr><td>kVA continu (à 575 V) [kVA]</td><td>378</td><td>448</td><td>408</td><td>498</td><td>498</td><td>568</td></tr>
<tr><td>kVA continu (à 690 V) [kVA]</td><td>454</td><td>538</td><td>490</td><td>598</td><td>598</td><td>681</td></tr>
<tr><td colspan="7"><strong>Courant d’entrée maximal</strong></td></tr>
<tr><td>Continu (à 525 V) [A]</td><td>381</td><td>453</td><td>413</td><td>504</td><td>504</td><td>574</td></tr>
<tr><td>Continu (à 575/690 V) [A]</td><td>366</td><td>434</td><td>395</td><td>482</td><td>482</td><td>549</td></tr>
<tr><td colspan="7"><strong>Nombre et taille de câbles maximum par phase (E1h)</strong></td></tr>
<tr><td>- Réseau et moteur sans frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">5 x 240 (5 x 500 mcm)</td><td colspan="2">5 x 240 (5 x 500 mcm)</td><td colspan="2">5 x 240 (5 x 500 mcm)</td></tr>
<tr><td>- Réseau et moteur avec frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">4 x 240 (4 x 500 mcm)</td><td colspan="2">4 x 240 (4 x 500 mcm)</td><td colspan="2">4 x 240 (4 x 500 mcm)</td></tr>
<tr><td>- Freinage ou régén. [mm<sup>2</sup> (AWG)]</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td></tr>
<tr><td colspan="7"><strong>Nombre et taille de câbles maximum par phase (E3h)</strong></td></tr>
<tr><td>- Réseau et moteur [mm<sup>2</sup> (AWG)]</td><td colspan="2">6 x 240 (6 x 500 mcm)</td><td colspan="2">6 x 240 (6 x 500 mcm)</td><td colspan="2">6 x 240 (6 x 500 mcm)</td></tr>
<tr><td>- Frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td></tr>
<tr><td>- Répartition de la charge ou régén. [mm<sup>2</sup> (AWG)]</td><td colspan="2">4 x 185 (4 x 350 mcm)</td><td colspan="2">4 x 185 (4 x 350 mcm)</td><td colspan="2">4 x 185 (4 x 350 mcm)</td></tr>
<tr><td>Fusibles réseau externes max. [A]<strong><sup>(1)</sup></strong></td><td colspan="2">800</td><td colspan="2">800</td><td colspan="2">800</td></tr>
<tr><td>Perte de puissance estimée à 600 V [W]<strong><sup>(2)(3)</sup></strong></td><td>4 763</td><td>5 758</td><td>5 164</td><td>6 516</td><td>6 480</td><td>7 629</td></tr>
<tr><td>Perte de puissance estimée à 690 V [W]<strong><sup>(2)(3)</sup></strong></td><td>4 917</td><td>5 935</td><td>5 329</td><td>6 711</td><td>6 673</td><td>7 846</td></tr>
<tr><td>Rendement<strong><sup>(3)</sup></strong></td><td colspan="2">0,98</td><td colspan="2">0,98</td><td colspan="2">0,98</td></tr>
<tr><td>Fréquence de sortie [Hz]</td><td colspan="2">0-590</td><td colspan="2">0-590</td><td colspan="2">0-590</td></tr>
<tr><td>Arrêt surtempérature radiateur [°C (°F)]</td><td colspan="2">110 (230)</td><td colspan="2">110 (230)</td><td colspan="2">110 (230)</td></tr>
<tr><td>Arrêt surtempérature carte de commande [°C (°F)]</td><td colspan="2">80 (176)</td><td colspan="2">80 (176)</td><td colspan="2">80 (176)</td></tr>
<tr><td>Arrêt surtempérature carte de puissance [°C (°F)]</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td></tr>
<tr><td>Arrêt surtempérature carte de puissance du ventilateur [°C (°F)]</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td></tr>
</table>
</div>

<span id="page-116"></span>

![](_img/p0116-01.png){width=68px}

### Manuel d’utilisation

### Spécifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>FC 202</strong></th><th><strong>N450</strong></th><th><strong>N500</strong></th><th><strong>N560</strong></th></tr>
<tr><td>Arrêt surtempérature carte d’appel active [°C (°F)]</td><td>85 (185)</td><td>85 (185)</td><td>85 (185)</td></tr>
</table>
</div>

> **1** Pour les calibres des fusibles, voir 9.7 Fusibles.

> **2** La perte de puissance typique, mesurée dans des conditions normales, doit être de ±15 % (la tolérance est liée à la variété des conditions de tension et de câblage). Ces valeurs s’appuient sur le rendement typique d’un moteur (limite IE/IE3). Les moteurs de moindre rendement augmentent la perte de puissance du variateur. S’applique au dimensionnement du refroidissement du variateur. Si la fréquence de commutation est supérieure au réglage par défaut, les pertes de puissance peuvent augmenter. Les puissances consommées par le LCP et la carte de commande sont incluses. Pour les données des pertes de puissance selon la norme EN 50598-2, consulter le site www.danfoss.com/vltenergyefficiency. Des options et une charge client peuvent accroître les pertes de 30 W max., bien que l’on ne compte généralement que 4 W pour une carte de commande à pleine charge ou des options pour les emplacements A et B.

> **3** Mesuré avec des câbles moteur blindés de 5 m (16,4 pi) à la charge et à la fréquence nominales. Rendement mesuré au courant nominal. Pour la classe d’efficacité énergétique, voir 9.4 Conditions ambiantes.Pour les pertes de charge partielles, consulter www.danfoss.com/vltenergyefficiency.

**Tableau 48: Données électriques, alimentation réseau 3 x 525-690 V CA**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>FC 202</strong></th><th colspan="2"><strong>N630</strong></th><th colspan="2"><strong>N710</strong></th><th colspan="2"><strong>N800</strong></th></tr>
<tr><td><strong>Surcharge élevée/normale</strong>Surcharge élevée (HO) = couple de 150 ou de 160 % pendant 60 s. Surcharge nor-male (NO) = couple de 110 % pendant 60 s.</td><td><strong>HO</strong></td><td><strong>NO</strong></td><td><strong>HO</strong></td><td><strong>NO</strong></td><td><strong>HO</strong></td><td><strong>NO</strong></td></tr>
<tr><td>Sortie d’arbre typique à 525 V [kW]</td><td>450</td><td>500</td><td>500</td><td>560</td><td>560</td><td>670</td></tr>
<tr><td>Sortie d’arbre typique à 575 V [HP]</td><td>600</td><td>650</td><td>650</td><td>750</td><td>750</td><td>950</td></tr>
<tr><td>Sortie d’arbre typique à 690 V [kW]</td><td>560</td><td>630</td><td>630</td><td>710</td><td>710</td><td>800</td></tr>
<tr><td><strong>Taille de coﬀret</strong></td><td colspan="2">E1h/E3h</td><td colspan="2">E2h/E4h</td><td colspan="2">E2h/E4h</td></tr>
<tr><td colspan="7"><strong>Courant de sortie (triphasé)</strong></td></tr>
<tr><td>Continu (à 525 V) [A]</td><td>596</td><td>630</td><td>659</td><td>763</td><td>763</td><td>889</td></tr>
<tr><td>Intermittent (surcharge 60 s) (à 525 V) [A]</td><td>894</td><td>693</td><td>989</td><td>839</td><td>1 145</td><td>978</td></tr>
<tr><td>Continu (à 575/690 V) [A]</td><td>570</td><td>630</td><td>630</td><td>730</td><td>730</td><td>850</td></tr>
<tr><td>Intermittent (surcharge 60 s) (à 575/690 V) [A]</td><td>855</td><td>693</td><td>945</td><td>803</td><td>1 095</td><td>935</td></tr>
<tr><td>kVA continu à 525 V [kVA]</td><td>542</td><td>573</td><td>599</td><td>694</td><td>694</td><td>808</td></tr>
<tr><td>kVA continu (à 575 V) [kVA]</td><td>568</td><td>627</td><td>627</td><td>727</td><td>727</td><td>847</td></tr>
<tr><td>kVA continu (à 690 V) [kVA]</td><td>681</td><td>753</td><td>753</td><td>872</td><td>872</td><td>1 016</td></tr>
<tr><td colspan="7"><strong>Courant d’entrée maximal</strong></td></tr>
<tr><td>Continu (à 525 V) [A]</td><td>574</td><td>607</td><td>635</td><td>735</td><td>735</td><td>857</td></tr>
<tr><td>Continu (à 575/690 V) [A]</td><td>549</td><td>607</td><td>607</td><td>704</td><td>704</td><td>819</td></tr>
<tr><td colspan="7"><strong>Nombre et taille de câbles maximum par phase (E1h/E2h)</strong></td></tr>
<tr><td>- Réseau et moteur sans frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">5 x 240 (5 x 500 mcm)</td><td colspan="2">6 x 240 (5 x 500 mcm)</td><td colspan="2">6 x 240 (5 x 500 mcm)</td></tr>
<tr><td>- Réseau et moteur avec frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">4 x 240 (4 x 500 mcm)</td><td colspan="2">5 x 240 (4 x 500 mcm)</td><td colspan="2">5 x 240 (4 x 500 mcm)</td></tr>
<tr><td>- Freinage ou régén. [mm<sup>2</sup> (AWG)]</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td></tr>
<tr><td colspan="7"><strong>Nombre et taille de câbles maximum par phase (E3h/E4h)</strong></td></tr>
<tr><td>- Réseau et moteur [mm<sup>2</sup> (AWG)]</td><td colspan="2">6 x 240 (6 x 500 mcm)</td><td colspan="2">6 x 240 (6 x 500 mcm)</td><td colspan="2">6 x 240 (6 x 500 mcm)</td></tr>
</table>
</div>

<span id="page-117"></span>

![](_img/p0117-01.png){width=68px}

### Manuel d’utilisation

### Spécifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>FC 202</strong></th><th colspan="2"><strong>N630</strong></th><th colspan="2"><strong>N710</strong></th><th colspan="2"><strong>N800</strong></th></tr>
<tr><td>- Frein [mm<sup>2</sup> (AWG)]</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td><td colspan="2">2 x 185 (2 x 350 mcm)</td></tr>
<tr><td>- Répartition de la charge ou régén. [mm<sup>2</sup> (AWG)]</td><td colspan="2">4 x 185 (4 x 350 mcm)</td><td colspan="2">4 x 185 (4 x 350 mcm)</td><td colspan="2">4 x 185 (4 x 350 mcm)</td></tr>
<tr><td>Fusibles réseau externes max. [A]<strong><sup>(1)</sup></strong></td><td colspan="2">800</td><td colspan="2">1 200</td><td colspan="2">1 200</td></tr>
<tr><td>Perte de puissance estimée à 600 V [W]<strong><sup>(2)(3)</sup></strong></td><td>7 624</td><td>8 676</td><td>8 054</td><td>9 709</td><td>9 661</td><td>11 848</td></tr>
<tr><td>Perte de puissance estimée à 690 V [W]<strong><sup>(2)(3)</sup></strong></td><td>7 842</td><td>8 915</td><td>8 357</td><td>10 059</td><td>10 010</td><td>12 253</td></tr>
<tr><td>Rendement<strong><sup>(3)</sup></strong></td><td colspan="2">0,98</td><td colspan="2">0,98</td><td colspan="2">0,98</td></tr>
<tr><td>Fréquence de sortie [Hz]</td><td colspan="2">0-590</td><td colspan="2">0-590</td><td colspan="2">0-590</td></tr>
<tr><td>Arrêt surtempérature radiateur [°C (°F)]</td><td colspan="2">110 (230)</td><td colspan="2">110 (230)</td><td colspan="2">110 (230)</td></tr>
<tr><td>Arrêt surtempérature carte de commande [°C (°F)]</td><td colspan="2">80 (176)</td><td colspan="2">80 (176)</td><td colspan="2">80 (176)</td></tr>
<tr><td>Arrêt surtempérature carte de puissance [°C (°F)]</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td></tr>
<tr><td>Arrêt surtempérature carte de puissance du ventilateur [°C (°F)]</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td></tr>
<tr><td>Arrêt surtempérature carte d’appel active [°C (°F)]</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td><td colspan="2">85 (185)</td></tr>
</table>
</div>

> **1** Pour les calibres des fusibles, voir 9.7 Fusibles.

> **2** La perte de puissance typique, mesurée dans des conditions normales, doit être de ±15 % (la tolérance est liée à la variété des conditions de tension et de câblage). Ces valeurs s’appuient sur le rendement typique d’un moteur (limite IE/IE3). Les moteurs de moindre rendement augmentent la perte de puissance du variateur. S’applique au dimensionnement du refroidissement du variateur. Si la fréquence de commutation est supérieure au réglage par défaut, les pertes de puissance peuvent augmenter. Les puissances consommées par le LCP et la carte de commande sont incluses. Pour les données des pertes de puissance selon la norme EN 50598-2, consulter le site www.danfoss.com/vltenergyefficiency. Des options et une charge client peuvent accroître les pertes de 30 W max., bien que l’on ne compte généralement que 4 W pour une carte de commande à pleine charge ou des options pour les emplacements A et B.

> **3** Mesuré avec des câbles moteur blindés de 5 m (16,4 pi) à la charge et à la fréquence nominales. Rendement mesuré au courant nominal. Pour la classe d’efficacité énergétique, voir 9.4 Conditions ambiantes.Pour les pertes de charge partielles, consulter www.danfoss.com/vltenergyefficiency.

## 9.2 Alimentation réseau

L’unité peut être utilisée sur un circuit capable de délivrer un courant nominal de court-circuit (SCCR) de 100 kA maximum à 480/600 V.

|Bornes d’alimentation|L1, L2, L3|
|---|---|
|Tension d’alimentation<sup>**(1)**</sup>|380–480/500 V ±10 %, 525–690 V ±10 %|
|Fréquence d’alimentation|50/60 Hz ± 5 %|
|Déséquilibre temporaire maximum entre phases réseau|3,0 % de la tension nominale d’alimentation<sup>**(2)**</sup>|
|Facteur de puissance réelle (λ)|≥ 0,9 à charge nominale|
|Facteur de puissance total (cos Φ)|Proche de 1 (> 0,98)|
|Commutations sur l’alimentation d’entrée L1, L2 et L3 (mises sous<br>tension)|Maximum 1 fois/2 minutes|
|Environnement conforme à la norme EN 60664-1|Catégorie de surtension III/degré de pollution 2|

> **1** Tension réseau basse/chute de la tension réseau : en cas de tension réseau basse ou de chute de la tension réseau, le variateur continue de fonctionner jusqu’à ce que la tension du bus CC descende sous le seuil d’arrêt minimum, qui correspond généralement à 15 % en dessous de la tension nominale d’alimentation la plus basse du variateur. Mise sous tension et couple complet ne sont pas envisageables à une tension réseau inférieure à 10 % en dessous de la tension nominale d’alimentation la plus basse du variateur.

> **2** Les calculs reposent sur la norme UL/CEI 61800-3.

<span id="page-118"></span>

![](_img/p0118-03.png){width=68px}

## 9.3 Caractéristiques de sortie du moteur et de couple

## 9.3.1 Caractéristique de couple

Le temps de réponse du couple dépend de l’application et de la charge, mais en général, le temps de passage du couple de 0 à la valeur de référence est égal à 4-5 x le temps de montée du couple.

Caractéristique de couple (NO) Couple de démarrage (couple constant) Surcouple (couple constant)

Maximum 110 % pendant 60 s une fois en 10 minutes.<sup>**(1)**</sup> Maximum 110 % pendant 60 s une fois en 10 minutes.<sup>**(1)**</sup>

> **1** Le pourcentage se rapporte au courant nominal du variateur. Caractéristique de couple (HO) Couple de démarrage (couple constant) Couple de démarrage (couple constant)

Maximum 150/160 % pendant 60 s une fois en 10 minutes.<sup>**(1)**</sup> Maximum 150/160 % pendant 60 s une fois en 10 minutes.<sup>**(1)**</sup>

> **1** Le pourcentage se rapporte au courant nominal du variateur.

Temps de montée du couple en mode FLUX (pour fsw égale à 5 1 ms kHz) Temps de montée du couple en mode VVC+ (indépendant de 10 ms fsw)

## 9.4 Conditions ambiantes

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>9.4 Conditions ambiantes</td><td></td></tr>
<tr><td>Coﬀret</td><td>IP20/Châssis, IP21/Type 1, IP54/Type 12</td></tr>
<tr><td>Essai de vibration (standard/renforcé)</td><td>0,7 g/1,0 g</td></tr>
<tr><td>Humidité relative</td><td>5 %-95 % (CEI 721-3-3 ; Classe 3K3 (non condensante) pendant le fonctionnement)</td></tr>
<tr><td>Environnement agressif (CEI 60068-2-43) test H2S</td><td>Classe Kd</td></tr>
<tr><td>Gaz agressifs (CEI 60721-3-3)</td><td>Classe 3C3</td></tr>
<tr><td>Méthode d’essai conforme à CEI 60068-2-43</td><td>H2S (10 jours)</td></tr>
<tr><td>Température ambiante (en mode de commutation 60 AVM)</td><td></td></tr>
<tr><td>- avec déclassement</td><td>Maximum 55 °C (131 °F)<strong><sup>(1)</sup></strong></td></tr>
<tr><td>- avec courant de sortie FC continu max. (HO)</td><td>Maximum 50 °C (122 °F)<strong><sup>(1)</sup></strong></td></tr>
<tr><td>- avec courant de sortie FC continu max. (NO)</td><td>Maximum 45 °C (113 °F)<strong><sup>(1)</sup></strong></td></tr>
<tr><td>Température ambiante min. en pleine exploitation</td><td>0 °C (32 °F)</td></tr>
<tr><td>Température ambiante min. en exploitation à vitesse réduite</td><td>-10 °C (14 °F)</td></tr>
<tr><td>Température durant le stockage/transport</td><td>-25 à +65/70 °C (-13 à +149/158 °F)</td></tr>
<tr><td>Altitude max. au-dessus du niveau de la mer sans déclassement</td><td>1 000 m (3 280 pi)</td></tr>
<tr><td>Altitude max. au-dessus du niveau de la mer avec déclassement</td><td>3 000 m (9 842 pi)</td></tr>
<tr><td>Normes CEM, Émission</td><td>CEI/EN 61800-3</td></tr>
<tr><td>Normes CEM, Immunité</td><td>CEI/EN 61800-3</td></tr>
<tr><td>Classe d’eﬃcacité énergétique</td><td>IE2<strong><sup>(2)</sup></strong></td></tr>
</table>
</div>

> **1** Pour plus d’informations, consulter la section Déclassement dans le manuel de configuration.

> **2** Déterminé en fonction de la norme CEI 61800-9-2 (EN 50598-2) :

- à la charge nominale ;

- à 90 % de la fréquence nominale ;

- au réglage d’usine de fréquence de commutation ;

- au réglage d’usine de type de modulation.

<span id="page-119"></span>

![](_img/p0119-01.png){width=68px}

### Manuel d’utilisation

### Spécifications

## 9.5 Spécifications du câble

|Longueur max. du câble moteur, blindé|150 m (492 pi)|
|---|---|
|Longueur max. du câble moteur, non blindé|300 m (984 pi)|
|Section max. des bornes de commande, fil rigide|1,5 mm²/16 AWG|
|Section max. des bornes de commande, câble souple|1 mm²/18 AWG|
|Section max. des bornes de commande, câble avec noyau blindé|0,5 mm²/20 AWG|
|Section minimale des bornes de commande|0,25 mm²/24 AWG|

## 9.6 Entrée/sortie de commande et données de commande

## 9.6.1 Entrées digitales

Toutes les entrées digitales sont isolées galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension.

|Entrées digitales programmables|4 (6)|
|---|---|
|Numéro de borne<sup>**(1)**</sup>|18, 19, 27, 29, 32, 33|
|Logique|PNP ou NPN|
|Niveau de tension|0-24 V CC|
|Niveau de tension, 0 logique PNP|< 5 V CC|
|Niveau de tension, 1 logique, PNP|> 10 V CC|
|Niveau de tension, 0 logique NPN|> 19 V CC|
|Niveau de tension, 1 logique NPN|< 14 V CC|
|Tension maximale sur l’entrée|28 V CC|
|Plage de fréquences d’impulsion|0-110 kHz|
|Résistance d’entrée, Ri|Environ 4 kΩ|

> **1** Les bornes 27 et 29 peuvent aussi être programmées comme sorties.

## 9.6.2 Borne STO 37

|Niveau de tension|0-24 V CC|
|---|---|
|Niveau de tension, 0 logique PNP|< 4 V CC|
|Niveau de tension, 1 logique PNP|> 20 V CC|
|Tension maximale sur l’entrée|28 V CC|
|Courant d’entrée typique à 24 V|50 mA rms|
|Courant d’entrée typique à 20 V|60 mA rms|
|Valeur capacitive d’entrée|400 nF|

Toutes les entrées digitales sont isolées galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension. Pour plus d’informations sur la borne 37 et Safe Torque Off, voir le manuel d’utilisation de la fonction Safe Torque Off de la série FC de VLT<sup>®</sup> .

En cas d’utilisation d’un contacteur comportant une bobine CC avec la fonction STO, il est important de prévoir un chemin de retour pour le courant venant de la bobine lors de sa mise hors tension. Cela peut être obtenu en installant dans la bobine une diode de roue libre (ou bien un MOV de 30 ou 50 V pour un temps de réponse plus court). Des contacteurs typiques peuvent être achetés avec cette diode.

## 9.6.3 Entrées analogiques

Nombre d’entrées analogiques 2 Numéro de borne 53 (201), 54 (202) Modes Tension ou courant Sélection du mode Commutateurs A53 (S201) et A54 (S202) Tension Commutateur A53 (S201)/A54 (S202) = OFF (U)

<span id="page-120"></span>

![](_img/p0120-01.png){width=68px}

### Manuel d’utilisation

### Spécifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Niveau de tension</td><td>-10 à +10 V (échelonnable)</td></tr>
<tr><td>Résistance d’entrée, Ri</td><td>Environ 10 kΩ</td></tr>
<tr><td>Tension maximale</td><td>± 20 V</td></tr>
<tr><td>Courant</td><td>Commutateur A53 (S201)/A54 (S202) = ON (I)</td></tr>
<tr><td>Niveau de courant</td><td>0/4 à 20 mA (échelonnable)</td></tr>
<tr><td>Résistance d’entrée, Ri</td><td>Environ 200 Ω</td></tr>
<tr><td>Courant maximal</td><td>30 mA</td></tr>
<tr><td>Résolution des entrées analogiques</td><td>10 bits (signe +)</td></tr>
<tr><td>Précision des entrées analogiques</td><td>Erreur max. 0,5 % de l’échelle totale</td></tr>
<tr><td>Largeur de bande</td><td>100 Hz</td></tr>
</table>
</div>

Les entrées analogiques sont isolées galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension.

![](_img/p0120-06.png){width=256px}

**Illustration 52: Isolation PELV**

## 9.6.4 Entrées codeur/impulsions

|Entrées codeur/impulsions programmables|2/1|
|---|---|
|Numéro de borne (impulsions)|29<sup>**(1)**</sup>, 33|
|Numéro de borne (codeur)|32, 33<sup>**(2)**</sup>|
|Fréquence maximum aux bornes 29, 32, 33|110 kHz (activation push-pull)|
|Fréquence maximum aux bornes 29, 32, 33|5 kHz (collecteur ouvert)|
|Fréquence maximum aux bornes 29, 32, 33|4 Hz|
|Niveau de tension|VoirEntrées digitales.|
|Tension maximale sur l’entrée|28 V CC|
|Résistance d’entrée, Ri|Environ 4 kΩ|
|Précision d’entrée impulsions (0,1-1 kHz)|Erreur maximale : 0,1 % de l’échelle totale|
|Précision d’entrée codeur (1-11 kHz)|Erreur maximale : 0,05 % de l’échelle totale|

> **1** FC 302 uniquement.

> **2** Entrées codeur : 32=A et 33=B.

## 9.6.5 Sortie analogique

|Nombre de sorties programmables|1|
|---|---|
|Numéro de borne|42|
|Plage de courant de la sortie analogique|0/4 à 20 mA|
|Charge maximum GND-sortie analogique inférieure à|500 Ω|
|Précision de la sortie analogique|Erreur maximale : 0,8 % de l’échelle totale|
|Résolution de la sortie analogique|8 bits|

La sortie analogique est isolée galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension.

<span id="page-121"></span>

![](_img/p0121-02.png){width=68px}

### Manuel d’utilisation

9.6.6 Carte de commande, communication série RS485 Numéro de borne

Borne n<sup>o</sup> 61

68 (P, TX+, RX+), 69 (N, TX-, RX-)

Commun des bornes 68 et 69

Le circuit de communication série RS485 est isolé galvaniquement de la tension d’alimentation (PELV).

## 9.6.7 Sorties digitales

|Sorties digitales/impulsionnelles programmables||2|
|---|---|---|
|Numéro de borne<sup>**(1)**</sup>||27, 29|
|Niveau de tension à la sortie digitale/en fréquence||0-24 V|
|Courant de sortie max. (récepteur ou source)||40 mA|
|Charge maximale à la sortie en fréquence||1 kΩ|
|Charge capacitive max. à la sortie en fréquence||10 nF|
|Fréquence de sortie min. à la sortie en fréquence||0 Hz|
|Fréquence de sortie max. à la sortie en fréquence||32 kHz|
|Précision de la sortie en fréquence|Erreur maximale : 0,1 % de l|’échelle totale|
|Résolution des sorties en fréquence||12 bits|
|**1** Les bornes 27 et 29 peuvent aussi être programmées comme entrées.<br>La sortie digitale est isolée galvaniquement de la tension d’alimentation (PELV<br>9.6.8 Carte de commande, sortie 24 V CC|) et d’autres bornes haute tension.||
|Numéro de borne||12, 13|
|Charge maximale||200 mA|

L’alimentation 24 V CC est isolée galvaniquement de la tension d’alimentation (PELV) tout en ayant le même potentiel que les entrées et sorties analogiques et digitales.

## 9.6.9 Sorties relais

|Sorties relais programmables|2|
|---|---|
|Section de fil max. jusqu’aux bornes de relais|2,5 mm² (12 AWG)|
|Section de fil min. jusqu’aux bornes de relais|0,2 mm² (30 AWG)|
|Longueur de fil dénudé|8 mm (0,3 po)|
|**N° de borne relais 01**|1-3 (interruption), 1-2 (établissement)|
|Charge maximale sur les bornes (CA-1)<sup>**(1)**</sup>sur 1–2 (NO) (charge ré-<br>sistive)<sup>**(2)(3)**</sup>|400 V CA, 2 A|
|Charge maximale sur les bornes (CA-15)<sup>**(1)**</sup>1–2 (NO) (charge induc-<br>tive à cosφ 0,4)|240 V CA, 0,2 A|
|Charge maximale sur les bornes (CC-1)<sup>**(1)**</sup>sur 1–2 (NO) (charge ré-<br>sistive)|80 V CC, 2 A|
|Charge maximale sur les bornes (CC-13)<sup>**(1)**</sup>sur 1–2 (NO) (charge in-<br>ductive)|24 V CC, 0,1 A|
|Charge maximale sur les bornes (CA-1)<sup>**(1)**</sup>sur 1–3 (NF) (charge ré-<br>sistive)|240 V CA, 2 A|
|Charge maximale sur les bornes (CA-15)<sup>**(1)**</sup>1–3 (NO) (charge induc-<br>tive à cosφ 0,4)|240 V CA, 0,2 A|
|Charge maximale sur les bornes (CC-1)<sup>**(1)**</sup>sur 1–3 (NF) (charge ré-<br>sistive)|50 V CC, 2 A|
|Charge maximale sur les bornes (CC-13)<sup>**(1)**</sup>sur 1–3 (NF) (charge in-<br>ductive)|24 V CC, 0,1 A|
|Charge minimale sur les bornes sur 1-3 (NF), 1-2 (NO)|24 V CC 10 mA, 24 V CA 2 mA|

<span id="page-122"></span>

![](_img/p0122-01.png){width=68px}

### Manuel d’utilisation

### Spécifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Environnement conforme à la norme EN 60664-1</td><td>Catégorie de surtension III/degré de pollution 2</td></tr>
<tr><td><strong>N° de borne relais 02</strong></td><td>4-6 (interruption), 4-5 (établissement)</td></tr>
<tr><td>Charge maximale sur les bornes (CA-1)<strong><sup>(1)</sup></strong> sur 4–5 (NO) (charge ré-<br>sistive)<strong><sup>(2)(3)</sup></strong></td><td>400 V CA, 2 A</td></tr>
<tr><td>Charge maximale sur les bornes (CA-15)<strong><sup>(1)</sup></strong> 4–5 (NO) (charge induc-<br>tive à cosφ 0,4)</td><td>240 V CA, 0,2 A</td></tr>
<tr><td>Charge maximale sur les bornes (CC-1)<strong><sup>(1)</sup></strong> sur 4–5 (NO) (charge ré-<br>sistive)</td><td>80 V CC, 2 A</td></tr>
<tr><td>Charge maximale sur les bornes (CC-13)<strong><sup>(1)</sup></strong>sur 4–5 (NO) (charge in-<br>ductive)</td><td>24 V CC, 0,1 A</td></tr>
<tr><td>Charge maximale sur les bornes (CA-1)<strong><sup>(1)</sup></strong>sur 4–6 (NF) (charge résis-<br>tive)</td><td>240 V CA, 2 A</td></tr>
<tr><td>Charge maximale sur les bornes (CA-15)<strong><sup>(1)</sup></strong>4–6 (NO) (charge induc-<br>tive à cosφ 0,4)</td><td>240 V CA, 0,2 A</td></tr>
<tr><td>Charge maximale sur les bornes (CC-1)<strong><sup>(1)</sup></strong>sur 4–6 (NF) (charge résis-<br>tive)</td><td>50 V CC, 2 A</td></tr>
<tr><td>Charge maximale sur les bornes (CC-13)<strong><sup>(1)</sup></strong>sur 4–6 (NF) (charge in-<br>ductive)</td><td>24 V CC, 0,1 A</td></tr>
<tr><td>Charge minimale sur les bornes sur 4-6 (NF), 4-5 (NO)</td><td>24 V CC 10 mA, 24 V CA 2 mA</td></tr>
<tr><td>Environnement conforme à la norme EN 60664-1</td><td>Catégorie de surtension III/degré de pollution 2</td></tr>
</table>
</div>

> **1** CEI 60947 parties 4 et 5.

> **2** Surtension cat. II

> **3** Applications UL 300 V CA 2 A.

Les contacts de relais sont isolés galvaniquement du reste du circuit par une isolation renforcée (PELV).

|9.6.10 Carte de commande, sortie +10 V CC||
|---|---|
|Numéro de borne|50|
|Tension de sortie|10,5 V ± 0,5 V|
|Charge maximale|25 mA|
|L’alimentation 10 V CC est isolée galvaniquement de la tension d’alimentation (PELV) et d’aut<br>9.6.11 Caractéristiques de contrôle|res bornes haute tension.|
|Résolution de fréquence de sortie à 0-1 000 Hz|±0,003 Hz|
|Temps de réponse système (bornes 18, 19, 27, 29, 32, 33)|≤ 2 ms|
|Plage de commande de vitesse (boucle ouverte)|1:100 de la vitesse synchrone|
|Précision de vitesse (boucle ouverte)|30-4 000 tr/min : erreur ±8 tr/min|
|Toutes les caractéristiques de contrôle sont basées sur un moteur asynchrone 4 pôles.||
|9.6.12 Performance de la carte de commande||
|Intervalle de balayage|5 ms|
|9.6.13 Carte de commande, communication série USB||
|Norme USB|1.1 (pleine vitesse)<sup>**(1)**</sup>|

<span id="page-123"></span>

![](_img/p0123-02.png){width=68px}

### Spécifications

#### Fiche USB

Fiche USB de type B<sup>**(2)(3)**</sup>

- **1** La connexion au PC est réalisée via un câble USB standard hôte/dispositif.

- **2** La connexion USB est isolée galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension.

- **3** La connexion USB n’est pas isolée galvaniquement de la terre. Utiliser uniquement un ordinateur portable ou de bureau isolé en tant que connexion au connecteur USB sur le variateur ou un câble/convertisseur USB isolé.

## 9.7 Fusibles

Les fusibles installés du côté alimentation permettent de s’assurer que, en cas de panne d’un composant (premier défaut) dans le variateur, tous les dommages potentiels sont confinés dans le coffret du variateur. Utiliser des fusibles Bussmann identiques de rechange, pour garantir la conformité à la norme EN 50178. Se reporter au Tableau 49.

## R E M A R Q U E

#### CONFORMITÉ AUX NORMES CEI 60364 (CE) ET NEC 2009 (UL)

Les variateurs sans fusibles côté alimentation ne satisfont pas aux normes d’installation conformes à CEI 60364 (CE) et NEC 2009 (UL).

- Installer les fusibles prescrits du côté alimentation de l’installation.

**Tableau 49: Options de fusible**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension d’alimentation (V)</strong></th><th><strong>Modèle</strong></th><th><strong>Référence Bussmann</strong></th></tr>
<tr><td>380–480</td><td>N355–N400</td><td>170M6014</td></tr>
<tr><td>380–480</td><td>N450–N560</td><td>170M7309</td></tr>
<tr><td>525–690</td><td>Tous</td><td>170M7342</td></tr>
</table>
</div>

Les fusibles répertoriés au Tableau 49 peuvent être utilisés sur un circuit capable de fournir 100 000 Arms (symétriques), en fonction de la tension nominale du variateur. Avec des fusibles adaptés, le courant nominal de court-circuit (SCCR) du variateur s’élève à 100 000 Arms. Les variateurs E1h et E2h sont fournis avec des fusibles internes afin de se conformer au SCCR de 100 kA. Les variateurs E3h et E4h doivent être munis de fusibles de type aR afin de se conformer au SCCR de 100 kA.

## R E M A R Q U E

#### EXIGENCES DE SCCR POUR INTERRUPTEUR-SECTIONNEUR

Toutes les unités commandées et fournies avec un interrupteur-sectionneur installé en usine nécessitent des fusibles de circuit de dérivation de classe L afin de se conformer au SCCR de 100 kA pour le variateur.

- Si un disjoncteur est utilisé, le SCCR nominal est de 42 kA. La tension d’alimentation et le dimensionnement puissance du variateur déterminent le fusible de classe L spécifique. La tension d’alimentation et le dimensionnement puissance sont indiqués sur la plaque signalétique du produit.

**Tableau 50: Exigences de SCCR pour interrupteur-sectionneur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension d’alimentation (V)</strong></th><th><strong>Modèle</strong></th><th><strong>Courant nominal de court-circuit (A)</strong></th><th><strong>Protection requise</strong></th></tr>
<tr><td rowspan="2">380–480</td><td rowspan="2">N355–N450</td><td>42 000</td><td>Disjoncteur</td></tr>
<tr><td>100 000</td><td>Fusible de classe L, 800 A</td></tr>
<tr><td rowspan="2">380–480</td><td rowspan="2">N500–N560</td><td>42 000</td><td>Disjoncteur</td></tr>
<tr><td>100 000</td><td>Fusible de classe L, 1 200 A</td></tr>
<tr><td rowspan="2">525–690</td><td rowspan="2">N450–N630</td><td>42 000</td><td>Disjoncteur</td></tr>
<tr><td>100 000</td><td>Fusible de classe L, 800 A</td></tr>
<tr><td>525–690</td><td>N710–N800</td><td>42 000</td><td>Disjoncteur</td></tr>
</table>
</div>

<span id="page-124"></span>

![](_img/p0124-01.png){width=68px}

### Manuel d’utilisation

### Spécifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension d’alimentation (V)</strong></th><th><strong>Modèle</strong></th><th><strong>Courant nominal de court-circuit (A)</strong></th><th><strong>Protection requise</strong></th></tr>
<tr><td></td><td></td><td>100 000</td><td>Fusible de classe L, 1 200 A</td></tr>
</table>
</div>

## 9.8 Dimensions du boîtier

## 9.8.1 Dimensions extérieures E1h

![](_img/p0124-07.png){width=452px}

**Illustration 53: Vue de face du boîtier E1h**

<span id="page-125"></span>

![](_img/p0125-02.png){width=68px}

### Manuel d’utilisation

![](_img/p0125-04.png){width=438px}

- 1 Panneau de coupure

<span id="page-126"></span>

![](_img/p0126-03.png){width=68px}

![](_img/p0126-04.png){width=439px}

**Illustration 55: Vue arrière du boîtier E1h**

![](_img/p0126-06.png){width=253px}

<span id="page-127"></span>

![](_img/p0127-02.png){width=68px}

### Spécifications

![](_img/p0127-04.png){width=532px}

![](_img/p0127-06.png){width=8px}

![](_img/p0127-07.png){width=467px}

**Illustration 56: Espace pour la porte et dimensions de la plaque d’entrée des câbles pour E1h**

- 1 Plaque d’entrée des câbles

<span id="page-128"></span>

![](_img/p0128-03.png){width=68px}

## 9.8.2 Dimensions extérieures E2h

![](_img/p0128-05.png){width=486px}

**Illustration 57: Vue de face du boîtier E2h**

<span id="page-129"></span>

![](_img/p0129-02.png){width=68px}

### Spécifications

![](_img/p0129-04.png){width=435px}

**Illustration 58: Vue latérale du boîtier E2h**

- 1 Panneau de coupure

<span id="page-130"></span>

![](_img/p0130-02.png){width=68px}

### Spécifications

![](_img/p0130-04.png){width=443px}

**Illustration 59: Vue arrière du boîtier E2h**

![](_img/p0130-06.png){width=253px}

<span id="page-131"></span>

![](_img/p0131-02.png){width=68px}

### Spécifications

![](_img/p0131-04.png){width=575px}

**Illustration 60: Espace pour la porte et dimensions de la plaque d’entrée des câbles pour E2h**

- 1 Plaque d’entrée des câbles

<span id="page-132"></span>

![](_img/p0132-03.png){width=68px}

## 9.8.3 Dimensions extérieures E3h

![](_img/p0132-05.png){width=558px}

**Illustration 61: Vue de face du boîtier E3h**

- 1 Option sectionneur uniquement

<span id="page-133"></span>

![](_img/p0133-03.png){width=68px}

![](_img/p0133-04.png){width=449px}

<span id="page-134"></span>

![](_img/p0134-02.png){width=68px}

### Spécifications

![](_img/p0134-04.png){width=369px}

![](_img/p0134-05.png){width=10px}

**Illustration 63: Vue arrière du boîtier E3h**

![](_img/p0134-07.png){width=253px}

<span id="page-135"></span>

![](_img/p0135-04.png){width=68px}

![](_img/p0135-05.png){width=571px}

![](_img/p0135-06.png){width=474px}

3

**Illustration 64: Terminaison du blindage RFI et dimensions de la plaque d’entrée des câbles pour E3h**

![](_img/p0135-09.png){width=510px}

<span id="page-136"></span>

![](_img/p0136-03.png){width=68px}

## 9.8.4 Dimensions extérieures E4h

![](_img/p0136-05.png){width=643px}

*Illustration 65: Vue de face du boîtier E4h*

<span id="page-137"></span>

![](_img/p0137-03.png){width=68px}

![](_img/p0137-04.png){width=309px}

<span id="page-138"></span>

![](_img/p0138-02.png){width=68px}

### Spécifications

![](_img/p0138-04.png){width=430px}

**Illustration 67: Vue arrière du boîtier E4h**

- 1 Panneau d’accès au radiateur (en option)

<span id="page-139"></span>

![](_img/p0139-02.png){width=68px}

### Spécifications

![](_img/p0139-04.png){width=612px}

![](_img/p0139-06.png){width=510px}

![](_img/p0139-07.png){width=8px}

**Illustration 68: Terminaison du blindage RFI et dimensions de la plaque d’entrée des câbles pour E4h**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1 Terminaison du blindage RFI (de série avec l’option RFI)<br>2 Câble/bride CEM</td><td>3 Plaque d’entrée des câbles</td></tr>
</table>
</div>

<span id="page-140"></span>

![](_img/p0140-02.png){width=68px}

### Spécifications

## 9.9 Débit d’air dans le boîtier

|225 mm (8.9 in)|225 mm (8.9 in)|225 mm (8.9 in)|e30bf699.10|
|---|---|---|---|

**Illustration 69: Débit d’air dans les boîtiers E1h/E2h (gauche) et E3h/E4h (droite)**

|225 mm (8.9 in)|e30bf700.10|
|---|---|

**Illustration 70: Débit d’air à l’aide de kits de refroidissement par l’arrière sur les boîtiers E1h/E2h (gauche) et E3h/E4h (droite)**

## 9.10 Couples de serrage nominaux

Appliquer le couple adéquat pour serrer les fixations aux endroits répertoriés dans le Tableau 51.L’application d’un couple trop faible ou trop élevé lors du serrage d’une connexion électrique entraîne un mauvais raccordement électrique. Pour garantir un couple correct, utiliser une clé dynamométrique.

**Tableau 51: Couples de serrage nominaux**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Emplacement</strong></th><th><strong>Taille de boulon</strong></th><th><strong>Couple [Nm (po-lb)]</strong></th></tr>
<tr><td>Bornes réseau</td><td>M10/M12</td><td>19 (168)/37 (335)</td></tr>
<tr><td>Bornes du moteur</td><td>M10/M12</td><td>19 (168)/37 (335)</td></tr>
</table>
</div>

<span id="page-141"></span>

![](_img/p0141-01.png){width=68px}

### Manuel d’utilisation

### Spécifications

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Emplacement</strong></th><th><strong>Taille de boulon</strong></th><th><strong>Couple [Nm (po-lb)]</strong></th></tr>
<tr><td>Bornes de mise à la terre</td><td>M8/M10</td><td>9,6 (84)/19,1 (169)</td></tr>
<tr><td>Bornes de freinage</td><td>M8</td><td>9,6 (84)</td></tr>
<tr><td>Bornes de répartition de la charge</td><td>M10/M12</td><td>19 (168)/37 (335)</td></tr>
<tr><td>Bornes régén. (boîtiers E1h/E2h)</td><td>M8</td><td>9,6 (84)</td></tr>
<tr><td>Bornes régén. (boîtiers E3h/E4h)</td><td>M10/M12</td><td>19 (168)/37 (335)</td></tr>
<tr><td>Bornes de relais</td><td>–</td><td>0,5 (4)</td></tr>
<tr><td>Protection de porte/panneau</td><td>M5</td><td>2,3 (20)</td></tr>
<tr><td>Plaque d’entrée des câbles</td><td>M5</td><td>2,3 (20)</td></tr>
<tr><td>Panneau d’accès au radiateur</td><td>M5</td><td>2,3 (20)</td></tr>
<tr><td>Cache de communication série</td><td>M5</td><td>2,3 (20)</td></tr>
</table>
</div>

<span id="page-142"></span>

![](_img/p0142-03.png){width=68px}

## 10 Annexe

## 10.1 Conventions

- Les listes numérotées correspondent à des procédures.

- Les listes à puces fournissent d’autres informations et décrivent les illustrations.

- Les textes en italique indiquent :

   - Références croisées

   - Liens

   - Notes de bas de page

   - Nom du paramètre

   - Nom du groupe de paramètres

   - Option de paramètre

- Toutes les dimensions sont en mm (pouces).

## 10.2 Abréviations

**Tableau 52: Abréviations, acronymes et symboles**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terme</strong></th><th><strong>Déﬁnition</strong></th></tr>
<tr><td>°C</td><td>Degrés Celsius</td></tr>
<tr><td>°F</td><td>Degrés Fahrenheit</td></tr>
<tr><td>Ω</td><td>Ohm</td></tr>
<tr><td>CA</td><td>Courant alternatif</td></tr>
<tr><td>AEO</td><td>Optimisation automatique de l’énergie</td></tr>
<tr><td>ACP</td><td>Processeur de contrôle de l’application</td></tr>
<tr><td>AMA</td><td>Adaptation automatique au moteur</td></tr>
<tr><td>AWG</td><td>American Wire Gauge (calibre américain des ﬁls)</td></tr>
<tr><td>CPU</td><td>Unité centrale</td></tr>
<tr><td>CSIV</td><td>Valeurs d’initialisation spéciﬁques au client</td></tr>
<tr><td>TC</td><td>Transformateur de courant</td></tr>
<tr><td>CC</td><td>Courant continu</td></tr>
<tr><td>DVM</td><td>Voltmètre numérique</td></tr>
<tr><td>EEPROM</td><td>Mémoire morte programmable eﬀaçable électriquement</td></tr>
<tr><td>CEM</td><td>Compatibilité électromagnétique</td></tr>
<tr><td>EMI</td><td>Interférences électromagnétiques</td></tr>
<tr><td>ESD</td><td>Décharge électrostatique</td></tr>
<tr><td>ETR</td><td>Relais thermique électronique</td></tr>
<tr><td>fM,N</td><td>Fréquence nominale du moteur</td></tr>
<tr><td>FPC</td><td>Carte de puissance du ventilateur</td></tr>
<tr><td>HF</td><td>Haute fréquence</td></tr>
</table>
</div>

<span id="page-143"></span>

![](_img/p0143-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terme</strong></th><th><strong>Déﬁnition</strong></th></tr>
<tr><td>HVAC</td><td>Chauﬀage, ventilation et climatisation</td></tr>
<tr><td>Hz</td><td>Hertz</td></tr>
<tr><td>ILIM</td><td>Limite de courant</td></tr>
<tr><td>IINV</td><td>Courant de sortie nominal onduleur</td></tr>
<tr><td>IM,N</td><td>Courant nominal du moteur</td></tr>
<tr><td>IVLT,MAX</td><td>Courant de sortie maximal</td></tr>
<tr><td>IVLT,N</td><td>Courant nominal de sortie fourni par le variateur</td></tr>
<tr><td>CEI</td><td>Commission électrotechnique internationale</td></tr>
<tr><td>IGBT</td><td>Transistor bipolaire à grille isolée</td></tr>
<tr><td>E/S</td><td>Entrées/sorties</td></tr>
<tr><td>IP</td><td>Protection contre les inﬁltrations</td></tr>
<tr><td>kHz</td><td>Kilohertz</td></tr>
<tr><td>kW</td><td>Kilowatt</td></tr>
<tr><td>Ld</td><td>Inductance moteur axe d</td></tr>
<tr><td>Lq</td><td>Inductance moteur axe q</td></tr>
<tr><td>LC</td><td>Inductance-condensateur</td></tr>
<tr><td>LCP</td><td>Panneau de commande local</td></tr>
<tr><td>LED</td><td>Diode électroluminescente</td></tr>
<tr><td>LOP</td><td>Boîtier de commande locale</td></tr>
<tr><td>mA</td><td>Milliampère</td></tr>
<tr><td>MCB</td><td>Disjoncteurs miniatures</td></tr>
<tr><td>Disjoncteur</td><td>Disjoncteur à boîtier moulé</td></tr>
<tr><td>MCO</td><td>Option de contrôle du mouvement</td></tr>
<tr><td>MCP</td><td>Processeur de contrôle du moteur</td></tr>
<tr><td>MCT</td><td>Outil de contrôle du mouvement</td></tr>
<tr><td>MDCIC</td><td>Carte d’interface de commande multi-variateurs</td></tr>
<tr><td>mV</td><td>Millivolts</td></tr>
<tr><td>NEMA</td><td>National Electrical Manufacturers Association</td></tr>
<tr><td>NTC</td><td>Coeﬃcient de température négative</td></tr>
<tr><td>PM,N</td><td>Puissance nominale du moteur</td></tr>
<tr><td>PCB</td><td>Carte électronique</td></tr>
<tr><td>PE</td><td>Protection par mise à la terre</td></tr>
</table>
</div>

<span id="page-144"></span>

![](_img/p0144-02.png){width=68px}

### Manuel d’utilisation

|**Terme**|**Définition**|
|---|---|
|PELV|Très basse tension de protection|
|PHF|Filtre harmonique passif|
|PID|Proportionnel intégral dérivé|
|PLC|Contrôleur logique programmable|
|P/N|Référence|
|PROM|Mémoire morte programmable|
|PS|Partie puissance|
|PTC|Coefficient de température positive|
|PWM|Modulation d’impulsions en durée|
|RS|Résistance du stator|
|RAM|Mémoire à accès aléatoire|
|RCD|Relais de protection différentielle|
|Régén.|Bornes régénératives|
|RFI|Interférences de radiofréquence|
|RMS|Valeur efficace (courant électrique alternatif)|
|Tr/min|Tours par minute|
|SCR|Thyristor|
|SMPS|Alimentation en mode de commutation|
|S/N|Numéro de série|
|STO|Safe Torque Off|
|TLIM|Limite de couple|
|UM,N|Tension nominale du moteur|
|V|Volt|
|VVC|Contrôle vectoriel de tension|
|Xh|Réactance principale moteur|

## 10.3 Réglages des paramètres par défaut selon International/Amérique Nord

Le réglage du paramètre 0-03 Réglages régionaux sur [0] International ou [1] Amérique Nord change les réglages par défaut de certains paramètres.

**Tableau 53: Réglages des paramètres par défaut selon International/Amérique Nord**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Valeur du paramètre par défaut : International</strong></th><th><strong>Valeur du paramètre par défaut : Amérique Nord</strong></th></tr>
<tr><td>Paramètre 0-03 Réglages régionaux</td><td>International</td><td>Amérique Nord</td></tr>
<tr><td>Paramètre 0-71 Format date</td><td>JJ-MM-AAAA</td><td>MM/JJ/AAAA</td></tr>
</table>
</div>

<span id="page-145"></span>

![](_img/p0145-02.png){width=68px}

### Manuel d’utilisation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Valeur du paramètre par défaut : International</strong></th><th><strong>Valeur du paramètre par défaut : Amérique Nord</strong></th></tr>
<tr><td>Paramètre 0-72 Format heure</td><td>24 h</td><td>12 h</td></tr>
<tr><td>Paramètre 1-20 Puissance moteur [kW]<strong><sup>(1)</sup></strong></td><td>–</td><td>–</td></tr>
<tr><td>Paramètre 1-21 Puissance moteur [CV]<strong><sup>(2)</sup></strong></td><td>–</td><td>–</td></tr>
<tr><td>Paramètre 1-22 Tension moteur [V]</td><td>230/400/575</td><td>208/460/575</td></tr>
<tr><td>Paramètre 1-23 Fréq. moteur</td><td>50 Hz</td><td>60 Hz</td></tr>
<tr><td>Paramètre 3-03 Réf. max.</td><td>50 Hz</td><td>60 Hz</td></tr>
<tr><td>Paramètre 3-04 Fonction référence</td><td>Somme</td><td>Externe/prédéﬁnie</td></tr>
<tr><td>Paramètre 4-13 Vit.mot., limite supér.<strong><sup>(3)</sup></strong></td><td>1 500 tr/min</td><td>1 800 tr/min</td></tr>
<tr><td>Paramètre 4-14 Vitesse moteur limite haute [Hz]<strong><sup>(4)</sup></strong></td><td>50 Hz</td><td>60 Hz</td></tr>
<tr><td>Paramètre 4-19 Frq.sort.lim.hte</td><td>100 Hz</td><td>120 Hz</td></tr>
<tr><td>Paramètre 4-53 Avertis. vitesse haute</td><td>1 500 tr/min</td><td>1 800 tr/min</td></tr>
<tr><td>Paramètre 5-12 E.digit.born.27</td><td>Lâchage</td><td>Verrouillage sécu.</td></tr>
<tr><td>Paramètre 5-40 Fonction relais</td><td>Alarme</td><td>Pas d’alarme</td></tr>
<tr><td>Paramètre 6-15 Val.ret./Réf.haut.born. 53</td><td>50 Hz</td><td>60 Hz</td></tr>
<tr><td>Paramètre 6-50 S.born.42</td><td>Speed 0-HighLim (Vit. 0-lim. sup.)</td><td>Vit. 4-20 mA</td></tr>
<tr><td>Paramètre 14-20 Mode reset</td><td>Reset manuel</td><td>Reset auto. inﬁni</td></tr>
<tr><td>Paramètre 22-85 Speed at Design Point (RPM) (Vit pt de fonctionne-ment (tr/min))</td><td>1 500 tr/min</td><td>1 800 tr/min</td></tr>
<tr><td>Paramètre 22-86 Speed at Design Point (Hz) (Vit pt de fonctionnement (Hz))</td><td>50 Hz</td><td>60 Hz</td></tr>
<tr><td>Paramètre 24-04 Fire Mode Max Reference (Réf. max. mode incendie)</td><td>50 Hz</td><td>60 Hz</td></tr>
</table>
</div>

> **1** uniquement visible lorsque le paramètre 0-03 Réglages régionaux est réglé sur [0] International.

> **2** uniquement visible lorsque le paramètre 0-03 Réglages régionaux est réglé sur [1] Amérique Nord.

> **3** uniquement visible lorsque le paramètre 0-02 Unité vit. mot. est réglé sur [0] Tr/min.

> **4** uniquement visible lorsque le paramètre 0-02 Unité vit. mot. est réglé sur [1] Tr/min.

<span id="page-146"></span>

<span id="page-147"></span>

<span id="page-148"></span>

<span id="page-149"></span>

<span id="page-150"></span>
