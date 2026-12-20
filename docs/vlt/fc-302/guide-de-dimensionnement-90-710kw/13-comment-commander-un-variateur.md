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

|**Description**|**Pos.**|**Choix possible**|
|---|---|---|
|Groupe de produits|1-6|FC-302|
|Modèle|7–10|N55 : 55 kW (60 HP)<br>N75 : 75 kW (75 HP)<br>N90 : 90 kW (100-125 HP)<br>N110 : 110 kW (125-150 HP)<br>N132 : 132 kW (150-200 HP)<br>N160 : 160 kW (200-250 HP)<br>N200 : 200 kW (250-300 HP)<br>N250 : 250 kW (300-350 HP)<br>N315 : 315 kW (350-450 HP)|
|Tension secteur|11-12|T5 : 380-500 V CA<br>T7 : 525-690 V CA|
|Boîtier|13-15|E20 : IP20 (châssis – Pour une installation dans une protection extérieure)<br>E2S : IP20/châssis – Châssis D3h<br>E21 : IP21 (NEMA 1)<br>E2D : IP21/Type 1 Châssis D1h<br>E54 : IP54 (NEMA 12)<br>E5D : IP54/Type 12 Châssis D1h<br>E2M : IP21 (NEMA 1) avec blindage secteur<br>E5M : IP54 (NEMA 12) avec blindage secteur<br>C20 : IP20 (châssis) + canal de ventilation arrière en acier inoxydable<br>C2S : IP20/châssis avec canal de ventilation arrière en acier inoxydable –<br>Châssis D3h<br>H21 : IP21 (NEMA 1) + chauffage<br>H54 : IP54 (NEMA 12) + chauffage|
|Filtre RFI|16-17|H2 : filtre RFI classe A2 (standard)<br>H4 : filtre RFI classe A1<sup>1)</sup>|
|Frein|18|X : pas de frein IGBT<br>B : frein IGBT monté<br>R : bornes régénératrices<br>S : frein + régénération (IP20 uniquement)|
|Affichage|19|G : panneau de commande local graphique LCP<br>N : panneau de commande local numérique (LCP)<br>X : aucun panneau de commande local|
|Tropicalisation PCB|20|C : PCB tropicalisé<br>R : PCB tropicalisé et renforcé|
|Option secteur|21|X : pas d'option secteur<br>3 : sectionneur secteur et fusible<br>4 : contacteur secteur + fusibles<br>7 : fusible<br>A : fusible et répartition de la charge (IP20 uniquement)<br>D : bornes de répartition de la charge (IP20 uniquement)<br>E : sectionneur secteur + contacteur + fusibles<br>J : disjoncteur + fusibles|
|Adaptation|22|X : entrées de câble standard|
|Adaptation|23|X : pas d'adaptation<br>Q : panneau d'accès au dissipateur de chaleur|
|Version du logiciel|24-27|Logiciel réel|
|Langue du logiciel|28|X : ensemble de langues standard|

**Tableau 13.3 Code de type de commande pour les boîtiers D1h-D8h**

1) Disponible pour tous les châssis D.

<span id="page-200"></span>

### 13.1.2 Code de type de commande pour les boîtiers E1h-E4h

|**Description**|**Position**|**Option possible**|
|---|---|---|
|Groupe de produits|1–6|FC-302|
|Modèle|7–10|N315 : 315 kW (450 HP)<br>N355 : 355 kW (400-500 HP)<br>N400 : 400 kW (400-550 HP)<br>N450 : 450 kW (600 HP)<br>N500 : 500 kW (500-650 HP)<br>N560 : 560 kW (600 HP)<br>N630 : 630 kW (650 HP)<br>N710 : 710 kW (750 HP)|
|Tension secteur|11–12|T5 : 380-500 V CA<br>T7 : 525-690 V CA|
|Boîtier|13–15|E00 : IP00/Châssis (boîtiers E3h/E4h avec régén. sup./répartition charge uniquement)<br>E20 : IP20/Châssis<br>E21 : IP21/Type 1<br>E54 : IP54/Type 12<br>E2M : IP21/Type 1 + blindage secteur<br>E5M : IP54/Type 12 + blindage secteur<br>H21 : IP21/Type 1 + appareil de chauffage<br>H54 : IP54/Type 12 + appareil de chauffage<br>C20 : IP20/Type 1 + canal de ventilation arrière en acier inoxydable<br>C21 : IP21/Type 1 + canal de ventilation arrière en acier inoxydable<br>C54 : IP54/Type 12 + canal de ventilation arrière en acier inoxydable<br>C2M : IP21/Type 1 + blindage secteur + canal de ventilation arrière en acier inoxydable<br>C5M : IP54/Type 12 + blindage secteur + canal de ventilation arrière en acier inoxydable<br>C2H : IP21/Type 1 + appareil de chauffage + canal de ventilation arrière en acier inoxydable<br>C5H : IP54/Type 12 + appareil de chauffage + canal de ventilation arrière en acier<br>inoxydable|
|Filtre RFI|16–17|H2 : filtre RFI, classe A2 (C3)<br>H4 : filtre RFI, classe A1 (C2)|
|Frein|18|X : aucun hacheur de freinage<br>B : hacheur de freinage monté<br>T : Safe Torque Off (STO)<br>U : hacheur de freinage + Safe Torque Off<br>R : bornes régénératrices<br>S : hacheur de freinage + bornes régén. (boîtiers E3h/E4h uniquement)|
|Affichage|19|X : sans LCP<br>G : LCP graphique (LCP-102)<br>J : sans LCP + USB accessible en face avant de la porte<br>L : LCP graphique + USB accessible en face avant de la porte|
|Tropicalisation PCB|20|C : PCB tropicalisé<br>R : PCB tropicalisé 3C3 + renforcé|
|Option secteur|21|X : pas d'option secteur<br>3 : sectionneur secteur + fusibles<br>7 : fusibles<br>A : fusibles + bornes de répartition de la charge (boîtiers E3h/E4h uniquement)<br>D : bornes de répartition de la charge (boîtiers E3h/E4h uniquement)|
|Matériel, adaptation A|22|X : pas d'option|
|Matériel, adaptation B|23|X : pas d'option<br>Q : accès au dissipateur de chaleur|
|Version du logiciel|24–28|SXXX : dernière version – Logiciel standard<br>S067 : logiciel de contrôle de mouvement intégré|

<span id="page-201"></span>

|**Description**|**Position**|**Option possible**|
|---|---|---|
|Langue du logiciel|28|X : ensemble de langues standard|

**Tableau 13.4 Code de type de commande pour les boîtiers E1h-E4h**

### 13.1.3 Options de commande pour tous les boîtiers VLT<sup>®</sup> AutomationDrive FC 302

|**Description**|**Pos.**|**Option possible**|
|---|---|---|
|Options A|29–<br>30|AX : Pas d'option A<br>A0 : VLT<sup>®</sup>Profibus DP MCA 101 (standard)<br>A4 : VLT<sup>®</sup>DeviceNet MCA 104 (standard)<br>A6 : VLT<sup>®</sup>CANopen MCA 105 (standard)<br>A8 : VLT<sup>®</sup>EtherCAT MCA 124<br>AT : VLT<sup>®</sup>PROFIBUS Converter MCA 113<br>AU : VLT<sup>®</sup>PROFIBUS Converter MCA 114<br>AL : VLT<sup>®</sup>PROFINET MCA 120<br>AN : VLT<sup>®</sup>EtherNet/IP MCA 121<br>AQ : VLT<sup>®</sup>Modbus TCP MCA 122<br>AY : VLT<sup>®</sup>Powerlink MCA 123|
|Options B|31–<br>32|BX : Pas d'option<br>B2 : VLT<sup>®</sup>PTC Thermistor Card MCB 112<br>B4 : VLT<sup>®</sup>Sensor Input MCB 114<br>B6 : VLT<sup>®</sup>Safety Option MCB 150<br>B7 : VLT<sup>®</sup>Safety Option MCB 151<br>B8 : VLT<sup>®</sup>Safety Option MCB 152<br>BK : VLT<sup>®</sup>General Purpose I/O MCB 101<br>BP : VLT<sup>®</sup>Relay Card MCB 105<br>BR : VLT<sup>®</sup>Encoder Input MCB 102 MCB 102<br>BU : VLT<sup>®</sup>Resolver Input MCB 103<br>BZ : VLT<sup>®</sup>Safe PLC I/O MCB 108|
|Options C|33–<br>34|CX : Pas d'option<br>C4 : VLT<sup>®</sup>Motion Control Option MCO 305|
|Options C1|35|X : Pas d'option<br>R : VLT<sup>®</sup>Extended Relay Card MCB 113|
|Logiciel option|36–|XX : Contrôleur standard|
|C|37|10 : VLT<sup>®</sup>Synchronizing Controller MCO 350 (nécessite l'option C4)<br>11 : VLT<sup>®</sup>Position Controller MCO 351 (nécessite l'option C4)|
|Options D|38–<br>39|DX : Pas d'option<br>D0 : VLT<sup>®</sup>24 V DC Supply MCB 107|

**Tableau 13.5 Options de codes de type de commande pour FC 302**

<span id="page-202"></span>

## 13.2 Références des options et accessoires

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

### 13.2.3 Numéros de commande pour les options C : contrôle de mouvement et carte relais

|**Description**|**Référe**|**nce**|
|---|---|---|
||**Non tropicalisé**|**Tropicalisé**|
|VLT<sup>®</sup>Motion Control Option MCO 305|130B1134|130B1234|
|VLT<sup>®</sup>Synchronizing Controller MCO 350|130B1152|130B1252|
|VLT<sup>®</sup>Position Controller MCO 351|130B1153|120B1253|
|VLT<sup>®</sup>Center Winder MCO 352|130B1165|130B1166|
|VLT<sup>®</sup>Extended Relay Card MCB 113|130B1164|130B1264|

**Tableau 13.8 Numéros de commande pour les options C**

<span id="page-203"></span>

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

### 13.2.6 Références pour les kits D1h–D8h

|**Type**|**Description**|**Référence**|
|---|---|---|
|**Matériel divers**|||
|Blindage intempéries NEMA 3R,<br>D1h|Blindage conçu pour protéger le variateur du rayonnement direct, de<br>la neige et des débris. Les variateurs utilisant ce blindage doivent être<br>commandés à l’usine comme « prêts pour NEMA 3R », que vous<br>trouverez dans le code de type dans l’option de boîtier E5S.|176F6302|
|Blindage intempéries NEMA 3R,<br>D2h|Blindage conçu pour protéger le variateur du rayonnement direct, de<br>la neige et des débris. Les variateurs utilisant ce blindage doivent être<br>commandés à l’usine comme « prêts pour NEMA 3R », que vous<br>trouverez dans le code de type dans l’option de boîtier E5S.|176F6303|
|NEMA 3R pour kit de refroidis-<br>sement entrée arrière/sortie<br>arrière dans un boîtier soudé,<br>D3h|Assure un niveau de protection nominal NEMA 3R ou NEMA 4. Ces<br>boîtiers ont été conçus pour un usage extérieur afin d’offrir une<br>protection en cas de mauvais temps.|176F3521|
|NEMA 3R pour kit de refroidis-<br>sement entrée arrière/sortie<br>arrière dans un boîtier Rittal,<br>D3h|Assure un niveau de protection nominal NEMA 3R ou NEMA 4. Ces<br>boîtiers ont été conçus pour un usage extérieur afin d’offrir une<br>protection en cas de mauvais temps.|176F3633|
|NEMA 3R pour kit de refroidis-<br>sement entrée arrière/sortie<br>arrière dans un boîtier soudé,<br>D4h|Assure un niveau de protection nominal NEMA 3R ou NEMA 4. Ces<br>boîtiers ont été conçus pour un usage extérieur afin d’offrir une<br>protection en cas de mauvais temps.|176F3526|
|NEMA 3R pour kit de refroidis-<br>sement entrée arrière/sortie<br>arrière dans un boîtier Rittal,<br>D3h|Assure un niveau de protection nominal NEMA 3R ou NEMA 4. Ces<br>boîtiers ont été conçus pour un usage extérieur afin d’offrir une<br>protection en cas de mauvais temps.|176F3634|
|Plaque d’adaptation, D1h/D3h|Plaque utilisée pour remplacer un boîtier D1/D3 par le boîtier<br>D1h/D3h en utilisant la même configuration de montage.|176F3409|
|Plaque d’adaptation, D2h/D4h|Plaque utilisée pour remplacer un boîtier D2/D4 par le boîtier<br>D2h/D4h en utilisant la même configuration de montage.|176F3410|

<span id="page-204"></span>

|**Type**<br>|**Description**<br>|**Réfé**<br>|**rence**<br>|
|---|---|---|---|
|Kit de gaine de canal de<br>ventilation arrière, D3h|Kit de gaine convertissant le boîtier en ventilation avec entrée basse/<br>sortie haute ou ventilation haute uniquement. Taille de boîtier : 1 800<br>mm (70,9 po).|176F|3627|
|Kit de gaine de canal de<br>ventilation arrière, D3h|Kit de gaine convertissant le boîtier en ventilation avec entrée basse/<br>sortie haute ou ventilation haute uniquement. Taille de boîtier : 2 000<br>mm (78,7 po).|176F|3629|
|Kit de gaine de canal de<br>ventilation arrière, D4h|Kit de gaine convertissant le boîtier en ventilation avec entrée basse/<br>sortie haute ou ventilation haute uniquement. Taille de boîtier : 1 800<br>mm (70,9 po).|176F|3628|
|Kit de gaine de canal de<br>ventilation arrière, D4h|Kit de gaine convertissant le boîtier en ventilation avec entrée basse/<br>sortie haute ou ventilation haute uniquement. Taille de boîtier : 2 000<br>mm (78,7 po).|176F|3630|
|Socle, D1h|Socle haut de 400 mm (15,7 po) permettant au variateur d’être monté<br>au sol. La façade du socle a des ouvertures pour faciliter l’entrée d’air<br>pour refroidir les composants de puissance.|176F|3631|
|Socle, D2h|Socle haut de 400 mm (15,7 po) permettant au variateur d’être monté<br>au sol. La façade du socle a des ouvertures pour faciliter l’entrée d’air<br>pour refroidir les composants de puissance.|176F|3632|
|Socle, D5h/D6h|Socle haut de 200 mm (7,9 po) permettant au variateur d’être monté<br>au sol. La façade du socle a des ouvertures pour faciliter l’entrée d’air<br>pour refroidir les composants de puissance.|176F|3452|
|Socle, D7h/D8h|Socle haut de 200 mm (7,9 po) permettant au variateur d’être monté<br>au sol. La façade du socle a des ouvertures pour faciliter l’entrée d’air<br>pour refroidir les composants de puissance.|176F|3539|
|Entrée supérieure des câbles de<br>bus de terrain, D1h–D8h|Permet d’installer des câbles de bus de terrain par le haut du<br>variateur. Le kit est IP20/châssis une fois installé, mais un autre<br>connecteur homologue peut être utilisé pour augmenter la protection<br>nominale.|176F|3594|
|USB dans la porte, D1h–D8h<br>(IP20/châssis)|Kit de rallonge USB permettant d’accéder aux contrôles d’entraî-<br>nement via un ordinateur portable sans ouvrir le variateur.|Contact|er l'usine|
|USB dans la porte, D1h–D8h<br>(IP21/Type 1 et IP54/Type 12)|Kit de rallonge USB permettant d’accéder aux contrôles d’entraî-<br>nement via un ordinateur portable sans ouvrir le variateur.|Contact|er l'usine|
|Option de plaque d’entrée,<br>D1h–D8h|Permet d’ajouter des options de fusibles, sectionneurs/fusibles, RFI,<br>FRI/fusibles et RFI/sectionneur/fusibles.|Contact|er l'usine|
|Blocs de raccordement|Blocs de raccordement à vis pour remplacer les bornes à ressort.<br>(1 sac de connecteurs à 10 broches, 1 sac de connecteurs à 6 broches<br>et 1 sac de connecteurs à 3 broches)|130B|1116|
|**Kits de refroidissement par le ca**|**nal de ventilation arrière**|**Standard**|**Acier**<br>**inoxydable**|
|Entrée arrière/sortie arrière<br>(boîtiers non Rittal), D3h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. N’inclut pas de plaques de montage dans le boîtier. Ce<br>kit est seulement utilisé pour le boîtier D3h.|176F3519|176F3520|
|Entrée arrière/sortie arrière<br>(boîtiers non Rittal), D4h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. N’inclut pas de plaques de montage dans le boîtier. Ce<br>kit est seulement utilisé pour le boîtier D4h.|176F3524|176F3525|
|Entrée basse/sortie arrière,<br>D1h/D3h|Permet de faire entrer l’air de refroidissement dans la position basse<br>et de le faire sortir par l’arrière du variateur. Ce kit est seulement<br>utilisé pour les boîtiers D1h/D3h.|176F3522|176F3523|
|Entrée basse/sortie arrière,<br>D2h/D4h|<br>Permet de faire entrer l’air de refroidissement dans la position basse<br>et de le faire sortir par l’arrière du variateur. Ce kit est seulement<br>utilisé pour les boîtiers D2h/D4h.|176F3527|176F3528|
|Entrée arrière/sortie arrière, D1h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. Ce kit est seulement utilisé pour le boîtier D1h.|176F3648|176F3656|
|Entrée arrière/sortie arrière, D2h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. Ce kit est seulement utilisé pour le boîtier D2h.|176F3649|176F3657|

<span id="page-205"></span>

|**Type**|**Description**|**Référ**|**ence**|
|---|---|---|---|
|Entrée arrière/sortie arrière, D3h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. Ce kit est seulement utilisé pour le boîtier D3h.|176F3625|176F3654|
|Entrée arrière/sortie arrière, D4h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. Ce kit est seulement utilisé pour le boîtier D4h.|176F3626|176F3655|
|Entrée arrière/sortie arrière,<br>D5h/D6h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. Ce kit est seulement utilisé pour les boîtiers D5h/D6h.|176F3530|–|
|Entrée arrière/sortie arrière,<br>D7h/D8h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. Ce kit est seulement utilisé pour les boîtiers D7h/D8h.|176F3531|–|
|**LCP**||||
|LCP 101|Panneau de commande local numérique (NLCP).|130B|1124|
|LCP 102|Panneau de commande local graphique (GLCP).|130B|1107|
|Câble LCP|Câble LCP distinct, 3 m (9 pi).|175Z|0929|
|Kit LCP, IP21|Kit de montage du panneau comprenant LCP graphique, fixations,<br>câble de 3 m (9 pi) et joint.|130B|1113|
|Kit LCP, IP21|Kit de montage du panneau comprenant LCP numérique, fixations et<br>joint.|130B|1114|
|Kit LCP, IP21|Kit de montage du panneau pour tous les LCP, comprenant fixations,<br>câble de 3 m (9 pi) et joint.|130B|1117|
|**Options externes**||||
|Ethernet/IP|Ethernet maître.|175N|2584|

**Tableau 13.11 Kits disponibles pour les boîtiers D1h–D8h**

### 13.2.7 Références pour les kits E1h–E4h

|**Type**|**Description**|**Référ**|**ence**|
|---|---|---|---|
|**Matériel divers**||||
|Entrée supérieure Profibus, E1h–<br>E4h|Arrivée par le haut pour protection nominale IP54.|176F|1742|
|USB dans la porte, E1h–E4h|Kit de rallonge USB permettant d’accéder aux contrôles d’entraî-<br>nement via un ordinateur portable sans ouvrir le variateur.|130B|1156|
|Barre de mise à la terre|Points de mise à la terre supplémentaires pour les variateurs E1h et<br>E2h.|176F|6609|
|Blindage secteur, E1h|Plaque de protection contre les pièces nues sous tension pour<br>prévenir tout contact accidentel.|176F|6619|
|Blindage secteur, E2h|Plaque de protection contre les pièces nues sous tension pour<br>prévenir tout contact accidentel.|176F|6620|
|Blocs de raccordement|Blocs de raccordement à vis pour remplacer les bornes à ressort.<br>(1 sac de connecteurs à 10 broches, 1 sac de connecteurs à 6 broches<br>et 1 sac de connecteurs à 3 broches)|130B|1116|
|**Kits de refroidissement par le**<br>**canal de ventilation arrière**||**Standard**|**Acier**<br>**inoxydable**|
|Entrée basse/sortie haute, E3h|Permet de faire entrer l’air de refroidissement dans la position basse<br>et de le faire sortir par la position haute du variateur. Kit seulement<br>utilisé pour le boîtier E3h avec le socle de 600 mm (21,6 po).|176F6606|–|
|Entrée basse/sortie haute, E3h|Permet de faire entrer l’air de refroidissement dans la position basse<br>et de le faire sortir par la position haute du variateur. Kit seulement<br>utilisé pour le boîtier E3h avec socle de 800 mm (31,5 po).|176F6607|–|
|Entrée basse/sortie haute, E4h|Permet de faire entrer l’air de refroidissement dans la position basse<br>et de le faire sortir par la position haute du variateur. Kit seulement<br>utilisé pour le boîtier E4h avec le socle de 800 mm (31,5 po).|176F6608|–|
|Entrée arrière/sortie arrière, E1h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. Kit seulement utilisé pour le boîtier E1h.|176F6617|–|

<span id="page-206"></span>

|**Type**|**Description**|**Référ**|**ence**|
|---|---|---|---|
|Entrée arrière/sortie arrière, E2h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. Kit seulement utilisé pour le boîtier E2h.|176F6618|–|
|Entrée arrière/sortie arrière, E3h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. Kit seulement utilisé pour le boîtier E3h.|176F6610|–|
|Entrée arrière/sortie arrière, E4h|Permet de faire entrer et sortir l’air de refroidissement depuis l’arrière<br>du variateur. Kit seulement utilisé pour le boîtier E4h.|176F6611|–|
|Entrée basse/sortie arrière, E3h|Permet de faire entrer l’air de refroidissement dans la position basse<br>et de le faire sortir par l’arrière du variateur. Kit seulement utilisé pour<br>le boîtier E3h avec le socle de 600 mm (21,6 po).|176F6612|–|
|Entrée basse/sortie arrière, E3h|Permet de faire entrer l’air de refroidissement dans la position basse<br>et de le faire sortir par l’arrière du variateur. Kit seulement utilisé pour<br>le boîtier E3h avec le socle de 800 mm (31,5 po).|176F6613|–|
|Entrée basse/sortie arrière, E4h|Permet de faire entrer l’air de refroidissement dans la position basse<br>et de le faire sortir par l’arrière du variateur. Kit seulement utilisé pour<br>le boîtier E4h avec socle de 800 mm (31,5 po).|176F6614|–|
|Entrée arrière/sortie haute, E3h|Permet de faire entrer l’air de refroidissement par l’arrière et de le<br>faire sortir par la position haute du variateur. Kit seulement utilisé<br>pour le boîtier E3h.|176F6615|–|
|Entrée arrière/sortie haute, E4h|Permet de faire entrer l’air de refroidissement par l’arrière et de le<br>faire sortir par la position haute du variateur. Kit seulement utilisé|176F6616|–|
||pour le boîtier E4h.|||
|**LCP**||||
|LCP 101|Panneau de commande local numérique (NLCP).|130B|1124|
|LCP 102|Panneau de commande local graphique (GLCP).|130B|1107|
|Câble LCP|Câble LCP distinct, 3 m (9 pi).|175Z|0929|
|Kit LCP, IP21|Kit de montage du panneau comprenant LCP graphique, fixations,<br>câble de 3 m (9 pi) et joint.|130B|1113|
|Kit LCP, IP21|Kit de montage du panneau comprenant LCP numérique, fixations et<br>joint.|130B|1114|
|Kit LCP, IP21|Kit de montage du panneau pour tous les LCP, comprenant fixations,<br>câble de 3 m (9 pi) et joint.|130B|1117|
|**Options externes**||||
|Ethernet/IP|Ethernet maître.|175N|2584|

**Tableau 13.12 Kits disponibles pour les boîtiers E1h–E4h**

## 13.3 Références pour les filtres et résistances de freinage

Consulter les manuels de configuration suivants pour connaître les spécifications de dimensionnement et les références pour les filtres et résistances de freinage :

- Manuel de configuration du VLT<sup>®</sup> Brake Resistor MCE 101.

- Manuel de configuration des VLT<sup>®</sup> Advanced Harmonic Filters AHF 005/AHF 010.

- Manuel de configuration des filtres de sortie.

## 13.4 Pièces de rechange

Consulter l'atelier VLT<sup>®</sup> [ou le système de configuration du variateur (www.danfoss.com/drives) pour connaître les pièces de](http://www.danfoss.com/drives) rechange disponibles pour votre application.

<span id="page-207"></span>
