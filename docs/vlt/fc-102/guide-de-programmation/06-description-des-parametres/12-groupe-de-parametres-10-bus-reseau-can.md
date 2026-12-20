# 6.12 Groupe de paramètres 10- Bus réseau CAN

## 6.12.1 10-0* Réglages communs

#### 10-00 Protocole Can

|Valeur par défaut :|[1] DeviceNet|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|

![](../_img/p0260-19.png){width=701px}

<span id="page-261"></span>

|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|---|
|fficher le protocole a<br>**Option**|ctif CAN.<br>**Nom**|**Description**||
|[1]*|DeviceNet|||

Afficher le protocole actif CAN.

#### 10-01 Sélection de la vitesse de transmission

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la vitesse de transmission du bus de terrain. La sélection doit correspondre à la vitesse de transmission du maître et des autres nœuds de bus de terrain.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[16]|10 Kbps||
|[17]|20 Kbps||
|[18]|50 Kbps||
|[19]|100 Kbps||
|[20]|125 Kbps||
|[21]|250 Kbps||
|[22]|500 Kbps||

#### 10-02 MAC ID

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 63|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Sélectionner l’adresse station. Chaque poste connecté au réseau doit avoir une adresse unique.

#### 10-05 Cptr lecture erreurs transmis.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 255|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Afficher le nombre d’erreurs de transmission de commande CAN depuis la dernière mise sous tension.

#### 10-06 Cptr lecture erreurs reçues

|Valeur par défaut :<br>0|Type de paramètre :|Plage, 0 à 255|
|---|---|---|

<span id="page-262"></span>

|Process :|Tous les process|Indice de conversion :|0|
|---|---|---|---|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Afficher le nombre d’erreurs de réception de commande CAN depuis la dernière mise sous tension.

#### 10-07 Cptr lectures val.bus désact.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 255|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Afficher le nombre de désactivations de bus de terrain depuis la dernière mise sous tension.

## 6.12.2 10-1* DeviceNet

10-10 PID proc./Sélect.type données

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’instance (télégramme) de transmission des données. Ces instances disponibles dépendent du réglage du paramètre 8-10 Profil de ctrl. Lorsque le paramètre 8-10 Profil de ctrl est réglé sur [0] Profil FC, les options _[0] Instance 100/150_ et [1] Instance 101/151 de ce paramètre sont disponibles. Lorsque le paramètre 8-10 Profil de ctrl est réglé sur [5] ODVA, les options [2] Instance 20/70 et [3] Instance 21/71 de ce paramètre sont disponibles. Les instances 100/150 et 101/151 sont spécifiques. Les instances 20/70 et 21/71 sont des profils de moteur CA spécifiques à ODVA. Pour en savoir plus sur la sélection du télégramme, se reporter au _guide d’installation du VLT® DeciveNet MCA 104_ .

**REMARQUE**

Toute modification apportée à ce paramètre est exécutée immédiatement.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Instance 100/150||
|[1]|Instance 101/151||
|[2]|Instance 20/70||
|[3]|Instance 21/71||

#### 10-11 Proc./Ecrit.config.données:

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

<span id="page-263"></span>

Sélectionner les données d’écriture de process pour les instances d’assemblage d’E/S 101/151. Les éléments [2] et [3] de ce tableau peuvent être sélectionnés. Les éléments [0] et [1] de ce tableau sont fixes.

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

![](../_img/p0263-03.png){width=720px}

<span id="page-264"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1682]|Fieldbus REF 1||
|[1685]|Mot ctrl.1 port FC||
|[1686]|Réf.1 port FC||

10-12 Proc./Lect.config.donnéees

|Valeur par défaut :|–|Type de paramètre :|Option, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner les données de lecture de process pour les instances d’assemblage d’E/S 101/151. Les éléments [2] et [3] de ce tableau peuvent être sélectionnés. Les éléments [0] et [1] de ce tableau sont fixes.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[15]|Readout: actual setup||
|[894]|Retour du bus 1||
|[895]|Retour du bus 2||
|[896]|Retour bus 3||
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

<span id="page-265"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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

<span id="page-266"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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

<span id="page-267"></span>

|**Option**|**Nom**<br>**Description**|
|---|---|
|[1846]|Sortie digit. X49 [bin]|
|[1847]|Last warning|
|[1848]|Last warning count|
|[1850]|Affichage ss capt. [unité]|
|[1860]|Digital input 2|
|[1867]|Alarm word 4|
|[1868]|Warning word 4|
|[3126]|Capteur de pression 1|
|[3127]|Capteur de pression 2|
|[3128]|Capteur de pression 3|
|[3129]|Capteur de pression 4|
|[3130]|Press sens cmp state|
|[3136]|Bus feedback pressure 1|
|[3137]|Bus feedback pressure 2|
|[3138]|Bus feedback pressure 3|
|[3139]|Bus feedback pressure 4|
|[3151]|Pressure warning 2|
|[3159]|Current specific fan power|
|[3163]|Nominal pressure sensor 1|
|[3164]|Nominal pressure sensor 2|
|[3165]|Nominal pressure sensor 3|
|[3166]|Nominal pressure sensor 4|
|[3172]|Differential energy cost|
|[3173]|Differential kWh counter|
|[3175]|Differential energy cost per day|
|[3178]|Energy running hours|
|[3180]|Filter running hours|
|[3421]|Lecture MCO par PCD 1|
|[3422]|Lecture MCO par PCD 2|
|[3423]|Lecture MCO par PCD 3|
|[3424]|Lecture MCO par PCD 4|
|[3425]|Lecture MCO par PCD 5|
|[3426]|Lecture MCO par PCD 6|
|[3427]|Lecture MCO par PCD 7|
|[3428]|Lecture MCO par PCD 8|
|[3429]|Lecture MCO par PCD 9|
|[3430]|Lecture MCO par PCD 10|

<span id="page-268"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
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

10-13 Avertis.par.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Indique un mot d’avertissement spécifique à DeviceNet. Un bit est affecté à chaque avertissement. Se reporter au Guide d’installation du VLT® DeviceNet MCA 104 pour plus d’informations.

**Tableau 36: Bits d’avertissement**

|**Bit**|**Description**|
|---|---|
|0|Bus inactif|
|1|Temporisation de connexion explicite|
|2|Connexion E/S|
|3|Limite de réessai atteinte|
|4|Valeur réelle non mise à jour|
|5|Bus CAN inactif|
|6|Erreur d’émission E/S|
|7|Erreur initialisation|
|8|Bus non alimenté|
|9|Bus inactif|
|10|Passif à l’erreur|
|11|Notification d’erreur|
|12|Erreur de duplication d’ID MAC|
|13|Débordement de file RX|

<span id="page-269"></span>

**Tableau 36: Bits d’avertissement -** (suite)

|**Bit**<br>**Description**|
|---|
|14<br>Débordement de file TX|
|15<br>Débordement de CAN|

#### 10-14 Réf.NET

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la source de référence dans les instances 21/71 et 20/70.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Actif||

#### 10-15 Ctrl.NET

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la source de contrôle dans les instances 21/71 et 20/70.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Actif||

## 6.12.3 10-2* Filtres COS

#### 10-20 Filtre COS 1

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Configure le masque de filtrage pour le mot d’état. En cas de fonctionnement en mode COS (changement d’état), il est possible d’éliminer par filtrage les bits du mot d’état qui, s’ils changent, ne doivent pas être envoyés.

#### 10-21 Filtre COS 2

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

![](../_img/p0269-17.png){width=720px}

<span id="page-270"></span>

|Type de données :<br>Uint16|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

Configure le masque de filtrage pour la valeur réelle principale. En cas de fonctionnement en mode COS (changement d’état), il est possible d’éliminer par filtrage les bits de la valeur réelle principale qui, s’ils changent, ne doivent pas être envoyés.

#### 10-22 Filtre COS 3

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Configure le masque de filtrage pour le PCD 3. En cas de fonctionnement en mode COS (changement d’état), il est possible d’éliminer par filtrage les bits du PCD 3 qui, s’ils changent, ne doivent pas être envoyés.

#### 10-23 Filtre COS 4

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Configure le masque de filtrage pour le PCD 4. En cas de fonctionnement en mode COS (changement d’état), il est possible d’éliminer par filtrage les bits du PCD 4 qui, s’ils changent, ne doivent pas être envoyés.

## 6.12.4 10-3* Accès param.

#### 10-30 Indice de tableau

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 255|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Afficher les paramètres de tableau. Ce paramètre est uniquement valable lorsqu’un VLT® DeviceNet MCA 104 est installé.

#### 10-31 Stockage des valeurs de données

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Ce paramètre est utilisé pour activer une fonction qui enregistre toutes les valeurs de paramètres dans la mémoire non volatile pour conserver, à la mise hors tension, les valeurs de paramètres modifiées.

<span id="page-271"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|Désactive la fonction de stockage non volatile.|
|[1]|Stock.tous les proc.|Enregistre toutes les valeurs de paramètres des process actifs dans<br>la mémoire non volatile. Une fois toutes les valeurs enregistrées, la<br>sélection revient à[0] Inactif.|
|[2]|Stock.tous les proc.|Enregistre toutes les valeurs de paramètres de tous les process<br>dans la mémoire non volatile. Une fois toutes les valeurs de|
|||paramètres enregistrées, la sélection revient à[0] Inactif.|

#### 10-32 Révision DeviceNet

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [2]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Le numéro de révision DeviceNet. Ce paramètre est utilisé pour la création de fichiers ESD.

#### 10-33 Toujours stocker

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Valeur de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre sert à indiquer si les données paramètre reçues via l’option DeviceNet doivent ou non être systématiquement enregistrées dans la mémoire non volatile .

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif|Désactive le stockage non volatile des données.|
|[1]|Actif|Enregistre les données paramètre reçues via VLT® DeviceNet MCA|
|||104 dans la mémoire non volatile EEPROM par défaut.|

#### 10-34 Code produit DeviceNet

|Valeur par défaut :|120|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Utiliser ce paramètre pour afficher le code produit DeviceNet réel.

#### 10-39 Paramètres Devicenet F

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 0, tableau [1000]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

![](../_img/p0271-14.png){width=720px}

<span id="page-272"></span>

Ce paramètre est utilisé pour configurer le variateur via DeviceNet et construire le fichier EDS.
