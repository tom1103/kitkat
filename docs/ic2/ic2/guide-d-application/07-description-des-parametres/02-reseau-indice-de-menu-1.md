# 7.2 Réseau (indice de menu 1)

## 7.2.1 Réglages du réseau (indice de menu 1.2)

#### P 1.2.1 Réglages régionaux

Utiliser le paramètre pour configurer les réglages régionaux. Sélectionner [0] International pour régler P 4.2.2.4 Fréquence nominale sur 50 Hz. Sélectionner [1] Amérique Nord pour régler P 4.2.2.4 Fréquence nominale sur 60 Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [International]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>3</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>International</td><td>La valeur par défaut de P 4.2.2.4 Fréquence nominale est réglée sur 50 Hz.</td></tr>
<tr><td>1</td><td>Amérique Nord</td><td>La valeur par défaut de P 4.2.2.4 Fréquence nominale est réglée sur 60 Hz.</td></tr>
</table>
</div>

#### P 1.2.2 Type de réseau

Sélectionner la tension, la fréquence et le type d’alimentation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>12 [380-440V/50Hz]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>6</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>0</td><td>200-240 V/50 Hz/réseau IT</td></tr>
<tr><td>1</td><td>200-240 V/50 Hz/triangle</td></tr>
<tr><td>2</td><td>200-240 V/50 Hz</td></tr>
<tr><td>5</td><td>100-110 V/50 Hz/réseau IT</td></tr>
<tr><td>6</td><td>100-110 V/50 Hz/triangle</td></tr>
</table>
</div>

<span id="page-105"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th></tr>
<tr><td>7</td><td>100-110 V/50 Hz</td></tr>
<tr><td>10</td><td>380-440 V/50 Hz/réseau IT</td></tr>
<tr><td>11</td><td>380-440 V/50 Hz/triangle</td></tr>
<tr><td>12</td><td>380-440V/50Hz</td></tr>
<tr><td>20</td><td>440-480 V/50 Hz/réseau IT</td></tr>
<tr><td>21</td><td>440-480 V/50 Hz/triangle</td></tr>
<tr><td>22</td><td>440-480 V/50 Hz</td></tr>
<tr><td>100</td><td>200-240 V/60 Hz/réseau IT</td></tr>
<tr><td>101</td><td>200-240 V/60 Hz/triangle</td></tr>
<tr><td>102</td><td>200-240 V/60 Hz</td></tr>
<tr><td>105</td><td>100-110 V/60 Hz/réseau IT</td></tr>
<tr><td>106</td><td>100-110 V/60 Hz/triangle</td></tr>
<tr><td>107</td><td>100-110 V/60 Hz</td></tr>
<tr><td>110</td><td>380-440 V/60 Hz/réseau IT</td></tr>
<tr><td>111</td><td>380-440 V/60 Hz/triangle</td></tr>
<tr><td>112</td><td>380-440 V/60 Hz</td></tr>
<tr><td>120</td><td>440-480 V/60 Hz/réseau IT</td></tr>
<tr><td>121</td><td>440-480 V/60 Hz/triangle</td></tr>
<tr><td>122</td><td>440-480 V/60 Hz</td></tr>
</table>
</div>

## 7.2.2 Protection du réseau (indice de menu 1.3)

#### P 1.3.1 Action déséq. réseau

Sélectionner une action à prendre par le variateur de fréquence lors de la détection d’un déséquilibre important du réseau. Le fonctionnement en cas de déséquilibre important du réseau réduit la durée de vie du variateur de fréquence. Lorsque [4] Arrêt rapide ou [5] Avertissement rapide est sélectionné, P 1.2.1 Réglages régionaux doit correspondre à la fréquence du réseau réel afin de prévenir les défauts intempestifs.

Les conditions sont considérées comme sévères si le moteur fonctionne continuellement à hauteur de la charge nominale (par exemple, une pompe ou un ventilateur fonctionnant quasiment à la vitesse maximum).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 [Arrêt]</td><td><strong>Type de paramètre :</strong></td><td>Sélection</td></tr>
<tr><td><strong>Numéro de paramètre :</strong></td><td>1412</td><td><strong>Unité :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>enum</td><td><strong>Type d’accès :</strong></td><td>Lecture/écriture</td></tr>
</table>
</div>

Voici les sélections pour le paramètre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>0</td><td>Alarme</td><td>Arrêt du variateur de fréquence.</td></tr>
<tr><td>1</td><td>Avertissement</td><td>Émet un avertissement.</td></tr>
</table>
</div>

![](../_img/p0105-09.png){width=720px}

<span id="page-106"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro de sélection</strong></th><th><strong>Nom de la sélection</strong></th><th><strong>Description de la sélection</strong></th></tr>
<tr><td>2</td><td>Désactivé</td><td>Aucune action n’est exécutée.</td></tr>
<tr><td>4</td><td>Arrêt rapide</td><td>Permet une détection rapide pour arrêter le variateur de fréquence. L’option est liée aux paramètres P 2.3.9 Niveau de perte de phase réseau rapide et P 2.3.10 Puissance min. de perte de phase réseau rapide.</td></tr>
<tr><td>5</td><td>Avertissement rapide</td><td>Permettre une détection rapide pour émettre un avertissement. L’option est liée aux paramètres P 2.3.9 Niveau de perte de phase réseau rapide et P 2.3.10 Puissance min. de perte de phase réseau rapide.</td></tr>
</table>
</div>
