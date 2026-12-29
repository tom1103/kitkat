# 2 Sécurité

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

Les produits ne peuvent être assemblés, installés, programmés, mis en service, entretenus et mis hors service que par des personnes aux compétences éprouvées. Les personnes aux compétences éprouvées :

- sont des ingénieurs électriciens qualifiés ou des personnes ayant été formées par des ingénieurs électriciens qualifiés et possédant l’expérience adéquate pour exploiter des dispositifs, des systèmes, une installation ou des machines conformément aux normes générales et aux directives relatives à la technologie de sécurité ;

- maîtrisent les réglementations de base concernant la santé et la sécurité, et la prévention des accidents ;

- ont lu et compris les consignes de sécurité fournies dans ce manuel et les instructions données dans le manuel d’utilisation du variateur ;

- ont une bonne connaissance des normes générales et spécialisées applicables à l’application spécifique.

## 2.3 Responsabilités des utilisateurs de PDS (SR)

Dans la norme EN ISO 12100, l’évaluation du risque est définie comme un processus global comprenant une analyse et une évaluation du risque.

#### Procédure

**1.** Effectuer une analyse des risques et des dangers de l’application, conformément à la norme EN ISO 12100.

**2.** Identifier les fonctions de sécurité nécessaires et attribuer le SIL ou le PLr à chacune des fonctions.

**3.** Identifier d’autres sous-systèmes et valider les signaux et les ordres en provenance de ceux-ci.

**4.** Concevoir des systèmes de commande liés à la sécurité et appropriés (matériel, logiciel, paramétrage, etc.).

## 2.4 Mesures de protection

- Les systèmes de sécurité peuvent être installés et mis en service par un personnel qualifié et compétent uniquement.

- Installer le variateur dans une armoire IP54 selon la norme CEI 60529 ou dans un environnement équivalent. Dans des applications spéciales, une classe de protection IP supérieure peut être nécessaire.

- Le câble situé entre l’option de sécurité et le dispositif de sécurité externe doit être protégé contre les courts-circuits conformément à la norme ISO 13849-2 tableau D.5. Si des forces externes influencent l’axe du moteur (p. ex. charges suspendues), des mesures supplémentaires (p. ex. frein de maintien de sécurité) sont nécessaires pour éliminer tout danger.

<span id="page-14"></span>

![](_img/p0014-03.png){width=68px}

## 2.5 Précautions de sécurité

## A V E R T I S S E M E N T

#### HAUTE TENSION

Les variateurs de fréquence contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation de réseau CA, à l’alimentation

CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

- L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

## A V E R T I S S E M E N T

#### DÉMARRAGE IMPRÉVU

Lorsque le variateur est relié au réseau CA, à l’alimentation CC ou à la répartition de la charge, le moteur peut démarrer à tout moment, ce qui peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré en actionnant un commutateur externe, un ordre du bus de terrain, un signal de référence d’entrée à partir du LCP ou du LOP, par commande à distance à l’aide du logiciel de programmation MCT 10 ou suite à la suppression d’une condition de panne.

- Appuyer sur [Off] sur le LCP avant de programmer les paramètres.

- Débrancher le variateur du réseau si la sécurité des personnes l’exige, afin d’éviter un démarrage imprévu du moteur.

- Vérifier que le variateur, le moteur et tout équipement entraîné soient prêts à fonctionner.

## A V E R T I S S E M E N T

#### TEMPS DE DÉCHARGE

Le variateur contient des condensateurs dans le circuit intermédiaire qui peuvent rester chargés même lorsque le variateur n’est pas alimenté. Une haute tension peut être présente même lorsque les voyants d’avertissement sont éteints.

Le non-respect du temps d’attente spécifié après la mise hors tension avant un entretien ou une réparation peut entraîner le décès ou des blessures graves.

- Arrêter le moteur.

- Déconnecter le réseau CA, les moteurs à magnétisation permanente et les alimentations à distance du circuit intermédiaire, y compris les batteries de secours, les alimentations sans interruption et les connexions du circuit intermédiaire à d’autres variateurs.

- Attendre que les condensateurs soient complètement déchargés. Le temps d’attente minimal est spécifié dans le tableau Temps de décharge et est également indiqué sur la plaque signalétique située sur le dessus du variateur.

- Avant tout entretien ou toute réparation, utiliser un vérificateur d’absence de tension approprié pour s’assurer que les condensateurs sont complètement déchargés.

**Tableau 2: Temps de décharge, VLT® AutomationDrive FC 302**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension [V]</strong></th><th colspan="6"><strong>Temps d’attente minimum (minutes)</strong></th></tr>
<tr><td></td><td><strong>4</strong></td><td><strong>7</strong></td><td><strong>15</strong></td><td><strong>20</strong></td><td><strong>30</strong></td><td><strong>40</strong></td></tr>
<tr><td>200–240</td><td>0,25–3,7 kW (0,34–5 HP)</td><td>–</td><td>5,5–37 kW (7,5– 50 HP)</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>380–500</td><td>0,25–7,5 kW (0,34–10 HP)</td><td>–</td><td>11–75 kW (15– 100 HP)</td><td>90–200 kW (150– 350 HP)</td><td>250–500 kW (450–750 HP)</td><td>250–800 kW (450– 1350 HP) 315–500 (500–750 HP)</td></tr>
<tr><td>400</td><td>–</td><td>–</td><td>–</td><td>90–315 kW (125– 450 HP)</td><td>–</td><td>–</td></tr>
<tr><td>500</td><td>–</td><td>–</td><td>–</td><td>110–355 kW (150– 450 HP)</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-15"></span>

![](_img/p0015-02.png){width=68px}

### Guide d'installation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension [V]</strong></th><th colspan="6"><strong>Temps d’attente minimum (minutes)</strong></th></tr>
<tr><td>525</td><td>–</td><td>–</td><td>–</td><td>55–315 kW (75– 400 HP)</td><td>–</td><td>–</td></tr>
<tr><td>525–600</td><td>0,75–7,5 kW (1–10 HP)</td><td>–</td><td>11–75 kW (15– 100 HP)</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>525–690</td><td>–</td><td>1,5–7,5 kW (2–10 HP)</td><td>11–75 kW (15– 100 HP)</td><td>37–315 kW (50– 450 HP)</td><td>355–1 200 kW (450–1 550 HP)</td><td>355–2 000 kW (450–2 050 HP) 355–710 kW (400– 950 HP)</td></tr>
<tr><td>690</td><td>–</td><td>–</td><td>–</td><td>55–315 kW (75– 400 HP)</td><td>–</td><td>–</td></tr>
</table>
</div>

**Tableau 3: Temps de décharge, VLT® Decentral Drive FCD 302**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tension [V]</strong></th><th colspan="3"><strong>Temps d’attente minimum (minutes)</strong></th></tr>
<tr><td></td><td><strong>4</strong></td><td><strong>7</strong></td><td><strong>15</strong></td></tr>
<tr><td>200–240</td><td>0,25–3,7 kW (0,34–5,0 HP)</td><td>–</td><td>5,5–37 kW (7,5–50 HP)</td></tr>
<tr><td>380–500</td><td>0,25–7,5 kW (0,34–10 HP)</td><td>–</td><td>11–75 kW (15–100 HP)</td></tr>
<tr><td>525–600</td><td>0,75–7,5 kW (1,0–10 HP)</td><td>–</td><td>11–75 kW (15–100 HP)</td></tr>
<tr><td>525–690</td><td>–</td><td>1,5–7,5 kW (2,0–10 HP)</td><td>11–75 kW (15–100 HP)</td></tr>
</table>
</div>

## A V E R T I S S E M E N T

#### MOUVEMENT IMPRÉVU

Lorsque des forces externes agissent sur le moteur, un mouvement involontaire lié à la gravité par exemple peut provoquer un danger. Si aucune mesure supplémentaire de protection contre les chutes n’est prise, cela peut entraîner le décès ou des blessures graves.

- Équiper le moteur de mesures de protection contre les chutes, par exemple de freins mécaniques supplémentaires.

## A V E R T I S S E M E N T

#### ARRÊT D’URGENCE

La fonction STO ne suffit pas à mettre en œuvre la fonction d’arrêt d’urgence telle qu’elle est définie par la norme EN 60204-1. Le fait de ne pas utiliser correctement la fonction d’arrêt d’urgence peut entraîner le décès ou des blessures graves.

- Garantir une isolation sécurisée de l’électricité, en installant par exemple un contacteur d’arrêt d’urgence pour couper l’alimentation réseau.

## A T T E N T I O N

L’opérateur ou l’installateur électrique a pour responsabilité de veiller à une mise à la terre correcte et à la conformité aux réglementations de sécurité locales et nationales en vigueur.

<span id="page-16"></span>

![](_img/p0016-03.png){width=68px}

## 2.6 Évaluation des risques

## R E M A R Q U E

L’option de sécurité est destinée à faire partie du système de commande relatif à la sécurité d’une machine. Avant l’installation, évaluer les risques afin de déterminer si les spécifications de cette option de sécurité conviennent à toutes les caractéristiques environnementales et opérationnelles prévisibles du système sur lequel l’option va être installée.

L’utilisateur du système est chargé :

- de la configuration, du choix du niveau de sécurité et de la validation de tous les actionneurs connectés au système ;

- de la réalisation d’une évaluation des risques au niveau du système et de la réévaluation de ce système chaque fois qu’il subit une modification ;

- de l’homologation (telle que requise pour l’application) du système pour le niveau de sécurité requis ;

- de la gestion du projet et des essais de validité ;

- de la programmation du logiciel d’application et de la configuration de l’option de sécurité selon les informations fournies dans ce manuel ;

- de l’accès au système de commande ;

- de l’accès à la personnalisation de l’option de sécurité (changements de configuration) ;

- de l’analyse de tous les réglages de configuration et de la sélection du réglage adéquat pour atteindre le niveau de sécurité requis.

### 2.6.1 Validation du niveau de performance

S’assurer que le niveau de performance requis PLr, déterminé lors de l’évaluation des risques, est atteint par le système sélectionné pour chacune des sous-fonctions de sécurité utilisées. Vérifier le calcul à l’aide de l’outil logiciel SISTEMA de l’IFA (institut allemand de la sécurité et la santé au travail). Danfoss met à disposition une bibliothèque de composants pouvant servir au calcul. Danfoss offre les services correspondants pour faciliter la vérification du système par calcul. La bibliothèque peut être téléchargée sur[www.dguv.de.](https://www.dguv.de/ifa/praxishilfen/practical-solutions-machine-safety/software-sistema/index.jsp)

En cas de recours à une autre méthode de validation du niveau de performance, utiliser les valeurs de sécurité caractéristiques spécifiées.

<span id="page-17"></span>

![](_img/p0017-03.png){width=68px}
