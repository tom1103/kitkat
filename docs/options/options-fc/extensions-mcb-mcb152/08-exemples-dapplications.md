# 8 Exemples d’applications

## 8.1 Raccordement des entrées digitales de sécurité

Cette section contient des exemples de raccordement de l’entrée digitale de sécurité intégrée conforme aux normes EN ISO 13849-1 et EN CEI 62061. Les exemples s’appliquent dans les cas où tous les composants sont installés dans une armoire de commande.

![](_img/p0051-07.png){width=637px}

*Illustration 14: Raccordement d’un capteur, d’un bouton-poussoir ou d’un interrupteur de fin de course*

*Illustration 15: Raccordement d’un capteur électronique, p. ex. barrière immatérielle de sécurité*

**Illustration 16: Raccordement d’un capteur 1 NO/1 NF, p. ex. interrupteur magnétique**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A Actionneur<br>B Contacteur</td><td>C Variateur</td></tr>
</table>
</div>

<span id="page-52"></span>

![](_img/p0052-03.png){width=68px}

Raccordement d’un module de sortie digitale

![](_img/p0052-05.png){width=308px}

**Illustration 17: Raccordement d’un module de sortie digitale, p. ex. PLC de sécurité**

A PLC de sécurité C GND B Sortie de sécurité D Variateur

## R E M A R Q U E

Le niveau de sécurité est déclassé lorsque les entrées sont utilisées à une voie uniquement.

Raccordement d’un capteur, p. ex. bouton-poussoir d’arrêt d’urgence à une voie

![](_img/p0052-11.png){width=316px}

**Illustration 18: Raccordement d’un capteur, p. ex. bouton-poussoir champignon d’arrêt d’urgence à une voie ou interrupteur de fin de course**

## R E M A R Q U E

Tous les équipements utilisés doivent convenir à la catégorie sélectionnée (PL ou SIL).

## R E M A R Q U E

L’utilisation d’un interrupteur d’arrêt d’urgence à une voie n’offre aucune redondance d’entrée et aucune possibilité pour l’option de sécurité de surveiller les courts-circuits en entrée. Les interrupteurs d’arrêt d’urgence à une voie utilisés avec une option de sécurité conviennent uniquement aux applications de catégorie 2, PL c ou SIL1 selon la norme EN ISO 13849-1.

Lorsqu’un interrupteur d’arrêt d’urgence à une voie est utilisé, prévoir une protection contre les modes de panne pouvant entraîner une condition dangereuse. Un exemple de condition dangereuse serait la panne du contact suite à un court-circuit. Il faut utiliser un interrupteur à manœuvre positive d’ouverture afin de réduire la possibilité de défaut d’ouverture de l’interrupteur. Une panne de court-circuit entraîne la perte de la fonction de commutation. Cette panne peut provenir d’un court-circuit entre les contacts de l’interrupteur, d’un court-circuit entre les fils raccordant l’interrupteur à l’option de sécurité ou d’un court-circuit avec une source secondaire d’alimentation. Pour réduire ces risques, séparer physiquement les fils les uns des autres et des autres sources d’alimentation (p. ex. dans des conduits distincts). D’après la définition de la norme européenne EN ISO 13849-1, un interrupteur d’arrêt d’urgence à une voie peut être utilisé dans des applications où le PL c ou inférieur (b ou a) a été déterminé au moyen d’une procédure d’évaluation des risques.

<span id="page-53"></span>

![](_img/p0053-02.png){width=68px}

### Guide d'installation

#### Variateurs multiples connectés en guirlande

![](_img/p0053-05.png){width=300px}

**Illustration 19: Exemple de variateurs multiples connectés en guirlande**

Il est possible de connecter jusqu’à trois variateurs en guirlande. La longueur de câble totale ne doit pas dépasser 30 m (98,4 pi).

<span id="page-54"></span>

![](_img/p0054-03.png){width=68px}
