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

|**Abréviation**|**Référence**|**Description**|
|---|---|---|
|FIT|–|Taux de panne.<br>1 FIT correspond à une panne par 1E9 heures de fonctionnement.|
|HFT|EN CEI 61508-4|Tolérance aux défauts du matériel : HFT = n signifie que n+1 dé-<br>fauts peuvent entraîner une perte de la fonction de sécurité.|
|MTTFd|EN ISO 13849-1|Durée moyenne de fonctionnement avant une panne dangereuse.<br>Unité : Années. Années divisées en faible, moyenne et élevée.|
|PFH|EN CEI 61508-4|Probabilité de panne dangereuse par heure.<br>Prendre en compte cette valeur si le dispositif de sécurité fonc-<br>tionne à forte sollicitation ou en mode de fonctionnement<br>continu, lorsque la fréquence des demandes de fonctionnement<br>sur un système lié à la sécurité est supérieure à une fois par an.|
|PFD|EN CEI 61508-4|Probabilité moyenne de panne à la sollicitation : valeur utilisée<br>pour un fonctionnement à faible demande.|

<span id="page-8"></span>

**Tableau 1: Abréviations liées à la sécurité fonctionnelle -** (suite)

|**Abréviation**|**Référence**|**Description**|
|---|---|---|
|PL|EN ISO 13849-1|Niveau de performance utilisé pour spécifier la capacité de pièces<br>liées à la sécurité des systèmes de contrôle à exécuter une fonc-<br>tion de sécurité dans des conditions prévisibles. Niveaux divisés<br>de a à e.|
|PLr|EN ISO 13849-1|Niveau de performance requis (le niveau de performance requis<br>propre à une fonction de sécurité).|
|SIL|EN CEI 61508-4|Niveau d’intégrité de sécurité|
|STO|EN CEI 61800-5-2|Safe Torque Off|
|SS1|EN CEI 61800-5-2|Arrêt de sécurité 1|

## 1.4 Marques

PROFIBUS® et PROFINET® sont des marques déposées de PROFIBUS et PROFINET International (PI).

PROFIdrive® est une marque déposée sous licence de PROFIBUS et PROFINET International (PI). PROFIsafe® est une marque déposée sous licence de PROFIBUS et PROFINET International (PI).

## 1.5 Historique des versions

Ce guide est régulièrement révisé et mis à jour. Toutes les suggestions d’amélioration sont les bienvenues.

L’original de ce guide a été rédigé en anglais.

**Tableau 2: Historique des versions**

|**Version**|**Remarques**|
|---|---|
|AQ319741840653, version 0501|Mise à jour pour inclure plus d’informations sur les tests fonctionnels.|
|AQ319741840653, version 0401|Mise à jour pour inclure l’option de sécurité fonctionnelle +BEF2 pour les variateurs de<br>fréquence iC7-Automation jusqu’à 1 260 A.|
|AQ319741840653, version 0301|Mises à jour mineures. Les informations de cette version sont valables pour les variateurs<br>de fréquence iC7-Automation jusqu’à 1 260 A.|
|AQ319741840653, version 0201|Mises à jour mineures. Les informations de cette version sont valables pour les variateurs<br>de fréquence iC7-Automation jusqu’à 106 A.|
|AQ319741840653, version 0101|Première version. Les informations de cette version sont valables pour les variateurs de<br>fréquence iC7-Automation jusqu’à 43 A.|

<span id="page-9"></span>
