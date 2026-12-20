# 8 Commande

## 8.1 Code du modèle

La configuration du variateur est reflétée dans le code du modèle. Le code du modèle peut être utilisé pour identifier la configuration spécifique du variateur et ses caractéristiques intégrées.

![](_img/p0098-05.png){width=684px}

**Illustration 59: Code du modèle**

**Tableau 59: Exemple de code du modèle final**

|**Description**|**Position**|**Fonction**|
|---|---|---|
|Groupe de produits|1-6|iC2-30|
|Catégorie de produits|7-8|FA : Variateur de fréquence, refroidi par air|
|Type de produit|9-10|• 3N : Alimentation triphasée<br>• 1N : Alimentation monophasée|
|Tension réseau|11-12|• 01 : 100-120 V CA<br>• 02 : 200-240 V CA<br>• 04 : 380-480 V CA|
|Courant nominal|14-17|01A2-46A2|
|Classe de protection|18-20|E20 : IP20/type ouvert|
|Catégorie CEM|21-22|• F0 : Catégorie C1 (avec filtre CEM intégré)<br>• F2 : Catégorie C2 (avec filtre CEM intégré)<br>• F4 : Catégorie C4 (sans filtre CEM intégré)|
|Hacheur de freinage intégré|Code plus|• +ACBC : Avec hacheur de freinage intégré<br>• +ACXX : Sans hacheur de freinage intégré|

## 8.2 Commandes d’accessoires et de pièces de rechange

**Tableau 60: Codes produit pour la commande d’accessoires**

|**Catégorie**<br>**Nom de la pièce**|**Code produit**|
|---|---|
|Kit de conversion IP21/type 1, MA01c<br>Kits de conversion IP21/type 1|132G0188|
|Kit de conversion IP21/type 1, MA02c|132G0189|
|Kit de conversion IP21/type 1, MA01a|132G0190|
|Kit de conversion IP21/type 1, MA02a|132G0191|
|Kit de conversion IP21/type 1, MA03a|132G0192|

<span id="page-99"></span>

**Tableau 60: Codes produit pour la commande d’accessoires** (suite)

|**Catégorie**|**Nom de la pièce**|**Code produit**|
|---|---|---|
|Kits de conversion NEMA 1|Kit de conversion NEMA 1, MA01c|132G0195|
||Kit de conversion NEMA 1, MA02c|132G0196|
||Kit de conversion NEMA 1, MA01a|132G0197|
||Kit de conversion NEMA 1, MA02a|132G0198|
||Kit de conversion NEMA 1, MA03a|132G0199|
||Kit de conversion NEMA 1, MA04a|132G0200|
||Kit de conversion NEMA 1, MA05a|132G0201|
|Kits de montage de la plaque de connexion|Kit de montage de la plaque de connexion à la terre, MA01c|132G0202|
|à la terre|Kit de montage de la plaque de connexion à la terre, MA02c|132G0203|
||Kit de montage de la plaque de connexion à la terre, MA01a|132G0204|
||Kit de montage de la plaque de connexion à la terre, MA02/03a|132G0205|
||Kit de montage de la plaque de connexion à la terre, MA04/05a|132G0206|
|Connecteurs|Connecteur pour CC commun/résistance de freinage|132G0207|
|IHM et accessoires associés|Panneau de commande 2.0 OP2|132G0234|
||Kit de montage panneau sur porte OA2|132G0235|
||Kit de montage aligné OA2|132G0236|
||Câble du panneau de commande 1,5 m OA2|132G0237|
||Câble du panneau de commande, 3 m OA2|132G0238|
|Adaptateur|Adaptateur rapide USB-C/RJ45 OAX00|132G0326|

**Tableau 61: Codes produit pour commander des pièces de rechange**

|**Catégorie**|**Nom de la pièce**|**Code produit**|
|---|---|---|
|Ventilateurs de refroidissement|Ventilateur de refroidissement, MA02c|132G0215|
||Ventilateur de refroidissement, MA01a|132G0216|
||Ventilateur de refroidissement, MA02a|132G0217|
||Ventilateur de refroidissement, MA03a|132G0218|
||Ventilateur de refroidissement, MA04a|132G0219|
||Ventilateur de refroidissement, MA05a|132G0220|
|Kits de pièces de rechange|Kit de pièces de rechange, MA01c|132G0221|
||Kit de pièces de rechange, MA02c|132G0222|
||Kit de pièces de rechange, MA01a|132G0223|
||Kit de pièces de rechange, MA02a|132G0224|
||Kit de pièces de rechange, MA03a|132G0225|
||Kit de pièces de rechange, MA04a|132G0226|
||Kit de pièces de rechange, MA05a|132G0227|

<span id="page-100"></span>

## 8.3 Commande de résistances de freinage

### 8.3.1 Présentation

Danfoss propose une gamme complète de différentes résistances spécialement conçues pour nos variateurs. Cette section regroupe les codes produit des résistances de freinage. La résistance de la résistance de freinage donnée par code produit peut être supérieure à Rrec. Dans ce cas, le couple de freinage réel peut être inférieur au couple de freinage le plus élevé que le variateur peut fournir.

### 8.3.2 Commande de résistances de freinage 10 %

**Tableau 62: Variateurs de fréquence iC2-Micro- Réseau : 3x380-480 V CA, cycle d’utilisation 10 %**

|**Dimensi**<br>**onneme**<br>**nt**<br>**puissanc**<br>**e**|**Pm (HO)**|**Rmin**|**Rbr. nom**|**Rrec**|**Pbr moy**|**Code**<br>**produit**|**Période**|**Section de**<br>**câble**<sup>(1)</sup>|**Relais**<br>**thermiqu**<br>**e**|**Couple de**<br>**freinage**<br>**max. avec**<br>**résistance**|
|---|---|---|---|---|---|---|---|---|---|---|
|**Triphasé**<br>**380-480**<br>**V**|**[kW**<br>**(HP)]**|**[Ω]**|**[Ω]**|**[Ω]**|**[kW (HP)]**|**175Uxxxx**|**[s]**|**[mm**<sup>**2**</sup>**(AWG)]**|**[A]**|**[%]**|
|05A3|2,2 (3,0)|139|163,95|155|0,190 (0,255)|3008|120|1,5 (16)|0,9|131|
|07A2|3 (4,0)|100|118,86|112|0,262 (0,351)|3300|120|1,5 (16)|1,3|131|
|09A0|4 (5,0)|74|87,93|83|0,354 (0,475)|3335|120|1,5 (16)|1,9|128|
|12A0|5,5 (7,5)|54|63,33|60|0,492 (0,666)|3336|120|1,5 (16)|2,5|127|
|15A5|7,5 (10)|38|46,05|43|0,677 (0,894)|3337|120|1,5 (16)|3,3|132|
|23A0|11 (15)|27|32,99|31|0,945 (1,267)|3338|120|1,5 (16)|5,2|130|
|31A0|15 (20)|19|24,02|22|1,297 (1,739)|3339|120|1,5 (16)|6,7|129|
|37A0|18,5 (25)|16|19,36|18|1,610 (2,158)|3340|120|1,5 (16)|8,3|132|
|43A0|22 (30)|16|18,00|17|1,923 (2,578)|3357|120|1,5 (16)|10,1|128|

_1) L’ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante._

**Tableau 63: Variateurs de fréquence iC2-Micro- Réseau : 3x200-240 V CA, cycle d’utilisation 10 %**

|**Dimensi**<br>**onneme**<br>**nt**<br>**puissanc**<br>**e**|**Pm (HO)**|**Rmin**|**Rbr. nom**|**Rrec**|**Pbr moy**|**Code**<br>**produit**|**Période**|**Section de**<br>**câble**<sup>(1)</sup>|**Relais**<br>**thermiqu**<br>**e**|**Couple de**<br>**freinage**<br>**max. avec**<br>**résistance**|
|---|---|---|---|---|---|---|---|---|---|---|
|**Triphasé**<br>**200-240**<br>**V**|**[kW**<br>**(HP)]**|**[Ω]**|**[Ω]**|**[Ω]**|**[kW (HP)]**|**175Uxxxx**|**[s]**|**[mm**<sup>**2**</sup>**(AWG)]**|**[A]**|**[%]**|
|07A8|1,5 (2,0)|53|62,70|59|0,128 (0,172)|3026|120|1,5 (16)|1,6|143|
|11A0|2,2 (3,0)|35|42,06|39|0,190 (0,225)|3031|120|1,5 (16)|1,9|140|
|15A2|3,7 (5,0)|20|24,47|23|0,327 (0,439)|3326|120|1,5 (16)|3,5|145|
|24A2|5,5 (7,5)|14|17,28|16|0,463 (0,621)|3327|120|1,5 (16)|5,3|144|

<span id="page-101"></span>

**Tableau 63: Variateurs de fréquence iC2-Micro- Réseau : 3x200-240 V CA, cycle d’utilisation 10 %** (suite)

|**Dimensi**<br>**onneme**<br>**nt**<br>**puissanc**<br>**e**|**Pm (HO)**|**Rmin**|**Rbr. nom**|**Rrec**|**Pbr moy**|**Code**<br>**produit**|**Période**|**Section de**<br>**câble**<sup>(1)</sup>|**Relais**<br>**thermiqu**<br>**e**|**Couple de**<br>**freinage**<br>**max. avec**<br>**résistance**|
|---|---|---|---|---|---|---|---|---|---|---|
|**Triphasé**<br>**200-240**<br>**V**|**[kW**<br>**(HP)]**|**[Ω]**|**[Ω]**|**[Ω]**|**[kW (HP)]**|**175Uxxxx**|**[s]**|**[mm**<sup>**2**</sup>**(AWG)]**|**[A]**|**[%]**|
|31A0|7,5 (10)|9|12,56|11|0,636 (0,853)|3328|120|1,5 (16)|6,8|145|
|46A2|11 (15)|7|8,49|8|0,942 (1,263)|3329|120|2,5 (14)|10,5|141|
|_1) L’ensemble_|_du câblage doi_|_t être confo_|_rme aux réglem_|_entations_|_nationales et locales en_|_matière de sections_|_de câble et de t_|_empérature ambiante._|||

### 8.3.3 Commande de résistances de freinage 40 %

**Tableau 64: Variateurs de fréquence iC2-Micro - Réseau : 3x380-480 V CA, cycle d’utilisation de 40 %**

|**Dimensi**<br>**onneme**<br>**nt**<br>**puissanc**<br>**e**|**Pm (HO)**|**Rmin**|**Rbr. nom**|**Rrec**|**Pbr moy**|**Code**<br>**produit**|**Période**|**Section de**<br>**câble**<br>**(1)**|**Relais**<br>**thermiqu**<br>**e**|**Couple de**<br>**freinage**<br>**max. avec**<br>**résistance**|
|---|---|---|---|---|---|---|---|---|---|---|
|**Triphasé**<br>**380-480**<br>**V (T4)**|**[kW**<br>**(HP)]**|**[Ω]**|**[Ω]**|**[Ω]**|**[kW (HP)]**|**175Uxxxx**|**[s]**|**[mm**<sup>**2**</sup>**(AWG)]**|**[A]**|**[%]**|
|05A3|2,2 (3,0)|139|163,95|155|0,807 (1,082)|3312|120|1,5 (16)|2,1|131|
|07A2|3 (4,0)|100|118,86|112|1,113 (1,491)|3313|120|1,5 (16)|2,7|131|
|09A0|4 (5,0)|74|87,93|83|1,504 (2,016)|3314|120|1,5 (16)|3,7|128|
|12A0|5,5 (7,5)|54|63,33|60|2,088 (2,799)|3315|120|1,5 (16)|5|127|
|15A5|7,5 (10)|38|46,05|43|2,872 (3,850)|3316|120|1,5 (16)|7,1|132|
|23A0|11 (15)|27|32,99|31|4,226 (5,665)|3236|120|2,5 (14)|11,5|130|
|31A0|15 (20)|19|24,02|22|5,804 (7,780)|3237|120|2,5 (14)|14,7|129|
|37A0|18,5 (25)|16|19,36|18|7,201 (9,653)|3238|120|4 (12)|19|132|
|43A0|22 (30)|16|18,00|17|8,604 (11,534)|3203|120|4 (12)|23|128|

_1) L’ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante._

<span id="page-102"></span>

**Tableau 65: Variateurs de fréquence iC2-Micro- Réseau : 3x200-240 V CA, cycle d’utilisation 40 %**

|**Dimensi**<br>**onneme**<br>**nt**<br>**puissanc**<br>**e**|**Pm (HO)**|**Rmin**|**Rbr. nom**|**Rrec**|**Pbr moy**|**Code**<br>**produit**|**Période**|**Section de**<br>**câble**<sup>(1)</sup>|**Relais**<br>**thermiqu**<br>**e**|**Couple de**<br>**freinage**<br>**max. avec**<br>**résistance**|
|---|---|---|---|---|---|---|---|---|---|---|
|**Triphasé**<br>**200-240**<br>**V**|**[kW**<br>**(HP)]**|**[Ω]**|**[Ω]**|**[Ω]**|**[kW (HP)]**|**175Uxxxx**|**[s]**|**[mm**<sup>**2**</sup>**(AWG)]**|**[A]**|**[%]**|
|07A8|1,5 (2,0)|53|62,70|59|0,541 (0,725)|3302|120|1,5 (16)|2,7|143|
|11A0|2,2 (3,0)|35|42,06|39|0,807 (1,082)|3303|120|1,5 (16)|4,2|140|
|15A2|3,7 (5,0)|20|24,47|23|1,386 (1,859)|3305|120|1,5 (16)|6,8|145|
|24A2|5,5 (7,5)|14|17,28|16|2,070 (2,776)|3306|120|1,5 (16)|10,4|144|
|31A0|7,5 (10)|9|12,56|11|2,847 (3,818)|3307|120|2,5 (14)|14,7|145|
|46A2|11 (15)|7|8,49|8|4,215 (5,652)|3176|120|4 (12)|23|141|

_1) L’ensemble du câblage doit être conforme aux réglementations nationales et locales en matière de sections de câble et de température ambiante._

<span id="page-103"></span>

<span id="page-104"></span>

![](_img/p0104-00.png){width=681px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.

M00352

*130R1239*
