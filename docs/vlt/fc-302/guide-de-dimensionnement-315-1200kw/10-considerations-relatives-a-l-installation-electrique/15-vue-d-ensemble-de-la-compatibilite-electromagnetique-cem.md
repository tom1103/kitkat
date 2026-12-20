# 380-500 V

|**Modèle**|**Longueur de**|**Tension**|**Temps**|**Pic de**|**dU/dt**|
|---|---|---|---|---|---|
||**câble**|**secteur**|**de montée**|**tension**|**[V/**µ**s]**|
||**[m (pi)]**|**[V]**|**[**µ**s]**|**[V]**||
|P250-P800|30 (98,5)|500|0,71|1165|1389|
|(380-500 V)|30 (98,5)|500<sup>1)</sup>|0,80|906|904|
||30 (98,5)|400|0,61|942|1233|
||30 (98,5)|400<sup>1)</sup>|0,82|760|743|

**Tableau 10.39 dU/dt Boîtiers E1-E2 et F1-F13, 380-500 V**

1) Avec filtre dU/dt Danfoss

## 525-690 V

|**Modèle**|**Longueur de**|**Tension**|**Temps**|**Pic de**|**dU/dt**|
|---|---|---|---|---|---|
||**câble**|**secteur**|**de montée**|**tension**|**[V/**µ**s]**|
||**[m (pi)]**|**[V]**|**[**µ**s]**|**[V]**||
|P355-P1M2|30 (98,5)|690|0,57|1611|2261|
|(525-690 V)|30 (98,5)|575|0,25|–|2510|
||30 (98,5)|690<sup>1)</sup>|1,13|1629|1150|

**Tableau 10.40 dU/dt Boîtiers E1-E2 et F1-F13, 525-690 V**

1) avec filtre dU/dt Danfoss.

## 10.15 Vue d'ensemble de la compatibilité électromagnétique (CEM)

Les dispositifs électriques génèrent des interférences et sont affectés par les interférences d'autres sources générées. La compatibilité électromagnétique (CEM) de ces effets dépend de la puissance et des caractéristiques des harmoniques des dispositifs.

L'interaction incontrôlée entre les dispositifs électriques d'un système peut dégrader la compatibilité et altérer le fonctionnement fiable. Les interférences prennent la forme des éléments suivants :

- décharges électrostatiques ;

- fluctuations de tension rapides ;

- interférences haute fréquence.

Les rafales sont généralement produites à des fréquences comprises entre 150 kHz et 30 MHz. Les interférences en suspension dans l'air émanant du système d'entraînement (30 MHz-1 GHz) sont notamment générées par l'onduleur, le câble du moteur et le moteur.

Les courants de fuite sont imputables aux courants capacitifs affectant le câble du moteur et au rapport dU/dt élevé de la tension du moteur. Voir l'Illustration 10.27. Les câbles de moteur blindés ont une capacitance plus élevée entre les fils de phase et le blindage, et entre le blindage et la terre. Cette capacitance accrue des câbles, associée à une autre capacitance parasite et à l'inductance du moteur, change la signature d'émission électromagnétique produite par l'unité. Ce changement de signature d'émission électromagnétique se produit principalement dans les émissions inférieures à 5 MHz. La majeure partie du courant de fuite (I1) est renvoyée vers l'unité par le PE (I3), ce qui ne laisse qu'un faible champ électromagnétique (I4) émis par le câble blindé du moteur. Le blindage réduit l'interférence rayonnée mais augmente les interférences basse fréquence sur le secteur.

<span id="page-188"></span>

## Considérations relatives à ...

![](../_img/p0188-03.png){width=628px}

|1|Fil de terre|Cs|Chemins de dérivation de capacitance parasite possibles|
|---|---|---|---|
||||(varient selon les installations)|
|2|Blindage|I1|Courant de fuite de mode commun|
|3|Alimentation secteur CA|I2|Câble de moteur blindé|
|4|Variateur|I3|Terre de sécurité (quatrième conducteur dans les câbles de|
||||moteur)|
|5|Câble de moteur blindé|I4|Courant de mode commun imprévu|
|6|Moteur|–|–|

**Illustration 10.27 Modèle électrique montrant les courants de fuite possibles**

## 10.15.1 Résultats des essais CEM

Les résultats des essais suivants ont été obtenus avec un variateur (avec des options, le cas échéant), un câble de commande blindé, un boîtier de commande doté d'un potentiomètre, un moteur et un câble de moteur blindé.

|**Filtre de type RFI**||**Émi**|**ssion transm**|**ise**|**É**|**mission par rayonne**|**ment**|
|---|---|---|---|---|---|---|---|
|**Normes et**<br>**exigences**|**la norme EN**<br>**55011**|**Classe B**<br>Habitat,<br>commerce et<br>industrie<br>légère|**Classe A**<br>**groupe 1**<br>Environ-<br>nement<br>industriel|**Classe A**<br>**groupe 2**<br>Environ-<br>nement<br>industriel|**Classe B**<br>Habitat,<br>commerce et<br>industrie<br>légère|**Classe A groupe 1**<br>Environnement<br>industriel|**Classe A groupe 2**<br>Environnement<br>industriel|
||**EN/CEI 61800-3**|**Catégorie C1**<br>Environ-<br>nement<br>premier,<br>habitat et<br>commerce|**Catégorie**<br>**C2**<br>Environ-<br>nement<br>premier,<br>habitat et<br>commerce|**Catégorie C3**<br>Environ-<br>nement<br>second,<br>industriel|**Catégorie C1**<br>Environnement<br>premier,<br>habitat et<br>commerce|**Catégorie C2**<br>Environnement<br>premier, habitat et<br>commerce|**Catégorie C3**<br>Environnement<br>premier, habitat et<br>commerce|
|**H2**||||||||
|FC 302|90-500 kW<br>380-500 V|Non|Non|150 m<br>(492 pi)|Non|Non|Oui|
|**H4**|90-710 kW<br>525-690 V|Non|Non|150 m<br>(492 pi)|Non|Non|Oui|

<span id="page-189"></span>

|**Filtre de type RFI**||**É**|**mission transm**|**ise**|**Ém**|**ission par rayonne**|**ment**|
|---|---|---|---|---|---|---|---|
|FC 302|90-500 kW|Non|150 m|150 m|Non|Oui|Oui|
||380-500 V||(492 pi)|(492 pi)||||
||90-710 kW<br>525-690 V|–|–|–|–|–|–|

**Tableau 10.41 Résultats des essais CEM (émission, immunité)**

## 10.15.2 Conditions d’émission

Conformément à la norme produit CEM EN/CEI 61800-3:2004 pour les variateurs à vitesse variable, les conditions CEM dépendent de l’environnement d’installation du variateur. Ces environnements ainsi que les conditions d’alimentation de tension secteur sont définis dans le Tableau 10.42.

Le variateur satisfait aux exigences CEM décrites dans la norme CEI/EN 61800-3 (2004)+AM1 (2011), catégorie C3, pour les équipements ayant un appel de courant supérieur à 100 A par phase, installé dans l’environnement second. Les essais de conformité sont réalisés avec un câble de moteur blindé de 150 m (492 pi).

|**Catégorie**<br>**(EN 61800-3)**|**Définition**|**Émission transmise**<br>**(EN 55011)**|
|---|---|---|
|C1|Environnement premier (habitat et commerce) avec une tension d’alimentation<br>inférieure à 1 000 V.|Classe B|
|C2|Environnement premier (habitat et commerce) avec une tension d’alimentation<br>inférieure à 1 000 V, qui n’est ni enfichable ni amovible, et dans lequel il est prévu<br>que le système soit installé ou mis en service par un professionnel.|Classe A groupe 1|
|C3|Environnement second (industriel) avec une tension d’alimentation inférieure à<br>1 000 V.|Classe A groupe 2|
|C4|Environnement second avec les éléments suivants :<br>**•** <sup>tension d’alimentation supérieure ou égale à 1 000 V ;</sup><br>**•** <sup>courant nominal supérieur ou égal à 400 A ;</sup><br>**•** <sup>à utiliser dans des systèmes complexes.</sup>|Aucune limite.<br>Un plan CEM doit être effectué.|

**Tableau 10.42 Conditions d’émission**

Lorsque les normes d’émissions génériques sont utilisées, les variateurs doivent être conformes aux limites indiquées dans le Tableau 10.43.

|**Environnement**|**Norme générique**|**Condition d’émission par conduction**|
|---|---|---|
|||**selon les limites indiquées dans la**|
|||**norme EN 55011**|
|Environnement premier|Norme EN/CEI 61000-6-3 concernant les émissions dans les|Classe B|
|(habitat et commerce)|environnements résidentiels, commerciaux et de l’industrie légère.||
|Environnement second|Norme EN/CEI 61000-6-4 concernant les émissions dans les|Classe A groupe 1|
|(environnement industriel)|environnements industriels.||

**Tableau 10.43 Limites de la norme générique d’émission**

<span id="page-190"></span>

## 10.15.3 Conditions d'immunité

Les conditions d'immunité des variateurs dépendent de l'environnement d'installation. Les exigences sont plus strictes pour l'environnement industriel que pour les environnements résidentiels et commerciaux. Tous les variateurs Danfoss sont conformes aux exigences des environnements industriels et résidentiels/commerciaux.

Pour documenter l'immunité contre les rafales transitoires, les essais suivants d'immunité ont été réalisés sur un variateur (avec options, le cas échéant), un câble de commande blindé et un boîtier de commande avec potentiomètre, un câble de moteur et un moteur. Les essais ont été effectués selon les normes de base suivantes. Pour plus de détails, voir le Tableau 10.44.

- **EN 61000-4-2 (CEI 61000-4-2) :** décharges électrostatiques (DES). Simulation de l'influence des décharges électrostatiques générées par le corps humain.

- **EN 61000-4-3 (CEI 61000-4-3) :** champ électromagnétique rayonné à modulation d'amplitude. Simulation de l'influence des radars, matériels de radiodiffusion et appareils de communication mobiles.

- **EN 61000-4-4 (CEI 61000-4-4) :** rafales. Simulation d'interférences provoquées par la commutation d'un contacteur, d'un relais ou de dispositifs analogues.

- **EN 61000-4-5 (CEI 61000-4-5) :** transitoires. Simulation de transitoires provoquées par la foudre dans des installations à proximité.

- **EN 61000-4-6 (CEI 61000-4-6) :** mode commun RF. simulation de l'influence d'équipement de transmission connecté par des câbles de raccordement.

|**Norme de base**|**Salves**<br>**CEI 61000-4-4**|**Surtension**<br>**CEI 61000-4-5**|**Décharge**<br>**électro-**<br>**statique**<br>**CEI**<br>**61000-4-2**|**Champ**<br>**électromagnétique par**<br>**rayonnement**<br>**CEI 61000-4-3**|**Tension mode**<br>**commun RF**<br>**CEI 61000-4-6**|
|---|---|---|---|---|---|
|**Critère d'acceptation**|**B**|**B**|**B**|**A**|**A**|
|Bus|4 kV CM|2 kV/2ΩDM<br>4 kV/12ΩCM|–|–|10 VRMS|
|Moteur|4 kV CM|4 kV/2Ω<sup>1)</sup>|–|–|10 VRMS|
|Frein|4 kV CM|4 kV/2Ω<sup>1)</sup>|–|–|10 VRMS|
|Répartition de la charge|4 kV CM|4 kV/2Ω<sup>1)</sup>|–|–|10 VRMS|
|Fils de commande|2 kV CM|2 kV/2Ω<sup>1)</sup>|–|–|10 VRMS|
|Bus standard|2 kV CM|2 kV/2Ω<sup>1)</sup>|–|–|10 VRMS|
|Fils du relais|2 kV CM|2 kV/2Ω<sup>1)</sup>|–|–|10 VRMS|
|Options d'application/bus|2 kV CM|2 kV/2Ω<sup>1)</sup>|–|–|10 VRMS|
|Câble LCP|2 kV CM|2 kV/2Ω<sup>1)</sup>|–|–|10 VRMS|
|Alimentation externe 24 V<br>CC|2 V CM|0,5 kV/2ΩDM<br>1 kV/12ΩCM|–|–|10 VRMS|
|Boîtier|–|–|8 kV AD<br>6 kV CD|10 V/m|–|

**Tableau 10.44 Schéma d'immunité CEM, plage de tension : 380-480/500 V, 525-600 V, 525-690 V**

1) Injection sur le blindage de câble.

AD : rejet d'air ; CD : décharge de contact ; CM : mode commun ; DM : mode différentiel.

<span id="page-191"></span>

## 10.15.4 Compatibilité CEM

**AVIS!**

## RESPONSABILITÉ DE L'OPÉRATEUR

**Conformément à la norme EN 61800-3 relative aux systèmes de variateur à vitesse variable, l'opérateur a pour responsabilité de veiller à la conformité CEM. Les fabricants peuvent offrir des solutions d'exploitation conformes à la norme. Les opérateurs sont chargés d'appliquer ces solutions et de payer les coûts associés.**

Il existe deux options pour assurer la compatibilité électromagnétique.

- Éliminer ou réduire au minimum les interférences émises à la source.

- Améliorer l'immunité aux interférences des dispositifs affectés par cette réception.

## Filtres RFI

L'objectif est d'obtenir des systèmes qui fonctionnent de façon stable sans interférences radioélectriques entre les composants. Pour atteindre un niveau d'immunité élevé, utiliser des variateurs équipés de filtres RFI haute qualité.

![](../_img/p0191-11.png){width=319px}

- 1 Transformateurs de courant 2 Isolation galvanique de l'interface de bus standard RS485 3 Commande de gâchette des hacheurs de freinage (IGBT) 4 Alimentation (SMPS), isolation du signal de V CC incluse, indiquant la tension du circuit intermédiaire

- 5 Isolation galvanique de l'option de secours de 24 V 6 Coupleur optoélectronique, module de freinage (en option) 7 Courant d'appel interne, RFI et circuits de mesure de la température.

- 8 Relais clients

**Illustration 10.28 Isolation galvanique**

**AVIS!**

## INTERFÉRENCES RADIOÉLECTRIQUES

**Dans un environnement résidentiel, ce produit peut provoquer des interférences radioélectriques, auquel cas des mesures d'atténuation supplémentaires peuvent être requises.**

**Conformité en matière d'isolation galvanique et de PELV** Toutes les bornes de relais et de commande des variateurs E1h-E4h sont conformes à la norme PELV (à l'exception des unités au sol sur trépied supérieures à 400 V).

L'isolation galvanique est obtenue en respectant les exigences en matière d'isolation renforcée avec les lignes de fuite et les distances correspondantes. Ces exigences sont décrites dans la norme EN 61800-5-1.

L'isolation électrique est fournie comme indiqué (voir l'Illustration 10.28). Les composants décrits sont conformes aux exigences en matière d'isolation galvanique et PELV.
