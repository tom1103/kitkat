# 4.15 Groupe de paramètres 20- Drive Closed Loop

## 4.15.1 Présentation du groupe de paramètres 20- Drive Closed Loop

Ce groupe de paramètres permet de configurer le régulateur PI en boucle fermée qui contrôle la fréquence de sortie du variateur.

## 4.15.2 20-0* Feedback

Ce groupe de paramètres permet de configurer le signal de retour du régulateur PI en boucle fermée du variateur.

#### 20-00 Feedback 1 Source

|**Valeur par défaut :**|[0] No function|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|

<span id="page-173"></span>

|**Type de données :**<br>Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|---|---|---|

Ce paramètre définit l’entrée à utiliser comme source du signal de retour.

|**Option**|**Nom**|
|---|---|
|[0]*|No function|
|[1]|Analog input 53|
|[2]|Analog input 54|
|[3]|Pulse input 29|
|[100]|Bus feedback 1|
|[101]|Bus feedback 2|
|[104]|Sensorless Flow|
|[105]|Sensorless Pressure|

![](../_img/p0173-05.png){width=364px}

**20-01 Feedback 1 Conversion**

|**Valeur par défaut :**|[0] Linear|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre permet d’appliquer une fonction de conversion à Retour 1. Sélectionner [0] Linear pour laisser le signal de retour inchangé.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Linear|[0] Linearn’a pas d’effet sur le signal de retour.|
|[1]|Square root|[1] Square rootest généralement utilisée lorsqu’un capteur de|
|||pression fournit un signal de retour de débit.|

#### 20-03 Feedback 2 Source

|**Valeur par défaut :**|[0] No function|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Le signal de retour réel est composé de trois signaux d’entrée différents max. Sélectionner l’entrée du variateur à traiter comme la source du deuxième de ces signaux. Les autres signaux d’entrée sont définis au paramètre 20-00 Feedback 1 Source et au paramètre 20-06 Feedback 3 Source.

|**Option**|**Nom**|
|---|---|
|[0]*|No function|
|[1]|Analog input 53|
|[2]|Analog input 54|
|[3]|Pulse input 29|

![](../_img/p0173-14.png){width=703px}

<span id="page-174"></span>

|**Option**|**Nom**|
|---|---|
|[100]|Bus feedback 1|
|[101]|Bus feedback 2|

#### 20-04 Feedback 2 Conversion

|**Valeur par défaut :**|[0] Linear|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Faux|
|||**l’exploitation :**||

Ce paramètre permet d’appliquer une fonction de conversion au retour 2. Sélectionner [0] Linear pour laisser le signal de retour inchangé.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Linear|[0] Linearn’a pas d’effet sur le signal de retour.|
|[1]|Square root|[1] Square rootest généralement utilisée lorsqu’un capteur de|
|||pression fournit un signal de retour de débit.|

|**20-06 Feedback 3 Source**||||
|---|---|---|---|
|**Valeur par défaut :**|[0] No function|**Type de paramètre :**|Option|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Le signal de retour réel est composé de trois signaux d’entrée différents max. Sélectionner l’entrée du variateur à traiter comme la source du deuxième de ces signaux. Les autres signaux d’entrée sont définis au paramètre 20-00 Feedback 1 Source et au paramètre 20-03 Feedback 2 Source.

|**Option**<br>**Nom**|
|---|
|[0]*<br>No function|
|[1]<br>Analog input 53|
|[2]<br>Analog input 54|
|[3]<br>Pulse input 29|
|[100]<br>Bus feedback 1|
|[101]<br>Bus feedback 2|

![](../_img/p0174-09.png){width=364px}

#### 20-07 Feedback 3 Conversion

|**Valeur par défaut :**|[0] Linear|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Faux|
|||**l’exploitation :**||

Ce paramètre permet d’appliquer une fonction de conversion au retour 3. Sélectionner Linéaire pour laisser le retour inchangé.

<span id="page-175"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Linear|[0] Linearn’a pas d’effet sur le signal de retour.|
|[1]|Square root|[1] Square rootest généralement utilisée lorsqu’un capteur de|
|||pression fournit un signal de retour de débit.|

#### 20-12 Reference/Feedback Unit

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Sélectionner l’unité à utiliser dans les références et retours en boucle fermée.

|**Option**|**Nom**|
|---|---|
|[0]|None|
|[20]|l/s|
|[23]|m3/s|
|[24]|m3/min|
|[25]|m3/h|
|[71]|bar|
|[73]|kPa|
|[74]|m Wg|
|[75]|mm Hg|
|[120]|GPM|
|[121]|gal/s|
|[122]|gal/min|
|[123]|gal/h|
|[124]|CFM|
|[125]|ft<sup>3</sup>/s|
|[126]|ft<sup>3</sup>/min|
|[170]|psi|
|[171]|lb/in2|
|[172]|in WG|
|[173]|ft WG|
|[174]|in Hg|

## 4.15.3 20-2* Feedback/Setpoint

Groupe de paramètres de fonction de retour et consignes. Sélection des retour et consigne utilisés. La consigne et le signal de retour peuvent constituer une paire fixe ou être sélectionnés séparément en fonction de comparaisons logiques.

<span id="page-176"></span>

##### 20-20 Feedback Function

|**Valeur par défaut :**|[3] Minimum|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la manière de calculer le retour. Le retour peut être une source de retour simple ou une combinaison de plusieurs retours.

|**Option**|**Nom**|
|---|---|
|[0]|Sum|
|[1]|Difference|
|[2]|Average|
|[3]*|Minimum|
|[4]|Maximum|

##### 20-21 Setpoint 1

|**Valeur par défaut :**|0.000 ProcessCtrlUnit|**Type de paramètre :**|Plage (-4999.000–4999.000<br>ProcessCtrlUnit)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Consigne 1 est utilisée en boucle fermée comme réf. de comparaison des val. de retour. La consigne peut être compensée par des références digitales, analogiques ou de bus.

## 4.15.4 20-6* Sensorless

Paramètres en l’absence de capteur. Voir également le paramètre 16-26 Power Filtered [kW], le paramètre 16-27 Power Filtered [hp], le paramètre 18-50 Sensorless Readout [unit], et le paramètre 20-00 Feedback 1 Source.

##### 20-60 Sensorless Unit

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner l’unité à utiliser avec le paramètre 18-50 Sensorless Readout [unit].

|**Option**|**Nom**|
|---|---|
|[0]|None|
|[20]|l/s|
|[23]|m3/s|
|[24]|m3/min|
|[25]|m3/h|
|[71]|bar|

<span id="page-177"></span>

|**Option**<br>**Nom**|
|---|
|[73]<br>kPa|
|[74]<br>m Wg|
|[75]<br>mm Hg|
|[120]<br>GPM|
|[121]<br>gal/s|
|[122]<br>gal/min|
|[123]<br>gal/h|
|[124]<br>CFM|
|[125]<br>ft<sup>3</sup>/s|
|[126]<br>ft<sup>3</sup>/min|
|[170]<br>psi|
|[171]<br>lb/in2|
|[172]<br>in WG|
|[173]<br>ft WG|
|[174]<br>in Hg|

##### 20-69 Sensorless Information

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–25), tableau [8]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher les infos concernant les données sans capteur.

## 4.15.5 20-8* PI Basic Settings

Paramètres de configuration des fonctions de base du régulateur PI intégré.

##### 20-81 PI Normal/Inverse Control

|**Valeur par défaut :**|[0] Normal|**Type de paramètre :**<br>Option|
|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**<br>–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]*|Normal|Régler le contrôle de process pour qu’il augmente la fréquence de<br>sortie lorsque l’erreur de process est positive.|
|[1]|Inverse|Réduire la fréquence de sortie lorsque l’erreur de process est<br>positive.|

<span id="page-178"></span>

##### 20-83 PI Start Speed [Hz]

|**Valeur par défaut :**|0.0 Hz|**Type de paramètre :**|Plage (0.0–200.0 Hz)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la vitesse du moteur à atteindre comme signal de démarrage du régulateur PI. Après la mise sous tension, le variateur fonctionne en contrôle de vitesse en boucle ouverte. Lorsque la vitesse de démarrage du régulateur process PID est atteinte, le variateur commute sur régulateur PID.

##### 20-84 On Reference Bandwidth

|**Valeur par défaut :**|5%|**Type de paramètre :**|Plage (0–200%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir la largeur de bande On Reference. Lorsque l’erreur PI (différence entre la référence et le retour) est supérieure à la valeur définie pour ce paramètre, le bit d’état On Reference est haut (1).

## 4.15.6 20-9* PI Controller

Par. de configuration du régulateur PI de process.

##### 20-91 PI Anti Windup

|**Valeur par défaut :**|[1] On|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|
|**Option**|**Nom**|**Description**||
|[0]|Off|Continue à réguler une erreur<br>peut pas être augmentée ou r|même si la fréquence de sortie ne<br>éduite.|
|[1]*|On|Stopper la régulation d’une er<br>ne peut plus être ajustée.|reur lorsque la fréquence de sortie|

##### 20-93 PI Proportional Gain

|**Valeur par défaut :**|0.50|**Type de paramètre :**|Plage (0.00–10.00)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le gain proportionnel du régulateur de process. Une régulation rapide est obtenue à une amplification élevée. Cependant un gain trop important peut affecter la régularité du process.

##### 20-94 PI Integral Time

|**Valeur par défaut :**<br>20.00 s|**Type de paramètre :**<br>Plage (0.10–9999.00 s)|
|---|---|

<span id="page-179"></span>

|**Process :**|Tous les process|**Indice de conversion :**|-2|
|---|---|---|---|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir le temps d’intégration du régulateur de process. Un temps d’intégration de courte durée se traduit par une régulation rapide, mais si cette durée est trop courte, le process devient instable. Un temps d’intégration trop long désactive l’action intégrale.

##### 20-97 PI Feed Forward Factor

|**Valeur par défaut :**|0%|**Type de paramètre :**|Plage (0–400%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir le facteur d’anticipation PI. Le facteur d’anticipation émet une fraction constante du signal de référence pour contourner la régulation PI. Par conséquent, le PI n’affecte que la fraction restante du signal de commande. Le facteur d’anticipation peut accroître la performance dynamique.
