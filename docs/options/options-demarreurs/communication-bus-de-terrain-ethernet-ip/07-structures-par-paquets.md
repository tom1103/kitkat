# 7 Structures par paquets

## 7.1 Garantir une commande sûre et réussie

Les données écrites vers le module Ethernet/IP reste dans son registre jusqu'à ce que les données soient écrasées ou que le module soit réinitialisé. Le module Ethernet/IP ne transfère pas d'ordres doubles consécutifs au démarreur progressif.

- Si le démarreur progressif est lancé par communication par bus de terrain mais arrêté par le LCP ou une entrée distante, un ordre de démarrage identique ne peut pas être utilisé pour redémarrer le démarreur progressif.

- Si le démarreur progressif est contrôlé par l'intermédiaire du LCP ou des entrées distantes (et par les communications de bus de terrain), un ordre de commande doit être immédiatement suivi d'une demande de statut pour confirmer que l'ordre a été traité.

**AVIS!**

**Fonctions disponibles uniquement dans le VLT**<sup>®</sup> **Soft Starter MCD 500 :**

- **Groupe des paramètres**

- **Commande de moteur double**

- **Entrées digitales**

- **Jogging**

- **Mesure du courant en ampères**

- **Informations sur la puissance**

### 7.2.1 Composants d'assemblage

Le module Ethernet/IP prend en charge les composants d'assemblage répertoriés dans le Tableau 7.1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Instances d'assemblage</strong></th><th><strong>Description</strong></th><th><strong>Taille maximale</strong></th><th><strong>Type</strong></th></tr>
<tr><td>104</td><td>Origine ⇒ cible</td><td>2 (4) octets</td><td>Entier</td></tr>
<tr><td>154</td><td>Cible ⇒ origine</td><td>6 (12) octets</td><td>Entier</td></tr>
</table>
</div>

**Tableau 7.1 Composants d'assemblage**

### 7.2.2 Ordres de commande

#### 7.2.2.1 Réception de données de commande du contrôleur

Le module Ethernet/IP utilise l'instance d'assemblage de sortie 104d dans la classe d'assemblage 0x04 pour recevoir des données de commande du contrôleur. Il s'agit de la seule instance d'assemblage valide.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Fonction<sup>1)</sup></strong></th><th><strong>Détails</strong></th></tr>
<tr><td>0</td><td rowspan="2">Mot de contrôle</td><td rowspan="2">Voir le chapitre 7.2.2.2 Mot de contrôle (écriture seule) pour des précisions.</td></tr>
<tr><td>1</td></tr>
<tr><td>2</td><td rowspan="2">Réservé</td><td rowspan="2">Doit être 0.</td></tr>
<tr><td>3</td></tr>
</table>
</div>

**Tableau 7.2 Instance d'assemblage valide**

1) Tous les champs sont au format little-endian.

#### 7.2.2.2 Mot de contrôle (écriture seule)

- **Avertissements**

**AVIS!**

**Les démarreurs progressifs à boucle ouverte VLT**<sup>®</sup> **Compact Starter MCD 201 ne prennent pas en charge les informations de courant et de température du moteur.**

## 7.2 Fonctionnement cyclique

Cette section répertorie les exigences liées aux services cycliques pour le module Ethernet/IP. Le module Ethernet/IP utilise des messages implicites (E/S) et explicites, avec un déclenchement cyclique (intervalle cyclique minimum = 1 ms).

Utiliser la structure dans le Tableau 7.3 pour envoyer un ordre de commande au démarreur progressif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Bit</strong></th><th><strong>Fonction</strong></th><th></th></tr>
<tr><td rowspan="3">0</td><td>0–5</td><td>Réservé</td><td>Doit être 0.</td></tr>
<tr><td>6</td><td>Fonctionne</td><td>0 = ordre d'arrêt<br>1 = ordre de démarrage</td></tr>
<tr><td>7</td><td>Reset</td><td>Passer ce bit de 0 à 1 pour réinitialiser une alarme.</td></tr>
<tr><td rowspan="3">1</td><td>0–4</td><td>Réservé</td><td>Doit être 0.</td></tr>
<tr><td>5</td><td>Sélection des réglages du moteur</td><td>0 = Utiliser un réglage de moteur primaire au démarrage<sup>1)</sup><br>1 = Utiliser un réglage de moteur secondaire au démarrage<sup>1)</sup></td></tr>
<tr><td>6–7</td><td>Réservé</td><td>Doit être 0.</td></tr>
</table>
</div>

**Tableau 7.3 Structure du mot de contrôle**

1) S'assurer que l'entrée programmable n'est pas réglée sur Sélection des réglages du moteur avant d'utiliser cette fonction.

<span id="page-16"></span>

#### 7.2.2.3 Exemples d'ordre

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Valeur</strong></th><th><strong>Description</strong></th></tr>
<tr><td colspan="3"><strong>Ordre : démarrer un démarreur progressif</strong></td></tr>
<tr><td>0</td><td><strong>•</strong> <sup>0b11000000 (0XC0)</sup> ou<br><strong>•</strong> <sup>0b01000000 (0X40)</sup></td><td>0bX1000000, où X représente 0 ou 1 dans le champ Reset</td></tr>
<tr><td colspan="3"><strong>Ordre : sélectionner les réglages primaires ou secondaires du moteur</strong></td></tr>
<tr><td>1</td><td><strong>•</strong> <sup>0b00000000 (0X0)</sup> ou<br><strong>•</strong> <sup>0b00100000 (0X20)</sup></td><td>Sélectionner les réglages primaires du moteur.<br>Sélectionner les réglages secondaires du moteur.</td></tr>
<tr><td colspan="3"><strong>Ordre : réinitialiser un démarreur progressif</strong></td></tr>
<tr><td>0</td><td><strong>•</strong> <sup>0b11000000 (0XC0)</sup> ou<br><strong>•</strong> <sup>0b10000000 (0X80)</sup></td><td>La réinitialisation n'a lieu que lorsque le bit de reset précédent est 0, sinon la valeur 1 est ignorée.</td></tr>
<tr><td colspan="3"><strong>Ordre : arrêter un démarreur progressif</strong></td></tr>
<tr><td>0</td><td>0bX0000000</td><td></td></tr>
</table>
</div>

**Tableau 7.4 Ordres de commande**

### 7.2.3 Informations d'état

#### 7.2.3.1 Lecture des informations d'état du démarreur progressif

Le module Ethernet/IP utilise l'instance d'assemblage d'entrée 154d dans la classe d'assemblage 0x04 pour envoyer des informations d'état au contrôleur. Il s'agit de la seule instance d'assemblage valide.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Octet</strong></th><th><strong>Fonction</strong></th><th><strong>Détails</strong></th></tr>
<tr><td>0</td><td rowspan="2">Mot d'état</td><td rowspan="2">Voir le chapitre 7.2.3.2 Mot d'état (lecture seule) pour des précisions.</td></tr>
<tr><td>1</td></tr>
<tr><td>2</td><td rowspan="2">Réservé</td><td rowspan="2">Doit être 0.</td></tr>
<tr><td>3</td></tr>
<tr><td>4</td><td rowspan="4">Courant moteur</td><td rowspan="4">Le courant mesuré est représenté sous forme d'une valeur de 32 bits à 2 décimales :<br>0000001 hex = 0,01 A<br>0000064 hex = 1,00 A<br>0010D47 hex = 689,35 A</td></tr>
<tr><td>5</td></tr>
<tr><td>6</td></tr>
<tr><td>7</td></tr>
<tr><td>8</td><td rowspan="2">Code d'arrêt</td><td rowspan="2">Voir le chapitre 7.2.3.3 Code d'arrêt.</td></tr>
<tr><td>9</td></tr>
<tr><td>10</td><td rowspan="2">Réservé</td><td rowspan="2">Doit être 0.</td></tr>
<tr><td>11</td></tr>
</table>
</div>

**Tableau 7.5 Informations d'état**

<span id="page-17"></span>

#### 7.2.3.2 Mot d'état (lecture seule)

Utiliser la structure du Tableau 7.6 pour demander l'état du démarreur progressif.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Fonction</strong></th><th><strong>Détails</strong></th><th><strong>MCD 201</strong></th><th><strong>MCD 202</strong></th><th><strong>MCD 500</strong></th></tr>
<tr><td>0</td><td>Prêt</td><td>0= ordre de démarrage ou d'arrêt non acceptable<br>1= ordre de démarrage ou d'arrêt acceptable</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>1</td><td>Contrôle par réseau</td><td>0 = mode programme<br>1 = contrôle par réseau</td><td></td><td></td><td>✓</td></tr>
<tr><td>2</td><td>Roue libre</td><td>0 = roue libre<br>1 = activé</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>3</td><td>Arrêt</td><td>0 = non arrêté<br>1 = arrêté</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>4</td><td>Réservé</td><td>Doit être 0</td><td></td><td></td><td></td></tr>
<tr><td>5</td><td>Réservé</td><td>Doit être 0</td><td></td><td></td><td></td></tr>
<tr><td>6</td><td>Réservé</td><td>Doit être 0</td><td></td><td></td><td></td></tr>
<tr><td>7</td><td>Avertissement</td><td>0 = pas d'avertissement<br>1 = avertissement</td><td></td><td></td><td>✓</td></tr>
<tr><td>8</td><td>Rampe</td><td>0 = pas à pleine tension (sans bipasse)<br>1 = en marche (pleine tension au moteur)</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>9</td><td>Local/à distance</td><td>0 = commande locale<br>1 = commande à distance</td><td></td><td></td><td>✓</td></tr>
<tr><td>10</td><td>Réservé</td><td>Doit être 0</td><td></td><td></td><td></td></tr>
<tr><td>11</td><td>Allumé</td><td>0 = inconnu, pas prêt, prêt à démarrer ou arrêté<br>1 = démarrage, fonctionnement, arrêt ou jogging</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>12</td><td>Réservé</td><td>Doit être 0</td><td></td><td></td><td></td></tr>
<tr><td>13</td><td>Réservé</td><td>Doit être 0</td><td></td><td></td><td></td></tr>
<tr><td>14</td><td>Réservé</td><td>Doit être 0</td><td></td><td></td><td></td></tr>
<tr><td>15</td><td>Limite de température</td><td>0 = fonctionnement du moteur en dessous de la température de fonction-nement normale<br>1 = fonctionnement du moteur au-dessus de la température de fonction-nement normale</td><td>✓</td><td>✓</td><td>✓</td></tr>
</table>
</div>

**Tableau 7.6 Ordres d'état**

#### 7.2.3.3 Code d'arrêt

Le code d'arrêt est indiqué dans les octets 2-3 et 17 du mot d'état.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code d'arrêt</strong></th><th><strong>Description</strong></th><th><strong>MCD 201</strong></th><th><strong>MCD 202</strong></th><th><strong>MCD 500</strong></th></tr>
<tr><td>0</td><td>Pas d'arrêt</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>11</td><td>Déclenchement de l'entrée A</td><td></td><td></td><td>✓</td></tr>
<tr><td>20</td><td>Surcharge moteur</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>21</td><td>Surtempérature du radiateur</td><td></td><td></td><td>✓</td></tr>
<tr><td>23</td><td>Perte de phase L1</td><td></td><td></td><td>✓</td></tr>
<tr><td>24</td><td>Perte de phase L2</td><td></td><td></td><td>✓</td></tr>
<tr><td>25</td><td>Perte de phase L3</td><td></td><td></td><td>✓</td></tr>
<tr><td>26</td><td>Déséquilibre du courant</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>28</td><td>Surcourant instantané</td><td></td><td></td><td>✓</td></tr>
<tr><td>29</td><td>Sous-courant</td><td></td><td></td><td>✓</td></tr>
<tr><td>50</td><td>Perte de puissance</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>54</td><td>Séquence de phase</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>55</td><td>Fréquence</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>60</td><td>Option non acceptée (fonction non disponible en triangle intérieur)</td><td></td><td></td><td>✓</td></tr>
<tr><td>61</td><td>FLC trop élevé</td><td></td><td></td><td>✓</td></tr>
</table>
</div>

<span id="page-18"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code d'arrêt</strong></th><th><strong>Description</strong></th><th><strong>MCD 201</strong></th><th><strong>MCD 202</strong></th><th><strong>MCD 500</strong></th></tr>
<tr><td>62</td><td>Paramètre hors gamme</td><td></td><td></td><td>✓</td></tr>
<tr><td>70</td><td>Divers, y compris :<br>Erreur lecture courant Lx<br>ATTENTION ! Couper l'alimentation secteur<br>Raccordement du moteur Tx<br>Échec d'allumage Px<br>Échec VZC Px<br>Tension de commande faible</td><td></td><td></td><td>✓</td></tr>
<tr><td>75</td><td>Thermistance moteur</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>101</td><td>Temps de démarrage excessif</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>102</td><td>Raccordement du moteur</td><td></td><td></td><td>✓</td></tr>
<tr><td>103</td><td>Thyristor en court-circuit</td><td></td><td></td><td>✓</td></tr>
<tr><td>113</td><td>Communication démarreur (entre le module et le démarreur progressif)</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>114</td><td>Communication réseau (entre le module et le réseau)</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>115</td><td>L1-T1 en court-circuit</td><td></td><td></td><td>✓</td></tr>
<tr><td>116</td><td>L2-T2 en court-circuit</td><td></td><td></td><td>✓</td></tr>
<tr><td>117</td><td>L3-T3 en court-circuit</td><td></td><td></td><td>✓</td></tr>
<tr><td>118</td><td>Surcharge moteur</td><td></td><td></td><td>✓</td></tr>
<tr><td>119<sup>1)</sup></td><td>Temps - surcourant (surcharge bipasse)</td><td></td><td>✓</td><td>✓</td></tr>
<tr><td>121</td><td>Batterie/horloge</td><td></td><td></td><td>✓</td></tr>
<tr><td>122</td><td>Circuit de thermistance</td><td></td><td></td><td>✓</td></tr>
</table>
</div>

**Tableau 7.7 Code d'arrêt**

1) Pour le VLT<sup>®</sup> Soft Starter MCD 500, la protection temps - surcourant n'est disponible que sur les modèles à bipasse interne.

### 7.3.2 Objets spécifiques au fournisseur

## 7.3 Fonctionnement acyclique

Ce chapitre fournit des informations sur les composants, les instances et les attributs pour un fonctionnement acyclique. Il répertorie aussi les exigences liées aux services acycliques pour le module Ethernet/IP.

Le module Ethernet/IP prend en charge les objets de classe spécifiques au fournisseur 100, 101, 103 et 104.

#### 7.3.2.1 Objets de classe 100 (lecture/ écriture)

### 7.3.1 Classe 0x01 Objet Identité

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de l'objet</strong></th><th><strong>Classe Instance Attribut</strong></th></tr>
</table>
</div>

Le module Ethernet/IP prend en charge les attributs des composants d'assemblage répertoriés dans le Tableau 7.8.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de l'objet</strong></th><th><strong>Classe</strong></th><th><strong>Instance</strong></th><th><strong>Attribut</strong></th></tr>
<tr><td>Courant de pleine charge du moteur</td><td>100</td><td>101</td><td>100</td></tr>
<tr><td>Temps de rotor bloqué</td><td>100</td><td>102</td><td>100</td></tr>
<tr><td>Mode de démarrage</td><td>100</td><td>103</td><td>100</td></tr>
<tr><td>Limite de courant</td><td>100</td><td>104</td><td>100</td></tr>
<tr><td>Courant initial</td><td>100</td><td>105</td><td>100</td></tr>
<tr><td>Temps de rampe de démarrage</td><td>100</td><td>106</td><td>100</td></tr>
<tr><td>Niveau de démarrage</td><td>100</td><td>107</td><td>100</td></tr>
<tr><td>Temps de démarrage</td><td>100</td><td>108</td><td>100</td></tr>
<tr><td>Temps de démarrage excessif</td><td>100</td><td>109</td><td>100</td></tr>
<tr><td>Mode d'arrêt</td><td>100</td><td>110</td><td>100</td></tr>
<tr><td>Temps d'arrêt</td><td>100</td><td>111</td><td>100</td></tr>
<tr><td>Gain de régulation adaptative</td><td>100</td><td>112</td><td>100</td></tr>
<tr><td>Proﬁl de démarrage adaptatif</td><td>100</td><td>113</td><td>100</td></tr>
<tr><td>Proﬁl d'arrêt adaptatif</td><td>100</td><td>114</td><td>100</td></tr>
<tr><td>Couple de freinage</td><td>100</td><td>115</td><td>100</td></tr>
<tr><td>Temps de freinage</td><td>100</td><td>116</td><td>100</td></tr>
<tr><td>Séquence de phase</td><td>100</td><td>117</td><td>100</td></tr>
<tr><td>Déséquilibre du courant</td><td>100</td><td>118</td><td>100</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribut</strong></th><th><strong>Fonction</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Fournisseur</td><td>Pris en charge</td></tr>
<tr><td>2</td><td>Type de dispositif</td><td>La valeur de l'attribut est 12d</td></tr>
<tr><td>3</td><td>Code produit</td><td>Pris en charge</td></tr>
<tr><td>4</td><td>Révision : majeure, mineure</td><td>Valeur de révision déﬁnie dans le ﬁchier EDS</td></tr>
<tr><td>5</td><td>État</td><td>État du module netIC</td></tr>
<tr><td>6</td><td>Numéro de série</td><td>Numéro de série du module netIC</td></tr>
<tr><td>7</td><td>Nom du produit</td><td>Pris en charge</td></tr>
</table>
</div>

<span id="page-19"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de l'objet</strong></th><th><strong>Classe</strong></th><th><strong>Instance</strong></th><th><strong>Attribut</strong></th></tr>
<tr><td>Temporisation de déséquilibre du courant</td><td>100</td><td>119</td><td>100</td></tr>
<tr><td>Sous-courant</td><td>100</td><td>120</td><td>100</td></tr>
<tr><td>Temporisation de sous-courant</td><td>100</td><td>121</td><td>100</td></tr>
<tr><td>Surcourant instantané</td><td>100</td><td>122</td><td>100</td></tr>
<tr><td>Temporisation de surcourant instantané</td><td>100</td><td>123</td><td>100</td></tr>
<tr><td>Contrôle de fréquence</td><td>100</td><td>124</td><td>100</td></tr>
<tr><td>Variation de fréquence</td><td>100</td><td>125</td><td>100</td></tr>
<tr><td>Temporisation de fréquence</td><td>100</td><td>126</td><td>100</td></tr>
<tr><td>Temporisation de redémarrage</td><td>100</td><td>127</td><td>100</td></tr>
<tr><td>Contrôle de la température du moteur</td><td>100</td><td>128</td><td>100</td></tr>
<tr><td>Local/à distance</td><td>100</td><td>129</td><td>100</td></tr>
<tr><td>Comm. à distance</td><td>100</td><td>130</td><td>100</td></tr>
<tr><td>Fonction de l'entrée A</td><td>100</td><td>131</td><td>100</td></tr>
<tr><td>Nom de l'entrée A</td><td>100</td><td>132</td><td>100</td></tr>
<tr><td>Déclenchement de l'entrée A</td><td>100</td><td>133</td><td>100</td></tr>
<tr><td>Temporisation de déclenchement de l'entrée A</td><td>100</td><td>134</td><td>100</td></tr>
<tr><td>Temporisation initiale de l'entrée A</td><td>100</td><td>135</td><td>100</td></tr>
<tr><td>Logique de reset à distance</td><td>100</td><td>136</td><td>100</td></tr>
<tr><td>Fonction du relais A</td><td>100</td><td>137</td><td>100</td></tr>
<tr><td>Temporisation du relais A activé</td><td>100</td><td>138</td><td>100</td></tr>
<tr><td>Temporisation du relais A désactivé</td><td>100</td><td>139</td><td>100</td></tr>
<tr><td>Fonction du relais B</td><td>100</td><td>140</td><td>100</td></tr>
<tr><td>Temporisation du relais B activé</td><td>100</td><td>141</td><td>100</td></tr>
<tr><td>Temporisation du relais B désactivé</td><td>100</td><td>142</td><td>100</td></tr>
<tr><td>Fonction du relais C</td><td>100</td><td>143</td><td>100</td></tr>
<tr><td>Temporisation du relais C activé</td><td>100</td><td>144</td><td>100</td></tr>
<tr><td>Temporisation du relais C désactivé</td><td>100</td><td>145</td><td>100</td></tr>
<tr><td>Détection de courant faible</td><td>100</td><td>146</td><td>100</td></tr>
<tr><td>Détection de courant fort</td><td>100</td><td>147</td><td>100</td></tr>
<tr><td>Détection de température du moteur</td><td>100</td><td>148</td><td>100</td></tr>
<tr><td>Sortie analogique A</td><td>100</td><td>149</td><td>100</td></tr>
<tr><td>Échelle de la sortie analogique A</td><td>100</td><td>150</td><td>100</td></tr>
<tr><td>Réglage maximal de la sortie analogique A</td><td>100</td><td>151</td><td>100</td></tr>
<tr><td>Réglage minimal de la sortie analogique A</td><td>100</td><td>152</td><td>100</td></tr>
<tr><td>Type de démarrage automatique</td><td>100</td><td>153</td><td>100</td></tr>
<tr><td>Temps de démarrage automatique</td><td>100</td><td>154</td><td>100</td></tr>
<tr><td>Type d'arrêt automatique</td><td>100</td><td>155</td><td>100</td></tr>
<tr><td>Temps d'arrêt automatique</td><td>100</td><td>156</td><td>100</td></tr>
<tr><td>Action de reset automatique</td><td>100</td><td>157</td><td>100</td></tr>
<tr><td>Resets maximum</td><td>100</td><td>158</td><td>100</td></tr>
<tr><td>Temporisation reset groupes A et B</td><td>100</td><td>159</td><td>100</td></tr>
<tr><td>Temporisation reset groupe C</td><td>100</td><td>160</td><td>100</td></tr>
<tr><td>FLC moteur 2</td><td>100</td><td>161</td><td>100</td></tr>
<tr><td>Temps de rotor bloqué 2</td><td>100</td><td>162</td><td>100</td></tr>
<tr><td>Mode de démarrage 2</td><td>100</td><td>163</td><td>100</td></tr>
<tr><td>Limite de courant 2</td><td>100</td><td>164</td><td>100</td></tr>
<tr><td>Courant initial 2</td><td>100</td><td>165</td><td>100</td></tr>
<tr><td>Rampe de démarrage 2</td><td>100</td><td>166</td><td>100</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de l'objet</strong></th><th><strong>Classe</strong></th><th><strong>Instance</strong></th><th><strong>Attribut</strong></th></tr>
<tr><td>Niveau de démarrage 2</td><td>100</td><td>167</td><td>100</td></tr>
<tr><td>Temps de démarrage 2</td><td>100</td><td>168</td><td>100</td></tr>
<tr><td>Temps de démarrage excessif 2</td><td>100</td><td>169</td><td>100</td></tr>
<tr><td>Mode d'arrêt 2</td><td>100</td><td>170</td><td>100</td></tr>
<tr><td>Temps d'arrêt 2</td><td>100</td><td>171</td><td>100</td></tr>
<tr><td>Gain de régulation adaptative 2</td><td>100</td><td>172</td><td>100</td></tr>
<tr><td>Proﬁl de démarrage adaptatif 2</td><td>100</td><td>173</td><td>100</td></tr>
<tr><td>Proﬁl d'arrêt adaptatif 2</td><td>100</td><td>174</td><td>100</td></tr>
<tr><td>Couple de freinage 2</td><td>100</td><td>175</td><td>100</td></tr>
<tr><td>Temps de freinage 2</td><td>100</td><td>176</td><td>100</td></tr>
<tr><td>Langue</td><td>100</td><td>177</td><td>100</td></tr>
<tr><td>Écran utilisateur - supérieur gauche</td><td>100</td><td>178</td><td>100</td></tr>
<tr><td>Écran utilisateur - supérieur droit</td><td>100</td><td>179</td><td>100</td></tr>
<tr><td>Écran utilisateur - inférieur gauche</td><td>100</td><td>180</td><td>100</td></tr>
<tr><td>Écran utilisateur - inférieur droit</td><td>100</td><td>181</td><td>100</td></tr>
<tr><td>Base de temps graphique</td><td>100</td><td>182</td><td>100</td></tr>
<tr><td>Réglage maximum du graphique</td><td>100</td><td>183</td><td>100</td></tr>
<tr><td>Réglage minimum du graphique</td><td>100</td><td>184</td><td>100</td></tr>
<tr><td>Tension de référence secteur</td><td>100</td><td>185</td><td>100</td></tr>
<tr><td>Code d'accès</td><td>100</td><td>186</td><td>100</td></tr>
<tr><td>Verrouillage des réglages</td><td>100</td><td>187</td><td>100</td></tr>
<tr><td>Fonctionnement d'urgence</td><td>100</td><td>188</td><td>100</td></tr>
<tr><td>Étalonnage du courant</td><td>100</td><td>189</td><td>100</td></tr>
<tr><td>Temps de contacteur principal</td><td>100</td><td>190</td><td>100</td></tr>
<tr><td>Temps de contacteur de bipasse</td><td>100</td><td>191</td><td>100</td></tr>
<tr><td>Raccordement du moteur</td><td>100</td><td>192</td><td>100</td></tr>
<tr><td>Couple de jogging</td><td>100</td><td>193</td><td>100</td></tr>
<tr><td>Surcharge moteur</td><td>100</td><td>194</td><td>100</td></tr>
<tr><td>Déséquilibre du courant</td><td>100</td><td>195</td><td>100</td></tr>
<tr><td>Sous-courant</td><td>100</td><td>196</td><td>100</td></tr>
<tr><td>Surcourant instantané</td><td>100</td><td>197</td><td>100</td></tr>
<tr><td>Fréquence</td><td>100</td><td>198</td><td>100</td></tr>
<tr><td>Surtempérature du radiateur</td><td>100</td><td>199</td><td>100</td></tr>
</table>
</div>

**Tableau 7.9 Objets de classe 100**

#### 7.3.2.2 Objets de classe 101 (lecture/ écriture)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de l'objet</strong></th><th><strong>Classe</strong></th><th><strong>Instance</strong></th><th><strong>Attribut</strong></th></tr>
<tr><td>Temps de démarrage excessif</td><td>101</td><td>100</td><td>100</td></tr>
<tr><td>Déclenchement de l'entrée A</td><td>101</td><td>101</td><td>100</td></tr>
<tr><td>Thermistance moteur</td><td>101</td><td>102</td><td>100</td></tr>
<tr><td>Communication démarreur</td><td>101</td><td>103</td><td>100</td></tr>
<tr><td>Communication en réseau</td><td>101</td><td>104</td><td>100</td></tr>
<tr><td>Batterie/horloge</td><td>101</td><td>105</td><td>100</td></tr>
<tr><td>Tension de commande faible</td><td>101</td><td>106</td><td>100</td></tr>
<tr><td>Temporisation comm.</td><td>101</td><td>107</td><td>100</td></tr>
<tr><td>Gain de traînée</td><td>101</td><td>108</td><td>100</td></tr>
<tr><td>Gain de traînée 2</td><td>101</td><td>109</td><td>100</td></tr>
<tr><td>Détection de fréquence</td><td>101</td><td>110</td><td>100</td></tr>
<tr><td>Protection bipasse</td><td>101</td><td>111</td><td>100</td></tr>
</table>
</div>

<span id="page-20"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de l'objet</strong></th><th><strong>Classe</strong></th><th><strong>Instance</strong></th><th><strong>Attribut</strong></th></tr>
<tr><td>Détection de socle</td><td>101</td><td>112</td><td>100</td></tr>
</table>
</div>

**Tableau 7.10 Objets de classe 101**

#### 7.3.2.3 Objets de classe 103 (lecture seule)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de l'objet</strong></th><th><strong>Classe</strong></th><th><strong>Instance</strong></th><th><strong>Attribut</strong></th></tr>
<tr><td>Version du protocole binaire</td><td>103</td><td>100</td><td>100</td></tr>
<tr><td>Code type de produit</td><td>103</td><td>101</td><td>100</td></tr>
<tr><td>Version logicielle mineure</td><td>103</td><td>102</td><td>100</td></tr>
<tr><td>Version logicielle majeure</td><td>103</td><td>103</td><td>100</td></tr>
<tr><td>Modèle de démarreur progressif</td><td>103</td><td>104</td><td>100</td></tr>
<tr><td>Paramètre modiﬁé</td><td>103</td><td>105</td><td>100</td></tr>
<tr><td>Paramètre num.</td><td>103</td><td>106</td><td>100</td></tr>
<tr><td>Valeur du paramètre</td><td>103</td><td>107</td><td>100</td></tr>
<tr><td>Type d'accès</td><td>103</td><td>108</td><td>100</td></tr>
<tr><td>État du démarreur</td><td>103</td><td>109</td><td>100</td></tr>
<tr><td>Avertissement</td><td>103</td><td>110</td><td>100</td></tr>
<tr><td>Initialisé</td><td>103</td><td>111</td><td>100</td></tr>
<tr><td>Réservé</td><td>103</td><td>112</td><td>100</td></tr>
<tr><td>Les paramètres ont changé</td><td>103</td><td>113</td><td>100</td></tr>
<tr><td>Séquence de phase</td><td>103</td><td>114</td><td>100</td></tr>
<tr><td>Code d'arrêt/avertissement</td><td>103</td><td>115</td><td>100</td></tr>
<tr><td>Courant</td><td>103</td><td>116</td><td>100</td></tr>
<tr><td>Courant % de FLC</td><td>103</td><td>117</td><td>100</td></tr>
<tr><td>Température du moteur 1</td><td>103</td><td>118</td><td>100</td></tr>
<tr><td>Température du moteur 2</td><td>103</td><td>119</td><td>100</td></tr>
<tr><td>Puissance (W)</td><td>103</td><td>120</td><td>100</td></tr>
<tr><td>Échelle de puissance</td><td>103</td><td>121</td><td>100</td></tr>
<tr><td>Facteur de puissance %</td><td>103</td><td>122</td><td>100</td></tr>
<tr><td>Tension (fait référence à la tension secteur de référence)</td><td>103</td><td>123</td><td>100</td></tr>
<tr><td>Courant de phase 1</td><td>103</td><td>124</td><td>100</td></tr>
<tr><td>Courant de phase 2</td><td>103</td><td>125</td><td>100</td></tr>
<tr><td>Courant de phase 3</td><td>103</td><td>126</td><td>100</td></tr>
<tr><td>Tension de phase 1 (fait référence à la tension secteur de référence)</td><td>103</td><td>127</td><td>100</td></tr>
<tr><td>Tension de phase 2 (fait référence à la tension secteur de référence)</td><td>103</td><td>128</td><td>100</td></tr>
<tr><td>Tension de phase 3 (fait référence à la tension secteur de référence)</td><td>103</td><td>129</td><td>100</td></tr>
<tr><td>Révision mineure</td><td>103</td><td>130</td><td>100</td></tr>
<tr><td>Révision majeure</td><td>103</td><td>131</td><td>100</td></tr>
</table>
</div>

**Tableau 7.11 Objets de classe 103**

#### 7.3.2.4 Objets de classe 104 (lecture seule)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom de l'objet</strong></th><th><strong>Classe</strong></th><th><strong>Instance</strong></th><th><strong>Attribut</strong></th></tr>
<tr><td>Version logicielle majeure</td><td>104</td><td>101</td><td>100</td></tr>
<tr><td>Version logicielle mineure</td><td>104</td><td>102</td><td>100</td></tr>
<tr><td>Version logicielle majeure</td><td>104</td><td>103</td><td>100</td></tr>
<tr><td>Version logicielle mineure</td><td>104</td><td>104</td><td>100</td></tr>
<tr><td>Version logicielle majeure</td><td>104</td><td>105</td><td>100</td></tr>
<tr><td>Version logicielle mineure</td><td>104</td><td>106</td><td>100</td></tr>
<tr><td>Version logicielle majeure</td><td>104</td><td>107</td><td>100</td></tr>
<tr><td>Version logicielle mineure</td><td>104</td><td>108</td><td>100</td></tr>
<tr><td>Modèle</td><td>104</td><td>109</td><td>100</td></tr>
<tr><td>Variante de commande</td><td>104</td><td>110</td><td>100</td></tr>
<tr><td>Variante de fond de panier</td><td>104</td><td>111</td><td>100</td></tr>
<tr><td>Courant moteur eﬀectif</td><td>104</td><td>112</td><td>100</td></tr>
<tr><td>Variante d'octet de poids fort</td><td>104</td><td>113</td><td>100</td></tr>
<tr><td>Client</td><td>104</td><td>114</td><td>100</td></tr>
</table>
</div>

**Tableau 7.12 Objets de classe 104**

### 7.3.3 Services pris en charge pour les objets spécifiques au fournisseur

Ce chapitre décrit les instructions d'utilisation pour réaliser des services acycliques sur les objets de classe 100, 101, 103 et 104.

Le module Ethernet/IP prend en charge les services pour les objets spécifiques au fournisseur dans le Tableau 7.13.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code de service</strong></th><th><strong>Fonction</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0x01</td><td>Obtenir tous les attributs</td><td>Uniquement pris en charge pour l'objet Identité de classe 0x01</td></tr>
<tr><td>0x10</td><td>Déﬁnir un seul attribut</td><td>Pris en charge</td></tr>
<tr><td>0x0E</td><td>Obtenir un seul attribut</td><td>Pris en charge</td></tr>
</table>
</div>

**Tableau 7.13 Services pris en charge**

#### 7.3.3.1 Définir un seul attribut

Pour définir un attribut, utiliser le code de service 0x10 (définir un seul attribut). Pour obtenir des détails sur les codes d'état renvoyés, voir le chapitre 7.3.3.3 Codes d'état pour les services acycliques. L'Illustration 7.1 indique l'écriture réussie du paramètre 1-01 Motor Full Load Current (courant de pleine charge du moteur) (classe 100, instance 101).

<span id="page-21"></span>

**AVIS!**

**La classe et le code de service sont écrits en valeurs hexadécimales, alors que l'instance est en valeurs décimales.**

![](_img/p0021-05.png){width=286px}

![](_img/p0021-06.png){width=7px}

![](_img/p0021-07.png){width=287px}

**Illustration 7.1 Exemple : définition de la valeur de la classe 0x64 instance 101 - réussie**

L'écriture dans un paramètre qui n'existe pas (ou en lecture seule) entraîne un erreur.

L'Illustration 7.2 représente l'exemple d'une tentative d'écriture dans un paramètre non existant (classe 101, instance 113).

![](_img/p0021-11.png){width=286px}

![](_img/p0021-12.png){width=9px}

#### 7.3.3.2 Obtenir un seul attribut

Pour obtenir un attribut, utiliser le code de service 0x0E (obtenir un seul attribut). Pour obtenir des détails sur les codes d'état renvoyés, voir le chapitre 7.3.3.3 Codes d'état pour les services acycliques. L'Illustration 7.3 représente la lecture réussie du paramètre 1-09 Excess Start Time (temps de démarrage excessif) (classe 100, instance 109).

**AVIS!**

**La classe et le code de service sont écrits en valeurs hexadécimales, alors que l'instance est en valeurs décimales.**

![](_img/p0021-17.png){width=286px}

![](_img/p0021-18.png){width=9px}

![](_img/p0021-19.png){width=287px}

**Illustration 7.3 Exemple : récupération de la valeur de la classe 0x64 instance 109 - réussie**

La lecture d'un paramètre qui n'existe pas entraîne une erreur. L'Illustration 7.4 représente l'exemple d'une tentative de lecture d'un paramètre non existant (classe 101, instance 113).

**Illustration 7.2 Exemple : définition de la valeur de la classe 0x65 instance 113 - erreur**

<span id="page-22"></span>

![](_img/p0022-02.png){width=286px}

![](_img/p0022-03.png){width=8px}

![](_img/p0022-04.png){width=299px}

*Illustration 7.4 Exemple : récupération de la valeur de la classe*

#### 7.3.3.3 Codes d'état pour les services acycliques

|**Code**|**Nom d'état**|**Commentaires**|
|---|---|---|
|**d'état**|||
|0x00|Réussite|Ce code est renvoyé une fois le service exécuté avec succès, c'est-à-dire :<br>**•** <sup>lorsque le registre appliqué pour le service Obtenir un seul attribut est lu avec succès ;</sup><br>**•** <sup>lorsque le registre appliqué pour le service Définir un seul attribut est défini avec succès.</sup>|
|0x03|Valeur de paramètre non<br>valide|–|
|0x05|Chemin de destination<br>inconnu|Le registre appliqué n'existe pas.|
|0x08|Service non pris en charge|Le service demandé n'est pas disponible pour cette classe/instance d'objet.|
|0x09|Valeur d'attribut invalide|Ce code ne s'applique qu'au service Définir un seul attribut. Il est renvoyé si la valeur est hors<br>gamme pour le registre appliqué.|
|0x0E|Attribut non définissable|Ce code ne s'applique qu'au service Définir un seul attribut. Il est renvoyé si le registre<br>appliqué est en lecture seule.|
|0x14|Attribut non pris en charge|L'attribut spécifié dans la requête n'est pas pris en charge.|
|0x16|L'objet n'existe pas|L'objet spécifié n'existe pas dans le dispositif.|

**Tableau 7.14 Codes d'état, obtenir/définir un seul attribut**

<span id="page-23"></span>
