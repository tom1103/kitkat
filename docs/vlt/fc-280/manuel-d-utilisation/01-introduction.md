# 1 Introduction

## 1.1 Objet de ce manuel

Ce manuel d'utilisation contient des informations sur l'installation et la mise en service sûres du variateur de fréquence VLT<sup>®</sup> Midi Drive FC 280.

## 1.4 Vue d'ensemble des produits

### 1.4.1 Utilisation prévue

Le variateur de fréquence est un contrôleur de moteur électronique destiné :

Ce manuel d’utilisation est réservé à du personnel qualifié.

Pour utiliser le variateur de fréquence de façon sûre et professionnelle, lire et suivre le manuel d'utilisation. Faire particulièrement attention aux consignes de sécurité et aux avertissements d’ordre général. Garder ce guide d'utilisation à proximité du variateur de fréquence, à tout moment.

### VLT<sup>®</sup> est une marque déposée.

## 1.2 Ressources supplémentaires

Ressources disponibles pour comprendre les fonctions avancées, la programmation et la maintenance des variateurs de fréquence :

- Le manuel de configuration du VLT<sup>®</sup> Midi Drive FC 280 fournit les informations détaillées relatives à la conception et aux applications du variateur de fréquence.

- Le guide de programmation du VLT<sup>®</sup> Midi Drive FC 280 fournit des informations sur la programmation et comporte une description complète des paramètres.

Des publications et des manuels supplémentaires sont [disponibles auprès de Danfoss. Voir drives.danfoss.com/](http://drives.danfoss.com/knowledge-center/technical-documentation/) [knowledge-center/technical-documentation/ pour en obtenir](http://drives.danfoss.com/knowledge-center/technical-documentation/) la liste.

## 1.3 Version de document et de logiciel

Ce manuel est régulièrement révisé et mis à jour. Toutes les suggestions d'amélioration sont les bienvenues. Le Tableau 1.1 indique la version du document et la version logicielle correspondante.

- à la régulation de la vitesse du moteur en fonction du signal de retour du système ou des ordres distants venant de contrôleurs externes. Un entraînement électrique de puissance est composé d'un variateur de fréquence, d'un moteur et de l'équipement entraîné par le moteur.

- à la surveillance de l'état du moteur et du système.

Le variateur de fréquence peut aussi servir de protection du moteur contre la surcharge.

En fonction de la configuration, le variateur de fréquence peut être utilisé dans des applications autonomes ou intégré à un plus vaste ensemble (appareil ou installation).

Le variateur de fréquence est destiné à une utilisation dans des environnements résidentiels, industriels et commerciaux conformément aux lois et normes locales.

**AVIS!**

**Dans un environnement résidentiel, ce produit peut provoquer des interférences radioélectriques, auquel cas des mesures d'atténuation supplémentaires peuvent être requises.**

### Abus prévisible

Ne pas utiliser le variateur de fréquence dans des applications qui ne sont pas conformes aux conditions d'exploitation et aux environnements spécifiés. Veiller à assurer la conformité avec les conditions stipulées au chapitre 9 Spécifications.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Édition</strong></th><th><strong>Remarques</strong></th><th><strong>Version logicielle</strong></th></tr>
<tr><td>MG07A5</td><td><sup>Mise à jour du logiciel et module de</sup> mémoire.</td><td>1.5</td></tr>
</table>
</div>

**Tableau 1.1 Version de document et de logiciel**

<span id="page-9"></span>

### 1.4.2 Schéma fonctionnel du variateur de fréquence

L'Illustration 1.1 représente un schéma fonctionnel des composants internes du variateur de fréquence.

||T2/T4|E200.12|
|---|---|---|
|1|3<br>2|6<br>10<br>0B|
||4|7<br>13|
||5|M|
|1|8<br>3<br>2<br>S2|7<br>6|
||4<br>9|M<br>5|
||8||
|**Zone**|**Composant**|**Fonctions**|
|1|Entrée secteur<br>**•**|<sup>Alimentation secteur CA du</sup><br>variateur de fréquence.|
|2|Redresseur<br>**•**|<sup>Le pont redresseur convertit</sup><br>l'entrée CA en courant CC<br>pour alimenter le variateur de<br>fréquence.|
|3|Bus CC<br>**•**|<sup>Le circuit du bus intermédiaire</sup><br>traite le courant CC.|
|4|Bobine de<br>réactance CC<br>**•** <br>**•** <br>**•** <br>**•** <br>**•**|<sup>Filtre le courant du circuit CC</sup><br>intermédiaire.<br> <sup>Assure la protection contre les</sup><br>transitoires secteur.<br> <sup>Réduit la valeur efficace (RMS)</sup><br>du courant.<br> <sup>Augmente le facteur de</sup><br>puissance répercuté vers la<br>ligne.<br> <sup>Réduit les harmoniques sur</sup><br>l'entrée CA.|
|5|Batterie de conden-<br>sateurs<br>**•** <br>**•**|<sup>Stocke l'énergie CC.</sup><br> <sup>Assure une protection anti-</sup><br>panne pendant les courtes<br>pertes de puissance.|

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Zone</strong></th><th><strong>Composant</strong></th><th><strong>Fonctions</strong></th></tr>
<tr><td>6</td><td>Onduleur</td><td><strong>•</strong> <sup>Convertit le courant CC en</sup> une forme d'onde CA à modulation d'impulsions en durée (PWM) régulée pour une sortie variable contrôlée du moteur.</td></tr>
<tr><td>7</td><td>Sortie vers le moteur</td><td><strong>•</strong> <sup>Alimentation de sortie</sup> triphasée régulée vers le moteur.</td></tr>
<tr><td>8</td><td>Circuit de commande</td><td><strong>•</strong> <sup>La puissance d'entrée, le</sup> traitement interne, la sortie et le courant du moteur sont surveillés pour fournir un fonctionnement et un contrôle eﬃcaces.<br><strong>•</strong> <sup>L'interface utilisateur et les</sup> ordres externes sont surveillés et mis en œuvre.<br><strong>•</strong> <sup>Le mot d'état et le contrôle</sup> peuvent être assurés.</td></tr>
<tr><td>9</td><td>CFP</td><td><strong>•</strong> <sup>La correction du facteur de</sup> puissance modiﬁe la forme d'onde du courant prélevé par le variateur de fréquence pour améliorer le facteur de puissance.</td></tr>
<tr><td>10</td><td>Hacheur de freinage</td><td><strong>•</strong> <sup>Le hacheur de freinage est</sup> utilisé dans le circuit intermé-diaire CC pour réguler la tension CC lorsque la charge renvoie de l'énergie.</td></tr>
</table>
</div>

**Illustration 1.1 Exemple de schéma fonctionnel d'un variateur de fréquence**

### 1.4.3 Tailles de boîtier et dimensionnements puissance

Pour les tailles de boîtier et les dimensionnements puissance des variateurs de fréquence, se reporter au chapitre 9.9 Tailles de protection, dimensionnements puissance et dimensions.

### 1.4.4 Safe Torque Off (STO)

Le variateur de fréquence VLT<sup>®</sup> Midi Drive FC 280 prend en charge la fonction Safe Torque Off (STO). Pour plus d'informations sur l'installation, la mise en service, la maintenance et les caractéristiques techniques de la fonction STO, se reporter au chapitre 6 Safe Torque Off (STO).

<span id="page-10"></span>

## 1.5 Homologations et certifications

![](_img/p0010-04.png){width=54px}

Pour la conformité à l'Accord européen relatif au transport international des marchandises dangereuses par voies de navigation intérieures (ADN), se reporter au chapitre Installation conforme à l'ADN dans le manuel de configuration du VLT<sup>®</sup> Midi Drive FC 280.

Le variateur de fréquence est conforme aux exigences de sauvegarde de la capacité thermique de la norme UL508C. Pour plus d'informations, se reporter au chapitre Protection thermique du moteur dans le manuel de configuration du VLT<sup>®</sup> Midi Drive FC 280.

### Normes appliquées et conformité de la fonction STO

L'utilisation de la STO sur les bornes 37 et 38 nécessite de se conformer à toutes les dispositions de sécurité, à savoir les lois, les réglementations et les directives concernées. La fonction STO intégrée est conforme aux normes suivantes :

- CEI/EN 61508:2010, SIL2

- CEI/EN 61800-5-2:2007, SIL2

- CEI/EN 62061:2015, SILCL de SIL2

- EN ISO 13849-1:2015 Catégorie 3 PL d

## 1.6 Mise au rebut

Ne pas jeter d'équipement contenant des composants électriques avec les ordures ménagères. Il doit être collecté séparément conformément à la législation locale en vigueur.

<span id="page-11"></span>
