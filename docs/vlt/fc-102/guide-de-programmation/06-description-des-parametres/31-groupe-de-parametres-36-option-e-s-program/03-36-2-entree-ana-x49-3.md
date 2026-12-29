# 6.31.3 36-2* Entrée ANA X49/3

36-20 Éch.min.U/born. X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,007 V</td><td>Type de paramètre :</td><td>Plage, 0 à 10 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

![](../../_img/p0620-16.png){width=701px}

<span id="page-621"></span>

Saisir la tension correspondant à la valeur de réf. basse définie au paramètre 36-24 Val. ret./Réf.bas.born. X49/3.

## 36-21 Ech.min.I/born.X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>4 mA</td><td>Type de paramètre :</td><td>Plage, 0 à 20 mA</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le courant (mA) correspondant à la valeur de réf. basse définie au paramètre 36-24 Val. ret./Réf.bas.born. X49/3.

## 36-22 Ech.max.U/born. X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>10 V</td><td>Type de paramètre :</td><td>Plage, 0 à 10 V</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la tension (V) correspondant à la valeur de réf. haute définie au paramètre 36-25 Val. ret./Réf.haut.born. X49/3.

## 36-23 Ech.max.I/born.X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>20 mA</td><td>Type de paramètre :</td><td>Plage, 0 à 20 mA</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-3</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir le courant (mA) correspondant à la valeur de réf. haute définie au paramètre 36-25 Val. ret./Réf.haut.born. X49/3.

## 36-24 Val.ret./Réf.bas.born. X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 ReferenceFeedbackUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999<br>à 999999,999 ReferenceFeedbackUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de référence ou de retour (en tr/min, Hz, bar, etc.) correspondant à la tension ou au courant défini au paramètre 36-20 Terminal X49/1 Low Voltage ou au paramètre 36-21 Terminal X49/1 Low Current.

36-25 Val. ret./Réf.haut.born. X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>100 ReferenceFeedbackUnit</td><td>Type de paramètre :</td><td>Plage, -999999,999<br>à 999999,999 ReferenceFeedbackUnit</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

<span id="page-622"></span>

Saisir la valeur de référence ou de signal de retour (en tr/min, Hz, bar, etc.) correspondant à la tension ou au courant défini au paramètre 36-22 Ech.max.U/born. X49/3 ou au paramètre 36-23 Ech.max.I/born.X49/3.

## 36-26 Const. tps filtre borne X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0,005 s</td><td>Type de paramètre :</td><td>Plage, 0,005 à 10 s</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Saisir la constante de temps de filtrage. Il s’agit de la constante de temps numérique du filtre passe-bas de 1<sup>er</sup> ordre pour la suppression du bruit électrique sur la borne X49/3. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

## 36-27 Zéro sign. born X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[1] Activé</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre pour désactiver ou activer la fonction de surveillance zéro signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Désactivé</td><td></td></tr>
<tr><td>[1]*</td><td>Activé</td><td></td></tr>
</table>
</div>
