# 6.1 Présentation des descriptions des paramètres

## 6.1.1 Lecture du tableau des paramètres

Le guide d’application comprend des tableaux donnant un aperçu des paramètres. Les descriptions suivantes expliquent comment lire les paramètres.

-1 2 3 45 6 7 8

- **Illustration 58: Lecture du tableau des paramètres 1** L’indice et le nom du paramètre. Les indices de paramètres **2** Texte d’aide du paramètre visible sur le panneau de commencent par un P. commande et MyDrive® Insight.

- **3** Réglage d’usine par défaut. **4** Unité du paramètre. Si le paramètre est un paramètre d’affichage d’état, la valeur par défaut est NA.

- **5** Type de données du paramètre. Voir <u>6.1.2 Explication des</u> **6** Type de paramètre. Les paramètres ont des plages de <u>types de données.</u> valeurs ou des sélections définies. Voir 6.1.3 <u>Explication des types de paramètres.</u>

- **7** Type d’accès du paramètre. Voir <u>6.1.4 Explication des types</u> **8** Numéro de paramètre unique, correspondant à la <u>d’accès.</u> programmation du PLC.

**Illustration 58: Lecture du tableau des paramètres**

## 6.1.2 Explication des types de données

Le tableau suivant donne un aperçu des types de données utilisés dans l’application logicielle iC7.

**Tableau 23: Vue d’ensemble des types de données**

|**Type de données**|**Description**|**Taille**<br>**(Bits)**|**Plage**|
|---|---|---|---|
|BOOL|Booléen|1|0–1|
|INT|Nombre entier|16|-32,768 … 32,767|
|DINT|Nombre entier double|32|-2,147,483,648 … 2,147,483,647|
|USINT|Entier court non signé|8|0–255|
|UINT|Nombre entier non signé|16|0–65,535|
|UDINT|Entier double non signé|32|0–4,294,967,295|
|REAL|Nombre réel|32|-3.402823466 E+38 (environ 7 chiffres) … -1.175494351<br>E-38 (environ 7 chiffres) and +1.175494351 E-38 (environ<br>7 chiffres) … +3.402823466 E+38 (environ 7 chiffres)|
|WORD|Chaîne de bits de longueur 16|16|0–65,535 (16#00–16#FFFF)|
|STRING|Séquence de caractères|N/A|1 octet par caractère|
|ULINT|Entier court non signé|64|0–18,446,744,073,709,551,615|
|DATE_AND_TIME|Informations de date et heure|64|N/A|

<span id="page-84"></span>

## 6.1.3 Explication des types de paramètres

Le tableau suivant répertorie les différents types de paramètres.

**Tableau 24: Types et descriptions des paramètres**

|**Type de paramètre**|**Description**|
|---|---|
|Selection|Le paramètre fournit une liste de sélections de valeurs.|
|Range (0–255)|La valeur du paramètre se situe dans la plage spécifiée. Dans cet exemple, le paramètre peut avoir<br>n’importe quelle valeur comprise entre 0 et 255.|
|Range (*–*)|La valeur du paramètre peut être définie dans la plage complète du type de données REAL. Voir 6.1.2<br>Explication des types de données<br>.|
|Range (0–*)|La valeur du paramètre peut être réglée dans la plage supérieure du type de données REAL. Voir<br>6.1.2<br>Explication des types de données<br>.|
|Range (Unit dependent)|La plage dépend de l’unité sélectionnée et est visible dans MyDrive Insight et sur le panneau de<br>commande.|

## 6.1.4 Explication des types d’accès

Le tableau suivant répertorie les différents types d’accès aux paramètres.

**Tableau 25: Types et descriptions des paramètres**

|**Type d’accès**|**Description**|
|---|---|
|Read/Write|Les informations relatives aux paramètres peuvent être lues ou modifiées.|
|Read only|Les informations sur les paramètres sont seulement disponibles en lecture.|
|Read/Conditional Write|Possibilité de lire et de modifier les informations relatives aux paramètres. Les réglages des para-<br>mètres ne peuvent pas être modifiés tant que le variateur est en marche. Le variateur doit être mis<br>en roue libre pour modifier les valeurs des paramètres.|
