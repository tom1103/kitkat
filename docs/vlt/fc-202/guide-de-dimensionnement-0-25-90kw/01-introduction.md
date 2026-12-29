# 1 Introduction

## 1.1 Objet du manuel d'utilisation

Ce manuel d'utilisation contient des informations sur l'installation et la mise en service sûres du variateur de fréquence.

Ce manuel d'utilisation est réservé à du personnel qualifié. Lire et suivre les instructions pour utiliser le variateur de fréquence de façon sûre et professionnelle et porter une attention toute particulière aux consignes de sécurité et aux avertissements d'ordre général. Garder ce guide d'utilisation à proximité du variateur de fréquence, à tout moment.

### VLT<sup>®</sup> est une marque déposée.

## 1.2 Ressources supplémentaires

D'autres ressources sont disponibles pour bien comprendre les fonctions avancées et la programmation des variateurs de fréquence.

- Le Guide de programmation du VLT<sup>®</sup> AQUA Drive FC 202 offre de plus amples détails sur la gestion des paramètres et donne de nombreux exemples d'applications.

- Le Manuel de configuration du VLT<sup>®</sup> AQUA Drive FC 202 détaille les possibilités et les fonctionnalités pour configurer des systèmes de contrôle de moteurs.

- Instructions d'utilisation avec les équipements optionnels

Des publications et des manuels supplémentaires sont [disponibles auprès de Danfoss. Suivre le lien www.vlt-](http://www.vlt-drives.danfoss.com/Support/Technical-Documentation/) [drives.danfoss.com/Support/Technical-Documentation/ pour](http://www.vlt-drives.danfoss.com/Support/Technical-Documentation/) en obtenir la liste.

## 1.3 Version de manuel et de logiciel

Ce manuel est régulièrement révisé et mis à jour. Toutes les suggestions d'amélioration sont les bienvenues.

Le Tableau 1.1 indique la version du manuel et la version logicielle correspondante.

## 1.4 Vue d'ensemble des produits

### 1.4.1 Utilisation prévue

Le variateur de fréquence est un contrôleur de moteur électronique destiné :

- à la régulation de la vitesse du moteur en fonction du signal de retour du système ou des ordres distants venant de contrôleurs externes. Un entraînement électrique de puissance est composé d'un variateur de fréquence, d'un moteur et de l'équipement entraîné par le moteur ;

- à la surveillance de l'état du moteur et du système.

En fonction de la configuration, le variateur de fréquence peut être utilisé dans des applications autonomes ou intégré à un plus vaste ensemble (appareil ou installation).

Le variateur de fréquence est destiné à une utilisation dans des environnements résidentiels, industriels et commerciaux conformément aux lois et aux normes locales, et aux limites d'émission décrites dans le manuel de configuration.

### Variateurs de fréquence monophasés (S2 et S4) installés dans l'Union européenne

Les limites suivantes s'appliquent :

- Les unités avec un courant d'entrée inférieur à 16 A et une puissance d'entrée supérieure à 1 kW (1,5 HP) sont utilisées uniquement à des fins professionnelles dans les secteurs commerciaux ou industriels et non pas pour le grand public.

- Les domaines d'application sont les piscines publiques, les services d'eau publics, l'agriculture, les immeubles commerciaux et les usines. Toutes les autres unités monophasées ne sont destinées qu'aux systèmes privés à basse tension servant d'interface avec un service public, uniquement à moyenne ou haute tension.

- Les opérateurs de systèmes privés doivent s'assurer que l'environnement CEM est conforme à la norme CEI 610000-3-6 et/ou aux accords contractuels.

|**Édition**|**Remarques**|**Version**|
|---|---|---|
|||**logiciel**|
|MG20MDxx|La liste des paramètres est mise à jour|2.6x|
||afin de refléter la version du logiciel||
||2.6x. Mise à jour éditoriale.||

**Tableau 1.1 Version de manuel et de logiciel**

<span id="page-9"></span>

**AVIS!**

**Dans un environnement résidentiel, ce produit peut provoquer des interférences radioélectriques, auquel cas des mesures d'atténuation supplémentaires peuvent être requises.**

### Abus prévisible

Ne pas utiliser le variateur de fréquence dans des applications qui ne sont pas conformes aux conditions d'exploitation et aux environnements spécifiés. Veiller à assurer la conformité aux conditions stipulées au chapitre 8 Spécifications.

### 1.4.2 avancée

Le variateur VLT<sup>®</sup> AQUA Drive FC 202 est dédié aux applications d'eau et d'eaux usées. La gamme de caractéristiques standard et optionnelles comprend :

- Contrôle en cascade

- Détection de fonctionnement à sec

- Détection de fin de courbe

- SmartStart

- Alternance des moteurs

- Décolmatage

- Rampes à deux niveaux

- Confirmation du débit

- Protection par clapet antiretour

- Arrêt sécurité

- Détection de débit faible

- Pré/post-lubrification

- Mode de remplissage des tuyaux

- Mode veille

- Horloge en temps réel

- Textes d'information configurables par l'utilisateur

- Avertissements et alarmes

- Protection par mot de passe

- Protection surcharge

- Contrôleur logique avancé

- Double puissance nominale (surcharge élevée/normale)

<span id="page-10"></span>

### 1.4.3 Éclatés

![](_img/p0010-04.png){width=354px}

![](_img/p0010-05.png){width=649px}

**Illustration 1.1 Éclaté de la taille de boîtier A, IP20**

<span id="page-11"></span>

![](_img/p0011-03.png){width=637px}

![](_img/p0011-04.png){width=51px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Panneau de commande local (LCP)</td><td>11</td><td>Relais 2 (04, 05, 06)</td></tr>
<tr><td>2</td><td>Cache</td><td>12</td><td>Anneau de levage</td></tr>
<tr><td>3</td><td>Presse-étoupe du bus de terrain RS485</td><td>13</td><td>Fente de montage</td></tr>
<tr><td>4</td><td>E/S digitales et alimentation 24 V</td><td>14</td><td>Bride de mise à la terre (PE)</td></tr>
<tr><td>5</td><td>Connecteur d'E/S analogiques</td><td>15</td><td>Presse-étoupe de blindage de câble</td></tr>
<tr><td>6</td><td>Presse-étoupe de blindage de câble</td><td>16</td><td>Borne de freinage (-81, +82)</td></tr>
<tr><td>7</td><td>Connecteur USB</td><td>17</td><td>Borne de répartition de la charge (bus CC) (-88, +89)</td></tr>
<tr><td>8</td><td>Commutateur de la borne du bus de terrain</td><td>18</td><td>Bornes de sortie du moteur 96 (U), 97 (V), 98 (W)</td></tr>
<tr><td>9</td><td>Commutateurs analogiques (A53), (A54)</td><td>19</td><td>Bornes d'entrée d'alimentation secteur 91 (L1), 92 (L2), 93 (L3)</td></tr>
<tr><td>10</td><td>Relais 1 (01, 02, 03)</td><td>–</td><td>–</td></tr>
</table>
</div>

**Illustration 1.2 Éclaté des tailles de boîtier B et C, IP55 et IP66**

<span id="page-12"></span>

L'Illustration 1.3 représente un schéma fonctionnel des composants internes du variateur de fréquence.

![](_img/p0012-04.png){width=309px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Zone</strong></th><th><strong>Dénomination</strong></th><th><strong>Fonctions</strong></th></tr>
<tr><td>1</td><td>Entrée secteur</td><td><strong>•</strong> <sup>Alimentation secteur CA triphasée</sup> du variateur de fréquence.</td></tr>
<tr><td>2</td><td>Redresseur</td><td><strong>•</strong> <sup>Le pont redresseur convertit</sup> l'entrée CA en courant CC pour alimenter le variateur de fréquence.</td></tr>
<tr><td>3</td><td>Bus CC</td><td><strong>•</strong> <sup>Le circuit intermédiaire traite le</sup> courant CC.</td></tr>
<tr><td>4</td><td>Bobines de réactance CC</td><td><strong>•</strong> <sup>Filtrent la tension du circuit CC</sup> intermédiaire.<br><strong>•</strong> <sup>Assurent la protection contre les</sup> transitoires secteur.<br><strong>•</strong> <sup>Réduisent le courant eﬃcace.</sup><br><strong>•</strong> <sup>Augmentent le facteur de</sup> puissance répercuté vers la ligne.<br><strong>•</strong> <sup>Réduisent les harmoniques sur</sup> l'entrée CA.</td></tr>
<tr><td>5</td><td>Batterie de condensateurs</td><td><strong>•</strong> <sup>Stocke l'énergie CC.</sup><br><strong>•</strong> <sup>Assure une protection anti-panne</sup> pendant les courtes pertes de puissance.</td></tr>
<tr><td>6</td><td>Onduleur</td><td><strong>•</strong> <sup>Convertit le courant CC en une</sup> forme d'onde CA à modulation d'impulsions en durée (PWM) régulée pour une sortie variable contrôlée du moteur.</td></tr>
<tr><td>7</td><td>Sortie vers le moteur</td><td><strong>•</strong> <sup>Alimentation de sortie triphasée</sup> régulée vers le moteur.</td></tr>
</table>
</div>

![](_img/p0012-06.png){width=313px}

**Illustration 1.3 Schéma fonctionnel du variateur de fréquence**

### 1.4.4 Tailles de protection et dimensionnements puissance

Pour les tailles de protection et les dimensionnements puissance des variateurs de fréquence, se reporter au chapitre 8.9 Dimensionnements puissance, poids et dimensions.

## 1.5 Homologations et certifications

![](_img/p0012-11.png){width=90px}

![](_img/p0012-12.png){width=168px}

**Tableau 1.2 Homologations et certifications**

D'autres homologations et certifications sont disponibles. Contacter le partenaire Danfoss local. Les variateurs de fréquence présentant une protection de type T7 (525-690 V) sont certifiés UL pour les 525-600 V seulement.

Le variateur de fréquence est conforme aux exigences de sauvegarde de la capacité thermique de la norme UL508C. Pour plus d'informations, se reporter au chapitre Protection thermique du moteur du Manuel de configuration du produit.

Pour la conformité à l'Accord européen relatif au transport international des marchandises dangereuses par voies de navigation intérieures (ADN), se reporter à Installation conforme à ADN dans le Manuel de configuration du produit.

<span id="page-13"></span>

## 1.6 Mise au rebut

Ne pas jeter d'équipement contenant des composants électriques avec les ordures ménagères. Il doit être collecté séparément conformément à la législation locale en vigueur.

<span id="page-14"></span>
