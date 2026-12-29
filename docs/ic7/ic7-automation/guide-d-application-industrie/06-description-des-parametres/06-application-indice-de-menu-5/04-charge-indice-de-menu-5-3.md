# 6.6.4 Charge (indice de menu 5.3)

## 6.6.4.1 État de la charge (indice de menu 5.3.1)

### P 5.3.1.1 État de l’estimation de l’inertie

Indique l’état de la procédure d’estimation de l’inertie. 0 = Inactif, 1 = En cours, 2 = Terminé correctement, 3 = Terminé incorrectement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>NA</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>666</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture seule</td></tr>
</table>
</div>

![](../../_img/p0147-09.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Inactif</td><td></td></tr>
<tr><td>1</td><td>En cours</td><td></td></tr>
<tr><td>2</td><td>Effectués correctement</td><td></td></tr>
<tr><td>3</td><td>Terminé de façon incorrecte</td><td></td></tr>
</table>
</div>

## 6.6.4.2 Inertie (indice de menu 5.3.2)

### P 5.3.2.1 Mode estimation de l’inertie

Configurer le mode pour l’estimation de l’inertie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Inactif)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>668</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

<span id="page-148"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Off</td><td>Cette caractéristique est désactivée.</td></tr>
<tr><td>1</td><td>Sans profil de charge</td><td>La commande de démarrage suivante lance une séquence de test – Sans charge dépendante de la vitesse.</td></tr>
<tr><td>2</td><td>Avec profil de charge</td><td>La commande de démarrage suivante lance une séquence de test – Avec charge dépendante de la vitesse.</td></tr>
</table>
</div>

### P 5.3.2.2 Temporisation estimation de l’inertie

Configurer le temps avant qu’un message d’événement ne soit généré si l’estimation de l’inertie ne peut pas être finalisée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>900</td><td><strong>Type de paramètre :</strong></td><td>Plage (120 à 1800)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>669</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.3.2.3 Inertie du système

Configurer l’inertie du système.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>667</td><td><strong>Unité :</strong></td><td>kgm²</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.4.3 Couple et AEO (indice de menu 5.3.3)

### P 5.3.3.1 Caractéristique de couple

Sélectionner les caractéristiques de couple correspondant aux besoins de l’application.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 (Couple constant (CT))</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2809</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Couple constant (CT)</td><td>Généralement utilisé pour les applications où une charge élevée est présente sur toute la plage de vitesse.</td></tr>
<tr><td>1</td><td>Couple variable (VT)</td><td>Généralement utilisé avec des charges quadratiques comme les ventilateurs et les pompes centrifuges.</td></tr>
<tr><td>2</td><td>Optimisation automatique de l’énergie (AEO)</td><td>La magnétisation du moteur est adaptée à la charge de courant. Cette fonctionnalité optimise l’efficacité énergétique, mais réduit la dynamique de changements de couple.</td></tr>
</table>
</div>

### P 5.3.3.2 Vitesse minimale AEO

Configurer la vitesse à partir de laquelle l’optimisation automatique de l’énergie (AEO) est active.

<span id="page-149"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 2000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2810</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.3.3.3 Magnétisation minimale AEO

Configurer le courant de magnétisation minimale utilisé par la fonction AEO (optimisation automatique de l’énergie).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>40</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>2811</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.3.3.4 Magnétisation à vitesse nulle pour couple variable

Configurer le niveau de courant de magnétisation à vitesse nulle. Utilisé dans les réglages de couple variable (VT).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>66</td><td><strong>Type de paramètre :</strong></td><td>Plage (40 à 90)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>8020</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>
