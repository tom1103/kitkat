# 8 Maintenance, diagnostics et dépannage

## 8.1 Maintenance et service

Dans des conditions de fonctionnement normal et avec des profils de charge normaux, le variateur de fréquence ne nécessite aucune maintenance tout au long de sa durée de vie. Pour éviter pannes, dangers et dommages en raison de connexions trop serrées au niveau de la borne, de présence de poussière, etc., examiner le variateur de fréquence à intervalles réguliers en fonction des conditions d'exploitation. Remplacer les pièces usées ou endommagées par des pièces de rechange d'origine ou standard. Pour le service et l'assistance, contacter le fournisseur local Danfoss.

## AVERTISSEMENTDÉMARRAGE IMPRÉVU

**Lorsque le variateur de fréquence est connecté au secteur CA, à l’alimentation CC ou est en répartition de la charge, le moteur peut démarrer à tout moment. Un démarrage imprévu pendant la programmation, une opération d'entretien ou de réparation peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré par un commutateur externe, un ordre du bus série, un signal de référence d'entrée, à partir du LCP, par commande à distance à l'aide du Logiciel de programmation MCT 10 ou suite à la suppression d'une condition de panne.**

**Pour éviter un démarrage imprévu du moteur :**

- **Déconnecter le variateur de fréquence du secteur.**

- **Activer la touche [Off/Reset] sur le LCP avant de programmer les paramètres.**

- **Câbler et assembler entièrement le variateur de fréquence, le moteur et tous les équipements entraînés avant de connecter le variateur de fréquence au secteur CA, à l'alimentation CC ou en répartition de la charge.**

## 8.2 Types d'avertissement et d'alarme

|**Type d'aver-**|**Description**|
|---|---|
|**tissement et**<br>**d'alarme**||
|Avertissement|Un avertissement signale une condition de<br>fonctionnement anormal qui génère une alarme.<br>Un avertissement s'arrête lorsque la condition<br>anormale est supprimée.|
|Alarme|Une alarme signale une erreur qui nécessite une<br>attention particulière immédiatement. La panne<br>déclenche toujours un arrêt ou une alarme<br>verrouillée. Réinitialiser le variateur après une<br>alarme.<br>Réinitialiser le variateur de l’une des 4 manières<br>suivantes :<br>**•** <sup>appuyer sur [Reset]/[Off/Reset]</sup>|
||**•** <sup>ordre de réinitialisation via une entrée</sup><br>digitale|
||**•** <sup>ordre de réinitialisation via la communication</sup><br>série|
||**•** <sup>reset automatique.</sup>|

##### Déclenchement

En cas de déclenchement, le variateur cesse de fonctionner afin d’éviter tout endommagement du variateur et des autres équipements. Lors d’un déclenchement, le moteur s’arrête en roue libre. La logique du variateur continue à fonctionner et à surveiller l’état du variateur. Une fois que la cause de la panne est supprimée, le variateur peut être réinitialisé.

##### Alarme verrouillée

En cas d’ alarme verrouillée, le variateur cesse de fonctionner afin d’éviter tout endommagement du variateur et des autres équipements. Lors d’une alarme verrouillée, le moteur s’arrête en roue libre. La logique du variateur continue à fonctionner et à surveiller l’état du variateur. Le variateur lance une alarme verrouillée seulement lorsque des fautes graves susceptibles d’endommager le variateur ou d’autres équipements se produisent. Une fois les pannes réparées, lancer un cycle de puissance avant de réinitialiser le variateur.

<span id="page-56"></span>

## 8.3 Affichage d'avertissement et d'alarme

![](_img/p0056-04.png){width=297px}

**Illustration 8.1 Affichage d'avertissement**

Une alarme ou une alarme verrouillée s'affiche sur l'écran avec le numéro d'alarme.

![](_img/p0056-07.png){width=302px}

**Illustration 8.2 Alarme/alarme verrouillée**

Outre le texte et le code d'alarme sur l'écran du variateur de fréquence, 3 voyants d'état sont présents. Le voyant d'avertissement est jaune pendant un avertissement. Le voyant d'alarme est rouge et clignote pendant une alarme.

![](_img/p0056-10.png){width=291px}

**Illustration 8.3 Voyants d’état**

<span id="page-57"></span>

## 8.4 Liste des avertissements et alarmes

### 8.4.1 Liste des codes d'alarme/avertissement

Un (X) dans le Tableau 8.1 indique que l'avertissement ou l'alarme s'est produit(e).

|**N°**|**Description**|**Avertis-**<br>**sement**|**Alarme**|**Alarme**<br>**verrouillée**|**Cause**|
|---|---|---|---|---|---|
|2|Déf.zéro signal|X|X|–|Le signal sur la borne 53 ou 54 équivaut à moins de<br>50 % de la valeur définie auparamétre 6-10 Ech.min.U/<br>born.53, auparamétre 6-20 Ech.min.U/born.54et au<br>paramétre 6-22 Ech.min.I/born.54.|
|3|Pas de moteur|X|–|–|Aucun moteur n'a été connecté à la sortie du variateur<br>de fréquence.|
|4|Perte phase secteur<sup>1)</sup>|X|X|X|Absence de l'une des phases secteur ou fluctuations trop<br>importantes de la tension. Vérifier la tension d’alimen-<br>tation.|
|7|DC overvoltage<sup>1)</sup>|X|X|–|La tension du circuit intermédiaire dépasse la limite.|
|8|DC undervoltage<sup>1)</sup>|X|X|–|La tension du circuit intermédiaire est inférieure à la<br>limite d'avertissement basse tension.|
|9|Inverter overloaded|X|X|–|Durée trop longue de charge supérieure à 100 %.|
|10|Motor ETR overtemperature|X|X|–|Le moteur est trop chaud en raison d'une charge de plus<br>de 100 % trop longue.|
|11|Motor thermistor overtempe-<br>rature|X|X|–|La thermistance ou la liaison de la thermistance sont<br>interrompues, ou le moteur est trop chaud.|
|12|Torque limit|X|X|–|Le couple dépasse la valeur définie au<br>paramétre 4-16 Mode moteur limite coupleou au<br>paramétre 4-17 Mode générateur limite couple.|
|13|Overcurrent|X|X|X|La limite de courant de pointe de l’onduleur est<br>dépassée. Si cette alarme survient lors de la mise sous<br>tension, vérifier si les câbles de puissance ne sont pas<br>connectés par erreur aux bornes du moteur.|
|14|Ground fault|–|X|X|Présence fuite à la masse d’une phase de sortie.|
|16|Short circuit|–|X|X|Court-circuit dans le moteur ou aux bornes du moteur.|
|17|Control word timeout|X|X|–|Absence de communication avec le variateur de<br>fréquence.|
|25|Brake resistor short-circuited|–|X|X|Résistance de freinage court-circuitée et fonction de<br>freinage déconnectée.|
|26|Brake overload|X|X|–|La puissance transmise à la résistance de freinage lors<br>des 120 dernières s dépasse la limite. Corrections<br>possibles : réduire l'énergie de freinage en diminuant la<br>vitesse ou en allongeant le temps de rampe.|
|27|Brake IGBT/brake chopper short-<br>circuited|–|X|X|Transistor de freinage court-circuité et fonction de<br>freinage déconnectée.|
|28|Brake check|–|X|–|La résistance de freinage n'est pas connectée/ne marche<br>pas.|
|30|U phase loss|–|X|X|Phase U moteur absente. Vérifier la phase.|
|31|V phase loss|–|X|X|Phase V moteur absente. Vérifier la phase.|
|32|W phase loss|–|X|X|Phase W moteur absente. Vérifier la phase.|
|34|Fieldbus fault|X|X|–|Des erreurs de communication PROFIBUS ont eu lieu.|
|35|Option fault|–|X|–|Le bus de terrain détecte des erreurs internes.|

<span id="page-58"></span>

|**N°**|**Description**|**Avertis-**<br>**sement**|**Alarme**|**Alarme**<br>**verrouillée**|**Cause**|
|---|---|---|---|---|---|
|36|Panne secteur|X|X|–|Cet avertissement/alarme n'est actif que si la tension<br>d'alimentation du variateur de fréquence est inférieure à<br>la valeur duparamétre 14-11 Tension secteur si panne<br>secteuret si leparamétre 14-10 Panne secteurn'est PAS<br>réglé sur[0] Pas de fonction.|
|38|Internal fault|–|X|X|Contacter le fournisseur Danfoss local.|
|40|Overload T27|X|–|–|Vérifier la charge connectée à la borne 27 ou supprimer<br>le raccordement en court-circuit.|
|46|Alim. carte puis.|–|X|X|–|
|47|24 V supply low|X|X|X|L’alimentation 24 V CC peut être surchargée.|
|49|Speed limit|–|X|–|La vitesse du moteur est inférieure à la limite spécifiée au<br>paramétre 1-87 Arrêt vit. basse [Hz].|
|50|AMA calibration failed|–|X|–|Une erreur d'étalonnage s'est produite.|
|51|AMA check Unomand Inom|–|X|–|Configuration erronée pour tension et/ou courant du<br>moteur.|
|52|AMA low Inom|–|X|–|Le courant moteur est trop bas. Vérifier les réglages.|
|53|AMA big motor|–|X|–|La puissance du moteur est trop importante pour que<br>l'AMA puisse fonctionner.|
|54|AMA small motor|–|X|–|La puissance du moteur est trop faible pour que l'AMA<br>puisse fonctionner.|
|55|AMA parameter range|–|X|–|Les valeurs des paramètres du moteur sont hors de la<br>plage admissible. L'AMA ne fonctionne pas.|
|56|AMA interrupt|–|X|–|L’AMA est interrompue.|
|57|AMA timeout|–|X|–|–|
|58|AMA internal|–|X|–|Contacter Danfoss.|
|59|Current limit|X|X|–|Variateur de fréquence en surcharge.|
|60|External interlock|–|X|–|Fonction de blocage externe activée.|
|61|Encoder loss (Perte codeur)|X|X|–|–|
|63|Frein méca. bas|–|X|–|Le courant moteur effectif n'a pas dépassé le courant<br>d'activation du frein au cours de la temporisation du<br>démarrage.|
|65|Control card temp|X|X|X|La température de déclenchement de la carte de<br>commande a dépassé la limite supérieure.|
|67|Option change|–|X|–|Une nouvelle option est détectée ou une option installée<br>est enlevée.|
|68|Safe Torque Off<sup>2)</sup>|X|X|–|La fonction STO est activée. Si la fonction STO est en<br>mode de redémarrage manuel (par défaut), pour<br>reprendre le fonctionnement normal, appliquer 24 V CC<br>aux bornes 37 et 38, puis créer un signal de reset (via le<br>bus de terrain, une E/S digitale ou la touche [Reset]/[Off/<br>Reset]). Si la fonction STO est en mode de redémarrage<br>automatique, l'application de 24 V CC aux bornes 37 et<br>38 ramène automatiquement le variateur de fréquence<br>en fonctionnement normal.|
|69|Power card temp|X|X|X|La température de déclenchement de la carte de<br>puissance a dépassé la limite supérieure.|
|80|Drive initialized to default value|–|X|–|Tous les réglages des paramètres sont initialisés aux<br>réglages par défaut.|

<span id="page-59"></span>

|**N°**|**Description**|**Avertis-**<br>**sement**|**Alarme**|**Alarme**<br>**verrouillée**|**Cause**|
|---|---|---|---|---|---|
|87|Freinage CC auto|X|–|–|Se produit sur le secteur IT lorsque le variateur de<br>fréquence lâche le moteur et que la tension CC est<br>supérieure à 830 V sur les unités 400 V ou à 425 V sur les<br>unités 200 V. Le moteur consomme de l'énergie sur le<br>circuit intermédiaire. Cette fonction peut être activée ou<br>désactivée auparamétre 0-07 Freinage CC auto IT.|
|88|Option detection|–|X|X|L'option est retirée avec succès.|
|95|Broken belt|X|X|–|–|
|99|Rotor verrouillé|–|X|–|Le rotor est bloqué.|
|120|Position control fault|–|X|–|–|
|126|Motor rotating|–|X|–|Le moteur PM tourne lors de l'AMA.|
|127|Back EMF too high|X|–|–|La FCEM du moteur PM est trop élevée avant le<br>démarrage.|
|188|STO internal fault<sup>2)</sup>|–|X|–|L'alimentation 24 V CC est connectée à une seule des 2<br>bornes STO (37 et 38) ou une panne est détectée dans<br>les canaux STO. S'assurer que les deux bornes sont<br>alimentées par l'alimentation 24 V CC et que l'écart entre<br>les signaux aux 2 bornes est inférieur à 12 ms. Si la<br>panne a toujours lieu, contacter le fournisseur local<br>Danfoss.|
|nw<br>run|Pas en fonction.|–|–|–|Les paramètres ne peuvent être modifiés qu'avec le<br>moteur à l'arrêt.|
|Err.|Saisie d'un mot de passe erroné|–|–|–|Se produit lors de l'utilisation d'un mot de passe erroné<br>pour modifier un paramètre protégé par mot de passe.|

**Tableau 8.1 Liste des codes d'avertissements et alarmes**

1) Ces pannes peuvent provenir de perturbations du secteur. L'installation d'un filtre de ligne Danfoss peut rectifier ce problème.

2) Cette alarme ne peut pas être réinitialisée automatiquement via le paramétre 14-20 Mode reset.

Pour le diagnostic, afficher les mots d'alarme, d'avertissement et d'état élargi.

|**Bit**|**Hex**|**Déc**|**Mot d'alarme**<br>**(paramétre 16-**<br>**90 Mot**<br>**d'alarme)**|**Mot d'alarme 2**<br>**(paramétre 16-91**<br>**Mot d'alarme 2)**|**Mot**<br>**d'alarme 3**<br>**(paramétre**<br>**16-97 Alar**<br>**m Word 3)**|**Mot d'avertis-**<br>**sement**<br>**(paramétre 16-9**<br>**2 Mot avertis.)**|**Mot**<br>**d'avertis-**<br>**sement 2**<br>**(paramétre**<br>**16-93 Mot**<br>**d'avertis-**<br>**sement 2)**|**Mot d'état**<br>**élargi**<br>**(paramétre 16-**<br>**94 Mot état**<br>**élargi)**|**Mot d'état**<br>**élargi 2**<br>**(paramétre 16-9**<br>**5 Mot état**<br>**élargi 2)**|
|---|---|---|---|---|---|---|---|---|---|
|0|000000<br>01|1|Brake check|Réservé|STO<br>function<br>fault|Réservé|Réservé|Rampe en<br>cours|Off|
|1|000000<br>02|2|Pwr. card temp|Alim. carte puis.|MM alarm|Pwr. card temp|Réservé|Adaptation<br>AMA|Manuel/<br>automatique|
|2|000000<br>04|4|Earth fault|Réservé|Réservé|Réservé|Réservé|Démarrage<br>CW/CCW|Profibus OFF1<br>actif|
|3|000000<br>08|8|Temp. carte<br>ctrl.|Réservé|Réservé|Temp. carte ctrl.|Réservé|Ralentissement|Profibus OFF2<br>actif|
|4|000000<br>10|16|Dép.tps.mot<br>ctrl|Réservé|Réservé|Dép.tps.mot ctrl|Réservé|Rattrapage|Profibus OFF3<br>actif|
|5|000000<br>20|32|Overcurrent|Réservé|Réservé|Overcurrent|Réservé|Avertis.retour<br>haut|Réservé|

<span id="page-60"></span>

|**Bit**|**Hex**|**Déc**|**Mot d'alarme**<br>**(paramétre 16-**<br>**90 Mot**<br>**d'alarme)**|**Mot d'alarme 2**<br>**(paramétre 16-91**<br>**Mot d'alarme 2)**|**Mot**<br>**d'alarme 3**<br>**(paramétre**<br>**16-97 Alar**<br>**m Word 3)**|**Mot d'avertis-**<br>**sement**<br>**(paramétre 16-9**<br>**2 Mot avertis.)**|**Mot**<br>**d'avertis-**<br>**sement 2**<br>**(paramétre**<br>**16-93 Mot**<br>**d'avertis-**<br>**sement 2)**|**Mot d'état**<br>**élargi**<br>**(paramétre 16-**<br>**94 Mot état**<br>**élargi)**|**Mot d'état**<br>**élargi 2**<br>**(paramétre 16-9**<br>**5 Mot état**<br>**élargi 2)**|
|---|---|---|---|---|---|---|---|---|---|
|6|000000<br>40|64|Torque limit|Réservé|Réservé|Torque limit|Réservé|Avertis.retour<br>bas|Réservé|
|7|000000<br>80|128|Surt.therm.mot.|Réservé|Réservé|Surt.therm.mot.|Réservé|Courant de<br>sortie haut|Comm.prete|
|8|000001<br>00|256|Motor ETR over|Broken belt|Réservé|Motor ETR over|Courroie<br>cassée|Courant de<br>sortie bas|Variateur de<br>fréquence prêt|
|9|000002<br>00|512|Inverter overld.|Réservé|Réservé|Inverter overld.|Réservé|Fréq. sortie<br>haute|Arrêt rapide|
|10|000004<br>00|1024|Sous-tension<br>CC|Start failed|Réservé|Sous-tension CC|Réservé|Fréq. sortie<br>basse|Frein-CC|
|11|000008<br>00|2048|DC overvolt.|Speed limit|Réservé|DC overvolt.|Réservé|Contrôle<br>freinage OK|Arrêt|
|12|000010<br>00|4096|Short circuit|External interlock|Réservé|Réservé|Réservé|Freinage max.|Réservé|
|13|000020<br>00|8192|Réservé|Réservé|Réservé|Réservé|Réservé|Freinage|Demande gel<br>sortie|
|14|000040<br>00|16384|Perte phase s.|Réservé|Réservé|Perte phase s.|Réservé|Réservé|Gel sortie|
|15|000080<br>00|32768|AMA pas OK|Réservé|Réservé|Pas de moteur|Freinage<br>CC auto|OVC active|Demande de<br>jogging|
|16|000100<br>00|65536|Déf.zéro signal|Réservé|Réservé|Déf.zéro signal|Réservé|Frein CA|Jogging|
|17|000200<br>00|131072|Internal fault|Réservé|Réservé|Réservé|Réservé|Réservé|Démarr.<br>demandé|
|18|000400<br>00|262144|Brake overload|Réservé|Réservé|Limite puissance<br>résistance<br>freinage|Réservé|Réservé|Démarrage|
|19|000800<br>00|524288|U phase loss|Réservé|Réservé|Réservé|Réservé|Référence<br>haute|Réservé|
|20|001000<br>00|1048576|V phase loss|Option detection|Réservé|Réservé|Overload<br>T27|Référence basse|Retard démar.|
|21|002000<br>00|2097152|W phase loss|Option fault|Réservé|Réservé|Réservé|Réservé|Veille|
|22|004000<br>00|4194304|Fieldbus fault|Rotor verrouillé|Réservé|Fieldbus fault|Module de<br>mémoire|Réservé|Augm. veille|
|23|008000<br>00|8388608|Alim. 24 V bas|Position ctrl. fault|Réservé|Alim. 24 V bas|Réservé|Réservé|En fonction|
|24|010000<br>00|16777216|Panne secteur|Réservé|Réservé|Panne secteur|Réservé|Réservé|Bipasse|
|25|020000<br>00|33554432|Réservé|Current limit|Réservé|Current limit|Réservé|Réservé|Réservé|
|26|040000<br>00|67108864|Résistance de<br>freinage|Réservé|Réservé|Réservé|Réservé|Réservé|External<br>interlock|
|27|080000<br>00|13421772<br>8|Brake IGBT|Réservé|Réservé|Réservé|Réservé|Réservé|Réservé|
|28|100000<br>00|26843545<br>6|Option change|Réservé|Réservé|Encoder loss<br>(Perte codeur)|Réservé|Réservé|Démarr. volée<br>actif|

<span id="page-61"></span>

|**Bit**|**Hex**|**Déc**|**Mot d'alarme**<br>**(paramétre 16-**<br>**90 Mot**<br>**d'alarme)**|**Mot d'alarme 2**<br>**(paramétre 16-91**<br>**Mot d'alarme 2)**|**Mot**<br>**d'alarme 3**<br>**(paramétre**<br>**16-97 Alar**<br>**m Word 3)**|**Mot d'avertis-**<br>**sement**<br>**(paramétre 16-9**<br>**2 Mot avertis.)**|**Mot**<br>**d'avertis-**<br>**sement 2**<br>**(paramétre**<br>**16-93 Mot**<br>**d'avertis-**<br>**sement 2)**|**Mot d'état**<br>**élargi**<br>**(paramétre 16-**<br>**94 Mot état**<br>**élargi)**|**Mot d'état**<br>**élargi 2**<br>**(paramétre 16-9**<br>**5 Mot état**<br>**élargi 2)**|
|---|---|---|---|---|---|---|---|---|---|
|29|200000<br>00|53687091<br>2|Variateur de<br>fréquence<br>initialisé|Encoder loss<br>(Perte codeur)|Réservé|Réservé|Back EMF<br>too high|Réservé|Avertissement<br>nettoyage<br>radiateur|
|30|400000<br>00|10737418<br>24|Safe Torque Off|Réservé|Réservé|Safe Torque Off|Réservé|Réservé|Réservé|
|31|800000<br>00|21474836<br>48|Frein méca. bas|Réservé|Réservé|Réservé|Réservé|Base données<br>occupée|Réservé|

**Tableau 8.2 Description du mot d'alarme, du mot d'avertissement et du mot d'état élargi**

**8 8**

<span id="page-62"></span>

## 8.5 Dépannage

|**Symptôme**|**Cause possible**|**Test**|**Solution**|
|---|---|---|---|
||Arrêt LCP|Vérifier si la touche [Off] a été<br>enfoncée.|Appuyer sur [Auto On] ou [Hand On]<br>(selon le mode d'exploitation) pour<br>faire fonctionner le moteur.|
||Signal de démarrage absent (veille)|Vérifier que le<br>paramétre 5-10 E.digit.born.18est bien<br>réglé pour la borne 18 (utiliser le<br>réglage par défaut).|Appliquer un signal de démarrage<br>valide pour démarrer le moteur.|
|Moteur ne<br>fonctionnant pas|Signal de roue libre du moteur actif<br>(roue libre)|Vérifier que leparamétre 5-12 Terminal<br>27 Digital Inputest bien réglé pour la<br>borne 27 (utiliser le réglage par<br>défaut).|Appliquer 24 V à la borne 27 ou<br>programmer cette borne sur[0]<br>Inactif.|
||Source du signal de référence<br>erronée|Vérifier les points suivants :<br>**•** <sup>Le signal de référence est local,</sup><br>distant ou une référence bus ?<br>**•** <sup>Référence prédéfinie active ?</sup><br>**•** <sup>Connexion des bornes correcte ?</sup><br>**•** <sup>Mise à l'échelle des bornes</sup><br>correcte ?<br>**•** <sup>Signal de référence disponible ?</sup>|Programmer les réglages corrects.<br>Régler la référence prédéfinie active<br>dans legroupe de paramètres 3-1*<br>Consignes.Vérifier que le câblage est<br>correct. Vérifier la mise à l’échelle des<br>bornes. Vérifier le signal de référence.|
|L t t|Limite de rotation du moteur|Vérifier que leparamétre 4-10 Sens de<br>rotation du moteurest correctement<br>programmé.|Programmer les réglages corrects.|
|e moeur ourne<br>dans le mauvais<br>sens|Signal d'inversion actif|Vérifier si un ordre d’inversion est<br>programmé pour la borne augroupe<br>de paramètres 5-1* Entrées digitales.|Désactiver le signal d’inversion.|
||Connexion des phases moteur<br>incorrecte|Changer leparamétre 1-06 Clockwise<br>Direction.||
|Moteur n’atteignant<br>as la vitesse|Les limites de fréquence sont mal<br>réglées|Vérifier les limites de sortie au<br>paramétre 4-14 Vitesse moteur limite<br>haute [Hz]et au<br>paramétre 4-19 Frq.sort.lim.hte.|Programmer des limites correctes.|
|p<br>maximale|Signal d'entrée de référence<br>incorrectement mis à l'échelle|Vérifier la mise à l'échelle du signal<br>d'entrée de référence dans legroupe<br>de paramètres 6-0* Mode E/S ana.et le<br>groupe de paramètres 3-1* Consignes.|Programmer les réglages corrects.|
|La vitesse du<br>moteur est instable|Réglages des paramètres éventuel-<br>lement incorrects|Vérifier les réglages de tous les<br>paramètres du moteur, y compris tous<br>les réglages de compensation du<br>moteur. Pour le fonctionnement en<br>boucle fermée, contrôler les réglages<br>du PID.|Vérifier les réglages dugroupe de<br>paramètres 6-0* Mode E/S ana.|
|Le moteur tourne<br>de façon irrégulière|Surmagnétisation possible|Rechercher les réglages incorrects du<br>moteur dans tous les paramètres du<br>moteur.|Vérifier les réglages du moteur dans<br>lesgroupes de paramètres 1-2* Motor<br>Data, 1-3* Données mot. av. Iet1-5*<br>Load indep. setting.|
|Le moteur ne freine<br>pas|Éventuels réglages incorrects au<br>niveau des paramètres de freinage.<br>Rampes de décélération peut-être<br>trop courtes.|Vérifier les paramètres de freinage.<br>Vérifier les réglages du temps de<br>rampe.|Vérifier lesgroupes de paramètres 2-0*<br>Frein-CCet3-0* Limites de réf.|

<span id="page-63"></span>

|**Symptôme**|**Cause possible**|**Test**|**Solution**|
|---|---|---|---|
||Court-circuit entre phases|Court-circuit entre phases du moteur<br>ou du panneau. Rechercher de<br>possibles courts-circuits sur les phases<br>du moteur et du panneau.|Éliminer les courts-circuits détectés.|
|Fusibles d'alimen-<br>tation ouverts ou<br>déclenchement du<br>disjoncteur|Surcharge moteur|Le moteur est en surcharge pour<br>l’application.|Effectuer le test de démarrage et<br>vérifier que le courant du moteur<br>figure dans les spécifications. Si le<br>courant du moteur dépasse le<br>courant de pleine charge de la<br>plaque signalétique, le moteur ne<br>peut fonctionner qu'avec une charge<br>réduite. Examiner les spécifications<br>pour l’application.|
||Connexions desserrées|Procéder à une vérification avant le<br>démarrage pour rechercher les<br>éventuelles connexions desserrées.|Serrer les connexions desserrées.|
|Déséquilibre du<br>|Problème lié à l'alimentation secteur<br>(voir la description de l'alarme 4,<br>Perte phase s.).|Décaler les fils de l'alimentation<br>d'entrée d'une position sur le variateur<br>de fréquence : A vers B, B vers C, C<br>vers A.|Si le déséquilibre de la colonne suit<br>le fil, il s'agit d'un problème de<br>puissance. Contrôler l'alimentation<br>secteur.|
|courant secteur<br>supérieur à 3 %|Problème lié au variateur de<br>fréquence|Décaler les fils de l'alimentation<br>d'entrée d'une position sur le variateur<br>de fréquence : A vers B, B vers C, C<br>vers A.|Si le déséquilibre de colonne reste<br>sur la même borne d'entrée, il s'agit<br>d'un problème dans l'unité. Contacter<br>le fournisseur.|
|Déséquilibre du<br>courant du moteur|Problème avec le moteur ou le fil du<br>moteur|Décaler les fils du moteur de sortie<br>d'une position : U vers V, V vers W, W<br>vers U.|Si le déséquilibre de la colonne suit<br>le fil, le problème se trouve dans le<br>moteur ou le câblage du moteur.<br>Vérifier le moteur et le câblage du<br>moteur.|
|supérieur à 3 %|Problème lié au variateur de<br>fréquence|Décaler les fils du moteur de sortie<br>d'une position : U vers V, V vers W, W<br>vers U.|Si le déséquilibre de la colonne reste<br>sur la même borne de sortie, il existe<br>un problème dans l’unité. Contacter<br>le fournisseur.|
|Bruit acoustique ou<br>vibration (p. ex. une<br>lame de ventilateur||Fréquences critiques de bipasse à<br>l'aide des paramètres dugroupe de<br>paramètres 4-6* Bipasse vit.|i|
|fait du bruit ou<br>transmet des|Résonances, p. ex. dans le moteur/<br>système de ventilateur|Désactiver la surmodulation au<br>paramétre 14-03 Overmodulation.|Vérifier si le bruit et/ou la vibration<br>ont été réduits à une limite<br>bl|
|vibrations à||Augmenter l'atténuation des|acceptae.|
|certaines||résonances au||
|fréquences)||paramétre 1-64 Resonance Dampening.||

**Tableau 8.3 Dépannage**

<span id="page-64"></span>
