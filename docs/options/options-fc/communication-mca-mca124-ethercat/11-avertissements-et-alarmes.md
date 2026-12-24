# 11 Avertissements et alarmes

## 11.1 Messages d'état

### 11.1.1 Avertissements/messages d'alarme

Les LED du LCP indique un avertissement ou une alarme. Un code s'affiche également à l'écran.

moteur se met en roue libre et l'alarme et l'avertissement clignotent. Une fois que le problème a été résolu, seule l'alarme continue de clignoter jusqu'à la réinitialisation du variateur de fréquence.

Un avertissement reste actif jusqu'à ce que sa cause soit éliminée. Dans certaines circonstances, le moteur peut continuer de fonctionner. Les messages d'avertissement ne sont pas toujours critiques.

Une alarme cause l'arrêt du variateur de fréquence. Pour reprendre l'exploitation, les alarmes doivent être remises à zéro une fois leur cause éliminée.

Trois méthodes de réinitialisation des alarmes :

- en appuyant sur [Reset],

- via une entrée digitale avec la fonction Reset,

- via la communication série/le bus de terrain optionnel.

**REMARQUE!**

Après un reset manuel à l'aide de la touche [Reset], il faut appuyer sur la touche [Auto On] pour redémarrer le moteur.

S'il est impossible de remettre une alarme à zéro, il se peut que la cause n'ait pas été éliminée ou que l'alarme soit verrouillée (voir également le Tableau 11.1).

Les alarmes à arrêt verrouillé offrent une protection supplémentaire : l'alimentation secteur doit être déconnectée avant de pouvoir remettre l'alarme à zéro. Une fois remis sous tension, le variateur de fréquence n'est plus verrouillé et peut être réinitialisé comme indiqué une fois la cause éliminée.

Les alarmes qui ne sont pas à arrêt verrouillé peuvent également être remises à zéro à l'aide de la fonction de reset automatique dans le par. 14-20 Mode reset (avertissement : une activation automatique est possible !)

Si un avertissement ou une alarme sont indiqués à côté d'un code dans le Tableau 11.1, cela signifie qu'un avertissement se produit avant une alarme ou qu'il est possible de spécifier si un avertissement ou une alarme doit apparaître pour une panne donnée.

Ceci est possible, par exemple, au par. 1-90 Protect. thermique mot.. Après une alarme ou un déclenchement, le

<span id="page-53"></span>

### 11.1.2 Liste des alarmes

|N°|Description|Avertis-<br>sement|Alarme/<br>déclen-<br>chement|Alarme/alarme<br>verrouillée|Référence<br>de paramètre|
|---|---|---|---|---|---|
|1|10 V bas|X||||
|2|Déf zéro signal|(X)|(X)||6-01 Fonction/Tempo60|
|3|Pas de moteur|(X)|||1-80 Fonction à l'arrêt|
|4|Pertephase secteur|(X)|(X)|(X)|14-12 Fonct.sur désiqui.réseau|
|5|Tension DC bus élevée|X||||
|6|Tension CC bus basse|X||||
|7|Surtension CC|X|X|||
|8|Sous-tension CC|X|X|||
|9|Surcharge onduleur|X|X|||
|10|Surchauffe mot.|(X)|(X)||1-90 Protect. thermique mot.|
|11|Surchauffe therm. mot.|(X)|(X)||1-90 Protect. thermique mot.|
|12|Limite de couple|X|X|||
|13|Surcourant|X|X|X||
|14|Défaut terre|X|X|X||
|15|Incompatibilité matérielle||X|X||
|16|Court-circuit||X|X||
|17|Dépassement réseau std|(X)|(X)||8-04 Mot de ctrl.Fonct.dépas.tps|
|22|Frein levage act|||||
|23|Panne de ventilateur interne|X||||
|24|Panne de ventilateur externe|X|||14-53 Surveillance ventilateur|
|25|Court-circuit résistance de freinage|X||||
|26|Limitepuissance résistance freinage|(X)|(X)||2-13 Frein Res Therm|
|27|Court-circuit hacheur de freinage|X|X|||
|28|Ctrl freinage|(X)|(X)||2-15 Contrôle freinage|
|29|Temp. radiateur|X|X|X||
|30|Phase U moteur absente|(X)|(X)|(X)|4-58 Surv.phase mot.|
|31|Phase V moteur absente|(X)|(X)|(X)|4-58 Surv.phase mot.|
|32|Phase W moteur absente|(X)|(X)|(X)|4-58 Surv.phase mot.|
|33|Erreur charge||X|X||
|34|Défaut com.bus|X|X|||
|36|Défaut secteur|X|X|||
|38|Erreur interne||X|X||
|39|Capteur radiatr||X|X||
|40|Surcharge borne sortie digitale 27|(X)|||5-00 Mode E/S digital, 5-01 Mode<br>born.27|
|41|Surcharge borne sortie digitale 29|(X)|||5-00 Mode E/S digital, 5-02 Mode<br>born.29|
|42|Surcharge sortie digitale sur X30/6|(X)|||5-32 S.digit.born. X30/6|
|42|Surcharge sortie digitale sur X30/7|(X)|||5-33 S.digit.born. X30/7|
|46|Alim. cartepuis.||X|X||
|47|Alim. 24 V bas|X|X|X||
|48|Alim. 1,8 V bas||X|X||
|49|Limite Vit.|X||||
|50|AMA échouée||X|||
|51|AMA U et Inom||X|||
|52|AMA Inom bas||X|||
|53|AMA moteur trop gros||X|||
|54|AMA moteur trop petit||X|||

<span id="page-54"></span>

#### Avertissements et alarmes

|N°|Description|Avertis-<br>sement|Alarme/<br>déclen-<br>chement|Alarme/alarme<br>verrouillée|Référence<br>de paramètre|
|---|---|---|---|---|---|
|55|AMA horsgamme||X|||
|56|AMA interrompuepar l'utilisateur||X|||
|57|Dépas. tps AMA||X|||
|58|AMA défaut interne|X|X|||
|59|Limite de courant|X||||
|61|Erreur de traînée|(X)|(X)||4-30 Fonction perte signal de<br>retour moteur|
|62|Limite fréquence de sortie|X||||
|63|Frein mécanique bas||(X)||2-20 Activation courant frein.|
|64|Limite tension|X||||
|65|Température excessive de la carte de<br>commande|X|X|X||
|66|Température radiateur basse|X||||
|67|Les options de configuration ont changé||X|||
|68|Arrêt de sécurité|(X)|(X)<sup>1)</sup>||5-19 Arrêt de sécurité borne 37|
|69|T° cartepuis.||X|X||
|70|Configuration FC illégale|||X||
|71|Ar.sécu PTC1|X|X<sup>1)</sup>||5-19 Arrêt de sécurité borne 37|
|72|Panne dangereuse|||X<sup>1)</sup>|5-19 Arrêt de sécurité borne 37|
|73|Arrt sécu autoR|||||
|77|ModePuiss. rédt|X|||14-59 Nombre effectif d'onduleurs|
|79|ConfigPSprohib||X|X||
|80|Variateur initialisé à val. défaut||X|||
|81|CSIV corrompu|||||
|82|Err.par. CSIV|||||
|85|Erreur Profibus/Profisafe|||||
|90|Perte codeur|(X)|(X)||17-61 Surveillance signal codeur|
|91|Réglages incorrects entrée analogique 54|||X|S202|
|100-|Voir le Manuel d'utilisation du MCO 305|||||
|199|MG33KYXX|||||
|243|Frein IGBT|X|X|||
|244|Temp. radiateur|X|X|X||
|245|Capteur radiatr||X|X||
|246|Alim. cartepuis.||X|X||
|247|T° cartepuis.||X|X||
|248|ConfigPSprohib||X|X||
|250|Nouvellepièce|||X|14-23 Réglage code de type|
|251|Nouv. code type||X|X||

Tableau 11.1 Liste des codes d'alarme/avertissement

(X) Dépendant du paramètre

1) Ne peut pas être réinitialisé automatiquement via le par. 14-20 Mode reset.

Un déclenchement est l'action qui se produit lorsqu'une alarme apparaît. Il met le moteur en roue libre et peut être réinitialisé en appuyant sur [Reset] ou en faisant un reset via une [1] entrée digitale (groupe de paramètres 5-1*). L'événement à l'origine d'une alarme ne peut pas endommager le variateur de fréquence ni provoquer de conditions dangereuses. Un déclenchement verrouillé est une action qui se produit en cas d'alarme ; il peut

endommager le variateur de fréquence ou les éléments raccordés. Une situation d'alarme verrouillée ne peut être réinitialisée que par un cycle de mise hors tension puis sous tension.

<span id="page-55"></span>

|Avertissement|jaune|
|---|---|
|Alarme|rouge clignotant|
|Alarme verrouillée|jaune et rouge|

Tableau 11.2 Indication LED

<span id="page-56"></span>

|Bit|Hex|Déc|Mot d'alarme|Mot d'alarme 2|Mot d'avertissement|Mot<br>d'avertis-<br>sement 2|Mot d'état<br>élargi|
|---|---|---|---|---|---|---|---|
|0|00000001|1|Contrôle freinage|Arrêt pour<br>intervention,<br>lecture/écriture|Contrôle freinage||Marche rampe|
|1|00000002|2|T° carte puis.|Arrêt pour<br>intervention,<br>(réservé)|T° carte puis.||AMA active|
|2|00000004|4|Défaut terre|Arrêt pour<br>intervention,<br>code type/pièce<br>de rechange|Défaut terre||Démarrage SH/SAH|
|3|00000008|8|T° carte cmde|Arrêt pour<br>intervention,<br>(réservé)|T° carte cmde||Ralentis.|
|4|00000010|16|Dép. tps.mot ctrl|Arrêt pour<br>intervention,<br>(réservé)|Dép. tps.mot ctrl||Rattrapage|
|5|00000020|32|Surcourant||Surcourant||Sign.retour ht|
|6|00000040|64|Limite couple||Limite couple||Sign.retour bs|
|7|00000080|128|Surt.therm.mot.||Surt.therm.mot.||Courant sortie haut|
|8|00000100|256|Surch.ETR mot.||Surch.ETR mot.||Courant sortie bas|
|9|00000200|512|Surch.onduleur||Surch.onduleur||Fréq. sortie haute|
|10|00000400|1024|Soustension CC||Soustension CC||Fréq. sortie basse|
|11|00000800|2048|Surtension CC||Surtension CC||Test frein OK|
|12|00001000|4096|Court-circuit||Tens.CCbus bas||Freinage max.|
|13|00002000|8192|Erreur charge||Tens.DC Bus Hte||Freinage|
|14|00004000|16384|Perte phase<br>secteur||Perte phase secteur||Hors plage de<br>vitesse|
|15|00008000|32768|AMApas OK||Pas de moteur||OVC active|
|16|00010000|65536|Déf.zéro signal||Déf.zéro signal||Frein CA|
|17|00020000|131072|Erreur interne|Erreur KTY|10 V bas|Avert. KTY|Serrure à horloge<br>avec mot depasse|
|18|00040000|262144|Frein surcharge|Erreur<br>ventilateurs|Frein surcharge|Avert.<br>ventilateur<br>s|Protection par mdp|
|19|00080000|524288|Phase U abs.|Erreur ECB|Résistance de freinage|Avert. ECB||
|20|00100000|1048576|Phase V abs.||Frein IGBT|||
|21|00200000|2097152|Phase W abs.||Limite Vit.|||
|22|00400000|4194304|Défaut com.bus||Défaut com.bus||Inutilisé|
|23|00800000|8388608|Alim. 24 V bas||Alim. 24 V bas||Inutilisé|
|24|01000000|16777216|Panne secteur||Panne secteur||Inutilisé|
|25|02000000|33554432|Alim. 1,8 V bas||Limite de courant||Inutilisé|
|26|04000000|67108864|Résistance de<br>freinage||Temp. basse||Inutilisé|
|27|08000000|134217728|Frein IGBT||Limite tension||Inutilisé|
|28|10000000|268435456|Modif. option||Perte codeur||Inutilisé|
|29|20000000|536870912|Init. variateur||Lim.fréq. sortie||Inutilisé|
|30|40000000|1073741824|Arrêt de sécurité<br>(A68)|Arrêt de sécurité<br>PTC 1 (A71)|Arrêt de sécurité (W68)|Arrêt de<br>sécurité<br>PTC 1<br>(W71)|Inutilisé|
|31|80000000|2147483648|Frein méca. bas|Panne|Mot d'état élargi||Inutilisé|
|||||dangereuse (A72)||||

Tableau 11.3 Description du mot d'alarme, du mot d'avertissement et du mot d'état élargi

<span id="page-57"></span>

Les mots d'alarme, d'avertissement et d'état élargi peuvent être lus à des fins de diagnostic par l'intermédiaire du bus série ou du bus de terrain optionnel. Voir aussi 16-94 Mot état élargi.

<span id="page-58"></span>

### Indice

### A

|Abréviations.............................................................................................. 6|
|---|
|Absence De Communication Avec Le Variateur De Fréquence<br>...... 46|
|Avertissements...................................................................................... 52|

### C

|Câblage.................................................................................................... 39|
|---|
|Communication Par PDO................................................................... 15|
|Configuration............................................................................. 34, 38, 6|
|Connaissances Préliminaires............................................................... 5|

### D

|DeviceNet.................................................................................................. 5|
|---|
|Documentation....................................................................................... 5|
|Données|
|De Contrôle De Process................................................................. 15|
|De Process.......................................................................................... 15|
|D'état Du Process............................................................................. 15|
|E|

|E/S................................................................................................................. 6|
|---|
|É|
|État Des Voyants................................................................................... 45|
|E|
|EtherCAT.................................................................................................... 5|
|Ethernet.............................................................................. 10, 12, 37, 39|
|F|
|Fonctionnement Du Contrôle De Process................................... 17|
|H|
|Hypothèses De Départ.......................................................................... 5|

|M|
|---|
|Matériel.................................................................................................. 3, 5|
|Messages D'alarme.............................................................................. 52|
|Mot|
|D'alarme.............................................................................................. 49|
|D'avertissement................................................................................ 49|
|De Contrôle Conforme Au Profil FC (CTW)............................. 22|

|P|
|---|
|Paramètres|
|Paramètres..................................................................................... 3, 12|
|Du VLT.................................................................................................. 12|
|Précautions CEM................................................................................... 10|
|Profibus....................................................................................................... 5|
|Profil De Contrôle................................................................................. 17|

### R

|Référence................................................................................................... 6|
|---|
|Réglages IP.............................................................................................. 12|
|Réseau...................................................................................... 5, 10, 37, 7|

### S

|Secours CC................................................................................................. 5|
|---|
|Sécurité....................................................................................................... 3<br>T|
|Topologie................................................................................................ 10|
|U<br>Utilisation Des Références................................................................. 16|
|V<br>Vue D'ensemble....................................................................................... 8|

### U

|I<br>Influence Des Bornes D'entrées Digitales Sur Le Mode De<br>Contrôle Du FC...... 1|
|---|
|Installation........................................................................................ 3, 5, 7|
|IP21/Type 1................................................................................................ 5|
|L|

Le Variateur De Fréquence Ne Répond Pas Aux Signaux De Contrôle ...... 46 LED ............................................................................................................... 6
