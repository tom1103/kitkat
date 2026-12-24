# 6.3.11 1-9* T° moteur

**REMARQUE**

Le relais thermique électrique du variateur ne peut pas être utilisé comme protection de chaque moteur lorsque plusieurs moteurs sont utilisés. Prévoir une protection surcharge moteur séparée pour chacun.

### 1-90 Protect. thermique mot.

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

La protection du moteur peut être améliorée en utilisant un éventail de techniques :

- Par l’intermédiaire d’un capteur PTC placé dans les enroulements du moteur et raccordé à l’une des entrées analogiques ou digitales (paramètre 1-93 Source Thermistance). Voir le _chapitre Connexion de la thermistance PTC_ .

- En calculant la charge thermique (ETR = relais thermique électronique), en fonction de la charge réelle et du temps. La charge thermique calculée est comparée au courant nominal du moteur IM,N et à la fréquence nominale du moteur fM,N. Voir le _chapitre ETR_ .

- Via un thermocontact mécanique (type Klixon). Voir le _chapitre Klixon_ .

Pour le marché d’Amérique du Nord : les fonctions ETR assurent la protection de classe 20 contre la surcharge du moteur en conformité avec NEC.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Absence protection|Pour une surcharge continue du moteur, si aucun avertissement<br>ou alarme du variateur n’est souhaité.|
|[1]|Avertis. Thermist.|Active un avertissement lorsque la thermistance raccordée dans le<br>moteur réagit à une surtempérature du moteur.|
|[2]|Arrêt thermistance|Arrête le variateur lorsque la thermistance raccordée dans le<br>moteur réagit à une surtempérature du moteur.|
|[3]|ETR Avertis. 1|Calcule la charge lorsque le process 1 est actif et active un<br>avertissement sur l’affichage quand le moteur est en surcharge.<br>Programmer un signal d’avertissement via l’une des sorties<br>digitales.|

<span id="page-114"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[4]|ETR Alarme 1|Calcule la charge lorsque le process 1 est actif et arrête le variateur<br>quand le moteur est en surcharge. Programmer un signal<br>d’avertissement via l’une des sorties digitales. Le signal apparaît<br>en cas d’avertissement et si le variateur s’arrête (avertissement<br>thermique).|
|[5]|ETR Avertis. 2|Identique à[3] ETR Avertis. 1, mais pour le process 2.|
|[6]|ETR Alarme 2|Identique à[4] ETR Alarme 1mais pour le process 2.|
|[7]|ETR Avertis. 3|Identique à[3] ETR Avertis. 1, mais pour le process 3.|
|[8]|ETR Alarme 3|Identique à[4] ETR Alarme 1mais pour le process 3.|
|[9]|ETR Avertis. 4|Identique à[3] ETR Avertis. 1, mais pour le process 4.|
|[10]|ETR Alarme 4|Identique à[4] ETR Alarme 1mais pour le process 4.|
|[20]|ATEX ETR|Active la fonction de surveillance thermique des moteurs Ex-<br>e pour ATEX. Active leparamètre 1-94 ATEX ETR cur.lim. speed<br>reduction, leparamètre 1-98 ATEX ETR interpol. points freq.et le<br>paramètre 1-99 ATEX ETR interpol points current.|
|[21]|Advanced ETR||

**REMARQUE**

Si [20] ATEX ETR est sélectionné, suivre strictement les instructions décrites dans le chapitre consacré à ce point du manuel de configuration et les instructions fournies par le fabricant du moteur.

**REMARQUE**

Si [20] ATEX ETR est sélectionné, régler le paramètre 4-18 Limite courant sur 150 %.

Les fonctions ETR 1 à 4 calculent la charge uniquement lorsque le process dans lequel elles ont été sélectionnées est actif. Par exemple, ETR 3 commence le calcul lorsque le process 3 est sélectionné. Pour le marché d’Amérique du Nord : les fonctions ETR assurent la protection de classe 20 contre la surcharge du moteur en conformité avec NEC.

**REMARQUE**

Si la température du moteur est surveillée au moyen d’une thermistance, la PELV n’est pas respectée en cas de courts-circuits entre les enroulements du moteur et le capteur. Pour se conformer à la PELV, isoler correctement le moteur.

**REMARQUE**

Danfoss recommande l’utilisation d’une tension d’alimentation de thermistance de 24 V CC.

**REMARQUE**

La fonction de temporisation ETR ne fonctionne pas si le paramètre 1-10 Construction moteur = [1] PM, SPM non saillant.

**REMARQUE**

Pour un fonctionnement correct de la fonction ETR, le réglage du paramètre 1-03 Caract.couple doit convenir à l’application.

<span id="page-115"></span>

### 1-91 Ventil. ext. mot.

|Valeur par défaut :|[0] Non|Type de paramètre :<br>Option||
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :<br>–||
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai||
|**Option**|**Nom**|**Description**||
|[0]*|Non|Aucune ventilation externe n’est requise,<br>moteur est déclassé à faible vitesse.|c’est-à-dire que le|
|[1]|Oui|Applique une ventilation externe, ainsi le<br>à faible vitesse est inutile. La courbe supé<br>ci-dessus (fout= 1 x fM,N) est respectée si l<br>est inférieur au courant nominal du mote<br>Courant moteur). Si le courant du moteu<br>nominal, le temps de fonctionnement di<br>ventilateur n’était installé.|déclassement du moteur<br>rieure sur le graphique<br>e courant du moteur<br>ur (voirparamètre 1-24<br>r dépasse le courant<br>minue comme si aucun|
|||t [s]|052.13|
|||2000|e75za|
|||1000||
|||500<br>600||
|||100<br>60<br>200<br>400<br>300|fOUT = 2 x fM,N(parameter 1-23)<br>fOUT = 1 x fM,N|
|||50|fOUT = 0.2 x f M,N|
|||40||
|||30||
|||20|IM|
|||1.2<br>1.0<br>1.4<br>10<br>1.8<br>1.6<br>2.0|IM,N(parameter 1-24)|

**Illustration 36: Exemple avec application d’un ventilateur moteur externe**

### 1-93 Source Thermistance

|Valeur par défaut :|[0] Aucun|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

Régler l’entrée digitale sur [0] PNP - Actif à 24 V au paramètre 5-00 Mode E/S digital.

<span id="page-116"></span>

**REMARQUE**

Lors de l’utilisation du VLT® PTC Thermistor Card MCB 112, toujours sélectionner [0] Aucun.

Choisir l’entrée à laquelle la thermistance (capteur PTC) doit être connectée. Une option d’entrée analogique [1] Entrée ANA 53 ou [2] Entrée ANA 54 ne peut pas être sélectionnée si l’entrée analogique est déjà utilisée comme une source de référence (choisie au paramètre 3-15 Source référence 1, paramètre 3-16 Source référence 2 ou paramètre 3-17 Source référence 3).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Aucun||
|[1]|Entrée ANA 53||
|[2]|Entrée ANA 54||
|[3]|Entrée digitale 18||
|[4]|Entrée digitale 19||
|[5]|Entrée digitale 32||
|[6]|Entrée digitale 33||

### 1-94 ATEX ETR Cur. Lim. Speed Reduction

|Valeur par défaut :|0 %|Type de paramètre :|Plage, 0 à 100 %|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Visible uniquement si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR.

Configurer la réponse de fonctionnement en limite de courant Ex-e.

0 % : Le variateur ne modifie aucun élément, hormis qu’il émet l’avertissement 164, ATEX ETR cur.lim.warning.

>0 % : Le variateur émet l’avertissement 163 ATEX ETR cur.lim.warning et réduit la vitesse du moteur selon la rampe 2 ( _groupe de paramètres 3-5* Rampe 2_ ).

#### Exemple :

Référence réelle = 50 tr/min

Paramètre 1-94 ATEX ETR Cur. Lim. Speed Reduction = 20 %

Référence résultante = 40 tr/min

### 1-95 Type de capteur KTY

|Valeur par défaut :|[0] Sonde KTY 1|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le type de capteur de thermistance utilisé.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Capteur KTY 1|1 kΩ à 100 °C (212 °F).|
|[1]|Sonde KTY 2|1 kΩ à 25 °C (77 °F).|

![](../../_img/p0116-19.png){width=701px}

<span id="page-117"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[2]|Sonde KTY 3|2 kΩ à 25 °C (77 °F).|
|[3]|Pt1000|1 kΩ à 0 °C (32 °F).|
|[4]|Ni1000 (6178 ppm/K)|1 kΩ à 0 °C (32 °F).|
|[5]|Ni1000-LG (TC5)|Exemples :|
|||l<br>Siemens LG-Ni1000|
|||l<br>Tasseron RTD Ni1000-TC5 1000 Ohm|

### 1-96 Source Thermistance KTY

|Valeur par défaut :|[0] Aucun|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la borne d’entrée analogique 54 à utiliser pour le raccordement du capteur de thermistance KTY/Pt1000/Ni1000. Il est impossible de sélectionner la borne 54 comme source de thermistance si elle est utilisée par ailleurs comme référence (voir paramètres 3-15 Source référence 1 à 3-17 Source référence 3).

|Connexion d|**REMARQUE**<br>u capteur de thermistance entre les bornes 54 et 55 (terre).|
|---|---|
|**Option**|**Nom**<br>**Description**|
|[0]*|Aucun|
|[2]|Entrée ANA 54|

### 1-97 Niveau de seuil KTY

|Valeur par défaut :|80 °C|Type de paramètre :|Plage, -40 à 220 °C|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|100|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner le niveau de seuil du capteur de thermistance pour la protection thermique du moteur.

1-98 ATEX ETR Interpol. Points Freq.

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 1000 Hz, tableau [4]|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Visible uniquement si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR.

Saisir dans ce tableau les quatre points de fréquence [Hz] indiqués sur la plaque signalétique du moteur.

<span id="page-118"></span>

**REMARQUE**

Tous les points de limite de fréquence/courant de la plaque signalétique du moteur ou de la fiche technique moteur doivent être programmés.

![](../../_img/p0118-03.png){width=682px}

**Illustration 37: Exemple de courbe de limite thermique ETR ATEX**

Axe x : fm [Hz]

Axe y : Im/Im,n x 100 [%]

1-99 ATEX ETR Interpol. Points Current

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 100 %, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Définition de la courbe de limite thermique. Par exemple, voir le paramètre 1-98 ATEX ETR Interpol. Points Freq.

### Points d’interpolation

Axe x : fm [Hz]

Axe y : Im/Im,n x 100 [%]

**Tableau 16: Points d’interpolation**

|Paramètre 1-98 ATEX ETR Interpol. Points Freq.|Parameter 1-99 ATEX ETR Interpol. Points Current|
|---|---|
|[0]=5 Hz|[0]=40 %|
|[1]=15 Hz|[1]=80 %|
|[2]=25 Hz|[2]=100 %|
|[3]=50 Hz|[3]=100 %|

Utiliser les quatre points de courant [A] indiqués sur la plaque signalétique du moteur. Calculer les valeurs en % du courant nominal du moteur, Im/Im,n x 100 [%], et saisir les valeurs dans le tableau. Tous les points de fonctionnement situés sous la courbe sont autorisés en permanence. Cependant, au-dessus de la ligne, ces points sont autorisés pendant une durée limitée seulement, calculée en fonction de la surcharge. Lorsque le courant de la machine est supérieur à 1,5 fois le courant nominal, l’arrêt est immédiat.

<span id="page-119"></span>

**REMARQUE**

Tous les points de limite de fréquence/courant de la plaque signalétique du moteur ou de la fiche technique du moteur doivent être programmés.
