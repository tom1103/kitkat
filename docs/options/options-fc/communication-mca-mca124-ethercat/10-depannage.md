# 10 Dépannage

### 10.1.1 État des voyants

![](_img/p0045-05.png){width=308px}

Illustration 10.1

![](_img/p0045-07.png){width=647px}

Tableau 10.1 Indication de la LED d'état

![](_img/p0045-09.png){width=647px}

Tableau 10.2 Led de liaison/act.

![](_img/p0045-11.png){width=18px}

![](_img/p0045-12.png){width=6px}

Illustration 10.2

Illustration 10.3

Vert

Rouge

<span id="page-46"></span>

0 10

### 10.1.2 Absence de communication avec le variateur de fréquence

S'il n'y a aucune communication avec le variateur de fréquence, effectuer les contrôles suivants :
Contrôle 1 : le câblage est-il correct ?Vérifier que le câble est correctement raccordé. Vérifier si la LED réseau correspondante indique l'activité de la liaison. Liaison/act.
Contrôle 2 : la configuration matérielle convient-elle ?Vérifier que l'alias de la station dans le maître correspond à la valeur du par. 12-50 Configured Station Alias.
Contrôle 3 : le fichier XML installé est-il correct ?Télécharger le fichier XML approprié à l'adresse http://www.danfoss.com/BusinessAreas/DrivesSolutions/.
Contrôle 4 : quelle est la valeur du paramètre 12-59 ?Le par. 12-59 EtherCAT Status contient 32 bits liés chacun aux informations internes. Les différents bits offrent un bon aperçu des erreurs possibles.

![](_img/p0046-09.png){width=308px}

![](_img/p0046-10.png){width=308px}

|15-61 Version logicielle option|Fichier XML|
|---|---|
|1.x|Danfoss_FC_series_ECAT_00|
||1.XML|
|1.x ou 2.x|Danfoss_FC_series_ECAT_00|
||20.XML|

Tableau 10.3

### 10.1.3 L'avertissement 34 apparaît quand bien même la communication est établie

Si le maître est en mode d'arrêt, Avertissement 34 apparaît. Vérifier que le maître est en mode de fonctionnement.

### 10.1.4 Le variateur de fréquence ne répond pas aux signaux de contrôle
Contrôle 1 : le mot de contrôle est-il valable ?Si le bit 10 du mot de contrôle = 0, le variateur de fréquence n'accepte pas le mot de contrôle.
Contrôle 2 : le rapport entre les bits entre le mot de contrôle et les bornes d'E/S est-il correct ?Contrôler le rapport logique dans le variateur.

Définir le rapport logique désiré aux par. 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut, selon la plage d'options suivante. Sélectionner le mode de contrôle FC, l'entrée digitale et/ou la communication série à l'aide des par. 8-50 Sélect.roue libre à 8-56 Sélect. réf. par défaut.

Les tableaux suivants montrent l'effet sur le variateur de fréquence d'une commande de roue libre pour la gamme complète de réglages du par. 8-50 Sélect.roue libre.

L'effet du mode de contrôle sur la fonction des par. 8-50 Sélect.roue libre, 8-51 Sélect. arrêt rapide et 8-52 Sélect.frein CC est le suivant :

Si [0] Entrée dig. est sélectionné, les bornes contrôlent les fonctions de roue libre et de freinage par injection de courant continu.

<span id="page-47"></span>

**REMARQUE!**

Les fonctions Roue libre, Arrêt rapide et Freinage par injection de courant continu sont actives en cas de logique 0.

|Borne|Bit 02/03/04|Fonction|
|---|---|---|
|0|0|Roue libre/Freinage par injection<br>de courant continu/Arrêt rapide|
|0|1|Roue libre/Freinage par injection<br>de courant continu/Arrêt rapide|
|1|0|Pas de roue libre/Freinage par<br>injection de courant continu/Arrêt<br>rapide|
|1|1|Pas de roue libre/Freinage par<br>injection de courant continu/Arrêt<br>rapide|

Tableau 10.4 [0] Entrée dig.

Si [1] Communication série est sélectionné, les commandes sont activées seulement si elles sont transmises par la communication série.

|Borne|Bit 02/03/04|Fonction|
|---|---|---|
|0|0|Roue libre/Freinage par injection<br>de courant continu/Arrêt rapide|
|0|1|Pas de roue libre/Freinage par<br>injection de courant continu/Arrêt<br>rapide|
|1|0|Roue libre/Freinage par injection<br>de courant continu/Arrêt rapide|
|1|1|Pas de roue libre/Freinage par<br>injection de courant continu/Arrêt<br>rapide|

Tableau 10.5 [1] Communication série

Si [2] Digital et bus est sélectionné, les deux signaux doivent être activés pour exécuter la fonction.

|Borne|Bit 02/03/04|Fonction|
|---|---|---|
|0|0|Roue libre/Freinage par injection<br>de courant continu/Arrêt rapide|
|0|1|Pas de roue libre/Freinage par<br>injection de courant continu/Arrêt<br>rapide|
|1|0|Pas de roue libre/Freinage par<br>injection de courant continu/Arrêt<br>rapide|
|1|1|Pas de roue libre/Freinage par<br>injection de courant continu/Arrêt<br>rapide|

Tableau 10.6 [2] Digital et bus

Si [3] Digital ou bus est sélectionné, l'activation d'un seul signal active la fonction.

|Borne|Bit 02/03/04|Fonction|
|---|---|---|
|0|0|Roue libre/Freinage par injection<br>de courant continu/Arrêt rapide|
|0|1|Roue libre/Freinage par injection<br>de courant continu/Arrêt rapide|
|1|0|Roue libre/Freinage par injection<br>de courant continu/Arrêt rapide|
|1|1|Pas de roue libre/Freinage par<br>injection de courant continu/Arrêt<br>rapide|

Tableau 10.7 [3] Digital ou bus

Effet du mode de contrôle sur la fonction des par. 8-53 Sélect.dém. et 8-54 Sélect.Invers. :

Si [0] Entrée dig. est sélectionné, les bornes contrôlent les fonctions de démarrage et d'inversion.

|Borne|Bit 06/15|Fonction|
|---|---|---|
|0|0|Arrêt/Sens anti-horaire|
|0|1|Arrêt/Sens anti-horaire|
|1|0|Démarrage/Sens horaire|
|1|1|Démarrage/Sens horaire|

Tableau 10.8 [0] Entrée dig.

Si [1] Communication série est sélectionné, les commandes sont activées seulement si elles sont transmises par la communication série.

|Borne|Bit 02/03/04|Fonction|
|---|---|---|
|0|0|Arrêt/Sens anti-horaire|
|0|1|Démarrage/Sens horaire|
|1|0|Arrêt/Sens anti-horaire|
|1|1|Démarrage/Sens horaire|

**Tableau 10.9 [1] Communication série**

Si [2] Digital et bus est sélectionné, les deux signaux doivent être activés pour exécuter la fonction.

|Borne|Bit 02/03/04|Fonction|
|---|---|---|
|0|0|Arrêt/Sens anti-horaire|
|0|1|Arrêt/Sens anti-horaire|
|1|0|Arrêt/Sens anti-horaire|
|1|1|Démarrage/Sens horaire|

Tableau 10.10 [2] Digital et bus

Si [3] Digital ou bus est sélectionné, l'activation d'un seul signal active la fonction.

<span id="page-48"></span>

#### Dépannage

|Borne|Bit 02/03/04|Fonction|
|---|---|---|
|0|0|Arrêt/Sens anti-horaire|
|0|1|Démarrage/Sens horaire|
|1|0|Démarrage/Sens horaire|
|1|1|Démarrage/Sens horaire|

Tableau 10.11 [3] Digital ou bus

Effet du mode de contrôle sur la fonction des par. 8-55 Sélect.proc. et 8-56 Sélect. réf. par défaut :

Si [0] Entrée dig. est sélectionné, les bornes contrôlent les fonctions de process et de référence prédéfinie.

![](_img/p0048-07.png){width=311px}

Tableau 10.12 [0] Entrée dig.

Si [1] Communication série est sélectionné, les commandes sont activées seulement si elles sont transmises par la communication série.

![](_img/p0048-10.png){width=311px}

Tableau 10.13 [1] Communication série

Si [2] Digital et bus est sélectionné, les deux signaux doivent être activés pour exécuter la fonction.

|Borne||Bit 00/|01, 13/14|Fonction|
|---|---|---|---|---|
|Msb|Lsb|Msb|Lsb|Réf.prédéfinie, N°process|
|0|0|0|0|1|
|0|0|0|1|1|
|0|0|1|0|1|
|0|0|1|1|1|
|0|1|0|0|1|
|0|1|0|1|2|
|0|1|1|0|1|
|0|1|1|1|2|
|1|0|0|0|1|
|1|0|0|1|1|
|1|0|1|0|3|
|1|0|1|1|3|
|1|1|0|0|1|
|1|1|0|1|2|
|1|1|1|0|3|
|1|1|1|1|4|

Tableau 10.14 [2] Digital et bus

Si [3] Digital ou bus est sélectionné, l'activation d'un seul signal active la fonction.

<span id="page-49"></span>

|Borne||Bit 00/0|1, 13/14|Fonction|Bit (Hex)|Bit de|Mot d'alarme (16-90 Mot|N° alarme|
|---|---|---|---|---|---|---|---|---|
|Msb|Lsb|Msb|Lsb|Réf.prédéfinie, N°process||diagnostic|d'alarme)||
|0|0|0|0|1||de l'unité|||
|0|0|0|1|2|00000001|48|Ctrl freinage|28|
|0|0|1|0|3|00000002|49|Surtempérature carte de|29|
|0|0|1|1|4|||puissance||
|0|1|0|0|2|00000004|50|Défaut de mise à la terre|14|
|0|1|0|1|2|00000008|51|Surtempérature carte de|65|
|0|1|1|0|4|||commande||
|0|1|1|1|4|00000010|52|Reset dépas. temps|18|
|1|0|0|0|3|00000020|53|Surcourant|13|
|1|0|0|1|4|00000040|54|Limite de couple|12|
|1|0|1|0|3|00000080|55|Surchauffe therm. mot.|11|
|1|0|1|1|4|00000100|40|Surchauffe mot.|10|
|1|1|0|0|4|00000200|41|Surcharge onduleur|9|
|1|1|0|1|4|00000400|42|Soustension CC|8|
|1|1|1|0|4|00000800|43|Surtension CC|7|
||||||00001000|44|Court-circuit|16|
|Tablea|u 10.15|[3] Digita|l ou bus||00002000|45|Erreur charge|33|
||||||00004000|46|Pertephase secteur|4|
|10.1.|5 Mot|s d'ala|rme et|d'avertissement|00008000|47|AMApas OK|50|
||||||00010000|32|Déf zéro signal|2|
|es mo|t d'alar|me, mot|d'avertis|sement et mot d'avertis-|00020000|33|Erreur interne|38|
|emen|t EtherC|AT sont|présenté|s à l'écran au format|00040000|34|Frein surcharge|26|
|hexadé|cimal.|En prése|nce de p|lusieurs avertissements ou|00080000|35|Phase U abs.|30|
|alarme|s, leur t|otal est|affiché. L|es mots d'avertissement,|00100000|36|Phase V abs.|31|
|d'alarm|e et d'|alarme Et|herCAT|peuvent également être|00200000|37|Phase W abs.|32|
|affiché<br>16-92|s via le<br>Mot ave|bus série<br>rtis.et12|aux par<br>-59 Ether|.16-90 Mot d'alarme,<br>CAT Status.|00400000|38|Défaut communication<br>bus|34|
||||||00800000|39|Panne alimentation 24 V|47|
||||||01000000|24|Défaut secteur|36|
||||||02000000|25|Panne alimentation 1,8 V|48|
||||||04000000|26|Court-circuit résistance de<br>freinage|25|
||||||08000000|27|Panne hacheur de<br>freinage|27|
||||||10000000|28|Modif. option|67|
||||||20000000|29|Init. variateur|80|
||||||40000000|30|Arrêt de sécurité|68|
||||||80000000|31|Frein mécanique bas|63|

### 10.1.5 Mots d'alarme et d'avertissement

Les mot d'alarme, mot d'avertissement et mot d'avertissement EtherCAT sont présentés à l'écran au format hexadécimal. En présence de plusieurs avertissements ou alarmes, leur total est affiché. Les mots d'avertissement, d'alarme et d'alarme EtherCAT peuvent également être affichés via le bus série aux par. 16-90 Mot d'alarme, 16-92 Mot avertis. et 12-59 EtherCAT Status.

Tableau 10.16 FC 301/FC 302

<span id="page-50"></span>

|Bit (Hex)|Bit de<br>diagnostic<br>de l'unité|Mot d'avertissement<br>(16-92 Mot avertis.)|N° alarme|
|---|---|---|---|
|00000001|112|Ctrl freinage|28|
|00000002|113|Surtempérature carte de<br>puissance|29|
|00000004|114|Défaut de mise à la terre|14|
|00000008|115|Carte de commande|65|
|00000010|116|Reset dépas. temps|18|
|00000020|117|Surcourant|13|
|00000040|118|Limite de couple|12|
|00000080|119|Surchauffe therm. mot.|11|
|00000100|104|Surchauffe mot.|10|
|00000200|105|Surcharge onduleur|9|
|00000400|106|Soustension CC|8|
|00000800|107|Surtension CC|7|
|00001000|108|Tension CC bus basse|6|
|00002000|109|Tension DC bus élevée|5|
|00004000|110|Pertephase secteur|4|
|00008000|111|Pas de moteur|3|
|00010000|96|Déf zéro signal|2|
|00020000|97|10 V bas|1|
|00040000|98|Frein surcharge|26|
|00080000|99|Court-circuit résistance de<br>freinage|25|
|00100000|100|Panne hacheur de freinage|27|
|00200000|101|Limite Vit.|49|
|00400000|102|Défaut communication bus|34|
|00800000|103|Panne alimentation 24 V|47|
|01000000|88|Défaut secteur|36|
|02000000|89|Limite de courant|59|
|04000000|90|Temp. basse|66|
|08000000|91|Limite tension|64|
|10000000|92|Perte codeur|61|
|20000000|93|Limite fréquence de sortie|62|
|40000000|94|Inutilisé|-|
|80000000|95|Mot d'avertissement 2<br>(mot d'état élargi)|-|

Tableau 10.17 FC 301/FC 302

|Bit (Hex)|Bit de<br>diagnostic<br>de l'unité|Mot avertis. PROFIBUS (9-53 Mot d'aver-<br>tissement profibus.)|
|---|---|---|
|00000001|160|La connexion avec le maître DP n'est<br>pas ok|
|00000002|161|Inutilisé|
|00000004|162|Le FDL (couche de liaison de données<br>du bus de terrain) n'estpas ok|
|00000008|163|Commande d'effacement de données<br>reçue|
|00000010|164|Valeur effective non actualisée|
|00000020|165|Recherche vitesse de transmission|
|00000040|166|Le PROFIBUS ASIC ne transmetpas|
|00000080|167|L'initialisation du PROFIBUS est<br>incorrecte|
|00000100|152|Le variateur s'arrête|
|00000200|153|Erreur CAN interne|
|00000400|154|Données de configuration erronées en<br>provenance du PLC|
|00000800|155|ID incorrecte transmisepar le PLC|
|00001000|156|Une erreur interne s'estproduite|
|00002000|157|Non configuré|
|00004000|158|Temporisation active|
|00008000|159|Avertissement 34 actif|

Tableau 10.18 FC 301/FC 302

|Bit (Hex)|Impulsion démarrage (16-84 Impulsion démarrage)|
|---|---|
|00000001|Paramétrage ok|
|00000002|Configuration ok|
|00000004|Mode d'effacement actif|
|00000008|Recherche vitesse de transmission|
|00000010|Attente deparamétrage|
|00000020|Attente de configuration|
|00000040|Dans l'échange de données|
|00000080|Inutilisé|
|00000100|Inutilisé|
|00000200|Inutilisé|
|00000400|Inutilisé|
|00000800|MCL2/1 connecté|
|00001000|MCL2/2 connecté|
|00002000|MCL2/3 connecté|
|00004000|Transport de données actif|
|00008000|Inutilisé|

Tableau 10.19 FC 301/FC 302

**REMARQUE!**

Le par. 16-84 Impulsion démarrage ne fait pas partie du diagnostic étendu.

<span id="page-51"></span>

### 10.1.6 Messages d'avertissement et d'alarme

Il y a une distinction nette entre les avertissements et les alarmes. Quand il y a une alarme, le variateur de fréquence introduit une condition de panne. Une fois la cause de l'alarme réglée, le maître doit acquitter le message d'alarme pour que le variateur de fréquence puisse recommencer à fonctionner. L'avertissement, quant à lui, apparaît lorsqu'une condition d'avertissement apparaît, puis disparaît lorsque la condition redevient normale, sans interférence avec le processus.

#### Avertissements

Un seul bit dans un mot d’avertissement représente les avertissements dans le variateur de fréquence. L'état [0] FALSE du bit indique une absence d'avertissement ; l'état [1] TRUE indique un avertissement. Tout changement de bit dans le mot d'avertissement est notifié par un changement au bit 7 du mot d'état.

#### Alarmes

À la suite du message d'alarme, le variateur de fréquence entre en condition de panne. Une fois la panne supprimée et le message d'alarme acquitté par le contrôleur (par définition du bit 7 du mot de contrôle), le variateur de fréquence peut reprendre son activité. Un seul bit dans un mot d'alarme représente les alarmes dans le variateur de fréquence L'état [0] FALSE du bit indique une absence de panne ; l'état [1] TRUE indique une panne.

<span id="page-52"></span>
