# 4.13 Groupe de paramètres 16- Data Readouts

## 4.13.1 16-0* General Status

Paramètres de lecture de l’état général, p. ex. référence calculée, mot de contrôle actif et états.

#### 16-00 Control Word

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–65535)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le mot de contrôle transmis par le variateur via le port de communication série en code hexadécimal. **Tableau 14: Mot de contrôle**

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|00|Option de référence prédéfinie LSB|–|
|01|Option de référence prédéfinie, 2e bit des références<br>prédéfinies|–|
|02|DC brake|Ramp|
|03|Coasting|Enable|
|04|Quick stop|Ramp|
|05|Freeze output|Ramp|
|06|Ramp stop|Start|
|07|No function|Reset|
|08|No function|Jog|
|09|Ramp 1|Ramp 2|
|10|Data not valid|Valid|
|11|Relay_A not active|Relay_A active|
|12|Relay_B not active|Relay_B active|
|13|Sélection du process lsb|–|

<span id="page-160"></span>

**Tableau 14: Mot de contrôle - (suite)**

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|14|No function|No function|
|15|No function|Reversing|

#### 16-01 Reference [Unit]

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (-4999.000–4999.000<br>ReferenceFeedbackUnit)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Afficher la valeur de référence actuelle appliquée sur une base impulsionnelle ou analogique dans l’unité résultant du choix de configuration au paramètre 1-00 Configuration Mode (Hz).

#### 16-02 Reference [%]

|**Valeur par défaut :**|0.0%|**Type de paramètre :**|Plage (-200.0–200.0%)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-1|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la référence totale. La référence totale est la somme des références digitales, analogiques, prédéfinies, bus et gel.

#### 16-03 Status Word

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–65535)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le mot d’état envoyé par le variateur via la communication série en code hexadécimal.

**Tableau 15: Mot de contrôle**

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|00|Control not ready|Ready|
|01|VLT not ready|Ready|
|02|Coasting|Enable|
|03|No fault|Trip|
|04|No warning|Warning|
|05|Reserved|–|
|06|No trip lock|Trip lock|
|07|No warning|Warning|
|08|Speed ≠ ref.|Speed = ref.|
|09|Local control|Bus control|
|10|Out of range|Frequency OK|

<span id="page-161"></span>

**Tableau 15: Mot de contrôle - (suite)**

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|11|Not running|Running|
|12|No function|No function|
|13|Voltage OK|Above limit|
|14|Current OK|Above limit|
|15|Thermal-level OK|Above limit|

#### 16-05 Main Actual Value [%]

|**Valeur par défaut :**|0.00%|**Type de paramètre :**|Plage (-200.00–200.00%)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la valeur réelle principale envoyée par le variateur via le bus.

#### 16-09 Custom Readout

|**Valeur par défaut :**|0.00 CustomReadoutUnit|**Type de paramètre :**|Plage (0.00–9999.00<br>CustomReadoutUnit)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Afficher lectures définies par l’utilis. au paramètre 0-30 Custom Readout Unit, au paramètre 0-31 Custom Readout Min Value, et au paramètre 0-32 Custom Readout Max Value.

## 4.13.2 16-1* Motor Status

Paramètres de lecture des valeurs de l’état du moteur.

#### 16-10 Power [kW]

|**Valeur par défaut :**|0.000 kW|**Type de paramètre :**|Plage (0.000–1000.000 kW)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la puissance réelle du moteur en kW. La valeur affichée est calculée d’après la tension et le courant réels du bus CC.

#### 16-11 Power [hp]

|**Valeur par défaut :**|0.000 hp|**Type de paramètre :**|Plage (0.000–1000.000 hp)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la puissance réelle du moteur en HP. La valeur affichée est calculée d’après la tension et le courant réels du bus CC.

<span id="page-162"></span>

#### 16-12 Motor Voltage

|**Valeur par défaut :**|0 V|**Type de paramètre :**|Plage (0–65535 V)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la tension du moteur, une valeur calculée utilisée pour contrôler le moteur.

#### 16-13 Frequency

|**Valeur par défaut :**|0.0 Hz|**Type de paramètre :**|Plage (0.0–6553.5 Hz)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-1|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la valeur de fréquence réelle du moteur.

#### 16-14 Motor Current

|**Valeur par défaut :**|0.00 A|**Type de paramètre :**|Plage (0.00–655.35 A)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le courant du moteur mesuré comme valeur moyenne IRMS.

**REMARQUE**

La valeur maximale affichée est de 655,35 A. Si le courant réel du moteur dépasse 655,35 A, les données peuvent être consultées au paramètre 18-88 Motor Current.

#### 16-15 Frequency [%]

|**Valeur par défaut :**|0.0%|**Type de paramètre :**|Plage (0–6553.5%)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-1|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la fréquence réelle du moteur en % du paramètre 4-14 Motor Speed High Limit.

#### 16-16 Torque [Nm]

|**Valeur par défaut :**|0.0 Nm|**Type de paramètre :**|Plage (-30000.0–30000.0 Nm)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-1|
|**Type de données :**|Int32|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher la valeur du couple appliqué à l’arbre moteur. Certains moteurs fournissent un couple supérieur à 160 %. Par conséquent, les valeurs min. et max. dépendent du courant minimal/maximal du moteur ainsi que du moteur utilisé.

<span id="page-163"></span>

#### 16-17 Speed [RPM]

|**Valeur par défaut :**|0 tr/min|**Type de paramètre :**|Plage (-30000–30000 RPM)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Int32|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher la vitesse réelle du moteur en tr/min. La vitesse de l’arbre moteur en tr/min est estimée dans les modes de contrôle de process en boucle ouverte ou boucle fermée, et est mesurée dans les modes de vitesse en boucle fermée.

#### 16-18 Motor Thermal

|**Valeur par défaut :**|0%|**Type de paramètre :**|Plage (0–100%)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Afficher la température du moteur calculée sous forme de pourcentage de la valeur maximale autorisée. À 100 %, un arrêt se produit si l’option est sélectionnée au paramètre 1-90 Motor Thermal Protection. Le calcul s’appuie sur la fonction ETR définie au paramètre 1-90 Motor Thermal Protection.

#### 16-22 Torque [%]

|**Valeur par défaut :**|0%|**Type de paramètre :**|Plage (-200–200%)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher le couple en % du couple nominal, appliqué à l’arbre moteur.

#### 16-26 Power Filtered [kW]

|**Valeur par défaut :**|0.000 kW|**Type de paramètre :**|Plage (0.000–1000.000 kW)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**|False|
|||**l’exploitation :**||

Puissance consommée du moteur. Valeur affichée calculée sur la base de la tens° et du courant moteur réels. La valeur est filtrée. Quelques secondes peuvent donc s’écouler entre une modification de valeur d’entrée et la modification de la valeur de lecture de données.

#### 16-27 Power Filtered [hp]

|**Valeur par défaut :**|0.000 hp|**Type de paramètre :**|Plage (0.000–1000.000 hp)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**|False|
|||**l’exploitation :**||

Puissance moteur en HP. La valeur affichée est calculée sur la base de la tension et du courant moteur réels. La valeur est filtrée. Quelques secondes peuvent donc s’écouler entre une modification de valeur d’entrée et la modification de la valeur de lecture de données.

<span id="page-164"></span>

## 4.13.3 16-3* Drive Status

Paramètres de rapport de l’état du variateur.

#### 16-30 DC Link Voltage

|**Valeur par défaut :**|0 V|**Type de paramètre :**|Plage (0–65535 V)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la tension du bus CC dans le variateur.

#### 16-34 Heat Sink Temp.

|**Valeur par défaut :**|0 °C|**Type de paramètre :**|Plage (-128–127 °C)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Int8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la température du radiateur du variateur.

#### 16-35 Inverter Thermal

|**Valeur par défaut :**|0%|**Type de paramètre :**|Plage (0–255%)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le pourcentage de charge thermique du variateur.

#### 16-36 Inv. Nom. Current

|**Valeur par défaut :**|0.00 A|**Type de paramètre :**|Plage (0.00–655.35 A)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher courant nominal onduleur. Les données sont utilisées pour la protection du moteur contre la surcharge, etc.

#### 16-37 Inv. Max. Current

|**Valeur par défaut :**|0.00 A|**Type de paramètre :**|Plage (0.00–655.35 A)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher courant max. de l’onduleur. Les données sont utilisées pour calculer la protection du variateur, etc.

**REMARQUE**

La valeur maximale affichée est 655,35 A. Si le courant maximal réel de l’onduleur du variateur dépasse 655,35 A, les données peuvent être consultées au paramètre 18-87 Inv. Max. Current.

<span id="page-165"></span>

#### 16-38 SL Controller State

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–20)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher l’état réel du contrôleur logique avancé (SLC).

## 4.13.4 16-5* Ref. & Feedb.

Par. de rapport de l’entrée de réf. et de signal de retour.

#### 16-50 External Reference

|**Valeur par défaut :**|0.0%|**Type de paramètre :**|Plage (-200.0–200.0%)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-1|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la référence totale, c.-à-d. la somme des références digitales, analogiques, prédéfinies, bus et gel.

#### 16-52 Feedback [Unit]

|**Valeur par défaut :**|0.000 ProcessCtrlUnit|**Type de paramètre :**|Plage (-4999.000–4999.000<br>ProcessCtrlUnit)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Afficher le retour résultant de la sélection de la mise à l’échelle au paramètre 3-02 Minimum Reference et au paramètre 3-03 Maximum Reference.

#### 16-54 Feedback 1 [Unit]

|**Valeur par défaut :**|0.000 ProcessCtrlUnit|**Type de paramètre :**|Plage (-999999.999–999999.999<br>ProcessCtrlUnit)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Afficher la valeur de retour 1 résultant de la sélection de la mise à l’échelle au paramètre 3-02 Minimum Reference et au paramètre 3-03 Maximum Reference, et de la sélection de l’unité au paramètre 20-12 Reference/Feedback Unit.

#### 16-55 Feedback 2 [Unit]

|**Valeur par défaut :**|0.000 ProcessCtrlUnit|**Type de paramètre :**|Plage (-999999.999–999999.999<br>ProcessCtrlUnit)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|False|

<span id="page-166"></span>

Afficher la valeur de retour 2 résultant de la sélection de la mise à l’échelle au paramètre 3-02 Minimum Reference et au paramètre 3-03 Maximum Reference, et de la sélection de l’unité au paramètre 20-12 Reference/Feedback Unit.

#### 16-56 Feedback 3 [Unit]

|**Valeur par défaut :**|0.000 ProcessCtrlUnit|**Type de paramètre :**|Plage (-999999.999–999999.999<br>ProcessCtrlUnit)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|-3|
|**Type de données :**|Int32|**Changement pendant**<br>**l’exploitation :**|False|

Afficher la valeur de retour 3 résultant de la sélection de la mise à l’échelle au paramètre 3-02 Minimum Reference et au paramètre 3-03 Maximum Reference, et de la sélection de l’unité au paramètre 20-12 Reference/Feedback Unit.

## 4.13.5 16-6* Inputs & Outputs

Paramètres de rapport des ports d’E/S digitales et analogiques.

#### 16-60 Digital Input

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4095)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher l’état réel des entrées digitales.

**Tableau 16: Définitions des bits**

|**Bit**|**Définition**|
|---|---|
|Bit 0|Inutilisé|
|Bit 1|Inutilisé|
|Bit 2|Borne d’entrée digitale 29|
|Bit 3|Borne d’entrée digitale 27|
|Bit 4|Borne d’entrée digitale 19|
|Bit 5|Borne d’entrée digitale 18|
|Bit 6–15|Inutilisé|

#### 16-61 Terminal 53 Setting

|**Valeur par défaut :**|[0] Current mode|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le réglage de la borne d’entrée 53.

|**Option**<br>**Nom**|
|---|
|[0]*<br>Current mode|
|[1]<br>Voltage mode|

<span id="page-167"></span>

#### 16-62 Analog Input 53

|**Valeur par défaut :**|1,00|**Type de paramètre :**|Plage (0.00–20.00)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Afficher la valeur réelle sur l’entrée 53.

#### 16-63 Terminal 54 Setting

|**Valeur par défaut :**|[0] Current mode|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Afficher le réglage de la borne d’entrée 54.

|**Option**<br>**Nom**|
|---|
|[0]*<br>Current mode|
|[1]<br>Voltage mode|

#### 16-64 Analog Input 54

|**Valeur par défaut :**|1,00|**Type de paramètre :**|Plage (0.00–20.00)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Afficher la valeur réelle sur l’entrée 54.

#### 16-65 Analog Output 42 [mA]

|**Valeur par défaut :**|0.00 mA|**Type de paramètre :**|Plage (0.00–20.00 mA)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la valeur réelle en mA sur la sortie 42. La valeur affichée reflète la sélection du paramètre 6-90 Terminal 42 Mode et du paramètre 6-91 Terminal 42 Analog Output.

#### 16-66 Digital Output

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–15)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la valeur binaire de toutes les sorties digitales.

<span id="page-168"></span>

**Tableau 17: Définitions des bits**

|**Bit**|**Définition**|
|---|---|
|Bit 0|Sortie digitale borne 27|
|Bit 1|Sortie digitale borne 29|
|Bit 2|Sortie digitale borne 42|
|Bit 3|Sortie digitale borne 45|
|Bit 4–15|Inutilisé|

#### 16-67 Pulse Input 29 [Hz]

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–130000)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Int32|**Changement pendant**|False|
|||**l’exploitation :**||

Afficher la val. réelle de fréq. appliquée à borne 29 comme entrée impulsions.

#### 16-71 Relay Output

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-31)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher l’état des sorties relais.

**Tableau 18: Définitions des bits**

|**Bit**|**Définition**|
|---|---|
|Bit 0–2|Inutilisé|
|Bit 3|Relais 02|
|Bit 4|Relais 01|
|Bit 5–15|Inutilisé|

#### 16-72 Counter A

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-32768–32767)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la valeur actuelle du compteur A. Les compteurs sont utiles en tant qu’opérandes comparateurs, voir le paramètre 13-10 Comparator Operand. La valeur peut être réinitialisée ou modifiée via les entrées digitales (groupe de paramètres 5-1* Digital Inputs) ou via une action SLC (paramètre 13-52 SL Controller Action).

#### 16-73 Counter B

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-32768–32767)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|

<span id="page-169"></span>

|**Type de données :**<br>Int16|**Changement pendant**<br>**l’exploitation :**|Vrai|
|---|---|---|

Afficher la valeur actuelle du compteur B. Les compteurs sont utiles en tant qu’opérandes comparateurs, voir le paramètre 13-10 Comparator Operand. La valeur peut être réinitialisée ou modifiée via les entrées digitales (groupe de paramètres 5-1* Digital Inputs) ou via une action SLC (paramètre 13-52 SL Controller Action).

#### 16-79 Analog Output 45 [mA]

|**Valeur par défaut :**|0.00 mA|**Type de paramètre :**|Plage (0.00–20.00 mA)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Afficher la valeur réelle en mA sur la sortie 45. La valeur affichée reflète la sélection du paramètre 6-70 Terminal 45 Mode et du paramètre 6-71 Terminal 45 Analog Output.

## 4.13.6 16-8* Fieldbus & FC Port

Paramètres de rapport des références bus et des mots de contrôle.

#### 16-86 FC Port REF 1

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-32768–32767)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher la dernière référence reçue du port FC.

## 4.13.7 16-9* Diagnosis Readouts

#### 16-90 Alarm Word

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le mot d’alarme transmis via le port de communication série en code hexadécimal.

#### 16-91 Alarm Word 2

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le mot d’alarme 2 transmis via le port de communication série en code hexadécimal.

#### 16-92 Warning Word

|**Valeur par défaut :**<br>0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|

<span id="page-170"></span>

|**Process :**|1 process|**Indice de conversion :**|0|
|---|---|---|---|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le mot d’avertissement transmis via le port de communication série en code hexadécimal.

#### 16-93 Warning Word 2

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le mot d’avertissement 2 transmis via le port de communication série en code hexadécimal.

#### 16-94 Ext. Status Word

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le mot d’état élargi transmis via le port de communication série en code hexadécimal.

#### 16-95 Ext. Status Word 2

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le mot d’état élargi 2 transmis via le port de communication série en code hexadécimal.

#### 16-97 Alarm Word 3

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le mot d’alarme 3 transmis via le port de communication série en code hexadécimal.

#### 16-98 Warning Word 3

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Afficher le mot d’avertissement 3 transmis via le port de communication série en code hexadécimal.

<span id="page-171"></span>
