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
|**2.**|Configurez les r|églages du module de puissance.|||
||**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
||2.2.1.1|Classe de tension de l’unité|Plage de tension faible|2832|
||2.2.1.2|Mode de surcharge|Surcharge élevée (HO1)|2833|
|**3.**|Configurez le m|ode d’exploitation.|||
||**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
||5.4.2.16|Operation Mode|Speed control|2500|
||5.4.2.19|Motor Feedback Mode|Boucle ouverte|2502|
|**4.**|Configurez les r|églages de la source de commande.|||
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

|**Indice**|**Nom du paramètre**|**Réglage des paramètres**|**Numéro de para-**<br>**mètre**|
|---|---|---|---|
|4.2.1.1|Motor Type|Induction motor or Permanent magnet<br>motor|407|
|4.2.2.1|Nominal Power|Comme sur l’étiquette du moteur.|405|
|4.2.2.2|Nominal Current|Comme sur l’étiquette du moteur.|400|
|4.2.2.3|Nominal Speed|Comme sur l’étiquette du moteur.|402|
|4.2.2.4|Nominal Frequency|Comme sur l’étiquette du moteur.|403|
|4.2.2.5|Nominal Voltage|Comme sur l’étiquette du moteur.|401|

**REMARQUE :** La modification des données de l’étiquette produit entraîne la réinitialisation des données avancées du moteur avec les valeurs par défaut et la perte des résultats de l’AMA.

**2.** Réaliser une adaptation automatique au moteur (AMA).

Les données avancées du moteur, nécessaires pour des performances de contrôle moteur optimales (décrites à l’étape 3), peuvent être saisies manuellement ou mesurées et calculées d’après l’AMA. La mesure des données doit être effectuée à l’arrêt avec le paramètre suivant :

|**Indice**|**Nom du paramètre**|**Réglage des paramètres**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|4.2.1.3|AMA Mode|Motor data|420|

   - **REMARQUE :** L’AMA nécessite un signal de démarrage actif pour être exécutée. Après l’exécution de l’AMA, le réglage du mode AMA passe automatiquement sur Off et une notification doit être confirmée. Un nouveau signal de démarrage est nécessaire pour démarrer le moteur. Cela permet d’éviter un démarrage imprévu causé par le signal de démarrage actif. Consulter le Guide de sécurité pour l’installation des variateurs de fréquence de la série iC7 pour obtenir des informations de sécurité en cas de démarrage imprévu.

**3.** Configurer les données avancées du moteur si l’AMA n’est pas effectuée. Le réglage de ces paramètres est recommandé pour des performances optimales du contrôle moteur.

**Tableau 15: Moteurs à induction asynchrones**

|**Indice**|**Nom du paramètre**|**Réglage des paramètres**|**Numéro de para-**<br>**mètre**|
|---|---|---|---|
|4.2.3.1|Stator Resistance Rs|Résultat de l’AMA ou comme indiqué sur<br>la fiche technique du moteur.|408|
|4.2.3.2|Rotor Resistance Rr|Résultat de l’AMA ou comme indiqué sur<br>la fiche technique du moteur.|409|
|4.2.3.3|Iron Loss Resistance Rfe|Résultat de l’AMA ou comme indiqué sur<br>la fiche technique du moteur.|413|
|4.2.3.4|Stator Leakage Reactance Xls|Résultat de l’AMA ou comme indiqué sur<br>la fiche technique du moteur.|440|

<span id="page-73"></span>

**Tableau 15: Moteurs à induction asynchrones - (suite)**

|**Indice**|**Nom du paramètre**|**Réglage des paramètres**|**Numéro de para-**<br>**mètre**|
|---|---|---|---|
|4.2.3.5|Rotor Leakage Resistance Xlr|Résultat de l’AMA ou comme indiqué sur<br>la fiche technique du moteur.|441|
|4.2.3.6|Magnetizing Reactance Xm|Résultat de l’AMA ou comme indiqué sur<br>la fiche technique du moteur.|442|

**Tableau 16: Moteurs à magnétisation permanente**

|**Indice**|**Nom du paramètre**|**Réglage des paramètres**|**Numéro de para-**<br>**mètre**|
|---|---|---|---|
|4.2.4.2|Stator Resistance Rs|Résultat de l’AMA ou comme sur<br>l’étiquette produit du moteur.|408|
|4.2.4.3|d-axis Inductance Ld|Résultat de l’AMA ou comme sur<br>l’étiquette produit du moteur.|417|
|4.2.4.4|d-axis Inductance LdSat|Résultat de l’AMA ou comme sur<br>l’étiquette produit du moteur.|418|
|4.2.4.5|Ld Saturation Point|Résultat de l’AMA ou comme sur<br>l’étiquette produit du moteur.|426|
|4.2.4.6|q-axis Inductance Lq|Résultat de l’AMA ou comme sur<br>l’étiquette produit du moteur.|427|
|4.2.4.7|q-axis Inductance LqSat|Résultat de l’AMA ou comme sur<br>l’étiquette produit du moteur.|422|
|4.2.4.8|Lq Saturation Point|Résultat de l’AMA ou comme sur<br>l’étiquette produit du moteur.|424|
|4.2.4.1|Back EMF|Uniquement pour les moteurs à magné-<br>tisation permanente, comme indiqué<br>sur la fiche technique du moteur, à 1 000<br>tr/min.|415|

**4.** Configurer le contrôle moteur.

|**Indice**|**Nom du paramètre**|**Réglage des paramètres**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|4.3.1.1|Motor Control Principle|Contrôle FVC+|2503|
|4.3.3.1|Continuous Rs Estimation|Enabled|428|

**Remarque :** Pour les principes de contrôle du moteur VVC+ et U/f, ce qui suit s’applique :

   - ¢ Configurer les compensations pour le glissement et les différentes conditions d’application dans le groupe de paramètres 4.3.4 VVC+ et U/f Settings.

   - ¢ Activer et configurer l’optimisation automatique de l’énergie (AEO) dans le groupe de paramètres 5.3.3 Torque & AEO.

   - ¢ Pour U/f, définir les points de tension et de fréquence dans le groupe de paramètres 4.3.2 U/f Settings en fonction des besoins de l’application.

**5.** Configurer la protection thermique du moteur.

La fonction de relais thermique électronique (ETR) protège le moteur contre la surcharge thermique sans raccorder de dispositif externe, en estimant la température du moteur en fonction de la charge actuelle et du temps. La fonction ETR répond aux

<span id="page-74"></span>

exigences pertinentes de la norme UL 61800-5-1, y compris l’exigence de conservation de la mémoire thermique, et garantit un niveau de protection de classe 20. L’ETR peut être configuré et la charge thermique du moteur peut être visualisée à l’aide des paramètres suivants :

|**Indice**|**Nom du paramètre**|**Réglage des paramètres**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|4.5.4|ETR Overtemperature Response|Fault, ramp to coast|2825|
|4.1.16|Motor Thermal Load (ETR)|Varies (Readout)|2951|

Le défaut 0x7120-4177 Motor Thermal Overload est émis lorsque la charge thermique du moteur a atteint 100 %.

## 5.4 Configuration de la commande de vitesse

La section décrit la configuration de base de la commande de vitesse en boucle ouverte.

La procédure suivante décrit les étapes supplémentaires pour contrôler la vitesse conformément au schéma de câblage suivant.

![](_img/p0074-08.png){width=683px}

**Illustration 51: Exemple de schéma de câblage – Commande de vitesse avec E/S de base**

**1.** Réaliser les étapes de la section <u>5.2 Configuration de base d’un variateur.</u>

**2.** Réaliser les étapes de la section <u>5.3 Configuration du moteur, du contrôle moteur et de la protection thermique du moteur.</u>

**3.** Configurer le mode de fonctionnement pour la commande de vitesse.

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.4.2.16|Operation Mode|Speed control|2500|
|5.4.2.19|Motor Feedback Mode|Boucle ouverte|2502|

**4.** Configurer le type de référence de vitesse utilisé pour la source de commande avancée.

<span id="page-75"></span>

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.5.6.2.1|Adv. Speed Reference|Fieldbus reference, Reference 1 input|1915|
|5.5.6.2.2|Adv. Speed Reference Logic|Sum|1916|

**5.** Configurer les réglages de vitesse limite.

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.8.3.1|Positive Speed Limit|1500 RPM|1729|
|5.8.3.2|Negative Speed Limit|-1500 RPM|1728|
|5.8.3.3|Minimum Speed Limit|0 tr/min|1722|

**6.** Configurer la rampe.

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
|---|---|---|---|
|5.8.6.1.1|Ramp Selector|Ramp 1|1100|
|5.8.6.2.1|Ramp 1 Type|Linear ramp|1125|
|5.8.6.2.2|Ramp 1 Accel. Time|5 s.|1101|
|5.8.6.2.3|Ramp 1 Decel. Time|5 s.|1105|

**7.** Configurer les réglages de référence et d’entrée en fonction du type de référence sélectionné.

**Tableau 17: Réglages de référence**

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.8.4.1|Speed Reference 1 Input|Basic I/O T33|501|
|5.8.4.3|Speed Reference 1 Maximum|1500 RPM|1724|
|5.8.4.4|Speed Reference 1 Minimum|0 tr/min|1725|

**Tableau 18: Basic I/O Settings**

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|9.5.2.1|T33 Terminal Mode|Analog input|2020|
|9.5.2.2|T33 Terminal Type|Voltage|2273|
|9.5.2.3|T33 Minimum Value|0 V|2272|
|9.5.2.4|T33 Maximum Value|10 V|2271|

**8.** En option : Configurer les réglages pour le réglage automatique du contrôleur de vitesse.

Pour obtenir des performances de contrôle moteur optimales, effectuer une estimation de l’inertie ou, si l’inertie est connue, la saisir manuellement à l’aide du paramètre 5.3.2.3 System Inertia.

Effectuer également un réglage automatique des réglages du contrôleur de vitesse. Le réglage automatique nécessite une valeur d’estimation de l’inertie. Outre les réglages déjà décrits, procédez aux réglages suivants :

<span id="page-76"></span>

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.8.11.1|Speed Controller Auto Tuning|Enabled|4546|
|5.3.2.1|Inertia Estimation Mode|Without load profile|668|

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
|**4.**<br>Configurer le ty|pe de référence de couple utilisé pour la s|ource de commande avancée.||
|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
|5.5.6.2.4|Adv. Torque Reference|Fieldbus reference, Reference 1 input|1929|
|5.5.6.2.5|Adv. Torque Reference Logic|Sum|1919|

**5.** Configurer les réglages de limite de couple.

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.9.2.1|Positive Torque Limit|150 %|1810|
|5.9.2.2|Negative Torque Limit|-150 %|1811|
|5.9.2.3|Motoring Torque Limit|100%|1321|
|5.9.2.4|Regenerative Torque Limit|100%|1323|
|5.9.2.5|Speed Limit Mode Torque Ctrl.|Pos./Neg. speed limit|2332|

Pour plus d’informations sur les modes de limites flexibles, voir 6.6.9.3 Limites (indice de menu 5.9.2).

![](_img/p0077-06.png){width=374px}

![](_img/p0077-07.png){width=143px}

**Illustration 53: Limites de commande de couple**

**6.** Configurer les réglages de référence et les bornes utilisés pour le signal de référence.

**Tableau 19: Réglages de référence**

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.9.3.1|Torque Reference 1 Input|Basic I/O T33|4534|
|5.9.3.3|Torque Reference 1 Maximum|100%|4530|
|5.9.3.4|Torque Reference 1 Minimum|0%|4531|
|5.9.3.14|Torque Reference Ramp Time|10 s|2330|

<span id="page-78"></span>

**Tableau 20: Basic I/O Settings**

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|9.5.2.1|T33 Terminal Mode|Analog input|2020|
|9.5.2.2|T33 Terminal Type|Voltage|2273|
|9.5.2.3|T33 Minimum Value|0 V|2272|
|9.5.2.4|T33 Maximum Value|10 V|2271|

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

|**Indice**|**Nom du paramètre**|**Réglages recommandés**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.5.6.2.6|Adv. Process Reference|Fieldbus reference/Reference 1 input|6054|
|5.5.6.2.7|Adv. Process Reference Logic|Source 1|6045|

**5.** Ajuster les réglages de la référence de process et du signal de retour en fonction de l’application. Dans cet exemple, la plage de fonctionnement est comprise entre 0 et 4 bar.

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**<br>**mètre**|
|---|---|---|---|
|5.10.3.1|Process Reference Max.|4 bar|6013|
|5.10.3.2|Process Reference Min.|0 bar|6014|
|5.10.3.3|Process Reference 1 Input|Basic I/O T33|6025|
|5.10.4.1|Feedback Mode|Feedback 1|6008|
|5.10.4.2|Feedback 1 Type|Analog feedback terminal|6021|
|5.10.4.3|Feedback 1 Maximum Scaling|4 bar|6015|

<span id="page-80"></span>

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.10.4.4|Feedback 1 Minimum Scaling|0 bar|6016|
|5.10.4.5|Analog Input Feedback 1|Basic I/O T34|6027|

**6.** Configurer les caractéristiques électriques des bornes d’entrée analogique 33 et 34 pour la référence et le retour.

**Tableau 21: Réglages de la borne 33**

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|9.5.2.2|T33 Terminal Type|Voltage|2273|
|9.5.2.3|T33 Minimum Value|0 V|2272|
|9.5.2.4|T33 Maximum Value|10 V|2271|

**Tableau 22: Réglages de la borne 34**

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|9.5.3.2|T34 Terminal Type|Current|2279|
|9.5.3.3|T34 Minimum Value|4 mA|2278|
|9.5.3.4|T34 Maximum Value|20 mA|2277|

**7.** Afin de garantir des performances de contrôle optimales pour le système, effectuer un réglage automatique du contrôleur de process. L’optimisation des réglages concerne la référence ou une référence type du système.

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.10.7.1|Process Controller Auto Tuning|Enabled|6901|
|5.10.7.2|Auto Tuning Reference|2,3 bar|6902|

**REMARQUE :** Les réglages par défaut ne nécessitent aucune modification avant un réglage automatique.

**REMARQUE :** Le paramètre 5.10.7.1 Process Controller Auto Tuning est désactivé automatiquement une fois le réglage automatique terminé.

**8.** Pour lancer le réglage automatique, appliquer un signal de démarrage à la borne 13 de l’E/S de base.

**9.** Activer le contrôleur de process.

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.10.1.10|Process Controller Enabled|Enabled|6053|

**10.** Dans des applications comme le contrôle de la pression avec des pompes centrifuges, des économies d’énergie supplémentaires peuvent être réalisées en utilisant la fonction d’optimisation automatique de l’énergie (AEO). Pour utiliser cette fonction, configurer les paramètres suivants :

<span id="page-81"></span>

|**Indice**|**Nom du paramètre**|**Exemple de réglage**|**Numéro de para-**|
|---|---|---|---|
||||**mètre**|
|5.3.3.1|Torque Characteristic|Automatic Energy Optimization (AEO)|2809|
|5.3.3.2|AEO Minimum Speed|10 Hz|2810|
|5.3.3.3|AEO Minimum Magnetization|40%|2811|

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

|**Indice**|**Paramètre**|**Réglage des paramètres**|**Numéro de**<br>**paramètre**|
|---|---|---|---|
|5.5.2.1|Control Place Selection|3 (I/O Control)|114|

**2.** Régler le signal de démarrage sur un démarrage par impulsions en sélectionnant High Pulse Start et activer l’entrée T15 comme entrée d’arrêt.

|**Indice**|**Paramètre**|**Réglage des paramètres**|**Numéro de**|
|---|---|---|---|
||||**paramètre**|
|5.5.5.1.1|Start Input|Basic I/O T13 Digital Input|200|
|5.5.5.1.8|Start Signal Mode|2 (High Pulse Start)|211|
|5.5.5.1.3|Stop Inverse Input|Basic I/O T15 Digital Input|201|

**3.** Régler la borne T33 comme entrée de référence avec un signal compris entre 0 et 10 V.

|**Indice**|**Paramètre**|**Réglage des paramètres**|**Numéro de**|
|---|---|---|---|
||||**paramètre**|
|9.5.2.2|T33 Terminal Type|1 (Voltage)|2273|
|9.5.2.3|T33 Minimum Value|0|2272|
|9.5.2.4|T33 Maximum Value|10|2271|

<span id="page-83"></span>
