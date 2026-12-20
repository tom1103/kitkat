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

|Groupes deproduits|1-3|
|---|---|
|Gamme de variateurs de fréquence|4-6|
|Dimensionnementpuissance|8-10|
|Phases|11|
|Tension secteur|12|
|Protection|13-15|
|Type deprotection||
|Classe deprotection||
|Tension carte de commande||
|Configuration du matériel||
|Filtre RFI|16-17|
|Frein|18|
|Affichage (LCP)|19|
|Tropicalisation PCB|20|
|Option secteur|21|
|Adaptation A|22|
|Adaptation B|23|
|Version du logiciel|24-27|
|Langue du logiciel|28|
|Options A|29-30|
|Options B|31-32|
|Options C0, MCO|33-34|
|Options C1|35|
|Logiciel option C|36-37|
|Options D|38-39|

**Tableau 4.1 Exemple de configuration proposé par le système de configuration du variateur**

Le système de configuration du variateur se trouve sur le site Internet : www.danfoss.com/drives.

<span id="page-76"></span>

### 4.1.2 Type de code string - basse et moyenne puissance

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 F C - 0 P T H X X S X X X X A B C D

**Illustration 4.1 Type de code string**

|**Description**|**Pos.**|**Choixpossible**|
|---|---|---|
|Groupe deproduits etgamme FC|1-6|FC 102|
|Dimensionnementpuissance|8-10|1,1-90 kW (P1K1-P90K)|
|Nombre dephases|11|3phases (T)|
|Tension secteur|11-12|T 2 : 200-240 V CA<br>T 4 : 380-480 V CA<br>T 6 : 525-600 V CA<br>T 7 : 525-690 V CA|
|Protection|13-15|E20 : IP20<br>E21 : IP21/NEMA Type 1<br>E55 : IP55/NEMA Type 12<br>E66 : IP66<br>P21 : IP21/NEMA Type 1 avec plaque arrière<br>P55 : IP55/NEMA Type 12 avec plaque arrière<br>Z55 : châssis A4 IP55<br>Z66 : châssis A4 IP66|
|Filtre RFI|16-17|H1 : filtre RFI classe A1/B<br>H2 : filtre RFI classe A2<br>H3 : filtre RFI classe A1/B (longueur de câble réduite)<br>Hx :pas de filtre RFI|
|Frein|18|X : aucun hacheur de freinage inclus<br>B : hacheur de freinage inclus<br>T : Arrêt de sécurité<br>U : arrêt de sécurité + frein|
|Affichage|19|G : Panneau de commande local graphique (GLCP)<br>N : Panneau de commande local numérique (NLCP)<br>X : aucunpanneau de commande local|
|Tropicalisation PCB|20|X : PCB non tropicalisé<br>C : PCB tropicalisé|
|||X : pas de sectionneur secteur et répartition de la charge<br>1 : avec sectionneur secteur (IP55 uniquement)|
|Option secteur|21|8 : sectionneur secteur et répartition de la charge<br>D : Répartition de la charge<br>Voir le chapitre 9pour les sections de câble max.|
|Adaptation|22|X : entrées de câble standard<br>O : filetage métrique européen dans les entrées de câble (A4,<br>A5, B1, B2 uniquement)<br>S : entrées de câble impériales (A5, B1, B2 uniquement)|
|Adaptation|23|Réservé|
|Version du logiciel|24-27|Logiciel actuel|
|Langue du logiciel|28||

<span id="page-77"></span>

#### Commande

|**Description**|**Pos.**|**Choixpossible**|
|---|---|---|
|Options A|29-30|AX : pas d'option<br>A0 : MCA 101 Profibus DP V1<br>A4 : MCA 104 DeviceNet<br>AG : MCA 108 Lonworks<br>AJ : MCA 109 passerelle BACnet<br>AL : MCA 120 Profinet<br>AN : MCA 121 EtherNet/IP<br>AQ : MCA-122 Modbus TCP|
|Options B|31-32|BX : pas d'option<br>BK : MCB 101 option E/S à usage général<br>BP : MCB 105 Option de relais<br>BO : MCB 109 Option E/S ana.<br>B2 : MCB 112 carte thermistance PTC<br>B4 : option d'entrée du capteur MCB-114|
|Options C0, MCO|33-34|CX :pas d'option|
|Options C1|35|X :pas d'option|
|Logiciel option C|36-37|XX : logiciel standard|
|Options D|38-39|DX : pas d'option<br>D0 : secours 24 V|

**Tableau 4.2 Description du type de code**

<span id="page-78"></span>

## 4.2 Numéros de code

### 4.2.1 Références : Options et accessoires

|**Type**|**Description**|**Référence**|
|---|---|---|
|**Matériel divers I**|||
|Connecteur de circuit intermé-<br>diaire|Bloc de raccordement pour la connexion du circuit intermédiaire sur A2/A3|130B1064|
|Kit IP21/4X dessus/TYPE 1|IP21/NEMA 1 Dessus + fond A2|130B1122|
|Kit IP21/4X dessus/TYPE 1|IP21/NEMA 1 Dessus + fond A3|130B1123|
|Kit IP21/4X dessus/TYPE 1|IP21/NEMA 1 Dessus + fond B3|130B1187|
|Kit IP21/4X dessus/TYPE 1|IP21/NEMA 1 Dessus + fond B4|130B1189|
|Kit IP21/4X dessus/TYPE 1|IP21/NEMA 1 Dessus + fond C3|130B1191|
|Kit IP21/4X dessus/TYPE 1|IP21/NEMA 1 Dessus + fond C4|130B1193|
|IP21/4X dessus|Couvercle supérieur IP21 A2|130B1132|
|IP21/4X dessus|Couvercle supérieur IP21 A3|130B1133|
|IP21/4X dessus|Couvercle supérieur IP21 B3|130B1188|
|IP21/4X dessus|Couvercle supérieur IP21 B4|130B1190|
|IP21/4X dessus|Couvercle supérieur IP21 C3|130B1192|
|IP21/4X dessus|Couvercle supérieur IP21 C4|130B1194|
|Kit de montage sur panneau de|Protection, de type A5|130B1028|
|support|||
|Kit de montage sur panneau de<br>support|Protection, de type B1|130B1046|
|Kit de montage sur panneau de<br>support|Protection, de type B2|130B1047|
|Kit de montage sur panneau de<br>support|Protection, de type C1|130B1048|
|Kit de montage sur panneau de<br>support|Protection, de type C2|130B1049|
|Profibus D-Sub 9|Kit de connecteurspour IP20|130B1112|
|Kit d'entrée supérieure Profibus|Kit d'entrée supérieurepour connexion Profibus -protections de types D + E|176F1742|
|Blocs de raccordement|Blocs de raccordement à vis pour remplacer les bornes à ressort<br>1 sac de connecteurs à 10 broches, 1 sac de connecteurs à 6 broches et 1<br>sac de connecteurs à 3 broches|130B1116|
|Plaque arrière|A5 IP55/NEMA 12|130B1098|
|Plaque arrière|B1 IP21/IP55/NEMA 12|130B3383|
|Plaque arrière|B2 IP21/IP55/NEMA 12|130B3397|
|Plaque arrière|C1 IP21/IP55/NEMA 12|130B3910|
|Plaque arrière|C2 IP21/IP55/NEMA 12|130B3911|
|Plaque arrière|A5 IP66|130B3242|
|Plaque arrière|B1 IP66|130B3434|
|Plaque arrière|B2 IP66|130B3465|
|Plaque arrière|C1 IP66|130B3468|
|Plaque arrière|C2 IP66|130B3491|
|**LCP et kits**|||
|LCP 101|Panneau de commande local numérique (NLCP)|130B1124|
|102|Panneau de commande localgraphique (GLCP)|130B1107|
|Câble du|Câble du séparé, 3 m|175Z0929|
|Kit|Kit de montage du panneau comprenant LCP graphique, fixations, câble de 3<br>m etjoint|130B1113|
|Kit LCP|Kit de montage dupanneau comprenant LCP numérique, fixations etjoint|130B1114|
|Kit|Kit de montage du panneau pour tous les LCP, comprenant fixations, câble|130B1117|
||de 3 m etjoint||

<span id="page-79"></span>

#### Manuel de configuration

|**Type**|**Description**|**Référence**|
|---|---|---|
|**Matériel divers I**|||
|Kit|Kit de montage avant,protections IP55|130B1129|
|Kit|Kit de montage du panneau pour tous les LCP, comprenant fixations et joint,<br>sans câble|130B1170|

**Tableau 4.3 Il est possible de commander les options en tant qu'options incorporées en usine, voir les informations concernant les commandes.**

|**Type**|**Description**|**Commentaires**|
|---|---|---|
|**Option pour emplacement A**||**Référence**<br>**Tropicalisé**|
|MCA 101|Option Profibus DP V0/V1|130B1200|
|MCA 104|Option DeviceNet|130B1202|
|MCA 108|LonWorks|130B1206|
|MCA 109|Passerelle BACnet pour intégration. Ne pas utiliser avec la carte MCB 105 d'option<br>relais.|130B1244|
|MCA 120|Profinet|130B1135|
|MCA 121|Ethernet|130B1219|
|**Optionspour emplacement B**|||
|MCB 101|Usagegénéral option entrée/sortie||
|MCB 105|Option de relais||
|MCB 109|Option d'E/S analogiques et batterie de secourspour horloge en temps réel|130B1243|
|MCB 112|PTC ATEX|130B1137|
||Entrée de capteur - non tropicalisée|130B1172|
|MCB 114|Entrée de capteur - tropicalisée|130B1272|
|**Optionpour D**|||
|MCB 107|Secours 24 V CC|130B1208|
|**Options externes**|||
|Ethernet IP|Ethernet maître||

**Tableau 4.4 Informations pour la commande d'options**

Pour obtenir des informations concernant la compatibilité des options de bus de terrain et d'application avec des versions logicielles moins récentes, contacter le distributeur Danfoss.

<span id="page-80"></span>

#### Commande

|**Type**|**Description**|||
|---|---|---|---|
|**Pièces de rechange**||**Référence**|**Commentaires**|
|Carte de commande FC|Avec fonction d'arrêt de sécurité|130B1150||
|Carte de commande FC|Sans fonction d'arrêt de sécurité|130B1151||
|Ventilateur A2|Ventilateur,protection de type A2|130B1009||
|Ventilateur A3|Ventilateur,protection de type A3|130B1010||
|Ventilateur A5|Ventilateur,protection de type A5|130B1017||
|Ventilateur B1|Ventilateur externe,protection de type B1|130B3407||
|Ventilateur B2|Ventilateur externe,protection de type B2|130B3406||
|Ventilateur B3|Ventilateur externe,protection de type B3|130B3563||
|Ventilateur B4|Ventilateur externe, 18,5/22 kW|130B3699||
|Ventilateur B4|Ventilateur externe, 22/30 kW|130B3701||
|Ventilateur C1|Ventilateur externe,protection de type C1|130B3865||
|Ventilateur C2|Ventilateur externe,protection de type C2|130B3867||
|Ventilateur C3|Ventilateur externe,protection de type C3|130B4292||
|Ventilateur C4|Ventilateur externe,protection de type C4|130B4294||
|**Matériel divers II**||||
|Sac d'accessoires A2|Sac d'accessoires,protection de type A2|130B1022||
|Sac d'accessoires A3|Sac d'accessoires,protection de type A3|130B1022||
|Sac d'accessoires A4|Sac d'accessoirespour châssis A4 sans filetage|130B0536||
|Sac d'accessoires A5|Sac d'accessoires,protection de type A5|130B1023||
|Sac d'accessoires B1|Sac d'accessoires,protection de type B1|130B2060||
|Sac d'accessoires B2|Sac d'accessoires,protection de type B2|130B2061||
|Sac d’accessoires B3|Sac d'accessoires,protection de type B3|130B0980||
|Sac d’accessoires B4|Sac d'accessoires,protection de type B4|130B1300|Petit|
|Sac d’accessoires B4|Sac d'accessoires,protection de type B4|130B1301|Grand|
|Sac d'accessoires C1|Sac d'accessoires,protection de type C1|130B0046||
|Sac d'accessoires C2|Sac d'accessoires,protection de type C2|130B0047||
|Sac d'accessoires C3|Sac d'accessoires,protection de type C3|130B0981||
|Sac d'accessoires C4|Sac d'accessoires,protection de type C4|130B0982|Petit|
|Sac d'accessoires C4|Sac d'accessoires,protection de type C4|130B0983|Grand|

**Tableau 4.5 Informations pour la commande d'accessoires**

<span id="page-81"></span>

### 4.2.2 Références : Filtres harmoniques

Les filtres harmoniques sont utilisés pour réduire les harmoniques du secteur.

- AHF 010 : distorsion de courant de 10 %

- AHF 005 : distorsion de courant de 5 %

|**IAHF,N [A]**|**Moteur typique utilisé [kW]**|**Référenc**|**e Danfoss**|**Taille du variateur de**|
|---|---|---|---|---|
|||**AHF 005**|**AHF 010**|**fréquence**|
|10|1,1-4|175G6600|175G6622|P1K1, P4K0|
|19|5.5-7.5|175G6601|175G6623|P5K5-P7K5|
|26|11|175G6602|175G6624|P11K|
|35|15-18,5|175G6603|175G6625|P15K-P18K|
|43|22|175G6604|175G6626|P22K|
|72|30-37|175G6605|175G6627|P30K-P37K|
|101|45-55|175G6606|175G6628|P45K-P55K|
|144|75|175G6607|175G6629|P75K|
|180|90|175G6608|175G6630|P90K|
|217|110|175G6609|175G6631|P110|
|289|132|175G6610|175G6632|P132-P160|
|324|160|175G6611|175G6633||
|370|200|175G6688|175G6691|P200|
|506|250|175G6609<br>+ 175G6610|175G6631<br>+ 175G6632|P250|
|578|315|2x 175G6610|2x 175G6632|P315|
|648|355|2x175G6611|2x175G6633|P355|
|694|400|175G6611<br>+ 175G6688|175G6633<br>+ 175G6691|P400|
|740|450|2x175G6688|2x175G6691|P450|

**Tableau 4.6 380-415 V CA, 50 Hz**

|**IAHF,N [A]**|**Moteur typique utilisé [HP]**|**Référence**|**Danfoss**|**Taille du variateur de**|
|---|---|---|---|---|
|||**AHF 005**|**AHF 010**|**fréquence**|
|10|1,1-4|130B2540|130B2541|P1K1-P4K0|
|19|5.5-7.5|130B2460|130B2472|P5K5-P7K5|
|26|11|130B2461|130B2473|P11K|
|35|15-18,5|130B2462|130B2474|P15K, P18K|
|43|22|130B2463|130B2475|P22K|
|72|30-37|130B2464|130B2476|P30K-P37K|
|101|45-55|130B2465|130B2477|P45K-P55K|
|144|75|130B2466|130B2478|P75K|
|180|90|130B2467|130B2479|P90K|
|217|110|130B2468|130B2480|P110|
|289|132|130B2469|130B2481|P132|
|324|160|130B2470|130B2482|P160|
|370|200|130B2471|130B2483|P200|
|506|250|130B2468<br>+ 130B2469|130B2480<br>+ 130B2481|P250|
|578|315|2x 130B2469|2x 130B2481|P315|
|648|355|2x130B2470|2x130B2482|P355|
|694|400|130B2470<br>+ 130B2471|130B2482<br>+ 130B2483|P400|
|740|450|2x130B2471|130B2483|P450|

**Tableau 4.7 380-415 V CA, 60 Hz**

<span id="page-82"></span>

|**IAHF,N [A]**|**Moteur typique utilisé [HP]**|**Référence**|**Danfoss**|**Taille du variateur de**|
|---|---|---|---|---|
|||**AHF 005**|**AHF 010**|**fréquence**|
|10|1.5-7.5|130B2538|130B2539|P1K1-P5K5|
|19|10-15|175G6612|175G6634|P7K5-P11K|
|26|20|175G6613|175G6635|P15K|
|35|25-30|175G6614|175G6636|P18K-P22K|
|43|40|175G6615|175G6637|P30K|
|72|50-60|175G6616|175G6638|P37K-P45K|
|101|75|175G6617|175G6639|P55K|
|144|100-125|175G6618|175G6640|P75K-P90K|
|180|150|175G6619|175G6641|P110|
|217|200|175G6620|175G6642|P132|
|289|250|175G6621|175G6643|P160|
|370|350|175G6690|175G6693|P200|
|434|350|2x175G6620|2x175G6642|P250|
|506|450|175G6620 + 175G6621|175G6642 + 175G6643|P315|
|578|500|2x 175G6621|2x 175G6643|P355|
|648|550-600|2x175G6689|2x175G6692|P400|
|694|600|175G6689 + 175G6690|175G6692 + 175G6693|P450|
|740|650|2x175G6690|2x175G6693|P500|

**Tableau 4.8 440-480 V CA, 60 Hz**

La correspondance variateur de fréquence/filtre est préalablement calculée d'après une tension de 400 V/480 V, une charge moteur typique (quadripolaire) et un couple de 110 %.

|**IAHF,N [A]**|**Moteur typique utilisé [kW]**|**Référence**|**Danfoss**|**Taille du variateur de**|
|---|---|---|---|---|
|||**AHF 005**|**AHF 010**|**fréquence**|
|10|1.1-7.5|175G6644|175G6656|P1K1-P7K5|
|19|11|175G6645|175G6657|P11K|
|26|15-18,5|175G6646|175G6658|P15K-P18K|
|35|22|175G6647|175G6659|P22K|
|43|30|175G6648|175G6660|P30K|
|72|37-45|175G6649|175G6661|P45K-P55K|
|101|55|175G6650|175G6662|P75K|
|144|75-90|175G6651|175G6663|P90K-P110|
|180|110|175G6652|175G6664|P132|
|217|132|175G6653|175G6665|P160|
|289|160-200|175G6654|175G6666|P200-P250|
|324|250|175G6655|175G6667|P315|
|397|315|175G6652 + 175G6653|175G6641 + 175G6665|P400|
|434|355|2x175G6653|2x175G6665|P450|
|506|400|175G6653 + 175G6654|175G6665 + 175G6666|P500|
|578|450|2X 175G6654|2X 175G6666|P560|
|613|500|175G6654 + 175G6655|175G6666 + 175G6667|P630|

**Tableau 4.9 500-525 V CA, 50 Hz**

<span id="page-83"></span>

|**IAHF,N [A]**|**Moteur typique utilisé [kW]**|**Référenc**|**e Danfoss**|**Taille du variateur de**|
|---|---|---|---|---|
|||**AHF 005**|**AHF 010**|**fréquence**|
|43|45|130B2328|130B2293||
|72|45-55|130B2330|130B2295|P37K-P45K|
|101|75-90|130B2331|130B2296|P55K-P75K|
|144|110|130B2333|130B2298|P90K-P110|
|180|132|130B2334|130B2299|P132|
|217|160|130B2335|130B2300|P160|
|288|200-250|2x130B2333|130B2301|P200-P250|
|324|315|130B2334 + 130B2335|130B2302|P315|
|397|400|130B2334 + 130B2335|130B2299 + 130B2300|P400|
|434|450|2x130B2335|2x130B2300|P450|
|505|500|*|130B2300 + 130B2301|P500|
|576|560|*|2x130B2301|P560|
|612|630|*|130B2301 + 130B2300|P630|
|730|710|*|2x130B2302|P710|

**Tableau 4.10 690 V CA, 50 Hz**

* Pour les courants plus élevés, merci de contacter Danfoss.

<span id="page-84"></span>

### 4.2.3 Références : modules de filtre sinus, 200-500 V CA

|**Taille du variat**|**eur de fréquenc**|**e**|**Fréquence de**|**Fréquence de**|**Référence**|**Référence**|**Courant filtre**|
|---|---|---|---|---|---|---|---|
|**200-240**<br>**[V CA]**|**380-440**<br>**[V CA]**|**440-480**<br>**[V CA]**|**commutation**<br>**minimale [kHz]**|<br>**sortie max. [Hz]**|**IP20**|**IP00**|**nominal à 50 Hz**<br>**[A]**|
||P1K1|P1K1|5|120|130B2441|130B2406|4,5|
||P1K5|P1K5|5|120|130B2441|130B2406|4,5|
||P2K2|P2K2|5|120|130B2443|130B2408|8|
|P1K5|P3K0|P3K0|5|120|130B2443|130B2408|8|
||P4K0|P4K0|5|120|130B2444|130B2409|10|
|P2K2|P5K5|P5K5|5|120|130B2446|130B2411|17|
|P3K0|P7K5|P7K5|5|120|130B2446|130B2411|17|
|P4K0|||5|120|130B2446|130B2411|17|
|P5K5|P11K|P11K|4|100|130B2447|130B2412|24|
|P7K5|P15K|P15K|4|100|130B2448|130B2413|38|
||P18K|P18K|4|100|130B2448|130B2413|38|
|P11K|P22K|P22K|4|100|130B2307|130B2281|48|
|P15K|P30K|P30K|3|100|130B2308|130B2282|62|
|P18K|P37K|P37K|3|100|130B2309|130B2283|75|
|P22K|P45K|P55K|3|100|130B2310|130B2284|115|
|P30K|P55K|P75K|3|100|130B2310|130B2284|115|
|P37K|P75K|P90K|3|100|130B2311|130B2285|180|
|P45K|P90K|P110|3|100|130B2311|130B2285|180|
||P110|P132|3|100|130B2312|130B2286|260|
||P132|P160|3|100|130B2313|130B2287|260|
||P160|P200|3|100|130B2313|130B2287|410|
||P200|P250|3|100|130B2314|130B2288|410|
||P250|P315|3|100|130B2314|130B2288|480|
||P315|P315|2|100|130B2315|130B2289|660|
||P355|P355|2|100|130B2315|130B2289|660|
||P400|P400|2|100|130B2316|130B2290|750|
|||P450|2|100|130B2316|130B2290|750|
||P450|P500|2|100|130B2317|130B2291|880|
||P500|P560|2|100|130B2317|130B2291|880|
||P560|P630|2|100|130B2318|130B2292|1200|
||P630|P710|2|100|130B2318|130B2292|1200|
||P710|P800|2|100|2x130B2317|2x130B2291|1500|
||P800|P1M0|2|100|2x130B2317|2x130B2291|1500|
||P1M0||2|100|2x130B2318|2x130B2292|1700|

**Tableau 4.11 Alimentation secteur 3 x 200 à 480 V CA**

En cas d'utilisation de filtres sinus, la fréquence de commutation doit respecter les spécifications du filtre au par. 14-01 Fréq. commut.

**AVIS!**

<span id="page-85"></span>

### 4.2.4 Références : modules de filtre sinus, 525-600/690 V CA

|**Taille du variateur**|**de fréquence**|**Fréquence de**|**Fréuence de**|||**Courant filtre**|
|---|---|---|---|---|---|---|
|**525-600 [V CA]**|**690 [V CA]**|**commutation minimale**<br>**[kHz]**|**q**<br>**sortie max. [Hz]**|**Référence IP20**|**Référence IP00**|**nominal à 50 Hz**<br>**[A]**|
|P1K1||2|100|130B2341|130B2321|13|
|P1K5||2|100|130B2341|130B2321|13|
|P2K2||2|100|130B2341|130B2321|13|
|P3K0||2|100|130B2341|130B2321|13|
|P4K0||2|100|130B2341|130B2321|13|
|P5K5||2|100|130B2341|130B2321|13|
|P7K5||2|100|130B2341|130B2321|13|
|P11K||2|100|130B2342|130B2322|28|
|P15K||2|100|130B2342|130B2322|28|
|P18K||2|100|130B2342|130B2322|28|
|P22K||2|100|130B2342|130B2322|28|
|P30K||2|100|130B2343|130B2323|45|
|P37K|P45K|2|100|130B2344|130B2324|76|
|P45K|P55K|2|100|130B2344|130B2324|76|
|P55K|P75K|2|100|130B2345|130B2325|115|
|P75K|P90K|2|100|130B2345|130B2325|115|
|P90K|P110|2|100|130B2346|130B2326|165|
||P132|2|100|130B2346|130B2326|165|
||P160|2|100|130B2347|130B2327|260|
||P200|2|100|130B2347|130B2327|260|
||P250|2|100|130B2348|130B2329|303|
||P315|2|100|130B2370|130B2341|430|
||P355|1,5|100|130B2370|130B2341|430|
||P400|1,5|100|130B2370|130B2341|430|
||P450|1,5|100|130B2371|130B2342|530|
||P500|1,5|100|130B2371|130B2342|530|
||P560|1,5|100|130B2381|130B2337|660|
||P630|1,5|100|130B2381|130B2337|660|
||P710|1,5|100|130B2382|130B2338|765|
||P800|1,5|100|130B2383|130B2339|940|
||P900|1,5|100|130B2383|130B2339|940|
||P1M0|1,5|100|130B2384|130B2340|1320|
||P1M2|1,5|100|130B2384|130B2340|1320|
||P1M4|1,5|100|2x130B2382|2x130B2338|1479|

**Tableau 4.12 Alimentation secteur 3 x 525-690 V CA**

**AVIS!**

**En cas d'utilisation de filtres sinus, la fréquence de commutation doit respecter les spécifications du filtre au par. 14-01 Fréq. commut.**

**AVIS!**

<span id="page-86"></span>

### 4.2.5 Références : filtres du/dt, 380-480 V CA

|**Taille du variate**<br>**380-439 [V CA] **|**ur de fréquence**<br> **440-480 [V CA]**|**Fréquence de**<br>**commutation minimale**<br>**[kHz]**|**Fréquence de sortie**<br>**max. [Hz]**|**Référence IP20 **|**Référence IP00**|**Courant filtre**<br>**nominal à 50 Hz [A]**|
|---|---|---|---|---|---|---|
|P11K|P11K|4|100|130B2396|130B2385|24|
|P15K|P15K|4|100|130B2397|130B2386|45|
|P18K|P18K|4|100|130B2397|130B2386|45|
|P22K|P22K|4|100|130B2397|130B2386|45|
|P30K|P30K|3|100|130B2398|130B2387|75|
|P37K|P37K|3|100|130B2398|130B2387|75|
|P45K|P45K|3|100|130B2399|130B2388|110|
|P55K|P55K|3|100|130B2399|130B2388|110|
|P75K|P75K|3|100|130B2400|130B2389|182|
|P90K|P90K|3|100|130B2400|130B2389|182|
|P110|P110|3|100|130B2401|130B2390|280|
|P132|P132|3|100|130B2401|130B2390|280|
|P160|P160|3|100|130B2402|130B2391|400|
|P200|P200|3|100|130B2402|130B2391|400|
|P250|P250|3|100|130B2277|130B2275|500|
|P315|P315|2|100|130B2278|130B2276|750|
|P355|P355|2|100|130B2278|130B2276|750|
|P400|P400|2|100|130B2278|130B2276|750|
||P450|2|100|130B2278|130B2276|750|
|P450|P500|2|100|130B2405|130B2393|910|
|P500|P560|2|100|130B2405|130B2393|910|
|P560|P630|2|100|130B2407|130B2394|1500|
|P630|P710|2|100|130B2407|130B2394|1500|
|P710|P800|2|100|130B2407|130B2394|1500|
|P800|P1M0|2|100|130B2407|130B2394|1500|
|P1M0||2|100|130B2410|130B2395|2300|

**Tableau 4.13 Alimentation secteur 3 x 380 à 3 x 480 V CA**

**AVIS!**

<span id="page-87"></span>

### 4.2.6 Références : filtres du/dt, 525-600/690 V CA

|**Taille du variateur**|**de fréquence**|**Fréquence de**|**Fréuence de sortie**|||**Courant filtre**|
|---|---|---|---|---|---|---|
|**525-600 [V CA]**|**690 [V CA]**|**commutation minimale**<br>**[kHz]**|**q**<br>**max. [Hz]**|**Référence IP20 **|**Référence IP00**|<br>**nominal à 50 Hz [A]**|
|P1K1||4|100|130B2423|130B2414|28|
|P1K5||4|100|130B2423|130B2414|28|
|P2K2||4|100|130B2423|130B2414|28|
|P3K0||4|100|130B2423|130B2414|28|
|P4K0||4|100|130B2424|130B2415|45|
|P5K5||4|100|130B2424|130B2415|45|
|P7K5||3|100|130B2425|130B2416|75|
|P11K||3|100|130B2425|130B2416|75|
|P15K||3|100|130B2426|130B2417|115|
|P18K||3|100|130B2426|130B2417|115|
|P22K||3|100|130B2427|130B2418|165|
|P30K||3|100|130B2427|130B2418|165|
|P37K|P45K|3|100|130B2425|130B2416|75|
|P45K|P55K|3|100|130B2425|130B2416|75|
|P55K|P75K|3|100|130B2426|130B2417|115|
|P75K|P90K|3|100|130B2426|130B2417|115|
|P90K|P110|3|100|130B2427|130B2418|165|
||P132|2|100|130B2427|130B2418|165|
||P160|2|100|130B2428|130B2419|260|
||P200|2|100|130B2428|130B2419|260|
||P250|2|100|130B2429|130B2420|310|
||P315|2|100|130B2238|130B2235|430|
||P400|2|100|130B2238|130B2235|430|
||P450|2|100|130B2239|130B2236|530|
||P500|2|100|130B2239|130B2236|530|
||P560|2|100|130B2274|130B2280|630|
||P630|2|100|130B2274|130B2280|630|
||P710|2|100|130B2430|130B2421|765|
||P800|2|100|130B2431|130B2422|1350|
||P900|2|100|130B2431|130B2422|1350|
||P1M0|2|100|130B2431|130B2422|1350|
||P1M2|2|100|130B2431|130B2422|1350|
||P1M4|2|100|2x130B2430|2x130B2421|1530|

**Tableau 4.14 Alimentation secteur 3 x 525 à 3 x 690 V CA**

**AVIS!**

**Voir aussi le Manuel de configuration du filtre de sortie.**

### 4.2.7 Références : Résistances de freinage

**AVIS!**

**Voir le Manuel de configuration de la résistance de freinage.**

<span id="page-88"></span>
