# 9 Annexe

## 9.1 Listes des paramètres

|**Indice du**<br>**groupe**|**Nom du groupe**|**Indice de para-**<br>**mètre**|**Nom du paramètre**|**Numéro de para-**<br>**mètre**|**Type**|
|---|---|---|---|---|---|
|1|Réseau|||||
|1.2|Réglages réseau|||||
|||1.2.1|Réglages régionaux|3|enum|
|||1.2.2|Type de réseau|6|enum|
|1.3|Protection du réseau|||||
|||1.3.1|Action déséq. réseau|1412|enum|
|2|Conversion de puissance et<br>bus CC|||||
|2.1|État|||||
|||2.1.1|Tension bus CC|1630|uint32|
|||2.1.2|Thermique onduleur|1635|uint8|
|||2.1.3|Courant nominal unité|1636|uint16|
|||2.1.5|Limite de courant de sortie|1637|uint16|
|||2.1.9|Température du radiateur|1634|int8|
|||2.1.10|Fréquence de commutation en<br>temps réel|1866|int8|
|2.3|Protection|||||
|||2.3.1|Activation du contrôleur de surten-<br>sion|217|enum|
|||2.3.2|Contrôleur de surtension Kp|219|uint16|
|||2.3.6|Action perte de puissance|1410|enum|
|||2.3.7|Limite perte de puissance du contrô-<br>leur|1411|uint16|
|||2.3.8|Niveau récup. Sauvegarde cin.&arrêt|1415|uint32|
|||2.3.9|Niveau de perte de phase réseau ra-<br>pide|1417|uint16|
|||2.3.10|Puissance min. de perte de phase ré-<br>seau rapide|1418|uint16|
|||2.3.13|Freinage CC auto|7|enum|
|||2.3.14|Frq.sort.lim.hte|419|uint16|
|||2.3.15|Action en U limit.|1427|enum|
|||2.3.16|Fonct. en surcharge onduleur|1461|enum|
|||2.3.17|Avertissement température réglable|442|uint8|
|2.4|Modulation|||||
|||2.4.2|Fréquence de commutation min.|1463|enum|

![](_img/p0275-04.png){width=720px}

<span id="page-276"></span>

|**Indice du**|**Nom du groupe**|**Indice de para-**|**Nom du paramètre**|**Numéro de para-**|**Type**|
|---|---|---|---|---|---|
|**groupe**||**mètre**||**mètre**||
|||2.4.3|Fréquence de commutation|1401|enum|
|||2.4.5|Surmodulation|1403|enum|
|2.5|Contrôle du bus CC|||||
|||2.5.1|Facteur gain amort.|1408|uint8|
|||2.5.2|Compensation bus CC|1451|enum|
|2.7|Limite de courant de sortie|||||
|||2.7.1|Limite de courant de sortie %|418|uint16|
|||2.7.2|Limite de courant Kp|1430|uint16|
|||2.7.3|Limite de courant Ti|1431|uint16|
|||2.7.4|Ctrl.I limite, tps filtre|1432|uint16|
|||2.7.5|Délais Al./Limit.C|1424|uint8|
|3|Filtres et hacheur de freinage|||||
|3.1|État|||||
|||3.1.1|Énergie de freinage|1633|uint32|
|3.2|Hacheur de freinage|||||
|||3.2.1|Activation du hacheur de freinage|215|enum|
|||3.2.2|Réduction de la tension du hacheur<br>de freinage|214|uint16|
|3.3|Résistance de freinage|||||
|||3.3.2|Valeur de résistance de freinage|211|uint16|
|||3.3.3|Limite de puissance résistance de<br>freinage|212|uint32|
|4|Moteur|||||
|4.1|État|||||
|||4.1.1|Courant du moteur|1614|uint16|
|||4.1.2|Tension du moteur|1612|uint32|
|||4.1.3|Puissance électrique du moteur|1610|uint32|
|||4.1.4|Puissance moteur ch|1611|uint32|
|||4.1.5|Charge thermique du moteur|1618|uint8|
|||4.1.6|Fréquence|1613|uint32|
|||4.1.7|Fréquence %|1615|uint16|
|||4.1.8|Vitesse de l’arbre moteur|1617|int32|
|||4.1.10|Couple moteur|1616|int32|
|||4.1.11|Couple moteur %|1622|int16|
|4.2|Données moteur|||||
|4.2.1|Régl. généraux|||||
|||4.2.1.1|Type de moteur|110|enum|

<span id="page-277"></span>

|**Indice du**<br>**groupe**|**Nom du groupe**|**Indice de para-**<br>**mètre**|**Nom du paramètre**|**Numéro de para-**<br>**mètre**|**Type**|
|---|---|---|---|---|---|
|||4.2.1.2|Nombre de pôles|139|uint8|
|||4.2.1.3|Mode AMA|129|enum|
|||4.2.1.4|Longueur câble moteur|142|uint8|
|||4.2.1.5|Longueur câble moteur (pieds)|143|uint16|
|4.2.2|Données de la plaque signalé-<br>tique|||||
|||4.2.2.1|Puissance nominale|120|uint16|
|||4.2.2.2|Tension nominale|122|uint16|
|||4.2.2.3|Courant nominal|124|uint32|
|||4.2.2.4|Fréquence nominale|123|uint16|
|||4.2.2.5|Vitesse nominale|125|uint16|
|4.2.3|Moteur à induction asyn.|||||
|||4.2.3.1|Résistance du stator Rs|130|uint32|
|||4.2.3.2|Résistance du rotor Rr|131|uint32|
|||4.2.3.4|Réactance de fuite du stator - Xls|133|uint32|
|||4.2.3.6|Réactance de magnétisation - Xm|135|uint32|
|||4.2.3.7|Couple nominal cont. moteur|126|uint32|
|4.2.4|Moteur à magnétisation per-<br>manente|||||
|||4.2.4.1|FCEM à 1000 tr/min|140|uint16|
|||4.2.4.3|Inductance axe d Ld|137|int32|
|||4.2.4.4|Inductance axe d LdSat|144|int32|
|||4.2.4.6|Point de courant Ld|148|int16|
|||4.2.4.7|Inductance axe q Lq|138|int32|
|||4.2.4.8|Inductance axe q LqSat|145|int32|
|||4.2.4.10|Point de courant Lq|149|uint16|
|4.4|Contrôle moteur|||||
|4.4.1|Réglages généraux|||||
|||4.4.1.2|Magnétisation minimale AEO|1441|uint8|
|||4.4.1.3|Caractéristique de couple|103|enum|
|||4.4.1.4|Sens horaire|106|enum|
|||4.4.1.5|Largeur de bande de commande<br>moteur|108|enum|
|4.4.2|Frein CA|||||
|||4.4.2.1|Activation du frein CA|210|enum|
|||4.4.2.2|Courant max. frein CA|216|uint16|
|||4.4.2.3|Contrôle de la tension de freinage<br>CA Kp|188|uint16|

<span id="page-278"></span>

|**Indice du**|**Nom du groupe**|**Indice de para-**|**Nom du paramètre**|**Numéro de para-**|**Type**|
|---|---|---|---|---|---|
|**groupe**||**mètre**||**mètre**||
|4.4.3|Courbe U/F|||||
|||4.4.3.1|Point de tension|155|uint16|
|||4.4.3.2|Point de fréquence|156|uint16|
|4.4.4|Réglage dépendant|||||
|||4.4.4.1|Gain comp. glissement|162|int16|
|||4.4.4.2|Cste tps comp.gliss.|163|uint16|
|||4.4.4.3|Comp. charge à vitesse haute|161|int16|
|||4.4.4.4|Comp. charge à vit. basse|160|int16|
|||4.4.4.5|Gain att. rés.|164|uint16|
|||4.4.4.6|Cste tps passe-haut att. rés.|165|uint16|
|||4.4.4.7|Gain d’amortissement|114|int16|
|||4.4.4.8|Const. temps de filtre vitesse élevée|116|uint16|
|||4.4.4.9|Const. temps de filtre faible vitesse|115|uint16|
|||4.4.4.10|Const. temps de filtre tension|117|uint16|
|||4.4.4.11|Magnétisation à vitesse nulle pour<br>couple variable|150|uint16|
|||4.4.4.12|Magnétis. normale vitesse min [Hz]|152|uint16|
|||4.4.4.13|Niveau VT|1440|uint8|
|||4.4.4.14|Courant min. à faible vitesse|166|uint32|
|4.4.5|Compensation temps mort|||||
|||4.4.5.1|Niveau de compensation temps<br>mort|1407|uint8|
|||4.4.5.2|Niveau de courant polar. temps mort|1409|uint8|
|||4.4.5.3|Comp. temps mort Niveau de cou-<br>rant 0|1464|enum|
|||4.4.5.4|Compensation temps mort Déclass.<br>vitesse|1465|uint16|
|4.6|Protection|||||
|||4.6.1|Avertissement fréq. haute|441|uint16|
|||4.6.2|Avertissement fréq. basse|440|uint16|
|||4.6.3|Avertis. courant haut|451|uint32|
|||4.6.4|Avertis. courant bas|450|uint32|
|||4.6.7|Protection thermique du moteur|190|enum|
|||4.6.8|Source Thermistance|193|enum|
|||4.6.9|Ventil. ext. mot.|191|enum|
|||4.6.12|Surv. phase mot.|458|enum|
|||4.6.13|Niveau panne|1490|enum|
|||4.6.14|Sync. protec. rotor bloq.|3022|enum|

<span id="page-279"></span>

|**Indice du**|**Nom du groupe**|**Indice de para-**<br>|**Nom du paramètre**|**Numéro de para-**<br>|**Type**|
|---|---|---|---|---|---|
|**groupe**||**mètre**||**mètre**||
|||4.6.15|Sync. tps détect° rotor bloqué [s]|3023|uint8|
|5|Application|||||
|5.1|État|||||
|||5.1.1|Mot défaut 1|1690|uint32|
|||5.1.2|Mot défaut 2|1691|uint32|
|||5.1.3|Mot défaut 3|1697|uint32|
|||5.1.4|Mot d’avertissement 1|1692|uint32|
|||5.1.5|Mot d’avertissement 2|1693|uint32|
|||5.1.6|Mot d’avertissement 3|1698|uint32|
|||5.1.7|Mot de contrôle actif|1600|uint16|
|||5.1.8|Mot d’état du variateur|1603|uint16|
|||5.1.9|Mot d’état élargi|1694|uint32|
|||5.1.10|Mot d’état élargi 2|1695|uint32|
|||5.1.11|Numéro défaut actif|1855|uint16|
|||5.1.12|Active Warning Number|1856|uint16|
|||5.1.16|Référence [unité]|1601|int32|
|||5.1.17|Réf. [%]|1602|int16|
|||5.1.18|Réf. externe|1650|int16|
|||5.1.19|Valeur réelle princ. [%]|1605|int16|
|||5.1.20|Speed Error [RPM]|1644|int32|
|||5.1.21|Réf. vitesse après rampe [tr/min]|1648|int32|
|||5.1.26|Mot ctrl.1 port FC|1685|uint16|
|||5.1.27|Réf.1 port FC|1686|int16|
|5.2|Protection|||||
|||5.2.1|Avertis. référence haute|455|int32|
|||5.2.2|Avertis. référence basse|454|int32|
|||5.2.3|Avertis.retour haut|457|int32|
|||5.2.4|Avertis.retour bas|456|int32|
|||5.2.9|Fonction perte de charge|2260|enum|
|||5.2.10|Niveau de couple de détection de<br>perte de charge|2261|uint8|
|||5.2.11|Temporisation de détection de perte<br>de charge|2262|uint16|
|||5.2.16|Réponse chien de garde|804|enum|
|||5.2.17|Temporisation chien de garde|803|uint16|
|5.4|Mod. exploitation|||||
|||5.4.1|Sélection d’application|16|enum|

<span id="page-280"></span>

|**Indice du**|**Nom du groupe**|**Indice de para-**|**Nom du paramètre**|**Numéro de para-**|**Type**|
|---|---|---|---|---|---|
|**groupe**||**mètre**||**mètre**||
|||5.4.2|Mod. exploitation|100|enum|
|||5.4.3|Principe Contrôle Moteur|101|enum|
|||5.4.4|Configuration mode Local|105|enum|
|5.5|Commande|||||
|5.5.1|Régl. généraux|||||
|||5.5.1.1|Sélection source de commande|801|enum|
|||5.5.1.2|Source contrôle|802|enum|
|||5.5.1.6|Mot état configurable|813|enum|
|||5.5.1.7|Mot contrôle configurable|814|enum|
|||5.5.1.10|État exploi. à mise ss tension|4|enum|
|||5.5.1.15|Bouton [REM/LOC]|46|enum|
|||5.5.1.16|Bouton [Arrêt/Reset]|44|enum|
|5.5.2|Digital/Bus|||||
|||5.5.2.1|Sélect.roue libre|850|enum|
|||5.5.2.2|Sélect. arrêt rapide|851|enum|
|||5.5.2.3|Sélect.frein CC|852|enum|
|||5.5.2.4|Sélect.dém.|853|enum|
|||5.5.2.5|Sélect.Invers.|854|enum|
|||5.5.2.6|Sélect.proc.|855|enum|
|||5.5.2.7|Sélect. réf. prédéfinie|856|enum|
|5.5.3|Référence|||||
|||5.5.3.1|Plage de réf.|300|enum|
|||5.5.3.2|Réf/Unité retour|301|enum|
|||5.5.3.3|Référence maximale|303|int32|
|||5.5.3.4|Référence minimale|302|int32|
|||5.5.3.5|Fonction référence|304|enum|
|||5.5.3.6|Emplacement de la référence|313|enum|
|||5.5.3.7|Source référence 1|315|enum|
|||5.5.3.8|Source référence 2|316|enum|
|||5.5.3.9|Source référence 3|317|enum|
|||5.5.3.10|Référence prédéfinie|310|int16|
|||5.5.3.11|Réf. prédéf. relative|314|int16|
|||5.5.3.12|Source réf. mise à éch. relative|318|enum|
|||5.5.3.13|Gel delta progressif haut/bas|312|int16|
|||5.5.3.14|On Reference Window|305|int32|
|||5.5.3.20|Activer potentiomètre|45|enum|

![](_img/p0280-02.png){width=701px}

<span id="page-281"></span>

|**Indice du**|**Nom du groupe**|**Indice de para-**<br>|**Nom du paramètre**|**Numéro de para-**<br>|**Type**|
|---|---|---|---|---|---|
|**groupe**||**mètre**||**mètre**||
|5.5.4|Rampe|||||
|||5.5.4.1|Sélect. type rampe 1|340|enum|
|||5.5.4.2|Temps d’accél. rampe 1|341|uint32|
|||5.5.4.3|Temps de décél. rampe 1|342|uint32|
|||5.5.4.8|Sélect. type rampe 2|350|enum|
|||5.5.4.9|Temps d’accél. rampe 2|351|uint32|
|||5.5.4.10|Temps de décél. rampe 2|352|uint32|
|5.6|Réglages de démarrage|||||
|||5.6.1|Temps de démarrage à vitesse nulle|171|uint8|
|||5.6.2|Fonction au démar.|172|enum|
|||5.6.3|Activer démarrage à la volée|173|enum|
|||5.6.4|Vit.de dém.[Hz]|175|uint16|
|||5.6.5|Courant Démar.|176|uint32|
|||5.6.6|Boost du courant de démarrage|422|enum|
|||5.6.7|Vit. max. démar. [Hz]|178|uint16|
|||5.6.8|Temps maxi démarrage avant dé-<br>clenchement|179|uint8|
|||5.6.9|Tps rampe accél. démar.|382|uint32|
|||5.6.11|Sync. mode démar. moteur|170|enum|
|||5.6.12|Sync. courant détection moteur %|146|uint16|
|||5.6.13|Sync. temps de parking moteur|207|uint16|
|||5.6.14|Sync. courant de parking moteur %|206|uint16|
|||5.6.15|Sync. tps couple dém. élevé [s]|3020|uint16|
|||5.6.16|Sync. courant couple dém. élevé [%]|3021|uint32|
|5.7|Réglages d’arrêt|||||
|||5.7.1|Fonction à l’arrêt|180|enum|
|||5.7.2|Vit. min. pour fonct. à l’arrêt [Hz]|182|uint16|
|||5.7.3|Durée freinage CC|202|uint16|
|||5.7.4|Courant frein CC %|201|uint16|
|||5.7.5|Fréquence freinage CC|204|uint16|
|||5.7.6|I maintien CC %|200|uint16|
|||5.7.7|Temps rampe arrêt rapide|381|uint32|
|5.8|Commande de vitesse|||||
|||5.8.1|Sens de rotation|410|enum|
|||5.8.2|Vitesse moteur limite haute [Hz]|414|uint16|
|||5.8.3|Vitesse moteur limite basse [Hz]|412|uint16|
|||5.8.4|Mode Limites directionnelles|490|enum|

<span id="page-282"></span>

|**Indice du**|**Nom du groupe**|**Indice de para-**|**Nom du paramètre**|**Numéro de para-**|**Type**|
|---|---|---|---|---|---|
|**groupe**||**mètre**||**mètre**||
|||5.8.5|Vitesse limite positive [Hz]|492|uint16|
|||5.8.6|Vitesse limite négative [Hz]|494|uint16|
|||5.8.8|Comm.vitesse mode limite couple|420|enum|
|||5.8.11|Bande, limite haute|463|uint16|
|||5.8.12|Bande, limite basse|461|uint16|
|5.9|Marche par à-coups|||||
|||5.9.1|Tps rampe Jog.|380|uint32|
|||5.9.2|Réf. jogging 1|311|uint16|
|5.10|Commande de couple|||||
|||5.10.1|Limite couple moteur|416|uint16|
|||5.10.2|Limite couple régénérateur|417|uint16|
|||5.10.3|Com.couple mode limite vit.|421|enum|
|||5.10.4|Gain proportionnel PID couple|712|uint16|
|||5.10.5|Tps intégr. PI couple|713|uint16|
|||5.10.6|Délais Al./C.limit ?|1425|uint8|
|5.11|Commande de frein méca-<br>nique|||||
|||5.11.1|Vit. fermeture frein|222|uint16|
|||5.11.2|Temporisation de fermeture frein|223|uint8|
|||5.11.3|Activation courant frein|220|uint32|
|||5.11.4|Frein méc. av. changement sens|239|enum|
|5.12|Contrôle de process|||||
|5.12.1|État|||||
|||5.12.1.1|PID proc./Erreur|1890|int16|
|||5.12.1.2|PID proc./Sortie|1891|int16|
|||5.12.1.3|PID proc./Sortie lim. verr.|1892|int16|
|||5.12.1.4|PID proc./Sortie à l’éch. gain|1893|int16|
|||5.12.1.5|Valeur de retour|1652|int32|
|5.12.4|Retour|||||
|||5.12.4.1|Source retour 1|720|enum|
|||5.12.4.2|Source retour 2|722|enum|
|||5.12.4.3|Conversion retour 1|760|enum|
|||5.12.4.4|Conversion retour 2|762|enum|
|5.12.5|Contrôleur du PID|||||
|||5.12.5.1|Gain proportionnel PID|733|uint16|
|||5.12.5.2|Tps intégral PID|734|uint32|
|||5.12.5.4|Anti-enroulement activé|731|enum|

<span id="page-283"></span>

|**Indice du**<br>**groupe**|**Nom du groupe**|**Indice de para-**<br>**mètre**|**Nom du paramètre**|**Numéro de para-**<br>**mètre**|**Type**|
|---|---|---|---|---|---|
|||5.12.5.5|Temps de dérivée du PID|735|uint16|
|||5.12.5.6|PID limite gain diff.|736|uint16|
|||5.12.5.7|Contrôle normal/inversé PID|730|enum|
|||5.12.5.8|Vit. de dém. PID|732|uint16|
|||5.12.5.9|Largeur de bande sur réf.|739|uint8|
|5.12.6|Anticipation|||||
|||5.12.6.1|Facteur d’anticipation PID|738|uint16|
|5.12.7|Mode veille|||||
|||5.12.7.1|Mode veille en mode process en<br>boucle fermée|2202|enum|
|||5.12.7.2|Tps de fct min.|2240|uint16|
|||5.12.7.3|Tps de veille min.|2241|uint16|
|||5.12.7.4|Vit. réveil [Hz]|2243|uint16|
|||5.12.7.5|Différence réf/ret. réveil|2244|uint8|
|||5.12.7.6|Consign.surpres.|2245|int8|
|||5.12.7.7|Tps surpression max.|2246|uint16|
|||5.12.7.8|Vitesse veille [Hz]|2247|uint16|
|||5.12.7.9|Délai tempo. veille|2248|uint16|
|||5.12.7.10|Délai tempo. réveil|2249|uint16|
|5.13|Potentiomètre digital|||||
|5.13.1|État du potentiomètre digital|||||
|||5.13.1.1|Référence pot. digital|1653|int16|
|5.13.2|Contrôle potentiomètre digi-<br>tal|||||
|||5.13.2.1|Dimension de pas|390|uint16|
|||5.13.2.2|Restauration de puissance|392|enum|
|||5.13.2.3|Limite maximale|393|int16|
|||5.13.2.4|Limite minimale|394|int16|
|||5.13.2.5|Retard de rampe|395|uint32|
|5.27|Données du bus de terrain|||||
|||5.27.1|Sélection écriture PCD|842|enum|
|||5.27.2|Sélection lecture PCD|843|enum|
|||5.27.3|Déf. par utilis. PCD|844|uint16|
|6|Maintenance et Entretien|||||
|6.1|État|||||
|||6.1.1|N° dernier défaut|1530|uint8|
|||6.1.2|Heures mises ss tension|1500|uint32|

<span id="page-284"></span>

|**Indice du**<br>**groupe**|**Nom du groupe**|**Indice de para-**<br>**mètre**|**Nom du paramètre**|**Numéro de para-**<br>**mètre**|**Type**|
|---|---|---|---|---|---|
|||6.1.3|Heures fonction.|1501|uint32|
|||6.1.4|Compteur kWh|1502|uint32|
|||6.1.5|Mise sous tension|1503|uint32|
|||6.1.6|Surtemp.|1504|uint16|
|||6.1.7|Surtension|1505|uint16|
|||6.1.8|Reset comp. kWh|1506|enum|
|||6.1.9|Reset compt. heures de fonction.|1507|enum|
|||6.1.10|Cause du défaut interne|1531|int16|
|||6.1.11|Mémoire déf. : rampe 1|1532|uint32|
|6.2|Informations sur le logiciel|||||
|||6.2.1|Version application|1543|Visi-<br>bleS-|
||||||tring|
|||6.2.2|N°logic.carte ctrl.|1549|Visi-<br>bleS-|
||||||tring|
|||6.2.3|N°logic.carte puis|1550|Visi-<br>bleS-<br>tring|
|||6.2.7|Vers.logic. ECP|1548|Visi-<br>bleS-<br>tring|
|6.5|Ventilateur de refroidissement|||||
|||6.5.1|Mode de commande du ventilateur|1452|enum|
|6.6|Gestion des paramètres|||||
|||6.6.1|Process actuel|10|enum|
|||6.6.2|Programmation process|11|enum|
|||6.6.3|Liens process|12|enum|
|||6.6.4|Copie process|51|enum|
|||6.6.6|Mode reset|1420|enum|
|||6.6.7|Temps redémar. auto.|1421|uint16|
|||6.6.8|Mod. exploitation|1422|enum|
|||6.6.9|Code service|1429|uint32|
|||6.6.12|Copie ECP|50|enum|
|||6.6.20|Mot de passe|60|uint16|
|||6.6.21|Réglages production|1428|enum|
|||6.6.22|Paramètres définis|1592|uint16|

<span id="page-285"></span>

|**Indice du**|**Nom du groupe**|**Indice de para-**|**Nom du paramètre**|**Numéro de para-**|**Type**|
|---|---|---|---|---|---|
|**groupe**||**mètre**||**mètre**||
|||6.6.23|Identification du variateur|1598|Visi-<br>bleS-<br>tring|
|||6.6.26|Langue|1|enum|
|6.7|Identification du variateur|||||
|||6.7.1|Type variateur|1540|Visi-<br>bleS-|
||||||tring|
|||6.7.2|Partie puiss.|1541|Visi-<br>bleS-|
||||||tring|
|||6.7.3|Tension|1542|Visi-<br>bleS-<br>tring|
|||6.7.4|Code de modèle commandé|1544|Visi-<br>bleS-|
||||||tring|
|||6.7.6|Code variateur|1546|Visi-<br>bleS-|
||||||tring|
|||6.7.7|N° série variateur|1551|Visi-<br>bleS-|
||||||tring|
|||6.7.9|N° série carte puissance|1553|Visi-<br>bleS-|
||||||tring|
|8|Personnalisation|||||
|8.1|Lect.Paramétr|||||
|||8.1.1|Lect.Paramétr|1609|int32|
|||8.1.2|Unité lect. déf. par utilisateur|30|enum|
|||8.1.3|Val.min.lecture déf.par utilis.|31|int32|
|||8.1.4|Val.max. déf. par utilis.|32|int32|
|8.4|Contrôleur logique avancé|||||
|8.4.1|État|||||
|||8.4.1.1|État contr.|1638|uint8|
|||8.4.1.2|Compteur A|1672|int16|
|||8.4.1.3|Compteur B|1673|int16|
|8.4.2|Réglages SLC|||||
|||8.4.2.1|Activer contrôleur|1300|enum|
|||8.4.2.2|Démarrer contrôleur|1301|enum|
|||8.4.2.3|Arrêter contrôleur|1302|enum|

<span id="page-286"></span>

|**Indice du**<br>**groupe**|**Nom du groupe**|**Indice de para-**<br>**mètre**|**Nom du paramètre**|**Numéro de para-**<br>**mètre**|**Type**|
|---|---|---|---|---|---|
|||8.4.2.4|Reset contrôleur|1303|enum|
|8.4.3|Comparateurs|||||
|||8.4.3.1|Opérande comparateur|1310|enum|
|||8.4.3.2|Opérateur comparateur|1311|enum|
|||8.4.3.3|Valeur comparateur|1312|int32|
|8.4.4|Temporisations|||||
|||8.4.4.1|Temporisation|1320|uint32|
|8.4.5|Règles logiques|||||
|||8.4.5.1|Règle logique booléenne 1|1340|enum|
|||8.4.5.2|Opérateur de règle logique 1|1341|enum|
|||8.4.5.3|Règle logique booléenne 2|1342|enum|
|||8.4.5.4|Opérateur de règle logique 2|1343|enum|
|||8.4.5.5|Règle logique booléenne 3|1344|enum|
|8.4.6|États|||||
|||8.4.6.1|Événement|1351|enum|
|||8.4.6.2|Action|1352|enum|
|9|E/S|||||
|9.3|État E/S|||||
|||9.3.1|État des entrées digitales|1660|uint16|
|||9.3.2|État des sorties digitales|1666|uint16|
|||9.3.3|Sortie ANA T31 [mA]|1665|uint16|
|||9.3.4|Réglage T33|1661|enum|
|||9.3.5|Entrée ANA T33|1662|uint16|
|||9.3.6|Réglage T34|1663|enum|
|||9.3.7|Entrée ANA T34|1664|uint16|
|||9.3.8|Entrée impulsions T18 [Hz]|1668|int32|
|||9.3.9|Sortie impulsions T15 [Hz]|1669|int32|
|||9.3.10|Sortie relais|1671|uint16|
|9.4|Entrées/sorties digitales|||||
|9.4.1|Réglage de l’entrée digitale|||||
|||9.4.1.1|Mode E/S digitales|500|enum|
|||9.4.1.2|Entrée DIG T13|510|enum|
|||9.4.1.3|Entrée DIG T14|511|enum|
|||9.4.1.4|Entrée DIG T15|512|enum|
|||9.4.1.5|Entrée DIG T17|513|enum|
|||9.4.1.6|Entrée DIG T18|515|enum|

![](_img/p0286-02.png){width=701px}

<span id="page-287"></span>

|**Indice du**|**Nom du groupe**|**Indice de para-**<br>|**Nom du paramètre**|**Numéro de para-**<br>|**Type**|
|---|---|---|---|---|---|
|**groupe**||**mètre**||**mètre**||
|9.4.2|T15 comme sortie digitale|||||
|||9.4.2.1|Mode T15|501|enum|
|||9.4.2.2|Sortie DIG T15|530|enum|
|||9.4.2.3|T15 DO, retard ON|534|uint16|
|||9.4.2.4|T15 DO, retard OFF|535|uint16|
|9.4.3|Relais|||||
|||9.4.3.1|Fonction relais|540|enum|
|||9.4.3.2|Relais, retard ON|541|uint16|
|||9.4.3.3|Relais, retard OFF|542|uint16|
|9.4.4|T18 comme entrée impulsions|||||
|||9.4.4.1|F.haut. born.18|556|uint32|
|||9.4.4.2|F.bas. born.18|555|uint32|
|||9.4.4.3|Val.ret./réf.haut.born. 18|558|int32|
|||9.4.4.4|Val.ret./réf.bas.born. 18|557|int32|
|||9.4.4.5|Tps filtre pulses/18|559|uint16|
|||9.4.4.6|Polarité PWM T18|505|enum|
|||9.4.4.7|T18 Utilisation élevée|507|uint16|
|||9.4.4.8|T18 Utilisation faible|506|uint16|
|9.4.5|T15 comme sortie impulsions|||||
|||9.4.5.1|Fréq.puls./S.born.15|560|enum|
|||9.4.5.2|Fréq. max. sortie impulsions born.15|562|uint32|
|9.4.6|Ctrl par bus|||||
|||9.4.6.1|Ctrl bus sortie dig.&relais|590|uint32|
|||9.4.6.2|Ctrl par bus sortie impulsions<br>born.15|593|uint16|
|||9.4.6.3|Tempo. prédéfinie sortie impulsions<br>born.15|594|uint16|
|9.5|Entrées/sorties analogiques|||||
|9.5.1|Borne de sortie 31|||||
|||9.5.1.1|Mode T31|690|enum|
|||9.5.1.2|Sortie ANA T31|691|enum|
|||9.5.1.3|Échelle max. sortie T31|694|uint16|
|||9.5.1.4|Échelle min. sortie T31|693|uint16|
|||9.5.1.5|Sortie contrôle par bus T31|696|uint16|
|9.5.2|Borne d’entrée 33|||||
|||9.5.2.1|Mode T33|619|enum|
|||9.5.2.2|Ech.max.U/born.33|611|uint16|

<span id="page-288"></span>

|**Indice du**|**Nom du groupe**|**Indice de para-**|**Nom du paramètre**|**Numéro de para-**|**Type**|
|---|---|---|---|---|---|
|**groupe**||**mètre**||**mètre**||
|||9.5.2.3|Ech.min.U/born.33|610|uint16|
|||9.5.2.4|Ech.max.I/born.33|613|uint16|
|||9.5.2.5|Ech.min.I/born.33|612|uint16|
|||9.5.2.6|Val.ret./réf.haut.born. 33|615|int32|
|||9.5.2.7|Val.ret./réf.bas.born. 33|614|int32|
|||9.5.2.8|Tps filtre borne 33|616|uint16|
|||9.5.2.9|Échelle bande morte tension T33|617|uint16|
|||9.5.2.10|Échelle bande morte courant<br>born.33|618|uint16|
|||9.5.2.15|Zéro signal born.33|603|enum|
|9.5.3|Borne d’entrée 34|||||
|||9.5.3.1|Mode T34|629|enum|
|||9.5.3.2|Ech.max.U/born.34|621|uint16|
|||9.5.3.3|Ech.min.U/born.34|620|uint16|
|||9.5.3.4|Ech.max.I/born.34|623|uint16|
|||9.5.3.5|Ech.min.I/born.34|622|uint16|
|||9.5.3.6|Val.ret./réf.haut.born. 34|625|int32|
|||9.5.3.7|Val.ret./réf.bas.born. 34|624|int32|
|||9.5.3.8|Tps filtre borne 34|626|uint16|
|||9.5.3.9|Échelle bande morte tension T34|627|uint16|
|||9.5.3.10|Échelle bande morte courant T34|628|uint16|
|||9.5.3.15|Zéro signal born.34|604|enum|
|9.5.4|Référence du potentiomètre|||||
|||9.5.4.1|Réf.haut. potentiomètre|682|int32|
|||9.5.4.2|Réf.bas. potentiomètre|681|int32|
|9.5.6|Zéro signal|||||
|||9.5.6.1|Réponse zéro signal|600|uint8|
|||9.5.6.2|Fonction/Tempo60|601|enum|
|10|Connectivité|||||
|10.1|Réglage Port FC|||||
|||10.1.1|Protocole|830|enum|
|||10.1.2|Adresse|831|uint8|
|||10.1.3|Vit. transmission|832|enum|
|||10.1.4|Parité/bits arrêt|833|enum|
|||10.1.5|Retard réponse max|836|uint16|
|||10.1.6|Retard réponse min.|835|uint16|
|10,2|Diagnostics port FC|||||

<span id="page-289"></span>

Variateurs de fréquence iC2-Micro > Guide d’application > Annexe

|**Indice du**<br>**groupe**|**Nom du groupe**|**Indice de para-**<br>**mètre**|**Nom du paramètre**|**Numéro de para-**<br>**mètre**|**Type**|
|---|---|---|---|---|---|
|||10.2.1|Compt.message bus|880|uint32|
|||10.2.2|Compt.erreur bus|881|uint32|
|||10.2.3|Compt.message suiveur|882|uint32|
|||10.2.4|Compt.erreur suiveur|883|uint32|
|||10.2.5|Mess. suiveurs envoyés|884|uint32|
|||10.2.6|Erreurs tempo suiveur|885|uint32|
|||10.2.7|Reset diagnostics port FC|888|enum|

<span id="page-290"></span>

![](_img/p0290-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.
