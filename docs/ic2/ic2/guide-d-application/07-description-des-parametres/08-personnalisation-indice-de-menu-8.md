# 7.8 Personnalisation (indice de menu 8)

## 7.8.1 Lect.Paramétr. (indice de menu 8.1)

#### P 8.1.1 Lect.paramétr.

Afficher les affichages définis par l’utilisateur aux paramètres P 8.1.2 Unité lect. déf. par utilis., P 8.1.3 Val. min. lecture déf. par utilis. et P 8.1.4 Val. max. lecture déf. par utilis.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (0,00-9999,00)|
|---|---|---|---|
|**Numéro de**|1609|**Unité :**|CustomReadoutUnit|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture|

#### P 8.1.1 Unité lect. déf. par utilis.

Définir l’unité d’affichage définie par l’utilisateur.

|**Valeur par défaut :**<br>1 [%]|**Type de paramètre :**|Sélection|
|---|---|---|

<span id="page-198"></span>

|**Numéro de**|30|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections disponibles pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Aucun|
|1|%|
|5|PPM|
|10|1/min|
|11|tr/min|
|12|Imp/s|
|20|l/s|
|21|l/min|
|22|l/h|
|23|m³/s|
|24|m³/min|
|25|m³/h|
|30|kg/s|
|31|kg/min|
|32|kg/h|
|33|t/min|
|34|t/h|
|40|m/s|
|41|m/min|
|45|m|
|60|°C|
|70|mbar|
|71|bar|
|72|Pa|
|73|kPa|
|74|m WG|
|80|kW|
|120|GPM|
|121|gal/s|
|122|gal/min|
|123|gal/h|
|124|CFM|

![](../_img/p0198-04.png){width=701px}

<span id="page-199"></span>

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|127|pi³/h|
|140|pi/s|
|141|pi/min|
|160|°F|
|170|psi|
|171|lb/po2|
|172|po WG|
|173|pi WG|
|180|ch|

#### P 8.1.3 Val. min. lecture déf. par utilis.

Définir la valeur d’affichage personnalisée correspondant à la vitesse zéro.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (0,00–999999,99)|
|---|---|---|---|
|**Numéro de**|31|**Unité :**|CustomReadoutUnit|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

#### P 8.1.4 Val. max. déf. par utilis.

Définir la valeur d’affichage personnalisée correspondant à la vitesse limite haute du moteur.

|**Valeur par défaut :**|100,00|**Type de paramètre :**|Plage (0,00–999999,99)|
|---|---|---|---|
|**Numéro de**|32|**Unité :**|CustomReadoutUnit|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

## 7.8.2 Contrôleur logique avancé (indice de menu 8.4)

### 7.8.2.1 Vue d’ensemble du contrôleur logique avancé

Le contrôleur logique avancé, également appelé SLC, est un contrôleur logique qui peut être utilisé avec les opérations logiques du variateur.

Le contrôleur logique avancé gère les séquences via une gestion des événements/actions. Les événements et actions sont chacun numérotés et liés par paires (états), ce qui signifie que, lorsqu’un événement est évalué comme étant TRUE, l’action liée dans chaque état est exécutée. Après cela, l’événement suivant est évalué et l’action qui lui est liée est exécutée et ainsi de suite. Un seul événement est évalué à la fois. Quel que soit l’état dans lequel la séquence s’arrête la dernière fois, la séquence commence toujours à l’état 0. Si un événement est évalué comme étant FALSE, le SLC n’entreprend aucune action pendant l’intervalle de balayage et aucun autre événement n’est évalué. Il est possible de programmer jusqu’à 20 états dans le contrôleur. Lorsque le dernier événement/la dernière action est exécuté(e), la séquence recommence à partir de l’événement/action 0. Voir <u>Illustration 82.</u>

- Régler le P 8.4.2.1 Activer contrôleur sur [1] Activé pour activer le contrôleur de séquence du SLC.

- Régler le P 8.4.2.2 Démarrer contrôleur pour démarrer la fonction de contrôleur de séquence.

- Régler le P 8.4.2.3 Arrêter contrôleur ou désactiver le SLC au P 8.4.2.1 Activer contrôleur pour arrêter la séquence.

- Pour réinitialiser tous les paramètres du SLC, sélectionner [1] Reset SLC au P 8.4.2.4 Reset contrôleur et démarrer la programmation à partir de zéro.

<span id="page-200"></span>

Le contrôleur est commun à tous les process. Si des process sont modifiés pendant l’exécution de la séquence, la séquence se poursuit à partir du dernier état.

![](../_img/p0200-02.png){width=682px}

**Illustration 82: Exemple avec des événements/actions**

**REMARQUE**

Le SLC est actif uniquement en mode distant, et non pas en mode local.

### 7.8.2.2 État (indice de menu 8.4.1)

#### P 8.4.1.1 État contrôleur

Indiquer l’état réel du contrôleur logique avancé (SLC).

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-20)|
|---|---|---|---|
|**Numéro de**|1638|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture|

#### P 8.4.1.2 Compteur A

Afficher la valeur actuelle du compteur A. Les compteurs sont utiles en tant qu’opérandes comparateurs, voir P 8.4.3.1 Opérande comparateur. La valeur peut être réinitialisée ou modifiée via les entrées digitales (groupe de paramètres P 9.4 Entrées/sorties digitales) ou via une action SLC (P 8.4.6.2 Action).

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-32768–32767)|
|---|---|---|---|
|**Numéro de**|1672|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

#### P 8.4.1.3 Compteur B

Afficher la valeur actuelle du compteur B. Les compteurs sont utiles en tant qu’opérandes comparateurs, voir P 8.4.3.1 Opérande comparateur. La valeur peut être réinitialisée ou modifiée via les entrées digitales (groupe de paramètres P 9.4 Entrées/sorties digitales) ou via une action SLC (P 8.4.6.2 Action).

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-32768–32767)|
|---|---|---|---|
|**Numéro de**|1673|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

<span id="page-201"></span>

### 7.8.2.3 Réglages du SLC (indice de menu 8.4.2)

Utiliser les réglages du SLC pour activer, désactiver et réinitialiser le contrôle logique avancé.

#### P 8.4.2.1 Activer contrôleur

Activer ou désactiver le contrôle logique avancé.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1300|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif|Permettre le démarrage du contrôle logique avancé en présence|
|||d’un ordre de démarrage, p. ex. via une entrée digitale.|
|1|Actif|Désactiver le contrôle logique avancé.|

#### P 8.4.2.2 Démarrer contrôleur

Sélectionner la condition (TRUE ou FALSE) qui active le contrôleur logique avancé.

|**Valeur par défaut :**|39|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1301|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|FALSE|Saisit FALSE dans la règle logique.|
|1|TRUE|Saisit TRUE dans la règle logique.|
|2|Fonctionnement|VoirP 9.4.3.1 Fonction relais [5]pour une description.|
|3|Dans gamme|VoirP 9.4.3.1 Fonction relais [7]pour une description.|
|4|À la référence|VoirP 9.4.3.1 Fonction relais [8]pour une description.|
|7|Hors gamme courant|VoirP 9.4.3.1 Fonction relais [12]pour une description.|
|8|I inf. basse|VoirP 9.4.3.1 Fonction relais [13]pour une description.|
|9|I sup. haute|VoirP 9.4.3.1 Fonction relais [14]pour une description.|
|16|Avertis.thermiq.|VoirP 9.4.3.1 Fonction relais [21]pour une description.|
|17|Tens.sect.horsplage|La tension réseau n’est pas dans la plage de tension spécifiée.|
|18|Inversion|VoirP 9.4.3.1 Fonction relais [25]pour une description.|
|19|Avertissement|Un avertissement est actif.|
|20|Défaut (Déclenchement)|Un défaut de déclenchement est actif.|
|21|Défaut (alarme verrouillée)|Un défaut alarme verrouillée est actif.|

![](../_img/p0201-13.png){width=720px}

<span id="page-202"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|22|Comparateur 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|23|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|24|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|25|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|26|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|27|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|28|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|29|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|33|Entrée DIG T13|Utiliser la valeur de DI1 dans la règle logique.|
|34|Entrée DIG T14|Utiliser la valeur de DI2 dans la règle logique.|
|35|Entrée DIG T15|Utiliser la valeur de DIO dans la règle logique.|
|36|Entrée DIG T17|Utiliser la valeur de DI3 dans la règle logique.|
|39|Start command|Cet événement est TRUE si le variateur de fréquence est démarré<br>par quelque moyen que ce soit (entrée digitale ou autre).|
|40|Variateur arrêté|Cet événement est TRUE si le variateur de fréquence est arrêté ou<br>mis en roue libre par quelque moyen que ce soit (entrée digitale<br>ou autre).|
|42|Arrêt reset auto|Un auto-reset est effectué.|
|50|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|51|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|60|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|61|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|83|Charge perdue|La perte de charge est effectuée.|

#### P 8.4.2.3 Arrêter contrôleur

Sélectionner la condition (TRUE ou FALSE) qui désactive le contrôleur logique avancé.

|**Valeur par défaut :**|40|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1302|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|FALSE|Saisit FALSE dans la règle logique.|
|1|TRUE|Saisit TRUE dans la règle logique.|
|2|Fonctionnement|VoirP 9.4.3.1 Fonction relais [5]pour une description.|
|3|Dans gamme|VoirP 9.4.3.1 Fonction relais [7]pour une description.|

![](../_img/p0202-07.png){width=701px}

<span id="page-203"></span>

|**Numéro de**<br>|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|4|À la référence|VoirP 9.4.3.1 Fonction relais [8]pour une description.|
|7|Hors gamme courant|VoirP 9.4.3.1 Fonction relais [12]pour une description.|
|8|I inf. basse|VoirP 9.4.3.1 Fonction relais [13]pour une description.|
|9|I sup. haute|VoirP 9.4.3.1 Fonction relais [14]pour une description.|
|16|Avertis.thermiq.|VoirP 9.4.3.1 Fonction relais [21]pour une description.|
|17|Tens.sect.horsplage|La tension réseau n’est pas dans la plage de tension spécifiée.|
|18|Inversion|VoirP 9.4.3.1 Fonction relais [25]pour une description.|
|19|Avertissement|Un avertissement est actif.|
|20|Défaut (Déclenchement)|Un défaut de déclenchement est actif.|
|21|Défaut (alarme verrouillée)|Un défaut alarme verrouillée est actif.|
|22|Comparateur 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|23|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|24|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|25|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|26|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|27|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|28|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|29|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|30|Temporisation 0|Utiliser le résultat de la temporisation 0 dans la règle logique.|
|31|Temporisation 1|Utiliser le résultat de la temporisation 1 dans la règle logique.|
|32|Temporisation 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|33|Entrée DIG T13|Utiliser la valeur de DI1 dans la règle logique.|
|34|Entrée DIG T14|Utiliser la valeur de DI2 dans la règle logique.|
|35|Entrée DIG T15|Utiliser la valeur de DIO dans la règle logique.|
|36|Entrée DIG T17|Utiliser la valeur de DI3 dans la règle logique.|
|39|Start command|Cet événement est TRUE si le variateur de fréquence est démarré<br>par quelque moyen que ce soit (entrée digitale ou autre).|
|40|Variateur arrêté|Cet événement est TRUE si le variateur de fréquence est arrêté ou<br>mis en roue libre par quelque moyen que ce soit (entrée digitale<br>ou autre).|
|42|Arrêt reset auto|Un auto-reset est effectué.|
|50|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|51|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|60|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|61|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|70|Temporisation 3|Utiliser le résultat de la temporisation 3 dans la règle logique.|
|71|Temporisation 4|Utiliser le résultat de la temporisation 4 dans la règle logique.|

![](../_img/p0203-02.png){width=720px}

<span id="page-204"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|72|Temporisation 5|Utiliser le résultat de la temporisation 5 dans la règle logique.|
|73|Temporisation 6|Utiliser le résultat de la temporisation 6 dans la règle logique.|
|74|Temporisation 7|Utiliser le résultat de la temporisation 7 dans la règle logique.|
|83|Charge perdue|La perte de charge est effectuée.|

#### P 8.4.2.4 Reset contrôleur

Sélectionner pour réinitialiser les paramètres aux réglages par défaut.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1303|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de reset SLC|Pas de reset SLC.|
|1|Reset SLC|Réinitialiser tous les paramètres du SLC aux réglages par défaut.|

### 7.8.2.4 Comparateurs (indice de menu 8.4.3)

Les comparateurs sont utilisés pour comparer des variables continues (c.-à-d. fréquence de sortie, courant de sortie, entrée analogique, etc.) à des valeurs prédéfinies fixes.

|P 8.4.3.1<br>Opérande comparateur|P 8.4.3.2<br>Opérateur comparateur|30bv191.10|
|---|---|---|
||=|e|
|P 8.4.3.3|TRUE plus long que.||
|Valeur comparateur|. . .<br>. . .||

**Illustration 83: Paramètres de comparateur**

De plus, les valeurs digitales sont comparées à des valeurs de temps fixes. Voir l’explication au P 8.4.3.1 Opérande comparateur. Les comparateurs sont évalués une fois par intervalle de balayage. Utiliser le résultat (TRUE ou FALSE) directement. Tous les paramètres de ce groupe sont des paramètres de tableau avec un indice de 0 à 5. Choisir l’indice 0 pour programmer le comparateur 0, l’indice 1 pour programmer le comparateur 1, etc.

#### P 8.4.3.1 Opérande comparateur

Sélectionner la variable qui doit être surveillée par le comparateur. C’est un paramètre sous forme de tableau contenant les comparateurs 0 à 5.

|**Valeur par défaut :**|1|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1310|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

<span id="page-205"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Le comparateur est désactivé.|
|1|Référence|Référence distante résultante (non locale) en pourcentage.|
|2|Retour|Retour en Hz.|
|3|Vit. moteur|Vitesse du moteur en Hz.|
|4|Courant du moteur|Courant du moteur en A.|
|6|Puissance moteur|Puissance moteur en [kW] ou [ch].|
|7|Tension du moteur|Tension du moteur en [V].|
|8|Tension du bus CC|Tension bus-CC en [V].|
|12|Entrée ANA AI33|Exprimé sous la forme d’une valeur réelle.|
|13|Entrée ANA AI34|Exprimé sous la forme d’une valeur réelle.|
|19|Entrée impuls FI18|Exprimé sous la forme d’une valeur réelle.|
|20|N° défaut|Indique le numéro du défaut.|
|30|Compteur A|Nombre de comptages.|
|31|Compteur B|Nombre de comptages.|

#### P 8.4.3.2 Opérateur comparateur

Sélectionner l’opérateur à utiliser dans la comparaison. C’est un paramètre sous forme de tableau contenant les opérateurs des comparateurs 0 à 5.

|**Valeur par défaut :**|0|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|1311|**Unité :**<br>–|
|**Type de données :**|enum|**Type d’accès :**<br>Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**|
|0|Inférieur à (<)|Le résultat de l’évaluation est TRUE si la variable sélectionnée auP<br>8.4.3.1 Opérande comparateurest inférieure à la valeur fixe duP<br>8.4.3.3 Valeur comparateur. Le résultat de l’évaluation est FALSE<br>si la variable sélectionnée auP 8.4.3.1 Opérande comparateurest<br>supérieure à la valeur fixe duP 8.4.3.3 Valeur comparateur.|
|1|Environ égal (~)|Le résultat de l’évaluation est TRUE si la variable sélectionnée auP<br>8.4.3.1 Opérande comparateurest environ égale à la valeur fixe du<br>P 8.4.3.3 Valeur comparateur.|
|2|Supérieur à (>)|Logique inversée de la sélection 0.|

Voici les sélections pour le paramètre.

#### P 8.4.3.3 Valeur comparateur

Saisir le « niveau de déclenchement » de la variable surveillée par ce comparateur. C’est un paramètre de tableau qui contient les valeurs des comparateurs 0 à 5.

<span id="page-206"></span>

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-9999000-9999000)|
|---|---|---|---|
|**Numéro de**|1312|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

### 7.8.2.5 Temporisations (indice de menu 8.4.4)

Utiliser les résultats de temporisation pour définir un événement (P 8.4.6.1 Événement) ou comme entrée booléenne dans une règle logique (P 8.4.5.1 Règle logique booléenne 1, P 8.4.5.3 Règle logique booléenne 2 ou P 8.4.5.5 Règle logique booléenne 3).

Lorsque la valeur de temporisation est expirée, la temporisation passe de l’état FALSE à l’état TRUE.

#### P 8.4.4.1 Temporisation

Saisir la valeur de durée de la tempo. programmée (sortie FALSE). Une temporisation est FALSE uniquement si elle est déclenchée par une action (voir P 8.4.6.2 Action [29-31] et P 8.4.6.2 Action [70-74] Tempo début X) et jusqu’à l’expiration de la temporisation. C’est un paramètre sous forme de tableau contenant les temporisations 0 à 7.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–360000)|
|---|---|---|---|
|**Numéro de**|1320|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

### 7.8.2.6 Règles logiques (indice de menu 8.4.5)

Associer jusqu’à trois entrées booléennes (entrées TRUE/FALSE) à partir des temporisateurs, comparateurs, entrées digitales, bits d’état et événements à l’aide des opérateurs logiques ET, OU, PAS. Sélectionner les entrées booléennes pour le calcul aux P 8.4.5.1 Règle logique booléenne 1, P 8.4.5.3 Règle logique booléenne 2 et P 8.4.5.5 Règle logique booléenne 3. Définir les opérateurs utilisés pour associer de manière logique les entrées sélectionnées aux P 8.4.5.2 Opérateur de règle logique 1 et P 8.4.5.4 Opérateur de règle logique 2.

![](../_img/p0206-10.png){width=328px}

![](../_img/p0206-11.png){width=106px}

**Illustration 84: Paramètres des règles logiques**

#### Priorité de calcul

Les résultats des P 8.4.5.1 Règle logique booléenne 1, P 8.4.5.2 Opérateur de règle logique 1 et P 8.4.5.3 Règle logique booléenne 2 sont calculés en premier. Le résultat (TRUE/FALSE) de ce calcul est combiné avec les réglages des P 8.4.5.4 Opérateur de règle logique 2 et P 8.4.5.5 Règle logique booléenne 3, ce qui donne le résultat final (TRUE/FALSE) de la règle logique.

#### P 8.4.5.1 Règle logique booléenne 1

Sélectionner la première entrée booléenne (TRUE ou FALSE) pour la règle logique sélectionnée. C’est un paramètre sous forme de tableau contenant les règles logiques 0 à 5.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1340|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

![](../_img/p0206-18.png){width=701px}

<span id="page-207"></span>

##### Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|FALSE|Saisit FALSE dans la règle logique.|
|1|TRUE|Saisit TRUE dans la règle logique.|
|2|Fonctionnement|VoirP 9.4.3.1 Fonction relais [5]pour une description.|
|3|Dans gamme|VoirP 9.4.3.1 Fonction relais [7]pour une description.|
|4|À la référence|VoirP 9.4.3.1 Fonction relais [8]pour une description.|
|7|Hors gamme courant|VoirP 9.4.3.1 Fonction relais [12]pour une description.|
|8|I inf. basse|VoirP 9.4.3.1 Fonction relais [13]pour une description.|
|9|I sup. haute|VoirP 9.4.3.1 Fonction relais [14]pour une description.|
|16|Avertis.thermiq.|VoirP 9.4.3.1 Fonction relais [21]pour une description.|
|17|Tens.sect.horsplage|La tension réseau n’est pas dans la plage de tension spécifiée.|
|18|Inversion|VoirP 9.4.3.1 Fonction relais [25]pour une description.|
|19|Avertissement|Un avertissement est actif.|
|20|Défaut (Déclenchement)|Un défaut de déclenchement est actif.|
|21|Défaut (alarme verrouillée)|Un défaut alarme verrouillée est actif.|
|22|Comparateur 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|23|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|24|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|25|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|26|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|27|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|28|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|29|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|30|Temporisation 0|Utiliser le résultat de la temporisation 0 dans la règle logique.|
|31|Temporisation 1|Utiliser le résultat de la temporisation 1 dans la règle logique.|
|32|Temporisation 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|33|Entrée DIG T13|Utiliser la valeur de DI1 dans une règle logique.|
|34|Entrée DIG T14|Utiliser la valeur de DI2 dans une règle logique.|
|35|Entrée DIG T15|Utiliser la valeur de DIO dans une règle logique.|
|36|Entrée DIG T17|Utiliser la valeur de DI3 dans une règle logique.|
|39|Start command|Cet événement est TRUE si le variateur de fréquence est démarré<br>par quelque moyen que ce soit (entrée digitale ou autre).|
|40|Variateur arrêté|Cet événement est TRUE si le variateur de fréquence est arrêté ou<br>mis en roue libre par quelque moyen que ce soit (entrée digitale<br>ou autre).|
|42|Arrêt reset auto|Un auto-reset est effectué.|
|50|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|

![](../_img/p0207-03.png){width=720px}

<span id="page-208"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|51|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|60|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|61|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|70|Temporisation 3|Utiliser le résultat de la temporisation 3 dans la règle logique.|
|71|Temporisation 4|Utiliser le résultat de la temporisation 4 dans la règle logique.|
|72|Temporisation 5|Utiliser le résultat de la temporisation 5 dans la règle logique.|
|73|Temporisation 6|Utiliser le résultat de la temporisation 6 dans la règle logique.|
|74|Temporisation 7|Utiliser le résultat de la temporisation 7 dans la règle logique.|
|83|Charge perdue|La perte de charge est effectuée.|

#### P 8.4.5.2 Opérateur de règle logique 1

Sélectionner le premier opérateur logique à utiliser sur les entrées booléennes à partir des P 8.4.5.1 Règle logique booléenne 1 et P 8.4.5.3 Règle logique booléenne 2. C’est un paramètre sous forme de tableau contenant les opérateurs logiques 0 à 5.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1341|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Ignore lesP 8.4.5.3 Règle logique booléenne 2,P 8.4.5.4 Opérateur<br>de règle logique 2etP 8.4.5.5 Règle logique booléenne 3.|
|1|ET|Évalue l’expressionP 8.4.5.1 Règle logique booléenne 1ETP 8.4.5.3<br>Règle logique booléenne 2.|
|2|OU|Évalue l’expressionP 8.4.5.1 Règle logique booléenne 1OUP<br>8.4.5.3 Règle logique booléenne 2.|
|3|ET NON|Évalue l’expressionP 8.4.5.1 Règle logique booléenne 1ET NONP<br>8.4.5.3 Règle logique booléenne 2.|
|4|OU NON|Évalue l’expressionP 8.4.5.1 Règle logique booléenne 1OU NONP<br>8.4.5.3 Règle logique booléenne 2.|
|5|NON ET|Évalue l’expression NONP 8.4.5.1 Règle logique booléenne 1ETP<br>8.4.5.3 Règle logique booléenne 2.|
|6|NON OU|Évalue l’expression NONP 8.4.5.1 Règle logique booléenne 1OUP<br>8.4.5.3 Règle logique booléenne 2.|
|7|NON ET NON|Évalue l’expression NONP 8.4.5.1 Règle logique booléenne 1ET<br>NONP 8.4.5.3 Règle logique booléenne 2.|
|8|NON OU NON|Évalue l’expression NONP 8.4.5.1 Règle logique booléenne 1OU<br>NONP 8.4.5.3 Règle logique booléenne 2.|

<span id="page-209"></span>

#### P 8.4.5.3 Règle logique booléenne 2

Sélectionner la deuxième entrée booléenne (TRUE ou FALSE) pour la règle logique sélectionnée. C’est un paramètre sous forme de tableau contenant les règles logiques 0 à 5.

|**Valeur par défaut :**|0|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|1342|**Unité :**<br>–|
|**Type de données :**|enum|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|FALSE|Saisit FALSE dans la règle logique.|
|1|TRUE|Saisit TRUE dans la règle logique.|
|2|Fonctionnement|VoirP 9.4.3.1 Fonction relais [5]pour une description.|
|3|Dans gamme|VoirP 9.4.3.1 Fonction relais [7]pour une description.|
|4|À la référence|VoirP 9.4.3.1 Fonction relais [8]pour une description.|
|7|Hors gamme courant|VoirP 9.4.3.1 Fonction relais [12]pour une description.|
|8|I inf. basse|VoirP 9.4.3.1 Fonction relais [13]pour une description.|
|9|I sup. haute|VoirP 9.4.3.1 Fonction relais [14]pour une description.|
|16|Avertis.thermiq.|VoirP 9.4.3.1 Fonction relais [21]pour une description.|
|17|Tens.sect.horsplage|La tension réseau n’est pas dans la plage de tension spécifiée.|
|18|Inversion|VoirP 9.4.3.1 Fonction relais [25]pour une description.|
|19|Avertissement|Un avertissement est actif.|
|20|Défaut (Déclenchement)|Un défaut de déclenchement est actif.|
|21|Défaut (alarme verrouillée)|Un défaut alarme verrouillée est actif.|
|22|Comparateur 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|23|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|24|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|25|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|26|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|27|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|28|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|29|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|30|Temporisation 0|Utiliser le résultat de la temporisation 0 dans la règle logique.|
|31|Temporisation 1|Utiliser le résultat de la temporisation 1 dans la règle logique.|
|32|Temporisation 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|33|Entrée DIG T13|Utiliser la valeur de DI1 dans une règle logique.|
|34|Entrée DIG T14|Utiliser la valeur de DI2 dans une règle logique.|
|35|Entrée DIG T15|Utiliser la valeur de DIO dans une règle logique.|
|36|Entrée DIG T17|Utiliser la valeur de DI3 dans une règle logique.|

![](../_img/p0209-04.png){width=720px}

<span id="page-210"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|39|Start command|Cet événement est TRUE si le variateur de fréquence est démarré<br>par quelque moyen que ce soit (entrée digitale ou autre).|
|40|Variateur arrêté|Cet événement est TRUE si le variateur de fréquence est arrêté ou<br>mis en roue libre par quelque moyen que ce soit (entrée digitale<br>ou autre).|
|42|Arrêt reset auto|Un auto-reset est effectué.|
|50|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|51|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|60|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|61|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|70|Temporisation 3|Utiliser le résultat de la temporisation 3 dans la règle logique.|
|71|Temporisation 4|Utiliser le résultat de la temporisation 4 dans la règle logique.|
|72|Temporisation 5|Utiliser le résultat de la temporisation 5 dans la règle logique.|
|73|Temporisation 6|Utiliser le résultat de la temporisation 6 dans la règle logique.|
|74|Temporisation 7|Utiliser le résultat de la temporisation 7 dans la règle logique.|
|83|Charge perdue|La perte de charge est effectuée.|

#### P 8.4.5.4 Opérateur de règle logique 2

Sélectionner le deuxième opérateur logique à utiliser sur les entrées booléennes calculées dans les P 8.4.5.1 Règle logique booléenne 1, P 8.4.5.2 Opérateur de règle logique 1 et P 8.4.5.3 Règle logique booléenne 2 et sur l’entrée booléenne à partir du P 8.4.5.5 Règle logique booléenne 3. C’est un paramètre sous forme de tableau contenant les opérateurs logiques 0 à 5.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1343|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Ignore leP 8.4.5.5 Règle logique booléenne 3.|
|1|ET|Évalue l’expression [P 8.4.5.1 Règle logique booléenne 1 P 8.4.5.3<br>Règle logique booléenne 2] ETP 8.4.5.5 Règle logique booléenne 3.|
|2|OU|Évalue l’expression [P 8.4.5.1 Règle logique booléenne 1/P 8.4.5.3<br>Règle logique booléenne 2] OUP 8.4.5.5 Règle logique booléenne<br>3.|
|3|ET NON|Évalue l’expression [P 8.4.5.1 Règle logique booléenne 1 P 8.4.5.3<br>Règle logique booléenne 2] ET NONP 8.4.5.5 Règle logique<br>booléenne 3.|

<span id="page-211"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|4|OU NON|Évalue l’expression [P 8.4.5.1 Règle logique booléenne 1/P 8.4.5.3<br>Règle logique booléenne 2] OU NONP 8.4.5.5 Règle logique<br>booléenne 3.|
|5|NON ET|Évalue l’expression NON [P 8.4.5.1 Règle logique booléenne 1<br>P 8.4.5.3 Règle logique booléenne 2] ETP 8.4.5.5 Règle logique<br>booléenne 3.|
|6|NON OU|Évalue l’expression NON [P 8.4.5.1 Règle logique booléenne 1/P<br>8.4.5.3 Règle logique booléenne 2] OUP 8.4.5.5 Règle logique<br>booléenne 3.|
|7|NON ET NON|Évalue l’expression NON [P 8.4.5.1 Règle logique booléenne 1 P<br>8.4.5.3 Règle logique booléenne 2] ET NONP 8.4.5.5 Règle logique<br>booléenne 3.|
|8|NON OU NON|Évalue l’expression NON [P 8.4.5.1 Règle logique booléenne 1/P<br>8.4.5.3 Règle logique booléenne 2] OU NONP 8.4.5.5 Règle logique<br>booléenne 3.|

#### P 8.4.5.5 Règle logique booléenne 3

Sélectionner la troisième entrée booléenne (TRUE ou FALSE) pour la règle logique sélectionnée. C’est un paramètre sous forme de tableau contenant les règles logiques 0 à 5.

|**Valeur par défaut :**|0|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**|1344|**Unité :**<br>–|
|**paramètre :**|||
|**Type de données :**|enum|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|FALSE|Saisit FALSE dans la règle logique.|
|1|TRUE|Saisit TRUE dans la règle logique.|
|2|Fonctionnement|VoirP 9.4.3.1 Fonction relais [5]pour une description.|
|3|Dans gamme|VoirP 9.4.3.1 Fonction relais [7]pour une description.|
|4|À la référence|VoirP 9.4.3.1 Fonction relais [8]pour une description.|
|7|Hors gamme courant|VoirP 9.4.3.1 Fonction relais [12]pour une description.|
|8|I inf. basse|VoirP 9.4.3.1 Fonction relais [13]pour une description.|
|9|I sup. haute|VoirP 9.4.3.1 Fonction relais [14]pour une description.|
|16|Avertis.thermiq.|VoirP 9.4.3.1 Fonction relais [21]pour une description.|
|17|Tens.sect.horsplage|La tension réseau n’est pas dans la plage de tension spécifiée.|
|18|Inversion|VoirP 9.4.3.1 Fonction relais [25]pour une description.|
|19|Avertissement|Un avertissement est actif.|
|20|Défaut (Déclenchement)|Un défaut de déclenchement est actif.|
|21|Défaut (alarme verrouillée)|Un défaut alarme verrouillée est actif.|

![](../_img/p0211-05.png){width=720px}

<span id="page-212"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|22|Comparateur 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|23|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|24|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|25|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|26|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|27|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|28|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|29|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|30|Temporisation 0|Utiliser le résultat de la temporisation 0 dans la règle logique.|
|31|Temporisation 1|Utiliser le résultat de la temporisation 1 dans la règle logique.|
|32|Temporisation 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|33|Entrée DIG T13|Utiliser la valeur de DI1 dans une règle logique.|
|34|Entrée DIG T14|Utiliser la valeur de DI2 dans une règle logique.|
|35|Entrée DIG T15|Utiliser la valeur de DIO dans une règle logique.|
|36|Entrée DIG T17|Utiliser la valeur de DI3 dans une règle logique.|
|39|Start command|Cet événement est TRUE si le variateur de fréquence est démarré<br>par quelque moyen que ce soit (entrée digitale ou autre).|
|40|Variateur arrêté|Cet événement est TRUE si le variateur de fréquence est arrêté ou<br>mis en roue libre par quelque moyen que ce soit (entrée digitale<br>ou autre).|
|42|Arrêt reset auto|Un auto-reset est effectué.|
|50|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|51|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|60|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|61|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|70|Temporisation 3|Utiliser le résultat de la temporisation 3 dans la règle logique.|
|71|Temporisation 4|Utiliser le résultat de la temporisation 4 dans la règle logique.|
|72|Temporisation 5|Utiliser le résultat de la temporisation 5 dans la règle logique.|
|73|Temporisation 6|Utiliser le résultat de la temporisation 6 dans la règle logique.|
|74|Temporisation 7|Utiliser le résultat de la temporisation 7 dans la règle logique.|
|83|Charge perdue|La perte de charge est effectuée.|

### 7.8.2.7 État (indice de menu 8.4.6)

#### P 8.4.6.1 Événement

Sélectionner l’entrée booléenne (TRUE ou FALSE) pour définir l’événement de contrôleur logique avancé. C’est un paramètre sous forme de tableau contenant les événements de SLC 0 à 19.

|**Valeur par défaut :**<br>0|**Type de paramètre :**|Sélection|
|---|---|---|

<span id="page-213"></span>

|**Numéro de**|1351|**Unité :**<br>–|
|---|---|---|
|**paramètre :**|||
|**Type de données :**|enum|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|FALSE|Saisit FALSE dans la règle logique.|
|1|TRUE|Saisit TRUE dans la règle logique.|
|2|Fonctionnement|VoirP 9.4.3.1 Fonction relais [5]pour une description.|
|3|Dans gamme|VoirP 9.4.3.1 Fonction relais [7]pour une description.|
|4|À la référence|VoirP 9.4.3.1 Fonction relais [8]pour une description.|
|7|Hors gamme courant|VoirP 9.4.3.1 Fonction relais [12]pour une description.|
|8|I inf. basse|VoirP 9.4.3.1 Fonction relais [13]pour une description.|
|9|I sup. haute|VoirP 9.4.3.1 Fonction relais [14]pour une description.|
|16|Avertis.thermiq.|VoirP 9.4.3.1 Fonction relais [21]pour une description.|
|17|Tens.sect.horsplage|La tension réseau n’est pas dans la plage de tension spécifiée.|
|18|Inversion|VoirP 9.4.3.1 Fonction relais [25]pour une description.|
|19|Avertissement|Un avertissement est actif.|
|20|Défaut (Déclenchement)|Un défaut de déclenchement est actif.|
|21|Défaut (alarme verrouillée)|Un défaut alarme verrouillée est actif.|
|22|Comparateur 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|23|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|24|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|25|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|26|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|27|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|28|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|29|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|30|Temporisation 0|Utiliser le résultat de la temporisation 0 dans la règle logique.|
|31|Temporisation 1|Utiliser le résultat de la temporisation 1 dans la règle logique.|
|32|Temporisation 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|33|Entrée DIG T13|Utiliser la valeur de DI1 dans une règle logique.|
|34|Entrée DIG T14|Utiliser la valeur de DI2 dans une règle logique.|
|35|Entrée DIG T15|Utiliser la valeur de DIO dans une règle logique.|
|36|Entrée DIG T17|Utiliser la valeur de DI3 dans une règle logique.|
|39|Start command|Cet événement est TRUE si le variateur de fréquence est démarré|
|||par quelque moyen que ce soit (entrée digitale ou autre).|

<span id="page-214"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|40|Variateur arrêté|Cet événement est TRUE si le variateur de fréquence est arrêté ou<br>mis en roue libre par quelque moyen que ce soit (entrée digitale<br>ou autre).|
|42|Arrêt reset auto|Un auto-reset est effectué.|
|50|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|51|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|60|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|61|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|70|Temporisation 3|Utiliser le résultat de la temporisation 3 dans la règle logique.|
|71|Temporisation 4|Utiliser le résultat de la temporisation 4 dans la règle logique.|
|72|Temporisation 5|Utiliser le résultat de la temporisation 5 dans la règle logique.|
|73|Temporisation 6|Utiliser le résultat de la temporisation 6 dans la règle logique.|
|74|Temporisation 7|Utiliser le résultat de la temporisation 7 dans la règle logique.|
|83|Charge perdue|La perte de charge est effectuée.|

#### P 8.4.6.2 Action

Sélectionner l’action correspondant à l’événement SLC. Les actions sont exécutées lorsque l’événement correspondant (défini au P 8.4.6.1 Événement) est évalué comme étant TRUE. C’est un paramètre sous forme de tableau contenant les actions de SLC 0 à 19.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1352|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|La fonction est désactivée.|
|1|Aucune action|Aucune action n’est exécutée.|
|2|Sélect.proc.1|Remplace le process actif par le process 1.|
|3|Sélect.proc.2|Remplace le process actif par le process 2.|
|10|Réf. prédéf. 0|Sélectionne la référence prédéfinie 0.|
|11|Réf. prédéf. 1|Sélectionne la référence prédéfinie 1.|
|12|Réf. prédéf. 2|Sélectionne la référence prédéfinie 2.|
|13|Réf. prédéf. 3|Sélectionne la référence prédéfinie 3.|
|14|Réf. prédéf. 4|Sélectionne la référence prédéfinie 4.|
|15|Réf. prédéf. 5|Sélectionne la référence prédéfinie 5.|
|16|Réf. prédéf. 6|Sélectionne la référence prédéfinie 6.|
|17|Réf. prédéf. 7|Sélectionne la référence prédéfinie 7.|

![](../_img/p0214-07.png){width=701px}

<span id="page-215"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|18|Sélect. Rampe 1|Sélectionne la rampe 1.|
|19|Sélect. Rampe 2|Sélectionne la rampe 2.|
|22|Run|Émet un ordre de démarrage à destination du variateur.|
|23|Fonction sens antihor|Émet un ordre de démarrage inversé à destination du variateur.|
|24|Arrêt|Émet un ordre d’arrêt à destination du variateur.|
|25|Arrêt rapide|Émet un ordre d’arrêt rapide à destination du variateur.|
|26|Freinage CC|Émet un ordre de freinage CC à destination du variateur.|
|27|Roue libre|Le variateur passe immédiatement en roue libre. Tous les ordres<br>d’arrêt y compris celui de roue libre arrête le SLC.|
|28|Sortie gelée|Gèle la fréquence de sortie.|
|29|Tempo début 0|Démarre la temporisation 0.|
|30|Tempo début 1|Démarre la temporisation 1.|
|31|Tempo début 2|Démarre la temporisation 2.|
|32|Déf. sort. dig. A bas|Régler la sortie digitale A sur bas.|
|33|Déf. sort. dig. B bas|Régler la sortie digitale B sur bas.|
|38|Déf. sort. dig. A haut|Régler la sortie digitale A sur haut.|
|39|Déf. sort. dig. B haut|Régler la sortie digitale B sur haut.|
|60|Reset compteur A|Remet le compteur A à 0.|
|61|Reset compteur B|Remet le compteur B à 0.|
|70|Dém. Tempo.3|Démarre la temporisation 3.|
|71|Dém. Tempo.4|Démarre la temporisation 4.|
|72|Dém. Tempo.5|Démarre la temporisation 5.|
|73|Dém. Tempo.6|Démarre la temporisation 6.|
|74|Dém. Tempo.7|Démarre la temporisation 7.|
|100|Réinitialiser défaut|Réinitialiser le défaut.|
