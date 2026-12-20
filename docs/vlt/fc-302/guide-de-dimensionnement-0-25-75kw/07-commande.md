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

|**Description**|**Pos.**|**Choixpossibles**|
|---|---|---|
|Groupe de<br>produits|1-3|FC 30x|
|Série de<br>variateur|4-6|301: FC 301<br>302: FC 302|
|Dimension-<br>nement<br>puissance|8-10|0,25-75 kW|
|Phases|11|Triphasé (T)|
|Tension<br>secteur|11-12|T2 : 200-240 V<br>T4 : 380-480 V<br>T5 : 380-500 V<br>T6 : 525-600 V<br>T7 : 525-690 V|
|Protection|13-15|E20 : IP20<br>E55 : IP55/NEMA Type 12<br>P20 : IP20 (avec plaque arrière)<br>P21 : IP21/NEMA Type 1 (avec plaque arrière)<br>P55 : IP55/NEMA Type 12 (avec plaque arrière)<br>Z20 : IP20<sup>1)</sup><br>E66 : IP66|

<span id="page-92"></span>

|**Description**|**Pos.**|**Choixpossibles**|
|---|---|---|
|Filtre RFI|16-17|Hx : Aucun filtre CEM intégré dans le variateur de fréquence (unités de 600 V uniquement)<br>H1 : Filtre CEM intégré. Conforme à la norme EN 55011 classe A1/B et EN/CEI 61800-3 catégorie 1/2<br>H2 : Pas de filtre CEM supplémentaire. Conforme à EN 55011 classe A2 et EN/CEI 61800-3 catégorie 3<br>H3 :<br>H3 - filtre CEM intégré. Conforme à la norme EN 55011 classe A1/B et EN/CEI 61800-3 catégorie 1/2<br>(protection de type A1 uniquement)<sup>1)</sup><br>H4 : Filtre CEM intégré. Conforme aux normes EN 55011 classe A1 et EN/CEI 61800-3 catégorie 2<br>H5 : Versions marines. Conforme aux mêmes niveaux d'émissionsque les versions H2|
|Frein|18|B : Hacheur de freinage inclus<br>X : Aucun hacheur de freinage inclus<br>T : Arrêt de sécurité, pas de frein<sup>1)</sup><br>U : Hacheur de freinage à arrêt de sécurité<sup>1)</sup>|
|Affichage|19|G : Panneau de commande local graphique (LCP)<br>N : Panneau de commande local numérique (LCP)<br>X : Aucunpanneau de commande local|
|Tropicalisation<br>PCB|20|C : PCB tropicalisé<br>R : Renforcé<br>X : PCB non tropicalisé|
|Option<br>secteur|21|X : Pas d'option secteur<br>1 : Sectionneur secteur<br>3 : Sectionneur secteur et fusible<sup>2)</sup><br>5 : Sectionneur secteur, fusible et répartition de la charge<sup>2, 3)</sup><br>7 : Fusible<sup>2)</sup><br>8 : Sectionneur secteur et répartition de la charge<sup>3)</sup><br>A : Fusible et répartition de la charge<sup>2, 3)</sup><br>D : Répartition de la charge<sup>3)</sup>|
|Adaptation|22|X : Entrées de câble standard<br>O : Filetage métrique européen dans les entrées de câble (A4, A5, B1, B2, C1, C2 uniquement)<br>S : Entrées de câble impériales (A5, B1, B2, C1 et C2 uniquement)|
|Adaptation|23|X : Pas d'adaptation|
|Version du<br>logiciel|24-27|SXXX : Dernière version - logiciel standard|
|Langue du<br>logiciel|28|X : Non utilisé|
|1)FC 301/Prote<br>2)Marché des<br>3)La répartitio|ction de ty<br>Etats-Unis u<br>n de la cha|pe A1 uniquement<br>niquement<br>rge est intégréepar défaut aux châssis A et B3|

**Tableau 7.1 Code type de commande Protections de types A, B et C**

|**Description**|**Pos.**|**Choixpossibles**|
|---|---|---|
|Options A|29-30|AX : Pas d'option A|
|||A0 : Profibus DP V1 MCA 101 (standard)|
|||A4 : DeviceNet MCA 104 (standard)|
|||A6 : CANOpen MCA 105 (standard)|
|||AN : MCA 121 Ethernet IP<br>AL : MCA 120 ProfiNet|
|||AQ : MCA-122 Modbus TCP|
|||AT : Variateur MCA 113 Profibus VLT 3000|
|||AU : Variateur MCA 114 Profibus VLT 5000|
|||AY : MCA 123 Powerlink|
|||A8 : MCA 124 EtherCAT|

<span id="page-93"></span>

|**Description**|**Pos.**|**Choixpossibles**|
|---|---|---|
|Options B|31-32|BX : Pas d'option<br>BK : MCB 101 option E/S à usage général<br>BR : Option du codeur MCB 102<br>BU : Option du résolveur MCB 103<br>BP : MCB 105 Carte option 3 relais<br>BZ : Interface PLC de sécurité MCB 108<br>B2 : Carte thermistance PTC MCB 112<br>B4 : Entrée de capteur MCB 114 VLT<br>B6 : Option de sécurité MCB 150 TTL<br>B7 : Option de sécurité MCB 151 HTL|
|Options C0|33-34|CX : Pas d'option<br>C4 : MCO 305, contrôleur de mouvementprogrammable|
|Options C1|35|X : Pas d'option<br>R : L'option de relais externe MCB 113<br>Z : Option OEM Modbus RTU MCA-140|
|Logiciel option<br>C/options E1|36-37|XX : Contrôleur standard<br>10 : Contrôleur de synchronisation MCO 350<br>11 : Contrôleur depositionnement MCO 351|
|Options D|38-39|DX : Pas d'option<br>D0 : Secours 24 V CC MCB 107 ext.|

**Tableau 7.2 Code type de commande, Options**

**AVIS!**

**Pour les puissances supérieures à 75 kW, consulter le Manuel de configuration du VLT**<sup>®</sup> **AutomationDrive FC 300 90-1 400 kW.**

### 7.1.2 Langue

Les variateurs de fréquence sont livrés automatiquement avec un ensemble de langues adapté à la région d'où provient la commande. Quatre ensembles régionaux de langues comprennent les langues suivantes :

|**Ensemble de langues 1**|**Ensemble de langues 2**|**Ensemble de langues 3**|**Ensemble de langues 4**|
|---|---|---|---|
|Anglais|Anglais|Anglais|Anglais|
|Allemand|Allemand|Allemand|Allemand|
|french|Chinois|Slovène|Espagnol|
|Danois|Coréen|Bulgare|Anglais américain|
|Néerlandais|Japonais|Serbe|Grec|
|Espagnol|Thaï|Roumain|Portugais brésilien|
|Suédois|Chinois traditionnel|Hongrois|Turc|
|Italien|Indonésien|Tchèque|Polonais|
|Finnois||Russe||

**Tableau 7.3 Ensembles de langues**

Pour commander des variateurs de fréquence avec un autre ensemble de langues, contacter le bureau commercial local .

<span id="page-94"></span>

## 7.2 Références

### 7.2.1 Options et accessoires

|**Description**|**Ré**|**férence**|
|---|---|---|
||**Non tropicalisé**|**Tropicalisé**|
|**Matériel divers**|||
|Kit dupanneau VLT<sup>®</sup>avecprotection de type A5|130B1028||
|Kit dupanneau VLT<sup>®</sup>avecprotection de type B1|130B1046||
|Kit dupanneau VLT<sup>®</sup>avecprotection de type B2|130B1047||
|Kit dupanneau VLT<sup>®</sup>avecprotection de type C1|130B1048||
|Kit dupanneau VLT<sup>®</sup>avecprotection de type C2|130B1049||
|Supports de fixation du VLT<sup>®</sup> pourprotection de type A5|130B1080||
|Supports de fixation du VLT<sup>®</sup> pourprotection de type B1|130B1081||
|Supports de fixation du VLT<sup>®</sup> pourprotection de type B2|130B1082||
|Supports de fixation du VLT<sup>®</sup> pourprotection de type C1|130B1083||
|Supports de fixation du VLT<sup>®</sup> pourprotection de type C2|130B1084||
|Kit VLT<sup>®</sup>IP 21/Type 1,protection de type A1|130B1121||
|Kit VLT<sup>®</sup>IP 21/Type 1,protection de type A2|130B1122||
|Kit VLT<sup>®</sup>IP 21/Type 1,protection de type A3|130B1123||
|Kit supérieur VLT<sup>®</sup>IP 21/Type 1,protection de type A2|130B1132||
|Kit supérieur VLT<sup>®</sup>IP 21/Type 1,protection de type A3|130B1133||
|Plaque arrière VLT<sup>®</sup>IP55/Type12,protection de type A5|130B1098||
|Plaque arrière VLT<sup>®</sup>IP21/Type 1, IP55/Type 12,protection de type B1|130B3383||
|Plaque arrière VLT<sup>®</sup>IP21/Type 1, IP55/Type 12,protection de type B2|130B3397||
|Plaque arrière VLT<sup>®</sup>IP20/Type 1,protection de type B4|130B4172||
|Plaque arrière VLT<sup>®</sup>IP21/Type 1, IP55/Type 12,protection de type C1|130B3910||
|Plaque arrière VLT<sup>®</sup>IP21/Type 1, IP55/Type 12,protection de type C2|130B3911||
|Plaque arrière VLT<sup>®</sup>IP20/Type 1,protection de type C3|130B4170||
|Plaque arrière VLT<sup>®</sup>IP20/Type 1,protection de type C4|130B4171||
|Plaque arrière VLT<sup>®</sup>IP66/Type 4X,protection de type A5|130B3242||
|Plaque arrière en acier inoxydable VLT<sup>®</sup>IP66/Type 4X,protection de type B1|130B3434||
|Plaque arrière en acier inoxydable VLT<sup>®</sup>IP66/Type 4X,protection de type B2|130B3465||
|Plaque arrière en acier inoxydable VLT<sup>®</sup>IP66/Type 4X,protection de type C1|130B3468||
|Plaque arrière en acier inoxydable VLT<sup>®</sup>IP66/Type 4X,protection de type C2|130B3491||
|Connecteur SUB-D9 adaptateur Profibus VLT<sup>®</sup>|130B1112||
|Kit deplaque écran Profibuspour IP20,protections de types A1, A2 et A3|130B0524||
|Bloc de raccordementpour la connexion CC surprotections de types A2/A3|130B1064||
|Bornes à vis VLT<sup>®</sup>|130B1116||
|Extension USB VLT<sup>®</sup>, câble de 350 mm|130B1155||
|Extension USB VLT<sup>®</sup>, câble de 650 mm|130B1156||
|Châssis arrière VLT<sup>®</sup>A2pour 1 résistance de freinage|175U0085||
|Châssis arrière VLT<sup>®</sup>A3pour 1 résistance de freinage|175U0088||
|Châssis arrière VLT<sup>®</sup>A2pour 2 résistances de freinage|175U0087||
|Châssis arrière VLT<sup>®</sup>A3pour 2 résistances de freinage|175U0086||
|**Panneau de commande local**|||
|Panneau de commande local numérique LCP 101 VLT<sup>®</sup>|130B1124||
|Panneau de commande localgraphique LCP 102 VLT<sup>®</sup>|130B1107||
|Câble VLT<sup>®</sup> pour LCP 2, 3 m|175Z0929||
|Kit de montage dupanneau VLT<sup>®</sup> pour tous les types de LCP|130B1170||
|Kit de montage du panneau VLT<sup>®</sup>, LCPgraphique|130B1113||

<span id="page-95"></span>

#### Commande

#### Manuel de configuration

|**Description**|**Ré**<br>**Non tropicalisé**|**férence**<br>**Tropicalisé**|
|---|---|---|
|Kit de montage dupanneau VLT<sup>®</sup>, LCP numérique|130B1114||
|Kit de montage du LCP VLT<sup>®</sup>, sans LCP|130B1117||
|Couvercle aveugle du kit de montage du LCP VLT<sup>®</sup>IP55/66, 8 m|130B1129||
|Panneau de commande LCP 102 VLT<sup>®</sup>,graphique|130B1078||
|Couvercle aveugle VLT<sup>®</sup>, avec logo Danfoss, IP55/66|130B1077||
|**Optionspour emplacement A**|||
|VLT<sup>®</sup>Profibus DP V1 MCA 101|130B1100|130B1200|
|VLT<sup>®</sup>DeviceNet MCA 104|130B1102|130B1202|
|VLT<sup>®</sup>CAN Open MCA 105|130B1103|130B1205|
|Convertisseur VLT<sup>®</sup>PROFIBUS MCA 113|130B1245||
|Convertisseur VLT<sup>®</sup>PROFIBUS MCA 114||130B1246|
|VLT<sup>®</sup>PROFINET MCA 120|130B1135|130B1235|
|VLT<sup>®</sup>EtherNet/IP MCA 121|130B1119|130B1219|
|VLT<sup>®</sup>Modbus TCP MCA 122|130B1196|130B1296|
|POWERLINK|130B1489|130B1490|
|EtherCAT|130B5546|130B5646|
|VLT<sup>®</sup>DeviceNet MCA 104|130B1102|130B1202|
|**Optionspour emplacement B**|||
|E/S à usagegénéral MCB 101 VLT<sup>®</sup>|130B1125|130B1212|
|Entrée codeur VLT<sup>®</sup>MCB 102|130B1115|130B1203|
|Entrée résolveur VLT<sup>®</sup>MCB 103|130B1127|130B1227|
|Option relais VLT<sup>®</sup>MCB 105|130B1110|130B1210|
|E/S PLC de sécurité VLT<sup>®</sup>MCB 108|130B1120|130B1220|
|Carte thermistance PTC VLT<sup>®</sup>MCB 112||130B1137|
|Option de sécurité VLT<sup>®</sup>MCB 140|130B6443||
|Option de sécurité VLT<sup>®</sup>MCB 141|130B6447||
|Option de sécurité VLT<sup>®</sup>MCB 150||130B3280|
|Option de sécurité VLT<sup>®</sup>MCB 151||130B3290|
|**Kits de montage des options C**|||
|Kit de montage VLT<sup>®</sup> pour option C, 40 mm,protections de types A2/A3|130B7530||
|Kit de montage VLT<sup>®</sup> pour option C, 60 mm,protections de types A2/A3|130B7531||
|Kit de montage VLT<sup>®</sup> pour option C,protection de type A5|130B7532||
|Kit de montage VLT<sup>®</sup> pour option C,protections de types B/C/D/E/F (sauf B3)|130B7533||
|Kit de montage VLT<sup>®</sup> pour option C, 40 mm,protection de type B3|130B1413||
|Kit de montage VLT<sup>®</sup> pour option C, 60 mm,protection de type B3|130B1414||
|**Optionspour emplacement C**|||
|Contrôleur de mouvement VLT<sup>®</sup>MCO 305|130B1134|130B1234|
|Contr. de synchronisation VLT<sup>®</sup>MCO 350|130B1152|130B1252|
|Contrôleur deposition VLT<sup>®</sup>MCO 351|130B1153|120B1253|
|Contrôleur bobineuse centrale|130B1165|130B1166|
|Carte relais étendue VLT<sup>®</sup>MCB 113|130B1164|130B1264|
|Adaptateur de l'option C VLT<sup>®</sup>MCF 106||130B1230|
|**Optionpour D**|||
|Option d'alimentation 24 V CC VLT<sup>®</sup>MCB 107|130B1108|130B1208|
|VLT<sup>®</sup>EtherNet/IP MCA 121|175N2584||
|Kit de moniteur de courant de fuite VLT<sup>®</sup>,protections de types A2/A3|130B5645||
|Kit de moniteur de courant de fuite VLT<sup>®</sup>,protection de type B3|130B5764||
|Kit de moniteur de courant de fuite VLT<sup>®</sup>,protection de type B4|130B5765||
|Kit de moniteur de courant de fuite VLT<sup>®</sup>, protection de type C3|130B6226||

<span id="page-96"></span>

|**Commande**|**Manuel de configuration**|
|---|---|

|**Description**|**Ré**|**férence**|
|---|---|---|
||**Non tropicalisé**|**Tropicalisé**|
|Kit de moniteur de courant de fuite VLT<sup>®</sup>,protection de type C4|130B5647||
|**Logiciel PC**|||
|Outil de contrôle du mouvement VLT<sup>®</sup>MCT 10, 1 licence|130B1000||
|Outil de contrôle du mouvement VLT<sup>®</sup>MCT 10, 5 licences|130B1001||
|Outil de contrôle du mouvement VLT<sup>®</sup>MCT 10, 10 licences|130B1002||
|Outil de contrôle du mouvement VLT<sup>®</sup>MCT 10, 25 licences|130B1003||
|Outil de contrôle du mouvement VLT<sup>®</sup>MCT 10, 50 licences|130B1004||
|Outil de contrôle du mouvement VLT<sup>®</sup>MCT 10, 100 licences|130B1005||
|Outil de contrôle du mouvement VLT<sup>®</sup>MCT 10, >100 licences|130B1006||
|Il est possible de commander les options en tant qu'options incorporées en usi<br>chapitre 7.1 Système de configuration du variateur).|ne (voir les informations concernan|t les commandes au|

**Tableau 7.4 Références des options et accessoires**

### 7.2.2 Pièces de rechange

Consulter l'atelier VLT ou le système de configuration pour connaître les pièces de rechange disponibles pour vos spécifi- [cations, VLTShop.danfoss.com.](http://VLTShop.danfoss.com)

### 7.2.3 Sacs d'accessoires

|**Type**|**Description**|**Référence**|
|---|---|---|
|**Sacs d'accessoires**|||
|Sac d'accessoires A1|Sac d'accessoires,protection de type A1|130B1021|
|Sac d'accessoires A2/A3|Sac d'accessoires,protections de types A2/A3|130B1022|
|Sac d'accessoires A5|Sac d'accessoires,protection de type A5|130B1023|
|Sac d'accessoires A1–A5|Sac d'accessoires, protections de types A1-A5 Connecteur de frein et de<br>répartition de charge|130B0633|
|Sac d'accessoires B1|Sac d'accessoires,protection de type B1|130B2060|
|Sac d'accessoires B2|Sac d'accessoires,protection de type B2|130B2061|
|Sac d’accessoires B3|Sac d'accessoires,protection de type B3|130B0980|
|Sac d’accessoires B4|Sac d'accessoires,protection de type B4, 18,5-22 kW|130B1300|
|Sac d’accessoires B4|Sac d'accessoires,protection de type B4, 30 kW|130B1301|
|Sac d'accessoires C1|Sac d'accessoires,protection de type C1|130B0046|
|Sac d'accessoires C2|Sac d'accessoires,protection de type C2|130B0047|
|Sac d'accessoires C3|Sac d'accessoires,protection de type C3|130B0981|
|Sac d'accessoires C4|Sac d'accessoires,protection de type C4, 55 kW|130B0982|
|Sac d'accessoires C4|Sac d'accessoires,protection de type C4, 75 kW|130B0983|

**Tableau 7.5 Références des sacs d'accessoires**

<span id="page-97"></span>

### 7.2.4 VLT AutomationDrive FC 301

**T2,Freinage horizontal,cycle d'utilisation 10 %**

||**FC**|**301**||||**Cycle d'utilis**|**ation de 10**|**% du freina**|**ge horizontal**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**<br>|**s du vari**<br>|**ateur de f**<br>|**réquence**<br>||**Donn**<br>|**ées de la rés**|**istance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**||**Instal**<br>**Section**|**lation**<br>**Thermo**|
|**Type**<br>**secteur**|**Pm**<br>**[kW]**|**Rmin**<br>**[**Ω**]**|**Rbr.nom**<br>**[**Ω**]**|**Rrec**<br>**[**Ω**]**|**Pbr.cont.**<br>**[kW]**|**Fil IP54**|**Borne à**<br>**vis IP21**|**Borne à**<br>**vis IP65**|**Bolt**<br>**connection**<br>**IP20**|**du câble**<br>**[mm**<sup>**2**</sup>**]**|**relais**<br>**[A]**|
|T2|0,25|368|415,9|410|0,100|175u3004|-|-|-|1,5|0,5|
|T2|0,37|248|280,7|300|0,100|175u3006|-|-|-|1,5|0,6|
|T2|0,55|166|188,7|200|0,100|175u3011|-|-|-|1,5|0,7|
|T2|0,75|121|138,4|145|0,100|175u3016|-|-|-|1,5|0,8|
|T2|1,1|81,0|92,0|100|0,100|175u3021|-|-|-|1,5|0,9|
|T2|1,5|58,5|66,5|70|0,200|175u3026|-|-|-|1,5|1,6|
|T2|2,2|40,2|44,6|48|0,200|175u3031|-|-|-|1,5|1,9|
|T2|3|29,1|32,3|35|0,300|175u3325|-|-|-|1,5|2,7|
|T2|3,7|22,5|25,9|27|0,360|175u3326|175u3477|175u3478|-|1,5|3,5|
|T2|5,5|17,7|19,7|18|0,570|175u3327|175u3442|175u3441|-|1,5|5,3|
|T2|7,5|12,6|14,3|13|0,680|175u3328|175u3059|175u3060|-|1,5|6,8|
|T2|11|8,7|9,7|9|1,130|175u3329|175u3068|175u3069|-|2,5|10,5|
|T2|15|5,3|7,5|5,7|1,400|175u3330|175u3073|175u3074|-|4|15|
|T2|18,5|5,1|6,0|5,7|1,700|175u3331|175u3483|175u3484|-|4|16|
|T2|22|3,2|5,0|3,5|2,200|175u3332|175u3080|175u3081|-|6|24|
|T2|30|3,0|3,7|3,5|2,800|175u3333|175u3448|175u3447|-|10|27|
|T2|37|2,4|3,0|2,8|3,200|175u3334|175u3086|175u3087|-|16|32|

**Tableau 7.6 T2, Freinage horizontal, cycle d'utilisation 10 %**

||**FC**|**301**||||**Freinag  **|**e vertical, cy**|**cle d'utilisati**|**on 40 %**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**|**s du vari**|**ateur de f**|**réquence**|**Rrec**|**Don**<br>**Pbrcont**|**nées de la ré**|**sistance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**|**Bolt**|**Instal**<br>**Section**<br>|**lation**<br>**Thermo**|
|**Type**<br>**secteur**|**Pm**<br>**[kW]**|**Rmin**<br>**[**Ω**]**|**Rbr.nom**<br>**[**Ω**]**|**[**Ω**]**|**..**<br>**[kW]**|**Fil IP54**|**Borne à vis**<br>**IP21**|**Borne à vis**<br>**IP65**|**connection**<br>**IP20**|**du câble**<br>**[mm**<sup>**2**</sup>**]**|**relais**<br>**[A]**|
|T2|0,25|368|415,9|410|0,100|175u3004|-|-|-|1,5|0,5|
|T2|0,37|248|280,7|300|0,200|175u3096|-|-|-|1,5|0,8|
|T2|0,55|166|188,7|200|0,200|175u3008|-|-|-|1,5|0,9|
|T2|0,75|121|138,4|145|0,300|175u3300|-|-|-|1,5|1,3|
|T2|1,1|81,0|92,0|100|0,450|175u3301|175u3402|175u3401|-|1,5|2|
|T2|1,5|58,5|66,5|70|0,570|175u3302|175u3404|175u3403|-|1,5|2,7|
|T2|2,2|40,2|44,6|48|0,960|175u3303|175u3406|175u3405|-|1,5|4,2|
|T2|3|29,1|32,3|35|1,130|175u3304|175u3408|175u3407|-|1,5|5,4|
|T2|3,7|22,5|25,9|27|1,400|175u3305|175u3410|175u3409|-|1,5|6,8|
|T2|5,5|17,7|19,7|18|2,200|175u3306|175u3412|175u3411|-|1,5|10,4|
|T2|7,5|12,6|14,3|13|3,200|175u3307|175u3414|175u3413|-|2,5|14,7|
|T2|11|8,7|9,7|9|5,500|-|175u3176|175u3177|-|4|23|
|T2|15|5,3|7,5|5,7|6,000|-|-|-|175u3233|10|33|
|T2|18,5|5,1|6,0|5,7|8,000|-|-|-|175u3234|10|38|
|T2|22|3,2|5,0|3,5|9,000|-|-|-|175u3235|16|51|
|T2|30|3,0|3,7|3,5|14,000|-|-|-|175u3224|25|63|
|T2|37|2,4|3,0|2,8|17,000|-|-|-|175u3227|35|78|

<span id="page-98"></span>

||**FC**|**301**||||**Cycle d'utilis**|**ation de 10**|**% du freina**|**ge horizontal**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**|**s du vari**|**ateur de f**|**réquence**|**Rrec**|**Donn**<br>**Pbr.cont.**|**ées de la rés**|**istance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**|**Bolt**|**Instal**<br>**Section**<br>|**lation**<br>**Thermo**|
|**Type**<br>**secteur**|**Pm**<br>**[kW]**|**Rmin**<br>**[**Ω**]**|**Rbr.nom**<br>**[**Ω**]**|**[**Ω**]**|**[kW]**|**Fil IP54**|**Borne à**<br>**vis IP21**|**Borne à**<br>**vis IP65**|**connection**<br>**IP20**|**du câble**<br>**[mm**<sup>**2**</sup>**]**|**relais**<br>**[A]**|
|T4|0,37|1000|1 121,4|1200|0,100|175u3000|-|-|-|1,5|0,3|
|T4|0,55|620|749,8|850|0,100|175u3001|-|-|-|1,5|0,4|
|T4|0,75|485|547,6|630|0,100|175u3002|-|-|-|1,5|0,4|
|T4|1,1|329|365,3|410|0,100|175u3004|-|-|-|1,5|0,5|
|T4|1,5|240|263,0|270|0,200|175u3007|-|-|-|1,5|0,8|
|T4|2,2|161|176,5|200|0,200|175u3008|-|-|-|1,5|0,9|
|T4|3|117|127,9|145|0,300|175u3300|-|-|-|1,5|1,3|
|T4|4|86,9|94,6|110|0,450|175u3335|175u3450|175u3449|-|1,5|1,9|
|T4|5,5|62,5|68,2|80|0,570|175u3336|175u3452|175u3451|-|1,5|2,5|
|T4|7,5|45,3|49,6|56|0,680|175u3337|175u3027|175u3028|-|1,5|3,3|
|T4|11|34,9|38,0|38|1,130|175u3338|175u3034|175u3035|-|1,5|5,2|
|T4|15|25,3|27,7|28|1,400|175u3339|175u3039|175u3040|-|1,5|6,7|
|T4|18,5|20,3|22,3|22|1,700|175u3340|175u3047|175u3048|-|1,5|8,3|
|T4|22|16,9|18,7|19|2,200|175u3357|175u3049|175u3050|-|1,5|10,1|
|T4|30|13,2|14,5|14|2,800|175u3341|175u3055|175u3056|-|2,5|13,3|
|T4|37|10,6|11,7|12|3,200|175u3359|175u3061|175u3062|-|2,5|15,3|
|T4|45|8,7|9,6|9,5|4,200|-|175u3065|175u3066|-|4|20|
|T4|55|6,6|7,8|7,0|5,500|-|175u3070|175u3071|-|6|26|
|T4|75|4,2|5,7|5,5|7,000|-|-|-|175u3231|10|36|

**Tableau 7.8 T4, Freinage horizontal, cycle d'utilisation 10 %**

||**FC**|**301**||||**Freinag  **|**e vertical, cy**|**cle d'utilisati**|**on 40 %**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**|**s du vari**|**ateur de f**|**réquence**|**Rrec**|**Don**<br>**Pbr.cont.**|**nées de la ré**|**sistance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**|**Bolt**|**Instal**<br>**Section**<br>|**lation**<br>**Thermo**<br>|
|**Type**|**Pm**|**Rmin**|**Rbr.nom**|**[**Ω**]**|**[kW]**|**Fil IP54**|**Borne à vis**|**Borne à vis**|**ti**|**du câble**|**relais**|
|**secteur**|**[kW]**|**[**Ω**]**|**[**Ω**]**||||**IP21**|**IP65**|**connecon**<br>**IP20**|**[mm**<sup>**2**</sup>**]**|**[A]**|
|T4|0,37|1000|1 121,4|1200|0,200|175u3101|-|-|-|1,5|0,4|
|T4|0,55|620|749,8|850|0,200|175u3308|-|-|-|1,5|0,5|
|T4|0,75|485|547,6|630|0,300|175u3309|-|-|-|1,5|0,7|
|T4|1,1|329|365,3|410|0,450|175u3310|175u3416|175u3415|-|1,5|1|
|T4|1,5|240|263,0|270|0,570|175u3311|175u3418|175u3417|-|1,5|1,4|
|T4|2,2|161|176,5|200|0,960|175u3312|175u3420|175u3419|-|1,5|2,1|
|T4|3|117|127,9|145|1,130|175u3313|175u3422|175u3421|-|1,5|2,7|
|T4|4|86,9|94,6|110|1,700|175u3314|175u3424|175u3423|-|1,5|3,7|
|T4|5,5|62,5|68,2|80|2,200|175u3315|175u3138|175u3139|-|1,5|5|
|T4|7,5|45,3|49,6|56|3,200|175u3316|175u3428|175u3427|-|1,5|7,1|
|T4|11|34,9|38,0|38|5,000|-|-|-|175u3236|1,5|11,5|
|T4|15|25,3|27,7|28|6,000|-|-|-|175u3237|2,5|14,7|
|T4|18,5|20,3|22,3|22|8,000|-|-|-|175u3238|4|19|
|T4|22|16,9|18,7|19|10,000|-|-|-|175u3203|4|23|
|T4|30|13,2|14,5|14|14,000|-|-|-|175u3206|10|32|
|T4|37|10,6|11,7|12|17,000|-|-|-|175u3210|10|38|
|T4|45|8,7|9,6|9,5|21,000|-|-|-|175u3213|16|47|
|T4|55|6,6|7,8|7,0|26,000|-|-|-|175u3216|25|61|
|T4|75|4,2|5,7|5,5|36,000|-|-|-|175u3219|35|81|

<span id="page-99"></span>

### 7.2.5 Résistances de freinage pour FC 302

||**FC**|**302**||||**Cycle d'utilis**|**ation de 10**|**% du freina**|**ge horizontal**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**|**s du vari**|**ateur de f**|**réquence**|**Rrec**|**Donn**<br>**Pbrcont**|**ées de la rés**|**istance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**|**Bolt**|**Instal**<br>**Section**<br>**de**|**lation**<br>**Thermo**|
|**Type**<br>**secteur**|**Pm**<br>**[kW]**|**Rmin**<br>**[**Ω**]**|**Rbr.nom**<br>**[**Ω**]**|**[**Ω**]**|**..**<br>**[kW]**|**Fil IP54**|**Borne à**<br>**vis IP21**|**Borne à**<br>**vis IP65**|**connection**<br>**IP20**|**câble**<br>**[mm**<sup>**2**</sup>**]**|**relais**<br>**[A]**|
|T2|0,25|380|475,3|410|0,100|175u3004|-|-|-|1,5|0,5|
|T2|0,37|275|320,8|300|0,100|175u3006|-|-|-|1,5|0,6|
|T2|0,55|188|215,7|200|0,100|175u3011|-|-|-|1,5|0,7|
|T2|0,75|130|158,1|145|0,100|175u3016|-|-|-|1,5|0,8|
|T2|1,1|81,0|105,1|100|0,100|175u3021|-|-|-|1,5|0,9|
|T2|1,5|58,5|76,0|70|0,200|175u3026|-|-|-|1,5|1,6|
|T2|2,2|45,0|51,0|48|0,200|175u3031|-|-|-|1,5|1,9|
|T2|3|31,5|37,0|35|0,300|175u3325|-|-|-|1,5|2,7|
|T2|3,7|22,5|29,7|27|0,360|175u3326|175u3477|175u3478|-|1,5|3,5|
|T2|5,5|17,7|19,7|18|0,570|175u3327|175u3442|175u3441|-|1,5|5,3|
|T2|7,5|12,6|14,3|13,0|0,680|175u3328|175u3059|175u3060|-|1,5|6,8|
|T2|11|8,7|9,7|9,0|1,130|175u3329|175u3068|175u3069|-|2,5|10,5|
|T2|15|5,3|7,5|5,7|1,400|175u3330|175u3073|175u3074|-|4|14,7|
|T2|18,5|5,1|6,0|5,7|1,700|175u3331|175u3483|175u3484|-|4|16|
|T2|22|3,2|5,0|3,5|2,200|175u3332|175u3080|175u3081|-|6|24|
|T2|30|3,0|3,7|3,5|2,800|175u3333|175u3448|175u3447|-|10|27|
|T2|37|2,4|3,0|2,8|3,200|175u3334|175u3086|175u3087|-|16|32|

**Tableau 7.10 T2, Freinage horizontal, cycle d'utilisation 10 %**

||**FC**|**302**||||**Freinage**|**vertical, cyc**|**le d'utilisati**|**on 40 %**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**|**s du vari**|**ateur de f**|**réquence**|**Rrec**|**Donn**<br>**Pbrcont**|**ées de la rés**|**istance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**|**Bolt**|**Instal**<br>**Section**|**lation**<br>**Thermo**|
|**Type**<br>**secteur**|**Pm**<br>**[kW]**|**Rmin**<br>**[**Ω**]**|**Rbr.nom**<br>**[**Ω**]**|**[**Ω**]**|**..**<br>**[kW]**|**Fil IP54**|**Borne à**<br>**vis IP21**|**Borne à**<br>**vis IP65**|**connection**<br>**IP20**|**du câble**<br>**[mm**<sup>**2**</sup>**]**|**relais**<br>**[A]**|
|T2|0,25|380|475,3|410|0,100|175u3004|-|-|-|1,5|0,5|
|T2|0,37|275|320,8|300|0,200|175u3096|-|-|-|1,5|0,8|
|T2|0,55|188|215,7|200|0,200|175u3008|-|-|-|1,5|0,9|
|T2|0,75|130|158,1|145|0,300|175u3300|-|-|-|1,5|1,3|
|T2|1,1|81,0|105,1|100|0,450|175u3301|175u3402|175u3401|-|1,5|2|
|T2|1,5|58,5|76,0|70|0,570|175u3302|175u3404|175u3403|-|1,5|2,7|
|T2|2,2|45,0|51,0|48|0,960|175u3303|175u3406|175u3405|-|1,5|4,2|
|T2|3|31,5|37,0|35|1,130|175u3304|175u3408|175u3407|-|1,5|5,4|
|T2|3,7|22,5|29,7|27|1,400|175u3305|175u3410|175u3409|-|1,5|6,8|
|T2|5,5|17,7|19,7|18|2,200|175u3306|175u3412|175u3411|-|1,5|10,4|
|T2|7,5|12,6|14,3|13,0|3,200|175u3307|175u3414|175u3413|-|2,5|14,7|
|T2|11|8,7|9,7|9,0|5,500|-|175u3176|175u3177|-|4|23|
|T2|15|5,3|7,5|5,7|6,000|-|-|-|175u3233|10|33|
|T2|18,5|5,1|6,0|5,7|8,000|-|-|-|175u3234|10|38|
|T2|22|3,2|5,0|3,5|9,000|-|-|-|175u3235|16|51|
|T2|30|3,0|3,7|3,5|14,000|-|-|-|175u3224|25|63|
|T2|37|2,4|3,0|2,8|17,000|-|-|-|175u3227|35|78|

<span id="page-100"></span>

||**FC**|**302**||||**Cycle d'utilis**|**ation de 10**|**% du freina**|**ge horizontal**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**|**s du vari**|**ateur de f**|**réquence**|**Rrec**|**Donn**<br>**Pbr.cont.**|**ées de la rés**|**istance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**|**Bolt**|**Instal**<br>**Section**<br>|**lation**<br>**Thermo**|
|**Type**<br>**secteur**|**Pm**<br>**[kW]**|**Rmin**<br>**[**Ω**]**|**Rbr.nom**<br>**[**Ω**]**|**[**Ω**]**|**[kW]**|**Fil IP54**|**Borne à**<br>**vis IP21**|**Borne à**<br>**vis IP65**|**connection**<br>**IP20**|**du câble**<br>**[mm**<sup>**2**</sup>**]**|**relais**<br>**[A]**|
|T5|0,37|1000|1 389,2|1200|0,100|175u3000|-|-|-|1,5|0,3|
|T5|0,55|620|928,8|850|0,100|175u3001|-|-|-|1,5|0,4|
|T5|0,75|558|678,3|630|0,100|175u3002|-|-|-|1,5|0,4|
|T5|1,1|382|452,5|410|0,100|175u3004|-|-|-|1,5|0,5|
|T5|1,5|260|325,9|270|0,200|175u3007|-|-|-|1,5|0,8|
|T5|2,2|189|218,6|200|0,200|175u3008|-|-|-|1,5|0,9|
|T5|3|135|158,5|145|0,300|175u3300|-|-|-|1,5|1,3|
|T5|4|99,0|117,2|110|0,450|175u3335|175u3450|175u3449|-|1,5|1,9|
|T5|5,5|72,0|84,4|80|0,570|175u3336|175u3452|175u3451|-|1,5|2,5|
|T5|7,5|50,0|61,4|56|0,680|175u3337|175u3027|175u3028|-|1,5|3,3|
|T5|11|36,0|41,2|38|1,130|175u3338|175u3034|175u3035|-|1,5|5,2|
|T5|15|27,0|30,0|28|1,400|175u3339|175u3039|175u3040|-|1,5|6,7|
|T5|18,5|20,3|24,2|22|1,700|175u3340|175u3047|175u3048|-|1,5|8,3|
|T5|22|18,0|20,3|19|2,200|175u3357|175u3049|175u3050|-|1,5|10,1|
|T5|30|13,4|15,8|14|2,800|175u3341|175u3055|175u3056|-|2,5|13,3|
|T5|37|10,8|12,7|12|3,200|175u3359|175u3061|175u3062|-|2,5|15,3|
|T5|45|8,8|10,4|9,5|4,200|-|175u3065|175u3066|-|4|20|
|T5|55|6,5|8,5|7,0|5,500|-|175u3070|175u3071|-|6|26|
|T5|75|4,2|6,2|5,5|7,000|-|-|-|175u3231|10|36|

**Tableau 7.12 T5, Freinage horizontal, cycle d'utilisation 10 %**

||**FC**|**302**||||**Freinage**|**vertical, cyc**|**le d'utilisati**|**on 40 %**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**|**s du vari**|**ateur de f**|**réquence**|**Rrec**|**Donn**<br>**Pbr.cont.**|**ées de la rés**|**istance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**|**Bolt**|**Instal**<br>**Section**<br>|**lation**<br>**Thermo**<br>|
|**Type**<br>**secteur**|**Pm**<br>**[kW]**|**Rmin**<br>**[**Ω**]**|**Rbr.nom**<br>**[**Ω**]**|**[**Ω**]**|**[kW]**|**Fil IP54**|**Borne à**<br>**vis IP21**|**Borne à**<br>**vis IP65**|**connection**<br>**IP20**|**du câble**<br>**[mm**<sup>**2**</sup>**]**|**relais**<br>**[A]**|
|T5|0,37|1000|1 389,2|1200|0,200|175u3101|-|-|-|1,5|0,4|
|T5|0,55|620|928,8|850|0,200|175u3308|-|-|-|1,5|0,5|
|T5|0,75|558|678,3|630|0,300|175u3309|-|-|-|1,5|0,7|
|T5|1,1|382|452,5|410|0,450|175u3310|175u3416|175u3415|-|1,5|1|
|T5|1,5|260|325,9|270|0,570|175u3311|175u3418|175u3417|-|1,5|1,4|
|T5|2,2|189|218,6|200|0,960|175u3312|175u3420|175u3419|-|1,5|2,1|
|T5|3|135|158,5|145|1,130|175u3313|175u3422|175u3421|-|1,5|2,7|
|T5|4|99,0|117,2|110|1,700|175u3314|175u3424|175u3423|-|1,5|3,7|
|T5|5,5|72,0|84,4|80|2,200|175u3315|175u3138|175u3139|-|1,5|5|
|T5|7,5|50,0|61,4|56|3,200|175u3316|175u3428|175u3427|-|1,5|7,1|
|T5|11|36,0|41,2|38|5,000|-|-|-|175u3236|1,5|11,5|
|T5|15|27,0|30,0|28|6,000|-|-|-|175u3237|2,5|14,7|
|T5|18,5|20,3|24,2|22|8,000|-|-|-|175u3238|4|19|
|T5|22|18,0|20,3|19|10,000|-|-|-|175u3203|4|23|
|T5|30|13,4|15,8|14|14,000|-|-|-|175u3206|10|32|
|T5|37|10,8|12,7|12|17,000|-|-|-|175u3210|10|38|
|T5|45|8,8|10,4|9,5|21,000|-|-|-|175u3213|16|47|
|T5|55|6,5|8,5|7,0|26,000|-|-|-|175u3216|25|61|
|T5|75|4,2|6,2|5,5|36,000|-|-|-|175u3219|35|81|

<span id="page-101"></span>

||**FC**|**302**||||**Cycle d'utilis**|**ation de 10**|**% du freina**|**ge horizontal**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**|**s du vari**|**ateur de f**|**réquence**|**Rrec**|**Donn**<br>**Pbrcont**|**ées de la rés**|**istance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**|**Bolt**|**Instal**<br>**Section**|**lation**<br>**Thermo**|
|**Type**<br>**secteur**|**Pm**<br>**[kW]**|**Rmin**<br>**[**Ω**]**|**Rbr.nom**<br>**[**Ω**]**|**[**Ω**]**|**..**<br>**[kW]**|**Fil IP54**|**Borne à**<br>**vis IP21**|**Borne à**<br>**vis IP65**|**connection**<br>**IP20**|**du câble**<br>**[mm**<sup>**2**</sup>**]**|**relais**<br>**[A]**|
|T6|0,75|620|914,2|850|0,100|175u3001|-|-|-|1,5|0,4|
|T6|1,1|550|611,3|570|0,100|175u3003|-|-|-|1,5|0,4|
|T6|1,5|380|441,9|415|0,200|175u3005|-|-|-|1,5|0,7|
|T6|2,2|260|296,4|270|0,200|175u3007|-|-|-|1,5|0,8|
|T6|3|189|214,8|200|0,300|175u3342|-|-|-|1,5|1,1|
|T6|4|135|159,2|145|0,450|175u3343|175u3012|175u3013|-|1,5|1,7|
|T6|5,5|99,0|114,5|100|0,570|175u3344|175u3136|175u3137|-|1,5|2,3|
|T6|7,5|69,0|83,2|72|0,680|175u3345|175u3456|175u3455|-|1,5|2,9|
|T6|11|48,6|56,1|52|1,130|175u3346|175u3458|175u3457|-|1,5|4,4|
|T6|15|35,1|40,8|38|1,400|175u3347|175u3460|175u3459|-|1,5|5,7|
|T6|18,5|27,0|32,9|31|1,700|175u3348|175u3037|175u3038|-|1,5|7|
|T6|22|22,5|27,6|27|2,200|175u3349|175u3043|175u3044|-|1,5|8,5|
|T6|30|17,1|21,4|19|2,800|175u3350|175u3462|175u3461|-|2,5|11,4|
|T6|37|13,5|17,3|14|3,200|175u3358|175u3464|175u3463|-|2,5|14,2|
|T6|45|10,8|14,2|13,5|4,200|-|175u3057|175u3058|-|4|17|
|T6|55|8,8|11,6|11|5,500|-|175u3063|175u3064|-|6|21|
|T6|75|6,6|8,4|7,0|7,000|-|-|-|175u3245|10|32|

**Tableau 7.14 T6, Freinage horizontal, cycle d'utilisation 10 %**

||**FC**|**302**||||**Freinage**|**vertical, cyc**|**le d'utilisati**|**on 40 %**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**|**s du vari**|**ateur de f**|**réquence**|**Rrec**|**Donn**<br>**Pbrcont**|**ées de la rés**|**istance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**|**Bolt**|**Instal**<br>**Section**<br>|**lation**<br>**Thermo**|
|**Type**<br>**secteur**|**Pm**<br>**[kW]**|**Rmin**<br>**[**Ω**]**|**Rbr.nom**<br>**[**Ω**]**|**[**Ω**]**|**..**<br>**[kW]**|**Fil IP54**|**Borne à**<br>**vis IP21**|**Borne à**<br>**vis IP65**|**connection**<br>**IP20**|**du câble**<br>**[mm**<sup>**2**</sup>**]**|**relais**<br>**[A]**|
|T6|0,75|620|914,2|850|0,280|175u3317|175u3104|175u3105|-|1,5|0,6|
|T6|1,1|550|611,3|570|0,450|175u3318|175u3430|175u3429|-|1,5|0,9|
|T6|1,5|380|441,9|415|0,570|175u3319|175u3432|175u3431|-|1,5|1,1|
|T6|2,2|260|296,4|270|0,960|175u3320|175u3434|175u3433|-|1,5|1,8|
|T6|3|189|214,8|200|1,130|175u3321|175u3436|175u3435|-|1,5|2,3|
|T6|4|135|159,2|145|1,700|175u3322|175u3126|175u3127|-|1,5|3,3|
|T6|5,5|99,0|114,5|100|2,200|175u3323|175u3438|175u3437|-|1,5|4,4|
|T6|7,5|69,0|83,2|72|3,200|175u3324|175u3440|175u3439|-|1,5|6,3|
|T6|11|48,6|56,1|52|5,500|-|175u3148|175u3149|-|1,5|9,7|
|T6|15|35,1|40,8|38|6,000|-|-|-|175u3239|2,5|12,6|
|T6|18,5|27,0|32,9|31|8,000|-|-|-|175u3240|4|16|
|T6|22|22,5|27,6|27|10,000|-|-|-|175u3200|4|19|
|T6|30|17,1|21,4|19|14,000|-|-|-|175u3204|10|27|
|T6|37|13,5|17,3|14|17,000|-|-|-|175u3207|10|35|
|T6|45|10,8|14,2|13,5|21,000|-|-|-|175u3208|16|40|
|T6|55|8,8|11,6|11|26,000|-|-|-|175u3211|25|49|
|T6|75|6,6|8,4|7,0|30,000|-|-|-|175u3241|35|66|

<span id="page-102"></span>

||**FC**|**302**||||**Freinage**|**vertical, cyc**|**le d'utilisati**|**on 40 %**|||
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Donnée**|**s du vari**|**ateur de f**|**réquence**|**Rrec**|**Donn**<br>**Pbr.cont.**|**ées de la ré**|**sistance de f**<br>**Référenc**|**reinage**<br>**e Danfoss**|**Bolt**|**Instal**<br>**Section**<br>|**lation**<br>**Thermo**<br>|
|**Type**<br>**secteur**|**Pm**<br>**[kW]**|**Rmin**<br>**[**Ω**]**|**Rbr.nom**<br>**[**Ω**]**|**[**Ω**]**|**[kW]**|**Fil IP54**|**Borne à**<br>**vis IP21**|**Borne à**<br>**vis IP65**|**connection**<br>**IP20**|**du câble**<br>**[mm**<sup>**2**</sup>**]**|**relais**<br>**[A]**|
|T7|1,1|620|830|630|0,360|-|175u3108|175u3109|-|1,5|0,8|
|T7|1,5|513|600|570|0,570|-|175u3110|175u3111|-|1,5|1|
|T7|2,2|340|403|415|0,790|-|175u3112|175u3113|-|1,5|1,3|
|T7|3|243|292|270|1,130|-|175u3118|175u3119|-|1,5|2|
|T7|4|180|216|200|1,700|-|175u3122|175u3123|-|1,5|2,8|
|T7|5,5|130|156|145|2,200|-|175u3106|175u3107|-|1,5|3,7|
|T7|7,5|94|113|105|3,200|-|175u3132|175u3133|-|1,5|5,2|
|T7|11|69,7|76,2|72|4,200|-|175u3142|175u3143|-|1,5|7,2|
|T7|15|46,8|55,5|52|6,000|-|-|-|175u3242|2,5|10,8|
|T7|18,5|36,0|44,7|42|8,000|-|-|-|175u3243|2,5|13,9|
|T7|22|29,0|37,5|31|10,000|-|-|-|175u3244|4|18|
|T7|30|22,5|29,1|27|14,000|-|-|-|175u3201|10|23|
|T7|37|18,0|23,5|22|17,000|-|-|-|175u3202|10|28|
|T7|45|13,5|19,3|15,5|21,000|-|-|-|175u3205|16|37|
|T7|55|13,5|15,7|13,5|26,000|-|-|-|175u3209|16|44|
|T7|75|8,8|11,5|11|36,000|-|-|-|175u3212|25|57|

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

|||||**Flatpack IP65**|**pour convoyeurs**|**horizontaux**|
|---|---|---|---|---|---|---|
|**FC 301**|**Pm**|**Rmin**|**Rfr,nom**|**Rrec par élément**|**Cycle**<br>**d'utilisation**|**Référence**|
|**T2**|**[kW]**|**[**Ω**]**|**[**Ω**]**|**[**Ω**//W]**|**[%]**|**175Uxxxx**|
|PK25|0,25|368|416|430/100|40|1002|
|PK37|0,37|248|281|330/100 ou 310/200|27 ou 55|1003 ou 0984|
|PK55|0,55|166|189|220/100 ou 210/200|20 ou 37|1004 ou 0987|
|PK75|0,75|121|138|150/100 ou 150/200|14 ou 27|1005 ou 0989|
|P1K1|1,1|81,0|92|100/100 ou 100/200|10 ou 19|1006 ou 0991|
|P1K5|1,5|58,5|66,5|72/200|14|0992|
|P2K2|2,2|40,2|44,6|50/200|10|0993|
|P3K0|3|29,1|32,3|35/200 ou 72/200|7 14|0994 ou 2 x 0992|
|P3K7|3,7|22,5|25,9|60/200|11|2 x 0996|

**Tableau 7.17 Autres flatpacks pour variateurs de fréquences avec alimentation secteur FC 301 Secteur : 200-240 V (T2)**

|||||**Flatpack IP65**|**pour convoyeurs**|**horizontaux**|
|---|---|---|---|---|---|---|
|**FC 302**|**Pm**|**Rmin**|**Rfr,nom**|**Rrec par élément**|**Cycle**<br>**d'utilisation**|**Référence**|
|**T2**|**[kW]**|**[**Ω**]**|**[**Ω**]**|**[**Ω**/W]**|**[%]**|**175Uxxxx**|
|PK25|0,25|380|475|430/100|40|1002|
|PK37|0,37|275|321|330/100 ou 310/200|27 ou 55|1003 ou 0984|
|PK55|0,55|188|216|220/100 ou 210/200|20 ou 37|1004 ou 0987|
|PK75|0,75|130|158|150/100 ou 150/200|14 ou 27|1005 ou 0989|
|P1K1|1,1|81,0|105,1|100/100 ou 100/200|10 ou 19|1006 ou 0991|
|P1K5|1,5|58,5|76,0|72/200|14|0992|
|P2K2|2,2|45,0|51,0|50/200|10|0993|
|P3K0|3|31,5|37,0|35/200 ou 72/200|7 ou 14|0994 ou 2 x 0992|
|P3K7|3,7|22,5|29,7|60/200|11|2 x 0996|

**Tableau 7.18 Autres flatpacks pour variateurs de fréquences avec alimentation secteur FC 302 Secteur : 200-240 V (T2)**

<span id="page-104"></span>

|||||**Flatpack IP65**|**pour convoyeur**|**s horizontaux**|
|---|---|---|---|---|---|---|
|**FC 301**|**Pm**|**Rmin**|**Rfr,nom**|**Rrec par élément**|**Cycle**<br>**d'utilisation**|**Référence**|
|**T4**|**[kW]**|**[**Ω**]**|**[**Ω**]**|**[**Ω**/W]**|**[%]**|**175Uxxxx**|
|PK37|0,37|620|1121|830/100|30|1000|
|PK55|0,55|620|750|830/100|20|1000|
|PK75|0,75|485|548|620/100 ou 620/200|14 ou 27|1001 ou 0982|
|P1K1|1,1|329|365|430/100 ou 430/200|10 ou 20|1002 ou 0983|
|P1K5|1,5|240,0|263,0|310/200|14|0984|
|P2K2|2,2|161,0|176,5|210/200|10|0987|
|P3K0|3|117,0|127,9|150/200 ou 300/200|7 ou 14|0989 ou 2 x 0985|
|P4K0|4|87|95|240/200|10|2 x 0986|
|P5K5|5,5|63|68|160/200|8|2 x 0988|
|P7K5|7,5|45|50|130/200|6|2 x 0990|
|P11K|11|34,9|38,0|80/240|5|2 x 0090|
|P15K|15|25,3|27,7|72/240|4|2 x 0091|

**Tableau 7.19 Autres flatpacks pour variateurs de fréquences avec alimentation secteur FC 301 Secteur : 380-480 V (T4)**

|||||**Flatpack IP65**|**pour convoyeur**|**s horizontaux**|
|---|---|---|---|---|---|---|
|**FC 302**|**Pm**|**Rmin**|**Rfr,nom**|**Rrec par élément**|**Cycle**<br>**d'utilisation**|**Référence**|
|**T5**|**[kW]**|**[**Ω**]**|**[**Ω**]**|**[**Ω**/W]**|**[%]**|**175Uxxxx**|
|PK37|0,37|620|1389|830/100|30|1000|
|PK55|0,55|620|929|830/100|20|1000|
|PK75|0,75|558|678|620/100 ou 620/200|14 ou 27|1001 ou 0982|
|P1K1|1,1|382|453|430/100 ou 430/200|10 ou 20|1002 ou 0983|
|P1K5|1,5|260,0|325,9|310/200|14|0984|
|P2K2|2,2|189,0|218,6|210/200|10|0987|
|P3K0|3|135,0|158,5|150/200 ou 300/200|7 ou 14|0989 ou 2 x 0985|
|P4K0|4|99|117|240/200|10|2 x 0986|
|P5K5|5,5|72|84|160/200|8|2 x 0988|
|P7K5|7,5|50|61|130/200|6|2 x 0990|
|P11K|11|36,0|41,2|80/240|5|2 x 0090|
|P15K|15|27,0|30,0|72/240|4|2 x 0091|

**Tableau 7.20 Autres flatpacks pour variateurs de fréquences avec alimentation secteur FC 302 Secteur : 380-500 V (T5)**

L'IP65 est un type flatpack avec câble fixe.

<span id="page-105"></span>

### 7.2.7 Filtres harmoniques

Les filtres harmoniques sont utilisés pour réduire les harmoniques du secteur.

- AHF 010 : distorsion de courant de 10 %

- AHF 005 : distorsion de courant de 5 %

###### Refroidissement et ventilation

IP20 : Refroidi par convection naturelle ou ventilateurs intégrés. IP00 : Un refroidissement forcé supplémentaire est requis. Veiller à garantir un débit d'air suffisant par le filtre pendant l'installation pour empêcher la surchauffe du filtre. Un débit d'air minimum de 2 m/s est nécessaire via le filtre.

|**Caractéristi**<br>**in t**|**ques de**<br>**rnt**|**Moteur**<br>**ti**|**Courant nominal du**<br>**filtre**|**N° de comma**|**nde AHF 005**|**N° de comma**|**nde AHF 010**|
|---|---|---|---|---|---|---|---|
|**pussace e**|**e coua**|**ypque**|**50 Hz**|||||
|**[kW]**|**[A]**|**[kW]**|**[A]**|**IP00**|**IP20**|**IP00**|**IP20**|
|PK37-P4K0|1,2-9|3|10|130B1392|130B1229|130B1262|130B1027|
|P5K5-P7K5|14,4|7,5|14|130B1393|130B1231|130B1263|130B1058|
|P11K|22|11|22|130B1394|130B1232|130B1268|130B1059|
|P15K|29|15|29|130B1395|130B1233|130B1270|130B1089|
|P18K|34|18,5|34|130B1396|130B1238|130B1273|130B1094|
|P22K|40|22|40|130B1397|130B1239|130B1274|130B1111|
|P30K|55|30|55|130B1398|130B1240|130B1275|130B1176|
|P37K|66|37|66|130B1399|130B1241|130B1281|130B1180|
|P45K|82|45|82|130B1442|130B1247|130B1291|130B1201|
|P55K|96|55|96|130B1443|130B1248|130B1292|130B1204|
|P75K|133|75|133|130B1444|130B1249|130B1293|130B1207|

**Tableau 7.21 Filtres harmoniques pour 380-415 V, 50 Hz**

|**Caractéristi**<br>**in t**|**ques de**<br>**rnt**|**Moteur**<br>**ti**|**Courant nominal du**<br>**filtre**|**N° de comma**|**nde AHF 005**|**N° de comma**|**nde AHF 010**|
|---|---|---|---|---|---|---|---|
|**pussace e**|**e coua**|**ypque**|**60 Hz**|||||
|**[kW]**|**[A]**|**[kW]**|**[A]**|**IP00**|**IP20**|**IP00**|**IP20**|
|PK37-P4K0|1,2-9|3|10|130B3095|130B2857|130B2874|130B2262|
|P5K5-P7K5|14,4|7,5|14|130B3096|130B2858|130B2875|130B2265|
|P11K|22|11|22|130B3097|130B2859|130B2876|130B2268|
|P15K|29|15|29|130B3098|130B2860|130B2877|130B2294|
|P18K|34|18,5|34|130B3099|130B2861|130B3000|130B2297|
|P22K|40|22|40|130B3124|130B2862|130B3083|130B2303|
|P30K|55|30|55|130B3125|130B2863|130B3084|130B2445|
|P37K|66|37|66|130B3026|130B2864|130B3085|130B2459|
|P45K|82|45|82|130B3127|130B2865|130B3086|130B2488|
|P55K|96|55|96|130B3128|130B2866|130B3087|130B2489|
|P75K|133|75|133|130B3129|130B2867|130B3088|130B2498|

**Tableau 7.22 Filtres harmoniques pour 380-415 V, 60 Hz**

<span id="page-106"></span>

###### Manuel de configuration

|**Caractérist**<br>**in t**|**iques de**<br>**d rnt**|**Moteur**<br>**ti**<br>**Co**|**urant nominal du**<br>**filtre**|**N° de comma**|**nde AHF 005**|**N° de comma**|**nde AHF 010**|
|---|---|---|---|---|---|---|---|
|**pussace e**|**e coua**|**ypque**|**60 Hz**|||||
|**[kW]**|**[A]**|**[kW]**|**[A]**|**IP00**|**IP20**|**IP00**|**IP20**|
|PK37-P4K0|1-7,4|3|10|130B1787|130B1752|130B1770|130B1482|
|P5K5-P7K5|9,9+13|7,5|14|130B1788|130B1753|130B1771|130B1483|
|P11K|19|11|19|130B1789|130B1754|130B1772|130B1484|
|P15K|25|15|25|130B1790|130B1755|130B1773|130B1485|
|P18K|31|18,5|31|130B1791|130B1756|130B1774|130B1486|
|P22K|36|22|36|130B1792|130B1757|130B1775|130B1487|
|P30K|47|30|48|130B1793|130B1758|130B1776|130B1488|
|P37K|59|37|60|130B1794|130B1759|130B1777|130B1491|
|P45K|73|45|73|130B1795|130B1760|130B1778|130B1492|
|P55K|95|55|95|130B1796|130B1761|130B1779|130B1493|
|P75K|118|75|118|130B1797|130B1762|130B1780|130B1494|

**Tableau 7.23 Filtres harmoniques pour 440-480 V, 60 Hz**

|**Caractérist**<br>**uissance et**|**iques de**<br>**de courant**|**Moteur**<br>**tiue**|**Courant nominal du**<br>**filtre**|**N° de comma**|**nde AHF 005**|**N° de comma**|**nde AHF 010**|
|---|---|---|---|---|---|---|---|
|**p**||**ypq**|**60 Hz**|||||
|**[kW]**|**[A]**|**[kW]**|**[A]**|**IP00**|**IP20**|**IP00**|**IP20**|
|P11K|15|10|15|130B5261|130B5246|130B5229|130B5212|
|P15K|19|16,4|20|130B5262|130B5247|130B5230|130B5213|
|P18K|24|20|24|130B5263|130B5248|130B5231|130B5214|
|P22K|29|24|29|130B5263|130B5248|130B5231|130B5214|
|P30K|36|33|36|130B5265|130B5250|130B5233|130B5216|
|P37K|49|40|50|130B5266|130B5251|130B5234|130B5217|
|P45K|58|50|58|130B5267|130B5252|130B5235|130B5218|
|P55K|74|60|77|130B5268|130B5253|130B5236|130B5219|
|P75K|85|75|87|130B5269|130B5254|130B5237|130B5220|

**Tableau 7.24 Filtres harmoniques pour 600 V, 60 Hz**

|**Caract**<br>**tiques**<br>**puissanc**<br>**cour**|**éris-**<br>**de**<br>**e et de**<br>**ant**|**Moteur**<br>**typique**|**Caractérist**<br>**puissanc**<br>**cour**|**iques de**<br>**e et de**<br>**ant**|**Moteur**<br>**typique**|**Courant**<br>**nominal du**<br>**filtre**|**N° de co**<br>**AHF**|**mmande**<br>**005**|**N° de co**<br>**AHF**|**mmande**<br>**010**|
|---|---|---|---|---|---|---|---|---|---|---|
|**500-5**|**50 V**||**551-6**|**90 V**||**50 Hz**|||||
|**[kW]**|**[A]**|**[kW]**|**[kW]**|**[A]**|**[kW]**|**[A]**|**IP00**|**IP20**|**IP00**|**IP20**|
|P11K|15|7,5|P15K|16|15|15|130B5000|130B5088|130B5297|130B5280|
|P15K|19,5|11|P18K|20|18,5|20|130B5017|130B5089|130B5298|130B5281|
|P18K|24|15|P22K|25|22|24|130B5018|130B5090|130B5299|130B5282|
|P22K|29|18,5|P30K|31|30|29|130B5019|130B5092|130B5302|130B5283|
|P30K|36|22|P37K|38|37|36|130B5021|130B5125|130B5404|130B5284|
|P37K|49|30|P45K|48|45|50|130B5022|130B5144|130B5310|130B5285|
|P45K|59|37|P55K|57|55|58|130B5023|130B5168|130B5324|130B5286|
|P55K|71|45|P75K|76|75|77|130B5024|130B5169|130B5325|130B5287|
|P75K|89|55||||87|130B5025|130B5170|130B5326|130B5288|

**Tableau 7.25 Filtres harmoniques pour 500-690 V, 50 Hz**

<span id="page-107"></span>

### 7.2.8 Filtres sinus

|**Caractér**<br>|**istiques d**<br>|**e puissance**<br>**de fré**<br>|**et de cou**<br>**quence**<br>|**rant des v**<br>|**ariateurs**<br>|**Couran**<br>|**t nominal d**<br>|**u filtre**<br>|**Fréquence**<br>**de**<br>**commuta-**<br>**tion**|**Réfé**<br>|**rence**<br>|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**200-**|**240 V**|**380-**|**440 V**|**441-5**|**00 V**|**50 Hz**|**60 Hz**|**100 Hz**||**IP00**|**IP20/23**<sup>**1)**</sup>|
|**[kW]**|**[A]**|**[kW]**|**[A]**|**[kW]**|**[A]**|**[A]**|**[A]**|**[A]**|**[kHz]**|||
|-|-|0,37|1,3|0,37|1,1|||||||
|0,25|1,8|0,55|1,8|0,55|1,6|2,5|2,5|2|5|130B2404|130B2439|
|0,37|2,4|0,75|2,4|0,75|2,1|||||||
|||1,1|3|1,1|3|45|4|35|5|130B2406|130B2441|
|0,55|3,5|1,5|4,1|1,5|3,4|,||,||||
|0,75|4,6|2,2|5,6|2,2|4,8|||||||
|1,1|6,6|3|7,2|3|6,3|8|7,5|5,5|5|130B2408|130B2443|
|1,5|7,5|-|-|-|-|||||||
|-|-|4|10|4|8,2|10|9,5|7,5|5|130B2409|130B2444|
|2,2|10,6|5,5|13|5,5|11|||||||
|3|12,5|7,5|16|7,5|14,5|17|16|13|5|130B2411|130B2446|
|3,7|16,7|-|-|-|-|||||||
|5,5|24,2|11|24|11|21|24|23|18|4|130B2412|130B2447|
|7,5|30,8|15<br>18,5|32<br>37,5|15<br>18,5|27<br>34|38|36|28,5|4|130B2413|130B2448|
|11|46,2|22|44|22|40|48|45,5|36|4|130B2281|130B2307|
|15|59,4|30|61|30|52|62|59|46,5|3|130B2282|130B2308|
|18,5|74,8|37|73|37|65|75|71|56|3|130B2283|130B2309|
|22|88|45|90|55|80||||||*|
|30|115|55|106|75|105|115|109|86|3|130B3179|130B3181|
|37<br>45|143<br>170|75<br>90|147<br>177|90|130|180|170|135|3|130B3182|130B3183*|

**Tableau 7.26 Filtre sinus pour variateurs de fréquence avec 380-500 V**

1) Les numéros de commande signalés par un * sont IP23.

<span id="page-108"></span>

###### Commande

###### Manuel de configuration

|**Caractér**|**istiques de**|**puissance et de coura**<br>**fréquence**|**nt des varia**|**teurs de**|**Courant**|**nominal**|**du filtre**|**Fréquence**<br>**de**<br>**commuta-**<br>**tion**|**Réfé**|**rence**|
|---|---|---|---|---|---|---|---|---|---|---|
|**525-6**|**00 V**|**690 V**|**525-**|**550 V**|**50 Hz**|**60 Hz**|**100 Hz**||**IP00**|**IP20/23**<sup>**1)**</sup>|
|**[kW]**|**[A]**|**[kW]**<br>**[A]**|**[kW]**|**[A]**|**[A]**|**[A]**|**[A]**|**kHz**|||
|0,75|1,7|1,1<br>1,6|||||||||
|1,1|2,4|1,5<br>2,2|||||||||
|1,5|2,7|2,2<br>3,2|-|-|4,5|4|3|4|130B7335|130B7356|
|2,2|3,9|3,0<br>4,5|||||||||
|3|4,9|4,0<br>5,5|||||||||
|4|6,1|5,5<br>7,5|-|-|10|9|7|4|130B7289|130B7324|
|5,5|9|7,5<br>10|||||||||
|7,5|11|11<br>13|7,5|14|13|12|9|3|130B3195|130B3196|
|11|18|15<br>18|11|19|||||||
|15|22|18,5<br>22|15|23|28|26|21|3|130B4112|130B4113|
|18,5|27|22<br>27|18|28|||||||
|22|34|30<br>34|22|36|||||||
|30|41|37<br>41|30|48|45|42|33|3|130B4114|130B4115|
|37|52|45<br>52|37|54||||||*|
|45|62|55<br>62|45|65|76|72|57|3|130B4116|130B4117|
|55|83|75<br>83|55|87||||||*|
|75|100|90<br>100|75|105|115|109|86|3|130B4118|130B4119|
|90|131|-<br>-|90|137|165|156|124|2|130B4121|130B4124*|
|**Tableau 7**<br>)Les numér<br>**Paramètre**|**.27 Filtre sin**<br>os de comma|**us pour variateurs de**<br>nde signalés par un * s<br>**Réglage**|**fréquence**<br>ont IP23.|**avec 525-69**|**0 V**||||||
|14-00 Type|modulation|[1] SFAVM|||||||||
|14-01 Fréq.<br>14-55 Filtre|commut.<br>de sortie|Configurer con<br>filtres de sortie<br>spécifiéespar<br>[2] Filtre sinus|formément<br>. Les filtres<br>le filtre indiv<br>fixe|à chaque fi<br>sinus ne pe<br>iduel.|ltre. Ils son<br>rmettent p|t répertori<br>as de fréq|és sur l'éti<br>uence de|quette du filt<br>commutation|re et dans le<br>inférieure à|manuel des<br>celles|
|14-56 Capa|cité filtre de|sortie<br>Configurer con<br>filtres de sortie|formément<br>(obligatoir|à chaque fi<br>e uniqueme|ltre. Ils son<br>ntpour l'ex|t répertori<br> ploitation|és sur l'éti<br>FLUX).|quette du filt|re et dans le|manuel des|
|14-57 Induc<br>sortie|tance filtre|de<br>Configurer con<br>filtres de sortie|formément<br>(obligatoir|à chaque fi<br>e uniqueme|ltre. Ils son<br>ntpour l'ex|t répertori<br> ploitation|és sur l'éti<br>FLUX).|quette du filt|re et dans le|manuel des|

1) Les numéros de commande signalés par un * sont IP23.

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

|**Paramètre**|**Réglage**|
|---|---|
|14-01 Fréq. commut.|Toute fréquence de commutation supérieure à celle spécifiéepar le filtre individuel est déconseillée.|
|14-55 Filtre de sortie|[0] Pas de filtre|
|14-56 Capacité filtre de sortie|Non utilisé|
|14-57 Inductance filtre de sortie|Non utilisé|

**Tableau 7.30 Réglages des paramètres du filtre dU/dt**

**7**

**7**

<span id="page-111"></span>
