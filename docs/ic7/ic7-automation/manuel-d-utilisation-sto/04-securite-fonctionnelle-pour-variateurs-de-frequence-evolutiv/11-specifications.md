# 4.11 Spécifications

## 4.11.1 Normes et performances en matière de sécurité fonctionnelle

Toutes les fonctions de sécurité des variateurs de fréquence iC7 répondent aux exigences des normes répertoriées dans ce chapitre.

**Tableau 40: Normes et performances en matière de sécurité fonctionnelle**

|**Directive ou norme**||**Version**|
|---|---|---|
|**Directives européennes**|Directive Machines (2006/42/CE)|EN ISO 13849-1:2015, EN ISO 13849-2:2012|
|||EN CEI 61800-5-2:2007|
||Directive CEM (2014/30/UE)|EN CEI 61800-3:2018 – second environne-|
|||ment|
|||EN CEI 61326-3-1:2017|
||Directive basse tension (2014/35/UE)|EN CEI 61800-5-1:2017|

<span id="page-56"></span>

**Tableau 40: Normes et performances en matière de sécurité fonctionnelle -** (suite)

|**Directive ou norme**||**Version**|
|---|---|---|
|**Normes de sécurité**|Sécurité des machines|EN ISO 13849-1:2015, CEI 60204-1:2018|
||Sécurité fonctionnelle|CEI 61508-1:2010, CEI 61508-2:2010,<br>CEI 61508-3:2010, EN CEI 61800-5-2:2017|
|**Fonction de sécurité**||EN CEI 61800-5-2:2017 Safe Torque<br>Off (STO), Arrêt de sécurité 1 (SS1-t)|
|||CEI 60204-1:2018 Catégorie d’arrêt 0, Caté-<br>gorie d’arrêt 1|
|**Performance de sécurité**|**CEI 61508:2010**||
||Niveau d’intégrité de sécurité|SIL 3|
||Tolérance aux défauts du matériel (HFT)|1|
||Classement du sous-système|Type B|
||Probabilité moyenne de pannes dange-<br>reuses sur demande (PFDavg)<sup>(1)(1)(2)(2)</sup>|< 1,5*10<sup>-4</sup>|
||Fréquence moyenne de pannes dange-<br>reuses par heure (1/h) (PFH)<sup>(1)(2)</sup>|< 7,5*10<sup>-9</sup>|
||Intervalle des essais de validité (T1)|20 ans|
||Durée de mission (TM)|20 ans|
||**ISO 13849-1:2015**||
||Catégorie|Cat. 3|
||Niveau de performance (PL)|PL e|
||Durée moyenne de fonctionnement avant<br>défaillance (MTTFD)|Élevée (> 100 ans)|
||Couverture du diagnostic (DCavg)|>90 %|
|**Temps de réaction**|Temps de réaction en cas de défaut (FRT)|<40 ms|
|**Temps de réponse**|Temps de réponse (de l’entrée à l’état de sé-<br>curité)|<30 ms<sup>(3)</sup>|
|**Mode de fonctionnement**||Demande élevée, demande faible|

_1) Au niveau de la mer_

_2) Les essais de validité peuvent uniquement être effectués dans les installations Danfoss lorsque le variateur est reconditionné._

_3) Temps de réponse entre l’entrée et la sortie avec des câbles blindés. Sinon, un maximum de 20 ms peut être ajouté à cette valeur dans les conditions CEM les plus défavorables._

## 4.11.2 Caractéristiques techniques

**Tableau 41: Entrée digitale 24 V pour les variateurs de fréquence avec STO, SS1-t et prise en charge du bus de terrain de sécurité (+BEF2)**

|**Fonction**|**Données**|
|---|---|
|Type d’entrée|À une seule extrémité/flottante|
|Logique|PNP|
|Niveau de tension|0-24 V CC|
|Niveau de tension, logique 0 PNP|<5 V|
|Niveau de tension, logique 1 PNP|>11 V|

<span id="page-57"></span>

**Tableau 41: Entrée digitale 24 V pour les variateurs de fréquence avec STO, SS1-t et prise en charge du bus de terrain de sécurité (+BEF2) -** (suite)

|**Fonction**|**Données**|
|---|---|
|Tension maximale sur l’entrée au niveau de l’état fonctionnel|30 V|
|Tension maximale sur l’entrée au niveau de l’état de sécurité|60 V|
|Courant d’entrée|8 mA > Ic> 5 mA à 24 V|
|Résistance interne équivalente|3 kΩ < Ri < 4,7 kΩ à 24 V|
|Isolation|Fonctionnel|
|Protection contre l’inversion de polarité|Oui|
|Courant d’entrée maximal à l’état désactivé|< 2 mA|

**Tableau 42: Sorties digitales 24 V pour retour STO**

|**Fonction**|**Données**|
|---|---|
|Type de sortie|Radiateur/source|
|Tension nominale|Collecteur ouvert 24 V CC/60 V maximum|
|Courant nominal|50 mA|
|Isolation|Oui|
|Protection surcharge|Oui|
|Protection contre l’inversion de polarité|Oui|
|Tension à l’état ON|>17,4 V|
|Courant de fuite dans l’état désactivé|0,1 mA|

**Tableau 43: Tensions auxiliaires**

|**Fonction**||**Données**|
|---|---|---|
|Sortie 24 V, sécurité fonctionnelle (X33)|Tension de sortie|24 V ±15 %|
||Charge maximale|100 mA|

## 4.11.3 Conditions de fonctionnement

**Tableau 44: Conditions de fonctionnement pour la sécurité fonctionnelle**

|**Fonction**|**Données**|
|---|---|
|Température de fonctionnement|Selon les spécifications du variateur de fréquence.|
|Température de stockage|-40 °C...+70 °C (-40 °F...+158 °F)|
|Humidité relative de l’air|Selon les spécifications du variateur de fréquence (sans condensation).|
|Altitude de fonctionnement|Selon les spécifications du variateur de fréquence.|
|Conditions environnementales|Le produit doit être installé dans un environnement conforme à la norme<br>EN CEI 61800-5-1:2017 Degré de pollution 2 – sans condensation.|
||Pour les environnements de degré de pollution 2 avec condensation, le pro-<br>duit doit être installé dans une armoire IP54/NEMA 12 conformément à la norme<br>EN CEI 60529 AMD 2:2013 ou équivalente.|

<span id="page-58"></span>

Vérifier les conditions de fonctionnement de chaque variateur dans le manuel de configuration ou le manuel d’utilisation spécifique au produit. Les dernières versions des manuels de produit Danfoss peuvent être téléchargées sur <u>[https://www.danfoss.com/en/service-and-](https://www.danfoss.com/en/service-and-support/documentation/) [support/documentation/.](https://www.danfoss.com/en/service-and-support/documentation/)</u>

## 4.11.4 Spécifications des câbles

**Tableau 45: Dimensionnement des câbles pour les connecteurs X31, X32**

|**Type de fil**|**Section [mm**<sup>**2**</sup>**(AWG)]**|**Longueur de dénudage [mm (po)]**|
|---|---|---|
|Solide|0,5-1,5 (24-16)|10 (0,4)|
|Flexible|0,5-1,5 (24-16)|10 (0,4)|
|Flexible avec embout sans manchon en|0,5-1,5 (24-16)|10 (0,4)|
|plastique|||
|Flexible avec embout et manchon en plas-|0,5 (24)|10 (0,4)|
|tique|||

<span id="page-59"></span>

<span id="page-60"></span>

![](../_img/p0060-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.
