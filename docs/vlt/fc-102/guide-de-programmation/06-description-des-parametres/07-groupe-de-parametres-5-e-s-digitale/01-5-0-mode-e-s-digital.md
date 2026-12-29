# 6.7.1 5-0* Mode E/S digital

Ce groupe de paramètres contient des paramètres de configuration de l’entrée et de la sortie à l’aide de NPN et PNP.

### 5-00 Mode E/S digital

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] PNP</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

**REMARQUE**

Lancer un cycle de puissance pour activer le paramètre une fois qu’il a été modifié.

Les entrées digitales et les sorties digitales programmées sont pré-programmables pour fonctionner sur des systèmes PNP ou NPN.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>PNP</td><td>Action sur les impulsions directionnelles positives (↕). Les systèmes PNP sont ramenés à GND.</td></tr>
<tr><td>[1]</td><td>NPN</td><td>Action sur les impulsions directionnelles négatives (↕). Les systèmes NPN sont réglés sur +24 V (en interne dans le variateur).</td></tr>
</table>
</div>

### 5-01 Mode born.27

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Entrée</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-149"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Entrée</td><td>Définit la borne 27 comme une entrée digitale.</td></tr>
<tr><td>[1]</td><td>Sortie</td><td>Définit la borne 27 comme une sortie digitale.</td></tr>
<tr><td>5-02 Mode born.29</td><td></td><td></td></tr>
<tr><td>Valeur par défaut :</td><td>[0] Entrée</td><td>Type de paramètre : Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion : –</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant Vrai<br>l’exploitation :</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Entrée</td><td>Définit la borne 29 comme une entrée digitale.</td></tr>
<tr><td>[1]</td><td>Sortie</td><td>Définit la borne 29 comme une sortie digitale.</td></tr>
</table>
</div>
