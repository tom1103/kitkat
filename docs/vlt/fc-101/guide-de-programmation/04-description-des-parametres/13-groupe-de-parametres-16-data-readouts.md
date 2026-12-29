# 4.13 Groupe de paramètres 16- Data Readouts

## 4.13.1 16-0* General Status

Paramètres de lecture de l’état général, p. ex. référence calculée, mot de contrôle actif et états.

#### 16-00 Control Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le mot de contrôle transmis par le variateur via le port de communication série en code hexadécimal. **Tableau 14: Mot de contrôle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit=0</strong></th><th><strong>Bit=1</strong></th></tr>
<tr><td>00</td><td>Option de référence prédéfinie LSB</td><td>–</td></tr>
<tr><td>01</td><td>Option de référence prédéfinie, 2e bit des références prédéfinies</td><td>–</td></tr>
<tr><td>02</td><td>DC brake</td><td>Ramp</td></tr>
<tr><td>03</td><td>Coasting</td><td>Enable</td></tr>
<tr><td>04</td><td>Quick stop</td><td>Ramp</td></tr>
<tr><td>05</td><td>Freeze output</td><td>Ramp</td></tr>
<tr><td>06</td><td>Ramp stop</td><td>Start</td></tr>
<tr><td>07</td><td>No function</td><td>Reset</td></tr>
<tr><td>08</td><td>No function</td><td>Jog</td></tr>
<tr><td>09</td><td>Ramp 1</td><td>Ramp 2</td></tr>
<tr><td>10</td><td>Data not valid</td><td>Valid</td></tr>
<tr><td>11</td><td>Relay_A not active</td><td>Relay_A active</td></tr>
<tr><td>12</td><td>Relay_B not active</td><td>Relay_B active</td></tr>
<tr><td>13</td><td>Sélection du process lsb</td><td>–</td></tr>
</table>
</div>

<span id="page-160"></span>

**Tableau 14: Mot de contrôle - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit=0</strong></th><th><strong>Bit=1</strong></th></tr>
<tr><td>14</td><td>No function</td><td>No function</td></tr>
<tr><td>15</td><td>No function</td><td>Reversing</td></tr>
</table>
</div>

#### 16-01 Reference [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000 ReferenceFeedbackUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur de référence actuelle appliquée sur une base impulsionnelle ou analogique dans l’unité résultant du choix de configuration au paramètre 1-00 Configuration Mode (Hz).

#### 16-02 Reference [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200.0–200.0%)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la référence totale. La référence totale est la somme des références digitales, analogiques, prédéfinies, bus et gel.

#### 16-03 Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le mot d’état envoyé par le variateur via la communication série en code hexadécimal.

**Tableau 15: Mot de contrôle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit=0</strong></th><th><strong>Bit=1</strong></th></tr>
<tr><td>00</td><td>Control not ready</td><td>Ready</td></tr>
<tr><td>01</td><td>VLT not ready</td><td>Ready</td></tr>
<tr><td>02</td><td>Coasting</td><td>Enable</td></tr>
<tr><td>03</td><td>No fault</td><td>Trip</td></tr>
<tr><td>04</td><td>No warning</td><td>Warning</td></tr>
<tr><td>05</td><td>Reserved</td><td>–</td></tr>
<tr><td>06</td><td>No trip lock</td><td>Trip lock</td></tr>
<tr><td>07</td><td>No warning</td><td>Warning</td></tr>
<tr><td>08</td><td>Speed ≠ ref.</td><td>Speed = ref.</td></tr>
<tr><td>09</td><td>Local control</td><td>Bus control</td></tr>
<tr><td>10</td><td>Out of range</td><td>Frequency OK</td></tr>
</table>
</div>

<span id="page-161"></span>

**Tableau 15: Mot de contrôle - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit=0</strong></th><th><strong>Bit=1</strong></th></tr>
<tr><td>11</td><td>Not running</td><td>Running</td></tr>
<tr><td>12</td><td>No function</td><td>No function</td></tr>
<tr><td>13</td><td>Voltage OK</td><td>Above limit</td></tr>
<tr><td>14</td><td>Current OK</td><td>Above limit</td></tr>
<tr><td>15</td><td>Thermal-level OK</td><td>Above limit</td></tr>
</table>
</div>

#### 16-05 Main Actual Value [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200.00–200.00%)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur réelle principale envoyée par le variateur via le bus.

#### 16-09 Custom Readout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 CustomReadoutUnit</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–9999.00 CustomReadoutUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher lectures définies par l’utilis. au paramètre 0-30 Custom Readout Unit, au paramètre 0-31 Custom Readout Min Value, et au paramètre 0-32 Custom Readout Max Value.

## 4.13.2 16-1* Motor Status

Paramètres de lecture des valeurs de l’état du moteur.

#### 16-10 Power [kW]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000 kW</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–1000.000 kW)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la puissance réelle du moteur en kW. La valeur affichée est calculée d’après la tension et le courant réels du bus CC.

#### 16-11 Power [hp]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000 hp</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–1000.000 hp)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la puissance réelle du moteur en HP. La valeur affichée est calculée d’après la tension et le courant réels du bus CC.

<span id="page-162"></span>

#### 16-12 Motor Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 V</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535 V)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la tension du moteur, une valeur calculée utilisée pour contrôler le moteur.

#### 16-13 Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–6553.5 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur de fréquence réelle du moteur.

#### 16-14 Motor Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 A</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–655.35 A)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le courant du moteur mesuré comme valeur moyenne IRMS.

**REMARQUE**

La valeur maximale affichée est de 655,35 A. Si le courant réel du moteur dépasse 655,35 A, les données peuvent être consultées au paramètre 18-88 Motor Current.

#### 16-15 Frequency [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–6553.5%)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la fréquence réelle du moteur en % du paramètre 4-14 Motor Speed High Limit.

#### 16-16 Torque [Nm]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Nm</td><td><strong>Type de paramètre :</strong></td><td>Plage (-30000.0–30000.0 Nm)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher la valeur du couple appliqué à l’arbre moteur. Certains moteurs fournissent un couple supérieur à 160 %. Par conséquent, les valeurs min. et max. dépendent du courant minimal/maximal du moteur ainsi que du moteur utilisé.

<span id="page-163"></span>

#### 16-17 Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 tr/min</td><td><strong>Type de paramètre :</strong></td><td>Plage (-30000–30000 RPM)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher la vitesse réelle du moteur en tr/min. La vitesse de l’arbre moteur en tr/min est estimée dans les modes de contrôle de process en boucle ouverte ou boucle fermée, et est mesurée dans les modes de vitesse en boucle fermée.

#### 16-18 Motor Thermal

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–100%)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la température du moteur calculée sous forme de pourcentage de la valeur maximale autorisée. À 100 %, un arrêt se produit si l’option est sélectionnée au paramètre 1-90 Motor Thermal Protection. Le calcul s’appuie sur la fonction ETR définie au paramètre 1-90 Motor Thermal Protection.

#### 16-22 Torque [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200–200%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher le couple en % du couple nominal, appliqué à l’arbre moteur.

#### 16-26 Power Filtered [kW]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000 kW</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–1000.000 kW)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Puissance consommée du moteur. Valeur affichée calculée sur la base de la tens° et du courant moteur réels. La valeur est filtrée. Quelques secondes peuvent donc s’écouler entre une modification de valeur d’entrée et la modification de la valeur de lecture de données.

#### 16-27 Power Filtered [hp]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000 hp</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.000–1000.000 hp)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Puissance moteur en HP. La valeur affichée est calculée sur la base de la tension et du courant moteur réels. La valeur est filtrée. Quelques secondes peuvent donc s’écouler entre une modification de valeur d’entrée et la modification de la valeur de lecture de données.

<span id="page-164"></span>

## 4.13.3 16-3* Drive Status

Paramètres de rapport de l’état du variateur.

#### 16-30 DC Link Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 V</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–65535 V)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la tension du bus CC dans le variateur.

#### 16-34 Heat Sink Temp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0 °C</td><td><strong>Type de paramètre :</strong></td><td>Plage (-128–127 °C)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la température du radiateur du variateur.

#### 16-35 Inverter Thermal

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–255%)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le pourcentage de charge thermique du variateur.

#### 16-36 Inv. Nom. Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 A</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–655.35 A)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher courant nominal onduleur. Les données sont utilisées pour la protection du moteur contre la surcharge, etc.

#### 16-37 Inv. Max. Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 A</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–655.35 A)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher courant max. de l’onduleur. Les données sont utilisées pour calculer la protection du variateur, etc.

**REMARQUE**

La valeur maximale affichée est 655,35 A. Si le courant maximal réel de l’onduleur du variateur dépasse 655,35 A, les données peuvent être consultées au paramètre 18-87 Inv. Max. Current.

<span id="page-165"></span>

#### 16-38 SL Controller State

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–20)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher l’état réel du contrôleur logique avancé (SLC).

## 4.13.4 16-5* Ref. & Feedb.

Par. de rapport de l’entrée de réf. et de signal de retour.

#### 16-50 External Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200.0–200.0%)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la référence totale, c.-à-d. la somme des références digitales, analogiques, prédéfinies, bus et gel.

#### 16-52 Feedback [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000 ProcessCtrlUnit</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000 ProcessCtrlUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le retour résultant de la sélection de la mise à l’échelle au paramètre 3-02 Minimum Reference et au paramètre 3-03 Maximum Reference.

#### 16-54 Feedback 1 [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000 ProcessCtrlUnit</td><td><strong>Type de paramètre :</strong></td><td>Plage (-999999.999–999999.999 ProcessCtrlUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur de retour 1 résultant de la sélection de la mise à l’échelle au paramètre 3-02 Minimum Reference et au paramètre 3-03 Maximum Reference, et de la sélection de l’unité au paramètre 20-12 Reference/Feedback Unit.

#### 16-55 Feedback 2 [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000 ProcessCtrlUnit</td><td><strong>Type de paramètre :</strong></td><td>Plage (-999999.999–999999.999 ProcessCtrlUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-166"></span>

Afficher la valeur de retour 2 résultant de la sélection de la mise à l’échelle au paramètre 3-02 Minimum Reference et au paramètre 3-03 Maximum Reference, et de la sélection de l’unité au paramètre 20-12 Reference/Feedback Unit.

#### 16-56 Feedback 3 [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000 ProcessCtrlUnit</td><td><strong>Type de paramètre :</strong></td><td>Plage (-999999.999–999999.999 ProcessCtrlUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher la valeur de retour 3 résultant de la sélection de la mise à l’échelle au paramètre 3-02 Minimum Reference et au paramètre 3-03 Maximum Reference, et de la sélection de l’unité au paramètre 20-12 Reference/Feedback Unit.

## 4.13.5 16-6* Inputs & Outputs

Paramètres de rapport des ports d’E/S digitales et analogiques.

#### 16-60 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4095)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher l’état réel des entrées digitales.

**Tableau 16: Définitions des bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Définition</strong></th></tr>
<tr><td>Bit 0</td><td>Inutilisé</td></tr>
<tr><td>Bit 1</td><td>Inutilisé</td></tr>
<tr><td>Bit 2</td><td>Borne d’entrée digitale 29</td></tr>
<tr><td>Bit 3</td><td>Borne d’entrée digitale 27</td></tr>
<tr><td>Bit 4</td><td>Borne d’entrée digitale 19</td></tr>
<tr><td>Bit 5</td><td>Borne d’entrée digitale 18</td></tr>
<tr><td>Bit 6–15</td><td>Inutilisé</td></tr>
</table>
</div>

#### 16-61 Terminal 53 Setting

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Current mode</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le réglage de la borne d’entrée 53.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Current mode</td></tr>
<tr><td>[1]</td><td>Voltage mode</td></tr>
</table>
</div>

<span id="page-167"></span>

#### 16-62 Analog Input 53

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–20.00)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur réelle sur l’entrée 53.

#### 16-63 Terminal 54 Setting

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Current mode</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le réglage de la borne d’entrée 54.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>Current mode</td></tr>
<tr><td>[1]</td><td>Voltage mode</td></tr>
</table>
</div>

#### 16-64 Analog Input 54

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>1,00</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–20.00)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur réelle sur l’entrée 54.

#### 16-65 Analog Output 42 [mA]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 mA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–20.00 mA)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur réelle en mA sur la sortie 42. La valeur affichée reflète la sélection du paramètre 6-90 Terminal 42 Mode et du paramètre 6-91 Terminal 42 Analog Output.

#### 16-66 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–15)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur binaire de toutes les sorties digitales.

<span id="page-168"></span>

**Tableau 17: Définitions des bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Définition</strong></th></tr>
<tr><td>Bit 0</td><td>Sortie digitale borne 27</td></tr>
<tr><td>Bit 1</td><td>Sortie digitale borne 29</td></tr>
<tr><td>Bit 2</td><td>Sortie digitale borne 42</td></tr>
<tr><td>Bit 3</td><td>Sortie digitale borne 45</td></tr>
<tr><td>Bit 4–15</td><td>Inutilisé</td></tr>
</table>
</div>

#### 16-67 Pulse Input 29 [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–130000)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>False</td></tr>
</table>
</div>

Afficher la val. réelle de fréq. appliquée à borne 29 comme entrée impulsions.

#### 16-71 Relay Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0-31)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher l’état des sorties relais.

**Tableau 18: Définitions des bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Définition</strong></th></tr>
<tr><td>Bit 0–2</td><td>Inutilisé</td></tr>
<tr><td>Bit 3</td><td>Relais 02</td></tr>
<tr><td>Bit 4</td><td>Relais 01</td></tr>
<tr><td>Bit 5–15</td><td>Inutilisé</td></tr>
</table>
</div>

#### 16-72 Counter A

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768–32767)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur actuelle du compteur A. Les compteurs sont utiles en tant qu’opérandes comparateurs, voir le paramètre 13-10 Comparator Operand. La valeur peut être réinitialisée ou modifiée via les entrées digitales (groupe de paramètres 5-1* Digital Inputs) ou via une action SLC (paramètre 13-52 SL Controller Action).

#### 16-73 Counter B

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768–32767)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-169"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur actuelle du compteur B. Les compteurs sont utiles en tant qu’opérandes comparateurs, voir le paramètre 13-10 Comparator Operand. La valeur peut être réinitialisée ou modifiée via les entrées digitales (groupe de paramètres 5-1* Digital Inputs) ou via une action SLC (paramètre 13-52 SL Controller Action).

#### 16-79 Analog Output 45 [mA]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 mA</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–20.00 mA)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la valeur réelle en mA sur la sortie 45. La valeur affichée reflète la sélection du paramètre 6-70 Terminal 45 Mode et du paramètre 6-71 Terminal 45 Analog Output.

## 4.13.6 16-8* Fieldbus & FC Port

Paramètres de rapport des références bus et des mots de contrôle.

#### 16-86 FC Port REF 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (-32768–32767)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher la dernière référence reçue du port FC.

## 4.13.7 16-9* Diagnosis Readouts

#### 16-90 Alarm Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le mot d’alarme transmis via le port de communication série en code hexadécimal.

#### 16-91 Alarm Word 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le mot d’alarme 2 transmis via le port de communication série en code hexadécimal.

#### 16-92 Warning Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
</table>
</div>

<span id="page-170"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le mot d’avertissement transmis via le port de communication série en code hexadécimal.

#### 16-93 Warning Word 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le mot d’avertissement 2 transmis via le port de communication série en code hexadécimal.

#### 16-94 Ext. Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le mot d’état élargi transmis via le port de communication série en code hexadécimal.

#### 16-95 Ext. Status Word 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le mot d’état élargi 2 transmis via le port de communication série en code hexadécimal.

#### 16-97 Alarm Word 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le mot d’alarme 3 transmis via le port de communication série en code hexadécimal.

#### 16-98 Warning Word 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–4294967295)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le mot d’avertissement 3 transmis via le port de communication série en code hexadécimal.

<span id="page-171"></span>
