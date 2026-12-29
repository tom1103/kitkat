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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N°</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Numéro et nom du paramètre.</td></tr>
<tr><td>2</td><td>Valeur de paramètre.</td></tr>
<tr><td>3</td><td>Le numéro de process montre le process actif et le process modifié (uniquement dans le menu Status). Le chiffre hors des pa-renthèses correspond au process actif et le chiffre entre parenthèses correspond au process modifié. Par exemple, 1(2) signifie 1 pour le process actif et 2 pour le process modifié.</td></tr>
<tr><td>4</td><td>Le sens du moteur est indiqué en bas à gauche de l’écran par une petite flèche désignant le sens horaire ou le sens antihoraire.</td></tr>
<tr><td>5</td><td>Le triangle indique si le LCP est dans Status, Quick Menu ou Main Menu.</td></tr>
</table>
</div>

##### B. Touche Menu

Appuyer sur [ _Menu_ ] pour alterner entre Status, Quick Menu ou Main Menu.

##### C. Touches de navigation et voyants

<span id="page-15"></span>

**Tableau 4: Légende de la section C**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N°</strong></th><th><strong>Description</strong></th></tr>
<tr><td>6</td><td>Com. (voyant jaune) : clignote pendant la communication du bus.</td></tr>
<tr><td>7</td><td>Allumé (voyant vert) : affiche l’état de la mise sous tension.</td></tr>
<tr><td>8</td><td>Avert. (voyant jaune) : indique un avertissement.</td></tr>
<tr><td>9</td><td>Alarme (voyant rouge) : indique une alarme.</td></tr>
<tr><td>10</td><td>[Back] : Renvoie à l’étape ou au niveau précédent de la structure de navigation.</td></tr>
<tr><td>11</td><td>Touche fléchée vers le haut, touche fléchée vers le bas et touche fléchée droite : pour se déplacer entre les groupes de para-mètres ou paramètres et au sein des paramètres. Elles peuvent aussi être utilisées pour régler la référence locale.</td></tr>
<tr><td>12</td><td>[OK] : pour sélectionner un paramètre et pour accepter les changements des réglages des paramètres.</td></tr>
</table>
</div>

##### D. Touches d’exploitation et voyants

**Tableau 5: Légende de la section D**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>N°</strong></th><th><strong>Description</strong></th></tr>
<tr><td>13</td><td>[Hand On] : démarre le moteur et permet de commander le variateur via le LCP.<br><strong>REMARQUE</strong><br>[2] Coast inverse constitue l’option par défaut pour le paramètre 5-12 Terminal 27 Digital Input. S’il n’y a pas une tension<br>de 24 V sur la borne 27, [Hand On] ne fait pas démarrer le moteur. Connecter la borne 12 à la borne 27.</td></tr>
<tr><td>14</td><td>[Off/Reset] : arrête le compresseur. En mode alarme, l’alarme est réinitialisée.</td></tr>
<tr><td>15</td><td>[Auto On] : Le variateur peut être commandé via les bornes de commande ou via la communication série.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 0-03 Regional Settings</td><td>[0] International<br>[1] North America</td><td>[0] International</td><td>–</td></tr>
<tr><td>Paramètre 0-06 GridType</td><td>[0] 200–240 V/50 Hz/IT-grid<br>[1] 200–240 V/50 Hz/Delta<br>[2] 200–240 V/50 Hz<br>[10] 380–440 V/50 Hz/IT-grid [11] 380–440 V/50 Hz/Delta<br>[12] 380–440 V/50 Hz<br>[20] 440–480 V/50 Hz/IT-grid [21] 440–480 V/50 Hz/Delta<br>[22] 440–480 V/50 Hz<br>[30] 525–600 V/50 Hz/IT-grid [31] 525–600 V/50 Hz/Delta<br>[32] 525–600 V/50 Hz<br>[100] 200–240 V/60 Hz/IT-grid [101] 200–240 V/60 Hz/Delta [102] 200–240 V/60 Hz<br>[110] 380–440 V/60 Hz/IT-grid [111] 380–440 V/60 Hz/Delta [112] 380–440 V/60 Hz<br>[120] 440–480 V/60 Hz/IT-grid [121] 440–480 V/60 Hz/Delta [122] 440–480 V/60 Hz<br>[130] 525–600 V/60 Hz/IT-grid [131] 525–600 V/60 Hz/Delta [132] 525–600 V/60 Hz</td><td>Dépend de la taille</td><td>Sélectionner le mode d’exploitation pour le redémarrage après la reconnexion du variateur à la tension réseau après une mise hors tension.<br><strong>REMARQUE</strong><br>Les options avec réseau IT et Delta ne sont pas disponibles pour les variantes du variateur en conformité avec CEI/UL61800-5-1.</td></tr>
</table>
</div>

<span id="page-19"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre<br>1-10 Motor<br>Construction|*[0] Asynchron<br>[1] PM, non-salient SPM<br>[3] PM, salient IPM|[0] Asynchron|La définition de cette valeur de paramètre peut modifier<br>les paramètres suivants :<br>l<br>Paramètre 1-01 Motor Control Principle.<br>l<br>Paramètre 1-03 Torque Characteristics.<br>l<br>Paramètre 1-08 Motor Control Bandwidth.<br>l<br>Paramètre 1-14 Damping Gain.<br>l<br>Paramètre 1-15 Low Speed Filter Time Const.<br>l<br>Paramètre 1-16 High Speed Filter Time Const.<br>l<br>Paramètre 1-17 Voltage Filter Time Const.<br>l<br>Paramètre 1-20 Motor Power.<br>l<br>Paramètre 1-22 Motor Voltage.<br>l<br>Paramètre 1-23 Motor Frequency.<br>l<br>Paramètre 1-24 Motor Current.<br>l<br>Paramètre 1-25 Motor Nominal Speed.<br>l<br>Paramètre 1-26 Motor Cont. Rated Torque.<br>l<br>Paramètre 1-30 Stator Resistance (Rs).<br>l<br>Paramètre 1-33 Stator Leakage Reactance (X1).<br>l<br>Paramètre 1-35 Main Reactance (Xh).<br>l<br>Paramètre 1-37 d-axis Inductance (Ld).<br>l<br>Paramètre 1-38 q-axis Inductance (Lq).<br>l<br>Paramètre 1-39 Motor Poles.<br>l<br>Paramètre 1-40 Back EMF at 1000 RPM.<br>l<br>Paramètre 1-44 d-axis Inductance Sat. (LdSat).<br>l<br>Paramètre 1-45 q-axis Inductance Sat. (LqSat).<br>l<br>Paramètre 1-46 Position Detection Gain.<br>l<br>Paramètre 1-48 Current at Min Inductance for d-axis.<br>l<br>Paramètre 1-49 Current at Min Inductance for q-axis.<br>l<br>Paramètre 1-66 Min. Current at Low Speed.<br>l<br>Paramètre 1-70 PM Start Mode.<br>l<br>Paramètre 1-72 Start Function.<br>l<br>Paramètre 1-73 Flying Start.<br>l<br>Paramètre 1-80 Function at Stop.<br>l<br>Paramètre 1-82 Min Speed for Function at Stop [Hz].<br>l<br>Paramètre 1-90 Motor Thermal Protection.<br>l<br>Paramètre 2-00 DC Hold/Motor Preheat Current.<br>l<br>Paramètre 2-01 DC Brake Current.<br>l<br>Paramètre 2-02 DC Braking Time.<br>l<br>Paramètre 2-04 DC Brake Cut In Speed.<br>l<br>Paramètre 2-10 Brake Function.<br>l<br>Paramètre 4-14 Motor Speed High Limit [Hz].<br>l<br>Paramètre 4-19 Max Output Frequency.<br>l<br>Paramètre 4-58 Missing Motor Phase Function.<br>l<br>Paramètre 14-65 Speed Derate Dead Time<br>Compensation.|

<span id="page-20"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 1-20 Motor Power</td><td>0.12–110 kW/0.16–150 hp</td><td>Dépend de la taille</td><td>Saisir la puissance du moteur à partir des données de la plaque signalétique.</td></tr>
<tr><td>Paramètre 1-22 Motor Voltage</td><td>50–1000 V</td><td>Dépend de la taille</td><td>Saisir la tension du moteur à partir des données de la plaque signalétique.</td></tr>
<tr><td>Paramètre 1-23 Motor Frequency</td><td>20–400 Hz</td><td>Dépend de la taille</td><td>Saisir la fréquence du moteur à partir des données de la plaque signalétique.</td></tr>
<tr><td>Paramètre 1-24 Motor Current</td><td>0.01–1000.00 A</td><td>Dépend de la taille</td><td>Saisir le courant du moteur à partir des données de la plaque signalétique.</td></tr>
<tr><td>Paramètre1-25 Motor Nominal Speed</td><td>50–60000 RPM</td><td>Dépend de la taille</td><td>Saisir la vitesse nominale du moteur à partir des données de la plaque signalétique.</td></tr>
<tr><td>Paramètre 1-26 Motor Cont. Rated Torque</td><td>0.1–10000.0 Nm</td><td>Dépend de la taille</td><td>Ce paramètre est disponible lorsque le paramètre 1-10 Motor Construction est réglé sur les options activant le mode de moteur permanent.<br><strong>REMARQUE</strong><br>La modification de ce paramètre affecte les réglages des autres paramètres.</td></tr>
<tr><td>Paramètre 1-29 Automatic Motor Adaption (AMA)</td><td>Voir le paramètre 1-29 Automatic Motor Adaption (AMA).</td><td>[0] Off</td><td>L’exécution d’une AMA optimise les performances du mo-teur.</td></tr>
<tr><td>Paramètre 1-30 Stator Resistance (Rs)</td><td>0.000–9999.000 Ω</td><td>Dépend de la taille</td><td>Définir la valeur de la résistance stator.</td></tr>
<tr><td>Paramètre 1-37 d-axis Inductance (Ld)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Saisir la valeur d’inductance de l’axe d. Celle-ci se trouve sur la fiche technique des moteurs à magnétisation perma-nente.</td></tr>
<tr><td>Paramètre 1-38 q-axis Inductance (Lq)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Saisir la valeur d’inductance de l’axe q.</td></tr>
<tr><td>Paramètre 1-39 Motor Poles</td><td>2–100</td><td>4</td><td>Saisir le nombre de pôles du moteur.</td></tr>
<tr><td>Paramètre 1-40 Back EMF at 1000 RPM</td><td>1–9000 V</td><td>Dépend de la taille</td><td>Tension FCEM efficace phase à phase à 1 000 tr/min.</td></tr>
<tr><td>Paramètre 1-42 Motor Cable Length</td><td>0–100 m</td><td>50 m</td><td>Saisir la longueur du câble moteur.</td></tr>
<tr><td>Paramètre 1-44 d-axis Inductance Sat. (LdSat)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Ce paramètre correspond à la saturation de l’inductance de Ld. Idéalement, ce paramètre a la même valeur que<br>le paramètre 1-37 d-axis Inductance (Ld). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction, c’est-à-dire 200 % du courant nominal.</td></tr>
</table>
</div>

![](_img/p0020-03.png){width=706px}

<span id="page-21"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 1-45 q-axis Inductance Sat. (LqSat)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Ce paramètre correspond à la saturation de l’inductance de Lq. Idéalement, ce paramètre a la même valeur que<br>le paramètre 1-38 q-axis Inductance (Lq). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction, c’est-à-dire 200 % du courant nominal.</td></tr>
<tr><td>Paramètre 1-46 Position Detection Gain</td><td>20–200%</td><td>100%</td><td>Règle l’amplitude de l’impulsion d’essai pendant la détec-tion de position au début.</td></tr>
<tr><td>Paramètre 1-48 Current at Min Inductance for d-axis</td><td>20–200%</td><td>100%</td><td>Saisir le point de saturation de l’inductance.</td></tr>
<tr><td>Paramètre 1-49 Current at Min Inductance for q-axis</td><td>20–200%</td><td>100%</td><td>Ce paramètre spécifie la courbe de saturation des valeurs d’inductance des axes d et q. De 20 à 100 % de ce para-mètre, les inductances sont assimilées linéairement à des valeurs approximatives à cause du paramètre 1-37 d-axis Inductance (Ld), du paramètre 1-38 q-axis Inductance (Lq), du paramètre 1-44 d-axis Inductance Sat. (LdSat), et du paramètre 1-45 q-axis Inductance Sat. (LqSat).</td></tr>
<tr><td>Paramètre 1-70 PM Start Mode</td><td>[0] Rotor Detection<br>[1] Parking<br>[3] Rotor Last Position</td><td>[1] Parking</td><td>Sélectionner le mode de démarrage du moteur PM.</td></tr>
<tr><td>Paramètre 1-73 Flying Start</td><td>[0] Disabled<br>[1] Enabled</td><td>[0] Disabled</td><td>Sélectionner [1] Enabled pour permettre au variateur de rattraper un moteur qui tourne à vide, en cas de chute de la tension réseau. Sélectionner [0] Disabled si la fonction n’est pas requise. Lorsque ce paramètre est réglé sur [1] En-abled, le paramètre 1-71 Start Delay et le paramètre 1-72 Start Function n’ont aucune fonction. Le paramètre 1-73 Flying Start est actif en mode VVC+ uniquement.</td></tr>
<tr><td>Paramètre<br>3-02 Minimum Reference</td><td>-4999.000–4999.000</td><td>0</td><td>La référence minimale est la valeur minimum pouvant être obtenue en additionnant toutes les références.</td></tr>
<tr><td>Paramètre<br>3-03 Maximum Reference</td><td>-4999.000–4999.000</td><td>50</td><td>La référence maximale est la valeur maximum pouvant être obtenue en additionnant toutes les références.</td></tr>
<tr><td>Paramètre 3-41 Ramp 1 Ramp Up Time</td><td>0.01–3600.00 s</td><td>Dépend de la taille</td><td>Si un moteur asynchrone est sélectionné, la rampe d’accélération va de 0 à la valeur nominale du paramètre 1-23 Motor Frequency. Si un moteur PM est sélectionné, la rampe d’accélération va de 0 à la valeur du paramètre 1-25 Motor Nominal Speed.</td></tr>
<tr><td>Paramètre 3-42 Ramp 1 Ramp Down Time</td><td>0.01–3600.00 s</td><td>Dépend de la taille</td><td>Pour les moteurs asynchrones, la rampe de décélération va de la valeur nominale du paramètre 1-23 Motor Frequency à 0. Pour les moteurs PM, la rampe de décélération va de la valeur du paramètre 1-25 Motor Nominal Speed à 0.</td></tr>
</table>
</div>

![](_img/p0021-03.png){width=705px}

<span id="page-22"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 4-12 Motor Speed Low Limit [Hz]</td><td>0.0–500.0 Hz</td><td>0.0 Hz</td><td>Saisir la limite minimale pour la vitesse basse.</td></tr>
<tr><td>Paramètre 4-14 Motor Speed High Limit [Hz]</td><td>0.1–500.0 Hz</td><td>100.0 Hz</td><td>Saisir la limite maximale pour la vitesse haute.</td></tr>
<tr><td>Paramètre 4-19 Max Output Frequency</td><td>0.0–500.0 Hz</td><td>100.0 Hz</td><td>Saisir la valeur de fréquence de sortie max. Si le paramètre 4-19 Max Output Frequency est inférieur au paramètre 4-14 Motor Speed High Limit [Hz], le paramètre 4-14<br>Motor Speed High Limit [Hz] est réglé automatiquement<br>à la même valeur que le paramètre 4-19 Max Output Frequency.</td></tr>
<tr><td>Paramètre 5-40 Function Relay</td><td>Voir le paramètre 5-40 Function Relay.</td><td>[9] Alarm</td><td>Sélectionner la fonction pour contrôler le relais de sortie 1.</td></tr>
<tr><td>Paramètre 5-40 Function Relay</td><td>Voir le paramètre 5-40 Function Relay.</td><td>[5] Drive running</td><td>Sélectionner la fonction pour contrôler le relais de sortie 2.</td></tr>
<tr><td>Paramètre 6-10 Terminal 53 Low Voltage</td><td>0.00–10.00 V</td><td>0.07 V</td><td>Saisir la tension correspondant à la valeur de référence basse.</td></tr>
<tr><td>Paramètre 6-11 Terminal 53 High Voltage</td><td>0.00–10.00 V</td><td>10.00 V</td><td>Saisir la tension correspondant à la valeur de référence haute.</td></tr>
<tr><td>Paramètre 6-12 Terminal 53 Low Current</td><td>0.00–20.00 mA</td><td>4.00 mA</td><td>Saisir le courant correspondant à la valeur de référence basse.</td></tr>
<tr><td>Paramètre 6-13 Terminal 53 High Current</td><td>0.00–20.00 mA</td><td>20.00 mA</td><td>Saisir le courant correspondant à la valeur de référence haute.</td></tr>
<tr><td>Paramètre 6-19 Terminal 53 mode</td><td>[0] Current mode<br>[1] Voltage mode</td><td>[1] Voltage mode</td><td>Sélectionner si la borne 53 est utilisée pour l’entrée de cou-rant ou de tension.</td></tr>
<tr><td>Paramètre 30-22 Locked Rotor Detection</td><td>[0] Off<br>[1] On</td><td>[0] Off</td><td>–</td></tr>
<tr><td>Paramètre 30-23 Locked Rotor Detection Time [s]</td><td>0.05–1.00 s</td><td>0.10 s</td><td>–</td></tr>
</table>
</div>

<span id="page-23"></span>

#### 3.2.2.4 Assistant de configuration pour applications en boucle fermée

![](_img/p0023-02.png){width=684px}

![](_img/p0023-03.png){width=354px}

*Illustration 5: Assistant de configuration pour applications en boucle fermée*

<span id="page-24"></span>

**Tableau 7: Assistant de configuration pour applications en boucle fermée**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 0-03 Regional Settings</td><td>[0] International<br>[1] North America</td><td>[0] International</td><td>–</td></tr>
<tr><td>Paramètre 0-06 GridType</td><td>[0] 200–240 V/50 Hz/IT-grid<br>[1] 200–240 V/50 Hz/Delta<br>[2] 200–240 V/50 Hz<br>[10] 380–440 V/50 Hz/IT-grid [11] 380–440 V/50 Hz/Delta<br>[12] 380–440 V/50 Hz<br>[20] 440–480 V/50 Hz/IT-grid [21] 440–480 V/50 Hz/Delta<br>[22] 440–480 V/50 Hz<br>[30] 525–600 V/50 Hz/IT-grid [31] 525–600 V/50 Hz/Delta<br>[32] 525–600 V/50 Hz<br>[100] 200–240 V/60 Hz/IT-grid [101] 200–240 V/60 Hz/Delta [102] 200–240 V/60 Hz<br>[110] 380–440 V/60 Hz/IT-grid [111] 380–440 V/60 Hz/Delta [112] 380–440 V/60 Hz<br>[120] 440–480 V/60 Hz/IT-grid [121] 440–480 V/60 Hz/Delta [122] 440–480 V/60 Hz<br>[130] 525–600 V/60 Hz/IT-grid [131] 525–600 V/60 Hz/Delta [132] 525–600 V/60 Hz</td><td>En fonction de la taille</td><td>Sélectionner le mode d’exploitation pour le redémarrage après la reconnexion du variateur à la tension réseau après une mise hors tension.<br><strong>REMARQUE</strong><br>Les options avec réseau IT et Delta ne sont pas disponibles pour les variantes du variateur en conformité avec CEI/UL61800-5-1.</td></tr>
<tr><td>Paramètre 1-00 Configuration Mode</td><td>[0] Open Loop<br>[3] Process Closed Loop</td><td>[0] Open Loop</td><td>Sélectionner [3] Process Closed Loop.</td></tr>
</table>
</div>

<span id="page-25"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre<br>1-10 Motor<br>Construction|*[0] Asynchron<br>[1] PM, non-salient SPM<br>[3] PM, salient IPM|[0] Asynchron|La définition de cette valeur de paramètre peut modifier<br>les paramètres suivants :<br>l<br>Paramètre 1-01 Motor Control Principle.<br>l<br>Paramètre 1-03 Torque Characteristics.<br>l<br>Paramètre 1-08 Motor Control Bandwidth.<br>l<br>Paramètre 1-14 Damping Gain.<br>l<br>Paramètre 1-15 Low Speed Filter Time Const.<br>l<br>Paramètre 1-16 High Speed Filter Time Const.<br>l<br>Paramètre 1-17 Voltage Filter Time Const.<br>l<br>Paramètre 1-20 Motor Power.<br>l<br>Paramètre 1-22 Motor Voltage.<br>l<br>Paramètre 1-23 Motor Frequency.<br>l<br>Paramètre 1-24 Motor Current.<br>l<br>Paramètre 1-25 Motor Nominal Speed.<br>l<br>Paramètre 1-26 Motor Cont. Rated Torque.<br>l<br>Paramètre 1-30 Stator Resistance (Rs).<br>l<br>Paramètre 1-33 Stator Leakage Reactance (X1).<br>l<br>Paramètre 1-35 Main Reactance (Xh).<br>l<br>Paramètre 1-37 d-axis Inductance (Ld).<br>l<br>Paramètre 1-38 q-axis Inductance (Lq).<br>l<br>Paramètre 1-39 Motor Poles.<br>l<br>Paramètre 1-40 Back EMF at 1000 RPM.<br>l<br>Paramètre 1-44 d-axis Inductance Sat. (LdSat).<br>l<br>Paramètre 1-45 q-axis Inductance Sat. (LqSat).<br>l<br>Paramètre 1-46 Position Detection Gain.<br>l<br>Paramètre 1-48 Current at Min Inductance for d-axis.<br>l<br>Paramètre 1-49 Current at Min Inductance for q-axis.<br>l<br>Paramètre 1-66 Min. Current at Low Speed.<br>l<br>Paramètre 1-70 PM Start Mode.<br>l<br>Paramètre 1-72 Start Function.<br>l<br>Paramètre 1-73 Flying Start.<br>l<br>Paramètre 1-80 Function at Stop.<br>l<br>Paramètre 1-82 Min Speed for Function at Stop [Hz].<br>l<br>Paramètre 1-90 Motor Thermal Protection.<br>l<br>Paramètre 2-00 DC Hold/Motor Preheat Current.<br>l<br>Paramètre 2-01 DC Brake Current.<br>l<br>Paramètre 2-02 DC Braking Time.<br>l<br>Paramètre 2-04 DC Brake Cut In Speed.<br>l<br>Paramètre 2-10 Brake Function.<br>l<br>Paramètre 4-14 Motor Speed High Limit [Hz].<br>l<br>Paramètre 4-19 Max Output Frequency.<br>l<br>Paramètre 4-58 Missing Motor Phase Function.<br>l<br>Paramètre 14-65 Speed Derate Dead Time<br>Compensation.|

<span id="page-26"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 1-20 Motor Power</td><td>0.12–110 kW/0.16–150 hp</td><td>Dépend de la taille</td><td>Saisir la puissance du moteur à partir des données de l’étiquette du produit.</td></tr>
<tr><td>Paramètre 1-22 Motor Voltage</td><td>50–1000 V</td><td>Dépend de la taille</td><td>Saisir la tension du moteur à partir des données de l’étiquette du produit.</td></tr>
<tr><td>Paramètre 1-23 Motor Frequency</td><td>20–400 Hz</td><td>Dépend de la taille</td><td>Saisir la fréquence du moteur à partir des données de l’étiquette du produit.</td></tr>
<tr><td>Paramètre 1-24 Motor Current</td><td>0.01–1000.00 A</td><td>Dépend de la taille</td><td>Saisir le courant du moteur à partir des données de l’étiquette du produit.</td></tr>
<tr><td>Paramètre1-25 Motor Nominal Speed</td><td>50–60000 RPM</td><td>Dépend de la taille</td><td>Saisir la vitesse nominale du moteur à partir des données de l’étiquette du produit.</td></tr>
<tr><td>Paramètre 1-26 Motor Cont. Rated Torque</td><td>0.1–10000.0 Nm</td><td>Dépend de la taille</td><td>Ce paramètre est disponible lorsque le paramètre 1-10 Motor Construction est réglé sur les options activant le mode de moteur permanent.<br><strong>REMARQUE</strong><br>La modification de ce paramètre affecte les réglages des autres paramètres.</td></tr>
<tr><td>Paramètre 1-29 Automatic Motor Adaption (AMA)</td><td>Voir le paramètre 1-29 Automatic Motor Adaption (AMA).</td><td>[0] Off</td><td>L’exécution d’une AMA optimise les performances du mo-teur.</td></tr>
<tr><td>Paramètre 1-30 Stator Resistance (Rs)</td><td>0.000–9999.000 Ω</td><td>Dépend de la taille</td><td>Définir la valeur de la résistance stator.</td></tr>
<tr><td>Paramètre 1-37 d-axis Inductance (Ld)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Saisir la valeur d’inductance de l’axe d. Celle-ci se trouve sur la fiche technique des moteurs à magnétisation perma-nente.</td></tr>
<tr><td>Paramètre 1-38 q-axis Inductance (Lq)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Saisir la valeur d’inductance de l’axe q.</td></tr>
<tr><td>Paramètre 1-39 Motor Poles</td><td>2–100</td><td>4</td><td>Saisir le nombre de pôles du moteur.</td></tr>
<tr><td>Paramètre 1-40 Back EMF at 1000 RPM</td><td>1–9000 V</td><td>Dépend de la taille</td><td>Tension FCEM efficace phase à phase à 1 000 tr/min.</td></tr>
<tr><td>Paramètre 1-42 Motor Cable Length</td><td>0–100 m</td><td>50 m</td><td>Saisir la longueur du câble moteur.</td></tr>
<tr><td>Paramètre 1-44 d-axis Inductance Sat. (LdSat)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Ce paramètre correspond à la saturation de l’inductance de Ld. Idéalement, ce paramètre a la même valeur que<br>le paramètre 1-37 d-axis Inductance (Ld). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction, c’est-à-dire 200 % du courant nominal.</td></tr>
</table>
</div>

![](_img/p0026-03.png){width=706px}

<span id="page-27"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 1-45 q-axis Inductance Sat. (LqSat)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Ce paramètre correspond à la saturation de l’inductance de Lq. Idéalement, ce paramètre a la même valeur que<br>le paramètre 1-38 q-axis Inductance (Lq). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction, c’est-à-dire 200 % du courant nominal.</td></tr>
<tr><td>Paramètre 1-46 Position Detection Gain</td><td>20–200%</td><td>100%</td><td>Règle l’amplitude de l’impulsion d’essai pendant la détec-tion de position au début.</td></tr>
<tr><td>Paramètre 1-48 Current at Min Inductance for d-axis</td><td>20–200%</td><td>100%</td><td>Saisir le point de saturation de l’inductance.</td></tr>
<tr><td>Paramètre 1-49 Current at Min Inductance for q-axis</td><td>20–200%</td><td>100%</td><td>Ce paramètre spécifie la courbe de saturation des valeurs d’inductance des axes d et q. De 20 à 100 % de ce para-mètre, les inductances sont assimilées linéairement à des valeurs approximatives à cause du paramètre 1-37 d-axis Inductance (Ld), du paramètre 1-38 q-axis Inductance (Lq), du paramètre 1-44 d-axis Inductance Sat. (LdSat), et du paramètre 1-45 q-axis Inductance Sat. (LqSat).</td></tr>
<tr><td>Paramètre 1-70 PM Start Mode</td><td>[0] Rotor Detection<br>[1] Parking<br>[3] Rotor Last Position</td><td>[1] Parking</td><td>Sélectionner le mode de démarrage du moteur PM.</td></tr>
<tr><td>Paramètre 1-73 Flying Start</td><td>[0] Disabled<br>[1] Enabled</td><td>[0] Disabled</td><td>Sélectionner [1] Enabled pour permettre au variateur de rattraper un moteur qui tourne à vide (p. ex. applications de ventilateur). Lorsque PM est sélectionné, ce paramètre est activé.</td></tr>
<tr><td>Paramètre<br>3-02 Minimum Reference</td><td>-4999.000–4999.000</td><td>0</td><td>La référence minimale est la valeur minimum pouvant être obtenue en additionnant toutes les références.</td></tr>
<tr><td>Paramètre<br>3-03 Maximum Reference</td><td>-4999.000–4999.000</td><td>50</td><td>La référence maximale est la valeur maximum pouvant être obtenue en additionnant toutes les références.</td></tr>
<tr><td>Paramètre 3-10 Preset Reference</td><td>-100.00–100.00%</td><td>0.00</td><td>Saisir la consigne.</td></tr>
<tr><td>Paramètre 3-41 Ramp 1 Ramp Up Time</td><td>0.01–3600.0 s</td><td>Dépend de la taille</td><td>Rampe d’accélération de 0 à la valeur nominale du paramètre 1-23 Motor Frequency pour les moteurs à induc-tion. Rampe d’accélération de 0 à la valeur du paramètre 1-25 Motor Nominal Speed pour les moteurs PM.</td></tr>
<tr><td>Paramètre 3-42 Ramp 1 Ramp Down Time</td><td>0.01–3600.0 s</td><td>Dépend de la taille</td><td>Rampe de décélération de la valeur nominale du paramètre 1-23 Motor Frequency à 0 pour les moteurs à in-duction. Rampe de décélération de la valeur du paramètre 1-25 Motor Nominal Speed à 0 pour les moteurs PM.</td></tr>
</table>
</div>

<span id="page-28"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 4-12 Motor Speed Low Limit [Hz]</td><td>0.0–500.0 Hz</td><td>0.0 Hz</td><td>Saisir la limite minimale pour la vitesse basse.</td></tr>
<tr><td>Paramètre 4-14 Motor Speed High Limit [Hz]</td><td>0.1–500.0 Hz</td><td>100.0 Hz</td><td>Saisir la limite minimale pour la vitesse haute.</td></tr>
<tr><td>Paramètre 4-19 Max Output Frequency</td><td>0.0–500.0 Hz</td><td>100.0 Hz</td><td>Saisir la valeur de fréquence de sortie max. Si le paramètre 4-19 Max Output Frequency est inférieur au paramètre 4-14 Motor Speed High Limit [Hz], le paramètre 4-14<br>Motor Speed High Limit [Hz] est réglé automatiquement<br>à la même valeur que le paramètre 4-19 Max Output Frequency.</td></tr>
<tr><td>Paramètre 6-20 Terminal 54 Low Voltage</td><td>0.00–10.00 V</td><td>0.07 V</td><td>Saisir la tension correspondant à la valeur de référence basse.</td></tr>
<tr><td>Paramètre 6-21 Terminal 54 High Voltage</td><td>0.00–10.00 V</td><td>10.00 V</td><td>Saisir la tension correspondant à la valeur de référence haute.</td></tr>
<tr><td>Paramètre 6-22 Terminal 54 Low Current</td><td>0.00–20.00 mA</td><td>4.00 mA</td><td>Saisir le courant correspondant à la valeur de référence basse.</td></tr>
<tr><td>Paramètre 6-23 Terminal 54 High Current</td><td>0.00–20.00 mA</td><td>20.00 mA</td><td>Saisir le courant correspondant à la valeur de référence haute.</td></tr>
<tr><td>Paramètre 6-24 Terminal 54 Low Ref./Feedb. Value</td><td>-4999.000–4999.000</td><td>0.000</td><td>Saisir la valeur de signal de retour correspondant à la ten-sion ou au courant défini au paramètre 6-20 Terminal 54 Low Voltage/paramètre 6-22 Terminal 54 Low Current.</td></tr>
<tr><td>Paramètre 6-25 Terminal 54 High Ref./Feedb. Value</td><td>-4999.000–4999.000</td><td>50.000</td><td>Saisir la valeur du signal de retour correspondant à la ten-sion ou au courant défini au paramètre 6-21 Terminal 54 High Voltage/paramètre 6-23 Terminal 54 High Current.</td></tr>
<tr><td>Paramètre 6-26 Terminal 54 Filter Time Constant</td><td>0.00–10.00 s</td><td>0.01 s</td><td>Saisir la constante de temps de filtrage.</td></tr>
<tr><td>Paramètre 6-29 Terminal 54 mode</td><td>[0] Current mode<br>[1] Voltage mode</td><td>[1] Voltage mode</td><td>Sélectionner si la borne 54 est utilisée pour l’entrée de cou-rant ou de tension.</td></tr>
<tr><td>Paramètre 20-81 PI Normal/Inverse Control</td><td>[0] Normal<br>[1] Inverse</td><td>[0] Normal</td><td>Sélectionner [0] Normal pour que le contrôle de process augmente la fréquence de sortie lorsque l’erreur de pro-cess est positive. Sélectionner [1] Inverse pour réduire la fréquence de sortie.</td></tr>
<tr><td>Paramètre 20-83 PI Start Speed [Hz]</td><td>0.0–200.0 Hz</td><td>0.0 Hz</td><td>Saisir la vitesse du moteur à atteindre comme signal de dé-marrage du régulateur PI.</td></tr>
<tr><td>Paramètre 20-93 PI Proportional Gain</td><td>0.00–10.00</td><td>0.50</td><td>Saisir le gain proportionnel du régulateur de process. Une régulation rapide est obtenue à une amplification élevée. Cependant un gain trop important peut affecter la régula-rité du process.</td></tr>
</table>
</div>

<span id="page-29"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 20-94 PI Integral Time</td><td>0.10–9999.00 s</td><td>20.00 s</td><td>Saisir le temps d’intégration du régulateur de process. Un temps d’intégration de courte durée se traduit par une ré-gulation rapide, mais si cette durée est trop courte, le pro-cess devient instable. Un temps d’intégration trop long désactive l’action intégrale.</td></tr>
<tr><td>Paramètre 30-22 Locked Rotor Detection</td><td>[0] Off<br>[1] On</td><td>[0] Off</td><td>–</td></tr>
<tr><td>Paramètre 30-23 Locked Rotor Detection Time [s]</td><td>0.05–1.00 s</td><td>0.10 s</td><td>–</td></tr>
</table>
</div>

#### 3.2.2.5 Motor Setup

L’assistant de configuration du moteur guide l’utilisateur pour le réglage des paramètres du moteur nécessaires.

**Tableau 8: Réglages de l’assistant de configuration du moteur**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 0-03 Regional Settings</td><td>[0] International<br>[1] North America</td><td>[0] International</td><td>–</td></tr>
<tr><td>Paramètre 0-06 GridType</td><td>[0] 200–240 V/50 Hz/IT-grid<br>[1] 200–240 V/50 Hz/Delta<br>[2] 200–240 V/50 Hz<br>[10] 380–440 V/50 Hz/IT-grid [11] 380–440 V/50 Hz/Delta<br>[12] 380–440 V/50 Hz<br>[20] 440–480 V/50 Hz/IT-grid [21] 440–480 V/50 Hz/Delta<br>[22] 440–480 V/50 Hz<br>[30] 525–600 V/50 Hz/IT-grid [31] 525–600 V/50 Hz/Delta<br>[32] 525–600 V/50 Hz<br>[100] 200–240 V/60 Hz/IT-grid [101] 200–240 V/60 Hz/Delta [102] 200–240 V/60 Hz<br>[110] 380–440 V/60 Hz/IT-grid [111] 380–440 V/60 Hz/Delta [112] 380–440 V/60 Hz<br>[120] 440–480 V/60 Hz/IT-grid [121] 440–480 V/60 Hz/Delta [122] 440–480 V/60 Hz<br>[130] 525–600 V/60 Hz/IT-grid [131] 525–600 V/60 Hz/Delta [132] 525–600 V/60 Hz</td><td>En fonction de la taille</td><td>Sélectionner le mode d’exploitation pour le redémarrage après la reconnexion du variateur à la tension réseau après une mise hors tension.<br><strong>REMARQUE</strong><br>Les options avec réseau IT et Delta ne sont pas disponibles pour les variantes du variateur en conformité avec CEI/UL61800-5-1.</td></tr>
</table>
</div>

![](_img/p0029-07.png){width=705px}

<span id="page-30"></span>

|**Paramètre**|**Option/plage**|**Par défaut**|**Utilisation**|
|---|---|---|---|
|Paramètre<br>1-10 Motor<br>Construction|*[0] Asynchron<br>[1] PM, non-salient SPM<br>[3] PM, salient IPM|[0] Asynchron|La définition de cette valeur de paramètre peut modifier<br>les paramètres suivants :<br>l<br>Paramètre 1-01 Motor Control Principle.<br>l<br>Paramètre 1-03 Torque Characteristics.<br>l<br>Paramètre 1-08 Motor Control Bandwidth.<br>l<br>Paramètre 1-14 Damping Gain.<br>l<br>Paramètre 1-15 Low Speed Filter Time Const.<br>l<br>Paramètre 1-16 High Speed Filter Time Const.<br>l<br>Paramètre 1-17 Voltage Filter Time Const.<br>l<br>Paramètre 1-20 Motor Power.<br>l<br>Paramètre 1-22 Motor Voltage.<br>l<br>Paramètre 1-23 Motor Frequency.<br>l<br>Paramètre 1-24 Motor Current.<br>l<br>Paramètre 1-25 Motor Nominal Speed.<br>l<br>Paramètre 1-26 Motor Cont. Rated Torque.<br>l<br>Paramètre 1-30 Stator Resistance (Rs).<br>l<br>Paramètre 1-33 Stator Leakage Reactance (X1).<br>l<br>Paramètre 1-35 Main Reactance (Xh).<br>l<br>Paramètre 1-37 d-axis Inductance (Ld).<br>l<br>Paramètre 1-38 q-axis Inductance (Lq).<br>l<br>Paramètre 1-39 Motor Poles.<br>l<br>Paramètre 1-40 Back EMF at 1000 RPM.<br>l<br>Paramètre 1-44 d-axis Inductance Sat. (LdSat).<br>l<br>Paramètre 1-45 q-axis Inductance Sat. (LqSat).<br>l<br>Paramètre 1-46 Position Detection Gain.<br>l<br>Paramètre 1-48 Current at Min Inductance for d-axis.<br>l<br>Paramètre 1-49 Current at Min Inductance for q-axis.<br>l<br>Paramètre 1-66 Min. Current at Low Speed.<br>l<br>Paramètre 1-70 PM Start Mode.<br>l<br>Paramètre 1-72 Start Function.<br>l<br>Paramètre 1-73 Flying Start.<br>l<br>Paramètre 1-80 Function at Stop.<br>l<br>Paramètre 1-82 Min Speed for Function at Stop [Hz].<br>l<br>Paramètre 1-90 Motor Thermal Protection.<br>l<br>Paramètre 2-00 DC Hold/Motor Preheat Current.<br>l<br>Paramètre 2-01 DC Brake Current.<br>l<br>Paramètre 2-02 DC Braking Time.<br>l<br>Paramètre 2-04 DC Brake Cut In Speed.<br>l<br>Paramètre 2-10 Brake Function.<br>l<br>Paramètre 4-14 Motor Speed High Limit [Hz].<br>l<br>Paramètre 4-19 Max Output Frequency.<br>l<br>Paramètre 4-58 Missing Motor Phase Function.<br>l<br>Paramètre 14-65 Speed Derate Dead Time<br>Compensation.|

<span id="page-31"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 1-20 Motor Power</td><td>0.12–110 kW/0.16–150 hp</td><td>Dépend de la taille</td><td>Saisir la puissance du moteur à partir des données de la plaque signalétique.</td></tr>
<tr><td>Paramètre 1-22 Motor Voltage</td><td>50–1000 V</td><td>Dépend de la taille</td><td>Saisir la tension du moteur à partir des données de la plaque signalétique.</td></tr>
<tr><td>Paramètre 1-23 Motor Frequency</td><td>20–400 Hz</td><td>Dépend de la taille</td><td>Saisir la fréquence du moteur à partir des données de la plaque signalétique.</td></tr>
<tr><td>Paramètre 1-24 Motor Current</td><td>0.01–10000.00 A</td><td>Dépend de la taille</td><td>Saisir le courant du moteur à partir des données de la plaque signalétique.</td></tr>
<tr><td>Paramètre1-25 Motor Nominal Speed</td><td>50–60000 RPM</td><td>Dépend de la taille</td><td>Saisir la vitesse nominale du moteur à partir des données de la plaque signalétique.</td></tr>
<tr><td>Paramètre 1-26 Motor Cont. Rated Torque</td><td>0.1–10000.0 Nm</td><td>Dépend de la taille</td><td>Ce paramètre est disponible lorsque le paramètre 1-10 Motor Construction est réglé sur les options activant le mode de moteur permanent.<br><strong>REMARQUE</strong><br>La modification de ce paramètre affecte les réglages des autres paramètres.</td></tr>
<tr><td>Paramètre 1-30 Stator Resistance (Rs)</td><td>0.000–9999.000 Ω</td><td>Dépend de la taille</td><td>Définir la valeur de la résistance stator.</td></tr>
<tr><td>Paramètre 1-37 d-axis Inductance (Ld)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Saisir la valeur d’inductance de l’axe d. Celle-ci se trouve sur la fiche technique des moteurs à magnétisation perma-nente.</td></tr>
<tr><td>Paramètre 1-38 q-axis Inductance (Lq)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Saisir la valeur d’inductance de l’axe q.</td></tr>
<tr><td>Paramètre 1-39 Motor Poles</td><td>2–100</td><td>4</td><td>Saisir le nombre de pôles du moteur.</td></tr>
<tr><td>Paramètre 1-40 Back EMF at 1000 RPM</td><td>1–9000 V</td><td>Dépend de la taille</td><td>Tension FCEM efficace phase à phase à 1 000 tr/min.</td></tr>
<tr><td>Paramètre 1-42 Motor Cable Length</td><td>0–100 m</td><td>50 m</td><td>Saisir la longueur du câble moteur.</td></tr>
<tr><td>Paramètre 1-44 d-axis Inductance Sat. (LdSat)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Ce paramètre correspond à la saturation de l’inductance de Ld. Idéalement, ce paramètre a la même valeur que<br>le paramètre 1-37 d-axis Inductance (Ld). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction, c’est-à-dire 200 % du courant nominal.</td></tr>
</table>
</div>

<span id="page-32"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Option/plage</strong></th><th><strong>Par défaut</strong></th><th><strong>Utilisation</strong></th></tr>
<tr><td>Paramètre 1-45 q-axis Inductance Sat. (LqSat)</td><td>0.001–65535.000 mH</td><td>Dépend de la taille</td><td>Ce paramètre correspond à la saturation de l’inductance de Lq. Idéalement, ce paramètre a la même valeur que<br>le paramètre 1-38 q-axis Inductance (Lq). Cependant, si<br>le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction, c’est-à-dire 200 % du courant nominal.</td></tr>
<tr><td>Paramètre 1-46 Position Detection Gain</td><td>20–200%</td><td>100%</td><td>Règle l’amplitude de l’impulsion d’essai pendant la détec-tion de position au début.</td></tr>
<tr><td>Paramètre 1-48 Current at Min Inductance for d-axis</td><td>20–200%</td><td>100%</td><td>Saisir le point de saturation de l’inductance.</td></tr>
<tr><td>Paramètre 1-49 Current at Min Inductance for q-axis</td><td>20–200%</td><td>100%</td><td>Ce paramètre spécifie la courbe de saturation des valeurs d’inductance des axes d et q. De 20 à 100 % de ce para-mètre, les inductances sont assimilées linéairement à des valeurs approximatives à cause du paramètre 1-37 d-axis Inductance (Ld), du paramètre 1-38 q-axis Inductance (Lq), du paramètre 1-44 d-axis Inductance Sat. (LdSat), et du paramètre 1-45 q-axis Inductance Sat. (LqSat).</td></tr>
<tr><td>Paramètre 1-70 PM Start Mode</td><td>[0] Rotor Detection<br>[1] Parking<br>[3] Rotor Last Position</td><td>[1] Parking</td><td>Sélectionner le mode de démarrage du moteur PM.</td></tr>
<tr><td>Paramètre 1-73 Flying Start</td><td>[0] Disabled<br>[1] Enabled</td><td>[0] Disabled</td><td>Sélectionner [1] Enabled pour permettre au variateur de rattraper un moteur qui tourne à vide.</td></tr>
<tr><td>Paramètre 3-41 Ramp 1 Ramp Up Time</td><td>0.01–3600.0 s</td><td>Dépend de la taille</td><td>Rampe d’accélération de 0 à la valeur nominale du paramètre 1-23 Motor Frequency.</td></tr>
<tr><td>Paramètre 3-42 Ramp 1 Ramp Down Time</td><td>0.01–3600.0 s</td><td>Dépend de la taille</td><td>Rampe de décélération de la valeur nominale du paramètre 1-23 Motor Frequency à 0.</td></tr>
<tr><td>Paramètre 4-12 Motor Speed Low Limit [Hz]</td><td>0.0–500.0 Hz</td><td>0.0 Hz</td><td>Saisir la limite minimale pour la vitesse basse.</td></tr>
<tr><td>Paramètre 4-14 Motor Speed High Limit [Hz]</td><td>0.1–500.0 Hz</td><td>100.0 Hz</td><td>Saisir la limite maximale pour la vitesse haute.</td></tr>
<tr><td>Paramètre 4-19 Max Output Frequency</td><td>0.0–500.0 Hz</td><td>100.0 Hz</td><td>Saisir la valeur de fréquence de sortie max. Si le paramètre 4-19 Max Output Frequency est inférieur au paramètre 4-14 Motor Speed High Limit [Hz], le paramètre 4-14<br>Motor Speed High Limit [Hz] est réglé automatiquement<br>à la même valeur que le paramètre 4-19 Max Output Frequency.</td></tr>
</table>
</div>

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
