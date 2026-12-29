# 6.6.15 Données du bus de terrain (indice de menu 5.27)

<span id="page-249"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>207</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.26.1.4 Sortie Défaut

Sélectionner une sortie pour indiquer qu’un défaut s’est produit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>208</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.26.1.5 Sortie Avertissement

Sélectionner une sortie pour indiquer qu’un avertissement s’est produit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>209</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.26.1.26 Sortie Moteur déconnecté

Sélectionner une sortie pour indiquer que le moteur est débranché. La vérification du moteur doit être activée en cas de réponse moteur déconnecté.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>216</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

6.6.15 **Données du bus de terrain (indice de menu 5.27)** 6.6.15.1 **État des données du bus de terrain (indice de menu 5.27.1)**

### P 5.27.1.42 Mot de contrôle du bus de terrain

Affiche le mot de contrôle du bus de terrain spécifique au profil.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1335</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>WORD</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.27.1.43 Référence de vitesse du bus de terrain 1

Indique la référence de vitesse du bus de terrain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768 à 32767)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1339</td><td><strong>Unité :</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-250"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>INT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.27.1.44 Référence de couple du bus de terrain

Indique la référence de couple du bus de terrain.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-49152.00 à 49152.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1343</td><td><strong>Unité :</strong></td><td>N2MoteurCoupleNom</td></tr>
<tr><td><strong>Type de données :</strong></td><td>INT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.27.1.50 Mot d’état du bus de terrain

Affiche le mot d’état du bus de terrain spécifique au profil.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1307</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>WORD</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 5.27.1.51 Vitesse du moteur réelle

Indique la vitesse du moteur réelle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768 à 32767)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1308</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>INT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 5.27.1.54 Référence de vitesse du bus de terrain

Indique la référence de vitesse du bus de terrain.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-1000 à 1000)|
|---|---|---|---|
|**Numéro de**|1345|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**P 5.27.1.73 Valeur réelle principale couple du bus de terrain**||||

Indique le couple appliqué par le moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong> NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768 à 32767)</td></tr>
<tr><td><strong>Numéro de</strong> 1346<br><strong>paramètre :</strong></td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong> INT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
<tr><td><strong>P 5.27.1.89 Mot de contrôle du bus de terrain 2</strong></td><td></td><td></td></tr>
<tr><td>Affiche le mot de contrôle du bus de terrain 2.</td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong> NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de</strong> 1347<br><strong>paramètre :</strong></td><td><strong>Unité :</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-251"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>WORD</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

#### P 5.27.1.90 Mot d’état bus de terrain 2

Affiche le mot d’état 2 du bus de terrain spécifique au profil.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1344</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>WORD</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

#### P 5.27.1.100 Référence de process du bus de terrain

Indique la référence de process du bus de terrain utilisée dans le contrôleur de process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768 à 32767)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6046</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>INT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
