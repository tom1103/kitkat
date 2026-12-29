# 4.9 Groupe de paramètres 8- Comm. and Options

## 4.9.1 8-0* General Settings

Réglages généraux des communications et des options.

#### 8-01 Control Site

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Digital and ctrl. word</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre annule les réglages du paramètre 8-50 Coasting Select au paramètre 8-56 Preset Reference Select.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Digital and ctrl. word</td><td>Contrôle utilisant à la fois entrée digitale et mot de contrôle.</td></tr>
<tr><td>[1]</td><td>Digital only</td><td>Contrôle utilisant des entrées digitales uniquement.</td></tr>
<tr><td>[2]</td><td>Control word only</td><td>Contrôle utilisant uniquement le mot de contrôle.</td></tr>
</table>
</div>

<span id="page-113"></span>

#### 8-02 Control Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] FC Port</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la source du mot de contrôle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>None</td></tr>
<tr><td>[1]*</td><td>FC Port</td></tr>
</table>
</div>

#### 8-03 Control Timeout Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.1–6500.0 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le temps maximal théorique séparant la réception de 2 télégrammes consécutifs. Si ce délai est dépassé, cela indique que la communication série s’est arrêtée. La fonction sélectionnée au paramètre 8-04 Control Timeout Function est exécutée.

#### 8-04 Control Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de temporisation. La fonction de temporisation s’active lorsque le mot de contrôle n’est pas mis à jour dans le laps de temps spécifié au paramètre 8-03 Control Timeout Time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Off</td></tr>
<tr><td>[1]</td><td>Freeze output</td></tr>
<tr><td>[2]</td><td>Stop</td></tr>
<tr><td>[3]</td><td>Jogging</td></tr>
<tr><td>[4]</td><td>Max. speed</td></tr>
<tr><td>[5]</td><td>Stop and trip</td></tr>
<tr><td>[6]</td><td>Qstop and trip</td></tr>
<tr><td>[20]</td><td>N2 override release</td></tr>
<tr><td>[26]</td><td>Trip</td></tr>
</table>
</div>

## 4.9.2 8-3* FC Port Settings

Paramètres de configuration du port FC.

<span id="page-114"></span>

#### 8-30 Protocol

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] FC</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le protocole pour le port RS485 intégré.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>FC</td><td>Communication conforme au protocole FC.</td></tr>
<tr><td>[2]</td><td>Modbus RTU</td><td>Communication conforme au protocole Modbus RTU.</td></tr>
<tr><td>[3]</td><td>Metasys N2</td><td>Protocole de communication. Le protocole logiciel N2 est de nature générale afin de s’adapter aux propriétés uniques de chaque dispositif.</td></tr>
<tr><td>[4]</td><td>FLN</td><td>Communication conforme au protocole FLN.</td></tr>
<tr><td>[5]</td><td>BACnet</td><td>Communication conforme au protocole BACnet.</td></tr>
<tr><td>[20]</td><td>LEN</td><td>Communication conforme au protocole LEN.</td></tr>
<tr><td>[24]</td><td>Vertiv MB Converter</td><td>Communication conforme au protocole Vertiv MB Converter.</td></tr>
</table>
</div>

#### 8-31 Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–247)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir l’adresse du port RS485. Plage, valide : 1–126 pour bus FC ou 1–247 pour Modbus.

#### 8-32 Baud Rate

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la vitesse de transmission du port RS485. La valeur par défaut fait référence au protocole FC. La modification du protocole au paramètre 8-30 Protocol peut modifier la vitesse de transmission.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>2400 Baud</td><td>–</td></tr>
<tr><td>[1]</td><td>4800 Baud</td><td>Valeur par défaut pour FLN.</td></tr>
<tr><td>[2]</td><td>9600 Baud</td><td>Réglage par défaut pour :<br>• BACnet.<br>• Metasys N2.</td></tr>
<tr><td>[3]</td><td>19200 Baud</td><td>Réglage par défaut pour Modbus RTU.</td></tr>
<tr><td>[4]</td><td>38400 Baud</td><td>–</td></tr>
</table>
</div>

![](../_img/p0114-12.png){width=703px}

<span id="page-115"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[5]</td><td>57600 Baud</td><td>–</td></tr>
<tr><td>[6]</td><td>76800 Baud</td><td>–</td></tr>
<tr><td>[7]</td><td>115200 Baud</td><td>–</td></tr>
</table>
</div>

#### 8-33 Parity/Stop Bits

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Définit la parité et les bits d’arrêt du protocole à l’aide du port FC. Pour certains protocoles, les options ne sont pas toutes disponibles. La valeur par défaut fait référence au protocole FC. La modification du protocole au paramètre 8-30 Protocol peut modifier la vitesse de transmission.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>Even parity, 1 stop bit</td></tr>
<tr><td>[1]</td><td>Odd parity, 1 stop bit</td></tr>
<tr><td>[2]</td><td>No parity, 1 stop bit</td></tr>
<tr><td>[3]</td><td>No parity, 2 stop bits</td></tr>
</table>
</div>

#### 8-35 Minimum Response Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.001–0.500)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Spécifier la temporisation minimum entre la réception d’une demande et l’envoi d’une réponse. Cela permet de surmonter les délais d’exécution du modem.

#### 8-36 Maximum Response Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.100–10.000 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Spécifier la temporisation maximum autorisée entre la réception d’une demande et l’envoi d’une réponse. Si ce temps est dépassé, aucune réponse n’est envoyée.

#### 8-37 Maximum Inter-char Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.005–0.025 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<span id="page-116"></span>

Spécifier le retard maximum entre deux caractères dans un message. Le dépassement de ce retard entraîne le rejet du message.

## 4.9.3 8-4* FC MC protocol set

Ce groupe de paramètres sert pour la configuration de la lecture et de l’écriture des PCD.

#### 8-42 PCD Write Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] None</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [26]</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Différents paramètres peuvent être attribués aux PCD 3–10 des PPO (le nombre de PCD dépend du type de PPO). Les valeurs contenues dans les PCD 3–10 sont écrites dans les paramètres sélectionnés sous forme de valeurs de données.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>None</td></tr>
<tr><td>[1]</td><td>[302] Minimum reference</td></tr>
<tr><td>[2]</td><td>[303] Maximum reference</td></tr>
<tr><td>[3]</td><td>[341] Ramp 1 ramp-up time</td></tr>
<tr><td>[4]</td><td>[342] Ramp 1 ramp-down time</td></tr>
<tr><td>[5]</td><td>[351] Ramp 2 ramp-up time</td></tr>
<tr><td>[6]</td><td>[352] Ramp 2 ramp-down time</td></tr>
<tr><td>[7]</td><td>[380] Jog ramp time</td></tr>
<tr><td>[8]</td><td>[381] Quick stop time</td></tr>
<tr><td>[9]</td><td>[412] Motor speed low limit [Hz]</td></tr>
<tr><td>[10]</td><td>[414] Motor speed high limit [Hz]</td></tr>
<tr><td>[11]</td><td>[590] Digital &amp; relay bus control</td></tr>
<tr><td>[12]</td><td>[676] Terminal 45 Output Bus Control</td></tr>
<tr><td>[13]</td><td>[696] Terminal 42 Output Bus Control</td></tr>
<tr><td>[14]</td><td>[894] Bus feedback 1</td></tr>
<tr><td>[15]</td><td>FC port CTW</td></tr>
<tr><td>[16]</td><td>FC port REF</td></tr>
<tr><td>[17]</td><td>[2021] Setpoint1</td></tr>
<tr><td>[18]</td><td>[311] Jog speed [Hz]</td></tr>
<tr><td>[21]</td><td>[553] Term. 29 high ref./feedb. value</td></tr>
<tr><td>[22]</td><td>[615] Terminal 53 high ref./feedb. value</td></tr>
<tr><td>[23]</td><td>[625] Terminal 54 high ref./feedb. value</td></tr>
<tr><td>[24]</td><td>[895] Bus feedback 2</td></tr>
<tr><td>[81]</td><td>User define 0</td></tr>
<tr><td>[82]</td><td>User define 1</td></tr>
<tr><td>[83]</td><td>User define 2</td></tr>
</table>
</div>

![](../_img/p0116-08.png){width=703px}

<span id="page-117"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th></th></tr>
<tr><td>[84]</td><td>User define 3</td><td></td></tr>
<tr><td>[85]</td><td>User define 4</td><td></td></tr>
<tr><td>[86]</td><td>User define 5</td><td></td></tr>
<tr><td>[87]</td><td>User define 6</td><td></td></tr>
<tr><td>[88]</td><td>User define 7</td><td></td></tr>
<tr><td><strong>8-43 PCD Read Configuration</strong></td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong> [0] None</td><td><strong>Type de paramètre :</strong></td><td>Option, tableau [26]</td></tr>
<tr><td><strong>Process :</strong> 1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong> Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Différents paramètres peuvent être attribués aux PCD 3–10 des PPO (le nombre de PCD dépend du type de PPO). Les PCD 3–10 détiennent les valeurs de données réelles des paramètres sélectionnés.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>None</td></tr>
<tr><td>[1]</td><td>[1500] Operation hours</td></tr>
<tr><td>[2]</td><td>[1501] Running hours</td></tr>
<tr><td>[3]</td><td>[1502] kWh counter</td></tr>
<tr><td>[4]</td><td>[1600] Control word</td></tr>
<tr><td>[5]</td><td>[1601] Reference [Unit]</td></tr>
<tr><td>[6]</td><td>[1602] Reference %</td></tr>
<tr><td>[7]</td><td>[1603] Status word</td></tr>
<tr><td>[8]</td><td>[1605] Main actual value [%]</td></tr>
<tr><td>[9]</td><td>[1609] Custom readout</td></tr>
<tr><td>[10]</td><td>[1610] Power [kW]</td></tr>
<tr><td>[11]</td><td>[1611] Power [hp]</td></tr>
<tr><td>[12]</td><td>[1612] Motor voltage</td></tr>
<tr><td>[13]</td><td>[1613] Frequency</td></tr>
<tr><td>[14]</td><td>[1614] Motor Current</td></tr>
<tr><td>[15]</td><td>[1615] Frequency [%]</td></tr>
<tr><td>[16]</td><td>[1618] Motor thermal</td></tr>
<tr><td>[17]</td><td>[1630] DC-link voltage</td></tr>
<tr><td>[18]</td><td>[1634] Heat sink temp.</td></tr>
<tr><td>[19]</td><td>[1635] Inverter thermal</td></tr>
<tr><td>[20]</td><td>[1638] SL Controller state</td></tr>
<tr><td>[21]</td><td>[1650] External reference</td></tr>
<tr><td>[22]</td><td>[1652] Feedback [Unit]</td></tr>
</table>
</div>

![](../_img/p0117-05.png){width=703px}

<span id="page-118"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[23]</td><td>[1660] Digital input 18, 19, 27, 33</td></tr>
<tr><td>[24]</td><td>[1661] Terminal 53 switch setting</td></tr>
<tr><td>[25]</td><td>[1662] Analog input 53</td></tr>
<tr><td>[26]</td><td>[1663] Terminal 54 switch setting</td></tr>
<tr><td>[27]</td><td>[1664] Analog input 54</td></tr>
<tr><td>[28]</td><td>[1665] Analog output 42 [mA]</td></tr>
<tr><td>[29]</td><td>[1671] Relay output</td></tr>
<tr><td>[30]</td><td>[1672] Counter A</td></tr>
<tr><td>[31]</td><td>[1673] Counter B</td></tr>
<tr><td>[32]</td><td>[1690] Alarm word</td></tr>
<tr><td>[33]</td><td>[1692] Warning word</td></tr>
<tr><td>[34]</td><td>[1694] Ext. status word</td></tr>
<tr><td>[36]</td><td>[1850] Sensorless readout [unit]</td></tr>
<tr><td>[38]</td><td>[1622] Torque [%]</td></tr>
<tr><td>[39]</td><td>[1691] Alarm word 2</td></tr>
<tr><td>[40]</td><td>[1693] Warning word 2</td></tr>
<tr><td>[42]</td><td>[1679] Analog output 45 [mA]</td></tr>
<tr><td>[43]</td><td>[1617] Speed [RPM]</td></tr>
<tr><td>[44]</td><td>[1666] Digital output</td></tr>
<tr><td>[45]</td><td>[894] Bus feedback 1</td></tr>
<tr><td>[46]</td><td>[1616] Torque [Nm]</td></tr>
<tr><td>[47]</td><td>[1626] Power filtered [kW]</td></tr>
<tr><td>[48]</td><td>[1627] Power filtered [hp]</td></tr>
<tr><td>[49]</td><td>[1652] Feedback [Unit]</td></tr>
<tr><td>[50]</td><td>[1654] Feedback 1 [Unit]</td></tr>
<tr><td>[51]</td><td>[1655] Feedback 2 [Unit]</td></tr>
<tr><td>[52]</td><td>[1667] Pulse input 29 [Hz]</td></tr>
<tr><td>[54]</td><td>[1695] Ext. status word 2</td></tr>
<tr><td>[55]</td><td>[1888] Motor Current</td></tr>
<tr><td>[81]</td><td>User define 8</td></tr>
<tr><td>[82]</td><td>User define 9</td></tr>
<tr><td>[83]</td><td>User define 10</td></tr>
<tr><td>[84]</td><td>User define 11</td></tr>
<tr><td>[85]</td><td>User define 12</td></tr>
<tr><td>[86]</td><td>User define 13</td></tr>
<tr><td>[87]</td><td>User define 14</td></tr>
</table>
</div>

![](../_img/p0118-02.png){width=703px}

<span id="page-119"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[88]</td><td>User define 15</td></tr>
<tr><td>[100]</td><td>[1605] Main actual value [N2]</td></tr>
</table>
</div>

#### 8-44 PCD User Define

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535), tableau [16]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Personnaliser l’option User define X du paramètre 8-42 PCD Write Configuration ou du paramètre 8-43 PCD Read Configuration, [0-7] pour PCD Write, [8-15] pour PCD Read.

## 4.9.4 8-5* Digital/Bus

Paramètres de configuration de la fusion digitale/bus du mot de contrôle.

#### 8-50 Coasting Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[3] Logic OR</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0119-09.png){width=193px}

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de la fonction roue libre via les bornes (entrées digitales) et/ou le bus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>Activer la mise en roue libre via une entrée digitale.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Activer la mise en roue libre via le port de communication série.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>Activer la mise en roue libre via le bus de terrain/port de communication série et via l’une des entrées digitales.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>Activer la mise en roue libre via le port de communication série ou via l’une des entrées digitales.</td></tr>
</table>
</div>

#### 8-51 Quick Stop Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[3] Logic OR</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0119-16.png){width=193px}

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

<span id="page-120"></span>

Sélectionner la commande de la fonction d’arrêt rapide via les bornes (entrées digitales) et/ou le bus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>Activer l’arrêt rapide via une entrée digitale.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Activer l’arrêt rapide via le port de communication série.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>Activer l’arrêt rapide via le bus de terrain/port de communication série et via l’une des entrées digitales.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>Activer l’arrêt rapide via le port de communication série ou via l’une des entrées digitales.</td></tr>
</table>
</div>

#### 8-52 DC Brake Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[3] Logic OR</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0120-05.png){width=193px}

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de la fonction de freinage CC via les bornes (entrées digitales) et/ou le bus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>Activer le freinage CC via une entrée digitale.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Activer le freinage CC via le port de communication série.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>Activer le freinage CC via le bus de terrain/port de communication série ou via l’une des entrées digitales.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>Activer le freinage CC via le port de communication série ou via l’une des entrées digitales.</td></tr>
</table>
</div>

#### 8-53 Start Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[3] Logic OR</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de la fonction au démarrage du variateur via les bornes (entrées digitales) et/ou le bus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>Activer une commande de démarrage via une entrée digitale.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Activer une commande de démarrage via le port de communication série.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Digital input</td><td>Activer une commande d’inversion via une entrée digitale.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Activer une commande d’inversion via le port de communication série.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>Activer une commande d’inversion via le bus de terrain/port de communication série et via l’une des entrées digitales.</td></tr>
<tr><td>[3]</td><td>Logic OR</td><td>Activer une commande d’inversion via le port de communication série ou via l’une des entrées digitales.</td></tr>
<tr><td><strong>8-55 Set-up Select</strong></td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong></td><td>[3] Logic OR</td><td><strong>Type de paramètre :</strong> Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong> –</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant</strong> Vrai<br><strong>l’exploitation :</strong></td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de sélection de process du variateur via les bornes (entrées digitales) et/ou le bus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>Activer la sélection de process via une entrée digitale.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Activer la sélection de process via le port de communication série.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>Activer la sélection de process via le bus de terrain/port de communication série et via l’une des entrées digitales.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>Activer la sélection de process via le port de communication série ou via l’une des entrées digitales.</td></tr>
</table>
</div>

<span id="page-122"></span>

#### 8-56 Preset Reference Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[3] Logic OR</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0122-03.png){width=193px}

**REMARQUE**

Ce paramètre n’est actif que si le paramètre 8-01 Control Site est réglé sur [0] Digital and ctrl. word.

Sélectionner la commande de sélection de la référence prédéfinie du variateur via les bornes (entrées digitales) et/ou le bus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>Activer la sélection de la référence prédéfinie via une entrée digitale.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Activer la sélection de référence prédéfinie via le port de communication série.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>Activer la sélection de la référence prédéfinie via le bus de terrain/port de communication série et via l’une des entrées digitales.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>Activer la sélection de la référence prédéfinie via le port de communication série ou via l’une des entrées digitales.</td></tr>
</table>
</div>

## 4.9.5 8-7* BACnet

#### 8-70 Instance dispositif BACnet

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4194303)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir un numéro d’ID unique pour le dispositif BACnet.

#### 8-72 Maîtres max MS/TP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>127</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–127)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Définir l’adresse du maître qui détient l’adresse la plus haute sur ce réseau. Faire baisser cette valeur pour optimiser l’invitation à émettre pour le jeton.

#### 8-73 Cadres info max MS/TP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (1–65534)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<span id="page-123"></span>

Définir le nombre de trames d’info./de données que le dispositif est autorisé à envoyer lorsqu’il détient le jeton.

#### 8-74 "Startup I am"

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Vers mise ss tens°</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Vers mise ss tens°</td><td>Sélectionner si le dispositif doit envoyer le message I am service uniquement à la mise sous tension.</td></tr>
<tr><td>[1]</td><td>En continu</td><td>Sélectionner si le dispositif doit envoyer le message I am service en continu avec un intervalle d’environ 1 minute.</td></tr>
</table>
</div>

#### 8-75 Initialization Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>admin</td><td><strong>Type de paramètre :</strong></td><td>Plage (1–1)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir mot de passe requis pour l’exécution de la réinitialisation du variateur depuis BACnet.

#### 8-79 Protocol Firmware version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–655.00), tableau [5]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Version du micrologiciel des protocoles bus locaux.

- Le bus FC est à l’indice 0.

- Modbus est à l’indice 1.

- Metasys N2 est à l’indice 2.

- FLN est à l’indice 3.

- BACnet est à l’indice 4.

## 4.9.6 8-8* FC Port Diagnostics

Ces paramètres permettent de surveiller la communication par bus via le port FC.

#### 8-80 Bus Message Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre de télégrammes valides détectés sur le bus.

<span id="page-124"></span>

#### 8-81 Bus Error Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295), tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre de télégrammes avec erreurs (p. ex. erreur CRC) détectés sur le bus.

#### 8-82 Slave Messages Rcvd

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre de télégrammes valides envoyés à l’esclave par le variateur.

#### 8-83 Slave Error Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre de télégrammes d’erreur que le variateur n’a pas pu exécuter.

#### 8-84 Slave Messages Sent

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre de messages envoyés par le suiveur.

#### 8-85 Slave Timeout Errors

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre indique le nombre d’erreurs de temporisation du suiveur.

#### 8-88 Reset FC port Diagnostics

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Do not reset</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0124-18.png){width=703px}

<span id="page-125"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td></tr>
<tr><td>[1]</td><td>Reset counter</td></tr>
</table>
</div>

## 4.9.7 8-9* Bus Feedback

#### 8-94 Bus Feedback 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768–32767)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Écrire un signal de retour dans ce paramètre via le port de communication série. Sélectionner ce paramètre au paramètre 20-00 Feedback 1 Source comme source du retour. La valeur hexadécimale 4000 h correspond à 100 % du signal de retour ; la plage est ±200 %.

#### 8-95 Bus Feedback 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768–32767)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet de régler une valeur de retour du bus via le port de communication série ou d’options qui font partie du traitement du retour. Le retour du bus peut être sélectionné comme source du retour.
