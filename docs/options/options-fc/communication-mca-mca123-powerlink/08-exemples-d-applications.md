# 8 Exemples d'applications

## 8.1 Exemple : données de process avec un PDO 23

Cet exemple montre comment travailler avec un PDO 23, qui consiste en un mot de contrôle/d'état et en une valeur de référence/réelle principale. Dans l'exemple, le variateur de fréquence est réglé sur [0] Profil FC au par. 8-10 Profil mot contrôle. Le PDO contient jusqu'à dix objets, qui peuvent être programmés pour surveiller des signaux de processus.

||||||PCD|||||
|---|---|---|---|---|---|---|---|---|---|
||0|||1||2|||3|
||CT|W|M|RV|P|CD|[2]||PCD|
|Du contrôleur|04|7C|20|00|00||00|00|00|
||ST|W|M|AV|P|CD|[2]||PCD[3]|
|Du variateur de||07||00||||||
|fréquence|0F||20||3F||A6|00|08|
|Octet #|1|2|3|4|5||6|7|8|

Tableau 8.1 Exemple de profil FC

L'application nécessite le contrôle du couple de moteur et de l'entrée digitale et, par conséquent, PCD 2 est configuré pour lire le couple de moteur actuel. PCD 3 est configuré pour surveiller l'état d'un capteur externe via l'entrée digitale du signal de process. Le capteur est relié à l'entrée digitale 18.

Un dispositif externe est aussi contrôlé par le bit 11 du mot de contrôle et par le relais intégré au variateur de fréquence. L'inversion est permise seulement si les bits d'inversion 15 du mot de contrôle et l'entrée digitale 19 sont réglés sur haut.

Pour des raisons de sécurité, le variateur de fréquence arrête le moteur si le câble POWERLINK est rompu, le maître affiche une panne système ou le PLC est en mode d'arrêt.

![](_img/p0050-11.png){width=306px}

Illustration 8.1 Exemple d'application

<span id="page-51"></span>

Programmer le variateur de fréquence comme indiqué dans le Tableau 8.2.

|Paramètre|Réglage|
|---|---|
|4-10 Direction vit. moteur|[2] Les deux directions|
|5-10 E.digit.born.18|[0] Inactif|
|5-11 E.digit.born.19|[10] Inversion|
|5-40 Fonction relais|[36/37] Mot contrôle bit 11/12|
|8-03 Mot de ctrl.Action dépas.tps|1 s|
|8-04 Mot de ctrl.Fonct.dépas.tps|[2] Arrêt|
|8-10 Profil mot contrôle|[0] Profil FC|
|8-50 Sélect.roue libre|[1] Bus|
|8-51 Sélect. arrêt rapide|[1] Bus|
|8-52 Sélect.frein CC|[1] Bus|
|8-53 Sélect.dém.|[1] Bus|
|8-54 Sélect.Invers.|[2] Digital et bus|
|8-55 Sélect.proc.|[1] Bus|
|8-56 Sélect. réf.par défaut|[1] Bus|

Tableau 8.2 Programmation du variateur de fréquence

8 8

<span id="page-52"></span>

## 8.2 Exemple : mot de contrôle simple, référence, mot d'état et valeur réelle principale

Cet exemple montre comment le télégramme de mot de contrôle se rapporte au contrôleur et au variateur de fréquence, en utilisant le profil de contrôle FC.

Le télégramme de mot de contrôle est envoyé du PLC au variateur de fréquence. Le télégramme standard 1 est utilisé dans l'exemple afin de démontrer la gamme complète des modules. Toutes les valeurs montrées sont arbitraires et elles sont fournies uniquement pour la démonstration.

![](_img/p0052-05.png){width=649px}

Tableau 8.3 Exemple de télégramme standard 1

Le Tableau 8.3 indique les bits contenus à l'intérieur du mot de contrôle, et comment ils sont présentés comme des données de process dans le télégramme standard 1 de cet exemple.

Le Tableau 8.4 indique quelles fonctions de bit et quelles valeurs de bit correspondantes sont actives pour cet exemple.

|Bit|Valeur de bit = 0|Valeur de bit = 1|Valeur de bit||
|---|---|---|---|---|
|00|Valeur de référence|Sélection externe lsb|0||
|01|Valeur de référence|Sélection externe msb|0||
|02|Freinage par injection de<br>courant continu|Rampe|1|C|
|03|Roue libre|Activé (démarragepossible)|1||
|04|Arrêt rapide|Rampe|1||
|05|Gel sortie|Rampe activée|1||
|06|Arrêt rampe|Démarrage|1|7|
|07|Pas de fonction|Reset|0||
|08|Pas de fonction|Jogging|0||
|09|Rampe 1|Rampe 2|0||
|10|Données non valides|Valides|1|4|
|11|Pas de fonction|Relais 01 actif|0||
|12|Pas de fonction|Relais 02 actif|0||
|13|Basculement Process|Sélection lsb|0||
|14|Basculement Process|Sélection msb|0|0|
|15|Pas de fonction|Inversion|0||
|Fonction<br>Fonction|active<br>inactive||||

Tableau 8.4 Fonctions de bit

<span id="page-53"></span>
