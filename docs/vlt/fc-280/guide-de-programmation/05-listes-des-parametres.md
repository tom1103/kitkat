# 5 Listes des paramètres

## 5.1 Introduction

### 5.1.1 Réglages par défaut

### Changements pendant le fonctionnement

TRUE (vrai) signifie que le paramètre peut être modifié alors que le variateur de fréquence fonctionne et FALSE (faux) signifie que ce dernier doit être arrêté avant de procéder à une modification.

## 4 process

Tous les process : Le paramètre peut être réglé séparément dans chacun des 4 process. Un même paramètre peut donc avoir 4 valeurs de données différentes. 1 process : la valeur des données est la même dans tous les process.

|**Type de**<br>**données**|**Description**|**Type**|
|---|---|---|
|2|Nombre entier 8 bits|Int8|
|3|Nombre entier 16 bits|Int16|
|4|Nombre entier 32 bits|Int32|
|5|Non signé 8 bits|Uint8|
|6|Non signé 16 bits|Uint16|
|7|Non signé 32 bits|Uint32|
|9|Chaîne visible|VisStr|
|33|Valeur normalisée 2 octets|N2|
|35|Séquence de bits de 16 variables<br>booléennes|V2|
|54|Différence de temps sans date|TimD|

|**Indice de conversion**|**Facteur de conversion**|
|---|---|
|100|1|
|75|3600000|
|74|3600|
|70|60|
|67|1/60|
|6|1000000|
|5|100000|
|4|10000|
|3|1000|
|2|100|
|1|10|
|0|1|
|-1|0,1|
|-2|0,01|
|-3|0,001|
|-4|0,0001|
|-5|0,00001|
|-6|0,000001|
|-7|0,0000001|

**Tableau 5.2 Tableau de conversion**

**Tableau 5.1 Type de données**

### 5.1.2 Conversion

Les caractéristiques de chaque paramètre sont données en réglage d'usine. Les valeurs de paramètre ne sont transmises que sous la forme de nombres entiers. Les facteurs de conversion sont donc utilisés pour transmettre des nombres décimaux.

Le Paramétre 4-12 Vitesse moteur limite basse [Hz] a un facteur de conversion de 0,1. Pour régler la fréquence minimale sur 10 Hz, transmettre la valeur 100. Un facteur de conversion de 0,1 signifie que la valeur transmise est multipliée par 0,1. La valeur 100 est donc lue sous la forme 10,0.

Exemples :

0 s⇒indice de conversion 0

0,00 s⇒indice de conversion -2

0 ms⇒indice de conversion -3 0,00 ms⇒indice de conversion -5

<span id="page-113"></span>

### 5.1.3 Paramètres actifs/inactifs dans les différents modes de contrôle d'entraînement

+ indique que le paramètre est actif sous ce mode.

- indique que le paramètre est inactif sous ce mode.

|**Paramétre 1-10 Motor Construction**|**Moteur CA**|
|---|---|
|**Paramétre 1-01 Motor Control Principle**|**Mode U/f**<br>**VVC**<sup>**+**</sup>|
|Paramétre 1-00 Mode Config.||
|[0] Boucle ouverte vitesse|+<br>+|
|[1] Boucle fermée vit.|-<br>+|
|[2] Couple|-<br>+|
|[3] Boucle fermée|+<br>+|
|[4] Boucl.ouverte couple|-<br>+|
|[7] Boucl.ouv. vit. PID ét.|+<br>+|
|Paramétre 1-03 Caract.couple|-<br>+<sup>1, 2, 3)</sup>|
|Paramétre 1-06 Sens horaire|+<br>+|
|Paramétre 1-20 Puissance moteur [kW]<br>(paramétre 0-03 Regional Settings=[0] International)|+<br>+|
|Paramétre 1-22 Tension moteur|+<br>+|
|Paramétre 1-23 Fréq. moteur|+<br>+|
|Paramétre 1-24 Courant moteur|+<br>+|
|Paramétre 1-25 Vit.nom.moteur|+<br>+|
|Paramétre 1-29 Adaptation auto. au moteur (AMA)|+<br>+|
|Paramétre 1-30 Résistance stator (Rs)|+<br>+|
|Paramétre 1-33 Réactance fuite stator (X1)|+<br>+|
|Paramétre 1-35 Réactance principale (Xh)|+<br>+|
|Paramétre 1-39 Pôles moteur|+<br>+|

**Tableau 5.3 Paramètres actifs/inactifs**

- 1) Couple constant

2) Couple variable

3) AEO

|**Paramétre 1-10 Construction moteur**|**Moteur**|**CA**|
|---|---|---|
|**Paramétre 1-01 Principe Contrôle Moteur**|**Mode U/f**|**VVC**<sup>**+**</sup>|
|Paramétre 1-50 Magnétisation moteur à vitesse nulle|-|+|
|Paramétre 1-52 Magnétis. normale vitesse min [Hz]|-|+|
|Paramétre 1-55 Caract. V/f - U|+|-|
|Paramétre 1-56 Caract. V/f - f|+|-|
|Paramétre 1-60 Comp.charge à vit.basse|-|+|
|Paramétre 1-61 Compens. de charge à vitesse élevée|-|+|
|Paramétre 1-62 Comp. gliss.|-|+<sup>4)</sup>|
|Paramétre 1-63 Cste tps comp.gliss.|+<sup>5)</sup>|+|
|Paramétre 1-64 Amort. résonance|+|+|
|Paramétre 1-65 Tps amort.resonance|+|+|
|Paramétre 1-71 Retard démar.|+|+|
|Paramétre 1-72 Fonction au démar.|+|+|
|Paramétre 1-73 Démarr. volée|-|+|
|Paramétre 1-75 Vit.de dém.[Hz]|-|+|
|Paramétre 1-76 Courant Démar.|-|+|

**Tableau 5.4 Paramètres actifs/inactifs**

- 4) Inutilisé lorsque paramétre 1-03 Caract.couple = VT.

- 5) Partie de l'atténuation des résonances.

<span id="page-114"></span>

### Listes des paramètres

|**Paramétre 1-10 Construction moteur**|**Moteur CA**|
|---|---|
|**Paramétre 1-01 Principe Contrôle Moteur**|**Mode U/f**<br>**VVC**<sup>**+**</sup>|
|Paramétre 1-80 Fonction à l'arrêt|+<br>+|
|Paramétre 1-82 Vit. min. pour fonct. à l'arrêt [Hz]|+<br>+|
|Paramétre 1-90 Protect. thermique mot.|+<br>+|
|Paramétre 1-93 Source Thermistance|+<br>+|
|Paramétre 2-00 I maintien CC|+<br>+|
|Paramétre 2-01 Courant frein CC|+<br>+|
|Paramétre 2-02 Temps frein CC|+<br>+|
|Paramétre 2-04 Vitesse frein CC [Hz]|+<br>+|
|Paramétre 2-10 Fonction Frein et Surtension|+<sup>6)</sup><br>+|
|Paramétre 2-11 Frein Res (ohm)|+<br>+|
|Paramétre 2-12 P. kW Frein Res.|+<br>+|
|Paramétre 2-16 Courant max. frein CA|-<br>+|
|Paramétre 2-17 Contrôle Surtension|+<br>+|
|Paramétre 2-19 Gain surtension|+<br>+|
|Paramétre 2-20 Activation courant frein.|+<br>+|
|Paramétre 2-22 Activation vit. Frein[Hz]|+<br>+|

**Tableau 5.5 Paramètres actifs/inactifs**

6) Pas de freinage CA

<span id="page-115"></span>

## 5.2 Listes des paramètres

### 5.2.1 0- Fonction./Affichage

|**Numé**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**|**Indice de**|**Type**|
|---|---|---|---|---|---|---|
|**ro de**<br>**para**||||**en cours de**<br>**fonction-**|**conversion**||
|**mètre**||||**nement**|||
|**0-0* Ba**|**sic Settings**||||||
|0-01|Langue|[0] English|1 set-up|TRUE|-|Uint8|
|0-02|Unité vit. mot.|[1] Hz|2 set-ups|FALSE|-|Uint8|
|0-03|Réglages régionaux|[0] International|1 set-up|FALSE|-|Uint8|
|0-04|État exploi. à mise ss tension|[1] Arr.forcé, réf.mémor|All set-ups|TRUE|-|Uint8|
|0-06|Type réseau|ExpressionLimit|1 set-up|FALSE|-|Uint8|
|0-07|Freinage CC auto IT|[1] Actif|1 set-up|FALSE|-|Uint8|
|**0-1* G**|**estion process**||||||
|0-10|Process actuel|[1] Proc.1|1 set-up|TRUE|-|Uint8|
|0-11|Programmer process|[9] Process actuel|1 set-up|TRUE|-|Uint8|
|0-12|Ce réglage lié à|[20] Lié|All set-ups|FALSE|-|Uint8|
|0-14|Lecture: prog. process/canal|0 N/A|All set-ups|TRUE|0|Int32|
|0-16|Application Selection|[0] None|1 set-up|FALSE|-|Uint8|
|**0-2* Ec**|**ran LCP**||||||
|0-20|Affich. ligne 1.1 petit|1602|All set-ups|TRUE|-|Uint16|
|0-21|Affich. ligne 1.2 petit|1614|All set-ups|TRUE|-|Uint16|
|0-22|Affich. ligne 1.3 petit|1610|All set-ups|TRUE|-|Uint16|
|0-23|Affich. ligne 2 grand|1613|All set-ups|TRUE|-|Uint16|
|0-24|Affich. ligne 3 grand|1502|All set-ups|TRUE|-|Uint16|
|**0-3* Le**|**cture LCP**||||||
|0-30|Unité lect. déf. par utilisateur|[1] %|1 set-up|TRUE|-|Uint8|
|0-31|Val.min.lecture déf.par utilis.|0 CustomReadoutUnit|1 set-up|TRUE|-2|Int32|
|0-32|Val.max. déf. par utilis.|100 CustomReadoutUnit|1 set-up|TRUE|-2|Int32|
|0-37|Affich. texte 1|[]|1 set-up|TRUE|0|VisStr[21]|
|0-38|Affich. texte 2|[]|1 set-up|TRUE|0|VisStr[26]|
|0-39|Affich. texte 3|[]|1 set-up|TRUE|0|VisStr[26]|
|**0-4* Cl**|**avier LCP**||||||
|0-40|Touche [Hand on] sur LCP|[1] Activé|All set-ups|TRUE|-|Uint8|
|0-42|Touche [Auto on] sur LCP|[1] Activé|All set-ups|TRUE|-|Uint8|
|0-44|Touche [Off/Reset] sur LCP|[1] Activé|All set-ups|TRUE|-|Uint8|
|**0-5* Co**|**pie/Sauvegarde**||||||
|0-50|Copie LCP|[0] Pas de copie|1 set-up|FALSE|-|Uint8|
|0-51|Copie process|[0] Pas de copie|1 set-up|FALSE|-|Uint8|
|**0-6* M**|**ot de passe**||||||
|0-60|Mt de passe menu princ.|0 N/A|1 set-up|TRUE|0|Uint16|

<span id="page-116"></span>

### 5.2.2 1- Charge et moteur

|**Numé**<br>**ro de**<br>**para**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**mètre**||||**nement**|||
|**1-0* R**|**églages généraux**||||||
|1-00|Mode Config.|[0] Boucle ouverte vitesse|All set-ups|TRUE|-|Uint8|
|1-01|Principe Contrôle Moteur|[1] VVCplus|All set-ups|FALSE|-|Uint8|
|1-03|Caract.couple|[0] Compresseur CT|All set-ups|FALSE|-|Uint8|
|1-06|Sens horaire|[0] Normal|1 set-up|FALSE|-|Uint8|
|1-08|Motor Control Bandwidth|ExpressionLimit|1 set-up|FALSE|-|Uint8|
|**1-1* Sé**|**lection Moteur**||||||
|1-10|Construction moteur|[0] Asynchron|1 set-up|FALSE|-|Uint8|
|1-14|Amort. facteur gain|120 %|All set-ups|TRUE|0|Int16|
|1-15|Const. temps de filtre faible vitesse|ExpressionLimit|All set-ups|TRUE|-2|Uint16|
|1-16|Const. temps de filtre vitesse élevée|ExpressionLimit|All set-ups|TRUE|-2|Uint16|
|1-17|Const. temps de filtre tension|ExpressionLimit|All set-ups|TRUE|-3|Uint16|
|**1-2* M**|**otor Data**||||||
|1-20|Puissance moteur [kW]|ExpressionLimit|All set-ups|FALSE|-|Uint8|
|1-22|Tension moteur|ExpressionLimit|All set-ups|FALSE|0|Uint16|
|1-23|Fréq. moteur|ExpressionLimit|All set-ups|FALSE|0|Uint16|
|1-24|Courant moteur|ExpressionLimit|All set-ups|FALSE|-2|Uint32|
|1-25|Vit.nom.moteur|ExpressionLimit|All set-ups|FALSE|67|Uint16|
|1-26|Couple nominal cont. moteur|ExpressionLimit|All set-ups|FALSE|-1|Uint32|
|1-29|Adaptation auto. au moteur (AMA)|[0] Inactif|All set-ups|FALSE|-|Uint8|
|**1-3* D**|**onnées mot. av. I**||||||
|1-30|Résistance stator (Rs)|ExpressionLimit|All set-ups|FALSE|-3|Uint32|
|1-31|Résistance rotor (Rr)|ExpressionLimit|All set-ups|FALSE|-3|Uint32|
|1-33|Réactance fuite stator (X1)|ExpressionLimit|All set-ups|FALSE|-3|Uint32|
|1-35|Réactance principale (Xh)|ExpressionLimit|All set-ups|FALSE|-2|Uint32|
|1-37|Inductance axe d (Ld)|ExpressionLimit|All set-ups|FALSE|-6|Int32|
|1-38|Inductance axe q(Lq)|ExpressionLimit|All set-ups|FALSE|-6|Int32|
|1-39|Pôles moteur|ExpressionLimit|All set-ups|FALSE|0|Uint8|
|**1-4* D**|**onnées mot. av. II**||||||
|1-40|FCEM à 1000 tr/min.|ExpressionLimit|All set-ups|FALSE|0|Uint16|
|1-42|Longueur câble moteur|50 m|All set-ups|FALSE|0|Uint8|
|1-43|Longueur câble moteur (pieds)|164 ft|All set-ups|FALSE|0|Uint16|
|1-44|d-axis Inductance Sat. (LdSat)|ExpressionLimit|All set-ups|FALSE|-6|Int32|
|1-45|q-axis Inductance Sat. (LqSat)|ExpressionLimit|All set-ups|FALSE|-6|Int32|
|1-46|Gain détection position|100 %|All set-ups|TRUE|0|Uint16|
|1-48|Current at Min Inductance for d-axis|100 %|All set-ups|FALSE|0|Int16|
|1-49|Courant à inductance min.|100 %|All set-ups|FALSE|0|Uint16|
|**1-5* Lo**|**ad Indep. Setting**||||||
|1-50|Magnétisation moteur à vitesse nulle|100 %|All set-ups|TRUE|0|Uint16|
|1-52|Magnétis. normale vitesse min [Hz]|1 Hz|All set-ups|TRUE|-1|Uint16|
|1-55|<br>Caract. V/f - U|ExpressionLimit|<br>All set-ups|FALSE|-1|Uint16|
|1-56|Caract. V/f - f|ExpressionLimit|<br>All set-ups|FALSE|-1|Uint16|
|**1-6* Lo**|**ad Depen. Setting**||||||
|1-60|Comp.charge à vit.basse|100 %|All set-ups|TRUE|0|Int16|
|1-61|Compens. de charge à vitesse élevée|100 %|All set-ups|TRUE|0|Int16|
|1-62|Comp. gliss.|ExpressionLimit|All set-ups|TRUE|0|Int16|
|1-63|Cste tps comp.gliss.|0.1 s|All set-ups|TRUE|-2|Uint16|
|1-64|<br>Amort. résonance|100 %|<br>All set-ups|TRUE|0|Uint16|

<span id="page-117"></span>

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|1-65|Tps amort.resonance|0.005 s|All set-ups|TRUE|-3|Uint16|
|1-66|Courant min. à faible vitesse|50 %|All set-ups|TRUE|0|Uint32|
|**1-7* St**|**art Adjustments**||||||
|||[0] Détection position|||||
|1-70|Mode de démarrage PM|rotor|All set-ups|TRUE|-|Uint8|
|1-71|Retard démar.|0 s|All set-ups|TRUE|-1|Uint8|
|1-72|Fonction au démar.|[2] Roue libre temporisé|All set-ups|TRUE|-|Uint8|
|1-73|Démarr. volée|[0] Désactivé|All set-ups|TRUE|-|Uint8|
|1-75|Vit.de dém.[Hz]|ExpressionLimit|All set-ups|TRUE|-1|Uint16|
|1-76|Courant Démar.|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|1-78|Vit. max. démar. compress. [Hz]|0 Hz|All set-ups|TRUE|-1|Uint16|
|1-79|Tps max. démar. comp. avant arrêt|5 s|All set-ups|TRUE|-1|Uint8|
|**1-8* St**|**op Adjustments**||||||
|1-80|Fonction à l'arrêt|[0] Roue libre|All set-ups|TRUE|-|Uint8|
|1-82|Vit. min. pour fonct. à l'arrêt [Hz]|0 Hz|All set-ups|TRUE|-1|Uint16|
|1-83|Fonction de stop précis|[0] Stop précis rampe|All set-ups|FALSE|-|Uint8|
|1-84|Valeur compteur stop précis|100000 N/A|All set-ups|TRUE|0|Uint32|
|1-85|Tempo. arrêt compensé en vitesse|10 ms|All set-ups|TRUE|-3|Uint8|
|1-88|AC Brake Gain|1.4 N/A|All set-ups|TRUE|-1|Uint16|
|**1-9* T°**|**moteur**||||||
|1-90|Protect. thermique mot.|[0] Absence protection|All set-ups|TRUE|-|Uint8|
|1-93|Source Thermistance|[0] Aucun|All set-ups|FALSE|-|Uint8|

### 5.2.3 2- Freins

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modifi-**<br>**cation en**<br>**cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**2-0* Fr**|**ein-CC**||||||
|2-00|I maintien/préchauff.CC|50 %|All set-ups|TRUE|0|Uint16|
|2-01|Courant frein CC|50 %|All set-ups|TRUE|0|Uint16|
|2-02|Temps frein CC|10 s|All set-ups|TRUE|-1|Uint16|
|2-04|Vitesse frein CC [Hz]|0 Hz|All set-ups|TRUE|-1|Uint16|
|2-06|Courant de parking|100 %|All set-ups|TRUE|0|Uint16|
|2-07|Temps de parking|3 s|All set-ups|TRUE|-1|Uint16|
|**2-1* Br**|**ake Energy Funct.**||||||
|2-10|Fonction Frein et Surtension|[0] Inactif|All set-ups|TRUE|-|Uint8|
|2-11|Frein Res (ohm)|ExpressionLimit|All set-ups|FALSE|-1|Uint16|
|2-12|P. kW Frein Res.|ExpressionLimit|All set-ups|TRUE|0|Uint32|
|2-14|Réduc tens frein|0 V|All set-ups|FALSE|0|uint16|
|2-16|Courant max. frein CA|100 %|All set-ups|TRUE|-1|Uint16|
|2-17|Contrôle Surtension|[0] Désactivé|All set-ups|TRUE|-|Uint8|
|2-19|Gain surtension|100 %|All set-ups|TRUE|0|Uint16|
|**2-2* M**|**echanical Brake**||||||
|2-20|Activation courant frein.|0 A|All set-ups|TRUE|-2|Uint32|
|2-22|Activation vit. Frein[Hz]|0 Hz|All set-ups|TRUE|-1|Uint16|
|2-23|Activation retard frein|0 s|All set-ups|TRUE|-1|Uint8|

<span id="page-118"></span>

### 5.2.4 3- Référence / rampes

|**Numé**<br>**ro de**<br>**para**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**mètre**||||**nement**|||
|**3-0* Li**|**mites de réf.**||||||
|3-00|Plage de réf.|[0] Min - Max|All set-ups|TRUE|-|Uint8|
|3-01|Réf/Unité retour|ExpressionLimit|All set-ups|TRUE|-|Uint8|
|||0 ReferenceFeed-|||||
|3-02|Référence minimale|backUnit|All set-ups|TRUE|-3|Int32|
|3-03|Réf. max.|ExpressionLimit|All set-ups|TRUE|-3|Int32|
|3-04|Fonction référence|[0] Somme|All set-ups|TRUE|-|Uint8|
|**3-1* C**|**onsignes**||||||
|3-10|Réf.prédéfinie|0 %|All set-ups|TRUE|-2|Int16|
|3-11|Fréq.Jog. [Hz]|5 Hz|All set-ups|TRUE|-1|Uint16|
|3-12|Rattrap/ralentiss|0 %|All set-ups|TRUE|-2|Int16|
|3-14|Réf.prédéf.relative|0 %|All set-ups|TRUE|-2|Int16|
|3-15|Source référence 1|[1] Entrée ANA 53|All set-ups|TRUE|-|Uint8|
|3-16|Source référence 2|[0] Pas de fonction|All set-ups|TRUE|-|Uint8|
|3-17|Source référence 3|[11] Référence bus<br>locale|All set-ups|TRUE|-|Uint8|
|3-18|Echelle réf.relative|[0] Pas de fonction|All set-ups|TRUE|-|Uint8|
|**3-4* R**|**ampe 1**||||||
|3-40|Type rampe 1|[0] Linéaire|All set-ups|TRUE|-|Uint8|
|3-41|Temps d'accél. rampe 1|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|3-42|Temps décél. rampe 1|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|**3-5* R**|**ampe 2**||||||
|3-50|Type rampe 2|[0] Linéaire|All set-ups|TRUE|-|Uint8|
|3-51|Temps d'accél. rampe 2|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|3-52|Temps décél. rampe 2|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|**3-6* R**|**amp 3**||||||
|3-60|Type rampe 3|[0] Linéaire|All set-ups|TRUE|-|Uint8|
|3-61|Temps d'accél. rampe 3|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|3-62|Temps décél. rampe 3|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|**3-7* R**|**amp 4**||||||
|3-70|Type rampe 4|[0] Linéaire|All set-ups|TRUE|-|Uint8|
|3-71|Temps d'accél. rampe 4|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|3-72|Temps décél. rampe 4|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|**3-8* A**|**utres rampes**||||||
|3-80|Tps rampe Jog.|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|3-81|Temps rampe arrêt rapide|ExpressionLimit|1 set-up|TRUE|-2|Uint32|
|**3-9* Di**|**gital Pot.Meter**||||||
|3-90|Dimension de pas|0.10 %|All set-ups|TRUE|-2|Uint16|
|3-92|Restauration de puissance|[0] Inactif|All set-ups|TRUE|-|Uint8|
|3-93|Limite maximale|100 %|All set-ups|TRUE|0|Int16|
|3-94|Limite minimale|-100 %|All set-ups|TRUE|0|Int16|
|3-95|Retard de rampe|1000 ms|All set-ups|TRUE|-3|uint32|
|3-96|Maximum Limit Switch Reference|25 %|All set-ups|TRUE|0|Int16|

<span id="page-119"></span>

### 5.2.5 4- Limites/avertis.

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**4-1* Li**|**mites moteur**||||||
|4-10|Direction vit. moteur|[0] Sens horaire|All set-ups|FALSE|-|Uint8|
|4-11|Vit. mot., limite infér. [tr/min]|ExpressionLimit|All set-ups|TRUE|67|Uint16|
|4-12|Vitesse moteur limite basse [Hz]|0 Hz|All set-ups|TRUE|-1|Uint16|
|4-13|Vit.mot., limite supér. [tr/min]|ExpressionLimit|All set-ups|TRUE|67|Uint16|
|4-14|Vitesse moteur limite haute [Hz]|65 Hz|All set-ups|TRUE|-1|Uint16|
|4-16|Mode moteur limite couple|ExpressionLimit|All set-ups|TRUE|0|Uint16|
|4-17|Mode générateur limite couple|100 %|All set-ups|TRUE|0|Uint16|
|4-18|Limite courant|ExpressionLimit|All set-ups|TRUE|0|Uint16|
|4-19|Frq.sort.lim.hte|ExpressionLimit|All set-ups|FALSE|-1|Uint16|
|**4-2* Li**|**mit Factors**||||||
|4-20|Source facteur limite de couple|[0] Pas de fonction|All set-ups|TRUE|-|Uint8|
|4-21|Source facteur vitesse limite|[0] Pas de fonction|All set-ups|TRUE|-|Uint8|
|4-22|Break Away Boost|[0] Off|All set-ups|FALSE|-|Uint8|
|**4-3* Su**|**rv. retour mot.**||||||
|4-30|Fonction perte signal de retour moteur|[2] Alarme|All set-ups|TRUE|-|Uint8|
|4-31|Erreur vitesse signal de retour moteur|20 Hz|All set-ups|TRUE|0|Uint16|
|4-32|Fonction tempo. signal de retour moteur|0.05 s|All set-ups|TRUE|-2|Uint16|
|**4-4* Ad**|**j. Warnings 2**||||||
|4-40|Warning Freq. Low|ExpressionLimit|All set-ups|TRUE|-1|uint16|
|4-41|Warning Freq. High|ExpressionLimit|All set-ups|TRUE|-1|uint16|
|4-42|Adjustable Temperature Warning|0 N/A|All set-ups|TRUE|0|Uint8|
|**4-5* Ré**|**g.Avertis.**||||||
|4-50|Avertis. courant bas|0 A|All set-ups|TRUE|-2|Uint32|
|4-51|Avertis. courant haut|ExpressionLimit|All set-ups|TRUE|-2|Uint32|
|4-54|Avertis. référence basse|-4999 N/A|All set-ups|TRUE|-3|Int32|
|4-55|Avertis. référence haute|4999 N/A|All set-ups|TRUE|-3|Int32|
|4-56|Avertis.retour bas|-4999 ProcessCtrlUnit|All set-ups|TRUE|-3|Int32|
|4-57|Avertis.retour haut|4999 ProcessCtrlUnit|All set-ups|TRUE|-3|Int32|
|4-58|Surv. phase mot.|[1] Alarme 100 ms|All set-ups|FALSE|-|Uint8|
|**4-6* Bi**|**passe vit.**||||||
|4-61|Bipasse vitesse de [Hz]|0 Hz|All set-ups|TRUE|-1|Uint16|
|4-63|Bipasse vitesse à [Hz]|0 Hz|All set-ups|TRUE|-1|Uint16|

### 5.2.6 5- E/S Digitale

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**5-0* M**|**ode E/S digitales**||||||
|5-00|Mode E/S digital|[0] PNP|1 set-up|FALSE|-|Uint8|
|5-01|Mode born.27|[0] Entrée|All set-ups|TRUE|-|Uint8|
|**5-1* En**|**trées digitales**||||||
|5-10|E.digit.born.18|[8] Démarrage|All set-ups|TRUE|-|Uint8|
|5-11|E.digit.born.19|[10] Inversion|All set-ups|TRUE|-|Uint8|
|5-12|E.digit.born.27|ExpressionLimit|All set-ups|TRUE|-|Uint8|
|5-13|E.digit.born.29|[14] Jogging|All set-ups|TRUE|-|Uint8|

<span id="page-120"></span>

### Listes des paramètres

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|5-14|E.digit.born.32|[0] Inactif|All set-ups|TRUE|-|Uint8|
|5-15|E.digit.born.33|[0] Inactif|All set-ups|TRUE|-|Uint8|
|5-19|Arrêt de sécurité borne 37|[1] Arrêt sécurité alarme|1 set-up|TRUE|-|Uint8|
|**5-3* So**|**rties digitales**||||||
|5-30|S.digit.born.27|[0] Inactif|All set-ups|TRUE|-|Uint8|
|5-34|On Delay, Digital Output|0.01 s|All set-ups|TRUE|-2|uint16|
|5-35|Off Delay, Digital Output|0.01 s|All set-ups|TRUE|-2|uint16|
|**5-4* Re**|**lais**||||||
|5-40|Fonction relais|[1] Comm.prete|All set-ups|TRUE|-|Uint8|
|5-41|Relais, retard ON|0.01 s|All set-ups|TRUE|-2|Uint16|
|5-42|Relais, retard OFF|0.01 s|All set-ups|TRUE|-2|Uint16|
|**5-5* En**|**trée impulsions**||||||
|5-50|F.bas born.29|4 Hz|All set-ups|TRUE|0|Uint32|
|5-51|F.haute born.29|32000 Hz|All set-ups|TRUE|0|Uint32|
|5-52|Val.ret./Réf.bas.born.29|0 N/A|All set-ups|TRUE|-3|Int32|
|5-53|Val.ret./Réf.haut.born.29|ExpressionLimit|All set-ups|TRUE|-3|Int32|
|5-55|F.bas born.33|4 Hz|All set-ups|TRUE|0|Uint32|
|5-56|F.haute born.33|32000 Hz|All set-ups|TRUE|0|Uint32|
|5-57|Val.ret./Réf.bas.born.33|0 N/A|All set-ups|TRUE|-3|Int32|
|5-58|Val.ret./Réf.haut.born.33|ExpressionLimit|All set-ups|TRUE|-3|Int32|
|**5-6* So**|**rtie impulsions**||||||
|5-60|Fréq.puls./S.born.27|[0] Inactif|All set-ups|TRUE|-|Uint8|
|5-62|Fréq. max. sortie impulsions 27|5000 Hz|All set-ups|TRUE|0|Uint32|
|**5-7* En**|**trée cod. 24V**||||||
|5-70|Pts/tr cod.born.32 33|1024 N/A|All set-ups|FALSE|0|Uint16|
|5-71|Sens cod.born.32 33|[0] Sens horaire|All set-ups|FALSE|-|Uint8|
|**5-9* Co**|**ntrôle par bus**||||||
|5-90|Ctrl bus sortie dig.&relais|0 N/A|All set-ups|TRUE|0|Uint32|
|5-93|Ctrl par bus sortie impulsions 27|0 %|All set-ups|TRUE|-2|Uint16|
|5-94|Tempo. prédéfinie sortie impulsions 27|0 %|1 set-up|TRUE|-2|Uint16|

### 5.2.7 6- E/S ana.

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**6-0* M**|**ode E/S ana.**||||||
|6-00|Temporisation/60|10 s|All set-ups|TRUE|0|Uint8|
|6-01|Fonction/Tempo60|[0] Inactif|All set-ups|TRUE|-|Uint8|
|**6-1* En**|**trée ANA 53**||||||
|6-10|Ech.min.U/born.53|0.07 V|All set-ups|TRUE|-2|Uint16|
|6-11|Ech.max.U/born.53|10 V|All set-ups|TRUE|-2|Uint16|
|6-14|Val.ret./Réf.bas.born.53|0 N/A|All set-ups|TRUE|-3|Int32|
|6-15|Val.ret./Réf.haut.born.53|ExpressionLimit|All set-ups|TRUE|-3|Int32|
|6-16|Const.tps.fil.born.53|0.01 s|All set-ups|TRUE|-2|Uint16|
|6-18|Terminal 53 Digital Input|[0] Inactif|All set-ups|TRUE|-|Uint8|
|6-19|Terminal 53 mode|[1] Tension|1 set-up|TRUE|-|Uint8|
|**6-2* En**|**trée ANA 54**||||||
|6-20|Ech.min.U/born.54|0.07 V|All set-ups|TRUE|-2|Uint16|

<span id="page-121"></span>

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|6-21|Ech.max.U/born.54|10 V|All set-ups|TRUE|-2|Uint16|
|6-22|Ech.min.I/born.54|4 mA|All set-ups|TRUE|-5|Uint16|
|6-23|Ech.max.I/born.54|20 mA|All set-ups|TRUE|-5|Uint16|
|6-24|Val.ret./Réf.bas.born.54|0 N/A|All set-ups|TRUE|-3|Int32|
|6-25|Val.ret./Réf.haut.born.54|ExpressionLimit|All set-ups|TRUE|-3|Int32|
|6-26|Const.tps.fil.born.54|0.01 s|All set-ups|TRUE|-2|Uint16|
|6-29|Mode born.54|[1] Tension|1 set-up|TRUE|-|Uint8|
|**6-9* So**|**rtie analog./dig. 42**||||||
|6-90|Terminal 42 Mode|[0] 0-20 mA|All set-ups|TRUE|-|Uint8|
|6-91|Sortie ANA borne 42|[0] Inactif|All set-ups|TRUE|-|Uint8|
|6-92|Terminal 42 Digital Output|[0] Inactif|All set-ups|TRUE|-|Uint8|
|6-93|Echelle min s.born.42|0 %|All set-ups|TRUE|-2|Uint16|
|6-94|Echelle max s.born.42|100 %|All set-ups|TRUE|-2|Uint16|
|6-96|Ctrl bus sortie born. 42|0 N/A|All set-ups|TRUE|0|Uint16|
|6-98|Type variateur|0 N/A|1 set-up|FALSE|0|Uint8|

### 5.2.8 7- Contrôleurs

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**7-0* Sp**|**eed PID Ctrl.**||||||
|7-00|PID vit.source ret.|[20] None|All set-ups|FALSE|-|Uint8|
|7-02|PID vit.gain P|0.015 N/A|All set-ups|TRUE|-3|Uint16|
|7-03|PID vit.tps intég.|8 ms|All set-ups|TRUE|-4|Uint32|
|7-04|PID vit.tps diff.|30 ms|All set-ups|TRUE|-4|Uint16|
|7-05|PID vit.limit gain D|5 N/A|All set-ups|TRUE|-1|Uint16|
|7-06|PID vit.tps filtre|10 ms|All set-ups|TRUE|-4|Uint16|
|7-07|Speed PID Feedback Gear Ratio|1 N/A|All set-ups|FALSE|-4|Uint32|
|7-08|Speed PID Feed Forward Factor|0 %|All set-ups|FALSE|0|Uint16|
|**7-1* To**|**rque PID Ctrl.**||||||
|7-12|PI couple/Gain P|100 %|All set-ups|TRUE|0|Uint16|
|7-13|Tps intégr. PI couple|0.020 s|All set-ups|TRUE|-3|Uint16|
|**7-2* PI**|**Dproc/ctrl retour**||||||
|7-20|PID proc./1 retour|[0] Pas de fonction|All set-ups|TRUE|-|Uint8|
|7-22|PID proc./2 retours|[0] Pas de fonction|All set-ups|TRUE|-|Uint8|
|**7-3* PI**|**D proc./Régul.**||||||
|7-30|PID proc./Norm.Inv.|[0] Normal|All set-ups|TRUE|-|Uint8|
|7-31|Anti-satur. PID|[1] Actif|All set-ups|TRUE|-|Uint8|
|7-32|PID proc./Fréq.dém.|0 RPM|All set-ups|TRUE|67|Uint16|
|7-33|PID proc./Gain P|0.01 N/A|All set-ups|TRUE|-2|Uint16|
|7-34|PID proc./Tps intégral.|9999 s|All set-ups|TRUE|-2|Uint32|
|7-35|PID proc./Tps diff.|0 s|All set-ups|TRUE|-2|Uint16|
|7-36|PID proc./ Limit.gain D.|5 N/A|All set-ups|TRUE|-1|Uint16|
|7-38|Facteur d'anticipation PID process|0 %|All set-ups|TRUE|0|Uint16|
|7-39|Largeur de bande sur réf.|5 %|All set-ups|TRUE|0|Uint8|
|**7-4* Pr**|**ocess PID av. I**||||||
|7-40|Process PID I-part Reset|[0] Non|All set-ups|TRUE|-|Uint8|
|7-41|Process PID Output Neg. Clamp|-100 %|All set-ups|TRUE|0|Int16|

<span id="page-122"></span>

### Listes des paramètres

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|7-42|Process PID Output Pos. Clamp|100 %|All set-ups|TRUE|0|Int16|
|7-43|Process PID Gain Scale at Min. Ref.|100 %|All set-ups|TRUE|0|Int16|
|7-44|Process PID Gain Scale at Max. Ref.|100 %|All set-ups|TRUE|0|Int16|
|7-45|Process PID Feed Fwd Resource|[0] Pas de fonction|All set-ups|TRUE|-|Uint8|
|7-46|Process PID Feed Fwd Normal/ Inv. Ctrl.|[0] Normal|All set-ups|TRUE|-|Uint8|
|7-48|PCD Feed Forward|0 N/A|All set-ups|TRUE|0|Uint16|
|7-49|Process PID Output Normal/ Inv. Ctrl.|[0] Normal|All set-ups|TRUE|-|Uint8|
|**7-5* Pr**|**ocess PID av. II**||||||
|7-50|PID proc./PID étendu|[1] Activé|All set-ups|TRUE|-|Uint8|
|7-51|Process PID Feed Fwd Gain|1 N/A|All set-ups|TRUE|-2|Uint16|
|7-52|Controls dynamics of the feed-forward signal<br>when ramping up.|0.01 s|All set-ups|TRUE|-2|Uint32|
|7-53|Process PID Feed Fwd Ramp down|0.01 s|All set-ups|TRUE|-2|Uint32|
|7-56|Process PID Ref. Filter Time|0.001 s|All set-ups|TRUE|-3|Uint16|
|7-57|Process PID Fb. Filter Time|0.001 s|All set-ups|TRUE|-3|Uint16|
|**7-6* Co**|**nv. sign. retour**||||||
|7-60|Conversion retour 1|[0] Linéaire|All set-ups|TRUE|-|Uint8|
|7-62|Conversion retour 2|[0] Linéaire|All set-ups|TRUE|-|Uint8|

### 5.2.9 8- Comm. et options

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**8-0* Ge**|**neral Settings**||||||
|8-01|Type contrôle|[0] Digital. et mot ctrl.|All set-ups|TRUE|-|Uint8|
|8-02|Source mot de contrôle|ExpressionLimit|All set-ups|TRUE|-|Uint8|
|8-03|Ctrl.Action dépas.tps|1 s|1 set-up|TRUE|-1|Uint16|
|8-04|Mot de ctrl.Fonct.dépas.tps|[0] Inactif|1 set-up|TRUE|-|Uint8|
|8-07|Activation diagnostic|[0] Inactif|1 set-up|TRUE|-|Uint8|
|**8-1* Ct**|**rl. Word Settings**||||||
|8-10|Profil de ctrl|[0] Profil FC|All set-ups|TRUE|-|Uint8|
|8-14|Mot contrôle configurable|[1] Profil par défaut|All set-ups|TRUE|-|Uint8|
|8-19|Product Code|ExpressionLimit|1 set-up|TRUE|0|Uint32|
|**8-3* FC**|**Port Settings**||||||
|8-30|Protocole|[0] FC|1 set-up|TRUE|-|Uint8|
|8-31|Adresse|1 N/A|1 set-up|TRUE|0|Uint8|
|8-32|Vit. transmission|ExpressionLimit|1 set-up|TRUE|-|Uint8|
|8-33|Parité/bits arrêt|ExpressionLimit|1 set-up|TRUE|-|Uint8|
|8-35|Retard réponse min.|0.01 s|1 set-up|TRUE|-3|Uint16|
|8-36|Retard réponse max|ExpressionLimit|1 set-up|TRUE|-3|Uint16|
|8-37|Retard inter-char max|0.025 s|1 set-up|TRUE|-3|Uint16|
|**8-4* FC**|**MC protocol set**||||||
|8-42|Config. écriture PCD|ExpressionLimit|2 set-ups|TRUE|-|Uint8|
|8-43|Config. lecture PCD|ExpressionLimit|1 set-up|TRUE|-|uint8|
|**8-5* Di**|**gital/Bus**||||||
|8-50|Sélect.roue libre|[3] Digital ou bus|All set-ups|TRUE|-|Uint8|
|8-51|Sélect. arrêt rapide|[3] Digital ou bus|All set-ups|TRUE|-|Uint8|
|8-52|Sélect.frein CC|[3] Digital ou bus|All set-ups|TRUE|-|Uint8|

<span id="page-123"></span>

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|8-53|Sélect.dém.|[3] Digital ou bus|All set-ups|TRUE|-|Uint8|
|8-54|Sélect.Invers.|[3] Digital ou bus|All set-ups|TRUE|-|Uint8|
|8-55|Sélect.proc.|[3] Digital ou bus|All set-ups|TRUE|-|Uint8|
|8-56|Sélect. réf. par défaut|[3] Digital ou bus|All set-ups|TRUE|-|Uint8|
|8-57|Sélect OFF2 Profidrive|[3] Digital ou bus|All set-ups|TRUE|-|Uint8|
|8-58|Profidrive OFF3 Select|[3] Digital ou bus|All set-ups|TRUE|-|Uint8|
|**8-7* Pr**|**otocol SW Version**||||||
|8-79|Protocol Firmware version|ExpressionLimit|1 set-up|FALSE|-2|Uint16|
|**8-8* Di**|**agnostics port FC**||||||
|8-80|Compt.message bus|0 N/A|1 set-up|TRUE|0|Uint32|
|8-81|Compt.erreur bus|0 N/A|1 set-up|TRUE|0|Uint32|
|8-82|Compt.message esclave|0 N/A|1 set-up|TRUE|0|Uint32|
|8-83|Compt.erreur esclave|0 N/A|1 set-up|TRUE|0|Uint32|
|8-84|Mess. esclaves envoyés|0 N/A|1 set-up|TRUE|0|Uint32|
|8-85|Erreurs tempo esclave|0 N/A|1 set-up|TRUE|0|Uint32|
|8-88|Reset diagnostics port FC|[0] Pas de reset|1 set-up|TRUE|-|Uint8|
|**8-9* Re**|**tour bus**||||||
|8-90|Vitesse Bus Jog 1|100 RPM|All set-ups|TRUE|67|Uint16|
|8-91|Vitesse Bus Jog 2|200 RPM|All set-ups|TRUE|67|Uint16|

### 5.2.10 9- PROFIdrive

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|9-00|Pt de cons.|0 N/A|All set-ups|TRUE|0|Uint16|
|9-07|Valeur réelle|0 N/A|All set-ups|FALSE|0|Uint16|
|9-15|Config. écriture PCD|ExpressionLimit|1 set-up|TRUE|-|Uint16|
|9-16|Config. lecture PCD|ExpressionLimit|1 set-up|TRUE|-|Uint16|
|9-18|Adresse station|126 N/A|1 set-up|TRUE|0|Uint8|
|9-19|Drive Unit System Number|1037 N/A|All set-ups|TRUE|0|Uint16|
|9-22|Sélection Télégramme|[100] Aucun|1 set-up|TRUE|-|Uint8|
|9-23|Signaux pour PAR|0|All set-ups|TRUE|-|Uint16|
|9-27|Edition param.|[1] Activé|1 set-up|FALSE|-|Uint16|
|9-28|CTRL process|[1] Maître cycl.activé|1 set-up|FALSE|-|Uint8|
|9-44|Compt. message déf.|0 N/A|All set-ups|TRUE|0|Uint16|
|9-45|Code déf.|0 N/A|All set-ups|TRUE|0|Uint16|
|9-47|N° déf.|0 N/A|All set-ups|TRUE|0|Uint16|
|9-52|Compt. situation déf.|0 N/A|All set-ups|TRUE|0|Uint16|
|9-53|Mot d'avertissement profibus.|0 N/A|All set-ups|TRUE|0|V2|
|||[255] Pas vit. trans.|||||
|9-63|Vit. Trans. réelle|trouv.|All set-ups|TRUE|-|Uint8|
|9-64|Identific. dispositif|0 N/A|All set-ups|TRUE|0|Uint16|
|9-65|N° profil|0 N/A|All set-ups|TRUE|0|OctStr[2]|
|9-67|Mot de contrôle 1|0 N/A|All set-ups|TRUE|0|V2|
|9-68|Mot d'Etat 1|0 N/A|All set-ups|TRUE|0|V2|
|9-70|Edit Set-up|[9] Process actuel|1 set-up|TRUE|-|Uint8|
|9-71|Sauv.Données Profibus|[0] Inactif|All set-ups|TRUE|-|Uint8|
|9-72|Reset Var.Profibus|[0] Aucune action|1 set-up|FALSE|-|Uint8|

<span id="page-124"></span>

### Listes des paramètres

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|9-75|Identification DO|0 N/A|All set-ups|TRUE|0|Uint16|
|9-80|Paramètres définis (1)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-81|Paramètres définis (2)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-82|Paramètres définis (3)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-83|Paramètres définis (4)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-84|Paramètres définis (5)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-85|Defined Parameters (6)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-90|Paramètres modifiés (1)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-91|Paramètres modifiés (2)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-92|Paramètres modifiés (3)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-93|Paramètres modifiés (4)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-94|Paramètres modifiés (5)|0 N/A|All set-ups|FALSE|0|Uint16|
|9-99|Compteur révision Profibus|0 N/A|All set-ups|TRUE|0|Uint16|

### 5.2.11 10- Bus réseau CAN

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**10-0* C**|**ommon Settings**||||||
|10-01|Sélection de la vitesse de transmission|[20] 125 Kbps|1 set-up|TRUE|-|Uint8|
|10-02|Node ID|127 N/A|1 set-up|TRUE|0|Uint8|
|10-05|Cptr lecture erreurs transmis.|0 N/A|All set-ups|TRUE|0|Uint8|
|10-06|Cptr lecture erreurs reçues|0 N/A|All set-ups|TRUE|0|Uint8|
|**10-3* P**|**arameter Access**||||||
|10-31|Store Data Values|[0] Off|All set-ups|TRUE|-|uint8|
|10-33|Toujours stocker|[0] Inactif|1 set-up|TRUE|-|Uint8|

### 5.2.12 12- Ethernet

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**12-0* R**|**églages IP**||||||
|12-00|Attribution adresse IP|[10] DCP|1 set-up|TRUE|-|Uint8|
|12-01|Adresse IP|0 N/A|1 set-up|TRUE|0|OctStr[4]|
|12-02|Masque sous-réseau|0 N/A|1 set-up|TRUE|0|OctStr[4]|
|12-03|Passerelle par défaut|0 N/A|1 set-up|TRUE|0|OctStr[4]|
|12-04|Serveur DHCP|0 N/A|1 set-up|TRUE|0|OctStr[4]|
|12-05|Bail expire|0 N/A|All set-ups|TRUE|0|TimD|
|12-06|Serveurs nom|0 N/A|1 set-up|TRUE|0|OctStr[4]|
|12-07|Nom de domaine|0 N/A|1 set-up|TRUE|0|VisStr[48]|
|12-08|Nom d'hôte|0 N/A|1 set-up|TRUE|0|VisStr[48]|
|12-09|Adresse physique|0 N/A|1 set-up|TRUE|0|VisStr[17]|
|**12-1* P**|**aramètres lien Ethernet**||||||
|12-10|État lien|[0] Pas de lien|All set-ups|TRUE|-|Uint8|
|12-11|Durée lien|ExpressionLimit|All set-ups|TRUE|0|TimD|
|12-12|Négociation auto|[1] Actif|1 set-up|TRUE|-|Uint8|

<span id="page-125"></span>

|**Numé**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**|**Indice de**|**Type**|
|---|---|---|---|---|---|---|
|**ro de**<br>**para**<br>**mètre**||||**en cours de**<br>**fonction-**<br>**nement**|**conversion**||
|12-13|Vitesse lien|[0] Aucun|1 set-up|TRUE|-|Uint8|
|12-14|Lien duplex|[1] Duplex intégral|1 set-up|TRUE|-|Uint8|
|12-18|Supervisor MAC|0 N/A|2 set-ups|TRUE|0|OctStr[6]|
|12-19|Supervisor IP Addr.|0 N/A|2 set-ups|TRUE|0|OctStr[4]|
|**12-2* P**|**rocess Data**||||||
|12-20|Instance de ctrl|ExpressionLimit|1 set-up|TRUE|0|Uint8|
|12-21|Proc./Ecrit.config.données|ExpressionLimit|All set-ups|TRUE|-|Uint16|
|12-22|Proc./Lect.config.données|ExpressionLimit|All set-ups|TRUE|-|Uint16|
|12-28|Stock.val.données|[0] Inactif|All set-ups|TRUE|-|Uint8|
|12-29|Toujours stocker|[0] Inactif|1 set-up|TRUE|-|Uint8|
|**12-3* E**|**therNet/IP**||||||
|12-30|Avertis.par.|0 N/A|All set-ups|TRUE|0|Uint16|
|12-31|Réf.NET|[0] Inactif|1 set-up|TRUE|-|Uint8|
|12-32|Ctrl.NET|[0] Inactif|1 set-up|TRUE|-|Uint8|
|12-33|Révision CIP|ExpressionLimit|All set-ups|TRUE|0|Uint16|
|12-34|Code produit CIP|ExpressionLimit|1 set-up|TRUE|0|Uint16|
|12-35|Paramètre EDS|0 N/A|All set-ups|TRUE|0|Uint32|
|12-37|Retard inhibition COS|0 N/A|All set-ups|TRUE|0|Uint16|
|12-38|Filtre COS|0 N/A|All set-ups|TRUE|0|Uint16|
|**12-8* +**|**services Ethernet**||||||
|12-80|Serveur FTP|[0] Désactivé|1 set-up|TRUE|-|Uint8|
|12-81|Serveur HTTP|[0] Désactivé|1 set-up|TRUE|-|Uint8|
|12-82|Service SMTP|[0] Désactivé|1 set-up|TRUE|-|Uint8|
|12-83|SNMP Agent|[1] Activé|2 set-ups|TRUE|-|Uint8|
|12-84|Address Conflict Detection|[1] Activé|2 set-ups|TRUE|-|Uint8|
|12-89|Port canal fiche transparente|4000 N/A|1 set-up|TRUE|0|Uint16|
|**12-9* E**|**thernet avancé**||||||
|12-90|Diagnostic câble|[0] Désactivé|1 set-up|TRUE|-|Uint8|
|12-91|Croisement auto|[1] Activé|1 set-up|TRUE|-|Uint8|
|12-92|Surveillance IGMP|[1] Activé|1 set-up|TRUE|-|Uint8|
|12-93|Longueur erreur câble|0 N/A|1 set-up|TRUE|0|Uint16|
|12-94|Protection tempête de diffusion|-1 %|1 set-up|TRUE|0|Int8|
|12-95|Filtre tempête de diffusion|[0] Diffusion uniqut|1 set-up|TRUE|-|Uint8|
|12-96|Config. port|ExpressionLimit|1 set-up|TRUE|-|Uint8|
|12-98|Compteurs interface|4000 N/A|All set-ups|TRUE|0|Uint32|
|12-99|Compteurs médias|0 N/A|All set-ups|TRUE|0|Uint32|

### 5.2.13 13- Logique avancée

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**13-0* R**|**églages SLC**||||||
|13-00|Mode contr. log avancé|[0] Inactif|1 set-up|TRUE|-|Uint8|
|13-01|Événement de démarrage|[39] Ordre de<br>démarrage|1 set-up|TRUE|-|Uint8|
|13-02|Événement d'arrêt|[40] Variateur arrêté|1 set-up|TRUE|-|Uint8|
|13-03|Reset SLC|[0] Pas de reset SLC|1 set-up|TRUE|-|Uint8|
|**13-1* C**|**omparateurs**||||||

<span id="page-126"></span>

#### Listes des paramètres

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|13-10|Opérande comparateur|[0] Désactivé|1 set-up|TRUE|-|Uint8|
|13-11|Opérateur comparateur|[1] ≈ (égal)|1 set-up|TRUE|-|Uint8|
|13-12|Valeur comparateur|0 N/A|1 set-up|TRUE|-3|Int32|
|**13-2* T**|**emporisations**||||||
|13-20|Tempo.contrôleur de logique avancé|0 s|1 set-up|TRUE|-2|Uint32|
|**13-4* R**|**ègles de Logique**||||||
|13-40|Règle de Logique Booléenne 1|[0] Faux|1 set-up|TRUE|-|Uint8|
|13-41|Opérateur de Règle Logique 1|[0] Désactivé|1 set-up|TRUE|-|Uint8|
|13-42|Règle de Logique Booléenne 2|[0] Faux|1 set-up|TRUE|-|Uint8|
|13-43|Opérateur de Règle Logique 2|[0] Désactivé|1 set-up|TRUE|-|Uint8|
|13-44|Règle de Logique Booléenne 3|[0] Faux|1 set-up|TRUE|-|Uint8|
|**13-5* É**|**tats**||||||
|13-51|Événement contr. log avancé|[0] Faux|1 set-up|TRUE|-|Uint8|
|13-52|Action contr. logique avancé|[0] Désactivé|1 set-up|TRUE|-|Uint8|

### 5.2.14 14- Fonct.particulières

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modifi-**<br>**cation en**<br>**cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**14-0* C**|**ommut.onduleur**||||||
|14-01|Fréq. commut.|ExpressionLimit|All set-ups|TRUE|-|Uint8|
|14-03|Surmodulation|[1] Actif|All set-ups|FALSE|-|Uint8|
|14-07|Dead Time Compensation Level|ExpressionLimit|All set-ups|FALSE|0|Uint8|
|14-08|Amort. facteur gain|ExpressionLimit|All set-ups|TRUE|0|Uint8|
|14-09|Dead Time Bias Current Level|ExpressionLimit|All set-ups|FALSE|0|Uint8|
|**14-1* S f**|**ecteur On/off**||||||
|14-10|Panne secteur|[0] Pas de fonction|All set-ups|FALSE|-|Uint8|
|14-11|Tension secteur si panne secteur|ExpressionLimit|All set-ups|TRUE|0|Uint16|
|14-12|Fonct.sur désiqui.réseau|[0] Alarme|1 set-up|TRUE|-|Uint8|
|14-15|Kin. Back-up Trip Recovery Level|ExpressionLimit|All set-ups|TRUE|-3|Uint32|
|**14-2* R**|**eset Functions**||||||
|14-20|Mode reset|[0] Reset manuel|All set-ups|TRUE|-|Uint8|
|14-21|Temps reset auto.|10 s|All set-ups|TRUE|0|Uint16|
|14-22|Mod. exploitation|[0] Fonction. normal|1 set-up|TRUE|-|Uint8|
|14-24|Délais Al./Limit.C|60 s|All set-ups|TRUE|0|Uint8|
|14-25|Délais Al./C.limit ?|60 s|All set-ups|TRUE|0|Uint8|
|14-27|Action en U limit.|[1] Avertissement|All set-ups|TRUE|-|Uint8|
|14-28|Réglages production|[0] Aucune action|1 set-up|FALSE|-|Uint8|
|14-29|Code service|0 N/A|1 set-up|TRUE|0|Uint32|
|**14-3* C**|**trl I lim. courant**||||||
|14-30|Ctrl.I limite, Gain P|100 %|All set-ups|TRUE|0|Uint16|
|14-31|Ctrl.I limite, tps Intég.|0.020 s|All set-ups|TRUE|-3|Uint16|
|14-32|Ctrl.I limite, tps filtre|5 ms|All set-ups|TRUE|-4|Uint16|
|**14-4* E**|**nergy Optimising**||||||
|14-40|Niveau VT|66 %|All set-ups|FALSE|0|Uint8|
|14-41|Magnétisation AEO minimale|66 %|All set-ups|FALSE|0|Uint8|
|14-44|d-axis current optimization for IPM|100 %|All set-ups|TRUE|0|Uint8|

<span id="page-127"></span>

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modifi-**<br>**cation en**<br>**cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**14-5* E**|**nvironnement**||||||
|14-50|Filtre RFI|[2] Grid Type|1 set-up|FALSE|-|Uint8|
|14-51|Compensation bus CC|[1] Actif|All set-ups|FALSE|-|Uint8|
|14-52|Contrôle ventil|[8] Variable-speed<br>mode|1 set-up|TRUE|-|Uint8|
|14-55|Filtre de sortie|[0] Pas de filtre|1 set-up|FALSE|-|Uint8|
|**14-6* D**|**éclasst auto**||||||
|14-61|Fonct. en surcharge onduleur|[0] Arrêt|All set-ups|TRUE|-|Uint8|
|14-63|Fréq. commutat° min.|[2] 2,0 kHz|1 set-up|FALSE|-|Uint8|
|14-64|Dead Time Compensation Zero Current Level|[0] Désactivé|All set-ups|FALSE|-|Uint8|
|14-65|Speed Derate Dead Time Compensation|ExpressionLimit|All set-ups|FALSE|0|Uint16|
|**14-8* O**|**ptions**||||||
|14-89|Option Detection|[0] Protect Option<br>Config.|1 set-up|TRUE|-|Uint8|
|**14-9* F**|**ault Settings**||||||
|14-90|Niveau panne|[3] Alarme verr.|All set-ups|TRUE|-|Uint8|

### 5.2.15 15- Info.variateur

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**15-0* D**|**onnées exploit.**||||||
|15-00|Heures mises ss tension|0 h|1 set-up|TRUE|74|Uint32|
|15-01|Heures fonction.|0 h|1 set-up|TRUE|74|Uint32|
|15-02|Compteur kWh|0 kWh|1 set-up|TRUE|75|Uint32|
|15-03|Mise sous tension|0 N/A|1 set-up|TRUE|0|Uint32|
|15-04|Surtemp.|0 N/A|1 set-up|TRUE|0|Uint16|
|15-05|Surtension|0 N/A|1 set-up|TRUE|0|Uint16|
|15-06|Reset comp. kWh|[0] Pas de reset|1 set-up|TRUE|-|Uint8|
|15-07|Reset compt. heures de fonction.|[0] Pas de reset|1 set-up|TRUE|-|Uint8|
|**15-3* J**|**ournal alarme**||||||
|15-30|Journal alarme : code|0 N/A|1 set-up|TRUE|0|Uint8|
|15-31|Journal alarme : valeur|0 N/A|1 set-up|TRUE|0|Int16|
|**15-4* D i**|**rive Identification**||||||
|15-40|Type. FC|0 N/A|1 set-up|FALSE|0|VisStr[7]|
|15-41|Partie puiss.|0 N/A|1 set-up|FALSE|0|VisStr[20]|
|15-42|Tension|0 N/A|1 set-up|FALSE|0|VisStr[20]|
|15-43|Version logiciel|0 N/A|1 set-up|FALSE|0|VisStr[20]|
|15-44|Compo.code cde|0 N/A|1 set-up|FALSE|0|VisStr[41]|
|15-45|Code composé var|0 N/A|All set-ups|FALSE|0|VisStr[40]|
|15-46|Code variateur|0 N/A|1 set-up|FALSE|0|VisStr[9]|
|15-48|Version LCP|0 N/A|1 set-up|FALSE|0|VisStr[21]|
|15-49|N°logic.carte ctrl.|0 N/A|1 set-up|FALSE|0|VisStr[21]|
|15-50|N°logic.carte puis|0 N/A|1 set-up|FALSE|0|VisStr[21]|
|15-51|N° série variateur|0 N/A|1 set-up|FALSE|0|VisStr[13]|
|15-52|Informations OEM|0 N/A|1 set-up|FALSE|0|VisStr[40]|
|15-53|N° série carte puissance|0 N/A|1 set-up|FALSE|0|VisStr[21]|

<span id="page-128"></span>

#### Listes des paramètres

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|15-57|Version fichier|0 N/A|1 set-up|FALSE|0|Uint8|
|15-59|Nom du fichier|0 N/A|1 set-up|FALSE|0|VisStr[16]|
|**15-6* I**|**dentif.Option**||||||
|15-60|Option montée|ExpressionLimit|All set-ups|FALSE|0|VisStr[30]|
|15-61|Version logicielle option|ExpressionLimit|All set-ups|FALSE|0|VisStr[20]|
|15-70|Option A|0 N/A|All set-ups|FALSE|0|VisStr[30]|
|15-71|Vers.logic.option A|0 N/A|All set-ups|FALSE|0|VisStr[20]|
|**15-9* P**|**arameter Info**||||||
|15-92|Paramètres définis|0 N/A|1 set-up|TRUE|0|Uint16|
|15-97|Type application|0 N/A|1 set-up|TRUE|0|Uint32|
|15-98|Type.VAR.|0 N/A|1 set-up|FALSE|0|VisStr[56]|
|15-99|Métadonnées param.?|0 N/A|1 set-up|FALSE|0|Uint16|

### 5.2.16 16- Lecture données

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**16-0* É**|**tat général**||||||
|16-00|Mot contrôle|0 N/A|1 set-up|TRUE|0|Uint16|
|16-01|Réf. [unité]|0 ReferenceFeedbackUnit|1 set-up|TRUE|-3|Int32|
|16-02|Réf. %|0 %|1 set-up|TRUE|-1|Int16|
|16-03|Mot état [binaire]|0 N/A|1 set-up|TRUE|0|Uint16|
|16-05|Valeur réelle princ. [%]|0 %|1 set-up|TRUE|-2|Int16|
|16-09|Lect.paramétr.|0 CustomReadoutUnit|1 set-up|TRUE|-2|Int32|
|**16-1***|**Motor Status**||||||
|16-10|Puissance moteur [kW]|0 kW|1 set-up|TRUE|-3|Uint32|
|16-11|Puissance moteur[CV]|0 hp|1 set-up|TRUE|-3|Uint32|
|16-12|Tension moteur|0 V|1 set-up|TRUE|-1|Uint32|
|16-13|Fréquence moteur|0 Hz|1 set-up|TRUE|-1|Uint32|
|16-14|Courant moteur|0 A|1 set-up|TRUE|-2|Uint16|
|16-15|Fréquence [%]|0 %|1 set-up|TRUE|-1|Uint16|
|16-16|Couple [Nm]|0 Nm|All set-ups|FALSE|-1|Int32|
|16-17|Vitesse moteur [tr/min]|0 RPM|All set-ups|FALSE|67|Int32|
|16-18|Thermique moteur|0 %|1 set-up|TRUE|0|Uint8|
|16-20|Angle moteur|0 N/A|All set-ups|TRUE|0|Uint16|
|16-22|Couple [%]|0 %|All set-ups|FALSE|0|Int16|
|**16-3* D**|**rive Status**||||||
|16-30|Tension DC Bus|0 V|1 set-up|TRUE|0|Uint32|
|16-33|Puis.Frein. /2 min|0 kW|All set-ups|FALSE|0|Uint32|
|16-34|Temp. radiateur|0 °C|1 set-up|TRUE|100|Int8|
|16-35|Thermique onduleur|0 %|1 set-up|TRUE|0|Uint8|
|16-36|InomVLT|0 A|1 set-up|TRUE|-2|Uint16|
|16-37|ImaxVLT|0 A|1 set-up|TRUE|-2|Uint16|
|16-38|Etat ctrl log avancé|0 N/A|1 set-up|TRUE|0|Uint8|
|16-39|Temp. carte ctrl.|0 °C|All set-ups|FALSE|100|Uint16|
|**16-5* R**|**ef. & Feedb.**||||||
|16-50|Réf.externe|0 %|1 set-up|TRUE|-1|Int16|
|16-52|Signal de retour [Unité]|0 ProcessCtrlUnit|1 set-up|TRUE|-3|Int32|

<span id="page-129"></span>

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|16-53|Référence pot. dig.|0 N/A|All set-ups|FALSE|-2|Int16|
|16-57|Feedback [RPM]|0 RPM|All set-ups|FALSE|67|Int32|
|**16-6* I**|**nputs & Outputs**||||||
|16-60|Entrée dig.|0 N/A|1 set-up|TRUE|0|Uint16|
|16-61|Régl.commut.born.53|ExpressionLimit|1 set-up|TRUE|-|Uint8|
|16-62|Entrée ANA 53|1 N/A|1 set-up|TRUE|-2|Uint16|
|16-63|Régl.commut.born.54|ExpressionLimit|1 set-up|TRUE|-|Uint8|
|16-64|Entrée ANA 54|1 N/A|1 set-up|TRUE|-2|Uint16|
|16-65|Sortie ANA 42 [ma]|0 mA|1 set-up|TRUE|-2|Uint16|
|16-66|Sortie digitale [bin]|0 N/A|1 set-up|TRUE|0|VisStr[5]|
|16-67|Fréqu. entrée #29 [Hz]|0 N/A|All set-ups|FALSE|0|Int32|
|16-68|Fréqu. entrée #33 [Hz]|0 N/A|All set-ups|FALSE|0|Int32|
|16-69|Sortie impulsions 27 [Hz]|0 N/A|All set-ups|FALSE|0|Int32|
|16-71|Sortie relais [bin]|0 N/A|1 set-up|TRUE|0|Uint16|
|16-72|Compteur A|0 N/A|1 set-up|TRUE|0|Int16|
|16-73|Compteur B|0 N/A|1 set-up|TRUE|0|Int16|
|16-74|Compteur stop précis|0 N/A|All set-ups|TRUE|0|Uint32|
|**16-8* F**|**ieldbus & FC Port**||||||
|16-80|Mot ctrl.1 bus|0 N/A|1 set-up|TRUE|0|Uint16|
|16-82|Réf.1 port bus|0 N/A|1 set-up|TRUE|0|Int16|
|16-84|Impulsion démarrage|0 N/A|1 set-up|TRUE|0|Uint16|
|16-85|Mot ctrl.1 port FC|1084 N/A|1 set-up|FALSE|0|uint16|
|16-86|Réf.1 port FC|0 N/A|1 set-up|TRUE|0|Int16|
|**16-9* fi**|**Affich. diagnostics**||||||
|16-90|Mot d'alarme|0 N/A|1 set-up|TRUE|0|Uint32|
|16-91|Mot d'alarme 2|0 N/A|1 set-up|TRUE|0|Uint32|
|16-92|Mot avertis.|0 N/A|1 set-up|TRUE|0|Uint32|
|16-93|Mot d'avertissement 2|0 N/A|1 set-up|TRUE|0|Uint32|
|16-94|Mot état élargi|0 N/A|1 set-up|TRUE|0|Uint32|
|16-95|Mot état élargi 2|0 N/A|1 set-up|TRUE|0|Uint32|
|16-97|Alarm Word 3|0 N/A|1 set-up|TRUE|0|Uint32|

### 5.2.17 18- Lecture données 2

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**18-9* P**|**ID Readouts**||||||
|18-90|PID proc./Erreur|0 %|All set-ups|FALSE|-1|Int16|
|18-91|PID proc./Sortie|0 %|All set-ups|FALSE|-1|Int16|
|18-92|PID proc./Sortie lim. verr.|0 %|All set-ups|FALSE|-1|Int16|
|18-93|PID proc./Sortie à l'éch. gain|0 %|All set-ups|FALSE|-1|Int16|

<span id="page-130"></span>

### 5.2.18 21- Boucl.fermée ét.

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**21-0* E**|**xt. CL Autotuning**||||||
|21-09|Régl. auto PID|[0] Désactivé|All set-ups|TRUE|-|Uint8|
|**21-1* E**|**xt. CL 1 Ref./Fb.**||||||
|21-11|Référence min. ext. 1|0 ExtPID1Unit|All set-ups|TRUE|-3|Int32|
|21-12|Référence max. ext. 1|100 ExtPID1Unit|All set-ups|TRUE|-3|Int32|
|21-13|Source référence ext. 1|[0] Pas de fonction|All set-ups|TRUE|-|Uint8|
|21-14|Source retour ext. 1|[0] Pas de fonction|All set-ups|TRUE|-|Uint8|
|21-15|Consigne ext. 1|0 ExtPID1Unit|All set-ups|TRUE|-3|Int32|
|21-17|Réf. ext. 1 [unité]|0 ExtPID1Unit|All set-ups|TRUE|-3|Int32|
|21-18|Retour ext. 1 [unité]|0 ExtPID1Unit|All set-ups|TRUE|-3|Int32|
|21-19|Sortie ext. 1 [%]|0 %|All set-ups|TRUE|0|Int32|
|**21-2* E**|**xt. CL 1 PID**||||||
|21-20|Contrôle normal/inverse ext 1|[0] Normal|All set-ups|TRUE|-|Uint8|
|21-21|Gain proportionnel ext 1|0.01 N/A|All set-ups|TRUE|-2|Uint16|
|21-22|Tps intégral ext. 1|10000 s|All set-ups|TRUE|-2|Uint32|
|21-23|Temps de dérivée ext. 1|0 s|All set-ups|TRUE|-2|Uint16|
|21-24|Limit.gain.D ext. 1|5 N/A|All set-ups|TRUE|-1|Uint16|

### 5.2.19 22- Fonctions application

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**22-0* D**|**ivers**||||||
|22-02|Sleepmode CL Control Mode|[0] Normal|All set-ups|TRUE|-|Uint8|
|**22-4***|**Mode veille**||||||
|22-40|Tps de fct min.|10 s|All set-ups|TRUE|0|Uint16|
|22-41|Tps de veille min.|10 s|All set-ups|TRUE|0|Uint16|
|22-43|Vit. réveil [Hz]|10 N/A|All set-ups|TRUE|-1|Uint16|
|22-44|Différence réf/ret. réveil|10 %|All set-ups|TRUE|0|Uint8|
|22-45|Consign.surpres.|0 %|All set-ups|TRUE|0|Int8|
|22-46|Tps surpression max.|60 s|All set-ups|TRUE|0|Uint16|
|22-47|Vitesse veille [Hz]|0 N/A|All set-ups|TRUE|-1|Uint16|
|22-48|Sleep Delay Time|0 s|All set-ups|TRUE|0|Uint16|
|22-49|Wake-Up Delay Time|0 s|All set-ups|TRUE|0|Uint16|
|**22-6* D**|**étect.courroi.cassée**||||||
|22-60|Fonct.courroi.cassée|[0] Inactif|All set-ups|TRUE|-|Uint8|
|22-61|Coupl.courroi.cassée|10 %|All set-ups|TRUE|0|Uint8|
|22-62|Retar.courroi.cassée|10 s|All set-ups|TRUE|0|Uint16|

<span id="page-131"></span>

### 5.2.20 30- Caract.particulières

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**30-2* A**|**dv. Start Adjust**||||||
|30-20|High Starting Torque Time [s]|ExpressionLimit|All set-ups|TRUE|-2|Uint16|
|30-21|High Starting Torque Current [%]|ExpressionLimit|All set-ups|TRUE|-1|Uint32|
|30-22|Protec. rotor verr.|[0] Inactif|All set-ups|TRUE|-|Uint8|
|30-23|Tps détect° rotor bloqué [s]|0.10 s|All set-ups|TRUE|-2|Uint8|

### 5.2.21 32- Réglages base MCO

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**32-1* U**|**ser Unit**||||||
|32-11|Dénominateur unité utilisateur|1 N/A|1 set-up|FALSE|0|Uint32|
|32-12|Numérateur unité utilisateur|1 N/A|1 set-up|FALSE|0|Uint32|
|**32-6* P**|**ID**||||||
|32-67|Erreur de position maximale tolérée|2000000 N/A|1 set-up|TRUE|0|Uint32|
|**32-8* V**|**elocity&Acceleration**||||||
|32-80|Vitesse maximum (codeur)|1500 RPM|1 set-up|FALSE|67|Uint16|
|32-81|Rampe la + courte|1000 ms|1 set-up|TRUE|-3|Uint32|

### 5.2.22 33- Régl. MCO avancés

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**33-0* H**|**ome Motion**||||||
|33-00|Origine forcée|[0] Not forced|1 set-up|TRUE|-|Uint8|
|33-01|Décalage point zéro depuis pos. origine|0 N/A|1 set-up|TRUE|0|Int32|
|33-02|Rampe pour mvt origine|10 ms|1 set-up|TRUE|-3|Uint16|
|33-03|Vitesse pour mvt origine|100 RPM|1 set-up|TRUE|67|Int16|
|33-04|Comportement pendant mvt origine|[1] Arrière sans index|1 set-up|TRUE|-|Uint8|
|**33-4* L**|**imit Handling**||||||
|33-41|Lim. fin course logic. positive active|-500000 N/A|1 set-up|TRUE|0|Int32|
|33-42|Limite fin de course logicielle positive|500000 N/A|1 set-up|TRUE|0|Int32|
|33-43|Lim. fin course logic. négative active|[0] Inactif|1 set-up|TRUE|-|Uint8|
|33-44|Lim. fin course logic. positive active|[0] Inactif|1 set-up|TRUE|-|Uint8|
|33-47|Taille fenêtre cible|0 N/A|1 set-up|TRUE|0|Uint16|

<span id="page-132"></span>

### 5.2.23 34- Lect. données MCO

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**34-0* P**|**ar. écriture PCD**||||||
|34-01|Ecriture PCD 1 sur MCO|0 N/A|All set-ups|TRUE|0|Uint16|
|34-02|Ecriture PCD 2 sur MCO|0 N/A|All set-ups|TRUE|0|Uint16|
|34-03|Ecriture PCD 3 sur MCO|0 N/A|All set-ups|TRUE|0|Uint16|
|34-04|Ecriture PCD 4 sur MCO|0 N/A|All set-ups|TRUE|0|Uint16|
|34-05|Ecriture PCD 5 sur MCO|0 N/A|All set-ups|TRUE|0|Uint16|
|34-06|Ecriture PCD 6 sur MCO|0 N/A|All set-ups|TRUE|0|Uint16|
|34-07|Ecriture PCD 7 sur MCO|0 N/A|All set-ups|TRUE|0|Uint16|
|34-08|Ecriture PCD 8 sur MCO|0 N/A|All set-ups|TRUE|0|Uint16|
|34-09|Ecriture PCD 9 sur MCO|0 N/A|All set-ups|TRUE|0|Uint16|
|34-10|Ecriture PCD 10 sur MCO|0 N/A|All set-ups|TRUE|0|Uint16|
|**34-2* P**|**ar. lecture PCD**||||||
|34-21|Lecture MCO par PCD 1|0 N/A|All set-ups|TRUE|0|Uint16|
|34-22|Lecture MCO par PCD 2|0 N/A|All set-ups|TRUE|0|Uint16|
|34-23|Lecture MCO par PCD 3|0 N/A|All set-ups|TRUE|0|Uint16|
|34-24|Lecture MCO par PCD 4|0 N/A|All set-ups|TRUE|0|Uint16|
|34-25|Lecture MCO par PCD 5|0 N/A|All set-ups|TRUE|0|Uint16|
|34-26|Lecture MCO par PCD 6|0 N/A|All set-ups|TRUE|0|Uint16|
|34-27|Lecture MCO par PCD 7|0 N/A|All set-ups|TRUE|0|Uint16|
|34-28|Lecture MCO par PCD 8|0 N/A|All set-ups|TRUE|0|Uint16|
|34-29|Lecture MCO par PCD 9|0 N/A|All set-ups|TRUE|0|Uint16|
|34-30|Lecture MCO par PCD 10|0 N/A|All set-ups|TRUE|0|Uint16|
|**34-5***|**Données de process**||||||
|34-50|Position effective|0 N/A|All set-ups|TRUE|0|Int32|
|34-56|Erreur de traînée|0 N/A|All set-ups|TRUE|0|Int32|

<span id="page-133"></span>

### 5.2.24 37- Application Settings

|**Numé**<br>**ro de**<br>**para**<br>**mètre**|**Description du paramètre**|**Valeur par défaut**|**4-setup**|**Modification**<br>**en cours de**<br>**fonction-**<br>**nement**|**Indice de**<br>**conversion**|**Type**|
|---|---|---|---|---|---|---|
|**37-0* A**|**pplicationMode**||||||
|37-00|Application Mode|[0] Drive mode|1 set-up|FALSE|-|Uint8|
|**37-1* P**|**osition Control**||||||
|37-01|Pos. Feedback Source|[0] 24V Encoder|1 set-up|FALSE|-|uint8|
|37-02|Pos. Target|0 N/A|1 set-up|FALSE|0|Int32|
|37-03|Pos. Type|[0] Absolute|1 set-up|FALSE|-|uint8|
|37-04|Pos. Velocity|100 RPM|1 set-up|FALSE|67|uint16|
|37-05|Pos. Ramp Up Time|5000 ms|1 set-up|FALSE|-3|uint32|
|37-06|Pos. Ramp Down Time|5000 ms|1 set-up|FALSE|-3|uint32|
|37-07|Pos. Auto Brake Ctrl|[1] Enable|1 set-up|TRUE|-|uint8|
|37-08|Pos. Hold Delay|0 ms|1 set-up|TRUE|-3|uint32|
|37-09|Pos. Coast Delay|200 ms|1 set-up|TRUE|-3|uint16|
|37-10|Pos. Brake Delay|200 ms|1 set-up|TRUE|-3|uint16|
|37-11|Pos. Brake Wear Limit|0 N/A|1 set-up|TRUE|0|uint32|
|37-12|Pos. PID Anti Windup|[1] Enable|1 set-up|TRUE|-|uint8|
|37-13|Pos. PID Output Clamp|1000 N/A|1 set-up|TRUE|0|uint16|
|37-14|Pos. Ctrl. Source|[0] DI|1 set-up|TRUE|-|uint8|
|37-15|Pos. Direction Block|[0] No Blocking|1 set-up|TRUE|-|uint8|
|37-17|Pos. Ctrl Fault Behaviour|[0] Ramp Down&Brake|1 set-up|FALSE|-|uint8|
|37-18|Pos. Ctrl Fault Reason|[0] No Fault|1 set-up|TRUE|-|uint8|
|37-19|Pos. New Index|0 N/A|1 set-up|TRUE|0|uint8|

<span id="page-134"></span>
