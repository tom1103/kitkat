# 6.6.9.3 Contrôleur de vitesse (indice de menu 5.8.2)

## 6.6.9.3.1 Réglages de base (indice de menu 5.8.2.1)

P 5.8.2.1.1 Type de contrôleur de vitesse

Sélectionner le type de contrôleur de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1 (Contrôleur PI)</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5005</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>UINT</td><td><strong>Type d’accès :</strong></td><td>Lecture/Écriture conditionnelle</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Contrôleur P</td><td>Sélectionner le contrôleur P (contrôle proportionnel).</td></tr>
<tr><td>1</td><td>Contrôleur PI</td><td>Sélectionner le contrôleur PI (contrôle proportionnel et d’intégration).</td></tr>
</table>
</div>

P 5.8.2.1.2 Contrôleur de vitesse FVC+ Kp

Configurer le gain proportionnel du contrôleur de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>15</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4020</td><td><strong>Unité :</strong></td><td>PourCentParHertz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.2.1.3 Contrôleur de vitesse FVC+ Ti

Configurer le temps d’intégration du contrôleur de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0,1</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4021</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.2.1.4 Gain d’anticipation d’accélération

Configurer le gain d’anticipation d’accélération. Cette option contourne le contrôleur de vitesse en ajoutant une référence de couple basée sur l’accélération demandée et l’inertie du système. Améliore le suivi des changements de référence de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4022</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.2.1.5 Cste temps filtre d’anticipation d’accélération

Configurer la constante de temps de filtrage de l’anticipation d’accélération.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00 à 1000000.00)</td></tr>
</table>
</div>

<span id="page-188"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>4039</td><td><strong>Unité :</strong></td><td>ms</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.2.1.7 Contrôleur de vitesse VVC+ Kp

Configurer le gain proportionnel du contrôleur de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.015</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4080</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

P 5.8.2.1.8 Contrôleur de vitesse VVC+ Ti

Configurer le temps d’intégration du contrôleur de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.008</td><td><strong>Type de paramètre :</strong></td><td>Plage (0,001 à 20)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4081</td><td><strong>Unité :</strong></td><td>s</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

## 6.6.9.3.2 Réglages avancés (indice de menu 5.8.2.2)

P 5.8.2.2.1 Gain de friction virtuelle

Configurer le gain de friction virtuelle, en ajoutant une friction à la boucle de commande de vitesse pour augmenter l’amortissement et la stabilité. Il est automatiquement ajusté lorsque l’inertie du système est modifiée et que le paramètre « 5.8.11.1 Réglage automatique du contrôleur de vitesse » est actif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4549</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.2.2.2 Contrôleur vitesse faible

Active le contrôleur vitesse faible. Il doit être actif si une réponse de couple rapide est nécessaire à des références de vitesse faibles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4070</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../../_img/p0188-15.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>

P 5.8.2.2.3 Gain du contrôleur vitesse faible

<span id="page-189"></span>

Configurer la partie proportionnelle du contrôleur vitesse faible. Une valeur plus élevée entraîne une dynamique plus élevée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4071</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.2.2.4 Ratio Kp à vitesse faible

Configurer le rapport de gain pour la partie proportionnelle du contrôleur de vitesse à des fréquences inférieures à la valeur définie dans « 5.8.2.2.5 Adaptation Kp vitesse faible ».

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (1 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4072</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.2.2.5 Adaptation Kp vitesse faible

Configurer la vitesse en dessous de laquelle le gain proportionnel du contrôleur de vitesse utilise pleinement la valeur définie dans « 5.8.2.2.4 Rapport Kp à vitesse faible ».

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4073</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.2.2.6 Adaptation Kp haute vitesse

Configurer la vitesse au-dessus de laquelle le gain proportionnel du contrôleur de vitesse utilise pleinement la valeur définie dans « 5.8.2.1.2 Contrôleur de vitesse FVC+ Kp».

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 10000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4074</td><td><strong>Unité :</strong></td><td>Hz</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.2.2.7 Ratio Kp à couple faible

Configurer le rapport de gain pour la partie proportionnelle du contrôleur de vitesse à un niveau de couple inférieur à la limite inférieure de couple.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (1 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4075</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.2.2.8 Adaptation Kp couple faible

Configurer le niveau de couple en dessous duquel le gain proportionnel du contrôleur de vitesse utilise pleinement la valeur définie dans « 5.8.2.2.7 Rapport Kp à couple faible ».

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
</table>
</div>

<span id="page-190"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Numéro de paramètre :</strong></td><td>4077</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.2.2.9 Adaptation Kp Couple élevé

Configurer le niveau de couple au-dessus duquel le gain proportionnel du contrôleur de vitesse utilise pleinement la valeur définie dans « 5.8.2.1.2 Contrôleur de vitesse FVC+ Kp ».

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>–</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4078</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.2.2.10 Adaptation Kp min. à flux faible

Configurer le rapport de gain pour la partie proportionnelle, si le flux est réduit par l’affaiblissement du champ ou l’optimisation automatique de l’énergie (AEO).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>40</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 100)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>4079</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.2.2.11 Gain d’amortissement vitesse nulle

Configurer le gain d’amortissement à vitesse nulle. Cela atténue les fluctuations de vitesse lorsque la référence de vitesse est 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100</td><td><strong>Type de paramètre :</strong></td><td>Plage (0 à 1000)</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5434</td><td><strong>Unité :</strong></td><td>%</td></tr>
<tr><td><strong>Type de données :</strong></td><td>REAL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

### P 5.8.2.2.12 Anticipation de couple supplémentaire

Active l’anticipation de couple supplémentaire à l’aide de la chaîne de référence de couple. Un couple supplémentaire peut être ajouté à la sortie du contrôleur de vitesse à l’aide de la référence de couple normale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Faux</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>5020</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>BOOL</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

![](../../../_img/p0190-15.png){width=362px}

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Désactivé</td><td>Désactive la fonction.</td></tr>
<tr><td>1</td><td>Activée</td><td>Active cette fonction.</td></tr>
</table>
</div>
