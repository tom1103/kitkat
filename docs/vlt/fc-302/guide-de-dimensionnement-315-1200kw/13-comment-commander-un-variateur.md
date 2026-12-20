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

|**Description**|**Pos.**|**Option possible**|
|---|---|---|
|Groupe de produits|1–6|FC-302|
|Modèle|7–10|P315-P560|
|Tension secteur|11–12|T5 : 380-500 V CA<br>T7 : 525-690 V CA|
|Boîtier|13–15|E00 : IP20 (châssis – pour une installation dans une protection extérieure)<br>C00 : IP00/Châssis avec canal de ventilation arrière en acier inoxydable<br>E21 : IP21 (NEMA 1)<br>E54 : IP54 (NEMA 12)<br>E2M : IP21 (NEMA 1) avec blindage secteur<br>E5M : IP54 (NEMA 12) avec blindage secteur|
|Filtre RFI|16–17|H2 : filtre RFI classe A2 (standard)<br>H4 : Filtre RFI classe A1<sup>1)</sup><br>B2 : variateur à 12 impulsions avec filtre RFI, classe A2<br>B4 : variateur à 12 impulsions avec filtre RFI, classe A1<br>N2 : LHD avec filtre RFI, classe A2<br>N4 : LHD avec filtre RFI, classe A1|
|Frein|18|B : IGBT frein monté<br>X : Aucun IGBT frein<br>R : Bornes régénératrices<br>S : Frein + régén.|
|Affichage|19|G : Panneau de commande local graphique LCP<br>N : Panneau de commande local numérique (LCP)<br>X : aucun panneau de commande local|
|Tropicalisation PCB|20|C : PCB tropicalisé|
|Option secteur|21|X : Pas d'option secteur<br>3 : sectionneur secteur et fusible<br>5 : sectionneur secteur, fusible et répartition de la charge<br>7 : Fusible<br>A : fusible et répartition de la charge<br>D : Répartition de la charge|
|Adaptation|22|X : Entrées de câble standard|
|Adaptation|23|X : Pas d'adaptation|
|Version du logiciel|24–27|Logiciel réel|
|Langue du logiciel|28|X : ensemble de langues standard|

**Tableau 13.3 Code de type de commande pour les boîtiers E1-E2**<sup>**2)**</sup>

- 1) Disponible pour 380-500 V uniquement.

2) Consulter l'usine pour les applications nécessitant une certification maritime.

### 13.1.2 Code de type de commande pour les boîtiers F1-F4 et F8-F13

|**Description**|**Pos.**|**Option possible**|
|---|---|---|
|Groupe de|1–6|FC-302|
|produits|||
|Dimension-|7–10|P250-P1 200 kW|
|nement|||
|puissance|||
|Tension|11–12|T5 : 380-500 V CA|
|secteur||T7 : 525-690 V CA|

<span id="page-217"></span>

|**Description**|**Pos.**|**Option possible**|
|---|---|---|
|Boîtier|13–15|C21 : IP21/NEMA type 1 avec canal de ventilation arrière en acier inoxydable<br>C54 : IP54/Type 12 canal de ventilation arrière en acier inoxydable<br>E21 : IP21/NEMA Type 1<br>E54 : IP54/NEMA Type 12<br>L2X : IP21/NEMA 1 avec éclairage d'armoire et prise CEI 230 V<br>L5X : IP54/NEMA 12 avec éclairage d'armoire et prise CEI 230 V<br>L2A : IP21/NEMA 1 avec éclairage d'armoire et prise NAM 115 V<br>L5A : IP54/NEMA 12 avec éclairage d'armoire et prise NAM 115 V<br>H21 : IP21 avec appareil de chauffage et thermostat<br>H54 : IP54 avec appareil de chauffage et thermostat<br>R2X : IP21/NEMA 1 avec appareil de chauffage, thermostat, éclairage et prise CEI 230 V<br>R5X : IP54/NEMA 12 avec appareil de chauffage, thermostat, éclairage et prise CEI 230 V<br>R2A : IP21/NEMA 1 avec appareil de chauffage, thermostat, éclairage et prise NAM 115 V<br>R5A : IP54/NEMA 12 avec appareil de chauffage, thermostat, éclairage et prise NAM 115 V|
|Filtre RFI|16–17|H2 : filtre RFI classe A2 (standard)<br>H4 : Filtre RFI, classe A1<br>HE : RCD avec filtre RFI classe A2<br>HF : RCD avec filtre RFI classe A1<br>HG : IRM avec filtre RFI classe A2<br>HH : IRM avec filtre RFI classe A1<br>HJ : Bornes NAMUR et filtre RFI classe A2<br>HK : Bornes NAMUR avec filtre RFI classe A1<br>HL : RCD avec bornes NAMUR et filtre RFI classe A2<br>HM : RCD avec bornes NAMUR et filtre RFI classe A1<br>HN : IRM avec bornes NAMUR et filtre RFI classe A2<br>HP : IRM avec bornes NAMUR et filtre RFI classe A1<br>N2 : variateur à charge harmonique faible avec filtre RFI classe A2<br>N4 : variateur à charge harmonique faible avec filtre RFI classe A1<br>B2 : variateur à 12 impulsions avec filtre RFI, classe A2<br>B4 : variateur à 12 impulsions avec filtre RFI, classe A1<br>BE : 12 impulsions + RCD pour secteur TN/TT + RFI classe A2<br>BF : 12 impulsions + RCD pour secteur TN/TT + RFI classe A1<br>BG : 12 impulsions + IRM pour secteur IT + RFI classe A2<br>BH : 12 impulsions + IRM pour secteur IT + RFI classe A1<br>BM : 12 impulsions + RCD pour secteur TN/TT + bornes NAMUR + RFI classe A1<sup>1)</sup>|
|Frein|18|B : IGBT frein monté<br>X : Aucun IGBT frein<br>C : Safe Torque Off avec relais de sécurité Pilz<br>D : Safe Torque Off avec relais de sécurité Pilz et IGBT frein<br>R : Bornes régénératrices<br>M : bouton-poussoir d'arrêt d'urgence CEI (avec relais de sécurité Pilz)<br>N : bouton-poussoir d'arrêt d'urgence CEI avec IGBT frein et bornes de frein<br>P : bouton-poussoir d'arrêt d'urgence CEI avec bornes régén.|
|Affichage|19|G : panneau de commande local graphique LCP|
|Tropicalisation<br>PCB|20|C : PCB tropicalisé|

<span id="page-218"></span>

|**Description**|**Pos.**|**Option possible**|
|---|---|---|
|Option secteur|21|X : Pas d'option secteur<br>3 : sectionneur secteur et fusible<br>5 : sectionneur secteur, fusible et répartition de la charge<br>7 : Fusible<br>A : fusible et répartition de la charge<br>D : Répartition de la charge<br>E : sectionneur secteur, contacteur et fusibles<br>F : disjoncteur secteur, contacteur et fusibles<br>G : sectionneur secteur, contacteur, bornes de répartition de la charge et fusibles<br>H : disjoncteur secteur, contacteur, bornes de répartition de la charge et fusibles<br>J : disjoncteur secteur et fusibles<br>K : disjoncteur secteur, bornes de répartition de la charge et fusibles|
|Bornes de|22|X : Pas d'option|
|puissance et<br>démarreurs de||E : bornes de puissance protégées par fusible 30 A<br>F : bornes de puissance protégées par fusible 30 A et démarreur manuel 2,5-4 A|
|moteur||G : bornes de puissance protégées par fusible 30 A et démarreur manuel 4-6,3 A<br>H : bornes de puissance protégées par fusible 30 A et démarreur manuel 6,3-10 A<br>J : bornes de puissance protégées par fusible 30 A et démarreur manuel 10-16 A<br>K : Deux démarreurs manuels 2,5-4 A<br>L : Deux démarreurs manuels 4-6,3 A<br>M : Deux démarreurs manuels 6,3-10 A<br>N : Deux démarreurs manuels 10-16 A|
|Alimentation<br>auxiliaire 24 V<br>et surveillance<br>de la<br>température<br>extérieure|23|X : Pas d'option<br>H : Alimentation de 24 V, 5 A (utilisation client)<br>J : Surveillance de la température extérieure<br>G : Alimentation 24 V, 5 A (utilisation client) et surveillance de la température extérieure|
|Version du<br>logiciel|24–27|Logiciel réel|
|Langue du<br>logiciel|28|X : ensemble de langues standard|

**Tableau 13.4 Code de type de commande pour les boîtiers F1-F4 et F8-F13**<sup>**2)**</sup>

1) Nécessite les cartes VLT<sup>®</sup> PTC Thermistor Card MCB 112 et VLT<sup>®</sup> Extended Relay Card MCB 113.

### 13.1.3 Options de commande pour tous les boîtiers VLT<sup>®</sup> AutomationDrive FC 302

|**Description**|**Pos.**|**Option possible**|
|---|---|---|
|Options A|29–|AX : Pas d'option A|
||30|A0 : VLT<sup>®</sup>Profibus DP MCA 101 (standard)|
|||A4 : VLT<sup>®</sup>DeviceNet MCA 104 (standard)|
|||A6 : VLT<sup>®</sup>CANopen MCA 105 (standard)|
|||A8 : VLT<sup>®</sup>EtherCAT MCA 124<br>AT : VLT<sup>®</sup>PROFIBUS Converter MCA 113|
|||AU : VLT<sup>®</sup>PROFIBUS Converter MCA 114<br>AL : VLT<sup>®</sup>PROFINET MCA 120|
|||AN : VLT<sup>®</sup>EtherNet/IP MCA 121|
|||AQ : VLT<sup>®</sup>Modbus TCP MCA 122|
|||AY : VLT<sup>®</sup>Powerlink MCA 123|

<span id="page-219"></span>

|**Description**|**Pos.**|**Option possible**|
|---|---|---|
|Options B|31–<br>32|BX : Pas d'option<br>B2 : VLT<sup>®</sup>PTC Thermistor Card MCB 112<br>B4 : VLT<sup>®</sup>Sensor Input MCB 114<br>B6 : VLT<sup>®</sup>Safety Option MCB 150<br>B7 : VLT<sup>®</sup>Safety Option MCB 151<br>B8 : VLT<sup>®</sup>Safety Option MCB 152<br>BK : VLT<sup>®</sup>General Purpose I/O MCB 101<br>BP : VLT<sup>®</sup>Relay Card MCB 105<br>BR : VLT<sup>®</sup>Encoder Input MCB 102 MCB 102<br>BU : VLT<sup>®</sup>Resolver Input MCB 103<br>BZ : VLT<sup>®</sup>Safe PLC I/O MCB 108|
|Options C|33–<br>34|CX : Pas d'option<br>C4 : VLT<sup>®</sup>Motion Control Option MCO 305|
|Options C1|35|X : Pas d'option<br>R : VLT<sup>®</sup>Extended Relay Card MCB 113|
|Logiciel option<br>C|36–<br>37|XX : Contrôleur standard<br>10 : VLT<sup>®</sup>Synchronizing Controller MCO 350 (nécessite l'option C4)<br>11 : VLT<sup>®</sup>Position Controller MCO 351 (nécessite l'option C4)|
|Options D|38–<br>39|DX : Pas d'option<br>D0 : VLT<sup>®</sup>24 V DC Supply MCB 107|

**Tableau 13.5 Options de codes de type de commande pour FC 302**

## 13.2 Numéros de commande pour les options/kits

### 13.2.1 Numéros de commande pour les options A : Bus de terrain

|**Description**|**Référe**|**nce**|
|---|---|---|
||**Non tropicalisé**|**Tropicalisé**|
|VLT<sup>®</sup>Profibus DP MCA 101|130B1100|130B1200|
|VLT<sup>®</sup>DeviceNet MCA 104|130B1102|130B1202|
|VLT<sup>®</sup>CANopen MCA 105|130B1103|130B1205|
|VLT<sup>®</sup>PROFIBUS Converter MCA 113|–|130B1245|
|VLT<sup>®</sup>PROFIBUS Converter MCA 114|–|130B1246|
|VLT<sup>®</sup>PROFINET MCA 120|130B1135|130B1235|
|VLT<sup>®</sup>EtherNet/IP MCA 121|130B1119|130B1219|
|VLT<sup>®</sup>Modbus TCP MCA 122|130B1196|130B1296|
|VLT<sup>®</sup>Powerlink MCA 123|130B1489|130B1490|
|VLT<sup>®</sup>EtherCAT MCA 124|130B5546|130B5646|

**Tableau 13.6 Numéros de commande pour les options A**

Pour des informations concernant la compatibilité des options de bus de terrain et d'application avec des versions logicielles moins récentes, contacter le distributeur Danfoss.

<span id="page-220"></span>

### 13.2.2 Numéros de commande pour les options B : Extensions fonctionnelles

|**Description**|**Référe**|**nce**|
|---|---|---|
||**Non tropicalisé**|**Tropicalisé**|
|VLT<sup>®</sup>General Purpose I/O MCB 101|130B1125|130B1212|
|VLT<sup>®</sup>Encoder Input MCB 102|130B1115|130B1203|
|VLT<sup>®</sup>Resolver Input MCB 103|130B1127|130B1227|
|VLT<sup>®</sup>Relay Card MCB 105|130B1110|130B1210|
|VLT<sup>®</sup>Safe PLC I/O MCB 108|130B1120|130B1220|
|VLT<sup>®</sup>PTC Thermistor Card MCB 112|–|130B1137|
|VLT<sup>®</sup>Sensor Input MCB 114|130B1172|130B1272|
|VLT<sup>®</sup>Safety Option MCB 150|–|130B3280|
|VLT<sup>®</sup>Safety Option MCB 151|–|130B3290|
|VLT<sup>®</sup>Safety Option MCB 152|–|130B9860|

**Tableau 13.7 Numéros de commande pour les options B**

13.2.3 Numéros de commande pour les options C : contrôle de mouvement et carte relais

|**Description**|**Référe**|**nce**|
|---|---|---|
||**Non tropicalisé**|**Tropicalisé**|
|VLT<sup>®</sup>Motion Control Option MCO 305|130B1134|130B1234|
|VLT<sup>®</sup>Synchronizing Controller MCO 350|130B1152|130B1252|
|VLT<sup>®</sup>Position Controller MCO 351|130B1153|120B1253|
|VLT<sup>®</sup>Center Winder MCO 352|130B1165|130B1166|
|VLT<sup>®</sup>Extended Relay Card MCB 113|130B1164|130B1264|

**Tableau 13.8 Numéros de commande pour les options C**

### 13.2.4 Numéros de commande des options D : alimentation de secours 24 V

|**Description**|**Référe**|**nce**|
|---|---|---|
||**Non tropicalisé**|**Tropicalisé**|
|VLT<sup>®</sup>24 V DC Supply MCB 107|130B1108|130B1208|

**Tableau 13.9 Numéros de commande des options D**

### 13.2.5 Références des options logicielles

|**Description**|**Référence**|
|---|---|
|VLT<sup>®</sup>Logiciel de programmation MCT 10 – 1 utilisateur.|130B1000|
|VLT<sup>®</sup>Logiciel de programmation MCT 10 – 5 utilisateurs.|130B1001|
|VLT<sup>®</sup>Logiciel de programmation MCT 10 – 10 utilisateurs.|130B1002|
|VLT<sup>®</sup>Logiciel de programmation MCT 10 – 25 utilisateurs.|130B1003|
|VLT<sup>®</sup>Logiciel de programmation MCT 10 – 50 utilisateurs.|130B1004|
|VLT<sup>®</sup>Logiciel de programmation MCT 10 – 100 utilisateurs.|130B1005|
|VLT<sup>®</sup>Logiciel de programmation MCT 10 – Nombre illimité d'utilisateurs.|130B1006|

**Tableau 13.10 Références des options logicielles**

<span id="page-221"></span>

### 13.2.6 Références des kits

|**Type**<br>Matériel divers|**Description**|**Référence**|
|---|---|---|
|<br>USB dans la porte, E1 et F1-F13|Kit de rallonge USB permettant d'accéder aux contrôles d'entraî-<br>nement via un ordinateur portable sans ouvrir le variateur.|E1-E2 – 130B1156<br>F1-F13 – 176F1784|
|Entrée supérieure – Câbles du<br>moteur, F1/F3|Permet l'installation de câbles moteur par le haut de l'armoire latérale<br>du moteur. Doit être utilisé avec le kit des bornes communes du<br>moteur. Uniquement pour les boîtiers F1/F3.|Armoire 400 mm (15,7 po) –<br>176F1838<br>Armoire 600 mm (23,6 po) –<br>176F1839|
|Entrée supérieure – Câbles du<br>moteur, F2/F4|Permet l'installation de câbles moteur par le haut de l'armoire latérale<br>du moteur. Doit être utilisé avec le kit des bornes communes du<br>moteur. Uniquement pour les boîtiers F2/F4.|Armoire 400 mm (15,7 po) –<br>176F1840<br>Armoire 600 mm (23,6 po) –<br>176F1841|
|Entrée supérieure – Câbles du<br>moteur,<br>F8-F13|Permet l'installation de câbles moteur par le haut de l'armoire latérale<br>du moteur. Doit être utilisé avec le kit des bornes communes du<br>moteur. Uniquement pour les boîtiers F8-F13.|Contacter l'usine|
|Entrée supérieure – Câbles<br>secteur, F1-F2|Permet l'installation de câbles secteur par le haut de l'armoire secteur<br>latérale. Le kit doit être commandé avec le kit des bornes communes<br>du moteur. Uniquement pour les boîtiers F1-F2|Armoire 400 mm (15,7 po) –<br>176F1832<br>Armoire 600 mm (23,6 po) –<br>176F1833|
|Entrée supérieure – Câbles<br>secteur, F3-F4 avec sectionneur|Permet l'installation de câbles secteur par le haut de l'armoire secteur<br>latérale. Le kit doit être commandé avec le kit des bornes communes<br>du moteur. Uniquement pour les boîtiers F3-F4 avec sectionneur.|Armoire 400 mm (15,7 po) –<br>176F1834<br>Armoire 600 mm (23,6 po) –<br>176F1835|
|Entrée supérieure – Câbles<br>secteur, F3-F4|Permet l'installation de câbles secteur par le haut de l'armoire secteur<br>latérale. Le kit doit être commandé avec le kit des bornes communes<br>du moteur. Uniquement pour les boîtiers F3-F4.|Armoire 400 mm (15,7 po) –<br>176F1836<br>Armoire 600 mm (23,6 po) –<br>176F1837|
|Entrée supérieure – Câbles<br>secteur,<br>F8-F13|Permet l'installation de câbles secteur par le haut de l'armoire secteur<br>latérale. Le kit doit être commandé avec le kit des bornes communes<br>du moteur. Uniquement pour les boîtiers F8-F13.|Contacter l'usine|
|Entrée supérieure – Câbles de<br>bus de terrain, E2|Permet l'installation de câbles de bus de terrain par le haut du<br>variateur. Le kit est IP20/Châssis lorsqu'il est installé, mais un autre<br>presse-étoupe homologue peut être utilisé pour augmenter la<br>protection nominale. Uniquement pour les boîtiers E2.|176F1742|
|Bornes communes du moteur,<br>F1-F4|Fournit les barres omnibus et le matériel nécessaires pour relier les<br>bornes du moteur entre les onduleurs en parallèle et la borne seule<br>(par phase) pour adapter l'installation du kit d'entrée supérieure côté<br>moteur. Ce kit équivaut à l'option de bornes communes du moteur<br>d'un variateur. Ce kit n'est pas nécessaire pour installer le kit d'entrée<br>supérieure côté moteur si l'option de bornes communes du moteur a<br>été spécifiée lors de la commande du variateur.<br>Également recommandé pour relier la sortie d'un variateur à un filtre<br>de sortie ou un contacteur de sortie. Les bornes communes du<br>moteur éliminent le besoin de câbles de longueurs égales entre<br>chaque onduleur et le point commun du filtre de sortie (ou du<br>moteur).|Armoire 400 mm (15,7 po) –<br>176F1845<br>Armoire 600 mm (23,6 po) –<br>176F1846|
|Boîtier NEMA 3R, E2|Conçu pour être utilisé avec les variateurs IP00/IP20/Châssis afin<br>d'atteindre une protection nominale contre les infiltrations NEMA-3R<br>ou NEMA-4. Ces protections ont été conçues pour un usage extérieur<br>afin d'offrir une protection en cas de mauvais temps. Uniquement<br>pour les boîtiers E2.|Boîtier soudé – 176F0298<br>Boîtier Rittal – 176F1852|

<span id="page-222"></span>

**Comment commander un variat...**

|**Type**|**Description**|**Référence**|
|---|---|---|
|Socle, E1-E2|Le kit de socle est un socle haut de 400 mm (15,8 po) qui permet au<br>variateur d'être monté au sol. La façade du socle a des ouvertures<br>pour faciliter l'entrée d'air pour refroidir les composants de puissance.<br>Uniquement pour les boîtiers E1-E2.|176F6739|
|Plaque d'options d'entrée, E1-E2|Permet d'ajouter des fusibles, un sectionneur et des fusibles, un RFI,<br>un RFI et des fusibles, ou encore un RFI, un sectionneur et des<br>fusibles. Uniquement pour les boîtiers E1-E2.|Contacter l'usine|
|Conversion IP20, E2|Fournit au variateur une protection nominale contre les infiltrations<br>IP20/Châssis protégé. Uniquement pour les boîtiers E2.|176F1884|
|**Kits de refroidissement par le ca**|**nal de ventilation arrière**||
|Entrée arrière/sortie arrière, E1|Permet de faire entrer et sortir l'air de refroidissement depuis l'arrière<br>du variateur. Le kit inclut un couvercle supérieur et un couvercle<br>inférieur pour boîtier E1 avec une protection nominale IP21/54 (Type<br>1/12).|176F1946|
|Entrée arrière/sortie arrière, E2|Permet de faire entrer et sortir l'air de refroidissement depuis l'arrière<br>du variateur. Le kit inclut un couvercle supérieur et un couvercle<br>inférieur pour boîtier E2 avec une protection nominale IP00 (Châssis).|Boîtier soudé – 176F1861<br>Boîtier Rittal – 176F1783|
|Entrée arrière/sortie arrière, F1-<br>F13|Permet de faire entrer et sortir l'air de refroidissement depuis l'arrière<br>du variateur. Les plaques sont déjà incluses sur le variateur. Contacter<br>l'usine pour obtenir des instructions concernant l'installation.|Contacter l'usine|
|Entrée basse/sortie haute, E2|Permet de faire entrer l'air de refroidissement dans la position basse<br>et de le faire sortir par la position haute du variateur. Ce kit est conçu<br>pour les boîtiers E2 uniquement.|Armoire 2 000 mm (78,7 po) –<br>176F1850<br>Armoire 2 200 mm (86,6 po) –<br>176F0299|
|Sortie haute, E2|Permet de faire sortir l'air de refroidissement par la position haute du<br>variateur. Ce kit est conçu pour les boîtiers E2 uniquement.|176F1776|
|**LCP**|||
|LCP 101|Panneau de commande local numérique (NLCP)|130B1124|
|LCP 102|Panneau de commande local graphique (GLCP)|130B1107|
|Câble LCP|Câble LCP distinct, 3 m (9 pi).|175Z0929|
|Kit LCP, IP21|Kit de montage sur porte comprenant LCP graphique, fixations, câble<br>de 3 m (9 pi) et joint|130B1113|
|Kit LCP, IP21|Kit de montage sur porte comprenant LCP numérique, fixations et<br>joint|130B1114|
|Kit LCP, IP21|Kit de montage sur porte pour tous les LCP, comprenant fixations,<br>câble de 3 m (9 pi) et joint|130B1117|

**Tableau 13.11 Kits disponibles pour les boîtiers E1-E2 et F1-F13**

## 13.3 Références pour les filtres et résistances de freinage

Consulter les manuels de configuration suivants pour connaître les spécifications de dimensionnement et les références pour les filtres et résistances de freinage :

- Manuel de configuration du VLT<sup>®</sup> Brake Resistor MCE 101.

- Manuel de configuration des VLT<sup>®</sup> Advanced Harmonic Filters AHF 005/AHF 010.

- Manuel de configuration des filtres de sortie.

## 13.4 Pièces de rechange

Consulter l'atelier VLT<sup>®</sup> [ou le système de configuration du variateur (www.danfoss.com/drives) pour connaître les pièces de](http://www.danfoss.com/drives) rechange disponibles pour votre application.

<span id="page-223"></span>
