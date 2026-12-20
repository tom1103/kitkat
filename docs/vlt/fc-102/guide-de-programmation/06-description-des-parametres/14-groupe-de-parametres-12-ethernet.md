# 6.14 Groupe de paramètres 12- Ethernet

## 6.14.1 12-0* Réglages IP

#### 12-00 Attribution adresse IP

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Changement pendant l’exploitation : Vrai|||
|Uint8||||

Sélectionner la méthode d’attribution de l’adresse IP.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Manuel|Régler l’adresse IP auparamètre 12-01 Adresse IP.|
|[1]|DHCP|Attribuer l’adresse IP via le serveur DHCP.|
|[2]|BOOTP|Attribuer l’adresse IP via le serveur BOOTP.|
|[3]|Désactiver||
|[10]|DCP|Attribuer l’adresse IP via le serveur DCP.|
|[20]|From node ID||

#### 12-01 Adresse IP

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|OctStr[4]|Changement pendant|Vrai|
|||l’exploitation :||

Configurer l’adresse IP de l’option. Lecture seule si le paramètre 12-00 Attribution adresse IP est réglé sur [1] DHCP, [2] BOOTP ou via les commutateurs DIP.

#### 12-02 Masque sous-réseau

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|OctStr[4]|Changement pendant|Vrai|
|||l’exploitation :||

Configurer le masque sous-réseau IP de l’option. Lecture seule si le paramètre 12-00 Attribution adresse IP est réglé sur [1] DHCP ou [2] BOOTP.

#### 12-03 Passerelle par défaut

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|OctStr[4]|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-275"></span>

Configure la passerelle IP par défaut de l’option. Lecture seule si le paramètre 12-00 Attribution adresse IP est réglé sur [1] DHCP ou [2] BOOTP. Dans un réseau non routé, cette adresse est réglée sur l’adresse IP du dispositif d’E/S.

#### 12-04 Serveur DHCP

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 2147483647|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|OctStr[4]|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Un cycle de puissance est nécessaire après le réglage manuel des paramètres IP.

Ce paramètre est en lecture seule. Il affiche l’adresse IP du serveur DHCP ou BOOTP trouvé.

#### 12-05 Bail expire

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, dépend de la taille|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeDifferenceWithDateIndication|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre est en lecture seule. Il affiche le temps de bail pour l’adresse IP actuelle attribuée par DHCP.

#### 12-06 Serveurs nom

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295, tableau<br>[2]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|OctStr[4]|Changement pendant<br>l’exploitation :|Vrai|

Adresses IP des serveurs de noms de domaine. Peut être automatiquement attribué si DHCP est utilisé.

#### 12-07 Nom de domaine

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 48|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[48]|Changement pendant<br>l’exploitation :|Vrai|

Nom de domaine du réseau rattaché. Peut être automatiquement attribué si le réseau DHCP est utilisé.

#### 12-08 Nom d’hôte

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 48|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[48]|Changement pendant|Vrai|
|||l’exploitation :||

![](../_img/p0275-18.png){width=720px}

<span id="page-276"></span>

**REMARQUE**

L’écran du variateur affiche uniquement les 19 premiers caractères, mais les autres caractères sont enregistrés dans le variateur.

Nom (donné) logique de l’option.

#### 12-09 Adresse physique

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 17|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|VisStr[17]|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre est en lecture seule. Il affiche l’adresse physique (MAC) de l’option.

## 6.14.2 12-1* Paramètres lien Ethernet

#### 12-10 État lien

|Valeur par défaut :|[0] Pas de lien|Type de paramètre :|Option, tableau [2]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre est en lecture seule. Il affiche l’état du lien des ports Ethernet. L’indice [0] est utilisé pour le port 1, et l’indice [1] est utilisé pour le port 2. Pour EtherCAT, l’indice [0] correspond au port d’entrée et l’indice [1] au port de sortie.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de lien||
|[1]|Lien||

#### 12-11 Durée lien

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [2]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeDifferenceWithDateIndication|Changement pendant<br>l’exploitation :|Vrai|

Affiche la durée du lien actuel sur chaque port en jj:hh:mm:ss.

#### 12-12 Négociation auto

|Valeur par défaut :|[1] Actif|Type de paramètre :|Option, tableau [2]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Configure la négociation auto des paramètres de la liaison Ethernet pour chaque port : actif ou inactif. La vitesse de lien et le lien duplex peuvent être configurés au paramètre 12-13 Vitesse lien et au paramètre 12-14 Lien duplex.

<span id="page-277"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Inactif||
|[1]*|Actif||

#### 12-13 Vitesse lien

|Valeur par défaut :|[0] Aucun|Type de paramètre :|Option, tableau [2]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Force la vitesse de lien pour chaque port sur 10 ou 100 Mbps. Si le paramètre 12-12 Négociation auto est réglé sur [0] On, ce paramètre est en lecture seule et affiche la vitesse de lien réelle. Si aucun lien n’est présent, Aucun s’affiche.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Aucun||
|[1]|10 Mbps||
|[2]|100 Mbps||

#### 12-14 Lien duplex

|Valeur par défaut :|[1] Duplex intégral|Type de paramètre :|Option, tableau [2]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Force le duplex pour chaque port sur Duplex intégral/semi-duplex. Si le paramètre 12-12 Négociation auto est réglé sur [1] Actif, ce paramètre est en lecture seule.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Semi-duplex||
|[1]*|Duplex intégral||

#### 12-18 Supervisor MAC

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 2147483647, tableau<br>[2]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|OctStr[6]|Changement pendant<br>l’exploitation :|Vrai|

Adresses MAC des superviseurs actuellement actifs.

#### 12-19 Supervisor IP Addr.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 2147483647, tableau<br>[2]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|

<span id="page-278"></span>

|Type de données :|OctStr[4]|Changement pendant|Vrai|
|---|---|---|---|
|||l’exploitation :||

Adresses IP des superviseurs actuellement actifs.

## 6.14.3 12-2* Données de process

#### 12-20 Instance de ctrl

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 255|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre est en lecture seule. Il indique la liaison avec le maître.

- Sur EtherNET/IP : Si aucune connexion CIP n’est présente, Aucun s’affiche.

- Sur EtherCAT : Si aucune connexion n’est active, Aucun s’affiche, ou le PDO actif est indiqué.

#### 12-21 Proc./Ecrit.config.données

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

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
|[380]|Jog/homing ramp time jog ramp time||
|[381]|Temps rampe arrêt rapide||
|[411]|Vit. mot., limite infér. [tr/min]||
|[412]|Vitesse moteur limite basse [Hz]||
|[413]|Vit.mot., limite supér. [tr/min]||
|[414]|Vitesse moteur limite haute [Hz]||
|[416]|Mode moteur limite couple||
|[417]|Mode générateur limite couple||

![](../_img/p0278-12.png){width=701px}

<span id="page-279"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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
|[1685]|Mot ctrl.1 port FC||
|[1686]|Réf.1 port FC||

#### 12-22 Proc./Lect.config.données

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Option, tableau [20]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|
|**Option**|**Nom**|**Description**||
|[0]|Aucun|||
|[15]|Readout: actual setup|||
|[894]|Retour du bus 1|||
|[895]|Retour du bus 2|||
|[896]|Retour bus 3|||
|[1397]|Alert alarm word|||
|[1398]|Alert warning word|||
|[1399]|Alert status word|||

![](../_img/p0279-04.png){width=720px}

<span id="page-280"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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
|[1644]|Speed error [RPM]||
|[1645]|Motor phase U current||
|[1646]|Motor phase V current||
|[1647]|Motor phase W current||

<span id="page-281"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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
|[1684]|Impulsion démarrage||
|[1685]|Mot ctrl.1 port FC||
|[1687]|Bus readout alarm/warning||
|[1690]|Mot d’alarme||
|[1691]|Mot d’alarme 2||
|[1692]|Mot d’alarme||
|[1693]|Mot d’alarme 2||
|[1694]|Mot état élargi||
|[1695]|Mot état élargi 2||
|[1696]|Mot maintenance||
|[1697]|Mot d’alarme 3||

<span id="page-282"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1698]|Warning word 3||
|[1830]|Entrée ANA X42/1||
|[1831]|Entrée ANA X42/3||
|[1832]|Entrée ANA X42/5||
|[1833]|Sortie ANA X42/7 [V]||
|[1834]|Sortie ANA X42/9 [V]||
|[1835]|Sortie ANA X42/11 [V]||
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
|[1847]|Last warning||
|[1848]|Last warning count||
|[1850]|Affichage ss capt. [unité]||
|[1860]|Digital input 2||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||

#### 12-27 Maître principal

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967295, tableau<br>[2]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|OctStr[4]|Changement pendant<br>l’exploitation :|Vrai|

Contient les adresses IP valides pour les maîtres autorisés à contrôler cet esclave. Si les deux indices sont réglés sur 0.0.0.0, tous les maîtres ont accès.

#### 12-28 Stock.val.données

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|

<span id="page-283"></span>

|Type de données :<br>Uint8|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

Ce paramètre active une fonction qui enregistre toutes les valeurs de paramètre dans la mémoire non volatile (EEPROM) pour conserver les valeurs de paramètre à la mise hors tension. Le paramètre revient à [0] Inactif.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Stock.tous les proc.||
|[2]|Stock.tous les proc.||
|12-29 Toujour|s stocker||

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Active une fonction qui enregistre toujours les données de paramètre reçues dans la mémoire non volatile (EEPROM).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Actif||

## 6.14.4 12-3* EtherNet/IP

12-30 Avertis.par.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 2147483647|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre est en lecture seule. Il affiche le mot d’état à 16 bits spécifique EtherNet/IP.

**Tableau 38: Mot d’état 16 bits, EtherNet/IP**

|**Bit**|**Description**|
|---|---|
|0|Possédé|
|1|Inutilisé|
|2|Configuré|
|3|Inutilisé|
|4|Inutilisé|
|5|Inutilisé|
|6|Inutilisé|
|7|Inutilisé|
|8|Panne réparable mineure|

<span id="page-284"></span>

**Tableau 38: Mot d’état 16 bits, EtherNet/IP -** (suite)

|**Bit**|**Description**|
|---|---|
|9|Panne irrémédiable mineure|
|10|Panne réparable majeure|
|11|Panne irrémédiable majeure|
|12|Inutilisé|
|13|Inutilisé|
|14|Inutilisé|
|15|Inutilisé|

#### 12-31 Réf.NET

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Indique la source de référence dans l’instance 21/71.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Actif||

#### 12-32 Ctrl.NET

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uin8|Changement pendant|Vrai|
|||l’exploitation :||

Indique la source de contrôle dans l’instance 21/71.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Actif||

#### 12-33 Révision CIP

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 65535, tableau [2]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre est en lecture seule. Il affiche la version CIP de l’option logicielle.

<span id="page-285"></span>

#### 12-34 Code produit CIP

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre est en lecture seule. Affiche le code produit CIP.

#### 12-35 Paramètre EDS

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0, tableau [1000]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre est utilisé pour configurer le variateur via DeviceNet et construire le fichier EDS.

#### 12-37 Retard inhibition COS

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Retard inhibition COS en lecture seule. Si l’option est définie pour fct COS, régler retard inhibit° dans télégramme Forward Open pour éviter que les changements continus des données PCD ne génèrent un trafic réseau important. Retard d’inhibit° en ms, 0=désactivé.

#### 12-38 Filtre COS

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Filtres PCD de changement d’état. Crée un masque filtre pour chaque mot de données de traitement en fct en mode COS. Les bits seuls dans les PCD sont filtrés en entrée/sortie.

## 6.14.5 12-4* Modbus TCP

#### 12-40 Paramètre d’état

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre est en lecture seule. Il affiche le mot d’état à 16 bits spécifique du Modbus TCP.

<span id="page-286"></span>

**Tableau 39: Mot d’état 16 bits, Modbus TCP**

|**Bit**|**Description**|**Bit = [0]**|**Bit = [1]**|
|---|---|---|---|
|0|État lien port 1|Déconnecté|Connecté|
|1|État lien port 2|Déconnecté|Connecté|
|2|Vitesse de connexion|0/10 Mbps|100 Mbps|
|3|Lien duplex|Semi|Intégral|
|4|Communication port 502|Non|Oui|
|5|INUTILISÉ|–|–|
|6|Adresse IP valide|Non|Oui|
|7|Tempo Modbus (30 s)|Non|Oui|
|8|IP double|Non|Oui|
|9|Erreur registre 7|Non|Oui|
|10|Serveur FTP|Désactivé|Activé|
|11|Serveur HTTP|Désactivé|Activé|
|12|Serveur SMTP|Désactivé|Activé|
|13|Diagnostic du câble|Désactivé|Activé|
|14|Croisement auto|Désactivé|Activé|
|15|IPMG|Désactivé|Activé|

#### 12-41 Compt.message esclave

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre est en lecture seule. Il affiche le nombre de messages Modbus reçus et traités par le variateur suiveur.

#### 12-42 Comptage message exception esclave

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre est en lecture seule. Indique le nombre de messages Modbus pour lesquels le suiveur a envoyé une réponse d’exception.

## 6.14.6 12-4* Fieldbus Extension

#### 12-49 Ethernet Extended Status

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0xFFFFFFFF, tableau<br>[8]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|

![](../_img/p0286-12.png){width=701px}

<span id="page-287"></span>

|Type de données :|Uint32|Changement pendant|Vrai|
|---|---|---|---|
|||l’exploitation :||

Ce paramètre fournit des informations supplémentaires à partir de la communication Ethernet.

## 6.14.7 12-8* Autres services Ethernet

#### 12-80 Serveur FTP

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Active/désactive le serveur FTP intégré.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé|Désactiver le serveur FTP intégré.|
|[1]|Activé|Activer le serveur FTP intégré.|
|[2]|Enabled with TLS||

#### 12-81 Serveur HTTP

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

##### Active/désactive le serveur (Web) HTTP intégré.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé|Désactiver le serveur (Web) HTTP intégré.|
|[1]|Activé|Activer le serveur (Web) HTTP intégré.|

#### 12-82 Service SMTP

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Active/désactive le service (e-mail) SMTP intégré de l’option.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé|Désactiver le service (e-mail) SMTP de l’option.|
|[1]|Activé|Activer le service (e-mail) SMTP de l’option.|

<span id="page-288"></span>

#### 12-83 SNMP Agent

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour activer ou désactiver l’agent SNMP.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé|Désactiver l’agent SNMP.|
|[1]*|Activé|Activer l’agent SNMP.|

#### 12-84 Address Conflict Detection

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour détecter et résoudre les conflits d’adresse IP.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||

#### 12-85 ACD Last Conflict

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 2147483647|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|OctStr[35]|Changement pendant|Vrai|
|||l’exploitation :||

Nom de l’adresse IP à l’origine du conflit d’adresse le plus récent.

#### 12-89 Port canal fiche transparent

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Configure le n° de port TCP pour le canal fiche transitoire. Permet d’envoyer des télégrammes FC de façon transitoire sur Ethernet via TCP. La valeur par défaut de 4000,0 indique désactivé.

<span id="page-289"></span>

## 6.14.8 12-9* Services Ethernet avancés

#### 12-90 Diagnostic câble

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Active/désactive la fonction de diagnostic de câble avancée. Si activée, la distance jusqu’aux erreurs de câble peut être consultée au paramètre 12-93 Longueur erreur câble. Le paramètre revient au réglage par défaut [0] Désactivé une fois le diagnostic fini.

**REMARQUE**

La fonction de diagnostic câble est uniquement émise sur les ports sans lien (voir le paramètre 12-10 État lien).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé||
|[1]|Activé||

#### 12-91 Croisement auto

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

La désactivation de cette fonction de croisement automatique exige des câbles Ethernet croisés pour connecter en série les options.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé||
|[1]*|Activé||

#### 12-92 Surveillance IGMP

|Valeur par défaut :|[1] Activé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

L’activation de la fonction de surveillance IGMP évite l’inondation de la pile de protocoles Ethernet. Les paquets multidiffusion sont uniquement transférés aux ports qui sont membres du groupe multidiffusion.

<span id="page-290"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Désactivé|La fonction de surveillance IGMP est|
|||désactivée.|
|[1]*|Activé|La fonction de surveillance IGMP est|
|||activée.|

#### 12-93 Longueur erreur câble

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [2]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Si le diagnostic des câbles est activé au paramètre 12-90 Diagnostic câble, une commutation intégrée est possible par réflectométrie avec indication temporelle (TDR). Il s’agit d’une technique de mesure qui détecte des problèmes de câblage courants (ex. : circuits ouverts, court-circuits, impédance incorrecte ou rupture des câbles de transmission). La distance de l’option à l’erreur s’affiche en mètres avec une précision de ±2 m (6,6 pi). 0 = aucune erreur n’est détectée.

#### 12-94 Protection tempête de diffusion

|Valeur par défaut :|-1|Type de paramètre :|Plage, -1 à 20 %|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Int8|Changement pendant|Vrai|
|||l’exploitation :||

Le commutateur intégré permet d’éviter que le système ne reçoive trop de paquets de diffusion qui peuvent épuiser les ressources réseau La valeur indique un pourcentage de la largeur de bande totale qui est autorisée pour les messages de diffusion. Exemple : Inactif signifie que le filtre a été désactivé ; tous les messages de diffusion sont transmis. La valeur 0 % signifie qu’aucun message de diffusion n’est transmis. Une valeur de 10 % signifie que 10 % de la largeur de bande totale est autorisée pour les messages de diffusion. Si la quantité de messages de diffusion dépasse le seuil de 10 %, ces messages sont bloqués.

#### 12-95 Filtre tempête de diffusion

|Valeur par défaut :|120|Type de paramètre :|Plage, 0 à 3600|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

S’applique au paramètre 12-94 Protection tempête de diffusion si la protection contre les tempêtes de diffusion inclut également les télégrammes multidiffusion.

#### 12-96 Config. port

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Activer ou désactiver la fonction de duplication de port. La fonction est utilisée pour le dépannage avec outil d’analyse de réseau.

<span id="page-291"></span>

|**Option**|**Nom**|**Description**||
|---|---|---|---|
|[0]|Normal|||
|[1]|Dupliquer port 1 > 2|||
|[2]|Dupliquer port 2 > 1|||
|[10]|Port 1 désactivé|||
|[11]|Port 2 désactivé|||
|[254]|Dupliquer port int. > 1|||
|[255]|Dupliquer port int. > 2|||
|2-97 QoS Priority<br>Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 63, tableau [7]|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Int8|Changement pendant<br>l’exploitation :|Vrai|

#### 12-97 QoS Priority

Chaque indice définit la valeur DSCP de différents types de messages prioritaires QoS.

#### 12-98 Compteurs interface

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967296, tableau<br>[11]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre est en lecture seule. Les compteurs interface avancés provenant du commutateur intégré peuvent servir au dépannage de 1<sup>er</sup> niveau. Le paramètre montre une somme port 1 + port 2.

#### 12-99 Compteurs médias

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 4294967296, tableau<br>[10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre est en lecture seule. Les compteurs interface avancés provenant du commutateur intégré peuvent servir au dépannage de 1<sup>er</sup> niveau. Le paramètre montre une somme port 1 + port 2.
