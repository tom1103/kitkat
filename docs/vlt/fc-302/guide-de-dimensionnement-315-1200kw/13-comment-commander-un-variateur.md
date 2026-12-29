# 13 Comment commander un variateur

## 13.1 Système de configuration du variateur

![](_img/p0215-05.png){width=632px}

**Tableau 13.1 Type de code string**

![](_img/p0215-07.png){width=311px}

**Tableau 13.2 Exemple de type de code de commande d'un variateur**

Configurer le variateur adapté à l'application en utilisant le système de configuration du variateur sur Internet. Le système de configuration du variateur se trouve sur le site [Internet : www.danfoss.com/drives. Le système de configu-](http://www.danfoss.com/drives) ration crée un type de code string et une référence de vente à 8 chiffres à envoyer au service commercial local. On peut aussi établir une liste de projet comportant plusieurs produits et l'envoyer à un représentant Danfoss.

Voici un exemple de type de code string :

FC-302P450T5E54H4CGCXXXSXXXXA0BXCXXXXD0

La signification des caractères de la chaîne est définie dans ce chapitre. Dans l’exemple ci-dessus, un variateur F3 est configuré avec les options suivantes :

- Filtre RFI

- Safe Torque Off avec relais Pilz

- PCB tropicalisé

- PROFIBUS DP V1

Les variateurs sont livrés automatiquement avec un ensemble de langues adapté à la région d'où provient la commande. Quatre ensembles régionaux de langues comprennent les langues suivantes :

#### Ensemble de langues 1

anglais, allemand, français, danois, néerlandais, espagnol, suédois, italien et finnois.

#### Ensemble de langues 2

anglais, allemand, chinois, coréen, japonais, thaïlandais, chinois traditionnel et indonésien bahasa.

#### Ensemble de langues 3

anglais, allemand, slovène, bulgare, serbe, roumain, hongrois, tchèque et russe.

#### Ensemble de langues 4

anglais, allemand, espagnol, anglais américain, grec, portugais brésilien, turc et polonais.

Pour commander des variateurs avec un autre ensemble de langues, contacter le bureau commercial local Danfoss.

<span id="page-216"></span>

### 13.1.1 Code de type de commande pour les boîtiers E1-E2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Option possible</strong></th></tr>
<tr><td>Groupe de produits</td><td>1–6</td><td>FC-302</td></tr>
<tr><td>Modèle</td><td>7–10</td><td>P315-P560</td></tr>
<tr><td>Tension secteur</td><td>11–12</td><td>T5 : 380-500 V CA<br>T7 : 525-690 V CA</td></tr>
<tr><td>Boîtier</td><td>13–15</td><td>E00 : IP20 (châssis – pour une installation dans une protection extérieure)<br>C00 : IP00/Châssis avec canal de ventilation arrière en acier inoxydable<br>E21 : IP21 (NEMA 1)<br>E54 : IP54 (NEMA 12)<br>E2M : IP21 (NEMA 1) avec blindage secteur<br>E5M : IP54 (NEMA 12) avec blindage secteur</td></tr>
<tr><td>Filtre RFI</td><td>16–17</td><td>H2 : ﬁltre RFI classe A2 (standard)<br>H4 : Filtre RFI classe A1<sup>1)</sup><br>B2 : variateur à 12 impulsions avec ﬁltre RFI, classe A2<br>B4 : variateur à 12 impulsions avec ﬁltre RFI, classe A1<br>N2 : LHD avec ﬁltre RFI, classe A2<br>N4 : LHD avec ﬁltre RFI, classe A1</td></tr>
<tr><td>Frein</td><td>18</td><td>B : IGBT frein monté<br>X : Aucun IGBT frein<br>R : Bornes régénératrices<br>S : Frein + régén.</td></tr>
<tr><td>Aﬃchage</td><td>19</td><td>G : Panneau de commande local graphique LCP<br>N : Panneau de commande local numérique (LCP)<br>X : aucun panneau de commande local</td></tr>
<tr><td>Tropicalisation PCB</td><td>20</td><td>C : PCB tropicalisé</td></tr>
<tr><td>Option secteur</td><td>21</td><td>X : Pas d'option secteur<br>3 : sectionneur secteur et fusible<br>5 : sectionneur secteur, fusible et répartition de la charge<br>7 : Fusible<br>A : fusible et répartition de la charge<br>D : Répartition de la charge</td></tr>
<tr><td>Adaptation</td><td>22</td><td>X : Entrées de câble standard</td></tr>
<tr><td>Adaptation</td><td>23</td><td>X : Pas d'adaptation</td></tr>
<tr><td>Version du logiciel</td><td>24–27</td><td>Logiciel réel</td></tr>
<tr><td>Langue du logiciel</td><td>28</td><td>X : ensemble de langues standard</td></tr>
</table>
</div>

**Tableau 13.3 Code de type de commande pour les boîtiers E1-E2**<sup>**2)**</sup>

- 1) Disponible pour 380-500 V uniquement.

2) Consulter l'usine pour les applications nécessitant une certification maritime.

### 13.1.2 Code de type de commande pour les boîtiers F1-F4 et F8-F13

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Option possible</strong></th></tr>
<tr><td>Groupe de produits</td><td>1–6</td><td>FC-302</td></tr>
<tr><td>Dimension-nement puissance</td><td>7–10</td><td>P250-P1 200 kW</td></tr>
<tr><td>Tension secteur</td><td>11–12</td><td>T5 : 380-500 V CA<br>T7 : 525-690 V CA</td></tr>
</table>
</div>

<span id="page-217"></span>

|**Description**|**Pos.**|**Option possible**|
|---|---|---|
|Boîtier|13–15|C21 : IP21/NEMA type 1 avec canal de ventilation arrière en acier inoxydable<br>C54 : IP54/Type 12 canal de ventilation arrière en acier inoxydable<br>E21 : IP21/NEMA Type 1<br>E54 : IP54/NEMA Type 12<br>L2X : IP21/NEMA 1 avec éclairage d'armoire et prise CEI 230 V<br>L5X : IP54/NEMA 12 avec éclairage d'armoire et prise CEI 230 V<br>L2A : IP21/NEMA 1 avec éclairage d'armoire et prise NAM 115 V<br>L5A : IP54/NEMA 12 avec éclairage d'armoire et prise NAM 115 V<br>H21 : IP21 avec appareil de chauffage et thermostat<br>H54 : IP54 avec appareil de chauffage et thermostat<br>R2X : IP21/NEMA 1 avec appareil de chauffage, thermostat, éclairage et prise CEI 230 V<br>R5X : IP54/NEMA 12 avec appareil de chauffage, thermostat, éclairage et prise CEI 230 V<br>R2A : IP21/NEMA 1 avec appareil de chauffage, thermostat, éclairage et prise NAM 115 V<br>R5A : IP54/NEMA 12 avec appareil de chauffage, thermostat, éclairage et prise NAM 115 V|
|Filtre RFI|16–17|H2 : filtre RFI classe A2 (standard)<br>H4 : Filtre RFI, classe A1<br>HE : RCD avec filtre RFI classe A2<br>HF : RCD avec filtre RFI classe A1<br>HG : IRM avec filtre RFI classe A2<br>HH : IRM avec filtre RFI classe A1<br>HJ : Bornes NAMUR et filtre RFI classe A2<br>HK : Bornes NAMUR avec filtre RFI classe A1<br>HL : RCD avec bornes NAMUR et filtre RFI classe A2<br>HM : RCD avec bornes NAMUR et filtre RFI classe A1<br>HN : IRM avec bornes NAMUR et filtre RFI classe A2<br>HP : IRM avec bornes NAMUR et filtre RFI classe A1<br>N2 : variateur à charge harmonique faible avec filtre RFI classe A2<br>N4 : variateur à charge harmonique faible avec filtre RFI classe A1<br>B2 : variateur à 12 impulsions avec filtre RFI, classe A2<br>B4 : variateur à 12 impulsions avec filtre RFI, classe A1<br>BE : 12 impulsions + RCD pour secteur TN/TT + RFI classe A2<br>BF : 12 impulsions + RCD pour secteur TN/TT + RFI classe A1<br>BG : 12 impulsions + IRM pour secteur IT + RFI classe A2<br>BH : 12 impulsions + IRM pour secteur IT + RFI classe A1<br>BM : 12 impulsions + RCD pour secteur TN/TT + bornes NAMUR + RFI classe A1<sup>1)</sup>|
|Frein|18|B : IGBT frein monté<br>X : Aucun IGBT frein<br>C : Safe Torque Off avec relais de sécurité Pilz<br>D : Safe Torque Off avec relais de sécurité Pilz et IGBT frein<br>R : Bornes régénératrices<br>M : bouton-poussoir d'arrêt d'urgence CEI (avec relais de sécurité Pilz)<br>N : bouton-poussoir d'arrêt d'urgence CEI avec IGBT frein et bornes de frein<br>P : bouton-poussoir d'arrêt d'urgence CEI avec bornes régén.|
|Affichage|19|G : panneau de commande local graphique LCP|
|Tropicalisation<br>PCB|20|C : PCB tropicalisé|

<span id="page-218"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Option possible</strong></th></tr>
<tr><td>Option secteur</td><td>21</td><td>X : Pas d'option secteur<br>3 : sectionneur secteur et fusible<br>5 : sectionneur secteur, fusible et répartition de la charge<br>7 : Fusible<br>A : fusible et répartition de la charge<br>D : Répartition de la charge<br>E : sectionneur secteur, contacteur et fusibles<br>F : disjoncteur secteur, contacteur et fusibles<br>G : sectionneur secteur, contacteur, bornes de répartition de la charge et fusibles<br>H : disjoncteur secteur, contacteur, bornes de répartition de la charge et fusibles<br>J : disjoncteur secteur et fusibles<br>K : disjoncteur secteur, bornes de répartition de la charge et fusibles</td></tr>
<tr><td>Bornes de puissance et démarreurs de moteur</td><td>22</td><td>X : Pas d'option<br>E : bornes de puissance protégées par fusible 30 A<br>F : bornes de puissance protégées par fusible 30 A et démarreur manuel 2,5-4 A<br>G : bornes de puissance protégées par fusible 30 A et démarreur manuel 4-6,3 A<br>H : bornes de puissance protégées par fusible 30 A et démarreur manuel 6,3-10 A<br>J : bornes de puissance protégées par fusible 30 A et démarreur manuel 10-16 A<br>K : Deux démarreurs manuels 2,5-4 A<br>L : Deux démarreurs manuels 4-6,3 A<br>M : Deux démarreurs manuels 6,3-10 A<br>N : Deux démarreurs manuels 10-16 A</td></tr>
<tr><td>Alimentation auxiliaire 24 V et surveillance de la température extérieure</td><td>23</td><td>X : Pas d'option<br>H : Alimentation de 24 V, 5 A (utilisation client)<br>J : Surveillance de la température extérieure<br>G : Alimentation 24 V, 5 A (utilisation client) et surveillance de la température extérieure</td></tr>
<tr><td>Version du logiciel</td><td>24–27</td><td>Logiciel réel</td></tr>
<tr><td>Langue du logiciel</td><td>28</td><td>X : ensemble de langues standard</td></tr>
</table>
</div>

**Tableau 13.4 Code de type de commande pour les boîtiers F1-F4 et F8-F13**<sup>**2)**</sup>

1) Nécessite les cartes VLT<sup>®</sup> PTC Thermistor Card MCB 112 et VLT<sup>®</sup> Extended Relay Card MCB 113.

### 13.1.3 Options de commande pour tous les boîtiers VLT<sup>®</sup> AutomationDrive FC 302

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Option possible</strong></th></tr>
<tr><td>Options A</td><td>29– 30</td><td>AX : Pas d'option A<br>A0 : VLT<sup>®</sup> Proﬁbus DP MCA 101 (standard)<br>A4 : VLT<sup>®</sup> DeviceNet MCA 104 (standard)<br>A6 : VLT<sup>®</sup> CANopen MCA 105 (standard)<br>A8 : VLT<sup>®</sup> EtherCAT MCA 124<br>AT : VLT<sup>®</sup> PROFIBUS Converter MCA 113<br>AU : VLT<sup>®</sup> PROFIBUS Converter MCA 114<br>AL : VLT<sup>®</sup> PROFINET MCA 120<br>AN : VLT<sup>®</sup> EtherNet/IP MCA 121<br>AQ : VLT<sup>®</sup> Modbus TCP MCA 122<br>AY : VLT<sup>®</sup> Powerlink MCA 123</td></tr>
</table>
</div>

<span id="page-219"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Option possible</strong></th></tr>
<tr><td>Options B</td><td>31– 32</td><td>BX : Pas d'option<br>B2 : VLT<sup>®</sup> PTC Thermistor Card MCB 112<br>B4 : VLT<sup>®</sup> Sensor Input MCB 114<br>B6 : VLT<sup>®</sup> Safety Option MCB 150<br>B7 : VLT<sup>®</sup> Safety Option MCB 151<br>B8 : VLT<sup>®</sup> Safety Option MCB 152<br>BK : VLT<sup>®</sup> General Purpose I/O MCB 101<br>BP : VLT<sup>®</sup> Relay Card MCB 105<br>BR : VLT<sup>®</sup> Encoder Input MCB 102 MCB 102<br>BU : VLT<sup>®</sup> Resolver Input MCB 103<br>BZ : VLT<sup>®</sup> Safe PLC I/O MCB 108</td></tr>
<tr><td>Options C</td><td>33– 34</td><td>CX : Pas d'option<br>C4 : VLT<sup>®</sup> Motion Control Option MCO 305</td></tr>
<tr><td>Options C1</td><td>35</td><td>X : Pas d'option<br>R : VLT<sup>®</sup> Extended Relay Card MCB 113</td></tr>
<tr><td>Logiciel option C</td><td>36– 37</td><td>XX : Contrôleur standard<br>10 : VLT<sup>®</sup> Synchronizing Controller MCO 350 (nécessite l'option C4)<br>11 : VLT<sup>®</sup> Position Controller MCO 351 (nécessite l'option C4)</td></tr>
<tr><td>Options D</td><td>38– 39</td><td>DX : Pas d'option<br>D0 : VLT<sup>®</sup> 24 V DC Supply MCB 107</td></tr>
</table>
</div>

**Tableau 13.5 Options de codes de type de commande pour FC 302**

## 13.2 Numéros de commande pour les options/kits

### 13.2.1 Numéros de commande pour les options A : Bus de terrain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td><strong>Non tropicalisé</strong></td><td><strong>Tropicalisé</strong></td></tr>
<tr><td>VLT<sup>®</sup> Proﬁbus DP MCA 101</td><td>130B1100</td><td>130B1200</td></tr>
<tr><td>VLT<sup>®</sup> DeviceNet MCA 104</td><td>130B1102</td><td>130B1202</td></tr>
<tr><td>VLT<sup>®</sup> CANopen MCA 105</td><td>130B1103</td><td>130B1205</td></tr>
<tr><td>VLT<sup>®</sup> PROFIBUS Converter MCA 113</td><td>–</td><td>130B1245</td></tr>
<tr><td>VLT<sup>®</sup> PROFIBUS Converter MCA 114</td><td>–</td><td>130B1246</td></tr>
<tr><td>VLT<sup>®</sup> PROFINET MCA 120</td><td>130B1135</td><td>130B1235</td></tr>
<tr><td>VLT<sup>®</sup> EtherNet/IP MCA 121</td><td>130B1119</td><td>130B1219</td></tr>
<tr><td>VLT<sup>®</sup> Modbus TCP MCA 122</td><td>130B1196</td><td>130B1296</td></tr>
<tr><td>VLT<sup>®</sup> Powerlink MCA 123</td><td>130B1489</td><td>130B1490</td></tr>
<tr><td>VLT<sup>®</sup> EtherCAT MCA 124</td><td>130B5546</td><td>130B5646</td></tr>
</table>
</div>

**Tableau 13.6 Numéros de commande pour les options A**

Pour des informations concernant la compatibilité des options de bus de terrain et d'application avec des versions logicielles moins récentes, contacter le distributeur Danfoss.

<span id="page-220"></span>

### 13.2.2 Numéros de commande pour les options B : Extensions fonctionnelles

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td><strong>Non tropicalisé</strong></td><td><strong>Tropicalisé</strong></td></tr>
<tr><td>VLT<sup>®</sup> General Purpose I/O MCB 101</td><td>130B1125</td><td>130B1212</td></tr>
<tr><td>VLT<sup>®</sup> Encoder Input MCB 102</td><td>130B1115</td><td>130B1203</td></tr>
<tr><td>VLT<sup>®</sup> Resolver Input MCB 103</td><td>130B1127</td><td>130B1227</td></tr>
<tr><td>VLT<sup>®</sup> Relay Card MCB 105</td><td>130B1110</td><td>130B1210</td></tr>
<tr><td>VLT<sup>®</sup> Safe PLC I/O MCB 108</td><td>130B1120</td><td>130B1220</td></tr>
<tr><td>VLT<sup>®</sup> PTC Thermistor Card MCB 112</td><td>–</td><td>130B1137</td></tr>
<tr><td>VLT<sup>®</sup> Sensor Input MCB 114</td><td>130B1172</td><td>130B1272</td></tr>
<tr><td>VLT<sup>®</sup> Safety Option MCB 150</td><td>–</td><td>130B3280</td></tr>
<tr><td>VLT<sup>®</sup> Safety Option MCB 151</td><td>–</td><td>130B3290</td></tr>
<tr><td>VLT<sup>®</sup> Safety Option MCB 152</td><td>–</td><td>130B9860</td></tr>
</table>
</div>

**Tableau 13.7 Numéros de commande pour les options B**

13.2.3 Numéros de commande pour les options C : contrôle de mouvement et carte relais

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td><strong>Non tropicalisé</strong></td><td><strong>Tropicalisé</strong></td></tr>
<tr><td>VLT<sup>®</sup> Motion Control Option MCO 305</td><td>130B1134</td><td>130B1234</td></tr>
<tr><td>VLT<sup>®</sup> Synchronizing Controller MCO 350</td><td>130B1152</td><td>130B1252</td></tr>
<tr><td>VLT<sup>®</sup> Position Controller MCO 351</td><td>130B1153</td><td>120B1253</td></tr>
<tr><td>VLT<sup>®</sup> Center Winder MCO 352</td><td>130B1165</td><td>130B1166</td></tr>
<tr><td>VLT<sup>®</sup> Extended Relay Card MCB 113</td><td>130B1164</td><td>130B1264</td></tr>
</table>
</div>

**Tableau 13.8 Numéros de commande pour les options C**

### 13.2.4 Numéros de commande des options D : alimentation de secours 24 V

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td><strong>Non tropicalisé</strong></td><td><strong>Tropicalisé</strong></td></tr>
<tr><td>VLT<sup>®</sup> 24 V DC Supply MCB 107</td><td>130B1108</td><td>130B1208</td></tr>
</table>
</div>

**Tableau 13.9 Numéros de commande des options D**

### 13.2.5 Références des options logicielles

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Référence</strong></th></tr>
<tr><td>VLT<sup>®</sup> Logiciel de programmation MCT 10 – 1 utilisateur.</td><td>130B1000</td></tr>
<tr><td>VLT<sup>®</sup> Logiciel de programmation MCT 10 – 5 utilisateurs.</td><td>130B1001</td></tr>
<tr><td>VLT<sup>®</sup> Logiciel de programmation MCT 10 – 10 utilisateurs.</td><td>130B1002</td></tr>
<tr><td>VLT<sup>®</sup> Logiciel de programmation MCT 10 – 25 utilisateurs.</td><td>130B1003</td></tr>
<tr><td>VLT<sup>®</sup> Logiciel de programmation MCT 10 – 50 utilisateurs.</td><td>130B1004</td></tr>
<tr><td>VLT<sup>®</sup> Logiciel de programmation MCT 10 – 100 utilisateurs.</td><td>130B1005</td></tr>
<tr><td>VLT<sup>®</sup> Logiciel de programmation MCT 10 – Nombre illimité d'utilisateurs.</td><td>130B1006</td></tr>
</table>
</div>

**Tableau 13.10 Références des options logicielles**

<span id="page-221"></span>

### 13.2.6 Références des kits

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th><strong>Référence</strong></th></tr>
<tr><td colspan="3">Matériel divers</td></tr>
<tr><td>USB dans la porte, E1 et F1-F13</td><td>Kit de rallonge USB permettant d'accéder aux contrôles d'entraî-nement via un ordinateur portable sans ouvrir le variateur.</td><td>E1-E2 – 130B1156 F1-F13 – 176F1784</td></tr>
<tr><td>Entrée supérieure – Câbles du moteur, F1/F3</td><td>Permet l'installation de câbles moteur par le haut de l'armoire latérale du moteur. Doit être utilisé avec le kit des bornes communes du moteur. Uniquement pour les boîtiers F1/F3.</td><td>Armoire 400 mm (15,7 po) – 176F1838<br>Armoire 600 mm (23,6 po) – 176F1839</td></tr>
<tr><td>Entrée supérieure – Câbles du moteur, F2/F4</td><td>Permet l'installation de câbles moteur par le haut de l'armoire latérale du moteur. Doit être utilisé avec le kit des bornes communes du moteur. Uniquement pour les boîtiers F2/F4.</td><td>Armoire 400 mm (15,7 po) – 176F1840<br>Armoire 600 mm (23,6 po) – 176F1841</td></tr>
<tr><td>Entrée supérieure – Câbles du moteur,<br>F8-F13</td><td>Permet l'installation de câbles moteur par le haut de l'armoire latérale du moteur. Doit être utilisé avec le kit des bornes communes du moteur. Uniquement pour les boîtiers F8-F13.</td><td>Contacter l'usine</td></tr>
<tr><td>Entrée supérieure – Câbles secteur, F1-F2</td><td>Permet l'installation de câbles secteur par le haut de l'armoire secteur latérale. Le kit doit être commandé avec le kit des bornes communes du moteur. Uniquement pour les boîtiers F1-F2</td><td>Armoire 400 mm (15,7 po) – 176F1832<br>Armoire 600 mm (23,6 po) – 176F1833</td></tr>
<tr><td>Entrée supérieure – Câbles secteur, F3-F4 avec sectionneur</td><td>Permet l'installation de câbles secteur par le haut de l'armoire secteur latérale. Le kit doit être commandé avec le kit des bornes communes du moteur. Uniquement pour les boîtiers F3-F4 avec sectionneur.</td><td>Armoire 400 mm (15,7 po) – 176F1834<br>Armoire 600 mm (23,6 po) – 176F1835</td></tr>
<tr><td>Entrée supérieure – Câbles secteur, F3-F4</td><td>Permet l'installation de câbles secteur par le haut de l'armoire secteur latérale. Le kit doit être commandé avec le kit des bornes communes du moteur. Uniquement pour les boîtiers F3-F4.</td><td>Armoire 400 mm (15,7 po) – 176F1836<br>Armoire 600 mm (23,6 po) – 176F1837</td></tr>
<tr><td>Entrée supérieure – Câbles secteur,<br>F8-F13</td><td>Permet l'installation de câbles secteur par le haut de l'armoire secteur latérale. Le kit doit être commandé avec le kit des bornes communes du moteur. Uniquement pour les boîtiers F8-F13.</td><td>Contacter l'usine</td></tr>
<tr><td>Entrée supérieure – Câbles de bus de terrain, E2</td><td>Permet l'installation de câbles de bus de terrain par le haut du variateur. Le kit est IP20/Châssis lorsqu'il est installé, mais un autre presse-étoupe homologue peut être utilisé pour augmenter la protection nominale. Uniquement pour les boîtiers E2.</td><td>176F1742</td></tr>
<tr><td>Bornes communes du moteur, F1-F4</td><td>Fournit les barres omnibus et le matériel nécessaires pour relier les bornes du moteur entre les onduleurs en parallèle et la borne seule (par phase) pour adapter l'installation du kit d'entrée supérieure côté moteur. Ce kit équivaut à l'option de bornes communes du moteur d'un variateur. Ce kit n'est pas nécessaire pour installer le kit d'entrée supérieure côté moteur si l'option de bornes communes du moteur a été spéciﬁée lors de la commande du variateur.<br>Également recommandé pour relier la sortie d'un variateur à un ﬁltre de sortie ou un contacteur de sortie. Les bornes communes du moteur éliminent le besoin de câbles de longueurs égales entre chaque onduleur et le point commun du ﬁltre de sortie (ou du moteur).</td><td>Armoire 400 mm (15,7 po) – 176F1845<br>Armoire 600 mm (23,6 po) – 176F1846</td></tr>
<tr><td>Boîtier NEMA 3R, E2</td><td>Conçu pour être utilisé avec les variateurs IP00/IP20/Châssis aﬁn d'atteindre une protection nominale contre les inﬁltrations NEMA-3R ou NEMA-4. Ces protections ont été conçues pour un usage extérieur aﬁn d'oﬀrir une protection en cas de mauvais temps. Uniquement pour les boîtiers E2.</td><td>Boîtier soudé – 176F0298 Boîtier Rittal – 176F1852</td></tr>
</table>
</div>

<span id="page-222"></span>

**Comment commander un variat...**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th><strong>Référence</strong></th></tr>
<tr><td>Socle, E1-E2</td><td>Le kit de socle est un socle haut de 400 mm (15,8 po) qui permet au variateur d'être monté au sol. La façade du socle a des ouvertures pour faciliter l'entrée d'air pour refroidir les composants de puissance. Uniquement pour les boîtiers E1-E2.</td><td>176F6739</td></tr>
<tr><td>Plaque d'options d'entrée, E1-E2</td><td>Permet d'ajouter des fusibles, un sectionneur et des fusibles, un RFI, un RFI et des fusibles, ou encore un RFI, un sectionneur et des fusibles. Uniquement pour les boîtiers E1-E2.</td><td>Contacter l'usine</td></tr>
<tr><td>Conversion IP20, E2</td><td>Fournit au variateur une protection nominale contre les inﬁltrations IP20/Châssis protégé. Uniquement pour les boîtiers E2.</td><td>176F1884</td></tr>
<tr><td colspan="3"><strong>Kits de refroidissement par le canal de ventilation arrière</strong></td></tr>
<tr><td>Entrée arrière/sortie arrière, E1</td><td>Permet de faire entrer et sortir l'air de refroidissement depuis l'arrière du variateur. Le kit inclut un couvercle supérieur et un couvercle inférieur pour boîtier E1 avec une protection nominale IP21/54 (Type 1/12).</td><td>176F1946</td></tr>
<tr><td>Entrée arrière/sortie arrière, E2</td><td>Permet de faire entrer et sortir l'air de refroidissement depuis l'arrière du variateur. Le kit inclut un couvercle supérieur et un couvercle inférieur pour boîtier E2 avec une protection nominale IP00 (Châssis).</td><td>Boîtier soudé – 176F1861 Boîtier Rittal – 176F1783</td></tr>
<tr><td>Entrée arrière/sortie arrière, F1-F13</td><td>Permet de faire entrer et sortir l'air de refroidissement depuis l'arrière du variateur. Les plaques sont déjà incluses sur le variateur. Contacter l'usine pour obtenir des instructions concernant l'installation.</td><td>Contacter l'usine</td></tr>
<tr><td>Entrée basse/sortie haute, E2</td><td>Permet de faire entrer l'air de refroidissement dans la position basse et de le faire sortir par la position haute du variateur. Ce kit est conçu pour les boîtiers E2 uniquement.</td><td>Armoire 2 000 mm (78,7 po) – 176F1850<br>Armoire 2 200 mm (86,6 po) – 176F0299</td></tr>
<tr><td>Sortie haute, E2</td><td>Permet de faire sortir l'air de refroidissement par la position haute du variateur. Ce kit est conçu pour les boîtiers E2 uniquement.</td><td>176F1776</td></tr>
<tr><td colspan="3"><strong>LCP</strong></td></tr>
<tr><td>LCP 101</td><td>Panneau de commande local numérique (NLCP)</td><td>130B1124</td></tr>
<tr><td>LCP 102</td><td>Panneau de commande local graphique (GLCP)</td><td>130B1107</td></tr>
<tr><td>Câble LCP</td><td>Câble LCP distinct, 3 m (9 pi).</td><td>175Z0929</td></tr>
<tr><td>Kit LCP, IP21</td><td>Kit de montage sur porte comprenant LCP graphique, ﬁxations, câble de 3 m (9 pi) et joint</td><td>130B1113</td></tr>
<tr><td>Kit LCP, IP21</td><td>Kit de montage sur porte comprenant LCP numérique, ﬁxations et joint</td><td>130B1114</td></tr>
<tr><td>Kit LCP, IP21</td><td>Kit de montage sur porte pour tous les LCP, comprenant ﬁxations, câble de 3 m (9 pi) et joint</td><td>130B1117</td></tr>
</table>
</div>

**Tableau 13.11 Kits disponibles pour les boîtiers E1-E2 et F1-F13**

## 13.3 Références pour les filtres et résistances de freinage

Consulter les manuels de configuration suivants pour connaître les spécifications de dimensionnement et les références pour les filtres et résistances de freinage :

- Manuel de configuration du VLT<sup>®</sup> Brake Resistor MCE 101.

- Manuel de configuration des VLT<sup>®</sup> Advanced Harmonic Filters AHF 005/AHF 010.

- Manuel de configuration des filtres de sortie.

## 13.4 Pièces de rechange

Consulter l'atelier VLT<sup>®</sup> [ou le système de configuration du variateur (www.danfoss.com/drives) pour connaître les pièces de](http://www.danfoss.com/drives) rechange disponibles pour votre application.

<span id="page-223"></span>
