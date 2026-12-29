# 1 Présentation

## 1.1 Objet de ce guide de programmation

Ce guide de programmation propose des informations concernant l’utilisation des paramètres sur le VLT® HVAC Basic Drive FC 101.

Il fournit des informations sur la programmation du variateur ainsi qu’une liste et des descriptions de tous les paramètres.

VLT® est une marque déposée de Danfoss A/S.

## 1.2 Ressources supplémentaires

### 1.2.1 Autres ressources

D’autres ressources sont disponibles pour bien comprendre les fonctions avancées et la programmation des variateurs.

- Le _manuel d’utilisation du VLT® HVAC Basic Drive FC 101_ fournit des informations de base sur l’encombrement, l’installation et la programmation.

- Le _manuel de configuration du VLT® HVAC Basic Drive FC 101_ fournit des informations sur la conception des systèmes de contrôle moteur.

- [Logiciel Danfoss VLT® Energy Box. Sélectionner Téléchargement logiciels sur www.danfoss.com.](https://www.danfoss.com/en/service-and-support/downloads/dds/vlt-energy-box/#tab-overview)

Le logiciel VLT® Energy Box permet d’effectuer des comparaisons de consommation d’énergie entre des applications de pompes et de ventilateurs HVAC entraînées par des variateurs Danfoss, avec différentes méthodes de contrôle du débit. Utiliser cet outil pour prévoir avec précision les coûts, les économies et la période de récupération liés à l’utilisation de variateurs Danfoss sur des ventilateurs HVAC, des pompes et des tours de refroidissement.

[Des publications et des manuels supplémentaires sont disponibles sur le site Web de Danfoss www.danfoss.com.](https://www.danfoss.com)

### 1.2.2 Assistance au logiciel de programmation MCT 10

[Télécharger le logiciel dans la section service et assistance sur www.danfoss.com.](https://suite.mydrive.danfoss.com/content/tools?id=12&lang=EN)

Pendant l’installation du logiciel, saisir le code d’accès 81463800 afin d’activer la fonctionnalité du VLT® HVAC Basic Drive FC 101. Un code de licence n’est pas nécessaire pour utiliser la fonctionnalité du VLT® HVAC Basic Drive FC 101.

La dernière version du logiciel ne contient pas toujours les dernières mises à jour pour les variateurs. Contacter le service commercial local pour obtenir les dernières mises à jour de variateur (sous forme de fichiers *.upd) ou les télécharger dans la section service et assistance sur <u>[www.danfoss.com.](https://suite.mydrive.danfoss.com/content/tools?id=12&lang=EN)</u>

## 1.3 Version de document et de logiciel

Ce guide est régulièrement révisé et mis à jour. Toutes les suggestions d’amélioration sont les bienvenues.

La langue d’origine de ce manuel est l’anglais.

**Tableau 1: Version de document et de logiciel**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Édition</strong></th><th><strong>Remarques</strong></th><th><strong>Version logicielle</strong></th></tr>
<tr><td>AU275648914272, version 0801</td><td>Mise à jour du logiciel.</td><td>6.4x</td></tr>
</table>
</div>

## 1.4 Câblage électrique

**Illustration 1: Dessin schématique du câblage de base**

<span id="page-10"></span>

**REMARQUE**

Il n’y a pas d’accès aux bornes UCC- et UCC+ sur les unités suivantes :

l IP20, 380–480 V, 30–90 kW (40–125 HP)

l IP20, 200–240 V, 15–45 kW (20–60 HP)

- IP20, 525–600 V, 2.2–90 kW (3–125 HP) l IP54, 380–480 V, 22–90 kW (30–125 HP)

<span id="page-11"></span>
