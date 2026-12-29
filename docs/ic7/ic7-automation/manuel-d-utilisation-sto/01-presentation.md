# 1 Présentation

## 1.1 Objet de ce manuel d’utilisation

Ce manuel d’utilisation fournit des informations sur les fonctions de sécurité fonctionnelle des variateurs iC7 et s’adresse aux utilisateurs connaissant déjà la série Danfoss iC7. Il complète les manuels spécifiques aux variateurs.

Le manuel comprend des instructions sur la manière de vérifier que les fonctions de sécurité fonctionnelles intégrées sont actives, et de configurer les fonctions de sécurité.

## 1.2 Ressources supplémentaires

Des ressources supplémentaires sont disponibles pour permettre de mieux comprendre les caractéristiques, et d’installer et d’utiliser les produits de la série iC7 en toute sécurité :

- Guides de sécurité fournissant des informations de sécurité importantes relatives à l’installation des variateurs et convertisseurs de puissance de la série iC7.

- Guides d’installation couvrant l’installation mécanique et électrique des variateurs, convertisseurs de puissance ou options d’extension fonctionnelle.

- Manuels de configuration fournissant des informations techniques qui permettent de comprendre les capacités des variateurs ou convertisseurs de puissance de la série iC7 pour une intégration dans des systèmes de contrôle et de surveillance de moteur.

- Manuels d’utilisation, qui contiennent des instructions sur les options de commande et d’autres composants du variateur.

- Guides d’application fournissant des consignes sur la configuration du variateur ou convertisseur de puissance pour une utilisation finale spécifique. Des guides d’application pour les ensembles d’applications logicielles fournissent également une vue d’ensemble des paramètres et des plages de valeurs pour le fonctionnement des variateurs et convertisseurs de puissance, des exemples de configuration avec les réglages des paramètres recommandés, et des étapes de dépannage.

- _Bon à savoir sur les variateurs de fréquence_ , téléchargeable sur <u>[www.danfoss.com.](https://www.danfoss.com)</u>

- [D’autres publications, schémas et guides supplémentaires sont disponibles sur www.danfoss.com.](https://www.danfoss.com)

[Les dernières versions des manuels de produit Danfoss peuvent être téléchargées sur https://www.danfoss.com/en/service-and-support/](https://www.danfoss.com/en/service-and-support/documentation/) <u>[documentation/.](https://www.danfoss.com/en/service-and-support/documentation/)</u>

## 1.3 Abréviations

**Tableau 1: Abréviations liées à la sécurité fonctionnelle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abréviation</strong></th><th><strong>Référence</strong></th><th><strong>Description</strong></th></tr>
<tr><td>FIT</td><td>–</td><td>Taux de panne.<br>1 FIT correspond à une panne par 1E9 heures de fonctionnement.</td></tr>
<tr><td>HFT</td><td>EN CEI 61508-4</td><td>Tolérance aux défauts du matériel : HFT = n signifie que n+1 dé-fauts peuvent entraîner une perte de la fonction de sécurité.</td></tr>
<tr><td>MTTFd</td><td>EN ISO 13849-1</td><td>Durée moyenne de fonctionnement avant une panne dangereuse. Unité : Années. Années divisées en faible, moyenne et élevée.</td></tr>
<tr><td>PFH</td><td>EN CEI 61508-4</td><td>Probabilité de panne dangereuse par heure.<br>Prendre en compte cette valeur si le dispositif de sécurité fonc-tionne à forte sollicitation ou en mode de fonctionnement continu, lorsque la fréquence des demandes de fonctionnement sur un système lié à la sécurité est supérieure à une fois par an.</td></tr>
<tr><td>PFD</td><td>EN CEI 61508-4</td><td>Probabilité moyenne de panne à la sollicitation : valeur utilisée pour un fonctionnement à faible demande.</td></tr>
</table>
</div>

<span id="page-8"></span>

**Tableau 1: Abréviations liées à la sécurité fonctionnelle -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abréviation</strong></th><th><strong>Référence</strong></th><th><strong>Description</strong></th></tr>
<tr><td>PL</td><td>EN ISO 13849-1</td><td>Niveau de performance utilisé pour spécifier la capacité de pièces liées à la sécurité des systèmes de contrôle à exécuter une fonc-tion de sécurité dans des conditions prévisibles. Niveaux divisés de a à e.</td></tr>
<tr><td>PLr</td><td>EN ISO 13849-1</td><td>Niveau de performance requis (le niveau de performance requis propre à une fonction de sécurité).</td></tr>
<tr><td>SIL</td><td>EN CEI 61508-4</td><td>Niveau d’intégrité de sécurité</td></tr>
<tr><td>STO</td><td>EN CEI 61800-5-2</td><td>Safe Torque Off</td></tr>
<tr><td>SS1</td><td>EN CEI 61800-5-2</td><td>Arrêt de sécurité 1</td></tr>
</table>
</div>

## 1.4 Marques

PROFIBUS® et PROFINET® sont des marques déposées de PROFIBUS et PROFINET International (PI).

PROFIdrive® est une marque déposée sous licence de PROFIBUS et PROFINET International (PI). PROFIsafe® est une marque déposée sous licence de PROFIBUS et PROFINET International (PI).

## 1.5 Historique des versions

Ce guide est régulièrement révisé et mis à jour. Toutes les suggestions d’amélioration sont les bienvenues.

L’original de ce guide a été rédigé en anglais.

**Tableau 2: Historique des versions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarques</strong></th></tr>
<tr><td>AQ319741840653, version 0501</td><td>Mise à jour pour inclure plus d’informations sur les tests fonctionnels.</td></tr>
<tr><td>AQ319741840653, version 0401</td><td>Mise à jour pour inclure l’option de sécurité fonctionnelle +BEF2 pour les variateurs de fréquence iC7-Automation jusqu’à 1 260 A.</td></tr>
<tr><td>AQ319741840653, version 0301</td><td>Mises à jour mineures. Les informations de cette version sont valables pour les variateurs de fréquence iC7-Automation jusqu’à 1 260 A.</td></tr>
<tr><td>AQ319741840653, version 0201</td><td>Mises à jour mineures. Les informations de cette version sont valables pour les variateurs de fréquence iC7-Automation jusqu’à 106 A.</td></tr>
<tr><td>AQ319741840653, version 0101</td><td>Première version. Les informations de cette version sont valables pour les variateurs de fréquence iC7-Automation jusqu’à 43 A.</td></tr>
</table>
</div>

<span id="page-9"></span>
