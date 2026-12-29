# 1 Introduction

### 1.1.4 Connaissances préliminaires

## 1.1 Informations générales

### 1.1.1 À propos de ce Manuel

Les chapitres

- 1 Introduction

- 2 Installation

- 3 Méthode de configuration

contiennent les informations essentielles pour une installation et une configuration rapides.

Pour des informations plus détaillées comprenant la gamme complète d'options de process et d'outils de diagnostic, se référer aux chapitres suivants :

La carte d'option Danfoss POWERLINK est conçue pour communiquer avec tout système conforme à la norme POWERLINK. On part du principe que cette technologie est bien connue de l'utilisateur. Toutes les questions concernant le matériel ou le logiciel d'autres fournisseurs, y compris les outils de mise en service, ne sont pas prises en compte dans ce manuel et ne relèvent pas de la responsabilité de Danfoss.

Pour plus d'informations sur les outils de mise en service ou sur les communications avec des nœuds autres que ceux de Danfoss, il convient de consulter les manuels appropriés.

### 1.1.5 Documentation disponible

- 4 Configurer le maître

- 5 Comment contrôler le variateur de fréquence

- 7 Paramètres

- 8 Exemples d'applications

- 9 Dépannage

#### Terminologie

Dans ce manuel, le terme Ethernet décrit la couche physique du réseau et n'est pas lié au protocole de l'application.

### 1.1.2 Hypothèses de départ

Ce manuel d'utilisation convient si l'option Danfoss POWERLINK est utilisée avec un variateur de fréquence Danfoss Variateur VLT<sup>®</sup> AutomationDrive FC 301/FC 302 ou FCD 302. Le variateur de fréquence installé doit prendre en charge les interfaces décrites dans ce manuel. Respecter rigoureusement toutes les exigences stipulées pour le contrôleur et le variateur de fréquence, ainsi que toutes les limites indiquées dans ce document.

### 1.1.3 Matériel

Ce manuel concerne l'option POWERLINK MCA 123, référence 130B5546 (non tropicalisé) et 130B5646 (tropicalisé conforme).

Le Manuel d'utilisation du Variateur VLT<sup>®</sup> AutomationDrive fournit les informations nécessaires à l'installation et au fonctionnement du variateur de fréquence.

Le Manuel de configuration du Variateur VLT<sup>®</sup> AutomationDrive donne toutes les informations techniques sur la conception du variateur de fréquence et les applications, incluant les options de codeur, résolveur et relais.

- Le Manuel d'utilisation du Variateur VLT<sup>®</sup> AutomationDrive Profibus fournit les informations requises pour le contrôle, le suivi et la programmation du variateur de fréquence via un bus de terrain Profibus.

- Le Manuel d'utilisation du Variateur VLT<sup>®</sup> AutomationDrive DeviceNet fournit les informations requises pour le contrôle, le suivi et la programmation du variateur de fréquence via un bus de terrain DeviceNet.

- Le Manuel d'utilisation du Logiciel de programmation MCT 10 fournit des informations sur l'installation et l'utilisation du logiciel sur un PC.

- Les instructions Variateur VLT<sup>®</sup> AutomationDrive IP21/Type 1 fournissent des informations pour l'installation de l'option IP21/Type 1.

- Les instructions Variateur VLT<sup>®</sup> AutomationDrive 24 V CC Secours fournissent des informations pour l'installation de l'option d'alimentation de secours 24 V CC.

<span id="page-8"></span>

- Le Manuel d'utilisation du Variateur VLT<sup>®</sup> AutomationDrive CANOpen.

- Le Manuel d'utilisation du Variateur VLT<sup>®</sup> AutomationDrive Modbus TCP.

- Le Manuel d'utilisation du MCA 121 Ethernet/IP.

- Le Manuel d'utilisation du MCA 120 PROFINET.

- Le Manuel d'utilisation du MCA 124 EtherCAT.

- Le Manuel d'utilisation du MCA 122 Modbus TCP.

Des documents techniques Danfoss sont aussi disponibles [en ligne sur www.danfoss.com/BusinessAreas/DrivesSo-](http://www.danfoss.com/BusinessAreas/DrivesSolutions/) [lutions/](http://www.danfoss.com/BusinessAreas/DrivesSolutions/)

### 1.1.6 Abréviations

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Abré-viation</td><td>Définition</td></tr>
<tr><td>API</td><td>Actual Packet Interval (intervalle effectif entre les paquets)</td></tr>
<tr><td>ASnd</td><td>AsynchronousSend (envoi asynchrone)</td></tr>
<tr><td>CC</td><td>Carte de commande</td></tr>
<tr><td>CTW</td><td>Mot de contrôle</td></tr>
<tr><td>DCP</td><td>Protocole de découverte et de configuration</td></tr>
<tr><td>DHCP</td><td>Dynamic Host Configuration Protocol (protocole de configuration dynamique d'hôte)</td></tr>
<tr><td>CEM</td><td>Compatibilité électromagnétique</td></tr>
<tr><td>E/S</td><td>Entrées et sorties</td></tr>
<tr><td>IP</td><td>Internet Protocol (protocole Internet)</td></tr>
<tr><td>PDO</td><td>Process Data Object (objet de données process)</td></tr>
<tr><td>LCP</td><td>Panneau de commande local</td></tr>
<tr><td>LED</td><td>Diode électroluminescente</td></tr>
<tr><td>LSB</td><td>Least Significant Bit (bit de poids faible)</td></tr>
<tr><td>MAV</td><td>Main Actual Value (valeur effective principale – sortie réelle)</td></tr>
<tr><td>MN</td><td>Managing Node (nœud gestionnaire)</td></tr>
<tr><td>MSB</td><td>Most Significant Bit (bit de poids fort)</td></tr>
<tr><td>MRV</td><td>Main Reference Value (valeur de référence principale)</td></tr>
<tr><td>N/A</td><td>Non applicable</td></tr>
<tr><td>PC</td><td>Ordinateur personnel</td></tr>
<tr><td>PCD</td><td>Données de contrôle de process</td></tr>
<tr><td>PLC</td><td>Contrôleur logique programmable</td></tr>
<tr><td>PNU</td><td>Numéro du paramètre</td></tr>
<tr><td>REF</td><td>Référence (= MRV)</td></tr>
<tr><td>SDO</td><td>Service Data Object (objet de données service)</td></tr>
<tr><td>SoC</td><td>Start of Cycle (trame Début de cycle)</td></tr>
<tr><td>SoA</td><td>Start Of Asynchronous (Début de période asynchrone)</td></tr>
<tr><td>STW</td><td>Mot d'état</td></tr>
</table>
</div>

Tableau 1.1 Aperçu des abréviations

<span id="page-9"></span>
