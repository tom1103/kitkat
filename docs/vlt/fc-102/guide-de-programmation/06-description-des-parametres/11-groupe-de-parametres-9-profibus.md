# 6.11 Groupe de paramètres 9- PROFIBUS

#### 9-00 Pt de cons.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre reçoit une référence cyclique d’un maître de classe 2. Si la priorité de contrôle est réglée sur maître de classe 2, la réf. pour le variateur est extraite de ce paramètre et la réf. cyclique est ignorée.

#### 9-07 Valeur réelle

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Ce paramètre fournit la valeur réelle principale (MAV) du maître de classe 2. Il est valide si la priorité de contrôle est réglée sur maître de classe 2.

#### 9-15 Config. écriture PCD

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [200]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner les paramètres à attribuer aux PCD 3-10 des télégrammes. Le nombre de PCD disponibles dépend du type de télégramme. Les valeurs des PCD 3 à 10 sont écrites sur les paramètres sélectionnés sous forme de données. Pour les télégrammes PROFIBUS standard, voir le paramètre 9-22 Sélection Télégramme.

<span id="page-246"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[302]|Référence minimale||
|[303]|Référence maximale||
|[311]|Fréq.Jog. [Hz]||
|[319]|Fréq.Jog. [tr/min]||
|[341]|Temps d’accél. rampe 1||
|[342]|Temps décél. rampe 1||
|[351]|Temps d’accél. rampe 2||
|[352]|Temps décél. rampe 2||
|[380]|Tps rampe Jog.||
|[381]|Temps rampe arrêt rapide||
|[411]|Vit. mot., limite infér. [tr/min]||
|[412]|Vitesse moteur limite basse [Hz]||
|[413]|Vit.mot., limite supér. [tr/min]||
|[414]|Vitesse moteur limite haute [Hz]||
|[416]|Mode moteur limite couple||
|[417]|Mode générateur limite couple||
|[553]|Val.ret./Réf.haut.born.29||
|[558]|Val.ret./Réf.haut.born.33||
|[590]|Ctrl bus sortie dig.&relais||
|[593]|Ctrl par bus sortie impulsions 27||
|[595]|Ctrl par bus sortie impulsions 29||
|[597]|Ctrl bus sortie impuls.X30/6||
|[615]|Val.ret./Réf.haut.born.53||
|[625]|Val.ret./Réf.haut.born.54||
|[653]|Ctrl bus sortie born. 42||
|[663]|Ctrl par bus sortie borne X30/8||
|[673]|Ctrl par bus sortie borne X45/1||
|[683]|Ctrl par bus sortie borne X45/3||
|[890]|Vitesse Bus Jog 1||
|[891]|Vitesse Bus Jog 2||
|[894]|Retour du bus 1||
|[895]|Retour du bus 2||
|[896]|Retour bus 3||
|[1680]|Mot ctrl.1 bus||
|[1682]|Fieldbus REF 1||

<span id="page-247"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1685]|Mot ctrl.1 port FC||
|[1686]|Réf.1 port FC||

#### 9-18 Adresse station

|Valeur par défaut :|126|Type de paramètre :|Plage, 1 à dépend de la taille|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Saisir l’adresse de la station dans ce paramètre ou bien sur un commutateur. Pour ajuster l’adresse de la station dans ce paramètre, régler le commutateur sur 126 ou 127 (c.-à-d. tous les commutateurs sont réglés sur ON). Sinon, ce paramètre affiche le réglage réel du commutateur.

#### 9-22 Sélection Télégramme

|Valeur par défaut :|[100] Aucun|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner une configuration de télégramme PROFIBUS standard pour le variateur comme alternative aux télégrammes librement configurables dans le paramètre 9-15 Config. écriture PCD et le paramètre 9-16 Config. lecture PCD.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1]|Télégr. standard 1||
|[100]*|Aucun||
|[101]|PPO 1||
|[102]|PPO 2||
|[103]|PPO 3||
|[104]|PPO 4||
|[105]|PPO 5||
|[106]|PPO 6||
|[107]|PPO 7||
|[108]|PPO 8||
|[109]|PPO 9||

#### 9-23 Signaux pour PAR

|Valeur par défaut :|[0] Aucun|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-248"></span>

Ce paramètre contient une liste de signaux pouvant être sélectionnés au paramètre 9-15 Config. écriture PCD et au paramètre 9-16 Config. lecture PCD.

|**Option**|**Nom**<br>**Description**|
|---|---|
|[0]*|Aucun|
|[15]|Readout: actual setup|
|[302]|Référence minimale|
|[303]|Référence maximale|
|[311]|Fréq.Jog. [Hz]|
|[319]|Fréq.Jog. [tr/min]|
|[341]|Temps d’accél. rampe 1|
|[342]|Temps décél. rampe 1|
|[351]|Temps d’accél. rampe 2|
|[352]|Temps décél. rampe 2|
|[380]|Jog/homing ramp time jog ramp time|
|[381]|Temps rampe arrêt rapide|
|[411]|Vit. mot., limite infér. [tr/min]|
|[412]|Vitesse moteur limite basse [Hz]|
|[413]|Vit.mot., limite supér. [tr/min]|
|[414]|Vitesse moteur limite haute [Hz]|
|[416]|Mode moteur limite couple|
|[417]|Mode générateur limite couple|
|[553]|Val.ret./Réf.haut.born.29|
|[558]|Val.ret./Réf.haut.born.33|
|[590]|Ctrl bus sortie dig.&relais|
|[593]|Ctrl par bus sortie impulsions 27|
|[595]|Ctrl par bus sortie impulsions 29|
|[597]|Ctrl bus sortie impuls.X30/6|
|[615]|Val.ret./Réf.haut.born.53|
|[625]|Val.ret./Réf.haut.born.54|
|[653]|Ctrl bus sortie born. 42|
|[663]|Ctrl par bus sortie borne X30/8|
|[673]|Ctrl par bus sortie borne X45/1|
|[683]|Ctrl par bus sortie borne X45/3|
|[890]|Vitesse Bus Jog 1|
|[891]|Vitesse Bus Jog 2|
|[894]|Retour du bus 1|
|[895]|Retour du bus 2|
|[896]|Retour bus 3|

![](../_img/p0248-03.png){width=701px}

<span id="page-249"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1397]|Alert alarm word||
|[1398]|Alert warning word||
|[1399]|Alert status word||
|[1500]|Heures mises ss tension||
|[1501]|Heures fonction.||
|[1502]|Compteur kWh||
|[1600]|Mot de contrôle||
|[1601]|Réf. [unité]||
|[1602]|Référence %||
|[1603]|Mot d’état||
|[1605]|Valeur réelle princ. [%]||
|[1609]|Lect.paramétr.||
|[1610]|Puissance moteur [kW]||
|[1611]|Puissance moteur[CV]||
|[1612]|Tension du moteur||
|[1613]|Fréquence||
|[1614]|Courant du moteur||
|[1615]|Fréquence [%]||
|[1616]|Couple [Nm]||
|[1617]|Vitesse moteur [tr/min]||
|[1618]|Thermique moteur||
|[1619]|Température du capteur KTY||
|[1620]|Angle moteur||
|[1622]|Couple [%]||
|[1623]|Motor Shaft Power [kW]||
|[1624]|Calibrated stator resistance||
|[1626]|Puissance filtrée[kW]||
|[1627]|Puissance filtrée[CV]||
|[1630]|Tension DC bus||
|[1632]|Puis.Frein. /s||
|[1633]|Puis.Frein. /2 min||
|[1634]|Temp. radiateur||
|[1635]|Thermique onduleur||
|[1638]|Etat ctrl log avancé||
|[1639]|Temp. carte ctrl.||
|[1642]|Service log counter||
|[1645]|Motor phase U current||

<span id="page-250"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1646]|Motor phase V current||
|[1647]|Motor phase W current||
|[1648]|Speed ref. after ramp [RPM]||
|[1650]|Réf.externe||
|[1652]|Signal de retour [Unité]||
|[1653]|Référence pot. dig.||
|[1654]|Retour 1 [Unité]||
|[1655]|Retour 2 [Unité]||
|[1656]|Retour 3 [Unité]||
|[1660]|Entrée dig.||
|[1661]|Régl.commut.born.53||
|[1662]|Entrée ANA 53||
|[1663]|Régl.commut.born.54||
|[1664]|Entrée ANA 54||
|[1665]|Sortie ANA 42 [mA]||
|[1666]|Sortie digitale [bin]||
|[1667]|Freq. input #29 [Hz]||
|[1668]|Freq. input #33 [Hz]||
|[1669]|Sortie impulsions 27 [Hz]||
|[1670]|Sortie impulsions 29 [Hz]||
|[1671]|Sortie relais [bin]||
|[1672]|Compteur A||
|[1673]|Compteur B||
|[1675]|Entrée ANA X30/11||
|[1676]|Entrée ANA X30/12||
|[1677]|Sortie ANA X30/8 [mA]||
|[1678]|Sortie ANA X45/1 [mA]||
|[1679]|Sortie ANA X45/3 [mA]||
|[1680]|Mot ctrl.1 bus||
|[1682]|Fieldbus REF 1||
|[1684]|Impulsion démarrage||
|[1685]|Mot ctrl.1 port FC||
|[1686]|Réf.1 port FC||
|[1687]|Bus readout alarm/warning||
|[1690]|Mot d’alarme||
|[1691]|Mot d’alarme 2||
|[1692]|Mot d’alarme||

<span id="page-251"></span>

|**Option**|**Nom**<br>**Description**|
|---|---|
|[1693]|Mot d’alarme 2|
|[1694]|Mot état élargi|
|[1695]|Mot état élargi 2|
|[1696]|Mot maintenance|
|[1697]|Mot d’alarme 3|
|[1698]|Warning word 3|
|[1830]|Entrée ANA X42/1|
|[1831]|Entrée ANA X42/3|
|[1832]|Entrée ANA X42/5|
|[1833]|Sortie ANA X42/7 [V]|
|[1834]|Sortie ANA X42/9 [V]|
|[1835]|Sortie ANA X42/11 [V]|
|[1836]|Entrée ANA X48/2 [mA]|
|[1837]|Entrée temp.X48/4|
|[1838]|Entrée temp.X48/7|
|[1839]|Entrée t° X48/10|
|[1840]|Entrée ANA X49/1|
|[1841]|Entrée ANA X49/3|
|[1842]|Entrée ANA X49/5|
|[1843]|Sortie ANA X49/7|
|[1844]|Sortie ANA X49/9|
|[1845]|Sortie ANA X49/11|
|[1846]|Sortie digit. X49 [bin]|
|[1847]|Last warning|
|[1848]|Last warning count|
|[1850]|Affichage ss capt. [unité]|
|[1860]|Digital input 2|
|[1867]|Alarm word 4|
|[1868]|Warning word 4|
|[2013]|Réf./retour minimum|
|[2014]|Réf./retour maximum|
|[2021]|Consigne 1|
|[2022]|Consigne 2|
|[2023]|Consigne 3|
|[2643]|Ctrl par bus sortie borne X42/7|
|[2653]|Ctrl par bus sortie borne X42/9|
|[2663]|Ctrl par bus sortie borne X42/11|

<span id="page-252"></span>

|**Option**|**Nom**<br>**Description**|
|---|---|
|[3126]|Capteur de pression 1|
|[3127]|Capteur de pression 2|
|[3128]|Capteur de pression 3|
|[3129]|Capteur de pression 4|
|[3130]|Press sens cmp state|
|[3136]|Bus feedback pressure 1|
|[3137]|Bus feedback pressure 2|
|[3138]|Bus feedback pressure 3|
|[3139]|Bus feedback pressure 4|
|[3151]|Pressure warning w2|
|[3159]|Current specific fan power|
|[3163]|Nominal pressure sensor 1|
|[3164]|Nominal pressure sensor 2|
|[3165]|Nominal pressure sensor 3|
|[3166]|Nominal pressure sensor 4|
|[3172]|Differential energy cost|
|[3173]|Differential kWh cost|
|[3175]|Differential energy cost per day|
|[3178]|Energy running hours|
|[3180]|Filter running hours|
|[3401]|Ecriture PCD 1 sur MCO|
|[3402]|Ecriture PCD 2 sur MCO|
|[3403]|Ecriture PCD 3 sur MCO|
|[3404]|Ecriture PCD 4 sur MCO|
|[3405]|Ecriture PCD 5 sur MCO|
|[3406]|Ecriture PCD 6 sur MCO|
|[3407]|Ecriture PCD 7 sur MCO|
|[3408]|Ecriture PCD 8 sur MCO|
|[3409]|Ecriture PCD 9 sur MCO|
|[3410]|Ecriture PCD 10 sur MCO|
|[3421]|Lecture MCO par PCD 1|
|[3422]|Lecture MCO par PCD 2|
|[3423]|Lecture MCO par PCD 3|
|[3424]|Lecture MCO par PCD 4|
|[3425]|Lecture MCO par PCD 5|
|[3426]|Lecture MCO par PCD 6|
|[3427]|Lecture MCO par PCD 7|

<span id="page-253"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[3428]|Lecture MCO par PCD 8||
|[3429]|Lecture MCO par PCD 9||
|[3430]|Lecture MCO par PCD 10||
|[3644]|Ctrl par bus sortie borne X49/7||
|[3654]|Ctrl par bus sortie borne X49/9||
|[3664]|Ctrl par bus sortie borne X49/11||
|[4520]|Type||
|[4521]|État||
|[4523]|Baseline failure||
|[4590]|Stator [%]||
|[4591]|Load [%]||
|[4592]|Sensor 1 [%]||
|[4593]|Sensor 1 [unit]||
|[4594]|Sensor 2 [%]||
|[4595]|Sensor 3 [unit]||
|[4596]|Sensor 3 [%]||
|[4597]|Sensor 3 [unit]||
|[4598]|Sensor 4 [%]||
|[4599]|Sensor 4 [unit]||

#### 9-27 Edition param.

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Les paramètres peuvent être modifiés via :

l PROFIBUS

l L’interface RS485 standard

l LCP

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]|Désactivé|||
|[1]*<br>-28 CTRL process|Activé|||
|Valeur par défaut :|[1] Maître cycl.activé|Type de paramètre :|Option|
|Process :|2 process|Indice de conversion :|–|

#### 9-28 CTRL process

<span id="page-254"></span>

|Type de données :<br>Uint8|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

Le contrôle de process (définition du mot de contrôle, de la référence de vitesse et des données de process) est possible soit via PROFIBUS, soit via le bus standard, mais pas via les deux en même temps. La commande locale reste possible via le LCP. Le contrôle de process est possible via les bornes ou le bus de terrain en fonction des réglages du paramètre 8-50 Sélect.roue libre au paramètre 8-56 Sélect. réf. par défaut.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactiver||
|[1]*|Maître cycl.activé||

#### 9-44 Compt. message déf.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Indique le nombre d’événements de défaut actuellement enregistrés au paramètre 9-45 Code déf.. Capacité du tampon = 8 éléments d’erreur max. Le tampon et le compteur sont mis à 0 par un reset ou une mise sous tension.

#### 9-45 Code déf.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0 N/A|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce tampon contient le mot d’alarme de toutes les alarmes et de tous les avertissements survenus depuis le dernier reset ou la dernière mise sous tension. Capacité du tampon = 8 éléments d’erreur max.

#### 9-47 N° déf.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0 N/A|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Ce tampon contient le mot d’alarme de toutes les alarmes et de tous les avertissements survenus depuis le dernier reset ou la dernière mise sous tension. Capacité du tampon = 8 éléments d’erreur max.

#### 9-52 Compt. situation déf.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 1000|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

<span id="page-255"></span>

Affiche le nombre d’événements de défaut survenus depuis le dernier reset ou la dernière mise sous tension.

#### 9-53 Mot d’avertissement profibus.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|V2|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre affiche les avertissements de communication PROFIBUS.

**Tableau 35: Mot d’avertissement PROFIBUS**

|**Bit**|**Description**|
|---|---|
|0|La connexion avec le maître DP n’est pas OK.|
|1|Inutilisé.|
|2|Le FDL (couche de liaison de données du bus de terrain) n’est pas<br>OK.|
|3|Ordre d’effacement de données reçu.|
|4|Valeur réelle non actualisée.|
|5|Recherche de la vitesse de transmission|
|6|Le PROFIBUS ASIC ne transmet pas.|
|7|Initialisation incorrecte du PROFIBUS.|
|8|Le variateur s’arrête.|
|9|Erreur CAN interne.|
|10|Données de configuration erronées en provenance du PLC|
|11|ID incorrecte transmise par le PLC|
|12|Une erreur interne s’est produite.|
|13|Non configuré.|
|14|Temporisation active.|
|15|Avertissement 34, Fieldbus Fault is active.|

#### 9-63 Vit. Trans. réelle

|Valeur par défaut :|[255] Pas vit. trans. trouv.|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre affiche la vitesse de transmission réelle du PROFIBUS. Le maître PROFIBUS règle automatiquement la vitesse de transmission.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|9,6 kbit/s||
|[1]|19,2 kbit/s||

![](../_img/p0255-11.png){width=720px}

<span id="page-256"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[2]|93,75 kbit/s||
|[3]|187,5 kbit/s||
|[4]|500 kbit/s||
|[6]|1500 kbit/s||
|[7]|3000 kbit/s||
|[8]|6000 kbit/s||
|[9]|12000 kbit/s||
|[10]|31,25 kbit/s||
|[11]|45,45 kbit/s||
|[255]*|Pas vit. trans. trouv.||

#### 9-64 Identific. dispositif

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre n’est pas visible par le biais du panneau de commande.

Paramètre d’identification du dispositif. Le type de données est tableau [n] unsigned16. L’attribution des premiers sous-indices est définie et représentée dans le tableau suivant.

|**Indice**|**Contenu**|**Valeur**|
|---|---|---|
|[0]|Fabricant|128 (pour )|
|[1]|Device type|1|
|[2]|Version|xxyy|
|[3]|Firmware date year|aaaa|
|[4]|Firmware date month|jjmm|
|[5]|No. of axes|Variable|
|[6]|Vendor specific: PB version|xxyy|
|[7]|Vendor specific: Database version|xxyy|
|[8]|Vendor specific: Version AOC|xxyy|
|[9]|Vendor specific: Version MOC|xxyy|

#### 9-65 N° profil

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

<span id="page-257"></span>

Type de données : OctStr[2] Changement pendant Vrai l’exploitation :

**REMARQUE**

Ce paramètre n’est pas visible par le biais du panneau de commande.

Ce paramètre contient l’identification de profil. L’octet 1 contient le numéro de profil. L’octet 2 contient le numéro de profil.

#### 9-67 Mot de Contrôle 1

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|V2|Changement pendant|Faux|
|||l’exploitation :||

Ce paramètre accepte le mot de contrôle d’un maître de classe 2 au même format que le PCD 1.

#### 9-68 Mot d’Etat 1

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|V2|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre fournit le mot d’état pour un maître de classe 2 dans le même format que le PCD 2.

#### 9-70 Programming Set-up

|Valeur par défaut :|[9] Active set-up 1|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner process à programmer pendant fct.

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]|Process usine|||
|[1]|Proc.1|||
|[2]|Proc.2|||
|[3]|Proc.3|||
|[4]|Proc.4|||
|[9]*<br>-71 Sauv.Données|Process actuel<br>Profibus|||
|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|Process :|Tous les process|Indice de conversion :|–|

#### 9-71 Sauv.Données Profibus

![](../_img/p0257-16.png){width=720px}

<span id="page-258"></span>

|Type de données :<br>Uint8|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Les valeurs de paramètres modifiées via RS485 ne sont pas automatiquement stockées dans une mémoire non volatile. Utiliser ce paramètre pour activer une fonction qui stocke toutes les valeurs de paramètres dans la mémoire non volatile EEPROM pour conserver, à la mise hors tension, les valeurs de paramètres modifiées.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Stock.tous les proc.||
|[2]|Stock.tous les proc.||

#### 9-72 Reset Var.Profibus

|Valeur par défaut :|[0] Aucune action|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

**REMARQUE**

Réinitialise l’option VLT® PROFIBUS DP-V1 MCA 101 uniquement.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Aucune action||
|[1]|Res.rem.ss tens||
|[3]|Reset option comm.||

#### 9-80 Paramètres définis (1)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

#### 9-81 Paramètres définis (2)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

<span id="page-259"></span>

#### 9-82 Paramètres définis (3)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

#### 9-83 Paramètres définis (4)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

#### 9-84 Paramètres définis (5)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

#### 9-85 Defined Parameters (6)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre affiche une liste de tous les paramètres définis dans le variateur disponibles pour PROFIBUS.

#### 9-90 Paramètres modifiés (1)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre affiche une liste de tous les paramètres du variateur s’écartant du réglage par défaut.

#### 9-91 Paramètres modifiés (2)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

<span id="page-260"></span>

|Type de données :<br>Uint16|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

Ce paramètre affiche une liste de tous les paramètres du variateur s’écartant du réglage par défaut.

#### 9-92 Paramètres modifiés (3)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Changement|Faux|||
|pendant||||
|l’exploitation :||||

Ce paramètre affiche une liste de tous les paramètres du variateur s’écartant du réglage par défaut.

#### 9-93 Paramètres modifiés (4)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre affiche une liste de tous les paramètres du variateur s’écartant du réglage par défaut.

#### 9-94 Paramètres modifiés (5)

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [116]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre affiche une liste de tous les paramètres du variateur s’écartant du réglage par défaut.

#### 9-99 Compteur révision Profibus

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Lecture compteur révision
