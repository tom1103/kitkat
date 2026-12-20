# 7 Plage du profil de communication

La section décrit la disposition générale de la plage de communication EtherCAT prise en charge. Les objets de données de process sont définis dans cette plage.

## 7.2 1000-1FFF Plage des objets de communication

### 7.2.1 1000 - 1FFF Aperçu des objets de communication

|Indice (hex)|Objets (nom symbolique)|Nom|Type|Lecture/écriture|
|---|---|---|---|---|
|1000|VAR|Type de dispositif|UNSIGNED32|ro|
|1001|VAR|Registre d'erreur|UNSIGNED8|ro|
|1002|VAR|Registre d'état du fabricant|UNSIGNED32|ro|
|1003|ARRAY|Champd'erreurprédéfini|UNSIGNED32|ro|
|1008|VAR|Nom du dispositif du fabricant|VISIBLE_STRING|constant|
|1009|VAR|Version du matériel du fabricant|VISIBLE_STRING|constant|
|100A|VAR|Version du logiciel du fabricant|VISIBLE_STRING|constant|
|1010|ARRAY|Enregistrer lesparamètres|UNSIGNED32|rw|
|1011|ARRAY|Restaurer lesparamètrespar défaut|UNSIGNED32|rw|
|1018|RECORD|Objet identité|Identité (23h)|ro|
|1100|VAR|Adresse EtherCAT|UNSIGNED16|ro|
|1110|ARRAY|Adresse MAC virtuelle|UNSIGNED8|ro|
|1111|ARRAY|Info adresse IP virtuelle|UNSIGNED8|rw|
|1616|ARRAY|Recevoir lesparamètres PDO|UNSIGNED32|rw|
|1A16|ARRAY|Transmettre lesparamètres PDO|UNSIGNED32|rw|
|1C00|RECORD|Type degestionnaire de synchronisation|UNSIGNED8|ro|
|1C12|RECORD|Attribution RxPDO|UNSIGNED16|rw|
|1C13|RECORD|Attribution TxPDO|UNSIGNED16|rw|
|2000-5FFF||Plage spécifique au fournisseur|Voir la description||
|6040|VAR|Mot de contrôle|UNSIGNED16|rw|
|6041|VAR|Mot d'état|UNSIGNED16|ro|
|6042|VAR|Vl_vitesse_cible|SIGNED16|rw|
|6043|VAR|Vl_demande_vitesse|SIGNED16|ro|
|6044|VAR|Vl_valeur_réelle|SIGNED16|ro|
|6046|ARRAY|Vl_quantité_min_max_vitesse|UNSIGNED32|ro|
|6048|RECORD|Vl_accélération_vitesse|Voir la description|ro|
|6049|RECORD|Vl_accélération_vitesse|Voir la description|ro|
|604C|ARRAY|Vl_facteur_dimension|UNSIGNED32|rw|
|6060|VAR|Modes d'exploitation|UNSIGNED8|rw|
|6061|VAR|Modes d'affichage d'exploitation|UNSIGNED8|ro|
|6502|VAR|Mode de variateur de fréquencepris en charge|UNSIGNED32|ro|
|6504|VAR|Fabricant du variateur de fréquence|VISIBLE_STRING|ro|

Tableau 7.1 Aperçu des objets de communication

<span id="page-26"></span>

### 7.2.2 1000h Type de dispositif

Cet objet décrit le type de dispositif et sa fonctionnalité. Il comporte un champ de 16 bits décrivant le profil de dispositif utilisé et un autre champ de 16 bits fournissant des informations complémentaires sur la fonctionnalité optionnelle du dispositif.

|Informations c|omplémentaires|Numéro de|profil de|
|---|---|---|---|
|||dispositif||
|Bits de mode|Bits de type|Bits||
|31..<br>24|23..<br>16|15..|0|
|0|1 (variateurs de fréquence)|402||

L'erreur actuelle est composé de deux mots de 16 bits, le plus important des deux indiquant si un avertissement ou une alarme sont définis.

|Bit 0|1, le mot d'alarme 1 indique une alarme active<br>(16-90 Mot d'alarme).|
|---|---|
|Bit 1|1, le mot d'alarme 2 indique une alarme active<br>(16-91 Mot d'alarme 2).|
|Bit 2|0, réservé|
|Bit 3|1, le mot d'avertissement 1 indique un avertissement<br>actif (par. 16-92).|
|Bit 4|1, le mot d'avertissement 2 indique un avertissement<br>actif (par. 16-93).|
|Bits 5-15|0, réservé|

Tableau 7.2 1000h Type de dispositif

**Tableau 7.6**

### 7.2.3 1001h Registre d'erreur

Cet objet est le registre d'erreur du dispositif. Seul le bit 0 est pris en charge. Les autres informations sur les erreurs sont affichées dans l'objet 603Fh.

|Bit|Signification|
|---|---|
|0|Erreurgénérique|

Tableau 7.3 1001h Registre d'erreur

### 7.2.4 1002h Registre d'état du fabricant

Le contenu de cet objet dépend du fabricant et indique l'état du variateur de fréquence.

|Valeur|Signification|
|---|---|
|1|Initialisation|
|2|Avant exploitation|
|3|Redémarrage|
|4|Fonctionnement sûr|
|5|Exploitation|

Tableau 7.4 1002h Registre d'état du fabricant

### 7.2.5 1003h Champ d'erreur prédéfini

Contient l'erreur du variateur de fréquence. En réglant l'indice 0 sur 0, le champ est effacé. En désactivant l'activation de diagnostic (FC p807), l'affichage des valeurs de cet objet est désactivé (elles restent donc sur 0).

|Indice|Signification|
|---|---|
|1003h 0|Nombre d'erreurs enregistrées|
|1003h 1|Erreur actuelle|

Le mot le moins important représente les erreurs éventuelles suivantes :

|Code (hex)|Signification|
|---|---|
|0|Pas depanne|
|1000|Pannegénérale|
|2130|Court-circuit|
|2213|Surcourantpendant démarrage|
|2240|Court-circuit à la terre|
|2310|Surcourant continu|
|2311|Courant à l'intérieur du dispositif, n° 1|
|3100|Tension secteur|
|3130|Panne dephase|
|3210|Surtension dans le dispositif|
|3220|Sous-tension dans le dispositif|
|3300|Tension de sortie|
|4210|Température dispositif excessive|
|4310|Température variateur de fréquence excessive|
|5110|Alimentation tension basse|
|5112|Alimentation +24 V|
|5210|Mesures du circuit|
|6100|Panne logicielle interne|
|7110|Hacheur de freinage|
|8100|Communication|
|8302|Limite de couple|

**Tableau 7.7**

### 7.2.6 1008h Nom du dispositif du fabricant

Cet objet contient le nom du dispositif tel que défini au par. 15-40 Type. FC.

### 7.2.7 1009h Version du matériel du fabricant

Tableau 7.5 1003h Champ d'erreur prédéfini

Cet objet contient la version du matériel FC Danfoss.

<span id="page-27"></span>

### 7.2.8 100Ah Version du logiciel du fabricant

Cet objet contient la version du logiciel Danfoss telle qu'indiquée au par. 15-49 N°logic.carte ctrl..

### 7.2.9 1010h Enregistrer les paramètres

En configuration standard, le contenu des paramètres écrits via le bus de terrain est enregistré dans la mémoire volatile, ce qui signifie que les données modifiées seront perdues après un cycle de puissance. Cet indice permet le stockage non volatile de l'ensemble des paramètres modifiés du variateur de fréquence.

|Indice, sous-indice|Signification|
|---|---|
|1010h 0|Nombre de sous-indicespris en charge|
|1010h 1|Enregistrer lesparamètres de l'option|
|1010h 2|Enregistrer les paramètres de l'option<br>communication|
|1010h 3|Réservé|
|1010h 4|Enregistrer les modifications deprocess|
|1010h 5|Enregistrer les paramètres/tous les process<br>du variateur de fréquence|

Tableau 7.8 1010h Enregistrer les paramètres

En écrivant la valeur « save » (0x65766c173) dans le sousindice 1, tous les paramètres du variateur de fréquence de l'ensemble des process sont sauvegardés dans la mémoire non volatile et toutes les autres valeurs sont rejetées. Le sous-indice 4 fait la même chose pour la modification du process. Cette fonction est gérée dans le par. 12-28 Stock.val.données.

### 7.2.10 1011h Restaurer les paramètres par défaut

Pour restaurer les réglages par défaut d'usine :

1. Écrire la valeur « load » dans le sous-indice 1.

2. Lancer le cycle de puissance suivant manuellement.

3. La valeur par défaut est restaurée.

|Indice, sous-indice|Signification|
|---|---|
|1011h 0|Nombre de sous-indicespris en charge|
|1011h 1|Restaurer tous les paramètres par défaut et|
||redémarrer|
|1011h 2|Restaurer les paramètres liés à la communi-<br>cation|

Tableau 7.9 1011h Restaurer les paramètres par défaut

process sont sauvegardés dans la mémoire non volatile, toutes les autres valeurs sont rejetées et le code d'erreur 0x08000020 est renvoyé. Le variateur de fréquence doit subir un cycle de puissance avant que les modifications soient actives. Ces objets exécutent un ordre d'initialisation dans le par. 14-22 Mod. exploitation.

### 7.2.11 1018h Objet identité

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

Tableau 7.10 1018h Objet identité

### 7.2.12 1100h Adresse EtherCAT

Cet objet contient l'adresse EtherCAT du dispositif attribuée par le maître.

### 7.2.13 1110h Adresse MAC virtuelle

Cet objet contient l'adresse MAC virtuelle nécessaire à la communication EoE.

|Indice, sous-indice|Signification|
|---|---|
|1110h 0|Nombre de sous-indicespris en charge|
|1110h 1|Octet 0 de l'adresse MAC (LSB)|
|1110h 2|Octet 1 de l'adresse MAC|
|1110h 3|Octet 2 de l'adresse MAC|
|1110h 4|Octet 3 de l'adresse MAC|
|1110h 5|Octet 4 de l'adresse MAC|
|1110h 6|Octet 5 de l'adresse MAC (MSB)|

Tableau 7.11 1110h Adresse MAC virtuelle

En écrivant la valeur « load » (0x64616F6C), tous les paramètres du variateur de fréquence de l'ensemble des

<span id="page-28"></span>

### 7.2.14 1111h Info adresse IP virtuelle

Cet objet contient les objets d'information adresse IP virtuelle concernant les adresses IP, les passerelles, les DNS, etc.

|Indice, sous-indice|Signification|Type de données|
|---|---|---|
|1111h 0|Nombre de sous-indices<br>pris en charge|UNSIGNED8|
|1111h 1|Adresse IP|UNSIGNED32|
|1111h 2|Masque sous-réseau|UNSIGNED32|
|1111h 3|Passerellepar défaut|UNSIGNED32|
|1111h 4|Serveur DNS|UNSIGNED32|
|1111h 5|Nom DNS|CHAÎNE|

Tableau 7.12 1111h Info adresse IP virtuelle

Pour le nom DNS, la longueur de chaîne maximale est de 97 caractères. Ce nom est composé du nom de l'hôte et du nom DNS séparés par un point.

### 7.2.15 1C00h Type de gestionnaire de synchronisation

Cet objet contient une liste de tous les gestionnaires de synchronisation configurés et de leurs types.

|Indice, sous-<br>indice|Signification|
|---|---|
|1C00h 0|Nombre d'entrées|
|1C00h 1|Type de gestionnaire de synchronisation Canal<br>1 : écriture boîte aux lettres|
|1C00h 2|Type de gestionnaire de synchronisation Canal<br>2 : lecture boîte aux lettres|
|1C00h 3|Type de gestionnaire de synchronisation Canal<br>3 : écriture données deprocess (sorties)|
|1C00h 4|Type de gestionnaire de synchronisation Canal<br>4 : lecture données deprocess (entrées)|

### 7.2.17 1C13h Attribution TxPDO

Le gestionnaire de synchronisation 3 est utilisé pour les données d'entrée de process. Plusieurs RxPDO peuvent être mappés vers ce gestionnaire de synchronisation. L'objet 1C13h contient la liste de tous les TxPDO.

|Indice, sous-indice|Signification|
|---|---|
|1C00h 0|Nombre d'entrées|
|1C00h 1|RxPDO configurable|

Tableau 7.15 1C13h Attribution TxPDO

## 7.3 2000-5FFF Plage des objets spécifiques à Danfoss

### 7.3.1 2000h-5FFFh Plage des objets spécifiques à Danfoss

La plage 2000h à 5FFFh contient les indices permettant l'accès aux paramètres du FC Danfoss. Tous les paramètres du variateur de fréquence sont liés aux indices de cette plage. Le premier indice disponible est l'indice 2001h. Il est lié au paramètre 1 du variateur de fréquence (langue). Le reste des indices EtherCAT suivent la même règle : ils correspondent au numéro de paramètre du variateur de fréquence ajouté à 2000h. Par exemple, l'affichage des heures de fonctionnement au par. 15-01 Heures fonction. est calculée de la manière suivante : 2000h + numéro de paramètre en base hexadécimale = 2000h + 5DD = indice 25DD. Le fichier xml ne contient qu'un sous-ensemble des paramètres du variateur de fréquence. Ce sous-ensemble comporte les indices nécessaires à la configuration de la communication par PDO. Si la liste complète est requise, elle peut être lue à partir du variateur de fréquence. Cette liste offre accès à tous les paramètres. Cela génère les informations adéquates concernant l'option installée aux emplacements B et C. Le Tableau 7.16 présente quelques indices et leur mappage.

Tableau 7.13 1C00h Type de gestionnaire de synchronisation

### 7.2.16 1C12h Attribution RxPDO

Le gestionnaire de synchronisation 2 est utilisé pour les données de sortie de process. Plusieurs RxPDO peuvent être mappés vers ce gestionnaire de synchronisation. L'objet 1C12h contient la liste de tous les RxPDO.

|Indice, sous-indice|Signification|
|---|---|
|1C00h 0|Nombre d'entrées|
|1C00h 1|RxPDO configurable|

Tableau 7.14 1C12h Attribution RxPDO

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

Tableau 7.16 2000h-5FFFh Plage des objets spécifiques aux fournisseur

<span id="page-29"></span>

## 7.4 6000- Plage des objets du profil du dispositif

### 7.4.1 6000h-9FFFh Plage du profil standard du dispositif

La plage 6000h à 9FFFh contient les indices spécifiés par l'ETG (groupe d'utilisateurs EtherCAT) pour divers profils de dispositif. L'EtherCAT Danfoss prend en charge trois

profils : le profil FC, le profil MCO et le profil DS 402 en mode vitesse. Le profil est sélectionné au par. 8-10 Profil mot contrôle (Profil mot contrôle) ou via l'indice 6060h Modes d'exploitation. La plage des profils comporte jusqu'à 13 indices en fonction de la sélection effectuée au par. 8-10 Profil mot contrôle.

Le Tableau 7.17 présente les indices pris en charge en fonction du réglage du par. 8-10 Profil mot contrôle (indice 6060h).

|Indice|Nom|8-10 Profil mot contrôle=<br>Profil FC|8-10 Profil mot contrôle=<br>MCO|8-10 Profil mot contrôle=<br>DS 402|
|---|---|---|---|---|
|6040h|Mot de contrôle|-|-|√|
|6041h|Mot d'état|-|-|√|
|6042h|Vl_vitesse_cible|-|-|√|
|6043h|Vl_demande_vitesse|-|-|√|
|6044h|Vl_effort_vitesse|-|-|√|
|6046h|Vl_quantité_min_max_vitesse|-|-|√|
|6048h|Vl_accélération_vitesse|-|-|√|
|6049h|Vl_décélération_vitesse|-|-|√|
|604Ch|Vl_facteur_dimension|-|-|√|
|6060h|Modes d'exploitation|√|√|√|
|6061h|Modes d'affichage d'exploitation|√|√|√|
|6502h|Mode de variateur de fréquencepris en charge|√|√|√|
|6504h|Fabricant du variateur de fréquence|√|√|√|

Tableau 7.17 6000h-9FFFh Plage du profil standard du dispositif

### 7.4.2 6040h Mot de contrôle

### 7.4.5 6043h Vl_demande_vitesse

Cet objet contient le mot de contrôle conformément au DS 402. Le mot de contrôle est composé de 16 bits utilisés pour commander le variateur de fréquence (p. ex. démarrage, arrêt, réinitialisation). Le mot de contrôle est décrit à la section 6.4 Profil de contrôle DS 402.

L'indice Vl_demande_vitesse est la vitesse du système après le contrôleur de rampe. La vitesse est indiquée en tr/min et est mise à l'échelle par le facteur de dimension de l'indice 604Ch.

### 7.4.6 6044h Vl_valeur_réelle

### 7.4.3 6041h Mot d'état

Cet objet contient le mot d'état conformément au DS 402. Le mot de contrôle est composé de 16 bits utilisés pour indiquer l'état du variateur de fréquence (p. ex. marche, rampe, vitesse). Le mot d'état est décrit à la section 6.4 Profil de contrôle DS 402.

### 7.4.4 6042h Vl_vitesse_cible

L'indice Vl_vitesse_cible est la vitesse requise du système. La vitesse est indiquée en tr/min et est mise à l'échelle par le facteur de dimension de l'indice 604Ch.

L'indice Vl_valeur_réelle est la vitesse au niveau de l'arbre moteur. Elle est indiquée en tr/min et est obtenue à partir du par. 16-17 Vitesse moteur [tr/min].

### 7.4.7 6046h Vl_quantité_min_max_vitesse

L'indice Vl_quantité_min_max_vitesse représente les vitesses minimale et maximale en tr/min au niveau de l'arbre moteur. Ces deux valeurs sont obtenues à partir des par. 3-02 Référence minimale et 3-03 Réf. max.. Les valeurs affichées aux par. 3-02 Référence minimale et 3-03 Réf. max. sont tronquées.

<span id="page-30"></span>

### 7.4.8 6048h Vl_accélération_vitesse

L'indice Vl_accélération_vitesse spécifie la pente de la rampe d'accélération. Elle est calculée comme le quotient de la différence de vitesse et de la différence de temps. La différence de temps est enregistrée au par. 3-41 Temps d'accél. rampe 1 et celle de vitesse est sauvegardée localement dans la mémoire non volatile des options. Après une mise hors tension, la différence de vitesse est calculée à partir du par. 1-25 Vit.nom.moteur du variateur de fréquence. La valeur affichée peut donc différer de celle du variateur de fréquence mais la valeur de la pente reste la même.

|Indice, sous-indice|Signification|
|---|---|
|1048h 0|Nombre de sous-indicespris en charge|
|1048h 1|Différence de vitesse|
|1048h 2|Différence de temps|

### 7.4.11 6060h Modes d'exploitation

Cet indice sert à sélectionner le profil FC Danfoss, le profil MCO ou le profil DS 402. Il est lié directement au par. 8-10 Profil mot contrôle. Si cette valeur est modifiée en cours de fonctionnement, l'option indique l'état « Erreur PREOP ».

|Indice, valeur|Signification|
|---|---|
|6060h||
|-2|Profil MCO (possible uniquement si MCO305|
||est monté)|
|-1|Profil FC|
|2|Profil DS 402|

Tableau 7.21 6060h Modes d'exploitation

### 7.4.12 6061h Modes d'affichage d'exploitation

Tableau 7.18 6048h Vl_accélération_vitesse

### 7.4.9 6049h Vl_décélération_vitesse

L'indice Vl_décélération_vitesse spécifie la pente de la rampe de décélération. Elle est calculée comme le quotient de la différence de vitesse et de la différence de temps. La différence de temps est enregistrée au par. 3-42 Temps décél. rampe 1 et celle de vitesse est sauvegardée localement dans la mémoire non volatile des options. Après une mise hors tension, la différence de vitesse est calculée à partir du par. 1-25 Vit.nom.moteur du variateur de fréquence. La valeur affichée peut donc différer de celle du variateur de fréquence mais la valeur de la pente reste la même.

|Indice, sous-indice|Signification|
|---|---|
|1049h 0|Nombre de sous-indicespris en charge|
|1049h 1|Différence de vitesse|
|1049h 2|Différence de temps|

Tableau 7.19 6049h Vl_décélération_vitesse

### 7.4.10 604Ch Vl_facteur_dimension

L'indice Vl_facteur_dimension configure le numérateur et le dénominateur du facteur. Il permet d'inclure l'engrenage dans le calcul ou de mettre à l'échelle des unités spécifiques de l'utilisateur. Il influe sur les indices Vl_vitesse_cible et sur ceux de type Vl_..._vitesse.

|Indice, sous-indice|Signification|
|---|---|
|104Ch 0|Nombre de sous-indicespris en charge|
|104Ch 1|Numérateur|
|104Ch 2|Dénominateur|

Cet indice sert à afficher le mode du variateur de fréquence. Ce mode peut être modifié via l'indice 6060. Les valeurs sont identiques à celles utilisées pour l'indice 6060.

|Indice, valeur 6061h|Signification|
|---|---|
|-1|Affichage du modepar défaut|

Tableau 7.22 6061h Modes d'affichage d'exploitation

### 7.4.13 6502h Mode de variateur de fréquence pris en charge

Cet indice signale à l'utilisateur le mode d'exploitation que le variateur de fréquence peut utiliser. Le bit 1 indique que le variateur de fréquence peut fonctionner en mode vitesse DS 402, le bit 16 en profil FC et le bit 17 en profil MCO.

### 7.4.14 6504h Fabricant du variateur de fréquence

Les données sont codées sous forme de chaîne.

### Objet d'urgence

Cette section décrit la disposition générale de l'objet d'urgence EtherCAT. L'objet d'urgence sert à indiquer les états d'erreur du variateur de fréquence au maître. Le variateur de fréquence peut être programmé automatiquement pour envoyer l'objet d'urgence en cas d'activation d'une alarme ou d'un avertissement. Il renvoie l'objet d'urgence si l'une des alarmes ou l'un des avertissements est supprimé.

Tableau 7.20 604Ch Vl_facteur_dimension

<span id="page-31"></span>

Aperçu des objets de communication L'objet d'urgence est toujours composé de 8 octets de données, voir le Tableau 7.23 :

![](_img/p0031-04.png){width=311px}

|Bit 0|1, le mot d'alarme 1 indique une alarme active<br>(16-90 Mot d'alarme)|
|---|---|
|Bit 1|1, le mot d'alarme 2 indique une alarme active<br>(16-91 Mot d'alarme 2)|
|Bit 2|0, réservé|
|Bit 3|1, le mot d'avertissement 1 indique un avertissement<br>actif (par. 16-92).|
|Bit 4|1, le mot d'avertissement 2 indique un avertissement<br>actif (par. 16-93).|
|Bits 5-15|0, réservé|

Tableau 7.26 Octet 3

![](_img/p0031-07.png){width=37px}

Tableau 7.27 Octets 4 à 7

Tableau 7.23 Aperçu des objets de communication

|Code (hex)|Signification|
|---|---|
|0|Pas depanne|
|1000|Pannegénérale|
|2130|Court-circuit|
|2213|Surcourantpendant démarrage|
|2240|Court-circuit à la terre|
|2310|Surcourant continu|
|2311|Courant à l'intérieur du dispositif, n° 1|
|3100|Tension secteur|
|3130|Panne dephase|
|3210|Surtension dans le dispositif|
|3220|Sous-tension dans le dispositif|
|3300|Tension de sortie|
|4210|Température dispositif excessive|
|4310|Température variateur de fréquence excessive|
|5110|Alimentation tension basse|
|5112|Alimentation +24 V|
|5210|Mesures du circuit|
|6100|Panne logicielle interne|
|7110|Hacheur de freinage|
|8100|Communication|
|8302|Limite de couple|

Tableau 7.24 Octets 0 et 1

|0|Pas d'erreur|
|---|---|
|1|Erreur active|

Tableau 7.25 Octet 2

<span id="page-32"></span>
