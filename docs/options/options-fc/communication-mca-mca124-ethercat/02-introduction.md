# 2 Introduction

### 2.1.1 À propos de ce Manuel

Les utilisateurs débutants peuvent obtenir les informations essentielles pour une installation rapide et sur la configuration aux chapitres suivants :

- 2 Introduction

- 3 Installation

- 4 Méthode de configuration

Pour des informations plus détaillées comprenant la gamme complète d'options de process et d'outils de diagnostic, se référer aux chapitres suivants :

bien connue de l'utilisateur. Toutes les questions concernant le matériel ou le logiciel d'autres fournisseurs, y compris les outils de mise en service, ne sont pas prises en compte dans ce manuel et ne relèvent pas de la responsabilité de Danfoss.

Pour plus d'informations sur les outils de mise en service ou sur les communications avec des nœuds autres que ceux de Danfoss, il convient de consulter les manuels appropriés.

### 2.1.5 Documentation disponible

Documentation disponible pour le FC 301/FC 302

- 5 Configurer le maître

- 6 Comment contrôler le variateur de fréquence

- 8 Paramètres

- 9 Exemples d'applications

10 Dépannage

##### Terminologie :

Dans ce manuel, plusieurs termes sont utilisés pour Ethernet.

- EtherCAT est le terme utilisé pour décrire le protocole EtherCAT.

- Ethernet est le terme courant qui décrit la couche physique du réseau et n'est pas lié au protocole de l'application.

### 2.1.2 Hypothèses de départ

Ce manuel d'utilisation convient si l'option EtherCAT Danfoss est utilisée avec un variateur de fréquence Danfoss FC 301/FC 302. Le contrôleur installé doit prendre en charge les interfaces décrites dans ce document. Respecter rigoureusement toutes les exigences stipulées pour le contrôleur et le variateur de fréquence, ainsi que toutes les limites indiquées dans ce document.

### 2.1.3 Matériel

Ce manuel concerne l'option EtherCAT MCA 124, type n° 130B5546 (non tropicalisé) et 130B5646 (tropicalisé conforme).

### 2.1.4 Connaissances préliminaires

La carte d'option EtherCAT Danfoss est conçue pour communiquer avec tout système conforme à la norme EtherCAT. On part du principe que cette technologie est

- Le Manuel d'utilisation du VLT AutomationDrive, MG33AXYY, fournit les informations nécessaires à l'installation et au fonctionnement du variateur de fréquence.

- Le Manuel de configuration du VLT AutomationDrive, MG33BXYY, donne toutes les informations techniques sur la conception du variateur de fréquence et les applications, incluant les options de codeur, résolveur et relais.

- Le Manuel d'utilisation du VLT AutomationDrive Profibus, MG33CXYY, fournit les informations requises pour le contrôle, le suivi et la programmation du variateur de fréquence via un bus de terrain Profibus.

- Le Manuel d'utilisation du VLT AutomationDrive DeviceNet, MG33DXYY, fournit les informations requises pour le contrôle, le suivi et la programmation du variateur de fréquence via un bus de terrain DeviceNet.

- Le Manuel d'utilisation du VLT AutomationDrive logiciel de programmation MCT 10, MG10RXYY, fournit des informations sur l'installation et l'utilisation du logiciel sur un PC.

- Les instructions du VLT AutomationDrive IP21/Type 1, MI33AXYY, fournissent des informations sur l'installation de l'option IP21/Type 1.

- Les instructions du VLT AutomationDrive 24 V CC Secours, MI33BXYY, fournissent des informations sur l'installation de l'option d'alimentation de secours 24 V CC.

- Le Manuel d'utilisation du VLT AutomationDrive CANOpen, MG33JXYY.

- Le Manuel d'utilisation du VLT AutomationDrive Modbus TCP, MG90PXYY.

- Le Manuel d'utilisation du MCA 121 Ethernet/IP, MG90JXYY.

<span id="page-6"></span>

- Le Manuel d'utilisation du MCA 120 PROFINET, MG90UXYY.

La documentation technique de Danfoss est aussi disponible en ligne à l'adresse : http://www.danfoss.com/ BusinessAreas/DrivesSolutions/.

### 2.1.6 Abréviations

|Abréviation|Définition|
|---|---|
|API|Actual Packet Interval (intervalle effectif entre<br>lespaquets)|
|CC|Carte de commande|
|CTW|Mot contrôle|
|DCP|Protocole de découverte et de configuration|
|DHCP|Dynamic Host Configuration Protocol<br>(protocole de configuration dynamique<br>d'hôte)|
|CEM|Compatibilité électromagnétique|
|E/S|Entrées et sorties|
|IP|Internet Protocol (protocole Internet)|
|PDO|Process Data Object (objet de données<br>process)|
|LCP|Panneau de commande local|
|LED|Diode électroluminescente|
|LSB|Least Significant Bit (bit depoids faible)|
|MAV|Valeur effectiveprincipale (sortie réelle)|
|MSB|Most Significant Bit (bit depoids fort)|
|MRV|Valeur de référenceprincipale|
|N/A|Non applicable|
|PC|Ordinateurpersonnel|
|PCD|Données de contrôle deprocess|
|PLC|Contrôleur logiqueprogrammable|
|PNU|Numéro duparamètre|
|REF|Référence (= MRV)|
|SDO|Service Data Object (objet de données<br>service)|
|STW|Mot d'état|

<span id="page-7"></span>
