# 13 Comment commander un variateur

## 13.1 Système de configuration du variateur

![](_img/p0198-05.png){width=632px}

**Tableau 13.1 Type de code string**

![](_img/p0198-07.png){width=311px}

**Tableau 13.2 Exemple de type de code de commande d'un variateur**

Configurer le variateur adapté à l'application en utilisant le système de configuration du variateur sur Internet. Le système de configuration du variateur se trouve sur le site [Internet : www.danfoss.com/drives. Le système de configu-](http://www.danfoss.com/drives) ration crée un type de code string et une référence de vente à 8 chiffres à envoyer au service commercial local. On peut aussi établir une liste de projet comportant plusieurs produits et l'envoyer à un représentant Danfoss.

Voici un exemple de type de code string :

FC-302N355T5E20H4TGCXXXSXXXXA0BXCXXXXD0

La signification des caractères de la chaîne est définie dans ce chapitre. Dans l’exemple ci-dessus, un variateur E3h est configuré avec les options suivantes :

- Filtre RFI

- Safe Torque Off

- PCB tropicalisé

- PROFIBUS DP V1

Les variateurs sont livrés automatiquement avec un ensemble de langues adapté à la région d'où provient la commande. Quatre ensembles régionaux de langues comprennent les langues suivantes :

##### Ensemble de langues 1

anglais, allemand, français, danois, néerlandais, espagnol, suédois, italien et finnois.

##### Ensemble de langues 2

anglais, allemand, chinois, coréen, japonais, thaïlandais, chinois traditionnel et indonésien bahasa.

##### Ensemble de langues 3

anglais, allemand, slovène, bulgare, serbe, roumain, hongrois, tchèque et russe.

##### Ensemble de langues 4

anglais, allemand, espagnol, anglais américain, grec, portugais brésilien, turc et polonais.

Pour commander des variateurs avec un autre ensemble de langues, contacter le bureau commercial local Danfoss.

<span id="page-199"></span>

### 13.1.1 Code de type de commande pour les boîtiers D1h-D8h

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Choix possible</strong></th></tr>
<tr><td>Groupe de produits</td><td>1-6</td><td>FC-302</td></tr>
<tr><td>Modèle</td><td>7–10</td><td>N55 : 55 kW (60 HP)<br>N75 : 75 kW (75 HP)<br>N90 : 90 kW (100-125 HP)<br>N110 : 110 kW (125-150 HP)<br>N132 : 132 kW (150-200 HP)<br>N160 : 160 kW (200-250 HP)<br>N200 : 200 kW (250-300 HP)<br>N250 : 250 kW (300-350 HP)<br>N315 : 315 kW (350-450 HP)</td></tr>
<tr><td>Tension secteur</td><td>11-12</td><td>T5 : 380-500 V CA<br>T7 : 525-690 V CA</td></tr>
<tr><td>Boîtier</td><td>13-15</td><td>E20 : IP20 (châssis – Pour une installation dans une protection extérieure)<br>E2S : IP20/châssis – Châssis D3h<br>E21 : IP21 (NEMA 1)<br>E2D : IP21/Type 1 Châssis D1h<br>E54 : IP54 (NEMA 12)<br>E5D : IP54/Type 12 Châssis D1h<br>E2M : IP21 (NEMA 1) avec blindage secteur<br>E5M : IP54 (NEMA 12) avec blindage secteur<br>C20 : IP20 (châssis) + canal de ventilation arrière en acier inoxydable<br>C2S : IP20/châssis avec canal de ventilation arrière en acier inoxydable – Châssis D3h<br>H21 : IP21 (NEMA 1) + chauﬀage<br>H54 : IP54 (NEMA 12) + chauﬀage</td></tr>
<tr><td>Filtre RFI</td><td>16-17</td><td>H2 : ﬁltre RFI classe A2 (standard)<br>H4 : ﬁltre RFI classe A1<sup>1)</sup></td></tr>
<tr><td>Frein</td><td>18</td><td>X : pas de frein IGBT<br>B : frein IGBT monté<br>R : bornes régénératrices<br>S : frein + régénération (IP20 uniquement)</td></tr>
<tr><td>Aﬃchage</td><td>19</td><td>G : panneau de commande local graphique LCP<br>N : panneau de commande local numérique (LCP)<br>X : aucun panneau de commande local</td></tr>
<tr><td>Tropicalisation PCB</td><td>20</td><td>C : PCB tropicalisé<br>R : PCB tropicalisé et renforcé</td></tr>
<tr><td>Option secteur</td><td>21</td><td>X : pas d'option secteur<br>3 : sectionneur secteur et fusible<br>4 : contacteur secteur + fusibles<br>7 : fusible<br>A : fusible et répartition de la charge (IP20 uniquement)<br>D : bornes de répartition de la charge (IP20 uniquement)<br>E : sectionneur secteur + contacteur + fusibles<br>J : disjoncteur + fusibles</td></tr>
<tr><td>Adaptation</td><td>22</td><td>X : entrées de câble standard</td></tr>
<tr><td>Adaptation</td><td>23</td><td>X : pas d'adaptation<br>Q : panneau d'accès au dissipateur de chaleur</td></tr>
<tr><td>Version du logiciel</td><td>24-27</td><td>Logiciel réel</td></tr>
<tr><td>Langue du logiciel</td><td>28</td><td>X : ensemble de langues standard</td></tr>
</table>
</div>

**Tableau 13.3 Code de type de commande pour les boîtiers D1h-D8h**

1) Disponible pour tous les châssis D.

<span id="page-200"></span>

### 13.1.2 Code de type de commande pour les boîtiers E1h-E4h

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Position</strong></th><th><strong>Option possible</strong></th></tr>
<tr><td>Groupe de produits</td><td>1–6</td><td>FC-302</td></tr>
<tr><td>Modèle</td><td>7–10</td><td>N315 : 315 kW (450 HP)<br>N355 : 355 kW (400-500 HP)<br>N400 : 400 kW (400-550 HP)<br>N450 : 450 kW (600 HP)<br>N500 : 500 kW (500-650 HP)<br>N560 : 560 kW (600 HP)<br>N630 : 630 kW (650 HP)<br>N710 : 710 kW (750 HP)</td></tr>
<tr><td>Tension secteur</td><td>11–12</td><td>T5 : 380-500 V CA<br>T7 : 525-690 V CA</td></tr>
<tr><td>Boîtier</td><td>13–15</td><td>E00 : IP00/Châssis (boîtiers E3h/E4h avec régén. sup./répartition charge uniquement)<br>E20 : IP20/Châssis<br>E21 : IP21/Type 1<br>E54 : IP54/Type 12<br>E2M : IP21/Type 1 + blindage secteur<br>E5M : IP54/Type 12 + blindage secteur<br>H21 : IP21/Type 1 + appareil de chauﬀage<br>H54 : IP54/Type 12 + appareil de chauﬀage<br>C20 : IP20/Type 1 + canal de ventilation arrière en acier inoxydable<br>C21 : IP21/Type 1 + canal de ventilation arrière en acier inoxydable<br>C54 : IP54/Type 12 + canal de ventilation arrière en acier inoxydable<br>C2M : IP21/Type 1 + blindage secteur + canal de ventilation arrière en acier inoxydable C5M : IP54/Type 12 + blindage secteur + canal de ventilation arrière en acier inoxydable C2H : IP21/Type 1 + appareil de chauﬀage + canal de ventilation arrière en acier inoxydable C5H : IP54/Type 12 + appareil de chauﬀage + canal de ventilation arrière en acier inoxydable</td></tr>
<tr><td>Filtre RFI</td><td>16–17</td><td>H2 : ﬁltre RFI, classe A2 (C3)<br>H4 : ﬁltre RFI, classe A1 (C2)</td></tr>
<tr><td>Frein</td><td>18</td><td>X : aucun hacheur de freinage<br>B : hacheur de freinage monté<br>T : Safe Torque Oﬀ (STO)<br>U : hacheur de freinage + Safe Torque Oﬀ<br>R : bornes régénératrices<br>S : hacheur de freinage + bornes régén. (boîtiers E3h/E4h uniquement)</td></tr>
<tr><td>Aﬃchage</td><td>19</td><td>X : sans LCP<br>G : LCP graphique (LCP-102)<br>J : sans LCP + USB accessible en face avant de la porte<br>L : LCP graphique + USB accessible en face avant de la porte</td></tr>
<tr><td>Tropicalisation PCB</td><td>20</td><td>C : PCB tropicalisé<br>R : PCB tropicalisé 3C3 + renforcé</td></tr>
<tr><td>Option secteur</td><td>21</td><td>X : pas d'option secteur<br>3 : sectionneur secteur + fusibles<br>7 : fusibles<br>A : fusibles + bornes de répartition de la charge (boîtiers E3h/E4h uniquement)<br>D : bornes de répartition de la charge (boîtiers E3h/E4h uniquement)</td></tr>
<tr><td>Matériel, adaptation A</td><td>22</td><td>X : pas d'option</td></tr>
<tr><td>Matériel, adaptation B</td><td>23</td><td>X : pas d'option<br>Q : accès au dissipateur de chaleur</td></tr>
<tr><td>Version du logiciel</td><td>24–28</td><td>SXXX : dernière version – Logiciel standard<br>S067 : logiciel de contrôle de mouvement intégré</td></tr>
</table>
</div>

<span id="page-201"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Position</strong></th><th><strong>Option possible</strong></th></tr>
<tr><td>Langue du logiciel</td><td>28</td><td>X : ensemble de langues standard</td></tr>
</table>
</div>

**Tableau 13.4 Code de type de commande pour les boîtiers E1h-E4h**

### 13.1.3 Options de commande pour tous les boîtiers VLT<sup>®</sup> AutomationDrive FC 302

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Description</strong></th><th><strong>Pos.</strong></th><th><strong>Option possible</strong></th></tr>
<tr><td>Options A</td><td>29– 30</td><td>AX : Pas d'option A<br>A0 : VLT<sup>®</sup> Proﬁbus DP MCA 101 (standard)<br>A4 : VLT<sup>®</sup> DeviceNet MCA 104 (standard)<br>A6 : VLT<sup>®</sup> CANopen MCA 105 (standard)<br>A8 : VLT<sup>®</sup> EtherCAT MCA 124<br>AT : VLT<sup>®</sup> PROFIBUS Converter MCA 113<br>AU : VLT<sup>®</sup> PROFIBUS Converter MCA 114<br>AL : VLT<sup>®</sup> PROFINET MCA 120<br>AN : VLT<sup>®</sup> EtherNet/IP MCA 121<br>AQ : VLT<sup>®</sup> Modbus TCP MCA 122<br>AY : VLT<sup>®</sup> Powerlink MCA 123</td></tr>
<tr><td>Options B</td><td>31– 32</td><td>BX : Pas d'option<br>B2 : VLT<sup>®</sup> PTC Thermistor Card MCB 112<br>B4 : VLT<sup>®</sup> Sensor Input MCB 114<br>B6 : VLT<sup>®</sup> Safety Option MCB 150<br>B7 : VLT<sup>®</sup> Safety Option MCB 151<br>B8 : VLT<sup>®</sup> Safety Option MCB 152<br>BK : VLT<sup>®</sup> General Purpose I/O MCB 101<br>BP : VLT<sup>®</sup> Relay Card MCB 105<br>BR : VLT<sup>®</sup> Encoder Input MCB 102 MCB 102<br>BU : VLT<sup>®</sup> Resolver Input MCB 103<br>BZ : VLT<sup>®</sup> Safe PLC I/O MCB 108</td></tr>
<tr><td>Options C</td><td>33– 34</td><td>CX : Pas d'option<br>C4 : VLT<sup>®</sup> Motion Control Option MCO 305</td></tr>
<tr><td>Options C1</td><td>35</td><td>X : Pas d'option<br>R : VLT<sup>®</sup> Extended Relay Card MCB 113</td></tr>
<tr><td>Logiciel option C</td><td>36– 37</td><td>XX : Contrôleur standard<br>10 : VLT<sup>®</sup> Synchronizing Controller MCO 350 (nécessite l'option C4)<br>11 : VLT<sup>®</sup> Position Controller MCO 351 (nécessite l'option C4)</td></tr>
<tr><td>Options D</td><td>38– 39</td><td>DX : Pas d'option<br>D0 : VLT<sup>®</sup> 24 V DC Supply MCB 107</td></tr>
</table>
</div>

**Tableau 13.5 Options de codes de type de commande pour FC 302**

<span id="page-202"></span>

## 13.2 Références des options et accessoires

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

### 13.2.3 Numéros de commande pour les options C : contrôle de mouvement et carte relais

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

<span id="page-203"></span>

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

### 13.2.6 Références pour les kits D1h–D8h

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th><strong>Référence</strong></th></tr>
<tr><td colspan="3"><strong>Matériel divers</strong></td></tr>
<tr><td>Blindage intempéries NEMA 3R, D1h</td><td>Blindage conçu pour protéger le variateur du rayonnement direct, de la neige et des débris. Les variateurs utilisant ce blindage doivent être commandés à l’usine comme « prêts pour NEMA 3R », que vous trouverez dans le code de type dans l’option de boîtier E5S.</td><td>176F6302</td></tr>
<tr><td>Blindage intempéries NEMA 3R, D2h</td><td>Blindage conçu pour protéger le variateur du rayonnement direct, de la neige et des débris. Les variateurs utilisant ce blindage doivent être commandés à l’usine comme « prêts pour NEMA 3R », que vous trouverez dans le code de type dans l’option de boîtier E5S.</td><td>176F6303</td></tr>
<tr><td>NEMA 3R pour kit de refroidis-sement entrée arrière/sortie arrière dans un boîtier soudé, D3h</td><td>Assure un niveau de protection nominal NEMA 3R ou NEMA 4. Ces boîtiers ont été conçus pour un usage extérieur aﬁn d’oﬀrir une protection en cas de mauvais temps.</td><td>176F3521</td></tr>
<tr><td>NEMA 3R pour kit de refroidis-sement entrée arrière/sortie arrière dans un boîtier Rittal, D3h</td><td>Assure un niveau de protection nominal NEMA 3R ou NEMA 4. Ces boîtiers ont été conçus pour un usage extérieur aﬁn d’oﬀrir une protection en cas de mauvais temps.</td><td>176F3633</td></tr>
<tr><td>NEMA 3R pour kit de refroidis-sement entrée arrière/sortie arrière dans un boîtier soudé, D4h</td><td>Assure un niveau de protection nominal NEMA 3R ou NEMA 4. Ces boîtiers ont été conçus pour un usage extérieur aﬁn d’oﬀrir une protection en cas de mauvais temps.</td><td>176F3526</td></tr>
<tr><td>NEMA 3R pour kit de refroidis-sement entrée arrière/sortie arrière dans un boîtier Rittal, D3h</td><td>Assure un niveau de protection nominal NEMA 3R ou NEMA 4. Ces boîtiers ont été conçus pour un usage extérieur aﬁn d’oﬀrir une protection en cas de mauvais temps.</td><td>176F3634</td></tr>
<tr><td>Plaque d’adaptation, D1h/D3h</td><td>Plaque utilisée pour remplacer un boîtier D1/D3 par le boîtier D1h/D3h en utilisant la même conﬁguration de montage.</td><td>176F3409</td></tr>
<tr><td>Plaque d’adaptation, D2h/D4h</td><td>Plaque utilisée pour remplacer un boîtier D2/D4 par le boîtier D2h/D4h en utilisant la même conﬁguration de montage.</td><td>176F3410</td></tr>
</table>
</div>

<span id="page-204"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td>Kit de gaine de canal de ventilation arrière, D3h</td><td>Kit de gaine convertissant le boîtier en ventilation avec entrée basse/sortie haute ou ventilation haute uniquement. Taille de boîtier : 1 800 mm (70,9 po).</td><td colspan="2">176F3627</td></tr>
<tr><td>Kit de gaine de canal de ventilation arrière, D3h</td><td>Kit de gaine convertissant le boîtier en ventilation avec entrée basse/sortie haute ou ventilation haute uniquement. Taille de boîtier : 2 000 mm (78,7 po).</td><td colspan="2">176F3629</td></tr>
<tr><td>Kit de gaine de canal de ventilation arrière, D4h</td><td>Kit de gaine convertissant le boîtier en ventilation avec entrée basse/sortie haute ou ventilation haute uniquement. Taille de boîtier : 1 800 mm (70,9 po).</td><td colspan="2">176F3628</td></tr>
<tr><td>Kit de gaine de canal de ventilation arrière, D4h</td><td>Kit de gaine convertissant le boîtier en ventilation avec entrée basse/sortie haute ou ventilation haute uniquement. Taille de boîtier : 2 000 mm (78,7 po).</td><td colspan="2">176F3630</td></tr>
<tr><td>Socle, D1h</td><td>Socle haut de 400 mm (15,7 po) permettant au variateur d’être monté au sol. La façade du socle a des ouvertures pour faciliter l’entrée d’air pour refroidir les composants de puissance.</td><td colspan="2">176F3631</td></tr>
<tr><td>Socle, D2h</td><td>Socle haut de 400 mm (15,7 po) permettant au variateur d’être monté au sol. La façade du socle a des ouvertures pour faciliter l’entrée d’air pour refroidir les composants de puissance.</td><td colspan="2">176F3632</td></tr>
<tr><td>Socle, D5h/D6h</td><td>Socle haut de 200 mm (7,9 po) permettant au variateur d’être monté au sol. La façade du socle a des ouvertures pour faciliter l’entrée d’air pour refroidir les composants de puissance.</td><td colspan="2">176F3452</td></tr>
<tr><td>Socle, D7h/D8h</td><td>Socle haut de 200 mm (7,9 po) permettant au variateur d’être monté au sol. La façade du socle a des ouvertures pour faciliter l’entrée d’air pour refroidir les composants de puissance.</td><td colspan="2">176F3539</td></tr>
<tr><td>Entrée supérieure des câbles de bus de terrain, D1h–D8h</td><td>Permet d’installer des câbles de bus de terrain par le haut du variateur. Le kit est IP20/châssis une fois installé, mais un autre connecteur homologue peut être utilisé pour augmenter la protection nominale.</td><td colspan="2">176F3594</td></tr>
<tr><td>USB dans la porte, D1h–D8h (IP20/châssis)</td><td>Kit de rallonge USB permettant d’accéder aux contrôles d’entraî-nement via un ordinateur portable sans ouvrir le variateur.</td><td colspan="2">Contacter l'usine</td></tr>
<tr><td>USB dans la porte, D1h–D8h (IP21/Type 1 et IP54/Type 12)</td><td>Kit de rallonge USB permettant d’accéder aux contrôles d’entraî-nement via un ordinateur portable sans ouvrir le variateur.</td><td colspan="2">Contacter l'usine</td></tr>
<tr><td>Option de plaque d’entrée, D1h–D8h</td><td>Permet d’ajouter des options de fusibles, sectionneurs/fusibles, RFI, FRI/fusibles et RFI/sectionneur/fusibles.</td><td colspan="2">Contacter l'usine</td></tr>
<tr><td>Blocs de raccordement</td><td>Blocs de raccordement à vis pour remplacer les bornes à ressort.<br>(1 sac de connecteurs à 10 broches, 1 sac de connecteurs à 6 broches et 1 sac de connecteurs à 3 broches)</td><td colspan="2">130B1116</td></tr>
<tr><td colspan="2"><strong>Kits de refroidissement par le canal de ventilation arrière</strong></td><td><strong>Standard</strong></td><td><strong>Acier inoxydable</strong></td></tr>
<tr><td>Entrée arrière/sortie arrière (boîtiers non Rittal), D3h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. N’inclut pas de plaques de montage dans le boîtier. Ce kit est seulement utilisé pour le boîtier D3h.</td><td>176F3519</td><td>176F3520</td></tr>
<tr><td>Entrée arrière/sortie arrière (boîtiers non Rittal), D4h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. N’inclut pas de plaques de montage dans le boîtier. Ce kit est seulement utilisé pour le boîtier D4h.</td><td>176F3524</td><td>176F3525</td></tr>
<tr><td>Entrée basse/sortie arrière, D1h/D3h</td><td>Permet de faire entrer l’air de refroidissement dans la position basse et de le faire sortir par l’arrière du variateur. Ce kit est seulement utilisé pour les boîtiers D1h/D3h.</td><td>176F3522</td><td>176F3523</td></tr>
<tr><td>Entrée basse/sortie arrière, D2h/D4h</td><td>Permet de faire entrer l’air de refroidissement dans la position basse et de le faire sortir par l’arrière du variateur. Ce kit est seulement utilisé pour les boîtiers D2h/D4h.</td><td>176F3527</td><td>176F3528</td></tr>
<tr><td>Entrée arrière/sortie arrière, D1h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. Ce kit est seulement utilisé pour le boîtier D1h.</td><td>176F3648</td><td>176F3656</td></tr>
<tr><td>Entrée arrière/sortie arrière, D2h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. Ce kit est seulement utilisé pour le boîtier D2h.</td><td>176F3649</td><td>176F3657</td></tr>
</table>
</div>

<span id="page-205"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td>Entrée arrière/sortie arrière, D3h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. Ce kit est seulement utilisé pour le boîtier D3h.</td><td>176F3625</td><td>176F3654</td></tr>
<tr><td>Entrée arrière/sortie arrière, D4h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. Ce kit est seulement utilisé pour le boîtier D4h.</td><td>176F3626</td><td>176F3655</td></tr>
<tr><td>Entrée arrière/sortie arrière, D5h/D6h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. Ce kit est seulement utilisé pour les boîtiers D5h/D6h.</td><td>176F3530</td><td>–</td></tr>
<tr><td>Entrée arrière/sortie arrière, D7h/D8h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. Ce kit est seulement utilisé pour les boîtiers D7h/D8h.</td><td>176F3531</td><td>–</td></tr>
<tr><td colspan="4"><strong>LCP</strong></td></tr>
<tr><td>LCP 101</td><td>Panneau de commande local numérique (NLCP).</td><td colspan="2">130B1124</td></tr>
<tr><td>LCP 102</td><td>Panneau de commande local graphique (GLCP).</td><td colspan="2">130B1107</td></tr>
<tr><td>Câble LCP</td><td>Câble LCP distinct, 3 m (9 pi).</td><td colspan="2">175Z0929</td></tr>
<tr><td>Kit LCP, IP21</td><td>Kit de montage du panneau comprenant LCP graphique, ﬁxations, câble de 3 m (9 pi) et joint.</td><td colspan="2">130B1113</td></tr>
<tr><td>Kit LCP, IP21</td><td>Kit de montage du panneau comprenant LCP numérique, ﬁxations et joint.</td><td colspan="2">130B1114</td></tr>
<tr><td>Kit LCP, IP21</td><td>Kit de montage du panneau pour tous les LCP, comprenant ﬁxations, câble de 3 m (9 pi) et joint.</td><td colspan="2">130B1117</td></tr>
<tr><td colspan="4"><strong>Options externes</strong></td></tr>
<tr><td>Ethernet/IP</td><td>Ethernet maître.</td><td colspan="2">175N2584</td></tr>
</table>
</div>

**Tableau 13.11 Kits disponibles pour les boîtiers D1h–D8h**

### 13.2.7 Références pour les kits E1h–E4h

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td colspan="4"><strong>Matériel divers</strong></td></tr>
<tr><td>Entrée supérieure Proﬁbus, E1h– E4h</td><td>Arrivée par le haut pour protection nominale IP54.</td><td colspan="2">176F1742</td></tr>
<tr><td>USB dans la porte, E1h–E4h</td><td>Kit de rallonge USB permettant d’accéder aux contrôles d’entraî-nement via un ordinateur portable sans ouvrir le variateur.</td><td colspan="2">130B1156</td></tr>
<tr><td>Barre de mise à la terre</td><td>Points de mise à la terre supplémentaires pour les variateurs E1h et E2h.</td><td colspan="2">176F6609</td></tr>
<tr><td>Blindage secteur, E1h</td><td>Plaque de protection contre les pièces nues sous tension pour prévenir tout contact accidentel.</td><td colspan="2">176F6619</td></tr>
<tr><td>Blindage secteur, E2h</td><td>Plaque de protection contre les pièces nues sous tension pour prévenir tout contact accidentel.</td><td colspan="2">176F6620</td></tr>
<tr><td>Blocs de raccordement</td><td>Blocs de raccordement à vis pour remplacer les bornes à ressort.<br>(1 sac de connecteurs à 10 broches, 1 sac de connecteurs à 6 broches et 1 sac de connecteurs à 3 broches)</td><td colspan="2">130B1116</td></tr>
<tr><td><strong>Kits de refroidissement par le canal de ventilation arrière</strong></td><td></td><td><strong>Standard</strong></td><td><strong>Acier inoxydable</strong></td></tr>
<tr><td>Entrée basse/sortie haute, E3h</td><td>Permet de faire entrer l’air de refroidissement dans la position basse et de le faire sortir par la position haute du variateur. Kit seulement utilisé pour le boîtier E3h avec le socle de 600 mm (21,6 po).</td><td>176F6606</td><td>–</td></tr>
<tr><td>Entrée basse/sortie haute, E3h</td><td>Permet de faire entrer l’air de refroidissement dans la position basse et de le faire sortir par la position haute du variateur. Kit seulement utilisé pour le boîtier E3h avec socle de 800 mm (31,5 po).</td><td>176F6607</td><td>–</td></tr>
<tr><td>Entrée basse/sortie haute, E4h</td><td>Permet de faire entrer l’air de refroidissement dans la position basse et de le faire sortir par la position haute du variateur. Kit seulement utilisé pour le boîtier E4h avec le socle de 800 mm (31,5 po).</td><td>176F6608</td><td>–</td></tr>
<tr><td>Entrée arrière/sortie arrière, E1h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. Kit seulement utilisé pour le boîtier E1h.</td><td>176F6617</td><td>–</td></tr>
</table>
</div>

<span id="page-206"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type</strong></th><th><strong>Description</strong></th><th colspan="2"><strong>Référence</strong></th></tr>
<tr><td>Entrée arrière/sortie arrière, E2h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. Kit seulement utilisé pour le boîtier E2h.</td><td>176F6618</td><td>–</td></tr>
<tr><td>Entrée arrière/sortie arrière, E3h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. Kit seulement utilisé pour le boîtier E3h.</td><td>176F6610</td><td>–</td></tr>
<tr><td>Entrée arrière/sortie arrière, E4h</td><td>Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière du variateur. Kit seulement utilisé pour le boîtier E4h.</td><td>176F6611</td><td>–</td></tr>
<tr><td>Entrée basse/sortie arrière, E3h</td><td>Permet de faire entrer l’air de refroidissement dans la position basse et de le faire sortir par l’arrière du variateur. Kit seulement utilisé pour le boîtier E3h avec le socle de 600 mm (21,6 po).</td><td>176F6612</td><td>–</td></tr>
<tr><td>Entrée basse/sortie arrière, E3h</td><td>Permet de faire entrer l’air de refroidissement dans la position basse et de le faire sortir par l’arrière du variateur. Kit seulement utilisé pour le boîtier E3h avec le socle de 800 mm (31,5 po).</td><td>176F6613</td><td>–</td></tr>
<tr><td>Entrée basse/sortie arrière, E4h</td><td>Permet de faire entrer l’air de refroidissement dans la position basse et de le faire sortir par l’arrière du variateur. Kit seulement utilisé pour le boîtier E4h avec socle de 800 mm (31,5 po).</td><td>176F6614</td><td>–</td></tr>
<tr><td>Entrée arrière/sortie haute, E3h</td><td>Permet de faire entrer l’air de refroidissement par l’arrière et de le faire sortir par la position haute du variateur. Kit seulement utilisé pour le boîtier E3h.</td><td>176F6615</td><td>–</td></tr>
<tr><td>Entrée arrière/sortie haute, E4h</td><td>Permet de faire entrer l’air de refroidissement par l’arrière et de le faire sortir par la position haute du variateur. Kit seulement utilisé pour le boîtier E4h.</td><td>176F6616</td><td>–</td></tr>
<tr><td colspan="4"><strong>LCP</strong></td></tr>
<tr><td>LCP 101</td><td>Panneau de commande local numérique (NLCP).</td><td colspan="2">130B1124</td></tr>
<tr><td>LCP 102</td><td>Panneau de commande local graphique (GLCP).</td><td colspan="2">130B1107</td></tr>
<tr><td>Câble LCP</td><td>Câble LCP distinct, 3 m (9 pi).</td><td colspan="2">175Z0929</td></tr>
<tr><td>Kit LCP, IP21</td><td>Kit de montage du panneau comprenant LCP graphique, ﬁxations, câble de 3 m (9 pi) et joint.</td><td colspan="2">130B1113</td></tr>
<tr><td>Kit LCP, IP21</td><td>Kit de montage du panneau comprenant LCP numérique, ﬁxations et joint.</td><td colspan="2">130B1114</td></tr>
<tr><td>Kit LCP, IP21</td><td>Kit de montage du panneau pour tous les LCP, comprenant ﬁxations, câble de 3 m (9 pi) et joint.</td><td colspan="2">130B1117</td></tr>
<tr><td colspan="4"><strong>Options externes</strong></td></tr>
<tr><td>Ethernet/IP</td><td>Ethernet maître.</td><td colspan="2">175N2584</td></tr>
</table>
</div>

**Tableau 13.12 Kits disponibles pour les boîtiers E1h–E4h**

## 13.3 Références pour les filtres et résistances de freinage

Consulter les manuels de configuration suivants pour connaître les spécifications de dimensionnement et les références pour les filtres et résistances de freinage :

- Manuel de configuration du VLT<sup>®</sup> Brake Resistor MCE 101.

- Manuel de configuration des VLT<sup>®</sup> Advanced Harmonic Filters AHF 005/AHF 010.

- Manuel de configuration des filtres de sortie.

## 13.4 Pièces de rechange

Consulter l'atelier VLT<sup>®</sup> [ou le système de configuration du variateur (www.danfoss.com/drives) pour connaître les pièces de](http://www.danfoss.com/drives) rechange disponibles pour votre application.

<span id="page-207"></span>
