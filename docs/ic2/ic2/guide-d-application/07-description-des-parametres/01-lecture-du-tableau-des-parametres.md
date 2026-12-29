# 7.1 Lecture du tableau des paramètres

Le guide d’application comprend les tableaux des paramètres. Les descriptions suivantes expliquent comment lire les paramètres.

![](../_img/p0103-04.png){width=682px}

**Illustration 69: Lecture du tableau des paramètres**

1 indique le nom du paramètre et son indice, et commence par un P.

2 indique la description du paramètre qui est visible dans le texte d’aide de MyDrive® Insight.

- 3 indique le réglage d’usine par défaut.

- 4 indique le numéro de paramètre unique pertinent pour les registres Modbus. Voir le 6.1.6.2.8 <u>Numéro de paramètre (PNU)</u> et le <u>6.1.7.5.1 Gestion des paramètres.</u>

- 5 indique le type de données du paramètre. Voir 7.1.2 <u>Explication des types de données.</u>

- 6 indique le type de paramètre. Les paramètres ont des plages ou des sélections définies. Voir 7.1.1 <u>Explication des types de paramètres.</u>

- 7 indique l’unité du paramètre.

8 indique le type d’accès du paramètre. Voir <u>7.1.3 Explication des types d’accès.</u>

## 7.1.1 Explication des types de paramètres

Voici des informations sur les différents types de paramètres.

**Tableau 59: Types de paramètre et description**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de paramètre</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Sélection</td><td>Le paramètre fournit une liste de sélections que l’utilisateur peut sélectionner.</td></tr>
<tr><td>Plage (0-255)</td><td>La valeur du paramètre se situe dans la plage spécifiée. Dans l’exemple spécifié, toute valeur comprise entre 0 et 255 peut être définie pour le paramètre.</td></tr>
</table>
</div>

## 7.1.2 Explication des types de données

Voici une vue d’ensemble des types de données utilisés dans l’application logicielle iC2.

**Tableau 60: Vue d’ensemble du type de données**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de données</strong></th><th><strong>Description</strong></th><th><strong>Type</strong></th><th><strong>Plage</strong></th></tr>
<tr><td>enum</td><td>Énumération</td><td></td><td>0,1,2....</td></tr>
<tr><td>int</td><td>Nombre entier</td><td>8, 16, 32</td><td>-32768...32767</td></tr>
<tr><td>uint</td><td>Nombre entier non signé</td><td>8, 16, 32</td><td>0 jusqu’à 65535</td></tr>
<tr><td>visStr</td><td>Chaîne visible</td><td></td><td>Toutes les chaînes</td></tr>
</table>
</div>

<span id="page-104"></span>

## 7.1.3 Explication des types d’accès

Voici les types d’accès aux paramètres et leurs descriptions.

**Tableau 61: Types d’accès et descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type d’accès</strong></th><th><strong>Descriptions</strong></th></tr>
<tr><td>Lecture/écriture</td><td>Le réglage du paramètre peut être lu ou modifié.</td></tr>
<tr><td>Lecture</td><td>Les informations sur les paramètres peuvent uniquement être lues.</td></tr>
</table>
</div>
