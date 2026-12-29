# 7.6.13 Données du bus de terrain (indice de menu 5.27)

### P 5.27.1 Sélection écriture PCD

Utiliser ce paramètre pour sélectionner les paramètres à attribuer aux télégrammes du PCD. Le nombre de PCD disponibles dépend du type de télégramme. Les valeurs contenues dans les PCD sont ensuite écrites dans les paramètres sélectionnés sous forme de valeurs de données.

Saisir jusqu’à 16 mappages prédéfinis différents 0-15 dans ce paramètre en utilisant une programmation de type tableau. Si ce paramètre est actif, les adresses 2810 à 2825 représentent les valeurs des 16 paramètres. Si ce paramètre n’est pas actif, les adresses 2810 et 2811 sont utilisées comme mot de contrôle de données d’entrée de variateur et référence du bus. Les adresses 2812 à 2825 sont réservées.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Aucun]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>842</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td></tr>
<tr><td>1</td><td>Référence minimale</td></tr>
<tr><td>2</td><td>Référence maximale</td></tr>
<tr><td>3</td><td>Temps d’accél. rampe 1</td></tr>
<tr><td>4</td><td>Temps de décél. rampe 1</td></tr>
<tr><td>5</td><td>Temps d’accél. rampe 2</td></tr>
<tr><td>6</td><td>Temps de décél. rampe 2</td></tr>
<tr><td>7</td><td>Tps rampe Jog.</td></tr>
<tr><td>8</td><td>Temps rampe arrêt rapide</td></tr>
<tr><td>9</td><td>Vitesse moteur limite basse [Hz]</td></tr>
<tr><td>10</td><td>Vitesse moteur limite haute [Hz]</td></tr>
<tr><td>11</td><td>Ctrl bus sortie dig.&amp;relais</td></tr>
<tr><td>13</td><td>Ctrl bus sortie born. 31</td></tr>
<tr><td>15</td><td>Mot ctrl port FC</td></tr>
<tr><td>16</td><td>Réf. port FC</td></tr>
<tr><td>81</td><td>Déf. par utilis. 0</td></tr>
<tr><td>82</td><td>Déf. par utilis. 1</td></tr>
<tr><td>83</td><td>Déf. par utilis. 2</td></tr>
<tr><td>84</td><td>Déf. par utilis. 3</td></tr>
<tr><td>85</td><td>Déf. par utilis. 4</td></tr>
<tr><td>86</td><td>Déf. par utilis. 5</td></tr>
<tr><td>87</td><td>Déf. par utilis. 6</td></tr>
<tr><td>88</td><td>Déf. par utilis. 7</td></tr>
</table>
</div>

<span id="page-187"></span>

### P 5.27.2 Sélection lecture PCD

Utiliser ce paramètre pour sélectionner les paramètres à attribuer aux PCD des télégrammes. Le nombre de PCD disponibles dépend du type de télégramme. Les PCD contiennent les valeurs de données réelles des paramètres sélectionnés.

Saisir jusqu’à 16 mappages prédéfinis différents 0-15 dans ce paramètre en utilisant une programmation de type tableau. Si ce paramètre est actif, les adresses 2910 à 2925 représentent les valeurs des 16 paramètres. Si ce paramètre n’est pas actif, les adresses 2910 et 2911 sont utilisées comme registre de mot d’état et valeur réelle principale. Les adresses 2912 à 2925 sont réservées.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Aucun]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>843</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Aucun</td></tr>
<tr><td>1</td><td>Heures mises ss tension</td></tr>
<tr><td>2</td><td>Heures fonction.</td></tr>
<tr><td>3</td><td>Compteur kWh</td></tr>
<tr><td>4</td><td>Mot contrôle</td></tr>
<tr><td>5</td><td>Référence [unité]</td></tr>
<tr><td>6</td><td>Référence %</td></tr>
<tr><td>7</td><td>Mot d’état</td></tr>
<tr><td>8</td><td>Valeur réelle princ. [%]</td></tr>
<tr><td>9</td><td>Lect.Paramétr</td></tr>
<tr><td>10</td><td>Puissance [kW]</td></tr>
<tr><td>11</td><td>Puissance moteur [ch]</td></tr>
<tr><td>12</td><td>Tension du moteur</td></tr>
<tr><td>13</td><td>Fréquence</td></tr>
<tr><td>14</td><td>Courant du moteur</td></tr>
<tr><td>15</td><td>Fréquence [%]</td></tr>
<tr><td>16</td><td>Couple [Nm]</td></tr>
<tr><td>17</td><td>Thermique moteur</td></tr>
<tr><td>18</td><td>Tension bus CC</td></tr>
<tr><td>19</td><td>Température du radiateur</td></tr>
<tr><td>20</td><td>Thermique onduleur</td></tr>
<tr><td>22</td><td>Réf. externe</td></tr>
<tr><td>23</td><td>Signal de retour [Unité]</td></tr>
<tr><td>24</td><td>Entrée digitale 13, 14, 15, 17, 18</td></tr>
<tr><td>25</td><td>Régl.commut.born.33</td></tr>
<tr><td>26</td><td>Entrée ANA 33</td></tr>
</table>
</div>

![](../../_img/p0187-07.png){width=720px}

<span id="page-188"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>27</td><td>Régl.commut.born.34</td></tr>
<tr><td>28</td><td>Entrée ANA 34</td></tr>
<tr><td>29</td><td>Sortie ANA 31 [mA]</td></tr>
<tr><td>30</td><td>Sortie relais</td></tr>
<tr><td>33</td><td>Mot défaut</td></tr>
<tr><td>34</td><td>Mot avertis.</td></tr>
<tr><td>35</td><td>Mot état élargi</td></tr>
<tr><td>39</td><td>Mot défaut 2</td></tr>
<tr><td>40</td><td>Mot d’avertissement 2</td></tr>
<tr><td>43</td><td>Vitesse [tr/min]</td></tr>
<tr><td>44</td><td>Sortie digitale</td></tr>
<tr><td>54</td><td>Mot état élargi 2</td></tr>
<tr><td>55</td><td>Mot défaut 3</td></tr>
<tr><td>56</td><td>Mot d’avertissement 3</td></tr>
<tr><td>81</td><td>Déf. par utilis. 8</td></tr>
<tr><td>82</td><td>Déf. par utilis. 9</td></tr>
<tr><td>83</td><td>Déf. par utilis. 10</td></tr>
<tr><td>84</td><td>Déf. par utilis. 11</td></tr>
<tr><td>85</td><td>Déf. par utilis. 12</td></tr>
<tr><td>86</td><td>Déf. par utilis. 13</td></tr>
<tr><td>87</td><td>Déf. par utilis. 14</td></tr>
<tr><td>88</td><td>Déf. par utilis. 15</td></tr>
<tr><td>100</td><td>Valeur réelle principale [N2]</td></tr>
</table>
</div>

### P 5.27.3 Déf. par utilis. PCD

Personnaliser Déf. par utilis. X du paramètre Config. écriture PCD ou Config. lecture PCD, [0–7] pour Écriture PCD, [8–15] pour Lecture PCD.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-65535)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>844</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
