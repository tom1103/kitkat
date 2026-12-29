# 1 Présentation

## 1.1 Objet de ce guide d’installation

Ce manuel fournit des informations pour l’installation et la mise en service sûres du VLT® Safety OptionMCB 152 pour la communication PROFIsafe.

Ce guide d’installation est uniquement réservé au personnel qualifié. Le personnel doit bien connaître les variateurs de série VLT<sup>Æ</sup> . Lire et suivre ce guide d’installation avant l’installation, et respecter les instructions afin de garantir une installation sûre. Garder ce manuel à proximité du variateur, à tout moment.

## 1.2 Marques

VLT<sup>Æ</sup> est une marque déposée de Danfoss A/S.

## 1.3 Ressources supplémentaires

D’autres ressources et informations sont disponibles pour bien comprendre les fonctions avancées et la programmation des variateurs.

- Les manuels d’utilisation du VLT® AutomationDrive FC 301/FC 302 et du VLT® Decentral Drive FCD 302 donnent les informations nécessaires à l’installation et à la mise en service du variateur pour des applications données.

- Le guide d’installation du VLT® PROFINET MCA 120 indique comment installer l’option PROFINET.

- Le manuel d’utilisation du VLT® Motion Control Tool MCT 10 décrit comment configurer l’option de sécurité à l’aide du logiciel de programmation MCT 10.

- Le manuel d’utilisation de Safe Torque Off des variateurs de fréquence VLT® décrit comment utiliser les variateurs de série VLT® FC dans des applications de sécurité fonctionnelle.

Les documents techniques pour d’autres options de produit sont disponibles su[r www.danfoss.com.](https://www.danfoss.com/en/search/?query=VLT%C2%AE%20Safety%20Option%20MCB%20152&filter=documentationLanguage%3Aen_en%2CdocumentationArchived%3Afalse)

## 1.4 Version de document

Ce guide d’installation est régulièrement révisé et mis à jour. Toutes les suggestions d’amélioration sont les bienvenues. La langue d’origine de ce manuel est l’anglais.

**Tableau 1: Version de document**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Révision</strong></th><th><strong>Remarques</strong></th></tr>
<tr><td>AN327351953089, version 0101</td><td>Désormais disponible pour VLT® Decentral Drive FCD 302.<br>Manuel d’utilisation modifié en guide d’installation.</td></tr>
</table>
</div>

## 1.5 Vue d’ensemble des produits

### 1.5.1 Utilisation prévue

Le VLT® Safety OptionMCB 152 a été conçu pour activer et désactiver les fonctions de sécurité d’un variateur via le bus de terrain PROFIsafe. Pour utiliser le bus de terrain, l’option VLT® PROFINET MCA 120 doit être installée. Les fonctions de sécurité de l’option de sécurité sont mises en œuvre conformément à la norme EN CEI 61800-5-2. L’option de sécurité :

- active les fonctions de sécurité à la demande ;

- envoie des informations d’état au système de contrôle de la sécurité via un bus de terrain PROFINET connecté ;

- active l’état de sécurité lorsque l’option détecte des défauts.

Le système de contrôle de la sécurité :

- active les fonctions de sécurité via l’entrée de l’option de sécurité et/ou via le bus de terrain de sécurité ;

- évalue les signaux provenant de dispositifs de sécurité tels que :

   - boutons-poussoirs d’arrêt d’urgence

   - interrupteur magnétique sans contact

   - interrupteur d’interverrouillage

   - barrières immatérielles

<span id="page-10"></span>

![](_img/p0010-03.png){width=68px}

Les dispositifs de sécurité sont connectés aux entrées digitales de l’option de sécurité ou de l’entrée digitale du PLC.

- Assure une connexion sûre entre l’option de sécurité et un système de contrôle de la sécurité.

- Assure la détection des défauts sur le signal entre un système de contrôle de la sécurité et l’option de sécurité, lors de l’activation des fonctions de sécurité (courts-circuits entre les contacts, courts-circuits).

![](_img/p0010-07.png){width=237px}

**Illustration 1: FC 302 avec VLT® Safety Option MCB 152 et option de bus de terrain**

### 1.5.2 Fonctionnalités de l’unité

L’option de sécurité présente les fonctionnalités suivantes :

- Fonctions de sécurité : Safe Torque Off (STO) selon la norme EN CEI 61800-5-2

- Communication PROFIsafe version 2.4

- Deux entrées digitales à deux voies :

   - activation de la fonction de sécurité

   - surveillance

   - comportement de reset configurable (reset manuel ou automatique).

- Indication d’état à LED

- Tension d’alimentation

   - Fournie en interne par le variateur

      - Sortie 24 V CC disponible pour les capteurs de sécurité

- Sortie de sécurité S37

### 1.5.3 Éléments fournis

- VLT® Safety Option MCB 152

- Guide d’installation du VLT® Safety Option MCB 152

### 1.5.4 Séries de variateurs compatibles

Le VLT® Safety OptionMCB 152 est une option B standard compatible avec :

- VLT® AutomationDrive FC 302

- VLT® Decentral Drive FCD 302

<span id="page-11"></span>

![](_img/p0011-03.png){width=68px}

### 1.5.5 Vue frontale

![](_img/p0011-05.png){width=313px}

**Illustration 2: Vue frontale du VLT® Safety Option MCB 152**

### 1.5.6 Exigences matérielles et logicielles

Les versions logicielles suivantes sont nécessaires au minimum pour utiliser le VLT® Safety OptionMCB 152 :

- Version 7.0 du logiciel du LCP

- Version 7.26 du microprogramme du VLT® AutomationDrive FC 302

- Version 8.23 du microprogramme du VLT® Decentral Drive FCD 302

- Version 3.0 du logiciel PROFINET

- Version 3.23 du logiciel du VLT® Motion Control Tool MCT 10. Une clé de licence est requise pour utiliser l’ensemble des caractéristiques.

## 1.6 Conformité et certifications

Le VLT® Safety OptionMCB 152 est certifié pour être utilisé dans des applications de sécurité jusqu’à :

- SIL 2 selon les normes EN CEI 61508 et EN CEI 62061

- Niveau de performance PL d

- Catégorie 3 selon la norme EN ISO 13849-1

Les exigences de sécurité reposent sur les normes en vigueur au moment de la certification. Le VLT® Safety OptionMCB 152 est approuvé pour être utilisé dans des applications liées à la sécurité dans lesquelles l’état hors tension est considéré comme l’état de sécurité. Tous les exemples relatifs aux E/S donnés dans ce manuel ont pour objet d’atteindre, comme état de sécurité, une mise hors tension.

Homologations

![](_img/p0011-21.png){width=83px}

Le MCB 152 est testé et certifié par PNO.

<span id="page-12"></span>

![](_img/p0012-03.png){width=68px}

## 1.7 Mise au rebut

Ne pas jeter d’équipement contenant des composants électriques avec les ordures ménagères. Un tel équipement doit être collecté séparément conformément à la législation locale en vigueur.

<span id="page-13"></span>

![](_img/p0013-03.png){width=68px}
