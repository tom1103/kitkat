# 6.6.6 Sources de commande (indice de menu 5.5)

## 6.6.6.1 Vue d’ensemble des sources de commande

Les paramètres du groupe de paramètres 5.5 sont utilisés pour configurer la source à partir de laquelle le variateur reçoit ses ordres et les types de références utilisés. La configuration des sources de référence fait partie du paramétrage du contrôleur d’application. Les ordres et références sont configurés par mode de fonctionnement du variateur (voir également le paramètre 5.4.2.16). L’application logicielle Industry prend en charge les sources de commande suivantes :

- Contrôle local via le panneau de commande

- Contrôle par bus de terrain

- Contrôle E/S

- Contrôle avancé

Le contrôle avancé permet la combinaison logique de 2 sources d’ordre.

La logique d’ordre prise en charge pour le contrôle avancé est la suivante :

- Source 1

- Source 2

- AND

- OR

- NAND

- NOR

- XOR

- XNOR

Logique de référence prise en charge (sauf pour la commande locale) :

- Source 1

- Source 2

- Sum

- Subtract

- Divide

- Multiply

- Maximum

- Minimum

- Toggle

L'illustration suivante représente le mode de fonctionnement des sources de commande du variateur iC7 :

<span id="page-152"></span>

![](../../_img/p0152-02.png){width=657px}

![](../../_img/p0152-03.png){width=8px}

**Illustration 60: Sources de commande**

## 6.6.6.2 État des sources de commande (indice de menu 5.5.1)

### P 5.5.1.1 Source de commande active

Indique la source de commande qui commande le variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>113</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Commande PC</td><td>Le variateur est contrôlé par un outil logiciel.</td></tr>
<tr><td>1</td><td>Commande locale</td><td>Le variateur est contrôlé par un panneau de commande connecté.</td></tr>
<tr><td>2</td><td>Contrôle par bus de terrain</td><td>Le variateur est contrôlé via un bus de terrain.</td></tr>
<tr><td>3</td><td>Contrôle E/S</td><td>Le variateur est contrôlé par les E/S.</td></tr>
<tr><td>4</td><td>Contrôle avancé</td><td>Le variateur est contrôlé par une combinaison d’E/S et de bus de terrain.</td></tr>
</table>
</div>

### P 5.5.1.2 Sortie active commande locale

Sélectionner une borne de sortie indiquant que le variateur est en contrôle local.

**Valeur par défaut :** – **Type de paramètre :** Sélection

<span id="page-153"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>5178</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.5.1.3 Sortie active contrôle par bus de terrain

Sélectionner une borne de sortie indiquant que le variateur est sous contrôle du bus de terrain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5197</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.5.1.4 Sortie active commande E/S

Sélectionner une borne de sortie indiquant que le variateur est en contrôle E/S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5177</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### Sortie active de contrôle avancé

Sélectionner une borne de sortie indiquant que le variateur est en contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4727</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.6.3 Réglages des sources de commande (indice de menu 5.5.2)

### P 5.5.2.1 Sélection source de commande

Sélectionner la source de commande active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4 (Contrôle avancé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>114</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Commande locale</td><td>Le variateur est contrôlé par un panneau de commande connecté.</td></tr>
<tr><td>2</td><td>Contrôle par bus de terrain</td><td>Le variateur est contrôlé via un bus de terrain.</td></tr>
<tr><td>3</td><td>Contrôle E/S</td><td>Le variateur est contrôlé par les E/S.</td></tr>
<tr><td>4</td><td>Contrôle avancé</td><td>Le variateur est contrôlé par une combinaison d’E/S et de bus de terrain.</td></tr>
</table>
</div>

![](../../_img/p0153-16.png){width=702px}

<span id="page-154"></span>

### P 5.5.2.7 Réinitialisation indépendante de la source de commande

Permet de réinitialiser les défauts à partir de toutes les sources de commande.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>109</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0154-05.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### P 5.5.2.9 Sélection source de commande alternative

Sélectionner la source de commande alternative.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4 (Contrôle avancé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>115</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Commande locale</td><td>Le variateur est contrôlé par un panneau de commande connecté.</td></tr>
<tr><td>2</td><td>Contrôle par bus de terrain</td><td>Le variateur est contrôlé via un bus de terrain.</td></tr>
<tr><td>3</td><td>Contrôle E/S</td><td>Le variateur est contrôlé par les E/S.</td></tr>
<tr><td>4</td><td>Contrôle avancé</td><td>Le variateur est contrôlé par une combinaison d’E/S et de bus de terrain.</td></tr>
</table>
</div>

### P 5.5.2.10 Entrée source de commande alternative

Sélectionner la borne d’entrée digitale pour l’activation de la source de commande alternative.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>111</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.6.4 Commande locale (indice de menu 5.5.3)

### 6.6.6.4.1 Réglages (indice de menu 5.5.3.1)

P 5.5.3.1.1 Autoriser l’arrêt forcé par le contrôle local

Sélectionner si le bouton d’arrêt du panneau de commande arrête systématiquement le variateur, quel que soit la source de commande sélectionnée. Le bouton d’arrêt permet également de mettre le variateur en commande locale.

<span id="page-155"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>106</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0155-03.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

P 5.5.3.1.2 Mode de commande locale

Sélectionner les restrictions de la commande locale à l’aide du panneau de commande.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Autoriser le contrôle local)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>107</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Autoriser le contrôle local</td><td>Le mode local est activé sur le panneau de commande.</td></tr>
<tr><td>1</td><td>Interdire le démarrage local</td><td>Le démarrage en mode local à partir du panneau de commande est désactivé.</td></tr>
<tr><td>2</td><td>Interdire le contrôle local</td><td>Le mode local à partir du panneau de commande est désactivé.</td></tr>
</table>
</div>

P 5.5.3.1.3 Poursuivre l’exploitation en commande locale

Active l’état de fonctionnement lors du passage en commande locale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>108</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0155-14.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

P 5.5.3.1.4 Action du bouton d’arrêt de la commande locale

Sélectionner l’action du bouton d’arrêt sur le panneau de commande. La sélection de « Arrêt, maintien vers roue libre » permet d’arrêter et de mettre en roue libre si le bouton d’arrêt est enfoncé pendant 2 secondes.

<span id="page-156"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2 (Arrêt, maintien vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>110</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Arrêt</td><td>Appuyer sur le bouton d’arrêt pour arrêter le moteur.</td></tr>
<tr><td>1</td><td>Arrêt en roue libre</td><td>Appuyer sur le bouton d’arrêt pour mettre le moteur en roue libre.</td></tr>
<tr><td>2</td><td>Arrêt, maintien vers roue libre</td><td>Appuyer sur le bouton d’arrêt pour arrêter. S’il est enfoncé pendant 2 s, le moteur tourne en roue libre.</td></tr>
</table>
</div>

### 6.6.6.4.2 Références (indice de menu 5.5.3.2)

P 5.5.3.2.1 Source de référence locale de vitesse

Sélectionner la source de référence de vitesse lorsque le variateur est en commande locale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Référence locale)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1912</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Référence locale</td><td>Utiliser la référence locale du panneau de commande.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.3.2.2 Source de référence locale de couple

Sélectionner la source de référence de couple lorsque le variateur est en contrôle local.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Référence locale)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1925</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-157"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Référence locale</td><td>Utiliser la référence locale du panneau de commande.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.3.2.3 Source de référence locale de process

Sélectionner la source de référence du contrôle de process lorsque le variateur est en contrôle local.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Référence locale)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6051</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>1</td><td>Référence locale</td><td>Utiliser la référence locale du panneau de commande.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

## 6.6.6.5 Contrôle par bus de terrain (indice de menu 5.5.4)

### 6.6.6.5.1 Références (indice de menu 5.5.4.1)

P 5.5.4.1.1 Source de référence de vitesse du bus de terrain

Sélectionner les sources de référence de vitesse pour le fonctionnement du variateur sous contrôle du bus de terrain. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2,0]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1914</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-158"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucune source sélectionnée.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.4.1.2 Logique de référence de vitesse du bus de terrain

Sélectionner le mode de création de la référence de vitesse à partir des 2 entrées dans le cadre du fonctionnement en contrôle par bus de terrain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Source 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1911</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>Somme</td><td>Ajouter des références des sources 1 et 2 ensemble.</td></tr>
<tr><td>3</td><td>Soustraire</td><td>Soustraire la source 2 de la source 1.</td></tr>
<tr><td>4</td><td>Diviser</td><td>Diviser la source 1 par la source 2.</td></tr>
<tr><td>5</td><td>Multiplier</td><td>Multiplier la source 1 par la source 2.</td></tr>
<tr><td>6</td><td>Maximum</td><td>Utiliser la valeur la plus élevée des sources 1 et 2.</td></tr>
<tr><td>7</td><td>Minimum</td><td>Utiliser la valeur la plus basse des sources 1 et 2.</td></tr>
<tr><td>8</td><td>Basculement</td><td>Basculer entre les sources 1 et 2 à l’aide d’une entrée digitale.</td></tr>
</table>
</div>

P 5.5.4.1.3 Entrée de commutation de la source de référence de vitesse du bus de terrain

Sélectionner une entrée pour alterner les 2 sources de référence de vitesse sélectionnées, en cas de fonctionnement sous contrôle du bus de terrain et d’utilisation d’une logique de basculement. Un signal faible sélectionne la 1re source et un signal élevé sélectionne la 2e source.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1939</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.4.1.4 Source de référence de couple du bus de terrain

<span id="page-159"></span>

Sélectionner les sources de référence du couple en cas de fonctionnement du variateur en commande par bus de terrain. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2,0]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1928</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0159-04.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucune source sélectionnée.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.4.1.5 Logique de référence de couple du bus de terrain

Sélectionner le mode de création de la référence de couple à partir des 2 sources dans le cadre du fonctionnement en contrôle par bus de terrain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Source 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1918</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>Somme</td><td>Ajouter des références des sources 1 et 2 ensemble.</td></tr>
<tr><td>3</td><td>Soustraire</td><td>Soustraire la source 2 de la source 1.</td></tr>
<tr><td>4</td><td>Diviser</td><td>Diviser la source 1 par la source 2.</td></tr>
<tr><td>5</td><td>Multiplier</td><td>Multiplier la source 1 par la source 2.</td></tr>
<tr><td>6</td><td>Maximum</td><td>Utiliser la valeur la plus élevée des sources 1 et 2.</td></tr>
<tr><td>7</td><td>Minimum</td><td>Utiliser la valeur la plus basse des sources 1 et 2.</td></tr>
</table>
</div>

P 5.5.4.1.6 Source de référence de process du bus de terrain

Sélectionner les sources de référence du contrôle de process lorsque le variateur fonctionne en commande par bus de terrain. Configurer plusieurs entrées pour combiner plusieurs sources en 1 valeur de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2,0]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-160"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>6052</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucun élément sélectionné.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.4.1.7 Logique de référence de process du bus de terrain

Sélectionner le mode de création de la référence de contrôle de process à partir des 2 sources dans le cadre du fonctionnement en contrôle par bus de terrain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Source 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6057</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>Somme</td><td>Ajouter des références des sources 1 et 2 ensemble.</td></tr>
<tr><td>3</td><td>Soustraire</td><td>Soustraire la source 2 de la source 1.</td></tr>
<tr><td>4</td><td>Diviser</td><td>Diviser la source 1 par la source 2.</td></tr>
<tr><td>5</td><td>Multiplier</td><td>Multiplier la source 1 par la source 2.</td></tr>
<tr><td>6</td><td>Maximum</td><td>Utiliser la valeur la plus élevée des sources 1 et 2.</td></tr>
<tr><td>7</td><td>Minimum</td><td>Utiliser la valeur la plus basse des sources 1 et 2.</td></tr>
</table>
</div>

## 6.6.6.6 Contrôle E/S (indice de menu 5.5.5)

### 6.6.6.6.1 Commandes (indice de menu 5.5.5.1)

P 5.5.5.1.1 Entrée démarrage

Sélectionner l’entrée digitale pour la commande de démarrage.

**Valeur par défaut :** – **Type de paramètre :** Sélection

<span id="page-161"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>200</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.5.1.2 Entrée démarrage avec inversion

Sélectionner l’entrée digitale pour la commande de démarrage en marche arrière.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>210</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.5.1.3 Entrée arrêt inversé

Sélectionner l’entrée digitale pour l’ordre d’arrêt inversé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>210</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.5.1.4 Entrée roue libre inversée

Sélectionner l’entrée digitale pour l’ordre de roue libre inversée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>202</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.5.1.5 Entrée inversion

Sélectionner l’entrée digitale pour inverser le signal de référence. La commande d’inversion ne fournit pas de signal de démarrage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>204</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.5.1.6 Entrée réinitialisation

Sélectionner l’entrée digitale pour réinitialiser les défauts.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>203</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.5.1.8 Mode signal de démarrage

Sélectionner le mode du signal de démarrage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Démarrage sur niveau haut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-162"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>211</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Démarrage sur niveau haut</td><td>La commande de démarrage demeure tant que l’entrée est Vrai.</td></tr>
<tr><td>1</td><td>Démarrage sur front montant</td><td>La commande de démarrage est définie lorsque l’entrée devient Vrai et reste verrouillée jusqu’à ce qu’une commande d’arrêt soit donnée.</td></tr>
<tr><td>2</td><td>Impulsion de démarrage élevée</td><td>La commande de démarrage est définie lorsque l’entrée devient Vrai et reste verrouillée jusqu’à ce que la commande d’arrêt soit donnée.</td></tr>
</table>
</div>

### 6.6.6.6.2 Références (indice de menu 5.5.5.2)

P 5.5.5.2.1 Source de référence de vitesse E/S

Sélectionner les sources de référence de vitesse à utiliser pour le fonctionnement du variateur en contrôle E/S. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[3,0]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1913</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0162-08.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucune source sélectionnée.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.5.2.2 Logique de référence de vitesse E/S

Sélectionner le mode de création de la référence de vitesse à partir des 2 sources dans le cadre du fonctionnement en contrôle E/S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Source 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1910</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-163"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>Somme</td><td>Ajouter des références des sources 1 et 2 ensemble.</td></tr>
<tr><td>3</td><td>Soustraire</td><td>Soustraire la source 2 de la source 1.</td></tr>
<tr><td>4</td><td>Diviser</td><td>Diviser la source 1 par la source 2.</td></tr>
<tr><td>5</td><td>Multiplier</td><td>Multiplier la source 1 par la source 2.</td></tr>
<tr><td>6</td><td>Maximum</td><td>Utiliser la valeur la plus élevée des sources 1 et 2.</td></tr>
<tr><td>7</td><td>Minimum</td><td>Utiliser la valeur la plus basse des sources 1 et 2.</td></tr>
<tr><td>8</td><td>Basculement</td><td>Basculer entre les sources 1 et 2 à l’aide d’une entrée digitale.</td></tr>
</table>
</div>

P 5.5.5.2.3 Entrée de commutation de la source de référence de vitesse E/S

Sélectionner une entrée pour basculer entre les 2 sources de référence de vitesse sélectionnées, en cas de fonctionnement en contrôle E/ S et d’utilisation d’une logique de basculement. Un signal faible sélectionne la 1re source et un signal élevé sélectionne la 2e source.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1940</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.5.2.4 Source de référence de couple E/S

Sélectionner les sources de référence de couple lorsque le variateur fonctionne en contrôle E/S. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[3,0]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1927</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0163-09.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucune source sélectionnée.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.5.2.5 Logique de référence de couple E/S

Sélectionner le mode de création de la référence de couple à partir des 2 sources dans le cadre du fonctionnement en contrôle E/S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Source 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-164"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>1917</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>Somme</td><td>Ajouter des références des sources 1 et 2 ensemble.</td></tr>
<tr><td>3</td><td>Soustraire</td><td>Soustraire la source 2 de la source 1.</td></tr>
<tr><td>4</td><td>Diviser</td><td>Diviser la source 1 par la source 2.</td></tr>
<tr><td>5</td><td>Multiplier</td><td>Multiplier la source 1 par la source 2.</td></tr>
<tr><td>6</td><td>Maximum</td><td>Utiliser la valeur la plus élevée des sources 1 et 2.</td></tr>
<tr><td>7</td><td>Minimum</td><td>Utiliser la valeur la plus basse des sources 1 et 2.</td></tr>
</table>
</div>

P 5.5.5.2.6 Source de référence de process E/S

Sélectionner les sources de référence de contrôle de process pour lesquelles le variateur fonctionne en contrôle E/S. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[3,0]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6055</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0164-07.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucun élément sélectionné.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.5.2.7 Logique de référence de process E/S

Sélectionner le mode de création de la référence de contrôle de process à partir des 2 sources dans le cadre du fonctionnement en contrôle E/S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Source 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6059</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0164-13.png){width=701px}

<span id="page-165"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>Somme</td><td>Ajouter des références des sources 1 et 2 ensemble.</td></tr>
<tr><td>3</td><td>Soustraire</td><td>Soustraire la source 2 de la source 1.</td></tr>
<tr><td>4</td><td>Diviser</td><td>Diviser la source 1 par la source 2.</td></tr>
<tr><td>5</td><td>Multiplier</td><td>Multiplier la source 1 par la source 2.</td></tr>
<tr><td>6</td><td>Maximum</td><td>Utiliser la valeur la plus élevée des sources 1 et 2.</td></tr>
<tr><td>7</td><td>Minimum</td><td>Utiliser la valeur la plus basse des sources 1 et 2.</td></tr>
</table>
</div>

## 6.6.6.7 Contrôle avancé (indice de menu 5.5.6)

### 6.6.6.7.1 Commandes (indice de menu 5.5.6.1)

P 5.5.6.1.1 Entrée de démarrage du contrôle avancé

Sélectionner les entrées pour le démarrage en marche avant en cas de fonctionnement en contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4722</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.6.1.2 Logique de démarrage du contrôle avancé

Sélectionner la logique de combinaison pour la commande de démarrage du contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (OU)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1933</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0165-12.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>AND (ET)</td><td>Sources logiques AND 1 et 2.</td></tr>
<tr><td>3</td><td>OR (OU)</td><td>Sources OR logiques 1 et 2.</td></tr>
<tr><td>4</td><td>NAND (NON ET)</td><td>Sources logiques NON ET 1 et 2.</td></tr>
<tr><td>5</td><td>NOR (NON OU)</td><td>Sources NON OU logiques 1 et 2.</td></tr>
<tr><td>6</td><td>XOR (OU EXCLUSIF)</td><td>Source XOR logiques 1 et 2.</td></tr>
<tr><td>7</td><td>XNOR (NON OU EXCLUSIF)</td><td>Sources logiques XNOR 1 et 2.</td></tr>
</table>
</div>

<span id="page-166"></span>

#### P 5.5.6.1.3 Entrée démarrage avec inversion du contrôle avancé

Sélectionner les entrées pour le démarrage en marche arrière en cas de fonctionnement en contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4725</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.6.1.4 Logique de démarrage avec inversion du contrôle avancé

Sélectionner la logique de combinaison pour la commande de marche arrière du contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Source 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1934</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0166-08.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>AND (ET)</td><td>Sources logiques AND 1 et 2.</td></tr>
<tr><td>3</td><td>OR (OU)</td><td>Sources OR logiques 1 et 2.</td></tr>
<tr><td>4</td><td>NAND (NON ET)</td><td>Sources logiques NON ET 1 et 2.</td></tr>
<tr><td>5</td><td>NOR (NON OU)</td><td>Sources NON OU logiques 1 et 2.</td></tr>
<tr><td>6</td><td>XOR (OU EXCLUSIF)</td><td>Source XOR logiques 1 et 2.</td></tr>
<tr><td>7</td><td>XNOR (NON OU EXCLUSIF)</td><td>Sources logiques XNOR 1 et 2.</td></tr>
</table>
</div>

P 5.5.6.1.5 Entrée arrêt inversé du contrôle avancé

Sélectionner les entrées d’arrêt en cas de fonctionnement en contrôle avancé. Faux signifie que le variateur est arrêté.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4723</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.6.1.6 Logique d’arrêt du contrôle avancé

Sélectionner la logique de combinaison pour la commande d’arrêt du contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Source 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1935</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-167"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>AND (ET)</td><td>Sources logiques AND 1 et 2.</td></tr>
<tr><td>3</td><td>OR (OU)</td><td>Sources OR logiques 1 et 2.</td></tr>
<tr><td>4</td><td>NAND (NON ET)</td><td>Sources logiques NON ET 1 et 2.</td></tr>
<tr><td>5</td><td>NOR (NON OU)</td><td>Sources NON OU logiques 1 et 2.</td></tr>
<tr><td>6</td><td>XOR (OU EXCLUSIF)</td><td>Source XOR logiques 1 et 2.</td></tr>
<tr><td>7</td><td>XNOR (NON OU EXCLUSIF)</td><td>Sources logiques XNOR 1 et 2.</td></tr>
</table>
</div>

P 5.5.6.1.7 Entrée roue libre inversée du contrôle avancé

Sélectionner les entrées pour la roue libre en cas de fonctionnement en contrôle avancé. Faux signifie que le variateur est en roue libre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4724</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.6.1.8 Logique de roue libre inverse du contrôle avancé

Sélectionner la logique de combinaison pour la commande roue libre inversée du contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Source 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1936</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0167-09.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>AND (ET)</td><td>Sources logiques AND 1 et 2.</td></tr>
<tr><td>3</td><td>OR (OU)</td><td>Sources OR logiques 1 et 2.</td></tr>
<tr><td>4</td><td>NAND (NON ET)</td><td>Sources logiques NON ET 1 et 2.</td></tr>
<tr><td>5</td><td>NOR (NON OU)</td><td>Sources NON OU logiques 1 et 2.</td></tr>
<tr><td>6</td><td>XOR (OU EXCLUSIF)</td><td>Source XOR logiques 1 et 2.</td></tr>
<tr><td>7</td><td>XNOR (NON OU EXCLUSIF)</td><td>Sources logiques XNOR 1 et 2.</td></tr>
</table>
</div>

P 5.5.6.1.9 Entrée inversion du contrôle avancé

Sélectionner les entrées pour inverser le signal de référence en cas de fonctionnement en contrôle avancé. La commande d’inversion ne fournit pas de signal de démarrage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-168"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>4730</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.6.1.10 Logique inversion du contrôle avancé

Sélectionner la logique de combinaison pour la commande d’inversion du contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (OU)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1937</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0168-06.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>AND (ET)</td><td>Sources logiques AND 1 et 2.</td></tr>
<tr><td>3</td><td>OR (OU)</td><td>Sources OR logiques 1 et 2.</td></tr>
<tr><td>4</td><td>NAND (NON ET)</td><td>Sources logiques NON ET 1 et 2.</td></tr>
<tr><td>5</td><td>NOR (NON OU)</td><td>Sources NON OU logiques 1 et 2.</td></tr>
<tr><td>6</td><td>XOR (OU EXCLUSIF)</td><td>Source XOR logiques 1 et 2.</td></tr>
<tr><td>7</td><td>XNOR (NON OU EXCLUSIF)</td><td>Sources logiques XNOR 1 et 2.</td></tr>
</table>
</div>

P 5.5.6.1.11 Entrée réinitialisation du contrôle avancé

Sélectionner les entrées pour réinitialiser les défauts en cas de fonctionnement en contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4731</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.6.1.13 Mode de démarrage du contrôle avancé

Sélectionner la logique de démarrage pour le contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Démarrage sur niveau haut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4726</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-169"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Démarrage sur niveau haut</td><td>La commande de démarrage demeure tant que l’entrée est Vrai.</td></tr>
<tr><td>1</td><td>Démarrage sur front montant</td><td>La commande de démarrage est définie lorsque l’entrée devient Vrai et reste verrouillée jusqu’à ce qu’une commande d’arrêt soit donnée.</td></tr>
<tr><td>2</td><td>Impulsion de démarrage élevée</td><td>La commande de démarrage est définie lorsque l’entrée devient Vrai et reste verrouillée jusqu’à ce que la commande d’arrêt soit donnée.</td></tr>
</table>
</div>

P 5.5.6.1.15 Définition des bits du mot de contrôle du bus de terrain

Active les bits de mot de contrôle non dépendants de la source de contrôle en contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4627</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0169-06.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### 6.6.6.7.2 Références (indice de menu 5.5.6.2)

P 5.5.6.2.1 Source de référence de vitesse du contrôle avancé

Sélectionner les sources de référence de vitesse pour le fonctionnement du variateur en contrôle avancé. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2,3]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1915</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0169-13.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucune source sélectionnée.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.6.2.2 Logique de référence de vitesse du contrôle avancé

<span id="page-170"></span>

Sélectionner le mode de création de la référence de vitesse à partir des 2 sources dans le cadre du fonctionnement en contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2 (Somme)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1916</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>Somme</td><td>Ajouter des références des sources 1 et 2 ensemble.</td></tr>
<tr><td>3</td><td>Soustraire</td><td>Soustraire la source 2 de la source 1.</td></tr>
<tr><td>4</td><td>Diviser</td><td>Diviser la source 1 par la source 2.</td></tr>
<tr><td>5</td><td>Multiplier</td><td>Multiplier la source 1 par la source 2.</td></tr>
<tr><td>6</td><td>Maximum</td><td>Utiliser la valeur la plus élevée des sources 1 et 2.</td></tr>
<tr><td>7</td><td>Minimum</td><td>Utiliser la valeur la plus basse des sources 1 et 2.</td></tr>
<tr><td>8</td><td>Basculement</td><td>Basculer entre les sources 1 et 2 à l’aide d’une entrée digitale.</td></tr>
</table>
</div>

P 5.5.6.2.3 Entrée de commutation de la source de référence de vitesse du contrôle avancé

Sélectionner une entrée pour basculer entre les 2 sources de référence de vitesse sélectionnées, en cas de fonctionnement en contrôle avancé et d’utilisation d’une logique de basculement. Un signal faible sélectionne la 1re source et un signal élevé sélectionne la 2e source.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1941</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.5.6.2.4 Source de référence de couple du contrôle avancé

Sélectionner les sources de référence de couple pour le fonctionnement du variateur en contrôle avancé. Sélectionner 2 sources pour les combiner en 1 valeur de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2,0]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1929</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0170-12.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucune source sélectionnée.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
</table>
</div>

![](../../_img/p0170-15.png){width=702px}

<span id="page-171"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.6.2.5 Logique de référence de couple du contrôle avancé

Sélectionner le mode de création de la référence de couple à partir des 2 entrées dans le cadre du fonctionnement en contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Source 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1919</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>Somme</td><td>Ajouter des références des sources 1 et 2 ensemble.</td></tr>
<tr><td>3</td><td>Soustraire</td><td>Soustraire la source 2 de la source 1.</td></tr>
<tr><td>4</td><td>Diviser</td><td>Diviser la source 1 par la source 2.</td></tr>
<tr><td>5</td><td>Multiplier</td><td>Multiplier la source 1 par la source 2.</td></tr>
<tr><td>6</td><td>Maximum</td><td>Utiliser la valeur la plus élevée des sources 1 et 2.</td></tr>
<tr><td>7</td><td>Minimum</td><td>Utiliser la valeur la plus basse des sources 1 et 2.</td></tr>
</table>
</div>

P 5.5.6.2.6 Source de référence de process du contrôle avancé

Sélectionner les sources de référence du contrôle de process lorsque le variateur fonctionne en contrôle avancé. Configurer plusieurs entrées pour combiner plusieurs sources en 1 valeur de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2,3]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6054</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0171-11.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucun élément sélectionné.</td></tr>
<tr><td>2</td><td>Référence du bus de terrain</td><td>Utiliser la référence du bus de terrain.</td></tr>
<tr><td>3</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>4</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
</table>
</div>

![](../../_img/p0171-14.png){width=702px}

<span id="page-172"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>5</td><td>Référence prédéfinie</td><td>Utiliser la référence de la référence prédéfinie.</td></tr>
<tr><td>9</td><td>Référence logique</td><td>Utiliser la référence de Logique.</td></tr>
</table>
</div>

P 5.5.6.2.7 Logique référence de process du contrôle avancé

Sélectionner le mode de création de la référence de contrôle de process à partir des 2 entrées dans le cadre du fonctionnement en contrôle avancé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2 (Somme)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6045</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Source 1</td><td>Utiliser uniquement la valeur de la source 1.</td></tr>
<tr><td>1</td><td>Source 2</td><td>Utiliser uniquement la valeur de la source 2.</td></tr>
<tr><td>2</td><td>Somme</td><td>Ajouter des références des sources 1 et 2 ensemble.</td></tr>
<tr><td>3</td><td>Soustraire</td><td>Soustraire la source 2 de la source 1.</td></tr>
<tr><td>4</td><td>Diviser</td><td>Diviser la source 1 par la source 2.</td></tr>
<tr><td>5</td><td>Multiplier</td><td>Multiplier la source 1 par la source 2.</td></tr>
<tr><td>6</td><td>Maximum</td><td>Utiliser la valeur la plus élevée des sources 1 et 2.</td></tr>
<tr><td>7</td><td>Minimum</td><td>Utiliser la valeur la plus basse des sources 1 et 2.</td></tr>
</table>
</div>
