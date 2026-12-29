# 7.9.3 Entrées/sorties analogiques (indice de menu 9.5) 7.9.3.1 Borne de sortie 31 (indice de menu 9.5.1)

### P 9.5.1.1 Mode T31

Régler la plage de la sortie analogique de la borne 31.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [0-20 mA]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>690</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>0-20 mA</td></tr>
<tr><td>1</td><td>4-20 mA</td></tr>
</table>
</div>

### P 9.5.1.2 Sortie ANA T31

Sélectionner la fonction de la borne 31.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100 [Fréquence sortie]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>691</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td></tr>
<tr><td>100</td><td>Fréquence de sortie</td></tr>
<tr><td>101</td><td>Référence</td></tr>
<tr><td>102</td><td>Retour</td></tr>
<tr><td>103</td><td>Courant du moteur</td></tr>
<tr><td>104</td><td>Couple rel./limit</td></tr>
<tr><td>105</td><td>Couple rel./nominal</td></tr>
<tr><td>106</td><td>Puissance</td></tr>
<tr><td>107</td><td>du frein</td></tr>
<tr><td>109</td><td>Max Out Freq (Fréq. sortie max.)</td></tr>
<tr><td>113</td><td>Sortie verr. PID</td></tr>
</table>
</div>

![](../../_img/p0247-13.png){width=720px}

<span id="page-248"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>139</td><td>Ctrl par bus</td></tr>
<tr><td>254</td><td>Tension bus CC</td></tr>
</table>
</div>

### P 9.5.1.3 Échelle max. sortie T31

Mettre à l’échelle la valeur maximale de sortie (20 mA) du signal analogique à la borne 31. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière de la variable sélectionnée au P 9.5.1.2 Sortie ANA born.31.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100.00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-200,00)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>694</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0248-05.png){width=682px}

**Illustration 89: Échelle de sortie en fonction du courant**

### P 9.5.1.4 Échelle min. sortie T31

Mettre à l’échelle la valeur maximale de sortie (20 mA) du signal analogique à la borne 31. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière de la variable sélectionnée au P 9.5.1.2 Sortie ANA born.31.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-200,00)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>693</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 9.5.1.5 Ctrl bus sortie born. 31

Maintient le niveau analog. de sortie 31 si contrôlée par bus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-16384)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>696</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.9.3.2 Borne d’entrée 33 (indice de menu 9.5.2)

### P 9.5.2.1 Mode T33

Sélectionner le mode de fct de la borne 33.

<span id="page-249"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Mode tension]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>619</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Mode courant</td></tr>
<tr><td>1</td><td>Mode tension</td></tr>
</table>
</div>

### P 9.5.2.2 Ech.max.U/born.33

Saisir la tension (V) correspondant à la valeur de référence haute, comme définie au P 9.5.2.6 Val.ret./réf.haut.born.33

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-10,00)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>611</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 9.5.2.3 Ech.min.U/born.33

Saisir la tension (V) correspondant à la valeur de référence basse (définie au P 9.5.2.7 Val.ret./réf.bas.born.33). La valeur doit être réglée sur >1 V pour activer la fonction de temporisation zéro signal du P 9.5.6.2 Fonction/Tempo60.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,07</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-10,00)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>610</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 9.5.2.4 Ech.max.I/born.33

Saisir le courant (mA) correspondant à la valeur de référence haute (définie au P 9.5.2.6 Val.ret./réf.haut.born.33).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>20,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-20,00)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>613</td><td><strong>Unité :</strong></td><td>mA</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 9.5.2.5 Ech.min.I/born.33

Saisir le courant (mA) correspondant à la valeur de référence basse (définie au P 9.5.2.7 Val.ret./réf.bas.born.33). La valeur doit être réglée sur >2 mA pour activer la fonction de temporisation zéro signal du P 9.5.6.2 Fonction/Tempo60.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-20,00)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>612</td><td><strong>Unité :</strong></td><td>mA</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 9.5.2.6 Val.ret./réf.haut.born.33

<span id="page-250"></span>

Saisir la valeur de réf. ou de signal de retour correspondant à la tension ou au courant défini aux paramètres P 9.5.2.2 Ech.max.U/ born.33 / P 9.5.2.4 Ech.max.I/born.33.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>615</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int 32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 9.5.2.7 Val.ret./réf.bas.born.33

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini aux paramètres P 9.5.2.3 Ech.min.U/ born.33 / P 9.5.2.5 Ech.min.I/born.33.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>614</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int 32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 9.5.2.8 Constante tps filtrage T33

Saisir la constante de temps de filtrage. Il s’agit d’une constante de temps numérique du filtre passe-bas de 1er ordre pour la suppression du bruit électrique sur la borne 33. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,01</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,01-10,00)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>616</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 9.5.2.9 Échelle bande morte tension T33

Une valeur différente de zéro pour le paramètre active la fonction de bande morte. La bande morte définit une bande qui peut geler la référence de vitesse pointée par un signal d’entrée analogique mis à l’échelle, ou ignorer les variations imprévues à la vitesse souhaitée causées par des perturbations du signal de référence. La largeur de la bande morte est la valeur double de P 9.5.2.9 Échelle bande morte tension T33.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-500)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>617</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 9.5.2.10 Échelle bande morte courant T33

Une valeur différente de zéro pour le paramètre active la fonction de bande morte. La bande morte définit une bande qui peut geler la référence de vitesse pointée par un signal d’entrée analogique mis à l’échelle, ou ignorer les variations imprévues à la vitesse souhaitée causées par des perturbations du signal de référence. La largeur de la bande morte est la valeur double de P 9.5.2.10 Échelle bande morte courant T33.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-1000)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>618</td><td><strong>Unité :</strong></td><td>mA</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../_img/p0250-15.png){width=701px}

<span id="page-251"></span>

###### Fonction de bande morte

- Une valeur différente de zéro pour le paramètre Échelle bande morte tension/courant active la fonction de bande morte. La bande morte définit une bande qui peut geler la référence de vitesse pointée par un signal d’entrée analogique mis à l’échelle, ou ignorer les variations imprévues à la vitesse souhaitée causées par des perturbations du signal de référence.

- La largeur de la bande morte est la valeur double de l’Échelle bande morte tension/courant.

- Le point central de la bande morte est la valeur moyenne des valeurs Haute et Basse de la tension ou du courant.

- Quand Val.ret./réf.basest une valeur négative et que le paramètre de la valeur AI minimum Éch.min.U/I est défini sur 0, si le signal d’entrée analogique est perdu (valeur d’entrée AI = 0), le moteur fonctionne à la valeur de Val.ret./réf.bas sans attente. Cela entraînerait un risque d’incertitude ou un danger. Par conséquent, les paramètres AI Éch.min.U/I doivent être définis comme une valeur non nulle, comme 2 V ou 4 mA.

- <u>Illustration 90 est un exemple d’utilisation de l’entrée analogique T33 (mode tension, 2-10 V) pour la fonction de bande morte afin</u> de commander le fonctionnement du moteur entre -50 Hz et 50 Hz.

![](../../_img/p0251-07.png){width=682px}

**Illustration 90: Exemple de fonction de bande morte**

Les réglages types des paramètres sont indiqués dans les tableaux suivants.

**Tableau 67: Données des paramètres clés de la fonction de bande morte**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Données</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>P 9.5.2.1 Mode T33</td><td>[1] Mode tension</td><td>619</td></tr>
<tr><td>P 9.5.2.2 Ech.max.U/born.33</td><td>10.00 V</td><td>611</td></tr>
<tr><td>P 9.5.2.3 Ech.min.U/born.33</td><td>2,00 V</td><td>610</td></tr>
<tr><td>P 9.5.2.6 Val.ret./réf.haut.born.33</td><td>50,000</td><td>615</td></tr>
<tr><td>P 9.5.2.7 Val.ret./réf.bas.born.33</td><td>-50,000</td><td>614</td></tr>
<tr><td>P 9.5.2.9 Échelle bande morte tension T33</td><td>0,5 V</td><td>617</td></tr>
</table>
</div>

**Tableau 68: Données des paramètres correspondants**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Données</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>P 5.5.3.1 Plage de référence</td><td>[1] -Max~+Max</td><td>300</td></tr>
<tr><td>P 5.5.3.3 Référence maximale</td><td>50.00</td><td>303</td></tr>
<tr><td>P 5.5.3.7 Source référence 1</td><td>[1] Entrée ANA 33</td><td>315</td></tr>
</table>
</div>

<span id="page-252"></span>

**Tableau 68: Données des paramètres correspondants -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Données</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>P 5.5.3.8 Source référence 2</td><td>[0] Pas de fonction</td><td>316</td></tr>
<tr><td>P 5.5.3.9 Source référence 3</td><td>[0] Pas de fonction</td><td>317</td></tr>
<tr><td>P 5.8.1 Sens de rotation</td><td>[2] Les deux sens</td><td>410</td></tr>
</table>
</div>

##### P 9.5.2.15 Zéro signal born.33

Désactive la surveillance zéro signal, p. ex. si les sorties analogiques sont utilisées dans le cadre d’un système d’E/S décentralisé (si elles sont utilisées pour alimenter un système de gestion des bâtiments avec des données et ne font pas partie de fonctions de commande liées au variateur).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Activé]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>603</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td></tr>
<tr><td>1</td><td>Activée</td></tr>
</table>
</div>

## 7.9.3.3 Borne d’entrée 34 (indice de menu 9.5.3)

##### P 9.5.3.1 Mode T34

Sélectionner si la borne 34 est utilisée pour l’entrée de courant ou de tension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Mode tension]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>629</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Mode courant</td></tr>
<tr><td>1</td><td>Mode tension</td></tr>
</table>
</div>

##### P 9.5.3.2 Ech.max.U/born.34

Saisir la tension (V) correspondant à la valeur de référence haute, comme définie au P 9.5.3.6 Val.ret./réf.haut.born.34

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-10,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>621</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.3.3 Ech.min.U/born.34

<span id="page-253"></span>

Saisir la tension (V) correspondant à la valeur de référence basse (définie au P 9.5.3.7 Val.ret./réf.bas.born.34). La valeur doit être réglée sur >1 V afin d’activer la fonction de temporisation zéro signal du P 9.5.6.2 Fonction/Tempo60.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,07</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-10,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>620</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.3.4 Ech.max.I/born.34

Saisir le courant (mA) correspondant à la valeur de référence haute (définie au P 9.5.3.6 Val.ret./réf.haut.born.34).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>20,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-20,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>623</td><td><strong>Unité :</strong></td><td>mA</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.3.5 Ech.min.I/born.34

Saisir le courant (mA) correspondant à la valeur de référence basse (définie au P 9.5.3.7 Val.ret./réf.bas.born.34). La valeur doit être réglée sur >2 mA afin d’activer la fonction de temporisation zéro signal du P 9.5.6.2 Fonction/Tempo60.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,00-20,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>622</td><td><strong>Unité :</strong></td><td>mA</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.3.6 Val.ret./réf.haut.born.34

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini(e) au P 9.5.3.2 Ech.max.U/born.34 ou P 9.5.3.4 Ech.max.I/born.34.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Numéro de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>625</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int 32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.3.7 Val.ret./réf.bas.born.34

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini(e) au paramètre P 9.5.3.3 Ech.max.U/ born.34 ou P 9.5.3.5 Ech.max.I/born.34.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Numéro de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>624</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int 32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.3.8 Constante tps filtrage T34

Saisir la constante de temps de filtrage. Il s’agit d’une constante de temps numérique du filtre passe-bas de 1er ordre pour la suppression du bruit électrique. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

<span id="page-254"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,01</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,01-10,00)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>626</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.3.9 Échelle bande morte tension T34

Une valeur différente de zéro pour le paramètre active la fonction de bande morte. La bande morte définit une bande qui peut geler la référence de vitesse pointée par un signal d’entrée analogique mis à l’échelle, ou ignorer les variations imprévues à la vitesse souhaitée causées par des perturbations du signal de référence. La largeur de la bande morte est la valeur double de P 9.5.3.9 Échelle bande morte tension T34.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-500)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>627</td><td><strong>Unité :</strong></td><td>V</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.3.10 Échelle bande morte courant T34

Une valeur différente de zéro pour le paramètre active la fonction de bande morte. La bande morte définit une bande qui peut geler la référence de vitesse pointée par un signal d’entrée analogique mis à l’échelle, ou ignorer les variations imprévues à la vitesse souhaitée causées par des perturbations du signal de référence. La largeur de la bande morte est la valeur double de P 9.5.3.10 Échelle bande morte courant T34.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>628</td><td><strong>Unité :</strong></td><td>mA</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint16</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.3.15 Zéro signal born.34

Désactive la surveillance zéro signal, p. ex. si les sorties analogiques sont utilisées dans le cadre d’un système d’E/S décentralisé (si elles sont utilisées pour alimenter un système de gestion des bâtiments avec des données et ne font pas partie de fonctions de commande liées au variateur).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 [Activé]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>604</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td></tr>
<tr><td>1</td><td>Activée</td></tr>
</table>
</div>

## 7.9.3.4 Référence du potentiomètre (indice de menu 9.5.4)

##### P 9.5.4.1 Réf. haut. potentiomètre

Régler la valeur de référence pour qu’elle corresponde à la position maximale du potentiomètre du panneau de commande.

<span id="page-255"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50,000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>682</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.4.2 Réf. bas. potentiomètre

Régler la valeur de référence pour qu’elle corresponde à la position minimale du potentiomètre du panneau de commande.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999,000-4999,000)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>681</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>int32</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 7.9.3.5 Zéro signal (indice de menu 9.5.6)

##### P 9.5.6.1 Réponse zéro signal

Saisir la durée de la temporisation. La fonction définie au P 9.5.6.2 Fonction/Tempo60 est activée lorsque le signal d’entrée sur la borne est < 50 % de la valeur minimale (p. ex. valeur minimale du mode tension à borne 33 est P 9.5.2.3 Ech.min.U/born.33) pendant une durée définie dans le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (1-99)</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>600</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>uint8</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

##### P 9.5.6.2 Fonction/Tempo60

Sélectionner la fonction de temporisation. La fonction définie dans le paramètre est activée lorsque le signal d’entrée sur la borne est < 50 % de la valeur minimale (p. ex. valeur minimale du mode tension à borne 33 est P 9.5.2.3 Ech.min.U/born.33) pendant une durée définie dans le P 9.5.6.1 Réponse zéro signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Inactif]</td><td><strong>Type de paramètre</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre</strong></td><td>601</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td></tr>
<tr><td>1</td><td>Sortie gelée</td></tr>
<tr><td>2</td><td>Arrêt</td></tr>
<tr><td>3</td><td>Jogging</td></tr>
<tr><td>4</td><td>Vitesse max.</td></tr>
<tr><td>5</td><td>Arrêt et alarme</td></tr>
</table>
</div>

<span id="page-256"></span>
