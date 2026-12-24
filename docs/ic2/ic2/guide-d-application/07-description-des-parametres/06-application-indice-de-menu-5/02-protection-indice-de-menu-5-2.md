# 7.6.2 Protection (indice de menu 5.2)

### P 5.2.1 Avertis. référence haute

Utiliser ce paramètre pour définir la limite supérieure pour la plage de référence. Lorsque la référence réelle dépasse cette limite, le bit d’avertissement 19 est réglé au P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque cette limite est atteinte.

|**Valeur par défaut :**|4999,000|**Type de paramètre :**|Plage (-4999,000-4999,000)|
|---|---|---|---|
|**Numéro de**|455|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

### P 5.2.2 Avertis. référence basse

Utiliser ce paramètre pour définir la limite inférieure pour la plage de référence. Lorsque la référence réelle dépasse cette limite, le bit d’avertissement 20 est réglé au P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque cette limite est atteinte.

|**Valeur par défaut :**|-4999,000|**Type de paramètre :**|Plage (-4999,000-4999,000)|
|---|---|---|---|
|**Numéro de**|454|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

### P 5.2.3 Avertis. retour haut

Utiliser ce paramètre pour définir la limite supérieure pour la plage de retour. Lorsque le signal de retour dépasse cette limite, le bit d’avertissement 5 est réglé au P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque cette limite est atteinte.

|**Valeur par défaut :**|4999,000|**Type de paramètre :**|Plage (-4999,000-4999,000)|
|---|---|---|---|
|**Numéro de**|457|**Unité :**|ProcessCtrlUnit|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

### P 5.2.4 Avertis. retour bas

Utiliser ce paramètre pour définir la limite basse pour la plage de retour. Lorsque le signal de retour dépasse cette limite, le bit d’avertissement 6 est réglé au P 5.1.9 Mot état élargi. Le relais de sortie ou la sortie digitale peuvent être configurés pour indiquer cet avertissement. Le voyant d’avertissement du panneau de commande ne s’allume pas lorsque cette limite est atteinte.

<span id="page-145"></span>

|**Valeur par défaut :**|-4999,000|**Type de paramètre :**|Plage (-4999,000-4999,000)|
|---|---|---|---|
|**Numéro de**|456|**Unité :**|ProcessCtrlUnit|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

### P 5.2.9 Fonction charge perdue

Sélectionner une action en cas de détection d’une charge perdue.

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2260|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif|La fonction n’est pas active.|
|1|Avertissement|Le variateur de fréquence continue de fonctionner mais il active|
|||un avertissement. Une sortie digitale du variateur de fréquence ou<br>un bus de communication série transmet un avertissement à un<br>autre équipement.|
|2|Alarme|Le variateur de fréquence cesse de fonctionner et active un<br>défaut. Une sortie digitale du variateur de fréquence ou un bus de<br>communication série transmet un défaut à un autre équipement.|

### P 5.2.10 Niveau de couple de détection de charge perdue

Définir le niveau de couple minimal autorisé en pourcentage par rapport au couple nominal du moteur. La détection de charge perdue peut être activée en dessous de ce niveau.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (5-100)|
|---|---|---|---|
|**Numéro de**|2261|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

### P 5.2.11 Temporisation de détection de charge perdue

Régler la durée minimale pendant laquelle le couple doit être inférieur à la limite de détection avant d’activer l’exception de charge perdue.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0-600)|
|---|---|---|---|
|**Numéro de**|2262|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.2.16 Réponse chien de garde

Utiliser ce paramètre pour sélectionner la fonction de temporisation. Celle-ci s’active si le mot de contrôle n’est pas mis à jour dans le laps de temps spécifié au P 5.2.17 Temporisation chien de garde.

<span id="page-146"></span>

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|804|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Inactif|
|1|Sortie gelée|
|2|Arrêt|
|3|Jogging|
|4|Vitesse max.|
|5|Arrêt et alarme|
|6|Arrêt rapide et alarme|
|7|Sélect.proc.1|
|8|Sélect.proc.2|
|26|Alarme|

### P 5.2.17 Temporisation chien de garde

Utiliser ce paramètre pour saisir le temps maximal théorique séparant la réception de deux télégrammes consécutifs. Si ce temps est dépassé, cela indique que la communication série s’est arrêtée, et la fonction sélectionnée au P 5.2.16 Réponse chien de garde est alors exécutée.

|**Valeur par défaut :**|1,0|**Type de paramètre :**|Plage (0,5-6000,0)|
|---|---|---|---|
|**Numéro de**|803|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|
