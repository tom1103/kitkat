# 1 Introduction

## 1.1 Objet de ce manuel

Ce manuel fournit des informations sur l’utilisation des variateurs de fréquence Danfoss VLT<sup>®</sup> dans des applications de sécurité fonctionnelle. Le manuel inclut des informations sur les normes de sécurité fonctionnelle, sur la fonction Safe Torque Off (STO) des variateurs de fréquence Danfoss VLT<sup>®</sup> , sur l’installation et la mise en service, ainsi que sur l’entretien et la maintenance de la STO.

### VLT<sup>®</sup> est une marque déposée.

## 1.2 Ressources supplémentaires

Ce manuel s’adresse aux utilisateurs déjà familiarisés avec les variateurs de fréquence VLT<sup>®</sup> . Il complète les manuels et consignes disponibles au téléchargement à l’adresse [drives.danfoss.com/knowledge-center/technical-documen-](http://drives.danfoss.com/knowledge-center/technical-documentation/) [tation/. Lire les instructions fournies avec le variateur de](http://drives.danfoss.com/knowledge-center/technical-documentation/) fréquence et/ou l’option du variateur de fréquence avant l’installation de l’unité et respecter ces instructions pour une installation sûre.

## 1.3 Aperçu fonctionnel

### 1.3.1 Introduction

La fonction Safe Torque Off (STO) est un composant du système de contrôle de la sécurité qui empêche le variateur de fréquence de générer la puissance requise pour faire tourner le moteur.

**AVIS!**

**Sélectionner et appliquer correctement les composants du système de contrôle de la sécurité pour obtenir le niveau souhaité de sécurité fonctionnelle. Avant d’intégrer et d’utiliser la STO dans une installation, procéder à une analyse approfondie des risques de l’installation afin de déterminer si la fonctionnalité STO et les niveaux de sécurité sont appropriés et suffisants.**

Le variateur de fréquence VLT<sup>®</sup> est disponible avec :

- Safe Torque Off (STO) selon la norme EN CEI 61800-5-2 ;

- catégorie d’arrêt 0 selon la norme EN 60204-1.

- catégorie 3 de la norme EN ISO 13849-1 ;

- niveau de performance « d » selon la norme EN ISO 13849-1 ;

- SIL 2 selon les normes CEI 61508 et EN 61800-5-2 ;

- SILCL 2 selon la norme EN 62061.

### 1.3.2 Produits concernés et identification

La fonction STO est disponible sur les types de variateurs de fréquence suivants :

- VLT<sup>®</sup> HVAC Drive FC 102

- VLT<sup>®</sup> Refrigeration Drive FC 103

- VLT<sup>®</sup> AQUA Drive FC 202

- VLT<sup>®</sup> AutomationDrive FC 301 à boîtier de taille A1

- VLT<sup>®</sup> AutomationDrive FC 302

- VLT<sup>®</sup> Decentral Drive FCD 302

- VLT<sup>®</sup> Parallel Drive Modules

### Identification

- Confirmer que le variateur de fréquence est configuré avec la fonction STO en vérifiant le code type sur la plaque signalétique (voir le Tableau 1.1).

|**Produit**|**Code type**|
|---|---|
|VLT<sup>®</sup>HVAC Drive FC 102|T ou U au chiffre 18 du code<br>type|
|VLT<sup>®</sup>Refrigeration Drive FC 103|T au chiffre 18 du code type|
|VLT<sup>®</sup>AQUA Drive FC 202|T ou U au chiffre 18 du code<br>type|
|VLT<sup>®</sup>AutomationDrive FC 301 à<br>boîtier de taille A1|T au chiffre 18 du code type|
|VLT<sup>®</sup>AutomationDrive FC 302|X, B ou R au chiffre 18 du<br>code type|
|VLT<sup>®</sup>Decentral Drive FCD 302|X, B ou R au chiffre 18 du<br>code type|
|VLT<sup>®</sup>Parallel Drive Modules|T ou U au chiffre 18 du code<br>type|

**Tableau 1.1 Identification du code type**

Le variateur de fréquence comprend la fonctionnalité STO via la borne de commande 37.

Le variateur de fréquence VLT<sup>®</sup> doté de la fonctionnalité STO a été conçu et approuvé comme acceptable pour les exigences suivantes :

<span id="page-5"></span>

## 1.4 Homologations et certifications

![](_img/p0005-04.png){width=312px}

D’autres homologations et certifications sont disponibles. Contacter le partenaire Danfoss local.

### 1.4.1 Normes appliquées et conformité

L’utilisation de la STO sur la borne 37 oblige l’utilisateur à se conformer à toutes les dispositions de sécurité, à savoir les lois, les réglementations et les directives concernées.

La fonction STO intégrée est conforme aux normes suivantes :

- CEI/EN 60204-1 : 2016 Catégorie d’arrêt 0 – arrêt non contrôlé

- CEI/EN 61508 : 2010 SIL2

- CEI/CE 61800-5-2 : 2016

- CEI/EN 62601 : 2015 SIL CL2

- EN ISO 13849-1 : 2015 Catégorie 3 PL « d »

## 1.5 Symboles, abréviations et conventions

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abréviation</strong></th><th><strong>Référence</strong></th><th><strong>Description</strong></th></tr>
<tr><td>B10d</td><td></td><td>Nombre de cycles jusqu’à ce que 10 % des composants présentent une panne dangereuse (pour composants pneumatiques et électromécaniques).</td></tr>
<tr><td>Cat.</td><td>EN ISO 13849-1</td><td>Catégorie, niveau « B, 1-4 »</td></tr>
<tr><td>CCF</td><td></td><td>Panne de cause commune</td></tr>
<tr><td>DC</td><td></td><td>Couverture de diagnostic divisée en faible, moyenne et élevée.</td></tr>
<tr><td>FIT</td><td></td><td>Taux de panne : 1E-9/heure</td></tr>
<tr><td>HFT</td><td>EN CEI 61508</td><td>Tolérance aux défauts du matériel : HFT = n signiﬁe que n+1 défauts peuvent entraîner une perte de la fonction de sécurité.</td></tr>
<tr><td>MTTFd</td><td>EN ISO 13849-1</td><td>Durée moyenne de fonctionnement avant une panne dangereuse. Unité : années divisées en faible, moyenne et élevée.</td></tr>
<tr><td>PFH</td><td>EN CEI 61508</td><td>Probabilité de panne dangereuse par heure. Prendre en compte cette valeur si le dispositif de sécurité fonctionne à forte sollicitation ou en mode de fonctionnement continu, lorsque la fréquence des demandes de fonctionnement sur un système lié à la sécurité est supérieure à une fois par an.</td></tr>
<tr><td>PFD</td><td>EN CEI 61508</td><td>Probabilité moyenne de panne à la sollicitation : valeur utilisée pour un fonctionnement à faible demande.</td></tr>
<tr><td>PL</td><td>EN ISO 13849-1</td><td>Niveau discret utilisé pour spéciﬁer la capacité de pièces liées à la sécurité de systèmes de contrôle à exécuter une fonction de sécurité dans des conditions prévisibles. Niveaux divisés de a à e.</td></tr>
<tr><td>PLr</td><td></td><td>Niveau de performance requis (le niveau de performance requis propre à une fonction de sécurité).</td></tr>
<tr><td>SIL</td><td>EN CEI 61508<br>EN CEI 62061</td><td>Niveau d’intégrité de sécurité</td></tr>
<tr><td>STO</td><td>EN CEI 61800-5-2</td><td>Safe Torque Oﬀ</td></tr>
<tr><td>SS1</td><td>EN CEI 61800-5-2</td><td>Arrêt de sécurité 1</td></tr>
<tr><td>SRECS</td><td>EN CEI 62061</td><td>Système de commande électrique lié à la sécurité</td></tr>
<tr><td>SRP/CS</td><td>EN ISO 13849-1</td><td>Parties du système de commande liées à la sécurité</td></tr>
<tr><td>PDS/SR</td><td>EN CEI 61800-5-2</td><td>Système de variateur de puissance (associé à la sécurité)</td></tr>
</table>
</div>

**Tableau 1.2 Abréviations liées à la sécurité fonctionnelle**

<span id="page-6"></span>

### Conventions

Les listes numérotées correspondent à des procédures. Les listes à puces fournissent d’autres informations et décrivent les illustrations.

Les textes en italique indiquent :

- Références croisées

- Liens

- Nom du paramètre

- Notes de bas de page

- Groupe de paramètres

- Option de paramètre

- Alarmes/avertissements

Toutes les dimensions dans les schémas sont indiquées en unités de mesure métriques et anglo-saxonnes (entre parenthèses), par exemple : mm (po).L’astérisque (*) indique le réglage par défaut d’un paramètre.

<span id="page-7"></span>
