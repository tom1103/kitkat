# 5 Exemples d’applications

## 5.1 Données SISTEMA

SISTEMA (Safety Integrity Software Tool for the Evaluation of Machine Applications, outil logiciel d’intégrité de la sécurité pour évaluer les applications machines) est un outil logiciel fournissant une assistance complète aux développeurs et aux testeurs de commandes de machine liées à la sécurité, pour l’évaluation de la sécurité conformément à la norme ISO 13849-1.

Les données de sécurité fonctionnelles sont disponibles via une bibliothèque de données à utiliser conjointement avec l’outil de calcul SISTEMA développé par l’IFA (Institute for Occupational Safety and Health of the German Social Accident Insurance), de même que les données de calcul manuel. Le SISTEMA est disponible en téléchargement [gratuit sur www.danfoss.com/en/service-and-support/](http://www.danfoss.com/en/service-and-support/downloads/dds/sistema-safety-integrity-software-tool/#overview) [downloads/dds/sistema-safety-integrity-software-tool/](http://www.danfoss.com/en/service-and-support/downloads/dds/sistema-safety-integrity-software-tool/#overview) [#overview.](http://www.danfoss.com/en/service-and-support/downloads/dds/sistema-safety-integrity-software-tool/#overview)

## 5.2 Arrêt d’urgence du variateur de fréquence avec Safe Torque Off – Catégorie 1, PL c, SIL 1

L’Illustration 5.1 montre un exemple d’application d’arrêt d’urgence avec Safe Torque Off – Catégorie 1, PL c, SIL 1.

![](_img/p0014-09.png){width=313px}

*Tableau D.4 pour plus d’informations.*

**Illustration 5.1 Arrêt d’urgence avec Safe Torque Off – Catégorie 1, PL c, SIL 1**

### Fonction de sécurité

En cas d’urgence, le dispositif d’arrêt d’urgence est activé. La fonction Safe Torque Off (STO) du variateur de fréquence est activée. Après une commande d’arrêt ou d’arrêt d’urgence, le variateur de fréquence est arrêté.

### Caractéristiques de conception

- Le circuit peut être utilisé jusqu’à la catégorie 1, PL c (ISO 13849-1) ou SIL 1 (EN 62061 et CEI 61508).

- La fonction Safe Torque Off (STO) est activée par l’intermédiaire d’un contact de commutateur à fonctionnement positif 1 NF (conformément à CEI 60947-1, CEI 60947-5-1 et CEI 60947-5-5).

- Pour PL c, l’ensemble des fonctions de sécurité doit être calculé (MTTFd).

- Utiliser les principes de sécurité de base.

- Le dispositif utilisé pour activer la fonction Safe Torque Off (STO) doit convenir à la catégorie, au PL ou au SIL sélectionné.

Lors de la mise en œuvre de l’arrêt d’urgence, prêter attention aux points suivants :

- Toutes les normes non liées à la sécurité doivent être respectées pour l’application et ses composants.

- Le concepteur de l’application est chargé de sélectionner les composants adaptés.

- Le câble indiqué en gras sur l’Illustration 5.1 doit être protégé contre les courts-circuits conformément à la norme ISO 13849-2 tableau D.4.

- Pour satisfaire au PL c, il est nécessaire de calculer MTTFd et DC pour l’ensemble de la fonction de sécurité.

- La valeur B10d du dispositif d’arrêt d’urgence doit être connue. Elle doit être assez élevée pour satisfaire au PL c correspondant à MTTFd.

### Mise en œuvre dans SISTEMA à l’aide de la bibliothèque Danfoss VLT<sup>®</sup>

Par exemple, utiliser le sous-système « VLT<sup>®</sup> AutomationDrive FC 302/FCD 302 Safe Torque Off (Terminal 37) ». Il n’est pas nécessaire de modifier tous les paramètres définis dans la bibliothèque.

![](_img/p0014-27.png){width=295px}

<span id="page-15"></span>

- 5.3 Arrêt d’urgence du variateur de fréquence avec Safe Torque Off à l’aide d’un relais de sécurité – Catégorie 3, PL d, SIL 2

L’Illustration 5.3 montre un exemple d’application d’arrêt d’urgence avec Safe Torque Off à l’aide d’un relais de sécurité – Catégorie 3, PL c, SIL 2

![](_img/p0015-05.png){width=306px}

- 1 Relais de sécurité (catégorie 3, PL d ou SIL 2)

- 2 Bouton d’arrêt d’urgence

- 3 Bouton Reset

- 4 Câble protégé contre les courts-circuits (s’il n’est pas installé dans l’armoire IP54). Voir la norme ISO 13849-2 Tableau D.4 pour plus d’informations.

**Illustration 5.3 Exemple d’installation permettant d’obtenir une catégorie d’arrêt 0 (EN 60204-1) avec catégorie de sécurité 3/PL « d » (ISO 13849-1) ou SIL 2 (EN 62061 et CEI 61508).**

### Fonction de sécurité

En cas d’urgence, le dispositif d’arrêt d’urgence est activé. La fonction Safe Torque Off (STO) du variateur de fréquence est activée. Après une commande d’arrêt ou d’arrêt d’urgence, le variateur de fréquence est arrêté.

### Caractéristiques de conception

- Le circuit peut être utilisé jusqu’à la catégorie 3, PL d (ISO 13849-1) ou SIL 2 (EN 62061 et CEI 61508).

- Pour PL d, l’ensemble des fonctions de sécurité doit être calculé (MTTFd).

- Utiliser les principes de sécurité de base.

- Le dispositif utilisé pour activer la fonction Safe Torque Off (STO) et le relais de sécurité doit convenir à la catégorie, au PL et au SIL sélectionnés.

Lors de la mise en œuvre de l’arrêt d’urgence, prêter

attention aux points suivants :

- Toutes les normes non liées à la sécurité doivent être respectées pour l’application et ses composants.

- Le concepteur de l’application est chargé de sélectionner les composants adaptés.

- Le câble indiqué en gras sur l’Illustration 5.3 doit être protégé contre les courts-circuits conformément à la norme ISO 13849-2 tableau D.4.

- Pour satisfaire au PL d, il est nécessaire de calculer MTTFd et DC pour l’ensemble de la fonction de sécurité.

Cette configuration peut être utilisée avec un dispositif de commutation positive double. Selon le relais de sécurité, il est aussi possible de raccorder plusieurs dispositifs d’activation à une fonction Safe Torque Off (STO).

**Mise en œuvre dans SISTEMA à l’aide de la bibliothèque Danfoss VLT**<sup>®</sup>

Par exemple, utiliser le sous-système « VLT<sup>®</sup> AutomationDrive FC 302/FCD 302 Safe Torque Off (Terminal 37) ». Il n’est pas nécessaire de modifier tous les paramètres définis dans la bibliothèque.

![](_img/p0015-27.png){width=306px}

<span id="page-16"></span>

- 5.4 Arrêt d’urgence du variateur de fréquence avec Safe Torque Off, relais de sécurité et contacteur de sortie – Catégorie 4, PL e, SIL 3

L’Illustration 5.5 montre un exemple d’application d’un arrêt d’urgence du variateur de fréquence avec Safe Torque Off, relais de sécurité et contacteur de sortie – Catégorie 4, PL e, SIL 3.

![](_img/p0016-05.png){width=313px}

*Tableau D.4 pour plus d’informations.*

**Illustration 5.5 Variateur de fréquence avec Safe Torque Off, relais de sécurité et contacteur de sortie – Catégorie 4, PL e, SIL 3**

### Fonction de sécurité

En cas d’urgence, le dispositif d’arrêt d’urgence est activé. La fonction Safe Torque Off (STO) du variateur de fréquence est activée. Après une commande d’arrêt ou d’arrêt d’urgence, le variateur de fréquence est arrêté.

être contrôlé par un contact auxiliaire guidé, indiqué par K1 sur l’Illustration 5.5.

### Caractéristiques de conception

- Le circuit peut être utilisé jusqu’à la catégorie 4 et PL e.

- Pour PL e, l’ensemble des fonctions de sécurité doit être calculé (MTTFd).

- Utiliser les principes de sécurité de base.

- Le dispositif utilisé pour activer la fonction Safe Torque Off (STO) et le relais de sécurité doit convenir à la catégorie, au PL ou au SIL sélectionné.

Lors de la mise en œuvre de l’arrêt d’urgence, prêter attention aux points suivants :

- Toutes les normes non liées à la sécurité doivent être respectées pour l’application et ses composants.

- Le concepteur de l’application est chargé de sélectionner les composants adaptés.

- Le câble indiqué en gras sur l’Illustration 5.5 doit être protégé contre les courts-circuits conformément à la norme ISO 13849-2 tableau D.4.

- Pour satisfaire au PL e, il est nécessaire de calculer MTTFd et DC pour l’ensemble de la fonction de sécurité.

Cette configuration peut être utilisée avec un dispositif de commutation positive double.

### Mise en œuvre dans SISTEMA à l’aide de la bibliothèque Danfoss VLT<sup>®</sup>

Par exemple, utiliser le bloc « VLT<sup>®</sup> AutomationDrive FC 302 (Terminal 37) ». Il n’est pas nécessaire de modifier tous les paramètres définis dans la bibliothèque.

![](_img/p0016-23.png){width=306px}

Lorsque le système de contrôle de la sécurité doit être conforme à PL e (ISO 13849-1) ou SIL 3 (EN 62061 et CEI 61508), la fonction STO nécessite un arrêt à deux voies. Une voie peut être mise en œuvre par l’entrée STO sur le variateur de fréquence et l’autre par un contacteur qui peut être raccordé à l’entrée du variateur de fréquence ou à des circuits de puissance de sortie. Le contacteur doit

<span id="page-17"></span>

## 5.5 Arrêt d’urgence de plusieurs variateurs de fréquence – Catégorie 3, PL d, SIL 2

L’Illustration 5.7 montre un exemple d’application d’un arrêt d’urgence de plusieurs variateurs de fréquence – Catégorie 3, PL d, SIL 2.

![](_img/p0017-05.png){width=644px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Relais de sécurité (catégorie 3, PL d ou SIL 2)</td></tr>
<tr><td>2</td><td>Bouton d’arrêt d’urgence</td></tr>
<tr><td>3</td><td>Bouton Reset</td></tr>
<tr><td>4</td><td>Câble protégé contre les courts-circuits (s’il n’est pas installé dans l’armoire IP54). Voir la norme ISO 13849-2 Tableau D.4 pour plus d’informations.</td></tr>
</table>
</div>

**Illustration 5.7 Arrêt d’urgence de plusieurs variateurs de fréquence – Catégorie 3, PL d, SIL 2**

### Fonction de sécurité

En cas d’urgence, le dispositif d’arrêt d’urgence est activé. La fonction Safe Torque Off (STO) du variateur de fréquence est activée. Après une commande d’arrêt ou d’arrêt d’urgence, le variateur de fréquence est arrêté.

Les entrées STO peuvent être connectées directement ensemble, s’il est nécessaire de commander plusieurs variateurs de fréquence sur la même ligne de commande.

La connexion d’entrées ensemble augmente la probabilité d’un défaut en matière de sécurité, car un défaut dans un variateur peut entraîner la désactivation de tous les variateurs de fréquence. La probabilité de défaut est si faible, de l’ordre de 1 x 10<sup>-10</sup> par heure, que le résultat éventuel reste cependant toujours conforme aux exigences SIL 2 pour un nombre réaliste de variateurs de fréquence. Il est recommandé de ne pas connecter plus de 20 entrées en parallèle.

**AVIS!**

**En cas d’utilisation de l’alimentation interne 24 V CC (borne 12), le nombre d’entrées parallèles (borne 37) est limité à 3, sans quoi la puissance de sortie disponible serait dépassée.**

<span id="page-18"></span>

### Caractéristiques de conception

- Le circuit peut être utilisé jusqu’à la catégorie 3, PL d ou SIL 2.

- Pour PL d, l’ensemble des fonctions de sécurité doit être calculé (MTTFd).

- Utiliser les principes de sécurité de base.

- Le dispositif utilisé pour activer la fonction Safe Torque Off (STO) et le relais de sécurité doit convenir à la catégorie, au PL ou au SIL sélectionné.

Lors de la mise en œuvre de l’arrêt d’urgence, prêter attention aux points suivants :

- Toutes les normes non liées à la sécurité doivent être respectées pour l’application et ses composants.

- Le concepteur de l’application est chargé de sélectionner les composants adaptés.

- Le câble indiqué en gras sur l’Illustration 5.7 doit être protégé contre les courts-circuits conformément à la norme ISO 13849-2 tableau D.4.

- Pour satisfaire au PL d, il est nécessaire de calculer MTTFd et DC pour l’ensemble de la fonction de sécurité.

Cette configuration peut être utilisée avec un dispositif de commutation positive double. Selon le relais de sécurité, il est aussi possible de raccorder plusieurs dispositifs d’activation à une fonction Safe Torque Off.

**Mise en œuvre dans SISTEMA à l’aide de la bibliothèque Danfoss VLT**<sup>®</sup>

Par exemple, utiliser le sous-système « VLT<sup>®</sup> AutomationDrive FC 302/FCD 302 Safe Torque Off (Terminal 37) ». Il n’est pas nécessaire de modifier tous les paramètres définis dans la bibliothèque. Le sous-système doit être mis en fonction de sécurité dès que plusieurs variateurs de fréquence sont présents sur la seule ligne STO.

![](_img/p0018-16.png){width=631px}

**Illustration 5.8 Schéma fonctionnel lié à la sécurité**

<span id="page-19"></span>
