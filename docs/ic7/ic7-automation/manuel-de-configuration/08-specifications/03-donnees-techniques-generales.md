# 8.3 Données techniques générales

## 8.3.1 Côté réseau

**Tableau 15: Alimentation réseau**

|**Fonction**|**Données**|
|---|---|
|Tension d’alimentation (triphasée)|380-500 V CA ±10 %, -15 % à couple réduit, selon le type de moteur.|
|Types de réseau|TN, TT, IT (réseaux mis à la terre et non mis à la terre)<br>Pour plus de détails sur les paramètres liés aux types de réseaux, se reporter au guide<br>d’application.|
|Fréquence d’alimentation|45-65 Hz|
|Déséquilibre temporaire maximum entre<br>les phases réseau|3 % de la tension nominale, selon l’impédance du réseau.|
|Facteur de puissance réelle (λ)|≥ 0,9 nominal à charge nominale et alimentation 400 V CA|
|Facteur de puissance total|Proche de 1 (> 0,98)|
|Activation de l’alimentation d’entrée à par-|Fx02-Fx05 : Maximum 2 fois/min|
|tir d’un variateur déchargé|Fx06-Fx08 : Maximum 1 fois/min|
||Fx09-Fx12 : Maximum 1 fois toutes les 2 min|
|Environnement|Catégorie de surtension III/degré de pollution 2|

## 8.3.2 Sortie du moteur et données du moteur

**Tableau 16: Sortie du moteur (U, V, W)**

|**Fonction**|**Données**|
|---|---|
|Tension de sortie|0-100 % de la tension d’alimentation|
|Fréquence de sortie|0-590 Hz<sup>(1)(1)</sup>|

![](../_img/p0055-13.png){width=702px}

<span id="page-56"></span>

**Tableau 16: Sortie du moteur (U, V, W) - (suite)**

|**Fonction**|**Données**|
|---|---|
|Résolution de fréquence|0,001 Hz|
|Commutation sur la sortie|Illimitée|

_1) Dépend de la tension, du courant et du mode de commande._

## 8.3.3 Caractéristiques de couple

**Tableau 17: Caractéristiques de couple**

|**Fonction**||**Données**|
|---|---|---|
|Surcharge faible|Surcouple|110 % jusqu’à 60 s toutes les 10 minutes|
||Couple de crête – Couple de décrochage|140 % pendant 3 s|
|Surcharge élevée (à la va-<br>leur nominale HO1)|Surcouple|160 % pendant 60 s toutes les 10 minutes (Fx02-<br>Fx04)<sup>(1)(1)</sup>|
|||150 % pendant 60 s toutes les 10 minutes (Fx05-<br>Fx08)<sup>(1)</sup>|
|||150 % pendant 60 s toutes les 10 minutes (Fx09-<br>Fx12)|
||Couple de crête – Couple de décrochage|175-200 % pendant 3 s (Fx02-Fx05)|
|||170 % pendant 3 s (Fx06-Fx08)|
|||170 % pendant 3 s (Fx09-Fx12)|
|Temps de montée du|FVC+ (contrôle vectoriel du flux)|1 ms|
|couple|VVC+ (contrôle vectoriel de tension)|10 ms|

_1) Dans les limites thermiques_

## 8.3.4 Caractéristiques de contrôle

Toutes les caractéristiques de contrôle sont basées sur un moteur asynchrone 4 pôles dans les conditions suivantes :

- Le variateur a été configuré avec les données de la plaque signalétique du moteur.

- L’adaptation automatique au moteur a été effectuée.

- Le mode de contrôle moteur a été réglé sur FVC+.

**Tableau 18: Caractéristiques de contrôle**

|**Fonction**|**Données**||
|---|---|---|
||**Aucun retour vitesse**|**Avec retour vitesse**|
|Vitesse minimale avec couple nominal|15 tr/min|0 tr/min|
|Vitesse maximale avec puissance nominale|4 000 tr/min|4 000 tr/min|
|Précision de vitesse moyenne|±5 tr/min|±0,2 tr/min|
|Précision de couple moyenne|±4 %|±4 %|

<span id="page-57"></span>

## 8.3.5 E/S de commande

### 8.3.5.1 Vue d’ensemble

Ce chapitre traite des caractéristiques générales des E/S de commande. Le nombre réel d’E/S de commande dépend de la configuration de la section de commande.

La configuration standard des variateurs de fréquence est :

- Alimentation de secours externe 24 V

- Entrée de sécurité double canal, avec isolation galvanique

- Signal de retour STO

Lorsque Basic I/O (+BDBA) est installé, les E/S supplémentaires suivantes sont prises en charge :

- 4 entrées digitales

- 2 E/S digitales (sélectionnées par l’utilisateur)

- 2 entrées analogiques (tension ou courant)

- 1 sortie analogique (courant)

- 2 sorties relais (NF/NO)

- Référence 24 V et 10 V pour les E/S digitales et analogiques

Sauf indication contraire, toutes les entrées et sorties de commande sont isolées galvaniquement PELV de la tension d’alimentation et d’autres bornes haute tension.

### 8.3.5.2 Entrée analogique

Les entrées et sorties de commande sont isolées galvaniquement PELV de la tension d’alimentation et d’autres bornes haute tension, sauf indication contraire.

**Tableau 19: Entrée analogique**

|**Fonction**|**Données**|
|---|---|
|Modes d’entrée|Courant ou tension<sup>(1)(1)</sup>|
|Mode tension|Plage de tension : -10 V à 10 V (évolutif)|
||Impédance d’entrée : 10 kΩ|
||Tension maximale : +12 V/-12 V|
|Mode courant|l<br>Plage de courant : 0/4-20 mA (échelonnable)<br>l<br>Impédance d’entrée : 200 Ω<br>l<br>Intensité maximale : 24 mA|
|Résolution|0,1 % de l’échelle totale|
|Précision|1 % de l’échelle totale|
|Largeur de bande|440 Hz|
|Temps de réaction|< 1 ms|
|Prise en charge du capteur de température<sup>(2)(2)</sup>|Pt1000, Ni1000, KTY81, KTY82, KTY84, PTC|

_1) La sélection s’effectue dans le logiciel. Pour plus d’informations, se reporter au guide d’application._

_2) Une isolation externe du capteur est nécessaire pour être conforme à PELV._

<span id="page-58"></span>

### 8.3.5.3 Sortie analogique

Les entrées et sorties de commande sont isolées galvaniquement PELV de la tension d’alimentation et d’autres bornes haute tension, sauf indication contraire.

**Tableau 20: Sortie analogique**

|**Fonction**|**Données**|
|---|---|
|Plage de sortie : Courant|0/4-20 mA|
|Résistance de charge minimale à GND|500 Ω|
|Résolution|0,1 % de l’échelle totale|
|Précision|1 % de l’échelle totale|
|Largeur de bande|440 Hz|
|Temps de réaction|< 1 ms|

### 8.3.5.4 Entrée impulsions/codeur et digitale

Les entrées et sorties de commande sont isolées galvaniquement PELV de la tension d’alimentation et d’autres bornes haute tension, sauf indication contraire.

**Tableau 21: Entrée impulsions/codeur et digitale**

|**Fonction**||**Données**|
|---|---|---|
|Entrée digitale|Logique|PNP ou NPN sélectionnable|
||Niveaux de tension|0/24 V|
||PNP|l<br>« 0 » : <5 V CC|
|||l<br>« 1 » : >11 V CC|
||NPN|l<br>« 0 » : >19 V CC|
|||l<br>« 1 » : <13 V CC|
||Tension maximale autorisée|30 V CC|
||Résistance interne|4,8 kΩ|
|Entrée thermistance|PTC<sup>(1)(1)</sup>|1,5-4 kΩ|
|Entrée codeur/impulsions|Plage de fréquences d’impulsion|0-110 kHz|
||Cycle d’utilisation minimum|40 %|
||Précision|l<br>Résolution de position : 24 bits|
|||l<br>Résolution de vitesse : 24 bits|

_1) Une isolation externe du capteur est nécessaire pour être conforme à la norme PELV._

### 8.3.5.5 Sortie impulsions et digitale

Les entrées et sorties de commande sont isolées galvaniquement PELV de la tension d’alimentation et d’autres bornes haute tension, sauf indication contraire.

**Tableau 22: Sortie impulsions et digitale (24 V)**

|**Fonction**|**Données**|
|---|---|
|Niveau de tension|0/24 V|
|Charge de sortie maximale (radiateur/source)|50 mA|
|Plage de fréquences – Sortie impulsions|1-100 kHz|

<span id="page-59"></span>

**Tableau 22: Sortie impulsions et digitale (24 V) - (suite)**

|**Fonction**|**Données**|
|---|---|
|Charge maximale|1 kΩ|
|Charge capacitive maximale à la fréquence maximale|10 nF|
|Précision de la sortie impulsions|0,1 % de l’échelle totale|
|Résolution de la sortie impulsions|>12 bits|

### 8.3.5.6 Sortie relais

Les relais assurent l’isolation PELV de la tension d’alimentation, d’autres bornes haute tension et le contrôle basse tension.

**Tableau 23: Sortie relais**

|**Fonction**|**Données**|
|---|---|
|Configuration de relais|SPDT (NO/NF)|
|Charge max. sur les bornes (AC-1) : Charge résistive|250 V CA, 2 A|
|Charge max. sur les bornes (AC-15) : Charge inductive à cosφ=0,4|250 V CA, 0,2 A|
|Charge max. sur les bornes (DC-1) : Charge résistive|80 V CC, 2 A|
|Charge max. sur les bornes (DC-13) : Charge inductive|24 V CC, 0,1 A|
|Charge minimale|24 V CC, 10 mA|
||24 V CA, 20 mA|
|Nombre nominal de cycles (à une charge résistive de 2 A)|400 000 commutations|

### 8.3.5.7 Tensions auxiliaires

Les variateurs peuvent avoir plusieurs sources d’alimentation, ce qui doit être pris en compte lors de leur utilisation. Pour plus d’informations sur les mesures de sécurité nécessaires, se reporter aux guides d’installation, de sécurité et d’utilisation spécifiques au produit.

Les sorties de tension auxiliaire sont utilisées comme référence pour les entrées analogiques et digitales. Si l’alimentation réseau est coupée, l’entrée auxiliaire 24 V est également utilisée comme source de secours pour les connexions de commande et de bus de terrain. Toutes les tensions de sortie doivent être de classe 2.

**Tableau 24: Tensions auxiliaires**

|**Fonction**||**Données**|
|---|---|---|
|Alimentation externe 24 V (X61)|Tension d’alimentation|24 V ±10 %|
||Courant d’entrée maximum|2 A|
|Sortie 24 V, sécurité fonctionnelle (X31,|Tension de sortie|24 V ±15 %|
|X32)|Charge maximale|100 mA|
|Sortie 10 V – E/S de base (+BDBA)|Tension de sortie|10 V +2 %|
||Charge maximale|10 mA|
|Sortie 24 V – E/S de base (+BDBA)|Tension de sortie|24 V ±20 %|
||Charge maximale|150 mA|

<span id="page-60"></span>

## 8.3.6 Sécurité fonctionnelle

### 8.3.6.1 Normes et performances en matière de sécurité fonctionnelle

Toutes les fonctions de sécurité des variateurs de fréquence iC7-Automation répondent aux exigences des normes répertoriées dans ce chapitre. Pour plus de détails sur les fonctions de sécurité fonctionnelle des variateurs de fréquence iC7-Automation, se reporter au _Manuel d’utilisation de la sécurité fonctionnelle des variateurs de fréquence de la série iC7_ .

**Tableau 25: Normes de sécurité fonctionnelle**

|**Directive ou norme**||**Version**|
|---|---|---|
|**Directives européennes**|Directive Machines (2006/42/CE)|EN ISO 13849-1:2015, EN ISO 13849-2:2012|
|||EN CEI 61800-5-2:2007|
||Directive CEM (2014/30/UE)|EN CEI 61800-3:2018 – second environne-<br>ment|
|||EN CEI 61326-3-1:2017|
||Directive basse tension (2014/35/UE)|EN CEI 61800-5-1:2017|
|**Normes de sécurité**|Sécurité des machines|EN ISO 13849-1:2015, CEI 60204-1:2018|
||Sécurité fonctionnelle|CEI 61508-1:2010, CEI 61508-2:2010,<br>EN CEI 61800-5-2:2017|
|**Fonction de sécurité**|**STO, non évolutif (+BEF1)**<br>l<br>EN CEI 61800-5-2:2017 Safe Torque Off<br>l<br>CEI 60204-1:2018 Catégorie d’arrêt 0|(STO)|
||**STO, SS1-t, bus de terrain (+BEF2)**<br>l<br>EN CEI 61800-5-2:2017 Safe Torque Off<br>l<br>CEI 60204-1:2018 Catégorie d’arrêt 0, C|(STO), Arrêt de sécurité 1 (SS1-t)<br>atégorie d’arrêt 1|

**Tableau 26: Performances de sécurité fonctionnelle**

|**Données**|**Valeur**||
|---|---|---|
||**STO, non évolutif (+BEF1)**|**STO, SS1-t, bus de terrain**<br>**(+BEF2)**|
|**CEI 61508:2010**|||
|Niveau d’intégrité de sécurité|Jusqu’à SIL 3|Jusqu’à SIL 3|
|Intervalle maximal des test de diagnostic pour le niveau d’intégrité|SIL 3 : 3 mois||
|de sécurité associé|SIL 2 : 12 mois||
|Tolérance aux défaillances du matériel (HFT)|1|1|
|Classement du sous-système|Type A|Type B|
|Probabilité moyenne de pannes dangereuses sur demande (PF-<br>Davg)|<5-10<sup>-4</sup>|<1,5*10<sup>-4(1)(1)(2)(2)</sup>|
|Fréquence moyenne de pannes dangereuses par heure (1/h) (PFH)|<8*10<sup>-9</sup>|<7,5*10<sup>-9(1)(2)</sup>|
|Intervalle des essais de validité (T1)|20 ans|20 ans|
|Durée de mission (TM)|20 ans|20 ans|
|**ISO 13849-1:2015**|||
|Catégorie|Cat. 3|Cat. 3|
|Couverture du test (fonctionnel) de diagnostic|>90 %|>90 %|

<span id="page-61"></span>

**Tableau 26: Performances de sécurité fonctionnelle - (suite)**

|**Données**|**Valeur**||
|---|---|---|
||**STO, non évolutif (+BEF1)**|**STO, SS1-t, bus de terrain**<br>**(+BEF2)**|
|Niveau de performance (PL)|Jusqu’à PL e|Jusqu’à PL e|
|Intervalle maximal des tests de diagnostic pour le niveau de per-|PL e : 3 mois|–|
|formance associé|PL d : 12 mois|–|
|Durée moyenne de fonctionnement avant défaillance (MTTFD)|Élevée (100 ans par canal)|Élevée (> 100 ans)|
|Temps de réaction en cas de défaut (FRT)|<30 ms|<40 ms|
|Temps de réponse (de l’entrée à l’état de sécurité)|<30 ms<sup>(3)(3)</sup>|<30 ms<sup>(3)</sup>|
|Mode de fonctionnement|Demande élevée, demande<br>faible|Demande élevée, demande<br>faible|

_1) Au niveau de la mer_

_2) Les essais de validité peuvent uniquement être effectués dans les installations Danfoss lorsque le variateur est reconditionné._

_3) Temps de réponse entre l’entrée et la sortie avec des câbles blindés. Sinon, un maximum de 20 ms peut être ajouté à cette valeur dans les conditions CEM les plus défavorables._

### 8.3.6.2 E/S de sécurité fonctionnelle

Les entrées et sorties de commande sont isolées galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension, sauf indication contraire.

**Tableau 27: Entrées digitales 24 V sur les borniers d’E/S de sécurité X31, X32**

|**Fonction**||**Données**|
|---|---|---|
|Entrée digitale (unilatérale/flottante)|Logique|PNP|
||Niveau de tension|0-24 V CC|
||Niveau de tension, 0 logique PNP|<5 V|
||Niveau de tension, 1 logique PNP|>11 V|
||Tension maximale sur l’entrée au niveau de<br>l’état fonctionnel|30 V|
||Tension maximale sur l’entrée au niveau de<br>l’état de sécurité|60 V|
||Courant d’entrée|8 mA > Ic> 5 mA à 24 V|
||Résistance interne équivalente|3 kΩ < Ri < 4,7 kΩ à 24 V|
||Isolation|Fonctionnel|
||Protection contre l’inversion de polarité|Oui|
||Courant d’entrée maximal à l’état désactivé|< 2 mA|

**Tableau 28: Sorties digitales 24 V pour retour STO**

|**Fonction**|**Données**|
|---|---|
|Type de sortie|Radiateur/source|
|Tension nominale|Collecteur ouvert 24 V CC/60 V maximum|
|Courant nominal|50 mA|
|Isolation|Oui|

<span id="page-62"></span>

**Tableau 28: Sorties digitales 24 V pour retour STO - (suite)**

|**Fonction**|**Données**|
|---|---|
|Protection surcharge|Oui|
|Protection contre l’inversion de polarité|Oui|
|Tension d’état activé|>17,4 V|
|Courant de fuite à l’état désactivé|0,1 mA|

## 8.3.7 Carte de l’interface

La carte de l’interface assure une connexion au panneau de commande et aux options d’extension fonctionnelle du variateur de fréquence.

**Tableau 29: Caractéristiques de la carte de l’interface**

|**Fonction**|**Données**||
|---|---|---|
|Carte mémoire|Types pris en charge|microSD, microSDHC, microSDXC|
|Horloge temps réel|Format heure|l<br>Année, mois, jour, jour de la semaine, heures, minutes,<br>secondes|
|||l<br>Correction d’année bissextile|
||Précision|Supérieur à 30 ppm/2,6 s/jour|
||Batterie de secours|Batterie à pile bouton échangeable Panasonic BR1632A (3 V,<br>125 °C).<sup>(1)(1)</sup>|
||Dispositif de surveillance de<br>batterie|Oui|
||Durée de vie prévue de la batte-<br>rie|> 9 ans, selon la température|

_1) Remplacer la batterie par une batterie Panasonic de type BR1632A/DBN. Seul du personnel qualifié peut remplacer la batterie._

## 8.3.8 Conditions ambiantes

### 8.3.8.1 Vue d’ensemble

Le variateur de fréquence est conçu pour être installé et utilisé dans des environnements protégés contre les intempéries. Les indices de protection disponibles sont :

- IP20/UL type ouvert (châssis FA02-FA12)

- IP21/UL type 1 (châssis FK06-FK12)

- IP54/IP55/UL type 12 (châssis FB09-FB12)

Les conditions sont données pour :

- Transport (voir <u>8.3.8.3 Conditions ambiantes pendant le transport)</u>

- Stockage (voir <u>8.3.8.2 Conditions ambiantes pendant le stockage)</u>

- Fonctionnement (voir <u>8.3.8.4 Conditions ambiantes pendant le fonctionnement)</u>

### 8.3.8.2 Conditions ambiantes pendant le stockage

Les environnements utilisés comme référence pour les critères de conception sont décrits dans la norme CEI 60721-3-1:2019, sauf indication contraire. Les références basées sur la norme CEI/EN 61800-2 sont indiquées entre parenthèses.

<span id="page-63"></span>

**Tableau 30: Conditions ambiantes pendant le stockage**

|**Fonction**|**Données**|
|---|---|
|Température ambiante|-40...+55 °C (-40...+131 °F), 70 °C (158 °F) pendant 4 mois maxi-|
||mum|
|Condition climatique|1K21 (1K4), 95 % maximum sans condensation|
|Substances chimiquement actives|1C2 (1C2)|
|Particules solides (non conductrices)|1S12 (1S12)|
|Vibration|1M11 (1M11)|
|Chocs|1M11 (1M11)|
|Environnement biologique|1B2 (1B12)|

### 8.3.8.3 Conditions ambiantes pendant le transport

Les environnements utilisés comme référence pour les critères de conception sont décrits dans la norme CEI 60721-3-2:2018, sauf indication contraire. Les références basées sur la norme CEI/EN 61800-2 sont indiquées entre parenthèses.

**Tableau 31: Conditions ambiantes pendant le transport**

|**Fonction**|**Données**|
|---|---|
|Température ambiante|-40...+70 °C (-40...+158 °F)|
|Condition climatique|2K11 (2K2), 95 % maximum sans condensation|
|Substances chimiquement actives|2C2 (2C2)|
|Particules solides (non conductrices)|2S5 (2S5)|
|Vibration|2M5 (2M5)|
|Chocs|2M5 (2M5)|
||En cas d’installation sur l’équipement : 2M4 (2M4)|
|Environnement biologique|2B1 (2B1)|

### 8.3.8.4 Conditions ambiantes pendant le fonctionnement

Les environnements utilisés comme référence pour les critères de conception sont décrits dans la norme CEI 60721-3-3:2019, sauf indication contraire. Les références basées sur la norme CEI/EN 61800-2 sont indiquées entre parenthèses.

**Tableau 32: Conditions ambiantes pendant le fonctionnement**

|**Fonction**|**Données**|
|---|---|
|Température ambiante|Moyenne sur 24 heures : -30...+45 °C (-22...+113 °F)<sup>(1)(1)</sup>|
||Fonctionnement pendant 1 heure : -30...+50 °C (-22...+122 °F)<sup>(1)</sup>|
||Avec déclassement : -30...+60 °C (-22...+140 °F)|
||En mode incendie : -30...+70 °C (-22... +158 °F)|
|Condition climatique|3K22 (3K3), 95 % maximum sans condensation<sup>(2)(2)</sup>|
|Substances chimiquement actives|l<br>C3 (P1) Moyen – variateurs non tropicalisés (3C2)<br>l<br>C4 (P2) Élevé – tropicalisés (3C3)<br><br>IP20/UL type ouvert et IP21/UL type 1 installés dans une<br>armoire|
||<br>IP54/IP55/UL type 12|

<span id="page-64"></span>

**Tableau 32: Conditions ambiantes pendant le fonctionnement - (suite)**

|**Fonction**|**Données**|
|---|---|
|Particules solides (non conductrices)|3S6 (3S2)|
|Vibration|3M12 (3M4)|
|Chocs|3M12 (3M4)|
|Environnement biologique|3B1 (3B1)|
|Altitude max. au-dessus du niveau de la mer|Sans déclassement : 1 000 m (3 300 pi)|
||Avec déclassement :|
||l<br>Réseaux TN/TT (mis à la terre) : 4 400 m (14 400 pi)|
||l<br>IT (réseaux non mis à la terre) : 2 000 m (6 600 pi) pour<br>conformité PELV.|

_1) La température maximale est inférieure de 5 °C (9 °F) pour les châssis Fx09-Fx12 en mode surcharge faible._

_2) Assurer un taux maximum de variation de température de 0,1 °C/min pour éviter la condensation._

## 8.3.9 Temps de décharge

Le temps de décharge est le temps nécessaire pour décharger les condensateurs du bus CC du variateur après la déconnexion de toutes les sources d’alimentation externes.

|**Châssis**|**Temps d’attente minimum (min)**|
|---|---|
|Fx02-Fx03|5|
|Fx04-Fx08|15|
|Fx09-Fx10|20|
|Fx11-Fx12|40|
