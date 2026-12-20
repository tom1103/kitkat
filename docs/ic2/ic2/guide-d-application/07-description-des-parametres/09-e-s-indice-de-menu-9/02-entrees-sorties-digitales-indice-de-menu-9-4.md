# 7.9.2 Entrées/sorties digitales (indice de menu 9.4)

## 7.9.2.1 Réglage de l’entrée digitale (indice de menu 9.4.1)

### P 9.4.1.1 Mode E/S digitale

E/S digitale : Sélectionner [0] PNP pour agir sur les impulsions directionnelles positives. Le PNP est ramené à GND. Sélectionner [1] NPN pour agir sur les impulsions directionnelles négatives. Le NPN est réglé sur +24 V dans le variateur.

|**Valeur par défaut :**|0 [PNP]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|500|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|PNP|Action sur les impulsions directionnelles positives (0). Les<br>systèmes PNP sont ramenés à la terre (GND).|
|1|NPN|Action sur les impulsions directionnelles négatives (1). Les<br>systèmes NPN sont réglés sur +24 V (interne au variateur de<br>fréquence).|

### P 9.4.1.2 Entrée DIG T13

Sélectionner la fonction dans la plage d’entrées digitales disponibles.

|**Valeur par défaut :**|8 [Démarrage]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|510|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif|Pas de réaction aux signaux transmis à la borne.|
|1|Reset|Réinitialise le variateur de fréquence après une défaut/un arrêt.|
|||Certains défauts ne peuvent pas être réinitialisés.|
|2|Roue libre inversée|Arrêt en roue libre, entrée inversée (NF). Le variateur de fréquence<br>laisse le moteur en mode libre. Logique 0⇒arrêt en roue libre.|

<span id="page-219"></span>

|**Numéro de**<br>|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Roue libre NF|Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur<br>en fonctionnement libre, puis le variateur est réinitialisé. Logique 0<br>⇒arrêt en roue libre. Logique 1 à logique 0⇒reset.|
|4|Arrêt rapide (contact NF)|Entrée inversée (NF). Génère un arrêt en fonction du temps de<br>rampe d’arrêt rapide défini auP 5.7.7 Temps rampe arrêt rapide.<br>Lorsque le moteur est arrêté, l’arbre se trouve en fonctionnement<br>libre. Logique 0⇒Arrêt rapide.|
|5|Frein-CC NF|Entrée inversée pour freinage par injection de courant continu<br>(NF). Arrête le moteur par injection de courant CC durant un<br>certain temps. Voir les paramètresP 5.7.4 Courant frein CC %àP<br>5.7.5 Fréquence frein CC. La fonction n’est active que lorsque la<br>valeur duP 5.7.3 Temps de freinage CCdiffère de 0. Logique 0⇒<br>Freinage CC.|
|6|Arrêt NF|Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la<br>borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est<br>réalisé en fonction du temps de rampe sélectionné (P 5.5.4.3<br>Temps de décél. rampe 1etP 5.5.4.10 Temps de décél. rampe 2).<br>**Remarque :**Lorsque le variateur atteint la limite de couple et qu’il<br>a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même.<br>Pour garantir que le variateur de fréquence s’arrête, configurer<br>une sortie digitale sur[27] Limite couple & arrêtet connecter cette<br>sortie digitale à une entrée digitale configurée comme roue libre.|
|8|Démarrage|Sélectionner Démarrage pour un ordre de démarrage/d’arrêt.<br>Logique 1 = démarrage, logique 0 = arrêt.|
|9|Impulsion démarrage|Le moteur démarre lorsqu’une impulsion est appliquée pendant<br>au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.|
|10|Inversion|Changer le sens de rotation de l’arbre moteur. Sélectionner<br>logique 1 pour inverser. Le signal d’inversion change seulement<br>le sens de rotation. Il n’active pas la fonction au démarrage.<br>Sélectionner les deux sens dans leP 5.8.1 Sens de rotation. La<br>fonction n’est pas active en boucle fermée process.|
|11|Démarrage avec inversion|Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil.<br>Aucun signal de démarrage n’est autorisé en même temps.|
|12|Marche sens horaire|Libère le mouvement antihoraire et autorise le sens horaire.|
|13|Marche sens antihoraire|Libère le mouvement horaire et autorise le sens antihoraire.|
|14|Jogging|À utiliser pour activer la vitesse de jogging. VoirP 5.9.2 Réf.<br>jogging 1.|
|15|Réf. prédéfinie active|Passe de consigne externe à référence prédéfinie et inversement.<br>Il est supposé que[1] Externe/prédéfiniea été sélectionné auP<br>5.5.3.5 Fonction référence. Logique 0 = référence externe active ;<br>logique 1 = l’une des références prédéfinies est activée.|
|16|Réf. prédéfinie bit 0|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>64<br>.|
|17|Réf. prédéfinie bit 1|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>64<br>.|

![](../../_img/p0219-02.png){width=720px}

<span id="page-220"></span>

|**Numéro de**<br>|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|18|Réf. prédéfinie bit 2|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>64<br>.|
|19|Référence gelée|Geler la référence réelle qui sert de base et de condition préalable<br>à l’utilisation de[21] Accélérationet[22] Décélération. En<br>cas d’utilisation de[21] Accélérationou[22] Décélération, le<br>changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps<br>d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe 2) dans la<br>plage deP 5.5.3.3 Référence maximale.|
|20|Sortie gelée|Geler la fréquence du moteur réelle (Hz) qui sert de base et de<br>condition préalable à l’utilisation de[21] Accélérationet[22]<br>Décélération. En cas d’utilisation de[21] Accélérationou[22]<br>Décélération, le changement de vitesse suit toujours la rampe 2 (P<br>5.5.4.9 Temps d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe<br>2) dans la plage 0-P 4.2.2.4 Fréquence nominale.<br>**Remarque :**Lorsque[20] Sortie geléeest actif, il n’est pas possible<br>d’arrêter le variateur de fréquence en réglant le signal sur[8]<br>Démarragesur bas. Arrêter le variateur de fréquence via une<br>borne programmée pour[2] Lâchageou[3] Roue libre NF.|
|21|Accélération|Sélectionner[21] Accélérationet[22] Décélérationpour<br>commander la vitesse d’accélération/de décélération de manière<br>digitale (motopotentiomètre). Pour activer cette fonction,<br>sélectionner[19] Référence geléeou[20] Sortie gelée. Lorsque<br>Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si<br>l’accélération/la décélération est activée pendant plus de 400 ms,<br>la référence résultante suit le réglage de rampe d’accélération/<br>décélérationP 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de<br>décél. rampe 2.|
|22|Décélération|Sélectionner[21] Accélérationet[22] Décélérationpour<br>commander la vitesse d’accélération/de décélération de manière<br>digitale (motopotentiomètre). Pour activer cette fonction,<br>sélectionner[19] Référence geléeou[20] Sortie gelée. Lorsque<br>Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si<br>l’accélération/la décélération est activée pendant plus de 400 ms,<br>la référence résultante suit le réglage de rampe d’accélération/<br>décélérationP 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de<br>décél. rampe 2.|
|23|Sélect.proc.bit 0|Sélectionner[23] Sélect.proc.bit 0pour choisir l’un des deux<br>process. Régler leP 6.6.1 Process actifsur[9] Multi process.|
|25|Démarrage et roue libre|Sélectionner[25] Démarrage et roue librepour un ordre de<br>démarrage ou un arrêt en roue libre. Logique 1=démarrage,<br>logique 0=arrêt en roue libre.|
|28|Rattrapage|Augmenter la valeur de référence en % (relative) définie auP<br>5.5.3.13 Gel delta progressif haut/bas. VoirTableau<br>65<br>.|
|29|Ralentis.|Réduire la valeur de référence en % (relative) définie auP 5.5.3.13<br>Gel delta progressif haut/bas. VoirTableau<br>65<br>.|

![](../../_img/p0220-02.png){width=701px}

<span id="page-221"></span>

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|34|Bit rampe 0|Permet de sélectionner l’une des 2 rampes disponibles.|
|45|Démarrage par impulsion inversé|Le moteur démarre en sens inverse lorsqu’une impulsion est<br>appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres<br>d’arrêt sont donnés.|
|51|Verrouillage externe|Cette fonction permet d’attribuer un défaut externe au variateur<br>de fréquence. Ce défaut est traité comme un défaut généré en<br>interne.|
|55|Augmenter pot. dig.|Signal d’augmentation transmis vers la fonction Potentiomètre<br>digital décrite dans le groupe de paramètres5.13 Potentiomètre<br>digital|
|56|Diminuer pot. dig.|Signal de diminution transmis vers la fonction Potentiomètre<br>digital décrite dans le groupe de paramètres5.13 Potentiomètre<br>digital|
|57|Effacer pot. dig.|Efface la référence du potentiomètre digital décrite dans le groupe<br>de paramètres5.13 Potentiomètre digital|
|60|Compteur A (augm.)|Entrée servant à l’incrémentation du compteur SLC A.|
|61|Compteur A (dimin.)|Entrée servant à la décrémentation du compteur SLC A.|
|62|Reset compteur A|Entrée servant à la réinitialisation du compteur A.|
|63|Compteur B (augm.)|Entrée servant à l’incrémentation du compteur SLC B.|
|64|Compteur B (dimin.)|Entrée servant à la décrémentation du compteur SLC B.|
|65|Reset compteur B|Entrée servant à la réinitialisation du compteur B.|
|101|Veille|L’application d’un signal place le variateur de fréquence en mode<br>veille.|

**Tableau 64: Bit de réf. prédéfinie**

|**Bit de réf. prédéfinie**|**2**|**1**|**0**|
|---|---|---|---|
|Réf. prédéfinie 0|0|0|0|
|Réf. prédéfinie 1|0|0|1|
|Réf. prédéfinie 2|0|1|0|
|Réf. prédéfinie 3|0|1|1|
|Réf. prédéfinie 4|1|0|0|
|Réf. prédéfinie 5|1|0|1|
|Réf. prédéfinie 6|1|1|0|
|Réf. prédéfinie 7|1|1|1|

**Tableau 65: Arrêt/rattrapage**

||**Arrêt**|**Rattrapage**|
|---|---|---|
|Vitesse stable|0|0|
|Valeur de réduction (en %)|1|0|

<span id="page-222"></span>

**Tableau 65: Arrêt/rattrapage -** (suite)

||**Arrêt**|**Rattrapage**|
|---|---|---|
|Valeur d’augmentation (en %)|0|1|
|Valeur de réduction (en %)|1|1|

### P 9.4.1.3 Entrée DIG T14

Sélectionner la fonction dans la plage d’entrées digitales disponibles.

|**Valeur par défaut :**|10 [Inversion]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|511|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|0|Inactif|Pas de réaction aux signaux transmis à la borne.|
|1|Reset|Réinitialise le variateur de fréquence après une défaut/un arrêt.<br>Certains défauts ne peuvent pas être réinitialisés.|
|2|Roue libre inversée|Arrêt en roue libre, entrée inversée (NF). Le variateur de fréquence<br>laisse le moteur en mode libre. Logique 0⇒arrêt en roue libre.|
|3|Roue libre NF|Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur<br>en fonctionnement libre, puis le variateur est réinitialisé. Logique 0<br>⇒arrêt en roue libre. Logique 1 à logique 0⇒reset.|
|4|Arrêt rapide (contact NF)|Entrée inversée (NF). Génère un arrêt en fonction du temps de<br>rampe d’arrêt rapide défini auP 5.7.7 Temps rampe arrêt rapide.<br>Lorsque le moteur est arrêté, l’arbre se trouve en fonctionnement<br>libre. Logique 0⇒Arrêt rapide.|
|5|Frein-CC NF|Entrée inversée pour freinage par injection de courant continu<br>(NF). Arrête le moteur par injection de courant CC durant un<br>certain temps. Voir les paramètresP 5.7.4 Courant frein CCàP<br>5.7.5 Fréquence frein CC. La fonction n’est active que lorsque la<br>valeur duP 5.7.3 Temps de freinage CCdiffère de 0. Logique 0⇒<br>Freinage CC.|
|6|Arrêt NF|Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la<br>borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est<br>réalisé en fonction du temps de rampe sélectionné (P 5.5.4.9<br>Temps d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe 2).<br>**Remarque :**Lorsque le variateur atteint la limite de couple et qu’il<br>a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même.<br>Pour garantir que le variateur de fréquence s’arrête, configurer<br>une sortie digitale sur[27] Limite couple & arrêtet connecter cette<br>sortie digitale à une entrée digitale configurée comme roue libre.|
|8|Démarrage|Sélectionner Démarrage pour un ordre de démarrage/d’arrêt.<br>Logique 1 = démarrage, logique 0 = arrêt.|

<span id="page-223"></span>

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|9|Impulsion démarrage|Le moteur démarre lorsqu’une impulsion est appliquée pendant<br>au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.|
|10|Inversion|Changer le sens de rotation de l’arbre moteur. Sélectionner<br>logique 1 pour inverser. Le signal d’inversion change seulement<br>le sens de rotation. Il n’active pas la fonction au démarrage.<br>Sélectionner les deux sens dans leP 5.8.1 Sens de rotation. La<br>fonction n’est pas active en boucle fermée process.|
|11|Démarrage avec inversion|Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil.<br>Aucun signal de démarrage n’est autorisé en même temps.|
|12|Marche sens horaire|Libère le mouvement antihoraire et autorise le sens horaire.|
|13|Marche sens antihoraire|Libère le mouvement horaire et autorise le sens antihoraire.|
|14|Jogging|À utiliser pour activer la vitesse de jogging. VoirP 5.9.2 Réf.<br>jogging 1.|
|15|Réf. prédéfinie active|Passe de consigne externe à référence prédéfinie et inversement.<br>Il est supposé que[1] Externe/prédéfiniea été sélectionné auP<br>5.5.3.5 Fonction référence. Logique 0 = référence externe active ;<br>Logique 1 = l’une des huit références prédéfinies est activée.|
|16|Réf. prédéfinie bit 0|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>64<br>.|
|17|Réf. prédéfinie bit 1|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>64<br>.|
|18|Réf. prédéfinie bit 2|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>64<br>.|
|19|Référence gelée|Geler la référence réelle qui sert de base et de condition préalable<br>à l’utilisation de[21] Accélérationet[22] Décélération. En<br>cas d’utilisation de[21] Accélérationou[22] Décélération, le<br>changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps<br>d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe 2) dans la<br>plage 0-P 5.5.3.3 Référence maximale.|
|20|Sortie gelée|Geler la fréquence du moteur réelle (Hz) qui sert de base et de<br>condition préalable à l’utilisation de[21] Accélérationet[22]<br>Décélération. En cas d’utilisation de[21] Accélérationou[22]<br>Décélération, le changement de vitesse suit toujours la rampe 2 (P<br>5.5.4.9 Temps d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe<br>2) dans la plage 0-P 4.2.2.4 Fréquence nominale.<br>**Remarque :**Lorsque[20] Sortie geléeest actif, il n’est pas possible<br>d’arrêter le variateur de fréquence en réglant le signal sur[8]<br>Démarragesur bas. Arrêter le variateur de fréquence via une<br>borne programmée pour[2] Lâchageou[3] Roue libre NF.|

<span id="page-224"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|21|Accélération|Sélectionner[21] Accélérationet[22] Décélérationpour<br>commander la vitesse d’accélération/de décélération de manière<br>digitale (motopotentiomètre). Pour activer cette fonction,<br>sélectionner[19] Référence geléeou[20] Sortie gelée. Lorsque<br>Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si<br>l’accélération/la décélération est activée pendant plus de 400 ms,<br>la référence résultante suit le réglage de rampe d’accélération/<br>décélérationP 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de<br>décél. rampe 2. VoirTableau<br>65<br>.|
|22|Décélération|Sélectionner[21] Accélérationet[22] Décélérationpour<br>commander la vitesse d’accélération/de décélération de manière<br>digitale (motopotentiomètre). Pour activer cette fonction,<br>sélectionner[19] Référence geléeou[20] Sortie gelée. Lorsque<br>Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si<br>l’accélération/la décélération est activée pendant plus de 400 ms,<br>la référence résultante suit le réglage de rampe d’accélération/<br>décélérationP 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de<br>décél. rampe 2. VoirTableau<br>65<br>.|
|23|Sélect.proc.bit 0|Sélectionner[23] Sélect.proc.bit 0pour choisir l’un des deux<br>process. Régler leP 6.6.1 Process actifsur[9] Multi process.|
|25|Démarrage et roue libre|Sélectionner[25] Démarrage et roue librepour un ordre de<br>démarrage ou un arrêt en roue libre. Logique 1=démarrage,<br>logique 0=arrêt en roue libre.|
|28|Rattrapage|Augmenter la valeur de référence en % (relative) définie auP<br>5.5.3.13 Gel delta progressif haut/bas. VoirTableau<br>65<br>.|
|29|Ralentis.|Réduire la valeur de référence en % (relative) définie auP 5.5.3.13<br>Gel delta progressif haut/bas. VoirTableau<br>65<br>.|
|34|Bit rampe 0|Permet de sélectionner l’une des 2 rampes disponibles.|
|45|Démarrage par impulsion inversé|Le moteur démarre en sens inverse lorsqu’une impulsion est<br>appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres<br>d’arrêt sont donnés.|
|51|Verrouillage externe|Cette fonction permet d’attribuer un défaut externe au variateur<br>de fréquence. Ce défaut est traité comme un défaut généré en<br>interne.|
|55|Augmenter pot. dig.|Signal d’augmentation transmis vers la fonction Potentiomètre<br>digital décrite dans le groupe de paramètres5.13 Potentiomètre<br>digital|
|56|Diminuer pot. dig.|Signal de diminution transmis vers la fonction Potentiomètre<br>digital décrite dans le groupe de paramètres5.13 Potentiomètre<br>digital|
|57|Effacer pot. dig.|Efface la référence du potentiomètre digital décrite dans le groupe<br>de paramètres5.13 Potentiomètre digital|
|60|Compteur A (augm.)|Entrée servant à l’incrémentation du compteur SLC A.|

![](../../_img/p0224-02.png){width=701px}

<span id="page-225"></span>

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|61|Compteur A (dimin.)|Entrée servant à la décrémentation du compteur SLC A.|
|62|Reset compteur A|Entrée servant à la réinitialisation du compteur A.|
|63|Compteur B (augm.)|Entrée servant à l’incrémentation du compteur SLC B.|
|64|Compteur B (dimin.)|Entrée servant à la décrémentation du compteur SLC B.|
|65|Reset compteur B|Entrée servant à la réinitialisation du compteur B.|
|101|Veille|L’application d’un signal place le variateur de fréquence en mode<br>veille.|

### P 9.4.1.4 Entrée DIG T15

Sélectionner la fonction dans la plage d’entrées digitales disponibles.

|**Valeur par défaut :**|1 [Reset]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|512|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif|Pas de réaction aux signaux transmis à la borne.|
|1|Reset|Réinitialise le variateur de fréquence après une défaut/un arrêt.<br>Certains défauts ne peuvent pas être réinitialisés.|
|2|Roue libre inversée|Arrêt en roue libre, entrée inversée (NF). Le variateur de fréquence<br>laisse le moteur en mode libre. Logique 0⇒arrêt en roue libre.|
|3|Roue libre NF|Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur<br>en fonctionnement libre, puis le variateur est réinitialisé. Logique 0<br>⇒arrêt en roue libre. Logique 1 à logique 0⇒reset.|
|4|Arrêt rapide (contact NF)|Entrée inversée (NF). Génère un arrêt en fonction du temps de<br>rampe d’arrêt rapide défini auP 5.7.7 Temps rampe arrêt rapide.<br>Lorsque le moteur est arrêté, l’arbre se trouve en fonctionnement<br>libre. Logique 0⇒Arrêt rapide.<br>**Remarque :**Lorsque le variateur atteint la limite de couple et qu’il<br>a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même.<br>Pour garantir que le variateur de fréquence s’arrête, configurer<br>une sortie digitale sur[27] Limite couple & arrêtet connecter cette<br>sortie digitale à une entrée digitale configurée comme roue libre.|
|5|Frein-CC NF|Entrée inversée pour freinage par injection de courant continu<br>(NF). Arrête le moteur par injection de courant CC durant un<br>certain temps. Voir les paramètresP 5.7.4 Courant frein CC %àP<br>5.7.5 Fréquence frein CC. La fonction n’est active que lorsque la<br>valeur duP 5.7.3 Temps de freinage CCdiffère de 0. Logique 0⇒<br>Freinage CC.|

<span id="page-226"></span>

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|6|Arrêt NF|Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la<br>borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est<br>réalisé en fonction du temps de rampe sélectionné (P 5.5.4.9<br>Temps d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe 2).<br>**Remarque :**Lorsque le variateur atteint la limite de couple et qu’il<br>a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même.<br>Pour garantir que le variateur de fréquence s’arrête, configurer<br>une sortie digitale sur[27] Limite couple & arrêtet connecter cette<br>sortie digitale à une entrée digitale configurée comme roue libre.|
|8|Démarrage|Sélectionner Démarrage pour un ordre de démarrage/d’arrêt.<br>Logique 1 = démarrage, logique 0 = arrêt.|
|9|Impulsion démarrage|Le moteur démarre lorsqu’une impulsion est appliquée pendant<br>au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.|
|10|Inversion|Changer le sens de rotation de l’arbre moteur. Sélectionner<br>logique 1 pour inverser. Le signal d’inversion change seulement<br>le sens de rotation. Il n’active pas la fonction au démarrage.<br>Sélectionner les deux sens dans leP 5.8.1 Sens de rotation. La<br>fonction n’est pas active en boucle fermée process.|
|11|Démarrage avec inversion|Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil.<br>Aucun signal de démarrage n’est autorisé en même temps.|
|12|Marche sens horaire|Libère le mouvement antihoraire et autorise le sens horaire.|
|13|Marche sens antihoraire|Libère le mouvement horaire et autorise le sens antihoraire.|
|14|Jogging|À utiliser pour activer la vitesse de jogging. VoirP 5.9.2 Réf.<br>jogging 1.|
|15|Réf. prédéfinie active|Passe de consigne externe à référence prédéfinie et inversement.<br>Il est supposé que[1] Externe/prédéfiniea été sélectionné auP<br>5.5.3.5 Fonction référence. Logique 0 = référence externe active ;<br>Logique 1 = l’une des huit références prédéfinies est activée.|
|16|Réf. prédéfinie bit 0|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>64<br>.|
|17|Réf. prédéfinie bit 1|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>64<br>.|
|18|Réf. prédéfinie bit 2|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>64<br>.|
|19|Référence gelée|Geler la référence réelle qui sert de base et de condition préalable<br>à l’utilisation de[21] Accélérationet[22] Décélération. En<br>cas d’utilisation de[21] Accélérationou[22] Décélération, le<br>changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps<br>d’accél. rampe 2etP 5.5.4.10 Temps décél. rampe 2) dans la plage<br>0-P 5.5.3.3 Référence maximale.|

<span id="page-227"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|20|Sortie gelée|Geler la fréquence du moteur réelle (Hz) qui sert de base et de<br>condition préalable à l’utilisation de[21] Accélérationet[22]<br>Décélération. En cas d’utilisation de[21] Accélérationou[22]<br>Décélération, le changement de vitesse suit toujours la rampe 2 (P<br>5.5.4.9 Temps d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe<br>2) dans la plage 0-P 4.2.2.4 Fréquence nominale.<br>**Remarque :**Lorsque[20] Sortie geléeest actif, il n’est pas possible<br>d’arrêter le variateur de fréquence en réglant le signal sur[8]<br>Démarragesur bas. Arrêter le variateur de fréquence via une<br>borne programmée pour[2] Lâchageou[3] Roue libre NF.|
|21|Accélération|Sélectionner[21] Accélérationet[22] Décélérationpour<br>commander la vitesse d’accélération/de décélération de manière<br>digitale (motopotentiomètre). Pour activer cette fonction,<br>sélectionner[19] Référence geléeou[20] Sortie gelée. Lorsque<br>Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si<br>l’accélération/la décélération est activée pendant plus de 400 ms,<br>la référence résultante suit le réglage de rampe d’accélération/<br>décélérationP 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de<br>décél. rampe 2. VoirTableau<br>65<br>.|
|22|Décélération|Sélectionner[21] Accélérationet[22] Décélérationpour<br>commander la vitesse d’accélération/de décélération de manière<br>digitale (motopotentiomètre). Pour activer cette fonction,<br>sélectionner[19] Référence geléeou[20] Sortie gelée. Lorsque<br>Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si<br>l’accélération/la décélération est activée pendant plus de 400 ms,<br>la référence résultante suit le réglage de rampe d’accélération/<br>décélérationP 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de<br>décél. rampe 2. VoirTableau<br>65<br>.|
|23|Sélect.proc.bit 0|Sélectionner[23] Sélect.proc.bit 0pour choisir l’un des deux<br>process. Régler leP 6.6.1 Process actifsur[9] Multi process.|
|25|Démarrage et roue libre|Sélectionner[25] Démarrage et roue librepour un ordre de<br>démarrage ou un arrêt en roue libre. Logique 1=démarrage,<br>logique 0=arrêt en roue libre.|
|28|Rattrapage|Augmenter la valeur de référence en % (relative) définie auP<br>5.5.3.13 Gel delta progressif haut/bas. VoirTableau<br>65<br>.|
|29|Ralentis.|Réduire la valeur de référence en % (relative) définie auP 5.5.3.13<br>Gel delta progressif haut/bas. VoirTableau<br>65<br>.|
|34|Bit rampe 0|Permet de sélectionner l’une des 2 rampes disponibles.|
|45|Démarrage par impulsion inversé|Le moteur démarre en sens inverse lorsqu’une impulsion est<br>appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres<br>d’arrêt sont donnés.|
|51|Verrouillage externe|Cette fonction permet d’attribuer un défaut externe au variateur<br>de fréquence. Ce défaut est traité comme un défaut généré en<br>interne.|

![](../../_img/p0227-02.png){width=720px}

<span id="page-228"></span>

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|55|Augmenter pot. dig.|Signal d’augmentation transmis vers la fonction Potentiomètre<br>digital décrite dans le groupe de paramètres5.13 Potentiomètre<br>digital|
|56|Diminuer pot. dig.|Signal de diminution transmis vers la fonction Potentiomètre<br>digital décrite dans le groupe de paramètres5.13 Potentiomètre<br>digital|
|57|Effacer pot. dig.|Efface la référence du potentiomètre digital décrite dans le groupe<br>de paramètres5.13 Potentiomètre digital|
|60|Compteur A (augm.)|Entrée servant à l’incrémentation du compteur SLC A.|
|61|Compteur A (dimin.)|Entrée servant à la décrémentation du compteur SLC A.|
|62|Reset compteur A|Entrée servant à la réinitialisation du compteur A.|
|63|Compteur B (augm.)|Entrée servant à l’incrémentation du compteur SLC B.|
|64|Compteur B (dimin.)|Entrée servant à la décrémentation du compteur SLC B.|
|65|Reset compteur B|Entrée servant à la réinitialisation du compteur B.|
|101|Veille|L’application d’un signal place le variateur de fréquence en mode<br>veille.|

## P 9.4.1.5 Entrée DIG T17

Sélectionner la fonction dans la plage d’entrées digitales disponibles.

|**Valeur par défaut :**|14 [Jogging]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|513|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif|Pas de réaction aux signaux transmis à la borne.|
|1|Reset|Réinitialise le variateur de fréquence après une défaut/un arrêt.<br>Certains défauts ne peuvent pas être réinitialisés.|
|2|Roue libre inversée|Arrêt en roue libre, entrée inversée (NF). Le variateur de fréquence<br>laisse le moteur en mode libre. Logique 0⇒arrêt en roue libre.|
|3|Roue libre NF|Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur<br>en fonctionnement libre, puis le variateur est réinitialisé. Logique 0<br>⇒arrêt en roue libre. Logique 1 à logique 0⇒reset.|

<span id="page-229"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|4|Arrêt rapide (contact NF)|Entrée inversée (NF). Génère un arrêt en fonction du temps de<br>rampe d’arrêt rapide défini auP 5.7.7 Temps rampe arrêt rapide.<br>Lorsque le moteur est arrêté, l’arbre se trouve en fonctionnement<br>libre. Logique 0⇒Arrêt rapide.<br>**Remarque :**Lorsque le variateur atteint la limite de couple et qu’il<br>a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même.<br>Pour garantir que le variateur de fréquence s’arrête, configurer<br>une sortie digitale sur[27] Limite couple & arrêtet connecter cette<br>sortie digitale à une entrée digitale configurée comme roue libre.|
|5|Frein-CC NF|Entrée inversée pour freinage par injection de courant continu<br>(NF). Arrête le moteur par injection de courant CC durant un<br>certain temps. Voir les paramètresP 5.7.4 Courant frein CC %àP<br>5.7.5 Fréquence frein CC. La fonction n’est active que lorsque la<br>valeur duP 5.7.3 Temps de freinage CCdiffère de 0. Logique 0⇒<br>Freinage CC.|
|6|Arrêt NF|Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la<br>borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est<br>réalisé en fonction du temps de rampe sélectionné (P 5.5.4.9<br>Temps d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe 2).<br>**Remarque :**Lorsque le variateur atteint la limite de couple et qu’il<br>a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même.<br>Pour garantir que le variateur de fréquence s’arrête, configurer<br>une sortie digitale sur[27] Limite couple & arrêtet connecter cette<br>sortie digitale à une entrée digitale configurée comme roue libre.|
|8|Démarrage|Sélectionner Démarrage pour un ordre de démarrage/d’arrêt.<br>Logique 1 = démarrage, logique 0 = arrêt.|
|9|Impulsion démarrage|Le moteur démarre lorsqu’une impulsion est appliquée pendant<br>au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.|
|10|Inversion|Changer le sens de rotation de l’arbre moteur. Sélectionner<br>logique 1 pour inverser. Le signal d’inversion change seulement<br>le sens de rotation. Il n’active pas la fonction au démarrage.<br>Sélectionner les deux sens dans leP 5.8.1 Sens de rotation. La<br>fonction n’est pas active en boucle fermée process.|
|11|Démarrage avec inversion|Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil.<br>Aucun signal de démarrage n’est autorisé en même temps.|
|12|Marche sens horaire|Libère le mouvement antihoraire et autorise le sens horaire.|
|13|Marche sens antihoraire|Libère le mouvement horaire et autorise le sens antihoraire.|
|14|Jogging|À utiliser pour activer la vitesse de jogging.|
|15|Réf. prédéfinie active|Passe de consigne externe à référence prédéfinie et inversement.<br>Il est supposé que[1] Externe/prédéfiniea été sélectionné auP<br>5.5.3.5 Fonction référence. Logique 0 = référence externe active ;<br>Logique 1 = l’une des huit références prédéfinies est activée.|
|16|Réf. prédéfinie bit 0|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>65<br>.|

<span id="page-230"></span>

|**Numéro de**<br>|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|17|Réf. prédéfinie bit 1|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>65<br>.|
|18|Réf. prédéfinie bit 2|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>65<br>.|
|19|Référence gelée|Geler la référence réelle qui sert de base et de condition préalable<br>à l’utilisation de[21] Accélérationet[22] Décélération. En<br>cas d’utilisation de[21] Accélérationou[22] Décélération, le<br>changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps<br>d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe 2) dans la<br>plage 0-P 5.5.3.3 Référence maximale.|
|20|Sortie gelée|Geler la fréquence du moteur réelle (Hz) qui sert de base et de<br>condition préalable à l’utilisation de[21] Accélérationet[22]<br>Décélération. En cas d’utilisation de[21] Accélérationou[22]<br>Décélération, le changement de vitesse suit toujours la rampe 2 (P<br>5.5.4.9 Temps d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe<br>2) dans la plage 0-P 4.2.2.4 Fréquence nominale.<br>**Remarque :**Lorsque[20] Sortie geléeest actif, il n’est pas possible<br>d’arrêter le variateur de fréquence en réglant le signal sur[8]<br>Démarragesur bas. Arrêter le variateur de fréquence via une<br>borne programmée pour[2] Lâchageou[3] Roue libre NF.|
|21|Accélération|Sélectionner[21] Accélérationet[22] Décélérationpour<br>commander la vitesse d’accélération/de décélération de manière<br>digitale (motopotentiomètre). Pour activer cette fonction,<br>sélectionner[19] Référence geléeou[20] Sortie gelée. Lorsque<br>Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si<br>l’accélération/la décélération est activée pendant plus de 400 ms,<br>la référence résultante suit le réglage de rampe d’accélération/<br>décélérationP 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de<br>décél. rampe 2. VoirTableau<br>65<br>.|
|22|Décélération|Sélectionner[21] Accélérationet[22] Décélérationpour<br>commander la vitesse d’accélération/de décélération de manière<br>digitale (motopotentiomètre). Pour activer cette fonction,<br>sélectionner[19] Référence geléeou[20] Sortie gelée. Lorsque<br>Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si<br>l’accélération/la décélération est activée pendant plus de 400 ms,<br>la référence résultante suit le réglage de rampe d’accélération/<br>décélérationP 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de<br>décél. rampe 2. VoirTableau<br>65<br>.|
|23|Sélect.proc.bit 0|Sélectionner[23] Sélect.proc.bit 0pour choisir l’un des deux<br>process. Régler leP 6.6.1 Process actifsur[9] Multi process.|
|25|Démarrage et roue libre|Sélectionner[25] Démarrage et roue librepour un ordre de<br>démarrage ou un arrêt en roue libre. Logique 1=démarrage,<br>logique 0=arrêt en roue libre.|
|28|Rattrapage|Augmenter la valeur de référence en % (relative) définie auP<br>5.5.3.13 Gel delta progressif haut/bas. VoirTableau<br>65<br>.|

![](../../_img/p0230-02.png){width=701px}

<span id="page-231"></span>

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|29|Ralentis.|Réduire la valeur de référence en % (relative) définie auP 5.5.3.13<br>Gel delta progressif haut/bas. VoirTableau<br>65<br>.|
|34|Bit rampe 0|Permet de sélectionner l’une des 2 rampes disponibles.|
|45|Démarrage par impulsion inversé|Le moteur démarre en sens inverse lorsqu’une impulsion est<br>appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres<br>d’arrêt sont donnés.|
|51|Verrouillage externe|Cette fonction permet d’attribuer un défaut externe au variateur<br>de fréquence. Ce défaut est traité comme un défaut généré en<br>interne.|
|55|Augmenter pot. dig.|Signal d’augmentation transmis vers la fonction Potentiomètre<br>digital décrite dans le groupe de paramètres5.13 Potentiomètre<br>digital|
|56|Diminuer pot. dig.|Signal de diminution transmis vers la fonction Potentiomètre<br>digital décrite dans le groupe de paramètres5.13 Potentiomètre<br>digital|
|57|Effacer pot. dig.|Efface la référence du potentiomètre digital décrite dans le groupe<br>de paramètres5.13 Potentiomètre digital|
|60|Compteur A (augm.)|Entrée servant à l’incrémentation du compteur SLC A.|
|61|Compteur A (dimin.)|Entrée servant à la décrémentation du compteur SLC A.|
|62|Reset compteur A|Entrée servant à la réinitialisation du compteur A.|
|63|Compteur B (augm.)|Entrée servant à l’incrémentation du compteur SLC B.|
|64|Compteur B (dimin.)|Entrée servant à la décrémentation du compteur SLC B.|
|65|Reset compteur B|Entrée servant à la réinitialisation du compteur B.|
|101|Veille|L’application d’un signal place le variateur de fréquence en mode<br>veille.|

## P 9.4.1.6 Entrée DIG T18

Sélectionner la fonction dans la plage d’entrées digitales disponibles.

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|515|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif|Action sur les impulsions directionnelles positives (0). Les<br>systèmes PNP sont ramenés à la terre (GND).|
|1|Reset|Réinitialise le variateur de fréquence après une défaut/un arrêt.|
|||Certains défauts ne peuvent pas être réinitialisés.|

<span id="page-232"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|2|Roue libre inversée|Arrêt en roue libre, entrée inversée (NF). Le variateur de fréquence<br>laisse le moteur en mode libre. Logique 0⇒arrêt en roue libre.|
|3|Roue libre NF|Reset et arrêt en roue libre, entrée inversée (NF). Laisse le moteur<br>en fonctionnement libre, puis le variateur est réinitialisé. Logique 0<br>⇒arrêt en roue libre. Logique 1 à logique 0⇒reset.|
|4|Arrêt rapide (contact NF)|Entrée inversée (NF). Génère un arrêt en fonction du temps de<br>rampe d’arrêt rapide défini auP 5.7.7 Temps rampe arrêt rapide.<br>Lorsque le moteur est arrêté, l’arbre se trouve en fonctionnement<br>libre. Logique 0⇒Arrêt rapide.<br>**Remarque**: lorsque le variateur de fréquence est à la limite de<br>couple et qu’il a reçu un ordre d’arrêt, il est susceptible de ne pas<br>s’arrêter de lui-même. Pour garantir que le variateur de fréquence<br>s’arrête, configurer une sortie digitale sur[27] Limite couple<br>& arrêtet connecter cette sortie digitale à une entrée digitale<br>configurée comme roue libre.|
|5|Frein-CC NF|Entrée inversée pour freinage par injection de courant continu<br>(NF). Arrête le moteur par injection de courant CC durant un<br>certain temps. Voir les paramètresP 5.7.4 Courant frein CC %àP<br>5.7.5 Fréquence frein CC. La fonction n’est active que lorsque la<br>valeur duP 5.7.3 Temps de freinage CCdiffère de 0. Logique 0⇒<br>Freinage CC.|
|6|Arrêt NF|Fonction arrêt inversé. Génère une fonction d’arrêt lorsque la<br>borne sélectionnée passe du niveau logique 1 à 0. L’arrêt est<br>réalisé en fonction du temps de rampe sélectionné (P 5.5.4.9<br>Temps d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe 2).<br>**Remarque :**Lorsque le variateur atteint la limite de couple et qu’il<br>a reçu un ordre d’arrêt, il risque de ne pas s’arrêter de lui-même.<br>Pour garantir que le variateur de fréquence s’arrête, configurer<br>une sortie digitale sur[27] Limite couple & arrêtet connecter cette<br>sortie digitale à une entrée digitale configurée comme roue libre.|
|8|Démarrage|Sélectionner Démarrage pour un ordre de démarrage/d’arrêt.<br>Logique 1 = démarrage, logique 0 = arrêt.|
|9|Impulsion démarrage|Le moteur démarre lorsqu’une impulsion est appliquée pendant<br>au moins 4 ms. Il s’arrête lorsque des ordres d’arrêt sont donnés.|
|10|Inversion|Changer le sens de rotation de l’arbre moteur. Sélectionner<br>logique 1 pour inverser. Le signal d’inversion change seulement<br>le sens de rotation. Il n’active pas la fonction au démarrage.<br>Sélectionner les deux sens dans leP 5.8.1 Sens de rotation. La<br>fonction n’est pas active en boucle fermée process.|
|11|Démarrage avec inversion|Utilisé pour le démarrage/arrêt et pour l’inversion sur le même fil.<br>Aucun signal de démarrage n’est autorisé en même temps.|
|12|Marche sens horaire|Libère le mouvement antihoraire et autorise le sens horaire.|
|13|Marche sens antihoraire|Libère le mouvement horaire et autorise le sens antihoraire.|
|14|Jogging|À utiliser pour activer la vitesse de jogging. VoirP 5.9.2 Réf.<br>jogging 1.|

![](../../_img/p0232-02.png){width=701px}

<span id="page-233"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|15|Réf. prédéfinie active|Passe de consigne externe à référence prédéfinie et inversement.<br>Il est supposé que[1] Externe/prédéfiniea été sélectionné auP<br>5.5.3.5 Fonction référence. Logique 0 = référence externe active ;<br>Logique 1 = l’une des huit références prédéfinies est activée.|
|16|Réf. prédéfinie bit 0|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>65<br>.|
|17|Réf. prédéfinie bit 1|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>65<br>.|
|18|Réf. prédéfinie bit 2|Les bits de référence prédéfinie 0, 1 et 2 permettent de choisir<br>l’une des huit références prédéfinies. VoirTableau<br>65<br>.|
|19|Référence gelée|Geler la référence réelle qui sert de base et de condition préalable<br>à l’utilisation de[21] Accélérationet[22] Décélération. En<br>cas d’utilisation de[21] Accélérationou[22] Décélération, le<br>changement de vitesse suit toujours la rampe 2 (P 5.5.4.9 Temps<br>d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe 2) dans la<br>plage 0-P 5.5.3.3 Référence maximale.|
|20|Sortie gelée|Geler la fréquence du moteur réelle (Hz) qui sert de base et de<br>condition préalable à l’utilisation de[21] Accélérationet[22]<br>Décélération. En cas d’utilisation de[21] Accélérationou[22]<br>Décélération, le changement de vitesse suit toujours la rampe 2 (P<br>5.5.4.9 Temps d’accél. rampe 2etP 5.5.4.10 Temps de décél. rampe<br>2) dans la plage 0-P 4.2.2.4 Fréquence nominale.<br>**Remarque :**Lorsque[20] Sortie geléeest actif, il n’est pas possible<br>d’arrêter le variateur de fréquence en réglant le signal sur[8]<br>Démarragesur bas. Arrêter le variateur de fréquence via une<br>borne programmée pour[2] Lâchageou[3] Roue libre NF.|
|21|Accélération|Sélectionner[21] Accélérationet[22] Décélérationpour<br>commander la vitesse d’accélération/de décélération de manière<br>digitale (motopotentiomètre). Pour activer cette fonction,<br>sélectionner[19] Référence geléeou[20] Sortie gelée. Lorsque<br>Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si<br>l’accélération/la décélération est activée pendant plus de 400 ms,<br>la référence résultante suit le réglage de rampe d’accélération/<br>décélérationP 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de<br>décél. rampe 2. VoirTableau<br>65<br>.|
|22|Décélération|Sélectionner[21] Accélérationet[22] Décélérationpour<br>commander la vitesse d’accélération/de décélération de manière<br>digitale (motopotentiomètre). Pour activer cette fonction,<br>sélectionner[19] Référence geléeou[20] Sortie gelée. Lorsque<br>Accélération/Décélération est activé pendant moins de 400<br>ms, la référence résultante augmente/diminue de 0,1 %. Si<br>l’accélération/la décélération est activée pendant plus de 400 ms,<br>la référence résultante suit le réglage de rampe d’accélération/<br>décélérationP 5.5.4.9 Temps d’accél. rampe 2/P 5.5.4.10 Temps de<br>décél. rampe 2. VoirTableau<br>65<br>.|

<span id="page-234"></span>

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|23|Sélect.proc.bit 0|Sélectionner[23] Sélect.proc.bit 0ou[1] Sélect.proc.bit 1pour<br>choisir l’un des deux process. Régler leP 6.6.1 Process actifsur[9]<br>Multi process.|
|25|Démarrage et roue libre|Sélectionner[25] Démarrage et roue librepour un ordre de<br>démarrage ou un arrêt en roue libre. Logique 1=démarrage,<br>logique 0=arrêt en roue libre.|
|28|Rattrapage|Augmenter la valeur de référence en % (relative) définie auP<br>5.5.3.13 Gel delta progressif haut/bas. VoirTableau<br>65<br>.|
|29|Ralentis.|Réduire la valeur de référence en % (relative) définie auP 5.5.3.13<br>Gel delta progressif haut/bas. VoirTableau<br>65<br>.|
|32|Entrée impulsions|Le moteur démarre en sens inverse lorsqu’une impulsion est<br>appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres<br>d’arrêt sont donnés.|
|34|Bit rampe 0|Cette fonction permet d’attribuer un défaut externe au variateur<br>de fréquence. Ce défaut est traité comme un défaut généré en<br>interne.|
|45|Démarrage par impulsion inversé|Le moteur démarre en sens inverse lorsqu’une impulsion est<br>appliquée pendant au moins 4 ms. Il s’arrête lorsque des ordres<br>d’arrêt sont donnés.|
|46|Entrée impulsions PWM|Pour activer un signal d’impulsion de cycle d’utilisation variable<br>comme référence.|
|51|Verrouillage externe|Cette fonction permet d’attribuer un défaut externe au variateur<br>de fréquence. Ce défaut est traité comme un défaut généré en<br>interne.|
|55|Augmenter pot. dig.|Signal d’augmentation transmis vers la fonction Potentiomètre<br>digital décrite dans le groupe de paramètres5.13 Potentiomètre<br>digital|
|56|Diminuer pot. dig.|Signal de diminution transmis vers la fonction Potentiomètre<br>digital décrite dans le groupe de paramètres5.13 Potentiomètre<br>digital|
|57|Effacer pot. dig.|Efface la référence du potentiomètre digital décrite dans le groupe<br>de paramètres5.13 Potentiomètre digital|
|60|Compteur A (augm.)|Entrée servant à l’incrémentation du compteur SLC A.|
|61|Compteur A (dimin.)|Entrée servant à la décrémentation du compteur SLC A.|
|62|Reset compteur A|Entrée servant à la réinitialisation du compteur A.|
|63|Compteur B (augm.)|Entrée servant à l’incrémentation du compteur SLC B.|
|64|Compteur B (dimin.)|Entrée servant à la décrémentation du compteur SLC B.|
|65|Reset compteur B|Entrée servant à la réinitialisation du compteur B.|
|101|Veille|L’application d’un signal place le variateur de fréquence en mode<br>veille.|

<span id="page-235"></span>

![](../../_img/p0235-01.png){width=682px}

*Illustration 85: Durée entre les flancs d’impulsion*

## 7.9.2.2 T15 comme sortie digitale (indice de menu 9.4.2)

## P 9.4.2.1 Mode T15

Sélectionner [0] Entrée pour définir la borne 15 comme une entrée digitale. Sélectionner [1] Sortie pour définir la borne 15 comme une sortie digitale.

|**Valeur par défaut :**|0 [Entrée]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|501|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Entrée|Définit la borne 15 comme une entrée digitale.|
|1|Sortie|Définit la borne 15 comme une sortie digitale.|

## P 9.4.2.2 Sortie DIG T15

Sélectionner la fonction pour commander la sortie digitale.

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|530|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Inactif|Valeur par défaut de l’ensemble des sorties digitales.|
|1|Comm.prete|La carte de commande est prête.|
|2|Variateur prêt|Le variateur de fréquence est prêt à fonctionner et applique un<br>signal d’alimentation sur la carte de commande.|
|3|Var.prêt/mode distant|Le variateur de fréquence est prêt à fonctionner et est en mode<br>distant.|

![](../../_img/p0235-13.png){width=720px}

<span id="page-236"></span>

|**Numéro de**<br>|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|4|Attente/pas d’avert.|Appareil prêt à l’exploitation. Aucun ordre de démarrage ou<br>d’arrêt n’a été donné (démarrage/désactivé). Aucun avertissement<br>n’est actif.|
|5|Fonctionnement|Le moteur fonctionne et le couple à l’arbre est présent.|
|6|Fonction./pas d’avert.|Le moteur fonctionne et il n’y a pas d’avertissements.|
|7|F.dans gam/pas avert|Le moteur fonctionne dans les plages de courant et de vitesse<br>programmées aux paramètresP 4.6.4 Avertis. courant basàP 4.6.3<br>Avertis. courant haut. Il n’y a pas d’avertissements.|
|8|F.sur réf/pas avert.|Le moteur fonctionne à la vitesse de référence. Pas<br>d’avertissements.|
|9|Défaut|La sortie est activée par un défaut.|
|10|Défaut ou avertissement|La sortie est activée par un défaut ou un avertissement.|
|11|À la limite de couple|La limite de couple définie auP 5.10.1 Limite couple moteurouP<br>5.10.2 Limite couple régénérateura été dépassée.|
|12|Hors gamme courant|Le courant du moteur est hors de la plage définie auP 2.7.1 Limite<br>de courant de sortie %.|
|13|Courant inf. bas|Le courant du moteur est inférieur à celui défini auP 4.6.4 Avertis.<br>courant bas.|
|14|Courant sup. haut|Le courant du moteur est supérieur à celui défini auP 4.6.3 Avertis.<br>courant haut.|
|15|Hors plages de fréquences|La fréquence de sortie est en dehors de la plage de fréquences.|
|16|Vitesse inf. basse|La fréquence de sortie est inférieure à la valeur définie auP 4.6.2<br>Avertissement fréq. basse.|
|17|Vitesse sup. haute|La fréquence de sortie est supérieure à la valeur définie auP 4.6.1<br>Avertissement fréq. haute.|
|18|Hors plage retour|Le signal de retour est hors de la plage définie aux paramètresP<br>5.2.4 Avertis. retour basetP 5.2.3 Avertis. retour haut.|
|19|Inf.retour bas|Le retour est en dessous de la limite définie auP 5.2.4 Avertis.<br>retour bas.|
|20|Sup.retour haut|Le retour est au-dessus de la limite définie auP 5.2.3 Avertis.<br>retour haut.|
|21|Avertis. thermiq.|L’avertissement thermique s’allume lorsque la limite de<br>température est dépassée dans le moteur, le variateur de<br>fréquence, la résistance de freinage ou la thermistance.|
|22|Prêt,ss avert.therm|Le variateur de fréquence est prêt à fonctionner et il n’y a pas<br>d’avertissement de surtempérature.|
|23|Dist.Prêt,Pas Therm.|Le variateur de fréquence est prêt à fonctionner et est en mode<br>distant. Il n’y a pas d’avertissement de surtempérature.|
|24|Prt, tension OK|Le variateur de fréquence est prêt à fonctionner et la tension<br>réseau se situe dans la plage spécifiée.|

<span id="page-237"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|25|Sens arrière|Le moteur fonctionne (ou est prêt à fonctionner) dans le sens<br>horaire lorsque le niveau logique est 0 et dans le sens antihoraire<br>lorsque le niveau logique est 1. La sortie change lorsque le signal<br>d’inversion est appliqué.|
|26|Bus OK|Active un échange de données au niveau du port de<br>communication série (absence de temporisation).|
|27|Limite couple & arrêt|À utiliser lors d’un arrêt en roue libre et en condition de limite de<br>couple. Le signal a le niveau logique 0 si le variateur de fréquence,<br>en limite de couple, a reçu un signal d’arrêt.|
|28|Frein ss avertis.|Le frein est actif et il n’y a pas d’avertissements.|
|29|Frein prêt sans déf.|Le frein est prêt à l’exploitation et il n’y a pas de panne.|
|30|Défaut frein (IGBT)|La sortie est de niveau logique 1 en cas de court-circuit de l’IGBT<br>du frein. Cette fonction sert à protéger le variateur de fréquence<br>en cas de défaut sur les modules de freinage. Utiliser la sortie/le<br>relais pour couper la tension réseau du variateur de fréquence.|
|32|Commande de frein mécanique|Permet de piloter un frein mécanique externe.|
|36|Mot contrôle bit 11|Le bit 11 du mot de contrôle commande le relais.|
|37|Mot contrôle bit 12|Le bit 12 du mot de contrôle commande le relais.|
|40|Hors plage réf.|Cette option est active lorsque la vitesse réelle est hors des<br>réglages des paramètresP 5.2.2 Avertis. référence basseàP 5.2.1<br>Avertis. référence haute.|
|41|Inf. réf., bas|L’option est active lorsque la vitesse réelle est inférieure au réglage<br>de référence de la vitesse.|
|42|Sup. réf., haut|Cette option est active lorsque la vitesse réelle est supérieure au<br>réglage de référence de la vitesse.|
|45|Ctrl par bus|Contrôle la sortie via le bus de terrain. L’état de la sortie est défini<br>auP 9.4.6.1 Ctrl bus sortie dig.&relais. L’état de la sortie est<br>conservé en cas de temporisation du bus de terrain.|
|46|Ctrl bus/tempo. : Actif|Contrôle la sortie via le bus de terrain. L’état de la sortie est défini<br>auP 9.4.6.1 Ctrl bus sortie dig.&relais. En cas de temporisation du<br>bus, l’état de la sortie est réglé sur haut (Actif).|
|47|Ctrl bus/tempo. : Inactif|Contrôle la sortie via le bus de terrain. L’état de la sortie est défini<br>auP 9.4.6.1 Ctrl bus sortie dig.&relais. En cas de temporisation du<br>bus, l’état de la sortie est réglé sur bas (Inactif).|
|55|Sortie impulsions|Utiliser la borne 15 comme sortie impulsions.|
|56|Avertissement nettoyage radiateur, haut|Activé lorsque la température du radiateur n’est pas inférieure à la<br>valeur calculée. La valeur calculée est égale à la valeur maximale<br>du par.P 2.1.9 Température du radiateurmoins la valeur actuelle<br>duP 2.1.9 Température du radiateur.|
|60|Comparateur 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|61|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|62|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|

![](../../_img/p0237-02.png){width=720px}

<span id="page-238"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|63|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|64|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|65|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|70|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|71|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|72|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|73|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|74|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|75|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|80|Sortie digitale A|VoirP 8.4.6.2 Action. La sortie augmente dès que l’action logique<br>avancée[38] Déf. sort. dig. A hautest exécutée. La sortie diminue<br>dès que l’action logique avancée[32] Déf. sort. dig. A basest<br>exécutée.|
|81|Sortie digitale B|VoirP 8.4.6.2 Action. La sortie augmente dès que l’action logique<br>avancée[39] Déf. sort. dig. B hautest exécutée. La sortie diminue<br>dès que l’action logique avancée[33] Déf. sort. dig. B basest<br>exécutée.|
|160|Pas de défaut|La sortie est haute en l’absence de défaut.|
|161|Fonct. inversé|La sortie est haute dès lors que le variateur de fréquence<br>fonctionne dans le sens antihoraire (produit logique des bits d’état<br>fonct. ET inversé).|
|165|Référence locale act.|La sortie est haute dès lors que la référence locale est activée.|
|166|Réf.dist.active|La sortie est haute dès lors que la référence distante est activée.|
|167|Ordre dém. actif|La sortie est haute dès lors qu’il existe un ordre de démarrage actif<br>et qu’aucun ordre d’arrêt n’est actif.|
|168|Variateur en mode local|La sortie est haute dès lors que le variateur de fréquence est en<br>mode local.|
|169|Variateur en mode distant|La sortie est haute dès lors que le variateur de fréquence est en<br>mode distant.|
|193|Mode veille|Le variateur de fréquence/système est passé en mode veille.|
|194|Fonction perte de charge|Une perte de charge est détectée.|

## P 9.4.2.3 T15 DO, retard ON

Saisir la temporisation avant que la sortie digitale ne s’allume.

|**Valeur par défaut :**|0,01|**Type de paramètre :**|Plage (0,00-600,00)|
|---|---|---|---|
|**Numéro de**|534|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

## P 9.4.2.4 T15 DO, retard OFF

<span id="page-239"></span>

Saisir la temporisation avant que la sortie digitale ne s’éteigne.

|**Valeur par défaut :**|0,01|**Type de paramètre :**|Plage (0,00-600,00)|
|---|---|---|---|
|**Numéro de**|535|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

## 7.9.2.3 Relais (indice de menu 9.4.3) P 9.4.3.1 Fonction relais

Choisir fonct° pour contrôler les relais sortie.

|**Valeur par défaut :**|9|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|540|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|0|Inactif|Valeur par défaut de l’ensemble des sorties digitales.|
|1|Comm.prete|La carte de commande est prête.|
|2|Variateur prêt|Le variateur de fréquence est prêt à fonctionner et applique un<br>signal d’alimentation sur la carte de commande.|
|3|Var.prêt/mode distant|Le variateur de fréquence est prêt à fonctionner et est en mode<br>distant.|
|4|Attente/pas d’avert.|Appareil prêt à l’exploitation. Aucun ordre de démarrage ou<br>d’arrêt n’a été donné (démarrage/désactivé). Aucun avertissement<br>n’est actif.|
|5|Fonctionnement|Le moteur fonctionne et le couple à l’arbre est présent.|
|6|Fonction./pas d’avert.|Le moteur fonctionne et il n’y a pas d’avertissements.|
|7|F.dans gam/pas avert|Le moteur fonctionne dans les plages de courant et de vitesse<br>programmées aux paramètresP 4.6.4 Avertis. courant basàP 4.6.3<br>Avertis. courant haut. Il n’y a pas d’avertissements.|
|8|F.sur réf/pas avert.|Le moteur fonctionne à la vitesse de référence. Pas<br>d’avertissements.|
|9|Défaut|La sortie est activée par un défaut.|
|10|Défaut ou avertissement|La sortie est activée par un défaut ou un avertissement.|
|11|À la limite de couple|La limite de couple définie auP 5.10.1 Limite couple moteurouP<br>5.10.2 Limite couple régénérateura été dépassée.|
|12|Hors gamme courant|Le courant du moteur est hors de la plage définie auP 2.7.1 Limite<br>de courant de sortie %.|
|13|Courant inf. bas|Le courant du moteur est inférieur à celui défini auP 4.6.4 Avertis.<br>courant bas.|

<span id="page-240"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|14|Courant sup. haut|Le courant du moteur est supérieur à celui défini auP 4.6.3 Avertis.<br>courant haut.|
|15|Hors plages de fréquences|La fréquence de sortie est en dehors de la plage de fréquences.|
|16|Vitesse inf. basse|La fréquence de sortie est inférieure à la valeur définie auP 4.6.2<br>Avertissement fréq. basse.|
|17|Vitesse sup. haute|La fréquence de sortie est supérieure à la valeur définie auP 4.6.1<br>Avertissement fréq. haute.|
|18|Hors plage retour|Le signal de retour est hors de la plage définie aux paramètresP<br>5.2.4 Avertis. retour basetP 5.2.3 Avertis. retour haut.|
|19|Inf.retour bas|Le retour est en dessous de la limite définie auP 5.2.4 Avertis.<br>retour bas.|
|20|Sup.retour haut|Le retour est au-dessus de la limite définie auP 5.2.3 Avertis.<br>retour haut.|
|21|Avertis. thermiq.|L’avertissement thermique s’allume lorsque la limite de<br>température est dépassée dans le moteur, le variateur de<br>fréquence, la résistance de freinage ou la thermistance.|
|22|Prêt,ss avert.therm|Le variateur de fréquence est prêt à fonctionner et il n’y a pas<br>d’avertissement de surtempérature.|
|23|Dist.Prêt,Pas Therm.|Le variateur de fréquence est prêt à fonctionner et est en mode<br>distant. Il n’y a pas d’avertissement de surtempérature.|
|24|Prt, tension OK|Le variateur de fréquence est prêt à fonctionner et la tension<br>réseau se situe dans la plage spécifiée.|
|25|Sens arrière|Le moteur fonctionne (ou est prêt à fonctionner) dans le sens<br>horaire lorsque le niveau logique est 0 et dans le sens antihoraire<br>lorsque le niveau logique est 1. La sortie change lorsque le signal<br>d’inversion est appliqué.|
|26|Bus OK|Active un échange de données au niveau du port de<br>communication série (absence de temporisation).|
|27|Limite couple & arrêt|À utiliser lors d’un arrêt en roue libre et en condition de limite de<br>couple. Le signal a le niveau logique 0 si le variateur de fréquence,<br>en limite de couple, a reçu un signal d’arrêt.|
|28|Frein ss avertis.|Le frein est actif et il n’y a pas d’avertissements.|
|29|Frein prêt sans déf.|Le frein est prêt à l’exploitation et il n’y a pas de panne.|
|30|Défaut frein (IGBT)|La sortie est de niveau logique 1 en cas de court-circuit de l’IGBT<br>du frein. Cette fonction sert à protéger le variateur de fréquence<br>en cas de défaut sur les modules de freinage. Utiliser la sortie/le<br>relais pour couper la tension réseau du variateur de fréquence.|
|32|Commande de frein mécanique|Permet de piloter un frein mécanique externe.|
|36|Mot contrôle bit 11|Le bit 11 du mot de contrôle commande le relais.|
|37|Mot contrôle bit 12|Le bit 12 du mot de contrôle commande le relais.|

<span id="page-241"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|40|Hors plage réf.|Cette option est active lorsque la vitesse réelle est hors des<br>réglages des paramètresP 5.2.2 Avertis. référence basseàP 5.2.1<br>Avertis. référence haute.|
|41|Inf. réf., bas|L’option est active lorsque la vitesse réelle est inférieure au réglage<br>de référence de la vitesse.|
|42|Sup. réf., haut|Cette option est active lorsque la vitesse réelle est supérieure au<br>réglage de référence de la vitesse.|
|45|Ctrl par bus|Contrôle la sortie via le bus de terrain. L’état de la sortie est défini<br>auP 9.4.6.1 Ctrl bus sortie dig.&relais. L’état de la sortie est<br>conservé en cas de temporisation du bus de terrain.|
|46|Ctrl bus/tempo. : Actif|Contrôle la sortie via le bus de terrain. L’état de la sortie est défini<br>auP 9.4.6.1 Ctrl bus sortie dig.&relais. En cas de temporisation du<br>bus, l’état de la sortie est réglé sur haut (Actif).|
|47|Ctrl bus/tempo. : Inactif|Contrôle la sortie via le bus de terrain. L’état de la sortie est défini<br>auP 9.4.6.1 Ctrl bus sortie dig.&relais. En cas de temporisation du<br>bus, l’état de la sortie est réglé sur bas (Inactif).|
|55|Sortie impulsions|Utiliser la borne 15 comme sortie impulsions.|
|56|Avertissement nettoyage radiateur, haut|Activé lorsque la température du radiateur n’est pas inférieure à la<br>valeur calculée. La valeur calculée est égale à la valeur maximale<br>du par.P 2.1.9 Température du radiateurmoins la valeur actuelle<br>duP 2.1.9 Température du radiateur.|
|60|Comparateur 0|Utiliser le résultat du comparateur 0 dans la règle logique.|
|61|Comparator 1|Utiliser le résultat du comparateur 1 dans la règle logique.|
|62|Comparator 2|Utiliser le résultat du comparateur 2 dans la règle logique.|
|63|Comparator 3|Utiliser le résultat du comparateur 3 dans la règle logique.|
|64|Comparator 4|Utiliser le résultat du comparateur 4 dans la règle logique.|
|65|Comparator 5|Utiliser le résultat du comparateur 5 dans la règle logique.|
|70|Logic rule 0|Utiliser le résultat de la règle logique 0 dans la règle logique.|
|71|Logic rule 1|Utiliser le résultat de la règle logique 1 dans la règle logique.|
|72|Logic rule 2|Utiliser le résultat de la règle logique 2 dans la règle logique.|
|73|Logic rule 3|Utiliser le résultat de la règle logique 3 dans la règle logique.|
|74|Logic rule 4|Utiliser le résultat de la règle logique 4 dans la règle logique.|
|75|Logic rule 5|Utiliser le résultat de la règle logique 5 dans la règle logique.|
|80|Sortie digitale A|VoirP 8.4.6.2 Action. La sortie augmente dès que l’action logique<br>avancée[38] Déf. sort. dig. A hautest exécutée. La sortie diminue<br>dès que l’action logique avancée[32] Déf. sort. dig. A basest<br>exécutée.|
|81|Sortie digitale B|VoirP 8.4.6.2 Action. La sortie augmente dès que l’action logique<br>avancée[39] Déf. sort. dig. B hautest exécutée. La sortie diminue<br>dès que l’action logique avancée[33] Déf. sort. dig. B basest<br>exécutée.|

![](../../_img/p0241-02.png){width=720px}

<span id="page-242"></span>

|**Numéro de**||**Nom de la sélection**||**Description de la sélection**|
|---|---|---|---|---|
|**sélection**|||||
|160||Pas de défaut||La sortie est haute en l’absence de défaut.|
|161||Fonct. inversé||La sortie est haute dès lors que le variateur de fréquence<br>fonctionne dans le sens antihoraire (produit logique des bits d’état<br>fonct. ET inversé).|
|165||Référence locale act.||La sortie est haute dès lors que la référence locale est activée.|
|166||Réf.dist.active||La sortie est haute dès lors que la référence distante est activée.|
|167||Ordre dém. actif||La sortie est haute dès lors qu’il existe un ordre de démarrage actif<br>et qu’aucun ordre d’arrêt n’est actif.|
|168||Variateur en mode local||La sortie est haute dès lors que le variateur de fréquence est en<br>mode local.|
|169||Variateur en mode distant||La sortie est haute dès lors que le variateur de fréquence est en<br>mode distant.|
|193||Mode veille||Le variateur de fréquence/système est passé en mode veille.|
|194<br>P 9.4.3.2 Rela<br>Saisir le délai|is, reta<br>d’activat|Fonction perte de charge<br>rd ON<br>ion des relais.||Une perte de charge est détectée.|
|**Valeur par d**|**éfaut :**|0,01||**Type de paramètre :**<br>Plage (0,00-600,00)|
|**Numéro de**||541||**Unité :**<br>s|
|**paramètre :**|||||
|**Type de don**|**nées :**|uint16||**Type d’accès :**<br>Lecture/écriture|
|Événement<br>sélectionné|||0bk137.10||
|Sortie relais|||e3||
||P 9.4.3.2<br>retard|Relais<br>ON<br>P 9.4.3.3 Relais<br>retard OFF|||
|Événement<br>sélectionné|||||
|Sortie relais|||||
||P 9.4.3.2<br>retard|Relais<br>ON|||

## P 9.4.3.2 Relais, retard ON

Saisir le délai d’activation des relais.

**Illustration 86: Relais, retard ON**

## P 9.4.3.3 Relais, retard OFF

Saisir le délai de désactivation des relais. Voir P 9.4.3.1 Fonction relais. Si la condition Événement sélectionné est modifiée avant l’expiration d’une temporisation, la sortie relais n’est pas affectée.

**Valeur par défaut :** 0,01 **Type de paramètre :** Plage (0,00-600,00)

<span id="page-243"></span>

![](../../_img/p0243-01.png){width=696px}

**Illustration 87: Relais, retard OFF**

## 7.9.2.4 T18 comme entrée impulsions (indice de menu 9.4.4)

Paramètres d’entrées impulsions servant à définir une fenêtre adaptée à la zone de référence des impulsions (configuration mise à

l’échelle et filtre pour entrées impulsions). Les bornes d’entrée 18 agissent comme des entrées de référence de fréquence. Régler la borne 18 (P 9.4.1.6 Entrée DIG T18) sur [32] Entrée impulsions.

![](../../_img/p0243-06.png){width=682px}

*Illustration 88: Entrée impulsions*

## P 9.4.4.1 F.haut. born.18

Saisir la fréquence haute correspondant à la vitesse de l’arbre moteur max. (c.-à-d. la valeur de référence haute) au P 9.4.4.3 Val.ret./ Réf.haut.born.18

|**Valeur par défaut :**|32000|**Type de paramètre :**|Plage (1-32000)|
|---|---|---|---|
|**Numéro de**|556|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint 32|**Type d’accès :**|Lecture/écriture|

## P 9.4.4.2 F.bas born.18

Saisir la fréquence basse correspondant à la vitesse de l’arbre moteur min. (c.-à-d. la valeur de référence basse) au P 9.4.4.4 Val.ret./ réf.bas.born.18

|**Valeur par défaut :**|4|**Type de paramètre :**|Plage (0-31999)|
|---|---|---|---|
|**Numéro de**|555|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0243-13.png){width=720px}

<span id="page-244"></span>

## P 9.4.4.3 Val.ret./réf.haut.born.18

Saisir la valeur de référence élevée pour la vitesse de l’arbre moteur et la valeur de signal de retour élevée.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (-4999,000-4999,000)|
|---|---|---|---|
|**Numéro de**|558|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

## P 9.4.4.4 Val.ret./réf.bas.born.18

Saisir la valeur de référence basse pour la vitesse de l’arbre moteur et la valeur du signal de retour basse.

|**Valeur par défaut :**|0.000|**Type de paramètre :**|Plage (-4999,000-4999,000)|
|---|---|---|---|
|**Numéro de**|557|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture/écriture|

## P 9.4.4.5 Constante tps filtrage T18

Saisir la constante du temps du filtre d’impulsions. Le filtre passe-bas atténue les oscillations du signal de retour provenant de la commande et en réduit l’influence. Cela présente un avantage, par exemple, en cas de forte perturbation du signal.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (1-1000)|
|---|---|---|---|
|**Numéro de**|559|**Unité :**|ms|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

## Signal d’impulsion de cycle d’utilisation variable en tant qu’entrée

L’entrée impulsion normale a un cycle d’utilisation fixe de 50 %. Pour activer le signal d’impulsion de cycle d’utilisation variable comme référence, la borne 18 doit être réglée sur le signal d’impulsion de cycle d’utilisation variable en tant qu’entrée. P 9.4.1.6 Entrée DIG T18 doit être réglé sur [46] Entrée impulsions PWM. Sélectionner [8] Entrée fréquence 18 pour les paramètres associés à la source de référence P 5.5.3.x. La plage de fréquence de l’entrée impulsion est comprise entre 1 Hz et 1 kHz.

Le paramètre P 9.4.4.6 Polarité PWM T18 permet de sélectionner la polarité du signal d’entrée impulsion. Sélectionner [0] Positif pour les impulsions directionnelles positives. Sélectionner [1] Négatif pour les impulsions directionnelles négatives. P 9.4.4.7 T18 Utilisation élevée est le cycle d’utilisation de l’impulsion correspondant à la valeur de référence haute au P 9.4.4.3 Val.ret./réf.haut.born.18 P 9.4.4.8 T18 Utilisation faible est le cycle d’utilisation de l’impulsion correspondant à la valeur de référence basse au P 9.4.4.4 Val.ret./ réf.bas.born.18 .

## P 9.4.4.6 Polarité PWM T18

Lorsque le signal d’impulsion de cycle d’utilisation variable est défini comme référence, utiliser ce paramètre pour sélectionner la polarité PWM activée. Sélectionner [0] Positif pour les impulsions directionnelles positives. Sélectionner [1] Négatif pour les impulsions directionnelles négatives.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|505|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

<span id="page-245"></span>

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Positif|
|1|Négatif|

## P 9.4.4.7 T18 Utilisation élevée

Lorsque le signal d’impulsion de cycle d’utilisation variable est défini comme référence, utiliser ce paramètre pour saisir le taux d’utilisation élevé (%) de l’entrée impulsions PWM qui correspond à la valeur de référence haute au P 9.4.4.3 Val.ret./réf.haut.born.18 .

|**Valeur par défaut :**|5000|**Type de paramètre :**|Plage (100-10000)|
|---|---|---|---|
|**Numéro de**|507|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

## P 9.4.4.8 T18 Utilisation faible

Lorsque le signal d’impulsion de cycle d’utilisation variable est défini comme référence, utiliser ce paramètre pour saisir le taux d’utilisation bas (%) de l’entrée impulsions PWM qui correspond à la valeur de référence basse au P 9.4.4.4 Val.ret./réf.bas.born.18 .

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-9900)|
|---|---|---|---|
|**Numéro de**|506|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

## 7.9.2.5 T15 comme sortie impulsions (indice de menu 9.4.5)

## P 9.4.5.1 Fréq.puls./S.born.15

Sélectionner la sortie souhaitée à la borne 15.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|560|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Inactif|
|45|Ctrl par bus|
|48|Ctrl bus, tempo.|
|100|Fréquence de sortie|
|101|Référence|
|102|Retour|
|103|Courant du moteur|
|104|Couple rel./limit|
|105|Couple rel./nominal|
|106|Puissance|

![](../../_img/p0245-14.png){width=720px}

<span id="page-246"></span>

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|107|Vitesse|
|109|Fréquence de sortie maximale|
|113|Sortie verr. PID|

## P 9.4.5.2 Fréq. max. sortie impulsions T15

Régler la fréquence maximale de la borne 15, correspondant à la variable de sortie définie au paramètre 9.4.5.1 Fréq.puls./S.born.15.

|**Valeur par défaut :**|5000|**Type de paramètre :**|Plage (4-32000)|
|---|---|---|---|
|**Numéro de**|562|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

## 7.9.2.6 Ctrl par bus (indice de menu 9.4.6)

## P 9.4.6.1 Ctrl bus sortie dig.&relais

Ce paramètre commande l’état des sorties digitales et des relais contrôlés par le bus. Une logique 1 indique que la sortie est haute ou active. Une logique 0 indique que la sortie est basse ou inactive.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|590|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

**Tableau 66: Description des bits**

|**Bit**|**Nom de bit**|
|---|---|
|bit 0|Sortie digitale borne 15|
|Bits 1 à 3|Réservé|
|Bit 4|Borne sortie relais 1|
|Bits 6 à 23|Réservé|
|Bit 24|Réservé|
|Bits 26 à 31|Réservé|

## P 9.4.6.2 Ctrl bus sortie impulsions T15

Régler la fréquence de sortie transmise à la borne de sortie 15 lorsque la borne est configurée comme [45] Ctrl par bus au P 9.4.5.1 Fréq.puls./S.born.15.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0,00-100,00)|
|---|---|---|---|
|**Numéro de**|593|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

## P 9.4.6.3 Tempo prédéfinie sortie impulsions T15

Régler la fréquence de sortie transmise à la borne de sortie 15 lorsque la borne est configurée comme [48] Bus Ctrl, tempo au P 9.4.5.1 Fréq.puls./S.born.15 et qu’une temporisation est détectée.

<span id="page-247"></span>

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0,00-100,00)|
|---|---|---|---|
|**Numéro de**|594|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|
