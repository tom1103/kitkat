# 6.3.11 1-9* T° moteur

**REMARQUE**

Le relais thermique électrique du variateur ne peut pas être utilisé comme protection de chaque moteur lorsque plusieurs moteurs sont utilisés. Prévoir une protection surcharge moteur séparée pour chacun.

### 1-90 Protect. thermique mot.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>–</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

La protection du moteur peut être améliorée en utilisant un éventail de techniques :

- Par l’intermédiaire d’un capteur PTC placé dans les enroulements du moteur et raccordé à l’une des entrées analogiques ou digitales (paramètre 1-93 Source Thermistance). Voir le _chapitre Connexion de la thermistance PTC_ .

- En calculant la charge thermique (ETR = relais thermique électronique), en fonction de la charge réelle et du temps. La charge thermique calculée est comparée au courant nominal du moteur IM,N et à la fréquence nominale du moteur fM,N. Voir le _chapitre ETR_ .

- Via un thermocontact mécanique (type Klixon). Voir le _chapitre Klixon_ .

Pour le marché d’Amérique du Nord : les fonctions ETR assurent la protection de classe 20 contre la surcharge du moteur en conformité avec NEC.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Absence protection</td><td>Pour une surcharge continue du moteur, si aucun avertissement ou alarme du variateur n’est souhaité.</td></tr>
<tr><td>[1]</td><td>Avertis. Thermist.</td><td>Active un avertissement lorsque la thermistance raccordée dans le moteur réagit à une surtempérature du moteur.</td></tr>
<tr><td>[2]</td><td>Arrêt thermistance</td><td>Arrête le variateur lorsque la thermistance raccordée dans le moteur réagit à une surtempérature du moteur.</td></tr>
<tr><td>[3]</td><td>ETR Avertis. 1</td><td>Calcule la charge lorsque le process 1 est actif et active un avertissement sur l’affichage quand le moteur est en surcharge. Programmer un signal d’avertissement via l’une des sorties digitales.</td></tr>
</table>
</div>

<span id="page-114"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>ETR Alarme 1</td><td>Calcule la charge lorsque le process 1 est actif et arrête le variateur quand le moteur est en surcharge. Programmer un signal d’avertissement via l’une des sorties digitales. Le signal apparaît en cas d’avertissement et si le variateur s’arrête (avertissement thermique).</td></tr>
<tr><td>[5]</td><td>ETR Avertis. 2</td><td>Identique à [3] ETR Avertis. 1, mais pour le process 2.</td></tr>
<tr><td>[6]</td><td>ETR Alarme 2</td><td>Identique à [4] ETR Alarme 1 mais pour le process 2.</td></tr>
<tr><td>[7]</td><td>ETR Avertis. 3</td><td>Identique à [3] ETR Avertis. 1, mais pour le process 3.</td></tr>
<tr><td>[8]</td><td>ETR Alarme 3</td><td>Identique à [4] ETR Alarme 1 mais pour le process 3.</td></tr>
<tr><td>[9]</td><td>ETR Avertis. 4</td><td>Identique à [3] ETR Avertis. 1, mais pour le process 4.</td></tr>
<tr><td>[10]</td><td>ETR Alarme 4</td><td>Identique à [4] ETR Alarme 1 mais pour le process 4.</td></tr>
<tr><td>[20]</td><td>ATEX ETR</td><td>Active la fonction de surveillance thermique des moteurs Ex-<br>e pour ATEX. Active le paramètre 1-94 ATEX ETR cur.lim. speed reduction, le paramètre 1-98 ATEX ETR interpol. points freq. et le paramètre 1-99 ATEX ETR interpol points current.</td></tr>
<tr><td>[21]</td><td>Advanced ETR</td><td></td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucun</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

**REMARQUE**

Régler l’entrée digitale sur [0] PNP - Actif à 24 V au paramètre 5-00 Mode E/S digital.

<span id="page-116"></span>

**REMARQUE**

Lors de l’utilisation du VLT® PTC Thermistor Card MCB 112, toujours sélectionner [0] Aucun.

Choisir l’entrée à laquelle la thermistance (capteur PTC) doit être connectée. Une option d’entrée analogique [1] Entrée ANA 53 ou [2] Entrée ANA 54 ne peut pas être sélectionnée si l’entrée analogique est déjà utilisée comme une source de référence (choisie au paramètre 3-15 Source référence 1, paramètre 3-16 Source référence 2 ou paramètre 3-17 Source référence 3).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Aucun</td><td></td></tr>
<tr><td>[1]</td><td>Entrée ANA 53</td><td></td></tr>
<tr><td>[2]</td><td>Entrée ANA 54</td><td></td></tr>
<tr><td>[3]</td><td>Entrée digitale 18</td><td></td></tr>
<tr><td>[4]</td><td>Entrée digitale 19</td><td></td></tr>
<tr><td>[5]</td><td>Entrée digitale 32</td><td></td></tr>
<tr><td>[6]</td><td>Entrée digitale 33</td><td></td></tr>
</table>
</div>

### 1-94 ATEX ETR Cur. Lim. Speed Reduction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Visible uniquement si le paramètre 1-90 Protect. thermique mot. est réglé sur [20] ATEX ETR.

Configurer la réponse de fonctionnement en limite de courant Ex-e.

0 % : Le variateur ne modifie aucun élément, hormis qu’il émet l’avertissement 164, ATEX ETR cur.lim.warning.

>0 % : Le variateur émet l’avertissement 163 ATEX ETR cur.lim.warning et réduit la vitesse du moteur selon la rampe 2 ( _groupe de paramètres 3-5* Rampe 2_ ).

#### Exemple :

Référence réelle = 50 tr/min

Paramètre 1-94 ATEX ETR Cur. Lim. Speed Reduction = 20 %

Référence résultante = 40 tr/min

### 1-95 Type de capteur KTY

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Sonde KTY 1</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le type de capteur de thermistance utilisé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Capteur KTY 1</td><td>1 kΩ à 100 °C (212 °F).</td></tr>
<tr><td>[1]</td><td>Sonde KTY 2</td><td>1 kΩ à 25 °C (77 °F).</td></tr>
</table>
</div>

![](../../_img/p0116-19.png){width=701px}

<span id="page-117"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Sonde KTY 3</td><td>2 kΩ à 25 °C (77 °F).</td></tr>
<tr><td>[3]</td><td>Pt1000</td><td>1 kΩ à 0 °C (32 °F).</td></tr>
<tr><td>[4]</td><td>Ni1000 (6178 ppm/K)</td><td>1 kΩ à 0 °C (32 °F).</td></tr>
<tr><td>[5]</td><td>Ni1000-LG (TC5)</td><td>Exemples :<br>• Siemens LG-Ni1000<br>• Tasseron RTD Ni1000-TC5 1000 Ohm</td></tr>
</table>
</div>

### 1-96 Source Thermistance KTY

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>[0] Aucun</td><td>Type de paramètre :</td><td>Option</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>–</td></tr>
<tr><td>Type de données :</td><td>Uint8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la borne d’entrée analogique 54 à utiliser pour le raccordement du capteur de thermistance KTY/Pt1000/Ni1000. Il est impossible de sélectionner la borne 54 comme source de thermistance si elle est utilisée par ailleurs comme référence (voir paramètres 3-15 Source référence 1 à 3-17 Source référence 3).

|Connexion d|**REMARQUE**<br>u capteur de thermistance entre les bornes 54 et 55 (terre).|
|---|---|
|**Option**|**Nom**<br>**Description**|
|[0]*|Aucun|
|[2]|Entrée ANA 54|

### 1-97 Niveau de seuil KTY

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>80 °C</td><td>Type de paramètre :</td><td>Plage, -40 à 220 °C</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>100</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Sélectionner le niveau de seuil du capteur de thermistance pour la protection thermique du moteur.

1-98 ATEX ETR Interpol. Points Freq.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 1000 Hz, tableau [4]</td></tr>
<tr><td>Process :</td><td>1 process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 100 %, tableau [4]</td></tr>
<tr><td>Process :</td><td>2 process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Définition de la courbe de limite thermique. Par exemple, voir le paramètre 1-98 ATEX ETR Interpol. Points Freq.

### Points d’interpolation

Axe x : fm [Hz]

Axe y : Im/Im,n x 100 [%]

**Tableau 16: Points d’interpolation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Paramètre 1-98 ATEX ETR Interpol. Points Freq.</td><td>Parameter 1-99 ATEX ETR Interpol. Points Current</td></tr>
<tr><td>[0]=5 Hz</td><td>[0]=40 %</td></tr>
<tr><td>[1]=15 Hz</td><td>[1]=80 %</td></tr>
<tr><td>[2]=25 Hz</td><td>[2]=100 %</td></tr>
<tr><td>[3]=50 Hz</td><td>[3]=100 %</td></tr>
</table>
</div>

Utiliser les quatre points de courant [A] indiqués sur la plaque signalétique du moteur. Calculer les valeurs en % du courant nominal du moteur, Im/Im,n x 100 [%], et saisir les valeurs dans le tableau. Tous les points de fonctionnement situés sous la courbe sont autorisés en permanence. Cependant, au-dessus de la ligne, ces points sont autorisés pendant une durée limitée seulement, calculée en fonction de la surcharge. Lorsque le courant de la machine est supérieur à 1,5 fois le courant nominal, l’arrêt est immédiat.

<span id="page-119"></span>

**REMARQUE**

Tous les points de limite de fréquence/courant de la plaque signalétique du moteur ou de la fiche technique du moteur doivent être programmés.
