# 6.8 Sécurité fonctionnelle (indice de menu 7)

## 6.8.1 Vue d’ensemble de la sécurité fonctionnelle

**REMARQUE**

Sélectionner et appliquer correctement les composants du système de contrôle de la sécurité pour obtenir le niveau requis de sécurité fonctionnelle. Avant d’intégrer et d’utiliser la STO dans une installation, procéder à une analyse approfondie des risques de l’installation afin de déterminer si la fonctionnalité STO et les niveaux de sécurité sont appropriés et suffisants.

Ce groupe de paramètres contient des paramètres indépendants de la sécurité. Ils sont utilisés pour configurer le comportement du variateur après un événement de sécurité fonctionnelle (par exemple, STO). Se reporter au Manuel d’utilisation de la sécurité fonctionnelle pour plus d’informations.

## 6.8.2 État (indice de menu 7.1)

#### P 7.1.1 Mot d’état de sécurité fonctionnelle

Affiche le mot d’état de la sécurité fonctionnelle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4024</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>WORD</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

## 6.8.3 Réglages de base (indice de menu 7.2)

#### P 7.2.1 Entrée d’acquittement de démarrage

Sélectionner l’entrée pour acquitter un démarrage sécurisé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9922</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 7.2.2 Entrée d’acquittement de panne E/S

Sélectionner l’entrée pour acquitter une panne d’E/S de sécurité.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9921</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../_img/p0282-21.png){width=701px}

<span id="page-283"></span>

## 6.8.4 Safe Torque Off (STO)

La fonction Safe Torque Off (STO) est un composant du système de contrôle de la sécurité. La fonction STO empêche l’unité de générer la puissance requise pour faire tourner le moteur. Les variateurs iC7 sont disponibles avec :

- Safe Torque Off (STO) selon la norme EN CEI 61800-5-2.

- Catégorie d’arrêt 0 selon la norme EN 60204-1.

#### Activation de la fonction STO

La fonction STO est activée par suppression des tensions au niveau des entrées STO du variateur. En raccordant le variateur de fréquence à des dispositifs de sécurité externes fournissant une temporisation de sécurité, une installation d’arrêt de sécurité 1 peut être obtenue. Les dispositifs de sécurité externes doivent être conformes à la Cat./au niveau PL ou SIL requis(e) lorsqu’ils sont connectés aux entrées STO.

Selon les réglages par défaut, le variateur émet un défaut, disjoncte l’unité et met le moteur en roue libre lorsque la fonction STO est activée. Un redémarrage manuel est nécessaire pour poursuivre le fonctionnement. Utiliser la fonction STO pour arrêter le variateur lorsqu’une fonction de sécurité est requise. En mode d’exploitation normal lorsque la fonction STO n’est pas nécessaire, utiliser plutôt la fonction d’arrêt habituelle.

## 6.8.5 STO (indice de menu 7.3)

#### P 7.3.1 Réaction STO (Arrêt sécurisé du couple)

Sélectionner la réaction et le comportement au redémarrage du variateur lorsque la fonction Arrêt sécurisé du couple (STO) est activée. Dans tous les cas, le moteur tournera en roue libre et un redémarrage involontaire est empêché pendant la demande STO.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>14 (Défaut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9910</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>15</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>14</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

#### P 7.3.2 Sortie STO (Arrêt sécurisé du couple)

Sélectionner une sortie pour signaler l’activation de la fonction STO.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9911</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 7.3.3 Entrée acquittement STO

Sélectionner l’entrée d’acquittement STO (Arrêt sécurisé du couple).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-284"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>9920</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.8.6 Arrêt de la fonction STO et reprise du fonctionnement normal

**1.** Appliquer à nouveau l’alimentation 24 V CC aux entrées de sécurité.

**2.** Envoyer un signal de reset (via le bus de terrain, l’E/S numérique ou le panneau de commande).

Régler la fonction STO sur redémarrage automatique en réglant la valeur du paramètre 7.3.1 Safe Torque Off Response de la valeur par défaut Fault (reset manuel) à la valeur Warning (réarmement automatique). Le réarmement automatique signifie que la fonction STO prend fin et que le fonctionnement normal reprend dès que l’alimentation 24 V CC est appliquée aux entrées STO. Aucun signal de reset n’est requis.

## 6.8.7 SS1 (indice de menu 7.4)

#### P 7.4.1 Réponse arrêt de sécurité 1

Sélectionner la réponse en cas d’événement Arrêt de sécurité 1 (uniquement disponible avec le module de sécurité).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Pas de réponse)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9901</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de réponse</td><td>Le variateur détecte que l’arrêt sécurisé est activé, mais il dépend d’une action externe pour s’arrêter. Si aucune action n’est entreprise, un défaut est généré.</td></tr>
<tr><td>1</td><td>Arrêt avec rampe de sécurité</td><td>Le variateur détecte l’activation de l’arrêt de sécurité et décélère en utilisant la rampe configurée. En cas d’échec, un défaut est généré.</td></tr>
</table>
</div>

#### P 7.4.3 Rampe de décélération sécurisée

Configurer la rampe de décélération en cas d’événement d’arrêt de sécurité (uniquement disponible avec le module de sécurité).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9900</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
