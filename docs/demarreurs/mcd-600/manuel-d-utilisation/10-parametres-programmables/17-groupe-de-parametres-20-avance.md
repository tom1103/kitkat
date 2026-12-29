# 10.17 Groupe de paramètres 20- Avancé

**Tableau 202: 20-1 – Gain progres. fin**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*50%</td><td>1–200%</td><td>Ajuste le comportement de l’algorithme de régulation adaptative.</td></tr>
</table>
</div>

**Tableau 203: 20-2 – Détect. courant att**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* 80%</td><td>0–200%</td><td>Ajuste le comportement de l’algorithme de régulation adaptative pour l’arrêt progressif.</td></tr>
</table>
</div>

**Tableau 204: 20-3 – Tempo. contact bipasse**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>*100 ms</td><td>50–200 ms</td><td>Règle le démarreur progressif pour l’adapter au temps de fermeture/ouverture du contacteur de bipasse. Le régler conformément aux spécifications du contacteur de bipasse utilisé. Si cette durée est trop courte, le démarreur progressif disjonctera.</td></tr>
</table>
</div>

**Tableau 205: 20-4 – Cour. nom. modèle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Plage</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>* Dé-pend du mod-èle</td><td>Dé-pend du mod-èle</td><td>La référence interne du modèle du démarreur progressif, telle qu’indiquée sur l’étiquette argentée située sur le flanc de l’unité. Ce paramètre est en lecture seule. Si le logiciel doit être mis à niveau (à partir de la version 3.0 du logiciel), dans le cadre de l’application de la mise à jour du micrologiciel, le MCD 600 demande la saisie du code M/R. Ce code est imprimé sur l’étiquette de numéro de série du produit et est indiqué par [1] ci-dessous. Il ne doit être saisi qu’une seule fois dans le cadre du processus de mise à jour. Une fois saisi, le paramètre revient en lecture seule. Si une valeur erronée a été saisie par erreur, cela peut réactiver le champ en appuyant sur [&amp;triangle;]/[&amp;triangledown;] et en mettant l’alimentation de commande hors/sous tension. Une fois le code saisi à nouveau, il redevient en lecture seule.</td></tr>
</table>
</div>

<span id="page-119"></span>

![](../_img/p0119-01.png){width=68px}

## Manuel d’utilisation

## Paramètres programmables

![](../_img/p0119-04.png){width=664px}

**Tableau 206: 20-5 – Tempo affichage**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Règle la temporisation de la fermeture automatique du menu si aucune activité n’est détectée au niveau du LCP.</td></tr>
<tr><td>*</td><td>1 minute</td><td></td></tr>
<tr><td></td><td>2 minutes</td><td></td></tr>
<tr><td></td><td>3 minutes</td><td></td></tr>
<tr><td></td><td>4 minutes</td><td></td></tr>
<tr><td></td><td>5 minutes</td><td></td></tr>
</table>
</div>

**Tableau 207: 20-6 – Raccordement mot**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Détermine si le démarreur progressif détecte automatiquement ou non le format de la connexion au mo-teur.</td></tr>
<tr><td>*</td><td>Détection auto</td><td></td></tr>
<tr><td></td><td>En ligne</td><td></td></tr>
<tr><td></td><td>Connexion 6 fils</td><td></td></tr>
</table>
</div>

**Tableau 208: 20-8 – Mode dispositif de déclenchement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Si un démarreur progressif sans bipasse est installé avec un contacteur de bipasse externe, le courant nominal du démarreur progressif change. L’activation de ce paramètre augmente le courant nominal maximal et ajuste le mod-èle thermique du démarreur progressif.</td></tr>
<tr><td>*</td><td>Inactif</td><td></td></tr>
<tr><td></td><td>Actif</td><td></td></tr>
</table>
</div>

## R E M A R Q U E

Le paramètre 20-7 Bipasse externe s’applique uniquement aux modèles MCD6-0590C – MCD6-1134C. La modification des réglages de ce paramètre n’a aucun effet sur les autres modèles.

<span id="page-120"></span>

![](../_img/p0120-02.png){width=68px}

## Manuel d’utilisation

**Tableau 209: 20-7 – Bipasse externe**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td></td><td></td><td>Reconfigure la sortie relais du contacteur principal (13, 14) du démarreur progressif pour l’utiliser comme dispositif de déclenchement. Lorsque le démarreur progressif disjoncte dans les conditions sélectionnées, le relais s’active et le dispositif de déclenchement actionne le disjoncteur et déconnecte la tension réseau du démarreur progressif. Uti-liser les paramètres 6-3 à 6-20 pour sélectionner les actions qui activeront le relais de dispositif de déclenchement.</td></tr>
<tr><td>*</td><td>Inactif</td><td></td></tr>
<tr><td></td><td>Actif</td><td></td></tr>
</table>
</div>

## R E M A R Q U E

Si le dispositif de déclenchement est activé, le relais s’active pour certains déclenchements non réglables ainsi que pour les déclenchements réglables sélectionnés.

- Courant à l’arrêt

- Err lecture courant Lx

- Échec EEPROM

- Déf. allum. Px

- Surcourant inst

- Erreur interne

- Raccordement mot

- I-TSM thyristor

- Déf. VZC Px
