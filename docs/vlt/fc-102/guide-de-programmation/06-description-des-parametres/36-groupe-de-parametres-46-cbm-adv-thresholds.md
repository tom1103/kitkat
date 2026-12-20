# 6.36 Groupe de paramètres 46- CBM Adv. Thresholds

## 6.36.1 46-0* History

Les paramètres de ce groupe contiennent l’historique des seuils, tels que les horodatages de la dernière modification.

### 46-00 Last Change Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [6]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre indique l’horodatage de la dernière modification d’un seuil de notification.

<span id="page-684"></span>

## 6.36.2 46-0* General

### 46-07 Monitoring Min Speed

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, 0 à 35700 [tr/min]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre surveille la vitesse minimale définie au paramètre 45-45 Threshold Generation.

### 46-08 Monitoring Max Speed

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, 0 à 35700 [tr/min]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre surveille la vitesse maximale définie au paramètre 45-45 Threshold Generation.

### 46-09 Monitoring Speeds

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, 0 à 37500 [tr/min],<br>tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre indique les 20 points de vitesse en tr/min. Par défaut, la vitesse minimale de référence est prise en compte.

## 6.36.3 46-1* Timing

### 46-10 Alarm Time

|Valeur par défaut :|10 s|Type de paramètre :|Plage, 0 à 60000 s, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Régler le temps en secondes pendant lequel l’alarme n’est pas déclenchée. Lorsque la valeur surveillée est supérieure ou inférieure au seuil d’alarme pendant au-delà de la durée spécifiée dans ce paramètre, une alarme se déclenche. Le temps d’alarme est la durée en secondes pendant laquelle un état de surveillance doit dépasser le seuil d’alarme avant de déclencher une alarme.

**Tableau 76: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|46-10.0|Enroulement du stator|
|46-10.1|Enveloppe de charge|
|46-10.2|Vibration du capteur 1|
|46-10.3|Vibration du capteur 2|

<span id="page-685"></span>

### 46-11 Warning S2 Time

|Valeur par défaut :|10 s|Type de paramètre :|Plage, 0 à 60000 s, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Régler le délai d’attente (en secondes) avant déclenchement de l’avertissement S2. Lorsque la valeur surveillée est supérieure ou inférieure au seuil d’avertissement S2 au-delà du délai spécifié dans le paramètre, un avertissement S2 se déclenche.

**Tableau 77: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|46-11.0|Enroulement du stator|
|46-11.1|Enveloppe de charge|
|46-11.2|Vibration du capteur 1|
|46-11.3|Vibration du capteur 2|

### 46-12 Warning S1 Time

|Valeur par défaut :|10 s|Type de paramètre :|Plage, 0 à 60000 s, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Régler le temps en secondes pendant lequel l’avertissement S1 n’est pas déclenché. Lorsque la valeur surveillée est supérieure ou inférieure au seuil d’avertissement S1 pendant plus longtemps que le temps spécifié dans le paramètre, un avertissement S1 se déclenche.

**Tableau 78: Indice de paramètre**

|**ID du paramètre**|**Description**|
|---|---|
|46-12.0|Enroulement du stator|
|46-12.1|Enveloppe de charge|
|46-12.2|Vibration du capteur 1|
|46-12.3|Vibration du capteur 2|

### 46-13 Interpolation Type

|Valeur par défaut :|[0] Linéaire|Type de paramètre :|Option, tableau [6]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Définir le type de paramètre d’interpolation pour construire des points de vitesse précis.

<span id="page-686"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Linéaire|Sélectionner cette option pour la surveillance du stator et de la|
|||charge.|
|[1]|Staircase|Sélectionner cette option pour la surveillance des vibrations.|

**Tableau 79: Tableau d’indice**

|**ID du paramètre**|**Description**|
|---|---|
|46-13.0|Enroulement du stator|
|46-13.1|Enveloppe de charge|
|46-13.2|Vibration du capteur 1|
|46-13.3|Vibration du capteur 2|

## 6.36.4 46-2* Stator

### 46-20 Alarm High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme haute pour la surveillance du stator. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme haute se déclenche. Le paramètre contient 20 valeurs d’indice pour configurer manuellement Stator Winding Monitoring Alarm High Threshold pour chaque point de vitesse individuel.

### 46-21 Warning S2 High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme d’avertissement S2 pour la surveillance du stator. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’avertissement S2 haut, un avertissement S2 haut se déclenche. Le paramètre contient 20 valeurs d’indice pour configurer manuellement Stator Winding Monitoring Warning S2 High Threshold pour chaque point de vitesse individuel.

### 46-22 Stator Warning S1

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

<span id="page-687"></span>

Régler la valeur de seuil qui définit un avertissement haut S1 pour la surveillance du stator. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’avertissement S1 haut, un avertissement S1 haut se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Stator Winding Monitoring Warning S1 High Threshold pour chaque point de vitesse individuel.

### 46-23 Resonance Active

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

### 46-24 Resonance Load

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

## 6.36.5 46-3* Load

Utiliser les paramètres de ce groupe pour saisir, régler et afficher les valeurs de seuil de la fonction de surveillance de l’enveloppe de charge.

### 46-30 Alarm High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 200 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme haute pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme haute se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Load Alarm High Threshold pour chaque point de vitesse individuel.

### 46-31 Warning S2 High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 200 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit un avertissement haut S2 pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’avertissement S2, un avertissement S2 haut se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Load Warning S2 High Threshold pour chaque point de vitesse individuel.

### 46-32 Warning S1 High

|Valeur par défaut :<br>0 %<br>Type de paramètre :|Plage, 0 à 200 %, tableau [20]|
|---|---|

<span id="page-688"></span>

|Process :|Tous les process|Indice de conversion :|-2|
|---|---|---|---|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Régler la valeur de seuil qui définit un avertissement haut S1 pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’avertissement S1 haut, un avertissement S1 haut se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Load Warning S1 High Threshold pour chaque point de vitesse individuel.

### 46-33 Warning S1 Low

|Valeur par défaut|0 %|Type de paramètre :|Plage, 0 à 200 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit un avertissement bas S1 pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’avertissement S1, un avertissement S1 bas se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Load Warning S1 Low Threshold pour chaque point de vitesse individuel.

### 46-34 Warning S2 Low

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 200 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit un avertissement bas S2 pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’avertissement S2, un avertissement S2 bas se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Load Warning S2 Low Threshold pour chaque point de vitesse individuel.

### 46-35 Alarm Low

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 200 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme basse pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme basse se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Load Alarm Low Threshold pour chaque point de vitesse individuel.

## 6.36.6 46-4* Sensor 1

Utiliser les paramètres de ce groupe pour saisir, régler et afficher les valeurs de seuil de la fonction de surveillance du capteur 1.

<span id="page-689"></span>

### 46-40 Alarm High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme basse pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme basse se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Vibration 1 Alarm High Threshold pour chaque point de vitesse individuel.

### 46-41 Warning S2 High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme basse pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme basse se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Vibration 1 Warning S2 High Threshold pour chaque point de vitesse individuel.

### 46-42 Warning S1 High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme basse pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme basse se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Vibration 1 Warning S2 High Threshold pour chaque point de vitesse individuel.

### 46-43 Warning Low

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

### 46-44 Alarm Low

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|

![](../_img/p0689-14.png){width=720px}

<span id="page-690"></span>

|Type de données :<br>Uint16|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

## 6.36.7 46-5* Sensor 2

Utiliser les paramètres de ce groupe pour saisir, régler et afficher les valeurs de seuil de la fonction de surveillance du capteur 2.

### 46-50 Alarm High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme basse pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme basse se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Vibration 2 Alarm High Threshold pour chaque point de vitesse individuel.

### 46-51 Warning S2 High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme basse pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme basse se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Vibration 2 Warning S2 High Threshold pour chaque point de vitesse individuel.

### 46-52 Warning S1 High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme basse pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme basse se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Vibration 2 Alarm High Threshold pour chaque point de vitesse individuel.

### 46-53 Warning Low

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|

<span id="page-691"></span>

|Type de données :<br>Uint16|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

### 46-54 Alarm Low

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

## 6.36.8 46-6* Sensor 3

Utiliser les paramètres de ce groupe pour saisir, régler et afficher les valeurs de seuil de la fonction de surveillance du capteur 3.

### 46-60 Alarm High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une alarme basse pour la surveillance de l’enveloppe de charge. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme basse se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Vibration 2 Alarm High Threshold pour chaque point de vitesse individuel.

### 46-61 Warning S2 High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une notification d’avertissement S2 pour la surveillance. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, un avertissement S2 haut se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Warning S2 High Threshold pour chaque point de vitesse individuel.

### 46-62 Warning S1 High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

<span id="page-692"></span>

Régler la valeur de seuil qui définit une notification d’avertissement haut de niveau 1 pour la surveillance. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, un avertissement haut se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Warning S1 High Threshold pour chaque point de vitesse individuel.

### 46-63 Warning Low

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

### 46-64 Alarm Low

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

## 6.36.9 46-7* Sensor 4

Utiliser les paramètres de ce groupe pour saisir, régler et afficher les valeurs de seuil de la fonction de surveillance du capteur 4.

### 46-70 Alarm High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une notification d’alarme haute pour la surveillance. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, une alarme haute se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Alarm High Threshold pour chaque point de vitesse individuel.

### 46-71 Warning S2 High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une notification d’avertissement haut de niveau 2 pour la surveillance. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, un avertissement haut se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Warning Stage 2 High Threshold pour chaque point de vitesse individuel.

<span id="page-693"></span>

### 46-72 Warning S1 High

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la valeur de seuil qui définit une notification d’avertissement haut de niveau 1 pour la surveillance. Lorsque la valeur surveillée dépasse le seuil spécifié dans le paramètre pendant la durée spécifiée dans le temps d’alarme, un avertissement haut se déclenche. Le paramètre contient 20 valeurs d’indice qui peuvent être utilisées pour configurer manuellement Warning Stage 1 High Threshold pour chaque point de vitesse individuel.

### 46-73 Warning Low

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

### 46-74 Alarm Low

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|
