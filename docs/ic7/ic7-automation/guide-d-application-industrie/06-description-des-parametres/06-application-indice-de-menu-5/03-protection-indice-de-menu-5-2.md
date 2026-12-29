# 6.6.3 Protection (indice de menu 5.2)

## 6.6.3.1 Surveillance de refroidissement (indice de menu 5.2.1)

### P 5.2.1.1 Entrée surveillance de refroidissement

Sélectionne l’entrée pour le signal de la surveillance de refroidissement neutralisé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2400</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.1.2 Temporisation de défaut surveillance de refroidissement

Configurer une temporisation à respecter pour émettre un défaut sur la surveillance de refroidissement. Valide uniquement si le défaut est sélectionné.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2401</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.1.3 Réponse surveillance refroidissement

Sélectionner la réponse en cas de signal d’absence de surveillance de refroidissement. La réponse est sélectionnée pour les états d’arrêt et de marche.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2 (Avertissement, défaut après temporisation en cours de fonctionnement)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2402</td><td><strong>Unité :</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0135-17.png){width=701px}

<span id="page-136"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Avertissement en cours de fonctionnement</td><td>Le variateur émet un avertissement s’il est en marche.</td></tr>
<tr><td>1</td><td>Avertissement</td><td>Le variateur émet immédiatement un avertissement.</td></tr>
<tr><td>2</td><td>Avertissement, défaut après temporisation en cours de fonctionnement</td><td>Le variateur émet immédiatement un avertissement et, si le variateur est en cours de fonctionnement, l’avertissement se transforme en défaut après temporisation.</td></tr>
<tr><td>3</td><td>Avertissement et défaut après temporisation en cours de fonctionnement</td><td>À l’arrêt, aucune réponse n’est donnée. En cours de fonctionnement, le variateur émet immédiatement un avertissement. L’avertissement se transforme en défaut après temporisation.</td></tr>
</table>
</div>

## 6.6.3.2 Événement externe (indice de menu 5.2.2)

### P 5.2.2.1 Entrée événement externe 1

Sélectionner une entrée pour l’événement externe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4557</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.2.3 Réponse événement externe 1

Sélectionner la réponse à un événement externe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9 (Défaut, rampe vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4559</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de réponse</td><td>L’événement est ignoré.</td></tr>
<tr><td>1</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

### P 5.2.2.4 Entrée événement externe 2

Sélectionner une entrée pour l’événement externe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-137"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>4560</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.2.6 Réponse événement externe 2

Sélectionner la réponse à un événement externe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9 (Défaut, rampe vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4562</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de réponse</td><td>L’événement est ignoré.</td></tr>
<tr><td>1</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

### P 5.2.2.7 Sortie active événement externe

Sélectionner une sortie indiquant un événement externe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5184</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.2.9 Retard événement externe 1

Configurer le retard avant qu’un événement externe 1 ne soit émis.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 600)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4592</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.2.10 Retard événement externe 2

Configurer le retard avant qu’un événement externe 2 ne soit émis.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 600)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4593</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-138"></span>

## 6.6.3.3 Protection thermique mesurée (indice de menu 5.2.3)

### 6.6.3.3.1 Statut protection thermique mesurée (indice de menu 5.2.3.1)

P 5.2.3.1.1 Temp. protection 1

Indique la température mesurée pour la protection thermique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5200</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

P 5.2.3.1.2 Temp. protection 2

Indique la température mesurée pour la protection thermique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5201</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

P 5.2.3.1.3 Temp. protection 3

Indique la température mesurée pour la protection thermique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-300 à 300)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|5202|**Unité :**|°C|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|P 5.2.3.1.4 Temp. pr<br>Indique la températur<br>**Valeur par défaut :**|otection 4<br>e mesurée pour la protection thermique.<br>NA|**Type de paramètre :**|Plage (-300 à 300)|
|**Numéro de**<br>**paramètre :**|5203|**Unité :**|°C|
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|P 5.2.3.1.5 Temp. protection 5||||

Indique la température mesurée pour la protection thermique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong> NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de</strong> 5204<br><strong>paramètre :</strong></td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong> REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
<tr><td>P 5.2.3.1.6 Temp. protection 6</td><td></td><td></td></tr>
<tr><td>Indique la température mesurée pour la protection thermique.</td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong> NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
</table>
</div>

<span id="page-139"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>5205</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

6.6.3.3.2 **Protection temp. 1 (indice de menu 5.2.3.2)** P 5.2.3.2.1 Entrée temp. 1

Sélectionner l’entrée du capteur de température pour la protection thermique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5206</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.2.2 Temp. 1 limite 1

Configurer le niveau de température pour émettre un avertissement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>120</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5207</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.2.3 Temp. 1 limite 2

Configurer le niveau de température pour générer une réponse de protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>150</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5208</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.2.4 Réponse temp. 1 limite 2

Sélectionner la réponse en cas de dépassement de limite.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9 (Défaut, rampe vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5209</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

### 6.6.3.3.3 Protection temp. 2 (indice de menu 5.2.3.3)

P 5.2.3.3.1 Entrée temp. 2

<span id="page-140"></span>

Sélectionner l’entrée du capteur de température pour la protection thermique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5210</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.3.2 Temp. 2 limite 1

Configurer le niveau de température pour émettre un avertissement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>120</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5211</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.3.3 Temp. 2 limite 2

Configurer le niveau de température pour générer une réponse de protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>150</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5212</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.3.4 Réponse temp. 2 limite 2

Sélectionner la réponse en cas de dépassement de limite.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9 (Défaut, rampe vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5213</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

### 6.6.3.3.4 Protection temp. 3 (indice de menu 5.2.3.4)

#### P 5.2.3.4.1 Entrée temp. 3

Sélectionner l’entrée du capteur de température pour la protection thermique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5214</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0140-19.png){width=701px}

<span id="page-141"></span>

#### P 5.2.3.4.2 Temp. 3 limite 1

Configurer le niveau de température pour émettre un avertissement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>120</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5215</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.4.3 Temp. 3 limite 2

Configurer le niveau de température pour générer une réponse de protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>150</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5216</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.4.4 Réponse temp. 3 limite 2

Sélectionner la réponse en cas de dépassement de limite.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9 (Défaut, rampe vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5217</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

### 6.6.3.3.5 Protection temp. 4 (indice de menu 5.2.3.5)

P 5.2.3.5.1 Entrée temp. 4

Sélectionner l’entrée du capteur de température pour la protection thermique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5218</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.5.2 Temp. 4 limite 1

Configurer le niveau de température pour émettre un avertissement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>120</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5219</td><td><strong>Unité :</strong></td><td>°C</td></tr>
</table>
</div>

![](../../_img/p0141-20.png){width=701px}

<span id="page-142"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.5.3 Temp. 4 limite 2

Configurer le niveau de température pour générer une réponse de protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>150</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5220</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.5.4 Réponse temp. 4 limite 2

Sélectionner la réponse en cas de dépassement de limite.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9 (Défaut, rampe vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5221</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

### 6.6.3.3.6 Protection temp. 5 (indice de menu 5.2.3.6)

P 5.2.3.6.1 Entrée temp. 5

Sélectionner l’entrée du capteur de température pour la protection thermique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5222</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.6.2 Temp. 5 limite 1

Configurer le niveau de température pour émettre un avertissement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>120</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5223</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.6.3 Temp. 5 limite 2

Configurer le niveau de température pour générer une réponse de protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>150</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
</table>
</div>

![](../../_img/p0142-18.png){width=701px}

<span id="page-143"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>5224</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.6.4 Réponse temp. 5 limite 2

Sélectionner la réponse en cas de dépassement de limite.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9 (Défaut, rampe vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5225</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

### 6.6.3.3.7 Protection temp. 6 (indice de menu 5.2.3.7)

P 5.2.3.7.1 Entrée temp. 6

Sélectionner l’entrée du capteur de température pour la protection thermique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5226</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.7.2 Temp. 6 limite 1

Configurer le niveau de température pour émettre un avertissement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>120</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5227</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.7.3 Temp. 6 limite 2

Configurer le niveau de température pour générer une réponse de protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>150</td><td><strong>Type de paramètre :</strong></td><td>Plage (-300 à 300)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5228</td><td><strong>Unité :</strong></td><td>°C</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.2.3.7.4 Réponse temp. 6 limite 2

Sélectionner la réponse en cas de dépassement de limite.

<span id="page-144"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>9 (Défaut, rampe vers roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5229</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

## 6.6.3.4 Détection de rotor bloqué (indice de menu 5.2.6)

### P 5.2.6.1 Réponse rotor bloqué

Sélectionner la réaction du variateur en cas de détection d’un rotor bloqué.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Pas de réponse)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2370</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de réponse</td><td>L’événement est ignoré.</td></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>1</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

### P 5.2.6.2 Vitesse max. rotor bloqué

Définit la vitesse maximale pour la vérification d’un rotor bloqué.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2371</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.6.3 Temps de détection de rotor bloqué

Configurer la durée pendant laquelle le rotor peut être bloqué avant qu’une réponse ne se déclenche.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.1 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2372</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-145"></span>

## 6.6.3.5 Détection perte de charge (indice de menu 5.2.7)

### P 5.2.7.1 Réponse perte de charge

Sélectionner une action pour la détection de perte de charge. La détection de perte de charge est active si la vitesse du moteur est supérieure à 15 Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Pas de réponse)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9072</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de réponse</td><td>L’événement est ignoré.</td></tr>
<tr><td>1</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

### P 5.2.7.2 Niveau de couple de détection de perte de charge

Configurer le niveau minimal du couple moteur autorisé en % du couple moteur nominal. La détection de perte de charge peut être activée en dessous du niveau défini.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (5 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9070</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.2.7.3 Temporisation de détection de perte de charge

Configurer la durée minimale pendant laquelle le couple doit être inférieur à la limite de détection avant l’activation de l’exception de perte de charge.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 600)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>9071</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.3.6 Perte de connexion IHM (indice de menu 5.2.9)

### P 5.2.9.1 Réponse de perte de connexion IHM

Sélectionner la réponse en cas de perte de connexion au panneau de commande ou à l’outil PC alors qu’ils ont le contrôle. La réponse se produit après la temporisation définie au point 5.2.9.2. Temporisation de perte de connexion IHM.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 (Défaut)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5420</td><td><strong>Unité :</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0145-18.png){width=701px}

<span id="page-146"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Pas de réponse</td><td>L’événement est ignoré.</td></tr>
<tr><td>2</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>4</td><td>Avertissement – Non volatile</td><td>Le variateur émet un avertissement qui reste actif jusqu’à ce qu’il soit acquitté par une réinitialisation.</td></tr>
<tr><td>9</td><td>Défaut, rampe vers roue libre</td><td>Émet un défaut, décélère et se met en roue libre.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut et met le moteur en roue libre.</td></tr>
</table>
</div>

### P 5.2.9.2 Temporisation de perte connexion IHM

Configurer la temporisation en secondes avant que la réponse sélectionnée ne soit déclenchée après perte de connexion entre le variateur et le panneau de commande ou l’outil PC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 120)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5421</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.3.7 Zéro signal (indice de menu 5.2.15)

### P 5.2.15.2 Réponse zéro signal

Sélectionner la réponse du variateur en cas d’absence de signal d’entrée (zéro signal).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3 (Avertissement)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4555</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucune action</td><td>L’événement est ignoré.</td></tr>
<tr><td>1</td><td>Info</td><td>L’événement est enregistré dans le journal des événements.</td></tr>
<tr><td>3</td><td>Avertissement</td><td>Le variateur émet un avertissement.</td></tr>
<tr><td>10</td><td>Défaut</td><td>Le variateur émet un défaut.</td></tr>
</table>
</div>

## 6.6.3.8 Gestion du retour (indice de menu 5.2.16)

### P 5.2.16.1 Réponse gestion perte retour

Sélectionner la réponse du variateur en cas de panne du codeur/résolveur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 (Roue libre)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-147"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>4600</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>3</td><td>Passer en boucle ouverte et continuer</td><td>Le variateur passe en mode boucle ouverte et continue de fonctionner.</td></tr>
<tr><td>9</td><td>Basculer en boucle ouverte et décélérer jusqu’à l’arrêt</td><td>Le variateur passe en mode boucle ouverte et décélère jusqu’à s’arrêter.</td></tr>
<tr><td>10</td><td>Roue libre</td><td>Le variateur met le moteur en roue libre.</td></tr>
</table>
</div>
