# 4.7 Paramètres : 6- E/S ana.

![](../_img/p0069-04.png){width=658px}

*Illustration 4.13 Fonction de temporisation [13] Enable start reverse*

<span id="page-70"></span>

![](../_img/p0070-03.png){width=658px}

<span id="page-71"></span>

|**6-91**|**Terminal 42 Analog O**|**utput**||**6-92**|**Terminal 42 Digital O**|**utput**|
|---|---|---|---|---|---|---|
|**Opti**|**on:**||**Fonction:**|**Opti**|**on:**|**Fonction:**|
|[0]*|No operation|||[36]|Control word bit 11||
|[100]|Output frequency|||[37]|Control word bit 12||
|[101]|Reference|||[40]|Out of ref range||
|[102]|Process Feedback|||[41]|Below reference, low||
|[103]|Motor Current|||[42]|Above ref, high||
|[104]|Torque rel to limit|||[45]|Bus ctrl.||
|[105]|Torq relate to rated|||[46]|Bus control, timeout: On||
|[106]|Power|||[47]|Bus control, timeout: Off||
|[107]|Speed|||[56]|Heat sink cleaning||
|[111]|Speed Feedback||||warning, high||
|[113]|Ext. Closed Loop 1|||[60]|Comparator 0||
|[139]|Bus Control|||[61]|Comparator 1||
|[143]|Ext. CL 1|||[62]|Comparator 2||
|[254]|DC Link Voltage|||[63]|Comparator 3||
|||||[64]|Comparator 4||
|**6-92**|**Terminal 42 Digital O**|**utput**|||<br>||
|||||[65]|Comparator 5||
|**Opti**|**on:**|**Fonction:**||[70]|Logic rule 0||
|[0]*|No operation|||[71]|Logic rule 1||
|[1]|Control Ready|||[72]|Logic rule 2||
|[2]|Drive ready|||[73]|Logic rule 3||
|[3]|Drive rdy/rem ctrl|||[74]|Logic rule 4||
|[4]|Stand-by / no warning|||[75]|Logic rule 5||
|[5]|Running|||[80]|SL digital output A||
|[6]|Running / no warning|||[81]|SL digital output B||
|[7]|Run in range/no warn|||[82]|SL digital output C||
|[8]|Run on ref/no warn|||[83]|SL digital output D||
|[9]|Alarm|||[160]|No alarm||
|[10]|Alarm or warning|||[161]|Running reverse||
|[11]|At torque limit|||[165]|Local ref active||
|[12]|Out of current range|||[166]|Remote ref active||
|[13]|Below current, low|||[167]|Start command activ||
|[14]|Above current, high|||[168]|Drive in hand mode||
|[15]|Out of frequency range|||[169]|Drive in auto mode||
|[16]<br>|Below frequency, low<br>|||[170]|Homing Completed|La recherche d'origine est<br>|
|[17]|Above frequency, high|||||terminée. Cette option n'est|
|[18]|Out of feedb. range|||||effective que lorsque le|
|[19]|Below feedback, low|||||paramétre 37-00 Application|
|[20]|Above feedback, high|||||Modeest réglé sur[2] Position|
|[21]|Thermal warning|||||Control.|
|[22]|Ready, no thermal<br>|||[171]|Target Position Reached|La position cible est atteinte.|
||warning|||||Cette option n'est effective que|
|[23]|Remote,ready,no TW|||||lorsque le|
|[24]|Ready, no over-/ under|||||paramétre 37-00 Application|
||voltage|||||Modeest réglé sur[2] Position|
|[25]|Reverse|||||Control.|
|[26]|Bus OK|||[172]|Position Control Fault|Une erreur s'est produite|
|[27]|Torque limit & stop|||||<br>pendant le positionnement. Se|
|[28]|Brake, no brake warning|||||<br>reporter auparamétre 37-18 Pos.|
|[29]|Brake ready, no fault|||||Ctrl Fault Reasonpour plus de|
|[30]|Brake fault (IGBT)|||||détails sur l'erreur. Cette option|
|[31]|Relay 123|||||n'est effective que lorsque le|
|[32]|<br>Mech brake ctrl|||||f<br>paramétre 37-00 Application|

<span id="page-72"></span>

![](../_img/p0072-03.png){width=658px}

*Illustration 4.14 Échelle de sortie en fonction*

<span id="page-73"></span>
