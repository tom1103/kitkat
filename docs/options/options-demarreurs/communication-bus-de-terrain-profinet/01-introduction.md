# 1 Introduction

## 1.1 Objet de ce manuel

Ce guide d'installation fournit des informations sur l'installation du module PROFINET pour VLT<sup>®</sup> Compact Starter MCD 201/MCD 202 et VLT<sup>®</sup> Soft Starter MCD 500. Ce guide d'installation est réservé au personnel qualifié.

Il est présumé que les utilisateurs connaissent :

- les démarreurs progressifs VLT<sup>®</sup> ;

- les protocoles Ethernet ;

- le PC ou le PLC servant de maître dans le système.

Lire les instructions avant l'installation et les respecter afin de garantir une installation sûre.

VLT<sup>®</sup> est une marque déposée.

## 1.2 Ressources supplémentaires

**Ressources disponibles pour le démarreur progressif et le matériel en option :**

- Le Manuel d'utilisation du VLT<sup>®</sup> Compact Starter MCD 200 fournit les informations nécessaires à la configuration et au fonctionnement du démarreur progressif.

- Le Manuel d'utilisation du VLT<sup>®</sup> Soft Starter MCD 500 fournit les informations nécessaires à la configuration et au fonctionnement du démarreur progressif.

Des publications et des manuels supplémentaires sont disponibles auprès de Danfoss. Suivre le lien [drives.danfoss.com/knowledge-center/technical-documen-](http://drives.danfoss.com/knowledge-center/technical-documentation/) [tation/ pour en obtenir la liste.](http://drives.danfoss.com/knowledge-center/technical-documentation/)

## 1.3 Vue d'ensemble des produits

### 1.3.1 Utilisation prévue

Ce guide d'installation fait référence au module PROFINET pour les démarreurs progressifs VLT<sup>®</sup> , référence 175G9905.

Le module PROFINET est destiné à être utilisé avec :

- VLT<sup>®</sup> Compact Starter MCD 201/MCD 202, tension de commande 24 V CA/V CC et 110/240 V CA ;

Le module PROFINET permet à un démarreur progressif Danfoss de se connecter à un réseau Ethernet afin de pouvoir être commandé ou surveillé par un modèle de communication Ethernet.

Une bonne connaissance des protocoles et réseaux Ethernet est nécessaire pour utiliser le dispositif correctement. En cas de difficultés lors de l'utilisation de ce dispositif avec des produits tiers, y compris des PLC, des scanners et des outils de mise en service, contacter le fournisseur correspondant.

## 1.4 Homologations et certifications

![](_img/p0005-25.png){width=312px}

D'autres homologations et certifications sont disponibles. Pour plus d'informations, contacter un partenaire Danfoss local.

## 1.5 Mise au rebut

Ne pas jeter d'équipement contenant des composants électriques avec les ordures ménagères. Il doit être collecté séparément conformément à la législation locale en vigueur.

## 1.6 Symboles, abréviations et conventions

|**Abréviation**|**Définition**|
|---|---|
|DHCP|Dynamic Host Configuration Protocol<br>(protocole de configuration dynamique<br>d'hôte)|
|CEM|Compatibilité électromagnétique|
|IP|Internet Protocol (protocole Internet)|
|LCP|Panneau de commande local|
|LED|Diode électroluminescente|
|LOP|Boîtier de commande local|
|PC|Ordinateur personnel|
|PLC|Contrôleur logique programmable|

**Tableau 1.1 Symboles et abréviations**

- VLT<sup>®</sup> Soft Starter MCD 500, tous modèles.

**AVIS!**

**Le module PROFINET NE convient PAS aux démarreurs compacts MCD 201/MCD 202 dont la tension de commande est 380/440 V CA.**

<span id="page-6"></span>

### Conventions

Les listes numérotées correspondent à des procédures. Les listes à puce fournissent d'autres informations et décrivent les illustrations.

Les textes en italique indiquent :

- Références croisées

- Liens

- Nom du paramètre

- Nom du groupe de paramètres

- Option de paramètre

<span id="page-7"></span>
