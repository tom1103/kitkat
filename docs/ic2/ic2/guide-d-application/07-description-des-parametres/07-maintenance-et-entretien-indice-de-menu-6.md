# 7.7 Maintenance et entretien (indice de menu 6)

## 7.7.1 État (indice de menu 6.1)

#### P 6.1.1 N° dernier défaut

Utiliser ce paramètre pour afficher les mémoires des défauts. 10 mémoires des défauts peuvent être visualisées. 0 comprend le défaut le plus récent enregistré et 9 le défaut le plus ancien.

<span id="page-189"></span>

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-255)|
|---|---|---|---|
|**Numéro de**|1530|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture|

#### P 6.1.2 Heures de fonctionnement

Utiliser ce paramètre pour afficher le nombre d’heures de fonctionnement du variateur de fréquence. La valeur est enregistrée à la mise hors tension du variateur.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-2147483647)|
|---|---|---|---|
|**Numéro de**|1500|**Unité :**|h|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 6.1.3 Heures fonction.

Utiliser ce paramètre pour afficher le nombre d’heures de fonctionnement du moteur. Réinitialiser le compteur à l’aide du P 6.1.9 Reset compt. heures de fonction. La valeur est enregistrée à la mise hors tension du variateur.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-2147483647)|
|---|---|---|---|
|**Numéro de**|1501|**Unité :**|h|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 6.1.4 Compteur kWh

Enregistre la consommation du moteur sous forme de valeur moyenne sur une heure. Réinitialiser le compteur dans le P 6.1.8 Reset comp. kWh.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-2147483647)|
|---|---|---|---|
|**Numéro de**|1502|**Unité :**|kWh|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 6.1.5 Nombre de mises sous tension

Utiliser ce paramètre pour afficher le nombre de mises sous tension du variateur de fréquence.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-2147483647)|
|---|---|---|---|
|**Numéro de**|1503|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

#### P 6.1.6 Nombre Surtemp.

Utiliser ce paramètre pour afficher le nombre de défauts de température du variateur de fréquence.

|**Valeur par défaut :**<br>0|**Type de paramètre :**|Plage (0-65535)|
|---|---|---|
|**Numéro de**<br>1504|**Unité :**|–|
|**paramètre :**|||

![](../_img/p0189-17.png){width=720px}

<span id="page-190"></span>

|**Type de données :**<br>uint16|**Type d’accès :**|Lecture|
|---|---|---|

#### P 6.1.7 Nombre Surtensions

Utiliser ce paramètre pour afficher le nombre de surtensions pour le variateur de fréquence depuis la production.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-65535)|
|---|---|---|---|
|**Numéro de**|1505|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture|

#### P 6.1.8 Reset comp. kWh

Utiliser ce paramètre pour remettre le compteur kWh à zéro (voir P 6.1.4 Compteur kWh).

|**Valeur par défaut :**|0 [Pas de reset]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1506|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections disponibles pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de reset|
|1|Reset compteur|

#### P 6.1.9 Reset compt. heures de fonction.

Utiliser ce paramètre pour remettre le compteur d’heures de fonctionnement à zéro (voir P 6.1.3 Heures fonction.).

|**Valeur par défaut :**|0 [Pas de reset]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1507|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de reset|
|1|Reset compteur|

#### P 6.1.10 Cause du défaut interne

Utiliser ce paramètre pour afficher une description de l’erreur. Ce paramètre est utilisé conjointement avec le défaut 38 Défaut interne.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-32767-32767)|
|---|---|---|---|
|**Numéro de**|1531|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

<span id="page-191"></span>

#### P 6.1.11 Mémoire déf. : Temps

Utiliser ce paramètre pour afficher l’heure à laquelle l’événement enregistré s’est produit. L’heure est mesurée en secondes dès le démarrage du variateur.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-2147483647)|
|---|---|---|---|
|**Numéro de**|1532|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture|

## 7.7.2 Informations sur le logiciel (indice de menu 6.2)

#### P 6.2.1 Version application

Utiliser ce paramètre pour afficher la version logicielle combinée composée du logiciel de puissance et du logiciel de commande.

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1543|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|

#### P 6.2.2 N°logic. carte ctrl.

Utiliser ce paramètre pour afficher le numéro de version logicielle de la carte de commande.

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1549|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|

#### P 6.2.3 N°logic. carte puis

Utiliser ce paramètre pour afficher le numéro de version logicielle de la carte de puissance.

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1550|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|

#### P 6.2.7 Vers.logic.ECP

Afficher le numéro d’identification ECP.

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1548|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|

## 7.7.3 Ventilateur de refroidissement (indice de menu 6.5)

#### P 6.5.1 Mode commande ventilateur

Utiliser ce paramètre pour sélectionner le mode de commande du ventilateur.

<span id="page-192"></span>

|**Valeur par défaut :**|7 [Actif lorsque l’onduleur est sous tension,<br>sinon Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1452|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|5|Mode marche constant|
|6|Mode arrêt constant|
|7|Actif lorsque l’onduleur est sous tension, sinon Inactif|

## 7.7.4 Gestion des paramètres (indice de menu 6.6)

#### P 6.6.1 Process actif

Utiliser ce paramètre pour sélectionner le process permettant de commander les fonctions du variateur. Utiliser Multi process pour la sélection à distance.

|**Valeur par défaut :**<br>1|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>10|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|1|Proc.1|
|2|Proc.2|
|9|Multi process|

#### P 6.6.2 Programmation process

Utiliser ce paramètre pour sélectionner le process à modifier. Le process est configuré par le panneau de commande lors de son accès par le panneau de commande, et par RS-485 lors de son accès par RS-485.

|**Valeur par défaut :**|9|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|11|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|1|Proc.1|
|2|Proc.2|
|9|Process actuel|

![](../_img/p0192-15.png){width=701px}

<span id="page-193"></span>

#### P 6.6.3 Liens Process

Utiliser ce paramètre pour relier ou dissocier les process. Le lien assure la synchronisation des paramètres qui ne peuvent pas être modifiés lorsque le moteur est en marche. Lorsque les process sont liés, il est possible de passer d’un process à un autre pendant le fonctionnement. Lors de la sélection d’un lien, les valeurs des paramètres de Modif. process sont écrasées par les valeurs de l’autre process.

|**Valeur par défaut :**|20|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|12|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Non lié|
|20|Lié|

#### P 6.6.4 Copie process

Utiliser ce paramètre pour copier les paramètres entre process.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|51|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de copie|
|1|Copie de Process 1|
|2|Copie de Process 2|
|9|Copie du process d’usine|

#### P 6.6.6 Mode reset

Utiliser ce paramètre pour déterminer si le variateur de fréquence attend un reset manuel ou s’il se réinitialise automatiquement après un arrêt. En mode reset manuel, appuyer sur le bouton _Arrêt/Reset_ ou utiliser les entrées digitales pour réinitialiser le variateur de fréquence.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1420|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

**REMARQUE**

En mode de reset automatique, le moteur peut démarrer sans avertissement.

<span id="page-194"></span>

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Reset manuel|Effectuer un reset avec le bouton_Arrêt/Reset_ou les entrées<br>digitales.|
|1|Reset auto. x 1||
|2|Reset auto. x 2||
|3|Reset auto. x 3||
|4|Reset auto. x 4||
|5|Reset auto. x 5||
|6|Reset auto. x 6||
|7|Reset auto. x 7||
|8|Reset auto. x 8||
|9|Reset auto. x 9||
|10|Reset auto. x 10||
|11|Reset auto. x 15||
|12|Reset auto. x 20||
|13|Reset auto. infini|Sélectionner pour un reset continu après un arrêt.|
|14|Reset à la mise sous tension||

**REMARQUE**

Si le nombre spécifié de resets automatiques est atteint dans les 10 minutes, le variateur de fréquence passe en mode [0] Reset manuel. Une fois le reset manuel effectué, le réglage du P 6.6.6 Mode reset revient à la sélection initiale. Si le nombre de resets automatiques n’est pas atteint dans les 10 minutes, ou si un reset manuel est effectué, le compteur interne de resets automatiques est remis à zéro.

#### P 6.6.7 Temps redémar. auto.

Utiliser ce paramètre pour saisir l’intervalle de temps entre l’événement d’arrêt et le reset automatique. Ce paramètre est actif lorsque le P 6.6.6 Mode reset est réglé sur une sélection comprise entre [1] et [13].

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0-600)|
|---|---|---|---|
|**Numéro de**|1421|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

**REMARQUE**

Il est impossible de régler une valeur de 0 s lorsque le P 6.6.6 Mode reset est réglé sur [13] Reset auto. infini.

#### P 6.6.8 Mod. exploitation

Utiliser ce paramètre pour sélectionner le mode de fonctionnement du variateur. Pour réinitialiser les paramètres du variateur à leurs valeurs par défaut, sélectionner [2] Initialisation. Les paramètres liés à la communication restent inchangés. Le variateur de fréquence se réinitialise à la prochaine mise sous tension.

|**Valeur par défaut :**<br>0 [Fonction. normal]|**Type de paramètre :**|Sélection|
|---|---|---|

<span id="page-195"></span>

|**Numéro de**<br>1422|**Unité :**|–|
|---|---|---|
|**paramètre :**|||
|**Type de données :**<br>enum<br>oici les sélections pour le paramètre.|**Type d’accès :**|Lecture/écriture|
|**Numéro de sélection**|**Nom de la sélection**||
|0|Fonctionnement normal||
|2|Initialisation||

Voici les sélections pour le paramètre.

#### P 6.6.9 Code service

Ce paramètre est destiné uniquement aux techniciens d’entretien.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4294967295)|
|---|---|---|---|
|**Numéro de**|1429|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

#### P 6.6.12 Copie ECP

Utiliser ce paramètre pour sélectionner les fonctions de copie ECP.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|50|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Pas de copie|Ne copier aucun paramètre.|
|1|Lect.PAR.ECP|Copier tous les paramètres de tous les process du variateur vers<br>l’ECP.|
|2|Ecrit.PAR.ECP|Copier tous les paramètres de tous les process de l’ECP vers le<br>variateur.|
|3|Ecrit.ECP sans puis.|Copier uniquement les paramètres indépendants de la taille du<br>moteur, sans perturber les données de moteur déjà définies.|

#### P 6.6.20 Mot de passe

Utiliser ce paramètre pour définir le mot de passe d’accès au _Menu principal_ via le bouton _Accueil_ . Le réglage de la valeur sur 0 désactive la fonction du mot de passe.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-999)|
|---|---|---|---|
|**Numéro de**|60|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

![](../_img/p0195-14.png){width=720px}

<span id="page-196"></span>

#### P 6.6.26 Langue

Utiliser ce paramètre pour définir la langue qui sera utilisée pour l’affichage.

|**Valeur par défaut :**|0|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|1|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Anglais|
|10|㆗⽂|

## 7.7.5 Identification du variateur (indice de menu 6.7)

#### P 6.7.1 Type variateur

Utiliser ce paramètre pour afficher le type de produit du variateur. L’affichage est identique au champ de puissance de la série de variateurs de fréquence de la définition du code du modèle, caractères 1 à 6.

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1540|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|

#### P 6.7.2 Partie puiss.

Utiliser ce paramètre pour afficher le courant nominal du variateur. L’affichage est identique au champ de puissance de la série de variateurs de fréquence de la définition du code du modèle, caractères 7 à 10.

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1541|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|

#### P 6.7.3 Tension

Utiliser ce paramètre pour afficher la tension réseau du variateur. L’affichage est identique au champ de puissance de la série de variateurs de fréquence de la définition du code du modèle.

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1542|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|

#### P 6.7.4 Code de modèle commandé

Utiliser ce paramètre pour afficher la chaîne de code de modèle utilisée pour commander à nouveau le variateur de fréquence dans sa configuration d’origine.

<span id="page-197"></span>

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1544|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|

#### P 6.7.6 N° de commande variateur

Utiliser ce paramètre pour afficher le code produit utilisé pour commander à nouveau le variateur dans sa configuration d’origine.

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1546|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|

#### P 6.7.7 N° de série du variateur

Utiliser ce paramètre pour afficher le numéro de série du variateur de fréquence.

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1551|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|

#### P 6.7.9 N° série carte puissance

Utiliser ce paramètre pour afficher le numéro de série de la carte de puissance.

|**Valeur par défaut :**|–|**Type de paramètre :**|–|
|---|---|---|---|
|**Numéro de**|1553|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|VisibleString|**Type d’accès :**|Lecture|
