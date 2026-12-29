# 6.2.8 0-6* Mot de passe 0-60 Mt de passe menu princ.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100</td><td>Type de paramètre :</td><td>Plage, -9999 à 9999</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation</td><td>Vrai</td></tr>
</table>
</div>

Définir le mot de passe pour accéder au menu principal via la touche [Main Menu]. Si le paramètre 0-61 Accès menu princ. ss mt de passe est réglé sur [0] Accès complet, ce paramètre est ignoré.

### 0-61 Accès menu princ. ss mt de passe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Accès complet</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
</table>
</div>

<span id="page-73"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Accès complet</td><td>Désactive le mot de passe défini au paramètre 0-60 Mt de passe menu princ.</td></tr>
<tr><td>[1]</td><td>LCP: Lecture seule</td><td>Empêche toute modification non autorisée des paramètres du menu principal.</td></tr>
<tr><td>[2]</td><td>LCP: pas d’accès</td><td>Évite les visualisations et modifications non autorisées des paramètres du menu principal.</td></tr>
<tr><td>[3]</td><td>Bus : Lecture seule</td><td>Lit uniquement les fonctions des paramètres sur le bus de terrain ou le bus standard FC.</td></tr>
<tr><td>[4]</td><td>Bus : pas d’accès</td><td>Aucun accès aux paramètres n’est autorisé via le bus de terrain ou le bus standard FC.</td></tr>
<tr><td>[5]</td><td>Tous: Lecture seule</td><td>Lit uniquement les fonctions des paramètres sur le LCP, le bus de terrain ou le bus standard FC.</td></tr>
<tr><td>[6]</td><td>Tous: pas d’accès</td><td>Aucun accès depuis le LCP, le bus de terrain ou le bus standard FC n’est autorisé.</td></tr>
</table>
</div>

### 0-65 Mot de passe menu personnel

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>200</td><td>Type de paramètre :</td><td>Plage, -9999 à 9999</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définir le mot de passe pour accéder au menu rapide via la touche [Quick Menu]. Si le paramètre 0-66 Accès menu personnel ss mt de passe est réglé sur [0] Accès complet, ce paramètre est ignoré.

### 0-66 Accès menu personnel ss mt de passe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Accès complet</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Si le paramètre 0-61 Accès menu princ. ss mt de passe est réglé sur [0] Accès complet, ce paramètre est ignoré.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Accès complet</td><td>Désactive le mot de passe défini au paramètre 0-65 Mot de passe menu personnel.</td></tr>
<tr><td>[1]</td><td>LCP: Lecture seule</td><td>Empêcher toute modification non autorisée des paramètres du menu rapide.</td></tr>
</table>
</div>

<span id="page-74"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Bus : Lecture seule</td><td>Fonctions en lecture seule des paramètres du menu rapide sur le bus de terrain et/ou le bus standard FC.</td></tr>
<tr><td>[5]</td><td>Tous: Lecture seule</td><td>Fonction en lecture seule des paramètres du menu rapide sur le LCP, le bus de terrain ou le bus standard FC.</td></tr>
</table>
</div>

**Tableau 14: Fonctionnement des combinaisons de paramètres 0-61 et 0-66 avec le LCP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de combinaison</strong></th><th><strong>Fonctionnement sélectionné au</strong> paramètre 0-66 Accès menu personnel ss mt de passe</th><th><strong>Option sélectionnée au</strong> paramètre 0-61 Accès menu princ. ss mt de passe</th><th><strong>Comportement du LCP lorsque la touche [Quick Menu] est actionnée après la mise sous tension</strong></th></tr>
<tr><td>1</td><td>[1] LCP: lecture seule</td><td>[1] LCP: lecture seule</td><td>Les utilisateurs peuvent<br>voir Mon menu personnel et tous les autres sous-menus dans le menu rapide. Après avoir saisi le mot de passe<br>du paramètre 0-65 Mot de passe menu personnel, les utilisateurs peuvent modifier les paramètres dans Mon menu personnel et les paramètres de tous les sous-menus du menu rapide.</td></tr>
<tr><td>2</td><td>[1] LCP: lecture seule</td><td>[2] LCP: pas d’accès.</td><td>Les utilisateurs peuvent uni-quement lire Mon menu per-sonnel et les paramètres dans Mon menu personnel. Après avoir saisi le mot de passe du paramètre 0-65 Mot de passe menu personnel, les utilisateurs peuvent modifier et voir les paramètres uniquement dans Mon menu personnel.</td></tr>
<tr><td>3</td><td>[1] LCP: lecture seule</td><td>[5] Tous: lecture seule</td><td>Identique à la combinaison 1.</td></tr>
<tr><td>4</td><td>[1] LCP: lecture seule</td><td>[6] Tous: pas d’accès.</td><td>Identique à la combinaison 2.</td></tr>
<tr><td>5</td><td>[2] LCP: pas d’accès.</td><td>[1] LCP: lecture seule</td><td>Identique à la combinaison 1.</td></tr>
<tr><td>6</td><td>[2] LCP: pas d’accès.</td><td>[2] LCP: pas d’accès.</td><td>Les utilisateurs reçoivent le message Accès refusé et la<br>boîte de dialogue Mot de<br>passe apparaît. Les utilisateurs doivent saisir le mot de passe du paramètre 0-60 Mt de passe menu princ., et non le mot de passe du paramètre 0-65 Mot de passe menu personnel.</td></tr>
<tr><td>7</td><td>[2] LCP: pas d’accès.</td><td>[5] Tous: lecture seule</td><td>Identique à la combinaison 1.</td></tr>
<tr><td>8</td><td>[2] LCP: pas d’accès.</td><td>[6] Tous: pas d’accès.</td><td>Identique à la combinaison 6.</td></tr>
</table>
</div>

<span id="page-75"></span>

**Tableau 14: Fonctionnement des combinaisons de paramètres 0-61 et 0-66 avec le LCP -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de combinaison</strong></th><th><strong>Fonctionnement sélectionné au</strong> paramètre 0-66 Accès menu personnel ss mt de passe</th><th><strong>Option sélectionnée au</strong> paramètre 0-61 Accès menu princ. ss mt de passe</th><th><strong>Comportement du LCP lorsque la touche [Quick Menu] est actionnée après la mise sous tension</strong></th></tr>
<tr><td>9</td><td>[6] Tous: pas d’accès.</td><td>[1] LCP: lecture seule</td><td>Identique à la combinaison 1.</td></tr>
<tr><td>10</td><td>[6] Tous: pas d’accès.</td><td>[2] LCP: pas d’accès.</td><td>Identique à la combinaison 2.</td></tr>
<tr><td>11</td><td>[6] Tous: pas d’accès.</td><td>[5] Tous: lecture seule</td><td>Identique à la combinaison 1.</td></tr>
<tr><td>12</td><td>[6] Tous: pas d’accès.</td><td>[6] Tous: pas d’accès.</td><td>Identique à la combinaison 10.</td></tr>
</table>
</div>

### 0-67 Mot de passe accès bus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 9999</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour déverrouiller le variateur via le bus de terrain ou le VLT® Motion Control Tool MCT 10.

Lorsqu’un mot de passe valide est saisi, les variateurs sont déverrouillés pendant 30 minutes.
