# 4.3 Groupe de paramètres 1- Load and Motor

## 4.3.1 Présentation du groupe de paramètres 1- Load and Motor

Par. liés à la plaque signalétique du moteur, aux compensations de charge et à l’application.

## 4.3.2 1-0* General Settings

Définir si le variateur fonctionne en mode vitesse ou en mode couple et si le régulateur PID interne doit être actif ou non.

#### 1-00 Configuration Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Open Loop</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner principe de ctrl d’applicat° à utiliser.

<span id="page-47"></span>

|**Option**|**Nom**|**Description**|||
|---|---|---|---|---|
|[0]*|Open Loop|La vitesse du moteur est déterminée par l’application d’une<br>référence de vitesse ou par le réglage de la vitesse souhaitée<br>en mode Hand on. La boucle ouverte est également utilisée<br>si le variateur fait partie d’un système de contrôle en boucle<br>fermée basé sur un régulateur PI externe fournissant un signal de<br>référence de vitesse comme sortie.|||
|[3]|Process Closed Loop|Une référence provenant du régulateur PI intégré détermine la<br>vitesse du moteur. Le régulateur PI intégré varie la vitesse du<br>moteur comme un process de contrôle en boucle fermée (par<br>exemple, pression ou débit constant). Configurer le régulateur PI<br>dans le groupe de paramètres 20-** Drive Closed Loop .|Lorsque ce paramètre est réglé sur boucle fermée, les<br>commandes Reversing et Start Reversing n’inversent pas le<br>sens du moteur.|**REMARQUE**|

#### 1-01 Motor Control Principle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] VVC+</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Sélectionner le mode U/f ou VVC+ comme principe de contrôle du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>U/f</td><td><strong>REMARQUE</strong><br>En cas de fonctionnement U/f, les compensations de<br>charge et de glissement ne sont pas incluses.<br>Utilisé pour les moteurs connectés en parallèle et les applications moteur spéciales. Définir les réglages U/f au paramètre 1-55 U/f Characteristic - U et au paramètre 1-56 U/f Characteristic - F.</td></tr>
<tr><td>[1]*</td><td>VVC+</td><td><strong>REMARQUE</strong><br>Lorsque le paramètre 1-10 Motor Construction est réglé sur<br>les options PM activé, seule l’option VVC+ est disponible. Mode de fonctionnement normal, incluant les compensations de glissement et de charge.</td></tr>
</table>
</div>

#### 1-03 Torque Characteristics

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Variable Torque</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

![](../_img/p0047-07.png){width=703px}

<span id="page-48"></span>

Sélectionner la caractéristique de couple. VT et AEO permettant de faire des économies d’énergie.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Compressor torque</td><td>Pour la commande de vitesse des compresseurs à vis et à spirale. Fournit une tension optimisée pour une caractéristique de charge de couple constant du moteur dans toute la plage s’étendant jusqu’à 10 Hz.</td></tr>
<tr><td>[1]*</td><td>Variable Torque</td><td>Pour la commande de vitesse des pompes centrifuges et<br>des ventilateurs. À utiliser également en cas de commande<br>de plusieurs moteurs sur le même variateur (p. ex. multiples ventilateurs de condenseur ou de tour de refroidissement). Fournit une tension optimisée pour une caractéristique de charge au carré du moteur.</td></tr>
<tr><td>[3]</td><td>Auto Energy Optim.</td><td>Pour une commande de vitesse avec efficacité énergétique optimale des pompes centrifuges et ventilateurs, ce paramètre fournit une tension optimisée pour une caractéristique de charge au carré du moteur. La caractéristique d’optimisation automatique de l’énergie (AEO) adapte aussi la tension à la situation exacte de la charge de courant, réduisant ainsi la consommation et le bruit du moteur.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>1-06 Clockwise Direction</strong></th><th></th><th></th></tr>
<tr><td><strong>Valeur par défaut :</strong> [0] Normal</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong> 1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong> Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Ce paramètre définit le terme _sens horaire_ correspondant à la flèche de direction du LCP. Permet de changer facilement le sens de rotation de l’arbre sans intervertir les fils du moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td>L’arbre moteur tourne dans le sens horaire lorsque le variateur est raccordé au moteur comme suit : U⇒U ; V⇒V ; et W⇒W.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>L’arbre moteur tourne dans le sens antihoraire lorsque le variateur est raccordé au moteur comme suit : U⇒U ; V⇒V ; et W⇒W.</td></tr>
</table>
</div>

#### 1-08 Motor Control Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Medium</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>High</td><td>Convient à une réponse ultra-dynamique.</td></tr>
<tr><td>[1]*</td><td>Medium</td><td>Convient à un fonctionnement en état stable régulier.</td></tr>
<tr><td>[2]</td><td>Low</td><td>Convient à un fonctionnement en état stable régulier avec la réponse dynamique la plus faible.</td></tr>
</table>
</div>

<span id="page-49"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Adaptatif 1</td><td>Convient à un fonctionnement en état stable régulier avec une atténuation extra active.</td></tr>
<tr><td>[4]</td><td>Adaptatif 2</td><td>Solution de rechange à [3] Adaptive 1, axée sur les moteurs PM à faible inductance.</td></tr>
</table>
</div>

## 4.3.3 1-1* Motor Selection

Groupe de par. pour réglage des données générales du mot. Ce groupe de paramètres ne peut pas être réglé quand le moteur est en marche.

#### 1-10 Motor Construction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Asynchron</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Sélectionner le type de construction moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Asynchron</td><td>Pour les moteurs à induction.</td></tr>
<tr><td>[1]</td><td>PM, non-salient SPM</td><td>Pour les moteurs à magnétisation permanente (PM) avec aimants montés en surface (non saillants). Voir le paramètre 1-14 Damping Gain au paramètre 1-17 Voltage filter time const. pour plus de détails sur l’optimisation du fonctionnement du moteur.</td></tr>
<tr><td>[3]</td><td>PM, salient IPM</td><td>Pour les moteurs à aimant permanent (PM) avec aimants intérieurs (saillants), avec contrôle de saturation de l’inductance.</td></tr>
</table>
</div>

Les paramètres suivants sont actifs (x) en fonction du réglage du paramètre 1-10 Motor Construction.

**Tableau 10: Paramètres actifs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Paramètre 1-10 Motor Construction</td><td>[0] Asynchron</td><td>[1] PM, non-salient SPM</td><td>[3] PM, salient IPM</td></tr>
<tr><td>Paramètre 1-00 Configuration Mode</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-03 Torque Characteristics</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-06 Clockwise Direction</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-08 Motor Control Bandwidth</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-14 Damping Gain</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-15 Low Speed Filter Time Const.</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-16 High Speed Filter Time Const.</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-17 Voltage filter time const.</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-20 Motor Power [kW]</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-22 Motor Voltage</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-23 Motor Frequency</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-24 Motor Current</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre1-25 Motor Nominal Speed</td><td>x</td><td>x</td><td>x</td></tr>
</table>
</div>

<span id="page-50"></span>

**Tableau 10: Paramètres actifs - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Paramètre 1-10 Motor Construction</td><td>[0] Asynchron</td><td>[1] PM, non-salient SPM</td><td>[3] PM, salient IPM</td></tr>
<tr><td>Paramètre 1-26 Motor Cont. Rated Torque</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-29 Automatic Motor Adaption (AMA)</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-30 Stator Resistance (Rs)</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-33 Stator Leakage Reactance (X1)</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-35 Main Reactance (Xh)</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-37 d-axis Inductance (Ld)</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-38 q-axis Inductance (Lq)</td><td></td><td></td><td>x</td></tr>
<tr><td>Paramètre 1-39 Motor Poles</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-40 Back EMF at 1000 RPM</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-42 Motor Cable Length</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-43 Motor Cable Length Feet</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-44 d-axis Inductance Sat. (LdSat)</td><td></td><td></td><td>x</td></tr>
<tr><td>Paramètre 1-45 q-axis Inductance Sat. (LqSat)</td><td></td><td></td><td>x</td></tr>
<tr><td>Paramètre 1-46 Position Detection Gain</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-48 Current at Min Inductance for d-axis</td><td></td><td></td><td>x</td></tr>
<tr><td>Paramètre 1-49 Current at Min Inductance for q-axis</td><td></td><td></td><td>x</td></tr>
<tr><td>Paramètre 1-50 Motor Magnetization at Zero Speed</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-52 Min Speed Normal Magnetizing [Hz]</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-55 U/f Characteristic - U</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-56 U/f Characteristic - F</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-62 Slip Compensation</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-63 Slip Compensation Time Constant</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-64 Resonance Dampening</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-65 Resonance Dampening Time Constant</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 1-66 Min. Current at Low Speed</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-70 Start Mode</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-71 Start Delay</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-72 Start Function</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-73 Flying Start</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-80 Function at Stop</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 1-90 Motor Thermal Protection</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 2-00 DC Hold Current</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 2-01 DC Brake Current</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 2-02 DC Braking Time</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 2-04 DC Brake Cut In Speed [Hz]</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 2-06 Parking Current</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 2-07 Parking Time</td><td></td><td>x</td><td>x</td></tr>
</table>
</div>

<span id="page-51"></span>

**Tableau 10: Paramètres actifs - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Paramètre 1-10 Motor Construction</td><td>[0] Asynchron</td><td>[1] PM, non-salient SPM</td><td>[3] PM, salient IPM</td></tr>
<tr><td>Paramètre 2-10 Brake Function</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 2-16 AC brake Max. Current</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 2-17 Overvoltage Control</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 4-10 Motor Speed Direction</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 4-14 Motor Speed High Limit [Hz]</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 4-18 Current Limit</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 4-19 Max Output Frequency</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 4-58 Missing Motor Phase Function</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-01 Switching Frequency</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-03 Overmodulation</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-07 Dead Time Compensation Level</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-08 Damping Gain Factor</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-09 Dead Time Bias Current Level</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-10 Mains Failure</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-11 Mains Fault Voltage Level</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-12 Function at Mains Imbalance</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-27 Action At Inverter Fault</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-40 VT Level</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-41 AEO Minimum Magnetization</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-44 d-axis current optimization for IPM</td><td></td><td></td><td>x</td></tr>
<tr><td>Paramètre 14-50 RFI Filter</td><td>x</td><td></td><td></td></tr>
<tr><td>Paramètre 14-51 DC-Link Voltage Compensation</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-55 Output Filter</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-64 Dead Time Compensation Zero Current Level</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 14-65 Speed Derate Dead Time Compensation</td><td>x</td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 30-22 Locked Rotor Protection</td><td></td><td>x</td><td>x</td></tr>
<tr><td>Paramètre 30-23 Locked Rotor Detection Time [s]</td><td></td><td>x</td><td>x</td></tr>
</table>
</div>

### 1-14 à 1-17 VVC+ PM

Les paramètres de commande par défaut du noyau de contrôle du moteur PM VVC+ sont optimisés pour les applications ainsi que pour les charges d’inertie dans une plage de 50 > Jl/Jm > 5, où Jl est l’inertie de la charge de l’application et Jm l’inertie de la machine.

Pour les applications à faible inertie (Jl/Jm<5), il est recommandé d’augmenter le paramètre 1-17 Voltage filter time const. d’un facteur de 5 à 10. Dans certains cas, le paramètre 14-08 Damping Gain Factor doit également être réduit pour améliorer les performances et renforcer la stabilité.

Pour les applications à forte inertie (Jl/Jm>50), augmenter le paramètre 1-15 Low Speed Filter Time Const. et le paramètre 1-16 High Speed Filter Time Const. pour améliorer les performances et la stabilité.

Pour une charge élevée à faible vitesse (< 30 % de la vitesse nominale), il est recommandé d’augmenter le paramètre 1-17 Voltage filter time const. en raison de la non-linéarité de l’onduleur à basse vitesse.

<span id="page-52"></span>

### 1-14 Damping Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>120%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–500%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Le paramètre stabilise le moteur PM pour garantir un fonctionnement fluide et stable. La valeur de gain d’amortissement contrôle la performance dynamique du moteur PM. Un gain d’amortissement faible se traduit par une performance dynamique élevée et une valeur haute par une performance dynamique faible. La performance dynamique est liée aux données du moteur et au type de la charge. Si le gain d’amortissement est trop important ou trop faible, la commande devient irrégulière.

### 1-15 Low Speed Filter Time Const.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.01–20.00 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Une constante de temps d’amortissement du filtre passe-haut détermine le temps de réponse aux étapes de charge. Une constante de temps d’amortissement de courte durée se traduit par une régulation rapide. Cependant, si cette valeur est trop courte, la régulation devient instable. Cette constante de temps est utilisée en dessous de 10 % de la vitesse nominale.

### 1-16 High Speed Filter Time Const.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.01–20 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Une constante de temps d’amortissement du filtre passe-haut détermine le temps de réponse aux étapes de charge. Une constante de temps d’amortissement de courte durée se traduit par une régulation rapide. Cependant, si cette valeur est trop courte, la régulation devient instable. Cette constante de temps est utilisée au-dessus de 10 % de la vitesse nominale.

### 1-17 Voltage Filter Time Const.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.001–1.000 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

La constante de temps du filtre de tension d’alimentation de la machine permet de réduire l’influence des ondulations haute fréquence et des résonances du système dans le calcul de la tension d’alimentation de la machine. Sans ce filtre, les ondulations présentes dans les courants peuvent déformer la tension calculée et nuire à la stabilité du système.

## 4.3.4 1-2* Motor Data

Ce groupe de paramètres contient les données d’entrée de la plaque signalétique apposée sur le moteur raccordé.

**REMARQUE**

|Ces paramètres ne peuvent pas être réglés lorsque le moteur est en marche.|
|---|

<span id="page-53"></span>

|Un changement de|**REMARQUE**<br>valeur dans ces paramètres a un effet sur le réglage d’autres paramètres.||
|---|---|---|
|**1-20 Motor Power**|||
|**Valeur par défaut :**|Dépend de la taille<br>**Type de paramètre :**|Option|
|**Process :**|Tous les process<br>**Indice de conversion :**|–|
|**Type de données :**|Uint8<br>**Changement pendant**<br>**l’exploitation :**|False|

Saisir la puissance nominale du moteur en kW/HP conformément aux données de la plaque signalétique du moteur. La valeur par défaut correspond à la puissance nominale de sortie de l’unité.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[2]</td><td>0.12 kW - 0.16 hp</td></tr>
<tr><td>[3]</td><td>0.18 kW - 0.25 hp</td></tr>
<tr><td>[4]</td><td>0.25 kW - 0.33 hp</td></tr>
<tr><td>[5]</td><td>0.37 kW - 0.5 hp</td></tr>
<tr><td>[6]</td><td>0.55 kW - 0.75 hp</td></tr>
<tr><td>[7]*</td><td>0.75 kW - 1 hp</td></tr>
<tr><td>[8]</td><td>1.1 kW - 1.5 hp</td></tr>
<tr><td>[9]</td><td>1.5 kW - 2 hp</td></tr>
<tr><td>[10]</td><td>2.2 kW - 3 hp</td></tr>
<tr><td>[11]</td><td>3 kW - 4 hp</td></tr>
<tr><td>[12]</td><td>3.7 kW - 5 hp</td></tr>
<tr><td>[13]</td><td>4 kW - 5.4 hp</td></tr>
<tr><td>[14]</td><td>5.5 kW - 7.5 hp</td></tr>
<tr><td>[15]</td><td>7.5 kW - 10 hp</td></tr>
<tr><td>[16]</td><td>11 kW - 15 hp</td></tr>
<tr><td>[17]</td><td>15 kW - 20 hp</td></tr>
<tr><td>[18]</td><td>18.5 kW - 25 hp</td></tr>
<tr><td>[19]</td><td>22 kW - 30 hp</td></tr>
<tr><td>[20]</td><td>30 kW - 40 hp</td></tr>
<tr><td>[21]</td><td>37 kW - 50 hp</td></tr>
<tr><td>[22]</td><td>45 kW - 60 hp</td></tr>
<tr><td>[23]</td><td>55 kW - 75 hp</td></tr>
<tr><td>[24]</td><td>75 kW - 100 hp</td></tr>
<tr><td>[25]</td><td>90 kW - 120 hp</td></tr>
<tr><td>[26]</td><td>110 kW - 150 hp</td></tr>
</table>
</div>

<span id="page-54"></span>

### 1-22 Motor Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (50–1000 V)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Saisir la tension nominale du moteur conformément aux données de la plaque signalétique du moteur. La valeur par défaut correspond à la puissance nominale de sortie de l’unité.

### 1-23 Motor Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (20–400 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Sélectionner la valeur de fréquence du moteur indiquée dans les données de la plaque signalétique du moteur.

### 1-24 Motor Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.01–1000.00 A)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Saisir le courant nominal du moteur indiqué sur la plaque signalétique du moteur. Ces données sont utilisées pour calculer le couple moteur, la protection thermique du moteur, etc.

### 1-25 Motor Nominal Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (50–60000 RPM)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Saisir la vitesse nominale du moteur en fonction des données de la plaque signalétique du moteur. Ces données sont utilisées pour calculer les compensations du moteur.

### 1-26 Motor Cont. Rated Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.1–10000.0 Nm)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Ce paramètre est disponible uniquement lorsque le paramètre 1-10 Motor Construction est réglé sur les options activant le mode de moteur permanent.

### 1-29 Automatic Motor Adaption (AMA)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-55"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

La fonction AMA maximise le rendement dynamique du moteur en optimisant automatiquement les paramètres avancés du moteur alors que le moteur est fixe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>No function.</td></tr>
<tr><td>[1]</td><td>Enable Complete AMA</td><td>Lorsque le paramètre 1-10 Motor Construction est réglé sur<br>[0] Asynchron, effectuer une AMA du paramètre 1-30 Stator Resistance (Rs) au paramètre 1-35 Main Reactance (Xh).<br>Lorsque le paramètre 1-10 Motor Construction est réglé sur des options qui activent les moteurs permanents, effectuer une AMA du paramètre 1-30 Stator Resistance (Rs) et du paramètre 1-37 d-axis Inductance (Ld) pour SPM, et du paramètre 1-30 Stator Resistance (Rs), du paramètre 1-37 d-axis Inductance (Ld), du paramètre 1-38 q-axis Inductance (Lq), du paramètre 1-44 d-axis Inductance Sat. (LdSat), et du paramètre 1-45 q-axis Inductance Sat. (LqSat) pour IPM.</td></tr>
<tr><td>[2]</td><td>Enable Reduced AMA</td><td>Effectue une AMA réduite de la résistance du stator Rs dans le système uniquement. Sélectionner cette option si un filtre LC est utilisé entre le variateur et le moteur.</td></tr>
</table>
</div>

**REMARQUE**

Lorsque le paramètre 1-10 Motor Construction est réglé sur les options activant le mode de moteur permanent, la seule option disponible est [1] Enable Complete AMA.

Activer la fonction AMA en appuyant sur [ _Hand On_ ] après avoir sélectionné [1] Enable Complete AMA ou [2] Enable Reduced AMA. Après le parcours normal, l’écran affiche : Appuyer sur [ _OK_ ] pour terminer l’AMA. Une fois la touche [ _OK_ ] actionnée, le variateur est prêt à fonctionner.

- Réaliser l’AMA sur un moteur froid afin d’obtenir la meilleure adaptation du variateur.

- L’AMA ne peut pas être réalisée lorsque le moteur fonctionne.

- Il n’est pas possible d’exécuter une AMA sur un moteur ayant un dimensionnement puissance supérieur à celui du variateur, par exemple lorsqu’un moteur de 5,5 kW (7,4 HP) est raccordé à un variateur de 4 kW (5,4 HP).

**REMARQUE**

Éviter de générer un couple extérieur pendant l’AMA.

**REMARQUE**

Si l’un des réglages du groupe de paramètres 1-2* Motor Data est modifié, les paramètres avancés du moteur (paramètre 1-30 Stator Resistance (Rs) à paramètre 1-39 Motor Poles) reviennent à leur réglage par défaut.

**REMARQUE**

Effectuer une AMA complète sans filtre uniquement, tandis qu’une AMA réduite doit être effectuée avec un filtre.

<span id="page-56"></span>

## 4.3.5 1-3* Adv. Motor Data

Paramètres pour les données avancées du moteur. S’assurer que les données du moteur du paramètre 1-30 Stator Resistance (Rs) au paramètre 1-39 Motor Poles correspondent au moteur. Les réglages par défaut sont basés sur des valeurs de moteurs standard. Si les paramètres moteur sont mal configurés, le système pourrait connaître des dysfonctionnements. Si les données moteur sont inconnues, il est conseillé de réaliser une AMA (adaptation automatique au moteur). Voir le paramètre 1-29 Adaptation auto. au moteur (AMA).

### 1-30 Stator Resistance (Rs)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–9999.000 ohm)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Définir la valeur de la résistance stator. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid.

### 1-31 Rotor Resistance (Rr)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–9999.000 ohm)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Régler la valeur de la résistance du rotor. Obtenir la valeur à l’aide de la fiche technique du moteur ou en réalisant une AMA sur moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

### 1-33 Stator Leakage Reactance (X1)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–9999.000 ohm)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Régler la valeur de réactance de fuite du stator. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

### 1-35 Main Reactance (Xh)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–9999.00 ohm)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Régler la valeur de la réactance principale. Saisir la valeur de la fiche technique du moteur ou effectuer une AMA sur un moteur froid. Le réglage par défaut est calculé par le variateur à partir des données de la plaque signalétique du moteur.

### 1-37 d-axis Inductance (Ld)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.001–65535.000 mH)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-57"></span>

Saisir la valeur d’inductance de l’axe d. Obtenir la valeur à l’aide de la fiche technique du moteur à magnétisation permanente ou réaliser une AMA sur moteur froid.

### 1-38 q-axis Inductance (Lq)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.001–65535 mH)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Saisir la valeur d’inductance de l’axe q. Obtenir la valeur à l’aide de la fiche technique du moteur à magnétisation permanente ou réaliser une AMA sur moteur froid.

### 1-39 Motor Poles

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (2-100)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Saisir le nombre de pôles du moteur. La valeur des pôles de moteur doit toujours être paire puisqu’elle fait référence au nombre total de pôles du moteur (et non des paires).

## 4.3.6 1-4* Adv. Motor Data II

Ce groupe de paramètres contient les données d’entrée de l’étiquette du produit apposée sur le moteur raccordé.

### 1-40 Back EMF at 1000 RPM

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (1–9000 V)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Tension FCEM efficace phase à phase à 1 000 tr/min.

### 1-42 Motor Cable Length

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50 m</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–100 m)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Régler la longueur du câble moteur en mètres pendant la mise en service.

### 1-43 Motor Cable Length Feet

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>164 ft</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–328 ft)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Régler la longueur du câble moteur en pieds pendant la mise en service.

<span id="page-58"></span>

### 1-44 d-axis Inductance Sat. (LdSat)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.001–65535.000 mH)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Ce paramètre correspond à la saturation de l’inductance de Ld. Idéalement, ce paramètre a la même valeur que le paramètre 1-37 d-axis Inductance (Ld). Cependant, si le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction ici, c’est-à-dire 200 % du courant nominal.

### 1-45 q-axis Inductance Sat. (LqSat)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.001–65535.000 mH)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Ce paramètre correspond à la saturation de l’inductance de Lq. Idéalement, ce paramètre a la même valeur que le paramètre 1-38 q-axis Inductance (Lq). Cependant, si le fabricant du moteur fournit une courbe d’induction, saisir la valeur d’induction ici, c’est-à-dire 200 % du courant nominal.

### 1-46 Position Detection Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (20–200%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Règle l’amplitude de l’impulsion d’essai pendant la détection de position au début. Régler ce paramètre pour améliorer la mesure de position.

### 1-48 Current at Min Inductance for d-axis

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (20–200%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Utiliser ce paramètre pour définir le point de saturation de l’inductance.

### 1-49 Current at Min Inductance for q-axis

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (20–200%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Spécifier la courbe de saturation des valeurs d’inductance de l’axe q. La valeur d’inductance de l’axe q Lq est proche linéairement du paramètre 1-38 q-axis Inductance (Lq) et du paramètre 1-45 q-axis Inductance Sat. (LqSat).

<span id="page-59"></span>

## 4.3.7 1-5* Load Indep. Setting

Paramètres de définition des réglages indépendants de la charge du moteur.

### 1-50 Motor Magnetization at Zero Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–300%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Utiliser ce paramètre avec le paramètre 1-52 Min Speed Normal Magnetizing [Hz] pour obtenir une charge thermique différente sur le moteur lorsque celui-ci tourne à faible vitesse. Saisir une valeur en pourcentage du courant nominal de magnétisation. Si le réglage est trop bas, le couple sur l’arbre moteur peut être réduit.

Courant magnétisant 90% Par. 1-50 Par. 1-52 Hz

**Illustration 7: Magnétisation du moteur**

### 1-52 Min Speed Normal Magnetizing [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.1–10.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Définir la fréquence requise pour un courant de magnétisation normal. Utiliser ce paramètre avec le paramètre 1-50 Motor Magnetization at Zero Speed.

### 1-55 U/f Characteristic - U

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–999 V), tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir une tension à chaque point de fréquence pour former une caractéristique U/f correspondant au moteur. Les points de fréquence sont définis au paramètre 1-56 U/f Characteristic - F.

### 1-56 U/f Characteristic - F

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–400 Hz), tableau [6]</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir les points de fréquence pour former une caractéristique U/f correspondant au moteur. La tension de chaque point est définie au paramètre 1-55 U/f Characteristic - U.

<span id="page-60"></span>

Obtenir une caractéristique U/f à partir de six tensions et fréquences définissables, voir l’Illustration 8. Simplifier la courbe caractéristique U/f en fusionnant deux points ou plus (tensions et fréquences). Définir les points à des valeurs égales.

![](../_img/p0060-02.png){width=684px}

**Illustration 8: Caractéristique U/f**

## 4.3.8 1-6* Load Depen. Setting

Paramètres de définition des réglages du moteur dépendant de la charge.

### 1-60 Low Speed Load Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–300%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur en pourcentage de compensation de tension à faible vitesse. Ce paramètre sert à optimiser la performance de charge à faible vitesse. Ce paramètre est uniquement actif si le paramètre 1-10 Motor Construction = [0] Asynchron.

### 1-61 High Speed Load Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–300%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur en pourcentage de compensation de tension de à vitesse élevée. Ce paramètre sert à optimiser la performance de charge à vitesse élevée. Ce paramètre est uniquement actif si le paramètre 1-10 Motor Construction = [0] Asynchron.

### 1-62 Slip Compensation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-400–400%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur en % de la compensation du glissement pour corriger les tolérances inhérentes à la valeur nM, N. La compensation du glissement se calcule automatiquement en se basant sur la vitesse nominale du moteur nM, N.

<span id="page-61"></span>

### 1-63 Slip Compensation Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.10 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.05–5.00 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le temps de réaction de la compensation du glissement. Une valeur élevée se traduit par une réaction lente, une valeur basse par une réaction rapide. Allonger ce temps si des résonances interviennent à basses fréquences.

### 1-64 Resonance Dampening

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–500%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur d’atténuation des résonances. Régler le paramètre 1-64 Resonance Dampening et le paramètre 1-65 Resonance Dampening Time Constant pour éliminer les problèmes de résonance à haute fréquence. Pour réduire l’oscillation des résonances, augmenter la valeur du paramètre 1-64 Resonance Dampening.

### 1-65 Resonance Dampening Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.005 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.001–0.050 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler le paramètre 1-64 Resonance Dampening et le paramètre 1-65 Resonance Dampening Time Constant pour éliminer les problèmes de résonance à haute fréquence. Saisir la constante de temps permettant une atténuation maximale.

### 1-66 Min. Current at Low Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>50%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–120%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le courant moteur min. à faible vitesse. L’augmentation de ce courant améliore le couple du moteur à basse vitesse. Le paramètre 1-66 Min. Current at Low Speed est activé uniquement pour les moteurs PM..

## 4.3.9 1-7* Start Adjustments

Paramètres de réglage des fonctions de démarrage spéciales du moteur.

### 1-70 Start Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Parking</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<span id="page-62"></span>

Utiliser ce paramètre pour sélectionner le mode de démarrage du moteur PM qui consiste à initialiser la commande VVC+ pour des moteurs PM fonctionnant librement précédemment. Ce paramètre est actif pour les moteurs PM en mode VVC+ uniquement si le moteur est arrêté (ou tourne à faible vitesse).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Rotor Detection</td><td>La fonction de détection du rotor estime l’angle électrique du rotor et s’en sert comme point de départ. Cette option est la sélection standard pour les applications Automation Drive. Si la fonction de démarrage à la volée détecte que le moteur tourne à faible vitesse ou est arrêté, le variateur peut détecter la position du rotor (l’angle). Le variateur démarre ensuite le moteur à partir de cet angle.</td></tr>
<tr><td>[1]*</td><td>Parking</td><td>La fonction Parking applique un courant CC dans l’enroulement du stator et fait tourner le rotor jusqu’à sa position de zéro électrique. Cette fonction est généralement sélectionnée pour les applications HVAC. Si la fonction de démarrage à la volée détecte que le moteur tourne à faible vitesse ou est arrêté, le variateur envoie un courant CC pour stationner le moteur à un angle. Le variateur démarre ensuite le moteur à partir de cet angle.</td></tr>
<tr><td>[3]</td><td>Rotor Last Position</td><td>Cette option exploite la dernière position du rotor à l’arrêt pour permettre un démarrage rapide. Elle enregistre la dernière position du rotor à l’arrêt. La fonction de vitesse d’enclenchement du frein CC peut être utilisée pour garantir un arrêt précis et stable du rotor à la dernière position. Pour un démarrage juste après la mise sous tension et la mise en roue libre, le démarrage à la volée ou la détection du rotor doit être effectué(e) en fonction de la vitesse du rotor.</td></tr>
</table>
</div>

### 1-71 Start Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–25.5 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet de temporiser le démarrage. Ce paramètre se rapporte à la fonction au démarrage sélectionnée au paramètre 1-72 Start Function. Régler la temporisation du démarrage précédant le début de l’accélération.

### 1-72 Start Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[2] Coast/delay time</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction au démarrage pendant la temporisation du démarrage lorsqu’une valeur non nulle est définie au paramètre 1-71 Start Delay.

<span id="page-63"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DC Hold/delay time</td><td>Le moteur est mis sous tension avec le paramètre 2-00 DC Hold/Motor Preheat Current pendant la temporisation du démarrage.</td></tr>
<tr><td>[2]*</td><td>Coast/delay time</td><td>Une résistance dépendant de la température est mise en roue libre pendant la temporisation du démarrage (variateur hors tension).</td></tr>
<tr><td><strong>1-73 Flying Start</strong></td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong> Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong> –</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant</strong> Vrai<br><strong>l’exploitation :</strong></td></tr>
</table>
</div>

Cette fonction permet de rattraper un moteur à la volée, p. ex. à cause d’une panne de courant. Le démarrage à la volée effectue la recherche dans le sens horaire uniquement. En cas d’échec, un arrêt CC est activé. Lorsque les options PM activé sont sélectionnées, le parking est effectué si la vitesse est inférieure à 2,5-5 % de la vitesse nominale dans la période définie au paramètre 2-07 Parking Time.

Si l’estimation de la vitesse est inférieure à 2,5-5 % de la vitesse nominale, la fonction de parking est enclenchée (voir le paramètre 2-06 Parking Current et le paramètre 2-07 Parking Time). Sinon, le variateur rattrape le moteur à cette vitesse et reprend un fonctionnement normal.

La fonction de démarrage à la volée utilisée pour les moteurs PM repose sur une estimation de vitesse initiale. La vitesse est toujours estimée en premier après un signal de démarrage actif.

Limites de courant du principe de démarrage à la volée utilisé pour les moteurs PM :

- La plage de vitesses s’étend jusqu’à 100 % de la vitesse nominale ou de la vitesse d’affaiblissement de champ (la plus basse des deux).

- Pour les applications à inertie élevée (c.-à-d. lorsque l’inertie de la charge est plus de 30 fois supérieure à celle du moteur).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Désactiver la fonction.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Activer la fonction.</td></tr>
</table>
</div>

### 1-78 Compressor Start Max Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–500.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre active un couple de démarrage élevé. Le temps qui s’écoule depuis le signal de démarrage jusqu’à ce que la vitesse dépasse la vitesse définie dans ce paramètre devient une période de démarrage. Pendant la période de démarrage, la limite de courant et la limite de couple moteur sont réglées à leur valeur maximale possible pour la combinaison variateur/moteur. Définir la valeur de paramètre sur 0 pour désactiver la fonction.

### 1-79 Compressor Start Max Time to Trip

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5.0 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–10.0 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
</table>
</div>

<span id="page-64"></span>

**Type de données :** Uint8 **Changement pendant** Vrai **l’exploitation :**

Le temps qui s’écoule entre le signal de démarrage et le moment où la vitesse dépasse la vitesse définie au paramètre 1-78 Compressor Start Max Speed [Hz] ne doit pas dépasser le temps défini dans ce paramètre. Sinon, le variateur s’arrête avec l’alarme 18, Start Failed.

## 4.3.10 1-8* Stop Adjustments

Paramètres de configuration des fonctions spéciales d’arrêt du moteur.

### 1-80 Function at Stop

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Coast</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner cette fonction après une commande d’arrêt ou après une rampe de décélération jusqu’aux réglages du paramètre 1-82 Min Speed for Function at Stop [Hz].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Coast</td><td>Laisser le moteur en fonctionnement libre.</td></tr>
<tr><td>[1]</td><td>DC hold/Motor Preheat</td><td>Applique un courant de maintien CC au moteur (voir le paramètre 2-00 DC Hold/Motor Preheat Current).</td></tr>
</table>
</div>

### 1-82 Min Speed for Function at Stop [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–500.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Régler la fréquence de sortie à laquelle le paramètre 1-80 Function at Stop est activé.

### 1-87 Trip Speed Low [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>33.3 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–200.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la vitesse d’arrêt. Le variateur s’arrête quand la vitesse du moteur chute en dessous de la vitesse définie.

### 1-88 AC Brake Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1.4</td><td><strong>Type de paramètre :</strong></td><td>Plage (1.0–2.0)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<span id="page-65"></span>

Ce paramètre sert à définir la capacité de puissance de freinage CA (définir la rampe de décélération lorsque l’inertie est constante). À condition que la tension du bus CC soit inférieure à sa valeur d’avertissement, le couple du générateur peut être ajusté à l’aide de ce paramètre.

## 4.3.11 1-9* Motor Temperature

Paramètres de configuration des fonctions de protection thermique du moteur.

### 1-90 Motor Thermal Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[4] ETR trip 1</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

La protection thermique du moteur peut être appliquée par l’intermédiaire d’un capteur PTC placé dans les bobines du moteur et raccordé à l’une des entrées analogiques ou digitales (paramètre 1-93 Thermistor Source) ou en calculant la charge thermique (ETR = relais thermique électronique) en fonction de la charge réelle et du temps. La charge thermique calculée est comparée au courant nominal du moteur IM, N et à la fréquence nominale du moteur fM, N. Il est possible d’activer un avertissement ou une alarme Surchauffe.

**REMARQUE**

Le calcul de l’ETR s’appuie sur les données du moteur du groupe de paramètres 1-2* Motor Data.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No protection</td><td>Désactiver la surveillance de la température.</td></tr>
<tr><td>[1]</td><td>Thermistor warning</td><td>Une thermistance émet un avertissement lorsque la limite supérieure de la plage de températures du moteur est dépassée.</td></tr>
<tr><td>[2]</td><td>Thermistor trip</td><td>Si la limite supérieure de la plage de températures du moteur est dépassée, une thermistance émet une alarme et provoque l’arrêt du variateur.</td></tr>
<tr><td>[3]</td><td>ETR warning 1</td><td>Si la limite supérieure calculée de la plage de températures du moteur est dépassée, un avertissement apparaît.</td></tr>
<tr><td>[4]*</td><td>ETR trip 1</td><td>Commencer le calcul de la charge thermique du moteur en fonction de la charge et du temps réels, ainsi que de la fréquence du moteur uniquement lorsque le courant du moteur est supérieur à 110 % du courant nominal du moteur.</td></tr>
<tr><td>[22]</td><td>ETR Trip – Extended Detection</td><td>Commencer le calcul de la charge thermique du moteur en fonction de la charge et du temps réels, ainsi que de la fréquence du moteur lorsque le courant du moteur est supérieur à 110 %<br>du courant nominal du moteur. Il est également possible de commencer le calcul de la charge thermique du moteur lorsque le courant du moteur est inférieur à 110 % du courant nominal du moteur et de déclencher la limite de courant.</td></tr>
</table>
</div>

### 1-93 Thermistor Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] None</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-66"></span>

**REMARQUE**

Régler l’entrée digitale sur [0] PNP - Active at 24 V au paramètre 5-03 Digital Input 29 Mode.

Choisir l’entrée de raccordement à la thermistance (capteur PTC). En cas d’utilisation d’une entrée analogique, la même entrée analogique ne peut pas être utilisée comme référence du paramètre 3-15 Reference Resource 1 au paramètre 3-17 Reference Resource 3, au paramètre 20-00 Feedback 1 Source, au paramètre 20-03 Feedback 2 Source, au paramètre 24-06 Fire Mode Reference Source, et au paramètre 24-07 Fire Mode Feedback Source.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td>Ne pas définir la source thermistance.</td></tr>
<tr><td>[1]</td><td>Analog input AI53</td><td>Utiliser l’entrée analogique 53 comme source thermistance.</td></tr>
<tr><td>[6]</td><td>Digital input 29</td><td>Utiliser l’entrée digitale 29 comme source thermistance.</td></tr>
</table>
</div>
