# 4.10 Groupe de paramètres 13- Smart Logic

## 4.10.1 Contrôle logique avancé (SLC)

Le contrôle logique avancé (SLC) est une séquence d’actions définies par l’utilisateur (voir le paramètre 13-52 SL Controller Action) exécutées par le SLC lorsque le SLC évalue l’événement associé défini par l’utilisateur (voir le paramètre 13-51 SL Controller Event [x]) comme étant Vrai. Les événements et actions sont numérotés et liés par paires. Cela signifie que lorsque [0] événement est satisfait (atteint la valeur vrai), [0] action est exécutée. Après l’exécution de cette action, les conditions de [1] événement sont évaluées. Si elles sont évaluées comme étant vraies, [1] action est alors exécutée, et ainsi de suite. Un seul événement est évalué à chaque fois. Si un événement est évalué comme étant faux, rien ne se passe (dans le SLC) pendant l’intervalle de balayage en cours et aucun autre événement n’est évalué. Cela signifie que lorsque le SLC démarre, il évalue [0] événement (et uniquement [0] événement) à chaque intervalle de balayage. Ce n’est que lorsque [0] événement est évalué comme étant vrai que le SLC exécute [0] action et commence l’évaluation de [1] événement. Il est possible de programmer de 1 à 20 événements et actions. Lorsque le dernier événement/la dernière action ont été exécutés, la séquence recommence à partir des [0] événement/[0] action.

<span id="page-126"></span>

![](../_img/p0126-01.png){width=684px}

**Illustration 15: Exemple avec trois événements/actions**

#### Démarrage et arrêt du SLC

Pour démarrer ou arrêter le SLC, sélectionner [1] On ou [2] Off au paramètre 13-00 SL Controller Mode. Le SLC démarre toujours à l’état 0 (où il évalue [0] événement). Le SLC démarre lorsque l’événement de démarrage (défini au paramètre 13-01 Start Event) est évalué comme étant vrai (si [1] On est sélectionné au paramètre 13-00 SL Controller Mode). Le SLC s’arrête lorsque l’événement d’arrêt (paramètre 13-02 Stop Event) est vrai. Le paramètre 13-03 Reset SLC réinitialise tous les paramètres du SLC et démarre la programmation à partir du début.

## 4.10.2 13-0* SLC Settings

Pour activer, désactiver et réinitialiser la séquence du contrôleur logique avancé, utiliser les réglages SLC. Les fonctions logiques et les comparateurs fonctionnent toujours en arrière-plan, ce qui permet un contrôle séparé des entrées et sorties digitales.

#### 13-00 SL Controller Mode

|**Valeur par défaut :**|[0] Off|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Pour permettre au contrôle logique avancé de démarrer en présence d’une commande de démarrage, p. ex. via une entrée digitale, sélectionner [1] On. Pour désactiver le contrôle logique avancé, sélectionner [0] Off.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]*|Off|Désactive le contrôleur logique avancé.||
|[1]|On|Active le contrôleur logique avancé.||

#### 13-01 Start Event

|**Valeur par défaut :**|[39] Start command|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Pour activer le contrôle logique avancé, sélectionner l’entrée booléenne (Vrai ou Faux).

<span id="page-127"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|False|Saisir la valeur fixe Faux dans la règle logique.|
|[1]|Vrai|Saisir la valeur fixe de True dans la règle logique.|
|[2]|Running|Le moteur fonctionne.|
|[3]|In range|Le moteur fonctionne dans les plages de courant programmées<br>(paramètre 4-50 Warning Current Lowetparamètre 4-51 Warning<br>Current High).|
|[4]|On reference|Le moteur fonctionne à la vitesse de référence.|
|[7]|Out of current range|Le courant du moteur n’est pas dans la plage définie auparamètre<br>4-18 Current Limit.|
|[8]|Below I low|Le courant du moteur est inférieur à celui défini auparamètre 4-50<br>Warning Current Low.|
|[9]|Above I high|Le courant du moteur est supérieur à celui défini auparamètre<br>4-51 Warning Current High.|
|[16]|Thermal warning|L’avertissement thermique s’active lorsque la limite de<br>température est dépassée dans le moteur, le variateur ou la<br>thermistance.|
|[17]|Mains out of range|Avertissement ou alarme de perte de phase réseau si leparamètre<br>14-12 Function at Mains Imbalancen’est pas réglé sur[2] Disabled.|
|[18]|Reversing|Le variateur s’inverse.|
|[19]|Warning|Un avertissement est présent.|
|[20]|Alarm (trip)|Une alarme est présente.|
|[21]|Alarm (trip lock)|Une alarme verrouillée est présente.|
|[22]|Comparator 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|[23]|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|[24]|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|[25]|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|[26]|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|[27]|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|[28]|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|[29]|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|[33]|Digital input DI18|Utiliser la valeur de DI18 dans la règle logique (haut = Vrai).|
|[34]|Digital input DI19|Utiliser la valeur de DI19 dans la règle logique (haut = Vrai).|
|[35]|Digital input DI27|Utiliser la valeur de DI27 dans la règle logique (haut = Vrai).|
|[36]|Digital input DI29|Utiliser la valeur de DI29 dans la règle logique (haut = Vrai).|
|[39]*|Start command|Cet événement est Vrai si le variateur est démarré par quelque<br>moyen que ce soit (via une entrée digitale ou autre).|
|[40]|Drive stopped|Cet événement est Vrai si le variateur est arrêté ou mis en roue<br>libre par quelque moyen que ce soit (via une entrée digitale ou<br>autre).|

<span id="page-128"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[42]|Auto Reset Trip|Cet événement est Vrai si le variateur est arrêté (mais sans alarme<br>verrouillée) et si un reset automatique est émis.|
|[50]|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|[51]|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|[60]|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|[61]|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|[83]|Broken Belt|Une condition de courroie cassée a été détectée. Activer cette<br>fonction dans leparamètre 22-60 Broken Belt Function.|

#### 13-02 Stop Event

|**Valeur par défaut :**|[40] Drive stopped|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la condition (Vrai ou Faux) qui désactive le contrôleur logique avancé.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|False|Saisir la valeur fixe Faux dans la règle logique.|
|[1]|Vrai|Saisir la valeur fixe de True dans la règle logique.|
|[2]|Running|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[3]|In range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[4]|On reference|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[7]|Out of current range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[8]|Below I low|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[9]|Above I high|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[16]|Thermal warning|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[17]|Mains out of range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[18]|Reversing|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[19]|Warning|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[20]|Alarm (trip)|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|

![](../_img/p0128-06.png){width=705px}

<span id="page-129"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[21]|Alarm (trip lock)|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[22]|Comparator 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|[23]|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|[24]|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|[25]|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|[26]|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|[27]|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|[28]|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|[29]|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|[30]|SL Time-out 0|Utiliser le résultat de la temporisation 0 dans la règle logique.|
|[31]|SL Time-out 1|Utiliser le résultat de la temporisation 1 dans la règle logique.|
|[32]|SL Time-out 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|[33]|Digital input DI18|Utiliser la valeur de DI18 dans la règle logique (haut = Vrai).|
|[34]|Digital input DI19|Utiliser la valeur de DI19 dans la règle logique (haut = Vrai).|
|[35]|Digital input DI27|Utiliser la valeur de DI27 dans la règle logique (haut = Vrai).|
|[36]|Digital input DI29|Utiliser la valeur de DI29 dans la règle logique (haut = Vrai).|
|[39]|Start command|Cet événement est Vrai si le variateur est démarré par quelque<br>moyen que ce soit (via une entrée digitale ou autre).|
|[40]*|Drive stopped|Cet événement est Vrai si le variateur est arrêté ou mis en roue<br>libre par quelque moyen que ce soit (via une entrée digitale ou<br>autre).|
|[42]|Auto Reset Trip|Cet événement est Vrai si le variateur est arrêté (mais sans alarme<br>verrouillée) et si un reset automatique est émis.|
|[50]|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|[51]|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|[60]|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|[61]|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|[70]|SL Time-out 3|Utiliser le résultat de la temporisation 3 dans la règle logique.|
|[71]|SL Time-out 4|Utiliser le résultat de la temporisation 4 dans la règle logique.|
|[72]|SL Time-out 5|Utiliser le résultat de la temporisation 5 dans la règle logique.|
|[73]|SL Time-out 6|Utiliser le résultat de la temporisation 6 dans la règle logique.|
|[74]|SL Time-out 7|Utiliser le résultat de la temporisation 7 dans la règle logique.|
|[81]|Dry Pump|Une condition de pompe à sec a été détectée. Activer cette<br>fonction dans leparamètre 22-26 Dry Pump Function.|
|[82]|End of Curve|Une condition de fin de courbe a été détectée. Activer cette<br>fonction auparamètre 22-50 End of Curve Function.|
|[83]|Broken Belt|Une condition de courroie cassée a été détectée. Activer cette<br>fonction dans leparamètre 22-60 Broken Belt Function.|

<span id="page-130"></span>

#### 13-03 Reset SLC

|**Valeur par défaut :**|[0] Do not reset SLC|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|**Option**|**Nom**|**Description**||
|[0]*|Do not reset SLC|Conserver les réglages progr<br>** Smart Logic.|ammés augroupe de paramètres 13-|
|[1]|Reset SLC|Réinitialiser tous les paramèt<br>Smart Logicaux réglages par|res dugroupe de paramètres 13-**<br>défaut.|

## 4.10.3 13-1* Comparators

Les comparateurs sont utilisés pour comparer des variables continues (comme la fréquence de sortie, le courant de sortie et l’entrée analogique) à des valeurs prédéfinies fixes.

![](../_img/p0130-05.png){width=684px}

**Illustration 16: Comparateurs**

De plus, les valeurs digitales sont comparées à des valeurs de temps fixes. Voir l’explication au paramètre 13-10 Comparator Operand. Les comparateurs sont évalués une fois par intervalle de balayage. Utiliser le résultat (Vrai ou Faux) directement. Tous les paramètres de ce groupe sont des paramètres de tableau avec un indice de 0 à 5. Choisir l’indice 0 pour programmer le comparateur 0, l’indice 1 pour programmer le comparateur 1, etc.

#### 13-10 Comparator Operand

|**Valeur par défaut :**|[0] Disabled|**Type de paramètre :**|Option, tableau [6]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la variable qui doit être surveillée par le comparateur. Il s’agit d’un paramètre de tableau qui contient les valeurs des comparateurs 0 à 5.

|**Option**|**Nom**|
|---|---|
|[0]*|Disabled|
|[1]|Reference|
|[2]|Feedback|
|[3]|Motor speed|
|[4]|Motor Current|
|[6]|Motor power|

![](../_img/p0130-12.png){width=703px}

<span id="page-131"></span>

|**Option**|**Nom**|
|---|---|
|[7]|Motor voltage|
|[12]|Analog input AI53|
|[13]|Analog input AI54|
|[20]|Alarm number|
|[30]|Counter A|
|[31]|Counter B|
|**13-11 Comparator Operator**||

|**Valeur par défaut :**|[1] Approx. Equal (~)|**Type de paramètre :**|Option, tableau [6]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner l’opérateur à utiliser dans la comparaison. Il s’agit d’un paramètre de tableau qui contient les opérateurs de comparateur 0– 5.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]|Less Than (<)|Sélectionner [0] Less Than (<) pour que le résultat de l’évaluation<br>soit Vrai lorsque la variable sélectionnée au paramètre 13-10<br>Comparator Operand est inférieure à la valeur fixe du paramètre<br>13-12 Comparator Value . Le résultat est Faux si la variable<br>sélectionnée au paramètre 13-10 Comparator Operand est<br>supérieure à la valeur fixe du paramètre 13-12 Comparator Value .||
|[1]*|Approx. Equal (~)|Sélectionner [1] Approx. Equal (~) pour que le résultat de<br>l’évaluation soit Vrai lorsque la variable sélectionnée au paramètre<br>13-10 Comparator Operand est environ égale à la valeur fixe du<br>paramètre 13-12 Comparator Value .||
|[2]|Greater Than (>)|Sélectionner [2] Greater Than (>) pour la logique inverse de<br>l’option [0] Less Than (<) .||

#### 13-12 Comparator Value

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (-9999.000–9999.000),<br>tableau [6]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir le niveau de déclenchement de la variable surveillée par ce comparateur. Il s’agit d’un paramètre de tableau qui contient les valeurs des comparateurs 0 à 5.

## 4.10.4 13-2* Timers

Utiliser le résultat (Vrai ou Faux) des temporisations pour définir directement un événement (voir le paramètre 13-51 SL Controller Event) ou comme entrée booléenne dans une règle logique (voir le paramètre 13-40 Logic Rule Boolean 1, le paramètre 13-42 Logic Rule Boolean 2, ou le paramètre 13-44 Logic Rule Boolean 3). Une temporisation est Faux uniquement lorsqu’elle est déclenchée par une action (p. ex. [29] Start timer 1), à l’expiration de la temporisation saisie dans ce paramètre. Elle reprend ensuite la valeur Vrai.

<span id="page-132"></span>

Tous les paramètres de ce groupe sont des paramètres de tableau avec un indice de 0 à 2. Sélectionner l’indice 0 pour programmer la temporisation 0, l’indice 1 pour programmer la temporisation 1, etc.

#### 13-20 SL Controller Timer

|**Valeur par défaut :**|0.00 s|**Type de paramètre :**|Plage (0.00–3600.00 s), tableau<br>[8]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir la valeur de durée de la temporisation programmée (sortie Faux). Une temporisation est Faux uniquement si elle est déclenchée par une action (voir le paramètre 13-52 SL Controller Action [29–31] et le paramètre 13-52 SL Controller Action [70–74] Start timer X) et jusqu’à l’expiration de la temporisation. Les paramètres de tableau contiennent les temporisations 0 à 7.

## 4.10.5 13-4* Logic Rules

Associer jusqu’à trois entrées booléennes (entrées Vrai/Faux) à partir des temporisations, comparateurs, entrées digitales, bits d’état et événements à l’aide des opérateurs logiques ET, OU et PAS. Sélectionner les entrées booléennes pour le calcul au paramètre 13-40 Logic Rule Boolean 1, au paramètre 13-42 Logic Rule Boolean 2 et au paramètre 13-44 Logic Rule Boolean 3. Définir les opérateurs utilisés pour associer de manière logique les entrées sélectionnées au paramètre 13-41 Logic Rule Operator 1 et au paramètre 13-43 Logic Rule Operator 2.

![](../_img/p0132-07.png){width=684px}

**Illustration 17: Logic Rules**

#### Priorité de calcul

Les résultats du paramètre 13-40 Logic Rule Boolean 1, du paramètre 13-41 Opérateur de Règle Logique 1 et du paramètre 13-42 Logic Rule Boolean 2 sont calculés en premier. Le résultat (Vrai/Faux) de ce calcul est combiné avec les réglages du paramètre 13-43 Logic Rule Operator 2 et du paramètre 13-44 Logic Rule Boolean 3, ce qui donne le résultat final (Vrai/Faux) de la règle logique.

#### 13-40 Logic Rule Boolean 1

|**Valeur par défaut :**|[0] False|**Type de paramètre :**|Option, tableau [6]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la première entrée booléenne (Vrai ou Faux) pour la règle logique sélectionnée.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|False|Saisir la valeur fixe de False dans la règle logique.|
|[1]|True|Saisir la valeur fixe de True dans la règle logique.|
|[2]|Running|Voir leparamètre 13-01 Start Eventpour une description plus|
|||détaillée.|

![](../_img/p0132-15.png){width=705px}

<span id="page-133"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[3]|In range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[4]|On reference|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[7]|Out of current range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[8]|Below I low|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[9]|Above I high|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[16]|Thermal warning|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[17]|Mains out of range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[18]|Reversing|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[19]|Warning|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[20]|Alarm (trip)|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[21]|Alarm (trip lock)|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[22]|Comparator 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|[23]|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|[24]|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|[25]|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|[26]|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|[27]|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|[28]|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|[29]|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|[30]|SL Time-out 0|Utiliser le résultat de la temporisation 0 dans la règle logique.|
|[31]|SL Time-out 1|Utiliser le résultat de la temporisation 1 dans la règle logique.|
|[32]|SL Time-out 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|[33]|Digital input DI18|Utiliser la valeur de DI18 dans la règle logique (haut = Vrai).|
|[34]|Digital input DI19|Utiliser la valeur de DI19 dans la règle logique (haut = Vrai).|
|[35]|Digital input DI27|Utiliser la valeur de DI27 dans la règle logique (haut = Vrai).|
|[36]|Digital input DI29|Utiliser la valeur de DI29 dans la règle logique (haut = Vrai).|
|[39]|Start command|Cette règle logique est Vrai si le variateur est démarré par quelque<br>moyen que ce soit (via une entrée digitale ou autre).|

<span id="page-134"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[40]|Drive stopped|Cette règle logique est Vrai si le variateur est arrêté ou mis en roue<br>libre par quelque moyen que ce soit (via une entrée digitale ou<br>autre).|
|[42]|Auto Reset Trip|Cette règle logique est Vrai si le variateur est arrêté (mais sans<br>alarme verrouillée) et si un reset automatique est émis.|
|[50]|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|[51]|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|[60]|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|[61]|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|[70]|SL Time-out 3|Utiliser le résultat de la temporisation 3 dans la règle logique.|
|[71]|SL Time-out 4|Utiliser le résultat de la temporisation 4 dans la règle logique.|
|[72]|SL Time-out 5|Utiliser le résultat de la temporisation 5 dans la règle logique.|
|[73]|SL Time-out 6|Utiliser le résultat de la temporisation 6 dans la règle logique.|
|[74]|SL Time-out 7|Utiliser le résultat de la temporisation 7 dans la règle logique.|
|[81]|Dry Pump|Une condition de pompe à sec a été détectée. Activer cette<br>fonction dans leparamètre 22-26 Dry Pump Function.|
|[82]|End of Curve|Une condition de fin de courbe a été détectée. Activer cette<br>fonction auparamètre 22-50 End of Curve Function.|
|[83]|Broken Belt|Une condition de courroie cassée a été détectée. Activer cette<br>fonction dans leparamètre 22-60 Broken Belt Function.|
|**13-41 Logic Rule Operator 1**|||

|**Valeur par défaut :**|[0] Disabled|**Type de paramètre :**|Option, tableau [6]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner le premier opérateur logique à utiliser sur les entrées booléennes à partir du paramètre 13-40 Logic Rule Boolean 1 et du paramètre 13-42 Logic Rule Boolean 2. C’est un paramètre sous forme de tableau contenant les opérateurs logiques 0 à 5.

|**Option**<br>**Nom**|
|---|
|[0]*<br>Disabled|
|[1]<br>AND|
|[2]<br>OR|
|[3]<br>AND NOT|
|[4]<br>OR NOT|
|[5]<br>NOT AND|
|[6]<br>NOT OR|
|[7]<br>NOT AND NOT|
|[8]<br>NOT OR NOT|

![](../_img/p0134-05.png){width=703px}

<span id="page-135"></span>

#### 13-42 Logic Rule Boolean 2

|**Valeur par défaut :**|[0] False|**Type de paramètre :**|Option, tableau [6]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la deuxième entrée booléenne (Vrai ou Faux) pour la règle logique sélectionnée.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|False|Saisir la valeur fixe de False dans la règle logique.|
|[1]|True|Saisir la valeur fixe de True dans la règle logique.|
|[2]|Running|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[3]|In range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[4]|On reference|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[7]|Out of current range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[8]|Below I low|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[9]|Above I high|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[16]|Thermal warning|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[17]|Mains out of range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[18]|Reversing|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[19]|Warning|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[20]|Alarm (trip)|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[21]|Alarm (trip lock)|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[22]|Comparator 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|[23]|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|[24]|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|[25]|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|[26]|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|[27]|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|[28]|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|[29]|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|

<span id="page-136"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[30]|SL Time-out 0|Utiliser le résultat de la temporisation 0 dans la règle logique.|
|[31]|SL Time-out 1|Utiliser le résultat de la temporisation 1 dans la règle logique.|
|[32]|SL Time-out 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|[33]|Digital input DI18|Utiliser la valeur de DI18 dans la règle logique (haut = Vrai).|
|[34]|Digital input DI19|Utiliser la valeur de DI19 dans la règle logique (haut = Vrai).|
|[35]|Digital input DI27|Utiliser la valeur de DI27 dans la règle logique (haut = Vrai).|
|[36]|Digital input DI29|Utiliser la valeur de DI29 dans la règle logique (haut = Vrai).|
|[39]|Start command|Cette règle logique est Vrai si le variateur est démarré par quelque<br>moyen que ce soit (via une entrée digitale ou autre).|
|[40]|Drive stopped|Cette règle logique est Vrai si le variateur est arrêté ou mis en roue<br>libre par quelque moyen que ce soit (via une entrée digitale ou<br>autre).|
|[42]|Auto Reset Trip|Cette règle logique est Vrai si le variateur est arrêté (mais sans<br>alarme verrouillée) et si un reset automatique est émis.|
|[50]|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|[51]|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|[60]|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|[61]|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|[70]|SL Time-out 3|Utiliser le résultat de la temporisation 3 dans la règle logique.|
|[71]|SL Time-out 4|Utiliser le résultat de la temporisation 4 dans la règle logique.|
|[72]|SL Time-out 5|Utiliser le résultat de la temporisation 5 dans la règle logique.|
|[73]|SL Time-out 6|Utiliser le résultat de la temporisation 6 dans la règle logique.|
|[74]|SL Time-out 7|Utiliser le résultat de la temporisation 7 dans la règle logique.|
|[81]|Dry Pump|Une condition de pompe à sec a été détectée. Activer cette<br>fonction dans leparamètre 22-26 Dry Pump Function.|
|[82]|End of Curve|Une condition de fin de courbe a été détectée. Activer cette<br>fonction auparamètre 22-50 End of Curve Function.|
|[83]|Broken Belt|Une condition de courroie cassée a été détectée. Activer cette|
|||fonction dans leparamètre 22-60 Broken Belt Function.|

#### 13-43 Logic Rule Operator 2

|**Valeur par défaut :**|[0] Disabled|**Type de paramètre :**|Option, tableau [6]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner le deuxième opérateur logique à utiliser sur les entrées booléennes à partir du paramètre 13-40 Logic Rule Boolean 1, du paramètre 13-41 Logic Rule Operator 1, et du paramètre 13-42 Logic Rule Boolean 2. C’est un paramètre sous forme de tableau contenant les opérateurs logiques 0 à 5.

<span id="page-137"></span>

|**Option**<br>**Nom**|
|---|
|[0]*<br>Disabled|
|[1]<br>AND|
|[2]<br>OR|
|[3]<br>AND NOT|
|[4]<br>OR NOT|
|[5]<br>NOT AND|
|[6]<br>NOT OR|
|[7]<br>NOT AND NOT|
|[8]<br>NOT OR NOT|

#### 13-44 Logic Rule Boolean 3

|**Valeur par défaut :**|[0] False|**Type de paramètre :**|Option, tableau [6]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la troisième entrée booléenne (Vrai ou Faux) pour la règle logique sélectionnée. Il s’agit d’un paramètre de tableau contenant les règles logiques 0 à 5.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|False|Saisir la valeur fixe de False dans la règle logique.|
|[1]|True|Saisir la valeur fixe de True dans la règle logique.|
|[2]|Running|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[3]|In range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[4]|On reference|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[7]|Out of current range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[8]|Below I low|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[9]|Above I high|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[16]|Thermal warning|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[17]|Mains out of range|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[18]|Reversing|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[19]|Warning|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|

![](../_img/p0137-06.png){width=705px}

<span id="page-138"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[20]|Alarm (trip)|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[21]|Alarm (trip lock)|Voir leparamètre 13-01 Start Eventpour une description plus<br>détaillée.|
|[22]|Comparator 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|[23]|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|[24]|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|[25]|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|[26]|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|[27]|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|[28]|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|[29]|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|[30]|SL Time-out 0|Utiliser le résultat de la temporisation 0 dans la règle logique.|
|[31]|SL Time-out 1|Utiliser le résultat de la temporisation 1 dans la règle logique.|
|[32]|SL Time-out 2|Utiliser le résultat de la temporisation 2 dans la règle logique.|
|[33]|Digital input DI18|Utiliser la valeur de DI18 dans la règle logique (haut = Vrai).|
|[34]|Digital input DI19|Utiliser la valeur de DI19 dans la règle logique (haut = Vrai).|
|[35]|Digital input DI27|Utiliser la valeur de DI27 dans la règle logique (haut = Vrai).|
|[36]|Digital input DI29|Utiliser la valeur de DI29 dans la règle logique (haut = Vrai).|
|[39]|Start command|Cette règle logique est Vrai si le variateur est démarré par quelque<br>moyen que ce soit (via une entrée digitale ou autre).|
|[40]|Drive stopped|Cette règle logique est Vrai si le variateur est arrêté ou mis en roue<br>libre par quelque moyen que ce soit (via une entrée digitale ou<br>autre).|
|[42]|Auto Reset Trip|Cette règle logique est Vrai si le variateur est arrêté (mais sans<br>alarme verrouillée) et si un reset automatique est émis.|
|[50]|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|[51]|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|[60]|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|[61]|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|[70]|SL Time-out 3|Utiliser le résultat de la temporisation 3 dans la règle logique.|
|[71]|SL Time-out 4|Utiliser le résultat de la temporisation 4 dans la règle logique.|
|[72]|SL Time-out 5|Utiliser le résultat de la temporisation 5 dans la règle logique.|
|[73]|SL Time-out 6|Utiliser le résultat de la temporisation 6 dans la règle logique.|
|[74]|SL Time-out 7|Utiliser le résultat de la temporisation 7 dans la règle logique.|
|[81]|Dry Pump|Une condition de pompe à sec a été détectée. Activer cette|
|||fonction dans leparamètre 22-26 Dry Pump Function.|

<span id="page-139"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[82]|End of Curve|Une condition de fin de courbe a été détectée. Activer cette<br>fonction auparamètre 22-50 End of Curve Function.|
|[83]|Broken Belt|Une condition de courroie cassée a été détectée. Activer cette|
|||fonction dans leparamètre 22-60 Broken Belt Function.|

## 4.10.6 13-5* States 13-51 SL Controller Event

Paramètres de programmation du contrôleur logique avancé.

|**Valeur par défaut :**|[0] False|**Type de paramètre :**|Option, tableau [20]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner l’entrée booléenne (Vrai ou Faux) pour définir l’événement de contrôleur logique avancé. Voir le paramètre 13-02 Stop Event pour une description plus détaillée des options et de leurs fonctions. C’est un paramètre sous forme de tableau contenant les événements de SLC 0 à 19.

|**Option**|**Nom**|
|---|---|
|[0]*|False|
|[1]|True|
|[2]|Running|
|[3]|In range|
|[4]|On reference|
|[7]|Out of current range|
|[8]|Below I low|
|[9]|Above I high|
|[16]|Thermal warning|
|[17]|Mains out of range|
|[18]|Reversing|
|[19]|Warning|
|[20]|Alarm (trip)|
|[21]|Alarm (trip lock)|
|[22]|Comparator 0|
|[23]|Comparator 1|
|[24]|Comparator 2|
|[25]|Comparator 3|
|[26]|Logic rule 0|
|[27]|Logic rule 1|
|[28]|Logic rule 2|

![](../_img/p0139-07.png){width=703px}

<span id="page-140"></span>

|**Option**|**Nom**|
|---|---|
|[29]|Logic rule 3|
|[30]|SL time-out 0|
|[31]|SL time-out 1|
|[32]|SL time-out 2|
|[33]|Digital input DI18|
|[34]|Digital input DI19|
|[35]|Digital input DI27|
|[36]|Digital input DI29|
|[39]|Start command|
|[40]|Drive stopped|
|[42]|Auto reset trip|
|[50]|Comparator 4|
|[51]|Comparator 5|
|[60]|Logic rule 4|
|[61]|Logic rule 5|
|[70]|SL time-out 3|
|[71]|SL time-out 4|
|[72]|SL time-out 5|
|[73]|SL time-out 6|
|[74]|SL time-out 7|
|[81]|Dry Pump|
|[82]|End of curve|
|[83]|Broken belt|

#### 13-52 SL Controller Action

|**Valeur par défaut :**|[0] Disabled|**Type de paramètre :**|Option, tableau [20]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner l’action correspondant à l’événement SLC. Les actions sont exécutées lorsque l’événement correspondant (défini dans le paramètre 13-51 SL Controller Event) est évalué comme étant Vrai. C’est un paramètre sous forme de tableau contenant les actions de SLC 0 à 19.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Disabled|Cette fonction n’est pas activée.|
|[1]|No action|Aucune action.|
|[2]|Select setup 1|Régler le process actif (paramètre 0-10 Active Set-up) sur setup 1.|
|[3]|Select setup 2|Régler le process actif (paramètre 0-10 Active Set-up) sur setup 2.|

<span id="page-141"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[10]|Select preset ref 0|Sélectionner la référence prédéfinie 0.|
|[11]|Select preset ref 1|Sélectionner la référence prédéfinie 1.|
|[12]|Select preset ref 2|Sélectionner la référence prédéfinie 2.|
|[13]|Select preset ref 3|Sélectionner la référence prédéfinie 3.|
|[14]|Select preset ref 4|Sélectionner la référence prédéfinie 4.|
|[15]|Select preset ref 5|Sélectionner la référence prédéfinie 5.|
|[16]|Select preset ref 6|Sélectionner la référence prédéfinie 6.|
|[17]|Select preset ref 7|Sélectionner la référence prédéfinie 7. Si l’on modifie la référence<br>prédéfinie active, elle fusionne avec d’autres commandes de<br>référence prédéfinie provenant des entrées digitales ou via un bus<br>de terrain.|
|[18]|Select ramp 1|Sélectionner la rampe 1.|
|[19]|Select ramp 2|Sélectionner la rampe 2.|
|[22]|Run|Émettre une commande de démarrage à destination du variateur.|
|[23]|Run reverse|Émettre une commande de démarrage inversé à destination du<br>variateur.|
|[24]|Stop|Émettre une commande d’arrêt à destination du variateur.|
|[25]|Qstop|Émettre une commande d’arrêt rapide à destination du variateur.|
|[26]|DC Brake|Émettre une commande d’arrêt CC à destination du variateur.|
|[27]|Coast|Le variateur passe immédiatement en roue libre. Toutes les<br>commandes d’arrêt, y compris celui de roue libre, arrêtent le SLC.|
|[28]|Freeze output|Gèle la fréquence de sortie du variateur.|
|[29]|Start timer 0|Démarrer la temporisation 0, voir leparamètre 13-20 SL Controller<br>Timerpour une description plus détaillée.|
|[30]|Start timer 1|Démarrer la temporisation 1, voir leparamètre 13-20 SL Controller<br>Timerpour une description plus détaillée.|
|[31]|Start timer 2|Démarrer la temporisation 2, voir leparamètre 13-20 SL Controller<br>Timerpour une description plus détaillée.|
|[32]|Set digital out A low|Toute sortie avec sortie digitale 1 sélectionnée est basse (inactive).|
|[33]|Set digital out B low|Toute sortie avec sortie digitale 2 sélectionnée est basse (inactive).|
|[34]|Set digital out C low|Toute sortie avec sortie digitale 3 sélectionnée est basse (inactive).|
|[35]|Set digital out D low|Toute sortie avec sortie digitale 4 sélectionnée est basse (inactive).|
|[38]|Set digital out A high|Toute sortie avec sortie digitale 1 sélectionnée est haute (fermée).|
|[39]|Set digital out B high|Toute sortie avec sortie digitale 2 sélectionnée est haute (fermée).|
|[40]|Set digital out C high|Toute sortie avec sortie digitale 3 sélectionnée est haute (fermée).|
|[41]|Set digital out D high|Toute sortie avec sortie digitale 4 sélectionnée est haute (fermée).|
|[60]|Reset Counter A|Réinitialise le compteur A sur 0.|
|[61]|Reset Counter B|Réinitialise le compteur B sur 0.|

<span id="page-142"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[70]|Start Timer 3|Démarrer la temporisation 3, voir leparamètre 13-20 SL Controller<br>Timerpour une description plus détaillée.|
|[71]|Start Timer 4|Démarrer la temporisation 4, voir leparamètre 13-20 SL Controller<br>Timerpour une description plus détaillée.|
|[72]|Start Timer 5|Démarrer la temporisation 5, voir leparamètre 13-20 SL Controller<br>Timerpour une description plus détaillée.|
|[73]|Start Timer 6|Démarrer la temporisation 6, voir leparamètre 13-20 SL Controller<br>Timerpour une description plus détaillée.|
|[74]|Start Timer 7|Démarrer la temporisation 7, voir leparamètre 13-20 SL Controller<br>Timerpour une description plus détaillée.|
|[100]|Reset Alarm|Réinitialiser l’alarme.|
