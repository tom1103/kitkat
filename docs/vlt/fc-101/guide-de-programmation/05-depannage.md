# 5 Dépannage

## 5.1 Messages d’avertissement et d’alarme

Les voyants à l’avant du variateur et un code sur l’affichage signalent un avertissement ou une alarme.

Un avertissement indique une condition qui peut demander une attention particulière ou une tendance qui peut éventuellement exiger une intervention. Un avertissement reste actif jusqu’à ce que la cause en soit éliminée. Dans certaines circonstances, le fonctionnement du moteur peut continuer.

Si une alarme est émise, le variateur s’est arrêté. L’arrêt coupe l’alimentation du moteur. Il peut être réinitialisé une fois la condition éliminée en appuyant sur la touche [ _Reset_ ] ou via une entrée digitale (groupe de paramètres 5-1* Digital Inputs). L’événement à l’origine d’une alarme ne peut pas endommager le variateur ni provoquer de conditions dangereuses. Pour reprendre l’exploitation, les alarmes doivent être remises à zéro une fois leur cause éliminée.

Le reset peut se faire de quatre façons :

- en appuyant sur [ _Reset_ ].

- via une entrée digitale avec le mode de reset.

- via la communication série.

- par un reset automatique à l’aide du mode de reset automatique, voir le paramètre 14-20 Reset Mode.

**REMARQUE**

Après un reset manuel en appuyant sur [ _Reset_ ], appuyer sur [ _Auto On_ ] ou [ _Hand On_ ] pour redémarrer le moteur.

S’il est impossible de réinitialiser une alarme, il se peut que la cause n’ait pas été éliminée ou que l’alarme soit verrouillée.

Les alarmes de type verrouillé offrent une protection supplémentaire : l’alimentation réseau doit être déconnectée avant de pouvoir réinitialiser l’alarme. Une fois remis sous tension, le variateur n’est plus verrouillé et peut être réinitialisé comme indiqué ci-dessus une fois la cause éliminée. Les alarmes qui ne sont pas de type verrouillé peuvent également être remises à zéro à l’aide du mode de reset automatique dans le paramètre 14-20 Reset Mode. Si, dans le <u>Tableau 23, un avertissement et une alarme sont indiqués à côté d’un code,</u> cela signifie soit qu’un avertissement est généré avant une alarme, soit que l’on peut décider si un avertissement ou une alarme doit s’afficher pour un défaut donné. À titre d’exemple, c’est possible au paramètre 1-90 Motor Thermal Protection. Après une alarme ou un arrêt, le moteur se met en roue libre et l’alarme et l’avertissement clignotent sur le variateur. Une fois que le problème a été résolu, l’alarme continue de clignoter jusqu’à la réinitialisation du variateur.

Le Tableau 23 définit si un avertissement précède une alarme et si le variateur suspend le fonctionnement (s’arrête). Un X marqué dans le <u>Tableau 23 signifie que l’action se produit. Un avertissement précède une alarme.</u>

<span id="page-205"></span>

**Tableau 23: Liste des codes d’alarme/avertissement**

|**N° défaut**|**Numéro**<br>**de bit**<br>**d’avertisse**<br>**ment/**<br>**alarme**|**Texte de défaut**|**Avertisse**<br>**ment**|**Alarme**|**Alarme**<br>**verrouil**<br>**lée**|**Cause du problème**|
|---|---|---|---|---|---|---|
|2|16|Live Zero Error|X|X|–|Le signal sur la borne 53 ou 54 est deux fois moins<br>important que la valeur définie auparamètre 6-10<br>Terminal 53 Low Voltage, auparamètre 6-12 Terminal<br>53 Low Current, auparamètre 6-20 Terminal 54 Low<br>Voltage, ou auparamètre 6-22 Terminal 54 Low<br>Current. Voir aussi legroupe de paramètres 6-0*<br>Analog I/O Mode.|
|3|15/72|No Motor|X|X|–|Aucun moteur n’est connecté à la sortie du variateur.|
|4|14|Mains Ph. Loss|X|X|X|Absence de l’une des phases réseau ou fluctuations<br>trop importantes de la tension. Vérifier la tension<br>d’alimentation. Voir leparamètre 14-12 Fonct.sur<br>désiqui.réseau.|
|7|11|DC overvolt|X|X|–|La tension du bus CC dépasse la limite.|
|8|10|DC undervolt|X|X|–|La tension du bus CC chute en dessous de la limite<br>d’avertissement de tension basse.|
|9|9|Inverter Overld.|X|X|–|Durée trop longue de charge supérieure à 100 %.|
|10|8|Motor ETR Overld.|X|X|–|le moteur est trop chaud en raison d’une charge de<br>plus de 100 % trop longue. Voir leparamètre 1-90<br>Motor Thermal Protection.|
|11|7|Motor Th. Overld.|X|X|–|La thermistance ou la liaison de la thermistance est<br>interrompue. Voir leparamètre 1-90 Motor Thermal<br>Protection.|
|13|5|Over Current|X|X|X|La limite de courant de pointe de l’onduleur est dé-<br>passée.|
|14|2|Earth Fault|X|X|X|Présence de fuite à la terre d’une phase de sortie.|
|16|12|Short Circuit|–|X|X|Court-circuit dans le moteur ou aux bornes du mo-<br>teur.|
|17|4|Ctrl. Word TO|X|X|–|Aucune communication avec le variateur. Voir le<br>groupe de paramètres 8-0* General Settings.|
|18|42|Start Failed|–|X|–|Vitesse de fonctionnement non atteinte dans un<br>temps spécifié. Cause possible : rotor bloqué. Régler<br>leparamètre 1-78 Compressor Start Max Speed [Hz]<br>et leparamètre 1-79 Compressor Start Max Time to<br>Trippour ajuster la vitesse et le temps attendus.|
|24|50|Fan Fault|X|X|–|Le ventilateur de refroidissement du radiateur ne<br>fonctionne pas.|
|30|19|U phase loss|–|X|X|Phase moteur U absente. Vérifier la phase. Voir le<br>paramètre 4-58 Missing Motor Phase Function.|
|31|20|V phase loss|–|X|X|Phase moteur V absente. Vérifier la phase. Voir le<br>paramètre 4-58 Missing Motor Phase Function.|

<span id="page-206"></span>

|**N° défaut**|**Numéro**<br>**de bit**<br>**d’avertisse**<br>**ment/**<br>**alarme**|**Texte de défaut**|**Avertisse**<br>**ment**|**Alarme**|**Alarme**<br>**verrouil**<br>**lée**|**Cause du problème**|
|---|---|---|---|---|---|---|
|32|21|W phase loss|–|X|X|Phase moteur W absente. Vérifier la phase. Voir le<br>paramètre 4-58 Missing Motor Phase Function.|
|36|24|Mains Failure|X|X|–|Cet avertissement/alarme n’est actif que si la ten-<br>sion d’alimentation du variateur est perdue et si le<br>paramètre 14-10 Mains Failuren’est pas réglé sur[0]<br>No Function.|
|38|17|Internal Fault|–|X|X|Contacter le fournisseur local.|
|44|48|Earth Fault DESAT|–|X|X|Présence fuite à la masse d’une phase de sor-<br>tie, à l’aide de la valeur duparamètre 15-31<br>InternalFaultReasonsi possible.|
|46|33|Gate drive Voltage<br>Fault|–|X|X|Tension de commande basse. Contacter le fournis-<br>seur local.|
|47|23|24 V Supply Low|X|X|X|L’alimentation 24 V CC est peut-être en surcharge.|
|50|–|AMA calibration|–|X|–|Contacter le fournisseur local.|
|51|15|AMA Unom/Inom|–|X|–|La configuration de la tension, du courant et de la<br>puissance du moteur est fausse. Vérifier les réglages.|
|52|–|AMA low Inom|–|X|–|Le courant du moteur est trop bas. Vérifier les ré-<br>glages.|
|53|–|AMA big motor|–|X|–|Le moteur est trop gros pour réaliser l’AMA.|
|54|–|AMA small mot|–|X|–|Le moteur utilisé est trop petit pour réaliser l’AMA.|
|55|–|AMA par. range|–|X|–|Les valeurs des paramètres détectés pour le moteur<br>sont hors de la plage admissible.|
|56|–|AMA interrupt|–|X|–|L’AMA a été interrompue par l’utilisateur.|
|57|–|AMA timeout|–|X|–|Essayer de recommencer plusieurs fois l’AMA jusqu’à<br>ce qu’elle s’exécute.|
|58|–|AMA internal|–|X|–|Contacter le fournisseur local.|
|59|25/57|Current Limit|X|X|–|Le courant est supérieur à la valeur duparamètre<br>4-18 Current Limit.|
|60|44|External Interlock|–|X|–|Fonction de verrouillage externe activée. Pour re-<br>prendre un fonctionnement normal, appliquer 24 V<br>CC à la borne programmée pour le verrouillage ex-<br>terne et réinitialiser le variateur (via la communi-<br>cation série, les E/S digitales ou en appuyant sur la<br>touche [_Reset_] du LCP).|
|69|1|Pwr. Card Temp|X|X|X|Le capteur de température de la carte de puissance<br>dépasse la limite inférieure ou supérieure.|
|70|36|Illegal FC config|–|X|X|La carte de commande et la carte de puissance sont<br>incompatibles.|
|79|–|Illegal PS config|X|X|–|Défaut interne. Contacter le fournisseur local.|

<span id="page-207"></span>

|**N° défaut**|**Numéro**<br>**de bit**<br>**d’avertisse**<br>**ment/**<br>**alarme**|**Texte de défaut**|**Avertisse**<br>**ment**|**Alarme**|**Alarme**<br>**verrouil**<br>**lée**|**Cause du problème**|
|---|---|---|---|---|---|---|
|80|29|Drive Initialized|–|X|–|Tous les réglages des paramètres sont initialisés aux<br>réglages par défaut.|
|87|47|Auto DC Braking|X|–|–|Le variateur freine par injection de CC.|
|92|37|No Flow|X|X|–|Un état d’absence de débit a été détecté dans le sys-<br>tème. Leparamètre 22-23 No-Flow Functionest réglé<br>sur alarme.|
|93|38|Dry Pump|X|X|–|Un état de pompe à sec a été détecté dans le sys-<br>tème. Leparamètre 22-26 Dry Pump Functionest ré-<br>glé sur alarme.|
|94|39|End of Curve|X|X|–|Une condition de fin de courbe a été détectée dans le<br>système. Leparamètre 22-50 End of Curve Function<br>est réglé sur alarme.|
|95|40|Broken Belt|X|X|–|Le couple est inférieur au niveau de couple défini<br>pour une absence de charge indiquant une courroie<br>cassée. Voir legroupe de paramètres 22-6* Broken<br>Belt Detection.|
|99|54|Locked Rotor|–|X|–|Le rotor est verrouillé.|
|101|47|Flow/Pressure info<br>missing|–|X|–|Tableau de pompe sans capteur absent ou erroné. Té-<br>lécharger de nouveau le tableau de pompe sans cap-<br>teur.|
|126|–|Motor Rotating|–|X|–|Haute tension FCEM. Arrêter le rotor du moteur PM.|
|127|61|Back EMF too High|X|–|–|Cet avertissement s’applique uniquement aux mo-<br>teurs PM. Lorsque la FCEM est supérieure à 90 % x<br>Uinvmax(seuil de surtension) et ne revient pas à un ni-<br>veau normal au bout de 5 s, cet avertissement appa-<br>raît. L’avertissement reste jusqu’à ce que la FCEM re-<br>vienne à un niveau normal.|
|159|36|Check Valve Fai-<br>lure|X|–|–|Lorsque le variateur n’est pas en marche, un clapet<br>anti-retour cassé entraîne le fonctionnement du mo-<br>teur en sens inverse. Leparamètre 22-04 Check Valve<br>Monitorest réglé sur avertissement.|
|200|–|Fire Mode|X|–|–|Le mode incendie a été activé.|
|202|–|Fire Mode Limits<br>Exceeded|X|–|–|Le mode incendie a supprimé une ou plusieurs<br>alarmes annulant la garantie.|
|203|42|Multi Motor Un-<br>derload|X|–|–|Moteur manquant dans un système multi-moteurs,<br>voir legroupe de paramètres 24-9* Multi-Motor<br>Funct.|
|204|43|Multi Motor Over-<br>load|X|–|–|Rotor bloqué dans un système multi-moteurs, voir le<br>groupe de paramètres 24-9* Multi-Motor Funct.|

<span id="page-208"></span>

|**N° défaut**|**Numéro**<br>**de bit**<br>**d’avertisse**|**Texte de défaut**|**Avertisse**<br>**ment**|**Alarme**|**Alarme**<br>**verrouil**<br>**lée**|**Cause du problème**|
|---|---|---|---|---|---|---|
||**ment/**<br>**alarme**||||||
|250|35|New Spare part|–|X|X|Échange de l’alimentation ou du mode de commuta-<br>tion. Contacter le fournisseur local.|
|251|34|New Type code|–|X|X|Le variateur a un nouveau code de type. Contacter le<br>fournisseur local.|

Un arrêt est l’action qui se produit lorsqu’une alarme apparaît. Il met le moteur en roue libre et peut être réinitialisé en appuyant sur [ _Reset_ ] ou via une entrée digitale (groupe de paramètres 5-1* Digital Inputs [1]). L’événement à l’origine d’une alarme ne peut pas endommager le variateur ni provoquer de conditions dangereuses. Une alarme verrouillée est une action qui se produit en cas d’alarme ; elle peut endommager le variateur ou les éléments raccordés. Une situation d’alarme verrouillée ne peut être réinitialisée que par un cycle de puissance.

|Avertissement|Jaune|
|---|---|
|Alarme|Rouge clignotant|

Les mots d’alarme, d’avertissement et d’état élargi peuvent être lus à des fins diagnostiques par l’intermédiaire du bus de terrain ou du bus de terrain optionnel. Voir également le paramètre 16-90 Alarm Word, le paramètre 16-92 Warning Word, et le paramètre 16-94 Ext. Status Word.

## 5.2 Mots d’alarme

**Tableau 24: Description du mot d’alarme**

|**Bit**|**Hex**|**Déc**|**Mot d’alarme**|**Mot d’alarme 2**|**Mot d’alarme 3**|
|---|---|---|---|---|---|
||||Paramètre 16-90<br>Alarm Word|Paramètre 16-91<br>Alarm Word 2|Paramètre 16-97<br>Alarm Word 3|
|0|00000001|1|0|0|0|
|1|00000002|2|Pwr. Card Temp|Gate drive Voltage<br>Fault|0|
|2|00000004|4|Earth Fault|New Typecode|0|
|3|00000008|8|0|New Sparepart|0|
|4|00000010|16|Ctrl.Word TO|Illegal FC config|0|
|5|00000020|32|Over Current|No Flow|0|
|6|00000040|64|0|Dry Pump|0|
|7|00000080|128|Motor Th. Overld.|End of Curve|0|
|8|00000100|256|Motor ETR Overld.|Broken Belt|No Motor|
|9|00000200|512|Inverter Overld.|0|0|
|10|00000400|1024|DC undervolt|Start Failed|0|
|11|00000800|2048|DC overvolt|0|0|
|12|00001000|4096|Short Circuit|External Interlock|0|
|13|00002000|8192|0|0|0|

![](_img/p0208-09.png){width=706px}

<span id="page-209"></span>

**Tableau 24: Description du mot d’alarme - (suite)**

|**Bit**|**Hex**|**Déc**|**Mot d’alarme**|**Mot d’alarme 2**|**Mot d’alarme 3**|
|---|---|---|---|---|---|
||||Paramètre 16-90<br>Alarm Word|Paramètre 16-91<br>Alarm Word 2|Paramètre 16-97<br>Alarm Word 3|
|14|00004000|16384|Mains Ph. Loss|0|0|
|15|00008000|32768|AMA Unom/Inom|Flow/Pressure info<br>missing|0|
|16|00010000|65536|Live Zero Error|Earth Fault DESAT|0|
|17|00020000|131072|Internal Fault|0|0|
|18|00040000|262144|0|Fan Fault|0|
|19|00080000|524288|U phase loss|0|0|
|20|00100000|1048576|V phase loss|0|0|
|21|00200000|2097152|W phase loss|0|0|
|22|00400000|4194304|0|Locked Rotor|0|
|23|00800000|8388608|24 V Supply Low|0|0|
|24|01000000|16777216|Mains Failure|0|0|
|25|02000000|33554432|0|Current Limit|0|
|26|04000000|67108864|0|0|0|
|27|08000000|134217728|0|0|0|
|28|10000000|268435456|0|0|0|
|29|20000000|536870912|Drive Initialized|0|0|
|30|40000000|1073741824|0|0|0|
|31|80000000|2147483648|0|0|0|

Noter que 0 dans le tableau indique que ce mot d’état n’est pas pris en charge.

## 5.3 Mots d’avertissement

**Tableau 25: Description du mot d’avertissement**

|**Bit**|**Hex**|**Déc**|**Mot d’avertissement**|**Mot d’avertissement**<br>**2**|**Mot d’avertissement**<br>**3**|
|---|---|---|---|---|---|
||||Paramètre 16-92<br>Warning Word|Paramètre 16-93<br>Warning Word 2|Paramètre 16-98<br>Warning Word 3|
|0|00000001|1|0|0|0|
|1|00000002|2|Pwr. Card Temp|0|0|
|2|00000004|4|Earth Fault|0|0|
|3|00000008|8|0|0|0|
|4|00000010|16|Ctrl.Word TO|Check Valve Failure|0|
|5|00000020|32|Over Current|No Flow|0|
|6|00000040|64|0|Dry Pump|0|
|7|00000080|128|Motor Th. Overld.|End of Curve|0|

![](_img/p0209-07.png){width=703px}

<span id="page-210"></span>

**Tableau 25: Description du mot d’avertissement - (suite)**

|**Bit**|**Hex**|**Déc**|**Mot d’avertissement**|**Mot d’avertissement**<br>**2**|**Mot d’avertissement**<br>**3**|
|---|---|---|---|---|---|
||||Paramètre 16-92<br>Warning Word|Paramètre 16-93<br>Warning Word 2|Paramètre 16-98<br>Warning Word 3|
|8|00000100|256|Motor ETR Overld.|Broken Belt|0|
|9|00000200|512|Inverter Overld.|0|0|
|10|00000400|1024|DC undervolt|Multi Motor Under-<br>load|0|
|11|00000800|2048|DC overvolt|Multi Motor Overload|0|
|12|00001000|4096|0|0|0|
|13|00002000|8192|0|0|0|
|14|00004000|16384|Mains Ph. Loss|0|0|
|15|00008000|32768|No Motor|Auto DC Braking|0|
|16|00010000|65536|Live Zero Error|0|0|
|17|00020000|131072|0|0|0|
|18|00040000|262144|0|Fan Fault|0|
|19|00080000|524288|0|0|0|
|20|00100000|1048576|0|0|0|
|21|00200000|2097152|0|0|0|
|22|00400000|4194304|0|0|0|
|23|00800000|8388608|24 V Supply Low|0|0|
|24|01000000|16777216|Mains Failure|0|0|
|25|02000000|33554432|Current Limit|0|0|
|26|04000000|67108864|0|0|0|
|27|08000000|134217728|0|0|0|
|28|10000000|268435456|0|0|0|
|29|20000000|536870912|0|Back EMF too High|0|
|30|40000000|1073741824|0|0|0|
|31|80000000|2147483648|0|0|0|

Noter que 0 dans le tableau indique que ce mot d’état n’est pas pris en charge.

## 5.4 Mots d’état élargi

**Tableau 26: Mots d’état élargi**

|**Bit**|**Hex**|**Déc**|Paramètre 16-94 Ext. Status Word|Paramètre 16-95 Ext. Status Word 2|
|---|---|---|---|---|
|0|1|1|Ramping|Off|
|1|2|2|AMA running|Hand/Auto|
|2|4|4|Start CW/CCW|0|
|3|8|8|0|0|

![](_img/p0210-07.png){width=703px}

<span id="page-211"></span>

**Tableau 26: Mots d’état élargi - (suite)**

|**Bit**|**Hex**|**Déc**|Paramètre 16-94 Ext. Status Word|Paramètre 16-95 Ext. Status Word 2|
|---|---|---|---|---|
|4|10|16|0|0|
|5|20|32|Feedback high|0|
|6|40|64|Feedback low|0|
|7|80|128|Output current high|Control Ready|
|8|100|256|Output current low|Drive Ready|
|9|200|512|Output freq. high|Quick Stop|
|10|400|1024|Output freq. low|DC Brake|
|11|800|2048|0|Stop|
|12|1000|4096|0|0|
|13|2000|8192|Braking|Freeze Output Request|
|14|4000|16384|0|Freeze Output|
|15|8000|32768|OVC active|Jog Request|
|16|10000|65536|AC brake|Jog|
|17|20000|131072|0|Start Request|
|18|40000|262144|0|Start|
|19|80000|524288|Reference high|0|
|20|100000|1048576|Reference low|Start Delay|
|21|200000|2097152|0|Sleep|
|22|400000|4194304|0|Sleep Boost|
|23|800000|8388608|0|Running|
|24|1000000|16777216|0|Bypass|
|25|2000000|33554432|0|Fire Mode|
|26|4000000|67108864|0|External Interlock|
|27|8000000|134217728|0|Firemodelimitexceed|
|28|10000000|268435456|0|FlyStart Active|
|29|20000000|536870912|0|0|
|30|40000000|1073741824|0|0|
|31|80000000|2147483648|DatabaseBusy|0|

Noter que 0 dans le tableau indique que ce mot d’état n’est pas pris en charge.

## 5.5 Descriptions des avertissements et des alarmes

### AVERTISSEMENT/ALARME 2, Live Zero Error

##### Cause

Cet avertissement ou cette alarme apparaît uniquement s’il/si elle est programmé(e) au paramètre 6-01 Live Zero Timeout Function. Le signal sur l’une des entrées analogiques est inférieur à 50 % de la valeur minimale programmée pour cette entrée. Cette condition peut provenir d’un câblage rompu ou d’un dispositif défectueux qui envoie le signal.

<span id="page-212"></span>

##### Dépannage

- Vérifier les connexions de toutes les bornes d’entrées analogiques. Bornes de la carte de commande 53 et 54 pour les signaux, borne 55 commune.

- Vérifier que la programmation du variateur correspond au type de signal analogique.

### AVERTISSEMENT/ALARME 3, 0 moteur conn.

##### Cause

Aucun moteur n’est connecté à la sortie du variateur.

##### Dépannage

- Vérifier la connexion des câbles entre le variateur et le moteur.

### AVERTISSEMENT/ALARME 4, Mains Phase Loss

##### Cause

Il manque une phase du côté de l’alimentation ou le déséquilibre de la tension réseau est trop élevé. Ce message apparaît aussi en cas de défaut dans le redresseur d’entrée. Les options sont programmées au paramètre 14-12 Function at Mains Imbalance.

##### Dépannage

- Contrôler la tension et les courants d’alimentation vers le variateur.

### AVERTISSEMENT/ALARME 7, DC Overvoltage

##### Cause

Si la tension du bus CC dépasse la limite, le variateur s’arrête au bout d’un moment.

##### Dépannage

- Prolonger le temps de rampe.

- Activer les fonctions au paramètre 2-10 Brake Function.

- Activer le contrôle de surtension au paramètre 2-17 Over-voltage Control.

### AVERTISSEMENT/ALARME 8, DC Under Voltage

##### Cause

Si la tension (CC) du bus CC chute en dessous de la limite de sous-tension, le variateur s’arrête après un retard défini. Le retard est fonction de la taille de l’unité.

##### Dépannage

- Vérifier que la tension d’alimentation correspond à la tension du variateur.

- Effectuer un test de la tension d’entrée.

### AVERTISSEMENT/ALARME 9, Inverter Overload

##### Cause

Le variateur est sur le point de s’arrêter en raison d’une surcharge (courant trop élevé pendant trop longtemps). Le compteur de la protection thermique électronique de l’onduleur émet un avertissement à 90 % et s’arrête à 100 % avec une alarme. Le variateur ne peut être réinitialisé tant que le compteur n’est pas inférieur à 90 %.

Le défaut survient lorsque le variateur présente une surcharge de plus de 100 % pendant trop longtemps.

<span id="page-213"></span>

##### Dépannage

- Comparer le courant de sortie indiqué sur le LCP avec le courant nominal du variateur.

- Comparer le courant de sortie indiqué sur le LCP avec le courant du moteur mesuré.

- Afficher la charge thermique du variateur sur le LCP et contrôler la valeur. Si la valeur dépasse le courant continu nominal du variateur, le compteur augmente. Si la valeur est inférieure au courant continu nominal du variateur, le compteur diminue.

### AVERTISSEMENT/ALARME 10, Motor Overload Temperature

##### Cause

La protection thermique électronique (ETR) signale que le moteur est trop chaud. Sélectionner, au paramètre 1-90 Motor Thermal Protection, si le variateur émet un avertissement ou une alarme lorsque le compteur a atteint 100 %. Le défaut survient lors d’une surcharge de moteur à plus de 100 % pendant trop longtemps.

**REMARQUE**

Pour 18–30 kW : Cette protection est toujours activée en tant qu’alarme. Si la protection se déclenche plus de 10 fois, le reset automatique nécessite une opération manuelle pour supprimer l’alarme.

##### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que le courant du moteur défini au paramètre 1-24 Motor Current est correct.

- Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées.

- Exécuter l’AMA dans le paramètre 1-29 Automatic Motor Adaption (AMA).

### AVERTISSEMENT/ALARME 11, Motor Thermistor Overtemp

##### Cause

Vérifier que la thermistance n’est pas déconnectée. Sélectionner si le variateur émet un avertissement ou une alarme au paramètre 1-90 Motor Thermal Protection.

##### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que la thermistance est correctement raccordée.

- En cas d’utilisation d’un commutateur thermique ou d’une thermistance, s’assurer que la programmation du paramètre 1-93 Thermistor Source correspond au câblage du capteur.

### AVERTISSEMENT/ALARME 13, Overcurrent

##### Cause

La limite de courant de pointe de l’onduleur est dépassée. L’avertissement dure environ 1,5 s, après quoi le variateur s’arrête et émet une alarme.

##### Dépannage

- Cette panne peut résulter d’une charge dynamique ou d’une accélération rapide avec des charges à forte inertie.

- Mettre le variateur hors tension. Vérifier si l’arbre moteur peut tourner.

- Vérifier que la taille du moteur correspond au variateur.

<span id="page-214"></span>

- Vérifier que les données du moteur sont correctes aux paramètres 1-20 à 1-25.

### ALARME 14, Earth (Ground) Fault

##### Cause

Il y a une décharge des phases en sortie vers la terre, dans le câble entre le variateur et le moteur ou dans le moteur lui-même.

##### Dépannage

- Mettre le variateur hors tension et éliminer le défaut de terre.

- Rechercher les défauts de terre dans le moteur en mesurant la résistance à la terre des câbles moteur et du moteur à l’aide d’un mégohmmètre.

### ALARME 16, Short Circuit

##### Cause

Il y a un court-circuit dans le moteur ou le câblage du moteur.

##### Dépannage

![](_img/p0214-12.png){width=122px}

**AVERTISSEMENT**

##### TENSION DANGEREUSE

Les variateurs de fréquence contiennent une tension dangereuse lorsqu’ils sont raccordés au réseau CA ou aux bornes CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

l L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

- Débrancher le courant avant d’intervenir.

- Mettre le variateur hors tension et réparer le court-circuit.

### AVERTISSEMENT/ALARME 17, Control Word Timeout

##### Cause

Pas de communication avec le variateur. L’avertissement est actif uniquement lorsque le paramètre 8-04 Control Word Timeout Function n’est PAS réglé sur [0] Off.

Si le paramètre 8-04 Control Word Timeout Function est réglé sur [5] Stop and Trip, un avertissement apparaît. Le variateur décélère alors jusqu’à l’arrêt, en émettant une alarme. Le paramètre 8-03 Control Timeout Time pourrait être augmenté.

##### Dépannage

- Vérifier les connexions sur le câble de communication série.

- Augmenter le paramètre 8-03 Control Word Timeout Time.

- Vérifier le fonctionnement de l’équipement de communication.

- Vérifier si l’installation est conforme aux exigences CEM.

### ALARME 18, Start Failed

##### Cause

La vitesse ne peut pas dépasser la valeur définie au paramètre 1-78 Compressor Start Max Speed [Hz] pendant le démarrage dans le temps autorisé défini au paramètre 1-79 Compressor Start Max Time to Trip. L’alarme peut être causée par un moteur bloqué.

<span id="page-215"></span>

##### Dépannage

- Vérifier si le moteur est bloqué.

- Vérifier si la vitesse maximum de démarrage est réglée sur une valeur supérieure à la vitesse de travail après la rampe d’accélération.

- Vérifier si le temps maximum de démarrage avant arrêt est réglé sur une valeur inférieure au temps de rampe d’accélération normal.

### AVERTISSEMENT/ALARME 24, Fan Fault

##### Cause

La fonction d’avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L’avertissement du ventilateur peut être désactivé au paramètre 14-53 Fan Monitor ([0] Disabled).

##### Dépannage

- Contrôler la résistance des ventilateurs.

### ALARME 30, Motor Phase U Missing

##### Cause

La phase moteur U entre le variateur et le moteur est absente.

##### Dépannage

- Mettre le variateur hors tension et vérifier la phase U moteur.

### ALARME 31, Motor Phase V Missing

##### Cause

La phase moteur V entre le variateur et le moteur est absente.

##### Dépannage

- Arrêter le variateur et contrôler la phase V moteur.

### ALARME 32, Motor Phase W Missing

##### Cause

La phase moteur W entre le variateur et le moteur est absente.

##### Dépannage

- Arrêter le variateur et contrôler la phase W moteur.

### AVERTISSEMENT/ALARME 36, Panne secteur

##### Cause

Cet avertissement/alarme est uniquement actif si la tension d’alimentation du variateur est perdue et si le paramètre 14-10 Panne secteur n’est pas réglé sur [0] Pas de fonction.

##### Dépannage

- Vérifier les fusibles correspondant au variateur et l’alimentation réseau sur l’unité.

### ALARME 38, Internal Fault

##### Cause

Un défaut interne se produit.

<span id="page-216"></span>

##### Dépannage

- Contacter le fournisseur Danfoss.

### ALARME 44, Earth Fault II

##### Cause

Il y a une décharge des phases en sortie vers la terre, dans le câble entre le variateur et le moteur ou dans le moteur lui-même.

##### Dépannage

- Mettre le variateur hors tension et éliminer le défaut de terre.

- Mesurer la résistance à la terre des câbles du moteur et du moteur à l’aide d’un mégohmmètre pour vérifier la présence d’un défaut de mise à la terre dans le moteur.

### ALARME 46, Gate Drive Voltage Low

##### Cause

Alimentation de la carte de puissance hors plage. Il existe 3 alimentations générées par l’alimentation du mode de commutation (SMPS) de la carte de puissance : 24 V, 5 V et ±18 V.

##### Dépannage

- Vérifier la carte de puissance.

### ALARME 47, Alim.24 V bas

##### Cause

La tension 24 V CC est mesurée sur la carte de commande. Cela se produit lorsque la tension détectée à la borne 12 est inférieure à 18 V.

##### Dépannage

- Vérifier la carte de commande et la charge connectée.

### ALARME 50, Étalonnage AMA

##### Cause

Une erreur d’étalonnage s’est produite.

##### Dépannage

- Contacter un fournisseur Danfoss ou le service technique Danfoss.

### ALARME 51, AMA Check Unom and Inom

##### Cause

Les réglages de la tension, du courant et de la puissance du moteur sont erronés.

##### Dépannage

- Vérifier les réglages des paramètres 1-20 à 1-25.

### ALARME 52, AMA Low Inom

##### Cause

Le courant du moteur est trop bas.

<span id="page-217"></span>

##### Dépannage

- Vérifier les réglages du paramètre 1-24 Motor Current.

### ALARME 53, AMA Moteur trop gros

##### Cause

Le moteur est trop gros pour réaliser l’AMA.

##### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Données moteur.

### ALARME 54, AMA Moteur trop petit

##### Cause

Le moteur utilisé est trop petit pour réaliser l’AMA.

##### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Données moteur.

### ALARME 55, AMA hors gam.

##### Cause

L’AMA ne peut pas fonctionner, car les valeurs des paramètres du moteur ne sont pas dans la plage admissible.

##### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Données moteur.

### ALARME 56, Interrup. AMA

##### Cause

L’AMA est interrompue manuellement.

##### Dépannage

- Redémarrer l’étalonnage AMA.

### ALARME 57, AMA dépas.tps

##### Cause

Temporisation de l’AMA.

##### Dépannage

- Essayer de relancer l’AMA. Des tentatives successives peuvent surchauffer le moteur.

### ALARME 58, AMA Internal Fault

##### Cause

Défaut interne.

##### Dépannage

- Contacter le fournisseur Danfoss.

<span id="page-218"></span>

### AVERTISSEMENT 59, Limite courant

##### Cause

Le courant est supérieur à la valeur du paramètre 4-18 Limite courant.

##### Dépannage

- Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées.

- Augmenter la limite de courant si nécessaire. S’assurer que le système peut fonctionner de manière sûre à une limite supérieure.

### ALARME 60, External Interlock

##### Cause

Fonction de verrouillage externe activée.

##### Dépannage

- Pour reprendre un fonctionnement normal, appliquer 24 V CC à la borne programmée pour le verrouillage externe et réinitialiser le variateur (via la communication série, les E/S digitales ou en appuyant sur [ _Reset_ ]).

### ALARME 69, T° carte puis.

##### Cause

La température interne a dépassé les limites de fonctionnement autorisées.

##### Dépannage

- Vérifier que la température ambiante de fonctionnement respecte bien les limites définies.

- Rechercher d’éventuels filtres bouchés.

- Vérifier le fonctionnement du ventilateur.

- Vérifier la carte de puissance.

### ALARME 70, Illegal FC Configuration

##### Cause

La carte de commande et la carte de puissance sont incompatibles.

##### Dépannage

- Contacter le fournisseur Danfoss avec le code de type indiqué sur la plaque signalétique de l’unité et les références des cartes pour vérifier la compatibilité.

### ALARME 79, Illegal Power Section Configuration

##### Cause

Défaut interne.

##### Dépannage

- Contacter le fournisseur local.

### ALARME 80, Drive Initialized to Default Value

##### Cause

Les réglages des paramètres sont initialisés aux réglages par défaut après un reset manuel.

<span id="page-219"></span>

##### Dépannage

- Réinitialiser l’unité pour supprimer l’alarme.

### AVERTISSEMENT 87, Auto DC Brake

##### Cause

Se produit sur le réseau IT lorsque le variateur est en roue libre et que la tension CC est supérieure à 830 V. Le moteur consomme de l’énergie sur le bus CC. Cette fonction peut être activée/désactivée au paramètre 0-07 Auto DC Braking.

### AVERTISSEMENT/ALARME 92, Abs. de débit

##### Cause

Un état d’absence de débit a été détecté dans le système. Le paramètre 22-23 Fonct. abs débit est réglé sur alarme.

##### Dépannage

- Dépanner le système et réinitialiser le variateur une fois le défaut corrigé.

### AVERTISSEMENT/ALARME 93, Pompe à sec

##### Cause

Une condition d’absence de débit dans le système alors que le variateur fonctionne à grande vitesse peut indiquer une pompe à sec. Le paramètre 22-26 Fonct.pompe à sec est réglé sur avertissement ou alarme.

##### Dépannage

- Dépanner le système.

- Réinitialiser le variateur une fois le défaut corrigé.

### AVERTISSEMENT/ALARME 94, Fin de courbe

##### Cause

Le retour est inférieur à la consigne. Cela peut indiquer une fuite dans le système. Le paramètre 22-50 Fonction fin de courbe est réglé sur avertissement ou alarme.

##### Dépannage

- Dépanner le système.

- Réinitialiser le variateur une fois le défaut corrigé.

### AVERTISSEMENT/ALARME 95, Broken Belt

##### Cause

Le couple est inférieur au niveau de couple défini pour une absence de charge indiquant une courroie cassée. Voir le groupe de paramètres 22-6* Broken Belt Detection.

##### Dépannage

- Réparer le système.

- Réinitialiser le variateur une fois le défaut corrigé.

### ALARME 99, Locked Rotor

##### Cause

Le rotor est verrouillé.

<span id="page-220"></span>

Pour 18–30 kW : Si la protection se déclenche plus de 10 fois, le reset automatique nécessite une opération manuelle pour supprimer l’alarme.

##### Dépannage

- S’assurer que le rotor peut fonctionner librement.

- Vérifier les réglages du groupe de paramètres 1-1* Motor Selection.

- Vérifier les réglages du groupe de paramètres 1-2* Motor Data.

### ALARME 101, Flow/pressure Info Missing

##### Cause

Tableau de pompe sans capteur absent ou erroné.

##### Dépannage

- Télécharger de nouveau le tableau de pompe sans capteur.

### ALARME 126, Motor Rotating

##### Cause

Haute tension FCEM.

##### Dépannage

- Arrêter le rotor du moteur PM.

### AVERTISSEMENT 127, Back EMF Too High

##### Cause

Cet avertissement s’applique uniquement aux moteurs PM. Lorsque la FCEM est supérieure à 90 % x Uinvmax (seuil de surtension) et ne revient pas à un niveau normal au bout de 5 s, cet avertissement apparaît. L’avertissement reste jusqu’à ce que la FCEM revienne à un niveau normal.

##### Dépannage

- Vérifier les réglages du groupe de paramètres 1-2* Motor Data.

### AVERTISSEMENT 159, Check Valve Failure

Lorsque le variateur n’est pas en marche, un clapet anti-retour cassé entraîne le fonctionnement du moteur en sens inverse.

##### Dépannage

- Dépanner le système.

- Réinitialiser le variateur une fois le défaut corrigé.

### AVERTISSEMENT 200, Fire Mode

##### Cause

Le mode incendie a été activé.

##### Dépannage

- L’avertissement s’efface lorsque le mode incendie est supprimé.

- Voir les données du mode incendie dans le journal des alarmes.

<span id="page-221"></span>

### AVERTISSEMENT 202, Hors lim.incendi

##### Cause

Le mode incendie a supprimé une ou plusieurs alarmes annulant la garantie.

##### Dépannage

- Effectuer un cycle de puissance sur l’unité pour supprimer l’avertissement.

- Voir les données du mode incendie dans le journal des alarmes.

### AVERTISSEMENT 203, Multi Motor Underload

##### Cause

Une condition de moteur manquant (courant < seuil de courant) est détectée.

**REMARQUE**

Cet avertissement apparaît uniquement lorsque la fonction de moteur manquant est activée via le paramètre 24-90 Missing Motor Function.

##### Dépannage

- Vérifier si un ou plusieurs moteurs sont manquants ou déconnectés.

- Vérifier si un ou plusieurs ventilateurs sont desserrés.

### AVERTISSEMENT 204, Multi Motor Overload

##### Cause

Une condition de rotor bloqué (courant > seuil de courant) est détectée.

**REMARQUE**

Cet avertissement n’apparaît que lorsque la fonction de rotor bloqué est activée via le paramètre 24-95 Locked Rotor Function.

##### Dépannage

- Vérifier si le rotor est bloqué.

- Vérifier si le ventilateur touche la protection.

### ALARME 250, New Spare Part

##### Cause

Échange de l’alimentation ou du mode de commutation.

##### Dépannage

- Contacter le fournisseur Danfoss local.

### ALARME 251, New Type Code

##### Cause

Le variateur a un nouveau code de type.

##### Dépannage

- Contacter le fournisseur Danfoss local.

<span id="page-222"></span>

## 5.6 Messages d’erreur du LCP

Les erreurs LCP ne sont ni des avertissements ni des alarmes. Ils n’affectent pas le fonctionnement du variateur. Un exemple d’erreur du LCP sur le LCP est présenté à l’Illustration 21.

0-**: Operation  /  Dis 1-**: Load and Motor Button disabled

**Illustration 21: Exemple d’erreur LCP**

**Tableau 27: Liste des erreurs LCP**

|**Code d’erreur LCP**|**Message d’erreur**|**Description**|
|---|---|---|
|Err 84|LCP comm. lost|La communication entre le LCP et le variateur est perdue.|
|Err 85|Key disabled|La touche du LCP est désactivée. L’une des touches du LCP a été désactivée dans<br>legroupe de paramètres 0-4* LCP Keypad.|
|Err 86|LCP copy failed|Échec de copie des données. Cette erreur se produit lorsque des données sont<br>copiées du variateur vers le LCP ou du LCP vers le variateur (paramètre 0-50 LCP<br>Copy).|
|Err 88|Data not compatible|Données LCP incompatibles. Cette erreur se produit lorsque des données sont en<br>cours de copie du LCP vers le variateur (paramètre 0-50 LCP Copy). Cela provient<br>généralement du déplacement des données entre un variateur et un LCP présen-<br>tant de grandes différences au niveau du logiciel.|
|Err 89|Read only|Paramètre en lecture seule. Une action est émise via le LCP pour écrire une valeur<br>dans un paramètre en lecture seule.|
|Err 90|Database busy|La base de données des paramètres du variateur est occupée.|
|Err 91|Parameter invalid|La valeur du paramètre saisie via le LCP n’est pas valide.|
|Err 92|Exceeds limits|La valeur du paramètre saisie via le LCP dépasse les limites.|
|Err 93|Motor is running|La copie LCP ne peut pas être réalisée lorsque le variateur est en fonctionnement.|
|Err 95|Not while running|Le paramètre ne peut pas être modifié tant que le variateur est en marche.|
|Err 96|Password rejected|Le mot de passe saisi via le LCP est incorrect.|

<span id="page-223"></span>
