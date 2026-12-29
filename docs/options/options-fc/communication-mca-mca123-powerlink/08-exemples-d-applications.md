# 8 Exemples d'applications

## 8.1 Exemple : données de process avec un PDO 23

Cet exemple montre comment travailler avec un PDO 23, qui consiste en un mot de contrôle/d'état et en une valeur de référence/réelle principale. Dans l'exemple, le variateur de fréquence est réglé sur [0] Profil FC au par. 8-10 Profil mot contrôle. Le PDO contient jusqu'à dix objets, qui peuvent être programmés pour surveiller des signaux de processus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td rowspan="7">Du contrôleur<br>Du variateur de fréquence Octet #</td><td colspan="8">PCD</td></tr>
<tr><td colspan="2">0</td><td colspan="2">1</td><td colspan="2">2</td><td colspan="2">3</td></tr>
<tr><td colspan="2">CTW</td><td colspan="2">MRV</td><td colspan="2">PCD[2]</td><td colspan="2">PCD</td></tr>
<tr><td>04</td><td>7C</td><td>20</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td></tr>
<tr><td colspan="2">STW</td><td colspan="2">MAV</td><td colspan="2">PCD[2]</td><td colspan="2">PCD[3]</td></tr>
<tr><td>0F</td><td>07</td><td>20</td><td>00</td><td>3F</td><td>A6</td><td>00</td><td>08</td></tr>
<tr><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td></tr>
</table>
</div>

Tableau 8.1 Exemple de profil FC

L'application nécessite le contrôle du couple de moteur et de l'entrée digitale et, par conséquent, PCD 2 est configuré pour lire le couple de moteur actuel. PCD 3 est configuré pour surveiller l'état d'un capteur externe via l'entrée digitale du signal de process. Le capteur est relié à l'entrée digitale 18.

Un dispositif externe est aussi contrôlé par le bit 11 du mot de contrôle et par le relais intégré au variateur de fréquence. L'inversion est permise seulement si les bits d'inversion 15 du mot de contrôle et l'entrée digitale 19 sont réglés sur haut.

Pour des raisons de sécurité, le variateur de fréquence arrête le moteur si le câble POWERLINK est rompu, le maître affiche une panne système ou le PLC est en mode d'arrêt.

![](_img/p0050-11.png){width=306px}

Illustration 8.1 Exemple d'application

<span id="page-51"></span>

Programmer le variateur de fréquence comme indiqué dans le Tableau 8.2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Paramètre</td><td>Réglage</td></tr>
<tr><td>4-10 Direction vit. moteur</td><td>[2] Les deux directions</td></tr>
<tr><td>5-10 E.digit.born.18</td><td>[0] Inactif</td></tr>
<tr><td>5-11 E.digit.born.19</td><td>[10] Inversion</td></tr>
<tr><td>5-40 Fonction relais</td><td>[36/37] Mot contrôle bit 11/12</td></tr>
<tr><td>8-03 Mot de ctrl.Action dépas.tps</td><td>1 s</td></tr>
<tr><td>8-04 Mot de ctrl.Fonct.dépas.tps</td><td>[2] Arrêt</td></tr>
<tr><td>8-10 Profil mot contrôle</td><td>[0] Profil FC</td></tr>
<tr><td>8-50 Sélect.roue libre</td><td>[1] Bus</td></tr>
<tr><td>8-51 Sélect. arrêt rapide</td><td>[1] Bus</td></tr>
<tr><td>8-52 Sélect.frein CC</td><td>[1] Bus</td></tr>
<tr><td>8-53 Sélect.dém.</td><td>[1] Bus</td></tr>
<tr><td>8-54 Sélect.Invers.</td><td>[2] Digital et bus</td></tr>
<tr><td>8-55 Sélect.proc.</td><td>[1] Bus</td></tr>
<tr><td>8-56 Sélect. réf. par défaut</td><td>[1] Bus</td></tr>
</table>
</div>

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
