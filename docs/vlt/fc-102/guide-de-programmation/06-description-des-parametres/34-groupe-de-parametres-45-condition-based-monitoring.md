# 6.34 Groupe de paramètres 45- Condition Based Monitoring

## 6.34.1 45-0* Cockpit: Monitor

Utiliser ce groupe de paramètres pour activer la surveillance conditionnelle, définir les unités, le calcul de la référence et les sources d’entrée, et afficher l’état de la référence et la progression.

#### 45-00 Function

|Valeur par défaut :<br>–|Type de paramètre :|Option|
|---|---|---|
|Process :<br>2 process|Indice de conversion :|–|

<span id="page-665"></span>

|Type de données :<br>éfinir le type de nive|Uint8<br>au de notification et activer la sur|Changement pendant<br>l’exploitation :<br>Faux<br>veillance du variateur.|
|---|---|---|
|**Option**|**Nom**|**Description**|
|[0]|Inactif|La notification est désactivée.|
|[1]|Avertissement|Des notifications d’avertissement sont déclenchées.|
|[2]|Alarm & warning|Les notifications d’alarme et d’avertissement sont déclenchées.|

Définir le type de niveau de notification et activer la surveillance du variateur.

**Tableau 56: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-00.0|Sélectionner l’option requise pour activer la surveillance de<br>l’enroulement du stator.|
|45-00.1|Sélectionner l’option requise pour activer l’enveloppe de charge|
|45-00.2|Sélectionner l’option requise pour activer la vibration du capteur<br>1.|
|45-00.3|Sélectionner l’option requise pour activer la vibration du capteur<br>2.|

#### 45-01 Status

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Faux|
|||l’exploitation :||

Régler le paramètre pour afficher l’état de surveillance actuel.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|L’état est désactivé.|
|[1]|Actif|Affiche l’état de surveillance actuel.|
|[2]|Waiting for baseline|Un calcul de la référence est en cours.|
|[3]|On - while baseline||

#### 45-02 Start Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [6]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique la date et l’heure de démarrage de la fonction de surveillance.

#### 45-03 Stop Time

|Valeur par défaut :<br>Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [6]|
|---|---|---|

<span id="page-666"></span>

|Process :|Tous les process|Indice de conversion :|0|
|---|---|---|---|
|Type de données :|TimeOfDay|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique la date et l’heure d’arrêt de la fonction de surveillance.

#### 45-09 Readout Setting

|Valeur par défaut :|[0] Actual|Type de paramètre :|Option, tableau [6]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Définir le réglage d’affichage.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Actual||
|[1]|Actual rel. To S1 High||
|[2]|Actual rel. To S2 High||
|[3]|Actual rel. To Alarm High||
|[4]|Actual rel. To S1 Low (Only For Load)||
|[5]|Actual rel. To S2 Low (Only For Load)||
|[6]|Actual rel. To Alarm Low (Only For Load)||

**Tableau 57: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-00.0|Sélectionner l’option requise pour activer la surveillance de<br>l’enroulement du stator.|
|45-00.1|Sélectionner l’option requise pour activer l’enveloppe de charge|
|45-00.2|Sélectionner l’option requise pour activer la vibration du capteur<br>1.|
|45-00.3|Sélectionner l’option requise pour activer la vibration du capteur<br>2.|

## 6.34.2 45-1* Cockpit: Actl Status

Utiliser les paramètres de ce groupe pour comparer les valeurs surveillées réelles à tous les seuils à la vitesse de sortie du moteur actuelle.

#### 45-10 Alarm High Threshold

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la limite de seuil maximale. Le variateur déclenche une notification lorsque la limite de seuil est dépassée.

<span id="page-667"></span>

**Tableau 58: Options**

|**ID du paramètre**|**Description**|
|---|---|
|45-10.0|Enroulement du stator|
|45-10.1|Enroulement du stator actif|
|45-10.2|Charge d’enroulement du stator|
|45-10.3|Enveloppe de charge|
|45-10.4|Vibration du capteur 1|
|45-10.5|Vibration du capteur 2|

#### 45-11 Warning S2 High Threshold

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la limite de seuil maximum pour un avertissement de niveau 2 pour l’indice. Le variateur déclenche une notification d’avertissement lorsque la limite de seuil est dépassée.

**Tableau 59: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-11.0|Enroulement du stator|
|45-11.1|Enroulement du stator actif|
|45-11.2|Charge d’enroulement du stator|
|45-11.3|Enveloppe de charge|
|45-11.4|Vibration du capteur 1|
|45-11.5|Vibration du capteur 2|

45-12 Warning S1 High Threshold

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la limite de seuil maximum pour un avertissement de niveau 1 dans l’indice de paramètre. Le variateur déclenche une notification d’avertissement lorsque la limite de seuil est dépassée. La saisie d’une valeur dans le paramètre indique une limite de seuil spécifiée par l’utilisateur.

**Tableau 60: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-12.0|Enroulement du stator|
|45-12.1|Enroulement du stator actif|
|45-12.2|Charge d’enroulement du stator|

<span id="page-668"></span>

**Tableau 60: Indice de paramètre -** (suite)

|45-12.3|Enveloppe de charge|
|---|---|
|45-12.4|Vibration du capteur 1|
|45-12.5|Vibration du capteur 2|

#### 45-13 Actual Monitor Value

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique la valeur actuelle du signal sélectionné.

**Tableau 61: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-13.0|Enroulement du stator|
|45-13.1|Enroulement du stator actif|
|45-13.2|Charge d’enroulement du stator|
|45-13.3|Enveloppe de charge|
|45-13.4|Vibration du capteur 1|
|45-13.5|Vibration du capteur 2|

#### 45-14 Warning S1 Low Threshold

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la limite de seuil minimum pour la notification d’avertissement de niveau 1 dans l’indice de paramètre. Le variateur déclenche une notification lorsque la valeur surveillée réelle chute en dessous de la limite de seuil minimum.

**Tableau 62: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-14.0|Enroulement du stator|
|45-14.1|Enroulement du stator actif|
|45-14.2|Charge d’enroulement du stator|
|45-14.3|Enveloppe de charge|
|45-14.4|Vibration du capteur 1|
|45-14.5|Vibration du capteur 2|

#### 45-15 Warning S2 Low Threshold

|Valeur par défaut :<br>0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [8]|
|---|---|---|

<span id="page-669"></span>

|Process :|Tous les process|Indice de conversion :|-2|
|---|---|---|---|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Régler la limite de seuil minimum pour la notification d’avertissement de niveau 2 dans l’indice de paramètre. Le variateur déclenche une notification d’avertissement de niveau 2 lorsque la valeur surveillée réelle chute en dessous de la limite de seuil spécifiée dans le paramètre.

**Tableau 63: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-15.0|Enroulement du stator|
|45-15.1|Enroulement du stator actif|
|45-15.2|Charge d’enroulement du stator|
|45-15.3|Enveloppe de charge|
|45-15.4|Vibration du capteur 1|
|45-15.5|Vibration du capteur 2|

#### 45-16 Alarm Low Threshold

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 655,35 %, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la limite de seuil minimum dans l’indice de paramètre. Le variateur déclenche une notification d’alarme lorsque la valeur réelle chute en dessous de la limite de seuil minimum.

**Tableau 64: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-16.0|Enroulement du stator|
|45-16.1|Enroulement du stator actif|
|45-16.2|Charge d’enroulement du stator|
|45-16.3|Enveloppe de charge|
|45-16.4|Vibration du capteur 1|
|45-16.5|Vibration du capteur 2|

## 6.34.3 45-2* Baseline Settings

Utiliser les paramètres de ce groupe pour configurer le mode de capture des données de référence.

#### 45-20 Type

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

![](../_img/p0669-14.png){width=720px}

<span id="page-670"></span>

Utiliser le paramètre pour sélectionner le type de calcul de référence.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|Le type de calcul de référence n’est pas défini.|
|[1]|Baseline Run|Sélectionner l’option lorsque l’application peut fonctionner de<br>la vitesse minimale à la vitesse maximale en un seul balayage.<br>Lorsque cette option est activée, la fonction de surveillance<br>conditionnelle définit les points de vitesse. Une fois le calcul de la<br>référence terminé, le moteur effectue une rampe de décélération<br>jusqu’à 0. L’option peut uniquement fonctionner lorsque le mode<br>Hand on est réglé via le panneau de commande.|
|[2]|Online Baseline|Sélectionner l’option dans les applications où l’exécution de<br>référence ne peut pas être utilisée. Dans ce type de calcul de la<br>référence, le variateur est contrôlé par la référence de l’application<br>et les points de vitesse sont enregistrés pendant la durée spécifiée<br>auparamètre 45-24 Duration. L’option peut uniquement<br>fonctionner lorsque le mode Auto on est réglé via le panneau de<br>commande.|

#### 45-21 Status

|Valeur par défaut :|[0] Non démarré|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique l’état actuel du calcul de la référence.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]*|Non démarré|||
|[1]|Baseline run running|||
|[2]|Online baseline running|||
|[3]|Baseline completed|||
|[4]|Baseline failed|||
|[5]|Online inadequate data|||
|45-22 Progress||||
|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Affiche la progression du calcul de la référence. 0 % indique que le calcul de la référence n’a pas démarré et 100 % indique qu’il est terminé.

<span id="page-671"></span>

#### 45-23 Baseline Result Info

|Valeur par défaut :|[0] Aucun|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la sélection requise pour la référence pendant le cycle de référence et la référence en ligne.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Aucun||
|[1]|Baseline run OFF||
|[2]|Reverse direction||
|[3]|Speed limit exceeded||
|[4]|Speed diff low||
|[5]|Step ramp timeout||
|[6]|Stator supply imbalance||
|[7]|Online baseline OFF||
|[8]|Online baseline count limit||
|[9]|Not allowed - motor running||

#### 45-24 Duration

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner une durée appropriée pour le calcul de la référence. Si aucune valeur n’est sélectionnée, le système utilise par défaut 2 minutes pour le cycle de référence et 1 heure pour le cycle de référence en ligne.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|1 min||
|[1]|2 mins||
|[3]|4 mins||
|[6]|10 mins||
|[9]|30 mins||
|[13]|1 heure||
|[16]|2 hours||
|[19]|4 hours||
|[23]|8 hours||
|[27]|1 day||
|[30]|2 days||

![](../_img/p0671-09.png){width=720px}

<span id="page-672"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[33]|5 days||
|[36]|1 week||
|[40]|2 weeks||
|[43]|1 month||
|[46]|2 months||
|[49]|4 months||
|[52]|6 months||

#### 45-25 Online Speed Band

|Valeur par défaut :|5 %|Type de paramètre :|Plage, 0 à 5 %|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour définir un intervalle permettant de capturer les données de référence pour différents points de vitesse lorsque la vitesse du variateur se situe dans la plage de pourcentage spécifiée. Le réglage du paramètre augmente les chances de capturer tous les points de vitesse en mode de référence en ligne.

#### 45-26 Min. Speed

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 35700 [tr/min]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour définir la vitesse minimale du variateur pour démarrer les fonctions de surveillance conditionnelle. Veiller à définir une valeur supérieure à la vitesse limite minimale du moteur. La limite minimale de la vitesse du moteur correspond au réglage du paramètre 4-11 Vit. mot., limite infér. [tr/min]]. Pour plus d’informations, se reporter au guide de programmation du variateur.

#### 45-27 Max. Speed

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 100 à 35700 [tr/min]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Utiliser ce paramètre pour définir la vitesse maximale du variateur pour les fonctions de surveillance conditionnelle. Le réglage de la vitesse minimale et maximale définit la plage de vitesse pour que les fonctions de surveillance conditionnelle soient performantes. Veiller à définir une valeur qui ne dépasse pas la limite maximale de vitesse du moteur. La limite maximale de la vitesse du moteur correspond au réglage du paramètre 4-13 Vit.mot., limite supér. [tr/min]. Pour plus d’informations, se reporter au guide de programmation du variateur.

#### 45-28 Speed Points

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, par. 45-26 à par. 45-27,|
|---|---|---|---|
||||tableau [20]|

<span id="page-673"></span>

|Process :|2 process|Indice de conversion :|67|
|---|---|---|---|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Affiche les points de vitesse de référence calculés dans la plage définie au paramètre 45-26 Min. Speed et paramètre 45-27 Max. speed.

## 6.34.4 45-3* Threshold Config.

#### 45-30 Baseline Statistics

|Valeur par défaut :|[3] Mean ± 3 standard deviation|Type de paramètre :|Option, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le type de données statistiques de référence pour visualiser les limites de seuil calculé pour chaque indice de paramètre. Le seuil calculé est utilisé à des fins de surveillance.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1]|Mean|La moyenne des données de référence est affichée.|
|[2]|Maximum/minimum|Le maximum et le minimum des données de référence sont<br>affichés.|
|[3]*|Mean +/- 3 standard deviation|L’écart moyen à +/-3 écarts types des données de référence est<br>affiché.|

**Tableau 65: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-30.0|Enroulement du stator|
|45-30.1|Enveloppe de charge|
|45-30.2|Vibration du capteur 1|
|45-30.3|Vibration du capteur 2|

#### 45-31 Warning Mode

|Valeur par défaut :|[1] Offset|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner un mode pour définir la limite de seuil pour les avertissements.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Absolute|La valeur absolue est considérée comme une limite de seuil.|
|[1]*|Offset|Calcule le seuil en tant que somme des données de référence|
|||calculées et des valeurs de décalage.|
|[2]|Factor|Calcule le seuil en tant que données de référence x facteur.|

![](../_img/p0673-14.png){width=720px}

<span id="page-674"></span>

Les valeurs peuvent être spécifiées au paramètre 45-34 Warning S2 High, au paramètre 45-35 Warning S1 High, au paramètre 45-36 Warning S1 Low, et au paramètre 45-37 Warning S2 Low. Par exemple, si [0] Absolute est sélectionné, une valeur d’avertissement S2 basse de 200 et une valeur d’avertissement S1 haute de 300, la limite de seuil pour le niveau d’avertissement 2 est comprise entre 200 et 300.

**Tableau 66: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-31.0|Enroulement du stator|
|45-31.1|Enveloppe de charge|
|45-31.2|Vibration du capteur 1|
|45-31.3|Vibration du capteur 2|

#### 45-32 Alarm Mode

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner un mode pour définir les limites de seuil pour les alarmes.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Absolute|La valeur absolue est considérée comme un seuil.|
|[1]|Offset|Calcule le seuil en tant que somme des données de référence|
|||calculées et des valeurs de décalage.|
|[2]|Factor|Calcule le seuil en tant que données de référence * facteur.|

Les valeurs peuvent être spécifiées au paramètre 45-33 Alarm High et au paramètre 45-38 Alarm Low. Par exemple, si [0] Absolute est sélectionné, avec une valeur d’alarme basse de 200 et une valeur d’alarme haute de 300, la limite de seuil pour les alarmes est comprise entre 200 et 300.

**Tableau 67: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|45-32.0|Enroulement du stator|
|45-32.1|Enveloppe de charge|
|45-32.2|Vibration du capteur 1|
|45-32.3|Vibration du capteur 2|

#### 45-33 Alarm High

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 100 %, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de seuil pour la notification d’alarme haute. En fonction du type de mode d’alarme sélectionné par l’utilisateur, un seuil d’alarme élevé est calculé.

<span id="page-675"></span>

**Tableau 68: Options**

|**ID du paramètre**|**Description**|
|---|---|
|45-33.0|Enroulement du stator|
|45-33.1|Enveloppe de charge|
|45-33.2|Vibration du capteur 1|
|45-33.3|Vibration du capteur 2|

#### 45-34 Warning S2 High

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 100 %, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de seuil pour le calcul d’une notification d’avertissement haut S2. En fonction du type de mode d’avertissement sélectionné par l’utilisateur, un seuil d’avertissement S2 haut est calculé.

**Tableau 69: Options**

|**ID du paramètre**|**Description**|
|---|---|
|45-34.0|Enroulement du stator|
|45-34.1|Enveloppe de charge|
|45-34.2|Vibration du capteur 1|
|45-34.3|Vibration du capteur 2|

#### 45-35 Warning S1 High

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de seuil pour le calcul d’une notification d’avertissement haut S1. En fonction du type de mode d’avertissement sélectionné par l’utilisateur, un seuil d’avertissement S1 haut est calculé.

**Tableau 70: Options**

|**ID du paramètre**|**Description**|
|---|---|
|45-35.0|Enroulement du stator|
|45-35.1|Enveloppe de charge|
|45-35.2|Vibration du capteur 1|
|45-35.3|Vibration du capteur 2|

#### 45-36 Warning S1 Low

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 100 %, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|

![](../_img/p0675-15.png){width=720px}

<span id="page-676"></span>

|Type de données :<br>Uint16|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Saisir la valeur de seuil pour le calcul d’une notification d’avertissement bas S1. En fonction du type de mode d’avertissement sélectionné par l’utilisateur, un seuil d’avertissement S1 bas est calculé.

**Tableau 71: Options**

|**ID du paramètre**|**Description**|
|---|---|
|45-36.0|Enroulement du stator|
|45-36.1|Enveloppe de charge|
|45-36.2|Vibration du capteur 1|
|45-36.3|Vibration du capteur 2|

### 45-37 Warning S2 Low

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 100 %, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Saisir la valeur de seuil pour le calcul d’une notification d’avertissement bas S2. En fonction du type de mode d’avertissement sélectionné par l’utilisateur, un seuil d’avertissement S2 bas est calculé.

**Tableau 72: Options**

|**ID du paramètre**|**Description**|
|---|---|
|45-37.0|Enroulement du stator|
|45-37.1|Enveloppe de charge|
|45-37.2|Vibration du capteur 1|
|45-37.3|Vibration du capteur 2|

### 45-38 Alarm Low

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir la valeur de seuil pour le calcul d’une notification d’alarme basse. En fonction du type de mode d’alarme sélectionné, un seuil d’alarme bas est calculé.

**Tableau 73: Options**

|**ID du paramètre**|**Description**|
|---|---|
|45-38.0|Enroulement du stator|
|45-38.1|Enveloppe de charge|
|45-38.2|Vibration du capteur 1|
|45-38.3|Vibration du capteur 2|

<span id="page-677"></span>

### 45-39 Online Baseline Counter

|Valeur par défaut :|2|Type de paramètre :|Plage, 0 à 65535, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir les minutes pendant lesquelles les valeurs surveillées sont capturées pour un point de vitesse pendant la génération de la référence. Les points de vitesse sont capturés pour différents types de surveillance conditionnelle pendant les minutes spécifiées dans ce paramètre.

**Tableau 74: Options**

|**ID du paramètre**|**Description**|
|---|---|
|45-39.0|Enroulement du stator|
|45-39.1|Enveloppe de charge|
|45-39.2|Vibration du capteur 1|
|45-39.3|Vibration du capteur 2|

### 45-40 Extend Factor

|Valeur par défaut :|1,00f|Type de paramètre :|Plage, 0,05 à 5,00f, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Dans ce paramètre, tenir compte du facteur étendu requis pour définir la génération de seuil étendue via le paramètre 45-45 Threshold Generation.

## 6.34.5 45-4* Threshold Generation

Les paramètres de ce groupe de paramètres prennent en charge la génération des seuils du CBM.

### 45-45 Threshold Generation

|Valeur par défaut :|[0] Inactif|Type de paramètre :<br>Option|
|---|---|---|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]*|Inactif|Sans objet.|
|[1]|Generate now|Sur la base des sélections, le seuil pour toutes les fonctions est<br>généré à partir des données de référence réelles.|
|[2]|Auto generate|Sans objet.|
|[3]|Generate now - previous|Sur la base des sélections, le seuil pour toutes les fonctions est<br>généré à partir des données de référence précédentes.|

<span id="page-678"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[4]|Gen. now - stator|Sur la base des sélections, le seuil du stator est généré à partir des<br>données de référence réelles.|
|[5]|Gen. now - load|Sur la base des sélections, le seuil de charge est généré à partir des<br>données de référence réelles.|
|[6]|Gen. now - sensor 1|Sur la base des sélections, le seuil du capteur 1 est généré à partir<br>des données de référence réelles.|
|[7]|Gen. now - sensor 2|Sur la base des sélections, le seuil du capteur 2 est généré à partir<br>des données de référence réelles.|
|[8]|Gen. now - sensor 3|Sur la base des sélections, le seuil du capteur 3 est généré à partir<br>des données de référence réelles.|
|[9]|Gen. now - sensor 4|Sur la base des sélections, le seuil du capteur 4 est généré à partir<br>des données de référence réelles.|
|[10]|Extended auto gen.||

### 45-46 Threshold Limits

|Valeur par défaut :|[0] Limits OK|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Effacer l’avertissement de limite de seuil lorsque le seuil est à un niveau acceptable.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Limits OK||
|[1]|Limits Exceeded||

## 6.34.6 45-5* Sensor Config.

Sélectionner l’entrée analogique pour la configuration du capteur et de l’unité.

### 45-50 Source

|Valeur par défaut :|[0] Aucun|Type de paramètre :|Option, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner une source d’entrée analogique pour recevoir les signaux du capteur. La mise à l’échelle des entrées analogiques s’effectue comme défini au _groupe de paramètres 6-** E/S ana_ . Pour plus d’informations sur le _groupe de paramètres 6-** E/S ana._ , se reporter au guide de programmation du variateur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Aucun||
|[1]|Entrée ANA 53||
|[2]|Entrée ANA 54||

![](../_img/p0678-12.png){width=701px}

<span id="page-679"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[3]|Entrée ANA X30/11||
|[4]|Entrée ANA X30/12||
|[5]|Entrée ANA X42/1||
|[6]|Entrée ANA X42/3||
|[7]|Entrée ANA X42/5||
|[8]|Entrée ANA X48/2||
|[9]|Entrée ANA X49/1||
|[10]|Entrée ANA X49/3||
|[11]|Entrée ANA X49/5||

**Tableau 75: Option**

|**ID du paramètre**|**Description**|
|---|---|
|45-50.0|Vibration du capteur 1|
|45-50.1|Vibration du capteur 2|

### 45-51 Sensor 1 Unit

|Valeur par défaut :|[0] Aucun|Type de paramètre :|Option, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser le paramètre pour définir l’unité des signaux de surveillance du capteur. L’unité est indiquée sur le capteur de vibrations.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Aucun||
|[1]|mm/s||
|[2]|inch/s||
|[3]|m/s2||
|[4]|g||
|[5]|bar||
|[6]|psi||
|[7]|Pa||
|[8]|kPa||
|[9]|MPa||
|[10]|kg/cm2||
|[11]|inHg||
|[12]|m3/h||
|[13]|US gpm||

<span id="page-680"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[14]|l/h||
|[15]|cfm||

### 45-52 Sensor Name

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 20, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|VisStr[12]|Changement pendant|Vrai|
|||l’exploitation :||

Saisir un nom pour le capteur.

## 6.34.7 45-6* Stator Res. Setting

### 45-60 Active Threshold

|Valeur par défaut :|2 %|Type de paramètre :|0 à 100 %|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour activer le contrôle du déséquilibre de l’alimentation de la région de résonance. Saisir la valeur de décalage du seuil à partir des données de référence.

### 45-61 Load Mode

|Valeur par défaut :|[0] Absolute|Type de paramètre :<br>Option|
|---|---|---|
|Process :|2 process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]*|Absolute|La valeur absolue spécifiée auparamètre 45-33 Alarm Highest<br>considérée comme le seuil de notification.|
|[1]|Offset|Le seuil de notification est la somme des données de référence<br>calculées et des valeurs de décalage spécifiées duparamètre<br>45-33auparamètre 45-38.|
|[2]|Factor|Les limites de seuil sont calculées en tant que données de<br>référence * valeur de facteur spécifiée duparamètre 45-33au<br>paramètre 45-38.|

### 45-62 Load Threshold

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|

<span id="page-681"></span>

|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|
|---|---|---|---|
|5-63 Imbalance Li<br>Valeur par défaut :|mit<br>0,50 %|Type de paramètre :|Plage, 0,05 à 10 %|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

### 45-63 Imbalance Limit

### 45-64 Imbalance Value

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique la valeur réelle du déséquilibre de l’alimentation.

### 45-65 DC-link Ripple Limit

|Valeur par défaut :|0,35 %|Type de paramètre :|0,05-10 %|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Lorsque la fréquence de sortie du moteur correspond à la fréquence de l’ondulation de tension du bus CC, la valeur de décalage du seuil s’active.

45-66 DC-link Ripple Value

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Afficher la valeur réelle de l’ondulation de tension du bus CC.
