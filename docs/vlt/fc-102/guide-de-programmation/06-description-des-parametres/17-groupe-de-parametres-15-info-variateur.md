# 6.17 Groupe de paramètres 15- Info. variateur

## 6.17.1 15-0* Données exploit.

15-00 Heures mises ss tension

|Valeur par défaut :|0 h|Type de paramètre :|Plage, 0 à 2147483647 h|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|74|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Afficher le nombre d’heures de fonctionnement du variateur. La valeur est enregistrée à la mise hors tension du variateur.

#### 15-01 Heures fonction.

|Valeur par défaut :|0 h|Type de paramètre :|Plage, 0 à 2147483647 h|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|74|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

<span id="page-385"></span>

Afficher le nombre d’heures de fonctionnement du moteur. Réinitialiser le compteur au paramètre 15-07 Reset compt. heures de fonction. La valeur est enregistrée à la mise hors tension du variateur.

#### 15-02 Compteur kWh

|Valeur par défaut :|0 kWh|Type de paramètre :|Plage, 0 à 2147483647 kWh|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|75|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Enregistre la puissance consommée sous forme de valeur moyenne sur une heure. Réinitialiser le compteur dans le paramètre 15-06 Reset comp. kWh.

#### 15-03 Mise sous tension

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 2147483647|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Afficher le nombre de mises sous tension du variateur.

#### 15-04 Surtemp.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Afficher le nombre d’erreurs de température du variateur.

#### 15-05 Surtension

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Indique le nombre de surtensions du variateur.

#### 15-06 Reset comp. kWh

|Valeur par défaut :|[0] Pas de reset|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

<span id="page-386"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de reset|Aucun reset du compteur kWh n’est nécessaire.|
|[1]|Reset compteur|Appuyer sur [OK] pour remettre le compteur kWh à 0 (voir le<br>paramètre 15-02 Compteur kWh). La date de réinitialisation est<br>enregistrée auparamètre 15-28 kWh Counter Reset Time.|

15-07 Reset compt. heures de fonction.

|Valeur par défaut :|[0] Pas de reset|Type de paramètre :<br>Option|
|---|---|---|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]*|Pas de reset|Il n’est pas nécessaire de réinitialiser le compteur des heures de<br>fonctionnement et du nombre de démarrages.|
|[1]|Reset compteur|Pour réinitialiser le compteur d’heures de fonctionnement et le<br>nombre de démarrages, sélectionner[1] Resetet appuyer sur [OK]<br>(voir leparamètre 15-01 Heures fonction.et leparamètre 15-08<br>Nb de démarrages). La date de réinitialisation est enregistrée au<br>paramètre 15-29 Running Hour Reset Time.|

#### 15-08 Nb de démarrages

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 2147483647|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Indique le nombre de mises sous tension du moteur. Le compteur peut être réinitialisé au paramètre 15-07 Reset compt. heures de fonction. La valeur est enregistrée à la mise hors tension du variateur.

## 6.17.2 15-1* Réglages journal

Enregistrement continu de quatre sources de données maximum (paramètre 15-10 Source d’enregistrement) à débits distincts (paramètre 15-11 Intervalle d’enregistrement). Un événement déclencheur (paramètre 15-12 Événement déclencheur) et un intervalle (paramètre 15-14 Échantillons avant déclenchement) sont utilisés pour démarrer/arrêter l’enregistrement sous conditions.

#### 15-10 Source d’enregistrement

|Valeur par défaut :|[0] Aucun|Type de paramètre :|Option, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner les variables à enregistrer.

<span id="page-387"></span>

|**Option**|**Nom**<br>**Description**|
|---|---|
|[0]*|Aucun|
|[15]|Readout: Actual setup|
|[17]|Active fire mode setup|
|[1397]|Alert alarm word|
|[1398]|Alert warning word|
|[1399]|Alert status word|
|[1600]|Mot de contrôle|
|[1601]|Réf. [unité]|
|[1602]|Réf. [%]|
|[1603]|Mot d’état|
|[1610]|Puissance moteur [kW]|
|[1611]|Puissance moteur[CV]|
|[1612]|Tension du moteur|
|[1613]|Fréquence|
|[1614]|Courant du moteur|
|[1616]|Couple [Nm]|
|[1617]|Vitesse moteur [tr/min]|
|[1618]|Thermique moteur|
|[1620]|Angle moteur|
|[1622]|Couple [%]|
|[1624]|Calibrated Stator Resistance|
|[1626]|Puissance filtrée[kW]|
|[1627]|Puissance filtrée[CV]|
|[1630]|Tension DC bus|
|[1632]|Puis.Frein. /s|
|[1633]|Puis.Frein. /2 min|
|[1634]|Temp. radiateur|
|[1635]|Thermique onduleur|
|[1644]|Speed Error [RPM]|
|[1645]|Motor phase U current|
|[1646]|Motor phase V current|
|[1647]|Motor phase W current|
|[1648]|Speed ref. after ramp [RPM]|
|[1650]|Réf.externe|
|[1652]|Signal de retour [Unité]|
|[1654]|Retour 1 [Unité]|
|[1655]|Retour 2 [Unité]|

<span id="page-388"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[1656]|Retour 3 [Unité]||
|[1659]|Adjusted setpoint||
|[1660]|Entrée dig.||
|[1662]|Entrée ANA 53||
|[1664]|Entrée ANA 54||
|[1665]|Sortie ANA 42 [mA]||
|[1666]|Sortie digitale [bin]||
|[1675]|Entrée ANA X30/11||
|[1676]|Entrée ANA X30/12||
|[1677]|Sortie ANA X30/8 [mA]||
|[1687]|Bus readout alarm/warning||
|[1690]|Mot d’alarme||
|[1691]|Mot d’alarme 2||
|[1692]|Mot d’avertissement||
|[1693]|Mot d’avertissement 2||
|[1694]|Mot état élargi||
|[1695]|Mot état élargi 2||
|[1697]|Mot d’alarme 3||
|[1698]|Warning word 3||
|[1830]|Entrée ANA X42/1||
|[1831]|Entrée ANA X42/3||
|[1832]|Entrée ANA X42/5||
|[1833]|Sortie ANA X42/7 [V]||
|[1834]|Sortie ANA X42/9 [V]||
|[1835]|Sortie ANA X42/11 [V]||
|[1840]|Entrée ANA X49/1||
|[1841]|Entrée ANA X49/3||
|[1842]|Entrée ANA X49/5||
|[1843]|Sortie ANA X49/7||
|[1844]|Sortie ANA X49/9||
|[1845]|Sortie ANA X49/11||
|[1846]|Sortie digit. X49 [bin]||
|[1850]|Affichage ss capt. [unité]||
|[1860]|Digital input 2||
|[1867]|Last warning||
|[1868]|Last warning count||
|[3110]|Mot état bipasse||

<span id="page-389"></span>

#### 15-11 Intervalle d’enregistrement

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,000 à 0,000, tableau [4]|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|-3|
|Type de données :|Time diff wo DateID[4]|Changement pendant<br>l’exploitation :|Vrai|

Saisir l’intervalle en millisecondes entre deux échantillons de variable à enregistrer.

#### 15-12 Événement déclencheur

|Valeur par défaut :|[0] Faux|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’événement déclencheur. En cas d’événement déclencheur, une fenêtre s’ouvre pour geler le journal. Le journal conserve alors un pourcentage spécifié d’échantillons avant l’événement déclencheur (paramètre 15-14 Échantillons avant déclenchement).

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Faux||
|[1]|Vrai||
|[2]|Fonctionne||
|[3]|Dans la gamme||
|[4]|Sur référence||
|[5]|Limite couple||
|[6]|Limite courant||
|[7]|Hors gamme courant||
|[8]|I inf. basse||
|[9]|I sup. haute||
|[10]|Hors plage de vitesse||
|[11]|Vitesse inf. basse||
|[12]|Vitesse sup. haute||
|[13]|Hors gamme retour||
|[14]|Inf.retour bas||
|[15]|Sup.retour haut||
|[16]|Avertis.thermiq.||
|[17]|Tens.sect.horsplage||
|[18]|Inversion||
|[19]|Avertissement||
|[20]|Alarme (arrêt)||
|[21]|Alarme (verrouillée)||
|[22]|Comparateur 0||

<span id="page-390"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[23]|Comparateur 1||
|[24]|Comparateur 2||
|[25]|Comparateur 3||
|[26]|Règle logique 0||
|[27]|Règle logique 1||
|[28]|Règle logique 2||
|[29]|Règle logique 3||
|[33]|Entrée dig. DI18||
|[34]|Entrée dig. DI19||
|[35]|Entrée dig. DI27||
|[36]|Entrée dig. DI29||
|[37]|Entrée dig. DI32||
|[38]|Entrée dig. DI33||
|[50]|Comparateur 4||
|[51]|Comparateur 5||
|[60]|Règle logique 4||
|[61]|Règle logique 5||

#### 15-13 Mode Enregistrement

|Valeur par défaut :|[0] Toujours enregistrer|Type de paramètre :<br>Option|
|---|---|---|
|Process :|2 process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]*|Toujours enregistrer|Sélectionner [0] Toujours enregistrer pour un enregistrement<br>continu.|
|[1]|Enr.au déclenchement|Sélectionner[1] Enr.au déclenchementpour démarrer et arrêter<br>l’enregistrement sous conditions à l’aide duparamètre 15-12<br>Événement déclencheuret duparamètre 15-14 Échantillons avant<br>déclenchement.|

#### 15-14 Échantillons avant déclenchement

|Valeur par défaut :|50|Type de paramètre :|Plage, 0 à 100|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le pourcentage de tous les échantillons avant l’événement déclencheur, lesquels doivent être enregistrés dans le journal. Voir également le paramètre 15-12 Événement déclencheur et le paramètre 15-13 Mode Enregistrement.

<span id="page-391"></span>

#### 15-15 Info Message: "Service Log Full"

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Afficher le journal d’entretien. En activant ce paramètre, un message texte s’affiche dans le variateur lorsque le journal d’entretien est plein : _Clear logs, Service log full: 28 [M26]_ . Le message recommande d’effacer le journal.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé||
|[1]|Activé|Activer le message.|

15-17 Service Log Trigger Alarm

|Valeur par défaut :|0|Type de paramètre :|Plage, 0=Inactif à 9999|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint16|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le numéro d’alarme qui déclenche l’écriture du journal d’entretien dans la mémoire flash. Par défaut, le journal d’entretien enregistre les données spécifiques au moteur pendant les alarmes liées au moteur. En utilisant les paramètres de ligne d’affichage 0-20 Affich. ligne 1.1 petit, 0-21 Affich. ligne 1.2 petitet 0-22 Affich. ligne 1.3 petit avec le paramètre actuel, le journal d’entretien peut être configuré pour des événements d’enregistrement de données personnalisés.

#### 15-18 Service Log Trigger SLC

|Valeur par défaut :|[0] Faux|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Le journal d’entretien peut être utilisé pour le dépannage. Les opérandes du SLC déclenchent le journal d’entretien lorsqu’un événement se produit. Le nombre maximum de journaux d’entretien est de 24. Pour effacer les journaux d’entretien, utiliser le paramètre 14-22 Mod. exploitation suivi d’un cycle de puissance.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Faux||
|[18]|Inversion||
|[19]|Avertissement||
|[22]|Comparateur 0||
|[23]|Comparateur 1||
|[24]|Comparateur 2||
|[25]|Comparateur 3||
|[26]|Règle logique 0||
|[27]|Règle logique 1||

<span id="page-392"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[28]|Règle logique 2||
|[29]|Règle logique 3||
|[30]|Temporisation 0||
|[31]|Temporisation 1||
|[32]|Temporisation 2||
|[33]|Entrée dig. DI18||
|[34]|Entrée dig. DI19||
|[35]|Entrée dig. DI27||
|[36]|Entrée dig. DI29||
|[37]|Entrée dig. DI32||
|[38]|Entrée dig. DI33||
|[50]|Comparateur 4||
|[51]|Comparateur 5||
|[60]|Règle logique 4||
|[61]|Règle logique 5||
|[70]|Temporisation 3||
|[71]|Temporisation 4||
|[72]|Temporisation 5||
|[73]|Temporisation 6||
|[74]|Temporisation 7||
|[90]|Mode variateur ECB||
|[91]|Mode bipasse ECB||
|[94]|RS Flipflop 0||
|[95]|RS Flipflop 1||
|[96]|RS Flipflop 2||
|[97]|RS Flipflop 3||
|[98]|RS Flipflop 4||
|[99]|RS Flipflop 5||
|[100]|RS Flipflop 6||
|[101]|RS Flipflop 7||
|[144]|Pressure 1 low||
|[145]|Pressure 2 low||
|[146]|Pressure 3 low||
|[147]|Pressure 4 low||
|[148]|Pressure 1 high||
|[149]|Pressure 2 high||
|[150]|Pressure 3 high||

<span id="page-393"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[151]|Pressure 4 high||
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic Rule 6||
|[233]|Logic Rule 7||
|[234]|Logic Rule 8||
|[235]|Logic Rule 9||
|[236]|SL time-out 8||
|[237]|SL time-out 9||
|[238]|RS Flipflop 8||
|[239]|RS Flipflop 9||
|[240]|Sortie digitale A||
|[241]|Sortie digitale B||
|[242]|Sortie digitale contr. logique avancé C||
|[243]|Sortie digitale contr. logique avancé D||
|[244]|Sortie digitale contr. logique avancé E||
|[245]|Sortie digitale contr. logique avancé F||

## 6.17.3 Journal d’entretien

Le journal d’entretien est une extension de l’enregistreur de données (données d’alarme enregistrées dans la mémoire du variateur et pouvant être exportées vers le VLT® Motion Control Tool MCT 10). Si certaines alarmes se déclenchent, le système enregistre un journal détaillé toutes les 5 s.

Les techniciens d’entretien peuvent analyser ces informations pour dépanner le variateur et l’optimiser.

Le variateur enregistre un maximum de 24 entrées de journal d’entretien dans la mémoire flash. Si l’horloge temps réel (RTC) a été réglée dans le variateur, toutes les erreurs et tous les fichiers journaux sont horodatés.

Le fichier journal d’entretien correspondant peut ensuite être analysé dans le cadre du MCT 10. Danfoss spécifie les canaux. Toutes les fonctions d’application, comme Échelle automatique et Diagnostics, peuvent être utilisées. La valeur binaire HEX ad peut être affichée, ce qui facilite également l’analyse.

**Tableau 44: Alarmes déclenchant l’enregistrement d’une entrée de journal d’entretien**

|**Alarme**|**Données de journal des alarmes**|**Paramètre**|
|---|---|---|
|1|Heure du déclenchement (1 des valeurs) :<br>l<br>RTC prioritaire (le cas échéant).|Paramètre 0-89 Lecture date et heureou<br>paramètre 15-32 Journal alarme : heure|
||l<br>Heure de fonctionnement prioritaire (si<br>la RTC n’est pas disponible).||
|2|Code d’alarme|Les paramètres 15-30 Journal alarme : code|
|3|Fréquence|Paramètre 16-13 Fréquence moteur|
|4|Vitesse [tr/min]|Paramètre 16-17 Vitesse moteur [tr/min]|

<span id="page-394"></span>

**Tableau 44: Alarmes déclenchant l’enregistrement d’une entrée de journal d’entretien -** (suite)

|**Alarme**|**Données de journal des alarmes**|**Paramètre**|
|---|---|---|
|5|Référence %|Paramètre 16-02 Réf. %|
|7|Tension du bus CC|Paramètre 16-30 Tension DC Bus|
|9|Motor phase U current|Paramètre 16-45 Motor Phase U Current|
|10|Motor phase V current|Paramètre 16-46 Motor Phase V Current|
|11|Motor phase W current|Paramètre 16-47 Motor Phase W Current|
|12|Tension phase moteur|Paramètre 16-12 Tension moteur|
|15|Mot de contrôle|Paramètre 16-00 Mot contrôle|
|16|Mot d’état|Paramètre 16-03 Mot état|

Les arrêts/alarmes dépendant des applications, comme Safe Torque Off (STO), ne déclenchent pas l’enregistrement d’une entrée de journal d’entretien.

#### Taux d’échantillonnage

Il existe 2 périodes avec différents taux d’échantillonnage :

- Échantillons lents : 20 échantillons à un taux de 250 ms, ce qui donne 5 s d’historique avant l’arrêt.

- Échantillons rapides : 50 échantillons à un taux de 5 ms, ce qui donne 250 ms d’historique avant l’arrêt.

**REMARQUE**

Pour activer l’horodatage en temps réel (RTC), utiliser le module d’horloge en temps réel. Si l’horloge temps réel n’est pas disponible, l’heure de fonctionnement du paramètre 15-32 Journal alarme : heure est enregistrée.

**Tableau 45: Canaux enregistrés**

|**Invitation à émettre**|**Couleur**|**Nom**|
|---|---|---|
|CH 1|Gris clair|Fréquence|
|CH 2|Gris foncé|Vitesse moteur [tr/min]|
|CH 3|Rouge|Réf. [%]|
|CH 4|Orange|Tension du bus CC|
|CH 5|Jaune|Courant du moteur|
|CH 6|Kaki|Tension du moteur|
|CH 7|Vert clair|Mot de contrôle|
|CH 8|Bleu clair|Mot d’état|
|CH 9|Bleu foncé|[20] Heures mises ss tension|
|CH 10|Violet|[21] Heures fonction.|
|CH 11|Magenta|[22] Compteur kWh|

Les canaux 1 à 8 sont des canaux fixes avec des signaux non filtrés et ne peuvent pas être modifiés. Les canaux 9 à 11 sont filtrés et se réfèrent aux paramètres 0-20 à 0-22, qui sont reflétés sur les 3 lignes supérieures du LCP.

<span id="page-395"></span>

## 6.17.4 Effacement du journal d’entretien

La mémoire flash enregistre un maximum de 24 entrées. Pour enregistrer de nouveaux journaux, effacer la mémoire de journal d’entretien.

Enregistrer les entrées du journal d’entretien à l’aide du VLT® Motion Control Tool MCT 10 avant d’effacer le journal.

Le journal d’entretien est stocké dans l’EEPROM de la carte de commande et sera effacé lors de l’initialisation, c’est-à-dire lors du remplacement de la carte de puissance. Avant de remplacer la carte de puissance :

- Cliquer sur l’icône Journal d’entretien pour lire le journal d’entretien à partir du variateur.

- Copier les paramètres dans un projet sur le MCT 10.

- Enregistrer les paramètres, y compris le journal d’entretien, dans le projet.

   - ¢ Lorsque les paramètres sont rechargés dans le variateur, le journal d’entretien n’est pas inclus.

Effacer le journal d’entretien après une mise en service pour éliminer toutes les alarmes qui se sont déclenchées pendant les tests.

##### Procédure

1. Sélectionner l’option [5] Clear Service Logs du paramètre 14-22 Mod. exploitation.

2. Effectuer un cycle de puissance sur le variateur. Si le journal d’entretien est effacé, cela prolonge la durée de mise sous tension d’environ 1 s.

## 6.17.5 Indication du journal d’entretien

Le paramètre 16-42 Service Log Counter indique le nombre de journaux d’entretien enregistrés dans la mémoire.

Le variateur indique que la mémoire du journal d’entretien est pleine de l’une des manières suivantes :

- Le LCP affiche le message : _Clear logs Service log full: 28 [M26]_ .

- Le bit 25 est réglé sur haut dans le paramètre 16-96 Mot maintenance (0x2000000).

La mémoire de journal d’entretien n’est pas effacée lors de l’initialisation du variateur.

## 6.17.6 Lecture des informations du journal d’entretien

Voir le VLT® Motion Control Tool MCT 10 pour lire les informations du journal d’entretien.

##### Procédure

1. Ouvrir le logiciel MCT 10.

2. Sélectionner un variateur.

3. Sélectionner le module Journal d’entretien.

4. Cliquer sur _Lire à partir du variateur_ .

<span id="page-396"></span>

![](../_img/p0396-01.png){width=638px}

*Illustration 75: MCT 10, Lire à partir du variateur*

La vue du journal d’entretien dans le MCT 10 ressemble à celle figurant dans Illustration 76. Utiliser le curseur pour afficher les relevés détaillés à un moment donné.

![](../_img/p0396-03.png){width=638px}

*Illustration 76: Vue du journal d’entretien, 5 s*

Utiliser la fonction zoom pour se focaliser sur les dernières 250 ms avant le défaut.

## 6.17.7 Alarmes déclenchant l’enregistrement d’une entrée de journal d’entretien

**Tableau 46: Alarmes déclenchant l’enregistrement d’une entrée de journal d’entretien**

|**#**|**Titre de l’alarme**|
|---|---|
|4|Perte phase réseau|
|5|Tens.DC Bus Hte|
|6|Tens.CCbus bas|
|7|Surtension CC|
|8|Soustension CC|
|9|Surch.onduleur|
|10|Surch.ETR mot.|

<span id="page-397"></span>

**Tableau 46: Alarmes déclenchant l’enregistrement d’une entrée de journal d’entretien -** (suite)

|**#**|**Titre de l’alarme**|
|---|---|
|12|Limite couple|
|13|Surcourant|
|14|Défaut terre|
|16|Court-circuit|
|18|Échec au démar.|
|25|Résis. freinage|
|26|Frein surcharge|
|27|Frein IGBT|
|28|Test frein|
|30|Phase U abs.|
|31|Phase V abs.|
|32|Phase W abs.|
|36|Panne secteur|
|37|Phase imbalance|
|44|Earth (ground) fault AL44|
|45|Défaut terre 2|
|59|VLT|

**REMARQUE**

Si une alarme présente 2 états (avertissement/alarme), elle déclenche uniquement l’enregistrement d’une entrée de journal d’entretien lorsqu’elle passe à l’état d’alarme.

## 6.17.8 15-2* Journal historique

Visualiser jusqu’à 50 journaux de données via les paramètres de tableau de ce groupe. Les données sont enregistrées à chaque fois qu’un événement se produit (à ne pas confondre avec les événements du SLC). Dans ce contexte, les événements sont définis comme étant une modification de l’une des zones suivantes :

- Entrées digitales

- Sorties digitales

- Mot d’avertissement

- Mot d’alarme

- Mot d’état

- Mot de contrôle

- Mot d’état élargi

Les événements sont enregistrés avec la valeur et l’horodatage en ms. L’intervalle de temps qui sépare deux événements dépend de leur fréquence (au maximum une fois à chaque balayage). L’enregistrement de données est continu mais en cas d’alarme, le journal est enregistré et les valeurs peuvent être visualisées à l’écran. Cette caractéristique est utile, par exemple, lors d’un entretien après un arrêt. Afficher le journal historique contenu dans ce groupe de paramètres via le port de communication série ou l’écran.

<span id="page-398"></span>

15-20 Journal historique: Événement

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 255, tableau [50]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

Afficher le type des événements enregistrés.

15-21 Journal historique: Valeur

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 2147483647, tableau<br>[50]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur de l’événement enregistré. Interpréter les valeurs d’événement comme suit :

Entrée dig. Valeur décimale. Voir le paramètre 16-60 Entrée dig. pour une description après conversion en valeur binaire.

Sortie digitale (non surveillée dans cette version logicielle) Valeur décimale. Voir le paramètre 16-66 Sortie digitale [bin] pour une description après conversion en valeur binaire.

Mot d’avertissement

Valeur décimale. Voir le paramètre 16-92 Mot avertis. pour une description.

Mot d’alarme Valeur décimale. Voir le paramètre 16-90 Mot d’alarme pour une description.

Mot d’état Valeur décimale. Voir le paramètre 16-03 Mot état [binaire] pour une description après conversion en valeur binaire.

Mot de contrôle Valeur décimale. Voir le paramètre 16-00 Mot contrôle pour une description.

Mot d’état élargi Valeur décimale. Voir le paramètre 16-94 Mot état élargi pour une description.

#### 15-22 Journal historique: heure

|Valeur par défaut :|0 ms|Type de paramètre :|Plage, 0 à 2147483647 ms,<br>tableau [50]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint32|Changement pendant|Faux|
|||l’exploitation :||

Afficher l’heure à laquelle l’événement enregistré s’est produit. L’heure est exprimée en ms à partir du démarrage du variateur. Paramètre sous forme de tableau contenant les heures d’événements 0 à 49.

#### 15-23 Journal historique: Régler date&heure

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [50]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

<span id="page-399"></span>

|Type de données :<br>TimeOfDay|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|

Paramètre de tableau ; date et heure 0 à 49 . Ce paramètre indique l’heure à laquelle l’événement enregistré s’est produit.

## 6.17.9 15-2* Operating Data Log

15-28 kWh Counter Reset Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant<br>l’exploitation :|Vrai|

Afficher la date et l’heure de la dernière réinitialisation du compteur kWh.

15-29 Running Hour Reset Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant<br>l’exploitation :|Vrai|

Afficher la date et l’heure de la dernière réinitialisation du compteur heures de fonctionnement.

## 6.17.10 15-3* Journal alarme

Ce groupe de paramètres comporte des paramètres de tableau permettant de visualiser 10 mémoires des défauts, 0 correspondant aux dernières données enregistrées et 9 aux plus anciennes. Les codes de défaut, valeurs et horodatages peuvent être visualisés pour toutes les données enregistrées.

15-30 Journal alarme : code d’erreur

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 65535, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Faux|

Afficher le code d’erreur et vérifier sa signification dans le _tableau Liste des codes d’alarme/d’avertissement_ du _chapitre Dépannage_ .

15-31 Journal alarme : Valeur

|Valeur par défaut :|0|Type de paramètre :|Plage, -32767 à 32767, tableau<br>[10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Faux|

Afficher une description complémentaire de l’erreur. Ce paramètre est principalement utilisé avec l’ _alarme 38, Erreur interne_ .

<span id="page-400"></span>

15-32 Journal alarme : heure

|Valeur par défaut :|0 s|Type de paramètre :|Plage, 0 à 2147483647, tableau<br>[10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Afficher l’heure à laquelle l’événement enregistré s’est produit. Le temps est mesuré en s à partir du démarrage du variateur.

15-33 Journal alarme : Régler date&heure

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 0, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|TimeOfDay|Changement pendant|Faux|
|||l’exploitation :||

Paramètre de tableau ; date et heure 0-9 : indique l’heure à laquelle l’événement enregistré s’est produit.

15-38 Alarm Log: Vitesse

|Valeur par défaut :|0 tr/min|Type de paramètre :|Plage, -30000 à 30000 tr/min,<br>tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Faux|

Afficher la valeur réelle de la vitesse du moteur lorsque l’événement enregistré s’est produit.

## 6.17.11 15-4* Type.VAR.

Les paramètres de ce groupe de paramètres contiennent des informations en lecture seule sur la configuration matérielle et logicielle du variateur.

15-40 Type. FC

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 6|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[6]|Changement pendant|Faux|
|||l’exploitation :||

Afficher le type de variateur. L’affichage est identique au champ de puissance du variateur pour la définition du code de type, caractères 1 à 6.

15-41 Partie puiss.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant<br>l’exploitation :|Faux|

![](../_img/p0400-17.png){width=701px}

<span id="page-401"></span>

Afficher la partie de puissance. L’affichage est identique au champ de puissance du variateur pour la définition du code de type, caractères 7 à 10.

### 15-42 Tension

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant<br>l’exploitation :|Faux|

Afficher la tension. L’affichage est identique au champ de puissance du variateur pour la définition du code de type, caractères 11 à 12.

### 15-43 Version logiciel

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 5|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[5]|Changement pendant|Faux|
|||l’exploitation :||

Afficher la version logicielle combinée (ou version de l’ensemble) constituée des logiciels de puissance et de commande.

### 15-44 Compo.code cde

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 40|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[40]|Changement pendant<br>l’exploitation :|Faux|

Afficher le type de code string utilisé pour commander à nouveau le variateur dans sa config. d’origine.

### 15-45 Code composé var

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 40|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[40]|Changement pendant<br>l’exploitation :|Faux|

Afficher le type de code string actuel.

### 15-46 Code variateur

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 8|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[8]|Changement pendant<br>l’exploitation :|Faux|

Afficher le code produit à 8 chiffres utilisé pour commander à nouveau le variateur dans sa configuration d’origine. Pour restaurer le numéro de commande après le remplacement de la carte de puissance, voir le paramètre 14-29 Code service.

<span id="page-402"></span>

### 15-47 Code carte puissance

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 8|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[8]|Changement pendant<br>l’exploitation :|Faux|

Afficher le code produit de la carte de puissance.

### 15-48 Version LCP

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant<br>l’exploitation :|Faux|

Afficher le numéro d’identification du LCP.

### 15-49 N°logic.carte ctrl.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant<br>l’exploitation :|Faux|

Afficher le numéro de version logicielle de la carte de commande.

### 15-50 N°logic.carte puis

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant<br>l’exploitation :|Faux|

Afficher le numéro de version logicielle de la carte de puissance.

### 15-51 N° série variateur

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 10|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[10]|Changement pendant<br>l’exploitation :|Faux|

Afficher le numéro de série du variateur.

### 15-53 N° série carte puissance

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 19|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|

<span id="page-403"></span>

|Type de données :<br>fficher le numéro de|VisStr[19]<br>série de la carte de puissance.|Changement pendant<br>l’exploitation :|Faux|
|---|---|---|---|
|5-54 Config File N<br>Valeur par défaut :|ame<br>Dépend de la taille|Type de paramètre :|Plage, 0 à 16, tableau [8]|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[16]|Changement pendant<br>l’exploitation :|Faux|

Afficher le numéro de série de la carte de puissance.

### 15-54 Config File Name

Indique les noms des fichiers spéciaux de configuration.

### 15-55 URL fournisseur

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 40|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[40]|Changement pendant<br>l’exploitation :|Faux|

#### Voir l’URL du fournisseur du variateur.

### 15-56 Nom du fournisseur

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 40|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[40]|Changement pendant<br>l’exploitation :|Faux|

Voir le nom du fournisseur du variateur.

### 15-58 Nom fichier config. intelligente

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[16]|Changement pendant<br>l’exploitation :|Vrai|

Affiche le nom du fichier Smart Setup.

### 15-59 Nom du fichier

|Défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 16|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[16]|Changement pendant<br>l’exploitation :|Faux|

Affiche le nom du fichier CSIV (Customer Specific Initial Values) en cours d’utilisation.

<span id="page-404"></span>

## 6.17.12 15-6* Identif.Option

Ce groupe de paramètres en lecture seule contient des info. sur la config. matérielle et logicielle des options installées aux emplacements A, B, C0 et C1.

### 15-60 Option montée

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 30, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[30]|Changement pendant|Faux|
|||l’exploitation :||

Indique le type d’option installée.

### 15-61 Version logicielle option

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant|Faux|
|||l’exploitation :||

Afficher la version logicielle des options installées.

### 15-62 N° code option

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 8, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[8]|Changement pendant|Faux|
|||l’exploitation :||

Afficher le code produit des options installées.

### 15-63 N° série option

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 18, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[18]|Changement pendant|Faux|
|||l’exploitation :||

Afficher le numéro de série des options installées.

### 15-64 Application Version

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 30, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[30]|Changement pendant|Faux|
|||l’exploitation :||

Afficher la version de l’application exécutée dans les options installées aux emplacements A, B, C0 et C1.

<span id="page-405"></span>

### 15-70 Option A

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 30|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[30]|Changement pendant<br>l’exploitation :|Faux|

Afficher le type de code string pour l’option installée à l’emplacement A et sa traduction. Par exemple, pour le type de code string _AX_ , la traduction est _Pas d’option_ .

### 15-71 Vers.logic.option A

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant<br>l’exploitation :|Faux|

Afficher la version logicielle pour l’option installée à l’emplacement A.

### 15-72 Option B

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 30|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[30]|Changement pendant<br>l’exploitation :|Faux|

Afficher le type de code string pour l’option installée à l’emplacement B et sa traduction. Par exemple, pour le type de code string _BX_ , la traduction est _Pas d’option_ .

### 15-73 Vers.logic.option B

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant<br>l’exploitation :|Faux|

Afficher la version logicielle pour l’option installée à l’emplacement B.

### 15-74 Option C0

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 30|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[30]|Changement pendant<br>l’exploitation :|Faux|

Afficher le type de code string pour l’option installée à l’emplacement C et sa traduction. Par exemple, pour le type de code string _CXXXX_ , la traduction est _Pas d’option_ .

<span id="page-406"></span>

### 15-75 Vers.logic.option C0

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant<br>l’exploitation :|Faux|

Afficher la version logicielle pour l’option installée à l’emplacement C.

### 15-76 Option C1

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 30|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[30]|Changement pendant<br>l’exploitation :|Faux|

Afficher le type de code string pour l’option installée à l’emplacement C1 et sa traduction. Par exemple, pour le type de code string CXXXX, la traduction est _Pas d’option_ .

### 15-77 Vers.logic.option C1

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 20|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[20]|Changement pendant<br>l’exploitation :|Faux|

Version logicielle de l’option installée dans l’emplacement C.

## 6.17.13 15-8* Variables exploit. II

15-80 Heures de fct du ventilateur

|Valeur par défaut :|0 h|Type de paramètre :|Plage, 0 à 2147483647 h|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|74|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Afficher le nombre d’heures de fonctionnement du ventilateur du radiateur (incréments par heure). La valeur est enregistrée à la mise hors tension du variateur.

### 15-81 Heures de fct de ventil. prédéf.

|Valeur par défaut :|0 h|Type de paramètre :|Plage, 0 à 99999 h|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|74|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

Saisir le compteur d’heures de fonctionnement du ventilateur préréglé, voir le paramètre 15-80 Heures de fct du ventilateur. Ce paramètre ne peut pas être sélectionné via le port série RS485.

<span id="page-407"></span>

### 15-87 kWh Counter Hires

|Valeur par défaut :|0 kWh|Type de paramètre :|Plage, 0 à 2147483647 kWh|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|75|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Enregistre la puissance consommée sous forme de valeur moyenne sur une heure. Réinitialiser le compteur dans le paramètre 15-06 Reset comp. kWh. Les décimales sont réinitialisées à la mise sous tension.

## 6.17.14 15-9* Infos paramètre

### 15-92 Paramètres définis

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [2000]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Afficher une liste de tous les paramètres définis dans le variateur. La liste se termine par 0.

### 15-93 Paramètres modifiés

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [1000]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Afficher une liste des paramètres modifiés par rapport à la valeur par défaut. La liste se termine par 0. Certains changements peuvent ne pas être visibles jusqu’à 30 s après leur application.

### 15-94 Extended Version

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 65, tableau [10]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[65]|Changement pendant|Vrai|
|||l’exploitation :||

Affiche une liste des ID de version logicielle dans le variateur. Dans un cas d’entretien, l’assistance peut demander des identifiants de version logicielle.

### 15-98 Type. VAR.

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 40|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|VisStr[40]|Changement pendant<br>l’exploitation :|Faux|

Ce paramètre contient les données utilisées par le VLT® Motion Control Tool MCT 10.

<span id="page-408"></span>

### 15-99 Métadonnées param.￿

|Valeur par défaut :|0|Type de paramètre :|Plage, 0 à 9999, tableau [30]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant|Faux|
|||l’exploitation :||

Ce paramètre contient les données utilisées par le VLT® Motion Control Tool MCT 10.
