# 6.15.8 13-9* User-defined Alerts and Readouts

Les paramètres de ce groupe permettent de configurer des déclencheurs spécifiques à l’application pour que le variateur effectue une action donnée, affiche l’état sur le LCP et le représente en conséquence dans le paramètre 13-97 Alert Alarm Word, le paramètre 13-98 Alert Warning Word, et le paramètre 13-99 Alert Status Word. Au paramètre 13-91 Alert Action, il est possible de sélectionner les fonctionnalités du variateur telles que _info only_ , _stop_ , _running to max_ , et _force drive to trip_ .

Utiliser les paramètres suivants pour configurer le variateur afin d’afficher un message et d’effectuer une action lorsqu’un événement spécifique se produit :

- Paramètre 13-90 Alert Trigger – l’événement qui déclenche l’action et le message définis par l’utilisateur.

- Paramètre 13-91 Alert Action – l’action que le variateur exécute lorsque l’événement défini au paramètre 13-90 Alert Trigger se produit.

- Paramètre 13-92 Alert Text – le texte que le variateur affiche à l’écran lorsque l’événement défini au paramètre 13-90 Alert Trigger se produit.

Envisager le cas suivant, par exemple : en présence d’un signal actif sur l’entrée digitale 32, le variateur affiche le message _Vanne 5 ouverte_ et décélère jusqu’à l’arrêt. Pour obtenir cette configuration, effectuer les réglages suivants :

- Paramètre 13-90 Alert Trigger = [37] Entrée dig. DI32.

- Paramètre 13-91 Alert Action = [5] Stop & warning.

- Paramètre 13-92 Alert Text = _Vanne 5 ouverte_ .

### Actions reflétées dans le paramètre 16-03 Mot état et les paramètres d’alerte

Lorsqu’une action contenant un arrêt est sélectionnée et déclenchée, le variateur s’arrête, le bit 3 du mot d’état de base est réglé et la valeur hexadécimale correspondante est affichée au paramètre 13-97 Alert Alarm Word.

L’alarme _User Alert_ est enregistrée comme valeur d’alarme = 124 au paramètre 15-30 Journal alarme : code, indice [0]-[9].

Lorsqu’une action contenant des info. d’avertissement est sélectionnée et déclenchée, le bit 7 du mot d’état de base est réglé et la valeur hexadécimale correspondante est affichée dans le paramètre 13-98 Alert Warning Word.

D’autres actions sélectionnées ne sont pas indiquées dans le mot d’état de base, mais la valeur hexadécimale correspondante est affichée au paramètre 13-99 Alert Status Word.

<span id="page-353"></span>

### Exemple de configuration d’entrées digitales comme déclencheurs, actions et affichages

Se reporter au tableau suivant pour comprendre les trois exemples de cette section.

**Tableau 41: Exemple de configuration des déclencheurs, actions et affichages**

|**ID**|**Nom**|**Proc.1**|
|---|---|---|
|1390.0|Alert Trigger|[34] Entrée dig. DI19|
|1390.1|Alert Trigger|[37] Entrée dig. DI32|
|1390.2|Alert Trigger|[0] Faux|
|1390.3|Alert Trigger|[0] Faux|
|1390.4|Alert Trigger|[0] Faux|
|1390.5|Alert Trigger|[0] Faux|
|1390.6|Alert Trigger|[0] Faux|
|1390.7|Alert Trigger|[0] Faux|
|1390.8|Alert Trigger|[38] Entrée dig. DI33|
|1390.9|Alert Trigger|[0] Faux|
|1391.0|Alert Action|[0] Info|
|1391.1|Alert Action|[1] Avertissement|
|1391.2|Alert Action|[0] Info|
|1391.3|Alert Action|[0] Info|
|1391.4|Alert Action|[0] Info|
|1391.5|Alert Action|[0] Info|
|1391.6|Alert Action|[0] Info|
|1391.7|Alert Action|[0] Info|
|1391.8|Alert Action|[12] Arrêt|
|1391.9|Alert Action|[0] Info|
|1392.0|Alert Text|Dig In 19|
|1392.1|Alert Text|Dig In 32|
|1392.2|Alert Text|User Alert|
|1392.3|Alert Text|User Alert|
|1392.4|Alert Text|User Alert|
|1392.5|Alert Text|User Alert|
|1392.6|Alert Text|User Alert|
|1392.7|Alert Text|User Alert|
|1392.8|Alert Text|Dig In 33|
|1392.9|Alert Text|User Alert|

**Exemple 1 :** Dans le paramètre 13-90 Alarm Trigger, indice [0], DI19 est sélectionné comme déclencheur. La valeur numérique est 0000 0001. L’action correspondante, Info, est définie au paramètre 13-91 Alert Action, indice [0] et est affichée sous forme de 1 hex. au paramètre 13-99 Alert Status Word.

<span id="page-354"></span>

**Exemple 2 :** Au paramètre 13-90 Alarm Trigger, indice [1], DI32 est sélectionné comme déclencheur. La valeur numérique est 0000 0010. L’action correspondante, Warning, est définie dans le paramètre 13-91 Alert Action, indice [1] et est affichée sous forme de 2 hex. dans le paramètre 13-98 Alert Warning Word.

**Exemple 3 :** Au paramètre 13-90 Alarm Trigger, indice [8], DI33 est sélectionné comme déclencheur. La valeur numérique est 0001 0000 0000. L’action correspondante, Trip, est définie au paramètre 13-91 Alert Action, indice [8] et est affichée sous forme de 100 hex. au paramètre 13-97 Alert Alarm Word.

Lorsque l’une des trois entrées digitales indiquées dans cet exemple est activée, le texte affiché sur le LCP est celui défini au paramètre 13-92 Alert Text, indices [0], [1] et [8].

**REMARQUE**

Le paramètre d’action d’un déclencheur actif ne peut pas être modifié. Par exemple, si DI19 est sélectionné comme déclencheur et que l’entrée est haute, l’action ne peut pas être modifiée de _Stop_ à _Jog_ .

### 13-90 Alert Trigger

|Valeur par défaut :|[0] Faux|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’événement qui déclenche l’action et le message définis par l’utilisateur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Faux||
|[1]|Vrai||
|[18]|Inversion||
|[22]|Comparateur 0||
|[23]|Comparateur 1||
|[24]|Comparateur 2||
|[25]|Comparateur 3||
|[26]|Règle logique 0||
|[27]|Règle logique 1||
|[28]|Règle logique 2||
|[29]|Règle logique 3||
|[30]|Temporisation 0||
|[31]|Temporisation 1||
|[32]|Temporisation 2||
|[33]|Entrée dig. DI18||
|[34]|Entrée dig. DI19||
|[35]|Entrée dig. DI27||
|[36]|Entrée dig. DI29||
|[37]|Entrée dig. DI32||
|[38]|Entrée dig. DI33||

<span id="page-355"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[50]|Comparateur 4||
|[51]|Comparateur 5||
|[60]|Règle logique 4||
|[61]|Règle logique 5||
|[70]|Temporisation 3||
|[71]|Temporisation 4||
|[72]|Temporisation 5||
|[73]|Temporisation 6||
|[74]|Temporisation 7||
|[90]|Mode variateur ECB||
|[91]|Mode bipasse ECB||
|[94]|RS Flipflop 0||
|[95]|RS Flipflop 1||
|[96]|RS Flipflop 2||
|[97]|RS Flipflop 3||
|[98]|RS Flipflop 4||
|[99]|RS Flipflop 5||
|[100]|RS Flipflop 6||
|[101]|RS Flipflop 7||
|[144]|Pressure 1 low||
|[145]|Pressure 2 low||
|[146]|Pressure 3 low||
|[147]|Pressure 4 low||
|[148]|Pressure 1 high||
|[149]|Pressure 2 high||
|[150]|Pressure 3 high||
|[151]|Pressure 4 high||
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic Rule 6||
|[233]|Logic Rule 7||
|[234]|Logic Rule 8||
|[235]|Logic Rule 9||
|[236]|SL time-out 8||
|[237]|SL time-out 9||

<span id="page-356"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[238]|RS Flipflop 8||
|[239]|RS Flipflop 9||

### 13-91 Alert Action

|Valeur par défaut :|[0] Info|Type de paramètre :|Option, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Pour des raisons de sécurité, ce paramètre ne peut pas être modifié en cas d’alarme active.

Sélectionner l’action que le variateur exécute lorsque l’événement défini au paramètre 13-90 Alert Trigger se produit.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Info||
|[1]|Avertissement||
|[2]|Gel sortie||
|[3]|Freeze output & warn||
|[4]|Arrêt||
|[5]|Stop & warning||
|[6]|Jogging||
|[7]|Jogging & warning||
|[8]|Max speed||
|[9]|Max speed & warn||
|[10]|Arrêt et alarme||
|[11]|Stop and trip w manual reset||
|[12]|Arrêt||
|[13]|Trip w manual reset||
|[14]|Alarme verr.||

### 13-92 Alert Text

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 20, tableau [10]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant<br>l’exploitation :|Vrai|

Saisir le texte que le variateur affiche à l’écran lorsque l’événement défini au paramètre 13-90 Alert Trigger se produit.

<span id="page-357"></span>

### 13-97 Alert Alarm Word

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 3FF hex|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Affiche le mot d’alarme d’une alarme définie par l’utilisateur en code hexadécimal.

### 13-98 Alert Warning Word

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 3FF hex|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Affiche le mot d’avertissement d’une alarme définie par l’utilisateur en code hexadécimal.

### 13-99 Alert Status Word

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 3FF hex|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Affiche le mot d’état d’une alarme définie par l’utilisateur en code hexadécimal.
