# 4.14 Groupe de paramètres 18- Info & Readouts

## 4.14.1 18-1* Fire Mode Log

Afficher les 10 derniers défauts max., supprimés en mode incendie, [0] correspondant aux dernières données enregistrées et [9] aux plus anciennes. Codes d’erreur, val. et horodatage visualisables pour toutes les données enregistrées.

#### 18-10 FireMode Log:Event

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–255), tableau [10]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher l’événement du mode incendie.

## 4.14.2 18-5* Ref. & Feedb.

Par. de rapport de l’entrée de réf. et de signal de retour.

#### 18-50 Sensorless Readout [unit]

|**Valeur par défaut :**|0.000 SensorlessUnit|**Type de paramètre :**|Plage (-999999.999–999999.999<br>SensorlessUnit)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Faux|

Afficher la pression ou le débit découlant des calculs sans capteur. Cette valeur ne sert pas pour le contrôle. Elle n’est actualisée que si les données sans capteur prennent en charge le débit et la pression.

## 4.14.3 18-8* Compatibility

#### 18-87 Inv. Max. Current

|**Valeur par défaut :**|0.00 A|**Type de paramètre :**|Plage (0.00–9999.99 A)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher courant max. de l’onduleur. Les données sont utilisées pour calculer la protection du variateur, etc.

#### 18-88 Motor Current

|**Valeur par défaut :**|0.00 A|**Type de paramètre :**|Plage (0.00–9999.99 A)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le courant moteur mesuré comme valeur moyenne Irms.

<span id="page-172"></span>

## 4.14.4 18-9* PID Readouts

#### 18-90 Process PID Error

|**Valeur par défaut :**|0.0%|**Type de paramètre :**|Plage (-200.0–200.0%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Int16|**Changement pendant**|Faux|
|||**l’exploitation :**||

Afficher la valeur d’erreur dans le régulateur PID Process.

#### 18-91 Process PID Output

|**Valeur par défaut :**|0.0%|**Type de paramètre :**|Plage (-200.0–200.0%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Int16|**Changement pendant**|Faux|
|||**l’exploitation :**||

Afficher la valeur de sortie brute du régulateur PID Process.

#### 18-92 Process PID Clamped Output

|**Valeur par défaut :**|0.0%|**Type de paramètre :**|Plage (-200.0–200.0%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Int16|**Changement pendant**|Faux|
|||**l’exploitation :**||

Afficher la valeur de sortie du régulateur PID Process après avoir atteint une limite de bride.

#### 18-93 Process PID Gain Scaled Output

|**Valeur par défaut :**|0.0%|**Type de paramètre :**|Plage (-200.0–200.0%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Int16|**Changement pendant**|Faux|
|||**l’exploitation :**||

Afficher la valeur de sortie du régulateur PID Process après avoir atteint une limite de bride et après avoir mis la valeur résultante à l’échelle en tenant compte du gain.
