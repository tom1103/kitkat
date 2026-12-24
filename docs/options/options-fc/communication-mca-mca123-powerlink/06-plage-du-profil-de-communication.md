# 6 Plage du profil de communication

## 6.1 Description - Plage du profil de communication

Ce chapitre décrit la disposition générale de la plage de communication POWERLINK prise en charge. Les objets de données de process sont définis dans cette plage.

## 6.2 1000-1FFF Plage des objets de communication

|Indice [hex]|Objets (nom|Nom|Type|Lecture/écriture|
|---|---|---|---|---|
||symbolique)||||
|1000|VAR|Type de dispositif|UNSIGNED32|ro|
|1001|VAR|Registre d'erreur|UNSIGNED8|ro|
|1006|VAR|Durée du cycle de communication|UNSIGNED32|rw|
|1008|VAR|Nom du dispositif du fabricant|VISIBLE_STRING|ro|
|1009|VAR|Version du matériel du fabricant|VISIBLE_STRING|ro|
|100A|VAR|Version du logiciel du fabricant|VISIBLE_STRING|ro|
|1010|ARRAY|Enregistrer lesparamètres|UNSIGNED32|rw|
|1011|ARRAY|Restaurer lesparamètrespar défaut|UNSIGNED32|rw|
|0x1C14|VAR|DLL_CNLossOfSocTolerance_U32|UNSIGNED32|rw|
|0x1E40|RECORD|NWL_IpAddrTable_1_REC|NWL_IpAddrTable_TYPE|ro/rw|
|0x1E4A|RECORD|RECORD NWL_IpGroup_REC|NWL_IpGroup_TYPE|ro/rw|
|1018|RECORD|Objet identité|Identité (23h)|ro|
|1020|RECORD|CFM_VerifyConfiguration_REC|CFM_VerifyConfiguration_TYPE|ro|
|1030|RECORD|NMT_InterfaceGroup_0h_REC|NMT_InterfaceGroup_0h_TYPE|ro|
|1031|RECORD|NMT_InterfaceGroup_1h_REC|NMT_InterfaceGroup_0h_TYPE|ro|
|1300|VAR|SDO_SequLayerTimeout_U32|UNSIGNED32|rw|
|1400|RECORD|PDO_RxCommParam_16h_REC|UNSIGNED8|ro|
|1600|ARRAY|PDO_RxMappParam_00h_AU64|UNSIGNED64|rw|
|1800|ARRAY|PDO_TxCommParam_16h_REC|UNSIGNED8|ro|
|1A00|ARRAY|PDO_TxMappParam_00h_AU64|UNSIGNED64|rw|
|1C0A|RECORD|DLL_CNCollision_REC|UNSIGNED32|rw|
|1C0B|RECORD|DLL_CNLossSoC_REC|UNSIGNED32|rw|
|1C0F|RECORD|DLL_CNCRCError_REC|UNSIGNED32|rw|
|1C14|VAR|DLL_CNLossOfSocTolerance_U32|UNSIGNED32|rw|
|1E40|RECORD|NWL_IPAddrTable_1_REC|NWL_IpAddrTable_TYPE|ro/rw|
|1E4A|RECORD|RECORD NWL_IpGroup_REC|NWL_IpGroup_TYPE|ro/rw|
|1F81|VAR|NMT_NodeAssignment_AU32|||
|1F82|VAR|NMT_FeatureFlags_U32|UNSIGNED32|ro|
|1F83|VAR|NMT_EPLVersion_U8|UNSIGNED8|ro|
|1F8C|VAR|NMT_CurrNMTState_U8|UNSIGNED8|ro|
|1F93|RECORD|NMT_EPLNodeID_REC|UNSIGNED8|ro|
|1F98|VAR|NMT_CycleTiming_REC|UNSIGNED32|ro|
|1F99|VAR|NMT_CNBasicEthernetTimeout_U32|UNSIGNED32|rw|
|1F9A|VAR|NMT_HostName_VSTR|VISIBLE_STRING32|rw|
|1F9B|VAR|NMT_MultiplCycleAssign_AU8|UNSIGNED8|rw|
|1F9E|VAR|NMT_ResetCmd_U8|UNSIGNED8|rw|

<span id="page-31"></span>

|Indice [hex]|Objets (nom<br>symbolique)|Nom|Type|Lecture/écriture|
|---|---|---|---|---|
|2000-5FFF||Plage spécifique au fournisseur|Voir6.3 2000h-5FFFh Plage des objets<br>spécifiques à Danfoss||
|603F|VAR|Code d'erreur|UNSIGNED16|ro|
|6040|VAR|Mot de contrôle|UNSIGNED16|rw|
|6041|VAR|Mot d'état|UNSIGNED16|ro|
|6042|VAR|vl_target_velocity|SIGNED16|rw|
|6043|VAR|vl_velocity_demand|SIGNED16|ro|
|6044|VAR|vl_velocity_actual_value|SIGNED16|ro|
|6046|ARRAY|vl_velocity_min_max_amount|UNSIGNED32|ro|
|6048|RECORD|vl_velocity_acceleration|Voir la description|ro|
|6049|RECORD|vl_velocity_deceleration|Voir la description|ro|
|6060|VAR|Modes d'exploitation|SIGNED8|rw|
|6061|VAR|Modes d'affichage d'exploitation|SIGNED8|ro|
|6502|VAR|Mode variateurpris en charge|UNSIGNED32|ro|
|6504|VAR|Fabricant du variateur|VISIBLE_STRING|ro|

Tableau 6.1 Aperçu des objets de communication

### 6.2.1 1000h Type de dispositif

### 6.2.2 1001h Registre d'erreur

Cet objet décrit le type de dispositif et sa fonctionnalité. Il comporte un champ de 16 bits décrivant le profil de dispositif utilisé et un autre champ de 16 bits fournissant des informations complémentaires sur la fonctionnalité optionnelle du dispositif.

|Informations complémentaires|||Numéro de profil de|
|---|---|---|---|
||||dispositif|
|Bits de|mode|Bits de type|Bits|
|31..|24|23..<br>16|15..<br>0|
|0||1 (variateurs de|0 = Profil FC|
|||fréquence)|402 = DS 402|

Tableau 6.2 1000h Type de dispositif

Cet objet est le registre d'erreur du dispositif. Seuls les bits 0 et 5 sont pris en charge. Les deux bits sont actifs (haut) si une alarme est active dans le mot d'alarme 1 ou le mot d'alarme 2.

|Bit|Signification|
|---|---|
|0|Erreurgénérique|
|1|Courant|
|2|Tension|
|3|Température|
|4|Erreur de communication (débordement, état d'erreur)|
|5|Profil de dispositif spécifique|
|6|Réservé (toujours zéro)|
|7|Fabricant spécifique|

Tableau 6.3 1001h Registre d'erreur

### 6.2.3 1006h Durée du cycle de communication

Cet objet définit l'intervalle de temps de cycle de communication en μs. Cet objet est réinitialisé à sa valeur par défaut par l'objet 1011h. Cet objet est défini à partir du MN.

<span id="page-32"></span>

### 6.2.4 1008h Nom du dispositif du fabricant

Cet objet contient le nom du dispositif tel que défini au par. 15-40 Type. FC.

|Indice<br>1008h|Signification<br>par exemple, FC 302|
|---|---|

Tableau 6.4 1008h Nom du dispositif du fabricant

### 6.2.8 1011h Restaurer les paramètres par défaut

Pour restaurer les réglages par défaut d'usine :

1. Écrire la valeur « load » dans le sous-indice 1.

2. Lancer le cycle de puissance suivant manuellement.

La valeur par défaut est restaurée.

### 6.2.5 1009h Version du matériel du fabricant

Cet objet contient la version du matériel pour l'interface POWERLINK.

### 6.2.6 100Ah Version du logiciel du

### fabricant

Cet objet contient la version du logiciel Danfoss telle qu'indiquée au par. 15-49 N°logic.carte ctrl..

### 6.2.7 1010h Enregistrer les paramètres

En configuration standard, le contenu des paramètres écrits via le bus de terrain est enregistré dans la mémoire volatile. Les données modifiées seront perdues après un cycle de puissance. Cet indice permet le stockage non volatile de l'ensemble des paramètres modifiés du variateur de fréquence. L'écriture sur l'un des indices règle le par. 12-28 Stock.val.données.

|Indice, sous-indice|Signification|
|---|---|
|1010h 0|Nombre de sous-indicespris en charge|
|1010h 1|Enregistrer lesparamètres de l'option|
|1010h 2|Tout|
|1010h 3|Nonpris en charge|

Tableau 6.5 1010h Enregistrer les paramètres

En écrivant la valeur « save » (0x65766173) dans le sousindice 1, tous les paramètres du variateur de fréquence de l'ensemble des process sont sauvegardés dans la mémoire non volatile et toutes les autres valeurs sont rejetées.

|Indice, sous-indice|Signification|
|---|---|
|1011h 0|Nombre de sous-indicespris en charge|
|1011h 1|Restaurer tous les paramètres par défaut et|
||redémarrer|

Tableau 6.6 1011h Restaurer les paramètres par défaut

En écrivant la valeur « load » (0x64616F6C), tous les paramètres du variateur de fréquence de l'ensemble des process sont ramenés à leurs valeurs par défaut, à l'exception des paramètres de communication. Toutes les autres valeurs sont rejetées et le code d'annulation 0x08000020 est renvoyé. Le variateur de fréquence doit subir un cycle de puissance avant que les modifications soient actives, et le moteur doit être en roue libre ou arrêté.

### 6.2.9 1018h Objet identité

Cet objet contient des informations générales sur le dispositif.

L'identifiant du fournisseur (sous-indice 1h) contient une valeur unique attribuée à chaque fabricant.

Le code produit spécifique au fabricant (sous-indice 2h) identifie une version de dispositif précise.

Le numéro de révision spécifique au fabricant (sous-indice 3h) comporte un numéro de révision majeur et un numéro de révision mineur.

|Indice, sous-indice|Signification|
|---|---|
|1018h 0|Nombre d'entrées|
|1018h 1|Identifiant du fournisseur|
|1018h 2|Codeproduit|
|1018h 3|Numéro de révision (numéro de révision|
||majeur et numéro de révision mineur)|
|1018h 4|Numéro de série|

Tableau 6.7 1018h Objet identité

<span id="page-33"></span>

### 6.2.10 1020h CFM_VerifyConfiguration_REC

Cet objet contient la date et l'heure locales de la configuration des dispositifs. Les valeurs de l'objet sontdéfinies par le nœud gestionnaire ou l'outil de configuration.

|Indice, sous-<br>indice|Signification|
|---|---|
|1020h 0|Nombre d'entrées|
|1020h 1|ConfDate_U32,jours depuis le 1erjanvier 1984|
|1020h 2|ConfTime_U32, millisecondes après minuit|
|1020h 3|ConfId_U32, attribuépar l'outil de configuration|
|1020h 4|VerifyConfInvalid_BOOL, la valeur FAUX indique<br>que la configuration n'a pas été modifiée<br>depuis le dernier enregistrement de ConfId_U32|

Tableau 6.8 1020h CFM_VerifyConfiguration_REC

### 6.2.13 1300h SDO_SequLayerTimeout_U32

Cet objet fournit une valeur de temporisation en [ms] pour la reconnaissance de l'annulation de la connexion de la couche de séquence SDO. La valeur par défaut est 30000. Cet objet est lié au par. 12-62 SDO Timeout.

### 6.2.14 1400h

### PDO_RxCommParam_16h_REC

Cet objet décrit les attributs de la communication par PDO pour RPDO. Les indices de l'objet décrivent l'identifiant du nœud et la version de mappage PDO. La version de mappage doitêtredéfiniepar l'outil de configuration en fonction du mappage PDO.

|Nibble depoids fort|Nibble depoids faible|
|---|---|
|Versionprincipale|Sous-version|

### 6.2.11 1030h NMT_InterfaceGroup_0h_REC

Tableau 6.11 Structure de la version de mappage

Cet objet sert à configurer et à récupérer les paramètres des interfaces du réseau (physique ou virtuel) par SDO.

|Indice, sous-indice|Signification|
|---|---|
|1030h 0|Nombre d'entrées|
|1030h 1|InterfaceIndex_U16|
|1030h 2|InterfaceDescription_VSTR t|
|1030h 3|InterfaceType_U8|
|1030h 4|InterfaceMtu_U16|
|1030h 5|InterfacePhysAddress_OSTR|
|1030h 6|InterfaceName_VSTR|
|1030h 7|InterfaceOperStatus_U8|
|1030h 8|InterfaceAdminState_U8|
|1030h 9|Valid_BOOL|

Les versions principales différentes des PDO sontrejetées. Les sous-versions différentes des PDO sont acceptées. La version 0 du mappage indique qu'aucune version de mappage n'est disponible.

|Indice, sous-indice|Signification|
|---|---|
|1400h 0|Nombre de sous-indicespris en charge|
|1400h 1|NodeID_U8|
|1400h 2|MappingVersion_U8|

Tableau 6.12 1400h PDO_RxCommParam_16h_REC

### 6.2.15 1600h PDO_RxCommParam_00h _AU64

Tableau 6.9 1030h NMT_InterfaceGroup_0h_REC

### 6.2.12 1031h NMT_InterfaceGroup_1h_REC

Cet objet sert à configurer et à récupérer les paramètres des interfaces du réseau (physique ou virtuel) par SDO.

|Indice, sous-indice|Signification|
|---|---|
|1031h 0|Nombre d'entrées|
|1031h 1|InterfaceIndex_U16|
|1031h 2|InterfaceDescription_VSTR t|
|1031h 3|InterfaceType_U8|
|1031h 4|InterfaceMtu_U16|
|1031h 5|InterfacePhysAddress_OSTR|
|1031h 6|InterfaceName_VSTR|
|1031h 7|InterfaceOperStatus_U8|
|1031h 8|InterfaceAdminState_U8|
|1031h 9|Valid_BOOL|

Ces indices d'objet décrivent le mappage de l'objet contenu dans la charge utile du RPDO aux entrées du dictionnaire d'objets.

|Indice, sous-indice<br>Signification||
|---|---|
|1600h 0<br>Nombre de sous-indicespris en charge||
|1600h 1<br>12-21|Proc./Ecrit.config.données, Indice [0]|
|1600h 2<br>12-21|Proc./Ecrit.config.données, Indice [1]|
|1600h 3<br>12-21|Proc./Ecrit.config.données, Indice [2]|
|1600h 4<br>12-21|Proc./Ecrit.config.données, Indice [3]|
|1600h 5<br>12-21|Proc./Ecrit.config.données, Indice [4]|
|1600h 6<br>12-21|Proc./Ecrit.config.données, Indice [5]|
|1600h 7<br>12-21|Proc./Ecrit.config.données, Indice [6]|
|1600h 8<br>12-21|Proc./Ecrit.config.données, Indice [7]|
|1600h 9<br>12-21|Proc./Ecrit.config.données, Indice [8]|
|1600h 10<br>12-21|Proc./Ecrit.config.données, Indice [9]|

Tableau 6.13 1600h PDO_RxCommParam_00h _AU64

Tableau 6.10 1031h NMT_InterfaceGroup_1h_REC

<span id="page-34"></span>

Pour chaque canal PDO, il est possible de mapper jusqu'à dix objets.

L'écart lié à l'adresse de démarrage de la charge utile du PDO et la longueur des données sont fournis pour chaque objet mappé.

|Écart d'octet|Nom|Description|
|---|---|---|
|0-1|Indice|Indice de l'objet à mapper|
|2|Sous-indice|Sous-indice de l'objet à mapper|
|3|Réservé||
|4-5|Écart|Écart lié au début de la charge utile<br>du PDO (compte de bit)|
|6-7|Longueur|Longueur de l'objet mappé (compte<br>de bit)|

Tableau 6.14 Description de l'écart d'octet

||MSB||||
|---|---|---|---|---|
|Bits|63 .. 48|47 .. 32|31 .. 24|23 .. 16|
|Nom|Longueur|Écart|Réservé|Sous-indice|
|Codage|UNSIGNED16|UNSIGNED16|-|UNSIGNED8|
||LSB||||
|Bits|15 .. 0||||
|Nom|Indice||||
|Codage|UNSIGNED16||||

### 6.2.17 1A00h

### PDO_TxMappParam_00h_AU64

Ces indices d'objet décrivent le mappage de l'objet contenu dans la charge utile du RPDO aux entrées du dictionnaire d'objets.

|Indice, sous-indice|Signification|
|---|---|
|1A00h0|Nombre de sous-indicespris en charge|
|1A00h1|12-22 Proc./Lect.config.données, Indice [0]|
|1A00h2|12-22 Proc./Lect.config.données, Indice [1]|
|1A00h3|12-22 Proc./Lect.config.données, Indice [2]|
|1A00h4|12-22 Proc./Lect.config.données, Indice [3]|
|1A00h5|12-22 Proc./Lect.config.données, Indice [4]|
|1A00h6|12-22 Proc./Lect.config.données, Indice [5]|
|1A00h7|12-22 Proc./Lect.config.données, Indice [6]|
|1A00h8|12-22 Proc./Lect.config.données, Indice [7]|
|1A00h9|12-22 Proc./Lect.config.données, Indice [8]|
|1A00h10|12-22 Proc./Lect.config.données, Indice [9]|

Tableau 6.17 1A00h PDO_TxMappParam_00h_AU64

Mapper jusqu'à dix objets PDO par canal PDO.

L'écart lié à l'adresse de démarrage de la charge utile du PDO et la longueur des données sont fournis pour chaque objet mappé.

Tableau 6.15  Mappage interne de l'entrée de mappage PDO

### 6.2.16 1800h PDO_TxCommParam_16h_REC

Cet objet décrit les attributs de la communication par PDO pour RPDO. Les indices de l'objet décrivent l'identifiant du nœud et la version de mappage PDO. La version de mappage doitêtredéfiniepar l'outil de configuration en fonction du mappage PDO. L'accès est en lecture/écriture. La version 0 du mappage indique qu'aucune version de mappage n'est disponible.

|Indice, sous-indice|Signification|
|---|---|
|1400h 0|Nombre de sous-indicespris en charge|
|1400h 1|NodeID_U8|
|1400h 2|MappingVersion_U8|

Tableau 6.16 1800h PDO_TxCommParam_16h_REC

|Écart d'octet|Nom|Description|
|---|---|---|
|0-1|Indice|Indice de l'objet à mapper|
|2|Sous-indice|Sous-indice de l'objet à mapper|
|3|Réservé||
|4-5|Écart|Écart lié au début de la charge utile<br>du PDO (compte de bit)|
|6-7|Longueur|Longueur de l'objet mappé (compte<br>de bit)|

Tableau 6.18 Description de l'écart d'octet

||MSB||||
|---|---|---|---|---|
|Bits|63 .. 48|47 .. 32|31 .. 24|23 .. 16|
|Nom|Longueur|Écart|Réservé|Sous-indice|
|Codage|UNSIGNED16|UNSIGNED16|-|UNSIGNED8|
||LSB||||
||15 .. 0||||
||Indice||||
||UNSIGNED16||||

Tableau 6.19 Mappage interne de l'entrée de mappage PDO

<span id="page-35"></span>

### 6.2.18 1C0Ah DLL_CNCollision_REC

Cet objet contient des informations concernant les collisions sur le réseau.

|Indice, sous-indice|Signification|
|---|---|
|1C0Ah 0|Nombre d'entrées|
|1C0Ah 1|CumulativeCnt_U32|
|1C0Ah 2|12-68 Cumulative Counters|
|1C0Ah 3|12-68 Cumulative Counters|

Tableau 6.20 1C0Ah DLL_CNCollision_REC

### 6.2.19 1C0Bh DLL_CNLossSoC_REC

Cet objet contient des informations concernant la perte de SoC sur le réseau.

|Indice, sous-indice|Signification|
|---|---|
|1C0Bh 0|Nombre d'entrées|
|1C0Bh 1|CumulativeCnt_U32, [2]12-68 Cumulative|
||Counters|
|1C0Bh 2|ThresholdCnt_U32, [2]12-67 Threshold|
||Counters|
|1C0Bh 3|Threshold_U32, [2]12-66 Threshold|

### 6.2.21 1F82 NMT_FeatureFlags_U32

Les drapeaux de fonction indiquent les propriétés spécifiques du profil de communication du variateur de fréquence.

|Bit|Nom|Remarque|
|---|---|---|
|0|Isochrone||
|1|SDOpar UDP/IP|Nonpris en charge|
|2|SDOpar ASnd||
|3|SDOpar PDO|Nonpris en charge|
|4|Service info NMT|Nonpris en charge|
|5|Ordres d'état NMT élargi|Nonpris en charge|
|6|Mappage PDO dynamique||
|7|Service NMTpar UDP/IP|Nonpris en charge|
|8|Gestionnaire de configuration|Nonpris en charge|
|9|Accès en multiplex||
|10|Configuration de l'ID nœudpar SW|Nonpris en charge|
|11|Mode Ethernet de base MN|Nonpris en charge|
|12|Prise en charge du type 1 de routage|Nonpris en charge|
|13|Prise en charge du type 2 de routage|Nonpris en charge|
|14|Lecture/écriture SDO de tous par<br>indice|Non pris en charge|
|15|Lecture/écriture SDO de plusieurs<br>paramètrespar indice|Non pris en charge|
|16..31|Réservé||

Tableau 6.21 1C0Bh DLL_CNLossSoC_REC

Tableau 6.23 Description des bits

### 6.2.20 1C0Fh DLL_CNCRCError_REC

### 6.2.22 1F83h NMT_ EPLVersion_U8

Cet objet contient des informations concernant les « erreurs CRC » sur le réseau. CumulativeCnt_U32 augmente de un à chaque fois qu'une erreur CRC se produit. CumulativeCnt_U32 diminue de un à chaque cycle sans erreur. Lorsque CumulativeCnt_U32 est supérieur ou égal à ThresholdCnt_U32, le variateur affiche un avertissement 34.

L'objet contient la version du profil de communication POWERLINK mis en œuvre.

|Nibble depoids fort|Nibble depoids faible|
|---|---|
|Versionprincipale POWERLINK|Sous-version POWERLINK|

Tableau 6.24 Profil de communication mis en œuvre

|Indice, sous-indice|Signification|
|---|---|
|1C0Fh 0|Nombre d'entrées|
|1C0Fh 1|CumulativeCnt_U32, [5]12-68 Cumulative|
||Counters|
|1C0Fh 2|ThresholdCnt_U32, [5]12-67 Threshold|
||Counters|
|1C0Fh 3|Threshold_U32, [5]12-66 Threshold|

Tableau 6.22 1C0Fh DLL_CNCRCError_REC

### 6.2.23 1F8C NMT_CurrNMTState_U8

Cet objet contient l'état NMT actuel du nœud.

|Valeur binaire|État NMT|
|---|---|
|0001 1100|NMT_CS_NOT_ACTIVE (par défaut)|
|0001 1101|NMT_CS_PRE_OPERATIONAL_1|
|0101 1101|NMT_CS_PRE_OPERATIONAL_2|
|0110 1101|NMT_CS_READY_TO_OPERATE|
|1111 1101|NMT_CS_OPERATIONAL|
|0100 1101|NMT_CS_STOPPED|
|0001 1110|NMT_CS_BASIC_ETHERNET|

Tableau 6.25 État NMT

<span id="page-36"></span>

### 6.2.24 1F93h NMT_EPLNodeID_REC

### 6.2.26 1F99h

### NMT_CNBasicEthernetTimeout_U32

Cet objet contient l'identifiant du nœud POWERLINK.

|Indice, sous-indice|Signification|
|---|---|
|1F93h 0|Nombre d'entrées|
|1F93h 1|NodeID_U8, [5]12-68 Cumulative Counters|
|1F93h 2|NodeIDByHW_BOOL, affichage commutateur<br>DIP|

Tableau 6.26 1F93h NMT_EPLNodeID_REC

### 6.2.25 1F98h NMT_CycleTiming_REC

Cet objet contient les paramètres de minutage spécifiques au nœud, qui influencent le minutage du cycle POWERLINK.

Cet objet spécifie le temps en µs pendant lequel l'option doit attendre SoC avant de passer au mode Ethernet de base.

|Indice, sous-indice|Signification|Remarque|
|---|---|---|
|1F99|NMT_CNBasicE-<br>thernetTimeout_U3<br>2|Temps en microse-<br>condes avant de<br>passer au mode<br>Ethernet de base.<br>5000000 (5 s) par<br>défaut mappé au<br>par.12-63 Basic<br>Ethernet Timeout|

Tableau 6.28 Temporisation Ethernet de base

|Indice,<br>sous-indice|Signification|Remarque|
|---|---|---|
|1F98h 0|Nombre d'entrées||
|1F98h 1|IsochrTxMax-<br>Payload_U16|Nombre de bits transmis,<br>320 = 10 signaux, 32 bits<br>chacun|
|1F98h 2|IsochrRxMax-<br>Payload_U16|Nombre de bits reçus, 320 =<br>10 signaux, 32 bits chacun|
|1F98h 3|PResMaxLatency_U32|Latence, fixée à 10 (nS)|
|1F98h 4|PReqActPay-<br>loadLimit_U16|Défini par le MN pendant la<br>configuration|
|1F98h 5|PResActPay-<br>loadLimit_U16|Défini par le MN pendant la<br>configuration|
|1F98h 6|ASndMaxLatency_U32|Latence, fixée à 10 (nS)|
|1F98h 7|MultiplCycleCnt_U8|Défini par le MN pendant la<br>configuration|
|1F98h 8|AsyncMTU_U16|Configurable sur une plage<br>de 300 à 1500|

Tableau 6.27 Paramètres de minutage spécifiques au nœud

### 6.2.27 1F9Ah NMT_HostName_VSTR _U32

|Indice, sous-|Signification|Signification|
|---|---|---|
|indice|||
|1F9A|NMT_HostName_VSTR|Mappé au par.|
|||12-08 Nom d'hôte|

Tableau 6.29 Nom d'hôte DNS

### 6.2.28 1F9E NMT_ResetCmd_U8

Cet objet sert à réinitialiser le variateur de fréquence, la communication ou la configuration.

|Valeur hex|Service NMT|
|---|---|
|FFh|NMTInvalidService|
|2Bh|NMTSwReset|
|28h|NMTResetNode|
|2Ah|NMTResetConfiguration|
|29h|NMTResetCommunication|

Tableau 6.30 Ordre de reset

<span id="page-37"></span>

## 6.3 2000h-5FFFh Plage des objets spécifiques à Danfoss

### 6.3.1 2000h-5FFFh Plage des objets spécifiques au fournisseur

La plage 2000h à 5FFFh contient les indices permettant l'accès aux paramètres du variateur de fréquence Danfoss. Tous les paramètres du variateur de fréquence sont liés aux indices de cette plage. Le premier indice disponible est l'indice 2001h. Il est lié au paramètre 0-01 Langue du variateur de fréquence. Le reste des indices POWERLINK suivent la même règle : ils correspondent au numéro de paramètre du variateur de fréquence ajouté à 2000h. Par exemple, l'affichage des heures de fonctionnement au par. 15-01 Heures fonction. estcalculé de la manière suivante : 2000h + numéro de paramètre en base hexadécimale = 2000h + 5DD = indice 25DDh. Le fichier XDD ne contient qu'un sous-ensemble des paramètres du variateur de fréquence. Ce sous-ensemble comporte les indices nécessaires à la configuration de la communication par PDO. Tous les paramètres peuvent être lus ou écrits via la communication par SDO du PLC. Le Tableau 6.31 présente quelques indices et leur mappage.

## 6.4 6000- Plage des objets du profil du dispositif

### 6.4.1 6000h-9FFFh Plage du profil standard du dispositif

La plage 6000h à 9FFFh contient les indices spécifiés par la CEI pour divers profils de dispositif. Danfoss POWERLINK prend en charge trois profils : le profil FC, le profil MCO et le profil DS 402 en mode vitesse. Le profil est sélectionné au par. 8-10 Profil mot contrôle (Profil mot contrôle) ou via l'indice 6060h Modes d'exploitation. La plage des profils comporte jusqu'à 13 indices en fonction de la sélection effectuée au par. 8-10 Profil mot contrôle.

Le Tableau 6.32 présente les indices pris en charge en fonction du réglage du par. 8-10 Profil mot contrôle (indice 6060h).

|Indice|Paramètre|
|---|---|
|2001h|0-01 Langue|
|2002h|0-02 Unité vit. mot.|
|2003h|0-03 Réglages régionaux|
|..||
|2078h|1-20 Puissance moteur [kW]|
|2079h|1-22 Tension moteur|
|..||
|24B1h|12-01 Adresse IP|
|24B2h|12-02 Masque sous-réseau|

Tableau 6.31 2000h-5FFFh Plage des objets spécifiques au fournisseur

|Indice|Nom|8-10 Profil mot contrôle<br>= Profil FC|8-10 Profil mot contrôle=<br>MCO|8-10 Profil mot contrôle=<br>DS 402|
|---|---|---|---|---|
|603Fh|Code d'erreur|-|-|√|
|6040h|Mot de contrôle|-|-|√|
|6041h|Mot d'état|-|-|√|
|6042h|Vl_target_velocity|-|-|√|
|6043h|Vl_velocity_demand|-|-|√|
|6044h|Vl_velocity_actual_value|-|-|√|
|6046h|Vl_velocity_min_max_amount|-|-|√|
|6048h|Vl_velocity_acceleration|-|-|√|
|6049h|Vl_velocity_deceleration|-|-|√|
|6060h|Modes d'exploitation|√|√|√|
|6061h|Modes d'affichage d'exploitation|√|√|√|
|6502h|Mode de variateur de fréquencepris en charge|√|√|√|
|6504h|Fabricant du variateur de fréquence|√|√|√|

Tableau 6.32 6000h-9FFFh Plage du profil standard du dispositif

<span id="page-38"></span>

### 6.4.2 603Fh Code d'erreur

Le mécanisme de signalisation des erreurs sert à indiquer les alarmes et les événements générés sur le variateur de fréquence au MN. Le code d'erreur est composé de 8 octets de données avec : L'octet 0 (zéro) est une copie de l'objet 1001h. Les octets 1 et 2 ne sont pas utilisés. L'octet 3 contient : Bit 0 = "1", le mot d'alarme 1 indique une alarme active (16-90 Mot d'alarme). Bit 1 = "1", le mot d'alarme 2indique une alarme active (Futur 16-91 Mot d'alarme 2 ext.). Bit 2 = "0", réservé. Bit 3 = "1", le mot d'avertissement 1 indique un avertissement actif (16-92 Mot avertis.). Bit 4 = "1", le mot d'avertissement 2 indique un avertissement actif (futur 16-93 Mot d'avertissement 2 ext.). Bits 5 à 7 = "0", réservés. Octets 4 et 5, en fonction du profil. Octets 6 et 7, réservés.

### 6.4.3 6040h Mot de contrôle

Cet objet contient le mot de contrôle conformément au DS 402. Le mot de contrôle est composé de 16 bits utilisés pour commander le variateur de fréquence (p. ex. démarrage, arrêt, réinitialisation). Le mot de contrôle est décrit à la section 5.4 Profil de contrôle DS 402.

### 6.4.4 6041h Mot d'état

Cet objet contient le mot d'état conformément au DS 402. Le mot de contrôle est composé de 16 bits utilisés pour indiquer l'état du variateur de fréquence (p. ex. marche, rampe, vitesse). Le mot d'état est décrit à la section 5.4 Profil de contrôle DS 402.

### 6.4.5 6042h vl_target_velocity

L'indice vl_target_velocity est la vitesse requise du système. La vitesse est en tr/min.

### 6.4.8 6046h vl_velocity_min_max_amount

L'indice vl_velocity_min_max_amount représente les vitesses minimale et maximale en tr/min au niveau de l'arbre moteur. Ces deux valeurs sont obtenues à partir des par. 3-02 Référence minimale et 3-03 Réf. max.. Les valeurs affichées aux par. 3-02 Référence minimale et 3-03 Réf. max. sont tronquées.

|Indice, sous-indice|Signification|
|---|---|
|1046h 0|Nombre de sous-indicespris en charge|
|1046h 1|vl_velocity_min_max_amount|
|1046h 2|vl_velocity_min_amount|

Tableau 6.33 Tr/min minimum/maximum au niveau de l'arbre moteur

### 6.4.9 6048h vl_velocity_acceleration

L'indice vl_velocity_acceleration spécifie la pente de la rampe d'accélération. Elle est calculée comme le quotient de la différence de vitesse et de la différence de temps. La différence de temps est enregistrée au par. 3-41 Temps d'accél. rampe 1 et celle de vitesse est sauvegardée localement dans la mémoire non volatile des options. Après une mise hors tension, la différence de vitesse est calculée à partir du par. 1-25 Vit.nom.moteur du variateur de fréquence.La valeur affichée peut donc différer de celle du variateur de fréquence mais la valeur de la pente reste la même.

|Indice, sous-indice|Signification|
|---|---|
|1048h 0|Nombre de sous-indicespris en charge|
|1048h 1|Différence de vitesse|
|1048h 2|Différence de temps|

Tableau 6.34 6048h vl_velocity_acceleration

### 6.4.6 6043h vl_velocity_demand

L'indice vl_velocity_demand est la vitesse du système après le contrôleur de rampe. La vitesse est en tr/min.

### 6.4.7 6044h vl_actual_velocity_value

L'indice vl_actual_velocity_value est la vitesse au niveau de l'arbre moteur. Elle est indiquée en tr/min et est obtenue à partir du par. 16-17 Vitesse moteur [tr/min]. La vitesse est en tr/min.

<span id="page-39"></span>

### 6.4.10 6049h vl_velocity_deceleration

L'indice vl_velocity_deceleration spécifie la pente de la rampe de décélération. Elle est calculée comme le quotient de la différence de vitesse et de la différence de temps. La différence de temps est enregistrée au par. 3-42 Temps décél. rampe 1 et celle de vitesse est sauvegardée localement dans la mémoire non volatile des options. Après une mise hors tension, la différence de vitesse est calculée à partir du par. 1-25 Vit.nom.moteur du variateur de fréquence. La valeur affichée peut donc différer de celle du variateur de fréquence mais la valeur de la pente reste la même.

|Indice, sous-indice|Signification|
|---|---|
|1049h 0|Nombre de sous-indicespris en charge|
|1049h 1|Différence de vitesse|
|1049h 2|Différence de temps|

### 6.4.13 6502h Mode de variateur de fréquence pris en charge

Cet indice signale à l'utilisateur le mode d'exploitation que le variateur de fréquence peut utiliser. Le bit 1 indique que le variateur de fréquence peut fonctionner en mode vitesse DS 402, le bit 16 en profil FC et le bit 17 en profil MCO.

### 6.4.14 6504h Fabricant du variateur de fréquence

Cet indice affiche le nom du fabricant du variateur de fréquence. Les données sont codées sous forme de chaîne.

|Indice, sous-indice|Signification|
|---|---|
|6504Ch 0|Fabricant DANFOSS DRIVES|

Tableau 6.38 6504h Fabricant du variateur (lecture seule)

Tableau 6.35 6049h vl_velocity_deceleration

### 6.4.11 6060h Modes d'exploitation

Cet indice sert à sélectionner le profil Danfoss FC, le profil MCO ou le profil DS 402. Il est lié directement au par. 8-10 Profil mot contrôle. Si cette valeur est modifiée en cours de fonctionnement, l'option indique l'état « Erreur PREOP ».

|Indice, valeur|Signification|
|---|---|
|6060h||
|-2|Profil MCO (possible uniquement si MCO305|
||est monté)|
|-1|Profil FC|
|2|Profil DS 402|

Tableau 6.36 6060h Modes d'exploitation

### 6.4.12 6061h Modes d'affichage d'exploitation

Cet indice sert à afficher le mode du variateur de fréquence. Ce mode peut être modifié via l'indice 6060. Les valeurs sont identiques à celles utilisées pour l'indice 6060.

|Indice, valeur|Signification|
|---|---|
|6061h||
|-2|Profil MCO (possible uniquement si MCO305|
||est monté)|
|-1|Profil FC|
|2|Profil DS 402|

Tableau 6.37 6061h Modes d'affichage d'exploitation

<span id="page-40"></span>
