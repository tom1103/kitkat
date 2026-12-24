# 7.2 Réseau (indice de menu 1)

## 7.2.1 Réglages du réseau (indice de menu 1.2)

#### P 1.2.1 Réglages régionaux

Utiliser le paramètre pour configurer les réglages régionaux. Sélectionner [0] International pour régler P 4.2.2.4 Fréquence nominale sur 50 Hz. Sélectionner [1] Amérique Nord pour régler P 4.2.2.4 Fréquence nominale sur 60 Hz.

|**Valeur par défaut :**|0 [International]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|3|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|International|La valeur par défaut deP 4.2.2.4 Fréquence nominaleest réglée|
|||sur 50 Hz.|
|1|Amérique Nord|La valeur par défaut deP 4.2.2.4 Fréquence nominaleest réglée<br>sur 60 Hz.|

#### P 1.2.2 Type de réseau

Sélectionner la tension, la fréquence et le type d’alimentation.

|**Valeur par défaut :**|12 [380-440V/50Hz]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|200-240 V/50 Hz/réseau IT|
|1|200-240 V/50 Hz/triangle|
|2|200-240 V/50 Hz|
|5|100-110 V/50 Hz/réseau IT|
|6|100-110 V/50 Hz/triangle|

<span id="page-105"></span>

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|7|100-110 V/50 Hz|
|10|380-440 V/50 Hz/réseau IT|
|11|380-440 V/50 Hz/triangle|
|12|380-440V/50Hz|
|20|440-480 V/50 Hz/réseau IT|
|21|440-480 V/50 Hz/triangle|
|22|440-480 V/50 Hz|
|100|200-240 V/60 Hz/réseau IT|
|101|200-240 V/60 Hz/triangle|
|102|200-240 V/60 Hz|
|105|100-110 V/60 Hz/réseau IT|
|106|100-110 V/60 Hz/triangle|
|107|100-110 V/60 Hz|
|110|380-440 V/60 Hz/réseau IT|
|111|380-440 V/60 Hz/triangle|
|112|380-440 V/60 Hz|
|120|440-480 V/60 Hz/réseau IT|
|121|440-480 V/60 Hz/triangle|
|122|440-480 V/60 Hz|

## 7.2.2 Protection du réseau (indice de menu 1.3)

#### P 1.3.1 Action déséq. réseau

Sélectionner une action à prendre par le variateur de fréquence lors de la détection d’un déséquilibre important du réseau. Le fonctionnement en cas de déséquilibre important du réseau réduit la durée de vie du variateur de fréquence. Lorsque [4] Arrêt rapide ou [5] Avertissement rapide est sélectionné, P 1.2.1 Réglages régionaux doit correspondre à la fréquence du réseau réel afin de prévenir les défauts intempestifs.

Les conditions sont considérées comme sévères si le moteur fonctionne continuellement à hauteur de la charge nominale (par exemple, une pompe ou un ventilateur fonctionnant quasiment à la vitesse maximum).

|**Valeur par défaut :**|0 [Arrêt]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1412|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Alarme|Arrêt du variateur de fréquence.|
|1|Avertissement|Émet un avertissement.|

![](../_img/p0105-09.png){width=720px}

<span id="page-106"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|2|Désactivé|Aucune action n’est exécutée.|
|4|Arrêt rapide|Permet une détection rapide pour arrêter le variateur de<br>fréquence. L’option est liée aux paramètresP 2.3.9 Niveau de perte<br>de phase réseau rapideetP 2.3.10 Puissance min. de perte de<br>phase réseau rapide.|
|5|Avertissement rapide|Permettre une détection rapide pour émettre un avertissement.<br>L’option est liée aux paramètresP 2.3.9 Niveau de perte de phase<br>réseau rapideetP 2.3.10 Puissance min. de perte de phase réseau<br>rapide.|
