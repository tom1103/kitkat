# 6.6.9.6 Gel de référence (indice de menu 5.8.5)

Cette fonction permet de geler la référence active via une entrée digitale à la fréquence de sortie réelle et d’augmenter/diminuer la référence via 2 autres entrées digitales. De plus, il est possible de configurer des temps de rampe, des temporisations et des paliers de vitesse indépendants.

Lorsque la fonction de gel de référence est activée, la référence est gelée sur la sortie réelle. Si cette référence se situe en dehors de la plage de vitesse autorisée, la référence gelée est réglée sur la vitesse limite la plus proche. Après le démarrage ou après un cycle de marche/arrêt du variateur, la référence de la fonction gel est réglée soit sur la dernière référence gelée, soit sur la vitesse minimale du variateur. Voir le paramètre 5.8.5.7 Freeze Initialization.

Lorsque la vitesse limite supérieure ou inférieure du variateur est atteinte, la référence gelée n’est plus augmentée ou diminuée dans le sens limité. Si le variateur est configuré pour les deux sens de rotation et qu’une vitesse minimale a été définie, la référence contourne la zone entre la vitesse minimale positive et négative tandis que les fonctions Freeze Up ou Freeze Down sont utilisées.

<span id="page-197"></span>

![](../../../_img/p0197-02.png){width=684px}

**Illustration 67: Exemple de gel de référence**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>1</strong></td><td>Temps de rampe gel progressif haut/bas</td><td><strong>2</strong></td><td>Retard de rampe gel progressif haut/bas</td></tr>
<tr><td><strong>3</strong></td><td>Gel delta progressif haut/bas</td><td></td><td></td></tr>
</table>
</div>

## P 5.8.5.1 Entrée gel de référence

Sélectionner l’entrée digitale pour geler la référence. La fonction Gel de référence sert à contrôler la référence de vitesse avec 2 entrées digitales, l’une augmentant la référence et l’autre diminuant la référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1000</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.5.2 Entrée augmentation gel de référence

Sélectionner l’entrée digitale permettant d’augmenter la référence lorsque le gel de référence est actif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1001</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.5.3 Entrée diminution gel de référence

Sélectionner l’entrée digitale permettant de diminuer la référence lorsque le gel de référence est actif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1002</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.5.4 Temps de rampe gel de référence

Configurer le temps de rampe pour augmenter/diminuer la référence lorsque le gel de référence est actif.

<span id="page-198"></span>

### Description des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1003</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.5.5 Retard de rampe gel de référence

Configurer la temporisation avant la rampe de la référence lorsque le gel de référence est actif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 3600)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1004</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UDINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.5.6 Pas gel de référence

Configurer le pas de référence pour augmenter/diminuer la référence lorsque le gel de référence est actif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1005</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## P 5.8.5.7 Initialisation du gel de référence

Active l’initialisation du gel de référence. Si cette option est activée, la référence gelée est initialisée à la vitesse minimale après le démarrage ou après l’application d’un signal de démarrage. Si cette option est désactivée, la dernière valeur est utilisée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1006</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../../_img/p0198-12.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

## P 5.8.5.8 Mode Rampe/pas gel de référence

Sélectionner comment augmenter ou diminuer la référence lorsque le gel de référence est actif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Étape et rampe)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1007</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-199"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Étape et rampe</td><td>Incrémentation pas à pas et rampe par la suite.</td></tr>
<tr><td>1</td><td>Rampe</td><td>Incrément. rampe.</td></tr>
<tr><td>2</td><td>Étape</td><td>Incrément de pas.</td></tr>
</table>
</div>
