# 4 Commande

- 4.1 Formulaire de commande

### 4.1.1 Système de configuration du variateur

Il est possible de concevoir un variateur de fréquence selon les exigences de l'application à l'aide du système de références.

Pour le variateur de fréquence, il est possible de commander une version standard ou une version intégrant des options en envoyant un type de code string décrivant le produit au service commercial Danfoss :

#### FC-102P18KT4E21H1XGCXXXSXXXXAGBKCXXXXDX

La signification des caractères de la chaîne se trouve dans les pages contenant les références du chapitre 3  Sélection. Dans l'exemple ci-dessus, une option Profibus LON works et une option d'E/S à usage général sont incluses dans le variateur de fréquence.

Les références des variantes standard sont également disponibles au chapitre chapitre 4 Commande.

Configurer le variateur de fréquence adapté à l'application et générer le type de code string dans le système de configuration du variateur sur Internet. Le système de configuration génère automatiquement une référence de vente à 8 chiffres à envoyer au service commercial local. Établir par ailleurs une liste de projets comportant plusieurs produits et l'envoyer à un représentant commercial Danfoss.

#### Exemple de configuration proposé par le système de configuration du variateur :

Les chiffres indiqués dans les cases se rapportent à la lettre/au chiffre du type de code string - lire de la gauche vers la droite.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Groupes de produits</td><td>1-3</td><td></td></tr>
<tr><td>Gamme de variateurs de fréquence</td><td>4-6</td><td></td></tr>
<tr><td>Dimensionnement puissance</td><td>8-10</td><td></td></tr>
<tr><td>Phases</td><td>11</td><td></td></tr>
<tr><td>Tension secteur</td><td>12</td><td></td></tr>
<tr><td>Protection</td><td>13-15</td><td></td></tr>
<tr><td>Type de protection</td><td></td><td></td></tr>
<tr><td>Classe de protection</td><td></td><td></td></tr>
<tr><td>Tension carte de commande</td><td></td><td></td></tr>
<tr><td>Configuration du matériel</td><td></td><td></td></tr>
<tr><td>Filtre RFI</td><td>16-17</td><td></td></tr>
<tr><td>Frein</td><td>18</td><td></td></tr>
<tr><td>Affichage (LCP)</td><td>19</td><td></td></tr>
<tr><td>Tropicalisation PCB</td><td>20</td><td></td></tr>
<tr><td>Option secteur</td><td>21</td><td></td></tr>
<tr><td>Adaptation A</td><td>22</td><td></td></tr>
<tr><td>Adaptation B</td><td>23</td><td></td></tr>
<tr><td>Version du logiciel</td><td>24-27</td><td></td></tr>
<tr><td>Langue du logiciel</td><td>28</td><td></td></tr>
<tr><td>Options A</td><td>29-30</td><td></td></tr>
<tr><td>Options B</td><td>31-32</td><td></td></tr>
<tr><td>Options C0, MCO</td><td>33-34</td><td></td></tr>
<tr><td>Options C1</td><td>35</td><td></td></tr>
<tr><td>Logiciel option C</td><td>36-37</td><td></td></tr>
<tr><td>Options D</td><td>38-39</td><td></td></tr>
</table>
</div>

**Tableau 4.1 Exemple de configuration proposé par le système de configuration du variateur**

Le système de configuration du variateur se trouve sur le site Internet : www.danfoss.com/drives.

<span id="page-76"></span>

### 4.1.2 Type de code string - basse et moyenne puissance

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 F C - 0 P T H X X S X X X X A B C D

**Illustration 4.1 Type de code string**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Choix possible</strong></th></tr>
<tr><td>Groupe de produits et gamme FC</td><td>1-6</td><td>FC 102</td></tr>
<tr><td>Dimensionnement puissance</td><td>8-10</td><td>1,1-90 kW (P1K1-P90K)</td></tr>
<tr><td>Nombre de phases</td><td>11</td><td>3 phases (T)</td></tr>
<tr><td>Tension secteur</td><td>11-12</td><td>T 2 : 200-240 V CA<br>T 4 : 380-480 V CA<br>T 6 : 525-600 V CA<br>T 7 : 525-690 V CA</td></tr>
<tr><td>Protection</td><td>13-15</td><td>E20 : IP20<br>E21 : IP21/NEMA Type 1<br>E55 : IP55/NEMA Type 12<br>E66 : IP66<br>P21 : IP21/NEMA Type 1 avec plaque arrière<br>P55 : IP55/NEMA Type 12 avec plaque arrière<br>Z55 : châssis A4 IP55<br>Z66 : châssis A4 IP66</td></tr>
<tr><td>Filtre RFI</td><td>16-17</td><td>H1 : filtre RFI classe A1/B<br>H2 : filtre RFI classe A2<br>H3 : filtre RFI classe A1/B (longueur de câble réduite)<br>Hx : pas de filtre RFI</td></tr>
<tr><td>Frein</td><td>18</td><td>X : aucun hacheur de freinage inclus<br>B : hacheur de freinage inclus<br>T : Arrêt de sécurité<br>U : arrêt de sécurité + frein</td></tr>
<tr><td>Affichage</td><td>19</td><td>G : Panneau de commande local graphique (GLCP)<br>N : Panneau de commande local numérique (NLCP)<br>X : aucun panneau de commande local</td></tr>
<tr><td>Tropicalisation PCB</td><td>20</td><td>X : PCB non tropicalisé<br>C : PCB tropicalisé</td></tr>
<tr><td>Option secteur</td><td>21</td><td>X : pas de sectionneur secteur et répartition de la charge<br>1 : avec sectionneur secteur (IP55 uniquement)<br>8 : sectionneur secteur et répartition de la charge<br>D : Répartition de la charge<br>Voir le chapitre 9 pour les sections de câble max.</td></tr>
<tr><td>Adaptation</td><td>22</td><td>X : entrées de câble standard<br>O : filetage métrique européen dans les entrées de câble (A4, A5, B1, B2 uniquement)<br>S : entrées de câble impériales (A5, B1, B2 uniquement)</td></tr>
<tr><td>Adaptation</td><td>23</td><td>Réservé</td></tr>
<tr><td>Version du logiciel</td><td>24-27</td><td>Logiciel actuel</td></tr>
<tr><td>Langue du logiciel</td><td>28</td><td></td></tr>
</table>
</div>

<span id="page-77"></span>

#### Commande

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Choix possible</strong></th></tr>
<tr><td>Options A</td><td>29-30</td><td>AX : pas d'option<br>A0 : MCA 101 Profibus DP V1<br>A4 : MCA 104 DeviceNet<br>AG : MCA 108 Lonworks<br>AJ : MCA 109 passerelle BACnet<br>AL : MCA 120 Profinet<br>AN : MCA 121 EtherNet/IP<br>AQ : MCA-122 Modbus TCP</td></tr>
<tr><td>Options B</td><td>31-32</td><td>BX : pas d'option<br>BK : MCB 101 option E/S à usage général<br>BP : MCB 105 Option de relais<br>BO : MCB 109 Option E/S ana.<br>B2 : MCB 112 carte thermistance PTC<br>B4 : option d'entrée du capteur MCB-114</td></tr>
<tr><td>Options C0, MCO</td><td>33-34</td><td>CX : pas d'option</td></tr>
<tr><td>Options C1</td><td>35</td><td>X : pas d'option</td></tr>
<tr><td>Logiciel option C</td><td>36-37</td><td>XX : logiciel standard</td></tr>
<tr><td>Options D</td><td>38-39</td><td>DX : pas d'option<br>D0 : secours 24 V</td></tr>
</table>
</div>

**Tableau 4.2 Description du type de code**

<span id="page-78"></span>

## 4.2 Numéros de code

### 4.2.1 Références : Options et accessoires

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th><strong>Référence</strong></th></tr>
<tr><td colspan="3"><strong>Matériel divers I</strong></td></tr>
<tr><td>Connecteur de circuit intermé-diaire</td><td>Bloc de raccordement pour la connexion du circuit intermédiaire sur A2/A3</td><td>130B1064</td></tr>
<tr><td>Kit IP21/4X dessus/TYPE 1</td><td>IP21/NEMA 1 Dessus + fond A2</td><td>130B1122</td></tr>
<tr><td>Kit IP21/4X dessus/TYPE 1</td><td>IP21/NEMA 1 Dessus + fond A3</td><td>130B1123</td></tr>
<tr><td>Kit IP21/4X dessus/TYPE 1</td><td>IP21/NEMA 1 Dessus + fond B3</td><td>130B1187</td></tr>
<tr><td>Kit IP21/4X dessus/TYPE 1</td><td>IP21/NEMA 1 Dessus + fond B4</td><td>130B1189</td></tr>
<tr><td>Kit IP21/4X dessus/TYPE 1</td><td>IP21/NEMA 1 Dessus + fond C3</td><td>130B1191</td></tr>
<tr><td>Kit IP21/4X dessus/TYPE 1</td><td>IP21/NEMA 1 Dessus + fond C4</td><td>130B1193</td></tr>
<tr><td>IP21/4X dessus</td><td>Couvercle supérieur IP21 A2</td><td>130B1132</td></tr>
<tr><td>IP21/4X dessus</td><td>Couvercle supérieur IP21 A3</td><td>130B1133</td></tr>
<tr><td>IP21/4X dessus</td><td>Couvercle supérieur IP21 B3</td><td>130B1188</td></tr>
<tr><td>IP21/4X dessus</td><td>Couvercle supérieur IP21 B4</td><td>130B1190</td></tr>
<tr><td>IP21/4X dessus</td><td>Couvercle supérieur IP21 C3</td><td>130B1192</td></tr>
<tr><td>IP21/4X dessus</td><td>Couvercle supérieur IP21 C4</td><td>130B1194</td></tr>
<tr><td>Kit de montage sur panneau de support</td><td>Protection, de type A5</td><td>130B1028</td></tr>
<tr><td>Kit de montage sur panneau de support</td><td>Protection, de type B1</td><td>130B1046</td></tr>
<tr><td>Kit de montage sur panneau de support</td><td>Protection, de type B2</td><td>130B1047</td></tr>
<tr><td>Kit de montage sur panneau de support</td><td>Protection, de type C1</td><td>130B1048</td></tr>
<tr><td>Kit de montage sur panneau de support</td><td>Protection, de type C2</td><td>130B1049</td></tr>
<tr><td>Profibus D-Sub 9</td><td>Kit de connecteurs pour IP20</td><td>130B1112</td></tr>
<tr><td>Kit d'entrée supérieure Profibus</td><td>Kit d'entrée supérieure pour connexion Profibus - protections de types D + E</td><td>176F1742</td></tr>
<tr><td>Blocs de raccordement</td><td>Blocs de raccordement à vis pour remplacer les bornes à ressort<br>1 sac de connecteurs à 10 broches, 1 sac de connecteurs à 6 broches et 1 sac de connecteurs à 3 broches</td><td>130B1116</td></tr>
<tr><td>Plaque arrière</td><td>A5 IP55/NEMA 12</td><td>130B1098</td></tr>
<tr><td>Plaque arrière</td><td>B1 IP21/IP55/NEMA 12</td><td>130B3383</td></tr>
<tr><td>Plaque arrière</td><td>B2 IP21/IP55/NEMA 12</td><td>130B3397</td></tr>
<tr><td>Plaque arrière</td><td>C1 IP21/IP55/NEMA 12</td><td>130B3910</td></tr>
<tr><td>Plaque arrière</td><td>C2 IP21/IP55/NEMA 12</td><td>130B3911</td></tr>
<tr><td>Plaque arrière</td><td>A5 IP66</td><td>130B3242</td></tr>
<tr><td>Plaque arrière</td><td>B1 IP66</td><td>130B3434</td></tr>
<tr><td>Plaque arrière</td><td>B2 IP66</td><td>130B3465</td></tr>
<tr><td>Plaque arrière</td><td>C1 IP66</td><td>130B3468</td></tr>
<tr><td>Plaque arrière</td><td>C2 IP66</td><td>130B3491</td></tr>
<tr><td colspan="3"><strong>LCP et kits</strong></td></tr>
<tr><td>LCP 101</td><td>Panneau de commande local numérique (NLCP)</td><td>130B1124</td></tr>
<tr><td>102</td><td>Panneau de commande local graphique (GLCP)</td><td>130B1107</td></tr>
<tr><td>Câble du</td><td>Câble du séparé, 3 m</td><td>175Z0929</td></tr>
<tr><td>Kit</td><td>Kit de montage du panneau comprenant LCP graphique, fixations, câble de 3 m et joint</td><td>130B1113</td></tr>
<tr><td>Kit LCP</td><td>Kit de montage du panneau comprenant LCP numérique, fixations et joint</td><td>130B1114</td></tr>
<tr><td>Kit</td><td>Kit de montage du panneau pour tous les LCP, comprenant fixations, câble de 3 m et joint</td><td>130B1117</td></tr>
</table>
</div>

<span id="page-79"></span>

#### Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th><strong>Référence</strong></th></tr>
<tr><td colspan="3"><strong>Matériel divers I</strong></td></tr>
<tr><td>Kit</td><td>Kit de montage avant, protections IP55</td><td>130B1129</td></tr>
<tr><td>Kit</td><td>Kit de montage du panneau pour tous les LCP, comprenant fixations et joint, sans câble</td><td>130B1170</td></tr>
</table>
</div>

**Tableau 4.3 Il est possible de commander les options en tant qu'options incorporées en usine, voir les informations concernant les commandes.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th><strong>Commentaires</strong></th></tr>
<tr><td colspan="2"><strong>Option pour emplacement A</strong></td><td><strong>Référence Tropicalisé</strong></td></tr>
<tr><td>MCA 101</td><td>Option Profibus DP V0/V1</td><td>130B1200</td></tr>
<tr><td>MCA 104</td><td>Option DeviceNet</td><td>130B1202</td></tr>
<tr><td>MCA 108</td><td>LonWorks</td><td>130B1206</td></tr>
<tr><td>MCA 109</td><td>Passerelle BACnet pour intégration. Ne pas utiliser avec la carte MCB 105 d'option relais.</td><td>130B1244</td></tr>
<tr><td>MCA 120</td><td>Profinet</td><td>130B1135</td></tr>
<tr><td>MCA 121</td><td>Ethernet</td><td>130B1219</td></tr>
<tr><td colspan="3"><strong>Options pour emplacement B</strong></td></tr>
<tr><td>MCB 101</td><td>Usage général option entrée/sortie</td><td></td></tr>
<tr><td>MCB 105</td><td>Option de relais</td><td></td></tr>
<tr><td>MCB 109</td><td>Option d'E/S analogiques et batterie de secours pour horloge en temps réel</td><td>130B1243</td></tr>
<tr><td>MCB 112</td><td>PTC ATEX</td><td>130B1137</td></tr>
<tr><td rowspan="2">MCB 114</td><td>Entrée de capteur - non tropicalisée</td><td>130B1172</td></tr>
<tr><td>Entrée de capteur - tropicalisée</td><td>130B1272</td></tr>
<tr><td colspan="3"><strong>Option pour D</strong></td></tr>
<tr><td>MCB 107</td><td>Secours 24 V CC</td><td>130B1208</td></tr>
<tr><td colspan="3"><strong>Options externes</strong></td></tr>
<tr><td>Ethernet IP</td><td>Ethernet maître</td><td></td></tr>
</table>
</div>

**Tableau 4.4 Informations pour la commande d'options**

Pour obtenir des informations concernant la compatibilité des options de bus de terrain et d'application avec des versions logicielles moins récentes, contacter le distributeur Danfoss.

<span id="page-80"></span>

#### Commande

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th colspan="2"></th></tr>
<tr><td colspan="2"><strong>Pièces de rechange</strong></td><td><strong>Référence</strong></td><td><strong>Commentaires</strong></td></tr>
<tr><td>Carte de commande FC</td><td>Avec fonction d'arrêt de sécurité</td><td>130B1150</td><td></td></tr>
<tr><td>Carte de commande FC</td><td>Sans fonction d'arrêt de sécurité</td><td>130B1151</td><td></td></tr>
<tr><td>Ventilateur A2</td><td>Ventilateur, protection de type A2</td><td>130B1009</td><td></td></tr>
<tr><td>Ventilateur A3</td><td>Ventilateur, protection de type A3</td><td>130B1010</td><td></td></tr>
<tr><td>Ventilateur A5</td><td>Ventilateur, protection de type A5</td><td>130B1017</td><td></td></tr>
<tr><td>Ventilateur B1</td><td>Ventilateur externe, protection de type B1</td><td>130B3407</td><td></td></tr>
<tr><td>Ventilateur B2</td><td>Ventilateur externe, protection de type B2</td><td>130B3406</td><td></td></tr>
<tr><td>Ventilateur B3</td><td>Ventilateur externe, protection de type B3</td><td>130B3563</td><td></td></tr>
<tr><td>Ventilateur B4</td><td>Ventilateur externe, 18,5/22 kW</td><td>130B3699</td><td></td></tr>
<tr><td>Ventilateur B4</td><td>Ventilateur externe, 22/30 kW</td><td>130B3701</td><td></td></tr>
<tr><td>Ventilateur C1</td><td>Ventilateur externe, protection de type C1</td><td>130B3865</td><td></td></tr>
<tr><td>Ventilateur C2</td><td>Ventilateur externe, protection de type C2</td><td>130B3867</td><td></td></tr>
<tr><td>Ventilateur C3</td><td>Ventilateur externe, protection de type C3</td><td>130B4292</td><td></td></tr>
<tr><td>Ventilateur C4</td><td>Ventilateur externe, protection de type C4</td><td>130B4294</td><td></td></tr>
<tr><td colspan="4"><strong>Matériel divers II</strong></td></tr>
<tr><td>Sac d'accessoires A2</td><td>Sac d'accessoires, protection de type A2</td><td>130B1022</td><td></td></tr>
<tr><td>Sac d'accessoires A3</td><td>Sac d'accessoires, protection de type A3</td><td>130B1022</td><td></td></tr>
<tr><td>Sac d'accessoires A4</td><td>Sac d'accessoires pour châssis A4 sans filetage</td><td>130B0536</td><td></td></tr>
<tr><td>Sac d'accessoires A5</td><td>Sac d'accessoires, protection de type A5</td><td>130B1023</td><td></td></tr>
<tr><td>Sac d'accessoires B1</td><td>Sac d'accessoires, protection de type B1</td><td>130B2060</td><td></td></tr>
<tr><td>Sac d'accessoires B2</td><td>Sac d'accessoires, protection de type B2</td><td>130B2061</td><td></td></tr>
<tr><td>Sac d’accessoires B3</td><td>Sac d'accessoires, protection de type B3</td><td>130B0980</td><td></td></tr>
<tr><td>Sac d’accessoires B4</td><td>Sac d'accessoires, protection de type B4</td><td>130B1300</td><td>Petit</td></tr>
<tr><td>Sac d’accessoires B4</td><td>Sac d'accessoires, protection de type B4</td><td>130B1301</td><td>Grand</td></tr>
<tr><td>Sac d'accessoires C1</td><td>Sac d'accessoires, protection de type C1</td><td>130B0046</td><td></td></tr>
<tr><td>Sac d'accessoires C2</td><td>Sac d'accessoires, protection de type C2</td><td>130B0047</td><td></td></tr>
<tr><td>Sac d'accessoires C3</td><td>Sac d'accessoires, protection de type C3</td><td>130B0981</td><td></td></tr>
<tr><td>Sac d'accessoires C4</td><td>Sac d'accessoires, protection de type C4</td><td>130B0982</td><td>Petit</td></tr>
<tr><td>Sac d'accessoires C4</td><td>Sac d'accessoires, protection de type C4</td><td>130B0983</td><td>Grand</td></tr>
</table>
</div>

**Tableau 4.5 Informations pour la commande d'accessoires**

<span id="page-81"></span>

### 4.2.2 Références : Filtres harmoniques

Les filtres harmoniques sont utilisés pour réduire les harmoniques du secteur.

- AHF 010 : distorsion de courant de 10 %

- AHF 005 : distorsion de courant de 5 %

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>IAHF,N [A]</strong></th><th rowspan="2"><strong>Moteur typique utilisé [kW]</strong></th><th colspan="2"><strong>Référence Danfoss</strong></th><th rowspan="2"><strong>Taille du variateur de fréquence</strong></th></tr>
<tr><td><strong>AHF 005</strong></td><td><strong>AHF 010</strong></td></tr>
<tr><td>10</td><td>1,1-4</td><td>175G6600</td><td>175G6622</td><td>P1K1, P4K0</td></tr>
<tr><td>19</td><td>5.5-7.5</td><td>175G6601</td><td>175G6623</td><td>P5K5-P7K5</td></tr>
<tr><td>26</td><td>11</td><td>175G6602</td><td>175G6624</td><td>P11K</td></tr>
<tr><td>35</td><td>15-18,5</td><td>175G6603</td><td>175G6625</td><td>P15K-P18K</td></tr>
<tr><td>43</td><td>22</td><td>175G6604</td><td>175G6626</td><td>P22K</td></tr>
<tr><td>72</td><td>30-37</td><td>175G6605</td><td>175G6627</td><td>P30K-P37K</td></tr>
<tr><td>101</td><td>45-55</td><td>175G6606</td><td>175G6628</td><td>P45K-P55K</td></tr>
<tr><td>144</td><td>75</td><td>175G6607</td><td>175G6629</td><td>P75K</td></tr>
<tr><td>180</td><td>90</td><td>175G6608</td><td>175G6630</td><td>P90K</td></tr>
<tr><td>217</td><td>110</td><td>175G6609</td><td>175G6631</td><td>P110</td></tr>
<tr><td>289</td><td>132</td><td>175G6610</td><td>175G6632</td><td>P132-P160</td></tr>
<tr><td>324</td><td>160</td><td>175G6611</td><td>175G6633</td><td></td></tr>
<tr><td>370</td><td>200</td><td>175G6688</td><td>175G6691</td><td>P200</td></tr>
<tr><td>506</td><td>250</td><td>175G6609<br>+ 175G6610</td><td>175G6631<br>+ 175G6632</td><td>P250</td></tr>
<tr><td>578</td><td>315</td><td>2x 175G6610</td><td>2x 175G6632</td><td>P315</td></tr>
<tr><td>648</td><td>355</td><td>2x175G6611</td><td>2x175G6633</td><td>P355</td></tr>
<tr><td>694</td><td>400</td><td>175G6611<br>+ 175G6688</td><td>175G6633<br>+ 175G6691</td><td>P400</td></tr>
<tr><td>740</td><td>450</td><td>2x175G6688</td><td>2x175G6691</td><td>P450</td></tr>
</table>
</div>

**Tableau 4.6 380-415 V CA, 50 Hz**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>IAHF,N [A]</strong></th><th rowspan="2"><strong>Moteur typique utilisé [HP]</strong></th><th colspan="2"><strong>Référence Danfoss</strong></th><th rowspan="2"><strong>Taille du variateur de fréquence</strong></th></tr>
<tr><td><strong>AHF 005</strong></td><td><strong>AHF 010</strong></td></tr>
<tr><td>10</td><td>1,1-4</td><td>130B2540</td><td>130B2541</td><td>P1K1-P4K0</td></tr>
<tr><td>19</td><td>5.5-7.5</td><td>130B2460</td><td>130B2472</td><td>P5K5-P7K5</td></tr>
<tr><td>26</td><td>11</td><td>130B2461</td><td>130B2473</td><td>P11K</td></tr>
<tr><td>35</td><td>15-18,5</td><td>130B2462</td><td>130B2474</td><td>P15K, P18K</td></tr>
<tr><td>43</td><td>22</td><td>130B2463</td><td>130B2475</td><td>P22K</td></tr>
<tr><td>72</td><td>30-37</td><td>130B2464</td><td>130B2476</td><td>P30K-P37K</td></tr>
<tr><td>101</td><td>45-55</td><td>130B2465</td><td>130B2477</td><td>P45K-P55K</td></tr>
<tr><td>144</td><td>75</td><td>130B2466</td><td>130B2478</td><td>P75K</td></tr>
<tr><td>180</td><td>90</td><td>130B2467</td><td>130B2479</td><td>P90K</td></tr>
<tr><td>217</td><td>110</td><td>130B2468</td><td>130B2480</td><td>P110</td></tr>
<tr><td>289</td><td>132</td><td>130B2469</td><td>130B2481</td><td>P132</td></tr>
<tr><td>324</td><td>160</td><td>130B2470</td><td>130B2482</td><td>P160</td></tr>
<tr><td>370</td><td>200</td><td>130B2471</td><td>130B2483</td><td>P200</td></tr>
<tr><td>506</td><td>250</td><td>130B2468<br>+ 130B2469</td><td>130B2480<br>+ 130B2481</td><td>P250</td></tr>
<tr><td>578</td><td>315</td><td>2x 130B2469</td><td>2x 130B2481</td><td>P315</td></tr>
<tr><td>648</td><td>355</td><td>2x130B2470</td><td>2x130B2482</td><td>P355</td></tr>
<tr><td>694</td><td>400</td><td>130B2470<br>+ 130B2471</td><td>130B2482<br>+ 130B2483</td><td>P400</td></tr>
<tr><td>740</td><td>450</td><td>2x130B2471</td><td>130B2483</td><td>P450</td></tr>
</table>
</div>

**Tableau 4.7 380-415 V CA, 60 Hz**

<span id="page-82"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>IAHF,N [A]</strong></th><th rowspan="2"><strong>Moteur typique utilisé [HP]</strong></th><th colspan="2"><strong>Référence Danfoss</strong></th><th rowspan="2"><strong>Taille du variateur de fréquence</strong></th></tr>
<tr><td><strong>AHF 005</strong></td><td><strong>AHF 010</strong></td></tr>
<tr><td>10</td><td>1.5-7.5</td><td>130B2538</td><td>130B2539</td><td>P1K1-P5K5</td></tr>
<tr><td>19</td><td>10-15</td><td>175G6612</td><td>175G6634</td><td>P7K5-P11K</td></tr>
<tr><td>26</td><td>20</td><td>175G6613</td><td>175G6635</td><td>P15K</td></tr>
<tr><td>35</td><td>25-30</td><td>175G6614</td><td>175G6636</td><td>P18K-P22K</td></tr>
<tr><td>43</td><td>40</td><td>175G6615</td><td>175G6637</td><td>P30K</td></tr>
<tr><td>72</td><td>50-60</td><td>175G6616</td><td>175G6638</td><td>P37K-P45K</td></tr>
<tr><td>101</td><td>75</td><td>175G6617</td><td>175G6639</td><td>P55K</td></tr>
<tr><td>144</td><td>100-125</td><td>175G6618</td><td>175G6640</td><td>P75K-P90K</td></tr>
<tr><td>180</td><td>150</td><td>175G6619</td><td>175G6641</td><td>P110</td></tr>
<tr><td>217</td><td>200</td><td>175G6620</td><td>175G6642</td><td>P132</td></tr>
<tr><td>289</td><td>250</td><td>175G6621</td><td>175G6643</td><td>P160</td></tr>
<tr><td>370</td><td>350</td><td>175G6690</td><td>175G6693</td><td>P200</td></tr>
<tr><td>434</td><td>350</td><td>2x175G6620</td><td>2x175G6642</td><td>P250</td></tr>
<tr><td>506</td><td>450</td><td>175G6620 + 175G6621</td><td>175G6642 + 175G6643</td><td>P315</td></tr>
<tr><td>578</td><td>500</td><td>2x 175G6621</td><td>2x 175G6643</td><td>P355</td></tr>
<tr><td>648</td><td>550-600</td><td>2x175G6689</td><td>2x175G6692</td><td>P400</td></tr>
<tr><td>694</td><td>600</td><td>175G6689 + 175G6690</td><td>175G6692 + 175G6693</td><td>P450</td></tr>
<tr><td>740</td><td>650</td><td>2x175G6690</td><td>2x175G6693</td><td>P500</td></tr>
</table>
</div>

**Tableau 4.8 440-480 V CA, 60 Hz**

La correspondance variateur de fréquence/filtre est préalablement calculée d'après une tension de 400 V/480 V, une charge moteur typique (quadripolaire) et un couple de 110 %.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>IAHF,N [A]</strong></th><th rowspan="2"><strong>Moteur typique utilisé [kW]</strong></th><th colspan="2"><strong>Référence Danfoss</strong></th><th rowspan="2"><strong>Taille du variateur de fréquence</strong></th></tr>
<tr><td><strong>AHF 005</strong></td><td><strong>AHF 010</strong></td></tr>
<tr><td>10</td><td>1.1-7.5</td><td>175G6644</td><td>175G6656</td><td>P1K1-P7K5</td></tr>
<tr><td>19</td><td>11</td><td>175G6645</td><td>175G6657</td><td>P11K</td></tr>
<tr><td>26</td><td>15-18,5</td><td>175G6646</td><td>175G6658</td><td>P15K-P18K</td></tr>
<tr><td>35</td><td>22</td><td>175G6647</td><td>175G6659</td><td>P22K</td></tr>
<tr><td>43</td><td>30</td><td>175G6648</td><td>175G6660</td><td>P30K</td></tr>
<tr><td>72</td><td>37-45</td><td>175G6649</td><td>175G6661</td><td>P45K-P55K</td></tr>
<tr><td>101</td><td>55</td><td>175G6650</td><td>175G6662</td><td>P75K</td></tr>
<tr><td>144</td><td>75-90</td><td>175G6651</td><td>175G6663</td><td>P90K-P110</td></tr>
<tr><td>180</td><td>110</td><td>175G6652</td><td>175G6664</td><td>P132</td></tr>
<tr><td>217</td><td>132</td><td>175G6653</td><td>175G6665</td><td>P160</td></tr>
<tr><td>289</td><td>160-200</td><td>175G6654</td><td>175G6666</td><td>P200-P250</td></tr>
<tr><td>324</td><td>250</td><td>175G6655</td><td>175G6667</td><td>P315</td></tr>
<tr><td>397</td><td>315</td><td>175G6652 + 175G6653</td><td>175G6641 + 175G6665</td><td>P400</td></tr>
<tr><td>434</td><td>355</td><td>2x175G6653</td><td>2x175G6665</td><td>P450</td></tr>
<tr><td>506</td><td>400</td><td>175G6653 + 175G6654</td><td>175G6665 + 175G6666</td><td>P500</td></tr>
<tr><td>578</td><td>450</td><td>2X 175G6654</td><td>2X 175G6666</td><td>P560</td></tr>
<tr><td>613</td><td>500</td><td>175G6654 + 175G6655</td><td>175G6666 + 175G6667</td><td>P630</td></tr>
</table>
</div>

**Tableau 4.9 500-525 V CA, 50 Hz**

<span id="page-83"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>IAHF,N [A]</strong></th><th rowspan="2"><strong>Moteur typique utilisé [kW]</strong></th><th colspan="2"><strong>Référence Danfoss</strong></th><th rowspan="2"><strong>Taille du variateur de fréquence</strong></th></tr>
<tr><td><strong>AHF 005</strong></td><td><strong>AHF 010</strong></td></tr>
<tr><td>43</td><td>45</td><td>130B2328</td><td>130B2293</td><td></td></tr>
<tr><td>72</td><td>45-55</td><td>130B2330</td><td>130B2295</td><td>P37K-P45K</td></tr>
<tr><td>101</td><td>75-90</td><td>130B2331</td><td>130B2296</td><td>P55K-P75K</td></tr>
<tr><td>144</td><td>110</td><td>130B2333</td><td>130B2298</td><td>P90K-P110</td></tr>
<tr><td>180</td><td>132</td><td>130B2334</td><td>130B2299</td><td>P132</td></tr>
<tr><td>217</td><td>160</td><td>130B2335</td><td>130B2300</td><td>P160</td></tr>
<tr><td>288</td><td>200-250</td><td>2x130B2333</td><td>130B2301</td><td>P200-P250</td></tr>
<tr><td>324</td><td>315</td><td>130B2334 + 130B2335</td><td>130B2302</td><td>P315</td></tr>
<tr><td>397</td><td>400</td><td>130B2334 + 130B2335</td><td>130B2299 + 130B2300</td><td>P400</td></tr>
<tr><td>434</td><td>450</td><td>2x130B2335</td><td>2x130B2300</td><td>P450</td></tr>
<tr><td>505</td><td>500</td><td>*</td><td>130B2300 + 130B2301</td><td>P500</td></tr>
<tr><td>576</td><td>560</td><td>*</td><td>2x130B2301</td><td>P560</td></tr>
<tr><td>612</td><td>630</td><td>*</td><td>130B2301 + 130B2300</td><td>P630</td></tr>
<tr><td>730</td><td>710</td><td>*</td><td>2x130B2302</td><td>P710</td></tr>
</table>
</div>

**Tableau 4.10 690 V CA, 50 Hz**

* Pour les courants plus élevés, merci de contacter Danfoss.

<span id="page-84"></span>

### 4.2.3 Références : modules de filtre sinus, 200-500 V CA

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>Taille du variateur de fréquence</strong></th><th rowspan="2"><strong>Fréquence de commutation minimale [kHz]</strong></th><th rowspan="2"><strong>Fréquence de sortie max. [Hz]</strong></th><th rowspan="2"><strong>Référence IP20</strong></th><th rowspan="2"><strong>Référence IP00</strong></th><th rowspan="2"><strong>Courant filtre nominal à 50 Hz [A]</strong></th></tr>
<tr><td><strong>200-240 [V CA]</strong></td><td><strong>380-440 [V CA]</strong></td><td><strong>440-480 [V CA]</strong></td></tr>
<tr><td></td><td>P1K1</td><td>P1K1</td><td>5</td><td>120</td><td>130B2441</td><td>130B2406</td><td>4,5</td></tr>
<tr><td></td><td>P1K5</td><td>P1K5</td><td>5</td><td>120</td><td>130B2441</td><td>130B2406</td><td>4,5</td></tr>
<tr><td></td><td>P2K2</td><td>P2K2</td><td>5</td><td>120</td><td>130B2443</td><td>130B2408</td><td>8</td></tr>
<tr><td>P1K5</td><td>P3K0</td><td>P3K0</td><td>5</td><td>120</td><td>130B2443</td><td>130B2408</td><td>8</td></tr>
<tr><td></td><td>P4K0</td><td>P4K0</td><td>5</td><td>120</td><td>130B2444</td><td>130B2409</td><td>10</td></tr>
<tr><td>P2K2</td><td>P5K5</td><td>P5K5</td><td>5</td><td>120</td><td>130B2446</td><td>130B2411</td><td>17</td></tr>
<tr><td>P3K0</td><td>P7K5</td><td>P7K5</td><td>5</td><td>120</td><td>130B2446</td><td>130B2411</td><td>17</td></tr>
<tr><td>P4K0</td><td></td><td></td><td>5</td><td>120</td><td>130B2446</td><td>130B2411</td><td>17</td></tr>
<tr><td>P5K5</td><td>P11K</td><td>P11K</td><td>4</td><td>100</td><td>130B2447</td><td>130B2412</td><td>24</td></tr>
<tr><td>P7K5</td><td>P15K</td><td>P15K</td><td>4</td><td>100</td><td>130B2448</td><td>130B2413</td><td>38</td></tr>
<tr><td></td><td>P18K</td><td>P18K</td><td>4</td><td>100</td><td>130B2448</td><td>130B2413</td><td>38</td></tr>
<tr><td>P11K</td><td>P22K</td><td>P22K</td><td>4</td><td>100</td><td>130B2307</td><td>130B2281</td><td>48</td></tr>
<tr><td>P15K</td><td>P30K</td><td>P30K</td><td>3</td><td>100</td><td>130B2308</td><td>130B2282</td><td>62</td></tr>
<tr><td>P18K</td><td>P37K</td><td>P37K</td><td>3</td><td>100</td><td>130B2309</td><td>130B2283</td><td>75</td></tr>
<tr><td>P22K</td><td>P45K</td><td>P55K</td><td>3</td><td>100</td><td>130B2310</td><td>130B2284</td><td>115</td></tr>
<tr><td>P30K</td><td>P55K</td><td>P75K</td><td>3</td><td>100</td><td>130B2310</td><td>130B2284</td><td>115</td></tr>
<tr><td>P37K</td><td>P75K</td><td>P90K</td><td>3</td><td>100</td><td>130B2311</td><td>130B2285</td><td>180</td></tr>
<tr><td>P45K</td><td>P90K</td><td>P110</td><td>3</td><td>100</td><td>130B2311</td><td>130B2285</td><td>180</td></tr>
<tr><td></td><td>P110</td><td>P132</td><td>3</td><td>100</td><td>130B2312</td><td>130B2286</td><td>260</td></tr>
<tr><td></td><td>P132</td><td>P160</td><td>3</td><td>100</td><td>130B2313</td><td>130B2287</td><td>260</td></tr>
<tr><td></td><td>P160</td><td>P200</td><td>3</td><td>100</td><td>130B2313</td><td>130B2287</td><td>410</td></tr>
<tr><td></td><td>P200</td><td>P250</td><td>3</td><td>100</td><td>130B2314</td><td>130B2288</td><td>410</td></tr>
<tr><td></td><td>P250</td><td>P315</td><td>3</td><td>100</td><td>130B2314</td><td>130B2288</td><td>480</td></tr>
<tr><td></td><td>P315</td><td>P315</td><td>2</td><td>100</td><td>130B2315</td><td>130B2289</td><td>660</td></tr>
<tr><td></td><td>P355</td><td>P355</td><td>2</td><td>100</td><td>130B2315</td><td>130B2289</td><td>660</td></tr>
<tr><td></td><td>P400</td><td>P400</td><td>2</td><td>100</td><td>130B2316</td><td>130B2290</td><td>750</td></tr>
<tr><td></td><td></td><td>P450</td><td>2</td><td>100</td><td>130B2316</td><td>130B2290</td><td>750</td></tr>
<tr><td></td><td>P450</td><td>P500</td><td>2</td><td>100</td><td>130B2317</td><td>130B2291</td><td>880</td></tr>
<tr><td></td><td>P500</td><td>P560</td><td>2</td><td>100</td><td>130B2317</td><td>130B2291</td><td>880</td></tr>
<tr><td></td><td>P560</td><td>P630</td><td>2</td><td>100</td><td>130B2318</td><td>130B2292</td><td>1200</td></tr>
<tr><td></td><td>P630</td><td>P710</td><td>2</td><td>100</td><td>130B2318</td><td>130B2292</td><td>1200</td></tr>
<tr><td></td><td>P710</td><td>P800</td><td>2</td><td>100</td><td>2x130B2317</td><td>2x130B2291</td><td>1500</td></tr>
<tr><td></td><td>P800</td><td>P1M0</td><td>2</td><td>100</td><td>2x130B2317</td><td>2x130B2291</td><td>1500</td></tr>
<tr><td></td><td>P1M0</td><td></td><td>2</td><td>100</td><td>2x130B2318</td><td>2x130B2292</td><td>1700</td></tr>
</table>
</div>

**Tableau 4.11 Alimentation secteur 3 x 200 à 480 V CA**

En cas d'utilisation de filtres sinus, la fréquence de commutation doit respecter les spécifications du filtre au par. 14-01 Fréq. commut.

**AVIS!**

<span id="page-85"></span>

### 4.2.4 Références : modules de filtre sinus, 525-600/690 V CA

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Taille du variateur de fréquence</strong></th><th rowspan="2"><strong>Fréquence de commutation minimale [kHz]</strong></th><th rowspan="2"><strong>Fréquence de sortie max. [Hz]</strong></th><th rowspan="2"><strong>Référence IP20</strong></th><th rowspan="2"><strong>Référence IP00</strong></th><th rowspan="2"><strong>Courant filtre nominal à 50 Hz [A]</strong></th></tr>
<tr><td><strong>525-600 [V CA]</strong></td><td><strong>690 [V CA]</strong></td></tr>
<tr><td>P1K1</td><td></td><td>2</td><td>100</td><td>130B2341</td><td>130B2321</td><td>13</td></tr>
<tr><td>P1K5</td><td></td><td>2</td><td>100</td><td>130B2341</td><td>130B2321</td><td>13</td></tr>
<tr><td>P2K2</td><td></td><td>2</td><td>100</td><td>130B2341</td><td>130B2321</td><td>13</td></tr>
<tr><td>P3K0</td><td></td><td>2</td><td>100</td><td>130B2341</td><td>130B2321</td><td>13</td></tr>
<tr><td>P4K0</td><td></td><td>2</td><td>100</td><td>130B2341</td><td>130B2321</td><td>13</td></tr>
<tr><td>P5K5</td><td></td><td>2</td><td>100</td><td>130B2341</td><td>130B2321</td><td>13</td></tr>
<tr><td>P7K5</td><td></td><td>2</td><td>100</td><td>130B2341</td><td>130B2321</td><td>13</td></tr>
<tr><td>P11K</td><td></td><td>2</td><td>100</td><td>130B2342</td><td>130B2322</td><td>28</td></tr>
<tr><td>P15K</td><td></td><td>2</td><td>100</td><td>130B2342</td><td>130B2322</td><td>28</td></tr>
<tr><td>P18K</td><td></td><td>2</td><td>100</td><td>130B2342</td><td>130B2322</td><td>28</td></tr>
<tr><td>P22K</td><td></td><td>2</td><td>100</td><td>130B2342</td><td>130B2322</td><td>28</td></tr>
<tr><td>P30K</td><td></td><td>2</td><td>100</td><td>130B2343</td><td>130B2323</td><td>45</td></tr>
<tr><td>P37K</td><td>P45K</td><td>2</td><td>100</td><td>130B2344</td><td>130B2324</td><td>76</td></tr>
<tr><td>P45K</td><td>P55K</td><td>2</td><td>100</td><td>130B2344</td><td>130B2324</td><td>76</td></tr>
<tr><td>P55K</td><td>P75K</td><td>2</td><td>100</td><td>130B2345</td><td>130B2325</td><td>115</td></tr>
<tr><td>P75K</td><td>P90K</td><td>2</td><td>100</td><td>130B2345</td><td>130B2325</td><td>115</td></tr>
<tr><td>P90K</td><td>P110</td><td>2</td><td>100</td><td>130B2346</td><td>130B2326</td><td>165</td></tr>
<tr><td></td><td>P132</td><td>2</td><td>100</td><td>130B2346</td><td>130B2326</td><td>165</td></tr>
<tr><td></td><td>P160</td><td>2</td><td>100</td><td>130B2347</td><td>130B2327</td><td>260</td></tr>
<tr><td></td><td>P200</td><td>2</td><td>100</td><td>130B2347</td><td>130B2327</td><td>260</td></tr>
<tr><td></td><td>P250</td><td>2</td><td>100</td><td>130B2348</td><td>130B2329</td><td>303</td></tr>
<tr><td></td><td>P315</td><td>2</td><td>100</td><td>130B2370</td><td>130B2341</td><td>430</td></tr>
<tr><td></td><td>P355</td><td>1,5</td><td>100</td><td>130B2370</td><td>130B2341</td><td>430</td></tr>
<tr><td></td><td>P400</td><td>1,5</td><td>100</td><td>130B2370</td><td>130B2341</td><td>430</td></tr>
<tr><td></td><td>P450</td><td>1,5</td><td>100</td><td>130B2371</td><td>130B2342</td><td>530</td></tr>
<tr><td></td><td>P500</td><td>1,5</td><td>100</td><td>130B2371</td><td>130B2342</td><td>530</td></tr>
<tr><td></td><td>P560</td><td>1,5</td><td>100</td><td>130B2381</td><td>130B2337</td><td>660</td></tr>
<tr><td></td><td>P630</td><td>1,5</td><td>100</td><td>130B2381</td><td>130B2337</td><td>660</td></tr>
<tr><td></td><td>P710</td><td>1,5</td><td>100</td><td>130B2382</td><td>130B2338</td><td>765</td></tr>
<tr><td></td><td>P800</td><td>1,5</td><td>100</td><td>130B2383</td><td>130B2339</td><td>940</td></tr>
<tr><td></td><td>P900</td><td>1,5</td><td>100</td><td>130B2383</td><td>130B2339</td><td>940</td></tr>
<tr><td></td><td>P1M0</td><td>1,5</td><td>100</td><td>130B2384</td><td>130B2340</td><td>1320</td></tr>
<tr><td></td><td>P1M2</td><td>1,5</td><td>100</td><td>130B2384</td><td>130B2340</td><td>1320</td></tr>
<tr><td></td><td>P1M4</td><td>1,5</td><td>100</td><td>2x130B2382</td><td>2x130B2338</td><td>1479</td></tr>
</table>
</div>

**Tableau 4.12 Alimentation secteur 3 x 525-690 V CA**

**AVIS!**

**En cas d'utilisation de filtres sinus, la fréquence de commutation doit respecter les spécifications du filtre au par. 14-01 Fréq. commut.**

**AVIS!**

<span id="page-86"></span>

### 4.2.5 Références : filtres du/dt, 380-480 V CA

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Taille du variateur de fréquence</strong></th><th rowspan="2"><strong>Fréquence de commutation minimale [kHz]</strong></th><th rowspan="2"><strong>Fréquence de sortie max. [Hz]</strong></th><th rowspan="2"><strong>Référence IP20</strong></th><th rowspan="2"><strong>Référence IP00</strong></th><th rowspan="2"><strong>Courant filtre nominal à 50 Hz [A]</strong></th></tr>
<tr><td><strong>380-439 [V CA]</strong></td><td><strong>440-480 [V CA]</strong></td></tr>
<tr><td>P11K</td><td>P11K</td><td>4</td><td>100</td><td>130B2396</td><td>130B2385</td><td>24</td></tr>
<tr><td>P15K</td><td>P15K</td><td>4</td><td>100</td><td>130B2397</td><td>130B2386</td><td>45</td></tr>
<tr><td>P18K</td><td>P18K</td><td>4</td><td>100</td><td>130B2397</td><td>130B2386</td><td>45</td></tr>
<tr><td>P22K</td><td>P22K</td><td>4</td><td>100</td><td>130B2397</td><td>130B2386</td><td>45</td></tr>
<tr><td>P30K</td><td>P30K</td><td>3</td><td>100</td><td>130B2398</td><td>130B2387</td><td>75</td></tr>
<tr><td>P37K</td><td>P37K</td><td>3</td><td>100</td><td>130B2398</td><td>130B2387</td><td>75</td></tr>
<tr><td>P45K</td><td>P45K</td><td>3</td><td>100</td><td>130B2399</td><td>130B2388</td><td>110</td></tr>
<tr><td>P55K</td><td>P55K</td><td>3</td><td>100</td><td>130B2399</td><td>130B2388</td><td>110</td></tr>
<tr><td>P75K</td><td>P75K</td><td>3</td><td>100</td><td>130B2400</td><td>130B2389</td><td>182</td></tr>
<tr><td>P90K</td><td>P90K</td><td>3</td><td>100</td><td>130B2400</td><td>130B2389</td><td>182</td></tr>
<tr><td>P110</td><td>P110</td><td>3</td><td>100</td><td>130B2401</td><td>130B2390</td><td>280</td></tr>
<tr><td>P132</td><td>P132</td><td>3</td><td>100</td><td>130B2401</td><td>130B2390</td><td>280</td></tr>
<tr><td>P160</td><td>P160</td><td>3</td><td>100</td><td>130B2402</td><td>130B2391</td><td>400</td></tr>
<tr><td>P200</td><td>P200</td><td>3</td><td>100</td><td>130B2402</td><td>130B2391</td><td>400</td></tr>
<tr><td>P250</td><td>P250</td><td>3</td><td>100</td><td>130B2277</td><td>130B2275</td><td>500</td></tr>
<tr><td>P315</td><td>P315</td><td>2</td><td>100</td><td>130B2278</td><td>130B2276</td><td>750</td></tr>
<tr><td>P355</td><td>P355</td><td>2</td><td>100</td><td>130B2278</td><td>130B2276</td><td>750</td></tr>
<tr><td>P400</td><td>P400</td><td>2</td><td>100</td><td>130B2278</td><td>130B2276</td><td>750</td></tr>
<tr><td></td><td>P450</td><td>2</td><td>100</td><td>130B2278</td><td>130B2276</td><td>750</td></tr>
<tr><td>P450</td><td>P500</td><td>2</td><td>100</td><td>130B2405</td><td>130B2393</td><td>910</td></tr>
<tr><td>P500</td><td>P560</td><td>2</td><td>100</td><td>130B2405</td><td>130B2393</td><td>910</td></tr>
<tr><td>P560</td><td>P630</td><td>2</td><td>100</td><td>130B2407</td><td>130B2394</td><td>1500</td></tr>
<tr><td>P630</td><td>P710</td><td>2</td><td>100</td><td>130B2407</td><td>130B2394</td><td>1500</td></tr>
<tr><td>P710</td><td>P800</td><td>2</td><td>100</td><td>130B2407</td><td>130B2394</td><td>1500</td></tr>
<tr><td>P800</td><td>P1M0</td><td>2</td><td>100</td><td>130B2407</td><td>130B2394</td><td>1500</td></tr>
<tr><td>P1M0</td><td></td><td>2</td><td>100</td><td>130B2410</td><td>130B2395</td><td>2300</td></tr>
</table>
</div>

**Tableau 4.13 Alimentation secteur 3 x 380 à 3 x 480 V CA**

**AVIS!**

<span id="page-87"></span>

### 4.2.6 Références : filtres du/dt, 525-600/690 V CA

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Taille du variateur de fréquence</strong></th><th rowspan="2"><strong>Fréquence de commutation minimale [kHz]</strong></th><th rowspan="2"><strong>Fréquence de sortie max. [Hz]</strong></th><th rowspan="2"><strong>Référence IP20</strong></th><th rowspan="2"><strong>Référence IP00</strong></th><th rowspan="2"><strong>Courant filtre nominal à 50 Hz [A]</strong></th></tr>
<tr><td><strong>525-600 [V CA]</strong></td><td><strong>690 [V CA]</strong></td></tr>
<tr><td>P1K1</td><td></td><td>4</td><td>100</td><td>130B2423</td><td>130B2414</td><td>28</td></tr>
<tr><td>P1K5</td><td></td><td>4</td><td>100</td><td>130B2423</td><td>130B2414</td><td>28</td></tr>
<tr><td>P2K2</td><td></td><td>4</td><td>100</td><td>130B2423</td><td>130B2414</td><td>28</td></tr>
<tr><td>P3K0</td><td></td><td>4</td><td>100</td><td>130B2423</td><td>130B2414</td><td>28</td></tr>
<tr><td>P4K0</td><td></td><td>4</td><td>100</td><td>130B2424</td><td>130B2415</td><td>45</td></tr>
<tr><td>P5K5</td><td></td><td>4</td><td>100</td><td>130B2424</td><td>130B2415</td><td>45</td></tr>
<tr><td>P7K5</td><td></td><td>3</td><td>100</td><td>130B2425</td><td>130B2416</td><td>75</td></tr>
<tr><td>P11K</td><td></td><td>3</td><td>100</td><td>130B2425</td><td>130B2416</td><td>75</td></tr>
<tr><td>P15K</td><td></td><td>3</td><td>100</td><td>130B2426</td><td>130B2417</td><td>115</td></tr>
<tr><td>P18K</td><td></td><td>3</td><td>100</td><td>130B2426</td><td>130B2417</td><td>115</td></tr>
<tr><td>P22K</td><td></td><td>3</td><td>100</td><td>130B2427</td><td>130B2418</td><td>165</td></tr>
<tr><td>P30K</td><td></td><td>3</td><td>100</td><td>130B2427</td><td>130B2418</td><td>165</td></tr>
<tr><td>P37K</td><td>P45K</td><td>3</td><td>100</td><td>130B2425</td><td>130B2416</td><td>75</td></tr>
<tr><td>P45K</td><td>P55K</td><td>3</td><td>100</td><td>130B2425</td><td>130B2416</td><td>75</td></tr>
<tr><td>P55K</td><td>P75K</td><td>3</td><td>100</td><td>130B2426</td><td>130B2417</td><td>115</td></tr>
<tr><td>P75K</td><td>P90K</td><td>3</td><td>100</td><td>130B2426</td><td>130B2417</td><td>115</td></tr>
<tr><td>P90K</td><td>P110</td><td>3</td><td>100</td><td>130B2427</td><td>130B2418</td><td>165</td></tr>
<tr><td></td><td>P132</td><td>2</td><td>100</td><td>130B2427</td><td>130B2418</td><td>165</td></tr>
<tr><td></td><td>P160</td><td>2</td><td>100</td><td>130B2428</td><td>130B2419</td><td>260</td></tr>
<tr><td></td><td>P200</td><td>2</td><td>100</td><td>130B2428</td><td>130B2419</td><td>260</td></tr>
<tr><td></td><td>P250</td><td>2</td><td>100</td><td>130B2429</td><td>130B2420</td><td>310</td></tr>
<tr><td></td><td>P315</td><td>2</td><td>100</td><td>130B2238</td><td>130B2235</td><td>430</td></tr>
<tr><td></td><td>P400</td><td>2</td><td>100</td><td>130B2238</td><td>130B2235</td><td>430</td></tr>
<tr><td></td><td>P450</td><td>2</td><td>100</td><td>130B2239</td><td>130B2236</td><td>530</td></tr>
<tr><td></td><td>P500</td><td>2</td><td>100</td><td>130B2239</td><td>130B2236</td><td>530</td></tr>
<tr><td></td><td>P560</td><td>2</td><td>100</td><td>130B2274</td><td>130B2280</td><td>630</td></tr>
<tr><td></td><td>P630</td><td>2</td><td>100</td><td>130B2274</td><td>130B2280</td><td>630</td></tr>
<tr><td></td><td>P710</td><td>2</td><td>100</td><td>130B2430</td><td>130B2421</td><td>765</td></tr>
<tr><td></td><td>P800</td><td>2</td><td>100</td><td>130B2431</td><td>130B2422</td><td>1350</td></tr>
<tr><td></td><td>P900</td><td>2</td><td>100</td><td>130B2431</td><td>130B2422</td><td>1350</td></tr>
<tr><td></td><td>P1M0</td><td>2</td><td>100</td><td>130B2431</td><td>130B2422</td><td>1350</td></tr>
<tr><td></td><td>P1M2</td><td>2</td><td>100</td><td>130B2431</td><td>130B2422</td><td>1350</td></tr>
<tr><td></td><td>P1M4</td><td>2</td><td>100</td><td>2x130B2430</td><td>2x130B2421</td><td>1530</td></tr>
</table>
</div>

**Tableau 4.14 Alimentation secteur 3 x 525 à 3 x 690 V CA**

**AVIS!**

**Voir aussi le Manuel de configuration du filtre de sortie.**

### 4.2.7 Références : Résistances de freinage

**AVIS!**

**Voir le Manuel de configuration de la résistance de freinage.**

<span id="page-88"></span>
