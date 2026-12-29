# 4.17 Groupe de paramètres 23- Time-based Functions

## 4.17.1 23-0* Timed Interval Running Settings

Réglages permettant de faire fonctionner le moteur pendant une durée spécifique, à une vitesse spécifique et dans un sens spécifique pendant un intervalle spécifique.

#### 23-05 Interval Between Operation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 min</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535 min)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Intervalle entre les démarrages du moteur en minutes. Lorsque ce paramètre est réglé sur 0. la fonction de temporisation est désactivée.

#### 23-06 Running Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>60 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Durée de fonctionnement du moteur après le démarrage en secondes.

#### 23-07 Running Speed and Direction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (-400.0–400.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Vitesse de fonctionnement et sens en Hz. Une valeur positive signifie _Forward_ et une valeur négative signifie _Reverse_ .
