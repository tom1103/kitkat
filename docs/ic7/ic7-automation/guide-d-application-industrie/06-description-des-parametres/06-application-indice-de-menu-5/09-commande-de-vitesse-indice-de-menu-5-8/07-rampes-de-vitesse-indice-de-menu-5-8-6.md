# 6.6.9.7 Rampes de vitesse (indice de menu 5.8.6)

## 6.6.9.7.1 Vue d’ensemble des rampes de vitesse

Les rampes sont utilisées pour atteindre la référence de vitesse souhaitée de manière contrôlée. Les paramètres du groupe de paramètres Speed Ramps servent à sélectionner le type de rampe et à ajuster ses formes.

Les rampes 1 à 4 peuvent être configurées comme rampes linéaires ou en S. Les rampes linéaires assurent une accélération constante du moteur. La rampe S permet au variateur de compenser les à-coups dans l’application et/ou de réduire le balancement.

La fonction anti-balancement est une sélection de type de rampe destinée aux ponts roulants à charge suspendue.

Le diagramme suivant illustre la manière dont les paramètres de rampe sont utilisés pour ajuster les profils de rampe.

![](../../../_img/p0199-09.png){width=682px}

**Illustration 68: Rampes de vitesse**

- **1** Temps d'accélération de rampe **2** Temps de décélération de rampe **3** Temps d’augmentation de l’accélération pour rampes S **4** Temps de réduction de l’accélération pour rampes S **5** Temps d’augmentation de la décélération pour rampes S **6** Temps de réduction de la décélération pour rampes S

Par ailleurs, le variateur prend en charge un profil de rampe variable, ce qui permet de modifier les temps d’accélération et de décélération de manière dynamique avec des entrées analogiques.

### Anti-balancement

La rampe anti-balancement permet un démarrage et un arrêt en douceur sans balancement excessif de la charge. La fonction antibalancement est destinée uniquement à être utilisée sur l’entraînement qui déplace la charge horizontalement.

La fonction anti-balancement ne peut être utilisée qu’avec une rampe linéaire. Si la fonction anti-balancement est activée lorsqu’une rampe en S est sélectionnée, une rampe linéaire est appliquée à la place de la rampe en S.

Lorsque la fonction anti-balancement est activée, le temps de rampe calculé dans le module anti-balancement est utilisé pendant l’accélération et la décélération de la vitesse réelle à la référence de vitesse définie.

Cette fonction est activée avec le paramètre 5.8.6.1.7 Enable Anti-Sway, et configurée avec les paramètres du groupe 5.8.6.8 Anti-Sway.

<span id="page-200"></span>

## 6.6.9.7.2 Réglages rampe vitesse (indice de menu 5.8.6.1)

P 5.8.6.1.1 Sélecteur de rampe

Sélectionner la rampe de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Rampe 1)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1100</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>4</td><td>Sélection du bit</td><td>Utiliser les entrées digitales pour sélectionner la rampe.</td></tr>
<tr><td>0</td><td>Rampe 1</td><td>Utiliser la rampe 1.</td></tr>
<tr><td>1</td><td>Rampe 2</td><td>Utiliser la rampe 2.</td></tr>
<tr><td>2</td><td>Rampe 3</td><td>Utiliser la rampe 3.</td></tr>
<tr><td>3</td><td>Rampe 4</td><td>Utiliser la rampe 4.</td></tr>
<tr><td>5</td><td>Rampe variable.</td><td></td></tr>
</table>
</div>

P 5.8.6.1.2 Entrée sélection de rampe bit 0

Sélectionner l’entrée digitale utilisée comme bit 0 pour l’adressage de la rampe de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1130</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.1.3 Entrée sélection de rampe bit 1

Sélectionner l’entrée digitale utilisée comme bit 1 pour l’adressage de la rampe de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1131</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.1.7 Activer l’anti-ballant

Active la fonctionnalité anti-ballant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (désactivé)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1144</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-201"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

## 6.6.9.7.3 Rampe 1 (indice de menu 5.8.6.2)

P 5.8.6.2.1 Type rampe 1

Sélectionner le type de rampe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Rampe linéaire)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1125</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Rampe linéaire</td><td>Utiliser la rampe linéaire.</td></tr>
<tr><td>1</td><td>Rampe S</td><td>Utiliser la rampe S pour réduire les changements de couple.</td></tr>
</table>
</div>

P 5.8.6.2.2 Temps d’accél. rampe 1

Configurer le temps d’accélération de 0 à la vitesse nominale du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1101</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.2.3 Temps de décél. rampe 1

Configurer le temps de décélération, de la vitesse nominale du moteur à 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1105</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.2.4 Temps d’augmentation accél. rampe S 1

Configurer le temps d’accélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1109</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.2.5 Temps de réduction accél. rampe S 1

Configurer le temps de réduction de l’accélération pour la rampe S.

<span id="page-202"></span>

### Description des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1113</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.2.6 Temps d’augmentation décél. rampe S 1

Configurer le temps d’augmentation de la décélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1117</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.2.7 Temps de réduction décél. rampe S 1

Configurer le temps de décélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1121</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.9.7.4 Rampe 2 (indice de menu 5.8.6.3)

P 5.8.6.3.1 Type rampe 2

Sélectionner le type de rampe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Rampe linéaire)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1126</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Rampe linéaire</td><td>Utiliser la rampe linéaire.</td></tr>
<tr><td>1</td><td>Rampe S</td><td>Utiliser la rampe S pour réduire les changements de couple.</td></tr>
</table>
</div>

P 5.8.6.3.2 Temps d’accél. rampe 2

Configurer le temps d’accélération de 0 à la vitesse nominale du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1106</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.3.3 Temps de décél. rampe 2

Configurer le temps de décélération, de la vitesse nominale du moteur à 0.

<span id="page-203"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1102</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.3.4 Temps d’augmentation accél. rampe S 2

Configurer le temps d’accélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1110</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.3.5 Temps de réduction accél. rampe S 2

Configurer le temps de réduction de l’accélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1114</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.3.6 Temps d’augmentation décél. rampe S 2

Configurer le temps d’augmentation de la décélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1118</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.3.7 Temps de réduction décél. rampe S 2

Configurer le temps de décélération pour la rampe S.

|**Valeur par défaut :**<br>1|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|
|**Numéro de**<br>1122|**Unité :**|s|
|**paramètre :**|||
|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|
|6.6.9.7.5**Rampe 3 (indice de menu 5.8.6.4)**|||
|P 5.8.6.4.1 Type rampe 3|||

Sélectionner le type de rampe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Rampe linéaire)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1127</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

<span id="page-204"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Rampe linéaire</td><td>Utiliser la rampe linéaire.</td></tr>
<tr><td>1</td><td>Rampe S</td><td>Utiliser la rampe S pour réduire les changements de couple.</td></tr>
</table>
</div>

P 5.8.6.4.2 Temps d’accél. rampe 3

Configurer le temps d’accélération de 0 à la vitesse nominale du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1103</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.4.3 Temps de décél. rampe 3

Configurer le temps de décélération, de la vitesse nominale du moteur à 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1107</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.4.4 Temps d’augmentation accél. rampe S 3

Configurer le temps d’accélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1111</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.4.5 Temps de réduction accél. rampe S 3

Configurer le temps de réduction de l’accélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1115</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.4.6 Temps d’augmentation décél. rampe S 3

Configurer le temps d’augmentation de la décélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1119</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.4.7 Temps de réduction décél. rampe S 3

Configurer le temps de décélération pour la rampe S.

<span id="page-205"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1123</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.9.7.6 Rampe 4 (indice de menu 5.8.6.5)

P 5.8.6.5.1 Type rampe 4

Sélectionner le type de rampe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Rampe linéaire)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1128</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Rampe linéaire</td><td>Utiliser la rampe linéaire.</td></tr>
<tr><td>1</td><td>Rampe S</td><td>Utiliser la rampe S pour réduire les changements de couple.</td></tr>
</table>
</div>

P 5.8.6.5.2 Temps d’accél. rampe 4

Configurer le temps d’accélération de 0 à la vitesse nominale du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1104</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.5.3 Temps de décél. rampe 4

Configurer le temps de décélération, de la vitesse nominale du moteur à 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1108</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.5.4 Temps d’augmentation accél. rampe S 4

Configurer le temps d’accélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1112</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.5.5 Temps de réduction accél. rampe S 4

Configurer le temps de réduction de l’accélération pour la rampe S.

<span id="page-206"></span>

### Description des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1116</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.5.6 Temps d’augmentation décél. rampe S 4

Configurer le temps d’augmentation de la décélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1120</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.5.7 Temps de réduction décél. rampe S 4

Configurer le temps de décélération pour la rampe S.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1124</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

6.6.9.7.7 **Rampe variable (indice de menu 5.8.6.6)** P 5.8.6.6.1 Entrée temps d’accélération

Sélectionner l’entrée ou une valeur fixe pour ajuster le temps d’accélération de la rampe variable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1132</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.6.2 Temps d’accélération maximal rampe variable

Configurer le temps d’accélération max. pour la rampe variable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>120</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1134</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.6.3 Temps d’accélération minimal rampe variable

Configurer le temps d’accélération minimal pour la rampe variable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1135</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.6.4 Entrée temps de décélération rampe variable

<span id="page-207"></span>

Sélectionner l’entrée ou une valeur fixe pour ajuster le temps de décélération de la rampe variable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1133</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.6.5 Temps de décélération maximal

Configurer le temps de décélération maximal pour la rampe variable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>120</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1136</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.6.6.6 Temps de décélération minimal rampe variable

Configurer le temps de décélération minimal pour la rampe variable.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1137</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.9.7.8 Anti-ballant (indice de menu 5.8.6.8)

### P 5.8.6.8.1 Longueur de corde

Longueur du câble utilisé dans le calcul des rampes dans la fonctionnalité anti-ballant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1.49</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.50 à 24.91)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1140</td><td><strong>Unité :</strong></td><td>LongueurEnMètres</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.6.8.2 Période de balancement

Période de balancement utilisée dans le calcul des rampes dans la fonctionnalité anti-ballant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>3</td><td><strong>Type de paramètre :</strong></td><td>Plage (1 à 50)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1141</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.6.8.3 Limite de changement de référence

Limite de changement de référence de vitesse pour l’utilisation des rampes calculées dans la fonctionnalité anti-ballant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>2</td><td><strong>Type de paramètre :</strong></td><td>Plage (1 à 50)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1142</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../../_img/p0207-20.png){width=701px}

<span id="page-208"></span>

### P 5.8.6.8.4 Temps de rampe réel

Temps de rampe réel calculé dans la fonctionnalité anti-ballant.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Plage (\* à \*)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1143</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>
