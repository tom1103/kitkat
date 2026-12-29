# 6.7.6 5-6* Sortie impulsions

**REMARQUE**

Les paramètres de ce groupe ne peuvent pas être réglés lorsque le moteur est en marche.

Ces paramètres servent à configurer les sorties impulsions avec les fonctions et mises à l’échelle correspondantes. Les bornes 27 et 29 sont attribuées à la sortie impulsions via le paramètre 5-01 Mode born.27 et le paramètre 5-02 Mode born.29, respectivement.

<span id="page-189"></span>

![](../../_img/p0189-01.png){width=682px}

**Illustration 52: Configuration des sorties impulsions**

**Tableau 32: Options d’affichage des variables de sortie**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td></td><td></td><td>Des paramètres de configuration de la mise à l’échelle et des fonc-tions de sortie des sorties impulsions sont affectés aux bornes<br>27 ou 29. Sélectionner la sortie de la borne 27 au paramètre 5-01 Mode born.27 et la sortie de la borne 29 au paramètre 5-02 Mode born.29.</td></tr>
<tr><td>[0]</td><td>Inactif</td><td></td></tr>
<tr><td>[45]</td><td>Ctrl bus</td><td></td></tr>
<tr><td>[48]</td><td>Ctrl bus, tempo.</td><td></td></tr>
<tr><td>[51]</td><td>Contrôle par MCO</td><td></td></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[100]</td><td>Fréquence de sortie</td><td></td></tr>
<tr><td>[101]</td><td>Référence</td><td></td></tr>
<tr><td>[102]</td><td>Retour</td><td></td></tr>
<tr><td>[103]</td><td>Courant du moteur</td><td></td></tr>
<tr><td>[104]</td><td>Couple rel./limit</td><td></td></tr>
<tr><td>[105]</td><td>Couple rel./Evaluer</td><td></td></tr>
<tr><td>[106]</td><td>Puissance</td><td></td></tr>
<tr><td>[107]</td><td>Vitesse</td><td></td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td></td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td></td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td></td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
</table>
</div>

<span id="page-190"></span>

### 5-60 Fréq.puls./S.born.27

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Sélectionner la sortie d’affichage pour la borne 27.</td></tr>
<tr><td>[45]</td><td>Ctrl bus</td><td></td></tr>
<tr><td>[48]</td><td>Ctrl bus, tempo.</td><td></td></tr>
<tr><td>[51]</td><td>Contrôle par MCO</td><td></td></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[100]</td><td>Fréqu. sortie 0-100</td><td></td></tr>
<tr><td>[101]</td><td>Référence min-max</td><td></td></tr>
<tr><td>[102]</td><td>Retour, +/-200%</td><td></td></tr>
<tr><td>[103]</td><td>Courant moteur 0-IMAX</td><td></td></tr>
<tr><td>[104]</td><td>Couple 0-Tlim</td><td></td></tr>
<tr><td>[105]</td><td>Couple 0-Tnom</td><td></td></tr>
<tr><td>[106]</td><td>Puissance (0–Pnom)</td><td></td></tr>
<tr><td>[107]</td><td>Vitesse</td><td></td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td></td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td></td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td></td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
</table>
</div>

### 5-62 Fréq. max. sortie impulsions 27

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5000 Hz</td><td>Type de paramètre :</td><td>Plage, 0 à 32000 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la fréquence maximale de la borne 27 correspondant à la variable de sortie sélectionnée au paramètre 5-60 Fréq.puls./S.born.27.

### 5-63 Fréq.puls./S.born.29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../../_img/p0190-08.png){width=701px}

<span id="page-191"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Sélectionner la sortie d’affichage pour la borne 27.</td></tr>
<tr><td>[45]</td><td>Ctrl bus</td><td></td></tr>
<tr><td>[48]</td><td>Ctrl bus, tempo.</td><td></td></tr>
<tr><td>[51]</td><td>Contrôle par MCO</td><td></td></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[100]</td><td>Fréqu. sortie 0-100</td><td></td></tr>
<tr><td>[101]</td><td>Référence min-max</td><td></td></tr>
<tr><td>[102]</td><td>Retour, +/-200%</td><td></td></tr>
<tr><td>[103]</td><td>Courant moteur 0-IMAX</td><td></td></tr>
<tr><td>[104]</td><td>Couple 0-Tlim</td><td></td></tr>
<tr><td>[105]</td><td>Couple 0-Tnom</td><td></td></tr>
<tr><td>[106]</td><td>Puissance (0–Pnom)</td><td></td></tr>
<tr><td>[107]</td><td>Vitesse</td><td></td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td></td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td></td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td></td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
</table>
</div>

### 5-65 Fréq. max. sortie impulsions 29

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5000 Hz</td><td>Type de paramètre :</td><td>Plage, 0 à 32000 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la fréquence maximale de la borne 27 correspondant à la variable de sortie sélectionnée au paramètre 5-60 Fréq.puls./S.born.27.

### 5-66 Fréq.puls./S.born.X30/6

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Inactif</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Inactif</td><td>Sélectionner la sortie d’affichage pour la borne 27.</td></tr>
<tr><td>[45]</td><td>Ctrl bus</td><td></td></tr>
<tr><td>[48]</td><td>Ctrl bus, tempo.</td><td></td></tr>
</table>
</div>

![](../../_img/p0191-07.png){width=720px}

<span id="page-192"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[51]</td><td>Contrôle par MCO</td><td></td></tr>
<tr><td>[86]</td><td>Capteur de pression 1</td><td></td></tr>
<tr><td>[88]</td><td>Capteur de pression 2</td><td></td></tr>
<tr><td>[93]</td><td>Capteur de pression 3</td><td></td></tr>
<tr><td>[100]</td><td>Fréqu. sortie 0-100</td><td></td></tr>
<tr><td>[101]</td><td>Référence min-max</td><td></td></tr>
<tr><td>[102]</td><td>Retour, +/-200%</td><td></td></tr>
<tr><td>[103]</td><td>Courant moteur 0-IMAX</td><td></td></tr>
<tr><td>[104]</td><td>Couple 0-Tlim</td><td></td></tr>
<tr><td>[105]</td><td>Couple 0-Tnom</td><td></td></tr>
<tr><td>[106]</td><td>Puissance (0–Pnom)</td><td></td></tr>
<tr><td>[107]</td><td>Vitesse</td><td></td></tr>
<tr><td>[113]</td><td>Boucle fermée ét. 1</td><td></td></tr>
<tr><td>[114]</td><td>Boucle fermée ét. 2</td><td></td></tr>
<tr><td>[115]</td><td>Boucle fermée ét. 3</td><td></td></tr>
<tr><td>[186]</td><td>Capteur de pression 4</td><td></td></tr>
</table>
</div>

### 5-68 Fréq. max. sortie impulsions X30/6

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>5000 Hz</td><td>Type de paramètre :</td><td>Plage, 0 à 32000 Hz</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Régler la fréquence maximale de la borne 27 correspondant à la variable de sortie sélectionnée au paramètre 5-60 Fréq.puls./S.born.27.
