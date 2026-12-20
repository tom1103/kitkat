# 6.9 Réglages de l’appareil (indice de menu 8)

## 6.9.1 Vue d’ensemble des réglages de l’appareil

Ce groupe de paramètres contient des paramètres permettant de personnaliser et d’adapter le comportement du variateur et la conception de l’interface utilisateur.

<span id="page-285"></span>

## 6.9.2 État (indice de menu 8.1)

#### P 8.1.1 Date et heure

Affiche la date et l’heure actuelles du système.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|2799|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|DATE_AND_TIME|**Type d’accès :**|Lecture/écriture|

#### P 8.1.2 Serveur NTP actif

Affiche le serveur de protocole de synchronisation réseau (NTP) actif.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|6230|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|STRING|**Type d’accès :**|Lecture seule|

#### P 8.1.3 Dernière heure reçue (NTP)

Affiche la dernière heure reçue d’un serveur de protocole de synchronisation réseau.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|6235|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|DATE_AND_TIME|**Type d’accès :**|Lecture seule|

## 6.9.3 Unités (indice de menu 8.2)

#### P 8.2.2 Sélection de l’unité

Sélectionner le système d’unité utilisé.

|**Valeur par défaut :**|\*|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2801|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|USINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0285-16.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|SI (unités métriques)|Système d’unités international.|
|1|USCS (unités usuelles aux États-Unis)|Unités usuelles aux États-Unis.|

#### P 8.2.3 Unité de vitesse

Sélectionner l’unité de vitesse.

|**Valeur par défaut :**<br>1 (RPM)|**Type de paramètre :**|Sélection|
|---|---|---|

<span id="page-286"></span>

|**Numéro de**|2813|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|USINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0286-03.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Hz|Utiliser Hz comme unité de vitesse.|
|1|tr/min|Utiliser tr/min comme unité de vitesse.|

## 6.9.4 Panneau de commande (indice de menu 8.3)

### 6.9.4.1 Réglages généraux (indice de menu 8.3.1)

#### S 8.3.1.2 Réglages date et heure

Réglages généraux de la date et de l’heure du panneau de commande.

### 6.9.4.2 Ligne d’état (indice de menu 8.3.2)

#### P 8.3.2.1 Ligne d’état gauche

Sélectionner le paramètre pour le champ de gauche dans la ligne d’état.

|**Valeur par défaut :**|65001 (valeur de sortie actuelle)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4332|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|65001|Valeur de sortie actuelle|Affiche la valeur de sortie actuelle en fonction du mode de<br>fonctionnement.|
|65002|Valeur de référence actuelle|Affiche la valeur de consigne actuelle en fonction du mode de<br>fonctionnement.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|

![](../_img/p0286-16.png){width=702px}

<span id="page-287"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du<br>moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

#### P 8.3.2.2 Ligne d’état droite

Sélectionner le paramètre pour le champ de droite dans la ligne d’état.

|**Valeur par défaut :**|65002 (Valeur de référence actuelle)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4331|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

<span id="page-288"></span>

##### Description des paramètres

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|65001|Valeur de sortie actuelle|Affiche la valeur de sortie actuelle en fonction du mode de<br>fonctionnement.|
|65002|Valeur de référence actuelle|Affiche la valeur de consigne actuelle en fonction du mode de<br>fonctionnement.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|

![](../_img/p0288-03.png){width=702px}

<span id="page-289"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du|
|||moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

#### P 8.3.2.3 Ligne d’état centrale

Sélectionner le paramètre pour le champ central dans la ligne d’état.

|**Valeur par défaut :**|9008 (Puissance actuelle de l’arbre moteur)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|4333|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|0|Aucun|Aucun élément sélectionné.|
|65001|Valeur de sortie actuelle|Affiche la valeur de sortie actuelle en fonction du mode de<br>fonctionnement.|
|65002|Valeur de référence actuelle|Affiche la valeur de consigne actuelle en fonction du mode de<br>fonctionnement.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|

![](../_img/p0289-08.png){width=702px}

<span id="page-290"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du<br>moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

### 6.9.4.3 Écran d’état 1 (indice de menu 8.3.3)

#### P 8.3.3.1 Valeur d’état 1.1

Sélectionner le paramètre pour la valeur d’état 1.1.

|**Valeur par défaut :**|65001 (valeur de sortie actuelle)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|300|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|65001|Valeur de sortie actuelle|Affiche la valeur de sortie actuelle en fonction du mode de|
|||fonctionnement.|
|65002|Valeur de référence actuelle|Affiche la valeur de consigne actuelle en fonction du mode de<br>fonctionnement.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|

<span id="page-291"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du<br>moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

#### P 8.3.3.2 Valeur d’état 1.2

Sélectionner le paramètre pour la valeur d’état 1.2.

|**Valeur par défaut :**<br>0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|

<span id="page-292"></span>

|**Numéro de**|301|**Unité :**<br>–|
|---|---|---|
|**paramètre :**|||
|**Type de données :**|UDINT|**Type d’accès :**<br>Lecture/écriture|
|Voici les sélections po|ur le paramètre.||
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|Aucun|Aucun élément sélectionné.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|

<span id="page-293"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été|
|||actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du|
|||moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

#### P 8.3.3.3 Valeur d’état 1.3

Sélectionner le paramètre pour la valeur d’état 1.3.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|302|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|0|Aucun|Aucun élément sélectionné.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|

![](../_img/p0293-08.png){width=702px}

<span id="page-294"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du<br>moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

#### P 8.3.3.4 Valeur d’état 1.4

Sélectionner le paramètre pour la valeur d’état 1.4.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|303|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|

![](../_img/p0294-08.png){width=702px}

<span id="page-295"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du<br>moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

#### P 8.3.3.5 Valeur d’état 1.5

Sélectionner le paramètre pour la valeur d’état 1.5.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|304|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

<span id="page-296"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du<br>moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

<span id="page-297"></span>

### 6.9.4.4 Écran d’état 2 (indice de menu 8.3.4)

#### P 8.3.4.1 Valeur d’état 2.1

Sélectionner le paramètre pour la valeur d’état 2.1.

|**Valeur par défaut :**|9010 (Vitesse de l’arbre moteur)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|310|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|0|Aucun|Aucun élément sélectionné.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|

<span id="page-298"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du<br>moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

#### P 8.3.4.2 Valeur d’état 2.2

Sélectionner le paramètre pour la valeur d’état 2.2.

|**Valeur par défaut :**|9009 (Couple moteur)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|311|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|

![](../_img/p0298-08.png){width=702px}

<span id="page-299"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du<br>moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

#### P 8.3.4.3 Valeur d’état 2.3

Sélectionner le paramètre pour la valeur d’état 2.3.

|**Valeur par défaut :**|9008 (Puissance actuelle de l’arbre moteur)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|312|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|

<span id="page-300"></span>

##### Description des paramètres

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du<br>moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

#### P 8.3.4.4 Valeur d’état 2.4

Sélectionner le paramètre pour la valeur d’état 2.4.

|**Valeur par défaut :**|0 (Aucun)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|313|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0300-06.png){width=701px}

<span id="page-301"></span>

##### Description des paramètres

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|

<span id="page-302"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**||
|---|---|---|---|
|**sélection**||||
|2009|Heures de fonctionnement actif|Indique le nombre total d’heure<br>moteur.|s de fonctionnement actif du|
|2002|Consommation d’énergie|Indique l’énergie consommée.||
|**8.3.4.5 Valeur d’é**<br>électionner le param<br>**Valeur par défaut :**|**tat 2.5**<br>ètre pour la valeur d’état 2.5.<br>0 (Aucun)|**Type de paramètre :**|Sélection|
|**Numéro de**|314|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

#### P 8.3.4.5 Valeur d’état 2.5

Sélectionner le paramètre pour la valeur d’état 2.5.

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|Aucun élément sélectionné.|
|9011|Vitesse du moteur|Indique la vitesse du moteur réelle.|
|9000|Courant du moteur|Indique le courant actuel du moteur.|
|9010|Vitesse de l’arbre moteur|Indique la vitesse de l’arbre en tr/min.|
|9009|Couple moteur|Indique le couple actuel moteur.|
|1708|Couple relatif moteur|Indique le couple actuel moteur en % du couple moteur nominal.|
|9005|Motor Voltage|Indique la tension actuelle du moteur.|
|9008|Puissance actuelle de l’arbre moteur|Indique la puissance actuelle au niveau de l’arbre moteur.|
|674|Vitesse du statisme|Indique la vitesse du statisme.|
|6075|Sortie contrôleur de process|Indique la sortie du contrôleur de process en Hz. Il s’agit de la<br>référence de vitesse fournie au contrôleur de vitesse.|
|6090|Valeur de retour|Affiche la valeur réelle du retour.|
|1718|Référence de vitesse|Indique la référence de vitesse.|
|6092|Valeur de consigne|Affiche la valeur réelle de la consigne.|
|6151|Référence de vitesse finale|Affiche la valeur de la référence de vitesse avant de l’envoyer au<br>contrôleur de vitesse.|
|6153|Référence de vitesse du panneau de<br>commande|Affiche la valeur de la référence de vitesse donnée par le panneau<br>de commande.|
|6155|Référence de couple locale|Affiche la référence de couple locale définie sur le panneau de<br>commande.|
|9007|Vitesse de retour|Indique la vitesse de retour.|
|9044|Tension bus-CC|Affiche la tension réelle du bus CC.|
|9041|Fréquence du réseau|Indique la fréquence actuelle du réseau.|
|9040|Tension réseau (RMS)|Indique la tension réseau moyenne (RMS).|
|9048|Tension réseau L1-L2 (RMS)|Indique la tension réseau L1-L2 (RMS).|

<span id="page-303"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|9049|Tension réseau L2-L3 (RMS)|Indique la tension réseau L2-L3 (RMS).|
|9050|Tension réseau L3-L1 (RMS)|Indique la tension réseau L3-L1 (RMS).|
|9047|Déséquilibre de la tension réseau|Indique le déséquilibre de la tension du réseau en %. Une valeur<br>supérieure à 3 % peut indiquer des problèmes de réseau.|
|2950|Température du radiateur|Indique la température du radiateur du module de puissance.|
|2952|Température de l’unité de contrôle|Indique la température de l’unité de contrôle.|
|21094|État logique|Indique l’état actif actuel dans la logique.|
|21095|Durée dans l’état actuel|Indique la durée pendant laquelle l’état actuel de la logique a été<br>actif.|
|9015|Fréquence de sortie|Affiche la fréquence de sortie.|
|2009|Heures de fonctionnement actif|Indique le nombre total d’heures de fonctionnement actif du<br>moteur.|
|2002|Consommation d’énergie|Indique l’énergie consommée.|

## 6.9.5 Date et heure (indice de menu 8.4)

#### P 8.4.1 Mode temps

Sélectionner le mode temps. Active automatiquement le NTP.

|**Valeur par défaut :**|1 (Auto (NTP))|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|6232|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|USINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0303-07.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Manuel|Désactive le NTP.|
|1|Auto (NTP)||

#### P 8.4.2 Date et heure

Configurer l’heure et la date réelles. Le format est AAAA-MM-JJ et HH:MM:SS.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|
|**Numéro de**<br>2800|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>DATE_AND_TIME<br>**8.4.3 Serveur NTP 1**<br>onfigurer l’adresse IPv4 du serveur NTP 1 demandé.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (\* à \*)|

#### P 8.4.3 Serveur NTP 1

Configurer l’adresse IPv4 du serveur NTP 1 demandé.

![](../_img/p0303-15.png){width=701px}

<span id="page-304"></span>

|**Numéro de**|6233|**Unité :**|–|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|STRING|**Type d’accès :**|Lecture/écriture|
|**8.4.4 Serveur NTP**<br>onfigurer l’adresse IP<br>**Valeur par défaut :**|**2**<br>v4 du serveur NTP 2 demandé.<br>–|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**|6234|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|STRING|**Type d’accès :**|Lecture/écriture|

#### P 8.4.4 Serveur NTP 2

Configurer l’adresse IPv4 du serveur NTP 2 demandé.

## 6.9.6 Logique (indice de menu 8.5)

### 6.9.6.1 État (indice de menu 8.5.1)

#### P 8.5.1.1 Référence de vitesse logique

Indique la référence de vitesse logique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|21110|**Unité :**|Hz|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**8.5.1.2 Référence**<br>ffiche la référence de<br>**Valeur par défaut :**|**de couple logique**<br>couple logique.<br>NA|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**<br>**paramètre :**|21111|**Unité :**|%|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**8.5.1.3 Référence**<br>ndique la référence d<br>**Valeur par défaut :**|**de process Logique**<br>e process Logique.<br>NA|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**<br>**paramètre :**|21112|**Unité :**|UnitéDeProcessPersonnalisée|
|**Type de données :**<br>**8.5.1.10 État logi**<br>ndique l’état actif act|REAL<br>**que**<br>uel dans la logique.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|NA|**Type de paramètre :**|Sélection|
|**Numéro de**<br>**paramètre :**|21094|**Unité :**|–|
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

#### P 8.5.1.2 Référence de couple logique

Affiche la référence de couple logique.

#### P 8.5.1.3 Référence de process Logique

Indique la référence de process Logique.

#### P 8.5.1.10 État logique

Indique l’état actif actuel dans la logique.

<span id="page-305"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun état|Aucun état actif.|
|1|État 1|État 1 actif.|
|2|État 2|État 2 actif.|
|3|État 3|État 3 actif.|
|4|État 4|État 4 actif.|
|5|État 5|État 5 actif.|

#### P 8.5.1.11 Durée dans l’état actuel

Indique la durée pendant laquelle l’état actuel de la logique a été actif.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|21095|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.9.7 Jeux de paramètres préconfigurés (indice de menu 8.6)

#### P 8.6.1 Sélection OGD

Sélectionne un jeu de paramètres prédéfinis pour les différents moteurs One Gear Drive. Le variateur est configuré conformément aux spécifications du fabricant du moteur pour assurer des performances optimales.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>404|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|
