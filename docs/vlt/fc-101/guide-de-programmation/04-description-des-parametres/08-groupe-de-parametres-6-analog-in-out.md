# 4.8 Groupe de paramètres 6- Analog In/Out

## 4.8.1 Présentation du groupe de paramètres 6- Analog In/Out

Groupe de paramètres permettant de configurer les E/S analogiques et la sortie digitale.

Le variateur fournit deux entrées analogiques :

- borne 53 ;

- borne 54.

Les entrées analogiques peuvent être librement attribuées à la tension (0–10 V) ou à l’entrée de courant (0/4–20 mA).

## 4.8.2 6-0* Analog I/O Mode

#### 6-00 Live Zero Timeout Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (1–99 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la durée de la temporisation.

#### 6-01 Live Zero Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de temporisation. La fonction définie au paramètre 6-01 Live Zero Timeout Function est activée si le signal d’entrée sur la borne 53 ou 54 est deux fois moins important que la valeur du paramètre 6-10 Terminal 53 Low Voltage, du paramètre 6-12 Terminal 53 Low Current, du paramètre 6-20 Terminal 54 Low Voltage, ou du paramètre 6-22 Terminal 54 Low Current pendant une durée définie au paramètre 6-00 Live Zero Timeout Time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Off</td></tr>
<tr><td>[1]</td><td>Freeze output</td></tr>
<tr><td>[2]</td><td>Stop</td></tr>
<tr><td>[3]</td><td>Jogging</td></tr>
<tr><td>[4]</td><td>Max. speed</td></tr>
<tr><td>[5]</td><td>Stop and trip</td></tr>
</table>
</div>

<span id="page-102"></span>

#### 6-02 Fire Mode Live Zero Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Off</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de temporisation quand le mode incendie est actif. La fonction définie dans ce paramètre est activée si le signal d’entrée sur les entrées analogiques est inférieur à 50 % de la valeur basse pendant une durée définie au paramètre 6-00 Live Zero Timeout Time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Off</td></tr>
<tr><td>[1]</td><td>Freeze output</td></tr>
<tr><td>[2]</td><td>Stop</td></tr>
<tr><td>[3]</td><td>Jogging</td></tr>
<tr><td>[4]</td><td>Max. speed</td></tr>
</table>
</div>

## 4.8.3 6-1* Analog Input 53

Paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique 53 (borne 53).

#### 6-10 Terminal 53 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.07 V</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–10.00 V)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la tension (V) correspondant au paramètre 6-14 Terminal 53 Low Ref./Feedb. Value. Pour activer le paramètre 6-01 Live Zero Timeout Function, régler la valeur à >1 V.

#### 6-11 Terminal 53 High Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10.00 V</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–10.00 V)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la tension (V) correspondant à la valeur de référence haute (définie au paramètre 6-15 Terminal 53 High Ref./Feedb. Value).

#### 6-12 Terminal 53 Low Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4.00 mA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–20.00 mA)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de courant faible. Ce signal de référence correspond à la valeur de référence/retour basse définie au paramètre 6-14 Terminal 53 Low Ref./Feedb. Value. Pour activer le paramètre 6-01 Live Zero Timeout Function, régler la valeur à >2 mA.

<span id="page-103"></span>

#### 6-13 Terminal 53 High Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>20.00 mA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–20.00 mA)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de courant haut correspondant à la valeur de référence/signal de retour haut définie au paramètre 6-15 Terminal 53 High Ref./Feedb. Value.

#### 6-14 Terminal 53 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini du paramètre 6-10 Terminal 53 Low Voltage au paramètre 6-12 Terminal 53 Low Current.

#### 6-15 Terminal 53 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini du paramètre 6-11 Terminal 53 High Voltage au paramètre 6-13 Terminal 53 High Current.

#### 6-16 Terminal 53 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.01 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.01–10.00 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la constante de temps. Constante de temps du filtre passe-bas digital de 1er ordre pour la suppression du bruit électrique sur la borne 53. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

#### 6-19 Terminal 53 mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Voltage mode</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner si la borne 53 est utilisée pour l’entrée de courant ou de tension.

<span id="page-104"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>Current mode</td></tr>
<tr><td>[1]*</td><td>Voltage mode</td></tr>
</table>
</div>

## 4.8.4 6-2* Analog Input 54

Paramètres de configuration de la mise à l’échelle et des limites de l’entrée analogique 54 (borne 54).

#### 6-20 Terminal 54 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.07 V</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–10.00 V)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la tension (V) correspondant au paramètre 6-24 Terminal 54 Low Ref./Feedb. Value. Pour activer le paramètre 6-01 Live Zero Timeout Function, régler la valeur à >1 V.

#### 6-21 Terminal 54 High Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>10.00 V</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–10.00 V)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la tension (V) correspondant à la valeur de référence haute (définie au paramètre 6-25 Terminal 54 High Ref./Feedb. Value).

#### 6-22 Terminal 54 Low Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>4.00 mA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–20.00 mA)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de courant faible. Ce signal de référence correspond à la valeur de référence/retour basse définie au paramètre 6-24 Terminal 54 Low Ref./Feedb. Value. Pour activer le paramètre 6-01 Live Zero Timeout Function, régler la valeur à >2 mA.

#### 6-23 Terminal 54 High Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>20.00 mA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–20.00 mA)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de courant haut correspondant à la valeur de référence/signal de retour haut définie au paramètre 6-25 Terminal 54 High Ref./Feedb. Value.

#### 6-24 Terminal 54 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
</table>
</div>

<span id="page-105"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini du paramètre 6-20 Terminal 54 Low Voltage au paramètre 6-22 Terminal 54 Low Current.

#### 6-25 Terminal 54 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la valeur de référence ou de signal de retour correspondant à la tension ou au courant défini du paramètre 6-21 Terminal 53 High Voltage au paramètre 6-23 Terminal 53 High Current.

#### 6-26 Terminal 54 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.01 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.01–10.00 s)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la constante de temps de filtrage. Constante de temps du filtre passe-bas digital de 1er ordre pour la suppression du bruit électrique sur la borne 54. Une valeur élevée améliore l’atténuation mais accroît le retard via le filtre.

#### 6-29 Terminal 54 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] Voltage mode</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner si la borne 54 est utilisée pour l’entrée de courant ou de tension.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>Current mode</td></tr>
<tr><td>[1]*</td><td>Voltage mode</td></tr>
</table>
</div>

## 4.8.5 6-7* Analog/Digital Output 45

Paramètres de configuration de la mise à l’échelle et des limites de sortie analogique/digitale de la borne 45. Les sorties analogiques sont des sorties de courant : 0/4-20 mA. La résolution sur la sortie analogique est de 12 bits. Les bornes de sortie analogique peuvent être réglées en tant que sortie digitale.

#### 6-70 Terminal 45 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] 0-20 mA</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0105-16.png){width=703px}

<span id="page-106"></span>

Régler la borne 45 comme une sortie analogique ou digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>0-20 mA</td></tr>
<tr><td>[1]</td><td>4-20 mA</td></tr>
<tr><td>[2]</td><td>Digital Output</td></tr>
</table>
</div>

![](../_img/p0106-03.png){width=364px}

#### 6-71 Terminal 45 Analog Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No operation</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de la borne 45 comme sortie de courant analogique. Voir également le paramètre 6-70 Terminal 45 Mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td></tr>
<tr><td>[100]</td><td>Output frequency</td></tr>
<tr><td>[101]</td><td>Reference</td></tr>
<tr><td>[102]</td><td>Feedback</td></tr>
<tr><td>[103]</td><td>Motor Current</td></tr>
<tr><td>[106]</td><td>Power</td></tr>
<tr><td>[107]</td><td>Speed</td></tr>
<tr><td>[139]</td><td>Bus Control</td></tr>
<tr><td>[254]</td><td>DC Link Voltage</td></tr>
</table>
</div>

![](../_img/p0106-08.png){width=364px}

#### 6-72 Terminal 45 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No operation</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de la borne 45 comme sortie de courant digitale. Voir également le paramètre 6-70 Terminal 45 Mode. Voir le paramètre 5-40 Function Relay pour obtenir une description des options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td></tr>
<tr><td>[1]</td><td>Control ready</td></tr>
<tr><td>[2]</td><td>Drive ready</td></tr>
<tr><td>[3]</td><td>Drive ready/remote control</td></tr>
<tr><td>[4]</td><td>Standby/no warning</td></tr>
<tr><td>[5]</td><td>Drive running</td></tr>
<tr><td>[6]</td><td>Running/no warning</td></tr>
</table>
</div>

![](../_img/p0106-13.png){width=703px}

<span id="page-107"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[7]</td><td>Run in range/no warning</td></tr>
<tr><td>[8]</td><td>Run on ref/no warning</td></tr>
<tr><td>[9]</td><td>Alarm</td></tr>
<tr><td>[10]</td><td>Alarm or warning</td></tr>
<tr><td>[12]</td><td>Out of current range</td></tr>
<tr><td>[13]</td><td>Below current, low</td></tr>
<tr><td>[14]</td><td>Above current, high</td></tr>
<tr><td>[16]</td><td>Below speed, low</td></tr>
<tr><td>[17]</td><td>Above speed, high</td></tr>
<tr><td>[19]</td><td>Below feedback, low</td></tr>
<tr><td>[20]</td><td>Above feedback, high</td></tr>
<tr><td>[21]</td><td>Thermal warning</td></tr>
<tr><td>[22]</td><td>Ready, no thermal warning</td></tr>
<tr><td>[23]</td><td>Remote, ready, no thermal warning</td></tr>
<tr><td>[24]</td><td>Ready, voltage OK</td></tr>
<tr><td>[25]</td><td>Reverse</td></tr>
<tr><td>[26]</td><td>Bus OK</td></tr>
<tr><td>[35]</td><td>External interlock</td></tr>
<tr><td>[36]</td><td>Control word bit 11</td></tr>
<tr><td>[37]</td><td>Control word bit 12</td></tr>
<tr><td>[41]</td><td>Below reference, low</td></tr>
<tr><td>[42]</td><td>Above ref, high</td></tr>
<tr><td>[45]</td><td>Bus control</td></tr>
<tr><td>[60]</td><td>Comparator 0</td></tr>
<tr><td>[61]</td><td>Comparator 1</td></tr>
<tr><td>[62]</td><td>Comparator 2</td></tr>
<tr><td>[63]</td><td>Comparator 3</td></tr>
<tr><td>[64]</td><td>Comparator 4</td></tr>
<tr><td>[65]</td><td>Comparator 5</td></tr>
<tr><td>[70]</td><td>Logic rule 0</td></tr>
<tr><td>[71]</td><td>Logic rule 1</td></tr>
<tr><td>[72]</td><td>Logic rule 2</td></tr>
<tr><td>[73]</td><td>Logic rule 3</td></tr>
<tr><td>[74]</td><td>Logic rule 4</td></tr>
<tr><td>[75]</td><td>Logic rule 5</td></tr>
<tr><td>[80]</td><td>SL digital output A</td></tr>
<tr><td>[81]</td><td>SL digital output B</td></tr>
</table>
</div>

<span id="page-108"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[82]</td><td>SL digital output C</td></tr>
<tr><td>[83]</td><td>SL digital output D</td></tr>
<tr><td>[97]</td><td>Check valve monitor</td></tr>
<tr><td>[160]</td><td>No alarm</td></tr>
<tr><td>[161]</td><td>Running reverse</td></tr>
<tr><td>[165]</td><td>Local ref. active</td></tr>
<tr><td>[166]</td><td>Remote ref. active</td></tr>
<tr><td>[167]</td><td>Start command activ</td></tr>
<tr><td>[168]</td><td>Drive in hand mode</td></tr>
<tr><td>[169]</td><td>Drive in auto mode</td></tr>
<tr><td>[188]</td><td>AHF capacitor connect</td></tr>
<tr><td>[190]</td><td>No-flow</td></tr>
<tr><td>[191]</td><td>Dry pump</td></tr>
<tr><td>[192]</td><td>End of curve</td></tr>
<tr><td>[193]</td><td>Sleep mode</td></tr>
<tr><td>[194]</td><td>Broken belt function</td></tr>
<tr><td>[196]</td><td>Fire mode</td></tr>
<tr><td>[198]</td><td>Drive bypass</td></tr>
</table>
</div>

#### 6-73 Terminal 45 Output Min Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–200.00%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur minimale de sortie (0 ou 4 mA) du signal analogique à la borne 45. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière des variables sélectionnées dans le paramètre 6-71 Terminal 45 Analog Output.

#### 6-74 Terminal 45 Output Max Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100.00%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–200.00%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur maximale de sortie (20 mA) du signal analogique à la borne 45. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière des variables sélectionnées dans le paramètre 6-71 Terminal 45 Analog Output.

#### 6-76 Terminal 45 Output Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–16384)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-109"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau de la sortie analogique si contrôlée par le bus.

## 4.8.6 6-9* Analog/Digital Output 42

Paramètres de configuration des limites pour la sortie analogique/digitale à la borne 42. Les sorties analogiques sont des sorties de courant : 0/4-20 mA. La résolution sur les sorties analogiques est de 12 bits. Les bornes de sortie analogique peuvent être réglées en tant que sortie digitale.

#### 6-90 Terminal 42 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] 0-20 mA</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

![](../_img/p0109-07.png){width=366px}

Régler la borne 45 comme une sortie analogique ou digitale.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>0-20 mA</td></tr>
<tr><td>[1]</td><td>4-20 mA</td></tr>
<tr><td>[2]</td><td>Digital output</td></tr>
</table>
</div>

![](../_img/p0109-10.png){width=364px}

#### 6-91 Terminal 42 Analog Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No operation</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de la borne 42 comme sortie de courant analogique. Voir également le paramètre 6-90 Terminal 42 Mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td></tr>
<tr><td>[100]</td><td>Output frequency</td></tr>
<tr><td>[101]</td><td>Reference</td></tr>
<tr><td>[102]</td><td>Feedback</td></tr>
<tr><td>[103]</td><td>Motor Current</td></tr>
<tr><td>[106]</td><td>Power</td></tr>
<tr><td>[107]</td><td>Speed</td></tr>
<tr><td>[139]</td><td>Bus control</td></tr>
<tr><td>[184]</td><td>Mirror AI53 mA</td></tr>
<tr><td>[185]</td><td>Mirror AI54 mA</td></tr>
<tr><td>[254]</td><td>DC link voltage</td></tr>
</table>
</div>

<span id="page-110"></span>

#### 6-92 Terminal 42 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No operation</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la fonction de la borne 42 comme sortie de courant digitale. Voir également le paramètre 6-90 Terminal 42 Mode. Voir le paramètre 5-40 Function Relay pour obtenir une description des options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td></tr>
<tr><td>[1]</td><td>Control ready</td></tr>
<tr><td>[2]</td><td>Drive ready</td></tr>
<tr><td>[3]</td><td>Drive ready/remote control</td></tr>
<tr><td>[4]</td><td>Standby/no warning</td></tr>
<tr><td>[5]</td><td>Drive running</td></tr>
<tr><td>[6]</td><td>Running/no warning</td></tr>
<tr><td>[7]</td><td>Run in range/no warning</td></tr>
<tr><td>[8]</td><td>Run on ref/no warning</td></tr>
<tr><td>[9]</td><td>Alarm</td></tr>
<tr><td>[10]</td><td>Alarm or warning</td></tr>
<tr><td>[12]</td><td>Out of current range</td></tr>
<tr><td>[13]</td><td>Below current, low</td></tr>
<tr><td>[14]</td><td>Above current, high</td></tr>
<tr><td>[16]</td><td>Below speed, low</td></tr>
<tr><td>[17]</td><td>Above speed, high</td></tr>
<tr><td>[19]</td><td>Below feedback, low</td></tr>
<tr><td>[20]</td><td>Above feedback, high</td></tr>
<tr><td>[21]</td><td>Thermal warning</td></tr>
<tr><td>[22]</td><td>Ready, no thermal warning</td></tr>
<tr><td>[23]</td><td>Remote, ready, no thermal warning</td></tr>
<tr><td>[24]</td><td>Ready, voltage OK</td></tr>
<tr><td>[25]</td><td>Reverse</td></tr>
<tr><td>[26]</td><td>Bus OK</td></tr>
<tr><td>[35]</td><td>External interlock</td></tr>
<tr><td>[36]</td><td>Control word bit 11</td></tr>
<tr><td>[37]</td><td>Control word bit 12</td></tr>
<tr><td>[41]</td><td>Below reference, low</td></tr>
<tr><td>[42]</td><td>Above ref, high</td></tr>
<tr><td>[45]</td><td>Bus control</td></tr>
</table>
</div>

![](../_img/p0110-05.png){width=703px}

<span id="page-111"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th></th></tr>
<tr><td>[60]</td><td>Comparator 0</td><td></td></tr>
<tr><td>[61]</td><td>Comparator 1</td><td></td></tr>
<tr><td>[62]</td><td>Comparator 2</td><td></td></tr>
<tr><td>[63]</td><td>Comparator 3</td><td></td></tr>
<tr><td>[64]</td><td>Comparator 4</td><td></td></tr>
<tr><td>[65]</td><td>Comparator 5</td><td></td></tr>
<tr><td>[70]</td><td>Logic rule 0</td><td></td></tr>
<tr><td>[71]</td><td>Logic rule 1</td><td></td></tr>
<tr><td>[72]</td><td>Logic rule 2</td><td></td></tr>
<tr><td>[73]</td><td>Logic rule 3</td><td></td></tr>
<tr><td>[74]</td><td>Logic rule 4</td><td></td></tr>
<tr><td>[75]</td><td>Logic rule 5</td><td></td></tr>
<tr><td>[80]</td><td>SL digital output A</td><td></td></tr>
<tr><td>[81]</td><td>SL digital output B</td><td></td></tr>
<tr><td>[82]</td><td>SL digital output C</td><td></td></tr>
<tr><td>[83]</td><td>SL digital output D</td><td></td></tr>
<tr><td>[97]</td><td>Check valve monitor</td><td></td></tr>
<tr><td>[160]</td><td>No alarm</td><td></td></tr>
<tr><td>[161]</td><td>Running reverse</td><td></td></tr>
<tr><td>[165]</td><td>Local ref. active</td><td></td></tr>
<tr><td>[166]</td><td>Remote ref. active</td><td></td></tr>
<tr><td>[167]</td><td>Start command activ</td><td></td></tr>
<tr><td>[168]</td><td>Drive in hand mode</td><td></td></tr>
<tr><td>[169]</td><td>Drive in auto mode</td><td></td></tr>
<tr><td>[188]</td><td>AHF capacitor connect</td><td></td></tr>
<tr><td>[190]</td><td>No-flow</td><td></td></tr>
<tr><td>[191]</td><td>Dry pump</td><td></td></tr>
<tr><td>[192]</td><td>End of curve</td><td></td></tr>
<tr><td>[193]</td><td>Sleep mode</td><td></td></tr>
<tr><td>[194]</td><td>Broken belt function</td><td></td></tr>
<tr><td>[196]</td><td>Fire mode</td><td></td></tr>
<tr><td>[198]</td><td>Drive bypass</td><td></td></tr>
<tr><td><strong>6-93 Terminal 42 Output Min Scale</strong></td><td></td><td></td></tr>
<tr><td><strong>Valeur par défaut :</strong> 0.00%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–200.00%)</td></tr>
<tr><td><strong>Process :</strong> Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
</table>
</div>

<span id="page-112"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur minimale de sortie (0 ou 4 mA) du signal analogique à la borne 42. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière des variables sélectionnées dans le paramètre 6-91 Terminal 42 Analog Output.

#### 6-94 Terminal 42 Output Max Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>100.00%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–200.00%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Mettre à l’échelle la valeur maximale de sortie (20 mA) du signal analogique à la borne 42. Régler la valeur de façon à ce qu’elle corresponde au pourcentage de la plage entière des variables sélectionnées dans le paramètre 6-91 Terminal 42 Analog Output.

#### 6-96 Terminal 42 Output Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–16384)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Maintient le niveau de la sortie analogique si contrôlée par le bus.

#### 6-98 Drive Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–0)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>
