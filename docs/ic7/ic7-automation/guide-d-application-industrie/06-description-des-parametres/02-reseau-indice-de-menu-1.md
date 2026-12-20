# 6.2 Réseau (indice de menu 1)

## 6.2.1 Vue d’ensemble du réseau

Ce groupe de paramètres contient les paramètres de configuration et de surveillance de la source d’énergie du système du variateur. Généralement, la source d’énergie est le réseau. Le menu permet également à l’utilisateur de configurer les réglages de protection du réseau et de visualiser l’état du réseau.

## 6.2.2 État du réseau (indice de menu 1.1)

#### P 1.1.1 Fréquence du réseau

Indique la fréquence actuelle du réseau.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|9041|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.2 Tension réseau (RMS)

Indique la tension réseau moyenne (RMS).

|**Valeur par défaut :**<br>NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|

<span id="page-85"></span>

|**Numéro de**|9040|**Unité :**|V|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.3 Tension réseau L1-L2 (RMS)

Indique la tension réseau L1-L2 (RMS).

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9048|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.4 Tension réseau L2-L3 (RMS)

Indique la tension réseau L2-L3 (RMS).

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9049|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.5 Tension réseau L3-L1 (RMS)

Indique la tension réseau L3-L1 (RMS).

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9050|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.6 Déséquilibre de la tension réseau

Indique le déséquilibre de la tension du réseau en %. Une valeur supérieure à 3 % peut indiquer des problèmes de réseau.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|9047|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.7 Distorsion harmonique totale (THDv)

Indique la distorsion harmonique totale de la tension du réseau (THDv) en %.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|9046|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.8 Courant réseau

Indique le courant au point de couplage commun.

<span id="page-86"></span>

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9060|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.9 % courant réseau

Indique le courant au point de couplage commun en % du courant nominal du réseau. Le courant nominal du réseau est défini dans les réglages du réseau.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-1000 à 1000)|
|---|---|---|---|
|**Numéro de**|9061|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.10 % courant actif réseau

Indique le courant actif en % du courant nominal réseau.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-1000 à 1000)|
|---|---|---|---|
|**Numéro de**|9062|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.11 % courant actif réseau

Indique le courant réactif en % du courant nominal du réseau.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**|9063|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.12 Puissance active réseau

Indique la puissance active au point de raccordement au réseau.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|9064|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.13 % puissance active réseau

Indique la puissance active du réseau en % de la puissance nominale du réseau.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-1000 à 1000)|
|---|---|---|---|
|**Numéro de**|9065|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

<span id="page-87"></span>

#### P 1.1.14 Puissance réactive du réseau

Indique la puissance réactive du réseau.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|9051|**Unité :**|kVA|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.15 % puissance réactive réseau

Indique la puissance réactive du réseau en % de la puissance nominale du réseau.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-1000 à 1000)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|9052|**Unité :**|%|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|**1.1.16 Facteur de**<br>ndique le facteur de p<br>**Valeur par défaut :**|**puissance du réseau**<br>uissance du réseau.<br>NA|**Type de paramètre :**|Plage (-1 à 1)|
|**Numéro de**|9053|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 1.1.16 Facteur de puissance du réseau

Indique le facteur de puissance du réseau.

#### P 1.1.25 Courant réseau de phase 1 (RMS)

Indique le courant réseau (RMS) de la phase 1.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|9066|**Unité :**|A|
|**Type de données :**<br>**1.1.26 Courant ré**|REAL<br>**seau de phase 2 (RMS)**|**Type d’accès :**|Lecture seule|
|ndique le courant rés<br>**Valeur par défaut :**|eau (RMS) de la phase 2.<br>NA|**Type de paramètre :**|Plage (0 à 10000)|
|**Numéro de**<br>**paramètre :**|9067|**Unité :**|A|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|**1.1.27 Courant ré**<br>ndique le courant rés<br>**Valeur par défaut :**|**seau de phase 3 (RMS)**<br>eau (RMS) de la phase 3.<br>NA|**Type de paramètre :**|Plage (0 à 10000)|
|**Numéro de**<br>**paramètre :**|9068|**Unité :**|A|

#### P 1.1.26 Courant réseau de phase 2 (RMS)

Indique le courant réseau (RMS) de la phase 2.

#### P 1.1.27 Courant réseau de phase 3 (RMS)

Indique le courant réseau (RMS) de la phase 3.

![](../_img/p0087-17.png){width=701px}

<span id="page-88"></span>

##### Description des paramètres

|**Type de données :**<br>REAL|**Type d’accès :**|Lecture seule|
|---|---|---|

#### P 1.1.28 Harmoniques de courant totales (THC)

Indique les harmoniques de courant totales (THC) du courant de réseau.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|9069|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## 6.2.3 Réglages du réseau (indice de menu 1.2)

#### P 1.2.1 Type de réseau

Sélectionner le type de réseau du système d’alimentation. S’il est réglé sur « Comme type de réseau », la sélection affecte le réglage de « 1.2.2 Filtre RFI » et de « 2.2.1.7 Mode filtre bus CC HF ».

|**Valeur par défaut :**|0 (TN)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2942|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|TN|Variateur connecté à un réseau TN.|
|1|TT|Variateur connecté à un réseau TT.|
|2|IT|Variateur connecté à un réseau IT.|
|3|HRG|Variateur connecté à un réseau haute résistance (HRG).|
|4|Delta mis à la terre|Le variateur est connecté à un réseau delta mis à la terre.|

#### P 1.2.2 Mode filtre RFI

Sélectionner le mode Filtre d’interférences de radiofréquence (RFI).

|**Valeur par défaut :**|\*|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2943|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

<span id="page-89"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Filtre inactif|Le filtre est inactif.|
|1|Filtre actif|Le filtre est actif.|
|2|Le filtre correspond à la sélection du type<br>de réseau|Le filtre est configuré en fonction du type de réseau sélectionné.|

## 6.2.4 Protection du réseau (indice de menu 1.3)

#### P 1.3.1 Réponse fréquence non valide

Sélectionner la réponse en cas de détection d’une fréquence du réseau non valide.

|**Valeur par défaut :**|1 (Défaut)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2337|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Défaut|Le variateur émet un défaut et s’arrête.|
|2|Déclassement auto|Le variateur continue de fonctionner avec des performances<br>déclassées.|

#### P 1.3.2 Réponse absence de phase réseau

Sélectionner la réponse en cas de détection d’absence d’une phase réseau.

|**Valeur par défaut :**|1 (Défaut)|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|2338|**Unité :**<br>–|
|**Type de données :**|UDINT|**Type d’accès :**<br>Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**|
|1|Défaut|Le variateur émet un défaut et s’arrête.|
|2|Déclassement auto|Le variateur continue de fonctionner avec des performances<br>déclassées.|
|3|Avertissement|Le variateur émet un avertissement.|

Voici les sélections pour le paramètre.

#### P 1.3.3 Protection contre la sous-tension

Active la protection contre les sous-tensions. Le variateur disjoncte lorsque la tension réseau est inférieure de 20 % au niveau de la classe de tension sélectionnée. La classe de tension est définie par le paramètre « 2.2.1.1 Classe de tension de l’unité ».

**Valeur par défaut :** 1 (Activé) **Type de paramètre :** Sélection

<span id="page-90"></span>

|**Numéro de**|2344|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0090-03.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

#### P 1.3.9 Réponse au déséquilibre de la tension réseau

Sélectionner le mode de protection contre un déséquilibre du réseau.

|**Valeur par défaut :**|1 (Défaut ou avertissement)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|9056|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Off|Désactive la protection.|
|1|Défaut ou avertissement|Émet un avertissement ou un défaut en cas de détection d’un<br>déséquilibre de la tension réseau.|
|2|Déclassement auto|Le variateur continue de fonctionner avec des performances<br>déclassées.|

#### P 1.3.10 Réponse au pic du réseau

Sélectionner la réponse en cas de surveillance de pics de tension réseau. La réponse protège le variateur en cas de pics importants.

|**Valeur par défaut :**|3 (Avertissement)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2342|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|

<span id="page-91"></span>
