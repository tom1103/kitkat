# 6.6.11 Contrôle de process (indice de menu 5.10)

## 6.6.11.1 Vue d’ensemble du contrôle de process

Le contrôleur de procédé permet de maintenir les paramètres de process comme la température, la pression et le débit dans une plage spécifiée ou à une valeur souhaitée. Pour cela, la fréquence de sortie du variateur est contrôlée sur la base d’une mesure continue de la valeur réelle du paramètre de process (retour) et d’une comparaison du paramètre de process avec une consigne.

<span id="page-224"></span>

![](../../_img/p0224-02.png){width=683px}

**Illustration 75: Contrôleur de process**

Caractéristiques du contrôleur de procédé intégré :

- Gain proportionnel, temps d’intégration et temps dérivé réglables

- Réglage automatique du contrôleur

- Fonctionnement en toute simplicité

- 8 références prédéfinies

- Possibilité de combiner 2 sources de référence

- Commande d'action directe

- Contrôle inversé

- 2 sources de retour (entrées analogiques et bus de terrain)

- Calculs de retour incluant la somme, la différence, la moyenne, le minimum et le maximum

- Anti-saturation

- Filtre passe-bas de la consigne ou du retour

- État des paramètres de process les plus importants

## 6.6.11.2 État du contrôle de process (indice de menu 5.10.1)

### P 5.10.1.1 Sur référence

Indique si le process contrôlé fonctionne sur la référence actuelle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6074</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

![](../../_img/p0224-21.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Faux</td><td>Valeur fixe – Faux</td></tr>
<tr><td>1</td><td>Vrai</td><td>Valeur fixe - Vrai.</td></tr>
</table>
</div>

### P 5.10.1.2 Sortie contrôleur de process

Indique la sortie du contrôleur de process en Hz. Il s’agit de la référence de vitesse fournie au contrôleur de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6075</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
</table>
</div>

<span id="page-225"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 5.10.1.3 Valeur de consigne

Affiche la valeur réelle de la consigne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6092</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 5.10.1.4 Valeur de retour

Affiche la valeur réelle du retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6090</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 5.10.1.5 Valeur de l’anticipation avancée

Affiche la valeur réelle de l'anticipation avancée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6086</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 5.10.1.6 Valeur retour 1

Indique la valeur réelle du retour 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6080</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 5.10.1.7 Valeur retour 2

Indique la valeur réelle du retour 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6085</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

### P 5.10.1.9 Référence de process du panneau de commande

Affiche la valeur de la référence de process donnée par le panneau de commande.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6094</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
</table>
</div>

<span id="page-226"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.1.10 Contrôleur de process activé

Indique si le contrôleur de process est actif ou non.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6053</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

![](../../_img/p0226-05.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Faux</td><td>Valeur fixe – Faux</td></tr>
<tr><td>1</td><td>Vrai</td><td>Valeur fixe - Vrai.</td></tr>
</table>
</div>

### P 5.10.1.19 Référence de process Logique

Indique la référence de process Logique.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>21112</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.11.3 Réglages généraux (indice de menu 5.10.2)

### P 5.10.2.1 Tolérance relative sur référence

Configurer la largeur de bande pour « Sur référence » en tant que % du point de consigne. Si l’erreur de contrôle est inférieure au pourcentage défini pour le point de consigne, l’indicateur « Sur référence » est Vrai. La tolérance utilisée correspond à la valeur la plus élevée des références absolue et relative.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.01</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6050</td><td><strong>Unité :</strong></td><td>PourcentageDe LaFraction</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.2.2 Tolérance absolue sur référence

Configurer la largeur de bande pour Sur réf. en tant que valeur absolue. Si l’erreur de contrôle est inférieure au pourcentage défini pour le point de consigne, l’indicateur Sur réf. est Vrai. La tolérance utilisée correspond à la valeur la plus élevée des références absolue et relative.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.01</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6064</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.2.3 Unité de process

<span id="page-227"></span>

Unité des références et retours du contrôleur de process (aucune conversion n’est effectuée lors de la modification de la valeur de ce paramètre).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>31 ( )</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6628</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>USINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>31</td><td></td><td>Unité de process (Pas d’unité ou Unité de process personnalisée).</td></tr>
<tr><td>0</td><td>mbar</td><td>Pression en millibar.</td></tr>
<tr><td>1</td><td>bar</td><td>Pression en bar.</td></tr>
<tr><td>2</td><td>Pa</td><td>Pression en pascal.</td></tr>
<tr><td>3</td><td>kPa</td><td>Pression en kilopascal.</td></tr>
<tr><td>4</td><td>l/s</td><td>Litres par seconde.</td></tr>
<tr><td>5</td><td>l/min</td><td>Litres par minute.</td></tr>
<tr><td>6</td><td>l/h</td><td>Litres par heure.</td></tr>
<tr><td>7</td><td>m³/s</td><td>Mètres cubes par seconde.</td></tr>
<tr><td>8</td><td>m³/min</td><td>Mètres cubes par minute.</td></tr>
<tr><td>9</td><td>m³/h</td><td>Mètres cubes par heure.</td></tr>
<tr><td>10</td><td>Gallon américain/s (GPS)</td><td>Gallons américains par seconde.</td></tr>
<tr><td>11</td><td>Gallon américain/min (GPM)</td><td>Gallons américains par minute.</td></tr>
<tr><td>12</td><td>Gallons américains/h (GPH)</td><td>Gallons américains par heure.</td></tr>
<tr><td>13</td><td>in³/s</td><td>Pouces cubes par seconde.</td></tr>
<tr><td>14</td><td>in³/min</td><td>Pouces cubes par minute.</td></tr>
<tr><td>15</td><td>in³/h</td><td>Pouces cubes par heure.</td></tr>
<tr><td>16</td><td>pi³/s</td><td>Pieds cubes par seconde.</td></tr>
<tr><td>17</td><td>pi³/min</td><td>Pieds cubes par minute.</td></tr>
<tr><td>18</td><td>pi³/h</td><td>Pieds cubes par heure.</td></tr>
<tr><td>19</td><td>m WG</td><td>Compteur d’eau.</td></tr>
<tr><td>20</td><td>mm Hg</td><td>Millimètres de mercure.</td></tr>
<tr><td>21</td><td>°C</td><td>Degrés Celsius</td></tr>
<tr><td>22</td><td>°F</td><td>Degrés Fahrenheit</td></tr>
<tr><td>23</td><td>kg/s</td><td>Kilogrammes par seconde.</td></tr>
<tr><td>24</td><td>kg/min</td><td>Kilogrammes par minute.</td></tr>
<tr><td>25</td><td>kg/h</td><td>Kilogrammes par heure.</td></tr>
<tr><td>26</td><td>t/min</td><td>Tonnes par minute.</td></tr>
<tr><td>27</td><td>t/h</td><td>Tonnes par heure.</td></tr>
</table>
</div>

<span id="page-228"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>28</td><td>m/s</td><td>Mètres par seconde.</td></tr>
<tr><td>29</td><td>m/min</td><td>Mètres par minute.</td></tr>
<tr><td>30</td><td>m/h</td><td>Mètres par heure.</td></tr>
<tr><td>32</td><td>psi</td><td>lb/po²</td></tr>
<tr><td>33</td><td>po WG</td><td>Pouces d’eau.</td></tr>
<tr><td>34</td><td>in Hg</td><td>Pouces de mercure.</td></tr>
<tr><td>35</td><td>pi WG</td><td>Pieds d’eau.</td></tr>
</table>
</div>

## 6.6.11.4 Référence de process (indice de menu 5.10.3)

### P 5.10.3.1 Limite maximum référence de process

Configurer la valeur maximale de la référence. Permet de définir la limite supérieure pour l’entrée de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6013</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.2 Limite minimum référence de process

Configurer la valeur minimale de la référence. Permet de définir la limite inférieure pour l’entrée de référence.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6014</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.3 Entrée référence de process 1

Sélectionner la borne d’entrée ou une valeur fixe prédéfinie pour la référence de process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6025</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.4 Entrée référence de process 2

Sélectionner la borne d’entrée ou une valeur fixe prédéfinie pour la référence de process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6026</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.5 Minimum référence de process 1

Configurer la référence de process min. pour l’entrée.

<span id="page-229"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6047</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.6 Maximum référence de process 1

Configurer la référence de process max. pour l’entrée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6048</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.7 Minimum référence de process 2

Configurer la référence de process min. pour l’entrée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6033</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.8 Maximum référence de process 2

Configurer la référence de process max. pour l’entrée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6029</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.9 Sélecteur process référence prédéfinie

Sélectionner la référence prédéfinie. La référence prédéfinie peut être sélectionnée comme valeur fixe ou par 3 entrées digitales.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Préréglage 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6032</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Sélection du bit</td><td>Utiliser les entrées digitales pour sélectionner le numéro de référence prédéfini.</td></tr>
<tr><td>1</td><td>Préréglage 1</td><td>Utiliser le préréglage 1.</td></tr>
<tr><td>2</td><td>Préréglage 2</td><td>Utiliser le préréglage 2.</td></tr>
<tr><td>3</td><td>Préréglage 3</td><td>Utiliser le préréglage 3.</td></tr>
</table>
</div>

<span id="page-230"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>4</td><td>Préréglage 4</td><td>Utiliser le préréglage 4.</td></tr>
<tr><td>5</td><td>Préréglage 5</td><td>Utiliser le préréglage 5.</td></tr>
<tr><td>6</td><td>Préréglage 6</td><td>Utiliser le préréglage 6.</td></tr>
<tr><td>7</td><td>Préréglage 7</td><td>Utiliser le préréglage 7.</td></tr>
<tr><td>8</td><td>Préréglage 8</td><td>Utiliser le préréglage 8.</td></tr>
</table>
</div>

### P 5.10.3.10 Entrée process référence prédéfinie bit 0

Sélectionner l’entrée digitale utilisée comme bit 0 pour l’adressage de la référence prédéfinie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6034</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.11 Entrée process référence prédéfinie bit 1

Sélectionner l’entrée digitale utilisée comme bit 1 pour l’adressage de la référence prédéfinie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6035</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.12 Entrée process référence prédéfinie bit 2

Sélectionner l’entrée digitale utilisée comme bit 2 pour l’adressage de la référence prédéfinie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6036</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.13 Process référence prédéfinie 1

Configurer la valeur de la référence prédéfinie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6037</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.14 Process référence prédéfinie 2

Configurer la valeur de la référence prédéfinie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6038</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
</table>
</div>

<span id="page-231"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong> REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
<tr><td><strong>P 5.10.3.15 Process référence prédéfinie 3</strong></td><td></td><td></td></tr>
<tr><td>Configurer la valeur de la référence prédéfinie.</td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong> 3</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de</strong> 6039<br><strong>paramètre :</strong></td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong> REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
<tr><td><strong>P 5.10.3.16 Process référence prédéfinie 4</strong></td><td></td><td></td></tr>
<tr><td>Configurer la valeur de la référence prédéfinie.</td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong> 4</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de</strong> 6040<br><strong>paramètre :</strong></td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong> REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
<tr><td><strong>P 5.10.3.17 Process référence prédéfinie 5</strong></td><td></td><td></td></tr>
<tr><td>Configurer la valeur de la référence prédéfinie.</td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong> 5</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de</strong> 6041<br><strong>paramètre :</strong></td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong> REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
<tr><td><strong>P 5.10.3.18 Process référence prédéfinie 6</strong></td><td></td><td></td></tr>
<tr><td>Configurer la valeur de la référence prédéfinie.</td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong> 6</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de</strong> 6042<br><strong>paramètre :</strong></td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong> REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
<tr><td><strong>P 5.10.3.19 Process référence prédéfinie 7</strong></td><td></td><td></td></tr>
<tr><td>Configurer la valeur de la référence prédéfinie.</td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong> 7</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de</strong> 6043<br><strong>paramètre :</strong></td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong> REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
<tr><td><strong>P 5.10.3.20 Process référence prédéfinie 8</strong></td><td></td><td></td></tr>
<tr><td>Configurer la valeur de la référence prédéfinie.</td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong> 8</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de</strong> 6044<br><strong>paramètre :</strong></td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
</table>
</div>

<span id="page-232"></span>

#### Description des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.21 Temps de montée de la rampe référence de process

Configurer la vitesse de montée de la rampe pour atteindre le point de consigne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6005</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.22 Temps de descente de la rampe référence de process

Configurer la vitesse de descente de la rampe pour le point de consigne.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10000</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6006</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.23 Cste temps filtre passe-bas référence de process

Configurer la constante de temps du filtre de référence. Le réglage sur 0 désactive le filtre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 30000.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6083</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.24 Vitesse de démarrage du contrôleur de process

Configurer la vitesse de démarrage du contrôleur de process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6056</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.3.26 Mise à l'échelle de la référence de process via le bus de terrain

Configurer l’échelle de référence du bus de terrain pour une référence de 100 %.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6030</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.11.5 Retour (indice de menu 5.10.4)

### P 5.10.4.1 Mode de retour

Sélectionner la fonction pour combiner les retours 1 et 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Retour 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
</table>
</div>

<span id="page-233"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>6008</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Retour 1</td><td>Utiliser uniquement la valeur de la source du retour 1.</td></tr>
<tr><td>1</td><td>Retour 2</td><td>Utiliser uniquement la valeur de la source du retour 2.</td></tr>
<tr><td>2</td><td>Somme</td><td>Ajouter des références des sources 1 et 2 ensemble.</td></tr>
<tr><td>3</td><td>Différence</td><td>Soustraire la source 2 de la source 1.</td></tr>
<tr><td>4</td><td>Moyenne</td><td>Valeur moyenne des sources 1 et 2.</td></tr>
<tr><td>5</td><td>Minimum</td><td>Utiliser la valeur la plus basse des sources 1 et 2.</td></tr>
<tr><td>6</td><td>Maximum</td><td>Utiliser la valeur la plus élevée des sources 1 et 2.</td></tr>
</table>
</div>

### P 5.10.4.2 Type retour 1

Sélectionner le type de retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Borne de retour analogique)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6021</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Retour désactivé</td><td></td></tr>
<tr><td>1</td><td>Borne de retour analogique</td><td>Utiliser la valeur de retour de l’entrée analogique.</td></tr>
<tr><td>2</td><td>Retour bus de terrain</td><td>Utiliser la valeur de retour du bus de terrain.</td></tr>
</table>
</div>

### P 5.10.4.3 Maximum retour 1

Configurer la valeur de mise à l’échelle max. du retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6015</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.4.4 Minimum retour 1

Configurer la valeur de mise à l’échelle min. du retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6016</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
</table>
</div>

<span id="page-234"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.4.5 Entrée analogique retour 1

Sélectionner l’entrée ou une valeur fixe prédéfinie pour le retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6027</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.4.6 Conversion retour 1

Sélectionner une fonction de conversion pour le retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Linéaire)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6009</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Linéaire</td><td>La valeur du retour n’est pas convertie.</td></tr>
<tr><td>1</td><td>Quadratique</td><td>La valeur de retour est convertie par la racine carrée de la valeur.</td></tr>
</table>
</div>

### P 5.10.4.7 Type retour 2

Sélectionner le type de retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Retour désactivé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6022</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Retour désactivé</td><td></td></tr>
<tr><td>1</td><td>Borne de retour analogique</td><td>Utiliser la valeur de retour de l’entrée analogique.</td></tr>
<tr><td>2</td><td>Retour bus de terrain</td><td>Utiliser la valeur de retour du bus de terrain.</td></tr>
</table>
</div>

### P 5.10.4.8 Maximum retour 2

Configurer la valeur de mise à l’échelle max. du retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6017</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
</table>
</div>

<span id="page-235"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.4.9 Minimum retour 2

Configurer la valeur de mise à l’échelle min. du retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6018</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.4.10 Entrée analogique retour 2

Configurer l’entrée pour le retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6028</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.4.11 Conversion retour 2

Sélectionner une fonction de conversion pour le retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Linéaire)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6010</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Linéaire</td><td>La valeur du retour n’est pas convertie.</td></tr>
<tr><td>1</td><td>Quadratique</td><td>La valeur de retour est convertie par la racine carrée de la valeur.</td></tr>
</table>
</div>

### P 5.10.4.17 Cste temps filtre de retour

Configurer la constante de temps du filtre de retour. Pertinent si le signal de retour fluctue ou est bruyant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 30000.00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6084</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.11.6 Contrôleur du PID (indice de menu 5.10.5)

### P 5.10.5.1 Gain proportionnel

Configurer le gain proportionnel du contrôleur du PID.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100000)</td></tr>
</table>
</div>

<span id="page-236"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>6065</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.5.2 Temps d’intégration

Configurer le temps d’intégration du contrôleur du PID.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6058</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.5.3 Réinitialisation intégrale

Réinitialise la partie I du contrôleur du PID. La sélection revient automatiquement à faux. Réinitialiser la partie I permet de démarrer à partir d’un point bien défini après avoir effectué une modification dans le process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6060</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0236-08.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### P 5.10.5.4 Anti-saturation

Activer l’anti-saturation qui arrête la régulation d’une erreur lorsque la vitesse minimale ou maximale est atteinte.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Activé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6061</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0236-14.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### P 5.10.5.5 Temps dérivé

Configurer le temps dérivé du contrôleur du PID. Le différenciateur ne réagit pas à une erreur constante, mais fournit un gain uniquement lorsque l’erreur change. Plus le temps de dérivée du PID est court, plus le gain du différenciateur est important. Lorsqu’il est défini sur 0, la part dérivée est désactivée.

<span id="page-237"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6068</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.5.6 Gain dérivé

Configurer une limite pour le gain différentiel. S’il n’y a pas de limite, le gain différentiel augmente en cas de changements rapides. Pour obtenir un gain différentiel pur gain différentielaux changements lents et un gain différentiel constant aux changements rapides, limiter le gain différentiel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (1 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6069</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.5.7 PID inversé

Inverse la sortie du contrôleur du PID.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6066</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0237-09.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

## 6.6.11.7 Contrôleur d’anticipation (indice de menu 5.10.6)

### P 5.10.6.1 Facteur de l’anticipation avancée

Configurer le facteur de l'anticipation PID. Le facteur envoie une fraction constante du signal de référence pour contourner le contrôle PID. Le facteur d’anticipation permet de réduire le dépassement et d’augmenter la dynamique lorsque la référence est modifiée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6063</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.6.2 Maximum anticipation avancée

Configurer la valeur de mise à l’échelle de l'anticipation avancée qui correspond à la valeur maximale pour la source de référence sélectionnée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6011</td><td><strong>Unité :</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-238"></span>

#### Description des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.6.3 Minimum anticipation avancée

Configurer la valeur de mise à l’échelle du controleur de l'anticipation avancée qui correspond à la valeur minimale pour la source de référence sélectionnée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6012</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.6.4 Mode de référence de l'anticipation avancée

Sélectionner la source de référence pour le contrôleur d'anticipation avancée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Aucun)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6019</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td><td>Aucune source sélectionnée.</td></tr>
<tr><td>1</td><td>Entrée référence 1</td><td>Utiliser la référence de la référence 1 E/S.</td></tr>
<tr><td>2</td><td>Entrée référence 2</td><td>Utiliser la référence de la référence E/S 2.</td></tr>
<tr><td>3</td><td>Référence d’entrée analogique 1+2</td><td>Utiliser la somme des valeurs des sources E/S 1 et 2 comme source de référence.</td></tr>
<tr><td>4</td><td>Référence du bus de terrain</td><td>Utiliser la valeur du bus de terrain comme source de référence.</td></tr>
</table>
</div>

### P 5.10.6.5 Entrée référence de l'anticipation avancée 1

Sélectionner l’entrée référence 1 du contrôleur d’anticipation avancée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 29999)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6023</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.6.6 Entrée référence de l'anticipation avancée 2

Configurer l’entrée référence 2 du contrôleur d’anticipation avancée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 29999)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6024</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.6.7 Inversion de l’anticipation avancée

<span id="page-239"></span>

Inverse la réaction du contrôleur d'anticipation avancée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6073</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0239-04.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

## 6.6.11.8 Réglage automatique (indice de menu 5.10.7)

### P 5.10.7.1 Réglage automatique du contrôleur de process

Active le processus de réglage automatique du contrôleur de process. Nécessite un signal de démarrage et revient à faux une fois l’opération terminée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6901</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0239-11.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

### P 5.10.7.2 Référence de réglage automatique

Configurer le point de référence où le réglage automatique est exécuté. Les valeurs sont saisies en unités de process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (-1000000 à 1000000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6902</td><td><strong>Unité :</strong></td><td>UnitéDeProcessPersonnalisée</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.10.7.3 Type boucle fermée

Sélectionne la constante de temps « tau » de votre système. Elle doit être configurée comme suit : <10 s – PRESSION RAPIDE, 10-30 s – PRESSION LENTE, 30-600 s – TEMPÉRATURE RAPIDE, > 600 s – TEMPÉRATURE LENTE.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 (Pression rapide)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>7000</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0239-20.png){width=701px}

<span id="page-240"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>10</td><td>Pression rapide</td><td></td></tr>
<tr><td>30</td><td>Pression lente</td><td></td></tr>
<tr><td>600</td><td>Température rapide</td><td></td></tr>
<tr><td>1800</td><td>Température lente</td><td></td></tr>
</table>
</div>
