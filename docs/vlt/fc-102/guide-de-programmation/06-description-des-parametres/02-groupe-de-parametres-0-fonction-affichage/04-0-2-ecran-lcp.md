# 6.2.4 0-2* Ecran LCP

Définir les variables affichées sur le LCP. Pour obtenir des informations sur la manière d’écrire des textes affichés, se reporter aux :

- Paramètre 0-37 Affich. texte 1.

- Paramètre 0-38 Affich. texte 2.

- Paramètre 0-39 Affich. texte 3.

### 0-20 Affich. ligne 1.1 petit

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner une variable à afficher sur la ligne 1, à gauche.

<span id="page-57"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun|Aucune valeur d’affichage sélectionnée.|
|[15]|Readout: actual setup||
|[17]|Active fire mode setup||
|[37]|Affich. texte 1|Permet d’écrire une chaîne de texte individuelle à afficher sur le<br>LCP ou à lire via la communication série.|
|[38]|Affich. texte 2|Permet d’écrire une chaîne de texte individuelle à afficher sur le<br>LCP ou à lire via la communication série.|
|[39]|Affich. texte 3|Permet d’écrire une chaîne de texte individuelle à afficher sur le<br>LCP ou à lire via la communication série.|
|[89]|Lecture date et heure|Indique la date et l’heure actuelles.|
|[953]|Mot d’avertissement PROFIBUS|Affiche les avertissements de communication PROFIBUS.|
|[1005]|Cptr lecture erreurs transmis.|Afficher le nombre d’erreurs de transmission de commande CAN<br>depuis la dernière mise sous tension.|
|[1006]|Cptr lecture erreurs reçues|Afficher le nombre d’erreurs de réception de commande CAN<br>depuis la dernière mise sous tension.|
|[1007]|Cptr lectures val.bus désact.|Indique le nombre de désactivations de bus depuis la dernière<br>mise sous tension.|
|[1013]|Avertis.par|Indique un mot d’avertissement spécifique à DeviceNet. Un bit<br>distinct est affecté à chaque avertissement.|
|[1115]|Mot avertis. LON||
|[1117]|Révision XIF||
|[1118]|Révision LonWorks||
|[1230]|Avertis.par|Affiche le mot d’état spécifique à EtherNet/IP.|
|[1397]|Alert Alarm Word|Afficher le mot d’alarme d’alerte en code hexadécimal.|
|[1398]|Alert Warning Word|Afficher le mot d’avertissement d’alerte en code hexadécimal.|
|[1399]|Alert Status Word|Afficher le mot d’état d’alerte en code hexadécimal.|
|[1500]|Heures mises ss tension|Afficher le nombre d’heures de fonctionnement du variateur. La<br>valeur est enregistrée à la mise hors tension du variateur.|
|[1501]|Heures fonction.|Afficher le nombre d’heures de fonctionnement du moteur.|
|[1502]|Compteur kWh|Afficher la puissance réseau consommée en kWh.|
|[1580]|Heures de fct du ventilateur|Afficher le nombre d’heures de fonctionnement de la ventilation<br>externe. La valeur est enregistrée à la mise hors tension du<br>variateur.|
|[1587]|kWh Counter Hires|Afficher la puissance consommée moyenne du moteur par<br>heure en kWh. Réinitialiser le compteur dans leparamètre 15-06<br>Reset comp. kWh. Les décimales sont réinitialisées à la mise sous<br>tension.|
|[1600]|Control Word|Afficher le mot de contrôle transmis par le variateur via le port de<br>communication série en code hexadécimal.|

<span id="page-58"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1601]|Réf. [unité]|Référence totale (somme des références digitales/analogiques/<br>prédéfinies/bus/gel réf. et des valeurs de rattrapage et de<br>ralentissement) dans l’unité sélectionnée.|
|[1602]|Référence %|Référence totale (somme des références digitales/analogiques/<br>prédéfinies/bus/gel réf. et des valeurs de rattrapage et de<br>ralentissement) en pourcentage.|
|[1603]|élargi|Mot d’état en cours.|
|[1605]|Valeur réelle princ. [%]|Afficher le mot à deux octets envoyé avec le mot d’état au maître<br>bus communiquant la valeur réelle principale.|
|[1609]|Lect.Paramétr|Afficher les lectures définies par l’utilisateur aux :<br>l<br>Paramètre 0-30 Unité lect. déf. par utilisateur<br>l<br>Paramètre 0-31 Val.min.lecture déf.par utilis.<br>l<br>Paramètre 0-32 Val.max. déf. par utilis.|
|[1610]|Puissance moteur [kW]|Puissance réelle absorbée par le moteur (en kW).|
|[1611]|Puissance moteur[CV]|Puissance réelle absorbée par le moteur (en CV).|
|[1612]|Tension moteur|Tension appliquée au moteur.|
|[1613]|Fréquence|Fréquence du moteur, c.-à-d. fréquence de sortie du variateur en<br>Hz.|
|[1614]|Courant du moteur|Courant de phase du moteur (valeur efficace).|
|[1615]|Fréquence [%]|Fréquence du moteur, c.-à-d. fréquence de sortie du variateur en<br>pourcentage.|
|[1616]|Couple [Nm]|Couple moteur réel en Nm.|
|[1617]|Vitesse moteur [tr/min]|Vitesse en tr/min (tours par minute), c.-à-d. la vitesse de l’arbre<br>moteur en boucle fermée.|
|[1618]|Thermique moteur|Charge thermique du moteur, calculée par la fonction ETR.|
|[1619]|Température du capteur KTY|Renvoie la température réelle sur un capteur de thermistance KTY/<br>Pt1000 intégré au moteur.|
|[1620]|Angle moteur|Afficher le décalage de l’angle du codeur/résolveur actuel par<br>rapport à la position d’indice. La plage de valeurs 0 à 65535<br>correspond à 0 à 2 x pi (radians).|
|[1621]|Torque [%] High Res.|La valeur affichée correspond au couple en % du couple nominal,<br>avec signe et une résolution de 0,1 %, appliqué à l’arbre moteur.|
|[1622]|Couple [%]|Charge du moteur en cours en pourcentage du couple moteur<br>nominal.|
|[1623]|Motor Shaft Power [kW]|Afficher la puissance appliquée à l’arbre moteur. Il s’agit d’une<br>estimation basée sur le couple de l’arbre moteur et la vitesse<br>du moteur. La vitesse du moteur est estimée, sauf en cas de<br>fonctionnement en boucle fermée de vitesse.|
|[1624]|Calibrated Stator Resistance|Affiche la résistance stator étalonnée.|
|[1626]|Puissance filtrée[kW]||
|[1627]|Puissance filtrée[CV]||
|[1630]|DC Link Voltage|Tension du bus CC dans le variateur.|

![](../../_img/p0058-02.png){width=701px}

<span id="page-59"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1631]|System Temp.|Afficher la mesure combinée (la plus élevée) de la température<br>interne du système.|
|[1632]|Puis.Frein. /s|Puissance de freinage instantanée transmise à une résistance de<br>freinage externe. Indiquée sous forme d’une valeur instantanée.|
|[1633]|Puis.Frein. /2 min|Puissance de freinage transmise à une résistance de freinage<br>externe. La puissance moyenne est constamment calculée pour<br>les 120 dernières secondes.|
|[1634]|Temp. radiateur|Température actuelle du radiateur du variateur. La limite de<br>désactivation est de 95 ±5 °C (203 ±9 °F) ; le rétablissement<br>intervient à 70 ±5 °C (158 ±9 °F).|
|[1635]|Thermique onduleur|Charge des onduleurs en pourcentage.|
|[1636]|InomVLT Inom VLT|Courant nominal de l’onduleur.|
|[1637]|ImaxVLT max VLT|Courant maximal de l’onduleur.|
|[1638]|Etat ctrl log avancé|État de l’événement exécuté par le contrôleur.|
|[1639]|Temp. carte ctrl.|Température de la carte de commande.|
|[1642]|Service Log Counter|Affiche le nombre de journaux enregistrés dans le fichier Service<br>Log.|
|[1643]|État actions tempo|Voir le_groupe de paramètres 23-0* Actions tempo_.|
|[1645]|Motor Phase U Current|Affiche le courant de phase moteur U.|
|[1646]|Motor Phase V Current|Affiche le courant de phase moteur V.|
|[1647]|Motor Phase W Current|Affiche le courant de phase moteur W.|
|[1648]|Speed. Ref. After Ramp [RPM]|Ce paramètre affiche la référence donnée au variateur après la<br>rampe de vitesse en tr/min.|
|[1650]|Réf.externe|Somme des références externes en pourcentage, c.-à-d. somme<br>des réf. analogiques/impulsionnelles/bus.|
|[1652]|Signal de retour [Unité]|Valeur de référence des entrées digitales programmées.|
|[1653]|Référence pot. dig.|Afficher la contribution du potentiomètre digital au signal de<br>retour de référence réel.|
|[1654]|Retour 1 [Unité]||
|[1655]|Retour 2 [Unité]||
|[1656]|Retour 3 [Unité]||
|[1658]|Sortie PID [%]||
|[1659]|Adjusted setpoint||
|[1660]|Entrée dig.|État du signal délivré par les 6 bornes digitales (18, 19, 27, 29,<br>32 et 33). Il existe 16 bits au total, mais seuls six d’entre eux sont<br>utilisés. L’entrée 18 correspond au bit le plus à gauche parmi les<br>bits utilisés. Signal faible = 0 ; signal haut = 1.|
|[1661]|Régl.commut.born.53|Réglage de la borne d’entrée 53. Courant = 0 ; tension = 1.|
|[1662]|Entrée ANA 53|Valeur réelle sur l’entrée 53 comme une valeur de référence ou de<br>|
|||protection.|
|[1663]|Régl.commut.born.54|Réglage de la borne d’entrée 54. Courant = 0 ; tension = 1.|

<span id="page-60"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1664]|Entrée ANA 54|Valeur réelle sur l’entrée 54 comme une valeur de référence ou de<br>protection.|
|[1665]|Sortie ANA 42 [ma]|Valeur réelle en mA sur la sortie 42 en mA. Utiliser leparamètre<br>6-50 S.born.42pour sélectionner la valeur à afficher.|
|[1666]|Sortie digitale [bin]|Valeur binaire de toutes les sorties digitales.|
|[1667]|Freq. Input #29 [Hz]|Valeur réelle de la fréquence appliquée sur la borne 29 comme<br>entrée impulsionnelle.|
|[1668]|Freq. Input #33 [Hz]|Valeur réelle de la fréquence appliquée sur la borne 33 comme<br>entrée impulsionnelle.|
|[1669]|Sortie impulsions 27 [Hz]|Valeur réelle des impulsions appliquées à la borne 27 en mode<br>sortie digitale.|
|[1670]|Sortie impulsions 29 [Hz]|Valeur réelle des impulsions appliquées à la borne 29 en mode<br>sortie digitale.|
|[1671]|Sortie relais [bin]|Afficher les réglages de tous les relais.|
|[1672]|Compteur A|Dépend de l’application (p. ex. contrôle SLC).|
|[1673]|Compteur B|Dépend de l’application (p. ex. contrôle SLC).|
|[1675]|Entrée ANA X30/11|Valeur réelle sur l’entrée X30/11 comme valeur de référence ou de<br>protection.|
|[1676]|Entrée ANA X30/12|Valeur réelle sur l’entrée X30/12 comme valeur de référence ou de<br>protection.|
|[1677]|Sortie ANA X30/8 [mA]|Valeur réelle en mA sur la sortie X30/8. Utiliser leparamètre 6-60<br>Sortie borne X30/8pour sélectionner la valeur à afficher.|
|[1678]|Sortie ANA X45/1 [mA]|Renvoie la valeur de sortie sur la borne.|
|[1679]|Sortie ANA X45/3 [mA]|Renvoie la valeur de sortie sur la borne.|
|[1680]|Mot ctrl.1 bus|Mot de contrôle (CTW) reçu du maître bus.|
|[1682]|Fieldbus REF 1|Valeur de référence principale envoyée avec le mot de contrôle<br>par le maître bus.|
|[1684]|Impulsion démarrage|Mot d’état élargi de l’option de communication du bus de terrain.|
|[1685]|Mot ctrl.1 port FC|Mot de contrôle (CTW) reçu du maître bus.|
|[1686]|Réf.1 port FC|Mot d’état (STW) envoyé au maître bus.|
|[1687]|Bus Readout Alarm/Warning|Afficher les numéros hexadécimaux d’alarme et d’avertissement<br>lisibles par l’homme tel qu’affichés dans le journal des alarmes.|
|[1690]|Mot d’alarme|Une ou plusieurs alarmes en code hexadécimal.|
|[1691]|Mot d’alarme 2|Une ou plusieurs alarmes en code hexadécimal.|
|[1692]|Mot avertis.|Un ou plusieurs avertissements en code hexadécimal.|
|[1693]|Mot d’avertissement 2|Un ou plusieurs avertissements en code hexadécimal.|
|[1694]|Ext. élargi|Un ou plusieurs états en code hexadécimal.|
|[1695]|Ext. élargi 2|Un ou plusieurs états en code hexadécimal.|

<span id="page-61"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1696]|Mot maintenance|Les bits reflètent l’état des événements de maintenance<br>préventive programmés dans le_groupe de paramètres 23-1*_<br>_Maintenance_.|
|[1697]|Alarm Word 3|Affiche le mot d’alarme 3 sous forme de valeur hexadécimale.|
|[1698]|Warning Word 3|Affiche le mot d’avertissement 3 sous forme de valeur<br>hexadécimale.|
|[1830]|Entrée ANA X42/1||
|[1831]|Entrée ANA X42/3||
|[1832]|Entrée ANA X42/5||
|[1833]|Entrée ANA X42/7||
|[1834]|Entrée ANA X42/9||
|[1835]|Entrée ANA X42/11||
|[1836]|Entrée ANA X48/2 [mA]||
|[1837]|Entrée temp.X48/4||
|[1838]|Entrée temp.X48/7||
|[1839]|Entrée t° X48/10||
|[1840]|Entrée ANA X49/1||
|[1841]|Entrée ANA X49/3||
|[1842]|Entrée ANA X49/5||
|[1843]|Sortie ANA X49/7||
|[1844]|Sortie ANA X49/9||
|[1845]|Sortie ANA X49/11||
|[1846]|Sortie digit. X49 [bin]||
|[1847]|Last warning|Ce paramètre affiche le dernier avertissement.|
|[1848]|Last warning count|Ce paramètre indique combien de fois le dernier avertissement a<br>été actif.|
|[1860]|Digital Input 2||
|[1870]|Mains Voltage|Afficher la mesure de la tension réseau.|
|[1871]|Mains Frequency|Afficher la mesure de la fréquence réseau.|
|[1872]|Mains Imbalance|Afficher le déséquilibre maximal mesuré pour les 3 mesures<br>réseau phase à phase.|
|[1873]|Worst Inrush|Identifie la précharge active qui produit les données indiquées<br>auparamètre 18-70 Mains Voltage, auparamètre 18-71 Mains<br>Frequency, auparamètre 18-72 Mains Imbalance, et auparamètre<br>18-75 Rectifier DC Volt. 1 = inrush 1, 2 = inrush 2, etc.|
|[1874]|Inrush Mode|Mode rapporté de chaque carte de précharge/inrush.<br>Valeurs : 0 = unknown, 1 = inrush, 2 = running.|
|||Indices : 0 = inrush 1, 1 = inrush 2, etc.|
|[1875]|Rectifier DC Volt.|Afficher la tension CC mesurée sur le module redresseur.|

![](../../_img/p0061-02.png){width=720px}

<span id="page-62"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1876]|Mains Voltage2|Afficher la mesure de la tension réseau.|
|||Indices : 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5<br>= inrush2 L1, 8 = inrush1 L2, etc.|
|[1877]|Mains Frequency2|Afficher la mesure de la fréquence réseau.|
|||Indices : 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5<br>= inrush2 L1, 8 = inrush1 L2, etc.|
|[1878]|Mains Imbalance2|Afficher le déséquilibre maximal mesuré pour les 3 mesures<br>réseau phase à phase.|
|||Indices : 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5<br>= inrush2 L1, 8 = inrush1 L2, etc.|
|[1879]|Rectifier DC Volt.2|Afficher la tension CC mesurée sur le module redresseur.|
|||Indices : 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5<br>= inrush2 L1, 8 = inrush1 L2, etc.|
|[2117]|Réf. ext. 1 [unité]||
|[2118]|Retour ext. 1 [unité]||
|[2119]|Sortie ext. 1 [%]||
|[2137]|Réf. ext. 2 [unité]||
|[2138]|Retour ext. 2 [unité]||
|[2139]|Sortie ext. 2 [%]||
|[2157]|Réf. ext. 3 [unité]||
|[2158]|Retour ext. 3 [unité]||
|[2159]|Sortie ext. [%]||
|[2230]|Puiss. sans débit||
|[2316]|Texte maintenance|Affichage de messages personnalisés pour l’élément et l’action de<br>maintenance.|
|[2580]|État cascade||
|[2581]|État pompes||
|[3110]|Mot état bipasse|Afficher l’état du bipasse en valeur hexadécimale.|
|[3111]|Heures fct bipasse|Afficher le nombre d’heures de fct du moteur en mode bipasse. Le<br>compteur peut être réinitialisé auparamètre 15-07 Reset compt.<br>heures de fonction. La valeur est enregistrée à la mise hors tension<br>du variateur.|
|[3126]|Capteur de pression 1||
|[3127]|Capteur de pression 2||
|[3128]|Capteur de pression 3||
|[3129]|Capteur de pression 4||
|[3130]|Pressure sens cmp state||
|[3131]|Pressure sens toggle||
|[3401]|Ecriture PCD 1 sur MCO||
|[3402]|Ecriture PCD 2 sur MCO||

![](../../_img/p0062-02.png){width=701px}

<span id="page-63"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[3403]|Ecriture PCD 3 sur MCO||
|[3404]|Ecriture PCD 4 sur MCO||
|[3405]|Ecriture PCD 5 sur MCO||
|[3406]|Ecriture PCD 6 sur MCO||
|[3407]|Ecriture PCD 7 sur MCO||
|[3408]|Ecriture PCD 8 sur MCO||
|[3409]|Ecriture PCD 9 sur MCO||
|[3410]|Ecriture PCD 10 sur MCO||
|[3421]|Lecture PCD 1 de MCO||
|[3422]|Lecture PCD 2 de MCO||
|[3423]|Lecture MCO par PCD 3||
|[3424]|Lecture MCO par PCD 4||
|[3425]|Lecture MCO par PCD 5||
|[3426]|Lecture MCO par PCD 6||
|[3427]|Lecture MCO par PCD 7||
|[3428]|Lecture MCO par PCD 8||
|[3429]|Lecture MCO par PCD 9||
|[3430]|Lecture MCO par PCD 10||
|[4521]|État||
|[4522]|Progress||
|[4523]|Baseline Failure||
|[4590]|Stator [%]||
|[4591]|Load [%]||
|[4592]|Sensor 1 [%]||
|[4593]|Sensor 1 [unit]||
|[4594]|Sensor 2 [%]||
|[4595]|Sensor 2 [unit]||
|[4596]|Sensor 3 [%]||
|[4597]|Sensor 3 [unit]||
|[4598]|Sensor 4 [%]||
|[4599]|Sensor 4 [unit]||

### 0-21 Affich. ligne 1.2 petit

Les options sont identiques à celles énumérées pour le paramètre 0-20 Affich. ligne 1.1 petit. Sélectionner une variable à afficher sur la ligne 1, au milieu.

<span id="page-64"></span>

### 0-22 Affich. ligne 1.3 petit

Les options sont identiques à celles énumérées pour le paramètre 0-20 Affich. ligne 1.1 petit. Sélectionner une variable à afficher sur la ligne 1, à droite.

### 0-23 Affich. ligne 2 grand

Les options sont identiques à celles énumérées pour le paramètre 0-20 Affich. ligne 1.1 petit. Sélectionner une variable à afficher sur la ligne 2.

### 0-24 Affich. ligne 3 grand

Les options sont identiques à celles énumérées pour le paramètre 0-20 Affich. ligne 1.1 petit. Sélectionner une variable à afficher sur la ligne 3.

### 0-25 Mon menu personnel

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 9999, tableau [20]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Définir jusqu’à 50 paramètres qui apparaîtront dans _Q1 Menu personnel_ accessible via la touche [Quick Menu] sur le LCP. Les paramètres sont affichés dans _Q1 Personal Menu_ selon l’ordre programmé dans ce paramètre de tableau. Supprimer des paramètres en réglant la valeur sur 0000. Par exemple, cela peut être utilisé pour offrir un accès simple et rapide à 50 paramètres maximum, devant être modifiés régulièrement (pour des raisons de maintenance de l’installation p. ex.).
