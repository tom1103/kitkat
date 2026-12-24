# 4.9 Groupe de paramètres 8- Comm. and Options

## 4.9.1 8-0* General Settings

Réglages généraux des communications et des options.

#### 8-01 Control Site

|**Valeur par défaut :**|[0] Digital and ctrl. word|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre annule les réglages du paramètre 8-50 Coasting Select au paramètre 8-56 Preset Reference Select.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Digital and ctrl. word|Contrôle utilisant à la fois entrée digitale et mot de contrôle.|
|[1]|Digital only|Contrôle utilisant des entrées digitales uniquement.|
|[2]|Control word only|Contrôle utilisant uniquement le mot de contrôle.|

<span id="page-113"></span>

#### 8-02 Control Source

|**Valeur par défaut :**|[1] FC Port|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Sélectionner la source du mot de contrôle.

|**Option**|**Nom**|
|---|---|
|[0]|None|
|[1]*|FC Port|

#### 8-03 Control Timeout Time

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.1–6500.0 s)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-1|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir le temps maximal théorique séparant la réception de 2 télégrammes consécutifs. Si ce délai est dépassé, cela indique que la communication série s’est arrêtée. La fonction sélectionnée au paramètre 8-04 Control Timeout Function est exécutée.

#### 8-04 Control Timeout Function

|**Valeur par défaut :**|[0] Off|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la fonction de temporisation. La fonction de temporisation s’active lorsque le mot de contrôle n’est pas mis à jour dans le laps de temps spécifié au paramètre 8-03 Control Timeout Time.

|**Option**<br>**Nom**|
|---|
|[0]*<br>Off|
|[1]<br>Freeze output|
|[2]<br>Stop|
|[3]<br>Jogging|
|[4]<br>Max. speed|
|[5]<br>Stop and trip|
|[6]<br>Qstop and trip|
|[20]<br>N2 override release|
|[26]<br>Trip|

## 4.9.2 8-3* FC Port Settings

Paramètres de configuration du port FC.

<span id="page-114"></span>

#### 8-30 Protocol

|**Valeur par défaut :**|[0] FC|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner le protocole pour le port RS485 intégré.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|FC|Communication conforme au protocole FC.|
|[2]|Modbus RTU|Communication conforme au protocole Modbus RTU.|
|[3]|Metasys N2|Protocole de communication. Le protocole logiciel N2 est de<br>nature générale afin de s’adapter aux propriétés uniques de<br>chaque dispositif.|
|[4]|FLN|Communication conforme au protocole FLN.|
|[5]|BACnet|Communication conforme au protocole BACnet.|
|[20]|LEN|Communication conforme au protocole LEN.|
|[24]|Vertiv MB Converter|Communication conforme au protocole Vertiv MB Converter.|

#### 8-31 Address

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0–247)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir l’adresse du port RS485. Plage, valide : 1–126 pour bus FC ou 1–247 pour Modbus.

#### 8-32 Baud Rate

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Sélectionner la vitesse de transmission du port RS485. La valeur par défaut fait référence au protocole FC. La modification du protocole au paramètre 8-30 Protocol peut modifier la vitesse de transmission.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|2400 Baud|–|
|[1]|4800 Baud|Valeur par défaut pour FLN.|
|[2]|9600 Baud|Réglage par défaut pour :|
|||l<br>BACnet.|
|||l<br>Metasys N2.|
|[3]|19200 Baud|Réglage par défaut pour Modbus RTU.|
|[4]|38400 Baud|–|

![](../_img/p0114-12.png){width=703px}

<span id="page-115"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[5]|57600 Baud|–||
|[6]|76800 Baud|–||
|[7]|115200 Baud|–||

#### 8-33 Parity/Stop Bits

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Définit la parité et les bits d’arrêt du protocole à l’aide du port FC. Pour certains protocoles, les options ne sont pas toutes disponibles. La valeur par défaut fait référence au protocole FC. La modification du protocole au paramètre 8-30 Protocol peut modifier la vitesse de transmission.

|**Option**|**Nom**|
|---|---|
|[0]|Even parity, 1 stop bit|
|[1]|Odd parity, 1 stop bit|
|[2]|No parity, 1 stop bit|
|[3]|No parity, 2 stop bits|

#### 8-35 Minimum Response Delay

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.001–0.500)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Spécifier la temporisation minimum entre la réception d’une demande et l’envoi d’une réponse. Cela permet de surmonter les délais d’exécution du modem.

#### 8-36 Maximum Response Delay

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.100–10.000 s)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

Spécifier la temporisation maximum autorisée entre la réception d’une demande et l’envoi d’une réponse. Si ce temps est dépassé, aucune réponse n’est envoyée.

#### 8-37 Maximum Inter-char Delay

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.005–0.025 s)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-3|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|Vrai|

<span id="page-116"></span>

Spécifier le retard maximum entre deux caractères dans un message. Le dépassement de ce retard entraîne le rejet du message.

## 4.9.3 8-4* FC MC protocol set

Ce groupe de paramètres sert pour la configuration de la lecture et de l’écriture des PCD.

#### 8-42 PCD Write Configuration

|**Valeur par défaut :**|[0] None|**Type de paramètre :**|Option, tableau [26]|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Différents paramètres peuvent être attribués aux PCD 3–10 des PPO (le nombre de PCD dépend du type de PPO). Les valeurs contenues dans les PCD 3–10 sont écrites dans les paramètres sélectionnés sous forme de valeurs de données.

|**Option**|**Nom**|
|---|---|
|[0]*|None|
|[1]|[302] Minimum reference|
|[2]|[303] Maximum reference|
|[3]|[341] Ramp 1 ramp-up time|
|[4]|[342] Ramp 1 ramp-down time|
|[5]|[351] Ramp 2 ramp-up time|
|[6]|[352] Ramp 2 ramp-down time|
|[7]|[380] Jog ramp time|
|[8]|[381] Quick stop time|
|[9]|[412] Motor speed low limit [Hz]|
|[10]|[414] Motor speed high limit [Hz]|
|[11]|[590] Digital & relay bus control|
|[12]|[676] Terminal 45 Output Bus Control|
|[13]|[696] Terminal 42 Output Bus Control|
|[14]|[894] Bus feedback 1|
|[15]|FC port CTW|
|[16]|FC port REF|
|[17]|[2021] Setpoint1|
|[18]|[311] Jog speed [Hz]|
|[21]|[553] Term. 29 high ref./feedb. value|
|[22]|[615] Terminal 53 high ref./feedb. value|
|[23]|[625] Terminal 54 high ref./feedb. value|
|[24]|[895] Bus feedback 2|
|[81]|User define 0|
|[82]|User define 1|
|[83]|User define 2|

![](../_img/p0116-08.png){width=703px}

<span id="page-117"></span>

|**Option**|**Nom**||
|---|---|---|
|[84]|User define 3||
|[85]|User define 4||
|[86]|User define 5||
|[87]|User define 6||
|[88]|User define 7||
|**8-43 PCD Read Configuration**|||
|**Valeur par défaut :**<br>[0] None|**Type de paramètre :**|Option, tableau [26]|
|**Process :**<br>1 process|**Indice de conversion :**|–|
|**Type de données :**<br>Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

Différents paramètres peuvent être attribués aux PCD 3–10 des PPO (le nombre de PCD dépend du type de PPO). Les PCD 3–10 détiennent les valeurs de données réelles des paramètres sélectionnés.

|**Option**|**Nom**|
|---|---|
|[0]*|None|
|[1]|[1500] Operation hours|
|[2]|[1501] Running hours|
|[3]|[1502] kWh counter|
|[4]|[1600] Control word|
|[5]|[1601] Reference [Unit]|
|[6]|[1602] Reference %|
|[7]|[1603] Status word|
|[8]|[1605] Main actual value [%]|
|[9]|[1609] Custom readout|
|[10]|[1610] Power [kW]|
|[11]|[1611] Power [hp]|
|[12]|[1612] Motor voltage|
|[13]|[1613] Frequency|
|[14]|[1614] Motor Current|
|[15]|[1615] Frequency [%]|
|[16]|[1618] Motor thermal|
|[17]|[1630] DC-link voltage|
|[18]|[1634] Heat sink temp.|
|[19]|[1635] Inverter thermal|
|[20]|[1638] SL Controller state|
|[21]|[1650] External reference|
|[22]|[1652] Feedback [Unit]|

![](../_img/p0117-05.png){width=703px}

<span id="page-118"></span>

|**Option**|**Nom**|
|---|---|
|[23]|[1660] Digital input 18, 19, 27, 33|
|[24]|[1661] Terminal 53 switch setting|
|[25]|[1662] Analog input 53|
|[26]|[1663] Terminal 54 switch setting|
|[27]|[1664] Analog input 54|
|[28]|[1665] Analog output 42 [mA]|
|[29]|[1671] Relay output|
|[30]|[1672] Counter A|
|[31]|[1673] Counter B|
|[32]|[1690] Alarm word|
|[33]|[1692] Warning word|
|[34]|[1694] Ext. status word|
|[36]|[1850] Sensorless readout [unit]|
|[38]|[1622] Torque [%]|
|[39]|[1691] Alarm word 2|
|[40]|[1693] Warning word 2|
|[42]|[1679] Analog output 45 [mA]|
|[43]|[1617] Speed [RPM]|
|[44]|[1666] Digital output|
|[45]|[894] Bus feedback 1|
|[46]|[1616] Torque [Nm]|
|[47]|[1626] Power filtered [kW]|
|[48]|[1627] Power filtered [hp]|
|[49]|[1652] Feedback [Unit]|
|[50]|[1654] Feedback 1 [Unit]|
|[51]|[1655] Feedback 2 [Unit]|
|[52]|[1667] Pulse input 29 [Hz]|
|[54]|[1695] Ext. status word 2|
|[55]|[1888] Motor Current|
|[81]|User define 8|
|[82]|User define 9|
|[83]|User define 10|
|[84]|User define 11|
|[85]|User define 12|
|[86]|User define 13|
|[87]|User define 14|

![](../_img/p0118-02.png){width=703px}

<span id="page-119"></span>

|**Option**|**Nom**|
|---|---|
|[88]|User define 15|
|[100]|[1605] Main actual value [N2]|

#### 8-44 PCD User Define

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–65535), tableau [16]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Personnaliser l’option User define X du paramètre 8-42 PCD Write Configuration ou du paramètre 8-43 PCD Read Configuration, [0-7] pour PCD Write, [8-15] pour PCD Read.

## 4.9.4 8-5* Digital/Bus

Paramètres de configuration de la fusion digitale/bus du mot de contrôle.

#### 8-50 Coasting Select

|**Valeur par défaut :**|[3] Logic OR|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

![](../_img/p0119-09.png){width=193px}

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de la fonction roue libre via les bornes (entrées digitales) et/ou le bus.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Digital input|Activer la mise en roue libre via une entrée digitale.|
|[1]|Bus|Activer la mise en roue libre via le port de communication série.|
|[2]|Logic AND|Activer la mise en roue libre via le bus de terrain/port de<br>communication série et via l’une des entrées digitales.|
|[3]*|Logic OR|Activer la mise en roue libre via le port de communication série ou<br>via l’une des entrées digitales.|

#### 8-51 Quick Stop Select

|**Valeur par défaut :**|[3] Logic OR|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**|Vrai|

![](../_img/p0119-16.png){width=193px}

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

<span id="page-120"></span>

Sélectionner la commande de la fonction d’arrêt rapide via les bornes (entrées digitales) et/ou le bus.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Digital input|Activer l’arrêt rapide via une entrée digitale.|
|[1]|Bus|Activer l’arrêt rapide via le port de communication série.|
|[2]|Logic AND|Activer l’arrêt rapide via le bus de terrain/port de communication<br>série et via l’une des entrées digitales.|
|[3]*|Logic OR|Activer l’arrêt rapide via le port de communication série ou via<br>l’une des entrées digitales.|

#### 8-52 DC Brake Select

|**Valeur par défaut :**|[3] Logic OR|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

![](../_img/p0120-05.png){width=193px}

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de la fonction de freinage CC via les bornes (entrées digitales) et/ou le bus.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Digital input|Activer le freinage CC via une entrée digitale.|
|[1]|Bus|Activer le freinage CC via le port de communication série.|
|[2]|Logic AND|Activer le freinage CC via le bus de terrain/port de communication<br>série ou via l’une des entrées digitales.|
|[3]*|Logic OR|Activer le freinage CC via le port de communication série ou via<br>l’une des entrées digitales.|

#### 8-53 Start Select

|**Valeur par défaut :**|[3] Logic OR|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de la fonction au démarrage du variateur via les bornes (entrées digitales) et/ou le bus.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Digital input|Activer une commande de démarrage via une entrée digitale.|
|[1]|Bus|Activer une commande de démarrage via le port de|
|||communication série.|

![](../_img/p0120-16.png){width=705px}

<span id="page-121"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[2]|Logic AND|Activer une commande de démarrage via le bus de terrain/port de<br>communication série et via l’une des entrées digitales.|
|[3]*|Logic OR|Activer une commande de démarrage via le port de<br>communication série ou via l’une des entrées digitales.|
|**8-54 Reversing Select**|||
|**Valeur par défaut :**|[0] Digital input|**Type de paramètre :**<br>Option|
|**Process :**|Tous les process|**Indice de conversion :**<br>–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**<br>Vrai|

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de la fonction d’inversion du variateur via les bornes (entrées digitales) et/ou le bus.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Digital input|Activer une commande d’inversion via une entrée digitale.|
|[1]|Bus|Activer une commande d’inversion via le port de communication<br>série.|
|[2]|Logic AND|Activer une commande d’inversion via le bus de terrain/port de<br>communication série et via l’une des entrées digitales.|
|[3]|Logic OR|Activer une commande d’inversion via le port de communication<br>série ou via l’une des entrées digitales.|
|**8-55 Set-up Select**|||
|**Valeur par défaut :**|[3] Logic OR|**Type de paramètre :**<br>Option|
|**Process :**|Tous les process|**Indice de conversion :**<br>–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**<br>Vrai|

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de sélection de process du variateur via les bornes (entrées digitales) et/ou le bus.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Digital input|Activer la sélection de process via une entrée digitale.|
|[1]|Bus|Activer la sélection de process via le port de communication série.|
|[2]|Logic AND|Activer la sélection de process via le bus de terrain/port de<br>communication série et via l’une des entrées digitales.|
|[3]*|Logic OR|Activer la sélection de process via le port de communication série|
|||ou via l’une des entrées digitales.|

<span id="page-122"></span>

#### 8-56 Preset Reference Select

|**Valeur par défaut :**|[3] Logic OR|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

![](../_img/p0122-03.png){width=193px}

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de sélection de la référence prédéfinie du variateur via les bornes (entrées digitales) et/ou le bus.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Digital input|Activer la sélection de la référence prédéfinie via une entrée<br>digitale.|
|[1]|Bus|Activer la sélection de référence prédéfinie via le port de<br>communication série.|
|[2]|Logic AND|Activer la sélection de la référence prédéfinie via le bus de terrain/<br>port de communication série et via l’une des entrées digitales.|
|[3]*|Logic OR|Activer la sélection de la référence prédéfinie via le port de<br>communication série ou via l’une des entrées digitales.|

## 4.9.5 8-7* BACnet

#### 8-70 Instance dispositif BACnet

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (0–4194303)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Saisir un numéro d’ID unique pour le dispositif BACnet.

#### 8-72 Maîtres max MS/TP

|**Valeur par défaut :**|127|**Type de paramètre :**|Plage (0–127)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Définir l’adresse du maître qui détient l’adresse la plus haute sur ce réseau. Faire baisser cette valeur pour optimiser l’invitation à émettre pour le jeton.

#### 8-73 Cadres info max MS/TP

|**Valeur par défaut :**|1|**Type de paramètre :**|Plage (1–65534)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

<span id="page-123"></span>

Définir le nombre de trames d’info./de données que le dispositif est autorisé à envoyer lorsqu’il détient le jeton.

#### 8-74 "Startup I am"

|**Valeur par défaut :**|[0] Vers mise ss tens°|**Type de paramètre :**<br>Option|
|---|---|---|
|**Process :**|1 process|**Indice de conversion :**<br>–|
|**Type de données :**|Uint8|**Changement pendant**<br>**l’exploitation :**<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]*|Vers mise ss tens°|Sélectionner si le dispositif doit envoyer le message_I am service_<br>uniquement à la mise sous tension.|
|[1]|En continu|Sélectionner si le dispositif doit envoyer le message_I am service_en<br>continu avec un intervalle d’environ 1 minute.|

#### 8-75 Initialization Password

|**Valeur par défaut :**|admin|**Type de paramètre :**|Plage (1–1)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|VisStr|**Changement pendant**<br>**l’exploitation :**|Vrai|

Saisir mot de passe requis pour l’exécution de la réinitialisation du variateur depuis BACnet.

#### 8-79 Protocol Firmware version

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0.00–655.00), tableau [5]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|-2|
|**Type de données :**|Uint16|**Changement pendant**<br>**l’exploitation :**|False|

Version du micrologiciel des protocoles bus locaux.

- Le bus FC est à l’indice 0.

- Modbus est à l’indice 1.

- Metasys N2 est à l’indice 2.

- FLN est à l’indice 3.

- BACnet est à l’indice 4.

## 4.9.6 8-8* FC Port Diagnostics

Ces paramètres permettent de surveiller la communication par bus via le port FC.

#### 8-80 Bus Message Count

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Ce paramètre indique le nombre de télégrammes valides détectés sur le bus.

<span id="page-124"></span>

#### 8-81 Bus Error Count

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295), tableau<br>[6]|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**<br>**l’exploitation :**|Vrai|

Ce paramètre indique le nombre de télégrammes avec erreurs (p. ex. erreur CRC) détectés sur le bus.

#### 8-82 Slave Messages Rcvd

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre indique le nombre de télégrammes valides envoyés à l’esclave par le variateur.

#### 8-83 Slave Error Count

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre indique le nombre de télégrammes d’erreur que le variateur n’a pas pu exécuter.

#### 8-84 Slave Messages Sent

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre indique le nombre de messages envoyés par le suiveur.

#### 8-85 Slave Timeout Errors

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0–4294967295)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Uint32|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre indique le nombre d’erreurs de temporisation du suiveur.

#### 8-88 Reset FC port Diagnostics

|**Valeur par défaut :**|[0] Do not reset|**Type de paramètre :**|Option|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|–|
|**Type de données :**|Uint8|**Changement pendant**|Vrai|
|||**l’exploitation :**||

![](../_img/p0124-18.png){width=703px}

<span id="page-125"></span>

|**Option**<br>**Nom**|
|---|
|[0]*<br>Do not reset|
|[1]<br>Reset counter|

## 4.9.7 8-9* Bus Feedback

#### 8-94 Bus Feedback 1

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-32768–32767)|
|---|---|---|---|
|**Process :**|Tous les process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Écrire un signal de retour dans ce paramètre via le port de communication série. Sélectionner ce paramètre au paramètre 20-00 Feedback 1 Source comme source du retour. La valeur hexadécimale 4000 h correspond à 100 % du signal de retour ; la plage est ±200 %.

#### 8-95 Bus Feedback 2

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-32768–32767)|
|---|---|---|---|
|**Process :**|1 process|**Indice de conversion :**|0|
|**Type de données :**|Int16|**Changement pendant**|Vrai|
|||**l’exploitation :**||

Ce paramètre permet de régler une valeur de retour du bus via le port de communication série ou d’options qui font partie du traitement du retour. Le retour du bus peut être sélectionné comme source du retour.
