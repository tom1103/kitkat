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

|**Borne**|**Paramètre**|**Réglage par**<br>**défaut**|**Description**|
|---|---|---|---|
|12, 13|**E/S digitales, E/**<br>–|**S impulsions, c**<br>+24 V CC|**odeur**<br>Tension d'alimen-<br>tation 24 V CC. Le<br>courant de sortie<br>maximal est de<br>100 mA pour<br>toutes les charges<br>de 24 V.|
|18|Paramétre 5-10<br>E.digit.born.18|[8]<br>Démarrage|Entrées digitales.|
|19|Paramétre 5-11<br>E.digit.born.19|[10] Inversion||

|**Borne**|**Paramètre**|**Réglage par**<br>**défaut**|**Description**|
|---|---|---|---|
|27|Paramétre 5-01<br>Mode born.27<br>Paramétre 5-12<br>E.digit.born.27<br>Paramétre 5-30<br>S.digit.born.27|Entrée<br>digitale [2]<br>Lâchage<br>Sortie digitale<br>[0] Inactif|Peut être<br>sélectionné pour<br>une entrée ou une<br>sortie digitale, ou<br>une sortie<br>impulsions. Le<br>réglage par défaut<br>est entrée digitale.|
|29|Paramétre 5-13<br>E.digit.born.29|[14] Jogging|Entrée digitale|
|32|Paramétre 5-14<br>E.digit.born.32|[0] Inactif|Entrée digitale,<br>codeur 24 V. La<br>borne 33 peut|
|33|Paramétre 5-15<br>E.digit.born.33|[0] Inactif|également servir<br>d'entrée<br>impulsions.|
|37, 38|–|STO|Entrées de sécurité<br>fll|
||**Entrées/sort**|**ies analogique**|onctionnee.<br>**s**|
|42|Paramétre 6-91<br>Sortie ANA<br>borne 42|[0] Inactif|Sortie analogique<br>programmable. Le<br>signal analogique<br>est de 0-20 mA ou<br>4-20 mA à un<br>maximum de 500<br>Ω. Peut aussi être<br>configuré comme<br>sorties digitales.|
|50|–|+10 V CC|Tension d'alimen-<br>tation analogique<br>de 10 V CC. Un<br>maximum de<br>15 mA est généra-<br>lement utilisé pour<br>un potentiomètre<br>ou une<br>thermistance.|
|53|Groupe de<br>paramètres 6-1*<br>Entrée ANA 53|–|Entrée analogique.<br>Seul le mode<br>tension est pris en<br>charge. Peut<br>également être<br>utilisé comme<br>entrée digitale.|

<span id="page-20"></span>

|**Borne**|**Paramètre**|**Réglage par**<br>**défaut**|**Description**|
|---|---|---|---|
|54|Groupe de<br>paramètres 6-2*<br>Entrée ANA 54|–|Entrée analogique.<br>Peut être<br>sélectionnée pour<br>le mode tension<br>ou courant.|
|55|–|–|Commune aux<br>entrées digitales et<br>analogiques.|

**Tableau 2.3 Description des bornes – Entrées/sorties digitales, Entrées/sorties analogiques**

|**Borne**|**Paramètre**|**Réglage par**<br>**déft**|**Description**|
|---|---|---|---|
||**Commun**|**au**<br>**ication série**||
|61|–|–|Filtre RC intégré<br>pour le blindage<br>des câbles.<br>UNIQUEMENT pour<br>la connexion du<br>blindage en cas de<br>problèmes de<br>CEM.|
|68 (+)|Groupe de<br>paramètres 8-3*<br>Réglage Port FC|–|Interface RS485.<br>Un commutateur<br>de carte de|
|69 (-)|Groupe de<br>paramètres 8-3*<br>Réglage Port FC<br>**R**|–<br>**elais**|commande est<br>fourni pour la<br>résistance de la<br>terminaison.|
|01, 02, 03|Paramétre 5-40<br>Fonction relais|[1] Comm.<br>prête|Sortie relais en<br>forme de C. Ces<br>relais se trouvent à<br>différents<br>emplacements en<br>fonction de la<br>configuration du<br>variateur de<br>fréquence et de sa<br>taille. Utilisable<br>pour une tension<br>CA ou CC et des<br>charges résistives<br>ou inductives.|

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
