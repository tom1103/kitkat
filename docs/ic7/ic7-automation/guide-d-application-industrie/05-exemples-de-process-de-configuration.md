# 5 Exemples de process de configuration

## 5.1 Conditions préalables à la configuration

La section couvre les étapes de configuration de base d’un variateur. Il est possible que l’application nécessite d’autres étapes comme les réglages de protection. Utiliser les rubriques suivantes comme référence lors de la configuration/mise en service du variateur :

- Au sujet des configurations liées au panneau de commande, voir 3.2.3 <u>Configurations de base du panneau de commande.</u>

- Pour plus d’informations sur l’utilisation de MyDrive Insight, voir <u>3.3.2 Prise en main de MyDrive® Insight.</u>

- Pour obtenir des informations détaillées sur les paramètres, voir _Description des paramètres_ .

**REMARQUE**

Veillez à ce que le variateur soit monté en toute sécurité conformément aux consignes d’installation et de sécurité fournies avec le variateur.

Voir également le schéma suivant pour le câblage correct :

<span id="page-70"></span>

![](_img/p0070-02.png){width=683px}

**Illustration 50: Schéma de câblage**

**REMARQUE :** Les listes de sélection avec entrées et/ou sorties se composent du nom de l’option matérielle et des numéros des bornes. Par exemple, le numéro de borne 13 de l’E/S de base est appelé Basic I/O T13 dans la liste de sélection.

## 5.2 Configuration de base d’un variateur

La configuration de base du variateur comprend les étapes suivantes.

**1.** Configurez les réglages du réseau.

<span id="page-71"></span>

||**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
|---|---|---|---|---|
||1.2.1|Type de réseau|TN|2942|
|**2.**|Configurez les réglages du module de puissance.||||
||**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
||2.2.1.1|Classe de tension de l’unité|Plage de tension faible|2832|
||2.2.1.2|Mode de surcharge|Surcharge élevée (HO1)|2833|
|**3.**|Configurez le mode d’exploitation.||||
||**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
||5.4.2.16|Operation Mode|Speed control|2500|
||5.4.2.19|Motor Feedback Mode|Boucle ouverte|2502|
|**4.**|Configurez les réglages de la source de commande.||||
||**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
||5.5.2.1|Control Place Selection|Contrôle avancé|114|
||5.5.3.1.2|Mode de commande locale|Autoriser le contrôle local|107|
||5.5.6.1.1|Entrée de démarrage du contrôle<br>avancé|Démarrage du bus de terrain, E/S de<br>base T13|4722|
||5.5.6.1.2|Logique de démarrage du contrôle<br>avancé|Source 1|1933|
||5.5.6.1.7|Entrée roue libre inversée du contrôle<br>avancé|Bus de terrain en roue libre, E/S de base<br>T16|4724|
||5.5.6.1.8|Logique de roue libre inverse du<br>contrôle avancé|Source 1|1936|

**5.** Configurer les communications du bus de terrain (si disponibles). Voir le guide du bus de terrain correspondant.

**6.** Configurer les affichages sur le panneau de commande. Voir Explication des écrans d’affichage.

## 5.3 Configuration du moteur, du contrôle moteur et de la protection thermique du moteur

Les étapes de configuration requises dépendent du type de moteur sélectionné dans le paramètre 4.2.1.1 Motor Type.

**REMARQUE**

Il n’est pas possible d’ajuster les paramètres spécifiés dans la configuration du moteur lorsque le moteur est en marche.

> **1.** Configurez les données de base du moteur. Accédez au groupe de paramètres 4 et spécifiez les points suivants :

<span id="page-72"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage des paramètres</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>4.2.1.1</td><td>Motor Type</td><td>Induction motor or Permanent magnet motor</td><td>407</td></tr>
<tr><td>4.2.2.1</td><td>Nominal Power</td><td>Comme sur l’étiquette du moteur.</td><td>405</td></tr>
<tr><td>4.2.2.2</td><td>Nominal Current</td><td>Comme sur l’étiquette du moteur.</td><td>400</td></tr>
<tr><td>4.2.2.3</td><td>Nominal Speed</td><td>Comme sur l’étiquette du moteur.</td><td>402</td></tr>
<tr><td>4.2.2.4</td><td>Nominal Frequency</td><td>Comme sur l’étiquette du moteur.</td><td>403</td></tr>
<tr><td>4.2.2.5</td><td>Nominal Voltage</td><td>Comme sur l’étiquette du moteur.</td><td>401</td></tr>
</table>
</div>

**REMARQUE :** La modification des données de l’étiquette produit entraîne la réinitialisation des données avancées du moteur avec les valeurs par défaut et la perte des résultats de l’AMA.

**2.** Réaliser une adaptation automatique au moteur (AMA).

Les données avancées du moteur, nécessaires pour des performances de contrôle moteur optimales (décrites à l’étape 3), peuvent être saisies manuellement ou mesurées et calculées d’après l’AMA. La mesure des données doit être effectuée à l’arrêt avec le paramètre suivant :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage des paramètres</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>4.2.1.3</td><td>AMA Mode</td><td>Motor data</td><td>420</td></tr>
</table>
</div>

   - **REMARQUE :** L’AMA nécessite un signal de démarrage actif pour être exécutée. Après l’exécution de l’AMA, le réglage du mode AMA passe automatiquement sur Off et une notification doit être confirmée. Un nouveau signal de démarrage est nécessaire pour démarrer le moteur. Cela permet d’éviter un démarrage imprévu causé par le signal de démarrage actif. Consulter le Guide de sécurité pour l’installation des variateurs de fréquence de la série iC7 pour obtenir des informations de sécurité en cas de démarrage imprévu.

**3.** Configurer les données avancées du moteur si l’AMA n’est pas effectuée. Le réglage de ces paramètres est recommandé pour des performances optimales du contrôle moteur.

**Tableau 15: Moteurs à induction asynchrones**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage des paramètres</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>4.2.3.1</td><td>Stator Resistance Rs</td><td>Résultat de l’AMA ou comme indiqué sur la fiche technique du moteur.</td><td>408</td></tr>
<tr><td>4.2.3.2</td><td>Rotor Resistance Rr</td><td>Résultat de l’AMA ou comme indiqué sur la fiche technique du moteur.</td><td>409</td></tr>
<tr><td>4.2.3.3</td><td>Iron Loss Resistance Rfe</td><td>Résultat de l’AMA ou comme indiqué sur la fiche technique du moteur.</td><td>413</td></tr>
<tr><td>4.2.3.4</td><td>Stator Leakage Reactance Xls</td><td>Résultat de l’AMA ou comme indiqué sur la fiche technique du moteur.</td><td>440</td></tr>
</table>
</div>

<span id="page-73"></span>

**Tableau 15: Moteurs à induction asynchrones - (suite)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage des paramètres</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>4.2.3.5</td><td>Rotor Leakage Resistance Xlr</td><td>Résultat de l’AMA ou comme indiqué sur la fiche technique du moteur.</td><td>441</td></tr>
<tr><td>4.2.3.6</td><td>Magnetizing Reactance Xm</td><td>Résultat de l’AMA ou comme indiqué sur la fiche technique du moteur.</td><td>442</td></tr>
</table>
</div>

**Tableau 16: Moteurs à magnétisation permanente**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage des paramètres</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>4.2.4.2</td><td>Stator Resistance Rs</td><td>Résultat de l’AMA ou comme sur l’étiquette produit du moteur.</td><td>408</td></tr>
<tr><td>4.2.4.3</td><td>d-axis Inductance Ld</td><td>Résultat de l’AMA ou comme sur l’étiquette produit du moteur.</td><td>417</td></tr>
<tr><td>4.2.4.4</td><td>d-axis Inductance LdSat</td><td>Résultat de l’AMA ou comme sur l’étiquette produit du moteur.</td><td>418</td></tr>
<tr><td>4.2.4.5</td><td>Ld Saturation Point</td><td>Résultat de l’AMA ou comme sur l’étiquette produit du moteur.</td><td>426</td></tr>
<tr><td>4.2.4.6</td><td>q-axis Inductance Lq</td><td>Résultat de l’AMA ou comme sur l’étiquette produit du moteur.</td><td>427</td></tr>
<tr><td>4.2.4.7</td><td>q-axis Inductance LqSat</td><td>Résultat de l’AMA ou comme sur l’étiquette produit du moteur.</td><td>422</td></tr>
<tr><td>4.2.4.8</td><td>Lq Saturation Point</td><td>Résultat de l’AMA ou comme sur l’étiquette produit du moteur.</td><td>424</td></tr>
<tr><td>4.2.4.1</td><td>Back EMF</td><td>Uniquement pour les moteurs à magné-tisation permanente, comme indiqué sur la fiche technique du moteur, à 1 000 tr/min.</td><td>415</td></tr>
</table>
</div>

**4.** Configurer le contrôle moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage des paramètres</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>4.3.1.1</td><td>Motor Control Principle</td><td>Contrôle FVC+</td><td>2503</td></tr>
<tr><td>4.3.3.1</td><td>Continuous Rs Estimation</td><td>Enabled</td><td>428</td></tr>
</table>
</div>

**Remarque :** Pour les principes de contrôle du moteur VVC+ et U/f, ce qui suit s’applique :

   - ¢ Configurer les compensations pour le glissement et les différentes conditions d’application dans le groupe de paramètres 4.3.4 VVC+ et U/f Settings.

   - ¢ Activer et configurer l’optimisation automatique de l’énergie (AEO) dans le groupe de paramètres 5.3.3 Torque & AEO.

   - ¢ Pour U/f, définir les points de tension et de fréquence dans le groupe de paramètres 4.3.2 U/f Settings en fonction des besoins de l’application.

**5.** Configurer la protection thermique du moteur.

La fonction de relais thermique électronique (ETR) protège le moteur contre la surcharge thermique sans raccorder de dispositif externe, en estimant la température du moteur en fonction de la charge actuelle et du temps. La fonction ETR répond aux

<span id="page-74"></span>

exigences pertinentes de la norme UL 61800-5-1, y compris l’exigence de conservation de la mémoire thermique, et garantit un niveau de protection de classe 20. L’ETR peut être configuré et la charge thermique du moteur peut être visualisée à l’aide des paramètres suivants :

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglage des paramètres</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>4.5.4</td><td>ETR Overtemperature Response</td><td>Fault, ramp to coast</td><td>2825</td></tr>
<tr><td>4.1.16</td><td>Motor Thermal Load (ETR)</td><td>Varies (Readout)</td><td>2951</td></tr>
</table>
</div>

Le défaut 0x7120-4177 Motor Thermal Overload est émis lorsque la charge thermique du moteur a atteint 100 %.

## 5.4 Configuration de la commande de vitesse

La section décrit la configuration de base de la commande de vitesse en boucle ouverte.

La procédure suivante décrit les étapes supplémentaires pour contrôler la vitesse conformément au schéma de câblage suivant.

![](_img/p0074-08.png){width=683px}

**Illustration 51: Exemple de schéma de câblage – Commande de vitesse avec E/S de base**

**1.** Réaliser les étapes de la section <u>5.2 Configuration de base d’un variateur.</u>

**2.** Réaliser les étapes de la section <u>5.3 Configuration du moteur, du contrôle moteur et de la protection thermique du moteur.</u>

**3.** Configurer le mode de fonctionnement pour la commande de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.4.2.16</td><td>Operation Mode</td><td>Speed control</td><td>2500</td></tr>
<tr><td>5.4.2.19</td><td>Motor Feedback Mode</td><td>Boucle ouverte</td><td>2502</td></tr>
</table>
</div>

**4.** Configurer le type de référence de vitesse utilisé pour la source de commande avancée.

<span id="page-75"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.5.6.2.1</td><td>Adv. Speed Reference</td><td>Fieldbus reference, Reference 1 input</td><td>1915</td></tr>
<tr><td>5.5.6.2.2</td><td>Adv. Speed Reference Logic</td><td>Sum</td><td>1916</td></tr>
</table>
</div>

**5.** Configurer les réglages de vitesse limite.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.8.3.1</td><td>Positive Speed Limit</td><td>1500 RPM</td><td>1729</td></tr>
<tr><td>5.8.3.2</td><td>Negative Speed Limit</td><td>-1500 RPM</td><td>1728</td></tr>
<tr><td>5.8.3.3</td><td>Minimum Speed Limit</td><td>0 tr/min</td><td>1722</td></tr>
</table>
</div>

**6.** Configurer la rampe.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.8.6.1.1</td><td>Ramp Selector</td><td>Ramp 1</td><td>1100</td></tr>
<tr><td>5.8.6.2.1</td><td>Ramp 1 Type</td><td>Linear ramp</td><td>1125</td></tr>
<tr><td>5.8.6.2.2</td><td>Ramp 1 Accel. Time</td><td>5 s.</td><td>1101</td></tr>
<tr><td>5.8.6.2.3</td><td>Ramp 1 Decel. Time</td><td>5 s.</td><td>1105</td></tr>
</table>
</div>

**7.** Configurer les réglages de référence et d’entrée en fonction du type de référence sélectionné.

**Tableau 17: Réglages de référence**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.8.4.1</td><td>Speed Reference 1 Input</td><td>Basic I/O T33</td><td>501</td></tr>
<tr><td>5.8.4.3</td><td>Speed Reference 1 Maximum</td><td>1500 RPM</td><td>1724</td></tr>
<tr><td>5.8.4.4</td><td>Speed Reference 1 Minimum</td><td>0 tr/min</td><td>1725</td></tr>
</table>
</div>

**Tableau 18: Basic I/O Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>9.5.2.1</td><td>T33 Terminal Mode</td><td>Analog input</td><td>2020</td></tr>
<tr><td>9.5.2.2</td><td>T33 Terminal Type</td><td>Voltage</td><td>2273</td></tr>
<tr><td>9.5.2.3</td><td>T33 Minimum Value</td><td>0 V</td><td>2272</td></tr>
<tr><td>9.5.2.4</td><td>T33 Maximum Value</td><td>10 V</td><td>2271</td></tr>
</table>
</div>

**8.** En option : Configurer les réglages pour le réglage automatique du contrôleur de vitesse.

Pour obtenir des performances de contrôle moteur optimales, effectuer une estimation de l’inertie ou, si l’inertie est connue, la saisir manuellement à l’aide du paramètre 5.3.2.3 System Inertia.

Effectuer également un réglage automatique des réglages du contrôleur de vitesse. Le réglage automatique nécessite une valeur d’estimation de l’inertie. Outre les réglages déjà décrits, procédez aux réglages suivants :

<span id="page-76"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.8.11.1</td><td>Speed Controller Auto Tuning</td><td>Enabled</td><td>4546</td></tr>
<tr><td>5.3.2.1</td><td>Inertia Estimation Mode</td><td>Without load profile</td><td>668</td></tr>
</table>
</div>

**REMARQUE :** Le réglage recommandé pour le paramètre 5.3.2.1 Inertia Estimation Mode dépend de la caractéristique de couple configurée avec le paramètre 5.3.3.1 Torque Characteristic. Sélectionner Without load profile pour une charge à couple constant et With profile pour une charge à couple variable.

**9.** Pour lancer le processus de réglage, appliquer un signal de démarrage à la borne 13 de l’E/S de base.

## 5.5 Configuration de la commande de couple

Lorsque le variateur est en commande de couple, la vitesse du moteur est surveillée, mais pas contrôlée. Par conséquent, la vitesse du moteur peut atteindre les vitesses limites lorsque la charge, l’application ou le système supérieur ne se situent pas dans les vitesses limites. Pour cette raison, il est important de définir les limites de la fréquence de sortie comme décrit dans 5.4 <u>Configuration de la commande de vitesse. Étant donné que les rampes de vitesse peuvent également être utilisées comme facteur de limitation, vérifier les</u> réglages de rampe à l’étape 6 du <u>5.4 Configuration de la commande de vitesse. La commande de couple est disponible uniquement avec</u> le principe de contrôle du moteur FVC+.

La procédure est décrite à l’aide du schéma de câblage suivant.

![](_img/p0076-08.png){width=683px}

**Illustration 52: Exemple de schéma de câblage – Commande de couple avec E/S de base**

**1.** Exécuter les étapes de la section 5.2 Configuration de base d’un variateur.

**2.** Suivre les étapes de la section 5.3 Configuration du moteur, du contrôle moteur et de la protection thermique du moteur.

**3.** Configurer le mode de fonctionnement pour la commande de couple.

<span id="page-77"></span>

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
|---|---|---|---|
|5.4.2.16|Operation Mode|Torque control|2500|
|4.<br>Configurer le type de référence de couple utilisé pour la source de commande avancée.||||
|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
|5.5.6.2.4|Adv. Torque Reference|Fieldbus reference, Reference 1 input|1929|
|5.5.6.2.5|Adv. Torque Reference Logic|Sum|1919|

**5.** Configurer les réglages de limite de couple.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.9.2.1</td><td>Positive Torque Limit</td><td>150 %</td><td>1810</td></tr>
<tr><td>5.9.2.2</td><td>Negative Torque Limit</td><td>-150 %</td><td>1811</td></tr>
<tr><td>5.9.2.3</td><td>Motoring Torque Limit</td><td>100%</td><td>1321</td></tr>
<tr><td>5.9.2.4</td><td>Regenerative Torque Limit</td><td>100%</td><td>1323</td></tr>
<tr><td>5.9.2.5</td><td>Speed Limit Mode Torque Ctrl.</td><td>Pos./Neg. speed limit</td><td>2332</td></tr>
</table>
</div>

Pour plus d’informations sur les modes de limites flexibles, voir 6.6.9.3 Limites (indice de menu 5.9.2).

![](_img/p0077-06.png){width=374px}

![](_img/p0077-07.png){width=143px}

**Illustration 53: Limites de commande de couple**

**6.** Configurer les réglages de référence et les bornes utilisés pour le signal de référence.

**Tableau 19: Réglages de référence**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.9.3.1</td><td>Torque Reference 1 Input</td><td>Basic I/O T33</td><td>4534</td></tr>
<tr><td>5.9.3.3</td><td>Torque Reference 1 Maximum</td><td>100%</td><td>4530</td></tr>
<tr><td>5.9.3.4</td><td>Torque Reference 1 Minimum</td><td>0%</td><td>4531</td></tr>
<tr><td>5.9.3.14</td><td>Torque Reference Ramp Time</td><td>10 s</td><td>2330</td></tr>
</table>
</div>

<span id="page-78"></span>

**Tableau 20: Basic I/O Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>9.5.2.1</td><td>T33 Terminal Mode</td><td>Analog input</td><td>2020</td></tr>
<tr><td>9.5.2.2</td><td>T33 Terminal Type</td><td>Voltage</td><td>2273</td></tr>
<tr><td>9.5.2.3</td><td>T33 Minimum Value</td><td>0 V</td><td>2272</td></tr>
<tr><td>9.5.2.4</td><td>T33 Maximum Value</td><td>10 V</td><td>2271</td></tr>
</table>
</div>

## 5.6 Configuration du contrôle de process

Le contrôleur de process intégré est utilisé pour contrôler les process en fonction du signal du capteur de retour. Exemples de variables de procédé contrôlées : débit, pression et température. Le contrôleur de process est utilisé comme source de référence pour le contrôleur de vitesse. Pour cette raison, avant de configurer le contrôle de process, il est indispensable de suivre les instructions de configuration de base d’un variateur, de configuration du moteur et du contrôle moteur et de configuration de la commande de vitesse.

Le réglage automatique simplifie la configuration et permet de gagner du temps pendant la mise en service, tout en garantissant un réglage précis du régulateur PID. De plus, le contrôleur intégré prend en charge le contrôle inversé pour certaines applications comme le contrôle de niveau ou le contrôle d’une pompe à vide. Dans ce type d’applications, l’augmentation de la vitesse du variateur diminue la valeur de retour.

Cette section décrit les configurations supplémentaires requises pour configurer une boucle de régulation de pression de base conformément à l’illustration et au schéma de câblage suivants.

![](_img/p0078-08.png){width=683px}

**Illustration 54: Contrôleur de process**

Ce process de configuration contient les caractéristiques suivantes :

- Un transformateur de pression pour mesurer la pression du système. Ces données sont utilisées comme retour d’information. Le capteur est alimenté par l’alimentation 24 V du variateur.

- Un potentiomètre pour régler la consigne et un commutateur pour le signal de démarrage connecté à l’entrée digitale 1 (borne 13) sur l’E/S de base. Voir l’exemple de schéma de câblage suivant.

<span id="page-79"></span>

![](_img/p0079-02.png){width=682px}

**Illustration 55: Exemple de schéma de câblage – Contrôle de process avec E/S de base**

**1.** Exécuter toutes les étapes indiquées dans <u>5.2 Configuration de base d’un variateur.</u>

**2.** Exécuter toutes les étapes indiquées dans <u>5.3 Configuration du moteur, du contrôle moteur et de la protection thermique du moteur.</u>

**3.** Exécuter toutes les étapes indiquées dans <u>5.4 Configuration de la commande de vitesse.</u>

**4.** Sélectionner le contrôleur de process comme référence dans les réglages de la source de commande.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Réglages recommandés</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.5.6.2.6</td><td>Adv. Process Reference</td><td>Fieldbus reference/Reference 1 input</td><td>6054</td></tr>
<tr><td>5.5.6.2.7</td><td>Adv. Process Reference Logic</td><td>Source 1</td><td>6045</td></tr>
</table>
</div>

**5.** Ajuster les réglages de la référence de process et du signal de retour en fonction de l’application. Dans cet exemple, la plage de fonctionnement est comprise entre 0 et 4 bar.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.10.3.1</td><td>Process Reference Max.</td><td>4 bar</td><td>6013</td></tr>
<tr><td>5.10.3.2</td><td>Process Reference Min.</td><td>0 bar</td><td>6014</td></tr>
<tr><td>5.10.3.3</td><td>Process Reference 1 Input</td><td>Basic I/O T33</td><td>6025</td></tr>
<tr><td>5.10.4.1</td><td>Feedback Mode</td><td>Feedback 1</td><td>6008</td></tr>
<tr><td>5.10.4.2</td><td>Feedback 1 Type</td><td>Analog feedback terminal</td><td>6021</td></tr>
<tr><td>5.10.4.3</td><td>Feedback 1 Maximum Scaling</td><td>4 bar</td><td>6015</td></tr>
</table>
</div>

<span id="page-80"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.10.4.4</td><td>Feedback 1 Minimum Scaling</td><td>0 bar</td><td>6016</td></tr>
<tr><td>5.10.4.5</td><td>Analog Input Feedback 1</td><td>Basic I/O T34</td><td>6027</td></tr>
</table>
</div>

**6.** Configurer les caractéristiques électriques des bornes d’entrée analogique 33 et 34 pour la référence et le retour.

**Tableau 21: Réglages de la borne 33**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>9.5.2.2</td><td>T33 Terminal Type</td><td>Voltage</td><td>2273</td></tr>
<tr><td>9.5.2.3</td><td>T33 Minimum Value</td><td>0 V</td><td>2272</td></tr>
<tr><td>9.5.2.4</td><td>T33 Maximum Value</td><td>10 V</td><td>2271</td></tr>
</table>
</div>

**Tableau 22: Réglages de la borne 34**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>9.5.3.2</td><td>T34 Terminal Type</td><td>Current</td><td>2279</td></tr>
<tr><td>9.5.3.3</td><td>T34 Minimum Value</td><td>4 mA</td><td>2278</td></tr>
<tr><td>9.5.3.4</td><td>T34 Maximum Value</td><td>20 mA</td><td>2277</td></tr>
</table>
</div>

**7.** Afin de garantir des performances de contrôle optimales pour le système, effectuer un réglage automatique du contrôleur de process. L’optimisation des réglages concerne la référence ou une référence type du système.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.10.7.1</td><td>Process Controller Auto Tuning</td><td>Enabled</td><td>6901</td></tr>
<tr><td>5.10.7.2</td><td>Auto Tuning Reference</td><td>2,3 bar</td><td>6902</td></tr>
</table>
</div>

**REMARQUE :** Les réglages par défaut ne nécessitent aucune modification avant un réglage automatique.

**REMARQUE :** Le paramètre 5.10.7.1 Process Controller Auto Tuning est désactivé automatiquement une fois le réglage automatique terminé.

**8.** Pour lancer le réglage automatique, appliquer un signal de démarrage à la borne 13 de l’E/S de base.

**9.** Activer le contrôleur de process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.10.1.10</td><td>Process Controller Enabled</td><td>Enabled</td><td>6053</td></tr>
</table>
</div>

**10.** Dans des applications comme le contrôle de la pression avec des pompes centrifuges, des économies d’énergie supplémentaires peuvent être réalisées en utilisant la fonction d’optimisation automatique de l’énergie (AEO). Pour utiliser cette fonction, configurer les paramètres suivants :

<span id="page-81"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Nom du paramètre</strong></th><th><strong>Exemple de réglage</strong></th><th><strong>Numéro de para-mètre</strong></th></tr>
<tr><td>5.3.3.1</td><td>Torque Characteristic</td><td>Automatic Energy Optimization (AEO)</td><td>2809</td></tr>
<tr><td>5.3.3.2</td><td>AEO Minimum Speed</td><td>10 Hz</td><td>2810</td></tr>
<tr><td>5.3.3.3</td><td>AEO Minimum Magnetization</td><td>40%</td><td>2811</td></tr>
</table>
</div>

**REMARQUE :** Pour lancer l’application, un signal de démarrage est nécessaire si celui-ci a été supprimé après le réglage automatique.

## 5.7 Configuration d’un démarrage/arrêt par impulsions avec E/S digitales

Un démarrage/arrêt par impulsions est souvent utilisé sur les panneaux de commande où les boutons Start et Stop sont équipés d’un ressort. Un circuit de verrouillage verrouille sa sortie lorsqu’un signal d’entrée est appliqué et maintient cette position même après la déconnexion du signal d’entrée.

![](_img/p0081-06.png){width=682px}

*Illustration 56: Comportement de démarrage/arrêt par impulsions*

Dans cet exemple, la fonctionnalité est configurée avec une référence de vitesse analogique avec une échelle de 0 à 10 V.

<span id="page-82"></span>

![](_img/p0082-02.png){width=683px}

**Illustration 57: Raccordements de démarrage/d’arrêt par impulsions**

**1.** Sélectionner I/O comme source de commande active. Cette sélection affecte le groupe de paramètres utilisé pour configurer les signaux de démarrage et d’arrêt.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage des paramètres</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>5.5.2.1</td><td>Control Place Selection</td><td>3 (I/O Control)</td><td>114</td></tr>
</table>
</div>

**2.** Régler le signal de démarrage sur un démarrage par impulsions en sélectionnant High Pulse Start et activer l’entrée T15 comme entrée d’arrêt.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage des paramètres</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>5.5.5.1.1</td><td>Start Input</td><td>Basic I/O T13 Digital Input</td><td>200</td></tr>
<tr><td>5.5.5.1.8</td><td>Start Signal Mode</td><td>2 (High Pulse Start)</td><td>211</td></tr>
<tr><td>5.5.5.1.3</td><td>Stop Inverse Input</td><td>Basic I/O T15 Digital Input</td><td>201</td></tr>
</table>
</div>

**3.** Régler la borne T33 comme entrée de référence avec un signal compris entre 0 et 10 V.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Indice</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage des paramètres</strong></th><th><strong>Numéro de paramètre</strong></th></tr>
<tr><td>9.5.2.2</td><td>T33 Terminal Type</td><td>1 (Voltage)</td><td>2273</td></tr>
<tr><td>9.5.2.3</td><td>T33 Minimum Value</td><td>0</td><td>2272</td></tr>
<tr><td>9.5.2.4</td><td>T33 Maximum Value</td><td>10</td><td>2271</td></tr>
</table>
</div>

<span id="page-83"></span>
