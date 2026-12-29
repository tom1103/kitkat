# 6 Plage du profil de communication

## 6.1 Description - Plage du profil de communication

Ce chapitre décrit la disposition générale de la plage de communication POWERLINK prise en charge. Les objets de données de process sont définis dans cette plage.

## 6.2 1000-1FFF Plage des objets de communication

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice [hex]</td><td>Objets (nom symbolique)</td><td>Nom</td><td>Type</td><td>Lecture/écriture</td></tr>
<tr><td>1000</td><td>VAR</td><td>Type de dispositif</td><td>UNSIGNED32</td><td>ro</td></tr>
<tr><td>1001</td><td>VAR</td><td>Registre d'erreur</td><td>UNSIGNED8</td><td>ro</td></tr>
<tr><td>1006</td><td>VAR</td><td>Durée du cycle de communication</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1008</td><td>VAR</td><td>Nom du dispositif du fabricant</td><td>VISIBLE_STRING</td><td>ro</td></tr>
<tr><td>1009</td><td>VAR</td><td>Version du matériel du fabricant</td><td>VISIBLE_STRING</td><td>ro</td></tr>
<tr><td>100A</td><td>VAR</td><td>Version du logiciel du fabricant</td><td>VISIBLE_STRING</td><td>ro</td></tr>
<tr><td>1010</td><td>ARRAY</td><td>Enregistrer les paramètres</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1011</td><td>ARRAY</td><td>Restaurer les paramètres par défaut</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>0x1C14</td><td>VAR</td><td>DLL_CNLossOfSocTolerance_U32</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>0x1E40</td><td>RECORD</td><td>NWL_IpAddrTable_1_REC</td><td>NWL_IpAddrTable_TYPE</td><td>ro/rw</td></tr>
<tr><td>0x1E4A</td><td>RECORD</td><td>RECORD NWL_IpGroup_REC</td><td>NWL_IpGroup_TYPE</td><td>ro/rw</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1018</td><td>RECORD</td><td>Objet identité</td><td>Identité (23h)</td><td>ro</td></tr>
<tr><td>1020</td><td>RECORD</td><td>CFM_VerifyConfiguration_REC</td><td>CFM_VerifyConfiguration_TYPE</td><td>ro</td></tr>
<tr><td>1030</td><td>RECORD</td><td>NMT_InterfaceGroup_0h_REC</td><td>NMT_InterfaceGroup_0h_TYPE</td><td>ro</td></tr>
<tr><td>1031</td><td>RECORD</td><td>NMT_InterfaceGroup_1h_REC</td><td>NMT_InterfaceGroup_0h_TYPE</td><td>ro</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1300</td><td>VAR</td><td>SDO_SequLayerTimeout_U32</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1400</td><td>RECORD</td><td>PDO_RxCommParam_16h_REC</td><td>UNSIGNED8</td><td>ro</td></tr>
<tr><td>1600</td><td>ARRAY</td><td>PDO_RxMappParam_00h_AU64</td><td>UNSIGNED64</td><td>rw</td></tr>
<tr><td>1800</td><td>ARRAY</td><td>PDO_TxCommParam_16h_REC</td><td>UNSIGNED8</td><td>ro</td></tr>
<tr><td>1A00</td><td>ARRAY</td><td>PDO_TxMappParam_00h_AU64</td><td>UNSIGNED64</td><td>rw</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1C0A</td><td>RECORD</td><td>DLL_CNCollision_REC</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1C0B</td><td>RECORD</td><td>DLL_CNLossSoC_REC</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1C0F</td><td>RECORD</td><td>DLL_CNCRCError_REC</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1C14</td><td>VAR</td><td>DLL_CNLossOfSocTolerance_U32</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1E40</td><td>RECORD</td><td>NWL_IPAddrTable_1_REC</td><td>NWL_IpAddrTable_TYPE</td><td>ro/rw</td></tr>
<tr><td>1E4A</td><td>RECORD</td><td>RECORD NWL_IpGroup_REC</td><td>NWL_IpGroup_TYPE</td><td>ro/rw</td></tr>
<tr><td>1F81</td><td>VAR</td><td>NMT_NodeAssignment_AU32</td><td></td><td></td></tr>
<tr><td>1F82</td><td>VAR</td><td>NMT_FeatureFlags_U32</td><td>UNSIGNED32</td><td>ro</td></tr>
<tr><td>1F83</td><td>VAR</td><td>NMT_EPLVersion_U8</td><td>UNSIGNED8</td><td>ro</td></tr>
<tr><td>1F8C</td><td>VAR</td><td>NMT_CurrNMTState_U8</td><td>UNSIGNED8</td><td>ro</td></tr>
<tr><td>1F93</td><td>RECORD</td><td>NMT_EPLNodeID_REC</td><td>UNSIGNED8</td><td>ro</td></tr>
<tr><td>1F98</td><td>VAR</td><td>NMT_CycleTiming_REC</td><td>UNSIGNED32</td><td>ro</td></tr>
<tr><td>1F99</td><td>VAR</td><td>NMT_CNBasicEthernetTimeout_U32</td><td>UNSIGNED32</td><td>rw</td></tr>
<tr><td>1F9A</td><td>VAR</td><td>NMT_HostName_VSTR</td><td>VISIBLE_STRING32</td><td>rw</td></tr>
<tr><td>1F9B</td><td>VAR</td><td>NMT_MultiplCycleAssign_AU8</td><td>UNSIGNED8</td><td>rw</td></tr>
<tr><td>1F9E</td><td>VAR</td><td>NMT_ResetCmd_U8</td><td>UNSIGNED8</td><td>rw</td></tr>
</table>
</div>

<span id="page-31"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice [hex]</td><td>Objets (nom symbolique)</td><td>Nom</td><td>Type</td><td>Lecture/écriture</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2000-5FFF</td><td></td><td>Plage spécifique au fournisseur</td><td>Voir 6.3 2000h-5FFFh Plage des objets spécifiques à Danfoss</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>603F</td><td>VAR</td><td>Code d'erreur</td><td>UNSIGNED16</td><td>ro</td></tr>
<tr><td>6040</td><td>VAR</td><td>Mot de contrôle</td><td>UNSIGNED16</td><td>rw</td></tr>
<tr><td>6041</td><td>VAR</td><td>Mot d'état</td><td>UNSIGNED16</td><td>ro</td></tr>
<tr><td>6042</td><td>VAR</td><td>vl_target_velocity</td><td>SIGNED16</td><td>rw</td></tr>
<tr><td>6043</td><td>VAR</td><td>vl_velocity_demand</td><td>SIGNED16</td><td>ro</td></tr>
<tr><td>6044</td><td>VAR</td><td>vl_velocity_actual_value</td><td>SIGNED16</td><td>ro</td></tr>
<tr><td>6046</td><td>ARRAY</td><td>vl_velocity_min_max_amount</td><td>UNSIGNED32</td><td>ro</td></tr>
<tr><td>6048</td><td>RECORD</td><td>vl_velocity_acceleration</td><td>Voir la description</td><td>ro</td></tr>
<tr><td>6049</td><td>RECORD</td><td>vl_velocity_deceleration</td><td>Voir la description</td><td>ro</td></tr>
<tr><td>6060</td><td>VAR</td><td>Modes d'exploitation</td><td>SIGNED8</td><td>rw</td></tr>
<tr><td>6061</td><td>VAR</td><td>Modes d'affichage d'exploitation</td><td>SIGNED8</td><td>ro</td></tr>
<tr><td>6502</td><td>VAR</td><td>Mode variateur pris en charge</td><td>UNSIGNED32</td><td>ro</td></tr>
<tr><td>6504</td><td>VAR</td><td>Fabricant du variateur</td><td>VISIBLE_STRING</td><td>ro</td></tr>
</table>
</div>

Tableau 6.1 Aperçu des objets de communication

### 6.2.1 1000h Type de dispositif

### 6.2.2 1001h Registre d'erreur

Cet objet décrit le type de dispositif et sa fonctionnalité. Il comporte un champ de 16 bits décrivant le profil de dispositif utilisé et un autre champ de 16 bits fournissant des informations complémentaires sur la fonctionnalité optionnelle du dispositif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td colspan="4">Informations complémentaires</td><td colspan="2">Numéro de profil de dispositif</td></tr>
<tr><td colspan="2">Bits de mode</td><td colspan="2">Bits de type</td><td colspan="2">Bits</td></tr>
<tr><td>31..</td><td>24</td><td>23..</td><td>16</td><td>15..</td><td>0</td></tr>
<tr><td colspan="2">0</td><td colspan="2">1 (variateurs de fréquence)</td><td colspan="2">0 = Profil FC<br>402 = DS 402</td></tr>
</table>
</div>

Tableau 6.2 1000h Type de dispositif

Cet objet est le registre d'erreur du dispositif. Seuls les bits 0 et 5 sont pris en charge. Les deux bits sont actifs (haut) si une alarme est active dans le mot d'alarme 1 ou le mot d'alarme 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit</td><td>Signification</td></tr>
<tr><td>0</td><td>Erreur générique</td></tr>
<tr><td>1</td><td>Courant</td></tr>
<tr><td>2</td><td>Tension</td></tr>
<tr><td>3</td><td>Température</td></tr>
<tr><td>4</td><td>Erreur de communication (débordement, état d'erreur)</td></tr>
<tr><td>5</td><td>Profil de dispositif spécifique</td></tr>
<tr><td>6</td><td>Réservé (toujours zéro)</td></tr>
<tr><td>7</td><td>Fabricant spécifique</td></tr>
</table>
</div>

Tableau 6.3 1001h Registre d'erreur

### 6.2.3 1006h Durée du cycle de communication

Cet objet définit l'intervalle de temps de cycle de communication en μs. Cet objet est réinitialisé à sa valeur par défaut par l'objet 1011h. Cet objet est défini à partir du MN.

<span id="page-32"></span>

### 6.2.4 1008h Nom du dispositif du fabricant

Cet objet contient le nom du dispositif tel que défini au par. 15-40 Type. FC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice</td><td>Signification</td></tr>
<tr><td>1008h</td><td>par exemple, FC 302</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1010h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1010h 1</td><td>Enregistrer les paramètres de l'option</td></tr>
<tr><td>1010h 2</td><td>Tout</td></tr>
<tr><td>1010h 3</td><td>Non pris en charge</td></tr>
</table>
</div>

Tableau 6.5 1010h Enregistrer les paramètres

En écrivant la valeur « save » (0x65766173) dans le sousindice 1, tous les paramètres du variateur de fréquence de l'ensemble des process sont sauvegardés dans la mémoire non volatile et toutes les autres valeurs sont rejetées.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1011h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1011h 1</td><td>Restaurer tous les paramètres par défaut et redémarrer</td></tr>
</table>
</div>

Tableau 6.6 1011h Restaurer les paramètres par défaut

En écrivant la valeur « load » (0x64616F6C), tous les paramètres du variateur de fréquence de l'ensemble des process sont ramenés à leurs valeurs par défaut, à l'exception des paramètres de communication. Toutes les autres valeurs sont rejetées et le code d'annulation 0x08000020 est renvoyé. Le variateur de fréquence doit subir un cycle de puissance avant que les modifications soient actives, et le moteur doit être en roue libre ou arrêté.

### 6.2.9 1018h Objet identité

Cet objet contient des informations générales sur le dispositif.

L'identifiant du fournisseur (sous-indice 1h) contient une valeur unique attribuée à chaque fabricant.

Le code produit spécifique au fabricant (sous-indice 2h) identifie une version de dispositif précise.

Le numéro de révision spécifique au fabricant (sous-indice 3h) comporte un numéro de révision majeur et un numéro de révision mineur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1018h 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1018h 1</td><td>Identifiant du fournisseur</td></tr>
<tr><td>1018h 2</td><td>Code produit</td></tr>
<tr><td>1018h 3</td><td>Numéro de révision (numéro de révision majeur et numéro de révision mineur)</td></tr>
<tr><td>1018h 4</td><td>Numéro de série</td></tr>
</table>
</div>

Tableau 6.7 1018h Objet identité

<span id="page-33"></span>

### 6.2.10 1020h CFM_VerifyConfiguration_REC

Cet objet contient la date et l'heure locales de la configuration des dispositifs. Les valeurs de l'objet sontdéfinies par le nœud gestionnaire ou l'outil de configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1020h 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1020h 1</td><td>ConfDate_U32, jours depuis le 1er janvier 1984</td></tr>
<tr><td>1020h 2</td><td>ConfTime_U32, millisecondes après minuit</td></tr>
<tr><td>1020h 3</td><td>ConfId_U32, attribué par l'outil de configuration</td></tr>
<tr><td>1020h 4</td><td>VerifyConfInvalid_BOOL, la valeur FAUX indique que la configuration n'a pas été modifiée depuis le dernier enregistrement de ConfId_U32</td></tr>
</table>
</div>

Tableau 6.8 1020h CFM_VerifyConfiguration_REC

### 6.2.13 1300h SDO_SequLayerTimeout_U32

Cet objet fournit une valeur de temporisation en [ms] pour la reconnaissance de l'annulation de la connexion de la couche de séquence SDO. La valeur par défaut est 30000. Cet objet est lié au par. 12-62 SDO Timeout.

### 6.2.14 1400h

### PDO_RxCommParam_16h_REC

Cet objet décrit les attributs de la communication par PDO pour RPDO. Les indices de l'objet décrivent l'identifiant du nœud et la version de mappage PDO. La version de mappage doitêtredéfiniepar l'outil de configuration en fonction du mappage PDO.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Nibble de poids fort</td><td>Nibble de poids faible</td></tr>
<tr><td>Version principale</td><td>Sous-version</td></tr>
</table>
</div>

### 6.2.11 1030h NMT_InterfaceGroup_0h_REC

Tableau 6.11 Structure de la version de mappage

Cet objet sert à configurer et à récupérer les paramètres des interfaces du réseau (physique ou virtuel) par SDO.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1030h 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1030h 1</td><td>InterfaceIndex_U16</td></tr>
<tr><td>1030h 2</td><td>InterfaceDescription_VSTR t</td></tr>
<tr><td>1030h 3</td><td>InterfaceType_U8</td></tr>
<tr><td>1030h 4</td><td>InterfaceMtu_U16</td></tr>
<tr><td>1030h 5</td><td>InterfacePhysAddress_OSTR</td></tr>
<tr><td>1030h 6</td><td>InterfaceName_VSTR</td></tr>
<tr><td>1030h 7</td><td>InterfaceOperStatus_U8</td></tr>
<tr><td>1030h 8</td><td>InterfaceAdminState_U8</td></tr>
<tr><td>1030h 9</td><td>Valid_BOOL</td></tr>
</table>
</div>

Les versions principales différentes des PDO sontrejetées. Les sous-versions différentes des PDO sont acceptées. La version 0 du mappage indique qu'aucune version de mappage n'est disponible.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1400h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1400h 1</td><td>NodeID_U8</td></tr>
<tr><td>1400h 2</td><td>MappingVersion_U8</td></tr>
</table>
</div>

Tableau 6.12 1400h PDO_RxCommParam_16h_REC

### 6.2.15 1600h PDO_RxCommParam_00h _AU64

Tableau 6.9 1030h NMT_InterfaceGroup_0h_REC

### 6.2.12 1031h NMT_InterfaceGroup_1h_REC

Cet objet sert à configurer et à récupérer les paramètres des interfaces du réseau (physique ou virtuel) par SDO.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1031h 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1031h 1</td><td>InterfaceIndex_U16</td></tr>
<tr><td>1031h 2</td><td>InterfaceDescription_VSTR t</td></tr>
<tr><td>1031h 3</td><td>InterfaceType_U8</td></tr>
<tr><td>1031h 4</td><td>InterfaceMtu_U16</td></tr>
<tr><td>1031h 5</td><td>InterfacePhysAddress_OSTR</td></tr>
<tr><td>1031h 6</td><td>InterfaceName_VSTR</td></tr>
<tr><td>1031h 7</td><td>InterfaceOperStatus_U8</td></tr>
<tr><td>1031h 8</td><td>InterfaceAdminState_U8</td></tr>
<tr><td>1031h 9</td><td>Valid_BOOL</td></tr>
</table>
</div>

Ces indices d'objet décrivent le mappage de l'objet contenu dans la charge utile du RPDO aux entrées du dictionnaire d'objets.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1600h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1600h 1</td><td>12-21 Proc./Ecrit.config.données, Indice [0]</td></tr>
<tr><td>1600h 2</td><td>12-21 Proc./Ecrit.config.données, Indice [1]</td></tr>
<tr><td>1600h 3</td><td>12-21 Proc./Ecrit.config.données, Indice [2]</td></tr>
<tr><td>1600h 4</td><td>12-21 Proc./Ecrit.config.données, Indice [3]</td></tr>
<tr><td>1600h 5</td><td>12-21 Proc./Ecrit.config.données, Indice [4]</td></tr>
<tr><td>1600h 6</td><td>12-21 Proc./Ecrit.config.données, Indice [5]</td></tr>
<tr><td>1600h 7</td><td>12-21 Proc./Ecrit.config.données, Indice [6]</td></tr>
<tr><td>1600h 8</td><td>12-21 Proc./Ecrit.config.données, Indice [7]</td></tr>
<tr><td>1600h 9</td><td>12-21 Proc./Ecrit.config.données, Indice [8]</td></tr>
<tr><td>1600h 10</td><td>12-21 Proc./Ecrit.config.données, Indice [9]</td></tr>
</table>
</div>

Tableau 6.13 1600h PDO_RxCommParam_00h _AU64

Tableau 6.10 1031h NMT_InterfaceGroup_1h_REC

<span id="page-34"></span>

Pour chaque canal PDO, il est possible de mapper jusqu'à dix objets.

L'écart lié à l'adresse de démarrage de la charge utile du PDO et la longueur des données sont fournis pour chaque objet mappé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Écart d'octet</td><td>Nom</td><td>Description</td></tr>
<tr><td>0-1</td><td>Indice</td><td>Indice de l'objet à mapper</td></tr>
<tr><td>2</td><td>Sous-indice</td><td>Sous-indice de l'objet à mapper</td></tr>
<tr><td>3</td><td>Réservé</td><td></td></tr>
<tr><td>4-5</td><td>Écart</td><td>Écart lié au début de la charge utile du PDO (compte de bit)</td></tr>
<tr><td>6-7</td><td>Longueur</td><td>Longueur de l'objet mappé (compte de bit)</td></tr>
</table>
</div>

Tableau 6.14 Description de l'écart d'octet

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td>MSB</td><td></td><td></td><td></td></tr>
<tr><td>Bits</td><td>63 .. 48</td><td>47 .. 32</td><td>31 .. 24</td><td>23 .. 16</td></tr>
<tr><td>Nom</td><td>Longueur</td><td>Écart</td><td>Réservé</td><td>Sous-indice</td></tr>
<tr><td>Codage</td><td>UNSIGNED16</td><td>UNSIGNED16</td><td>-</td><td>UNSIGNED8</td></tr>
<tr><td></td><td>LSB</td><td></td><td></td><td></td></tr>
<tr><td>Bits</td><td>15 .. 0</td><td></td><td></td><td></td></tr>
<tr><td>Nom</td><td>Indice</td><td></td><td></td><td></td></tr>
<tr><td>Codage</td><td>UNSIGNED16</td><td></td><td></td><td></td></tr>
</table>
</div>

### 6.2.17 1A00h

### PDO_TxMappParam_00h_AU64

Ces indices d'objet décrivent le mappage de l'objet contenu dans la charge utile du RPDO aux entrées du dictionnaire d'objets.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1A00h0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1A00h1</td><td>12-22 Proc./Lect.config.données, Indice [0]</td></tr>
<tr><td>1A00h2</td><td>12-22 Proc./Lect.config.données, Indice [1]</td></tr>
<tr><td>1A00h3</td><td>12-22 Proc./Lect.config.données, Indice [2]</td></tr>
<tr><td>1A00h4</td><td>12-22 Proc./Lect.config.données, Indice [3]</td></tr>
<tr><td>1A00h5</td><td>12-22 Proc./Lect.config.données, Indice [4]</td></tr>
<tr><td>1A00h6</td><td>12-22 Proc./Lect.config.données, Indice [5]</td></tr>
<tr><td>1A00h7</td><td>12-22 Proc./Lect.config.données, Indice [6]</td></tr>
<tr><td>1A00h8</td><td>12-22 Proc./Lect.config.données, Indice [7]</td></tr>
<tr><td>1A00h9</td><td>12-22 Proc./Lect.config.données, Indice [8]</td></tr>
<tr><td>1A00h10</td><td>12-22 Proc./Lect.config.données, Indice [9]</td></tr>
</table>
</div>

Tableau 6.17 1A00h PDO_TxMappParam_00h_AU64

Mapper jusqu'à dix objets PDO par canal PDO.

L'écart lié à l'adresse de démarrage de la charge utile du PDO et la longueur des données sont fournis pour chaque objet mappé.

Tableau 6.15  Mappage interne de l'entrée de mappage PDO

### 6.2.16 1800h PDO_TxCommParam_16h_REC

Cet objet décrit les attributs de la communication par PDO pour RPDO. Les indices de l'objet décrivent l'identifiant du nœud et la version de mappage PDO. La version de mappage doitêtredéfiniepar l'outil de configuration en fonction du mappage PDO. L'accès est en lecture/écriture. La version 0 du mappage indique qu'aucune version de mappage n'est disponible.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1400h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1400h 1</td><td>NodeID_U8</td></tr>
<tr><td>1400h 2</td><td>MappingVersion_U8</td></tr>
</table>
</div>

Tableau 6.16 1800h PDO_TxCommParam_16h_REC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Écart d'octet</td><td>Nom</td><td>Description</td></tr>
<tr><td>0-1</td><td>Indice</td><td>Indice de l'objet à mapper</td></tr>
<tr><td>2</td><td>Sous-indice</td><td>Sous-indice de l'objet à mapper</td></tr>
<tr><td>3</td><td>Réservé</td><td></td></tr>
<tr><td>4-5</td><td>Écart</td><td>Écart lié au début de la charge utile du PDO (compte de bit)</td></tr>
<tr><td>6-7</td><td>Longueur</td><td>Longueur de l'objet mappé (compte de bit)</td></tr>
</table>
</div>

Tableau 6.18 Description de l'écart d'octet

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td>MSB</td><td></td><td></td><td></td></tr>
<tr><td>Bits</td><td>63 .. 48</td><td>47 .. 32</td><td>31 .. 24</td><td>23 .. 16</td></tr>
<tr><td>Nom</td><td>Longueur</td><td>Écart</td><td>Réservé</td><td>Sous-indice</td></tr>
<tr><td>Codage</td><td>UNSIGNED16</td><td>UNSIGNED16</td><td>-</td><td>UNSIGNED8</td></tr>
<tr><td></td><td>LSB</td><td></td><td></td><td></td></tr>
<tr><td></td><td>15 .. 0</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Indice</td><td></td><td></td><td></td></tr>
<tr><td></td><td>UNSIGNED16</td><td></td><td></td><td></td></tr>
</table>
</div>

Tableau 6.19 Mappage interne de l'entrée de mappage PDO

<span id="page-35"></span>

### 6.2.18 1C0Ah DLL_CNCollision_REC

Cet objet contient des informations concernant les collisions sur le réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1C0Ah 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1C0Ah 1</td><td>CumulativeCnt_U32</td></tr>
<tr><td>1C0Ah 2</td><td>12-68 Cumulative Counters</td></tr>
<tr><td>1C0Ah 3</td><td>12-68 Cumulative Counters</td></tr>
</table>
</div>

Tableau 6.20 1C0Ah DLL_CNCollision_REC

### 6.2.19 1C0Bh DLL_CNLossSoC_REC

Cet objet contient des informations concernant la perte de SoC sur le réseau.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1C0Bh 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1C0Bh 1</td><td>CumulativeCnt_U32, [2] 12-68 Cumulative Counters</td></tr>
<tr><td>1C0Bh 2</td><td>ThresholdCnt_U32, [2] 12-67 Threshold Counters</td></tr>
<tr><td>1C0Bh 3</td><td>Threshold_U32, [2] 12-66 Threshold</td></tr>
</table>
</div>

### 6.2.21 1F82 NMT_FeatureFlags_U32

Les drapeaux de fonction indiquent les propriétés spécifiques du profil de communication du variateur de fréquence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Bit</td><td>Nom</td><td>Remarque</td></tr>
<tr><td>0</td><td>Isochrone</td><td></td></tr>
<tr><td>1</td><td>SDO par UDP/IP</td><td>Non pris en charge</td></tr>
<tr><td>2</td><td>SDO par ASnd</td><td></td></tr>
<tr><td>3</td><td>SDO par PDO</td><td>Non pris en charge</td></tr>
<tr><td>4</td><td>Service info NMT</td><td>Non pris en charge</td></tr>
<tr><td>5</td><td>Ordres d'état NMT élargi</td><td>Non pris en charge</td></tr>
<tr><td>6</td><td>Mappage PDO dynamique</td><td></td></tr>
<tr><td>7</td><td>Service NMT par UDP/IP</td><td>Non pris en charge</td></tr>
<tr><td>8</td><td>Gestionnaire de configuration</td><td>Non pris en charge</td></tr>
<tr><td>9</td><td>Accès en multiplex</td><td></td></tr>
<tr><td>10</td><td>Configuration de l'ID nœud par SW</td><td>Non pris en charge</td></tr>
<tr><td>11</td><td>Mode Ethernet de base MN</td><td>Non pris en charge</td></tr>
<tr><td>12</td><td>Prise en charge du type 1 de routage</td><td>Non pris en charge</td></tr>
<tr><td>13</td><td>Prise en charge du type 2 de routage</td><td>Non pris en charge</td></tr>
<tr><td>14</td><td>Lecture/écriture SDO de tous par indice</td><td>Non pris en charge</td></tr>
<tr><td>15</td><td>Lecture/écriture SDO de plusieurs paramètres par indice</td><td>Non pris en charge</td></tr>
<tr><td>16..31</td><td>Réservé</td><td></td></tr>
</table>
</div>

Tableau 6.21 1C0Bh DLL_CNLossSoC_REC

Tableau 6.23 Description des bits

### 6.2.20 1C0Fh DLL_CNCRCError_REC

### 6.2.22 1F83h NMT_ EPLVersion_U8

Cet objet contient des informations concernant les « erreurs CRC » sur le réseau. CumulativeCnt_U32 augmente de un à chaque fois qu'une erreur CRC se produit. CumulativeCnt_U32 diminue de un à chaque cycle sans erreur. Lorsque CumulativeCnt_U32 est supérieur ou égal à ThresholdCnt_U32, le variateur affiche un avertissement 34.

L'objet contient la version du profil de communication POWERLINK mis en œuvre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Nibble de poids fort</td><td>Nibble de poids faible</td></tr>
<tr><td>Version principale POWERLINK</td><td>Sous-version POWERLINK</td></tr>
</table>
</div>

Tableau 6.24 Profil de communication mis en œuvre

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1C0Fh 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1C0Fh 1</td><td>CumulativeCnt_U32, [5] 12-68 Cumulative Counters</td></tr>
<tr><td>1C0Fh 2</td><td>ThresholdCnt_U32, [5] 12-67 Threshold Counters</td></tr>
<tr><td>1C0Fh 3</td><td>Threshold_U32, [5] 12-66 Threshold</td></tr>
</table>
</div>

Tableau 6.22 1C0Fh DLL_CNCRCError_REC

### 6.2.23 1F8C NMT_CurrNMTState_U8

Cet objet contient l'état NMT actuel du nœud.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur binaire</td><td>État NMT</td></tr>
<tr><td>0001 1100</td><td>NMT_CS_NOT_ACTIVE (par défaut)</td></tr>
<tr><td>0001 1101</td><td>NMT_CS_PRE_OPERATIONAL_1</td></tr>
<tr><td>0101 1101</td><td>NMT_CS_PRE_OPERATIONAL_2</td></tr>
<tr><td>0110 1101</td><td>NMT_CS_READY_TO_OPERATE</td></tr>
<tr><td>1111 1101</td><td>NMT_CS_OPERATIONAL</td></tr>
<tr><td>0100 1101</td><td>NMT_CS_STOPPED</td></tr>
<tr><td>0001 1110</td><td>NMT_CS_BASIC_ETHERNET</td></tr>
</table>
</div>

Tableau 6.25 État NMT

<span id="page-36"></span>

### 6.2.24 1F93h NMT_EPLNodeID_REC

### 6.2.26 1F99h

### NMT_CNBasicEthernetTimeout_U32

Cet objet contient l'identifiant du nœud POWERLINK.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1F93h 0</td><td>Nombre d'entrées</td></tr>
<tr><td>1F93h 1</td><td>NodeID_U8, [5] 12-68 Cumulative Counters</td></tr>
<tr><td>1F93h 2</td><td>NodeIDByHW_BOOL, affichage commutateur DIP</td></tr>
</table>
</div>

Tableau 6.26 1F93h NMT_EPLNodeID_REC

### 6.2.25 1F98h NMT_CycleTiming_REC

Cet objet contient les paramètres de minutage spécifiques au nœud, qui influencent le minutage du cycle POWERLINK.

Cet objet spécifie le temps en µs pendant lequel l'option doit attendre SoC avant de passer au mode Ethernet de base.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td><td>Remarque</td></tr>
<tr><td>1F99</td><td>NMT_CNBasicE-thernetTimeout_U3 2</td><td>Temps en microse-condes avant de passer au mode Ethernet de base. 5000000 (5 s) par défaut mappé au par. 12-63 Basic Ethernet Timeout</td></tr>
</table>
</div>

Tableau 6.28 Temporisation Ethernet de base

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td><td>Remarque</td></tr>
<tr><td>1F98h 0</td><td>Nombre d'entrées</td><td></td></tr>
<tr><td>1F98h 1</td><td>IsochrTxMax-Payload_U16</td><td>Nombre de bits transmis, 320 = 10 signaux, 32 bits chacun</td></tr>
<tr><td>1F98h 2</td><td>IsochrRxMax-Payload_U16</td><td>Nombre de bits reçus, 320 = 10 signaux, 32 bits chacun</td></tr>
<tr><td>1F98h 3</td><td>PResMaxLatency_U32</td><td>Latence, fixée à 10 (nS)</td></tr>
<tr><td>1F98h 4</td><td>PReqActPay-loadLimit_U16</td><td>Défini par le MN pendant la configuration</td></tr>
<tr><td>1F98h 5</td><td>PResActPay-loadLimit_U16</td><td>Défini par le MN pendant la configuration</td></tr>
<tr><td>1F98h 6</td><td>ASndMaxLatency_U32</td><td>Latence, fixée à 10 (nS)</td></tr>
<tr><td>1F98h 7</td><td>MultiplCycleCnt_U8</td><td>Défini par le MN pendant la configuration</td></tr>
<tr><td>1F98h 8</td><td>AsyncMTU_U16</td><td>Configurable sur une plage de 300 à 1500</td></tr>
</table>
</div>

Tableau 6.27 Paramètres de minutage spécifiques au nœud

### 6.2.27 1F9Ah NMT_HostName_VSTR _U32

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td><td>Signification</td></tr>
<tr><td>1F9A</td><td>NMT_HostName_VSTR</td><td>Mappé au par.<br>12-08 Nom d'hôte</td></tr>
</table>
</div>

Tableau 6.29 Nom d'hôte DNS

### 6.2.28 1F9E NMT_ResetCmd_U8

Cet objet sert à réinitialiser le variateur de fréquence, la communication ou la configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur hex</td><td>Service NMT</td></tr>
<tr><td>FFh</td><td>NMTInvalidService</td></tr>
<tr><td>2Bh</td><td>NMTSwReset</td></tr>
<tr><td>28h</td><td>NMTResetNode</td></tr>
<tr><td>2Ah</td><td>NMTResetConfiguration</td></tr>
<tr><td>29h</td><td>NMTResetCommunication</td></tr>
</table>
</div>

Tableau 6.30 Ordre de reset

<span id="page-37"></span>

## 6.3 2000h-5FFFh Plage des objets spécifiques à Danfoss

### 6.3.1 2000h-5FFFh Plage des objets spécifiques au fournisseur

La plage 2000h à 5FFFh contient les indices permettant l'accès aux paramètres du variateur de fréquence Danfoss. Tous les paramètres du variateur de fréquence sont liés aux indices de cette plage. Le premier indice disponible est l'indice 2001h. Il est lié au paramètre 0-01 Langue du variateur de fréquence. Le reste des indices POWERLINK suivent la même règle : ils correspondent au numéro de paramètre du variateur de fréquence ajouté à 2000h. Par exemple, l'affichage des heures de fonctionnement au par. 15-01 Heures fonction. estcalculé de la manière suivante : 2000h + numéro de paramètre en base hexadécimale = 2000h + 5DD = indice 25DDh. Le fichier XDD ne contient qu'un sous-ensemble des paramètres du variateur de fréquence. Ce sous-ensemble comporte les indices nécessaires à la configuration de la communication par PDO. Tous les paramètres peuvent être lus ou écrits via la communication par SDO du PLC. Le Tableau 6.31 présente quelques indices et leur mappage.

## 6.4 6000- Plage des objets du profil du dispositif

### 6.4.1 6000h-9FFFh Plage du profil standard du dispositif

La plage 6000h à 9FFFh contient les indices spécifiés par la CEI pour divers profils de dispositif. Danfoss POWERLINK prend en charge trois profils : le profil FC, le profil MCO et le profil DS 402 en mode vitesse. Le profil est sélectionné au par. 8-10 Profil mot contrôle (Profil mot contrôle) ou via l'indice 6060h Modes d'exploitation. La plage des profils comporte jusqu'à 13 indices en fonction de la sélection effectuée au par. 8-10 Profil mot contrôle.

Le Tableau 6.32 présente les indices pris en charge en fonction du réglage du par. 8-10 Profil mot contrôle (indice 6060h).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice</td><td>Paramètre</td></tr>
<tr><td>2001h</td><td>0-01 Langue</td></tr>
<tr><td>2002h</td><td>0-02 Unité vit. mot.</td></tr>
<tr><td>2003h</td><td>0-03 Réglages régionaux</td></tr>
<tr><td>..</td><td></td></tr>
<tr><td>2078h</td><td>1-20 Puissance moteur [kW]</td></tr>
<tr><td>2079h</td><td>1-22 Tension moteur</td></tr>
<tr><td>..</td><td></td></tr>
<tr><td>24B1h</td><td>12-01 Adresse IP</td></tr>
<tr><td>24B2h</td><td>12-02 Masque sous-réseau</td></tr>
</table>
</div>

Tableau 6.31 2000h-5FFFh Plage des objets spécifiques au fournisseur

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice</td><td>Nom</td><td>8-10 Profil mot contrôle = Profil FC</td><td>8-10 Profil mot contrôle= MCO</td><td>8-10 Profil mot contrôle= DS 402</td></tr>
<tr><td>603Fh</td><td>Code d'erreur</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6040h</td><td>Mot de contrôle</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6041h</td><td>Mot d'état</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6042h</td><td>Vl_target_velocity</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6043h</td><td>Vl_velocity_demand</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6044h</td><td>Vl_velocity_actual_value</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6046h</td><td>Vl_velocity_min_max_amount</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6048h</td><td>Vl_velocity_acceleration</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6049h</td><td>Vl_velocity_deceleration</td><td>-</td><td>-</td><td>√</td></tr>
<tr><td>6060h</td><td>Modes d'exploitation</td><td>√</td><td>√</td><td>√</td></tr>
<tr><td>6061h</td><td>Modes d'affichage d'exploitation</td><td>√</td><td>√</td><td>√</td></tr>
<tr><td>6502h</td><td>Mode de variateur de fréquence pris en charge</td><td>√</td><td>√</td><td>√</td></tr>
<tr><td>6504h</td><td>Fabricant du variateur de fréquence</td><td>√</td><td>√</td><td>√</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1046h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1046h 1</td><td>vl_velocity_min_max_amount</td></tr>
<tr><td>1046h 2</td><td>vl_velocity_min_amount</td></tr>
</table>
</div>

Tableau 6.33 Tr/min minimum/maximum au niveau de l'arbre moteur

### 6.4.9 6048h vl_velocity_acceleration

L'indice vl_velocity_acceleration spécifie la pente de la rampe d'accélération. Elle est calculée comme le quotient de la différence de vitesse et de la différence de temps. La différence de temps est enregistrée au par. 3-41 Temps d'accél. rampe 1 et celle de vitesse est sauvegardée localement dans la mémoire non volatile des options. Après une mise hors tension, la différence de vitesse est calculée à partir du par. 1-25 Vit.nom.moteur du variateur de fréquence.La valeur affichée peut donc différer de celle du variateur de fréquence mais la valeur de la pente reste la même.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1048h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1048h 1</td><td>Différence de vitesse</td></tr>
<tr><td>1048h 2</td><td>Différence de temps</td></tr>
</table>
</div>

Tableau 6.34 6048h vl_velocity_acceleration

### 6.4.6 6043h vl_velocity_demand

L'indice vl_velocity_demand est la vitesse du système après le contrôleur de rampe. La vitesse est en tr/min.

### 6.4.7 6044h vl_actual_velocity_value

L'indice vl_actual_velocity_value est la vitesse au niveau de l'arbre moteur. Elle est indiquée en tr/min et est obtenue à partir du par. 16-17 Vitesse moteur [tr/min]. La vitesse est en tr/min.

<span id="page-39"></span>

### 6.4.10 6049h vl_velocity_deceleration

L'indice vl_velocity_deceleration spécifie la pente de la rampe de décélération. Elle est calculée comme le quotient de la différence de vitesse et de la différence de temps. La différence de temps est enregistrée au par. 3-42 Temps décél. rampe 1 et celle de vitesse est sauvegardée localement dans la mémoire non volatile des options. Après une mise hors tension, la différence de vitesse est calculée à partir du par. 1-25 Vit.nom.moteur du variateur de fréquence. La valeur affichée peut donc différer de celle du variateur de fréquence mais la valeur de la pente reste la même.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>1049h 0</td><td>Nombre de sous-indices pris en charge</td></tr>
<tr><td>1049h 1</td><td>Différence de vitesse</td></tr>
<tr><td>1049h 2</td><td>Différence de temps</td></tr>
</table>
</div>

### 6.4.13 6502h Mode de variateur de fréquence pris en charge

Cet indice signale à l'utilisateur le mode d'exploitation que le variateur de fréquence peut utiliser. Le bit 1 indique que le variateur de fréquence peut fonctionner en mode vitesse DS 402, le bit 16 en profil FC et le bit 17 en profil MCO.

### 6.4.14 6504h Fabricant du variateur de fréquence

Cet indice affiche le nom du fabricant du variateur de fréquence. Les données sont codées sous forme de chaîne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, sous-indice</td><td>Signification</td></tr>
<tr><td>6504Ch 0</td><td>Fabricant DANFOSS DRIVES</td></tr>
</table>
</div>

Tableau 6.38 6504h Fabricant du variateur (lecture seule)

Tableau 6.35 6049h vl_velocity_deceleration

### 6.4.11 6060h Modes d'exploitation

Cet indice sert à sélectionner le profil Danfoss FC, le profil MCO ou le profil DS 402. Il est lié directement au par. 8-10 Profil mot contrôle. Si cette valeur est modifiée en cours de fonctionnement, l'option indique l'état « Erreur PREOP ».

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, valeur 6060h</td><td>Signification</td></tr>
<tr><td>-2</td><td>Profil MCO (possible uniquement si MCO305 est monté)</td></tr>
<tr><td>-1</td><td>Profil FC</td></tr>
<tr><td>2</td><td>Profil DS 402</td></tr>
</table>
</div>

Tableau 6.36 6060h Modes d'exploitation

### 6.4.12 6061h Modes d'affichage d'exploitation

Cet indice sert à afficher le mode du variateur de fréquence. Ce mode peut être modifié via l'indice 6060. Les valeurs sont identiques à celles utilisées pour l'indice 6060.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Indice, valeur 6061h</td><td>Signification</td></tr>
<tr><td>-2</td><td>Profil MCO (possible uniquement si MCO305 est monté)</td></tr>
<tr><td>-1</td><td>Profil FC</td></tr>
<tr><td>2</td><td>Profil DS 402</td></tr>
</table>
</div>

Tableau 6.37 6061h Modes d'affichage d'exploitation

<span id="page-40"></span>
