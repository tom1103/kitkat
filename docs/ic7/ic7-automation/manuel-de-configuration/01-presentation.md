# 1 Présentation

## 1.1 Objet de ce manuel de configuration

Ce manuel de configuration a été rédigé à l’attention du personnel qualifié, notamment :

- Ingénieurs projets et systèmes.

- Consultants en conception.

- Spécialistes applications et produits.

Le manuel de configuration fournit des informations techniques qui permettent de comprendre les capacités des variateurs iC7 pour une intégration dans des systèmes de contrôle et de surveillance de moteur. Son but est de proposer des considérations de conception et des données de planification pour l’intégration du variateur sur un système. Il s’applique à plusieurs variateurs et options destinés à diverses applications et installations. La consultation des informations détaillées du produit permet, lors de la conception, de développer un système optimal en termes de fonctionnalité et d’efficacité.

Ce guide s’adresse à un public mondial. Par conséquent, chaque fois que cela se produit, les unités SI et impériales sont affichées.

## 1.2 Utilisation prévue

Le variateur est un contrôleur de moteur électronique destiné :

- à la régulation de la vitesse du moteur en fonction du signal de retour du système ou des ordres distants venant de contrôleurs externes. Un système de variateur de puissance est composé d’un variateur CA, d’un moteur et de l’équipement entraîné par le moteur.

- à la surveillance de l’état du moteur et du système.

Le variateur peut aussi servir à protéger le moteur contre la surcharge.

En fonction de la configuration, le variateur peut être utilisé dans des applications autonomes ou intégré à un plus vaste ensemble (appareil ou installation). Le variateur est destiné à une utilisation dans des environnements résidentiels, industriels et commerciaux conformément aux lois et aux normes locales.

**REMARQUE**

- Ce produit peut provoquer des interférences radioélectriques.

- Des mesures d’atténuation supplémentaires peuvent être requises.

**REMARQUE**

##### ABUS PRÉVISIBLE

- Ne pas utiliser le variateur dans des applications qui ne sont pas conformes aux conditions d’exploitation et aux

- environnements spécifiés. Veiller à assurer la conformité avec les conditions stipulées dans _Conditions ambiantes_ .

**REMARQUE**

##### LIMITE DE FRÉQUENCE DE SORTIE

- Compte tenu des réglementations sur le contrôle d’exportation, la fréquence de sortie du variateur est limitée à 590 Hz. Pour les demandes dépassant 590 Hz, contacter Danfoss.

<span id="page-12"></span>

## 1.3 Ressources supplémentaires

Des ressources supplémentaires sont disponibles pour vous aider à comprendre les caractéristiques et à installer et utiliser les produits iC7 en toute sécurité :

- Guides de sécurité fournissant des informations de sécurité importantes relatives à l’installation des variateurs iC7.

- Guides d’installation couvrant l’installation mécanique et électrique des variateurs ou des options d’extension fonctionnelle.

- Manuels d’utilisation, qui contiennent des instructions sur les options de commande et d’autres composants du variateur.

- Guides d’application fournissant des consignes sur la configuration du variateur pour une utilisation finale spécifique. Les guides d’application des ensembles d’application logicielle fournissent également une vue d’ensemble des paramètres et des plages de valeurs pour le fonctionnement des variateurs, des exemples de configuration avec les réglages des paramètres recommandés, et des étapes de dépannage.

- _Bon à savoir sur les variateurs de fréquence_ , téléchargeable sur <u>[www.danfoss.com.](https://www.danfoss.com)</u>

- D’autres publications, schémas et guides supplémentaires sont disponibles sur <u>[www.danfoss.com.](https://www.danfoss.com)</u>

Les dernières versions des manuels de produit Danfoss peuvent être téléchargées sur www.danfoss.com/en/service-and-support/ <u>documentation/.</u>

## 1.4 Matériel d’aide à la planification et à la conception

### 1.4.1 Vue d’ensemble

Danfoss met à disposition des informations exhaustives sur les produits, qui prennent en charge l’ensemble du cycle de vie des produits.

Tous les manuels de configuration, guides d’installation, guides de sécurité, manuels d’utilisation et guides d’application de la série iC7 peuvent être téléchargés sur www.danfoss.com. Il est également possible de commander des guides imprimés.

Pour chaque variateur ou convertisseur de puissance iC7, des dessins 2D et 3D et des schémas de câblage sont disponibles dans des formats de fichier standard. Des fichiers EPLAN contenant des macros, des données techniques et des modèles 3D sont également fournis pour faciliter la conception du système.

Des fichiers de configuration pour les variateurs ou convertisseurs de puissance sont également disponibles. MyDrive® Suite fournit des outils qui prennent en charge l’ensemble du cycle de vie du produit, de la conception du système à l’entretien. MyDrive® Suite est [disponible sur https://suite.mydrive.danfoss.com/.](https://suite.mydrive.danfoss.com/)

Le configurateur de produit facilite la sélection des produits, et, une fois le processus terminé, l’outil propose une liste des documents et accessoires pertinents.

Il est également possible d’accéder à des informations détaillées sur le produit en lisant le code 2D sur l’étiquette du produit.

### 1.4.2 Localisation des informations d’assistance

Des informations complémentaires sont disponibles sur le site Internet de l’entreprise.

**1.** Aller sur <u>www.danfoss.com.</u>

**2.** Sélectionner _Produits_ .

**3.** Sélectionner _Variateurs_ .

**4.** Sélectionner la série de produits, par exemple _Variateurs basse tension_ ou _Modules_ .

**5.** Sélectionner la série de produit (p. ex. iC7).

Ü Le navigateur ouvre la page du produit qui contient des liens vers des documents, des schémas et le logiciel du produit.

<span id="page-13"></span>

## 1.5 Historique des versions

Ce guide est régulièrement révisé et mis à jour. Toutes les suggestions d’amélioration sont les bienvenues.

L’original de ce guide a été rédigé en anglais.

**Tableau 1: Historique des versions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarques</strong></th></tr>
<tr><td>AJ319739940640, version 0601</td><td>Ajout d’informations concernant les filtres de mode commun haute fréquence et OPC UA, et mise à jour des informations concernant les filtres sinus et les options d’extension fonctionnelle disponibles. Autres mises à jour mineures dans l’ensemble du guide.</td></tr>
<tr><td>AJ319739940640, version 0501</td><td>Mis à jour pour inclure les châssis Fx08.</td></tr>
<tr><td>AJ319739940640, version 0401</td><td>Mis à jour pour inclure les châssis Fx09-Fx12.</td></tr>
<tr><td>AJ319739940640, version 0301</td><td>Mis à jour pour inclure les châssis Fx06-Fx07.</td></tr>
<tr><td>AJ319739940640, version 0201</td><td>Ajout d’informations sur l’écoconception et l’efficacité énergétique.<br>Mises à jour mineures dans l’ensemble du guide.</td></tr>
<tr><td>AJ319739940640, version 0101</td><td>Première version.</td></tr>
</table>
</div>

<span id="page-14"></span>
