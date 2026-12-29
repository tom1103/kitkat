# 11 Options et accessoires

## 11.1 Options de communication

#### 11.2.1.1 Isolation galvanique dans le MCB 101

   - VLT<sup>®</sup> PROFIBUS DP V1 MCA 101

   - VLT<sup>®</sup> DeviceNet MCA 104

   - VLT<sup>®</sup> CAN Open MCA 105

   - VLT<sup>®</sup> EtherCAT MCA 124

   - Convertisseur VLT<sup>®</sup> PROFIBUS MCA 114

   - VLT<sup>®</sup> PROFINET MCA 120

   - VLT<sup>®</sup> EtherNet/IP MCA 121

   - VLT<sup>®</sup> Modbus TCP MCA 122

   - VLT<sup>®</sup> POWERLINK MCA 122

   - Convertisseur VLT<sup>®</sup> DeviceNet MCA 194

- 11.2 E/S, options de retour et de sécurité

- 11.2.1 Module d'option d'E/S à usage général MCB 101 VLT<sup>®</sup>

Le MCB 101 est utilisé pour l'extension d'entrées et de sorties digitales et analogiques des FC 301 et FC 302.

Installer MCB 101 dans l'emplacement B de l'VLT<sup>®</sup> AutomationDrive.

Contenu :

- Module d'option MCB 101

- Fixation étendue pour LCP

- Protection borniers

![](_img/p0155-24.png){width=307px}

**Illustration 11.1 Option MCB 101**

Les entrées digitales et analogiques sont isolées galvaniquement des autres entrées et sorties du MCB 101 et de la carte de commande du variateur de fréquence. Les sorties digitales et analogiques du MCB 101 sont isolées galvaniquement des autres entrées et sorties du MCB 101, mais pas de celles de la carte de commande du variateur de fréquence.

Si les entrées digitales 7, 8 ou 9 doivent être activées à l'aide d'une alimentation interne de 24 V (borne 9), la connexion entre les bornes 1 et 5, représentée sur l'Illustration 11.2, doit être effectuée.

![](_img/p0155-28.png){width=298px}

**Illustration 11.2 Schéma de principe**

<span id="page-156"></span>

#### Options et accessoires

#### Manuel de configuration

|Entrée digitale - Borne X30/1-4||
|---|---|
|Nombre d'entrées digitales|3|
|N° de borne|X30.2,X30.3,X30.4|
|Logique|PNP ou NPN|
|Niveau de tension|0-24 V CC|
|Niveau de tension,« 0 » logique PNP(terre = 0 V)|< 5 V CC|
|Niveau de tension,« 1 » logique PNP(terre = 0 V)|> 10 V CC|
|Plage de tension,« 0 » logique NPN(terre = 24 V)|< 14 V CC|
|Plage de tension,« 1 » logique NPN(terre = 24 V)|> 19 V CC|
|Tension maximale sur l'entrée|28 V continu|
|Plage de fréquence d'impulsion|0-110 kHz|
|Cycle d'utilisation,durée d'impulsion min.|4,5 ms|
|Impédance d'entrée|> 2 kΩ|
|Entrée analogique - Borne X30/11,12||
|Nombre d'entrées analogiques|2|
|N° de borne|X30.11,X30.12|
|Modes|Tension|
|Niveau de tension|0-10 V|
|Impédance d'entrée|> 10 kΩ|
|Tension max.|20 V|
|Résolution des entrées analogiques|10 bits(signe +)|
|Précision des entrées analogiques|Erreur max. 0,5 % de l'échelle totale|
|Largeur de bande|FC 301: 20 Hz/FC 302 : 100 Hz|
|Sorties digitales - Borne X30/6,7||
|Nombre de sorties digitales|2|
|N° de borne|X30.6,X30.7|
|Niveau de tension à la sortie digitale/en fréquence|0-24 V|
|Courant de sortie max.|40 mA|
|Charge max.|≥ 600 Ω|
|Charge capacitive max.|< 10 nF|
|Fréquence de sortie minimale|0 Hz|
|Fréquence de sortie maximale|≤ 32 kHz|
|Précision de la sortie en fréquence|Erreur max. : 0,1 % de l'échelle totale|
|Sortie analogique - Borne X30/8||
|Nombre de sorties analogiques|1|
|N° de borne|X30.8|
|Plage de courant de la sortie analogique|0-20 mA|
|Charge max. à la terre - sortie analogique|500 Ω|
|Précision de la sortie analogique|Erreur max. : 0,5 % de l'échelle totale|
|Résolution de la sortie analogique|12 bits|

### 11.2.2 Option de codeur VLT<sup>®</sup> MCB 102

Le module codeur peut être utilisé comme source du retour pour le contrôle de flux en boucle fermée (1-02 Source codeur arbre moteur) et pour la commande de vitesse en boucle fermée (7-00 PID vit.source ret.). Configurer l'option de codeur dans le groupe de paramètres 17-** Opt retour codeur.

#### Utilisé pour :

-

   - Boucle fermée VVC<sup>plus</sup>

- Commande de vitesse du vecteur de flux

-

-

- Commande de couple du vecteur de flux

- Moteur à aimant permanent

<span id="page-157"></span>

Types de codeurs pris en charge : Codeur incrémental : type TTL 5 V, RS-422, fréquence max. : 410 kHz Codeur incrémental : 1 Vpp, sinus-cosinus Codeur Hiperface<sup>®</sup> : absolu et sinus-cosinus (Stegmann/SICK) Codeur EnDat : absolu et sinus-cosinus (Heidenhain), prend en charge la version 2.1 Codeur SSI : absolu

**AVIS!**

**Il est recommandé d'utiliser des codeurs incrémentaux avec des moteurs PM du fait du risque de polarité.**

**AVIS!**

**Il est vivement recommandé de toujours alimenter le codeur via le MCB 102. Il conviendra d'éviter d'utiliser une alimentation externe pour le codeur.**

#### Moniteur codeur :

Les 4 canaux du codeur (A, B, Z et D) sont surveillés : circuit ouvert et court-circuit peuvent être détectés. Pour chaque canal, un voyant vert s'allume lorsque le canal fonctionne correctement.

**AVIS!**

**Les voyants sont uniquement visibles lorsque le LCP est démonté. La réaction en cas d'erreur du codeur peut être sélectionnée au par. 17-61 Surveillance signal codeur : [0] Désactivé, [1] Avertissement ou [2] Alarme.**

#### Lorsque le kit d’option codeur est commandé séparément, il comprend :

- Option codeur MCB 102

- Fixation LCP et protection borniers plus grandes

L'option codeur ne prend pas en charge les variateurs de fréquence FC 302 fabriqués avant la semaine 50 de l'année 2004. Version logiciel min. : 2.03 (15-43 Version logiciel)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Connector Designation X31</strong></th><th><strong>Codeur incrémental</strong><br><strong>(se reporter à l'Illustration 11.3)</strong></th><th><strong>Codeur SinCos Hiperface</strong><sup>®</sup><br><strong>(se reporter à l'Illustration 11.4)</strong></th><th><strong>Codeur EnDat</strong></th><th><strong>Codeur SSI</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>NF</td><td></td><td></td><td>24 V*</td><td>Sortie 24 V (21-25 V, Imax : 125 mA)</td></tr>
<tr><td>2</td><td>NF</td><td>8 V CC</td><td></td><td></td><td>Sortie 8 V (7-12 V, Imax : 200 mA)</td></tr>
<tr><td>3</td><td>5 V CC</td><td></td><td>5 V CC</td><td>5 V*</td><td>Sortie 5 V (5 V ±5 %, Imax : 200 mA)</td></tr>
<tr><td>4</td><td>GND</td><td></td><td>GND</td><td>GND</td><td>GND</td></tr>
<tr><td>5</td><td>Entrée A</td><td>+COS</td><td>+COS</td><td></td><td>Entrée A</td></tr>
<tr><td>6</td><td>Entrée inv A</td><td>REFCOS</td><td>REFCOS</td><td></td><td>Entrée inv A</td></tr>
<tr><td>7</td><td>Entrée B</td><td>+SIN</td><td>+SIN</td><td></td><td>Entrée B</td></tr>
<tr><td>8</td><td>Entrée inv B</td><td>REFSIN</td><td>REFSIN</td><td></td><td>Entrée inv B</td></tr>
<tr><td>9</td><td>Entrée Z</td><td>+Données RS-485</td><td>Horloge sortie</td><td>Horloge sortie</td><td>Entrée Z OU +Données RS-485</td></tr>
<tr><td>10</td><td>Entrée inv Z</td><td>-Données RS-485</td><td>Horloge sortie inv.</td><td>Horloge sortie inv.</td><td>Entrée Z OU -Données RS-485</td></tr>
<tr><td>11</td><td>NF</td><td>NF</td><td>Entrée données</td><td>Entrée données</td><td>Usage ultérieur</td></tr>
<tr><td>12</td><td>NF</td><td>NF</td><td>Entrée données inv.</td><td>Entrée données inv.</td><td>Usage ultérieur</td></tr>
<tr><td colspan="2">Max. 5 V sur X31.5-12</td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

**Tableau 11.1 Connexions du codeur**

* Alimentation du codeur : voir les données sur le codeur

<span id="page-158"></span>

#### Manuel de configuration

![](_img/p0158-02.png){width=307px}

![](_img/p0158-03.png){width=132px}

![](_img/p0158-04.png){width=305px}

![](_img/p0158-05.png){width=121px}

![](_img/p0158-06.png){width=159px}

**Illustration 11.5 Sens de rotation**

**Illustration 11.3 Codeur incrémental**

### 11.2.3 Option du résolveur VLT<sup>®</sup> MCB 103

**AVIS!**

**Longueur max. de câble 150 m.**

![](_img/p0158-12.png){width=383px}

L'option résolveur MCB 103 sert d'interface entre le signal de retour du moteur du résolveur et le VLT<sup>®</sup> AutomationDrive. Les résolveurs sont généralement utilisés comme dispositif de retour de moteur pour les moteurs synchrones à aimant permanent sans balais.

**Lorsque l'option résolveur est commandée séparément, elle comprend :**

- Option résolveur MCB 103

- Fixation LCP et protection borniers plus grandes

Sélection de paramètres : 17-5* Interface résolveur.

L'option de résolveur MCB 103 gère plusieurs types de résolveurs.

![](_img/p0158-19.png){width=138px}

**Illustration 11.4 Codeur SinCos Hiperface**

![](_img/p0158-21.png){width=313px}

**Tableau 11.2 Spécifications du résolveur**

<span id="page-159"></span>

![](_img/p0159-03.png){width=192px}

**Illustration 11.6 Entrée résolveur MCB 103**

#### Indicateurs lumineux

La LED 1 est allumée lorsque le signal de référence est OK sur le résolveur.

La LED 2 est allumée lorsque le signal Cosinus est OK sur le résolveur.

La LED 3 est allumée lorsque le signal Sinus est OK sur le résolveur.

Les LED sont actives lorsque le 17-61 Surveillance signal codeur est réglé sur [1] Avertissement ou [2] Alarme.

![](_img/p0159-10.png){width=193px}

**Illustration 11.7  Moteur à aimant permanent (PM) avec un résolveur comme retour vitesse**

#### Exemple de configuration

Dans cet exemple, on utilise un moteur à aimant permanent (PM) avec un résolveur comme retour vitesse. Un moteur PM doit généralement fonctionner en mode flux.

#### Câblage

La longueur de câble est de 150 m maximum lorsque l'on utilise une paire torsadée.

**AVIS!**

**Les câbles du résolveur doivent être blindés et séparés des câbles du moteur.**

**AVIS!**

**Le blindage du câble du résolveur doit être correctement connecté à la plaque de découplage et au châssis (terre) du côté moteur.**

**AVIS!**

**Toujours utiliser des câbles de moteur et de hacheur de freinage blindés.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1-00 Mode Config.</td><td>[1] Boucle fermée vit.</td></tr>
<tr><td>1-01 Principe Contrôle Moteur</td><td>[3] Flux retour codeur</td></tr>
<tr><td>1-10 Construction moteur</td><td>[1] PM, SPM non saillant</td></tr>
<tr><td>1-24 Courant moteur</td><td>Plaque signalétique</td></tr>
<tr><td>1-25 Vit.nom.moteur</td><td>Plaque signalétique</td></tr>
<tr><td>1-26 Couple nominal cont. moteur</td><td>Plaque signalétique</td></tr>
<tr><td colspan="2">L'AMA est impossible sur les moteurs PM</td></tr>
<tr><td>1-30 Résistance stator (Rs)</td><td>Fiche technique du moteur</td></tr>
<tr><td>30-80 Inductance axe d (Ld)</td><td>Fiche technique du moteur (mH)</td></tr>
<tr><td>1-39 Pôles moteur</td><td>Fiche technique du moteur</td></tr>
<tr><td>1-40 FCEM à 1000 tr/min.</td><td>Fiche technique du moteur</td></tr>
<tr><td>1-41 Décalage angle moteur</td><td>Fiche technique du moteur (généralement zéro)</td></tr>
<tr><td>17-50 Pôles</td><td>Fiche technique du résolveur</td></tr>
<tr><td>17-51 Tension d'entrée</td><td>Fiche technique du résolveur</td></tr>
<tr><td>17-52 Fréquence d'entrée</td><td>Fiche technique du résolveur</td></tr>
<tr><td>17-53 Rapport de transfor-mation</td><td>Fiche technique du résolveur</td></tr>
<tr><td>17-59 Interface résolveur</td><td>[1] Activé</td></tr>
</table>
</div>

**Tableau 11.3 Paramètres à régler**

<span id="page-160"></span>

### 11.2.4 Carte relais VLT<sup>®</sup> MCB 105

L'option de relais MCB 105 inclut 3 contacts SPDT et doit être installée dans l'emplacement de l'option B.

|Données électriques||
|---|---|
|Charge max. sur les bornes(CA-1)<sup>1)</sup> (charge résistive)|240 V CA 2 A|
|Charge max. sur les bornes(CA-15)<sup>1)</sup> (charge inductiveàcosφ0,4)|240 V CA 0,2 A|
|Charge max. sur les bornes(CC-1)<sup>1)</sup> (charge résistive)|24 V CC 1 A|
|Charge max. sur les bornes(CC-13)<sup>1)</sup> (charge inductive)|24 V CC 0,1 A|
|Charge min. sur les bornes(CC)|5 V 10 mA|
|Vitesse de commutation max. à charge nominale/min.|6 min<sup>-1</sup>/20 s<sup>-1</sup>|

- 1) CEI 947 parties 4 et 5

#### Lorsque le kit d'option relais est commandé séparément, il comprend

- Module de relais MCB 105

- Fixation LCP et protection borniers plus grandes

- Étiquette permettant de recouvrir l'accès aux commutateurs S201, S202 et S801

- Étriers de fixation des câbles au module relais

![](_img/p0160-12.png){width=303px}

![](_img/p0160-13.png){width=649px}

**Illustration 11.8 Protections de types A2-A3-B3**

<span id="page-161"></span>

![](_img/p0161-03.png){width=227px}

![](_img/p0161-04.png){width=63px}

![](_img/p0161-05.png){width=311px}

**Illustration 11.9 Protections de types A5-B1-B2-B4-C1-C2-C3-C4**

**AVERTISSEMENT**

#### Avertissement alimentation double

Comment ajouter l'option de carte relais MCB 105 :

![](_img/p0161-10.png){width=307px}

**Illustration 11.10 Relais**

![](_img/p0161-12.png){width=305px}

*Illustration 11.11 Insertion correcte des fils*

1. Couper l'alimentation du variateur de fréquence.

2. Couper l'alimentation des connexions sous tension sur les bornes de relais.

3. Retirer le LCP, la protection borniers et la fixation du LCP du variateur de fréquence.

4. Installer l'option MCB 105 dans l'emplacement B.

5. Brancher les câbles de commande et les fixer à l'aide des bandes fournies.

6. Veiller à ce que la longueur de fil attachée soit correcte (voir l'Illustration 11.11).

7. Ne pas mélanger éléments sous tension (haute tension) et signaux de commande (PELV).

8. Installer la fixation du LCP et la protection borniers correspondantes.

9. Replacer le LCP.

10. Remettre le variateur de fréquence sous tension.

11. Sélectionner les fonctions de relais aux par. 5-40 Fonction relais [6-8], 5-41 Relais, retard ON [6-8] et 5-42 Relais, retard OFF [6-8].

**AVIS!**

**La zone [6] est le relais 7, la zone [7] est le relais 8 et la zone [8] est le relais 9**

**AVIS!**

![](_img/p0161-27.png){width=313px}

**Illustration 11.12 Câblage correct du relais**

**Pour accéder à l'interrupteur de terminaison S801 du RS-485 ou aux interrupteurs de courant/tension S201/ S202, démonter la carte relais (voir l'Illustration 11.8 et l'Illustration 11.9, position 2).**

<span id="page-162"></span>

**AVIS!**

#### Ne pas mélanger les systèmes 24/48 V et les systèmes haute tension.

### 11.2.5 Option d'interface PLC de sécurité VLT<sup>®</sup> MCB 108

L'option d'interface PLC de sécurité MCB 108 a été conçue pour être intégrée entre la sécurité bipolaire (plus/moins) sur le PLC de sécurité et l’entrée de l’arrêt de sécurité sur le FC 302. L’interface du PLC de sécurité permet à la sortie sécurité du PLC de sécurité de maintenir les impulsions de test sur les sorties plus et moins sans influence sur le signal du capteur de l'arrêt de sécurité T37.

Elle peut être utilisée en association avec des dispositifs de sécurité afin de satisfaire aux conditions des normes CEI 61800-5-2 SIL 2, ISO13849-1 cat. 3 pour l'Absence sûre du couple (STO).

Le module d’option MCB 108 est isolé galvaniquement par un variateur CC/CC interne et peut être installé dans l'emplacement B.

|Tension d’entrée(CC)|18-28 V CC|
|---|---|
|Entrée de courant typique(CC)|60 mA|
|Entrée de courant max.(CC)|110 mA CC|
|Courant d'appel max.(CC)|500 mA CC|
|Tension de sortie(CC)|20 V CC à Vapp= 24 V|
|Délai de mise sous tension|1 ms|
|Délai de mise hors tension|3 ms|

Respecter les précautions suivantes :

- Le FC 302 avec MCB 108 (y compris les connexions entre X31/9 et la borne 37) doit être placé dans une protection IP54.

- L'activation de l'arrêt de sécurité (c.-à-d. suppression de la tension 24 V CC sur la borne 37 en supprimant la tension à l'entrée des deux pôles du MCB 108) ne fournit pas de sécurité électrique.

- Le dispositif de sécurité relié à l'entrée bipolaire du MCB 108 doit remplir le niveau d'exigences de sécurité de cat. 3/PL conformément à la norme ISO 13849-1 en ce qui concerne l'interruption de la tension/du courant alimentant le MCB 108. Cela s'applique aussi aux connexions entre le MCB 108 et le dispositif de sécurité.

- Lire et suivre les instructions concernant le dispositif de sécurité afin de le raccorder correctement au MCB 108.

<span id="page-163"></span>

![](_img/p0163-03.png){width=307px}

**Illustration 11.13 Module d'option de l'interface PLC de sécurité MCB 108**

![](_img/p0163-05.png){width=306px}

**Illustration 11.14 Raccordement de l'interface PLC de sécurité MCB 108**

### 11.2.6 Carte thermistance PTC VLT<sup>®</sup> MCB 112

L'option MCB 112 permet la surveillance de la température d'un moteur électrique via une entrée thermistance PTC isolée galvaniquement. C'est une option B pour le variateur de fréquence avec Absence sûre du couple.

![](_img/p0163-09.png){width=305px}

**Illustration 11.15 Installation de MCB 112**

#### Certification ATEX avec FC 102, FC 202 et FC 302

Le MCB 112 a été certifié ATEX, ce qui signifie que le variateur de fréquence avec le MCB 112 peut être utilisé avec des moteurs dans des atmosphères potentiellement explosives. Voir le Manuel d'utilisation de la carte thermistance PTC MCB 112 VLT<sup>®</sup> pour plus d'informations.

![](_img/p0163-13.png){width=156px}

**Illustration 11.16 ATmosphère EXplosive (ATEX)**

Pour les différentes applications possibles, voir le chapitre 10 Exemples d'applications.

X44/1 et X44/2 sont les entrées de thermistance. X44/12 active l'absence sûre du couple du variateur de fréquence (borne 37) si les valeurs de thermistance le rendent nécessaires et X44/10 informe le variateur de fréquence que la demande d'absence sûre du couple provient du MCB 112 afin d'assurer une gestion adaptée des alarmes. Un des paramètres des entrées digitales (ou l'entrée digitale d'une option montée) doit être réglé sur [80] Carte PTC 1 afin d'utiliser l'information provenant de X44/10. Configurer le par. 5-19 Arrêt de sécurité borne 37 sur la fonctionnalité Absence sûre du couple souhaitée (alarme d'arrêt de sécurité par défaut).

<span id="page-164"></span>

#### Données électriques

|Connexion de résistance||
|---|---|
|PTC conforme aux normes DIN 44081 et DIN 44082||
|Chiffre|1 à 6 résistances en série|
|Valeur de fermeture|3,3Ω.... 3,65Ω... 3,85Ω|
|Valeur de reset|1,7Ω.... 1,8Ω... 1,95Ω|
|Tolérance de déclenchement|±6°C|
|Résistance collective de la boucle du capteur|< 1,65Ω|
|Tension de la borne|≤2,5 Vpour R≤3,65Ω, ≤9 Vpour R =∞|
|Courant du capteur|≤1 mA|
|Court-circuit|20Ω ≤R≤40Ω|
|Puissance consommée|60 mA|
|Conditions de test||
|EN 60 947-8||
|Mesure de résistance aux surtensions|6 000 V|
|Catégorie de surtension|III|
|Degré depollution|2|
|Mesure d'isolation de tension Vbis|690 V|
|Isolationgalvanique fiablejusqu'à Vi|500 V|
|Température ambianteperm.|-20°C à +60°C<br>EN 60068-2-1 Chaleur sèche|
|Humidité|5-95 %, pas de condensation autorisée|
|Résistance aux vibrations|10 à 1 000 Hz 1,14g|
|Résistance aux chocs|50g|
|Valeurs du système de sécurité||
|EN 61508pour Tu = 75°C continu||
|SIL|2pour cycle de maintenance de 2 ans|
||1pour cycle de maintenance de 3 ans|
|HFT|0|
|PFD(pour test fonctionnel annuel)|4.10 *10<sup>-3</sup>|
|SFF|78%|
|λs+λDD|8494 FIT|
|λDU|934 FIT|
|Nº de commande 130B1137||

### 11.2.7 Carte relais étendue VLT<sup>®</sup> MCB 113

Le MCB 113 ajoute 7 entrées digitales, 2 sorties analogiques et 4 relais SPDT aux E/S standard du variateur de fréquence pour une plus grande souplesse et une conformité aux recommandations allemandes NAMUR NE37.

La carte MCB 113 est une option C1 standard du VLT<sup>®</sup> AutomationDrive et est automatiquement détectée après montage.

![](_img/p0164-08.png){width=305px}

*Illustration 11.17 Raccordements électriques de la MCB 113*

<span id="page-165"></span>

La MCB 113 peut être reliée à une alimentation externe 24 V à la borne X58/ pour assurer une isolation galvanique entre le VLT<sup>®</sup> AutomationDrive et la carte d'option. Si l'isolation galvanique n'est pas nécessaire, la carte d'option peut être alimentée par du courant interne 24 V provenant du variateur de fréquence.

**AVIS!**

**Il est possible de combiner des signaux 24 V avec des signaux haute tension dans les relais tant qu'il subsiste un relais inutilisé entre eux.**

Pour configurer la MCB 113, utiliser les groupes de paramètres 5-1* Entrée digitale, 6-7* Sortie analogique 3, 6-8* Sortie analogique 4, 14-8* Options, 5-4* Relais et 16-6* Entrées et sorties.

**AVIS!**

**Dans le groupe de paramètres 5-4* Relais, le tableau [2] correspond au relais 3, le tableau [3] correspond au relais 4, le tableau [4] correspond au relais 5 et le tableau [5] correspond au relais 6.**

#### Données électriques

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Nombre</td><td>4 interrupteurs unipolaires bidirectionnels</td></tr>
<tr><td>Charge à 250 V CA/30 V CC</td><td>8 A</td></tr>
<tr><td>Charge à 250 V CA/30 V CC avec cos = 0,4</td><td>3,5 A</td></tr>
<tr><td>Catégorie de surtension (contact-terre)</td><td>III</td></tr>
<tr><td>Catégorie de surtension (contact-contact)</td><td>II</td></tr>
<tr><td>Combinaison de signaux 250 V et 24 V</td><td>Possible avec un relais intermédiaire inutilisé</td></tr>
<tr><td>Retard débit max</td><td>10 ms</td></tr>
<tr><td>Isolé de la terre/du châssis pour une utilisation sur des systèmes de réseau IT</td><td></td></tr>
<tr><td>Entrées digitales</td><td></td></tr>
<tr><td>Nombre</td><td>7</td></tr>
<tr><td>Plage</td><td>0/24 V</td></tr>
<tr><td>Mode</td><td>PNP/NPN</td></tr>
<tr><td>Impédance d'entrée</td><td>4 kW</td></tr>
<tr><td>Bas niveau de déclenchement</td><td>6,4 V</td></tr>
<tr><td>Haut niveau de déclenchement</td><td>17 V</td></tr>
<tr><td>Retard débit max</td><td>10 ms</td></tr>
<tr><td>Sorties analogiques</td><td></td></tr>
<tr><td>Nombre</td><td>2</td></tr>
<tr><td>Plage</td><td>0/4 -20 mA</td></tr>
<tr><td>codeur</td><td>11 bits</td></tr>
<tr><td>Linéarité</td><td>&lt;0,2%</td></tr>
</table>
</div>

<span id="page-166"></span>

### 11.2.8 Option d'entrée du capteur VLT<sup>®</sup> MCB 114

La carte d'option d'entrée du capteur MCB 114 peut être utilisée pour :

- Servir d'entrée de capteur pour les transmetteurs thermiques PT100 et PT1000 afin de surveiller les températures des paliers.

- Servir d'extension générale de sorties analogiques avec une entrée supplémentaire pour le contrôle de zones multiples ou les mesures de pression différentielle.

- Assistance étendue Régulateurs PID étendus avec des E/S pour les entrées de points de consigne, de transmetteurs/capteurs.

Les moteurs typiques, conçus avec des capteurs de température pour la protection des paliers contre la surcharge, sont équipés de 3 capteurs de température PT100/PT1000 : un à l'avant, un dans le palier à l'arrière et un dans les bobines du moteur. L'option MCB 114 Danfoss prend en charge des capteurs à 2 ou 3 fils avec des températures limites individuelles pour les sous/sur-températures. Le type de capteur (PT100 ou PT1000) est détecté automatiquement lors de la mise sous tension.

L'option peut générer une alarme si la température mesurée est en dessous de la limite inférieure ou au-dessus de la limite supérieure spécifiées par l'utilisateur. La température individuelle mesurée à chaque entrée de capteur peut s'afficher sur l'écran ou dans les paramètres d'affichage. En présence d'une alarme, les relais ou les sorties digitales peuvent être programmés pour être actifs au niveau haut en sélectionnant [21] Avertis.thermiq. dans le groupe de paramètres 5-** E/S Digitale.

Une condition de panne est associée à un numéro commun d'avertissement/alarme. Il s'agit ici de l'alarme/avertissement 20, Erreur entrée temp. Toute sortie disponible peut être programmée pour être active en cas d'avertissement ou d'alarme.

#### 11.2.8.1 Spécifications électriques et mécaniques

|Entrée analogique||
|---|---|
|Nombre d'entrées analogiques|1|
|Format|0-20 mA ou 4-20 mA|
|Fils|2|
|Impédance d'entrée|<200Ω|
|Fréquence d'échantillonnage|1 kHz|
|Filtre d'ordre 3|100 Hz à 3 dB|

L'option peut alimenter le capteur analogique en 24 V CC (borne 1).

Entrée de capteur de température Nombre d'entrées analogiquesprenant en charge PT100/1000 3 Type de signal PT100/1000 Connexion PT 100 2 ou 3 fils/PT1000 2 ou 3 fils Fréquence d'entrée des PT100 et PT1000 1 Hzpour chaque canal codeur 10 bits -50-204 °C Plage de température -58-399 °F Isolationgalvanique Les capteurs devant être connectés sont censés être isolés galvaniquement du niveau de la tension secteur. CEI 61800-5-1 et UL 508C Câblage Longueur max. de câble de signal 500 m

<span id="page-167"></span>

#### 11.2.8.2 Câblage électrique

![](_img/p0167-03.png){width=311px}

**Illustration 11.18 MCB 114**

### 11.2.9 Option de sécurité VLT<sup>®</sup> MCB 15x

**AVIS!**

**Voir le Manuel d'utilisation de l'option de sécurité du MCB 15x pour plus d'informations.**

![](_img/p0167-08.png){width=305px}

**Illustration 11.19 Système de variateur sûr**

Le MCB 15x remplit des fonctions de sécurité conformément à la norme EN CEI 61800-5-2. Il surveille les séquences de mouvement sûr des variateurs de fréquence, qui sont arrêtés en toute sécurité et désactivés en cas d'erreur.

**11 11**

Intégré dans un VLT<sup>®</sup> AutomationDrive FC 302, le MCB 15x nécessite un signal provenant d'un capteur. Un système de variateur sûr de Danfoss est composé :

- d'un variateur de fréquence, VLT<sup>®</sup> AutomationDrive FC 302

- d'un MCB 15x intégré dans le variateur de fréquence

Le MCB 15x

- active les fonctions de sécurité ;

- surveille les séquences de mouvement sûr ;

- signale l'état des fonctions de sécurité au système de contrôle de la sécurité par l'intermédiaire d'un bus de terrain Profibus éventuellement connecté

- active la réaction aux pannes sélectionnée (Absence sûre du couple ou Arrêt de sécurité 1) en cas d'erreur

<span id="page-168"></span>

Il existe 2 variantes du MCB 15x : l'une avec une interface codeur HTL (MCB 151), l'autre avec une interface codeur TTL (MCB 150).

L'option de sécurité MCB 15x est conçue comme option standard pour le VLT<sup>®</sup> AutomationDrive FC 302 et est automatiquement détectée après le montage.

Le MCB 15x peut surveiller l'arrêt, le démarrage ou la vitesse d'un dispositif à mouvement rotatif ou latéral. Dans le cadre de la surveillance de vitesse, l'option est souvent associée à une protection matérielle, à des portes d'accès et à des portes de sécurité équipées d'interrupteurs de sécurité à verrouillage électromagnétique. Lorsque la vitesse du dispositif surveillé passe en dessous du point de commutation défini (là où la vitesse n'est plus considérée comme dangereuse), le MCB 15x définit la sortie S37 sur basse. Cela permet à l'opérateur d'ouvrir la porte de sécurité. Dans les applications de surveillance de la vitesse, la sortie de sécurité S37 est haute pendant l'exploitation (lorsque la vitesse du moteur du dispositif surveillé est inférieure au point de commutation défini). Lorsque la vitesse dépasse la valeur définie, ce qui indique une vitesse trop élevée (dangereuse), la sortie de sécurité est basse.

Le variateur de fréquence

- coupe l'alimentation du moteur ;

#### Vue frontale

![](_img/p0168-09.png){width=262px}

**Illustration 11.20 MCB 150**

![](_img/p0168-11.png){width=265px}

**Illustration 11.21 MCB 151**

![](_img/p0168-13.png){width=8px}

![](_img/p0168-14.png){width=8px}

- fait passer le moteur en mode sans couple si l'Absence sûre du couple est activée.

Le système de contrôle de la sécurité

- active les fonctions de sécurité via les entrées du MCB 15x ;

- évalue les signaux provenant de dispositifs de sécurité tels que :

   - boutons-poussoirs d'arrêt d'urgence

   - interrupteur magnétique sans contact

   - interrupteur d'interverrouillage

   - barrières immatérielles

- traite la fonction d'état du MCB 15x ;

- assure une connexion sûre entre le MCB 15x et le système de contrôle de la sécurité ;

- assure la détection des pannes lors de l'activation des fonctions de sécurité (courts-circuits entre les contacts, courts-circuits) sur le signal entre le système de contrôle de la sécurité et le MCB 15x.

<span id="page-169"></span>

#### Caractéristiques techniques

|MCB 150/MCB 151||
|---|---|
|Puissance consommée|2 W(puissance consommée équivalente rapportée à VDD)|
|Consommation de courant VCC(5 V)|< 200 mA|
|Consommation de courant VDD(24 V)|< 30 mA(< 25 mApour le MCB 150)|
|Entrées digitales||
|Nombre d'entrées digitales|4(2 entrées digitales de sécurité à 2 voies)|
|Plage de tension d'entrée|0 à 24 V CC|
|Plage de tension,logique 0|< 5 V CC|
|Plage de tension,logique 1|> 12 V CC|
|Tension d'entrée(max.)|28 V CC|
|Courant d'entrée(min.)|6 mA à Vapp= 24 V(courant d'appel, pic de 12 mA)|
|Résistance d'entrée|env. 4 kΩ|
|Isolationgalvanique|Non|
|Résistance aux courts-circuits|Oui|
|Temps de reconnaissance de l'impulsion d'entrée(min.)|3 ms|
|Période de discordance(min.)|9 ms|
||< 30 m (câble non blindé ou blindé)|
|Longueur de câble|> 30 m(câble blindé)|
|Sortie digitale(sortie de sécurité)||
|Nombre de sorties|1|
|Tension de sortie basse|< 2 V CC|
|Tension de sortie haute|> 19,5 V CC|
|Tension de sortie(max.)|24,5 V CC|
|Courant de sortie nominal(à 24 V)|< 100 mA|
|Courant de sortie nominal(à 0 V)|< 0,5 mA|
|Isolationgalvanique|Non|
|Impulsions d'essaipour diagnostic|300 us|
|Résistance aux courts-circuits|Oui|
|Longueur de câble|< 30 m(câble blindé)|
|Entrée codeur TTL(MCB 150)||
|Nombre d'entrées codeur|4(2 entrées différentielles A/A,B/B)|
|Types de codeur|TTL,codeurs incrémentaux RS-422/RS-485|
|Plage de tension différentielle d'entrée|-7 à +12 V CC|
|Tension de mode commun en entrée|-12 à +12 V CC|
|Tension d'entrée,logique 0(diff.)|< -200 mV CC|
|Tension d'entrée,logique 1(diff.)|> +200 mV CC|
|Résistance d'entrée|env. 120Ω|
|Fréquence maximale|410 KHz|
|Résistance aux courts-circuits|Oui|
|Longueur de<br>< 150 m (testé avec un câble blindé - Heidenhain AWM Style 20963 80 °C 30 V E63216, 100 m de câble||
|câble|de moteur blindé, pas de charge sur le moteur)|

<span id="page-170"></span>

|**Options et accessoires**<br>**Manuel de configuration**|
|---|
|Entrée codeur HTL(MCB 151)|
|Nombre d'entrées codeur<br>2(2 entrées à terminaison unique A;B)|
|Types de codeur<br>Codeurs incrémentaux HTL;détecteur deproximité HTL|
|Entrée logique<br>PNP|
|Plage de tension d'entrée<br>0 à 24 V CC|
|Plage de tension,logique 0<br>< 5 V CC|
|Plage de tension,logique 1<br>> 12 V CC|
|Tension d'entrée(max.)<br>28 V CC|
|Résistance d'entrée<br>env. 4Ω|
|Fréquence maximale<br>110 kHz|
|Résistance aux courts-circuits<br>Oui|
|Longueur de<br>< 100 m (testé avec un câble blindé - Heidenhain AWM Style 20963 80 °C 30 V E63216, 100 m de câble|
|câble<br>de moteur blindé, pas de charge sur le moteur)|
|Sortie alimentation 24 V|
|Tension d'alimentation<br>24 V CC(tolérance de tension : entre +0,5 V CC et -4,5 V CC)|
|Courant de sortie maximal<br>150 mA|
|Résistance aux courts-circuits<br>Oui|
|< 30 m (câble non blindé ou blindé)|
|Longueur de câble<br>> 30 m(câble blindé)|
|Section E/S à la terre|
|< 30 m (câble non blindé ou blindé)|
|Longueur de câble<br>> 30 m(câble blindé)|
|Sections de câble|
|Tension d'alimentation des entrées/<br>0,75 mm<sup>2</sup>/AWG 18, AEH sans collet en plastique conformément à la norme DIN|
|sorties digitales<br>46228/1|
|Caractéristiques de réinitialisation<br>≤5 ms (MCB 15x)|
|≤5 ms (variateur de fréquence)|
|Temps de reset manuel<br>≤10 ms(bus de terrain)|
|Temps d'impulsion de reset manuel<br>10µs(MCB 15x et variateur de fréquence)|
|Temps de reset automatique<br>≤4 ms|
|Temps de reset au démarrage<br>≤5 s(42-90 Restart Safe Option)|
|Temps de réponse|
|Temps de réponse de l'entrée à la sortie<br>≤2 ms|
|Arrêt d'urgencejusqu'au début de SS1/SLS<br>≤7 ms|
|Temps de détection croisée des défauts<br>≤3 ms(à la sortie activée)|

<span id="page-171"></span>

### 11.2.10 Adaptateur de l'option C VLT<sup>®</sup> MCF 106

L'adaptateur d'option C MCF 106 permet d'ajouter une option B supplémentaire au variateur de fréquence. Une option A et une B peuvent être installées dans les emplacements A et B standard de la carte de commande et jusqu'à 2 options B peuvent être installées dans l'adaptateur d'option C.

Pour plus d'informations, consulter le Manuel d'installation de l'adaptateur d'option C MCF 106 AutomationDrive FC 300 VLT<sup>®</sup> .

## 11.3 Options de contrôle de mouvement

#### Commande

Les options de contrôle du mouvement (MCO) sont fournies sous la forme de cartes d'option pour l'installation sur site ou d'options intégrées. Pour toute adaptation, acheter un kit de montage. Chaque protection comporte son propre kit de montage. MCO 3xx doit être utilisé dans l'emplacement C0 mais peut être combiné à une autre option dans l'emplacement C1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Kit de montage selon le type de protection</strong></th><th><strong>Nº de commande</strong></th></tr>
<tr><td colspan="2"><strong>Armoire</strong></td></tr>
<tr><td>A2 et A3 (40 mm pour une option C)</td><td>130B7530</td></tr>
<tr><td>A2 et A3 (60 mm pour l'option C0 + C1)</td><td>130B7531</td></tr>
<tr><td>B3 (40 mm pour une option C)</td><td>130B1413</td></tr>
<tr><td>B3 (60 mm pour l'option C0 + C1)</td><td>130B1414</td></tr>
<tr><td colspan="2"><strong>Compact</strong></td></tr>
<tr><td>A5</td><td>130B7532</td></tr>
<tr><td>B, C, D, E et F (sauf B3)</td><td>130B7533</td></tr>
</table>
</div>

**Tableau 11.4 Numéros de commande du kit de montage**

#### Caractéristiques techniques

Pour les protections A5, B1 et B2, toutes les bornes MCO 3xx sont situées à côté la carte de commande. Retirer la protection avant pour accéder aux bornes de commande.

![](_img/p0171-13.png){width=305px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Bornier pour format armoire</td></tr>
<tr><td>2</td><td>Bornier pour format compact</td></tr>
<tr><td>X55</td><td>Codeur 2</td></tr>
<tr><td>X56</td><td>Codeur 1</td></tr>
<tr><td>X57</td><td>Entrées digitales</td></tr>
<tr><td>X58</td><td>Alimentation 24 V CC</td></tr>
<tr><td>X59</td><td>Sorties digitales</td></tr>
<tr><td>X62</td><td>MCO CAN Bus</td></tr>
<tr><td>X60</td><td>Connexions débogage (RS-485)</td></tr>
</table>
</div>

**Illustration 11.22 Emplacement des borniers**

Les bornes de commande du MCO sont des connecteurs embrochables avec des bornes à vis. Les bornes X55 X56, X57, X58 et X59 sont dédoublées pour être utilisées pour les protections de types armoire et compact.

<span id="page-172"></span>

#### Aperçu des bornes

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° de borne</strong></th><th><strong>Description nom codeur 2 (retour)</strong></th></tr>
<tr><td>1</td><td>Alim. +24 V</td></tr>
<tr><td>2</td><td>Alim. +8 V</td></tr>
<tr><td>3</td><td>Alim. +5 V</td></tr>
<tr><td>4</td><td>GND</td></tr>
<tr><td>5</td><td>A</td></tr>
<tr><td>6</td><td>Pas A</td></tr>
<tr><td>7</td><td>B</td></tr>
<tr><td>8</td><td>Pas B</td></tr>
<tr><td>9</td><td>Z/horloge</td></tr>
<tr><td>10</td><td>pas de Z/pas d'horloge</td></tr>
<tr><td>11</td><td>DONNÉES</td></tr>
<tr><td>12</td><td>pas de DONNÉES</td></tr>
</table>
</div>

**Tableau 11.5 Bloc de raccordement X55**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° de borne</strong></th><th><strong>Description nom codeur 1 (maître)</strong></th></tr>
<tr><td>1</td><td>Alim. +24 V</td></tr>
<tr><td>2</td><td>N/A</td></tr>
<tr><td>3</td><td>Alim. +5 V</td></tr>
<tr><td>4</td><td>GND</td></tr>
<tr><td>5</td><td>A</td></tr>
<tr><td>6</td><td>Pas A</td></tr>
<tr><td>7</td><td>B</td></tr>
<tr><td>8</td><td>Pas B</td></tr>
<tr><td>9</td><td>Z/horloge</td></tr>
<tr><td>10</td><td>pas de Z/pas d'horloge</td></tr>
<tr><td>11</td><td>DONNÉES</td></tr>
<tr><td>12</td><td>pas de DONNÉES</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° de borne</strong></th><th><strong>Description nom sorties digitales</strong></th></tr>
<tr><td>1</td><td>Entrée/Sortie digitale</td></tr>
<tr><td>2</td><td>Entrée/Sortie digitale</td></tr>
<tr><td>3</td><td>Sortie digitale</td></tr>
<tr><td>4</td><td>Sortie digitale</td></tr>
<tr><td>5</td><td>Sortie digitale</td></tr>
<tr><td>6</td><td>Sortie digitale</td></tr>
<tr><td>7</td><td>Sortie digitale</td></tr>
<tr><td>8</td><td>Sortie digitale</td></tr>
</table>
</div>

**Tableau 11.9 Bloc de raccordement X59**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° de borne</strong></th><th><strong>MCO débogage (RS 485)</strong></th></tr>
<tr><td>1CS</td><td>Sélection de la commande</td></tr>
<tr><td>62</td><td>RxD/TxD - P</td></tr>
<tr><td>63</td><td>RxD/TxD - N</td></tr>
<tr><td>66</td><td>0 V</td></tr>
<tr><td>67</td><td>+5 V</td></tr>
</table>
</div>

**Tableau 11.10 Bloc de raccordement X60**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° de borne</strong></th><th><strong>MCO CAN Bus</strong></th></tr>
<tr><td>1</td><td>N/A</td></tr>
<tr><td>2</td><td>CAN - L</td></tr>
<tr><td>3</td><td>DRAIN</td></tr>
<tr><td>4</td><td>CAN - H</td></tr>
<tr><td>5</td><td>N/A</td></tr>
</table>
</div>

**Tableau 11.11 Bloc de raccordement X62**

### 11.3.1 Option de contrôle de mouvement VLT<sup>®</sup> MCO 305

**Tableau 11.6 Bloc de raccordement X56**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° de borne</strong></th><th><strong>Description nom des entrées digitales</strong></th></tr>
<tr><td>1</td><td>Entrée digitale</td></tr>
<tr><td>2</td><td>Entrée digitale</td></tr>
<tr><td>3</td><td>Entrée digitale</td></tr>
<tr><td>4</td><td>Entrée digitale</td></tr>
<tr><td>5</td><td>Entrée digitale</td></tr>
<tr><td>6</td><td>Entrée digitale</td></tr>
<tr><td>7</td><td>Entrée digitale</td></tr>
<tr><td>8</td><td>Entrée digitale</td></tr>
<tr><td>9</td><td>Entrée digitale</td></tr>
<tr><td>10</td><td>Entrée digitale</td></tr>
</table>
</div>

**Tableau 11.7 Bloc de raccordement X57**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N° de borne</strong></th><th><strong>Description nom alimentation</strong></th></tr>
<tr><td>1</td><td>Alim. +24 V</td></tr>
<tr><td>2</td><td>GND</td></tr>
</table>
</div>

Le MCO 305 est un contrôleur de mouvement librement programmable intégré, prévu pour les FC 301 et FC 302. Pour plus d'informations, consulter le chapitre 11.3.1 Options de contrôle de mouvement.

### 11.3.2 Contrôleur de synchronisation VLT<sup>®</sup> MCO 350

**AVIS!**

**Le bloc de raccordement X59 comporte une fonctionnalité fixe pour MCO 350.**

**AVIS!**

**Le bloc de raccordement X62 n'est pas pris en charge pour MCO 350.**

**Tableau 11.8 Bloc de raccordement X58**

<span id="page-173"></span>

**AVIS!**

**Le bloc de raccordement X60 n'est pas utilisé pour MCO 350.**

Pour plus d'informations, voir le chapitre 11.3.1 Options de contrôle de mouvement.

### 11.3.3 Contrôleur de positionnement VLT<sup>®</sup> MCO 351

**AVIS!**

**Le bloc de raccordement X59 comporte une fonctionnalité fixe pour MCO 351.**

**AVIS!**

**Le bloc de raccordement X62 n'est pas pris en charge pour MCO 351.**

**AVIS!**

**Le bloc de raccordement X60 n'est pas utilisé pour MCO 351.**

### 11.4.2 Filtres sinus

Lorsqu'un moteur est contrôlé par un variateur de fréquence, il émet un bruit de résonance. Ce bruit, dû à la construction du moteur, se produit à chaque commutation de l'onduleur du variateur de fréquence. La fréquence du bruit de résonance correspond donc à la fréquence de commutation du variateur de fréquence.

Pour le FC 300, Danfoss fournit un filtre sinus pour amortir le bruit acoustique du moteur.

Le filtre réduit le temps de rampe d'accélération de la tension, la tension de charge de pointe UPOINTE et le courant d'ondulation ΔI vers le moteur, ce qui signifie que le courant et la tension deviennent quasiment sinusoïdaux. Par conséquent, le bruit acoustique du moteur est réduit au minimum.

Le courant d'ondulation des bobines du filtre sinus génère aussi un certain bruit. Remédier au problème en intégrant le filtre dans une armoire ou une installation similaire.

### 11.4.3 Filtres dU/dt

Pour plus d'informations, voir le chapitre 11.3.1 Options de contrôle de mouvement.

## 11.4 Accessoires

### 11.4.1 Résistances de freinage

Dans les applications où le moteur est utilisé comme un frein, l'énergie est générée dans le moteur et renvoyée vers le variateur de fréquence. La tension du circuit CC du variateur de fréquence augmente lorsque l'énergie ne peut pas être transportée à nouveau vers le moteur. Dans les applications avec freinage fréquent et/ou charges à inertie élevée, cette augmentation peut entraîner une alarme de surtension du variateur de fréquence puis un arrêt. Les résistances de freinage sont utilisées pour dissiper l'énergie excédentaire liée au freinage par récupération. La résistance est sélectionnée en fonction de sa valeur ohmique, de son taux de dissipation de puissance et de sa taille physique. Danfoss propose une gamme complète de résistances de freinage spécialement conçues pour ses variateurs de fréquence. Voir le chapitre 5.5.3 Contrôle avec la fonction de freinage pour le dimensionnement des résistances de freinage. Les numéros de commande sont disponibles au chapitre 7 Commande.

Les filtres dU/dt sont des filtres passe-bas à mode différentiel qui réduisent les pics de tensions entre phases de la borne du moteur et diminuent le temps de montée jusqu'à un niveau qui réduit la contrainte sur l'isolation des bobinages du moteur. Ce problème est particulièrement **11 11** important pour les câbles moteur courts.

Comparés aux filtres sinus (voir le chapitre 11.4.2 Filtres sinus), les filtres dU/dt réduisent les fréquences supérieures à la fréquence de commutation.

### 11.4.4 Filtres en mode commun

Les noyaux hautes fréquences en mode commun réduisent les interférences électromagnétiques et éliminent les dommages dus aux décharges électriques. Ce sont des noyaux magnétiques spécifiques nanocristallins qui présentent une performance de filtrage supérieure par rapport aux noyaux de ferrite courants. Ils agissent comme un inducteur en mode commun (entre les phases et la terre).

Installés autour des trois phases du moteur (U, V, W), ils réduisent les courants en mode commun haute fréquence. Ainsi, l'interférence électromagnétique haute fréquence provenant du câble du moteur s'en trouve réduite.

<span id="page-174"></span>

### 11.4.5 Filtres harmoniques

Les filtres Danfoss AHF 005 et AHF 010 sont des filtres harmoniques avancés, sans comparaison possible avec les filtres électroniques harmoniques traditionnels. Les filtres harmoniques Danfoss ont été spécialement conçus pour s'adapter aux variateurs de fréquence Danfoss.

En raccordant les filtres harmoniques Danfoss AHF 005 ou AHF 010 face à un variateur de fréquence Danfoss, la distorsion de courant harmonique renvoyée vers le secteur est réduite à 5 % et 10 % respectivement.

### 11.4.6 Kit de protection IP21/Type 1

IP20/IP4X top/TYPE 1 est une protection optionnelle disponible pour les appareils compacts IP20. En cas d'utilisation du kit de protection, l'unité IP20 est améliorée de manière à respecter la protection IP21/4X top/TYPE 1.

La protection IP4X peut s'appliquer à toutes les variantes IP20 FC 30X standards.

![](_img/p0174-09.png){width=254px}

![](_img/p0174-10.png){width=285px}

![](_img/p0174-11.png){width=305px}

**Illustration 11.24 Protection de type A3**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A</td><td>Couvercle supérieur</td></tr>
<tr><td>B</td><td>Bord</td></tr>
<tr><td>C</td><td>Base</td></tr>
<tr><td>D</td><td>Couvercle inférieur</td></tr>
<tr><td>E</td><td>Vis</td></tr>
</table>
</div>

**Tableau 11.12 Légende de l'Illustration 11.23 et de**

- **l'Illustration 11.24**

Placer le couvercle supérieur comme illustré. Si une option A ou B est utilisée, le bord doit recouvrir l'entrée supérieure. Placer la base C au bas du variateur de fréquence et utiliser les brides présentes dans le sac d'accessoires pour attacher correctement les câbles.

Orifices pour presse-étoupes :

- Taille A2 : 2xM25 et 3xM32

- Taille A3 : 3xM25 et 3xM32

**Illustration 11.23 Protection de type A2**

<span id="page-175"></span>

#### Options et accessoires

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de protection</strong></th><th><strong>Hauteur A [mm]</strong></th><th><strong>Largeur B [mm]</strong></th><th><strong>Profondeur C* [mm]</strong></th></tr>
<tr><td>A2</td><td>372</td><td>90</td><td>205</td></tr>
<tr><td>A3</td><td>372</td><td>130</td><td>205</td></tr>
<tr><td>B3</td><td>475</td><td>165</td><td>249</td></tr>
<tr><td>B4</td><td>670</td><td>255</td><td>246</td></tr>
<tr><td>C3</td><td>755</td><td>329</td><td>337</td></tr>
<tr><td>C4</td><td>950</td><td>391</td><td>337</td></tr>
</table>
</div>

**Tableau 11.13 Dimensions**

* Si l'option A/B est utilisée, la profondeur augmente (voir section chapitre 8.2.1 Encombrement pour plus de détails).

![](_img/p0175-05.png){width=308px}

**Illustration 11.25 Protection de type B3**

![](_img/p0175-07.png){width=285px}

![](_img/p0175-08.png){width=285px}

**Illustration 11.26 Protections de types B4, C3, C4**

![](_img/p0175-10.png){width=313px}

**11 11**

**Tableau 11.14 Légende de l'Illustration 11.25 et de l'Illustration 11.25**

<span id="page-176"></span>

Lorsqu'un module d'option A et/ou B est utilisé, le bord (B) doit être fixé sur le couvercle supérieur (A).

**AVIS!**

**Le montage côte à côte n'est pas possible lorsque l'on utilise le Kit de protection IP21/IP4X/TYPE 1.**

### 11.4.7 Kit de montage externe pour LCP

Le LCP peut être déplacé vers l'avant d'une armoire à l'aide du kit de montage externe. La protection est IP66. Les vis de fixation doivent être serrées à un couple max. d'1 Nm.

La protection LCP est classée IP66

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Protection</strong></th><th><strong>avant, IP66</strong></th></tr>
<tr><td>Longueur de câble max. entre et unité</td><td>3 m</td></tr>
<tr><td>Norme de communication</td><td>RS-485</td></tr>
</table>
</div>

![](_img/p0176-10.png){width=285px}

![](_img/p0176-11.png){width=8px}

**Illustration 11.28 Kit LCP comprenant LCP numérique, fixations et joint Numéro de commande 130B1114**

**Tableau 11.15 Caractéristiques techniques**

![](_img/p0176-14.png){width=284px}

![](_img/p0176-15.png){width=8px}

![](_img/p0176-16.png){width=307px}

**Illustration 11.29 Dimensions**

**Illustration 11.27 Kit LCP comprenant LCP graphique, fixations, câble de 3 m et joint Numéro de commande 130B1113**

<span id="page-177"></span>

- 11.4.8 Support de fixation pour protections de types A5, B1, B2, C1 et C2

**Étape 1**

![](_img/p0177-04.png){width=300px}

**Illustration 11.30 Support inférieur**

Positionner le support inférieur et le fixer à l'aide des vis. Ne pas serrer totalement les vis car cela rendrait difficile le montage du variateur de fréquence.

Mesurer la distance A ou B et positionner le support supérieur mais ne pas le serrer. Voir les dimensions dans le Tableau 11.16.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Protection</strong></th><th><strong>IP</strong></th><th><strong>A [mm]</strong></th><th><strong>B [mm]</strong></th><th><strong>Numéro de commande</strong></th></tr>
<tr><td>A5</td><td>55/66</td><td>480</td><td>495</td><td>130B1080</td></tr>
<tr><td>B1</td><td>21/55/66</td><td>535</td><td>550</td><td>130B1081</td></tr>
<tr><td>B2</td><td>21/55/66</td><td>705</td><td>720</td><td>130B1082</td></tr>
<tr><td>B3</td><td>21/55/66</td><td>730</td><td>745</td><td>130B1083</td></tr>
<tr><td>B4</td><td>21/55/66</td><td>820</td><td>835</td><td>130B1084</td></tr>
</table>
</div>

**Tableau 11.16 Détails**

**Étape 3**

![](_img/p0177-11.png){width=161px}

**Étape 2**

![](_img/p0177-13.png){width=308px}

*Illustration 11.31 Support supérieur*

**11 11**

**Illustration 11.32 Positionnement**

<span id="page-178"></span>

Placer le variateur de fréquence sur le support inférieur, soulever le support supérieur. Lorsque le variateur de fréquence est en place, abaisser le support supérieur.

**Étape 4**

![](_img/p0178-05.png){width=308px}

**Illustration 11.33 Serrage des vis**

Serrer ensuite les vis. Pour plus de sécurité, percer et installer les vis dans tous les trous.

<span id="page-179"></span>
