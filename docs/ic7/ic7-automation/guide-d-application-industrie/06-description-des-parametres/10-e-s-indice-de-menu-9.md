# 6.10 E/S (indice de menu 9)

## 6.10.1 Vue d’ensemble des E/S

Le groupe de paramètres 9 contient les paramètres de configuration matérielle des E/S comme les modes de borne, le filtrage des signaux électriques et les plages de signaux.

Ce guide d’application contient uniquement les descriptions des paramètres de l’E/S de base. Les informations sur les paramètres des cartes optionnelles comme l’option codeur/résolveur OC7M0 se trouvent dans le manuel d’utilisation des extensions fonctionnelles iC7.

## 6.10.2 Basic I/O

### 6.10.2.1 État Basic I/O (indice de menu 9.3)

#### P 9.3.1 État des entrées digitales

Affiche le mot d'état des entrées digitales. Chaque bit correspond à l’état d’une entrée digitale.

|**Valeur par défaut :**<br>NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|
|**Numéro de**<br>1614|**Unité :**|–|
|**paramètre :**|||

![](../_img/p0305-20.png){width=701px}

<span id="page-306"></span>

##### Description des paramètres

|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|
|---|---|---|---|
|**P 9.3.2 État des sor**<br>Affiche le mot d'état d<br>**Valeur par défaut :**|**ties digitales**<br>es sorties digitales. Chaque bit repré<br>NA|sente une valeur demandée attribuée<br>**Type de paramètre :**|à une sortie digitale.<br>Plage (\* à \*)|
|**Numéro de**|1615|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|
|**P 9.3.3 Valeur sorti**<br>Affiche la valeur dema<br>**Valeur par défaut :**|**e analogique T31**<br>ndée attribuée à la borne.<br>NA|**Type de paramètre :**|Plage (0 à 20)|
|**Numéro de**<br>**paramètre :**|1613|**Unité :**|–|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|**P 9.3.4 Valeur d’ent**<br>Affiche la valeur réelle|**rée analogique T33**<br>de la borne.|||
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-20 à 20)|
|**Numéro de**<br>**paramètre :**|1611|**Unité :**|–|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|**P 9.3.5 Valeur d’ent**<br>Affiche la valeur réelle|**rée analogique T34**<br>de la borne.|||
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-20 à 20)|
|**Numéro de**|1612|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|**P 9.3.6 Valeur de te**<br>Affiche la température|**mpérature T34**<br>mesurée de la borne.|||
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-1000 à 1000)|
|**Numéro de**|1616|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

### 6.10.2.2 Entrées/sorties digitales (indice de menu 9.4)

#### 6.10.2.2.1 Entrée impulsions

Une entrée digitale peut être configurée comme entrée impulsion avec le paramètre de mode correspondant. L’entrée impulsions peut être utilisée comme référence de vitesse, de la même manière qu’un signal d’entrée analogique. L’entrée impulsion peut provenir d’un capteur, d’un codeur HTL ou d’autres appareils.

<span id="page-307"></span>

Lorsque le type d’entrée sélectionné est Entrée impulsions, les seuls paramètres actifs pour cette entrée sont Pulse min. et Max. frequency. Le filtre droit est sélectionné automatiquement pour le signal entrant du variateur, de sorte que les paramètres des filtres ne sont pas actifs lorsque l’entrée impulsions est sélectionnée.

Les fréquences d’impulsion minimale et maximale définies correspondent aux références de vitesse minimale et maximale définies dans le groupe de paramètres 5.8.4 Speed Reference.

![](../_img/p0307-04.png){width=682px}

**Illustration 81: Entrée impulsions**

#### 6.10.2.2.2 Réglages généraux (indice de menu 9.4.1)

##### P 9.4.1.1 Mode Entrée digitale

Configurer la logique de fonctionnement de toutes les entrées digitales.

|**Valeur par défaut :**|2 (mode PNP)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2261|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0307-10.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Mode NPN|NPN.|
|2|Mode PNP|PNP.|

#### 6.10.2.2.3 Entrée T13 (indice de menu 9.4.2)

##### P 9.4.2.1 Mode borne T13

Sélectionner le mode de la borne.

|**Valeur par défaut :**|3 (Entrée digitale)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2015|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-308"></span>

##### Description des paramètres

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif||
|3|Entrée dig.|La borne est configurée comme entrée booléenne (vrai/faux).|
|4|Pulse input|La borne est configurée comme entrée impulsions. La fréquence<br>représente une valeur analogique.|
|8|Entrée codeur A|La borne est configurée comme une piste de codeur incrémental<br>A.|
|9|Entrée codeur B|La borne est configurée comme une piste de codeur incrémental<br>B.|

P 9.4.2.2 Inversion du signal T13

Permet de choisir si le signal de la borne est inversé.

|**Valeur par défaut :**|0 (Non inversé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2291|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0308-06.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Non inversé|Le signal n’est pas inversé.|
|1|Inversé|Le signal est inversé logiquement.|

P 9.4.2.3 Temps de filtrage anti-rebond rapide T13

Configurer le temps de filtrage anti-rebond rapide pour la borne.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0.00 à 63.50)|
|---|---|---|---|
|**Numéro de**|2285|**Unité :**|μs|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.2.4 Temps de filtrage anti-rebond standard T13

Configurer le temps de filtrage anti-rebond standard de la borne.

|**Valeur par défaut :**|5.00|**Type de paramètre :**|Plage (0.00 à 127.00)|
|---|---|---|---|
|**Numéro de**|2024|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.2.5 Temps de réaction T13

Sélectionner le délai de réponse du filtre anti-rebond.

|**Valeur par défaut :**<br>0 (Temps de réaction standard (1 ms))|**Type de paramètre :**<br>Sélection|
|---|---|

<span id="page-309"></span>

|**Numéro de**<br>**paramètre :**|2025|**Unité :**<br>–|
|---|---|---|
|**Type de données :**<br>oici les sélections po|UINT<br>ur le paramètre.|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|Temps de réaction standard (1 ms)|Utiliser l’entrée digitale de la même manière que les autres<br>entrées.|
|1|Temps de réaction rapide (0,5 µs)|Permet un temps de réaction rapide pour certains événements via<br>une entrée digitale.|

Voici les sélections pour le paramètre.

##### P 9.4.2.6 Mode de déclenchement T13

Sélectionner le mode de déclenchement de l’entrée digitale.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|2026|**Unité :**<br>–|
|**Type de données :**<br>oici les sélections po|UINT<br>ur le paramètre.|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|Aucun|Aucun déclencheur d’événement.|
|1|Front montant|Déclenchement d’un événement au niveau du front montant.|
|2|Front descendant|Déclenchement d’un événement au niveau du front descendant.|
|3|Deux fronts|Déclenchement d’un événement au niveau des fronts montant et<br>descendant.|

Voici les sélections pour le paramètre.

P 9.4.2.7 Fréquence impulsions minimum T13

Configurer la fréquence représentant 0 % du signal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2027|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.2.8 Fréquence impulsions maximum T13

Configurer la fréquence représentant 100 % du signal.

|**Valeur par défaut :**|110000|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2028|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

<span id="page-310"></span>

#### 6.10.2.2.4 Entrée T14 (indice de menu 9.4.3)

P 9.4.3.1 Mode borne T14

Sélectionner le mode de la borne.

|**Valeur par défaut :**|3 (Entrée digitale)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2016|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif||
|3|Entrée dig.|La borne est configurée comme entrée booléenne (vrai/faux).|
|4|Pulse input|La borne est configurée comme entrée impulsions. La fréquence<br>représente une valeur analogique.|
|8|Entrée codeur A|La borne est configurée comme une piste de codeur incrémental<br>A.|
|9|Entrée codeur B|La borne est configurée comme une piste de codeur incrémental<br>B.|

P 9.4.3.2 Inversion du signal T14

Permet de choisir si le signal de la borne est inversé.

|**Valeur par défaut :**|0 (Non inversé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2292|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0310-11.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Non inversé|Le signal n’est pas inversé.|
|1|Inversé|Le signal est inversé logiquement.|

P 9.4.3.3 Temps de filtrage anti-rebond rapide T14

Configurer le temps de filtrage anti-rebond rapide pour la borne.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0.00 à 63.50)|
|---|---|---|---|
|**Numéro de**|2286|**Unité :**|μs|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.3.4 Temps de filtrage anti-rebond standard T14

Configurer le temps de filtrage anti-rebond standard de la borne.

<span id="page-311"></span>

|**Valeur par défaut :**|5.00|**Type de paramètre :**|Plage (0.00 à 127.00)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2029|**Unité :**|ms|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|9.4.3.5 Temps de r<br>électionner le délai d<br>**Valeur par défaut :**|éaction T14<br>e réponse du filtre anti-rebond.<br>0 (Temps de réaction standard (1 ms))|**Type de paramètre :**|Sélection|
|**Numéro de**<br>**paramètre :**|2030|**Unité :**|–|
|**Type de données :**<br>oici les sélections po|UINT<br>ur le paramètre.|**Type d’accès :**|Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**||
|0|Temps de réaction standard (1 ms)|Utiliser l’entrée digitale de la m<br>entrées.|ême manière que les autres|
|1|Temps de réaction rapide (0,5 µs)|Permet un temps de réaction ra<br>une entrée digitale.|pide pour certains événements via|

P 9.4.3.5 Temps de réaction T14

Sélectionner le délai de réponse du filtre anti-rebond.

Voici les sélections pour le paramètre.

P 9.4.3.6 Mode de déclenchement T14

Sélectionner le mode de déclenchement de l’entrée digitale.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2031|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun déclencheur d’événement.|
|1|Front montant|Déclenchement d’un événement au niveau du front montant.|
|2|Front descendant|Déclenchement d’un événement au niveau du front descendant.|
|3|Deux fronts|Déclenchement d’un événement au niveau des fronts montant et<br>descendant.|

P 9.4.3.7 Fréquence impulsions minimum T14

Configurer la fréquence représentant 0 % du signal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2032|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

<span id="page-312"></span>

P 9.4.3.8 Fréquence impulsions maximum T14

Configurer la fréquence représentant 100 % du signal.

|**Valeur par défaut :**|110000|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2033|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### 6.10.2.2.5 Entrée/sortie T15 (indice de menu 9.4.4)

P 9.4.4.1 Mode borne T15

Sélectionner le mode de la borne.

|**Valeur par défaut :**|3 (Entrée digitale)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2022|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif||
|1|Sortie digitale|Configure la borne comme sortie booléenne vrai/faux.|
|2|Sortie impulsions|Configure la borne comme sortie analogique en fonction de la<br>fréquence d’impulsion.|
|3|Entrée dig.|La borne est configurée comme entrée booléenne (vrai/faux).|
|4|Pulse input|La borne est configurée comme entrée impulsions. La fréquence<br>représente une valeur analogique.|
|8|Entrée codeur A|La borne est configurée comme une piste de codeur incrémental<br>A.|
|9|Entrée codeur B|La borne est configurée comme une piste de codeur incrémental<br>B.|

P 9.4.4.2 Inversion du signal T15

Permet de choisir si le signal de la borne est inversé.

|**Valeur par défaut :**|0 (Non inversé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2295|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-313"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Non inversé|Le signal n’est pas inversé.|
|1|Inversé|Le signal est inversé logiquement.|

P 9.4.4.3 Temps de filtrage anti-rebond rapide T15

Configurer le temps de filtrage anti-rebond rapide pour la borne.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0.00 à 63.50)|
|---|---|---|---|
|**Numéro de**|2289|**Unité :**|μs|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.4.4 Temps de filtrage anti-rebond standard T15

Configurer le temps de filtrage anti-rebond standard de la borne.

|**Valeur par défaut :**|5.00|**Type de paramètre :**|Plage (0.00 à 127.00)|
|---|---|---|---|
|**Numéro de**|2297|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.4.5 Temps de réaction T15

Sélectionner le délai de réponse du filtre anti-rebond.

|**Valeur par défaut :**|0 (Temps de réaction standard (1 ms))|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2299|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Temps de réaction standard (1 ms)|Utiliser l’entrée digitale de la même manière que les autres<br>entrées.|
|1|Temps de réaction rapide (0,5 µs)|Permet un temps de réaction rapide pour certains événements via<br>une entrée digitale.|

P 9.4.4.6 Mode de déclenchement T15

Sélectionner le mode de déclenchement de l’entrée digitale.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2044|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-314"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun déclencheur d’événement.|
|1|Front montant|Déclenchement d’un événement au niveau du front montant.|
|2|Front descendant|Déclenchement d’un événement au niveau du front descendant.|
|3|Deux fronts|Déclenchement d’un événement au niveau des fronts montant et<br>descendant.|

P 9.4.4.7 Fréquence impulsions minimum T15

Configurer la fréquence représentant 0 % du signal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2045|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.4.8 Fréquence impulsions maximum T15

Configurer la fréquence représentant 100 % du signal.

|**Valeur par défaut :**|110000|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2046|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

##### P 9.4.4.9 Logique Sortie digitale T15

Sélectionner la logique de fonctionnement de la sortie digitale.

|**Valeur par défaut :**|0 (Trois états)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2047|**Unité :**|–|
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**||
|0|Trois états|Désactiver la sortie (impédanc|e élevée).|
|1|NPN|NPN.||
|2|PNP|PNP.||
|3|Push pull|La borne peut être à la fois une|charge et une source.|

Voici les sélections pour le paramètre.

P 9.4.4.10 Fréquence impulsions minimum sortie T15

Configurer la fréquence représentant 0 % du signal.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0 à 100000)|
|---|---|---|
|**Numéro de**<br>2048|**Unité :**|Hz|
|**paramètre :**|||

![](../_img/p0314-16.png){width=701px}

<span id="page-315"></span>

|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|---|---|---|---|
|9.4.4.11 Fréquenc<br>onfigurer la fréquenc<br>**Valeur par défaut :**|e impulsions maximum sortie T15<br>e représentant 100 % du signal.<br>100000|**Type de paramètre :**|Plage (0 à 100000)|
|**Numéro de**|2049|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.4.11 Fréquence impulsions maximum sortie T15

Configurer la fréquence représentant 100 % du signal.

#### 6.10.2.2.6 Entrée/Sortie T16 (indice de menu 9.4.5)

P 9.4.5.1 Mode borne T16

Sélectionner le mode de la borne.

|**Valeur par défaut :**|3 (Entrée digitale)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2298|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif||
|1|Sortie digitale|Configure la borne comme sortie booléenne vrai/faux.|
|2|Sortie impulsions|Configure la borne comme sortie analogique en fonction de la<br>fréquence d’impulsion.|
|3|Entrée dig.|La borne est configurée comme entrée booléenne (vrai/faux).|
|4|Pulse input|La borne est configurée comme entrée impulsions. La fréquence<br>représente une valeur analogique.|
|8|Entrée codeur A|La borne est configurée comme une piste de codeur incrémental<br>A.|
|9|Entrée codeur B|La borne est configurée comme une piste de codeur incrémental<br>B.|

P 9.4.5.2 Inversion du signal T16

Permet de choisir si le signal de la borne est inversé.

|**Valeur par défaut :**|0 (Non inversé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2296|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-316"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Non inversé|Le signal n’est pas inversé.|
|1|Inversé|Le signal est inversé logiquement.|

P 9.4.5.3 Temps de filtrage anti-rebond rapide T16

Configurer le temps de filtrage anti-rebond rapide pour la borne.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0.00 à 63.50)|
|---|---|---|---|
|**Numéro de**|2290|**Unité :**|μs|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.5.4 Temps de filtrage anti-rebond standard T16

Configurer le temps de filtrage anti-rebond standard de la borne.

|**Valeur par défaut :**|5.00|**Type de paramètre :**|Plage (0.00 à 127.00)|
|---|---|---|---|
|**Numéro de**|2260|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.5.5 Temps de réaction T16

Sélectionner le délai de réponse du filtre anti-rebond.

|**Valeur par défaut :**|0 (Temps de réaction standard (1 ms))|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2052|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Temps de réaction standard (1 ms)|Utiliser l’entrée digitale de la même manière que les autres<br>entrées.|
|1|Temps de réaction rapide (0,5 µs)|Permet un temps de réaction rapide pour certains événements via<br>une entrée digitale.|

P 9.4.5.6 Mode de déclenchement T16

Sélectionner le mode de déclenchement de l’entrée digitale.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2053|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-317"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun déclencheur d’événement.|
|1|Front montant|Déclenchement d’un événement au niveau du front montant.|
|2|Front descendant|Déclenchement d’un événement au niveau du front descendant.|
|3|Deux fronts|Déclenchement d’un événement au niveau des fronts montant et<br>descendant.|

P 9.4.5.7 Fréquence impulsions minimum T16

Configurer la fréquence représentant 0 % du signal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2054|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.5.8 Fréquence impulsions maximum T16

Configurer la fréquence représentant 100 % du signal.

|**Valeur par défaut :**|110000|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2055|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.5.9 Type de sortie digitale T16

Sélectionner la logique de fonctionnement de la sortie digitale.

|**Valeur par défaut :**|0 (Trois états)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2056|**Unité :**|–|
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**||
|0|Trois états|Désactiver la sortie (impédance|élevée).|
|1|NPN|NPN.||
|2|PNP|PNP.||
|3|Push pull|La borne peut être à la fois une|charge et une source.|

Voici les sélections pour le paramètre.

P 9.4.5.10 Fréquence impulsions minimum sortie T16

Configurer la fréquence représentant 0 % du signal.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0 à 100000)|
|---|---|---|
|**Numéro de**<br>2051|**Unité :**|Hz|
|**paramètre :**|||

![](../_img/p0317-16.png){width=701px}

<span id="page-318"></span>

|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|---|---|---|---|
|9.4.5.11 Fréquenc<br>onfigurer la fréquenc<br>**Valeur par défaut :**|e impulsions maximum sortie T16<br>e représentant 100 % du signal.<br>100000|**Type de paramètre :**|Plage (0 à 100000)|
|**Numéro de**|2050|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.5.11 Fréquence impulsions maximum sortie T16

Configurer la fréquence représentant 100 % du signal.

#### 6.10.2.2.7 Entrée T17 (indice de menu 9.4.6)

P 9.4.6.1 Mode borne T17

Sélectionner le mode de la borne.

|**Valeur par défaut :**|3 (Entrée digitale)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2017|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif||
|3|Entrée dig.|La borne est configurée comme entrée booléenne (vrai/faux).|
|4|Pulse input|La borne est configurée comme entrée impulsions. La fréquence<br>représente une valeur analogique.|
|8|Entrée codeur A|La borne est configurée comme une piste de codeur incrémental<br>A.|
|9|Entrée codeur B|La borne est configurée comme une piste de codeur incrémental<br>B.|

##### P 9.4.6.2 Inversion du signal T17

Permet de choisir si le signal de la borne est inversé.

|**Valeur par défaut :**|0 (Non inversé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2293|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0318-14.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Non inversé|Le signal n’est pas inversé.|
|1|Inversé|Le signal est inversé logiquement.|

![](../_img/p0318-17.png){width=701px}

<span id="page-319"></span>

##### P 9.4.6.3 Temps de filtrage anti-rebond rapide T17

Configurer le temps de filtrage anti-rebond rapide pour la borne.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0.00 à 63.50)|
|---|---|---|---|
|**Numéro de**|2287|**Unité :**|μs|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.6.4 Temps de filtrage anti-rebond standard T17

Configurer le temps de filtrage anti-rebond standard de la borne.

|**Valeur par défaut :**|5.00|**Type de paramètre :**|Plage (0.00 à 127.00)|
|---|---|---|---|
|**Numéro de**|2034|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.6.5 Temps de réaction T17

Sélectionner le délai de réponse du filtre anti-rebond.

|**Valeur par défaut :**|0 (Temps de réaction standard (1 ms))|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2035|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Temps de réaction standard (1 ms)|Utiliser l’entrée digitale de la même manière que les autres<br>entrées.|
|1|Temps de réaction rapide (0,5 µs)|Permet un temps de réaction rapide pour certains événements via<br>une entrée digitale.|

P 9.4.6.6 Mode de déclenchement T17

Sélectionner le mode de déclenchement de l’entrée digitale.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2036|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun déclencheur d’événement.|
|1|Front montant|Déclenchement d’un événement au niveau du front montant.|

<span id="page-320"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|2|Front descendant|Déclenchement d’un événement au niveau du front descendant.|
|3|Deux fronts|Déclenchement d’un événement au niveau des fronts montant et<br>descendant.|

P 9.4.6.7 Fréquence impulsions minimum T17

Configurer la fréquence représentant 0 % du signal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2037|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.6.8 Fréquence impulsions maximum T17

Configurer la fréquence représentant 100 % du signal.

|**Valeur par défaut :**|110000|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2038|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### 6.10.2.2.8 Entrée T18 (indice de menu 9.4.7)

P 9.4.7.1 Mode borne T18

Sélectionner le mode de la borne.

|**Valeur par défaut :**|3 (Entrée digitale)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2018|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif||
|3|Entrée dig.|La borne est configurée comme entrée booléenne (vrai/faux).|
|4|Pulse input|La borne est configurée comme entrée impulsions. La fréquence<br>représente une valeur analogique.|
|8|Entrée codeur A|La borne est configurée comme une piste de codeur incrémental<br>A.|
|9|Entrée codeur B|La borne est configurée comme une piste de codeur incrémental<br>B.|

P 9.4.7.2 Inversion du signal T18

Permet de choisir si le signal de la borne est inversé.

<span id="page-321"></span>

|**Valeur par défaut :**|0 (Non inversé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2294|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0321-03.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Non inversé|Le signal n’est pas inversé.|
|1|Inversé|Le signal est inversé logiquement.|

P 9.4.7.3 Temps de filtrage anti-rebond rapide T18

Configurer le temps de filtrage anti-rebond rapide pour la borne.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0.00 à 63.50)|
|---|---|---|---|
|**Numéro de**|2288|**Unité :**|μs|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.7.4 Temps de filtrage anti-rebond standard T18

Configurer le temps de filtrage anti-rebond standard de la borne.

|**Valeur par défaut :**|5.00|**Type de paramètre :**|Plage (0.00 à 127.00)|
|---|---|---|---|
|**Numéro de**|2039|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.4.7.5 Temps de réaction T18

Sélectionner le délai de réponse du filtre anti-rebond.

|**Valeur par défaut :**|0 (Temps de réaction standard (1 ms))|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2040|**Unité :**|–|
|**Type de données :**<br>oici les sélections po|UINT<br>ur le paramètre.|**Type d’accès :**|Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**||
|0|Temps de réaction standard (1 ms)|Utiliser l’entrée digitale de la m<br>entrées.|ême manière que les autres|
|1|Temps de réaction rapide (0,5 µs)|Permet un temps de réaction r<br>une entrée digitale.|apide pour certains événements via|

Voici les sélections pour le paramètre.

P 9.4.7.6 Mode de déclenchement T18

Sélectionner le mode de déclenchement de l’entrée digitale.

<span id="page-322"></span>

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2041|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun déclencheur d’événement.|
|1|Front montant|Déclenchement d’un événement au niveau du front montant.|
|2|Front descendant|Déclenchement d’un événement au niveau du front descendant.|
|3|Deux fronts|Déclenchement d’un événement au niveau des fronts montant et<br>descendant.|

##### P 9.4.7.7 Fréquence impulsions minimum T18

Configurer la fréquence représentant 0 % du signal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2042|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

##### P 9.4.7.8 Fréquence impulsions maximum T18

Configurer la fréquence représentant 100 % du signal.

|**Valeur par défaut :**|110000|**Type de paramètre :**|Plage (0 à 110000)|
|---|---|---|---|
|**Numéro de**|2043|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### 6.10.2.2.9 Configuration de codeur (indice de menu 9.4.8)

##### P 9.4.8.1 Résolution du codeur

Configurer la résolution du codeur en impulsions par rotation.

|**Valeur par défaut :**|1024|**Type de paramètre :**|Plage (0 à 65535)|
|---|---|---|---|
|**Numéro de**|2262|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

##### P 9.4.8.2 Inversion sens rotation codeur

Le sens de rotation du codeur peut être inversé pour correspondre au sens de rotation du moteur sans modifier le câblage du codeur.

|**Valeur par défaut :**|0 (désactivé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2269|**Unité :**|–|
|**paramètre :**||||

![](../_img/p0322-18.png){width=701px}

<span id="page-323"></span>

|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|
|---|---|---|---|
|oici les sélections po<br>**Numéro de**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**||
|**sélection**||||
|0|Désactivé|Désactive la fonction.||
|1|Activée|Active cette fonction.||

Voici les sélections pour le paramètre.

6.10.2.3 **Entrées/sorties analogiques (indice de menu 9.5)** 6.10.2.3.1 **Sortie T31 (indice de menu 9.5.1)**

P 9.5.1.1 Mode borne T31

Sélectionner le mode de la borne.

|**Valeur par défaut :**|5 (Sortie analogique)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2019|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0323-08.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif||
|5|Sortie analogique|Configure la borne comme sortie analogique.|

##### P 9.5.1.2 Type de borne T31

Sélectionner le type de borne. Si la tension est sélectionnée, l’unité est V. Si le courant est sélectionné, l’unité est mA.

|**Valeur par défaut :**|0 (Inactif)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2284|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0323-14.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Off||
|1|Tension|Borne réglée sur le mode tension.|
|2|Courant|Borne réglée sur le mode actuel.|

P 9.5.1.3 Valeur minimale T31

Configurer la tension ou le courant représentant 0 % du signal.

|**Valeur par défaut :**<br>–|**Type de paramètre :**<br>Plage (0 à 20)|
|---|---|

<span id="page-324"></span>

|**Numéro de**|2283|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>9.5.1.4 Valeur ma<br>onfigurer la tension|REAL<br>ximale T31<br>ou le courant représentant 100 % du signal.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0 à 20)|
|**Numéro de**|2282|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

##### P 9.5.1.4 Valeur maximale T31

Configurer la tension ou le courant représentant 100 % du signal.

#### 6.10.2.3.2 Entrée T33 (indice de menu 9.5.2)

P 9.5.2.1 Mode borne T33

Sélectionner le mode de la borne.

|**Valeur par défaut :**|6 (Entrée analogique)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2020|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif||
|6|Entrée analogique|Configure la borne comme entrée analogique.|

##### P 9.5.2.2 Type de borne T33

Sélectionner le type de borne. Si la tension est sélectionnée, l’unité est V. Si le courant est sélectionné, l’unité est mA.

|**Valeur par défaut :**|1 (Tension)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2273|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0324-14.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Tension|Borne réglée sur le mode tension.|
|2|Courant|Borne réglée sur le mode actuel.|

##### P 9.5.2.3 Valeur minimale T33

Configurer la tension ou le courant représentant 0 % du signal.

|**Valeur par défaut :**<br>–|**Type de paramètre :**<br>Plage (-20 à 20)|
|---|---|

<span id="page-325"></span>

|**Numéro de**|2272|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>9.5.2.4 Valeur ma<br>onfigurer la tension|REAL<br>ximale T33<br>ou le courant représentant 100 % du signal.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (-20 à 20)|
|**Numéro de**|2271|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.5.2.4 Valeur maximale T33

Configurer la tension ou le courant représentant 100 % du signal.

P 9.5.2.5 Temps de filtrage T33

Configurer le temps de filtrage de la borne.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0.00 à 60000.00)|
|---|---|---|
|**Numéro de**<br>2270|**Unité :**|ms|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

##### P 9.5.2.6 Valeur seuil zéro signal T33

Configurer la valeur du seuil zéro signal pour la borne. La réponse à un événement Zéro signal est définie par le paramètre Réponse Zéro signal, numéro 4555.

|**Valeur par défaut :**|-10|**Type de paramètre :**|Plage (-20 à 20)|
|---|---|---|---|
|**Numéro de**|2274|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

P 9.5.2.7 Valeur temporisation zéro signal T33

Configurer la valeur de temporisation zéro signal pour la borne. La réponse à un événement Zéro signal est définie par le paramètre Réponse Zéro signal, numéro 4555.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0 à 60)|
|---|---|---|
|**Numéro de**<br>2275|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

#### 6.10.2.3.3 Entrée T34 (indice de menu 9.5.3)

P 9.5.3.1 Mode borne T34

Sélectionner le mode de la borne.

|**Valeur par défaut :**|6 (Entrée analogique)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2021|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

<span id="page-326"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif||
|6|Entrée analogique|Configure la borne comme entrée analogique.|
|7|Entrée de température|Configure la borne en tant qu’entrée de capteur de température.|

###### P 9.5.3.2 Type de borne T34

Sélectionner le type de borne. Si la tension est sélectionnée, l’unité est V. Si le courant est sélectionné, l’unité est mA.

|**Valeur par défaut :**|1 (Tension)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2279|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0326-07.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Tension|Borne réglée sur le mode tension.|
|2|Courant|Borne réglée sur le mode actuel.|

###### P 9.5.3.3 Valeur minimale T34

Configurer la tension ou le courant représentant 0 % du signal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (-20 à 20)|
|---|---|---|---|
|**Numéro de**|2278|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

###### P 9.5.3.4 Valeur maximale T34

Configurer la tension ou le courant représentant 100 % du signal.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (-20 à 20)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2277|**Unité :**|–|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|9.5.3.5 Temps de f<br>onfigurer le temps d<br>**Valeur par défaut :**|iltrage T34<br>e filtrage de la borne.<br>–|**Type de paramètre :**|Plage (0.00 à 60000.00)|
|**Numéro de**<br>**paramètre :**|2276|**Unité :**|ms|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

###### P 9.5.3.5 Temps de filtrage T34

Configurer le temps de filtrage de la borne.

P 9.5.3.6 Valeur seuil zéro signal T34

<span id="page-327"></span>

Configurer la valeur du seuil zéro signal pour la borne. La réponse à un événement Zéro signal est définie par le paramètre Réponse Zéro signal, numéro 4555.

|**Valeur par défaut :**|-10|**Type de paramètre :**|Plage (-20 à 20)|
|---|---|---|---|
|**Numéro de**|2280|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

###### P 9.5.3.7 Valeur temporisation zéro signal T34

Configurer la valeur de temporisation zéro signal pour la borne. La réponse à un événement Zéro signal est définie par le paramètre Réponse Zéro signal, numéro 4555.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0 à 60)|
|---|---|---|
|**Numéro de**<br>2281|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|

###### P 9.5.3.8 Type de capteur de température T34

Sélectionner le type de capteur de température connecté à la borne.

|**Valeur par défaut :**|0 (Aucun capteur)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1617|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de capteur|Aucun capteur sélectionné.|
|4|Pt1000|Capteur de température Pt1000 (1 kΩ à une température<br>ambiante de 0 °C).|
|5|Ni1000Tk5000|Capteur de température standard Ni1000Tk5000 TC5 (1 kΩ à une<br>température ambiante de 0 °C).|
|6|Ni1000Tk6180|Capteur de température standard Ni1000Tk6180 DIN43760 (1 kΩ à<br>une température ambiante de 0 °C).|
|7|KTY84-1x0|Capteur de température KTY84-1x0 (1 kΩ à une température<br>ambiante de 100 °C).|
|8|KTY84-151|Capteur de température KTY84-151 (950 à 1 000 Ω à une<br>température ambiante de 100 °C).|
|9|KTY84-152|Capteur de température KTY84-152 (1 000 à 1 050 Ω à une<br>température ambiante de 100 °C).|
|10|KTY81/82-1x0|Capteur de température KTY81/82-1x0 (1 kΩ à une température<br>ambiante de 25 °C).|
|11|KTY81/82-121|Capteur de température KTY81/82-121 (980 à 1 000 Ω à une<br>température ambiante de 25 °C).|

<span id="page-328"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|12|KTY81/82-122|Capteur de température KTY81/82-122 (1 000 à 1 020 Ω à une<br>température ambiante de 25 °C).|
|13|KTY81/82-151|Capteur de température KTY81/82-151 (950 à 1 000 Ω à une<br>température ambiante de 25 °C).|
|14|KTY81/82-152|Capteur de température KTY81/82-152 (1 000 à 1 050 Ω à une<br>température ambiante de 25 °C).|
|15|KTY81/82-2x0|Capteur de température KTY81/82-2x0 (2 kΩ à une température<br>ambiante de 25 °C).|
|16|KTY81/82-221|Capteur de température KTY81/82-221 (1 960 à 2 000 Ω à une<br>température ambiante de 25 °C).|
|17|KTY81/82-222|Capteur de température KTY81/82-222 (2 000 à 2 040 Ω à une<br>température ambiante de 25 °C).|
|18|KTY81/82-251|Capteur de température KTY81/82-251 (1 900 à 2 000 Ω à une<br>température ambiante de 25 °C).|
|19|KTY81/82-252|Capteur de température KTY81/82-252 (2 000 à 2 100 Ω à une<br>température ambiante de 25 °C).|
