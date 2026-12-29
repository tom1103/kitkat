# 7 Commande

## 7.1 Système de configuration du variateur

- 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 F C - P T X X S X X X X A B C D

**Illustration 7.1 Exemple de code type**

Configurer le variateur de fréquence adapté à l'application et générer le type de code string à partir du système de configuration du variateur sur Internet. Le système de configuration génère automatiquement une référence de vente à 8 chiffres à envoyer au service commercial local.

Par ailleurs, il est possible d'établir une liste de projets comportant plusieurs produits et de l'envoyer à un représentant de Danfoss.

[Le système de configuration du variateur se trouve sur le site Internet : www.danfoss.com/drives.](http://www.danfoss.com/drives)

### 7.1.1 Code type

Exemple de code type :

FC-302PK75T5E20H1BGCXXXSXXXXA0BXCXXXXD0

La signification des caractères de la chaîne est définie dans les Tableau 7.1 et Tableau 7.2. Dans l'exemple ci-dessus, un Profibus DP V1 et une option de secours 24 V sont inclus dans le variateur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Choix possibles</strong></th></tr>
<tr><td>Groupe de produits</td><td>1-3</td><td>FC 30x</td></tr>
<tr><td>Série de variateur</td><td>4-6</td><td>301: FC 301<br>302: FC 302</td></tr>
<tr><td>Dimension-nement puissance</td><td>8-10</td><td>0,25-75 kW</td></tr>
<tr><td>Phases</td><td>11</td><td>Triphasé (T)</td></tr>
<tr><td>Tension secteur</td><td>11-12</td><td>T2 : 200-240 V<br>T4 : 380-480 V<br>T5 : 380-500 V<br>T6 : 525-600 V<br>T7 : 525-690 V</td></tr>
<tr><td>Protection</td><td>13-15</td><td>E20 : IP20<br>E55 : IP55/NEMA Type 12<br>P20 : IP20 (avec plaque arrière)<br>P21 : IP21/NEMA Type 1 (avec plaque arrière)<br>P55 : IP55/NEMA Type 12 (avec plaque arrière)<br>Z20 : IP20<sup>1)</sup><br>E66 : IP66</td></tr>
</table>
</div>

<span id="page-92"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Choix possibles</strong></th></tr>
<tr><td>Filtre RFI</td><td>16-17</td><td>Hx : Aucun filtre CEM intégré dans le variateur de fréquence (unités de 600 V uniquement)<br>H1 : Filtre CEM intégré. Conforme à la norme EN 55011 classe A1/B et EN/CEI 61800-3 catégorie 1/2<br>H2 : Pas de filtre CEM supplémentaire. Conforme à EN 55011 classe A2 et EN/CEI 61800-3 catégorie 3<br>H3 :<br>H3 - filtre CEM intégré. Conforme à la norme EN 55011 classe A1/B et EN/CEI 61800-3 catégorie 1/2 (protection de type A1 uniquement)<sup>1)</sup><br>H4 : Filtre CEM intégré. Conforme aux normes EN 55011 classe A1 et EN/CEI 61800-3 catégorie 2<br>H5 : Versions marines. Conforme aux mêmes niveaux d'émissions que les versions H2</td></tr>
<tr><td>Frein</td><td>18</td><td>B : Hacheur de freinage inclus<br>X : Aucun hacheur de freinage inclus<br>T : Arrêt de sécurité, pas de frein<sup>1)</sup><br>U : Hacheur de freinage à arrêt de sécurité<sup>1)</sup></td></tr>
<tr><td>Affichage</td><td>19</td><td>G : Panneau de commande local graphique (LCP)<br>N : Panneau de commande local numérique (LCP)<br>X : Aucun panneau de commande local</td></tr>
<tr><td>Tropicalisation PCB</td><td>20</td><td>C : PCB tropicalisé<br>R : Renforcé<br>X : PCB non tropicalisé</td></tr>
<tr><td>Option secteur</td><td>21</td><td>X : Pas d'option secteur<br>1 : Sectionneur secteur<br>3 : Sectionneur secteur et fusible<sup>2)</sup><br>5 : Sectionneur secteur, fusible et répartition de la charge<sup>2, 3)</sup><br>7 : Fusible<sup>2)</sup><br>8 : Sectionneur secteur et répartition de la charge<sup>3)</sup><br>A : Fusible et répartition de la charge<sup>2, 3)</sup><br>D : Répartition de la charge<sup>3)</sup></td></tr>
<tr><td>Adaptation</td><td>22</td><td>X : Entrées de câble standard<br>O : Filetage métrique européen dans les entrées de câble (A4, A5, B1, B2, C1, C2 uniquement)<br>S : Entrées de câble impériales (A5, B1, B2, C1 et C2 uniquement)</td></tr>
<tr><td>Adaptation</td><td>23</td><td>X : Pas d'adaptation</td></tr>
<tr><td>Version du logiciel</td><td>24-27</td><td>SXXX : Dernière version - logiciel standard</td></tr>
<tr><td>Langue du logiciel</td><td>28</td><td>X : Non utilisé</td></tr>
<tr><td colspan="3">1) FC 301/Protection de type A1 uniquement<br>2) Marché des Etats-Unis uniquement<br>3) La répartition de la charge est intégrée par défaut aux châssis A et B3</td></tr>
</table>
</div>

**Tableau 7.1 Code type de commande Protections de types A, B et C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Choix possibles</strong></th></tr>
<tr><td>Options A</td><td>29-30</td><td>AX : Pas d'option A<br>A0 : Profibus DP V1 MCA 101 (standard)<br>A4 : DeviceNet MCA 104 (standard)<br>A6 : CANOpen MCA 105 (standard)<br>AN : MCA 121 Ethernet IP<br>AL : MCA 120 ProfiNet<br>AQ : MCA-122 Modbus TCP<br>AT : Variateur MCA 113 Profibus VLT 3000<br>AU : Variateur MCA 114 Profibus VLT 5000<br>AY : MCA 123 Powerlink<br>A8 : MCA 124 EtherCAT</td></tr>
</table>
</div>

<span id="page-93"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Choix possibles</strong></th></tr>
<tr><td>Options B</td><td>31-32</td><td>BX : Pas d'option<br>BK : MCB 101 option E/S à usage général<br>BR : Option du codeur MCB 102<br>BU : Option du résolveur MCB 103<br>BP : MCB 105 Carte option 3 relais<br>BZ : Interface PLC de sécurité MCB 108<br>B2 : Carte thermistance PTC MCB 112<br>B4 : Entrée de capteur MCB 114 VLT<br>B6 : Option de sécurité MCB 150 TTL<br>B7 : Option de sécurité MCB 151 HTL</td></tr>
<tr><td>Options C0</td><td>33-34</td><td>CX : Pas d'option<br>C4 : MCO 305, contrôleur de mouvement programmable</td></tr>
<tr><td>Options C1</td><td>35</td><td>X : Pas d'option<br>R : L'option de relais externe MCB 113<br>Z : Option OEM Modbus RTU MCA-140</td></tr>
<tr><td>Logiciel option C/options E1</td><td>36-37</td><td>XX : Contrôleur standard<br>10 : Contrôleur de synchronisation MCO 350<br>11 : Contrôleur de positionnement MCO 351</td></tr>
<tr><td>Options D</td><td>38-39</td><td>DX : Pas d'option<br>D0 : Secours 24 V CC MCB 107 ext.</td></tr>
</table>
</div>

**Tableau 7.2 Code type de commande, Options**

**AVIS!**

**Pour les puissances supérieures à 75 kW, consulter le Manuel de configuration du VLT**<sup>®</sup> **AutomationDrive FC 300 90-1 400 kW.**

### 7.1.2 Langue

Les variateurs de fréquence sont livrés automatiquement avec un ensemble de langues adapté à la région d'où provient la commande. Quatre ensembles régionaux de langues comprennent les langues suivantes :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Ensemble de langues 1</strong></th><th><strong>Ensemble de langues 2</strong></th><th><strong>Ensemble de langues 3</strong></th><th><strong>Ensemble de langues 4</strong></th></tr>
<tr><td>Anglais</td><td>Anglais</td><td>Anglais</td><td>Anglais</td></tr>
<tr><td>Allemand</td><td>Allemand</td><td>Allemand</td><td>Allemand</td></tr>
<tr><td>french</td><td>Chinois</td><td>Slovène</td><td>Espagnol</td></tr>
<tr><td>Danois</td><td>Coréen</td><td>Bulgare</td><td>Anglais américain</td></tr>
<tr><td>Néerlandais</td><td>Japonais</td><td>Serbe</td><td>Grec</td></tr>
<tr><td>Espagnol</td><td>Thaï</td><td>Roumain</td><td>Portugais brésilien</td></tr>
<tr><td>Suédois</td><td>Chinois traditionnel</td><td>Hongrois</td><td>Turc</td></tr>
<tr><td>Italien</td><td>Indonésien</td><td>Tchèque</td><td>Polonais</td></tr>
<tr><td>Finnois</td><td></td><td>Russe</td><td></td></tr>
</table>
</div>

**Tableau 7.3 Ensembles de langues**

Pour commander des variateurs de fréquence avec un autre ensemble de langues, contacter le bureau commercial local .

<span id="page-94"></span>

## 7.2 Références

### 7.2.1 Options et accessoires

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td></td><td><strong>Non tropicalisé</strong></td><td><strong>Tropicalisé</strong></td></tr>
<tr><td colspan="3"><strong>Matériel divers</strong></td></tr>
<tr><td>Kit du panneau VLT<sup>®</sup> avec protection de type A5</td><td>130B1028</td><td></td></tr>
<tr><td>Kit du panneau VLT<sup>®</sup> avec protection de type B1</td><td>130B1046</td><td></td></tr>
<tr><td>Kit du panneau VLT<sup>®</sup> avec protection de type B2</td><td>130B1047</td><td></td></tr>
<tr><td>Kit du panneau VLT<sup>®</sup> avec protection de type C1</td><td>130B1048</td><td></td></tr>
<tr><td>Kit du panneau VLT<sup>®</sup> avec protection de type C2</td><td>130B1049</td><td></td></tr>
<tr><td>Supports de fixation du VLT<sup>®</sup> pour protection de type A5</td><td>130B1080</td><td></td></tr>
<tr><td>Supports de fixation du VLT<sup>®</sup> pour protection de type B1</td><td>130B1081</td><td></td></tr>
<tr><td>Supports de fixation du VLT<sup>®</sup> pour protection de type B2</td><td>130B1082</td><td></td></tr>
<tr><td>Supports de fixation du VLT<sup>®</sup> pour protection de type C1</td><td>130B1083</td><td></td></tr>
<tr><td>Supports de fixation du VLT<sup>®</sup> pour protection de type C2</td><td>130B1084</td><td></td></tr>
<tr><td>Kit VLT<sup>®</sup> IP 21/Type 1, protection de type A1</td><td>130B1121</td><td></td></tr>
<tr><td>Kit VLT<sup>®</sup> IP 21/Type 1, protection de type A2</td><td>130B1122</td><td></td></tr>
<tr><td>Kit VLT<sup>®</sup> IP 21/Type 1, protection de type A3</td><td>130B1123</td><td></td></tr>
<tr><td>Kit supérieur VLT<sup>®</sup> IP 21/Type 1, protection de type A2</td><td>130B1132</td><td></td></tr>
<tr><td>Kit supérieur VLT<sup>®</sup> IP 21/Type 1, protection de type A3</td><td>130B1133</td><td></td></tr>
<tr><td>Plaque arrière VLT<sup>®</sup> IP55/Type12, protection de type A5</td><td>130B1098</td><td></td></tr>
<tr><td>Plaque arrière VLT<sup>®</sup> IP21/Type 1, IP55/Type 12, protection de type B1</td><td>130B3383</td><td></td></tr>
<tr><td>Plaque arrière VLT<sup>®</sup> IP21/Type 1, IP55/Type 12, protection de type B2</td><td>130B3397</td><td></td></tr>
<tr><td>Plaque arrière VLT<sup>®</sup> IP20/Type 1, protection de type B4</td><td>130B4172</td><td></td></tr>
<tr><td>Plaque arrière VLT<sup>®</sup> IP21/Type 1, IP55/Type 12, protection de type C1</td><td>130B3910</td><td></td></tr>
<tr><td>Plaque arrière VLT<sup>®</sup> IP21/Type 1, IP55/Type 12, protection de type C2</td><td>130B3911</td><td></td></tr>
<tr><td>Plaque arrière VLT<sup>®</sup> IP20/Type 1, protection de type C3</td><td>130B4170</td><td></td></tr>
<tr><td>Plaque arrière VLT<sup>®</sup> IP20/Type 1, protection de type C4</td><td>130B4171</td><td></td></tr>
<tr><td>Plaque arrière VLT<sup>®</sup> IP66/Type 4X, protection de type A5</td><td>130B3242</td><td></td></tr>
<tr><td>Plaque arrière en acier inoxydable VLT<sup>®</sup> IP66/Type 4X, protection de type B1</td><td>130B3434</td><td></td></tr>
<tr><td>Plaque arrière en acier inoxydable VLT<sup>®</sup> IP66/Type 4X, protection de type B2</td><td>130B3465</td><td></td></tr>
<tr><td>Plaque arrière en acier inoxydable VLT<sup>®</sup> IP66/Type 4X, protection de type C1</td><td>130B3468</td><td></td></tr>
<tr><td>Plaque arrière en acier inoxydable VLT<sup>®</sup> IP66/Type 4X, protection de type C2</td><td>130B3491</td><td></td></tr>
<tr><td>Connecteur SUB-D9 adaptateur Profibus VLT<sup>®</sup></td><td>130B1112</td><td></td></tr>
<tr><td>Kit de plaque écran Profibus pour IP20, protections de types A1, A2 et A3</td><td>130B0524</td><td></td></tr>
<tr><td>Bloc de raccordement pour la connexion CC sur protections de types A2/A3</td><td>130B1064</td><td></td></tr>
<tr><td>Bornes à vis VLT<sup>®</sup></td><td>130B1116</td><td></td></tr>
<tr><td>Extension USB VLT<sup>®</sup>, câble de 350 mm</td><td>130B1155</td><td></td></tr>
<tr><td>Extension USB VLT<sup>®</sup>, câble de 650 mm</td><td>130B1156</td><td></td></tr>
<tr><td>Châssis arrière VLT<sup>®</sup> A2 pour 1 résistance de freinage</td><td>175U0085</td><td></td></tr>
<tr><td>Châssis arrière VLT<sup>®</sup> A3 pour 1 résistance de freinage</td><td>175U0088</td><td></td></tr>
<tr><td>Châssis arrière VLT<sup>®</sup> A2 pour 2 résistances de freinage</td><td>175U0087</td><td></td></tr>
<tr><td>Châssis arrière VLT<sup>®</sup> A3 pour 2 résistances de freinage</td><td>175U0086</td><td></td></tr>
<tr><td colspan="3"><strong>Panneau de commande local</strong></td></tr>
<tr><td>Panneau de commande local numérique LCP 101 VLT<sup>®</sup></td><td>130B1124</td><td></td></tr>
<tr><td>Panneau de commande local graphique LCP 102 VLT<sup>®</sup></td><td>130B1107</td><td></td></tr>
<tr><td>Câble VLT<sup>®</sup> pour LCP 2, 3 m</td><td>175Z0929</td><td></td></tr>
<tr><td>Kit de montage du panneau VLT<sup>®</sup> pour tous les types de LCP</td><td>130B1170</td><td></td></tr>
<tr><td>Kit de montage du panneau VLT<sup>®</sup>, LCP graphique</td><td>130B1113</td><td></td></tr>
</table>
</div>

<span id="page-95"></span>

#### Commande

#### Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td></td><td><strong>Non tropicalisé</strong></td><td><strong>Tropicalisé</strong></td></tr>
<tr><td>Kit de montage du panneau VLT<sup>®</sup>, LCP numérique</td><td>130B1114</td><td></td></tr>
<tr><td>Kit de montage du LCP VLT<sup>®</sup>, sans LCP</td><td>130B1117</td><td></td></tr>
<tr><td>Couvercle aveugle du kit de montage du LCP VLT<sup>®</sup> IP55/66, 8 m</td><td>130B1129</td><td></td></tr>
<tr><td>Panneau de commande LCP 102 VLT<sup>®</sup>, graphique</td><td>130B1078</td><td></td></tr>
<tr><td>Couvercle aveugle VLT<sup>®</sup>, avec logo Danfoss, IP55/66</td><td>130B1077</td><td></td></tr>
<tr><td colspan="3"><strong>Options pour emplacement A</strong></td></tr>
<tr><td>VLT<sup>®</sup> Profibus DP V1 MCA 101</td><td>130B1100</td><td>130B1200</td></tr>
<tr><td>VLT<sup>®</sup> DeviceNet MCA 104</td><td>130B1102</td><td>130B1202</td></tr>
<tr><td>VLT<sup>®</sup> CAN Open MCA 105</td><td>130B1103</td><td>130B1205</td></tr>
<tr><td>Convertisseur VLT<sup>®</sup> PROFIBUS MCA 113</td><td>130B1245</td><td></td></tr>
<tr><td>Convertisseur VLT<sup>®</sup> PROFIBUS MCA 114</td><td></td><td>130B1246</td></tr>
<tr><td>VLT<sup>®</sup> PROFINET MCA 120</td><td>130B1135</td><td>130B1235</td></tr>
<tr><td>VLT<sup>®</sup> EtherNet/IP MCA 121</td><td>130B1119</td><td>130B1219</td></tr>
<tr><td>VLT<sup>®</sup> Modbus TCP MCA 122</td><td>130B1196</td><td>130B1296</td></tr>
<tr><td>POWERLINK</td><td>130B1489</td><td>130B1490</td></tr>
<tr><td>EtherCAT</td><td>130B5546</td><td>130B5646</td></tr>
<tr><td>VLT<sup>®</sup> DeviceNet MCA 104</td><td>130B1102</td><td>130B1202</td></tr>
<tr><td colspan="3"><strong>Options pour emplacement B</strong></td></tr>
<tr><td>E/S à usage général MCB 101 VLT<sup>®</sup></td><td>130B1125</td><td>130B1212</td></tr>
<tr><td>Entrée codeur VLT<sup>®</sup> MCB 102</td><td>130B1115</td><td>130B1203</td></tr>
<tr><td>Entrée résolveur VLT<sup>®</sup> MCB 103</td><td>130B1127</td><td>130B1227</td></tr>
<tr><td>Option relais VLT<sup>®</sup> MCB 105</td><td>130B1110</td><td>130B1210</td></tr>
<tr><td>E/S PLC de sécurité VLT<sup>®</sup> MCB 108</td><td>130B1120</td><td>130B1220</td></tr>
<tr><td>Carte thermistance PTC VLT<sup>®</sup> MCB 112</td><td></td><td>130B1137</td></tr>
<tr><td>Option de sécurité VLT<sup>®</sup> MCB 140</td><td>130B6443</td><td></td></tr>
<tr><td>Option de sécurité VLT<sup>®</sup> MCB 141</td><td>130B6447</td><td></td></tr>
<tr><td>Option de sécurité VLT<sup>®</sup> MCB 150</td><td></td><td>130B3280</td></tr>
<tr><td>Option de sécurité VLT<sup>®</sup> MCB 151</td><td></td><td>130B3290</td></tr>
<tr><td colspan="3"><strong>Kits de montage des options C</strong></td></tr>
<tr><td>Kit de montage VLT<sup>®</sup> pour option C, 40 mm, protections de types A2/A3</td><td>130B7530</td><td></td></tr>
<tr><td>Kit de montage VLT<sup>®</sup> pour option C, 60 mm, protections de types A2/A3</td><td>130B7531</td><td></td></tr>
<tr><td>Kit de montage VLT<sup>®</sup> pour option C, protection de type A5</td><td>130B7532</td><td></td></tr>
<tr><td>Kit de montage VLT<sup>®</sup> pour option C, protections de types B/C/D/E/F (sauf B3)</td><td>130B7533</td><td></td></tr>
<tr><td>Kit de montage VLT<sup>®</sup> pour option C, 40 mm, protection de type B3</td><td>130B1413</td><td></td></tr>
<tr><td>Kit de montage VLT<sup>®</sup> pour option C, 60 mm, protection de type B3</td><td>130B1414</td><td></td></tr>
<tr><td colspan="3"><strong>Options pour emplacement C</strong></td></tr>
<tr><td>Contrôleur de mouvement VLT<sup>®</sup> MCO 305</td><td>130B1134</td><td>130B1234</td></tr>
<tr><td>Contr. de synchronisation VLT<sup>®</sup> MCO 350</td><td>130B1152</td><td>130B1252</td></tr>
<tr><td>Contrôleur de position VLT<sup>®</sup> MCO 351</td><td>130B1153</td><td>120B1253</td></tr>
<tr><td>Contrôleur bobineuse centrale</td><td>130B1165</td><td>130B1166</td></tr>
<tr><td>Carte relais étendue VLT<sup>®</sup> MCB 113</td><td>130B1164</td><td>130B1264</td></tr>
<tr><td>Adaptateur de l'option C VLT<sup>®</sup> MCF 106</td><td></td><td>130B1230</td></tr>
<tr><td colspan="3"><strong>Option pour D</strong></td></tr>
<tr><td>Option d'alimentation 24 V CC VLT<sup>®</sup> MCB 107</td><td>130B1108</td><td>130B1208</td></tr>
<tr><td>VLT<sup>®</sup> EtherNet/IP MCA 121</td><td>175N2584</td><td></td></tr>
<tr><td>Kit de moniteur de courant de fuite VLT<sup>®</sup>, protections de types A2/A3</td><td>130B5645</td><td></td></tr>
<tr><td>Kit de moniteur de courant de fuite VLT<sup>®</sup>, protection de type B3</td><td>130B5764</td><td></td></tr>
<tr><td>Kit de moniteur de courant de fuite VLT<sup>®</sup>, protection de type B4</td><td>130B5765</td><td></td></tr>
<tr><td>Kit de moniteur de courant de fuite VLT<sup>®</sup>, protection de type C3</td><td>130B6226</td><td></td></tr>
</table>
</div>

<span id="page-96"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Commande</strong></th><th><strong>Manuel de configuration</strong></th></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td></td><td><strong>Non tropicalisé</strong></td><td><strong>Tropicalisé</strong></td></tr>
<tr><td>Kit de moniteur de courant de fuite VLT<sup>®</sup>, protection de type C4</td><td>130B5647</td><td></td></tr>
<tr><td colspan="3"><strong>Logiciel PC</strong></td></tr>
<tr><td>Outil de contrôle du mouvement VLT<sup>®</sup> MCT 10, 1 licence</td><td>130B1000</td><td></td></tr>
<tr><td>Outil de contrôle du mouvement VLT<sup>®</sup> MCT 10, 5 licences</td><td>130B1001</td><td></td></tr>
<tr><td>Outil de contrôle du mouvement VLT<sup>®</sup> MCT 10, 10 licences</td><td>130B1002</td><td></td></tr>
<tr><td>Outil de contrôle du mouvement VLT<sup>®</sup> MCT 10, 25 licences</td><td>130B1003</td><td></td></tr>
<tr><td>Outil de contrôle du mouvement VLT<sup>®</sup> MCT 10, 50 licences</td><td>130B1004</td><td></td></tr>
<tr><td>Outil de contrôle du mouvement VLT<sup>®</sup> MCT 10, 100 licences</td><td>130B1005</td><td></td></tr>
<tr><td>Outil de contrôle du mouvement VLT<sup>®</sup> MCT 10, &gt;100 licences</td><td>130B1006</td><td></td></tr>
<tr><td colspan="3">Il est possible de commander les options en tant qu'options incorporées en usine (voir les informations concernant les commandes au chapitre 7.1 Système de configuration du variateur).</td></tr>
</table>
</div>

**Tableau 7.4 Références des options et accessoires**

### 7.2.2 Pièces de rechange

Consulter l'atelier VLT ou le système de configuration pour connaître les pièces de rechange disponibles pour vos spécifi- [cations, VLTShop.danfoss.com.](http://VLTShop.danfoss.com)

### 7.2.3 Sacs d'accessoires

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th><strong>Référence</strong></th></tr>
<tr><td colspan="3"><strong>Sacs d'accessoires</strong></td></tr>
<tr><td>Sac d'accessoires A1</td><td>Sac d'accessoires, protection de type A1</td><td>130B1021</td></tr>
<tr><td>Sac d'accessoires A2/A3</td><td>Sac d'accessoires, protections de types A2/A3</td><td>130B1022</td></tr>
<tr><td>Sac d'accessoires A5</td><td>Sac d'accessoires, protection de type A5</td><td>130B1023</td></tr>
<tr><td>Sac d'accessoires A1–A5</td><td>Sac d'accessoires, protections de types A1-A5 Connecteur de frein et de répartition de charge</td><td>130B0633</td></tr>
<tr><td>Sac d'accessoires B1</td><td>Sac d'accessoires, protection de type B1</td><td>130B2060</td></tr>
<tr><td>Sac d'accessoires B2</td><td>Sac d'accessoires, protection de type B2</td><td>130B2061</td></tr>
<tr><td>Sac d’accessoires B3</td><td>Sac d'accessoires, protection de type B3</td><td>130B0980</td></tr>
<tr><td>Sac d’accessoires B4</td><td>Sac d'accessoires, protection de type B4, 18,5-22 kW</td><td>130B1300</td></tr>
<tr><td>Sac d’accessoires B4</td><td>Sac d'accessoires, protection de type B4, 30 kW</td><td>130B1301</td></tr>
<tr><td>Sac d'accessoires C1</td><td>Sac d'accessoires, protection de type C1</td><td>130B0046</td></tr>
<tr><td>Sac d'accessoires C2</td><td>Sac d'accessoires, protection de type C2</td><td>130B0047</td></tr>
<tr><td>Sac d'accessoires C3</td><td>Sac d'accessoires, protection de type C3</td><td>130B0981</td></tr>
<tr><td>Sac d'accessoires C4</td><td>Sac d'accessoires, protection de type C4, 55 kW</td><td>130B0982</td></tr>
<tr><td>Sac d'accessoires C4</td><td>Sac d'accessoires, protection de type C4, 75 kW</td><td>130B0983</td></tr>
</table>
</div>

**Tableau 7.5 Références des sacs d'accessoires**

<span id="page-97"></span>

### 7.2.4 VLT AutomationDrive FC 301

**T2,Freinage horizontal,cycle d'utilisation 10 %**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 301</strong></th><th colspan="8"><strong>Cycle d'utilisation de 10 % du freinage horizontal</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section du câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T2</td><td>0,25</td><td>368</td><td>415,9</td><td>410</td><td>0,100</td><td>175u3004</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,5</td></tr>
<tr><td>T2</td><td>0,37</td><td>248</td><td>280,7</td><td>300</td><td>0,100</td><td>175u3006</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,6</td></tr>
<tr><td>T2</td><td>0,55</td><td>166</td><td>188,7</td><td>200</td><td>0,100</td><td>175u3011</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,7</td></tr>
<tr><td>T2</td><td>0,75</td><td>121</td><td>138,4</td><td>145</td><td>0,100</td><td>175u3016</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,8</td></tr>
<tr><td>T2</td><td>1,1</td><td>81,0</td><td>92,0</td><td>100</td><td>0,100</td><td>175u3021</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,9</td></tr>
<tr><td>T2</td><td>1,5</td><td>58,5</td><td>66,5</td><td>70</td><td>0,200</td><td>175u3026</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>1,6</td></tr>
<tr><td>T2</td><td>2,2</td><td>40,2</td><td>44,6</td><td>48</td><td>0,200</td><td>175u3031</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>1,9</td></tr>
<tr><td>T2</td><td>3</td><td>29,1</td><td>32,3</td><td>35</td><td>0,300</td><td>175u3325</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>2,7</td></tr>
<tr><td>T2</td><td>3,7</td><td>22,5</td><td>25,9</td><td>27</td><td>0,360</td><td>175u3326</td><td>175u3477</td><td>175u3478</td><td>-</td><td>1,5</td><td>3,5</td></tr>
<tr><td>T2</td><td>5,5</td><td>17,7</td><td>19,7</td><td>18</td><td>0,570</td><td>175u3327</td><td>175u3442</td><td>175u3441</td><td>-</td><td>1,5</td><td>5,3</td></tr>
<tr><td>T2</td><td>7,5</td><td>12,6</td><td>14,3</td><td>13</td><td>0,680</td><td>175u3328</td><td>175u3059</td><td>175u3060</td><td>-</td><td>1,5</td><td>6,8</td></tr>
<tr><td>T2</td><td>11</td><td>8,7</td><td>9,7</td><td>9</td><td>1,130</td><td>175u3329</td><td>175u3068</td><td>175u3069</td><td>-</td><td>2,5</td><td>10,5</td></tr>
<tr><td>T2</td><td>15</td><td>5,3</td><td>7,5</td><td>5,7</td><td>1,400</td><td>175u3330</td><td>175u3073</td><td>175u3074</td><td>-</td><td>4</td><td>15</td></tr>
<tr><td>T2</td><td>18,5</td><td>5,1</td><td>6,0</td><td>5,7</td><td>1,700</td><td>175u3331</td><td>175u3483</td><td>175u3484</td><td>-</td><td>4</td><td>16</td></tr>
<tr><td>T2</td><td>22</td><td>3,2</td><td>5,0</td><td>3,5</td><td>2,200</td><td>175u3332</td><td>175u3080</td><td>175u3081</td><td>-</td><td>6</td><td>24</td></tr>
<tr><td>T2</td><td>30</td><td>3,0</td><td>3,7</td><td>3,5</td><td>2,800</td><td>175u3333</td><td>175u3448</td><td>175u3447</td><td>-</td><td>10</td><td>27</td></tr>
<tr><td>T2</td><td>37</td><td>2,4</td><td>3,0</td><td>2,8</td><td>3,200</td><td>175u3334</td><td>175u3086</td><td>175u3087</td><td>-</td><td>16</td><td>32</td></tr>
</table>
</div>

**Tableau 7.6 T2, Freinage horizontal, cycle d'utilisation 10 %**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 301</strong></th><th colspan="8"><strong>Freinage vertical, cycle d'utilisation 40 %</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section du câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T2</td><td>0,25</td><td>368</td><td>415,9</td><td>410</td><td>0,100</td><td>175u3004</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,5</td></tr>
<tr><td>T2</td><td>0,37</td><td>248</td><td>280,7</td><td>300</td><td>0,200</td><td>175u3096</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,8</td></tr>
<tr><td>T2</td><td>0,55</td><td>166</td><td>188,7</td><td>200</td><td>0,200</td><td>175u3008</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,9</td></tr>
<tr><td>T2</td><td>0,75</td><td>121</td><td>138,4</td><td>145</td><td>0,300</td><td>175u3300</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>1,3</td></tr>
<tr><td>T2</td><td>1,1</td><td>81,0</td><td>92,0</td><td>100</td><td>0,450</td><td>175u3301</td><td>175u3402</td><td>175u3401</td><td>-</td><td>1,5</td><td>2</td></tr>
<tr><td>T2</td><td>1,5</td><td>58,5</td><td>66,5</td><td>70</td><td>0,570</td><td>175u3302</td><td>175u3404</td><td>175u3403</td><td>-</td><td>1,5</td><td>2,7</td></tr>
<tr><td>T2</td><td>2,2</td><td>40,2</td><td>44,6</td><td>48</td><td>0,960</td><td>175u3303</td><td>175u3406</td><td>175u3405</td><td>-</td><td>1,5</td><td>4,2</td></tr>
<tr><td>T2</td><td>3</td><td>29,1</td><td>32,3</td><td>35</td><td>1,130</td><td>175u3304</td><td>175u3408</td><td>175u3407</td><td>-</td><td>1,5</td><td>5,4</td></tr>
<tr><td>T2</td><td>3,7</td><td>22,5</td><td>25,9</td><td>27</td><td>1,400</td><td>175u3305</td><td>175u3410</td><td>175u3409</td><td>-</td><td>1,5</td><td>6,8</td></tr>
<tr><td>T2</td><td>5,5</td><td>17,7</td><td>19,7</td><td>18</td><td>2,200</td><td>175u3306</td><td>175u3412</td><td>175u3411</td><td>-</td><td>1,5</td><td>10,4</td></tr>
<tr><td>T2</td><td>7,5</td><td>12,6</td><td>14,3</td><td>13</td><td>3,200</td><td>175u3307</td><td>175u3414</td><td>175u3413</td><td>-</td><td>2,5</td><td>14,7</td></tr>
<tr><td>T2</td><td>11</td><td>8,7</td><td>9,7</td><td>9</td><td>5,500</td><td>-</td><td>175u3176</td><td>175u3177</td><td>-</td><td>4</td><td>23</td></tr>
<tr><td>T2</td><td>15</td><td>5,3</td><td>7,5</td><td>5,7</td><td>6,000</td><td>-</td><td>-</td><td>-</td><td>175u3233</td><td>10</td><td>33</td></tr>
<tr><td>T2</td><td>18,5</td><td>5,1</td><td>6,0</td><td>5,7</td><td>8,000</td><td>-</td><td>-</td><td>-</td><td>175u3234</td><td>10</td><td>38</td></tr>
<tr><td>T2</td><td>22</td><td>3,2</td><td>5,0</td><td>3,5</td><td>9,000</td><td>-</td><td>-</td><td>-</td><td>175u3235</td><td>16</td><td>51</td></tr>
<tr><td>T2</td><td>30</td><td>3,0</td><td>3,7</td><td>3,5</td><td>14,000</td><td>-</td><td>-</td><td>-</td><td>175u3224</td><td>25</td><td>63</td></tr>
<tr><td>T2</td><td>37</td><td>2,4</td><td>3,0</td><td>2,8</td><td>17,000</td><td>-</td><td>-</td><td>-</td><td>175u3227</td><td>35</td><td>78</td></tr>
</table>
</div>

<span id="page-98"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 301</strong></th><th colspan="8"><strong>Cycle d'utilisation de 10 % du freinage horizontal</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section du câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T4</td><td>0,37</td><td>1000</td><td>1 121,4</td><td>1200</td><td>0,100</td><td>175u3000</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,3</td></tr>
<tr><td>T4</td><td>0,55</td><td>620</td><td>749,8</td><td>850</td><td>0,100</td><td>175u3001</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,4</td></tr>
<tr><td>T4</td><td>0,75</td><td>485</td><td>547,6</td><td>630</td><td>0,100</td><td>175u3002</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,4</td></tr>
<tr><td>T4</td><td>1,1</td><td>329</td><td>365,3</td><td>410</td><td>0,100</td><td>175u3004</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,5</td></tr>
<tr><td>T4</td><td>1,5</td><td>240</td><td>263,0</td><td>270</td><td>0,200</td><td>175u3007</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,8</td></tr>
<tr><td>T4</td><td>2,2</td><td>161</td><td>176,5</td><td>200</td><td>0,200</td><td>175u3008</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,9</td></tr>
<tr><td>T4</td><td>3</td><td>117</td><td>127,9</td><td>145</td><td>0,300</td><td>175u3300</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>1,3</td></tr>
<tr><td>T4</td><td>4</td><td>86,9</td><td>94,6</td><td>110</td><td>0,450</td><td>175u3335</td><td>175u3450</td><td>175u3449</td><td>-</td><td>1,5</td><td>1,9</td></tr>
<tr><td>T4</td><td>5,5</td><td>62,5</td><td>68,2</td><td>80</td><td>0,570</td><td>175u3336</td><td>175u3452</td><td>175u3451</td><td>-</td><td>1,5</td><td>2,5</td></tr>
<tr><td>T4</td><td>7,5</td><td>45,3</td><td>49,6</td><td>56</td><td>0,680</td><td>175u3337</td><td>175u3027</td><td>175u3028</td><td>-</td><td>1,5</td><td>3,3</td></tr>
<tr><td>T4</td><td>11</td><td>34,9</td><td>38,0</td><td>38</td><td>1,130</td><td>175u3338</td><td>175u3034</td><td>175u3035</td><td>-</td><td>1,5</td><td>5,2</td></tr>
<tr><td>T4</td><td>15</td><td>25,3</td><td>27,7</td><td>28</td><td>1,400</td><td>175u3339</td><td>175u3039</td><td>175u3040</td><td>-</td><td>1,5</td><td>6,7</td></tr>
<tr><td>T4</td><td>18,5</td><td>20,3</td><td>22,3</td><td>22</td><td>1,700</td><td>175u3340</td><td>175u3047</td><td>175u3048</td><td>-</td><td>1,5</td><td>8,3</td></tr>
<tr><td>T4</td><td>22</td><td>16,9</td><td>18,7</td><td>19</td><td>2,200</td><td>175u3357</td><td>175u3049</td><td>175u3050</td><td>-</td><td>1,5</td><td>10,1</td></tr>
<tr><td>T4</td><td>30</td><td>13,2</td><td>14,5</td><td>14</td><td>2,800</td><td>175u3341</td><td>175u3055</td><td>175u3056</td><td>-</td><td>2,5</td><td>13,3</td></tr>
<tr><td>T4</td><td>37</td><td>10,6</td><td>11,7</td><td>12</td><td>3,200</td><td>175u3359</td><td>175u3061</td><td>175u3062</td><td>-</td><td>2,5</td><td>15,3</td></tr>
<tr><td>T4</td><td>45</td><td>8,7</td><td>9,6</td><td>9,5</td><td>4,200</td><td>-</td><td>175u3065</td><td>175u3066</td><td>-</td><td>4</td><td>20</td></tr>
<tr><td>T4</td><td>55</td><td>6,6</td><td>7,8</td><td>7,0</td><td>5,500</td><td>-</td><td>175u3070</td><td>175u3071</td><td>-</td><td>6</td><td>26</td></tr>
<tr><td>T4</td><td>75</td><td>4,2</td><td>5,7</td><td>5,5</td><td>7,000</td><td>-</td><td>-</td><td>-</td><td>175u3231</td><td>10</td><td>36</td></tr>
</table>
</div>

**Tableau 7.8 T4, Freinage horizontal, cycle d'utilisation 10 %**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 301</strong></th><th colspan="8"><strong>Freinage vertical, cycle d'utilisation 40 %</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section du câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T4</td><td>0,37</td><td>1000</td><td>1 121,4</td><td>1200</td><td>0,200</td><td>175u3101</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,4</td></tr>
<tr><td>T4</td><td>0,55</td><td>620</td><td>749,8</td><td>850</td><td>0,200</td><td>175u3308</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,5</td></tr>
<tr><td>T4</td><td>0,75</td><td>485</td><td>547,6</td><td>630</td><td>0,300</td><td>175u3309</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,7</td></tr>
<tr><td>T4</td><td>1,1</td><td>329</td><td>365,3</td><td>410</td><td>0,450</td><td>175u3310</td><td>175u3416</td><td>175u3415</td><td>-</td><td>1,5</td><td>1</td></tr>
<tr><td>T4</td><td>1,5</td><td>240</td><td>263,0</td><td>270</td><td>0,570</td><td>175u3311</td><td>175u3418</td><td>175u3417</td><td>-</td><td>1,5</td><td>1,4</td></tr>
<tr><td>T4</td><td>2,2</td><td>161</td><td>176,5</td><td>200</td><td>0,960</td><td>175u3312</td><td>175u3420</td><td>175u3419</td><td>-</td><td>1,5</td><td>2,1</td></tr>
<tr><td>T4</td><td>3</td><td>117</td><td>127,9</td><td>145</td><td>1,130</td><td>175u3313</td><td>175u3422</td><td>175u3421</td><td>-</td><td>1,5</td><td>2,7</td></tr>
<tr><td>T4</td><td>4</td><td>86,9</td><td>94,6</td><td>110</td><td>1,700</td><td>175u3314</td><td>175u3424</td><td>175u3423</td><td>-</td><td>1,5</td><td>3,7</td></tr>
<tr><td>T4</td><td>5,5</td><td>62,5</td><td>68,2</td><td>80</td><td>2,200</td><td>175u3315</td><td>175u3138</td><td>175u3139</td><td>-</td><td>1,5</td><td>5</td></tr>
<tr><td>T4</td><td>7,5</td><td>45,3</td><td>49,6</td><td>56</td><td>3,200</td><td>175u3316</td><td>175u3428</td><td>175u3427</td><td>-</td><td>1,5</td><td>7,1</td></tr>
<tr><td>T4</td><td>11</td><td>34,9</td><td>38,0</td><td>38</td><td>5,000</td><td>-</td><td>-</td><td>-</td><td>175u3236</td><td>1,5</td><td>11,5</td></tr>
<tr><td>T4</td><td>15</td><td>25,3</td><td>27,7</td><td>28</td><td>6,000</td><td>-</td><td>-</td><td>-</td><td>175u3237</td><td>2,5</td><td>14,7</td></tr>
<tr><td>T4</td><td>18,5</td><td>20,3</td><td>22,3</td><td>22</td><td>8,000</td><td>-</td><td>-</td><td>-</td><td>175u3238</td><td>4</td><td>19</td></tr>
<tr><td>T4</td><td>22</td><td>16,9</td><td>18,7</td><td>19</td><td>10,000</td><td>-</td><td>-</td><td>-</td><td>175u3203</td><td>4</td><td>23</td></tr>
<tr><td>T4</td><td>30</td><td>13,2</td><td>14,5</td><td>14</td><td>14,000</td><td>-</td><td>-</td><td>-</td><td>175u3206</td><td>10</td><td>32</td></tr>
<tr><td>T4</td><td>37</td><td>10,6</td><td>11,7</td><td>12</td><td>17,000</td><td>-</td><td>-</td><td>-</td><td>175u3210</td><td>10</td><td>38</td></tr>
<tr><td>T4</td><td>45</td><td>8,7</td><td>9,6</td><td>9,5</td><td>21,000</td><td>-</td><td>-</td><td>-</td><td>175u3213</td><td>16</td><td>47</td></tr>
<tr><td>T4</td><td>55</td><td>6,6</td><td>7,8</td><td>7,0</td><td>26,000</td><td>-</td><td>-</td><td>-</td><td>175u3216</td><td>25</td><td>61</td></tr>
<tr><td>T4</td><td>75</td><td>4,2</td><td>5,7</td><td>5,5</td><td>36,000</td><td>-</td><td>-</td><td>-</td><td>175u3219</td><td>35</td><td>81</td></tr>
</table>
</div>

<span id="page-99"></span>

### 7.2.5 Résistances de freinage pour FC 302

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 302</strong></th><th colspan="8"><strong>Cycle d'utilisation de 10 % du freinage horizontal</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section de câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T2</td><td>0,25</td><td>380</td><td>475,3</td><td>410</td><td>0,100</td><td>175u3004</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,5</td></tr>
<tr><td>T2</td><td>0,37</td><td>275</td><td>320,8</td><td>300</td><td>0,100</td><td>175u3006</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,6</td></tr>
<tr><td>T2</td><td>0,55</td><td>188</td><td>215,7</td><td>200</td><td>0,100</td><td>175u3011</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,7</td></tr>
<tr><td>T2</td><td>0,75</td><td>130</td><td>158,1</td><td>145</td><td>0,100</td><td>175u3016</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,8</td></tr>
<tr><td>T2</td><td>1,1</td><td>81,0</td><td>105,1</td><td>100</td><td>0,100</td><td>175u3021</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,9</td></tr>
<tr><td>T2</td><td>1,5</td><td>58,5</td><td>76,0</td><td>70</td><td>0,200</td><td>175u3026</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>1,6</td></tr>
<tr><td>T2</td><td>2,2</td><td>45,0</td><td>51,0</td><td>48</td><td>0,200</td><td>175u3031</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>1,9</td></tr>
<tr><td>T2</td><td>3</td><td>31,5</td><td>37,0</td><td>35</td><td>0,300</td><td>175u3325</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>2,7</td></tr>
<tr><td>T2</td><td>3,7</td><td>22,5</td><td>29,7</td><td>27</td><td>0,360</td><td>175u3326</td><td>175u3477</td><td>175u3478</td><td>-</td><td>1,5</td><td>3,5</td></tr>
<tr><td>T2</td><td>5,5</td><td>17,7</td><td>19,7</td><td>18</td><td>0,570</td><td>175u3327</td><td>175u3442</td><td>175u3441</td><td>-</td><td>1,5</td><td>5,3</td></tr>
<tr><td>T2</td><td>7,5</td><td>12,6</td><td>14,3</td><td>13,0</td><td>0,680</td><td>175u3328</td><td>175u3059</td><td>175u3060</td><td>-</td><td>1,5</td><td>6,8</td></tr>
<tr><td>T2</td><td>11</td><td>8,7</td><td>9,7</td><td>9,0</td><td>1,130</td><td>175u3329</td><td>175u3068</td><td>175u3069</td><td>-</td><td>2,5</td><td>10,5</td></tr>
<tr><td>T2</td><td>15</td><td>5,3</td><td>7,5</td><td>5,7</td><td>1,400</td><td>175u3330</td><td>175u3073</td><td>175u3074</td><td>-</td><td>4</td><td>14,7</td></tr>
<tr><td>T2</td><td>18,5</td><td>5,1</td><td>6,0</td><td>5,7</td><td>1,700</td><td>175u3331</td><td>175u3483</td><td>175u3484</td><td>-</td><td>4</td><td>16</td></tr>
<tr><td>T2</td><td>22</td><td>3,2</td><td>5,0</td><td>3,5</td><td>2,200</td><td>175u3332</td><td>175u3080</td><td>175u3081</td><td>-</td><td>6</td><td>24</td></tr>
<tr><td>T2</td><td>30</td><td>3,0</td><td>3,7</td><td>3,5</td><td>2,800</td><td>175u3333</td><td>175u3448</td><td>175u3447</td><td>-</td><td>10</td><td>27</td></tr>
<tr><td>T2</td><td>37</td><td>2,4</td><td>3,0</td><td>2,8</td><td>3,200</td><td>175u3334</td><td>175u3086</td><td>175u3087</td><td>-</td><td>16</td><td>32</td></tr>
</table>
</div>

**Tableau 7.10 T2, Freinage horizontal, cycle d'utilisation 10 %**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 302</strong></th><th colspan="8"><strong>Freinage vertical, cycle d'utilisation 40 %</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section du câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T2</td><td>0,25</td><td>380</td><td>475,3</td><td>410</td><td>0,100</td><td>175u3004</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,5</td></tr>
<tr><td>T2</td><td>0,37</td><td>275</td><td>320,8</td><td>300</td><td>0,200</td><td>175u3096</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,8</td></tr>
<tr><td>T2</td><td>0,55</td><td>188</td><td>215,7</td><td>200</td><td>0,200</td><td>175u3008</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,9</td></tr>
<tr><td>T2</td><td>0,75</td><td>130</td><td>158,1</td><td>145</td><td>0,300</td><td>175u3300</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>1,3</td></tr>
<tr><td>T2</td><td>1,1</td><td>81,0</td><td>105,1</td><td>100</td><td>0,450</td><td>175u3301</td><td>175u3402</td><td>175u3401</td><td>-</td><td>1,5</td><td>2</td></tr>
<tr><td>T2</td><td>1,5</td><td>58,5</td><td>76,0</td><td>70</td><td>0,570</td><td>175u3302</td><td>175u3404</td><td>175u3403</td><td>-</td><td>1,5</td><td>2,7</td></tr>
<tr><td>T2</td><td>2,2</td><td>45,0</td><td>51,0</td><td>48</td><td>0,960</td><td>175u3303</td><td>175u3406</td><td>175u3405</td><td>-</td><td>1,5</td><td>4,2</td></tr>
<tr><td>T2</td><td>3</td><td>31,5</td><td>37,0</td><td>35</td><td>1,130</td><td>175u3304</td><td>175u3408</td><td>175u3407</td><td>-</td><td>1,5</td><td>5,4</td></tr>
<tr><td>T2</td><td>3,7</td><td>22,5</td><td>29,7</td><td>27</td><td>1,400</td><td>175u3305</td><td>175u3410</td><td>175u3409</td><td>-</td><td>1,5</td><td>6,8</td></tr>
<tr><td>T2</td><td>5,5</td><td>17,7</td><td>19,7</td><td>18</td><td>2,200</td><td>175u3306</td><td>175u3412</td><td>175u3411</td><td>-</td><td>1,5</td><td>10,4</td></tr>
<tr><td>T2</td><td>7,5</td><td>12,6</td><td>14,3</td><td>13,0</td><td>3,200</td><td>175u3307</td><td>175u3414</td><td>175u3413</td><td>-</td><td>2,5</td><td>14,7</td></tr>
<tr><td>T2</td><td>11</td><td>8,7</td><td>9,7</td><td>9,0</td><td>5,500</td><td>-</td><td>175u3176</td><td>175u3177</td><td>-</td><td>4</td><td>23</td></tr>
<tr><td>T2</td><td>15</td><td>5,3</td><td>7,5</td><td>5,7</td><td>6,000</td><td>-</td><td>-</td><td>-</td><td>175u3233</td><td>10</td><td>33</td></tr>
<tr><td>T2</td><td>18,5</td><td>5,1</td><td>6,0</td><td>5,7</td><td>8,000</td><td>-</td><td>-</td><td>-</td><td>175u3234</td><td>10</td><td>38</td></tr>
<tr><td>T2</td><td>22</td><td>3,2</td><td>5,0</td><td>3,5</td><td>9,000</td><td>-</td><td>-</td><td>-</td><td>175u3235</td><td>16</td><td>51</td></tr>
<tr><td>T2</td><td>30</td><td>3,0</td><td>3,7</td><td>3,5</td><td>14,000</td><td>-</td><td>-</td><td>-</td><td>175u3224</td><td>25</td><td>63</td></tr>
<tr><td>T2</td><td>37</td><td>2,4</td><td>3,0</td><td>2,8</td><td>17,000</td><td>-</td><td>-</td><td>-</td><td>175u3227</td><td>35</td><td>78</td></tr>
</table>
</div>

<span id="page-100"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 302</strong></th><th colspan="8"><strong>Cycle d'utilisation de 10 % du freinage horizontal</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section du câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T5</td><td>0,37</td><td>1000</td><td>1 389,2</td><td>1200</td><td>0,100</td><td>175u3000</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,3</td></tr>
<tr><td>T5</td><td>0,55</td><td>620</td><td>928,8</td><td>850</td><td>0,100</td><td>175u3001</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,4</td></tr>
<tr><td>T5</td><td>0,75</td><td>558</td><td>678,3</td><td>630</td><td>0,100</td><td>175u3002</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,4</td></tr>
<tr><td>T5</td><td>1,1</td><td>382</td><td>452,5</td><td>410</td><td>0,100</td><td>175u3004</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,5</td></tr>
<tr><td>T5</td><td>1,5</td><td>260</td><td>325,9</td><td>270</td><td>0,200</td><td>175u3007</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,8</td></tr>
<tr><td>T5</td><td>2,2</td><td>189</td><td>218,6</td><td>200</td><td>0,200</td><td>175u3008</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,9</td></tr>
<tr><td>T5</td><td>3</td><td>135</td><td>158,5</td><td>145</td><td>0,300</td><td>175u3300</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>1,3</td></tr>
<tr><td>T5</td><td>4</td><td>99,0</td><td>117,2</td><td>110</td><td>0,450</td><td>175u3335</td><td>175u3450</td><td>175u3449</td><td>-</td><td>1,5</td><td>1,9</td></tr>
<tr><td>T5</td><td>5,5</td><td>72,0</td><td>84,4</td><td>80</td><td>0,570</td><td>175u3336</td><td>175u3452</td><td>175u3451</td><td>-</td><td>1,5</td><td>2,5</td></tr>
<tr><td>T5</td><td>7,5</td><td>50,0</td><td>61,4</td><td>56</td><td>0,680</td><td>175u3337</td><td>175u3027</td><td>175u3028</td><td>-</td><td>1,5</td><td>3,3</td></tr>
<tr><td>T5</td><td>11</td><td>36,0</td><td>41,2</td><td>38</td><td>1,130</td><td>175u3338</td><td>175u3034</td><td>175u3035</td><td>-</td><td>1,5</td><td>5,2</td></tr>
<tr><td>T5</td><td>15</td><td>27,0</td><td>30,0</td><td>28</td><td>1,400</td><td>175u3339</td><td>175u3039</td><td>175u3040</td><td>-</td><td>1,5</td><td>6,7</td></tr>
<tr><td>T5</td><td>18,5</td><td>20,3</td><td>24,2</td><td>22</td><td>1,700</td><td>175u3340</td><td>175u3047</td><td>175u3048</td><td>-</td><td>1,5</td><td>8,3</td></tr>
<tr><td>T5</td><td>22</td><td>18,0</td><td>20,3</td><td>19</td><td>2,200</td><td>175u3357</td><td>175u3049</td><td>175u3050</td><td>-</td><td>1,5</td><td>10,1</td></tr>
<tr><td>T5</td><td>30</td><td>13,4</td><td>15,8</td><td>14</td><td>2,800</td><td>175u3341</td><td>175u3055</td><td>175u3056</td><td>-</td><td>2,5</td><td>13,3</td></tr>
<tr><td>T5</td><td>37</td><td>10,8</td><td>12,7</td><td>12</td><td>3,200</td><td>175u3359</td><td>175u3061</td><td>175u3062</td><td>-</td><td>2,5</td><td>15,3</td></tr>
<tr><td>T5</td><td>45</td><td>8,8</td><td>10,4</td><td>9,5</td><td>4,200</td><td>-</td><td>175u3065</td><td>175u3066</td><td>-</td><td>4</td><td>20</td></tr>
<tr><td>T5</td><td>55</td><td>6,5</td><td>8,5</td><td>7,0</td><td>5,500</td><td>-</td><td>175u3070</td><td>175u3071</td><td>-</td><td>6</td><td>26</td></tr>
<tr><td>T5</td><td>75</td><td>4,2</td><td>6,2</td><td>5,5</td><td>7,000</td><td>-</td><td>-</td><td>-</td><td>175u3231</td><td>10</td><td>36</td></tr>
</table>
</div>

**Tableau 7.12 T5, Freinage horizontal, cycle d'utilisation 10 %**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 302</strong></th><th colspan="8"><strong>Freinage vertical, cycle d'utilisation 40 %</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section du câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T5</td><td>0,37</td><td>1000</td><td>1 389,2</td><td>1200</td><td>0,200</td><td>175u3101</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,4</td></tr>
<tr><td>T5</td><td>0,55</td><td>620</td><td>928,8</td><td>850</td><td>0,200</td><td>175u3308</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,5</td></tr>
<tr><td>T5</td><td>0,75</td><td>558</td><td>678,3</td><td>630</td><td>0,300</td><td>175u3309</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,7</td></tr>
<tr><td>T5</td><td>1,1</td><td>382</td><td>452,5</td><td>410</td><td>0,450</td><td>175u3310</td><td>175u3416</td><td>175u3415</td><td>-</td><td>1,5</td><td>1</td></tr>
<tr><td>T5</td><td>1,5</td><td>260</td><td>325,9</td><td>270</td><td>0,570</td><td>175u3311</td><td>175u3418</td><td>175u3417</td><td>-</td><td>1,5</td><td>1,4</td></tr>
<tr><td>T5</td><td>2,2</td><td>189</td><td>218,6</td><td>200</td><td>0,960</td><td>175u3312</td><td>175u3420</td><td>175u3419</td><td>-</td><td>1,5</td><td>2,1</td></tr>
<tr><td>T5</td><td>3</td><td>135</td><td>158,5</td><td>145</td><td>1,130</td><td>175u3313</td><td>175u3422</td><td>175u3421</td><td>-</td><td>1,5</td><td>2,7</td></tr>
<tr><td>T5</td><td>4</td><td>99,0</td><td>117,2</td><td>110</td><td>1,700</td><td>175u3314</td><td>175u3424</td><td>175u3423</td><td>-</td><td>1,5</td><td>3,7</td></tr>
<tr><td>T5</td><td>5,5</td><td>72,0</td><td>84,4</td><td>80</td><td>2,200</td><td>175u3315</td><td>175u3138</td><td>175u3139</td><td>-</td><td>1,5</td><td>5</td></tr>
<tr><td>T5</td><td>7,5</td><td>50,0</td><td>61,4</td><td>56</td><td>3,200</td><td>175u3316</td><td>175u3428</td><td>175u3427</td><td>-</td><td>1,5</td><td>7,1</td></tr>
<tr><td>T5</td><td>11</td><td>36,0</td><td>41,2</td><td>38</td><td>5,000</td><td>-</td><td>-</td><td>-</td><td>175u3236</td><td>1,5</td><td>11,5</td></tr>
<tr><td>T5</td><td>15</td><td>27,0</td><td>30,0</td><td>28</td><td>6,000</td><td>-</td><td>-</td><td>-</td><td>175u3237</td><td>2,5</td><td>14,7</td></tr>
<tr><td>T5</td><td>18,5</td><td>20,3</td><td>24,2</td><td>22</td><td>8,000</td><td>-</td><td>-</td><td>-</td><td>175u3238</td><td>4</td><td>19</td></tr>
<tr><td>T5</td><td>22</td><td>18,0</td><td>20,3</td><td>19</td><td>10,000</td><td>-</td><td>-</td><td>-</td><td>175u3203</td><td>4</td><td>23</td></tr>
<tr><td>T5</td><td>30</td><td>13,4</td><td>15,8</td><td>14</td><td>14,000</td><td>-</td><td>-</td><td>-</td><td>175u3206</td><td>10</td><td>32</td></tr>
<tr><td>T5</td><td>37</td><td>10,8</td><td>12,7</td><td>12</td><td>17,000</td><td>-</td><td>-</td><td>-</td><td>175u3210</td><td>10</td><td>38</td></tr>
<tr><td>T5</td><td>45</td><td>8,8</td><td>10,4</td><td>9,5</td><td>21,000</td><td>-</td><td>-</td><td>-</td><td>175u3213</td><td>16</td><td>47</td></tr>
<tr><td>T5</td><td>55</td><td>6,5</td><td>8,5</td><td>7,0</td><td>26,000</td><td>-</td><td>-</td><td>-</td><td>175u3216</td><td>25</td><td>61</td></tr>
<tr><td>T5</td><td>75</td><td>4,2</td><td>6,2</td><td>5,5</td><td>36,000</td><td>-</td><td>-</td><td>-</td><td>175u3219</td><td>35</td><td>81</td></tr>
</table>
</div>

<span id="page-101"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 302</strong></th><th colspan="8"><strong>Cycle d'utilisation de 10 % du freinage horizontal</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section du câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T6</td><td>0,75</td><td>620</td><td>914,2</td><td>850</td><td>0,100</td><td>175u3001</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,4</td></tr>
<tr><td>T6</td><td>1,1</td><td>550</td><td>611,3</td><td>570</td><td>0,100</td><td>175u3003</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,4</td></tr>
<tr><td>T6</td><td>1,5</td><td>380</td><td>441,9</td><td>415</td><td>0,200</td><td>175u3005</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,7</td></tr>
<tr><td>T6</td><td>2,2</td><td>260</td><td>296,4</td><td>270</td><td>0,200</td><td>175u3007</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>0,8</td></tr>
<tr><td>T6</td><td>3</td><td>189</td><td>214,8</td><td>200</td><td>0,300</td><td>175u3342</td><td>-</td><td>-</td><td>-</td><td>1,5</td><td>1,1</td></tr>
<tr><td>T6</td><td>4</td><td>135</td><td>159,2</td><td>145</td><td>0,450</td><td>175u3343</td><td>175u3012</td><td>175u3013</td><td>-</td><td>1,5</td><td>1,7</td></tr>
<tr><td>T6</td><td>5,5</td><td>99,0</td><td>114,5</td><td>100</td><td>0,570</td><td>175u3344</td><td>175u3136</td><td>175u3137</td><td>-</td><td>1,5</td><td>2,3</td></tr>
<tr><td>T6</td><td>7,5</td><td>69,0</td><td>83,2</td><td>72</td><td>0,680</td><td>175u3345</td><td>175u3456</td><td>175u3455</td><td>-</td><td>1,5</td><td>2,9</td></tr>
<tr><td>T6</td><td>11</td><td>48,6</td><td>56,1</td><td>52</td><td>1,130</td><td>175u3346</td><td>175u3458</td><td>175u3457</td><td>-</td><td>1,5</td><td>4,4</td></tr>
<tr><td>T6</td><td>15</td><td>35,1</td><td>40,8</td><td>38</td><td>1,400</td><td>175u3347</td><td>175u3460</td><td>175u3459</td><td>-</td><td>1,5</td><td>5,7</td></tr>
<tr><td>T6</td><td>18,5</td><td>27,0</td><td>32,9</td><td>31</td><td>1,700</td><td>175u3348</td><td>175u3037</td><td>175u3038</td><td>-</td><td>1,5</td><td>7</td></tr>
<tr><td>T6</td><td>22</td><td>22,5</td><td>27,6</td><td>27</td><td>2,200</td><td>175u3349</td><td>175u3043</td><td>175u3044</td><td>-</td><td>1,5</td><td>8,5</td></tr>
<tr><td>T6</td><td>30</td><td>17,1</td><td>21,4</td><td>19</td><td>2,800</td><td>175u3350</td><td>175u3462</td><td>175u3461</td><td>-</td><td>2,5</td><td>11,4</td></tr>
<tr><td>T6</td><td>37</td><td>13,5</td><td>17,3</td><td>14</td><td>3,200</td><td>175u3358</td><td>175u3464</td><td>175u3463</td><td>-</td><td>2,5</td><td>14,2</td></tr>
<tr><td>T6</td><td>45</td><td>10,8</td><td>14,2</td><td>13,5</td><td>4,200</td><td>-</td><td>175u3057</td><td>175u3058</td><td>-</td><td>4</td><td>17</td></tr>
<tr><td>T6</td><td>55</td><td>8,8</td><td>11,6</td><td>11</td><td>5,500</td><td>-</td><td>175u3063</td><td>175u3064</td><td>-</td><td>6</td><td>21</td></tr>
<tr><td>T6</td><td>75</td><td>6,6</td><td>8,4</td><td>7,0</td><td>7,000</td><td>-</td><td>-</td><td>-</td><td>175u3245</td><td>10</td><td>32</td></tr>
</table>
</div>

**Tableau 7.14 T6, Freinage horizontal, cycle d'utilisation 10 %**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 302</strong></th><th colspan="8"><strong>Freinage vertical, cycle d'utilisation 40 %</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section du câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T6</td><td>0,75</td><td>620</td><td>914,2</td><td>850</td><td>0,280</td><td>175u3317</td><td>175u3104</td><td>175u3105</td><td>-</td><td>1,5</td><td>0,6</td></tr>
<tr><td>T6</td><td>1,1</td><td>550</td><td>611,3</td><td>570</td><td>0,450</td><td>175u3318</td><td>175u3430</td><td>175u3429</td><td>-</td><td>1,5</td><td>0,9</td></tr>
<tr><td>T6</td><td>1,5</td><td>380</td><td>441,9</td><td>415</td><td>0,570</td><td>175u3319</td><td>175u3432</td><td>175u3431</td><td>-</td><td>1,5</td><td>1,1</td></tr>
<tr><td>T6</td><td>2,2</td><td>260</td><td>296,4</td><td>270</td><td>0,960</td><td>175u3320</td><td>175u3434</td><td>175u3433</td><td>-</td><td>1,5</td><td>1,8</td></tr>
<tr><td>T6</td><td>3</td><td>189</td><td>214,8</td><td>200</td><td>1,130</td><td>175u3321</td><td>175u3436</td><td>175u3435</td><td>-</td><td>1,5</td><td>2,3</td></tr>
<tr><td>T6</td><td>4</td><td>135</td><td>159,2</td><td>145</td><td>1,700</td><td>175u3322</td><td>175u3126</td><td>175u3127</td><td>-</td><td>1,5</td><td>3,3</td></tr>
<tr><td>T6</td><td>5,5</td><td>99,0</td><td>114,5</td><td>100</td><td>2,200</td><td>175u3323</td><td>175u3438</td><td>175u3437</td><td>-</td><td>1,5</td><td>4,4</td></tr>
<tr><td>T6</td><td>7,5</td><td>69,0</td><td>83,2</td><td>72</td><td>3,200</td><td>175u3324</td><td>175u3440</td><td>175u3439</td><td>-</td><td>1,5</td><td>6,3</td></tr>
<tr><td>T6</td><td>11</td><td>48,6</td><td>56,1</td><td>52</td><td>5,500</td><td>-</td><td>175u3148</td><td>175u3149</td><td>-</td><td>1,5</td><td>9,7</td></tr>
<tr><td>T6</td><td>15</td><td>35,1</td><td>40,8</td><td>38</td><td>6,000</td><td>-</td><td>-</td><td>-</td><td>175u3239</td><td>2,5</td><td>12,6</td></tr>
<tr><td>T6</td><td>18,5</td><td>27,0</td><td>32,9</td><td>31</td><td>8,000</td><td>-</td><td>-</td><td>-</td><td>175u3240</td><td>4</td><td>16</td></tr>
<tr><td>T6</td><td>22</td><td>22,5</td><td>27,6</td><td>27</td><td>10,000</td><td>-</td><td>-</td><td>-</td><td>175u3200</td><td>4</td><td>19</td></tr>
<tr><td>T6</td><td>30</td><td>17,1</td><td>21,4</td><td>19</td><td>14,000</td><td>-</td><td>-</td><td>-</td><td>175u3204</td><td>10</td><td>27</td></tr>
<tr><td>T6</td><td>37</td><td>13,5</td><td>17,3</td><td>14</td><td>17,000</td><td>-</td><td>-</td><td>-</td><td>175u3207</td><td>10</td><td>35</td></tr>
<tr><td>T6</td><td>45</td><td>10,8</td><td>14,2</td><td>13,5</td><td>21,000</td><td>-</td><td>-</td><td>-</td><td>175u3208</td><td>16</td><td>40</td></tr>
<tr><td>T6</td><td>55</td><td>8,8</td><td>11,6</td><td>11</td><td>26,000</td><td>-</td><td>-</td><td>-</td><td>175u3211</td><td>25</td><td>49</td></tr>
<tr><td>T6</td><td>75</td><td>6,6</td><td>8,4</td><td>7,0</td><td>30,000</td><td>-</td><td>-</td><td>-</td><td>175u3241</td><td>35</td><td>66</td></tr>
</table>
</div>

<span id="page-102"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="4"><strong>FC 302</strong></th><th colspan="8"><strong>Freinage vertical, cycle d'utilisation 40 %</strong></th></tr>
<tr><td rowspan="2" colspan="4"><strong>Données du variateur de fréquence</strong></td><td colspan="6"><strong>Données de la résistance de freinage</strong></td><td colspan="2"><strong>Installation</strong></td></tr>
<tr><td rowspan="2"><strong>Rrec [</strong>Ω<strong>]</strong></td><td rowspan="2"><strong>Pbr.cont. [kW]</strong></td><td colspan="4"><strong>Référence Danfoss</strong></td><td rowspan="2"><strong>Section du câble [mm<sup>2</sup>]</strong></td><td rowspan="2"><strong>Thermo relais [A]</strong></td></tr>
<tr><td><strong>Type secteur</strong></td><td><strong>Pm [kW]</strong></td><td><strong>Rmin [</strong>Ω<strong>]</strong></td><td><strong>Rbr.nom [</strong>Ω<strong>]</strong></td><td><strong>Fil IP54</strong></td><td><strong>Borne à vis IP21</strong></td><td><strong>Borne à vis IP65</strong></td><td><strong>Bolt connection IP20</strong></td></tr>
<tr><td>T7</td><td>1,1</td><td>620</td><td>830</td><td>630</td><td>0,360</td><td>-</td><td>175u3108</td><td>175u3109</td><td>-</td><td>1,5</td><td>0,8</td></tr>
<tr><td>T7</td><td>1,5</td><td>513</td><td>600</td><td>570</td><td>0,570</td><td>-</td><td>175u3110</td><td>175u3111</td><td>-</td><td>1,5</td><td>1</td></tr>
<tr><td>T7</td><td>2,2</td><td>340</td><td>403</td><td>415</td><td>0,790</td><td>-</td><td>175u3112</td><td>175u3113</td><td>-</td><td>1,5</td><td>1,3</td></tr>
<tr><td>T7</td><td>3</td><td>243</td><td>292</td><td>270</td><td>1,130</td><td>-</td><td>175u3118</td><td>175u3119</td><td>-</td><td>1,5</td><td>2</td></tr>
<tr><td>T7</td><td>4</td><td>180</td><td>216</td><td>200</td><td>1,700</td><td>-</td><td>175u3122</td><td>175u3123</td><td>-</td><td>1,5</td><td>2,8</td></tr>
<tr><td>T7</td><td>5,5</td><td>130</td><td>156</td><td>145</td><td>2,200</td><td>-</td><td>175u3106</td><td>175u3107</td><td>-</td><td>1,5</td><td>3,7</td></tr>
<tr><td>T7</td><td>7,5</td><td>94</td><td>113</td><td>105</td><td>3,200</td><td>-</td><td>175u3132</td><td>175u3133</td><td>-</td><td>1,5</td><td>5,2</td></tr>
<tr><td>T7</td><td>11</td><td>69,7</td><td>76,2</td><td>72</td><td>4,200</td><td>-</td><td>175u3142</td><td>175u3143</td><td>-</td><td>1,5</td><td>7,2</td></tr>
<tr><td>T7</td><td>15</td><td>46,8</td><td>55,5</td><td>52</td><td>6,000</td><td>-</td><td>-</td><td>-</td><td>175u3242</td><td>2,5</td><td>10,8</td></tr>
<tr><td>T7</td><td>18,5</td><td>36,0</td><td>44,7</td><td>42</td><td>8,000</td><td>-</td><td>-</td><td>-</td><td>175u3243</td><td>2,5</td><td>13,9</td></tr>
<tr><td>T7</td><td>22</td><td>29,0</td><td>37,5</td><td>31</td><td>10,000</td><td>-</td><td>-</td><td>-</td><td>175u3244</td><td>4</td><td>18</td></tr>
<tr><td>T7</td><td>30</td><td>22,5</td><td>29,1</td><td>27</td><td>14,000</td><td>-</td><td>-</td><td>-</td><td>175u3201</td><td>10</td><td>23</td></tr>
<tr><td>T7</td><td>37</td><td>18,0</td><td>23,5</td><td>22</td><td>17,000</td><td>-</td><td>-</td><td>-</td><td>175u3202</td><td>10</td><td>28</td></tr>
<tr><td>T7</td><td>45</td><td>13,5</td><td>19,3</td><td>15,5</td><td>21,000</td><td>-</td><td>-</td><td>-</td><td>175u3205</td><td>16</td><td>37</td></tr>
<tr><td>T7</td><td>55</td><td>13,5</td><td>15,7</td><td>13,5</td><td>26,000</td><td>-</td><td>-</td><td>-</td><td>175u3209</td><td>16</td><td>44</td></tr>
<tr><td>T7</td><td>75</td><td>8,8</td><td>11,5</td><td>11</td><td>36,000</td><td>-</td><td>-</td><td>-</td><td>175u3212</td><td>25</td><td>57</td></tr>
</table>
</div>

**Tableau 7.16 T7, Freinage vertical, cycle d'utilisation 40 %**

Freinage horizontal : Cycle d'utilisation 10 % et taux de répétition maximum de 120 s conformément au profil de freinage de référence. La puissance moyenne correspond à 6 %.

Freinage vertical : Cycle d'utilisation 40 % et taux de répétition maximum de 120 s conformément au profil de freinage de référence. La puissance moyenne correspond à 27 %.

Section de câble : Valeur minimale recommandée obtenue à partir d'un câble en cuivre isolé par du PVC, une température ambiante de 30 °C avec dissipation normale de la chaleur.

L'ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante. Relais thermique : Courant de freinage du relais thermique externe. Toutes les résistances sont équipées d'un thermocontact intégré N.F.

L'IP54 est avec un câble fixe de 1 000 mm non blindé. Montages horizontal et vertical. Déclassement requis par le montage horizontal.

IP21 et IP65 sont avec une borne à vis pour l'extrémité de câble. Montages horizontal et vertical. Déclassement requis par le montage horizontal. L'IP20 est avec un raccordement à boulon pour l'extrémité de câble. Montage au sol.

![](_img/p0102-11.png){width=204px}

![](_img/p0102-12.png){width=311px}

**Illustration 7.3 Charges verticales**

**Illustration 7.2 Charges horizontales**

<span id="page-103"></span>

### 7.2.6 Autres résistances de freinage flatpack

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>FC 301</strong></th><th rowspan="2"><strong>Pm</strong></th><th rowspan="2"><strong>Rmin</strong></th><th rowspan="2"><strong>Rfr,nom</strong></th><th colspan="3"><strong>Flatpack IP65 pour convoyeurs horizontaux</strong></th></tr>
<tr><td><strong>Rrec par élément</strong></td><td><strong>Cycle d'utilisation</strong></td><td><strong>Référence</strong></td></tr>
<tr><td><strong>T2</strong></td><td><strong>[kW]</strong></td><td><strong>[</strong>Ω<strong>]</strong></td><td><strong>[</strong>Ω<strong>]</strong></td><td><strong>[</strong>Ω<strong>//W]</strong></td><td><strong>[%]</strong></td><td><strong>175Uxxxx</strong></td></tr>
<tr><td>PK25</td><td>0,25</td><td>368</td><td>416</td><td>430/100</td><td>40</td><td>1002</td></tr>
<tr><td>PK37</td><td>0,37</td><td>248</td><td>281</td><td>330/100 ou 310/200</td><td>27 ou 55</td><td>1003 ou 0984</td></tr>
<tr><td>PK55</td><td>0,55</td><td>166</td><td>189</td><td>220/100 ou 210/200</td><td>20 ou 37</td><td>1004 ou 0987</td></tr>
<tr><td>PK75</td><td>0,75</td><td>121</td><td>138</td><td>150/100 ou 150/200</td><td>14 ou 27</td><td>1005 ou 0989</td></tr>
<tr><td>P1K1</td><td>1,1</td><td>81,0</td><td>92</td><td>100/100 ou 100/200</td><td>10 ou 19</td><td>1006 ou 0991</td></tr>
<tr><td>P1K5</td><td>1,5</td><td>58,5</td><td>66,5</td><td>72/200</td><td>14</td><td>0992</td></tr>
<tr><td>P2K2</td><td>2,2</td><td>40,2</td><td>44,6</td><td>50/200</td><td>10</td><td>0993</td></tr>
<tr><td>P3K0</td><td>3</td><td>29,1</td><td>32,3</td><td>35/200 ou 72/200</td><td>7 14</td><td>0994 ou 2 x 0992</td></tr>
<tr><td>P3K7</td><td>3,7</td><td>22,5</td><td>25,9</td><td>60/200</td><td>11</td><td>2 x 0996</td></tr>
</table>
</div>

**Tableau 7.17 Autres flatpacks pour variateurs de fréquences avec alimentation secteur FC 301 Secteur : 200-240 V (T2)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>FC 302</strong></th><th rowspan="2"><strong>Pm</strong></th><th rowspan="2"><strong>Rmin</strong></th><th rowspan="2"><strong>Rfr,nom</strong></th><th colspan="3"><strong>Flatpack IP65 pour convoyeurs horizontaux</strong></th></tr>
<tr><td><strong>Rrec par élément</strong></td><td><strong>Cycle d'utilisation</strong></td><td><strong>Référence</strong></td></tr>
<tr><td><strong>T2</strong></td><td><strong>[kW]</strong></td><td><strong>[</strong>Ω<strong>]</strong></td><td><strong>[</strong>Ω<strong>]</strong></td><td><strong>[</strong>Ω<strong>/W]</strong></td><td><strong>[%]</strong></td><td><strong>175Uxxxx</strong></td></tr>
<tr><td>PK25</td><td>0,25</td><td>380</td><td>475</td><td>430/100</td><td>40</td><td>1002</td></tr>
<tr><td>PK37</td><td>0,37</td><td>275</td><td>321</td><td>330/100 ou 310/200</td><td>27 ou 55</td><td>1003 ou 0984</td></tr>
<tr><td>PK55</td><td>0,55</td><td>188</td><td>216</td><td>220/100 ou 210/200</td><td>20 ou 37</td><td>1004 ou 0987</td></tr>
<tr><td>PK75</td><td>0,75</td><td>130</td><td>158</td><td>150/100 ou 150/200</td><td>14 ou 27</td><td>1005 ou 0989</td></tr>
<tr><td>P1K1</td><td>1,1</td><td>81,0</td><td>105,1</td><td>100/100 ou 100/200</td><td>10 ou 19</td><td>1006 ou 0991</td></tr>
<tr><td>P1K5</td><td>1,5</td><td>58,5</td><td>76,0</td><td>72/200</td><td>14</td><td>0992</td></tr>
<tr><td>P2K2</td><td>2,2</td><td>45,0</td><td>51,0</td><td>50/200</td><td>10</td><td>0993</td></tr>
<tr><td>P3K0</td><td>3</td><td>31,5</td><td>37,0</td><td>35/200 ou 72/200</td><td>7 ou 14</td><td>0994 ou 2 x 0992</td></tr>
<tr><td>P3K7</td><td>3,7</td><td>22,5</td><td>29,7</td><td>60/200</td><td>11</td><td>2 x 0996</td></tr>
</table>
</div>

**Tableau 7.18 Autres flatpacks pour variateurs de fréquences avec alimentation secteur FC 302 Secteur : 200-240 V (T2)**

<span id="page-104"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>FC 301</strong></th><th rowspan="2"><strong>Pm</strong></th><th rowspan="2"><strong>Rmin</strong></th><th rowspan="2"><strong>Rfr,nom</strong></th><th colspan="3"><strong>Flatpack IP65 pour convoyeurs horizontaux</strong></th></tr>
<tr><td><strong>Rrec par élément</strong></td><td><strong>Cycle d'utilisation</strong></td><td><strong>Référence</strong></td></tr>
<tr><td><strong>T4</strong></td><td><strong>[kW]</strong></td><td><strong>[</strong>Ω<strong>]</strong></td><td><strong>[</strong>Ω<strong>]</strong></td><td><strong>[</strong>Ω<strong>/W]</strong></td><td><strong>[%]</strong></td><td><strong>175Uxxxx</strong></td></tr>
<tr><td>PK37</td><td>0,37</td><td>620</td><td>1121</td><td>830/100</td><td>30</td><td>1000</td></tr>
<tr><td>PK55</td><td>0,55</td><td>620</td><td>750</td><td>830/100</td><td>20</td><td>1000</td></tr>
<tr><td>PK75</td><td>0,75</td><td>485</td><td>548</td><td>620/100 ou 620/200</td><td>14 ou 27</td><td>1001 ou 0982</td></tr>
<tr><td>P1K1</td><td>1,1</td><td>329</td><td>365</td><td>430/100 ou 430/200</td><td>10 ou 20</td><td>1002 ou 0983</td></tr>
<tr><td>P1K5</td><td>1,5</td><td>240,0</td><td>263,0</td><td>310/200</td><td>14</td><td>0984</td></tr>
<tr><td>P2K2</td><td>2,2</td><td>161,0</td><td>176,5</td><td>210/200</td><td>10</td><td>0987</td></tr>
<tr><td>P3K0</td><td>3</td><td>117,0</td><td>127,9</td><td>150/200 ou 300/200</td><td>7 ou 14</td><td>0989 ou 2 x 0985</td></tr>
<tr><td>P4K0</td><td>4</td><td>87</td><td>95</td><td>240/200</td><td>10</td><td>2 x 0986</td></tr>
<tr><td>P5K5</td><td>5,5</td><td>63</td><td>68</td><td>160/200</td><td>8</td><td>2 x 0988</td></tr>
<tr><td>P7K5</td><td>7,5</td><td>45</td><td>50</td><td>130/200</td><td>6</td><td>2 x 0990</td></tr>
<tr><td>P11K</td><td>11</td><td>34,9</td><td>38,0</td><td>80/240</td><td>5</td><td>2 x 0090</td></tr>
<tr><td>P15K</td><td>15</td><td>25,3</td><td>27,7</td><td>72/240</td><td>4</td><td>2 x 0091</td></tr>
</table>
</div>

**Tableau 7.19 Autres flatpacks pour variateurs de fréquences avec alimentation secteur FC 301 Secteur : 380-480 V (T4)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>FC 302</strong></th><th rowspan="2"><strong>Pm</strong></th><th rowspan="2"><strong>Rmin</strong></th><th rowspan="2"><strong>Rfr,nom</strong></th><th colspan="3"><strong>Flatpack IP65 pour convoyeurs horizontaux</strong></th></tr>
<tr><td><strong>Rrec par élément</strong></td><td><strong>Cycle d'utilisation</strong></td><td><strong>Référence</strong></td></tr>
<tr><td><strong>T5</strong></td><td><strong>[kW]</strong></td><td><strong>[</strong>Ω<strong>]</strong></td><td><strong>[</strong>Ω<strong>]</strong></td><td><strong>[</strong>Ω<strong>/W]</strong></td><td><strong>[%]</strong></td><td><strong>175Uxxxx</strong></td></tr>
<tr><td>PK37</td><td>0,37</td><td>620</td><td>1389</td><td>830/100</td><td>30</td><td>1000</td></tr>
<tr><td>PK55</td><td>0,55</td><td>620</td><td>929</td><td>830/100</td><td>20</td><td>1000</td></tr>
<tr><td>PK75</td><td>0,75</td><td>558</td><td>678</td><td>620/100 ou 620/200</td><td>14 ou 27</td><td>1001 ou 0982</td></tr>
<tr><td>P1K1</td><td>1,1</td><td>382</td><td>453</td><td>430/100 ou 430/200</td><td>10 ou 20</td><td>1002 ou 0983</td></tr>
<tr><td>P1K5</td><td>1,5</td><td>260,0</td><td>325,9</td><td>310/200</td><td>14</td><td>0984</td></tr>
<tr><td>P2K2</td><td>2,2</td><td>189,0</td><td>218,6</td><td>210/200</td><td>10</td><td>0987</td></tr>
<tr><td>P3K0</td><td>3</td><td>135,0</td><td>158,5</td><td>150/200 ou 300/200</td><td>7 ou 14</td><td>0989 ou 2 x 0985</td></tr>
<tr><td>P4K0</td><td>4</td><td>99</td><td>117</td><td>240/200</td><td>10</td><td>2 x 0986</td></tr>
<tr><td>P5K5</td><td>5,5</td><td>72</td><td>84</td><td>160/200</td><td>8</td><td>2 x 0988</td></tr>
<tr><td>P7K5</td><td>7,5</td><td>50</td><td>61</td><td>130/200</td><td>6</td><td>2 x 0990</td></tr>
<tr><td>P11K</td><td>11</td><td>36,0</td><td>41,2</td><td>80/240</td><td>5</td><td>2 x 0090</td></tr>
<tr><td>P15K</td><td>15</td><td>27,0</td><td>30,0</td><td>72/240</td><td>4</td><td>2 x 0091</td></tr>
</table>
</div>

**Tableau 7.20 Autres flatpacks pour variateurs de fréquences avec alimentation secteur FC 302 Secteur : 380-500 V (T5)**

L'IP65 est un type flatpack avec câble fixe.

<span id="page-105"></span>

### 7.2.7 Filtres harmoniques

Les filtres harmoniques sont utilisés pour réduire les harmoniques du secteur.

- AHF 010 : distorsion de courant de 10 %

- AHF 005 : distorsion de courant de 5 %

###### Refroidissement et ventilation

IP20 : Refroidi par convection naturelle ou ventilateurs intégrés. IP00 : Un refroidissement forcé supplémentaire est requis. Veiller à garantir un débit d'air suffisant par le filtre pendant l'installation pour empêcher la surchauffe du filtre. Un débit d'air minimum de 2 m/s est nécessaire via le filtre.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="2"><strong>Caractéristiques de puissance et de courant</strong></th><th rowspan="2"><strong>Moteur typique</strong></th><th><strong>Courant nominal du filtre</strong></th><th rowspan="2" colspan="2"><strong>N° de commande AHF 005</strong></th><th rowspan="2" colspan="2"><strong>N° de commande AHF 010</strong></th></tr>
<tr><td><strong>50 Hz</strong></td></tr>
<tr><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>IP00</strong></td><td><strong>IP20</strong></td><td><strong>IP00</strong></td><td><strong>IP20</strong></td></tr>
<tr><td>PK37-P4K0</td><td>1,2-9</td><td>3</td><td>10</td><td>130B1392</td><td>130B1229</td><td>130B1262</td><td>130B1027</td></tr>
<tr><td>P5K5-P7K5</td><td>14,4</td><td>7,5</td><td>14</td><td>130B1393</td><td>130B1231</td><td>130B1263</td><td>130B1058</td></tr>
<tr><td>P11K</td><td>22</td><td>11</td><td>22</td><td>130B1394</td><td>130B1232</td><td>130B1268</td><td>130B1059</td></tr>
<tr><td>P15K</td><td>29</td><td>15</td><td>29</td><td>130B1395</td><td>130B1233</td><td>130B1270</td><td>130B1089</td></tr>
<tr><td>P18K</td><td>34</td><td>18,5</td><td>34</td><td>130B1396</td><td>130B1238</td><td>130B1273</td><td>130B1094</td></tr>
<tr><td>P22K</td><td>40</td><td>22</td><td>40</td><td>130B1397</td><td>130B1239</td><td>130B1274</td><td>130B1111</td></tr>
<tr><td>P30K</td><td>55</td><td>30</td><td>55</td><td>130B1398</td><td>130B1240</td><td>130B1275</td><td>130B1176</td></tr>
<tr><td>P37K</td><td>66</td><td>37</td><td>66</td><td>130B1399</td><td>130B1241</td><td>130B1281</td><td>130B1180</td></tr>
<tr><td>P45K</td><td>82</td><td>45</td><td>82</td><td>130B1442</td><td>130B1247</td><td>130B1291</td><td>130B1201</td></tr>
<tr><td>P55K</td><td>96</td><td>55</td><td>96</td><td>130B1443</td><td>130B1248</td><td>130B1292</td><td>130B1204</td></tr>
<tr><td>P75K</td><td>133</td><td>75</td><td>133</td><td>130B1444</td><td>130B1249</td><td>130B1293</td><td>130B1207</td></tr>
</table>
</div>

**Tableau 7.21 Filtres harmoniques pour 380-415 V, 50 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="2"><strong>Caractéristiques de puissance et de courant</strong></th><th rowspan="2"><strong>Moteur typique</strong></th><th><strong>Courant nominal du filtre</strong></th><th rowspan="2" colspan="2"><strong>N° de commande AHF 005</strong></th><th rowspan="2" colspan="2"><strong>N° de commande AHF 010</strong></th></tr>
<tr><td><strong>60 Hz</strong></td></tr>
<tr><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>IP00</strong></td><td><strong>IP20</strong></td><td><strong>IP00</strong></td><td><strong>IP20</strong></td></tr>
<tr><td>PK37-P4K0</td><td>1,2-9</td><td>3</td><td>10</td><td>130B3095</td><td>130B2857</td><td>130B2874</td><td>130B2262</td></tr>
<tr><td>P5K5-P7K5</td><td>14,4</td><td>7,5</td><td>14</td><td>130B3096</td><td>130B2858</td><td>130B2875</td><td>130B2265</td></tr>
<tr><td>P11K</td><td>22</td><td>11</td><td>22</td><td>130B3097</td><td>130B2859</td><td>130B2876</td><td>130B2268</td></tr>
<tr><td>P15K</td><td>29</td><td>15</td><td>29</td><td>130B3098</td><td>130B2860</td><td>130B2877</td><td>130B2294</td></tr>
<tr><td>P18K</td><td>34</td><td>18,5</td><td>34</td><td>130B3099</td><td>130B2861</td><td>130B3000</td><td>130B2297</td></tr>
<tr><td>P22K</td><td>40</td><td>22</td><td>40</td><td>130B3124</td><td>130B2862</td><td>130B3083</td><td>130B2303</td></tr>
<tr><td>P30K</td><td>55</td><td>30</td><td>55</td><td>130B3125</td><td>130B2863</td><td>130B3084</td><td>130B2445</td></tr>
<tr><td>P37K</td><td>66</td><td>37</td><td>66</td><td>130B3026</td><td>130B2864</td><td>130B3085</td><td>130B2459</td></tr>
<tr><td>P45K</td><td>82</td><td>45</td><td>82</td><td>130B3127</td><td>130B2865</td><td>130B3086</td><td>130B2488</td></tr>
<tr><td>P55K</td><td>96</td><td>55</td><td>96</td><td>130B3128</td><td>130B2866</td><td>130B3087</td><td>130B2489</td></tr>
<tr><td>P75K</td><td>133</td><td>75</td><td>133</td><td>130B3129</td><td>130B2867</td><td>130B3088</td><td>130B2498</td></tr>
</table>
</div>

**Tableau 7.22 Filtres harmoniques pour 380-415 V, 60 Hz**

<span id="page-106"></span>

###### Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="2"><strong>Caractéristiques de puissance et de courant</strong></th><th rowspan="2"><strong>Moteur typique</strong></th><th><strong>Courant nominal du filtre</strong></th><th rowspan="2" colspan="2"><strong>N° de commande AHF 005</strong></th><th rowspan="2" colspan="2"><strong>N° de commande AHF 010</strong></th></tr>
<tr><td><strong>60 Hz</strong></td></tr>
<tr><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>IP00</strong></td><td><strong>IP20</strong></td><td><strong>IP00</strong></td><td><strong>IP20</strong></td></tr>
<tr><td>PK37-P4K0</td><td>1-7,4</td><td>3</td><td>10</td><td>130B1787</td><td>130B1752</td><td>130B1770</td><td>130B1482</td></tr>
<tr><td>P5K5-P7K5</td><td>9,9+13</td><td>7,5</td><td>14</td><td>130B1788</td><td>130B1753</td><td>130B1771</td><td>130B1483</td></tr>
<tr><td>P11K</td><td>19</td><td>11</td><td>19</td><td>130B1789</td><td>130B1754</td><td>130B1772</td><td>130B1484</td></tr>
<tr><td>P15K</td><td>25</td><td>15</td><td>25</td><td>130B1790</td><td>130B1755</td><td>130B1773</td><td>130B1485</td></tr>
<tr><td>P18K</td><td>31</td><td>18,5</td><td>31</td><td>130B1791</td><td>130B1756</td><td>130B1774</td><td>130B1486</td></tr>
<tr><td>P22K</td><td>36</td><td>22</td><td>36</td><td>130B1792</td><td>130B1757</td><td>130B1775</td><td>130B1487</td></tr>
<tr><td>P30K</td><td>47</td><td>30</td><td>48</td><td>130B1793</td><td>130B1758</td><td>130B1776</td><td>130B1488</td></tr>
<tr><td>P37K</td><td>59</td><td>37</td><td>60</td><td>130B1794</td><td>130B1759</td><td>130B1777</td><td>130B1491</td></tr>
<tr><td>P45K</td><td>73</td><td>45</td><td>73</td><td>130B1795</td><td>130B1760</td><td>130B1778</td><td>130B1492</td></tr>
<tr><td>P55K</td><td>95</td><td>55</td><td>95</td><td>130B1796</td><td>130B1761</td><td>130B1779</td><td>130B1493</td></tr>
<tr><td>P75K</td><td>118</td><td>75</td><td>118</td><td>130B1797</td><td>130B1762</td><td>130B1780</td><td>130B1494</td></tr>
</table>
</div>

**Tableau 7.23 Filtres harmoniques pour 440-480 V, 60 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="2"><strong>Caractéristiques de puissance et de courant</strong></th><th rowspan="2"><strong>Moteur typique</strong></th><th><strong>Courant nominal du filtre</strong></th><th rowspan="2" colspan="2"><strong>N° de commande AHF 005</strong></th><th rowspan="2" colspan="2"><strong>N° de commande AHF 010</strong></th></tr>
<tr><td><strong>60 Hz</strong></td></tr>
<tr><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>IP00</strong></td><td><strong>IP20</strong></td><td><strong>IP00</strong></td><td><strong>IP20</strong></td></tr>
<tr><td>P11K</td><td>15</td><td>10</td><td>15</td><td>130B5261</td><td>130B5246</td><td>130B5229</td><td>130B5212</td></tr>
<tr><td>P15K</td><td>19</td><td>16,4</td><td>20</td><td>130B5262</td><td>130B5247</td><td>130B5230</td><td>130B5213</td></tr>
<tr><td>P18K</td><td>24</td><td>20</td><td>24</td><td>130B5263</td><td>130B5248</td><td>130B5231</td><td>130B5214</td></tr>
<tr><td>P22K</td><td>29</td><td>24</td><td>29</td><td>130B5263</td><td>130B5248</td><td>130B5231</td><td>130B5214</td></tr>
<tr><td>P30K</td><td>36</td><td>33</td><td>36</td><td>130B5265</td><td>130B5250</td><td>130B5233</td><td>130B5216</td></tr>
<tr><td>P37K</td><td>49</td><td>40</td><td>50</td><td>130B5266</td><td>130B5251</td><td>130B5234</td><td>130B5217</td></tr>
<tr><td>P45K</td><td>58</td><td>50</td><td>58</td><td>130B5267</td><td>130B5252</td><td>130B5235</td><td>130B5218</td></tr>
<tr><td>P55K</td><td>74</td><td>60</td><td>77</td><td>130B5268</td><td>130B5253</td><td>130B5236</td><td>130B5219</td></tr>
<tr><td>P75K</td><td>85</td><td>75</td><td>87</td><td>130B5269</td><td>130B5254</td><td>130B5237</td><td>130B5220</td></tr>
</table>
</div>

**Tableau 7.24 Filtres harmoniques pour 600 V, 60 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Caractéris-tiques de puissance et de courant</strong></th><th rowspan="2"><strong>Moteur typique</strong></th><th colspan="2"><strong>Caractéristiques de puissance et de courant</strong></th><th rowspan="2"><strong>Moteur typique</strong></th><th><strong>Courant nominal du filtre</strong></th><th rowspan="2" colspan="2"><strong>N° de commande AHF 005</strong></th><th rowspan="2" colspan="2"><strong>N° de commande AHF 010</strong></th></tr>
<tr><td colspan="2"><strong>500-550 V</strong></td><td colspan="2"><strong>551-690 V</strong></td><td><strong>50 Hz</strong></td></tr>
<tr><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>[kW]</strong></td><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>IP00</strong></td><td><strong>IP20</strong></td><td><strong>IP00</strong></td><td><strong>IP20</strong></td></tr>
<tr><td>P11K</td><td>15</td><td>7,5</td><td>P15K</td><td>16</td><td>15</td><td>15</td><td>130B5000</td><td>130B5088</td><td>130B5297</td><td>130B5280</td></tr>
<tr><td>P15K</td><td>19,5</td><td>11</td><td>P18K</td><td>20</td><td>18,5</td><td>20</td><td>130B5017</td><td>130B5089</td><td>130B5298</td><td>130B5281</td></tr>
<tr><td>P18K</td><td>24</td><td>15</td><td>P22K</td><td>25</td><td>22</td><td>24</td><td>130B5018</td><td>130B5090</td><td>130B5299</td><td>130B5282</td></tr>
<tr><td>P22K</td><td>29</td><td>18,5</td><td>P30K</td><td>31</td><td>30</td><td>29</td><td>130B5019</td><td>130B5092</td><td>130B5302</td><td>130B5283</td></tr>
<tr><td>P30K</td><td>36</td><td>22</td><td>P37K</td><td>38</td><td>37</td><td>36</td><td>130B5021</td><td>130B5125</td><td>130B5404</td><td>130B5284</td></tr>
<tr><td>P37K</td><td>49</td><td>30</td><td>P45K</td><td>48</td><td>45</td><td>50</td><td>130B5022</td><td>130B5144</td><td>130B5310</td><td>130B5285</td></tr>
<tr><td>P45K</td><td>59</td><td>37</td><td>P55K</td><td>57</td><td>55</td><td>58</td><td>130B5023</td><td>130B5168</td><td>130B5324</td><td>130B5286</td></tr>
<tr><td>P55K</td><td>71</td><td>45</td><td>P75K</td><td>76</td><td>75</td><td>77</td><td>130B5024</td><td>130B5169</td><td>130B5325</td><td>130B5287</td></tr>
<tr><td>P75K</td><td>89</td><td>55</td><td></td><td></td><td></td><td>87</td><td>130B5025</td><td>130B5170</td><td>130B5326</td><td>130B5288</td></tr>
</table>
</div>

**Tableau 7.25 Filtres harmoniques pour 500-690 V, 50 Hz**

<span id="page-107"></span>

### 7.2.8 Filtres sinus

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="6"><strong>Caractéristiques de puissance et de courant des variateurs de fréquence</strong></th><th colspan="3"><strong>Courant nominal du filtre</strong></th><th><strong>Fréquence de commuta-tion</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td colspan="2"><strong>200-240 V</strong></td><td colspan="2"><strong>380-440 V</strong></td><td colspan="2"><strong>441-500 V</strong></td><td><strong>50 Hz</strong></td><td><strong>60 Hz</strong></td><td><strong>100 Hz</strong></td><td></td><td><strong>IP00</strong></td><td><strong>IP20/23<sup>1)</sup></strong></td></tr>
<tr><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>[kW]</strong></td><td><strong>[A]</strong></td><td><strong>[A]</strong></td><td><strong>[A]</strong></td><td><strong>[A]</strong></td><td><strong>[kHz]</strong></td><td></td><td></td></tr>
<tr><td>-</td><td>-</td><td>0,37</td><td>1,3</td><td>0,37</td><td>1,1</td><td rowspan="3">2,5</td><td rowspan="3">2,5</td><td rowspan="3">2</td><td rowspan="3">5</td><td rowspan="3">130B2404</td><td rowspan="3">130B2439</td></tr>
<tr><td>0,25</td><td>1,8</td><td>0,55</td><td>1,8</td><td>0,55</td><td>1,6</td></tr>
<tr><td>0,37</td><td>2,4</td><td>0,75</td><td>2,4</td><td>0,75</td><td>2,1</td></tr>
<tr><td></td><td></td><td>1,1</td><td>3</td><td>1,1</td><td>3</td><td rowspan="2">4,5</td><td rowspan="2">4</td><td rowspan="2">3,5</td><td rowspan="2">5</td><td rowspan="2">130B2406</td><td rowspan="2">130B2441</td></tr>
<tr><td>0,55</td><td>3,5</td><td>1,5</td><td>4,1</td><td>1,5</td><td>3,4</td></tr>
<tr><td>0,75</td><td>4,6</td><td>2,2</td><td>5,6</td><td>2,2</td><td>4,8</td><td rowspan="3">8</td><td rowspan="3">7,5</td><td rowspan="3">5,5</td><td rowspan="3">5</td><td rowspan="3">130B2408</td><td rowspan="3">130B2443</td></tr>
<tr><td>1,1</td><td>6,6</td><td>3</td><td>7,2</td><td>3</td><td>6,3</td></tr>
<tr><td>1,5</td><td>7,5</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>-</td><td>-</td><td>4</td><td>10</td><td>4</td><td>8,2</td><td>10</td><td>9,5</td><td>7,5</td><td>5</td><td>130B2409</td><td>130B2444</td></tr>
<tr><td>2,2</td><td>10,6</td><td>5,5</td><td>13</td><td>5,5</td><td>11</td><td rowspan="3">17</td><td rowspan="3">16</td><td rowspan="3">13</td><td rowspan="3">5</td><td rowspan="3">130B2411</td><td rowspan="3">130B2446</td></tr>
<tr><td>3</td><td>12,5</td><td>7,5</td><td>16</td><td>7,5</td><td>14,5</td></tr>
<tr><td>3,7</td><td>16,7</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
<tr><td>5,5</td><td>24,2</td><td>11</td><td>24</td><td>11</td><td>21</td><td>24</td><td>23</td><td>18</td><td>4</td><td>130B2412</td><td>130B2447</td></tr>
<tr><td rowspan="2">7,5</td><td rowspan="2">30,8</td><td>15</td><td>32</td><td>15</td><td>27</td><td rowspan="2">38</td><td rowspan="2">36</td><td rowspan="2">28,5</td><td rowspan="2">4</td><td rowspan="2">130B2413</td><td rowspan="2">130B2448</td></tr>
<tr><td>18,5</td><td>37,5</td><td>18,5</td><td>34</td></tr>
<tr><td>11</td><td>46,2</td><td>22</td><td>44</td><td>22</td><td>40</td><td>48</td><td>45,5</td><td>36</td><td>4</td><td>130B2281</td><td>130B2307</td></tr>
<tr><td>15</td><td>59,4</td><td>30</td><td>61</td><td>30</td><td>52</td><td>62</td><td>59</td><td>46,5</td><td>3</td><td>130B2282</td><td>130B2308</td></tr>
<tr><td>18,5</td><td>74,8</td><td>37</td><td>73</td><td>37</td><td>65</td><td>75</td><td>71</td><td>56</td><td>3</td><td>130B2283</td><td>130B2309</td></tr>
<tr><td>22</td><td>88</td><td>45</td><td>90</td><td>55</td><td>80</td><td rowspan="2">115</td><td rowspan="2">109</td><td rowspan="2">86</td><td rowspan="2">3</td><td rowspan="2">130B3179</td><td rowspan="2">130B3181*</td></tr>
<tr><td>30</td><td>115</td><td>55</td><td>106</td><td>75</td><td>105</td></tr>
<tr><td>37</td><td>143</td><td>75</td><td>147</td><td rowspan="2">90</td><td rowspan="2">130</td><td rowspan="2">180</td><td rowspan="2">170</td><td rowspan="2">135</td><td rowspan="2">3</td><td rowspan="2">130B3182</td><td rowspan="2">130B3183*</td></tr>
<tr><td>45</td><td>170</td><td>90</td><td>177</td></tr>
</table>
</div>

**Tableau 7.26 Filtre sinus pour variateurs de fréquence avec 380-500 V**

1) Les numéros de commande signalés par un * sont IP23.

<span id="page-108"></span>

###### Commande

###### Manuel de configuration

||||||||||**Fréquence**||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**Caractéristiques de puissance et de courant des variateurs de**||**fréquence**||||**Courant nominal du filtre**|||**commuta-**|**de**<br>**tion**|||**Référence**||
|**525-600 V**||**690 V**||**525-550 V**||**50 Hz**|**60 Hz**|**100 Hz**||||**IP00**||**IP20/23 1)**|
|**[kW]**|**[A]**|**[kW]**|**[A]**|**[kW]**|**[A]**|**[A]**|**[A]**|**[A]**||**kHz**|||||
|0,75|1,7|1,1|1,6||||||||||||
|1,1|2,4|1,5|2,2|-|-|4,5|4|3||4|130B7335|||130B7356|
|1,5|2,7|2,2|3,2||||||||||||
|2,2|3,9|3,0|4,5||||||||||||
|3|4,9|4,0|5,5||||||||||||
|4|6,1|5,5|7,5|-|-|10|9|7||4|130B7289|||130B7324|
|5,5|9|7,5|10||||||||||||
|7,5|11|11|13|7,5|14|13|12|9||3|130B3195|||130B3196|
|11|18|15|18|11|19||||||||||
|15|22|18,5|22|15|23|28|26|21||3|130B4112|||130B4113|
|18,5|27|22|27|18|28||||||||||
|22|34|30|34|22|36|45|42|33||3|130B4114|||130B4115|
|30|41|37|41|30|48||||||||||
|37|52|45|52|37|54|76|72|57||3|130B4116|||130B4117*|
|45|62|55|62|45|65||||||||||
|55|83|75|83|55|87|115|109|86||3|130B4118|||130B4119*|
|75|100|90|100|75|105||||||||||
|90|131|-|-|90|137|165|156|124||2|130B4121|||130B4124*|
|**Tableau 7.27 Filtre sinus pour variateurs de fréquence avec 525-690 V**|||||||||||||||

1) Les numéros de commande signalés par un * sont IP23.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>14-00 Type modulation</td><td>[1] SFAVM</td></tr>
<tr><td>14-01 Fréq. commut.</td><td>Configurer conformément à chaque filtre. Ils sont répertoriés sur l'étiquette du filtre et dans le manuel des filtres de sortie. Les filtres sinus ne permettent pas de fréquence de commutation inférieure à celles spécifiées par le filtre individuel.</td></tr>
<tr><td>14-55 Filtre de sortie</td><td>[2] Filtre sinus fixe</td></tr>
<tr><td>14-56 Capacité filtre de sortie</td><td>Configurer conformément à chaque filtre. Ils sont répertoriés sur l'étiquette du filtre et dans le manuel des filtres de sortie (obligatoire uniquement pour l'exploitation FLUX).</td></tr>
<tr><td>14-57 Inductance filtre de sortie</td><td>Configurer conformément à chaque filtre. Ils sont répertoriés sur l'étiquette du filtre et dans le manuel des filtres de sortie (obligatoire uniquement pour l'exploitation FLUX).</td></tr>
</table>
</div>

**Tableau 7.28 Réglage des paramètres pour l'exploitation avec un filtre sinus**

<span id="page-109"></span>

### 7.2.9 Filtres dU/dt

|**IP54**|||||N/A|||||130B2837||||||130B2840|||103B2843||130B2846||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**Référence**<br>**IP20***|||||130B7367*|||||130B2836||||||130B2839|||103B2842||130B2845||||
|**IP00**|||||N/A|||||130B2835||||||130B2838|||103B2841||130B2844||ence.||
|**690**<br>**à 50 Hz**|**[A]**||||10|||||27||||||54|||86||108||ateur de fréqu||
|**al du filtre [V]**<br>**575/600**<br>**à 60 Hz**|**[A]**||||13|||||32||||||58|||94||131||ndé fixe au vari||
|**Courant nomin**<br>**460/480**<br>**à 60 Hz**<br>**500/525**<br>**à 50 Hz**|**[A]**||||15|||||40||||||80|||105||160||ent du câble bli||
|<br>**380 à 60 Hz**<br>**200-400/**<br>**440 à 50 Hz**|**[A]**||||17|||||44||||||90|||106||177||rne. Raccordem||
||||||||||||||||||||||||te||
|**690**|**[A]**|1,6|2,2|32|,<br>4,5|5,5|7,5<br>10|13|18||22|27|34|41|||52|-|62<br>83|108|-|-|tage ex||
|**551-**|**[kW]**|1,1|1,5|22|,<br>3|4|5,5<br>7,5|11|15||18,5|22|30|37|||45|-|55<br>75|90|-|-|et le mon||
|**e [V]**<br>**550**|**[A]**|9,5|11,5|||-||14|19||23|28|43|54|||65|-|87|113|137|-|armoire||
|**fréquenc**<br>**525-**|**[kW]**|5,5|7,5|||-||7,5|11||15|18,5|30|37|||45|-|55|75|90|-|ontage en||
|**iateur de**<br>**500**|**[A]**|11|14,5|||-||21|27||34|40|52|65|||80|-|105|130|-|-|ant le m||
|**es du var**<br>**441-**|**[kW]**|5,5|7,5|||-||11|15||18,5|22|30|37|||55|-|75|90|-|-|s support|**0-690 V**|
|**ctéristiqu**<br>**440**|**[A]**|13|16|||-||24|32||37,5|44|61|73|||90|-|106|147|177|-|A3 dédiée|**u/dt, 20**|
|**Cara**<br>**380-**|**[kW]**|5,5|7,5|||-||11|15||18,5|22|30|37|||45|-|55|75|90|-|tections|**9 filtres d**|
|**40**|**[A]**|12,5|16|||-||24,2|30,8||-|-|46,2|594|,||74,8|88|-<br>-|115|143|170|s depro|**leau 7.2**|
|**200-2**|**[kW]**|3|3,7|||-||5,5|7,5||-|-|11|15|||18,5|22|-<br>-|30|37|45|* Les type|**Tab**|

**7 7**

<span id="page-110"></span>

###### Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>14-01 Fréq. commut.</td><td>Toute fréquence de commutation supérieure à celle spécifiée par le filtre individuel est déconseillée.</td></tr>
<tr><td>14-55 Filtre de sortie</td><td>[0] Pas de filtre</td></tr>
<tr><td>14-56 Capacité filtre de sortie</td><td>Non utilisé</td></tr>
<tr><td>14-57 Inductance filtre de sortie</td><td>Non utilisé</td></tr>
</table>
</div>

**Tableau 7.30 Réglages des paramètres du filtre dU/dt**

**7**

**7**

<span id="page-111"></span>
