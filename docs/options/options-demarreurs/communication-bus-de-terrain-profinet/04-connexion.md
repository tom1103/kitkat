# 4 Connexion

## 4.1 Connexion du démarreur progressif

Le dispositif est alimenté par le démarreur progressif.

**VLT**<sup>®</sup> **Compact Starter MCD 201/MCD 202**

Pour que le module PROFINET accepte les commandes de bus de terrain, faire un pont entre les bornes A1 et N2 du démarreur progressif.

### VLT<sup>®</sup> Soft Starter MCD 500

Si le MCD 500 doit être utilisé en mode Auto On, des liaisons d'entrée sont nécessaires entre la borne 18 et les bornes 17 et 25. En mode Hand On, les liaisons ne sont pas requises.

**AVIS!**

### POUR MCD 500 UNIQUEMENT

**La commande via le réseau de communication par bus de terrain est toujours activée en mode de commande locale et peut être activée ou désactivée en mode Auto On (par. 3-2 Comms in Remote (comm. à distance)). Voir le manuel d'utilisation du VLT**<sup>®</sup> **Soft Starter MCD 500 pour connaître les détails du paramètre.**

### Connexions du module PROFINET

![](_img/p0010-14.png){width=649px}

**Tableau 4.1 Schémas de raccordement**

<span id="page-11"></span>

## 4.2 Raccordement du réseau

### 4.2.1 Ports Ethernet

Le dispositif présente 2 ports Ethernet. Si une seule connexion est requise, l'un ou l'autre des ports peut être utilisé.

### 4.2.2 Câbles

Câbles adaptés à la connexion du module PROFINET :

- Catégorie 5

- Catégorie 5e

- Catégorie 6

- Catégorie 6e

### 4.2.3 Précautions CEM

Pour minimiser les interférences électromagnétiques, les câbles Ethernet doivent être séparés des câbles moteur et secteur de 200 mm (7,9 po).

Le câble Ethernet doit croiser les câbles moteur et secteur suivant un angle de 90°.

### 4.2.4 Établissement du réseau

Le contrôleur doit établir la communication directement avec chaque dispositif pour que le dispositif puisse participer au réseau.

## 4.3 Protocoles de communication

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>LC-RPC</td><td>Protocole d'appel de procédure à distance</td></tr>
<tr><td>DCP</td><td>Protocole de découverte et de conﬁguration</td></tr>
<tr><td>LLDP</td><td>Protocole standardisé de découverte de réseau</td></tr>
<tr><td>MRP</td><td>Norme pour topologie en anneau</td></tr>
<tr><td>RTC</td><td>Protocole cyclique en temps réel ; Classe 1 et 2 (sans synchronisation), Classe 3 (avec synchronisation)</td></tr>
<tr><td>SNMP</td><td>Protocole simple de gestion de réseau</td></tr>
</table>
</div>

**Tableau 4.2 Protocoles pris en charge par PROFINET**

|DHCP|Protocole de configuration dynamique des<br>hôtes|
|---|---|
|MCR|Relation de communication multidiffusion|
|RTA|Protocole acyclique en temps réel|
|Flexible|Protocole cyclique en temps réel ; Classe 2|
|RT_CLASS_2|avec synchronisation|
|RT_CLASS_UDP|Communication sans synchronisation entre<br>différents sous-réseaux|

**Tableau 4.3 Protocoles non pris en charge par PROFINET**

![](_img/p0011-22.png){width=303px}

La longueur de données maximum de chacune des données d'entrée et de sortie est de 256 octets.

## 4.4 Adressage

Dans un réseau, on peut s'adresser à chaque dispositif à l'aide d'une adresse MAC et d'une adresse IP et lui attribuer un nom symbolique lié à l'adresse MAC.

- Une adresse IP statique (voir chapitre 5.1 Outil de configuration des dispositifs Ethernet) doit être attribuée au module ou une adresse IP peut lui être attribuée par le maître via DCP. Le module PROFINET ne prend pas en charge l'adressage DHCP.

- Le nom symbolique est facultatif et doit être configuré dans le dispositif.

- L'adresse MAC est fixée dans le dispositif et est imprimée sur une étiquette à l'avant du module.

![](_img/p0011-29.png){width=313px}

**Illustration 4.1 Acheminement correct des câbles Ethernet**

<span id="page-12"></span>

![](_img/p0012-03.png){width=295px}

**Illustration 4.2 Emplacement du MAC ID**

<span id="page-13"></span>
