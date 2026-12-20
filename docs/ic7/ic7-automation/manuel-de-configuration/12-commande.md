# 12 Commande

## 12.1 Sélection du variateur de fréquence

##### Conditions préalables:

**Lors de la sélection d’un variateur de fréquence, les conditions de charge de l’application doivent toujours être prises en compte en premier. La sélection de la valeur nominale optimale nécessite des connaissances sur le profil de charge du système, par exemple le courant du moteur et la puissance, les caractéristiques de charge de l’application et les conditions de fonctionnement. Pour plus d’informations sur les profils de charge, voir** <u>5.6.1 Vue d’ensemble du profil de charge</u> **<u>.</u>**

Lors de la sélection d’un variateur de fréquence, suivre les étapes ci-dessous pour s’assurer que le variateur répond aux exigences de l’installation et de l’application.

**1.** Sélectionner un module de puissance et un matériel électrique qui correspondent aux exigences de l’installation et de l’application.

**2.** Sélectionner les options de commande, les extensions fonctionnelles, les interfaces de communication et les panneaux de commande.

**3.** Sélectionner l’application logicielle et les fonctions et/ou fonctionnalités supplémentaires, si nécessaire.

Il est également possible de sélectionner des filtres et des options de freinage, des accessoires et des services Danfoss [DrivePro®. Pour plus d’informations, consulter le site de commande à l’adresse https://www.danfoss.com.](https://www.danfoss.com)

## 12.2 Code du modèle

### 12.2.1 Vue d’ensemble

La configuration du variateur est reflétée dans le code du modèle. Le code du modèle peut être utilisé pour identifier la configuration spécifique du variateur et ses caractéristiques intégrées.

Un code du modèle peut ressembler à l’exemple suivant :

**iC7-60FA3N05-43A0E20F1+ACBC+ALDC+BAPR+BDBA+BEF1+BF20+CAC0+CBR0+CCT0+DAAU+DD11+EA000001**

Le code du modèle dans l’exemple contient les éléments suivants :

**Tableau 85: Exemple de code du modèle final**

|**Code du modèle**|**Fonction**|
|---|---|
|iC7-60|Groupe de produits : iC7-60|
|FA|Catégorie de produits : Var. fréq., refroid. air|
|3N|Type de produit : 3~ (alimentation triphasée)|
|05|Tension réseau : 380-500 V CA|
|43A0|Courant nominal : 43 A|
|E20|Classe de protection : IP20/UL type ouvert|
|F1|Catégorie CEM : Catégories C1 et C2 (filtre CEM intégré)|
|+ACBC|Hacheur de freinage intégré|
|+ALDC|Bornes CC|
|+BAPR|Interface comm., X1/X2 : Carte de commande avec PROFINET RT OS7PR|
|+BDBA|E/S standard : 4xDI, 2xDI/O, 2xAI, 1xAO, 2xRO|
|+BEF1|Safe Torque Off, non évolutif|

<span id="page-177"></span>

**Tableau 85: Exemple de code du modèle final - (suite)**

|**Code du modèle**|**Fonction**|
|---|---|
|+BF20|Control Panel 2.8 OPX20|
|+CAC0|General Purpose I/O OC7C0 à l’emplacement A|
|+CBR0|Relay Option OC7R0 à l’emplacement B|
|+CCT0|Temperature Measurement OC7T0 à l’emplacement C|
|+DAAU|iC7-Automation|
|+DD11|Application Motion ajoutée à l’application logicielle|

Le code du modèle se compose d’une section obligatoire qui décrit le matériel électrique de base (22 caractères), et d’une section qui indique d’autres catégories de fonctionnalités (identifiée comme « code plus »). Les sélections dans la partie obligatoire du code du modèle ont des positions fixes.

**Tableau 86: Éléments obligatoires dans le code du modèle**

|**Position**|**Exemple**|**Fonction**|
|---|---|---|
|1-6|iC7-60|Groupe de produits|
|7-8|FA|Catégorie de produits|
|9-10|3N|Type de produit|
|11-12|05|Tension réseau|
|14-17|43A0|Courant nominal|
|18-20|E20|Classe de protection|
|21-22|F1|Catégorie CEM|

D’autres sélections sont indiquées sous forme de chaînes de caractères fixes avec un signe plus (+) comme séparateur entre chaque chaîne spécifique à une fonctionnalité. Les deux premiers caractères après le signe plus indiquent le groupe de fonctionnalités, et les caractères restants indiquent la sélection. Une fois configurés, les codes sont classés par ordre alphabétique. Une sélection standard est définie pour les produits et indiquée dans ce guide en **gras** , mais n’est pas indiquée dans le code du modèle. Ce n’est que si une autre sélection est effectuée qu’elle s’affiche dans le code du modèle.

Les groupes de catégories de caractéristiques sont présentés dans le <u>Tableau 87.</u>

**Tableau 87: Groupes de codes plus dans le code du modèle**

|**Groupe de code plus**|**Description**|
|---|---|
|+Axxx|Fonctionnalités de matériel électrique en option|
|+Bxxx|Matériel de commande|
|+Cxxx|Options de commande|
|+Dxxx|Application logicielle et fonctionnalités supplémentaires|
|+Exxx|Réglages personnalisés (pour référence uniquement)|

Pour plus d’informations sur les dépendances générales dans les groupes de code plus de code du modèle, consulter les sections dédiées à chaque groupe de code plus. Dans les sections décrivant chacun des groupes de codes plus, les symboles suivants sont utilisés pour indiquer la disponibilité :

- **X** indique une sélection standard.

- **O** indique une sélection en option.

<span id="page-178"></span>

- Un tiret ( **–** ) indique que la sélection n’est pas disponible.

Les dépendances ne sont pas décrites en détail, mais le configurateur sur <u>[www.danfoss.com](https://www.danfoss.com)</u> prend en charge les sélections correctes pour les variateurs de fréquence.

### 12.2.2 Matériel électrique

Lors de la commande d’un variateur, une sélection doit être effectuée pour chacun des éléments obligatoires. Les sélections disponibles sont indiquées pour chaque châssis dans le Tableau 88, le Tableau 89 et le Tableau 90.

**Tableau 88: Éléments de matériel électrique obligatoires pour les variateurs IP20/UL type ouvert (FA02-FA12)**

|**Élément**|**Code**|**Description**|**FA02-FA05**|**FA06-FA08**|**FA09-FA12**|
|---|---|---|---|---|---|
|Groupe de produits|iC7-60|iC7-60|X|X|X|
|Catégorie de pro-<br>duits|FA|Variateur de fré-<br>quence, refroidi par<br>air|X|X|X|
|Type de produit|3N|3~ (triphasé)|X|X|X|
|Tension réseau<sup>(1)(1)</sup>|05|380-500 V CA|X|X|X|
|Courant nominal<sup>(1)</sup>|01A3-1260|Puissance nominale|Voir8.2.2<br>Valeurs|nominales pour les variat|eurs de fréquence avec|
|||du variateur en am-<br>pères.|une tension d’ali|mentation de 380-500 V<br>.||
|Classe de protection|E20|IP20/UL type ouvert|X|X|X|
|Catégorie CEM<sup>(2)(2)</sup>|F1|Catégories C1 et C2|X|X|–|
||F2|Catégorie C2|X|X|X|
||F3|Catégorie C3|X|X|X|

_1) Les codes de tension réseau et de courant nominal forment le code produit utilisé pour identifier un châssis, par exemple, sur l’étiquette du produit et dans les spécifications techniques de ce guide._

_2) Pour plus d’informations sur le niveau de conformité et les longueurs de câble recommandées, voir 8.10.1 Niveaux de conformité CEM._

**Tableau 89: Éléments de matériel électrique obligatoires pour les variateurs IP21/UL type 1 (FK06-FK12)**

|**Élément**|**Code**|**Description**|**FK06-FK08**|**FK09-FK12**|
|---|---|---|---|---|
|Groupe de produits|iC7-60|iC7-60|X|X|
|Catégorie de produits|FA|Variateur de fréquence,<br>refroidi par air|X|X|
|Type de produit|3N|3~ (triphasé)|X|X|
|Tension réseau<sup>(1)(1)</sup>|05|380-500 V CA|X|X|
|Courant nominal<sup>(1)</sup>|01A3-1260|Puissance nominale du<br>variateur en ampères.|Voir8.2.2<br>Valeurs no<br>de fréquence avec u<br>380-500 V<br>.|minales pour les variateurs<br>ne tension d’alimentation de|
|Classe de protection|E21|IP21/UL type 1|X|X|
|Catégorie CEM<sup>(2)(2)</sup>|F1|Catégories C1 et C2|X|–|
||F2|Catégorie C2|X|X|
||F3|Catégorie C3|X|X|

_1) Les codes de tension réseau et de courant nominal forment le code produit utilisé pour identifier un châssis, par exemple, sur l’étiquette du produit et dans les spécifications techniques de ce guide._

_2) Pour plus d’informations sur le niveau de conformité et les longueurs de câble recommandées, voir 8.10.1 Niveaux de conformité CEM._

<span id="page-179"></span>

**Tableau 90: Éléments de matériel électrique obligatoires pour les variateurs IP54/IP55/UL type 12 (FB09-FB12)**

|**Élément**|**Code**|**Description**|**FB09-FB12**|
|---|---|---|---|
|Groupe de produits|iC7-60|iC7-60|X|
|Catégorie de produits|FA|Variateur de fréquence, refroidi<br>par air|X|
|Type de produit|3N|3~ (triphasé)|X|
|Tension réseau<sup>(1)(1)</sup>|05|380-500 V CA|X|
|Courant nominal<sup>(1)</sup>|01A3-1260|Puissance nominale du varia-<br>teur en ampères.|Voir8.2.2<br>Valeurs nominales<br>pour les variateurs de fréquence<br>avec une tension d’alimentation<br>de 380-500 V<br>.|
|Classe de protection|E54|IP54/UL type 12|X|
|Catégorie CEM<sup>(2)(2)</sup>|F1|Catégories C1 et C2|–|
||F2|Catégorie C2|X|
||F3|Catégorie C3|X|

_1) Les codes de tension réseau et de courant nominal forment le code produit utilisé pour identifier un châssis, par exemple, sur l’étiquette du produit et dans les spécifications techniques de ce guide._

_2) Pour plus d’informations sur le niveau de conformité et les longueurs de câble recommandées, voir 8.10.1 Niveaux de conformité CEM._

### 12.2.3 Matériel électrique en option (+Axxx)

Des fonctionnalités matérielles supplémentaires peuvent être sélectionnées comme indiqué dans le Tableau 91, le Tableau 92 et le <u>Tableau 93. Si aucune sélection n’est effectuée lors de la commande d’un variateur, la sélection standard (affichée en gras) est appliquée.</u>

**Tableau 91: Composants de matériel électrique en option (catégorie +Axxx) pour variateurs IP20/UL type ouvert (FA02-FA12)**

|**Fonction**|**Code du**<br>**modèle**|**Description de la sélection**|**FA02-FA05**|**FA06-FA08**|**FA09-FA12**|
|---|---|---|---|---|---|
|Hacheur de freinage intégré|**+ACXX**|Aucun|–|X|X|
||+ACBC|Oui<sup>(1)(1)</sup>|X|O|O<sup>(2)(2)</sup>|
|Protection environnement|**+AGXX**|Aucun|X|X|–|
|supp.|+AGCX|Cartes tropicalisées|O|O|X|
|Dispositif d’alimentation réseau|**+AJXX**|Aucun|X|X|X|
||+AJFX|Fusibles CA|–|–|O|
|Bornes CC|**+ALXX**|Aucun|–|X|X|
||+ALDC|Oui|X|O|O<sup>(2)</sup>|
|Panneau d’accès au radiateur|**+APXX**|Aucun|X|X|X|
||+APHS|Oui|–|–|O|

_1) Non applicable au modèle 05-385A._

_2) Les bornes CC et le hacheur de freinage ne peuvent pas être combinés. Les bornes CC ne sont pas disponibles sur les châssis FA11 et FA12._

**Tableau 92: Composants de matériel électrique en option (catégorie +Axxx) pour variateurs IP21/UL type 1 (FK06-FK12)**

|**Fonction**|**Code du modèle**|**Description de la sélection**|**FK06-FK08**|**FK09-FK12**|
|---|---|---|---|---|
|Hacheur de freinage intégré|**+ACXX**|Aucun|X|X|
||+ACBC|Oui<sup>(1)(1)</sup>|O<sup>(2)(2)</sup>|O<sup>(3)(3)</sup>|

![](_img/p0179-13.png){width=703px}

<span id="page-180"></span>

**Tableau 92: Composants de matériel électrique en option (catégorie +Axxx) pour variateurs IP21/UL type 1 (FK06-FK12) - (suite)**

|**Fonction**|**Code du modèle**|**Description de la sélection**|**FK06-FK08**|**FK09-FK12**|
|---|---|---|---|---|
|Protection environnement supp.|**+AGXX**|Aucun|X|–|
||+AGCX|Cartes tropicalisées|O|X|
|Disp. protect. contre l’hum.|**+AHXX**|Aucun|X|X|
||+AHHS|Résistance de réchauffage|–|O|
|Filtre de mode commun intégré|**+AIXX**|Aucun|X|X|
||+AIC1|Oui|–|X<sup>(4)(4)</sup>|
|Dispositif d’alimentation réseau|**+AJXX**|Aucun|X|–|
||+AJFX|Fusibles CA|O|X|
||+AJXD|Interrupteur d’alimentation|O<sup>(2)</sup>|–|
||+AJFD|Fusibles CA et inter. aliment.|O<sup>(2)</sup>|O|
|Bornes CC|**+ALXX**|Aucun|X|X|
||+ALDC|Oui|O<sup>(2)</sup>|O<sup>(3)</sup>|
|Protection contre les contacts|**+AMXX**|Aucun|X|X|
||+AMMX|Oui|–|O|
|Panneau d’accès au radiateur|**+APXX**|Aucun|X|X|
||+APHS|Oui|–|O|

_1) Non applicable au modèle 05-385A._

_2) Le hacheur de freinage intégré et les bornes CC ne peuvent pas être combinés avec le dispositif d’entrée réseau (interrupteur d’alimentation ou fusibles CA et interrupteur d’alimentation)._

_3) Les bornes CC et le hacheur de freinage ne peuvent pas être combinés. Les bornes CC et le frein ne sont pas disponibles sur les châssis FK09a et FK10a. Les bornes CC ne sont pas disponibles sur les châssis FK11 et FK12._

_4) S’applique uniquement aux modèles FK09c et FK10c._

**Tableau 93: Composants de matériel électrique en option (catégorie +Axxx) pour variateurs IP54/IP55/UL type 12 (FB09-FB12)**

|**Fonction**|**Code du modèle**|**Description de la sélection**|**FB09-FB12**|
|---|---|---|---|
|Hacheur de freinage intégré|**+ACXX**|Aucun|X|
||+ACBC|Oui<sup>(1)(3)</sup>|O<sup>(2)(3)</sup>|
|Protection environnement supp.|**+AGXX**|Aucun|–|
||+AGCX|Cartes tropicalisées|X|
|Disp. protect. contre l’hum.|**+AHXX**|Aucun|X|
||+AHHS|Résistance de réchauffage|O|
|Filtre de mode commun intégré|**+AIXX**|Aucun|X|
||+AIC1|Oui|X<sup>(3)(3)</sup>|
|Dispositif d’alimentation réseau|**+AJXX**|Aucun|X|
||+AJFX|Fusibles CA|O|
||+AJXD|Interrupteur d’alimentation|–|
||+AJFD|Fusibles CA et inter. aliment.|O|
|Bornes CC|**+ALXX**|Aucun|X|
||+ALDC|Oui|O<sup>(3)</sup>|

<span id="page-181"></span>

**Tableau 93: Composants de matériel électrique en option (catégorie +Axxx) pour variateurs IP54/IP55/UL type 12 (FB09-FB12) - (suite)**

|**Fonction**|**Code du modèle**|**Description de la sélection**|**FB09-FB12**|
|---|---|---|---|
|Protection contre les contacts|**+AMXX**|Aucun|X|
||+AMMX|Oui|O|
|Panneau d’accès au radiateur|**+APXX**|Aucun|X|
||+APHS|Oui|O|

_1) Non applicable au modèle 05-385A._

_2) Les bornes CC et le hacheur de freinage ne peuvent pas être combinés. Les bornes CC et le frein ne sont pas disponibles sur les châssis FB09a et FB10a. Les bornes CC ne sont pas disponibles sur les châssis FB11 et FB12._

_3) S’applique uniquement aux modèles FB09c et FB10c._

### 12.2.4 Caractéristiques de la carte de commande (+Bxxx)

Les sélections disponibles pour les fonctionnalités de la carte de commande sont répertoriées au <u>Tableau 94. Si aucune sélection</u> n’est effectuée, la configuration standard (en gras) est appliquée. Le type de carte de commande (code +BAxx) et le type de sécurité fonctionnelle (code +BExx) doivent toujours être sélectionnés.

**Tableau 94: Caractéristiques de la carte de commande dans le code du modèle**

|**Fonction**|**Code du modèle**|**Description de la sélection**|
|---|---|---|
|Interface communication, X1/X2|+BAMT|Modbus TCP OS7MT|
||+BAPR|PROFINET RT OS7PR|
||+BAIP|EtherNet/IP OS7IP|
||+BAEC|EtherCAT OS7EC|
|Interface communication, X0|**+BBEL**|Port Ethernet, sans protocole|
||+BBUC|OPC UA OS7UC|
|E/S standard|**+BDXX**|**Aucun**|
||+BDBA|E/S de base (4 x DI, 2 x DI/DO combinées, 2 x AI, 1 x<br>AO, 2 x relais)|
|Sécurité fonctionnelle|+BEF1|Safe Torque Off – Non évolutif|
||+BEF2|STO, SS1-t, bus de terrain<sup>(1)</sup>|
|Panneau de commande|**+BF00**<sup>(2)</sup>|**Blind Panel OPX00**|
||+BF20|Control Panel 2.8 OPX20|

_1) Les variateurs de fréquence iC7-Automation prennent en charge PROFIsafe. D’autres bus de terrain seront pris en charge dans les prochaines versions._

_2) Non disponible pour Fx09-Fx12._

### 12.2.5 Options d’extension fonctionnelle (+Cxxx)

Pour obtenir des conseils sur les emplacements d’option, voir <u>Tableau 95.</u>

Le code final de la sélection dépend de l’emplacement où l’option est installée. Par exemple, lors de l’installation de l’option General Purpose I/O OC7C0 à l’emplacement B, le code est +CBC0.

<span id="page-182"></span>

**Tableau 95: Codes du modèle d’extension fonctionnelle**

|**Code du modèl**|**e**||||**Fonction**|
|---|---|---|---|---|---|
|**Emplacement**|**Emplacement**|**Emplacement**|**Emplacement**|**Emplacement**||
|**A**|**B**|**C**|**D**|**E**||
|–|**+CBXX**|–|–|–|Aucun – Non évolutif<sup>(1)</sup>|
|**+CAXO**|+CBX0|**+CCX0**|**+CDX0**|**+CEX0**|Aucun|
|+CAC0|+CBC0|+CCC0|+CDC0|+CEC0|General Purpose I/O OC7C0|
|+CAR0|+CBR0|+CCR0|+CDR0|+CER0|Relay Option OC7R0|
|+CAM0|–|–|–|–|Encoder/Resolver Option OC7M0|
|+CAT0|+CBT0|+CCT0|+CDT0|+CET0|Temperature Measurement OC7T0|
|+CAD0|+CBD0|+CCD0|+CDD0|+CED0|Digital 230 V AC Input OC7D0|

_1) Si une seule option est requise pour les châssis FA02-FA05, sélectionner_ +CBXX _. Les désignations du châssis sont FA02a-FA05a._

### 12.2.6 Application logicielle et fonctionnalités supplémentaires (+Dxxx)

Les sélections disponibles pour l’application logicielle et les fonctionnalités supplémentaires sont répertoriées au Tableau 96. Si aucune sélection n’est effectuée lors de la commande d’un variateur, la sélection standard (affichée en gras) est appliquée.

**Tableau 96: Application logicielle et sélections de fonctions supplémentaires dans le code du modèle**

|**Fonction**|**Code du modèle**|**Description de la sélection**|
|---|---|---|
|Série de produits|+DAAU|iC7-Automation|
|Caractérist. supp. variateur 1|**+DD1X**|**Aucun**|
||+DD11|Motion|
|Vitesse élevée activée|**+DI6X**|Aucun|
||+DI61|Activé<sup>(1)</sup>|

_1) Uniquement avec un accord spécial en raison des restrictions de double usage._

### 12.2.7 Paramètres personnalisés (+Exxx)

Les sélections des paramètres personnalisés se basent généralement sur des paramètres qui ne peuvent pas être sélectionnés dans l’offre de produits standard. Ils sont affichés uniquement pour indiquer les variantes possibles.

**Tableau 97: Paramètres personnalisés dans le code du modèle**

|**Fonction**|**Code du modèle**|**Description de la sélection**|
|---|---|---|
|ID package personnalisation|**+EAXXXXXX**|Paramètres personnalisés du variateur indiqués par une valeur al-<br>phanumérique à 6 chiffres|
|ID logiciel produit|**+ECXX**|Dernière version publiée<sup>(1)</sup>|
|Documentation technique|+EGXX|Aucun<sup>(2)</sup>|
||**+EGIN**|**Guide d’installation inclus**|
|Étiquette spécifique au client|**+EJXX**|**Non**|
||+EJCL|Oui|

_1) Par défaut, les variateurs sont livrés avec la dernière version du logiciel (+ECXX). S’ils sont livrés avec une version différente, le code est différent et peut être lu dans les informations du code du modèle du variateur._

_2) Avec accord spécial uniquement._

<span id="page-183"></span>

## 12.3 Commande des filtres et options de freinage

### 12.3.1 Filtres harmoniques

#### 12.3.1.1 Directives de sélection des filtres harmoniques

L’Advanced Harmonic Filter OF7P2 doit être sélectionné de manière à correspondre au courant d’entrée nominal du variateur de fréquence.

Plusieurs variateurs de fréquence peuvent être connectés à un seul filtre. Dans ce cas, des fusibles d’entrée sont nécessaires pour le filtre et chaque variateur. Le fusible doit être sélectionné conformément aux directives de sélection des fusibles du variateur. Lors de l’installation d’un filtre harmonique avancé sur un variateur, les fusibles peuvent uniquement être déplacés de l’entrée du variateur vers l’entrée du filtre.

Danfoss recommande d’utiliser des filtres Danfoss avec des variateurs de fréquence iC7-Automation. Pour plus d’informations, voir la documentation du filtre.

#### 12.3.1.2 Advanced Harmonic Filter OF7P2, 380-415 V, alimentation 50 Hz

**Tableau 98: Terminologie utilisée dans le tableau de sélection de l’Advanced Harmonic Filter**

|**Terme**|**Description**|
|---|---|
|Code produit|Code produit du variateur de fréquence. Le code produit se compose du code de tension réseau et<br>du code de courant nominal du code du modèle.|
|Courant nominal d’entrée|Courant nominal d’entrée du variateur de fréquence en RMS et valeur fondamentale théorique de<br>la capacité de surcharge sélectionnée. La valeur RMS est la valeur effective des courants d’entrée, y<br>compris les harmoniques, au-dessus du courant fondamental ou de la fréquence du réseau. Le cou-<br>rant nominal d’entrée du variateur de fréquence correspond à la valeur fondamentale lorsqu’il est<br>combiné à un filtre harmonique avancé.|
|Nº de code|Numéro de code produit du filtre qui correspond aux conditions de fonctionnement du variateur<br>de fréquence. Les classes de protection sont IP20 et UL type ouvert. Un kit de mise à niveau IP21/UL<br>type 1 est disponible en option pour une meilleure protection. Le kit IP21/UL type 1 en option est<br>disponible en deux versions : avec et sans circuit intégré de déconnexion de condensateurs.|
|Châssis|Désignation du châssis du filtre. La désignation du châssis sert de référence lors de la sélection des<br>kits IP21/UL type 1 en option.|

**Tableau 99: Tableau de sélection pour Advanced Harmonic Filter OF7P2, 380-415 V, réseau 50 Hz**

|**Variateur de**|**fréquence**|||**Advanced H**|**armonic Filter O**|**F7P2**|||
|---|---|---|---|---|---|---|---|---|
|**Code pro-**<br>**duit**|**Surcharge**<br>**nominale**|**Courant d’en**<br>**380–440 V**|**trée nominal**|**Courant**<br>**nominal**|**IP20/UL type**|**ouvert**|||
|||**RMS [A]**|**Fondamen-**<br>**tal [A]**|**380-415 V**<br>**50 Hz [A]**|**THDi : 5 %**<br>**Châssis**|**Nº de code**|**THDi : 10 %**<br>**Châssis**|**Nº de code**|
|05-01A3|Tous|1,1|–|–|P2AX1i|132N6802|P2AX1i|132N6818|
|05-01A8|Tous|1,5|–|–|P2AX1i|132N6802|P2AX1i|132N6818|
|05-02A4|Tous|2,0|–|–|P2AX1i|132N6802|P2AX1i|132N6818|
|05-003A|Tous|2,6|–|–|P2AX1i|132N6802|P2AX1i|132N6818|
|05-004A|Tous|3,5|–|–|P2AX1i|132N6802|P2AX1i|132N6818|
|05-05A6|Tous|5,0|–|–|P2AX1i|132N6802|P2AX1i|132N6818|
|05-07A2|Tous|6,5|–|–|P2AX1i|132N6802|P2AX1i|132N6818|

<span id="page-184"></span>

**Tableau 99: Tableau de sélection pour Advanced Harmonic Filter OF7P2, 380-415 V, réseau 50 Hz - (suite)**

|**Variateur de**|**fréquence**|||**Advanced H**|**armonic Filter**|**OF7P2**|||
|---|---|---|---|---|---|---|---|---|
|**Code pro-**|**Surcharge**|**Courant d’en**|**trée nominal**|**Courant**|**IP20/UL type**|**ouvert**|||
|**duit**|**nominale**|**380–440 V**||**nominal**<br>|||||
|||**RMS [A]**|**Fondamen-**<br>|**380-415 V**<br>**50 Hz [A]**|**THDi : 5 %**||**THDi : 10 %**||
||||**tal [A]**||**Châssis**|**Nº de code**|**Châssis**|**Nº de code**|
|05-09A2|Tous|8,8|–|–|P2AX1i|132N6802|P2AX1i|132N6818|
|05-12A5|Tous|11,2|–|–|P2AX1i|132N6802|P2AX1i|132N6818|
|05-16A0|Tous|15,3|–|–|P2AX1e|132N6803|P2AX1e|132N6819|
|05-24A0|Tous|22,0|–|–|P2AX2e|132N6804|P2AX2i|132N6820|
|05-31A0|Tous|30,0|–|–|P2AX2e|132N6805|P2AX2i|132N6821|
|05-38A0|Tous|36,0|–|–|P2AX3i|132N6806|P2AX3i|132N6822|
|05-43A0|Tous|43,0|–|–|P2AX3i|132N6807|P2AX3i|132N6823|
|05-61A0|Tous|57,0|–|–|P2AX3i|132N6808|P2AX3i|132N6824|
|05-73A0|Tous|70,0|–|–|P2AX4i|132N6809|P2AX4i|132N6825|
|05-90A0|Tous|85,0|–|–|P2AX4e|132N6810|P2AX4e|132N6826|
|05-106A|Tous|103,0|–|–|P2AX5e|132N6811|P2AX5e|132N6827|
|05-147A|Tous|139,0|–|–|P2AX5e|132N6812|P2AX5e|132N6828|
|05-170A|Tous|167,0|–|–|P2AX6e|132N6813|P2AX6i|132N6829|
|05-206A|LO|198,0|–|–|P2AX6e|132N6814|P2AX6i|132N6831|
||HO1|164,0|–|–|P2AX6e|132N6813|P2AX6i|132N6829|
|05-245A|LO|236,0|–|–|P2AX7i|132N6815|P2AX7i|132N6832|
||HO1|198,0|–|–|P2AX6e|132N6814|P2AX6i|132N6831|
|05-302A|LO|291,0|–|–|P2AX7i|132N6816|P2AX7i|132N6833|
||HO1|236,0|–|–|P2AX7i|132N6815|P2AX7i|132N6832|
|05-385A|LO|371,0|–|–|P2AX8e|132N9618|P2AX7i|132N9620|
||HO1|291,0|–|–|P2AX7i|132N6816|P2AX7i|132N6833|
|05-395A|LO|380,0|–|–|P2AX8e|132N9618|P2AX7i|132N9620|
||HO1|291,0|–|–|P2AX7i|132N6816|P2AX7i|132N6833|
|05-480A|LO|462,0|–|–|P2AX8e|132N9619|P2AX8e|132N9621|
||HO1|371,0|–|–|P2AX8e|132N9618|P2AX7i|132N9620|
|05-588A|LO|566,0|–|–|P2AX7i|2 x<br>132N6816|P2AX7i|2 x<br>132N6833|
||HO1|462,0|–|–|P2AX8e|132N9619|P2AX8e|132N9621|
|05-685A|LO|633,0|–|–|P2AX8i|2 x<br>132N6817|P2AX7i|2 x<br>132N6834|
||HO1|566,0|–|–|P2AX7i|2 x<br>132N6816|P2AX7i|2 x<br>132N6833|

<span id="page-185"></span>

**Tableau 99: Tableau de sélection pour Advanced Harmonic Filter OF7P2, 380-415 V, réseau 50 Hz - (suite)**

|**Variateur de**|**fréquence**|||**Advanced H**|**armonic Filter O**|**F7P2**|||
|---|---|---|---|---|---|---|---|---|
|**Code pro-**<br>**duit**|**Surcharge**<br>**nominale**|**Courant d’en**<br>**380–440 V**|**trée nominal**|**Courant**<br>**nominal**<br>|**IP20/UL type**|**ouvert**|||
|||**RMS [A]**|**Fondamen-**<br>**tal [A]**|**380-415 V**<br>**50 Hz [A]**|**THDi : 5 %**<br>**Châssis**|**Nº de code**|**THDi : 10 %**<br>**Châssis**|**Nº de code**|
|05-736A|LO|709,0|–|–|P2AX8e|2 x<br>132N9618|P2AX7i|2 x<br>132N9620|
||HO1|633,0|–|–|P2AX8i|2 x<br>132N6817|P2AX7i|2 x<br>132N6834|
|05-799A|LO|769,0|–|–|P2AX8e|2 x<br>132N9618|P2AX7i|2 x<br>132N9620|
||HO1|669,0|–|–|P2AX8e|2 x<br>132N9618|P2AX7i|2 x<br>132N9620|
|05-893A|LO|860,0|–|–|P2AX8e|2 x<br>132N9619|P2AX8e|2 x<br>132N9621|
||HO1|769,0|–|–|P2AX8e|2 x<br>132N9618|P2AX7i|2 x<br>132N9620|
|05-1 000|LO|963,0|–|–|P2AX8e|2 x<br>132N9619|P2AX8e|2 x<br>132N9621|
||HO1|847,0|–|–|P2AX8e|2 x<br>132N9619|P2AX8e|2 x<br>132N9621|
|05-1 120|LO|1 078,0|–|–|P2AX8e|3 x<br>132N9618|P2AX7i|3 x<br>132N9620|
||HO1|963,0|–|–|P2AX8e|2 x<br>132N9619|P2AX8e|2 x<br>132N9621|
|05-1 260|LO|1200,0|–|–|P2AX8e|3 x<br>132N9619|P2AX8e|3 x<br>132N9621|
||HO1|1 059,0|–|–|P2AX8e|3 x<br>132N9618|P2AX7i|3 x<br>132N9620|

#### 12.3.1.3 Advanced Harmonic Filter OF7P2, 380-415 V, alimentation 60 Hz

**Tableau 100: Terminologie utilisée dans le tableau de sélection de l’Advanced Harmonic Filter**

|**Terme**|**Description**|
|---|---|
|Code produit|Code produit du variateur de fréquence. Le code produit se compose du code de tension réseau et<br>du code de courant nominal du code du modèle.|
|Courant nominal d’entrée|Courant nominal d’entrée du variateur de fréquence en RMS et valeur fondamentale théorique de<br>la capacité de surcharge sélectionnée. La valeur RMS est la valeur effective des courants d’entrée, y<br>compris les harmoniques, au-dessus du courant fondamental ou de la fréquence du réseau. Le cou-<br>rant nominal d’entrée du variateur de fréquence correspond à la valeur fondamentale lorsqu’il est<br>combiné à un filtre harmonique avancé.|

<span id="page-186"></span>

**Tableau 100: Terminologie utilisée dans le tableau de sélection de l’Advanced Harmonic Filter - (suite)**

|**Terme**|**Description**|
|---|---|
|Nº de code|Numéro de code produit du filtre qui correspond aux conditions de fonctionnement du variateur|
||de fréquence. Les classes de protection sont IP20 et UL type ouvert. Un kit de mise à niveau IP21/UL<br>type 1 est disponible en option pour une meilleure protection. Le kit IP21/UL type 1 en option est<br>disponible en deux versions : avec et sans circuit intégré de déconnexion de condensateurs.|
|Châssis|Désignation du châssis du filtre. La désignation du châssis sert de référence lors de la sélection des|
||kits IP21/UL type 1 en option.|

**Tableau 101: Tableau de sélection pour Advanced Harmonic Filter OF7P2, 380-415 V, alimentation 60 Hz**

|**Variateur de**<br>**Code pro-**<br>**duit**|**fréquence**<br>**Surcharge**<br>**nominale**|**Courant d’en**<br>**380-440 V**|**trée nominal**|**Courant**<br>**nominal**<br>|**Advanced H**<br>**IP20/UL type**|**armonic Filter O**<br>**ouvert**|**F7P2**||
|---|---|---|---|---|---|---|---|---|
|||**RMS [A]**|**Fondamen-**<br>**tal [A]**|**380-415 V**<br>**60 Hz [A]**|**THDi : 5 %**<br>**Châssis**|**Nº de code**|**THDi : 10 %**<br>**Châssis**|**Nº de code**|
|05-01A3|Tous|1,1|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-01A8|Tous|1,5|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-02A4|Tous|2,0|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-003A|Tous|2,6|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-004A|Tous|3,5|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-05A6|Tous|5,0|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-07A2|Tous|6,5|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-09A2|Tous|8,8|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-12A5|Tous|11,2|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-16A0|Tous|15,3|–|–|P2AX1e|132N6492|P2AX1e|132N6786|
|05-24A0|Tous|22,0|–|–|P2AX2e|132N6496|P2AX2i|132N6787|
|05-31A0|Tous|30,0|–|–|P2AX2e|132N6497|P2AX2i|132N6788|
|05-38A0|Tous|36,0|–|–|P2AX3i|132N6498|P2AX3i|132N6789|
|05-43A0|Tous|43,0|–|–|P2AX3i|132N6499|P2AX3i|132N6790|
|05-61A0|Tous|57,0|–|–|P2AX3i|132N6500|P2AX3i|132N6791|
|05-73A0|Tous|70,0|–|–|P2AX4i|132N6501|P2AX4i|132N6792|
|05-90A0|Tous|85,0|–|–|P2AX4e|132N6502|P2AX4e|132N6793|
|05-106A|Tous|103,0|–|–|P2AX5e|132N6503|P2AX5e|132N6794|
|05-147A|Tous|139,0|–|–|P2AX5e|132N6506|P2AX5e|132N6795|
|05-170A|Tous|167,0|–|–|P2AX6e|132N6510|P2AX6i|132N6796|
|05-206A|LO|198,0|–|–|P2AX7i|132N6511|P2AX6i|132N6798|
||HO1|164,0|–|–|P2AX6e|132N6510|P2AX6i|132N6796|
|05-245A|LO|236,0|–|–|P2AX7i|132N6512|P2AX7i|132N6799|
||HO1|198,0|–|–|P2AX7i|132N6511|P2AX6i|132N6798|

<span id="page-187"></span>

|**Variateur de**<br>**Code pro-**<br>**duit**|**fréquence**<br>**Surcharge**<br>**nominale**|**Courant d’en**<br>**380-440 V**|**trée nominal**|**Courant**<br>**nominal**|**Advanced H**<br>**IP20/UL type**|**armonic Filter O**<br>**ouvert**|**F7P2**||
|---|---|---|---|---|---|---|---|---|
|||**RMS [A]**|**Fondamen-**<br>|**380-415 V**<br>**60 Hz [A]**|**THDi : 5 %**||**THDi : 10 %**||
||||**tal [A]**||**Châssis**|**Nº de code**|**Châssis**|**Nº de code**|
|05-302A|LO|291,0|–|–|P2AX8i|132N6513|P2AX7i|132N6800|
||HO1|236,0|–|–|P2AX7i|132N6512|P2AX7i|132N6799|
|05-385A|LO|371,0|–|–|P2AX8e|132N6514|P2AX7e|132N6801|
||HO1|291,0|–|–|P2AX8i|132N6513|P2AX7i|132N6800|
|05-395A|LO|380,0|–|–|P2AX8e|132N6514|P2AX7e|132N6801|
||HO1|291,0|–|–|P2AX8i|132N6513|P2AX7i|132N6800|
|05-480A|LO|462,0|–|–|P2AX8e|132N9615|P2AX8e|132N9617|
||HO1|371,0|–|–|P2AX8e|132N6514|P2AX7e|132N6801|
|05-588A|LO|566,0|–|–|P2AX8i|2 x<br>132N6513|P2AX7i|2 x<br>132N6800|
||HO1|462,0|–|–|P2AX8e|132N9615|P2AX8e|132N9617|
|05-685A|LO|633,0|–|–|P2AX8e|2 x<br>132N6514|P2AX7e|2 x<br>132N6801|
||HO1|566,0|–|–|P2AX8i|2 x<br>132N6513|P2AX7i|2 x<br>132N6800|
|05-736A|LO|709,0|–|–|P2AX8e|2 x<br>132N6514|P2AX7e|2 x<br>132N6801|
||HO1|633,0|–|–|P2AX8e|2 x<br>132N6514|P2AX7e|2 x<br>132N6801|
|05-799A|LO|769,0|–|–|P2AX8e|2 x<br>132N9614|P2AX7e|2 x<br>132N9616|
||HO1|669,0|–|–|P2AX8e|2 x<br>132N9614|P2AX7e|2 x<br>132N9616|
|05-893A|LO|860,0|–|–|P2AX8e|2 x<br>132N9615|P2AX8e|2 x<br>132N9617|
||HO1|769,0|–|–|P2AX8e|2 x<br>132N9614|P2AX7e|2 x<br>132N9616|
|05-1 000|LO|963,0|–|–|P2AX8e|2 x<br>132N9615|P2AX8e|2 x<br>132N9617|
||HO1|847,0|–|–|P2AX8e|2 x<br>132N9615|P2AX8e|2 x<br>132N9617|
|05-1 120|LO|1 078,0|–|–|P2AX8e|3 x<br>132N9614|P2AX7e|3 x<br>132N9616|
||HO1|963,0|–|–|P2AX8e|2 x<br>132N9615|P2AX8e|2 x<br>132N9617|

<span id="page-188"></span>

|**Variateur de**|**fréquence**||||**Advanced H**|**armonic Filter O**|**F7P2**||
|---|---|---|---|---|---|---|---|---|
|**Code pro-**|**Surcharge**|**Courant d’en**|**trée nominal**|**Courant**|**IP20/UL type**|**ouvert**|||
|**duit**|**nominale**|**380-440 V**||**nominal**|||||
|||**RMS [A]**|**Fondamen-**<br>**tal [A]**|**380-415 V**<br>**60 Hz [A]**|**THDi : 5 %**<br>**Châssis**|**Nº de code**|**THDi : 10 %**<br>**Châssis**|**Nº de code**|
|05-1 260|LO|1200,0|–|–|P2AX8e|3 x|P2AX8e|3 x|
|||||||132N9615||132N9617|
||HO1|1 059,0|–|–|P2AX8e|3 x|P2AX7e|3 x|
|||||||132N9614||132N9616|

#### 12.3.1.4 Advanced Harmonic Filter OF7P2, 440-480 V, alimentation 60 Hz

**Tableau 102: Terminologie utilisée dans le tableau de sélection de l’Advanced Harmonic Filter**

|**Terme**|**Description**|
|---|---|
|Code produit|Code produit du variateur de fréquence. Le code produit se compose du code de tension réseau et<br>du code de courant nominal du code du modèle.|
|Courant nominal d’entrée|Courant nominal d’entrée du variateur de fréquence en RMS et valeur fondamentale théorique de<br>la capacité de surcharge sélectionnée. La valeur RMS est la valeur effective des courants d’entrée, y<br>compris les harmoniques, au-dessus du courant fondamental ou de la fréquence du réseau. Le cou-<br>rant nominal d’entrée du variateur de fréquence correspond à la valeur fondamentale lorsqu’il est<br>combiné à un filtre harmonique avancé.|
|Nº de code|Numéro de code produit du filtre qui correspond aux conditions de fonctionnement du variateur<br>de fréquence. Les classes de protection sont IP20 et UL type ouvert. Un kit de mise à niveau IP21/UL<br>type 1 est disponible en option pour une meilleure protection. Le kit IP21/UL type 1 en option est<br>disponible en deux versions : avec et sans circuit intégré de déconnexion de condensateurs.|
|Châssis|Désignation du châssis du filtre. La désignation du châssis sert de référence lors de la sélection des<br>kits IP21/UL type 1 en option.|

**Tableau 103: Tableau de sélection pour Advanced Harmonic Filter OF7P2, 440-480 V, alimentation 60 Hz**

|**Variateur de**|**fréquence**|||**Advanced H**|**armonic Filter O**|**F7P2**|||
|---|---|---|---|---|---|---|---|---|
|**Code pro-**|**Surcharge**|**Courant d’en**|**trée nominal**|**Courant**|**IP20/UL type**|**ouvert**|||
|**duit**|**nominale**|**441-500 V**||**nominal**|||||
|||**RMS [A]**|**Fondamen-**|**440-480 V**<br>|**THDi : 5 %**||**THDi : 10 %**||
||||**tal [A]**|**60 Hz [A]**|**Châssis**|**Nº de code**|**Châssis**|**Nº de code**|
|05-01A3|Tous|0,9|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-01A8|Tous|1,3|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-02A4|Tous|1,8|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-003A|Tous|2,3|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-004A|Tous|3,1|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-05A6|Tous|4,3|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-07A2|Tous|5,7|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-09A2|Tous|7,4|–|–|P2AX1i|132N6491|P2AX1i|132N6785|
|05-12A5|Tous|9,8|–|–|P2AX1i|132N6491|P2AX1i|132N6785|

<span id="page-189"></span>

|**Variateur de**|**fréquence**|||**Advanced H**|**armonic Filter**|**OF7P2**|||
|---|---|---|---|---|---|---|---|---|
|**Code pro-**<br>**duit**|**Surcharge**<br>**nominale**|**Courant d’en**<br>**441-500 V**|**trée nominal**|**Courant**<br>**nominal**|**IP20/UL type**|**ouvert**|||
|||**RMS [A]**|**Fondamen-**|**440-480 V**<br>**60 H [A]**|**THDi : 5 %**||**THDi : 10 %**||
||||**tal [A]**|**z**|**Châssis**|**Nº de code**|**Châssis**|**Nº de code**|
|05-16A0|Tous|13,4|–|–|P2AX1e|132N6492|P2AX1e|132N6786|
|05-24A0|Tous|20,0|–|–|P2AX2e|132N6496|P2AX2i|132N6787|
|05-31A0|Tous|26,0|–|–|P2AX2e|132N6497|P2AX2i|132N6788|
|05-38A0|Tous|31,0|–|–|P2AX3i|132N6498|P2AX3i|132N6789|
|05-43A0|Tous|37,0|–|–|P2AX3i|132N6499|P2AX3i|132N6790|
|05-61A0|Tous|50,0|–|–|P2AX3i|132N6500|P2AX3i|132N6791|
|05-73A0|Tous|61,0|–|–|P2AX4i|132N6501|P2AX4i|132N6792|
|05-90A0|Tous|74,0|–|–|P2AX4e|132N6502|P2AX4e|132N6793|
|05-106A|Tous|90,0|–|–|P2AX5e|132N6503|P2AX5e|132N6794|
|05-147A|Tous|122,0|–|–|P2AX5e|132N6506|P2AX5e|132N6795|
|05-170A|Tous|145,0|–|–|P2AX6e|132N6510|P2AX6i|132N6796|
|05-206A|LO|189,0|–|–|P2AX7i|132N6511|P2AX6i|132N6798|
||HO1|160,0|–|–|P2AX6e|132N6510|P2AX6i|132N6796|
|05-245A|LO|231,0|–|–|P2AX7i|132N6512|P2AX7i|132N6799|
||HO1|189,0|–|–|P2AX7i|132N6511|P2AX6i|132N6798|
|05-302A|LO|291,0|–|–|P2AX8i|132N6513|P2AX7i|132N6800|
||HO1|231,0|–|–|P2AX7i|132N6512|P2AX7i|132N6799|
|05-385A|LO|350,0|–|–|P2AX8e|132N6514|P2AX7e|132N6801|
||HO1|291,0|–|–|P2AX8i|132N6513|P2AX7i|132N6800|
|05-395A|LO|350,0|–|–|P2AX8e|132N6514|P2AX7e|132N6801|
||HO1|291,0|–|–|P2AX8i|132N6513|P2AX7i|132N6800|
|05-480A|LO|439,0|–|–|P2AX8e|132N9615|P2AX8e|132N9617|
||HO1|350,0|–|–|P2AX8e|132N6514|P2AX7e|132N6801|
|05-588A|LO|501,0|–|–|P2AX8i|2 x<br>132N6513|P2AX7i|2 x<br>132N6800|
||HO1|439,0|–|–|P2AX8e|132N9615|P2AX8e|132N9617|
|05-685A|LO|568,0|–|–|P2AX8i|2 x<br>132N6513|P2AX7i|2 x<br>132N6800|
||HO1|501,0|–|–|P2AX8i|2 x<br>132N6513|P2AX7i|2 x<br>132N6800|
|05-736A|LO|633,0|–|–|P2AX8e|2 x<br>132N6514|P2AX7e|2 x<br>132N6801|
||HO1|568,0|–|–|P2AX8i|2 x<br>132N6513|P2AX7i|2 x<br>132N6800|

<span id="page-190"></span>

|**Variateur de**|**fréquence**|||**Advanced H**|**armonic Filter O**|**F7P2**|||
|---|---|---|---|---|---|---|---|---|
|**Code pro-**|**Surcharge**|**Courant d’en**|**trée nominal**|**Courant**|**IP20/UL type**|**ouvert**|||
|**duit**|**nominale**|**441-500 V**||**nominal**|||||
|||**RMS [A]**|**Fondamen-**<br>**tal [A]**|**440-480 V**<br>**60 Hz [A]**|**THDi : 5 %**<br>**Châssis**|**Nº de code**|**THDi : 10 %**<br>**Châssis**|**Nº de code**|
|05-799A|LO|703,0|–|–|P2AX8e|2 x<br>132N6514|P2AX7e|2 x<br>132N6801|
||HO1|629,0|–|–|P2AX8e|2 x<br>132N6514|P2AX7e|2 x<br>132N6801|
|05-893A|LO|755,0|–|–|P2AX8e|2 x<br>132N9614|P2AX7e|2 x<br>132N9616|
||HO1|674,0|–|–|P2AX8e|2 x<br>132N6514|P2AX7e|2 x<br>132N6801|
|05-1 000|LO|863,0|–|–|P2AX8e|2 x<br>132N9615|P2AX8e|2 x<br>132N9617|
||HO1|755,0|–|–|P2AX8e|2 x<br>132N9614|P2AX7e|2 x<br>132N9616|
|05-1 120|LO|990,0|–|–|P2AX8e|3 x<br>132N6514|P2AX7e|3 x<br>132N6801|
||HO1|863,0|–|–|P2AX8e|2 x<br>132N9615|P2AX8e|2 x<br>132N9617|
|05-1 260|LO|1 107,0|–|–|P2AX8e|3 x<br>132N9614|P2AX7e|3 x<br>132N9616|
||HO1|990,0|–|–|P2AX8e|3 x<br>132N6514|P2AX7e|3 x<br>132N6801|

#### 12.3.1.5 Kits IP21/UL type 1 et plaques arrière pour Advanced Harmonic Filter OF7P2

**Tableau 104: Terminologie utilisée dans les tableaux de sélection du kit IP21/UL type 1 pour Advanced Harmonic Filter OF7P2**

|**Terme**|**Description**|
|---|---|
|Châssis|Désignation de l’armoire du filtre avec classe de protection IP20/UL type 1.|
|Kit IP21/type 1|Les kits en option sont conçus comme des kits génériques qui correspondent aux ar-<br>moires individuelles du filtre harmonique. Le kit de mise à niveau est destiné à une instal-<br>lation sur site.|
|Kit de base|Kit de base sans circuit intégré pour déconnecter les condensateurs du filtre. Ce kit fait<br>passer la classe de protection du filtre à IP21/UL type 1.|
|Avec circuit intégré|Kit de base avec circuit intégré pour déconnecter les condensateurs du filtre. Ce kit fait<br>passer le filtre à une classe de protection IP21/UL type 1, et comprend un circuit intégré<br>pour déconnecter les condensateurs du filtre au moyen d’une fonction de commande<br>dédiée du variateur de fréquence. Il s’agit de kits génériques qui prennent en charge le<br>programme complet de filtre harmonique avec des réglages individuels correspondant à<br>la tension d’alimentation du réseau.|
|Châssis IP21/type 1|Désignation de l’armoire du filtre complet avec le kit IP21/UL type 1 monté.|

<span id="page-191"></span>

**Tableau 105: Accessoires pour Advanced Harmonic Filter OF7P2**

|**Kit de mise à niveau IP21 (accessoire)**||||**Plaque arrière**|
|---|---|---|---|---|
|**Kit de base**||**Kit avec circuit de découplage des c**<br>**gré**|**ondensateurs inté-**||
|**Nom**|**Code produit**|**Nom**|**Code produit**|**Code produit**|
|Kit IP21/UL type 1 – P2KX1b|136B3119|Kit IP21/UL type 1 + contacteur –<br>P2KX1b|136B3132|130B3283|
|Kit IP21/UL type 1 – P2KX2b|136B3120|Kit IP21/UL type 1 + contacteur –<br>P2KX2b|136B3133|130B3284|
|Kit IP21/UL type 1 – P2KX3b|136B3121|Kit IP21/UL type 1 + contacteur –<br>P2KX3b|136B3134|130B3285|
|Kit IP21/UL type 1 – P2KX4b|136B3122|Kit IP21/UL type 1 + contacteur –<br>P2KX4b|136B3135|130B3286|
|Kit IP21/UL type 1 – P2KX5b|136B3123|Kit IP21/UL type 1 + contacteur –<br>P2KX5b|136B3136|130B3287|
|Kit IP21/UL type 1 – P2KX6b|136B3124|Kit IP21/UL type 1 + contacteur –<br>P2KX6b|136B3137|130B3287|
|Kit IP21/UL type 1 – P2KX7b|136B3125|Kit IP21/UL type 1 + contacteur –<br>P2KX7b|136B3138|130B3288|
|Kit IP21/UL type 1 – P2KX8b|136B3126|Kit IP21/UL type 1 + contacteur –<br>P2KX8b|136B3139|130B3288|

### 12.3.2 Filtres sinus

#### 12.3.2.1 Directives de sélection

Les filtres sinus sont sélectionnés pour correspondre au courant de sortie du variateur de fréquence. Sélectionner un filtre qui correspond à la surcharge nominale (LO, HO1 ou HO2) sélectionnée pour l’application et la tension d’alimentation.

Pour plus de détails sur la sélection et la commande d’un filtre sinus, voir <u>12.3.2.2 Sine-wave Filter OF7S1.</u>

Pour plus d’informations sur les filtres pour les châssis Fx09-Fx12, contacter Danfoss.

Pour plus d’informations sur l’installation des filtres, voir le _Guide d’installation du Sine-wave Filter OF7S1de la série iC7_ .

#### 12.3.2.2 Sine-wave Filter OF7S1

**Tableau 106: Terminologie utilisée dans le tableau de sélection des filtres sinus**

|**Terme**|**Description**|
|---|---|
|Code produit|Code produit du variateur de fréquence. Le code produit se compose du code de tension<br>réseau et du code de courant nominal du code du modèle.|
|Réglage de surcharge|Réglage de surcharge du variateur de fréquence.|
|Courant nominal de sortie|Courant nominal de sortie du variateur de fréquence dans la plage de tension<br>d’alimentation donnée et selon la capacité de surcharge sélectionnée.|
|Courant nominal|Courant nominal du filtre dans la plage de tension d’alimentation donnée, fréquence du<br>moteur 0-70 Hz.|

<span id="page-192"></span>

**Tableau 106: Terminologie utilisée dans le tableau de sélection des filtres sinus - (suite)**

|**Terme**|**Description**|
|---|---|
|N° de code|Numéro de code produit du filtre sinus qui correspond aux conditions de fonctionne-<br>ment du variateur de fréquence. Les classes de protection sont IP00 ou IP20 et UL type<br>ouvert. Un kit de mise à niveau IP21/UL type 1 est disponible en option.|
|Châssis|Désignation du châssis du filtre, également utilisée comme référence dans les schémas<br>mécaniques.|

**Tableau 107: Tableau de sélection pour le Sine-wave Filter OF7S1**

|**Variateur d**<br>**Code pro-**|**e fréquence**<br>**Surcharge**|**Courant no**|**minal de sor-**|**Sine-wave F**<br>**Courant no**|**ilter**<br>**minal**|**IP00/UL typ**|**e ouvert**|**IP20/UL typ**|**e ouvert**<sup>(1)</sup>|
|---|---|---|---|---|---|---|---|---|---|
|**duit**|**nominale**|**tie**||||||||
|||**380-440 V**<br>**[A]**|**441-500 V**<br>**[A]**|**380-440 V**<br>**[A]**|**441-500 V**<br>**[A]**|**N° de code**|**Châssis**|**N° de code**|**Châssis**|
|05-01A3|LO|1,3|1,2|2,4|2,1|132H4239|S1C02|132H5070|S1A02|
||HO1|1,3|1,2|2,4|2,1|132H4239|S1C02|132H5070|S1A02|
||HO2|0,9|0,8|2,4|2,1|132H4239|S1C02|132H5070|S1A02|
|05-01A8|LO|1,8|1,6|2,4|2,1|132H4239|S1C02|132H5070|S1A02|
||HO1|1,8|1,6|2,4|2,1|132H4239|S1C02|132H5070|S1A02|
||HO2|1,3|1,1|2,4|2,1|132H4239|S1C02|132H5070|S1A02|
|05-02A4|LO|2,4|2,1|2,4|2,1|132H4239|S1C02|132H5070|S1A02|
||HO1|2,4|2,1|2,4|2,1|132H4239|S1C02|132H5070|S1A02|
||HO2|1,8|1,6|2,4|2,1|132H4239|S1C02|132H5070|S1A02|
|05-03A0|LO|3,0|2,1|4,0|3,4|132H5061|S1C02|132H5071|S1A02|
||HO1|3,0|2,7|4,0|3,4|132H5061|S1C02|132H5071|S1A02|
||HO2|2,4|2,1|4,0|3,4|132H5061|S1C02|132H5071|S1A02|
|05-04A0|LO|4,0|3,4|4,0|3,4|132H5061|S1C02|132H5071|S1A02|
||HO1|4,0|3,4|4,0|3,4|132H5061|S1C02|132H5071|S1A02|
||HO2|3,4|3,0|4,0|3,4|132H5061|S1C02|132H5071|S1A02|
|05-05A6|LO|5,6|4,8|7,2|6,3|132H5062|S1C02|132H5072|S1A02|
||HO1|5,6|4,8|7,2|6,3|132H5062|S1C02|132H5072|S1A02|
||HO2|4,3|3,4|7,2|6,3|132H5062|S1C02|132H5072|S1A02|
|05-07A2|LO|7,2|6,3|7,2|6,3|132H5062|S1C02|132H5072|S1A02|
||HO1|7,2|6,3|7,2|6,3|132H5062|S1C02|132H5072|S1A02|
||HO2|5,6|4,8|7,2|6,3|132H5062|S1C02|132H5072|S1A02|
|05-09A2|LO|9,2|8,2|12,5|11|132H5063|S1C02|132H5073|S1A02|
||HO1|9,2|8,2|12,5|11|132H5063|S1C02|132H5073|S1A02|
||HO2|8|6,3|12,5|11|132H5063|S1C02|132H5073|S1A02|

<span id="page-193"></span>

**Tableau 107: Tableau de sélection pour le Sine-wave Filter OF7S1 - (suite)**

|**Variateur d**<br>**Code pro-**|**e fréquence**<br>**Surcharge**|**Courant no**|**minal de sor-**|**Sine-wave F**<br>**Courant no**|**ilter**<br>**minal**|**IP00/UL typ**|**e ouvert**|**IP20/UL typ**|**e ouvert**<sup>(1)</sup>|
|---|---|---|---|---|---|---|---|---|---|
|**duit**|**nominale**|**tie**<br>**380-440 V**<br>**[A]**|**441-500 V**<br>**[A]**|**380-440 V**<br>**[A]**|**441-500 V**<br>**[A]**|**N° de code**|**Châssis**|<br>**N° de code**|<br>**Châssis**|
|05-12A5|LO|12,5|11|12,5|11|132H5063|S1C02|132H5073|S1A02|
||HO1|12,5|11|12,5|11|132H5063|S1C02|132H5073|S1A02|
||HO2|10|7,6|12,5|11|132H5063|S1C02|132H5073|S1A02|
|05-16A0|LO|16|14,5|16|14,5|132H5064|S1C03|132H5074|S1A03|
||HO1|16|14,5|16|14,5|132H5064|S1C03|132H5074|S1A03|
||HO2|13|11|16|14,5|132H5064|S1C03|132H5074|S1A03|
|05-24A0|LO|24|21|31|27|132H5065|S1C04|132H5075|S1A04|
||HO1|24|21|31|27|132H5065|S1C04|132H5075|S1A04|
||HO2|17|14,5|31|27|132H5065|S1C04|132H5075|S1A04|
|05-31A0|LO|31|27|31|27|132H5065|S1C04|132H5075|S1A04|
||HO1|31|27|31|27|132H5065|S1C04|132H5075|S1A04|
||HO2|25|21|31|27|132H5065|S1C04|132H5075|S1A04|
|05-38A0|LO|38|34|43|40|132H5066|S1C05|132H5077|S1A05|
||HO1|38|34|43|40|132H5066|S1C05|132H5077|S1A05|
||HO2|32|27|43|40|132H5066|S1C05|132H5077|S1A05|
|05-43A0|LO|43|40|43|40|132H5066|S1C05|132H5077|S1A05|
||HO1|43|40|43|40|132H5066|S1C05|132H5077|S1A05|
||HO2|38|34|43|40|132H5066|S1C05|132H5077|S1A05|
|05-61A0|LO|61|55|73|66|132H5067|S1C05|132H5078|S1A06|
||HO1|61|55|73|66|132H5067|S1C05|132H5078|S1A06|
||HO2|46|40|73|66|132H5067|S1C05|132H5078|S1A06|
|05-73A0|LO|73|66|73|66|132H5067|S1C05|132H5078|S1A06|
||HO1|73|66|73|66|132H5067|S1C05|132H5078|S1A06|
||HO2|61|55|73|66|132H5067|S1C05|132H5078|S1A06|
|05-90A0|LO|90|81|106|96|132H5068|S1C07|132H5080|S1A07|
||HO1|90|81|106|96|132H5068|S1C07|132H5080|S1A07|
||HO2|73|66|106|96|132H5068|S1C07|132H5080|S1A07|
|05-106A|LO|106|96|106|96|132H5068|S1C07|132H5080|S1A07|
||HO1|106|96|106|96|132H5068|S1C07|132H5080|S1A07|
||HO2|90|81|106|96|132H5068|S1C07|132H5080|S1A07|
|05-147A|LO|147|133|170|156|132H5069|S1C08|132H5081|S1A08|
||HO1|147|133|170|156|132H5069|S1C08|132H5081|S1A08|
||HO2|106|96|170|156|132H5069|S1C08|132H5081|S1A08|

<span id="page-194"></span>

**Tableau 107: Tableau de sélection pour le Sine-wave Filter OF7S1 - (suite)**

|**Variateur d**|**e fréquence**|||**Sine-wave F**|**ilter**|||||
|---|---|---|---|---|---|---|---|---|---|
|**Code pro-**|**Surcharge**|**Courant no**|**minal de sor-**|**Courant no**|**minal**|**IP00/UL typ**|**e ouvert**|**IP20/UL typ**|**e ouvert**<sup>(1)</sup>|
|**duit**|**nominale**|**tie**||||||||
|||**380-440 V**|**441-500 V**|**380-440 V**|**441-500 V**|**N° de code**|**Châssis**|**N° de code**|**Châssis**|
|||**[A]**|**[A]**|**[A]**|**[A]**|||||
|05-170A|LO|170|156|170|156|132H5069|S1C08|132H5081|S1A08|
||HO1|170|156|170|156|132H5069|S1C08|132H5081|S1A08|
||HO2|147|133|170|156|132H5069|S1C08|132H5081|S1A08|

_1) Kit IP21/UL type 1 disponible en option._

**Tableau 108: Valeurs caractéristiques des filtres sinus Danfoss**

|**Code**|**L [mH]**|**C [µF]**|**R [Ω]**|**Fres [Hz]**|**Fcom min [kHz]**|
|---|---|---|---|---|---|
|132H4239, 132H5070|22,0|1,5|1,04|876|3|
|132H5061, 132H5071|12,3|3,3|0,734|790|3|
|132H5062, 132H5072|6,89|4,95|0,17|862|3|
|132H5063, 132H5073|4,4|10,2|0,0862|751|3|
|132H5064, 132H5074|3,24|12,3|0,0624|797|3|
|132H5065, 132H5075|1,76|18|0,0235|894|3|
|132H5066, 132H5077|1,15|27|0,0214|903|2,7|
|132H5067, 132H5078|0,74|90|0,00107|617|2|
|132H5068, 132H5080|0,48|135|0,00339|625|2|
|132H5069, 132H5081|0,32|210|0,0023|614|2|

Pour les filtres non inclus dans le tableau <u>Tableau 108, contacter Danfoss.</u>

#### 12.3.2.3 Kits de mise à niveau IP21/UL type 1 pour filtres sinus S1A02-S1A08

**Tableau 109: Tableau de sélection des kits de mise à niveau IP21/UL type 1**

|**Filtre sinus (IP20/U**|**L type ouvert)**|**Kits d’accessoires I**|**P21/UL type 1**||
|---|---|---|---|---|
|**Nº de code**|**Châssis**|**Nº de code**|**Description**|**Châssis**|
|132H5070|S1A02|136B2782|Kit IP21/UL type 1 –<br>S1K02b|S1K02b|
|132H5071|S1A02|136B2782|Kit IP21/UL type 1 –<br>S1K02b|S1K02b|
|132H5072|S1A02|136B2782|Kit IP21/UL type 1 –<br>S1K02b|S1K02b|
|132H5073|S1A02|136B2782|Kit IP21/UL type 1 –<br>S1K02b|S1K02b|
|132H5074|S1A03|136B2783|Kit IP21/UL type 1 –<br>S1K03b|S1K03b|
|132H5075|S1A04|136B2784|Kit IP21/UL type 1–<br>S1K04b|S1K04b|

![](_img/p0194-10.png){width=703px}

<span id="page-195"></span>

**Tableau 109: Tableau de sélection des kits de mise à niveau IP21/UL type 1 - (suite)**

|**Filtre sinus (IP20/U**|**L type ouvert)**|**Kits d’accessoires I**|**P21/UL type 1**||
|---|---|---|---|---|
|**Nº de code**|**Châssis**|**Nº de code**|**Description**|**Châssis**|
|132H5077|S1A05|136B2785|Kit IP21/UL type 1 –<br>S1K05b|S1K05b|
|132H5078|S1A06|136B2786|Kit IP21/UL type 1 –<br>S1K06b|S1K06b|
|132H5080|S1A07|136B2787|Kit IP21/UL type 1 –<br>S1K07b|S1K07b|
|132H5081|S1A08|136B2788|Kit IP21/UL type 1 –<br>S1K08b|S1K08b|

### 12.3.3 Filtres de noyau de mode commun haute fréquence

#### 12.3.3.1 Directives de sélection

Les filtres de noyau de mode commun haute fréquence (HF CM) sont utilisés pour limiter les courants de mode commun à la sortie du variateur. Utiliser toujours le nombre de noyaux correspondant à la longueur du câble. Si trop peu de noyaux sont utilisés, ils se saturent et ne fonctionnent pas correctement. Pour un fonctionnement correct, installer les trois fils de phase moteur (U, V, W) dans les noyaux de mode commun. La PE ne doit pas être installée dans les noyaux de mode commun, mais doit contourner le noyau.

Pour les châssis FK09-FK12 et FB09-FB12, des kits de noyau de mode commun HF dédiés sont disponibles pour l’installation. Pour connaître les codes de commande des kits, voir <u>12.4 Commande des options et accessoires. Chaque kit de noyau HF CM comprend</u> deux noyaux, et est conçu pour être installé à l’intérieur de la protection du variateur. Pour les châssis FK09c/FB09c et FK10c/FB10c, les variateurs peuvent être commandés départ usine avec les noyaux HF CM installés.

Pour plus de détails sur la sélection et la commande d’un filtre HF CM, voir <u>12.3.3.2 Filtres de noyau de mode commun haute fréquence.</u>

Pour plus d’informations sur les filtres pour les châssis Fx06-Fx09, contacter Danfoss.

Pour plus d’informations sur l’installation des filtres HF CM, se reporter au _Manuel de configuration des filtres de sortie_ VLT® (AJ361178726334).

#### 12.3.3.2 Filtres de noyau de mode commun haute fréquence

**Tableau 110: Tableau de sélection des filtres de noyau HF-CM**

|**Variateur**||**N° de code de filtre**|**Nombre de n**<br>**de câble**|**oyaux en foncti**|**on de la longueur**|
|---|---|---|---|---|---|
|**Châssis**|**Valeur nominale**||**≤50 m**<br>**(≤164 pi)**|**≤100 m**<br>**(≤328 pi)**|**≤150 m**<br>**(≤492 pi)**|
|Fx02|05-01A3 à 05-12A5|130B3257|2|4|6|
|Fx03|05-16A0|130B3257|2|4|6|
|Fx04|05-24A0 à 05-31A0|130B3257|2|4|6|
|Fx05|05-38A0 à 05-43A0|130B3257|2|4|6|
|Fx06|05-61A0 à 05-73A0|Contacter Danfoss.||||
|Fx07|05-90A0 à 05-106A|||||
|Fx08|05-147A à 05-170A|||||
|Fx09|05-206A à 05-385A|||||
|Fx10|05-395A à 05-588A|130B3259|2|4<sup>(1)(1)</sup>|4<sup>(1)</sup>|

<span id="page-196"></span>

**Tableau 110: Tableau de sélection des filtres de noyau HF-CM - (suite)**

|**Variateur**||**N° de code de filtre**|**Nombre de n**|**oyaux en foncti**|**on de la longueur**|
|---|---|---|---|---|---|
||||**de câble**|||
|**Châssis**|**Valeur nominale**||**≤50 m**|**≤100 m**|**≤150 m**|
||||**(≤164 pi)**|**(≤328 pi)**|**(≤492 pi)**|
|Fx11|05-658A à 05-799A|130B3260|2|2|4<sup>(1)</sup>|
|Fx12|05-893A à 05-1260|130B3260|2|2|4<sup>(1)</sup>|

_1) Applicable aux installations IP20. Les châssis FK09-FK12 et FB09-FB12 n’ont pas d’espace pour loger quatre noyaux._

## 12.4 Commande des options et accessoires

**Tableau 111: Codes produit pour la commande d’options et d’accessoires**

|**Catégorie**|**Nom de la pièce**|**Compatibilité**|**N° de code**|
|---|---|---|---|
|**Options et acces-**|Blind Panel OPX00|Fx02-Fx08|136B2055|
|**soires du panneau**<br>**de commande**|Control Panel 2.8 OPX20|Fx02-Fx12|136B3128|
||Kit de montage aligné du panneau de commande|Fx02-Fx12|136B2082|
||Kit de montage sur porte du panneau de commande|Fx02-Fx12|136B2083|
||Câble du panneau de commande – 2,5 m|Fx02-Fx12|136B2084|
||Câble du panneau de commande – 5 m|Fx02-Fx12|136B2085|
||Câble du panneau de commande – 10 m|Fx02-Fx12|136B2086|
|**Extensions fonc-**|General Purpose I/O OC7C0|Fx02-Fx12|136B1568|
|**tionnelles**|Relay Option OC7R0|Fx02-Fx12|136B1567|
||Encoder/Resolver Option OC7M0|Fx02-Fx12|136B1569|
||Temperature Measurement OC7T0|Fx02-Fx12|181B6143|
||Digital 230 V AC Input OC7D0|Fx02-Fx12|136F3568|
|**Kits de refroidisse-**|Kit de refroidissement avec entrée en bas et sortie en haut, FA09|FA09|176F4038|
|**ment pour protec-**<br>**tions Rittal TS8 et**|Kit de refroidissement avec entrée en bas et sortie à l’arrière, FA09|FA09|176F4040|
|**VX25**|Kit de refroidissement avec entrée à l’arrière et sortie en haut,<br>FA09|FA09|176F4042|
||Kit de refroidissement avec entrée et sortie à l’arrière, FA09|FA09|176F4045|
||Kit de refroidissement avec entrée et sortie à l’arrière, FK09a/FB09a|FK09a/FB09a|176F4184|
||Kit de refroidissement avec entrée et sortie à l’arrière, FK09c/FB09c|FK09c/FB09c|176F4190|
||Kit de refroidissement avec entrée en bas et sortie en haut, FA10|FA10|176F4039|
||Kit de refroidissement avec entrée en bas et sortie à l’arrière, FA10|FA10|176F4041|
||Kit de refroidissement avec entrée arrière et sortie en haut, FA10|FA10|176F4043|
||Kit de refroidissement avec entrée et sortie à l’arrière, FA10|FA10|176F4046|
||Kit de refroidissement avec entrée et sortie à l’arrière, FK10a/FB10a|FK10a/FB10a|176F4185|
||Kit de refroidissement avec entrée et sortie à l’arrière, FK10c/FB10c|FK10c/FB10c|176F4191|
||Kit de refroidissement avec entrée en bas et sortie en haut pour<br>variateurs de fréquence FA11 – Armoire de 600 mm|FA11|176F4047|

<span id="page-197"></span>

**Tableau 111: Codes produit pour la commande d’options et d’accessoires - (suite)**

|**Catégorie**|**Nom de la pièce**|**Compatibilité**|**N° de code**|
|---|---|---|---|
||Kit de refroidissement avec entrée en bas et sortie en haut pour<br>variateurs de fréquence FA11 – Armoire de 800 mm|FA11|176F4192|
||Kit de refroidissement avec entrée en bas et sortie arrière pour va-<br>riateurs de fréquence FA11 – Armoire de 600 mm|FA11|176F4059|
||Kit de refroidissement avec entrée en bas et sortie arrière pour va-<br>riateurs de fréquence FA11 – Armoire de 800 mm|FA11|176F4193|
||Kit de refroidissement avec entrée arrière et sortie en haut pour<br>variateurs de fréquence FA11|FA11|176F4061|
||Kit de refroidissement avec entrée arrière et sortie arrière pour va-<br>riateurs de fréquence FA11|FA11|176F4057|
||Kit de refroidissement avec entrée en bas et sortie en haut pour<br>variateurs de fréquence FA12|FA12|176F4048|
||Kit de refroidissement avec entrée en bas et sortie arrière pour va-<br>riateurs de fréquence FA12|FA12|176F4060|
||Kit de refroidissement avec entrée arrière et sortie en haut pour<br>variateurs de fréquence FA12|FA12|176F4062|
||Kit de refroidissement avec entrée arrière et sortie arrière pour va-<br>riateurs de fréquence FA12|FA12|176F4058|
|**Kits de socle**|Kit de socle 400 mm pour variateurs de fréquence FK09a/FB09a|FK09a/FB09a|176F4034|
||Kit de socle 200 mm pour variateurs de fréquence FK09c/FB09c|FK09c/FB09c|176F4036|
||Kit de socle 400 mm pour variateurs de fréquence FK10a/FB10a|FK10a/FB10a|176F4035|
||Kit de socle 400 mm pour variateurs de fréquence FK11/FB11|FK11/FB11|176F4044|
||Kit de socle 400 mm pour variateurs de fréquence FK12/FB12|FK12/FB12|176F4037|
|**Kits de noyaux de**|Kit de noyaux de mode commun HF, FK09a/FB09a|FK09a/FB09a|176F4174|
|**mode commun**|Kit de noyaux de mode commun HF, FK10a/FB10a|FK10a/FB10a|176F4175|
||Kit de noyaux de mode commun HF, FK11/FB11|FK11/FB11|176F4176|
||Kit de noyaux de mode commun HF pour FK12/FB12|FK12/FB12|176F4177|
|**Kits de protection**|Kit de protection contre les contacts, FK09a/FB09a|FK09a/FB09a|176F4164|
|**contre les contacts**|Kit de protection contre les contacts, FK09c/FB09c|FK09c/FB09c|176F4163|
||Kit de protection contre les contacts, FK10a/FB10a|FK10a/FB10a|176F4161|
||Kit de protection contre les contacts, FK10c/FB10c|FK10c/FB10c|176F4162|
||Kit de protection contre les contacts, FK11/FB11|FK11/FB11|176F4132|
||Kit de protection contre les contacts, FK12/FB12|FK12/FB12|176F4135|
|**Kits de barre de**|Kit de barre de mise à la terre, FK09a/FB09a<sup>(1)(1)</sup>|FK09a/FB09a|176F4170|
|**mise à la terre**|Kit de barre de mise à la terre, FK09c/FB09c|FK09c/FB09c|176F4186|
||Kit de barre de mise à la terre, FK10a/FB10a<sup>(1)</sup>|FK10a/FB10a|176F4171|
||Kit de barre de mise à la terre, FK10c/FB10c|FK10c/FB10c|176F4187|

<span id="page-198"></span>

**Tableau 111: Codes produit pour la commande d’options et d’accessoires - (suite)**

|**Catégorie**|**Nom de la pièce**|**Compatibilité**|**N° de code**|
|---|---|---|---|
||Kit de barre de mise à la terre pour FK11/FB11, FK12/FB12<sup>(2)(2)</sup>|FK11/FB11, FK12/|176F4188|
|||FB12||
|**Kits à fils multiples**|Kit à fils multiples, Fx09-Fx10|Fx09-Fx10|176F4189|

_1) Si un kit de filtre de mode commun est utilisé, il n’est pas possible d’utiliser un kit de barre de mise à la terre._

_2) Si un kit de filtre de mode commun est utilisé, les composants du kit de barre de mise à la terre ne peuvent pas être installés côté sortie._

## 12.5 Commande de pièces self-service

Les pièces qu’il peut être nécessaire de remplacer pendant la durée de vie du variateur sont disponibles en tant que pièces de rechange. Les pièces self-service disponibles sont répertoriées dans le Tableau 112. Pour les autres pièces, contacter Danfoss. Une liste des pièces [de rechange disponibles pour les produits est également disponible sur https://www.danfoss.com.](https://www.danfoss.com)

**Tableau 112: Liste des pièces self-service**

|**Type de pièce**|**Nom de la pièce**|**Utilisée dans**|**Code produit**|
|---|---|---|---|
|**Caches de commande**|Cache du bornier pour iC7, châssis FA02a|FA02a|136B2056|
||Cache du bornier pour iC7, châssis FA02b|FA02b|136B2059|
||Cache du bornier pour iC7, châssis FA03a|FA03a|136B2057|
||Cache du bornier pour iC7, châssis FA03b|FA03b|136B2060|
||Cache du bornier iC7 FA04a-FA05a|FA04a, FA05a|136B2058|
||Cache du bornier iC7 FA04b-FA05b|FA04b, FA05b|136B2061|
||Cache latéral FA03a|FA03a|136B2066|
||Cache latéral FA03b|FA03b|136B2069|
||Cache latéral FA04a|FA04a|136B2067|
||Cache latéral FA04b|FA04b|136B2070|
||Cache latéral FA05a|FA05a|136B2068|
||Cache latéral FA05b|FA05b|136B2071|
|**Supports du panneau de commande**|Support du panneau de commande FA02a|FA02a|136B2062|
||Support du panneau de commande FA02b|FA02b|136B2064|
||Support panneau de commande FA03a-<br>FA05a|FA03a-FA05a|136B2063|
||Support panneau de commande FA03b-<br>FA05b|FA03b-FA05b|136B2065|
||Support du panneau de commande Fx06-<br>Fx08|Fx06-Fx08|136B2943|

<span id="page-199"></span>

**Tableau 112: Liste des pièces self-service - (suite)**

|**Type de pièce**|**Nom de la pièce**|**Utilisée dans**|**Code produit**|
|---|---|---|---|
|**Connecteurs de commande**|Connecteurs de carte de commande (X31,<br>X32, X61)|Carte de commande|136B1927|
||Connecteurs E/S (X11, X12, X101, X102)|Carte d’E/S de base|136B1924|
||Connecteurs E/S (X101, X102, X103)|Relay Option OC7R0|136B3162|
||Connecteur E/S (X14)|General Purpose I/O<br>OC7C0|136B3160|
||Connecteur E/S (X15)|Encoder/Resolver<br>Option OC7M0|136B3161|
||Connecteur E/S (X54)|Temperature Measu-<br>rement OC7T0|181B6557|
||Connecteur E/S (X20)|Digital 230 V AC In-<br>put OC7D0|136B4606|
||Connecteur de l’option|Options|136B1570|
|**Connecteurs d’alimentation**|Connecteurs d’alimentation FA02-FA03|FA02, FA03|136B2072|
||Connecteurs d’alimentation FA04|FA04|136B2073|
||Connecteurs d’alimentation FA05|FA05|136B2074|
|**Plaques d’entrée**|Plaque d’entrée FK06|FK06|136B2939|
||Plaque d’entrée FK07|FK07|136B2940|
||Plaque d’entrée FK08|FK08|136B2941|
|**Plaques CEM**|Connecteurs d’alimentation et plaque CEM<br>FA02-FA03|FA02-FA03|136B1921|
||Connecteurs d’alimentation et plaque CEM<br>FA04|FA04|136B1922|
||Connecteurs d’alimentation et plaque CEM<br>FA05|FA05|136B1923|
||Plaque CEM FA06|FA06|136B3507|
||Plaque CEM FA07|FA07|136B3508|
||Plaque CEM FA08|FA08|136B3509|
|**Plaque CEM pour commande**|Emplacement A de la plaque CEM|Fx02-Fx12|136B2076|
||Emplacement B de la plaque CEM|FA02-FA05|136B1925|
||Emplacement C-E de la plaque CEM|Fx03-Fx12|136B1928|
||Plaque CEM pour bus de terrain FA02-FA08|FA02-FA08|136B1926|
||Plaque CEM pour bus de terrain FA09-FA12|FA09-FA12|176F3529|
|**Ventilateurs**|Ventilateur principal FA02|FA02|136B2077|
||Ventilateur principal FA03|FA03|136B2078|
||Ventilateur principal FA04|FA04|136B2079|
||Ventilateur principal FA05|FA05|136B2080|
|**Filtre de porte**|Filtre de porte pour FK09-FK12/FB09-FB12|FK09-FK12/FB09-<br>FB12|176F3353|

<span id="page-200"></span>

<span id="page-201"></span>

<span id="page-202"></span>

![](_img/p0202-00.png){width=136px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.

*136R0269*
