# 3 Programmation

## 3.1 Panneau de commande local (LCP)

Le LCP est divisé en quatre sections fonctionnelles :

- A. Affichage

- B. Touche Menu

- C. Touches de navigation et voyants

- D. Touches d’exploitation et voyants

![](_img/p0014-08.png){width=684px}

**Illustration 2: Panneau de commande local (LCP 32)**

##### A. Affichage

L’écran graphique LCD est éclairé par un rétroéclairage blanc lumineux et peut afficher soit trois lignes pleines (en mode programmation), soit deux lignes pleines et deux lignes et demie (en mode état). Le tableau suivant indique les informations pouvant s’afficher à l’écran.

**Tableau 3: Légende de la section A**

|**N°**|**Description**|
|---|---|
|1|Numéro et nom du paramètre.|
|2|Valeur de paramètre.|
|3|Le numéro de process montre le process actif et le process modifié (uniquement dans le menu Status). Le chiffre hors des pa-<br>renthèses correspond au process actif et le chiffre entre parenthèses correspond au process modifié. Par exemple, 1(2) signifie<br>1 pour le process actif et 2 pour le process modifié.|
|4|Le sens du moteur est indiqué en bas à gauche de l’écran par une petite flèche désignant le sens horaire ou le sens antihoraire.|
|5|Le triangle indique si le LCP est dans Status, Quick Menu ou Main Menu.|

##### B. Touche Menu

Appuyer sur [ _Menu_ ] pour alterner entre Status, Quick Menu ou Main Menu.

##### C. Touches de navigation et voyants

<span id="page-15"></span>

**Tableau 4: Légende de la section C**

|**N°**|**Description**|
|---|---|
|6|Com. (voyant jaune) : clignote pendant la communication du bus.|
|7|Allumé (voyant vert) : affiche l’état de la mise sous tension.|
|8|Avert. (voyant jaune) : indique un avertissement.|
|9|Alarme (voyant rouge) : indique une alarme.|
|10|[_Back_] : Renvoie à l’étape ou au niveau précédent de la structure de navigation.|
|11|Touche fléchée vers le haut, touche fléchée vers le bas et touche fléchée droite : pour se déplacer entre les groupes de para-<br>mètres ou paramètres et au sein des paramètres. Elles peuvent aussi être utilisées pour régler la référence locale.|
|12|[_OK_] : pour sélectionner un paramètre et pour accepter les changements des réglages des paramètres.|

##### D. Touches d’exploitation et voyants

**Tableau 5: Légende de la section D**

|**N°**|**Description**|
|---|---|
|13|[_Hand On_] : démarre le moteur et permet de commander le variateur via le LCP.|
||**REMARQUE**|
||[2] Coast inverseconstitue l’option par défaut pour leparamètre 5-12 Terminal 27 Digital Input. S’il n’y a pas une tension|
||de 24 V sur la borne 27, [_Hand On_] ne fait pas démarrer le moteur. Connecter la borne 12 à la borne 27.|
|14|[_Off/Reset_] : arrête le compresseur. En mode alarme, l’alarme est réinitialisée.|
|15|[_Auto On_] : Le variateur peut être commandé via les bornes de commande ou via la communication série.|

## 3.2 Menus

### 3.2.1 Menu Status

Dans le menu Status, les options de sélection sont :

- Fréquence moteur (Hz), paramètre 16-13 Frequency.

- Courant du moteur [A], paramètre 16-14 Motor Current.

- Référence de vitesse du moteur en pourcentage (%), paramètre 16-02 Reference [%].

- Signal de retour, paramètre 16-52 Feedback [Unit].

- Puissance du moteur, paramètre 16-10 Power [kW] pour kW, paramètre 16-11 Power [hp] pour HP. Si le paramètre 0-03 Regional Settings est réglé sur [1] North America, la puissance du moteur est affichée en HP et non en kW.

- Lect.Paramétr, paramètre 16-09 Custom Readout.

- Vitesse du moteur [tr/min], paramètre 16-17 Speed [RPM].

### 3.2.2 Quick Menu

#### 3.2.2.1 Présentation du Quick Menu

Utiliser le Quick Menu pour programmer les fonctions les plus courantes. Le Quick Menu est composé de :

- Assistant pour les applications en boucle ouverte.

- Assistant pour les applications en boucle fermée.

- Configuration du moteur.

<span id="page-16"></span>

- Modifications effectuées.

#### 3.2.2.2 Présentation de l’assistant de configuration

Le menu assistant intégré guide l’installateur dans la configuration du variateur d’une manière claire et structurée pour les applications en boucle ouverte et boucle fermée, et pour les réglages rapides du moteur.

![](_img/p0016-04.png){width=684px}

**Illustration 3: Câblage du variateur**

L’assistant est toujours accessible via le menu rapide. Appuyer sur [ _OK_ ] pour lancer l’assistant. Appuyer sur [ _Back_ ] pour revenir à l’écran d’état.

<span id="page-17"></span>

#### 3.2.2.3 Assistant de configuration pour applications en boucle ouverte

![](_img/p0017-02.png){width=684px}

**Illustration 4: Assistant de configuration pour applications en boucle ouverte**

<span id="page-18"></span>

**Tableau 6: Assistant de configuration pour applications en boucle ouverte**

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 0-03<br>Regional Settings|[0] International<br>[1] North America|[0] International|–|
|Paramètre 0-06<br>GridType|[0] 200–240 V/50 Hz/IT-grid<br>[1] 200–240 V/50 Hz/Delta<br>[2] 200–240 V/50 Hz|Dépend de la<br>taille|Sélectionner le mode d’exploitation pour le redémarrage<br>après la reconnexion du variateur à la tension réseau après<br>une mise hors tension.|
||[10] 380–440 V/50 Hz/IT-grid<br>[11] 380–440 V/50 Hz/Delta||**REMARQUE**|
||[12] 380–440 V/50 Hz<br>[20] 440–480 V/50 Hz/IT-grid<br>[21] 440–480 V/50 Hz/Delta||Les options avec_réseau IT_et_Delta_ne sont pas<br>disponibles pour les variantes du variateur en<br>conformité avec CEI/UL61800-5-1.|
||[22] 440–480 V/50 Hz<br>[30] 525–600 V/50 Hz/IT-grid<br>[31] 525–600 V/50 Hz/Delta<br>[32] 525–600 V/50 Hz<br>[100] 200–240 V/60 Hz/IT-grid<br>[101] 200–240 V/60 Hz/Delta<br>[102] 200–240 V/60 Hz<br>[110] 380–440 V/60 Hz/IT-grid<br>[111] 380–440 V/60 Hz/Delta<br>[112] 380–440 V/60 Hz<br>[120] 440–480 V/60 Hz/IT-grid<br>[121] 440–480 V/60 Hz/Delta<br>[122] 440–480 V/60 Hz<br>[130] 525–600 V/60 Hz/IT-grid<br>[131] 525–600 V/60 Hz/Delta<br>[132] 525–600 V/60 Hz|||

<span id="page-19"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre<br>1-10 Motor<br>Construction|*[0] Asynchron<br>[1] PM, non-salient SPM<br>[3] PM, salient IPM|[0] Asynchron|La définition de cette valeur de paramètre peut modifier<br>les paramètres suivants :<br>l<br>Paramètre 1-01 Motor Control Principle.<br>l<br>Paramètre 1-03 Torque Characteristics.<br>l<br>Paramètre 1-08 Motor Control Bandwidth.<br>l<br>Paramètre 1-14 Damping Gain.<br>l<br>Paramètre 1-15 Low Speed Filter Time Const.<br>l<br>Paramètre 1-16 High Speed Filter Time Const.<br>l<br>Paramètre 1-17 Voltage Filter Time Const.<br>l<br>Paramètre 1-20 Motor Power.<br>l<br>Paramètre 1-22 Motor Voltage.<br>l<br>Paramètre 1-23 Motor Frequency.<br>l<br>Paramètre 1-24 Motor Current.<br>l<br>Paramètre 1-25 Motor Nominal Speed.<br>l<br>Paramètre 1-26 Motor Cont. Rated Torque.<br>l<br>Paramètre 1-30 Stator Resistance (Rs).<br>l<br>Paramètre 1-33 Stator Leakage Reactance (X1).<br>l<br>Paramètre 1-35 Main Reactance (Xh).<br>l<br>Paramètre 1-37 d-axis Inductance (Ld).<br>l<br>Paramètre 1-38 q-axis Inductance (Lq).<br>l<br>Paramètre 1-39 Motor Poles.<br>l<br>Paramètre 1-40 Back EMF at 1000 RPM.<br>l<br>Paramètre 1-44 d-axis Inductance Sat. (LdSat).<br>l<br>Paramètre 1-45 q-axis Inductance Sat. (LqSat).<br>l<br>Paramètre 1-46 Position Detection Gain.<br>l<br>Paramètre 1-48 Current at Min Inductance for d-axis.<br>l<br>Paramètre 1-49 Current at Min Inductance for q-axis.<br>l<br>Paramètre 1-66 Min. Current at Low Speed.<br>l<br>Paramètre 1-70 PM Start Mode.<br>l<br>Paramètre 1-72 Start Function.<br>l<br>Paramètre 1-73 Flying Start.<br>l<br>Paramètre 1-80 Function at Stop.<br>l<br>Paramètre 1-82 Min Speed for Function at Stop [Hz].<br>l<br>Paramètre 1-90 Motor Thermal Protection.<br>l<br>Paramètre 2-00 DC Hold/Motor Preheat Current.<br>l<br>Paramètre 2-01 DC Brake Current.<br>l<br>Paramètre 2-02 DC Braking Time.<br>l<br>Paramètre 2-04 DC Brake Cut In Speed.<br>l<br>Paramètre 2-10 Brake Function.<br>l<br>Paramètre 4-14 Motor Speed High Limit [Hz].<br>l<br>Paramètre 4-19 Max Output Frequency.<br>l<br>Paramètre 4-58 Missing Motor Phase Function.<br>l<br>Paramètre 14-65 Speed Derate Dead Time<br>Compensation.|

<span id="page-20"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 1-20<br>Motor Power|0.12–110 kW/0.16–150 hp|Dépend de la<br>taille|Saisir la puissance du moteur à partir des données de la<br>plaque signalétique.|
|Paramètre 1-22<br>Motor Voltage|50–1000 V|Dépend de la<br>taille|Saisir la tension du moteur à partir des données de la<br>plaque signalétique.|
|Paramètre 1-23<br>Motor Frequency|20–400 Hz|Dépend de la<br>taille|Saisir la fréquence du moteur à partir des données de la<br>plaque signalétique.|
|Paramètre 1-24<br>Motor Current|0.01–1000.00 A|Dépend de la<br>taille|Saisir le courant du moteur à partir des données de la<br>plaque signalétique.|
|Paramètre1-25<br>Motor Nominal<br>Speed|50–60000 RPM|Dépend de la<br>taille|Saisir la vitesse nominale du moteur à partir des données<br>de la plaque signalétique.|
|Paramètre 1-26<br>Motor Cont. Rated<br>Torque|0.1–10000.0 Nm|Dépend de la<br>taille|Ce paramètre est disponible lorsque leparamètre 1-10<br>Motor Constructionest réglé sur les options activant le<br>mode de moteur permanent.|
||||**REMARQUE**|
||||La modification de ce paramètre affecte les réglages<br>des autres paramètres.|
|Paramètre 1-29<br>Automatic Motor<br>Adaption (AMA)|Voir leparamètre 1-29<br>Automatic Motor Adaption<br>(AMA).|[0] Off|L’exécution d’une AMA optimise les performances du mo-<br>teur.|
|Paramètre 1-30<br>Stator Resistance<br>(Rs)|0.000–9999.000 Ω|Dépend de la<br>taille|Définir la valeur de la résistance stator.|
|Paramètre 1-37 d-<br>axis Inductance<br>(Ld)|0.001–65535.000 mH|Dépend de la<br>taille|Saisir la valeur d’inductance de l’axe d. Celle-ci se trouve<br>sur la fiche technique des moteurs à magnétisation perma-<br>nente.|
|Paramètre 1-38 q-<br>axis Inductance<br>(Lq)|0.001–65535.000 mH|Dépend de la<br>taille|Saisir la valeur d’inductance de l’axe q.|
|Paramètre 1-39<br>Motor Poles|2–100|4|Saisir le nombre de pôles du moteur.|
|Paramètre 1-40<br>Back EMF at 1000<br>RPM|1–9000 V|Dépend de la<br>taille|Tension FCEM efficace phase à phase à 1 000 tr/min.|
|Paramètre 1-42<br>Motor Cable<br>Length|0–100 m|50 m|Saisir la longueur du câble moteur.|
|Paramètre 1-44 d-<br>axis Inductance<br>Sat. (LdSat)|0.001–65535.000 mH|Dépend de la<br>taille|Ce paramètre correspond à la saturation de l’inductance<br>de Ld. Idéalement, ce paramètre a la même valeur que<br>leparamètre 1-37 d-axis Inductance (Ld). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction,<br>saisir la valeur d’induction, c’est-à-dire 200 % du courant<br>nominal.|

![](_img/p0020-03.png){width=706px}

<span id="page-21"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 1-45 q-<br>axis Inductance<br>Sat. (LqSat)|0.001–65535.000 mH|Dépend de la<br>taille|Ce paramètre correspond à la saturation de l’inductance<br>de Lq. Idéalement, ce paramètre a la même valeur que<br>leparamètre 1-38 q-axis Inductance (Lq). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction,<br>saisir la valeur d’induction, c’est-à-dire 200 % du courant<br>nominal.|
|Paramètre 1-46<br>Position Detection<br>Gain|20–200%|100%|Règle l’amplitude de l’impulsion d’essai pendant la détec-<br>tion de position au début.|
|Paramètre 1-48<br>Current at Min<br>Inductance for d-<br>axis|20–200%|100%|Saisir le point de saturation de l’inductance.|
|Paramètre 1-49<br>Current at Min<br>Inductance for q-<br>axis|20–200%|100%|Ce paramètre spécifie la courbe de saturation des valeurs<br>d’inductance des axes d et q. De 20 à 100 % de ce para-<br>mètre, les inductances sont assimilées linéairement à des<br>valeurs approximatives à cause duparamètre 1-37 d-axis<br>Inductance (Ld), duparamètre 1-38 q-axis Inductance (Lq),<br>duparamètre 1-44 d-axis Inductance Sat. (LdSat), et du<br>paramètre 1-45 q-axis Inductance Sat. (LqSat).|
|Paramètre 1-70<br>PM Start Mode|[0] Rotor Detection<br>[1] Parking<br>[3] Rotor Last Position|[1] Parking|Sélectionner le mode de démarrage du moteur PM.|
|Paramètre 1-73<br>Flying Start|[0] Disabled<br>[1] Enabled|[0] Disabled|Sélectionner[1] Enabledpour permettre au variateur de<br>rattraper un moteur qui tourne à vide, en cas de chute de<br>la tension réseau. Sélectionner[0] Disabledsi la fonction<br>n’est pas requise. Lorsque ce paramètre est réglé sur[1] En-<br>abled, leparamètre 1-71 Start Delayet leparamètre 1-72<br>Start Functionn’ont aucune fonction. Leparamètre 1-73<br>Flying Startest actif en mode VVC+ uniquement.|
|Paramètre<br>3-02 Minimum<br>Reference|-4999.000–4999.000|0|La référence minimale est la valeur minimum pouvant être<br>obtenue en additionnant toutes les références.|
|Paramètre<br>3-03 Maximum<br>Reference|-4999.000–4999.000|50|La référence maximale est la valeur maximum pouvant être<br>obtenue en additionnant toutes les références.|
|Paramètre 3-41<br>Ramp 1 Ramp Up<br>Time|0.01–3600.00 s|Dépend de la<br>taille|Si un moteur asynchrone est sélectionné, la rampe<br>d’accélération va de 0 à la valeur nominale duparamètre<br>1-23 Motor Frequency. Si un moteur PM est sélectionné, la<br>rampe d’accélération va de 0 à la valeur duparamètre 1-25<br>Motor Nominal Speed.|
|Paramètre 3-42<br>Ramp 1 Ramp<br>Down Time|0.01–3600.00 s|Dépend de la<br>taille|Pour les moteurs asynchrones, la rampe de décélération va<br>de la valeur nominale duparamètre 1-23 Motor Frequency<br>à 0. Pour les moteurs PM, la rampe de décélération va de la<br>valeur duparamètre 1-25 Motor Nominal Speedà 0.|

![](_img/p0021-03.png){width=705px}

<span id="page-22"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 4-12<br>Motor Speed Low<br>Limit [Hz]|0.0–500.0 Hz|0.0 Hz|Saisir la limite minimale pour la vitesse basse.|
|Paramètre 4-14<br>Motor Speed High<br>Limit [Hz]|0.1–500.0 Hz|100.0 Hz|Saisir la limite maximale pour la vitesse haute.|
|Paramètre 4-19<br>Max Output<br>Frequency|0.0–500.0 Hz|100.0 Hz|Saisir la valeur de fréquence de sortie max. Si leparamètre<br>4-19 Max Output Frequencyest inférieur auparamètre<br>4-14 Motor Speed High Limit [Hz], leparamètre 4-14<br>Motor Speed High Limit [Hz]est réglé automatiquement<br>à la même valeur que leparamètre 4-19 Max Output<br>Frequency.|
|Paramètre 5-40<br>Function Relay|Voir leparamètre 5-40 Function<br>Relay.|[9] Alarm|Sélectionner la fonction pour contrôler le relais de sortie 1.|
|Paramètre 5-40<br>Function Relay|Voir leparamètre 5-40 Function<br>Relay.|[5] Drive running|Sélectionner la fonction pour contrôler le relais de sortie 2.|
|Paramètre 6-10<br>Terminal 53 Low<br>Voltage|0.00–10.00 V|0.07 V|Saisir la tension correspondant à la valeur de référence<br>basse.|
|Paramètre 6-11<br>Terminal 53 High<br>Voltage|0.00–10.00 V|10.00 V|Saisir la tension correspondant à la valeur de référence<br>haute.|
|Paramètre 6-12<br>Terminal 53 Low<br>Current|0.00–20.00 mA|4.00 mA|Saisir le courant correspondant à la valeur de référence<br>basse.|
|Paramètre 6-13<br>Terminal 53 High<br>Current|0.00–20.00 mA|20.00 mA|Saisir le courant correspondant à la valeur de référence<br>haute.|
|Paramètre 6-19<br>Terminal 53 mode|[0] Current mode<br>[1] Voltage mode|[1] Voltage mode|Sélectionner si la borne 53 est utilisée pour l’entrée de cou-<br>rant ou de tension.|
|Paramètre 30-22<br>Locked Rotor<br>Detection|[0] Off<br>[1] On|[0] Off|–|
|Paramètre 30-23<br>Locked Rotor<br>Detection Time [s]|0.05–1.00 s|0.10 s|–|

<span id="page-23"></span>

#### 3.2.2.4 Assistant de configuration pour applications en boucle fermée

![](_img/p0023-02.png){width=684px}

![](_img/p0023-03.png){width=354px}

*Illustration 5: Assistant de configuration pour applications en boucle fermée*

<span id="page-24"></span>

**Tableau 7: Assistant de configuration pour applications en boucle fermée**

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 0-03<br>Regional Settings|[0] International<br>[1] North America|[0] International|–|
|Paramètre 0-06<br>GridType|[0] 200–240 V/50 Hz/IT-grid<br>[1] 200–240 V/50 Hz/Delta<br>[2] 200–240 V/50 Hz|En fonction de la<br>taille|Sélectionner le mode d’exploitation pour le redémarrage<br>après la reconnexion du variateur à la tension réseau après<br>une mise hors tension.|
||[10] 380–440 V/50 Hz/IT-grid<br>[11] 380–440 V/50 Hz/Delta||**REMARQUE**|
||[12] 380–440 V/50 Hz<br>[20] 440–480 V/50 Hz/IT-grid<br>[21] 440–480 V/50 Hz/Delta||Les options avec_réseau IT_et_Delta_ne sont pas<br>disponibles pour les variantes du variateur en<br>conformité avec CEI/UL61800-5-1.|
||[22] 440–480 V/50 Hz<br>[30] 525–600 V/50 Hz/IT-grid<br>[31] 525–600 V/50 Hz/Delta<br>[32] 525–600 V/50 Hz<br>[100] 200–240 V/60 Hz/IT-grid<br>[101] 200–240 V/60 Hz/Delta<br>[102] 200–240 V/60 Hz<br>[110] 380–440 V/60 Hz/IT-grid<br>[111] 380–440 V/60 Hz/Delta<br>[112] 380–440 V/60 Hz<br>[120] 440–480 V/60 Hz/IT-grid<br>[121] 440–480 V/60 Hz/Delta<br>[122] 440–480 V/60 Hz<br>[130] 525–600 V/60 Hz/IT-grid<br>[131] 525–600 V/60 Hz/Delta<br>[132] 525–600 V/60 Hz|||
|Paramètre 1-00<br>Configuration<br>Mode|[0] Open Loop<br>[3] Process Closed Loop|[0] Open Loop|Sélectionner[3] Process Closed Loop.|

<span id="page-25"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre<br>1-10 Motor<br>Construction|*[0] Asynchron<br>[1] PM, non-salient SPM<br>[3] PM, salient IPM|[0] Asynchron|La définition de cette valeur de paramètre peut modifier<br>les paramètres suivants :<br>l<br>Paramètre 1-01 Motor Control Principle.<br>l<br>Paramètre 1-03 Torque Characteristics.<br>l<br>Paramètre 1-08 Motor Control Bandwidth.<br>l<br>Paramètre 1-14 Damping Gain.<br>l<br>Paramètre 1-15 Low Speed Filter Time Const.<br>l<br>Paramètre 1-16 High Speed Filter Time Const.<br>l<br>Paramètre 1-17 Voltage Filter Time Const.<br>l<br>Paramètre 1-20 Motor Power.<br>l<br>Paramètre 1-22 Motor Voltage.<br>l<br>Paramètre 1-23 Motor Frequency.<br>l<br>Paramètre 1-24 Motor Current.<br>l<br>Paramètre 1-25 Motor Nominal Speed.<br>l<br>Paramètre 1-26 Motor Cont. Rated Torque.<br>l<br>Paramètre 1-30 Stator Resistance (Rs).<br>l<br>Paramètre 1-33 Stator Leakage Reactance (X1).<br>l<br>Paramètre 1-35 Main Reactance (Xh).<br>l<br>Paramètre 1-37 d-axis Inductance (Ld).<br>l<br>Paramètre 1-38 q-axis Inductance (Lq).<br>l<br>Paramètre 1-39 Motor Poles.<br>l<br>Paramètre 1-40 Back EMF at 1000 RPM.<br>l<br>Paramètre 1-44 d-axis Inductance Sat. (LdSat).<br>l<br>Paramètre 1-45 q-axis Inductance Sat. (LqSat).<br>l<br>Paramètre 1-46 Position Detection Gain.<br>l<br>Paramètre 1-48 Current at Min Inductance for d-axis.<br>l<br>Paramètre 1-49 Current at Min Inductance for q-axis.<br>l<br>Paramètre 1-66 Min. Current at Low Speed.<br>l<br>Paramètre 1-70 PM Start Mode.<br>l<br>Paramètre 1-72 Start Function.<br>l<br>Paramètre 1-73 Flying Start.<br>l<br>Paramètre 1-80 Function at Stop.<br>l<br>Paramètre 1-82 Min Speed for Function at Stop [Hz].<br>l<br>Paramètre 1-90 Motor Thermal Protection.<br>l<br>Paramètre 2-00 DC Hold/Motor Preheat Current.<br>l<br>Paramètre 2-01 DC Brake Current.<br>l<br>Paramètre 2-02 DC Braking Time.<br>l<br>Paramètre 2-04 DC Brake Cut In Speed.<br>l<br>Paramètre 2-10 Brake Function.<br>l<br>Paramètre 4-14 Motor Speed High Limit [Hz].<br>l<br>Paramètre 4-19 Max Output Frequency.<br>l<br>Paramètre 4-58 Missing Motor Phase Function.<br>l<br>Paramètre 14-65 Speed Derate Dead Time<br>Compensation.|

<span id="page-26"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 1-20<br>Motor Power|0.12–110 kW/0.16–150 hp|Dépend de la<br>taille|Saisir la puissance du moteur à partir des données de<br>l’étiquette du produit.|
|Paramètre 1-22<br>Motor Voltage|50–1000 V|Dépend de la<br>taille|Saisir la tension du moteur à partir des données de<br>l’étiquette du produit.|
|Paramètre 1-23<br>Motor Frequency|20–400 Hz|Dépend de la<br>taille|Saisir la fréquence du moteur à partir des données de<br>l’étiquette du produit.|
|Paramètre 1-24<br>Motor Current|0.01–1000.00 A|Dépend de la<br>taille|Saisir le courant du moteur à partir des données de<br>l’étiquette du produit.|
|Paramètre1-25<br>Motor Nominal<br>Speed|50–60000 RPM|Dépend de la<br>taille|Saisir la vitesse nominale du moteur à partir des données<br>de l’étiquette du produit.|
|Paramètre 1-26<br>Motor Cont. Rated<br>Torque|0.1–10000.0 Nm|Dépend de la<br>taille|Ce paramètre est disponible lorsque leparamètre 1-10<br>Motor Constructionest réglé sur les options activant le<br>mode de moteur permanent.|
||||**REMARQUE**|
||||La modification de ce paramètre affecte les réglages<br>des autres paramètres.|
|Paramètre 1-29<br>Automatic Motor<br>Adaption (AMA)|Voir leparamètre 1-29<br>Automatic Motor Adaption<br>(AMA).|[0] Off|L’exécution d’une AMA optimise les performances du mo-<br>teur.|
|Paramètre 1-30<br>Stator Resistance<br>(Rs)|0.000–9999.000 Ω|Dépend de la<br>taille|Définir la valeur de la résistance stator.|
|Paramètre 1-37 d-<br>axis Inductance<br>(Ld)|0.001–65535.000 mH|Dépend de la<br>taille|Saisir la valeur d’inductance de l’axe d. Celle-ci se trouve<br>sur la fiche technique des moteurs à magnétisation perma-<br>nente.|
|Paramètre 1-38 q-<br>axis Inductance<br>(Lq)|0.001–65535.000 mH|Dépend de la<br>taille|Saisir la valeur d’inductance de l’axe q.|
|Paramètre 1-39<br>Motor Poles|2–100|4|Saisir le nombre de pôles du moteur.|
|Paramètre 1-40<br>Back EMF at 1000<br>RPM|1–9000 V|Dépend de la<br>taille|Tension FCEM efficace phase à phase à 1 000 tr/min.|
|Paramètre 1-42<br>Motor Cable<br>Length|0–100 m|50 m|Saisir la longueur du câble moteur.|
|Paramètre 1-44 d-<br>axis Inductance<br>Sat. (LdSat)|0.001–65535.000 mH|Dépend de la<br>taille|Ce paramètre correspond à la saturation de l’inductance<br>de Ld. Idéalement, ce paramètre a la même valeur que<br>leparamètre 1-37 d-axis Inductance (Ld). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction,<br>saisir la valeur d’induction, c’est-à-dire 200 % du courant<br>nominal.|

![](_img/p0026-03.png){width=706px}

<span id="page-27"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 1-45 q-<br>axis Inductance<br>Sat. (LqSat)|0.001–65535.000 mH|Dépend de la<br>taille|Ce paramètre correspond à la saturation de l’inductance<br>de Lq. Idéalement, ce paramètre a la même valeur que<br>leparamètre 1-38 q-axis Inductance (Lq). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction,<br>saisir la valeur d’induction, c’est-à-dire 200 % du courant<br>nominal.|
|Paramètre 1-46<br>Position Detection<br>Gain|20–200%|100%|Règle l’amplitude de l’impulsion d’essai pendant la détec-<br>tion de position au début.|
|Paramètre 1-48<br>Current at Min<br>Inductance for d-<br>axis|20–200%|100%|Saisir le point de saturation de l’inductance.|
|Paramètre 1-49<br>Current at Min<br>Inductance for q-<br>axis|20–200%|100%|Ce paramètre spécifie la courbe de saturation des valeurs<br>d’inductance des axes d et q. De 20 à 100 % de ce para-<br>mètre, les inductances sont assimilées linéairement à des<br>valeurs approximatives à cause duparamètre 1-37 d-axis<br>Inductance (Ld), duparamètre 1-38 q-axis Inductance (Lq),<br>duparamètre 1-44 d-axis Inductance Sat. (LdSat), et du<br>paramètre 1-45 q-axis Inductance Sat. (LqSat).|
|Paramètre 1-70<br>PM Start Mode|[0] Rotor Detection<br>[1] Parking<br>[3] Rotor Last Position|[1] Parking|Sélectionner le mode de démarrage du moteur PM.|
|Paramètre 1-73<br>Flying Start|[0] Disabled<br>[1] Enabled|[0] Disabled|Sélectionner[1] Enabledpour permettre au variateur de<br>rattraper un moteur qui tourne à vide (p. ex. applications<br>de ventilateur). Lorsque PM est sélectionné, ce paramètre<br>est activé.|
|Paramètre<br>3-02 Minimum<br>Reference|-4999.000–4999.000|0|La référence minimale est la valeur minimum pouvant être<br>obtenue en additionnant toutes les références.|
|Paramètre<br>3-03 Maximum<br>Reference|-4999.000–4999.000|50|La référence maximale est la valeur maximum pouvant être<br>obtenue en additionnant toutes les références.|
|Paramètre 3-10<br>Preset Reference|-100.00–100.00%|0.00|Saisir la consigne.|
|Paramètre 3-41<br>Ramp 1 Ramp Up<br>Time|0.01–3600.0 s|Dépend de la<br>taille|Rampe d’accélération de 0 à la valeur nominale du<br>paramètre 1-23 Motor Frequencypour les moteurs à induc-<br>tion. Rampe d’accélération de 0 à la valeur duparamètre<br>1-25 Motor Nominal Speedpour les moteurs PM.|
|Paramètre 3-42<br>Ramp 1 Ramp<br>Down Time|0.01–3600.0 s|Dépend de la<br>taille|Rampe de décélération de la valeur nominale du<br>paramètre 1-23 Motor Frequencyà 0 pour les moteurs à in-<br>duction. Rampe de décélération de la valeur duparamètre<br>1-25 Motor Nominal Speedà 0 pour les moteurs PM.|

<span id="page-28"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 4-12<br>Motor Speed Low<br>Limit [Hz]|0.0–500.0 Hz|0.0 Hz|Saisir la limite minimale pour la vitesse basse.|
|Paramètre 4-14<br>Motor Speed High<br>Limit [Hz]|0.1–500.0 Hz|100.0 Hz|Saisir la limite minimale pour la vitesse haute.|
|Paramètre 4-19<br>Max Output<br>Frequency|0.0–500.0 Hz|100.0 Hz|Saisir la valeur de fréquence de sortie max. Si leparamètre<br>4-19 Max Output Frequencyest inférieur auparamètre<br>4-14 Motor Speed High Limit [Hz], leparamètre 4-14<br>Motor Speed High Limit [Hz]est réglé automatiquement<br>à la même valeur que leparamètre 4-19 Max Output<br>Frequency.|
|Paramètre 6-20<br>Terminal 54 Low<br>Voltage|0.00–10.00 V|0.07 V|Saisir la tension correspondant à la valeur de référence<br>basse.|
|Paramètre 6-21<br>Terminal 54 High<br>Voltage|0.00–10.00 V|10.00 V|Saisir la tension correspondant à la valeur de référence<br>haute.|
|Paramètre 6-22<br>Terminal 54 Low<br>Current|0.00–20.00 mA|4.00 mA|Saisir le courant correspondant à la valeur de référence<br>basse.|
|Paramètre 6-23<br>Terminal 54 High<br>Current|0.00–20.00 mA|20.00 mA|Saisir le courant correspondant à la valeur de référence<br>haute.|
|Paramètre 6-24<br>Terminal 54 Low<br>Ref./Feedb. Value|-4999.000–4999.000|0.000|Saisir la valeur de signal de retour correspondant à la ten-<br>sion ou au courant défini auparamètre 6-20 Terminal 54<br>Low Voltage/paramètre 6-22 Terminal 54 Low Current.|
|Paramètre 6-25<br>Terminal 54 High<br>Ref./Feedb. Value|-4999.000–4999.000|50.000|Saisir la valeur du signal de retour correspondant à la ten-<br>sion ou au courant défini auparamètre 6-21 Terminal 54<br>High Voltage/paramètre 6-23 Terminal 54 High Current.|
|Paramètre 6-26<br>Terminal 54 Filter<br>Time Constant|0.00–10.00 s|0.01 s|Saisir la constante de temps de filtrage.|
|Paramètre 6-29<br>Terminal 54 mode|[0] Current mode<br>[1] Voltage mode|[1] Voltage mode|Sélectionner si la borne 54 est utilisée pour l’entrée de cou-<br>rant ou de tension.|
|Paramètre 20-81<br>PI Normal/Inverse<br>Control|[0] Normal<br>[1] Inverse|[0] Normal|Sélectionner[0] Normalpour que le contrôle de process<br>augmente la fréquence de sortie lorsque l’erreur de pro-<br>cess est positive. Sélectionner[1] Inversepour réduire la<br>fréquence de sortie.|
|Paramètre 20-83<br>PI Start Speed [Hz]|0.0–200.0 Hz|0.0 Hz|Saisir la vitesse du moteur à atteindre comme signal de dé-<br>marrage du régulateur PI.|
|Paramètre 20-93<br>PI Proportional<br>Gain|0.00–10.00|0.50|Saisir le gain proportionnel du régulateur de process. Une<br>régulation rapide est obtenue à une amplification élevée.<br>Cependant un gain trop important peut affecter la régula-<br>rité du process.|

<span id="page-29"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 20-94|0.10–9999.00 s|20.00 s|Saisir le temps d’intégration du régulateur de process. Un|
|PI Integral Time|||temps d’intégration de courte durée se traduit par une ré-<br>gulation rapide, mais si cette durée est trop courte, le pro-<br>cess devient instable. Un temps d’intégration trop long<br>désactive l’action intégrale.|
|Paramètre 30-22|[0] Off|[0] Off|–|
|Locked Rotor<br>Detection|[1] On|||
|Paramètre 30-23|0.05–1.00 s|0.10 s|–|
|Locked Rotor||||
|Detection Time [s]||||

#### 3.2.2.5 Motor Setup

L’assistant de configuration du moteur guide l’utilisateur pour le réglage des paramètres du moteur nécessaires.

**Tableau 8: Réglages de l’assistant de configuration du moteur**

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 0-03<br>Regional Settings|[0] International<br>[1] North America|[0] International|–|
|Paramètre 0-06<br>GridType|[0] 200–240 V/50 Hz/IT-grid<br>[1] 200–240 V/50 Hz/Delta<br>[2] 200–240 V/50 Hz|En fonction de la<br>taille|Sélectionner le mode d’exploitation pour le redémarrage<br>après la reconnexion du variateur à la tension réseau après<br>une mise hors tension.|
||[10] 380–440 V/50 Hz/IT-grid<br>[11] 380–440 V/50 Hz/Delta||**REMARQUE**|
||[12] 380–440 V/50 Hz<br>[20] 440–480 V/50 Hz/IT-grid<br>[21] 440–480 V/50 Hz/Delta||Les options avec_réseau IT_et_Delta_ne sont pas<br>disponibles pour les variantes du variateur en<br>conformité avec CEI/UL61800-5-1.|
||[22] 440–480 V/50 Hz<br>[30] 525–600 V/50 Hz/IT-grid<br>[31] 525–600 V/50 Hz/Delta<br>[32] 525–600 V/50 Hz<br>[100] 200–240 V/60 Hz/IT-grid<br>[101] 200–240 V/60 Hz/Delta<br>[102] 200–240 V/60 Hz<br>[110] 380–440 V/60 Hz/IT-grid<br>[111] 380–440 V/60 Hz/Delta<br>[112] 380–440 V/60 Hz<br>[120] 440–480 V/60 Hz/IT-grid<br>[121] 440–480 V/60 Hz/Delta<br>[122] 440–480 V/60 Hz<br>[130] 525–600 V/60 Hz/IT-grid<br>[131] 525–600 V/60 Hz/Delta<br>[132] 525–600 V/60 Hz|||

![](_img/p0029-07.png){width=705px}

<span id="page-30"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre<br>1-10 Motor<br>Construction|*[0] Asynchron<br>[1] PM, non-salient SPM<br>[3] PM, salient IPM|[0] Asynchron|La définition de cette valeur de paramètre peut modifier<br>les paramètres suivants :<br>l<br>Paramètre 1-01 Motor Control Principle.<br>l<br>Paramètre 1-03 Torque Characteristics.<br>l<br>Paramètre 1-08 Motor Control Bandwidth.<br>l<br>Paramètre 1-14 Damping Gain.<br>l<br>Paramètre 1-15 Low Speed Filter Time Const.<br>l<br>Paramètre 1-16 High Speed Filter Time Const.<br>l<br>Paramètre 1-17 Voltage Filter Time Const.<br>l<br>Paramètre 1-20 Motor Power.<br>l<br>Paramètre 1-22 Motor Voltage.<br>l<br>Paramètre 1-23 Motor Frequency.<br>l<br>Paramètre 1-24 Motor Current.<br>l<br>Paramètre 1-25 Motor Nominal Speed.<br>l<br>Paramètre 1-26 Motor Cont. Rated Torque.<br>l<br>Paramètre 1-30 Stator Resistance (Rs).<br>l<br>Paramètre 1-33 Stator Leakage Reactance (X1).<br>l<br>Paramètre 1-35 Main Reactance (Xh).<br>l<br>Paramètre 1-37 d-axis Inductance (Ld).<br>l<br>Paramètre 1-38 q-axis Inductance (Lq).<br>l<br>Paramètre 1-39 Motor Poles.<br>l<br>Paramètre 1-40 Back EMF at 1000 RPM.<br>l<br>Paramètre 1-44 d-axis Inductance Sat. (LdSat).<br>l<br>Paramètre 1-45 q-axis Inductance Sat. (LqSat).<br>l<br>Paramètre 1-46 Position Detection Gain.<br>l<br>Paramètre 1-48 Current at Min Inductance for d-axis.<br>l<br>Paramètre 1-49 Current at Min Inductance for q-axis.<br>l<br>Paramètre 1-66 Min. Current at Low Speed.<br>l<br>Paramètre 1-70 PM Start Mode.<br>l<br>Paramètre 1-72 Start Function.<br>l<br>Paramètre 1-73 Flying Start.<br>l<br>Paramètre 1-80 Function at Stop.<br>l<br>Paramètre 1-82 Min Speed for Function at Stop [Hz].<br>l<br>Paramètre 1-90 Motor Thermal Protection.<br>l<br>Paramètre 2-00 DC Hold/Motor Preheat Current.<br>l<br>Paramètre 2-01 DC Brake Current.<br>l<br>Paramètre 2-02 DC Braking Time.<br>l<br>Paramètre 2-04 DC Brake Cut In Speed.<br>l<br>Paramètre 2-10 Brake Function.<br>l<br>Paramètre 4-14 Motor Speed High Limit [Hz].<br>l<br>Paramètre 4-19 Max Output Frequency.<br>l<br>Paramètre 4-58 Missing Motor Phase Function.<br>l<br>Paramètre 14-65 Speed Derate Dead Time<br>Compensation.|

<span id="page-31"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 1-20<br>Motor Power|0.12–110 kW/0.16–150 hp|Dépend de la<br>taille|Saisir la puissance du moteur à partir des données de la<br>plaque signalétique.|
|Paramètre 1-22<br>Motor Voltage|50–1000 V|Dépend de la<br>taille|Saisir la tension du moteur à partir des données de la<br>plaque signalétique.|
|Paramètre 1-23<br>Motor Frequency|20–400 Hz|Dépend de la<br>taille|Saisir la fréquence du moteur à partir des données de la<br>plaque signalétique.|
|Paramètre 1-24<br>Motor Current|0.01–10000.00 A|Dépend de la<br>taille|Saisir le courant du moteur à partir des données de la<br>plaque signalétique.|
|Paramètre1-25<br>Motor Nominal<br>Speed|50–60000 RPM|Dépend de la<br>taille|Saisir la vitesse nominale du moteur à partir des données<br>de la plaque signalétique.|
|Paramètre 1-26<br>Motor Cont. Rated<br>Torque|0.1–10000.0 Nm|Dépend de la<br>taille|Ce paramètre est disponible lorsque leparamètre 1-10<br>Motor Constructionest réglé sur les options activant le<br>mode de moteur permanent.|
||||**REMARQUE**|
||||La modification de ce paramètre affecte les réglages<br>des autres paramètres.|
|Paramètre 1-30<br>Stator Resistance<br>(Rs)|0.000–9999.000 Ω|Dépend de la<br>taille|Définir la valeur de la résistance stator.|
|Paramètre 1-37 d-<br>axis Inductance<br>(Ld)|0.001–65535.000 mH|Dépend de la<br>taille|Saisir la valeur d’inductance de l’axe d. Celle-ci se trouve<br>sur la fiche technique des moteurs à magnétisation perma-<br>nente.|
|Paramètre 1-38 q-<br>axis Inductance<br>(Lq)|0.001–65535.000 mH|Dépend de la<br>taille|Saisir la valeur d’inductance de l’axe q.|
|Paramètre 1-39<br>Motor Poles|2–100|4|Saisir le nombre de pôles du moteur.|
|Paramètre 1-40<br>Back EMF at 1000<br>RPM|1–9000 V|Dépend de la<br>taille|Tension FCEM efficace phase à phase à 1 000 tr/min.|
|Paramètre 1-42<br>Motor Cable<br>Length|0–100 m|50 m|Saisir la longueur du câble moteur.|
|Paramètre 1-44 d-<br>axis Inductance<br>Sat. (LdSat)|0.001–65535.000 mH|Dépend de la<br>taille|Ce paramètre correspond à la saturation de l’inductance<br>de Ld. Idéalement, ce paramètre a la même valeur que<br>leparamètre 1-37 d-axis Inductance (Ld). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction,<br>saisir la valeur d’induction, c’est-à-dire 200 % du courant<br>nominal.|

<span id="page-32"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 1-45 q-<br>axis Inductance<br>Sat. (LqSat)|0.001–65535.000 mH|Dépend de la<br>taille|Ce paramètre correspond à la saturation de l’inductance<br>de Lq. Idéalement, ce paramètre a la même valeur que<br>leparamètre 1-38 q-axis Inductance (Lq). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction,<br>saisir la valeur d’induction, c’est-à-dire 200 % du courant<br>nominal.|
|Paramètre 1-46<br>Position Detection<br>Gain|20–200%|100%|Règle l’amplitude de l’impulsion d’essai pendant la détec-<br>tion de position au début.|
|Paramètre 1-48<br>Current at Min<br>Inductance for d-<br>axis|20–200%|100%|Saisir le point de saturation de l’inductance.|
|Paramètre 1-49<br>Current at Min<br>Inductance for q-<br>axis|20–200%|100%|Ce paramètre spécifie la courbe de saturation des valeurs<br>d’inductance des axes d et q. De 20 à 100 % de ce para-<br>mètre, les inductances sont assimilées linéairement à des<br>valeurs approximatives à cause duparamètre 1-37 d-axis<br>Inductance (Ld), duparamètre 1-38 q-axis Inductance (Lq),<br>duparamètre 1-44 d-axis Inductance Sat. (LdSat), et du<br>paramètre 1-45 q-axis Inductance Sat. (LqSat).|
|Paramètre 1-70<br>PM Start Mode|[0] Rotor Detection<br>[1] Parking<br>[3] Rotor Last Position|[1] Parking|Sélectionner le mode de démarrage du moteur PM.|
|Paramètre 1-73<br>Flying Start|[0] Disabled<br>[1] Enabled|[0] Disabled|Sélectionner[1] Enabledpour permettre au variateur de<br>rattraper un moteur qui tourne à vide.|
|Paramètre 3-41<br>Ramp 1 Ramp Up<br>Time|0.01–3600.0 s|Dépend de la<br>taille|Rampe d’accélération de 0 à la valeur nominale du<br>paramètre 1-23 Motor Frequency.|
|Paramètre 3-42<br>Ramp 1 Ramp<br>Down Time|0.01–3600.0 s|Dépend de la<br>taille|Rampe de décélération de la valeur nominale du<br>paramètre 1-23 Motor Frequencyà 0.|
|Paramètre 4-12<br>Motor Speed Low<br>Limit [Hz]|0.0–500.0 Hz|0.0 Hz|Saisir la limite minimale pour la vitesse basse.|
|Paramètre 4-14<br>Motor Speed High<br>Limit [Hz]|0.1–500.0 Hz|100.0 Hz|Saisir la limite maximale pour la vitesse haute.|
|Paramètre 4-19<br>Max Output<br>Frequency|0.0–500.0 Hz|100.0 Hz|Saisir la valeur de fréquence de sortie max. Si leparamètre<br>4-19 Max Output Frequencyest inférieur auparamètre<br>4-14 Motor Speed High Limit [Hz], leparamètre 4-14<br>Motor Speed High Limit [Hz]est réglé automatiquement<br>à la même valeur que leparamètre 4-19 Max Output<br>Frequency.|

<span id="page-33"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre 30-22|[0] Off|[0] Off|–|
|Locked Rotor|[1] On|||
|Detection||||
|Paramètre 30-23|0.05–1.00 s|0.10 s|–|
|Locked Rotor||||
|Detection Time [s]||||

#### 3.2.2.6 Fonction Modifications effectuées

La fonction Modifications effectuées répertorie tous les paramètres modifiés par rapport aux réglages par défaut.

- La liste indique uniquement les paramètres qui ont été modifiés dans le process modifié en cours.

- Les paramètres restaurés aux valeurs par défaut ne sont pas répertoriés.

- Le message Empty indique qu’aucun paramètre n’a été modifié.

#### 3.2.2.7 Modification des réglages des paramètres

**1.** Pour accéder à Quick Menu, appuyer sur la touche [ _Menu_ ] jusqu’à ce que l’indicateur à l’écran se place sur Quick Menu.

**2.** Appuyer sur [▲] [▼] pour sélectionner l’assistant, la configuration en boucle fermée, la configuration du moteur ou les modifications effectuées.

**3.** Appuyer sur [ _OK_ ].

**4.** Appuyer sur [▲] [▼] pour se déplacer d’un paramètre à l’autre dans le Quick Menu.

**5.** Appuyer sur [ _OK_ ] pour sélectionner un paramètre.

**6.** Appuyer sur [▲] [▼] pour modifier la valeur de réglage d’un paramètre.

**7.** Appuyer sur [ _OK_ ] pour accepter la modification.

**8.** Appuyer deux fois sur [ _Back_ ] pour accéder à Status, ou appuyer sur [ _Menu_ ] une fois pour accéder à Main Menu.

#### 3.2.2.8 Accès à tous les paramètres via le Main Menu

**1.** Appuyer sur la touche [ _Menu_ ] jusqu’à ce que l’indicateur à l’écran se place au-dessus de Main Menu.

**2.** Appuyer sur [▲] [▼] pour se déplacer dans les groupes de paramètres.

**3.** Appuyer sur [ _OK_ ] pour sélectionner un groupe de paramètres.

**4.** Appuyer sur [▲] [▼] pour se déplacer entre les paramètres d’un groupe spécifique.

**5.** Appuyer sur [ _OK_ ] pour sélectionner le paramètre.

**6.** Appuyer sur [▲] [▼] pour régler/modifier la valeur du paramètre.

**7.** Appuyer sur [ _OK_ ] pour accepter la modification.

### 3.2.3 Main Menu

Appuyer sur [ _Menu_ ] pour accéder au menu principal et programmer tous les paramètres. Les paramètres du menu principal sont accessibles immédiatement, à moins qu’un mot de passe n’ait été créé via le paramètre 0-60 Main Menu Password.

Pour la plupart des applications, il n’est pas nécessaire d’accéder aux paramètres du menu principal. Le menu rapide offre un accès rapide et simple aux paramètres typiques requis.

<span id="page-34"></span>

## 3.3 Transfert rapide de réglages des paramètres entre plusieurs variateurs

### 3.3.1 Vue d’ensemble

Une fois la configuration d’un variateur terminée, enregistrer les données dans le LCP. Raccorder le LCP à un autre variateur et copier les réglages des paramètres sur le nouveau variateur.

### 3.3.2 Transfert de données du variateur vers le LCP

**1.** Accéder au paramètre 0-50 LCP Copy.

**2.** Appuyer sur [ _OK_ ].

**3.** Sélectionner [1] All to LCP.

**4.** Appuyer sur [ _OK_ ].

### 3.3.3 Transfert de données du LCP vers le variateur

**1.** Accéder au paramètre 0-50 LCP Copy.

**2.** Appuyer sur [ _OK_ ].

**3.** Sélectionner [2] All to LCP.

**4.** Appuyer sur [ _OK_ ].

## 3.4 Affichage et programmation des paramètres indexés

**1.** Sélectionner le paramètre et appuyer sur [ _OK_ ].

**2.** Appuyer sur [▲] [▼] pour naviguer entre les valeurs indexées.

**3.** Pour modifier la valeur du paramètre, sélectionner la valeur indexée et appuyer sur [ _OK_ ].

**4.** Modifier la valeur en appuyant sur [▲]/[▼].

**5.** Appuyer sur [ _OK_ ] ou [ _Cancel_ ] pour accepter ou annuler le nouveau réglage.

**6.** Appuyer sur [ _Back_ ] pour quitter le paramètre.

## 3.5 Initialisation aux réglages par défaut

### 3.5.1 Vue d’ensemble

Il existe deux moyens d’initialiser le variateur aux réglages par défaut.

- Initialisation recommandée

- Initialisation à deux doigts

L’initialisation des paramètres est confirmée par l’alarme 80, Drive initialised sur l’affichage après le cycle de puissance.

### 3.5.2 Initialisation recommandée

**1.** Sélectionner le paramètre 14-22 Operation Mode.

**2.** Appuyer sur [ _OK_ ].

**3.** Sélectionner [2] Initialization et appuyer sur [ _OK_ ].

**4.** Mettre le variateur hors tension et attendre que l’affichage s’éteigne.

**5.** Rebrancher l’alimentation réseau. Le variateur est maintenant réinitialisé, à l’exception des paramètres suivants :

   - ¢ Paramètre 1-06 Clockwise Direction

   - ¢ Paramètre 8-30 Protocol

   - ¢ Paramètre 8-31 Address

   - ¢ Paramètre 8-32 Baud Rate

<span id="page-35"></span>

- ¢ Paramètre 8-33 Parity / Stop Bits

- ¢ Paramètre 8-35 Minimum Response Delay

- ¢ Paramètre 8-36 Maximum Response Delay

- ¢ Paramètre 8-37 Maximum Inter-char delay

- ¢ Paramètre 8-70 BACnet Device Instance

- ¢ Paramètre 8-72 MS/TP Max Masters

- ¢ Paramètre 8-73 MS/TP Max Info Frames

- ¢ Paramètre 8-74 "I am" Service

- ¢ Paramètre 8-75 Initialization Password

- ¢ Paramètre 15-00 Operating hours au paramètre 15-05 Over Volt’s

- ¢ Paramètre 15-03 Power Up’s

- ¢ Paramètre 15-04 Over Temp’s

- ¢ Paramètre 15-05 Over Volt’s

- ¢ Paramètre 15-30 Alarm Log: Error Code

- ¢ Groupe de paramètres 15-4* Drive identification

- ¢ Paramètre 18-10 FireMode Log:Event

### 3.5.3 Initialisation à deux doigts

**1.** Mettre le variateur hors tension.

**2.** Appuyer sur [ _OK_ ] et sur [ _Menu_ ].

**3.** Mettre le variateur sous tension tout en maintenant les touches enfoncées pendant 10 s.

**4.** Le variateur est maintenant réinitialisé, à l’exception des paramètres suivants :

   - ¢ Paramètre 1-06 Clockwise Direction

   - ¢ Paramètre 15-00 Operating hours

   - ¢ Paramètre 15-03 Power Up’s

   - ¢ Paramètre 15-04 Over Temp’s

   - ¢ Paramètre 15-05 Over Volt’s

   - ¢ Groupe de paramètres 15-4* Drive identification

   - ¢ Paramètre 18-10 FireMode Log:Event

<span id="page-36"></span>
