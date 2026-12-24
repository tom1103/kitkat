# 6.2 Comment contrôler le variateur

## 6.2.1 Présentation

Cette section décrit les codes pouvant être utilisés dans les champs de fonction et de données d’un télégramme du Modbus RTU.

## 6.2.2 Codes de fonction pris en charge par le Modbus RTU

Le Modbus RTU prend en charge l’utilisation des codes de fonction suivants dans le champ de fonction d’un télégramme :

**Tableau 56: Codes de fonction**

|**Fonction**|**Code de fonction (Hex)**|
|---|---|
|Lecture Coils|1|
|Lecture registres de maintien|3|
|Écriture Coil unique|5|
|Écriture registre unique|6|
|Écriture Coils multiples|F|
|Écriture registres multiples|10|
|Obtention compteur événement comm.|B|
|Rapporter l’ID suiveur|11|
|Lecture/écriture registres multiples|17|

<span id="page-102"></span>

**Tableau 57: Codes de fonction**

|**Fonction**|**Code de fonction**|**Code de sous-fonction**|**Sous-fonction**|
|---|---|---|---|
|Diagnostics|8|1|Redémarrer communication|
|||2|Renvoyer registre de diagnostic|
|||10|Nettoyer compteurs et registre<br>de diagnostic|
|||11|Renvoyer comptage message<br>bus|
|||12|Renvoyer comptage erreurs<br>communication bus|
|||13|Renvoyer comptage erreurs sui-<br>veur.|
|||14|Renvoyer comptage messages<br>suiveur.|

## 6.2.3 Codes d’exceptions Modbus

Pour plus d’informations sur la structure d’une réponse d’exception, se reporter au point <u>6.1.7.4.5 Champ de fonction.</u>

**Tableau 58: Codes d’exceptions Modbus**

|**Code**|**Nom**|**Signification**|
|---|---|---|
|1|Fonction non au-<br>torisée|Le code de fonction reçu dans la requête ne correspond pas une action autorisée pour le serveur (ou<br>suiveur). Cela peut venir du fait que le code de fonction n’est applicable qu’à des dispositifs plus récents<br>et n’a pas été implémenté dans l’unité sélectionnée. Cela peut également signifier que le serveur (ou<br>suiveur) est dans un état incorrect pour traiter une demande de ce type, par exemple parce qu’il n’est<br>pas configuré pour renvoyer les valeurs du registre.|
|2|Adresse de don-<br>nées illégale|L’adresse de données reçue dans la requête n’est pas une adresse autorisée pour le serveur (ou suiveur).<br>Plus spécifiquement, la combinaison du numéro de référence et de la longueur du transfert n’est pas<br>valide. Pour un contrôleur avec 100 registres, une requête avec offset de 96 et longueur de 4 réussit,<br>tandis qu’une requête avec offset de 96 et longueur de 5 génère l’exception 02.|
|3|Valeur de données<br>illégale|Une valeur contenue dans le champ de données de la requête n’est pas autorisée pour le serveur (ou<br>suiveur). Cela signale une erreur dans la structure du reste d’une requête complexe, p. ex. la longueur<br>impliquée est incorrecte. Cela NE signifie PAS qu’un élément de données envoyé pour stockage dans<br>un registre présente une valeur en dehors de l’attente du programme d’application, puisque le proto-<br>cole Modbus n’a pas connaissance de la signification d’une valeur particulière dans un registre particu-<br>lier.|
|4|Échec du dispositif<br>suiveur|Une erreur irréparable s’est produite alors que le serveur (ou suiveur) tentait d’effectuer l’action deman-<br>dée.|

<span id="page-103"></span>
