# 6.5 Câbles de commande et bornes

## 6.5.1 Accès aux bornes de commande

Toutes les bornes des câbles de commande sont placées sous la protection borniers à l'avant du variateur de fréquence. Enlever la protection borniers à l'aide d'un tournevis (voir l'Illustration 6.43).

![](../_img/p0124-06.png){width=170px}

**Illustration 6.43 Protections de types A1, A2, A3, B3, B4, C3 et C4**

![](../_img/p0124-08.png){width=122px}

**Illustration 6.44  Protections de types A5, B1, B2, C1 et C2**

## 6.5.2 Passage des câbles de commande

Fixer tous les fils de commande au passage de câbles prévu comme indiqué sur le schéma. Ne pas oublier de connecter les blindages correctement pour assurer une immunité électrique optimale.

## Connexion du bus de terrain

Les connexions sont faites aux options concernées de la carte de commande. Pour des détails, voir les instructions sur le réseau de terrain. Le câble doit être placé dans le passage fourni dans le variateur de fréquence et fixé avec les autres fils de commande (voir l'Illustration 6.45).

Dans les châssis (IP00) et les unités (NEMA 1), il est aussi possible de connecter le bus de terrain comme indiqué sur l'Illustration 6.46 et l'Illustration 6.47. Sur l'unité NEMA 1, enlever une plaque de finition.

Numéro du kit pour la connexion du bus de terrain par le haut : 176F1742

![](../_img/p0124-16.png){width=287px}

**Illustration 6.45 Emplacement intérieur du bus de terrain**

![](../_img/p0124-18.png){width=295px}

![](../_img/p0124-19.png){width=8px}

**Illustration 6.46 Connexion par le haut du bus de terrain sur IP00**

<span id="page-125"></span>

![](../_img/p0125-03.png){width=295px}

![](../_img/p0125-04.png){width=8px}

**Illustration 6.47 Connexion par le haut du bus de terrain pour unités NEMA 1**

## 6.5.3 Bornes de commande

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Élément</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>E/S digitale fiche 8 pôles</td></tr>
<tr><td>2</td><td>Bus RS-485 fiche 3 pôles</td></tr>
<tr><td>3</td><td>E/S analogique 6 pôles</td></tr>
<tr><td>4</td><td>Connexion USB</td></tr>
</table>
</div>

**Tableau 6.38 Tableau de légende de l'Illustration 6.48, pour le FC 102**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Élément</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>E/S digitale fiche 10 pôles</td></tr>
<tr><td>2</td><td>Bus RS-485 fiche 3 pôles</td></tr>
<tr><td>3</td><td>E/S analogique 6 pôles</td></tr>
<tr><td>4</td><td>Connexion SB</td></tr>
</table>
</div>

**Tableau 6.39 Tableau de légende de l'Illustration 6.48, pour le FC 102**

**Installation d'une alimentation externe 24 V CC** Couple : 0,5-0,6 Nm Taille des vis : M3

![](../_img/p0125-12.png){width=647px}

*Tableau 6.37 Alimentation 24 V CC externe*

**Illustration 6.48 Bornes de commande (tous les types de protections)**

<span id="page-126"></span>

## 6.5.4 Commutateurs S201, S202 et S801

Les commutateurs S201 (A53) et S202 (A54) sont utilisés pour sélectionner une configuration de courant (0-20 mA) ou de tension (-10 à +10 V) respectivement aux bornes analogiques d'entrée 53 et 54.

Le commutateur S801 (BUS TER.) peut être utilisé pour mettre en marche la terminaison sur le port RS-485 (bornes 68 et 69).

### Réglage par défaut

- S201 (A53) = Inactif (entrée de tension)

## 6.5.5 Installation électrique, bornes de commande

### Pour fixer le câble à la borne

1. Dénuder l'isolant sur 9 à 10 mm.

![](../_img/p0126-11.png){width=246px}

**Illustration 6.50 Dénuder le câble**

S202 (A54) = Inactif (entrée de tension)

- S801 (Terminaison de bus) = Inactif

**AVIS!**

**Lors du changement de fonction de S201, S202 ou S801, veiller à ne pas forcer sur le commutateur. Il est recommandé de retirer la fixation du LCP (support) lors de l'actionnement des commutateurs. Ne pas actionner les commutateurs avec le variateur de fréquence sous tension.**

2. Insérer un tournevis<sup>1)</sup> dans le trou carré.

![](../_img/p0126-19.png){width=217px}

**Illustration 6.51 Insérer un tournevis**

3. Insérer le câble dans le trou circulaire adjacent.

**Illustration 6.49 Emplacement des commutateurs S201, S202 et S801**

![](../_img/p0126-23.png){width=217px}

**Illustration 6.52 Insérer le câble**

<span id="page-127"></span>

4. Enlever le tournevis. Le câble est maintenant fixé à la borne.

![](../_img/p0127-04.png){width=296px}

**Illustration 6.53 Enlever le tournevis**

### Pour retirer le câble de la borne :

   1. Insérer un tournevis<sup>1)</sup> dans le trou carré.

   2. Retirer le câble.

- 1) Max. 0,4 x 2,5 mm

## 6.5.6 Exemple de câblage de base

1. Fixer les bornes du sac d'accessoires à l'avant du variateur de fréquence.

2. Connecter les bornes 18 et 27 à +24 V (borne 12/13).

Réglages par défaut

18 = Démarrage, 5-10 E.digit.born.18 [9]

27 = Arrêt NF, 5-12 E.digit.born.27 [6]

37 = Absence sûre du couple inversée

![](../_img/p0127-18.png){width=267px}

![](../_img/p0127-19.png){width=269px}

**Illustration 6.54 Câblage de base**

<span id="page-128"></span>

## 6.5.7 Installation électrique, câbles de commande

![](../_img/p0128-04.png){width=570px}

**Illustration 6.55 Schéma de câblage de base**

A = analogique, D = digitale

*La borne 37 (en option) sert pour l'absence sûre du couple. Pour les instructions d'installation de l'absence sûre du couple, se reporter au Manuel d'utilisation de l'absence sûre du couple des variateurs de fréquence Danfoss VLT<sup>®</sup> .

**Ne pas connecter le blindage.

Les câbles de commande très longs et les signaux analogiques peuvent, dans de rares cas et en fonction de l'installation, provoquer des boucles de mise à la terre de 50/60 Hz, en raison du bruit provenant des câbles de l'alimentation secteur. Dans ce cas, il peut être nécessaire de rompre le blindage ou d'insérer un condensateur de 100 nF entre le blindage et le châssis. Les entrées et sorties digitales et analogiques doivent être connectées séparément aux entrées communes du variateur de fréquence (borne 20, 55, 39) afin d'éviter que les courants de terre des deux groupes n'affectent d'autres groupes. Par exemple, la commutation sur l'entrée digitale peut troubler le signal d'entrée analogique.

<span id="page-129"></span>

### Polarité d'entrée des bornes de commande

![](../_img/p0129-04.png){width=305px}

*Illustration 6.56 Polarité d'entrée PNP (Source)*

![](../_img/p0129-05.png){width=247px}

**Illustration 6.58 Mise à la terre des câbles de commande blindés/armés**

## 6.5.8 Sortie relais

**Relais 1**

- Borne 01 : commune

- Borne 02 : normalement ouvert 240 V CA

- Borne 03 : normalement fermé 240 V CA

### Relais 2 (sauf FC 301)

- Borne 04 : commune

- Borne 05 : normalement ouvert 400 V CA

- Borne 06 : normalement fermé 240 V CA

Les relais 1 et 2 sont programmés aux par. 5-40 Fonction relais, 5-41 Relais, retard ON et 5-42 Relais, retard OFF.

Sorties relais complémentaires grâce au module d'options de relais MCB 105.

**Illustration 6.57 Polarité d'entrée NPN (Dissipateur)**

**AVIS!**

**Pour se conformer aux prescriptions d'émissions CEM, l'utilisation de câbles blindés/armés est recommandée. En cas d'utilisation d'un câble non blindé/sans armature, voir le chapitre chapitre 2.9.2 Résultats des essais CEM.**

![](../_img/p0129-21.png){width=177px}

**Illustration 6.59 Sorties de relais 1 et 2**

<span id="page-130"></span>
