# 4 Connexion

## 4.1 Connexion du démarreur progressif

Le module Ethernet/IP est alimenté par le démarreur progressif.

**VLT**<sup>®</sup> **Compact Starter MCD 201/MCD 202**

Pour que le module Ethernet/IP accepte les commandes de bus de terrain, installer une liaison entre les bornes N1 et N2 du démarreur progressif.

**AVIS!**

### POUR MCD 500 UNIQUEMENT

**La commande via le réseau de communication par bus de terrain est toujours activée en mode de commande locale et peut être activée ou désactivée en mode de commande à distance (par. 3-2 Comms in Remote (comm. à distance)). Voir le manuel d'utilisation du démarreur progressif concerné pour connaître les détails du paramètre.**

### VLT<sup>®</sup> Soft Starter MCD 500

Si le MCD 500 doit être utilisé en mode Reset, des liaisons d'entrée sont nécessaires entre la borne 18 et les bornes 17 et 25. En mode Hand On, les liaisons ne sont pas requises.

### Connexions du module EtherNet/IP

![](_img/p0010-14.png){width=649px}

**Tableau 4.1 Schémas de raccordement**

## 4.2 Raccordement du réseau

### 4.2.1 Ports Ethernet

Le module Ethernet/IP présente 2 ports Ethernet. Si une seule connexion est requise, l'un ou l'autre des ports peut être utilisé.

### 4.2.2 Câbles

Câbles adaptés à la connexion du module Ethernet/IP :

- Catégorie 5

- Catégorie 6

- Catégorie 6e

### 4.2.3 Précautions CEM

Pour minimiser les interférences électromagnétiques, les câbles Ethernet doivent être séparés des câbles moteur et secteur de 200 mm (7,9 po).

Le câble Ethernet doit croiser les câbles moteur et secteur suivant un angle de 90°.

- Catégorie 5e

<span id="page-11"></span>

![](_img/p0011-03.png){width=303px}

![](_img/p0011-04.png){width=295px}

**Illustration 4.2 Emplacement du MAC ID**

![](_img/p0011-06.png){width=313px}

**Illustration 4.1 Acheminement correct des câbles Ethernet**

### 4.2.4 Établissement du réseau

Le contrôleur doit établir la communication directement avec chaque dispositif pour que le dispositif puisse participer au réseau.

## 4.3 Adressage

Dans un réseau, on peut s'adresser à chaque dispositif à l'aide d'une adresse MAC et d'une adresse IP et lui attribuer un nom symbolique liée à l'adresse MAC.

- Par défaut, il s'agit d'une adresse IP statique (192.168.1.2). Le module prend également en charge l'adressage BootP et DHCP.

- Le nom symbolique est facultatif et doit être configuré dans le dispositif.

- L'adresse MAC est fixée dans le dispositif et est imprimée sur une étiquette à l'avant du module.

<span id="page-12"></span>
