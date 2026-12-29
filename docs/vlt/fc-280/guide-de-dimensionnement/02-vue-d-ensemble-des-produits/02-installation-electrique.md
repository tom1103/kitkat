# 2.2 Installation électrique

Cette section décrit le câblage du variateur de fréquence.

![](../_img/p0015-05.png){width=639px}

![](../_img/p0015-06.png){width=263px}

*Illustration 2.2 Dessin schématique du câblage de base*

## A = analogique, D = digitale

- 1) Le hacheur de freinage intégré n'est disponible que sur les unités triphasées.

- 2) La borne 53 peut également servir d'entrée digitale.

- 3) Le commutateur S801 (borne du bus) peut être utilisé pour permettre la terminaison sur le port RS485 (bornes 68 et 69).

- 4) Se reporter au chapitre 4 Safe Torque Off (STO) pour le câblage adéquat de la fonction STO.

- 5) Le variateur de fréquence S2 (monophasé 200-240 V) ne prend pas en charge l'application de répartition de la charge.

<span id="page-16"></span>

![](../_img/p0016-03.png){width=649px}

**Illustration 2.3 Raccordement électrique typique**

<span id="page-17"></span>

## 2.2.1 Raccordement du moteur

**AVERTISSEMENT**

## TENSION INDUITE

**La tension induite des câbles du moteur de sortie acheminés ensemble peut charger les condensateurs de l'équipement, même lorsque ce dernier est hors tension et verrouillé. Le fait de ne pas acheminer les câbles du moteur de sortie séparément ou de ne pas utiliser de câbles blindés peut entraîner la mort ou des blessures**

## graves.

- **Acheminer séparément les câbles du moteur de sortie.**

- **Utiliser des câbles blindés.**

- Respecter les réglementations locales et nationales pour les sections de câble. Pour les sections de câble maximales, voir le chapitre 7.1 Données électriques.

- Respecter les exigences de câblage spécifiées par le fabricant du moteur.

![](../_img/p0017-13.png){width=292px}

![](../_img/p0017-14.png){width=141px}

**Illustration 2.4 Raccordement du moteur**

- Des caches amovibles pour câbles moteur ou des panneaux d'accès sont prévus en bas des unités IP21 (NEMA de type 1).

- Ne pas câbler un dispositif d'amorçage ou à pôles commutables (p. ex. un moteur Dahlander ou un moteur à bagues à induction) entre le variateur de fréquence et le moteur.

## Procédure

1. Dénuder une section de l'isolation extérieure du câble. La longueur recommandée est 10-15 mm (0,4-0,6 po).

2. Placer le fil dénudé sous l'étrier de serrage afin d'établir une fixation mécanique et un contact électrique entre le blindage de câble et la terre.

Le raccordement du secteur et du moteur et la mise à la terre des variateurs de fréquence monophasés et triphasés sont représentés sur l'Illustration 2.5, l'Illustration 2.6 et l'Illustration 2.7 respectivement. Les configurations réelles peuvent varier selon les types d'unités et les équipements optionnels.

**AVIS!**

**Sur les moteurs sans isolation de phase, papier ou autre renforcement d'isolation convenant à un fonctionnement avec alimentation de tension, utiliser un filtre sinus à la sortie du variateur de fréquence.**

3. Relier le câble de terre à la borne de mise à la terre la plus proche conformément aux instructions de mise à la terre fournies au chapitre Mise à la terre du Manuel d'utilisation du VLT<sup>®</sup> Midi Drive FC 280. Voir l'Illustration 2.4.

4. Raccorder le câblage du moteur triphasé aux bornes 96 (U), 97 (V) et 98 (W) comme indiqué sur l'Illustration 2.4.

5. Serrer les bornes en respectant les informations fournies dans le chapitre 7.7 Couples de serrage des raccords.

<span id="page-18"></span>

**Illustration 2.5 Mise à la terre et raccordement du secteur et du moteur des unités monophasées (K1, K2)**

![](../_img/p0018-04.png){width=8px}

![](../_img/p0018-05.png){width=8px}

![](../_img/p0018-06.png){width=289px}

![](../_img/p0018-07.png){width=8px}

**Illustration 2.7 Mise à la terre et raccordement du secteur et du moteur des unités triphasées (K4, K5)**

## 2.2.2 Raccordement au secteur CA

- Dimensionner les câbles selon le courant d'entrée du variateur de fréquence. Pour les sections de câble maximales, voir le chapitre 7.1 Données électriques.

- Respecter les réglementations locales et nationales pour les sections de câble.

## Procédure

1. Brancher les câbles de puissance d'entrée CA aux bornes N et L pour les unités monophasées (voir l'Illustration 2.5) ou aux bornes L1, L2 et L3 pour les unités triphasées (voir l'Illustration 2.6 et l'Illustration 2.7).

2. En fonction de la configuration de l'équipement, relier l'alimentation d'entrée aux bornes d'entrée du secteur ou à un sectionneur d'entrée.

3. Relier le câble à la terre conformément aux instructions de mise à la terre fournies au chapitre Mise à la terre du Manuel d'utilisation du VLT<sup>®</sup> Midi Drive FC 280.

**Illustration 2.6 Mise à la terre et raccordement du secteur et du moteur des unités triphasées (K1, K2, K3)**

4. Lorsque l'alimentation provient d'une source secteur isolée (secteur IT ou triangle isolé de la terre) ou d'un secteur TT/TN-S avec triangle mis à la terre, s'assurer que la vis du filtre RFI est ôtée, afin d'éviter tout dommage au circuit intermédiaire et de réduire les courants à effet de masse

<span id="page-19"></span>

selon la norme CEI 61800-3 (voir l'Illustration 7.13, la vis du filtre RFI se situe sur le côté du variateur de fréquence).

## 2.2.3 Types de bornes de commande

L'Illustration 2.8 montre les connecteurs amovibles du variateur de fréquence. Les fonctions des bornes et leurs réglages par défaut sont résumés dans le Tableau 2.3 et le Tableau 2.4.

![](../_img/p0019-06.png){width=306px}

*Illustration 2.8 Emplacement des bornes de commande*

**Illustration 2.9 Numéros des bornes**

Voir le chapitre 7.6 Entrée/sortie de commande et données de commande pour avoir des précisions sur les valeurs nominales des bornes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td colspan="4"><strong>E/S digitales, E/S impulsions, codeur</strong></td></tr>
<tr><td>12, 13</td><td>–</td><td>+24 V CC</td><td>Tension d'alimen-tation 24 V CC. Le courant de sortie maximal est de 100 mA pour toutes les charges de 24 V.</td></tr>
<tr><td>18</td><td>Paramétre 5-10 E.digit.born.18</td><td>[8] Démarrage</td><td rowspan="2">Entrées digitales.</td></tr>
<tr><td>19</td><td>Paramétre 5-11 E.digit.born.19</td><td>[10] Inversion</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>27</td><td>Paramétre 5-01 Mode born.27 Paramétre 5-12 E.digit.born.27 Paramétre 5-30 S.digit.born.27</td><td>Entrée digitale [2] Lâchage Sortie digitale [0] Inactif</td><td>Peut être sélectionné pour une entrée ou une sortie digitale, ou une sortie impulsions. Le réglage par défaut est entrée digitale.</td></tr>
<tr><td>29</td><td>Paramétre 5-13 E.digit.born.29</td><td>[14] Jogging</td><td>Entrée digitale</td></tr>
<tr><td>32</td><td>Paramétre 5-14 E.digit.born.32</td><td>[0] Inactif</td><td rowspan="2">Entrée digitale, codeur 24 V. La borne 33 peut également servir d'entrée impulsions.</td></tr>
<tr><td>33</td><td>Paramétre 5-15 E.digit.born.33</td><td>[0] Inactif</td></tr>
<tr><td>37, 38</td><td>–</td><td>STO</td><td>Entrées de sécurité fonctionnelle.</td></tr>
<tr><td colspan="4"><strong>Entrées/sorties analogiques</strong></td></tr>
<tr><td>42</td><td>Paramétre 6-91 Sortie ANA borne 42</td><td>[0] Inactif</td><td>Sortie analogique programmable. Le signal analogique est de 0-20 mA ou 4-20 mA à un maximum de 500 Ω. Peut aussi être conﬁguré comme sorties digitales.</td></tr>
<tr><td>50</td><td>–</td><td>+10 V CC</td><td>Tension d'alimen-tation analogique de 10 V CC. Un maximum de<br>15 mA est généra-lement utilisé pour un potentiomètre ou une thermistance.</td></tr>
<tr><td>53</td><td>Groupe de paramètres 6-1* Entrée ANA 53</td><td>–</td><td>Entrée analogique. Seul le mode tension est pris en charge. Peut également être utilisé comme entrée digitale.</td></tr>
</table>
</div>

<span id="page-20"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td>54</td><td>Groupe de paramètres 6-2* Entrée ANA 54</td><td>–</td><td>Entrée analogique. Peut être sélectionnée pour le mode tension ou courant.</td></tr>
<tr><td>55</td><td>–</td><td>–</td><td>Commune aux entrées digitales et analogiques.</td></tr>
</table>
</div>

**Tableau 2.3 Description des bornes – Entrées/sorties digitales, Entrées/sorties analogiques**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Borne</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage par défaut</strong></th><th><strong>Description</strong></th></tr>
<tr><td colspan="4"><strong>Communication série</strong></td></tr>
<tr><td>61</td><td>–</td><td>–</td><td>Filtre RC intégré pour le blindage des câbles. UNIQUEMENT pour la connexion du blindage en cas de problèmes de CEM.</td></tr>
<tr><td>68 (+)</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td><td rowspan="2">Interface RS485. Un commutateur de carte de commande est fourni pour la résistance de la terminaison.</td></tr>
<tr><td>69 (-)</td><td>Groupe de paramètres 8-3* Réglage Port FC</td><td>–</td></tr>
<tr><td colspan="4"><strong>Relais</strong></td></tr>
<tr><td>01, 02, 03</td><td>Paramétre 5-40 Fonction relais</td><td>[1] Comm. prête</td><td>Sortie relais en forme de C. Ces relais se trouvent à diﬀérents emplacements en fonction de la conﬁguration du variateur de fréquence et de sa taille. Utilisable pour une tension CA ou CC et des charges résistives ou inductives.</td></tr>
</table>
</div>

**Tableau 2.4 Description des bornes – Communication série**

## 2.2.4 Câblage vers les bornes de commande

Les connecteurs des bornes de commande peuvent être débranchés du variateur de fréquence pour faciliter l'installation, comme indiqué sur l'Illustration 2.8.

Pour plus d'informations sur le câblage de la fonction STO, se reporter au chapitre 4 Safe Torque Off (STO).

**AVIS!**

**Raccourcir au maximum les câbles de commande et les séparer des câbles de puissance élevée afin de minimiser les interférences.**

1. Desserrer les vis pour les bornes.

2. Insérer les câbles de commande avec manchon dans les fentes.

3. Serrer les vis pour les bornes.

4. S'assurer que le contact est bien établi et n'est pas desserré. Un câblage de commande mal serré peut être source de pannes ou d'un fonctionnement non optimal.

Voir le chapitre 7.5 Spécifications du câble sur les tailles de câble des bornes de commande et le chapitre 3 Exemples d'applications sur les raccordements typiques des câbles de commande.
