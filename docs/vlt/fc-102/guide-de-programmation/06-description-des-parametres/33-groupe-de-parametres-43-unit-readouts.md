# 6.33 Groupe de paramètres 43- Unit Readouts

## 6.33.1 43-0* Component Status

Ce groupe de paramètres contient des informations en lecture seule sur les composants matériels de la partie puissance. Tous les paramètres de ce groupe sont des tableaux :

- [0] : Power card 1 (la carte de puissance maître dans un variateur parallèle, ou la seule carte de puissance dans un variateur avec une seule section onduleur).

- [1] : Power card 2 (onduleur raccordé dans un variateur parallèle).

<span id="page-658"></span>

- [2] : Power card 3 (onduleur raccordé dans un variateur parallèle).

- [3] : Power card 4 (onduleur raccordé dans un variateur parallèle).

- [4] : Power card 5 (redresseur raccordé dans un variateur parallèle).

- [5] : Power card 6 (redresseur raccordé dans un variateur parallèle).

- [6] : Power card 7 (redresseur raccordé dans un variateur parallèle).

- [7] : Power card 8 (redresseur raccordé dans un variateur parallèle).

- [8] : Inrush card (en option).

- [9] : Fan power card 1 (en option).

- [10] : Fan power card 2 (en option).

#### 43-00 Component Temp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 °C</td><td>Type de paramètre :</td><td>Plage, -128 à 127 °C, tableau [18]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>100</td></tr>
<tr><td>Type de données :</td><td>Int8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la température d’un composant du système. Les éléments du tableau font référence aux mesures du capteur de température local du PCB. Le paramètre 16-31 System Temp utilise tous les éléments de ce tableau pour calculer la température du système.

#### 43-01 Auxiliary Temp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 °C</td><td>Type de paramètre :</td><td>Plage, -128 à 127 °C, tableau [18]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>100</td></tr>
<tr><td>Type de données :</td><td>Int8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la température d’un composant auxiliaire. Les éléments du tableau font référence aux mesures des capteurs de température NTC connectés aux composants matériels du variateur. Se reporter au manuel d’utilisation pour les spécifications de l’emplacement du capteur de température.

#### 43-02 Component SW ID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 20, tableau [18]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>VisStr[18]</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la version logicielle de l’option installée.

## 6.33.2 43-1* Power Card Status

Ce groupe de paramètres contient des informations en lecture seule sur les composants matériels de la partie puissance. Tous les paramètres de ce groupe sont des tableaux :

- [0] : Power card 1 (la carte de puissance maître dans un variateur parallèle, ou la seule carte de puissance dans un variateur avec une seule section onduleur).

- [1] : Power card 2 (onduleur raccordé dans un variateur parallèle).

<span id="page-659"></span>

- [2] : Power card 3 (onduleur raccordé dans un variateur parallèle).

- [3] : Power card 4 (onduleur raccordé dans un variateur parallèle).

- [4] : Power card 5 (redresseur raccordé dans un variateur parallèle).

- [5] : Power card 6 (redresseur raccordé dans un variateur parallèle).

- [6] : Power card 7 (redresseur raccordé dans un variateur parallèle).

- [7] : Power card 8 (redresseur raccordé dans un variateur parallèle).

#### 43-10 HS Temp. ph.U

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 °C</td><td>Type de paramètre :</td><td>Plage, -128 à 127, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>100</td></tr>
<tr><td>Type de données :</td><td>Int8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la température du radiateur à l’emplacement du module de puissance IGBT à la phase U. Cette mesure n’est pas disponible pour toutes les tailles de boîtier de protection. Le paramètre 16-34 Temp. radiateur utilise la valeur de ce paramètre.

#### 43-11 HS Temp. ph.V

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 °C</td><td>Type de paramètre :</td><td>Plage, -128 à 127, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>100</td></tr>
<tr><td>Type de données :</td><td>Int8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la température du radiateur à l’emplacement du module de puissance IGBT à la phase V. Cette mesure n’est pas disponible pour toutes les tailles de boîtier de protection. Le paramètre 16-34 Temp. radiateur utilise la valeur de ce paramètre.

#### 43-12 HS Temp. ph.W

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 °C</td><td>Type de paramètre :</td><td>Plage, -128 à 127, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>100</td></tr>
<tr><td>Type de données :</td><td>Int8</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la température du radiateur à l’emplacement du module de puissance IGBT à la phase W. Cette mesure n’est pas disponible pour toutes les tailles de boîtier de protection. Le paramètre 16-34 Temp. radiateur utilise la valeur de ce paramètre.

#### 43-13 PC Fan A Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la vitesse mesurée du ventilateur A sur la carte de puissance. Chaque carte de puissance comporte jusqu’à 3 raccordements de ventilateur. Placer le ventilateur dans le variateur conformément au manuel d’utilisation. Un emplacement typique pour le ventilateur A est le canal de ventilation arrière (ventilation externe). La valeur de ce paramètre est :

l la vitesse réelle du ventilateur lorsqu’un ventilateur CC se trouve dans le variateur ;

<span id="page-660"></span>

- la vitesse relative lorsqu’un ventilateur CA se trouve dans le variateur.

#### 43-14 PC Fan B Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la vitesse mesurée du ventilateur B sur la carte de puissance. Chaque carte de puissance comporte jusqu’à 3 raccordements de ventilateur. Placer le ventilateur dans le variateur conformément au manuel d’utilisation. Un emplacement typique pour le ventilateur B est la porte du boîtier (ventilation interne). La valeur de ce paramètre est :

- la vitesse réelle du ventilateur lorsqu’un ventilateur CC se trouve dans le variateur ;

- la vitesse relative lorsqu’un ventilateur CA se trouve dans le variateur.

#### 43-15 PC Fan C Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [8]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la vitesse mesurée du ventilateur C sur la carte de puissance. Chaque carte de puissance comporte jusqu’à 3 raccordements de ventilateur. Placer le ventilateur dans le variateur conformément au manuel d’utilisation. Un emplacement typique pour le ventilateur C est à l’intérieur du boîtier (ventilateur de mélange). La valeur de ce paramètre est :

- la vitesse réelle du ventilateur lorsqu’un ventilateur CC se trouve dans le variateur ;

- la vitesse relative lorsqu’un ventilateur CA se trouve dans le variateur.

## 6.33.3 43-2* Fan Pow.Card Status

#### 43-20 FPC Fan A Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la vitesse du ventilateur A de la carte de puissance.

#### 43-21 FPC Fan B Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la vitesse du ventilateur B de la carte de puissance.

<span id="page-661"></span>

#### 43-22 FPC Fan C Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [2]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la vitesse du ventilateur C de la carte de puissance.

#### 43-23 FPC Fan D Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la vitesse du ventilateur D de la carte de puissance.

#### 43-24 FPC Fan E Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la vitesse du ventilateur E de la carte de puissance.

#### 43-25 FPC Fan F Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [4]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Vrai</td></tr>
</table>
</div>

Indique la vitesse du ventilateur F de la carte de puissance.

## 6.33.4 43-3* Warning Log

43-30 Warning Log: N° avertiss.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le numéro d’avertissement et vérifier sa signification dans le _chapitre Dépannage_ .

#### 43-31 Warning Log: Valeur

Valeur par défaut : 0 Type de paramètre : Plage, -32767 à 32767, tableau [30]

<span id="page-662"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher une description complémentaire de l’avertissement.

43-32 Warning Log: heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, 0 à 2147483647, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher l’heure à laquelle l’événement enregistré s’est produit. L’heure est mesurée en secondes dès le démarrage du variateur.

43-33 Warning Log: Régler date&heure

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>Dépend de la taille</td><td>Type de paramètre :</td><td>Plage, 0 à 0, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>TimeOfDay</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la date et l’heure de l’événement enregistré.

43-38 Warning Log: Vitesse

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 tr/min</td><td>Type de paramètre :</td><td>Plage, -30000 à 30000 tr/min, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>67</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur réelle de la vitesse du moteur lorsque l’événement enregistré s’est produit.

43-39 Warning Log: Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 s</td><td>Type de paramètre :</td><td>Plage, -1 à 2147483647 s, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Indique la durée d’activation de l’avertissement.

43-40 Warning Log: Ext. Référence

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, -200 à 200 %, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
</table>
</div>

<span id="page-663"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur de référence actuelle appliquée sur une base impulsionnelle ou analogique lorsque l’événement enregistré s’est produit.

43-41 Warning Log: Fréquence

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Hz</td><td>Type de paramètre :</td><td>Plage, -3276,8 à 3276,7 Hz, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Int16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la fréquence réelle du moteur à laquelle l’événement enregistré s’est produit.

43-42 Warning Log: VLT

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 A</td><td>Type de paramètre :</td><td>Plage, 0 à 10000 A, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le courant du moteur mesuré lorsque l’événement enregistré s’est produit.

43-43 Warning Log: Tension

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 V</td><td>Type de paramètre :</td><td>Plage, 0 à 6000 V, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la tension du moteur lorsque l’événement enregistré s’est produit.

43-44 Warning: DC Link Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 V</td><td>Type de paramètre :</td><td>Plage, 0 à 10000 V, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>Uint16</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la tension du bus CC lorsque l’événement enregistré s’est produit.

43-45 Warning Log: Control Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>V2</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

<span id="page-664"></span>

Afficher le mot de contrôle envoyé par le variateur lorsque l’événement enregistré s’est produit.

#### 43-46 Warning Log: élargi

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0</td><td>Type de paramètre :</td><td>Plage, 0 à 65535, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>0</td></tr>
<tr><td>Type de données :</td><td>V2</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le mot d’état envoyé par le variateur lorsque l’événement enregistré s’est produit.

43-47 Warning Log: Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 Nm</td><td>Type de paramètre :</td><td>Plage, -30000 à 30000 Nm, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-1</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le couple moteur réel lorsque l’événement enregistré s’est produit.

43-48 Warning Log: CBM Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 300 %, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher la valeur réelle du CBM pour cet avertissement.

43-49 Warning Log: CBM Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Valeur par défaut :</td><td>0 %</td><td>Type de paramètre :</td><td>Plage, 0 à 300 %, tableau [30]</td></tr>
<tr><td>Process :</td><td>Tous les process</td><td>Indice de conversion :</td><td>-2</td></tr>
<tr><td>Type de données :</td><td>Int32</td><td>Changement pendant l’exploitation :</td><td>Faux</td></tr>
</table>
</div>

Afficher le seuil du CBM pour cet avertissement.
