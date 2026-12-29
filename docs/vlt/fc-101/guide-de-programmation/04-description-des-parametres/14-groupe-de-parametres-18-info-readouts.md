# 4.14 Groupe de paramètres 18- Info & Readouts

## 4.14.1 18-1* Fire Mode Log

Afficher les 10 derniers défauts max., supprimés en mode incendie, [0] correspondant aux dernières données enregistrées et [9] aux plus anciennes. Codes d’erreur, val. et horodatage visualisables pour toutes les données enregistrées.

#### 18-10 FireMode Log:Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–255), tableau [10]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher l’événement du mode incendie.

## 4.14.2 18-5* Ref. & Feedb.

Par. de rapport de l’entrée de réf. et de signal de retour.

#### 18-50 Sensorless Readout [unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000 SensorlessUnit</td><td><strong>Type de paramètre :</strong></td><td>Plage (-999999.999–999999.999 SensorlessUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Afficher la pression ou le débit découlant des calculs sans capteur. Cette valeur ne sert pas pour le contrôle. Elle n’est actualisée que si les données sans capteur prennent en charge le débit et la pression.

## 4.14.3 18-8* Compatibility

#### 18-87 Inv. Max. Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 A</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–9999.99 A)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher courant max. de l’onduleur. Les données sont utilisées pour calculer la protection du variateur, etc.

#### 18-88 Motor Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.00 A</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–9999.99 A)</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher le courant moteur mesuré comme valeur moyenne Irms.

<span id="page-172"></span>

## 4.14.4 18-9* PID Readouts

#### 18-90 Process PID Error

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200.0–200.0%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur d’erreur dans le régulateur PID Process.

#### 18-91 Process PID Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200.0–200.0%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur de sortie brute du régulateur PID Process.

#### 18-92 Process PID Clamped Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200.0–200.0%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur de sortie du régulateur PID Process après avoir atteint une limite de bride.

#### 18-93 Process PID Gain Scaled Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (-200.0–200.0%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur de sortie du régulateur PID Process après avoir atteint une limite de bride et après avoir mis la valeur résultante à l’échelle en tenant compte du gain.
