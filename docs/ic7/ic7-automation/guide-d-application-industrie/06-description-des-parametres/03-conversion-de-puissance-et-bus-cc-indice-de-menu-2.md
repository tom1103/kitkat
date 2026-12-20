# 6.3 Conversion de puissance et bus CC (indice de menu 2)

## 6.3.1 Vue d’ensemble de la conversion de puissance et du bus CC

Ce groupe de paramètres contient les paramètres de configuration, de surveillance et de commande de la conversion de puissance du variateur. Le groupe permet à l’utilisateur de configurer les réglages de protection du module de puissance et les réglages du redresseur, du bus CC et de l’onduleur.

## 6.3.2 État conversion de puissance et bus CC (indice de menu 2.1)

#### P 2.1.1 Tension nominale de l’unité

Indique le réglage de la tension nominale résultant du réglage du paramètre « 2.2.1.1 Classe de tension de l’unité ».

|**Valeur par défaut :**|400|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|2830|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 2.1.2 Courant nominal de l’unité

Affiche le courant nominal de l’unité.

|**Valeur par défaut :**|23|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|2831|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 2.1.3 Tension bus CC

Affiche la tension réelle du bus CC.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9044|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**<br>**2.1.7 Puissance d**<br>ffiche la puissance ré|REAL<br>**u bus CC**<br>elle du bus CC.|**Type d’accès :**|Lecture seule|
|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**|5117|**Unité :**|kW|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 2.1.7 Puissance du bus CC

Affiche la puissance réelle du bus CC.

#### P 2.1.10 Courant RMS de la phase U

Indique le courant RMS de la phase U.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9020|**Unité :**|A|
|**paramètre :**||||

![](../_img/p0091-20.png){width=701px}

<span id="page-92"></span>

|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|
|---|---|---|---|
|**2.1.11 Courant R**<br>ndique le courant RM<br>**Valeur par défaut :**|**MS de la phase V**<br>S de la phase V.<br>NA|**Type de paramètre :**|Plage (0 à \*)|
|**Numéro de**|9021|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 2.1.11 Courant RMS de la phase V

Indique le courant RMS de la phase V.

#### P 2.1.12 Courant RMS de la phase W

Indique le courant RMS de la phase W.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à \*)|
|---|---|---|---|
|**Numéro de**|9022|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 2.1.14 Limite actuelle relative de courant de sortie

Indique la limite actuelle du courant de sortie par rapport au courant nominal du moteur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 300)|
|---|---|---|---|
|**Numéro de**|2700|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 2.1.15 Température du radiateur

Indique la température du radiateur du module de puissance.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (-50 à 200)|
|---|---|---|---|
|**Numéro de**|2950|**Unité :**|°C|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 2.1.16 Vitesse du ventilateur principal

Indique la vitesse du ventilateur de refroidissement principal.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 32767)|
|---|---|---|---|
|**Numéro de**|2931|**Unité :**|tr/min|
|**paramètre :**||||
|**Type de données :**|INT|**Type d’accès :**|Lecture seule|

#### P 2.1.17 Vitesse du ventilateur interne

Indique la vitesse du ventilateur de refroidissement interne.

|**Valeur par défaut :**<br>NA<br>**Type de paramètre :**|Plage (0 à 32767)|
|---|---|

<span id="page-93"></span>

|**Numéro de**|2926|**Unité :**|tr/min|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**|INT|**Type d’accès :**|Lecture seule|

#### P 2.1.18 Capacité de puissance

Indique la capacité de puissance du variateur en pourcentage. La valeur est dérivée du nombre de modules de puissance actifs par rapport au nombre de modules de puissance nominaux du variateur.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|2836|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

#### P 2.1.19 Sortie température du radiateur

Sélectionner la sortie indiquant si la température du radiateur se trouve dans la plage définie.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>2312|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

#### P 2.1.20 Sortie de tension du bus CC du variateur

Sélectionner la sortie indiquant si la tension du bus CC est dans la plage définie.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>2311|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

## 6.3.3 Réglages du module de puissance (indice de menu 2.2)

### 6.3.3.1 Réglages généraux (indice de menu 2.2.1)

#### P 2.2.1.1 Classe de tension de l’unité

Sélectionner la classe de tension de l’unité pour optimiser les performances du variateur.

|**Valeur par défaut :**|\*|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2832|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

<span id="page-94"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|1|Plage de tension faible|Classe 1 – Plage de tension faible.|
|2|Plage de tension moyenne|Classe 2 – Plage de tension moyenne.|
|3|Plage de haute tension|Classe 3 – Plage de haute tension.|

#### P 2.2.1.2 Mode de surcharge

Sélectionner le mode de surcharge.

|**Valeur par défaut :**|\*|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2833|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

Voici les sélections pour le paramètre.

|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|0|Automatique|Combinaison de surcharge élevée et faible. Le variateur démarre<br>en cas de surcharge élevée, mais passe en surcharge faible<br>pendant un certain temps à une charge trop élevée.|
|1|Surcharge faible (LO)|Fonctionnement en surcharge faible (LO). Fournit un courant de<br>surcharge pouvant atteindre 110 %.|
|2|Surcharge élevée (HO1)|Fonctionnement en surcharge élevée (HO1). Fournit un courant de<br>surcharge plus élevé jusqu’à 160 % pour l’accélération.|
|3|Surcharge élevée, augmentation de l'usage<br>(HO2)|Fonctionnement en surcharge élevée, usage intensif (HO2).<br>Fournit un courant de surcharge plus élevé avec des temps de<br>cycle plus courts.|

#### P 2.2.1.3 Limite du courant de sortie

Configurer la limite du courant de sortie par rapport au courant nominal du moteur indiqué sur la plaque signalétique.

|**Valeur par défaut :**|150|**Type de paramètre :**|Plage (0 à 999)|
|---|---|---|---|
|**Numéro de**|1325|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 2.2.1.5 Mode d’alimentation

Sélectionner le mode d’alimentation.

|**Valeur par défaut :**|0 (CA)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1328|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

<span id="page-95"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|CA|Le variateur est alimenté par le réseau CA.|
|1|CC|Le variateur est alimenté par les bornes CC.|

#### P 2.2.1.6 Masque d’activation du module de puissance

Sélectionner les modules de puissance mis en service à activer. La valeur est donnée par bit pour chaque unité. Le bit 0 correspond au premier port de la carte Star et le bit 15 au 16e port, etc.

|**Valeur par défaut :**|65535|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|2835|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|WORD|**Type d’accès :**|Lecture/Écriture conditionnelle|

#### P 2.2.1.7 Mode filtre bus CC HF

Sélectionner le mode du filtre haute fréquence dans le bus CC.

|**Valeur par défaut :**|\*|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2944|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Filtre inactif|Le filtre est inactif.|
|1|Filtre actif|Le filtre est actif.|
|2|Le filtre correspond à la sélection du type<br>de réseau|Le filtre est configuré en fonction du type de réseau sélectionné.|

#### P 2.2.1.8 Limite de puissance mode moteur

Configurer la limite de puissance du moteur en % de la puissance nominale du moteur.

|**Valeur par défaut :**|300|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|1814|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 2.2.1.9 Limite de puissance mode générateur

Configurer la limite de puissance en mode générateur en % de la puissance nominale du moteur.

|**Valeur par défaut :**|300|**Type de paramètre :**|Plage (0 à 1000)|
|---|---|---|---|
|**Numéro de**|1815|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 2.2.1.12 Entrée de la mise à l'échelle de la limite de courant

<span id="page-96"></span>

Sélectionner l’entrée pour la mise à l’échelle de la limite de courant de sortie entre 0 % et 100 % de la limite de courant définie. Désactivé équivaut à 100 %.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>1322|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

#### P 2.2.1.13 Réponse limite de courant de sortie

Sélectionner la réponse au fonctionnement à la limite de courant une fois le retard défini.

|**Valeur par défaut :**|0 (Pas de réponse)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2359|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|1|Info|L’événement est enregistré dans le journal des événements.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 2.2.1.14 Temporisation limite de courant de sortie

Configurer la temporisation avant déclenchement de la réponse sélectionnée une fois que le variateur a atteint la limite de courant.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 65000)|
|---|---|---|---|
|**Numéro de**|2360|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 2.2.1.15 Réponse limite de puissance mode moteur

Sélectionner la réponse au fonctionnement à la limite de puissance après le retard défini.

|**Valeur par défaut :**|0 (Pas de réponse)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2366|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|1|Info|L’événement est enregistré dans le journal des événements.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

![](../_img/p0096-17.png){width=702px}

<span id="page-97"></span>

#### P 2.2.1.16 Temporisation limite de puissance mode moteur

Configurer la temporisation avant déclenchement de la réponse sélectionnée une fois que le variateur a atteint la limite de puissance.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 65000)|
|---|---|---|---|
|**Numéro de**|2364|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 2.2.1.17 Réponse limite de puissance mode générateur

Sélectionner la réponse au fonctionnement à la limite de puissance après le retard défini.

|**Valeur par défaut :**|0 (Pas de réponse)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2367|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|1|Info|L’événement est enregistré dans le journal des événements.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 2.2.1.18 Temporisation limite de puissance mode générateur

Configurer la temporisation avant déclenchement de la réponse sélectionnée une fois que le variateur a atteint la limite de puissance.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 65000)|
|---|---|---|---|
|**Numéro de**|2365|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### 6.3.3.2 Contrôle du ventilateur de refroidissement (indice de menu 2.2.2)

#### P 2.2.2.1 Vit. min. ventilateur principal

Configurer la vitesse min. du ventilateur de refroidissement principal.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|---|
|**Numéro de**|2932|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

#### P 2.2.2.2 Vitesse min. ventilateur interne

Configurer la vitesse minimale du ventilateur de refroidissement interne.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Plage (0 à 100)|
|---|---|---|
|**Numéro de**<br>2928|**Unité :**|%|
|**paramètre :**|||

![](../_img/p0097-20.png){width=701px}

<span id="page-98"></span>

|**Type de données :**<br>REAL|**Type d’accès :**|Lecture/écriture|
|---|---|---|

#### P 2.2.2.3 Réponse défaillance ventilateur principal

Sélectionner la réponse du variateur en cas de défaillance du ventilateur principal.

|**Valeur par défaut :**|3 (Avertissement)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2939|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 2.2.2.4 Réponse défaillance du ventilateur interne

Sélectionner la réponse du variateur en cas de défaillance du ventilateur interne.

|**Valeur par défaut :**|3 (Avertissement)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2940|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 2.2.2.5 Mode d’exploitation du ventilateur principal

Sélectionner le mode d’exploitation du ventilateur principal.

|**Valeur par défaut :**|0 (Fonctionnement standard)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2949|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0098-16.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Fonctionnement standard||
|1|Acoustique réduite||
|2|Fonctionnement du refroidisseur||

![](../_img/p0098-19.png){width=702px}

<span id="page-99"></span>

## 6.3.4 Protection (indice de menu 2.3)

### 6.3.4.1 Réglages (indice de menu 2.3.1)

#### P 2.3.1.1 Réessayer après un défaut

Active la fonctionnalité de réessai (sous-tension) après un défaut.

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2927|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0099-07.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

#### P 2.3.1.2 Mode de déclassement intelligent

Sélectionner le niveau de déclassement en cas de dépassement des limites opérationnelles nominales du variateur.

|**Valeur par défaut :**|0 (Déclassement maximal)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2345|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

![](../_img/p0099-13.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Déclassement maximal|Le variateur se déclasse autant que possible.|
|1|Déclassement minimal|Le variateur se déclasse le moins possible.|

#### P 2.3.1.3 Réponse ondulation de tension du bus CC

Sélectionner le mode de protection contre les ondulations de tension du bus CC trop élevées.

|**Valeur par défaut :**|1 (Défaut)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2929|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UDINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la protection.|
|1|Défaut|Le variateur émet un défaut s’il détecte une ondulation excessive|
|||de la tension du bus CC.|

![](../_img/p0099-21.png){width=702px}

<span id="page-100"></span>

#### P 2.3.1.4 Réponse en cas de déséquilibre du bus CC

Sélectionner une réponse en cas de déséquilibre de tension sur les condensateurs du bus CC.

|**Valeur par défaut :**|10 (Défaut)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2346|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|3|Avertissement|Le variateur émet un avertissement.|
|10|Défaut|Le variateur émet un défaut et met le moteur en roue libre.|

#### P 2.3.1.5 Réponse surcharge thermique du redresseur

Sélectionner le mode de protection contre la surcharge thermique du redresseur.

|**Valeur par défaut :**|1 (Défaut)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2340|**Unité :**|–|
|**Type de données :**<br>oici les sélections po|UINT<br>ur le paramètre.|**Type d’accès :**|Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**||
|1|Défaut|Le variateur émet un défaut et|s’arrête.|
|2|Déclassement auto|Le variateur continue de foncti<br>déclassées.|onner avec des performances|

Voici les sélections pour le paramètre.

#### P 2.3.1.6 Réponse surcharge thermique de l’onduleur

Sélectionner le mode de protection contre la surcharge thermique de l’onduleur.

|**Valeur par défaut :**|1 (Défaut)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2341|**Unité :**|–|
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|
|oici les sélections po<br>**Numéro de**<br>**sélection**|ur le paramètre.<br>**Nom de la sélection**|**Description de la sélection**||
|1|Défaut|Le variateur émet un défaut et|s’arrête.|
|2|Déclassement auto|Le variateur continue de foncti<br>déclassées.|onner avec des performances|

#### P 2.3.1.7 Réponse défaut de terre 0

<span id="page-101"></span>

Sélectionner une réponse en cas de défaut de terre de haute impédance.

|**Valeur par défaut :**|9 (Défaut, rampe vers roue libre)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2347|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de réponse|L’événement est ignoré.|
|9|Défaut, rampe vers roue libre|Émet un défaut, décélère et se met en roue libre.|

### P 2.3.1.8 Contrôleur à perte constante

Active le contrôleur à perte constante. Cette fonction permet de maintenir une température constante sur le variateur dans des conditions de charge faible.

|**Valeur par défaut :**|Faux|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|2355|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0101-09.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### 6.3.4.2 Protection contre la surtension (indice de menu 2.3.2)

### P 2.3.2.1 Contrôle de la surtension

Active le contrôleur de surtension du bus CC. Il est recommandé de désactiver le contrôleur de surtension si le frein est actionné ou si l’unité est alimentée par un courant continu régulé.

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1802|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0101-16.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### P 2.3.2.2 Contrôle de surtension Kp

<span id="page-102"></span>

#### Description des paramètres

Configurer la mise à l’échelle du gain proportionnel du contrôle de surtension.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1803|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 2.3.2.3 Contrôle de surtension Ti

Configurer la mise à l’échelle du temps d’intégration du contrôle de surtension.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1804|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 2.3.2.4 Contrôle de surtension Td

Configurer la mise à l’échelle du temps de dérivation du contrôle de surtension.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1805|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 2.3.2.5 Limite supérieure de contrôle de surtension

Configurer la limite supérieure pour le contrôle de surtension. Toutefois, la tension peut être limitée en interne par le variateur en raison du matériel disponible, de la température et du temps.

|**Valeur par défaut :**|796.5|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|1816|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### 6.3.4.3 Perte de puissance (indice de menu 2.3.3)

### P 2.3.3.3 Réponse perte de puissance

Sélectionner la réponse en cas de tension d’alimentation insuffisante.

|**Valeur par défaut :**|1 (Contrôle de sous-tension)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1818|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

<span id="page-103"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Aucun|La fonction est désactivée.|
|1|Contrôle de sous-tension|Le variateur utilise l’énergie cinétique dans le système pour<br>maintenir le fonctionnement aussi longtemps que possible.|
|2|Rampe de décélération contrôlée|Le variateur utilise l’énergie cinétique du système pour effectuer<br>une décélération contrôlée.|
|3|Roue libre|Le variateur met le moteur en roue libre.|

### P 2.3.3.4 Réponse récupération de puissance

Sélectionner l’action à effectuer lorsque la tension d’alimentation revient après une perte de puissance.

|**Valeur par défaut :**|0 (Rampe jusqu’à référence)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1819|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Rampe jusqu’à référence|Le variateur accélère jusqu’à atteindre la référence.|
|1|Rampe rapide vers la référence|Le variateur fonctionne aussi vite que possible pour atteindre la|
|||référence.|
|2|Décélération jusqu’à zéro|Le variateur décélère et passe en roue libre.|

### P 2.3.3.5 Contrôle de sous-tension Kp

Configurer la mise à l’échelle du gain proportionnel du contrôle de sous-tension.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0.001 à 10000)|
|---|---|---|---|
|**Numéro de**|1806|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 2.3.3.6 Contrôle de sous-tension Ti

Configurer la mise à l’échelle du temps d’intégration du contrôle de sous-tension.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|1807|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 2.3.3.7 Contrôle de sous-tension Td

Configurer la mise à l’échelle du temps de dérivation de la commande de sous-tension.

|**Valeur par défaut :**<br>100|**Type de paramètre :**<br>Plage (0 à 10000)|
|---|---|

<span id="page-104"></span>

|**Numéro de**|1808|**Unité :**|%|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>**2.3.3.8 Niveau d’a**<br>onfigurer le niveau d|REAL<br>**ctivation du contrôle de sous-tension**<br>’activation du contrôle de sous-tension.|**Type d’accès :**|Lecture/écriture|
|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**|1817|**Unité :**|V|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 2.3.3.8 Niveau d’activation du contrôle de sous-tension

Configurer le niveau d’activation du contrôle de sous-tension.

### P 2.3.3.12 Temps de décélération lors d'une perte de puissance

Configurer le temps de décélération de la vitesse nominale à 0 en mode perte de puissance.

|**Valeur par défaut :**|0,5|**Type de paramètre :**|Plage (0.02 à 10000)|
|---|---|---|---|
|**Numéro de**|1139|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

## 6.3.5 Modulation (indice de menu 2.4)

### P 2.4.1 Fréquence de commutation max.

Configurer la fréquence de commutation maximale.

|**Valeur par défaut :**|16.00|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|2924|**Unité :**|kHz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 2.4.2 Fréquence de commutation min.

Configurer la fréquence de commutation minimale.

|**Valeur par défaut :**|1,00|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**<br>**paramètre :**|2925|**Unité :**|kHz|
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
|**2.4.3 Fréquence d**<br>onfigurer la fréquen<br>**Valeur par défaut :**|**e commutation**<br>ce de commutation.<br>1,00|**Type de paramètre :**|Plage (\* à \*)|
|**Numéro de**|2920|**Unité :**|kHz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 2.4.3 Fréquence de commutation

Configurer la fréquence de commutation.

<span id="page-105"></span>

### P 2.4.4 Forçage fréquence de commutation

Configurer la fréquence de commutation souhaitée. Cette valeur permet d’activer une fréquence de commutation constante. Si elle est réglée sur 0,0, la fréquence de commutation constante est désactivée.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0.00 à \*)|
|---|---|---|---|
|**Numéro de**|2921|**Unité :**|kHz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/Écriture conditionnelle|

### P 2.4.6 Surmodulation

Permet à l’indice de modulation de dépasser 1.0.

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|5094|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../_img/p0105-08.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|
