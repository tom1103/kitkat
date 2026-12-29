# 4.15 Groupe de paramètres 20- Drive Closed Loop

## 4.15.1 Présentation du groupe de paramètres 20- Drive Closed Loop

Ce groupe de paramètres permet de configurer le régulateur PI en boucle fermée qui contrôle la fréquence de sortie du variateur.

## 4.15.2 20-0* Feedback

Ce groupe de paramètres permet de configurer le signal de retour du régulateur PI en boucle fermée du variateur.

#### 20-00 Feedback 1 Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No function</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-173"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre définit l’entrée à utiliser comme source du signal de retour.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No function</td></tr>
<tr><td>[1]</td><td>Analog input 53</td></tr>
<tr><td>[2]</td><td>Analog input 54</td></tr>
<tr><td>[3]</td><td>Pulse input 29</td></tr>
<tr><td>[100]</td><td>Bus feedback 1</td></tr>
<tr><td>[101]</td><td>Bus feedback 2</td></tr>
<tr><td>[104]</td><td>Sensorless Flow</td></tr>
<tr><td>[105]</td><td>Sensorless Pressure</td></tr>
</table>
</div>

![](../_img/p0173-05.png){width=364px}

**20-01 Feedback 1 Conversion**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Linear</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Ce paramètre permet d’appliquer une fonction de conversion à Retour 1. Sélectionner [0] Linear pour laisser le signal de retour inchangé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linear</td><td>[0] Linear n’a pas d’effet sur le signal de retour.</td></tr>
<tr><td>[1]</td><td>Square root</td><td>[1] Square root est généralement utilisée lorsqu’un capteur de pression fournit un signal de retour de débit.</td></tr>
</table>
</div>

#### 20-03 Feedback 2 Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] No function</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Le signal de retour réel est composé de trois signaux d’entrée différents max. Sélectionner l’entrée du variateur à traiter comme la source du deuxième de ces signaux. Les autres signaux d’entrée sont définis au paramètre 20-00 Feedback 1 Source et au paramètre 20-06 Feedback 3 Source.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No function</td></tr>
<tr><td>[1]</td><td>Analog input 53</td></tr>
<tr><td>[2]</td><td>Analog input 54</td></tr>
<tr><td>[3]</td><td>Pulse input 29</td></tr>
</table>
</div>

![](../_img/p0173-14.png){width=703px}

<span id="page-174"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[100]</td><td>Bus feedback 1</td></tr>
<tr><td>[101]</td><td>Bus feedback 2</td></tr>
</table>
</div>

#### 20-04 Feedback 2 Conversion

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Linear</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Ce paramètre permet d’appliquer une fonction de conversion au retour 2. Sélectionner [0] Linear pour laisser le signal de retour inchangé.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linear</td><td>[0] Linear n’a pas d’effet sur le signal de retour.</td></tr>
<tr><td>[1]</td><td>Square root</td><td>[1] Square root est généralement utilisée lorsqu’un capteur de pression fournit un signal de retour de débit.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>20-06 Feedback 3 Source</strong></th><th></th><th></th></tr>
<tr><td><strong>Valeur par défaut :</strong> [0] No function</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong> Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong> Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Le signal de retour réel est composé de trois signaux d’entrée différents max. Sélectionner l’entrée du variateur à traiter comme la source du deuxième de ces signaux. Les autres signaux d’entrée sont définis au paramètre 20-00 Feedback 1 Source et au paramètre 20-03 Feedback 2 Source.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]*</td><td>No function</td></tr>
<tr><td>[1]</td><td>Analog input 53</td></tr>
<tr><td>[2]</td><td>Analog input 54</td></tr>
<tr><td>[3]</td><td>Pulse input 29</td></tr>
<tr><td>[100]</td><td>Bus feedback 1</td></tr>
<tr><td>[101]</td><td>Bus feedback 2</td></tr>
</table>
</div>

![](../_img/p0174-09.png){width=364px}

#### 20-07 Feedback 3 Conversion

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Linear</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Faux</td></tr>
</table>
</div>

Ce paramètre permet d’appliquer une fonction de conversion au retour 3. Sélectionner Linéaire pour laisser le retour inchangé.

<span id="page-175"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linear</td><td>[0] Linear n’a pas d’effet sur le signal de retour.</td></tr>
<tr><td>[1]</td><td>Square root</td><td>[1] Square root est généralement utilisée lorsqu’un capteur de pression fournit un signal de retour de débit.</td></tr>
</table>
</div>

#### 20-12 Reference/Feedback Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’unité à utiliser dans les références et retours en boucle fermée.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>None</td></tr>
<tr><td>[20]</td><td>l/s</td></tr>
<tr><td>[23]</td><td>m3/s</td></tr>
<tr><td>[24]</td><td>m3/min</td></tr>
<tr><td>[25]</td><td>m3/h</td></tr>
<tr><td>[71]</td><td>bar</td></tr>
<tr><td>[73]</td><td>kPa</td></tr>
<tr><td>[74]</td><td>m Wg</td></tr>
<tr><td>[75]</td><td>mm Hg</td></tr>
<tr><td>[120]</td><td>GPM</td></tr>
<tr><td>[121]</td><td>gal/s</td></tr>
<tr><td>[122]</td><td>gal/min</td></tr>
<tr><td>[123]</td><td>gal/h</td></tr>
<tr><td>[124]</td><td>CFM</td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td></tr>
<tr><td>[170]</td><td>psi</td></tr>
<tr><td>[171]</td><td>lb/in2</td></tr>
<tr><td>[172]</td><td>in WG</td></tr>
<tr><td>[173]</td><td>ft WG</td></tr>
<tr><td>[174]</td><td>in Hg</td></tr>
</table>
</div>

## 4.15.3 20-2* Feedback/Setpoint

Groupe de paramètres de fonction de retour et consignes. Sélection des retour et consigne utilisés. La consigne et le signal de retour peuvent constituer une paire fixe ou être sélectionnés séparément en fonction de comparaisons logiques.

<span id="page-176"></span>

##### 20-20 Feedback Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[3] Minimum</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner la manière de calculer le retour. Le retour peut être une source de retour simple ou une combinaison de plusieurs retours.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>Sum</td></tr>
<tr><td>[1]</td><td>Difference</td></tr>
<tr><td>[2]</td><td>Average</td></tr>
<tr><td>[3]*</td><td>Minimum</td></tr>
<tr><td>[4]</td><td>Maximum</td></tr>
</table>
</div>

##### 20-21 Setpoint 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.000 ProcessCtrlUnit</td><td><strong>Type de paramètre :</strong></td><td>Plage (-4999.000–4999.000 ProcessCtrlUnit)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-3</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Int32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Consigne 1 est utilisée en boucle fermée comme réf. de comparaison des val. de retour. La consigne peut être compensée par des références digitales, analogiques ou de bus.

## 4.15.4 20-6* Sensorless

Paramètres en l’absence de capteur. Voir également le paramètre 16-26 Power Filtered [kW], le paramètre 16-27 Power Filtered [hp], le paramètre 18-50 Sensorless Readout [unit], et le paramètre 20-00 Feedback 1 Source.

##### 20-60 Sensorless Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>Dépend de la taille</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Sélectionner l’unité à utiliser avec le paramètre 18-50 Sensorless Readout [unit].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[0]</td><td>None</td></tr>
<tr><td>[20]</td><td>l/s</td></tr>
<tr><td>[23]</td><td>m3/s</td></tr>
<tr><td>[24]</td><td>m3/min</td></tr>
<tr><td>[25]</td><td>m3/h</td></tr>
<tr><td>[71]</td><td>bar</td></tr>
</table>
</div>

<span id="page-177"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th></tr>
<tr><td>[73]</td><td>kPa</td></tr>
<tr><td>[74]</td><td>m Wg</td></tr>
<tr><td>[75]</td><td>mm Hg</td></tr>
<tr><td>[120]</td><td>GPM</td></tr>
<tr><td>[121]</td><td>gal/s</td></tr>
<tr><td>[122]</td><td>gal/min</td></tr>
<tr><td>[123]</td><td>gal/h</td></tr>
<tr><td>[124]</td><td>CFM</td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td></tr>
<tr><td>[170]</td><td>psi</td></tr>
<tr><td>[171]</td><td>lb/in2</td></tr>
<tr><td>[172]</td><td>in WG</td></tr>
<tr><td>[173]</td><td>ft WG</td></tr>
<tr><td>[174]</td><td>in Hg</td></tr>
</table>
</div>

##### 20-69 Sensorless Information

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–25), tableau [8]</td></tr>
<tr><td><strong>Process :</strong></td><td>1 process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>VisStr</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Afficher les infos concernant les données sans capteur.

## 4.15.5 20-8* PI Basic Settings

Paramètres de configuration des fonctions de base du régulateur PI intégré.

##### 20-81 PI Normal/Inverse Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[0] Normal</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td>Régler le contrôle de process pour qu’il augmente la fréquence de sortie lorsque l’erreur de process est positive.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>Réduire la fréquence de sortie lorsque l’erreur de process est positive.</td></tr>
</table>
</div>

<span id="page-178"></span>

##### 20-83 PI Start Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.0 Hz</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.0–200.0 Hz)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-1</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la vitesse du moteur à atteindre comme signal de démarrage du régulateur PI. Après la mise sous tension, le variateur fonctionne en contrôle de vitesse en boucle ouverte. Lorsque la vitesse de démarrage du régulateur process PID est atteinte, le variateur commute sur régulateur PID.

##### 20-84 On Reference Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>5%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–200%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir la largeur de bande On Reference. Lorsque l’erreur PI (différence entre la référence et le retour) est supérieure à la valeur définie pour ce paramètre, le bit d’état On Reference est haut (1).

## 4.15.6 20-9* PI Controller

Par. de configuration du régulateur PI de process.

##### 20-91 PI Anti Windup

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>[1] On</td><td><strong>Type de paramètre :</strong></td><td>Option</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>–</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint8</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Continue à réguler une erreur même si la fréquence de sortie ne peut pas être augmentée ou réduite.</td></tr>
<tr><td>[1]*</td><td>On</td><td>Stopper la régulation d’une erreur lorsque la fréquence de sortie ne peut plus être ajustée.</td></tr>
</table>
</div>

##### 20-93 PI Proportional Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0.50</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.00–10.00)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le gain proportionnel du régulateur de process. Une régulation rapide est obtenue à une amplification élevée. Cependant un gain trop important peut affecter la régularité du process.

##### 20-94 PI Integral Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>20.00 s</td><td><strong>Type de paramètre :</strong></td><td>Plage (0.10–9999.00 s)</td></tr>
</table>
</div>

<span id="page-179"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>-2</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint32</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le temps d’intégration du régulateur de process. Un temps d’intégration de courte durée se traduit par une régulation rapide, mais si cette durée est trop courte, le process devient instable. Un temps d’intégration trop long désactive l’action intégrale.

##### 20-97 PI Feed Forward Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Valeur par défaut :</strong></td><td>0%</td><td><strong>Type de paramètre :</strong></td><td>Plage (0–400%)</td></tr>
<tr><td><strong>Process :</strong></td><td>Tous les process</td><td><strong>Indice de conversion :</strong></td><td>0</td></tr>
<tr><td><strong>Type de données :</strong></td><td>Uint16</td><td><strong>Changement pendant l’exploitation :</strong></td><td>Vrai</td></tr>
</table>
</div>

Saisir le facteur d’anticipation PI. Le facteur d’anticipation émet une fraction constante du signal de référence pour contourner la régulation PI. Par conséquent, le PI n’affecte que la fraction restante du signal de commande. Le facteur d’anticipation peut accroître la performance dynamique.
