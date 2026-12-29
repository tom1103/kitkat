# 9 Annexe

## 9.1 Listes des paramètres

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td>1</td><td>Réseau</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.2</td><td>Réglages réseau</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>1.2.1</td><td>Réglages régionaux</td><td>3</td><td>enum</td></tr>
<tr><td></td><td></td><td>1.2.2</td><td>Type de réseau</td><td>6</td><td>enum</td></tr>
<tr><td>1.3</td><td>Protection du réseau</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>1.3.1</td><td>Action déséq. réseau</td><td>1412</td><td>enum</td></tr>
<tr><td>2</td><td>Conversion de puissance et bus CC</td><td></td><td></td><td></td><td></td></tr>
<tr><td>2.1</td><td>État</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>2.1.1</td><td>Tension bus CC</td><td>1630</td><td>uint32</td></tr>
<tr><td></td><td></td><td>2.1.2</td><td>Thermique onduleur</td><td>1635</td><td>uint8</td></tr>
<tr><td></td><td></td><td>2.1.3</td><td>Courant nominal unité</td><td>1636</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.1.5</td><td>Limite de courant de sortie</td><td>1637</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.1.9</td><td>Température du radiateur</td><td>1634</td><td>int8</td></tr>
<tr><td></td><td></td><td>2.1.10</td><td>Fréquence de commutation en temps réel</td><td>1866</td><td>int8</td></tr>
<tr><td>2.3</td><td>Protection</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>2.3.1</td><td>Activation du contrôleur de surten-sion</td><td>217</td><td>enum</td></tr>
<tr><td></td><td></td><td>2.3.2</td><td>Contrôleur de surtension Kp</td><td>219</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.3.6</td><td>Action perte de puissance</td><td>1410</td><td>enum</td></tr>
<tr><td></td><td></td><td>2.3.7</td><td>Limite perte de puissance du contrô-leur</td><td>1411</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.3.8</td><td>Niveau récup. Sauvegarde cin.&amp;arrêt</td><td>1415</td><td>uint32</td></tr>
<tr><td></td><td></td><td>2.3.9</td><td>Niveau de perte de phase réseau ra-pide</td><td>1417</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.3.10</td><td>Puissance min. de perte de phase ré-seau rapide</td><td>1418</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.3.13</td><td>Freinage CC auto</td><td>7</td><td>enum</td></tr>
<tr><td></td><td></td><td>2.3.14</td><td>Frq.sort.lim.hte</td><td>419</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.3.15</td><td>Action en U limit.</td><td>1427</td><td>enum</td></tr>
<tr><td></td><td></td><td>2.3.16</td><td>Fonct. en surcharge onduleur</td><td>1461</td><td>enum</td></tr>
<tr><td></td><td></td><td>2.3.17</td><td>Avertissement température réglable</td><td>442</td><td>uint8</td></tr>
<tr><td>2.4</td><td>Modulation</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>2.4.2</td><td>Fréquence de commutation min.</td><td>1463</td><td>enum</td></tr>
</table>
</div>

![](_img/p0275-04.png){width=720px}

<span id="page-276"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>2.4.3</td><td>Fréquence de commutation</td><td>1401</td><td>enum</td></tr>
<tr><td></td><td></td><td>2.4.5</td><td>Surmodulation</td><td>1403</td><td>enum</td></tr>
<tr><td>2.5</td><td>Contrôle du bus CC</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>2.5.1</td><td>Facteur gain amort.</td><td>1408</td><td>uint8</td></tr>
<tr><td></td><td></td><td>2.5.2</td><td>Compensation bus CC</td><td>1451</td><td>enum</td></tr>
<tr><td>2.7</td><td>Limite de courant de sortie</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>2.7.1</td><td>Limite de courant de sortie %</td><td>418</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.7.2</td><td>Limite de courant Kp</td><td>1430</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.7.3</td><td>Limite de courant Ti</td><td>1431</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.7.4</td><td>Ctrl.I limite, tps filtre</td><td>1432</td><td>uint16</td></tr>
<tr><td></td><td></td><td>2.7.5</td><td>Délais Al./Limit.C</td><td>1424</td><td>uint8</td></tr>
<tr><td>3</td><td>Filtres et hacheur de freinage</td><td></td><td></td><td></td><td></td></tr>
<tr><td>3.1</td><td>État</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>3.1.1</td><td>Énergie de freinage</td><td>1633</td><td>uint32</td></tr>
<tr><td>3.2</td><td>Hacheur de freinage</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>3.2.1</td><td>Activation du hacheur de freinage</td><td>215</td><td>enum</td></tr>
<tr><td></td><td></td><td>3.2.2</td><td>Réduction de la tension du hacheur de freinage</td><td>214</td><td>uint16</td></tr>
<tr><td>3.3</td><td>Résistance de freinage</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>3.3.2</td><td>Valeur de résistance de freinage</td><td>211</td><td>uint16</td></tr>
<tr><td></td><td></td><td>3.3.3</td><td>Limite de puissance résistance de freinage</td><td>212</td><td>uint32</td></tr>
<tr><td>4</td><td>Moteur</td><td></td><td></td><td></td><td></td></tr>
<tr><td>4.1</td><td>État</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.1.1</td><td>Courant du moteur</td><td>1614</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.1.2</td><td>Tension du moteur</td><td>1612</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.1.3</td><td>Puissance électrique du moteur</td><td>1610</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.1.4</td><td>Puissance moteur ch</td><td>1611</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.1.5</td><td>Charge thermique du moteur</td><td>1618</td><td>uint8</td></tr>
<tr><td></td><td></td><td>4.1.6</td><td>Fréquence</td><td>1613</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.1.7</td><td>Fréquence %</td><td>1615</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.1.8</td><td>Vitesse de l’arbre moteur</td><td>1617</td><td>int32</td></tr>
<tr><td></td><td></td><td>4.1.10</td><td>Couple moteur</td><td>1616</td><td>int32</td></tr>
<tr><td></td><td></td><td>4.1.11</td><td>Couple moteur %</td><td>1622</td><td>int16</td></tr>
<tr><td>4.2</td><td>Données moteur</td><td></td><td></td><td></td><td></td></tr>
<tr><td>4.2.1</td><td>Régl. généraux</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.2.1.1</td><td>Type de moteur</td><td>110</td><td>enum</td></tr>
</table>
</div>

<span id="page-277"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>4.2.1.2</td><td>Nombre de pôles</td><td>139</td><td>uint8</td></tr>
<tr><td></td><td></td><td>4.2.1.3</td><td>Mode AMA</td><td>129</td><td>enum</td></tr>
<tr><td></td><td></td><td>4.2.1.4</td><td>Longueur câble moteur</td><td>142</td><td>uint8</td></tr>
<tr><td></td><td></td><td>4.2.1.5</td><td>Longueur câble moteur (pieds)</td><td>143</td><td>uint16</td></tr>
<tr><td>4.2.2</td><td>Données de la plaque signalé-tique</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.2.2.1</td><td>Puissance nominale</td><td>120</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.2.2.2</td><td>Tension nominale</td><td>122</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.2.2.3</td><td>Courant nominal</td><td>124</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.2.2.4</td><td>Fréquence nominale</td><td>123</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.2.2.5</td><td>Vitesse nominale</td><td>125</td><td>uint16</td></tr>
<tr><td>4.2.3</td><td>Moteur à induction asyn.</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.2.3.1</td><td>Résistance du stator Rs</td><td>130</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.2.3.2</td><td>Résistance du rotor Rr</td><td>131</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.2.3.4</td><td>Réactance de fuite du stator - Xls</td><td>133</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.2.3.6</td><td>Réactance de magnétisation - Xm</td><td>135</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.2.3.7</td><td>Couple nominal cont. moteur</td><td>126</td><td>uint32</td></tr>
<tr><td>4.2.4</td><td>Moteur à magnétisation per-manente</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.2.4.1</td><td>FCEM à 1000 tr/min</td><td>140</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.2.4.3</td><td>Inductance axe d Ld</td><td>137</td><td>int32</td></tr>
<tr><td></td><td></td><td>4.2.4.4</td><td>Inductance axe d LdSat</td><td>144</td><td>int32</td></tr>
<tr><td></td><td></td><td>4.2.4.6</td><td>Point de courant Ld</td><td>148</td><td>int16</td></tr>
<tr><td></td><td></td><td>4.2.4.7</td><td>Inductance axe q Lq</td><td>138</td><td>int32</td></tr>
<tr><td></td><td></td><td>4.2.4.8</td><td>Inductance axe q LqSat</td><td>145</td><td>int32</td></tr>
<tr><td></td><td></td><td>4.2.4.10</td><td>Point de courant Lq</td><td>149</td><td>uint16</td></tr>
<tr><td>4.4</td><td>Contrôle moteur</td><td></td><td></td><td></td><td></td></tr>
<tr><td>4.4.1</td><td>Réglages généraux</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.4.1.2</td><td>Magnétisation minimale AEO</td><td>1441</td><td>uint8</td></tr>
<tr><td></td><td></td><td>4.4.1.3</td><td>Caractéristique de couple</td><td>103</td><td>enum</td></tr>
<tr><td></td><td></td><td>4.4.1.4</td><td>Sens horaire</td><td>106</td><td>enum</td></tr>
<tr><td></td><td></td><td>4.4.1.5</td><td>Largeur de bande de commande moteur</td><td>108</td><td>enum</td></tr>
<tr><td>4.4.2</td><td>Frein CA</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.4.2.1</td><td>Activation du frein CA</td><td>210</td><td>enum</td></tr>
<tr><td></td><td></td><td>4.4.2.2</td><td>Courant max. frein CA</td><td>216</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.4.2.3</td><td>Contrôle de la tension de freinage CA Kp</td><td>188</td><td>uint16</td></tr>
</table>
</div>

<span id="page-278"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td>4.4.3</td><td>Courbe U/F</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.4.3.1</td><td>Point de tension</td><td>155</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.4.3.2</td><td>Point de fréquence</td><td>156</td><td>uint16</td></tr>
<tr><td>4.4.4</td><td>Réglage dépendant</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.4.4.1</td><td>Gain comp. glissement</td><td>162</td><td>int16</td></tr>
<tr><td></td><td></td><td>4.4.4.2</td><td>Cste tps comp.gliss.</td><td>163</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.4.4.3</td><td>Comp. charge à vitesse haute</td><td>161</td><td>int16</td></tr>
<tr><td></td><td></td><td>4.4.4.4</td><td>Comp. charge à vit. basse</td><td>160</td><td>int16</td></tr>
<tr><td></td><td></td><td>4.4.4.5</td><td>Gain att. rés.</td><td>164</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.4.4.6</td><td>Cste tps passe-haut att. rés.</td><td>165</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.4.4.7</td><td>Gain d’amortissement</td><td>114</td><td>int16</td></tr>
<tr><td></td><td></td><td>4.4.4.8</td><td>Const. temps de filtre vitesse élevée</td><td>116</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.4.4.9</td><td>Const. temps de filtre faible vitesse</td><td>115</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.4.4.10</td><td>Const. temps de filtre tension</td><td>117</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.4.4.11</td><td>Magnétisation à vitesse nulle pour couple variable</td><td>150</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.4.4.12</td><td>Magnétis. normale vitesse min [Hz]</td><td>152</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.4.4.13</td><td>Niveau VT</td><td>1440</td><td>uint8</td></tr>
<tr><td></td><td></td><td>4.4.4.14</td><td>Courant min. à faible vitesse</td><td>166</td><td>uint32</td></tr>
<tr><td>4.4.5</td><td>Compensation temps mort</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.4.5.1</td><td>Niveau de compensation temps mort</td><td>1407</td><td>uint8</td></tr>
<tr><td></td><td></td><td>4.4.5.2</td><td>Niveau de courant polar. temps mort</td><td>1409</td><td>uint8</td></tr>
<tr><td></td><td></td><td>4.4.5.3</td><td>Comp. temps mort Niveau de cou-rant 0</td><td>1464</td><td>enum</td></tr>
<tr><td></td><td></td><td>4.4.5.4</td><td>Compensation temps mort Déclass. vitesse</td><td>1465</td><td>uint16</td></tr>
<tr><td>4.6</td><td>Protection</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>4.6.1</td><td>Avertissement fréq. haute</td><td>441</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.6.2</td><td>Avertissement fréq. basse</td><td>440</td><td>uint16</td></tr>
<tr><td></td><td></td><td>4.6.3</td><td>Avertis. courant haut</td><td>451</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.6.4</td><td>Avertis. courant bas</td><td>450</td><td>uint32</td></tr>
<tr><td></td><td></td><td>4.6.7</td><td>Protection thermique du moteur</td><td>190</td><td>enum</td></tr>
<tr><td></td><td></td><td>4.6.8</td><td>Source Thermistance</td><td>193</td><td>enum</td></tr>
<tr><td></td><td></td><td>4.6.9</td><td>Ventil. ext. mot.</td><td>191</td><td>enum</td></tr>
<tr><td></td><td></td><td>4.6.12</td><td>Surv. phase mot.</td><td>458</td><td>enum</td></tr>
<tr><td></td><td></td><td>4.6.13</td><td>Niveau panne</td><td>1490</td><td>enum</td></tr>
<tr><td></td><td></td><td>4.6.14</td><td>Sync. protec. rotor bloq.</td><td>3022</td><td>enum</td></tr>
</table>
</div>

<span id="page-279"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>4.6.15</td><td>Sync. tps détect° rotor bloqué [s]</td><td>3023</td><td>uint8</td></tr>
<tr><td>5</td><td>Application</td><td></td><td></td><td></td><td></td></tr>
<tr><td>5.1</td><td>État</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.1.1</td><td>Mot défaut 1</td><td>1690</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.1.2</td><td>Mot défaut 2</td><td>1691</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.1.3</td><td>Mot défaut 3</td><td>1697</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.1.4</td><td>Mot d’avertissement 1</td><td>1692</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.1.5</td><td>Mot d’avertissement 2</td><td>1693</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.1.6</td><td>Mot d’avertissement 3</td><td>1698</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.1.7</td><td>Mot de contrôle actif</td><td>1600</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.1.8</td><td>Mot d’état du variateur</td><td>1603</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.1.9</td><td>Mot d’état élargi</td><td>1694</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.1.10</td><td>Mot d’état élargi 2</td><td>1695</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.1.11</td><td>Numéro défaut actif</td><td>1855</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.1.12</td><td>Active Warning Number</td><td>1856</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.1.16</td><td>Référence [unité]</td><td>1601</td><td>int32</td></tr>
<tr><td></td><td></td><td>5.1.17</td><td>Réf. [%]</td><td>1602</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.1.18</td><td>Réf. externe</td><td>1650</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.1.19</td><td>Valeur réelle princ. [%]</td><td>1605</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.1.20</td><td>Speed Error [RPM]</td><td>1644</td><td>int32</td></tr>
<tr><td></td><td></td><td>5.1.21</td><td>Réf. vitesse après rampe [tr/min]</td><td>1648</td><td>int32</td></tr>
<tr><td></td><td></td><td>5.1.26</td><td>Mot ctrl.1 port FC</td><td>1685</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.1.27</td><td>Réf.1 port FC</td><td>1686</td><td>int16</td></tr>
<tr><td>5.2</td><td>Protection</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.2.1</td><td>Avertis. référence haute</td><td>455</td><td>int32</td></tr>
<tr><td></td><td></td><td>5.2.2</td><td>Avertis. référence basse</td><td>454</td><td>int32</td></tr>
<tr><td></td><td></td><td>5.2.3</td><td>Avertis.retour haut</td><td>457</td><td>int32</td></tr>
<tr><td></td><td></td><td>5.2.4</td><td>Avertis.retour bas</td><td>456</td><td>int32</td></tr>
<tr><td></td><td></td><td>5.2.9</td><td>Fonction perte de charge</td><td>2260</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.2.10</td><td>Niveau de couple de détection de perte de charge</td><td>2261</td><td>uint8</td></tr>
<tr><td></td><td></td><td>5.2.11</td><td>Temporisation de détection de perte de charge</td><td>2262</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.2.16</td><td>Réponse chien de garde</td><td>804</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.2.17</td><td>Temporisation chien de garde</td><td>803</td><td>uint16</td></tr>
<tr><td>5.4</td><td>Mod. exploitation</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.4.1</td><td>Sélection d’application</td><td>16</td><td>enum</td></tr>
</table>
</div>

<span id="page-280"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>5.4.2</td><td>Mod. exploitation</td><td>100</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.4.3</td><td>Principe Contrôle Moteur</td><td>101</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.4.4</td><td>Configuration mode Local</td><td>105</td><td>enum</td></tr>
<tr><td>5.5</td><td>Commande</td><td></td><td></td><td></td><td></td></tr>
<tr><td>5.5.1</td><td>Régl. généraux</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.5.1.1</td><td>Sélection source de commande</td><td>801</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.1.2</td><td>Source contrôle</td><td>802</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.1.6</td><td>Mot état configurable</td><td>813</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.1.7</td><td>Mot contrôle configurable</td><td>814</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.1.10</td><td>État exploi. à mise ss tension</td><td>4</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.1.15</td><td>Bouton [REM/LOC]</td><td>46</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.1.16</td><td>Bouton [Arrêt/Reset]</td><td>44</td><td>enum</td></tr>
<tr><td>5.5.2</td><td>Digital/Bus</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.5.2.1</td><td>Sélect.roue libre</td><td>850</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.2.2</td><td>Sélect. arrêt rapide</td><td>851</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.2.3</td><td>Sélect.frein CC</td><td>852</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.2.4</td><td>Sélect.dém.</td><td>853</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.2.5</td><td>Sélect.Invers.</td><td>854</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.2.6</td><td>Sélect.proc.</td><td>855</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.2.7</td><td>Sélect. réf. prédéfinie</td><td>856</td><td>enum</td></tr>
<tr><td>5.5.3</td><td>Référence</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.5.3.1</td><td>Plage de réf.</td><td>300</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.3.2</td><td>Réf/Unité retour</td><td>301</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.3.3</td><td>Référence maximale</td><td>303</td><td>int32</td></tr>
<tr><td></td><td></td><td>5.5.3.4</td><td>Référence minimale</td><td>302</td><td>int32</td></tr>
<tr><td></td><td></td><td>5.5.3.5</td><td>Fonction référence</td><td>304</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.3.6</td><td>Emplacement de la référence</td><td>313</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.3.7</td><td>Source référence 1</td><td>315</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.3.8</td><td>Source référence 2</td><td>316</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.3.9</td><td>Source référence 3</td><td>317</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.3.10</td><td>Référence prédéfinie</td><td>310</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.5.3.11</td><td>Réf. prédéf. relative</td><td>314</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.5.3.12</td><td>Source réf. mise à éch. relative</td><td>318</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.3.13</td><td>Gel delta progressif haut/bas</td><td>312</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.5.3.14</td><td>On Reference Window</td><td>305</td><td>int32</td></tr>
<tr><td></td><td></td><td>5.5.3.20</td><td>Activer potentiomètre</td><td>45</td><td>enum</td></tr>
</table>
</div>

![](_img/p0280-02.png){width=701px}

<span id="page-281"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td>5.5.4</td><td>Rampe</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.5.4.1</td><td>Sélect. type rampe 1</td><td>340</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.4.2</td><td>Temps d’accél. rampe 1</td><td>341</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.5.4.3</td><td>Temps de décél. rampe 1</td><td>342</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.5.4.8</td><td>Sélect. type rampe 2</td><td>350</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.5.4.9</td><td>Temps d’accél. rampe 2</td><td>351</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.5.4.10</td><td>Temps de décél. rampe 2</td><td>352</td><td>uint32</td></tr>
<tr><td>5.6</td><td>Réglages de démarrage</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.6.1</td><td>Temps de démarrage à vitesse nulle</td><td>171</td><td>uint8</td></tr>
<tr><td></td><td></td><td>5.6.2</td><td>Fonction au démar.</td><td>172</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.6.3</td><td>Activer démarrage à la volée</td><td>173</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.6.4</td><td>Vit.de dém.[Hz]</td><td>175</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.6.5</td><td>Courant Démar.</td><td>176</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.6.6</td><td>Boost du courant de démarrage</td><td>422</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.6.7</td><td>Vit. max. démar. [Hz]</td><td>178</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.6.8</td><td>Temps maxi démarrage avant dé-clenchement</td><td>179</td><td>uint8</td></tr>
<tr><td></td><td></td><td>5.6.9</td><td>Tps rampe accél. démar.</td><td>382</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.6.11</td><td>Sync. mode démar. moteur</td><td>170</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.6.12</td><td>Sync. courant détection moteur %</td><td>146</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.6.13</td><td>Sync. temps de parking moteur</td><td>207</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.6.14</td><td>Sync. courant de parking moteur %</td><td>206</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.6.15</td><td>Sync. tps couple dém. élevé [s]</td><td>3020</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.6.16</td><td>Sync. courant couple dém. élevé [%]</td><td>3021</td><td>uint32</td></tr>
<tr><td>5.7</td><td>Réglages d’arrêt</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.7.1</td><td>Fonction à l’arrêt</td><td>180</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.7.2</td><td>Vit. min. pour fonct. à l’arrêt [Hz]</td><td>182</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.7.3</td><td>Durée freinage CC</td><td>202</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.7.4</td><td>Courant frein CC %</td><td>201</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.7.5</td><td>Fréquence freinage CC</td><td>204</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.7.6</td><td>I maintien CC %</td><td>200</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.7.7</td><td>Temps rampe arrêt rapide</td><td>381</td><td>uint32</td></tr>
<tr><td>5.8</td><td>Commande de vitesse</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.8.1</td><td>Sens de rotation</td><td>410</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.8.2</td><td>Vitesse moteur limite haute [Hz]</td><td>414</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.8.3</td><td>Vitesse moteur limite basse [Hz]</td><td>412</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.8.4</td><td>Mode Limites directionnelles</td><td>490</td><td>enum</td></tr>
</table>
</div>

<span id="page-282"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>5.8.5</td><td>Vitesse limite positive [Hz]</td><td>492</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.8.6</td><td>Vitesse limite négative [Hz]</td><td>494</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.8.8</td><td>Comm.vitesse mode limite couple</td><td>420</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.8.11</td><td>Bande, limite haute</td><td>463</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.8.12</td><td>Bande, limite basse</td><td>461</td><td>uint16</td></tr>
<tr><td>5.9</td><td>Marche par à-coups</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.9.1</td><td>Tps rampe Jog.</td><td>380</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.9.2</td><td>Réf. jogging 1</td><td>311</td><td>uint16</td></tr>
<tr><td>5.10</td><td>Commande de couple</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.10.1</td><td>Limite couple moteur</td><td>416</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.10.2</td><td>Limite couple régénérateur</td><td>417</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.10.3</td><td>Com.couple mode limite vit.</td><td>421</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.10.4</td><td>Gain proportionnel PID couple</td><td>712</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.10.5</td><td>Tps intégr. PI couple</td><td>713</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.10.6</td><td>Délais Al./C.limit ?</td><td>1425</td><td>uint8</td></tr>
<tr><td>5.11</td><td>Commande de frein méca-nique</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.11.1</td><td>Vit. fermeture frein</td><td>222</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.11.2</td><td>Temporisation de fermeture frein</td><td>223</td><td>uint8</td></tr>
<tr><td></td><td></td><td>5.11.3</td><td>Activation courant frein</td><td>220</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.11.4</td><td>Frein méc. av. changement sens</td><td>239</td><td>enum</td></tr>
<tr><td>5.12</td><td>Contrôle de process</td><td></td><td></td><td></td><td></td></tr>
<tr><td>5.12.1</td><td>État</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.12.1.1</td><td>PID proc./Erreur</td><td>1890</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.12.1.2</td><td>PID proc./Sortie</td><td>1891</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.12.1.3</td><td>PID proc./Sortie lim. verr.</td><td>1892</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.12.1.4</td><td>PID proc./Sortie à l’éch. gain</td><td>1893</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.12.1.5</td><td>Valeur de retour</td><td>1652</td><td>int32</td></tr>
<tr><td>5.12.4</td><td>Retour</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.12.4.1</td><td>Source retour 1</td><td>720</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.12.4.2</td><td>Source retour 2</td><td>722</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.12.4.3</td><td>Conversion retour 1</td><td>760</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.12.4.4</td><td>Conversion retour 2</td><td>762</td><td>enum</td></tr>
<tr><td>5.12.5</td><td>Contrôleur du PID</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.12.5.1</td><td>Gain proportionnel PID</td><td>733</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.12.5.2</td><td>Tps intégral PID</td><td>734</td><td>uint32</td></tr>
<tr><td></td><td></td><td>5.12.5.4</td><td>Anti-enroulement activé</td><td>731</td><td>enum</td></tr>
</table>
</div>

<span id="page-283"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>5.12.5.5</td><td>Temps de dérivée du PID</td><td>735</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.12.5.6</td><td>PID limite gain diff.</td><td>736</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.12.5.7</td><td>Contrôle normal/inversé PID</td><td>730</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.12.5.8</td><td>Vit. de dém. PID</td><td>732</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.12.5.9</td><td>Largeur de bande sur réf.</td><td>739</td><td>uint8</td></tr>
<tr><td>5.12.6</td><td>Anticipation</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.12.6.1</td><td>Facteur d’anticipation PID</td><td>738</td><td>uint16</td></tr>
<tr><td>5.12.7</td><td>Mode veille</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.12.7.1</td><td>Mode veille en mode process en boucle fermée</td><td>2202</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.12.7.2</td><td>Tps de fct min.</td><td>2240</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.12.7.3</td><td>Tps de veille min.</td><td>2241</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.12.7.4</td><td>Vit. réveil [Hz]</td><td>2243</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.12.7.5</td><td>Différence réf/ret. réveil</td><td>2244</td><td>uint8</td></tr>
<tr><td></td><td></td><td>5.12.7.6</td><td>Consign.surpres.</td><td>2245</td><td>int8</td></tr>
<tr><td></td><td></td><td>5.12.7.7</td><td>Tps surpression max.</td><td>2246</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.12.7.8</td><td>Vitesse veille [Hz]</td><td>2247</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.12.7.9</td><td>Délai tempo. veille</td><td>2248</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.12.7.10</td><td>Délai tempo. réveil</td><td>2249</td><td>uint16</td></tr>
<tr><td>5.13</td><td>Potentiomètre digital</td><td></td><td></td><td></td><td></td></tr>
<tr><td>5.13.1</td><td>État du potentiomètre digital</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.13.1.1</td><td>Référence pot. digital</td><td>1653</td><td>int16</td></tr>
<tr><td>5.13.2</td><td>Contrôle potentiomètre digi-tal</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.13.2.1</td><td>Dimension de pas</td><td>390</td><td>uint16</td></tr>
<tr><td></td><td></td><td>5.13.2.2</td><td>Restauration de puissance</td><td>392</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.13.2.3</td><td>Limite maximale</td><td>393</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.13.2.4</td><td>Limite minimale</td><td>394</td><td>int16</td></tr>
<tr><td></td><td></td><td>5.13.2.5</td><td>Retard de rampe</td><td>395</td><td>uint32</td></tr>
<tr><td>5.27</td><td>Données du bus de terrain</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>5.27.1</td><td>Sélection écriture PCD</td><td>842</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.27.2</td><td>Sélection lecture PCD</td><td>843</td><td>enum</td></tr>
<tr><td></td><td></td><td>5.27.3</td><td>Déf. par utilis. PCD</td><td>844</td><td>uint16</td></tr>
<tr><td>6</td><td>Maintenance et Entretien</td><td></td><td></td><td></td><td></td></tr>
<tr><td>6.1</td><td>État</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>6.1.1</td><td>N° dernier défaut</td><td>1530</td><td>uint8</td></tr>
<tr><td></td><td></td><td>6.1.2</td><td>Heures mises ss tension</td><td>1500</td><td>uint32</td></tr>
</table>
</div>

<span id="page-284"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>6.1.3</td><td>Heures fonction.</td><td>1501</td><td>uint32</td></tr>
<tr><td></td><td></td><td>6.1.4</td><td>Compteur kWh</td><td>1502</td><td>uint32</td></tr>
<tr><td></td><td></td><td>6.1.5</td><td>Mise sous tension</td><td>1503</td><td>uint32</td></tr>
<tr><td></td><td></td><td>6.1.6</td><td>Surtemp.</td><td>1504</td><td>uint16</td></tr>
<tr><td></td><td></td><td>6.1.7</td><td>Surtension</td><td>1505</td><td>uint16</td></tr>
<tr><td></td><td></td><td>6.1.8</td><td>Reset comp. kWh</td><td>1506</td><td>enum</td></tr>
<tr><td></td><td></td><td>6.1.9</td><td>Reset compt. heures de fonction.</td><td>1507</td><td>enum</td></tr>
<tr><td></td><td></td><td>6.1.10</td><td>Cause du défaut interne</td><td>1531</td><td>int16</td></tr>
<tr><td></td><td></td><td>6.1.11</td><td>Mémoire déf. : rampe 1</td><td>1532</td><td>uint32</td></tr>
<tr><td>6.2</td><td>Informations sur le logiciel</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>6.2.1</td><td>Version application</td><td>1543</td><td>Visi-bleS-tring</td></tr>
<tr><td></td><td></td><td>6.2.2</td><td>N°logic.carte ctrl.</td><td>1549</td><td>Visi-bleS-tring</td></tr>
<tr><td></td><td></td><td>6.2.3</td><td>N°logic.carte puis</td><td>1550</td><td>Visi-bleS-tring</td></tr>
<tr><td></td><td></td><td>6.2.7</td><td>Vers.logic. ECP</td><td>1548</td><td>Visi-bleS-tring</td></tr>
<tr><td>6.5</td><td>Ventilateur de refroidissement</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>6.5.1</td><td>Mode de commande du ventilateur</td><td>1452</td><td>enum</td></tr>
<tr><td>6.6</td><td>Gestion des paramètres</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>6.6.1</td><td>Process actuel</td><td>10</td><td>enum</td></tr>
<tr><td></td><td></td><td>6.6.2</td><td>Programmation process</td><td>11</td><td>enum</td></tr>
<tr><td></td><td></td><td>6.6.3</td><td>Liens process</td><td>12</td><td>enum</td></tr>
<tr><td></td><td></td><td>6.6.4</td><td>Copie process</td><td>51</td><td>enum</td></tr>
<tr><td></td><td></td><td>6.6.6</td><td>Mode reset</td><td>1420</td><td>enum</td></tr>
<tr><td></td><td></td><td>6.6.7</td><td>Temps redémar. auto.</td><td>1421</td><td>uint16</td></tr>
<tr><td></td><td></td><td>6.6.8</td><td>Mod. exploitation</td><td>1422</td><td>enum</td></tr>
<tr><td></td><td></td><td>6.6.9</td><td>Code service</td><td>1429</td><td>uint32</td></tr>
<tr><td></td><td></td><td>6.6.12</td><td>Copie ECP</td><td>50</td><td>enum</td></tr>
<tr><td></td><td></td><td>6.6.20</td><td>Mot de passe</td><td>60</td><td>uint16</td></tr>
<tr><td></td><td></td><td>6.6.21</td><td>Réglages production</td><td>1428</td><td>enum</td></tr>
<tr><td></td><td></td><td>6.6.22</td><td>Paramètres définis</td><td>1592</td><td>uint16</td></tr>
</table>
</div>

<span id="page-285"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>6.6.23</td><td>Identification du variateur</td><td>1598</td><td>Visi-bleS-tring</td></tr>
<tr><td></td><td></td><td>6.6.26</td><td>Langue</td><td>1</td><td>enum</td></tr>
<tr><td>6.7</td><td>Identification du variateur</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>6.7.1</td><td>Type variateur</td><td>1540</td><td>Visi-bleS-tring</td></tr>
<tr><td></td><td></td><td>6.7.2</td><td>Partie puiss.</td><td>1541</td><td>Visi-bleS-tring</td></tr>
<tr><td></td><td></td><td>6.7.3</td><td>Tension</td><td>1542</td><td>Visi-bleS-tring</td></tr>
<tr><td></td><td></td><td>6.7.4</td><td>Code de modèle commandé</td><td>1544</td><td>Visi-bleS-tring</td></tr>
<tr><td></td><td></td><td>6.7.6</td><td>Code variateur</td><td>1546</td><td>Visi-bleS-tring</td></tr>
<tr><td></td><td></td><td>6.7.7</td><td>N° série variateur</td><td>1551</td><td>Visi-bleS-tring</td></tr>
<tr><td></td><td></td><td>6.7.9</td><td>N° série carte puissance</td><td>1553</td><td>Visi-bleS-tring</td></tr>
<tr><td>8</td><td>Personnalisation</td><td></td><td></td><td></td><td></td></tr>
<tr><td>8.1</td><td>Lect.Paramétr</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>8.1.1</td><td>Lect.Paramétr</td><td>1609</td><td>int32</td></tr>
<tr><td></td><td></td><td>8.1.2</td><td>Unité lect. déf. par utilisateur</td><td>30</td><td>enum</td></tr>
<tr><td></td><td></td><td>8.1.3</td><td>Val.min.lecture déf.par utilis.</td><td>31</td><td>int32</td></tr>
<tr><td></td><td></td><td>8.1.4</td><td>Val.max. déf. par utilis.</td><td>32</td><td>int32</td></tr>
<tr><td>8.4</td><td>Contrôleur logique avancé</td><td></td><td></td><td></td><td></td></tr>
<tr><td>8.4.1</td><td>État</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>8.4.1.1</td><td>État contr.</td><td>1638</td><td>uint8</td></tr>
<tr><td></td><td></td><td>8.4.1.2</td><td>Compteur A</td><td>1672</td><td>int16</td></tr>
<tr><td></td><td></td><td>8.4.1.3</td><td>Compteur B</td><td>1673</td><td>int16</td></tr>
<tr><td>8.4.2</td><td>Réglages SLC</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>8.4.2.1</td><td>Activer contrôleur</td><td>1300</td><td>enum</td></tr>
<tr><td></td><td></td><td>8.4.2.2</td><td>Démarrer contrôleur</td><td>1301</td><td>enum</td></tr>
<tr><td></td><td></td><td>8.4.2.3</td><td>Arrêter contrôleur</td><td>1302</td><td>enum</td></tr>
</table>
</div>

<span id="page-286"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>8.4.2.4</td><td>Reset contrôleur</td><td>1303</td><td>enum</td></tr>
<tr><td>8.4.3</td><td>Comparateurs</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>8.4.3.1</td><td>Opérande comparateur</td><td>1310</td><td>enum</td></tr>
<tr><td></td><td></td><td>8.4.3.2</td><td>Opérateur comparateur</td><td>1311</td><td>enum</td></tr>
<tr><td></td><td></td><td>8.4.3.3</td><td>Valeur comparateur</td><td>1312</td><td>int32</td></tr>
<tr><td>8.4.4</td><td>Temporisations</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>8.4.4.1</td><td>Temporisation</td><td>1320</td><td>uint32</td></tr>
<tr><td>8.4.5</td><td>Règles logiques</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>8.4.5.1</td><td>Règle logique booléenne 1</td><td>1340</td><td>enum</td></tr>
<tr><td></td><td></td><td>8.4.5.2</td><td>Opérateur de règle logique 1</td><td>1341</td><td>enum</td></tr>
<tr><td></td><td></td><td>8.4.5.3</td><td>Règle logique booléenne 2</td><td>1342</td><td>enum</td></tr>
<tr><td></td><td></td><td>8.4.5.4</td><td>Opérateur de règle logique 2</td><td>1343</td><td>enum</td></tr>
<tr><td></td><td></td><td>8.4.5.5</td><td>Règle logique booléenne 3</td><td>1344</td><td>enum</td></tr>
<tr><td>8.4.6</td><td>États</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>8.4.6.1</td><td>Événement</td><td>1351</td><td>enum</td></tr>
<tr><td></td><td></td><td>8.4.6.2</td><td>Action</td><td>1352</td><td>enum</td></tr>
<tr><td>9</td><td>E/S</td><td></td><td></td><td></td><td></td></tr>
<tr><td>9.3</td><td>État E/S</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.3.1</td><td>État des entrées digitales</td><td>1660</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.3.2</td><td>État des sorties digitales</td><td>1666</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.3.3</td><td>Sortie ANA T31 [mA]</td><td>1665</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.3.4</td><td>Réglage T33</td><td>1661</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.3.5</td><td>Entrée ANA T33</td><td>1662</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.3.6</td><td>Réglage T34</td><td>1663</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.3.7</td><td>Entrée ANA T34</td><td>1664</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.3.8</td><td>Entrée impulsions T18 [Hz]</td><td>1668</td><td>int32</td></tr>
<tr><td></td><td></td><td>9.3.9</td><td>Sortie impulsions T15 [Hz]</td><td>1669</td><td>int32</td></tr>
<tr><td></td><td></td><td>9.3.10</td><td>Sortie relais</td><td>1671</td><td>uint16</td></tr>
<tr><td>9.4</td><td>Entrées/sorties digitales</td><td></td><td></td><td></td><td></td></tr>
<tr><td>9.4.1</td><td>Réglage de l’entrée digitale</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.4.1.1</td><td>Mode E/S digitales</td><td>500</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.4.1.2</td><td>Entrée DIG T13</td><td>510</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.4.1.3</td><td>Entrée DIG T14</td><td>511</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.4.1.4</td><td>Entrée DIG T15</td><td>512</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.4.1.5</td><td>Entrée DIG T17</td><td>513</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.4.1.6</td><td>Entrée DIG T18</td><td>515</td><td>enum</td></tr>
</table>
</div>

![](_img/p0286-02.png){width=701px}

<span id="page-287"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td>9.4.2</td><td>T15 comme sortie digitale</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.4.2.1</td><td>Mode T15</td><td>501</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.4.2.2</td><td>Sortie DIG T15</td><td>530</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.4.2.3</td><td>T15 DO, retard ON</td><td>534</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.4.2.4</td><td>T15 DO, retard OFF</td><td>535</td><td>uint16</td></tr>
<tr><td>9.4.3</td><td>Relais</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.4.3.1</td><td>Fonction relais</td><td>540</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.4.3.2</td><td>Relais, retard ON</td><td>541</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.4.3.3</td><td>Relais, retard OFF</td><td>542</td><td>uint16</td></tr>
<tr><td>9.4.4</td><td>T18 comme entrée impulsions</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.4.4.1</td><td>F.haut. born.18</td><td>556</td><td>uint32</td></tr>
<tr><td></td><td></td><td>9.4.4.2</td><td>F.bas. born.18</td><td>555</td><td>uint32</td></tr>
<tr><td></td><td></td><td>9.4.4.3</td><td>Val.ret./réf.haut.born. 18</td><td>558</td><td>int32</td></tr>
<tr><td></td><td></td><td>9.4.4.4</td><td>Val.ret./réf.bas.born. 18</td><td>557</td><td>int32</td></tr>
<tr><td></td><td></td><td>9.4.4.5</td><td>Tps filtre pulses/18</td><td>559</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.4.4.6</td><td>Polarité PWM T18</td><td>505</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.4.4.7</td><td>T18 Utilisation élevée</td><td>507</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.4.4.8</td><td>T18 Utilisation faible</td><td>506</td><td>uint16</td></tr>
<tr><td>9.4.5</td><td>T15 comme sortie impulsions</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.4.5.1</td><td>Fréq.puls./S.born.15</td><td>560</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.4.5.2</td><td>Fréq. max. sortie impulsions born.15</td><td>562</td><td>uint32</td></tr>
<tr><td>9.4.6</td><td>Ctrl par bus</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.4.6.1</td><td>Ctrl bus sortie dig.&amp;relais</td><td>590</td><td>uint32</td></tr>
<tr><td></td><td></td><td>9.4.6.2</td><td>Ctrl par bus sortie impulsions born.15</td><td>593</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.4.6.3</td><td>Tempo. prédéfinie sortie impulsions born.15</td><td>594</td><td>uint16</td></tr>
<tr><td>9.5</td><td>Entrées/sorties analogiques</td><td></td><td></td><td></td><td></td></tr>
<tr><td>9.5.1</td><td>Borne de sortie 31</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.5.1.1</td><td>Mode T31</td><td>690</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.5.1.2</td><td>Sortie ANA T31</td><td>691</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.5.1.3</td><td>Échelle max. sortie T31</td><td>694</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.1.4</td><td>Échelle min. sortie T31</td><td>693</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.1.5</td><td>Sortie contrôle par bus T31</td><td>696</td><td>uint16</td></tr>
<tr><td>9.5.2</td><td>Borne d’entrée 33</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.5.2.1</td><td>Mode T33</td><td>619</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.5.2.2</td><td>Ech.max.U/born.33</td><td>611</td><td>uint16</td></tr>
</table>
</div>

<span id="page-288"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>9.5.2.3</td><td>Ech.min.U/born.33</td><td>610</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.2.4</td><td>Ech.max.I/born.33</td><td>613</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.2.5</td><td>Ech.min.I/born.33</td><td>612</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.2.6</td><td>Val.ret./réf.haut.born. 33</td><td>615</td><td>int32</td></tr>
<tr><td></td><td></td><td>9.5.2.7</td><td>Val.ret./réf.bas.born. 33</td><td>614</td><td>int32</td></tr>
<tr><td></td><td></td><td>9.5.2.8</td><td>Tps filtre borne 33</td><td>616</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.2.9</td><td>Échelle bande morte tension T33</td><td>617</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.2.10</td><td>Échelle bande morte courant born.33</td><td>618</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.2.15</td><td>Zéro signal born.33</td><td>603</td><td>enum</td></tr>
<tr><td>9.5.3</td><td>Borne d’entrée 34</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.5.3.1</td><td>Mode T34</td><td>629</td><td>enum</td></tr>
<tr><td></td><td></td><td>9.5.3.2</td><td>Ech.max.U/born.34</td><td>621</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.3.3</td><td>Ech.min.U/born.34</td><td>620</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.3.4</td><td>Ech.max.I/born.34</td><td>623</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.3.5</td><td>Ech.min.I/born.34</td><td>622</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.3.6</td><td>Val.ret./réf.haut.born. 34</td><td>625</td><td>int32</td></tr>
<tr><td></td><td></td><td>9.5.3.7</td><td>Val.ret./réf.bas.born. 34</td><td>624</td><td>int32</td></tr>
<tr><td></td><td></td><td>9.5.3.8</td><td>Tps filtre borne 34</td><td>626</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.3.9</td><td>Échelle bande morte tension T34</td><td>627</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.3.10</td><td>Échelle bande morte courant T34</td><td>628</td><td>uint16</td></tr>
<tr><td></td><td></td><td>9.5.3.15</td><td>Zéro signal born.34</td><td>604</td><td>enum</td></tr>
<tr><td>9.5.4</td><td>Référence du potentiomètre</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.5.4.1</td><td>Réf.haut. potentiomètre</td><td>682</td><td>int32</td></tr>
<tr><td></td><td></td><td>9.5.4.2</td><td>Réf.bas. potentiomètre</td><td>681</td><td>int32</td></tr>
<tr><td>9.5.6</td><td>Zéro signal</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>9.5.6.1</td><td>Réponse zéro signal</td><td>600</td><td>uint8</td></tr>
<tr><td></td><td></td><td>9.5.6.2</td><td>Fonction/Tempo60</td><td>601</td><td>enum</td></tr>
<tr><td>10</td><td>Connectivité</td><td></td><td></td><td></td><td></td></tr>
<tr><td>10.1</td><td>Réglage Port FC</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>10.1.1</td><td>Protocole</td><td>830</td><td>enum</td></tr>
<tr><td></td><td></td><td>10.1.2</td><td>Adresse</td><td>831</td><td>uint8</td></tr>
<tr><td></td><td></td><td>10.1.3</td><td>Vit. transmission</td><td>832</td><td>enum</td></tr>
<tr><td></td><td></td><td>10.1.4</td><td>Parité/bits arrêt</td><td>833</td><td>enum</td></tr>
<tr><td></td><td></td><td>10.1.5</td><td>Retard réponse max</td><td>836</td><td>uint16</td></tr>
<tr><td></td><td></td><td>10.1.6</td><td>Retard réponse min.</td><td>835</td><td>uint16</td></tr>
<tr><td>10,2</td><td>Diagnostics port FC</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

<span id="page-289"></span>

Variateurs de fréquence iC2-Micro > Guide d’application > Annexe

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice du groupe</strong></th><th><strong>Nom du groupe</strong></th><th><strong>Indice de para-mètre</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Numéro de para-mètre</strong></th><th><strong>Type</strong></th></tr>
<tr><td></td><td></td><td>10.2.1</td><td>Compt.message bus</td><td>880</td><td>uint32</td></tr>
<tr><td></td><td></td><td>10.2.2</td><td>Compt.erreur bus</td><td>881</td><td>uint32</td></tr>
<tr><td></td><td></td><td>10.2.3</td><td>Compt.message suiveur</td><td>882</td><td>uint32</td></tr>
<tr><td></td><td></td><td>10.2.4</td><td>Compt.erreur suiveur</td><td>883</td><td>uint32</td></tr>
<tr><td></td><td></td><td>10.2.5</td><td>Mess. suiveurs envoyés</td><td>884</td><td>uint32</td></tr>
<tr><td></td><td></td><td>10.2.6</td><td>Erreurs tempo suiveur</td><td>885</td><td>uint32</td></tr>
<tr><td></td><td></td><td>10.2.7</td><td>Reset diagnostics port FC</td><td>888</td><td>enum</td></tr>
</table>
</div>

<span id="page-290"></span>

![](_img/p0290-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.
