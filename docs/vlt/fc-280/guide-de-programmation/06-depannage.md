# 6 Dépannage

## 6.1 Avertissements et alarmes

Lorsque le disjoncteur du variateur de fréquence détecte une condition de panne ou une panne en suspens, un avertissement ou une alarme est émis. Si l'écran clignote sur le LCP, cela indique une condition d'alarme ou d'avertissement et le code associé s'affiche sur la ligne 2. Un avertissement précède parfois l'alarme.

### 6.1.1 Alarmes

Une alarme entraîne un arrêt verrouillé du variateur de fréquence (opération interrompue). Le variateur de fréquence compte 3 conditions d'arrêt affichées sur la ligne 1 :

#### Arrêt (redémarrage auto)

Le variateur de fréquence est programmé pour redémarrer automatiquement après correction de la panne. Le nombre de tentatives de reset automatique peut être continu ou limité à un nombre programmé de tentatives. Si le nombre sélectionné de tentatives de reset automatique est dépassé, la condition d'arrêt se transforme en arrêt (reset).

#### Arrêt (reset)

Requiert la réinitialisation du variateur de fréquence avant le fonctionnement après la correction d'une panne. Pour réinitialiser le variateur de fréquence manuellement, appuyer sur [Reset] ou utiliser une entrée numérique ou un ordre de bus de terrain. Sur le NLCP, Arrêt et Reset correspondent à la même touche, [Off/Reset]. Si la touche [Off/Reset] est utilisée pour réinitialiser le variateur de fréquence, appuyer sur [Start] pour lancer un ordre d'exécution en mode Hand on ou Auto on.

#### Alarme verrouillée (disque>secteur)

Déconnecter l'alimentation d'entrée CA du secteur au variateur de fréquence assez longtemps pour que l'écran devienne noir. Éliminer la condition de défaut et remettre sous tension. Après la mise sous tension, l'indication de défaut passe à l'arrêt (reset) et permet la réinitialisation manuelle, numérique ou par bus de terrain.

l'envoi vers les bornes du moteur. La ligne 1 identifie l'avertissement en langage clair et la ligne 2 identifie le numéro d'avertissement.

### 6.1.3 Messages d'alarme/avertissement

Les voyants à l'avant du variateur de fréquence et un code sur l'affichage signalent un avertissement ou une alarme.

|Avertissement|Jaune|
|---|---|
|Alarme|Rouge clignotant|

**Tableau 6.1 Indication LED**

Un avertissement indique une condition qui demande une attention particulière ou une tendance qui peut éventuellement exiger une intervention. Un avertissement reste actif jusqu'à ce que la cause en soit éliminée. Dans certaines circonstances, le fonctionnement du moteur peut continuer.

Une alarme déclenche un arrêt. Le déclenchement coupe l'alimentation du moteur. Il peut être réinitialisé une fois la condition éliminée en appuyant sur la touche [Reset] ou via une entrée digitale (groupe de paramètres 5-1* Entrées digitales). L'événement à l'origine d'une alarme ne peut pas endommager le variateur de fréquence ni provoquer de conditions dangereuses. Pour reprendre l'exploitation, les alarmes doivent être remises à zéro une fois leur cause éliminée.

Le reset peut se faire de 3 façons :

- appuyer sur [Reset] ;

- via une entrée digitale ;

- via la communication série/le bus de terrain optionnel.

**AVIS!**

**Après un reset manuel à l'aide de la touche [Reset], il faut appuyer sur la touche [Auto On] pour redémarrer le moteur.**

### 6.1.2 Avertis.

Un avertissement précède une alarme.

Pendant un avertissement, le variateur de fréquence reste opérationnel, même si l'avertissement clignote tant que la condition persiste. Le variateur de fréquence peut cependant réduire la condition d'avertissement. Par exemple, si l'avertissement affiché était alarme 12, Limite de couple, le variateur de fréquence réduirait la vitesse afin de compenser la condition de surcourant. Parfois, si la condition n'est pas corrigée ou s'aggrave, une condition d'alarme est activée et le variateur de fréquence cesse

Une alarme verrouillée se produit en cas d'alarme qui peut endommager le variateur de fréquence ou les équipements raccordés. L'alimentation du moteur est coupée. Une alarme verrouillée ne peut être réinitialisée qu'après que la condition a été supprimée par un cycle de mise hors tension puis sous tension. Une fois que le problème a été résolu, seule l'alarme continue de clignoter jusqu'à la réinitialisation du variateur de fréquence.

<span id="page-135"></span>

Les mots d'alarme, d'avertissement et d'état élargi peuvent être lus à des fins diagnostiques par l'intermédiaire du bus de terrain ou du bus de terrain optionnel.

### 6.1.4 Liste des codes d'alarme/avertissement

Un (X) dans le Tableau 6.2 indique que l'avertissement ou l'alarme se sont produits.

|**N°**|**Description**|**Avertis-**<br>**sement**|**Alarme**|**Alarme**<br>**verrouillée**|**Cause**|
|---|---|---|---|---|---|
|2|Déf zéro signal|X|X|–|Le signal sur la borne 53 ou 54 équivaut à moins de<br>50 % de la valeur définie auxparamétre 6-10 Terminal 53<br>Low Voltage,paramétre 6-20 Terminal 54 Low Voltageet<br>paramétre 6-22 Terminal 54 Low Current.|
|3|Pas de moteur|X|–|–|Aucun moteur n'a été connecté à la sortie du variateur<br>de fréquence.|
|4|Perte phase secteur<sup>1)</sup>|X|X|X|Absence de l'une des phases secteur ou fluctuations trop<br>importantes de la tension. Vérifier la tension d'alimen-<br>tation.|
|7|Surtension CC<sup>1)</sup>|X|X|–|La tension du circuit intermédiaire dépasse la limite.|
|8|Sous-tension CC<sup>1)</sup>|X|X|–|La tension du circuit intermédiaire est inférieure à la<br>limite d'avertissement basse tension.|
|9|Surcharge var.|X|X|–|Durée trop longue de charge supérieure à 100 %.|
|10|Surchauffe ETR mot.|X|X|–|Le moteur est trop chaud en raison d'une charge de plus<br>de 100 % trop longue.|
|11|Surchauffe therm. mot.|X|X|–|La thermistance ou la liaison de la thermistance sont<br>interrompues, ou le moteur est trop chaud.|
|12|Limite de couple|X|X|–|Le couple dépasse la valeur définie au<br>paramétre 4-16 Torque Limit Motor Modeou au<br>paramétre 4-17 Torque Limit Generator Mode.|
|13|Surcourant|X|X|X|La limite de courant de pointe de l'onduleur est<br>dépassée. Si cette alarme survient lors de la mise sous<br>tension, vérifier si les câbles de puissance ne sont pas<br>connectés par erreur aux bornes du moteur.|
|14|Défaut terre|–|X|X|Présence fuite à la masse d'une phase de sortie.|
|16|Court-circuit|–|X|X|Court-circuit dans le moteur ou aux bornes du moteur.|
|17|Dépas. tps mot de contrôle|X|X|–|Absence de communication avec le variateur de<br>fréquence.|
|25|Résist. frein.|–|X|X|Résistance de freinage court-circuitée et fonction de<br>freinage déconnectée.|
|26|Frein surcharge|X|X|–|La puissance transmise à la résistance de freinage lors<br>des 120 dernières s dépasse la limite. Corrections<br>possibles : Réduire l'énergie de freinage en diminuant la<br>vitesse ou en allongeant le temps de rampe.|
|27|Court-circuit IGBT frein/hacheur<br>de frein|–|X|X|Transistor de freinage court-circuité et fonction de<br>freinage déconnectée.|
|28|Test frein|–|X|–|La résistance de freinage n'est pas connectée/ne marche<br>pas.|
|30|Phase U abs.|–|X|X|Phase U moteur absente. Vérifier la phase.|
|31|Phase V abs.|–|X|X|Phase V moteur absente. Vérifier la phase.|
|32|Phase W abs.|–|X|X|Phase W moteur absente. Vérifier la phase.|
|34|Défaut com.bus|X|X|–|Des erreurs de communication PROFIBUS ont eu lieu.|
|35|Erreur option|–|X|–|Le bus de terrain détecte des erreurs internes.|

<span id="page-136"></span>

|**N°**|**Description**|**Avertis-**<br>**sement**|**Alarme**|**Alarme**<br>**verrouillée**|**Cause**|
|---|---|---|---|---|---|
|36|Défaut secteur|X|X|–|Cet avertissement/alarme n'est actif que si la tension<br>d'alimentation du variateur de fréquence est inférieure à<br>la valeur duparamétre 14-11 Mains Fault Voltage Levelet<br>si leparamétre 14-10 Mains FailureN'est PAS réglé sur[0]<br>Pas de fonction.|
|38|Erreur interne|–|X|X|Contacter le fournisseur Danfoss local.|
|40|Surcharge T27|X|–|–|Vérifier la charge connectée à la borne 27 ou supprimer<br>le raccordement en court-circuit.|
|46|Panne tension commande de<br>grille|–|X|X|–|
|47|Alim. 24 V bas|X|X|X|L'alimentation 24 V CC peut être surchargée.|
|49|Vitesse limite|–|X|–|La vitesse du moteur est inférieure à la limite spécifiée au<br>paramétre 1-87 Arrêt vit. basse [Hz].|
|50|AMA calibrage échoué|–|X|–|Une erreur s'est produite.|
|51|AMA U et Inom|–|X|–|Configuration erronée pour tension et/ou courant du<br>moteur.|
|52|AMA I nom. bas|–|X|–|Le courant moteur est trop bas. Vérifier les réglages.|
|53|AMAgrosmoteur|–|X|–|La puissance du moteur est trop importante pour que<br>l'AMA puisse fonctionner.|
|54|AMA-petit mot|–|X|–|La puissance du moteur est trop faible pour que l'AMA<br>puisse fonctionner.|
|55|AMA hors gam.|–|X|–|Les valeurs des paramètres du moteur sont hors de la<br>plage admissible. L'AMA ne fonctionne pas.|
|56|AMA interromp.|–|X|–|L'AMA est interrompue.|
|57|Dépas. tps AMA|–|X|–|–|
|58|AMA déf. Int.|–|X|–|Contacter Danfoss.|
|59|Limite de courant|X|X|–|Variateur de fréquence en surcharge.|
|60|Verrouillage ext.|–|X|–|Fonction de blocage externe activée.|
|61|Perte codeur|X|X|–|–|
|63|Frein mécanique bas|–|X|–|Le courant moteur effectif n'a pas dépassé le courant<br>d'activation du frein au cours de la temporisation du<br>démarrage.|
|65|Temp. carte ctrl|X|X|X|La température de déclenchement de la carte de<br>commande a dépassé la limite supérieure.|
|67|Modif. option|–|X|–|Une nouvelle option est détectée ou une option installée<br>est enlevée.|
|68|Safe Torque Off<sup>2)</sup>|X|X|–|La fonction STO est activée. Si la fonction STO est en<br>mode de redémarrage manuel (par défaut), pour<br>reprendre le fonctionnement normal, appliquer 24 V CC<br>aux bornes 37 et 38, puis créer un signal de reset (via le<br>bus de terrain, une E/S digitale ou la touche [Reset]/[Off/<br>Reset]). Si la fonction STO est en mode de redémarrage<br>automatique, l'application de 24 V CC aux bornes 37 et<br>38 ramène automatiquement le variateur de fréquence<br>en fonctionnement normal.|
|69|T° carte puis.|X|X|X|La température de déclenchement de la carte de<br>puissance a dépassé la limite supérieure.|
|80|Variateur initialisé à val. défaut|–|X|–|Tous les réglages des paramètres sont initialisés aux<br>réglages d'usine par défaut.|

<span id="page-137"></span>

|**N°**|**Description**|**Avertis-**<br>**sement**|**Alarme**|**Alarme**<br>**verrouillée**|**Cause**|
|---|---|---|---|---|---|
|87|Freinage CC auto|X|–|–|Se produit sur le secteur IT lorsque le variateur de<br>fréquence lâche le moteur et que la tension CC est<br>supérieure à 830 V sur les unités 400 V ou à 425 V sur les<br>unités 200 V. Le moteur consomme de l'énergie sur le<br>circuit intermédiaire. Cette fonction peut être activée ou<br>désactivée auparamétre 0-07 Auto DC Braking.|
|88|Détection option|–|X|X|L'option est retirée avec succès.|
|95|Courroie cassée|X|X|–|–|
|99|Rotor verrouillé|–|X|–|Le rotor est bloqué.|
|120|Défait de contrôle de position|–|X|–|–|
|126|Moteur en rotation|–|X|–|Le moteur PM tourne lors de l'AMA.|
|127|Tension FCEM trop élevée|X|–|–|La FCEM du moteur PM est trop élevée avant le<br>démarrage.|
|188|STO défaut interne<sup>2)</sup>|–|X|–|L'alimentation 24 V CC est connectée à une seule des 2<br>bornes STO (37 et 38) ou une panne est détectée dans<br>les canaux STO. S'assurer que les deux bornes sont<br>alimentées par l'alimentation 24 V CC et que l'écart entre<br>les signaux aux 2 bornes est inférieur à 12 ms. Si la<br>panne a toujours lieu, contacter le fournisseur local<br>Danfoss.|
|nw<br>run|Pas en fonction.|–|–|–|Les paramètres ne peuvent être modifiés qu'avec le<br>moteur à l'arrêt.|
|Err.|Saisie d'un mot de passe erroné|–|–|–|Se produit lors de l'utilisation d'un mot de passe erroné<br>pour modifier un paramètre protégé par mot de passe.|

**Tableau 6.2 Liste des codes d'avertissements et alarmes**

1) Ces pannes peuvent provenir de perturbations du secteur. L'installation d'un filtre de ligne Danfoss peut rectifier ce problème.

2) Cette alarme ne peut pas être réinitialisée automatiquement via le paramétre 14-20 Reset Mode.

Pour le diagnostic, afficher les mots d'alarme, d'avertissement et d'état élargi.

|**prédéfinie**|**Hex**|**Déc**|**Mot**<br>**d'alarme**<br>**(paramétre 1**<br>**6-90 Alarm**<br>**Word)**|**Mot**<br>**d'alarme 2**<br>**(paramétre 1**<br>**6-91 Alarm**<br>**Word 2)**|**Mot**<br>**d'alarme 3**<br>**(paramétre**<br>**16-97 Alarm**<br>**Word 3)**|**Mot d'aver-**<br>**tissement**<br>**(paramétre 1**<br>**6-92 Warning**<br>**Word)**|**Mot d'aver-**<br>**tissement 2**<br>**(paramétre 1**<br>**6-93 Warnin**<br>**g Word 2)**|**Mot d'état**<br>**élargi**<br>**(paramétre 1**<br>**6-94 Ext.**<br>**Status Word)**|**Mot d'état**<br>**élargi 2**<br>**(paramétre 16-95**<br>**Ext. Status Word**<br>**2)**|
|---|---|---|---|---|---|---|---|---|---|
|0|00000001|1|Test frein|Réservé|STO<br>function<br>fault|Réservé|Réservé|Marche<br>rampe|Inactif|
|1|00000002|2|T° carte puis.|Panne<br>tension<br>commande<br>de grille|MM alarm|T° carte puis.|Réservé|Adaptation<br>AMA|Mode manuel/<br>automatique|
|2|00000004|4|Défaut de<br>mise à la<br>terre|Réservé|Réservé|Réservé|Réservé|Démarrage<br>SH/SAH|Profibus OFF1 actif|
|3|00000008|8|Ctrl T° carte|Réservé|Réservé|Ctrl T° carte|Réservé|Ralentis-<br>sement|Profibus OFF2 actif|
|4|00000010|16|Dép.tps.mot<br>ctrl|Réservé|Réservé|Dép.tps.mot<br>ctrl|Réservé|Rattrapage|Profibus OFF3 actif|
|5|00000020|32|Surcourant|Réservé|Réservé|Surcourant|Réservé|Sign.retour ht|Réservé|

<span id="page-138"></span>

|**prédéfinie**|**Hex**|**Déc**|**Mot**<br>**d'alarme**<br>**(paramétre 1**<br>**6-90 Alarm**<br>**Word)**|**Mot**<br>**d'alarme 2**<br>**(paramétre 1**<br>**6-91 Alarm**<br>**Word 2)**|**Mot**<br>**d'alarme 3**<br>**(paramétre**<br>**16-97 Alarm**<br>**Word 3)**|**Mot d'aver-**<br>**tissement**<br>**(paramétre 1**<br>**6-92 Warning**<br>**Word)**|**Mot d'aver-**<br>**tissement 2**<br>**(paramétre 1**<br>**6-93 Warnin**<br>**g Word 2)**|**Mot d'état**<br>**élargi**<br>**(paramétre 1**<br>**6-94 Ext.**<br>**Status Word)**|**Mot d'état**<br>**élargi 2**<br>**(paramétre 16-95**<br>**Ext. Status Word**<br>**2)**|
|---|---|---|---|---|---|---|---|---|---|
|6|00000040|64|Limite de<br>couple|Réservé|Réservé|Limite de<br>couple|Réservé|Sign.retour<br>bs|Réservé|
|7|00000080|128|Surt.therm.m<br>ot.|Réservé|Réservé|Surt.therm.m<br>ot.|Réservé|Courant de<br>sortie haut|Commande prête|
|8|00000100|256|Surch.ETR<br>mot.|Courroie<br>cassée|Réservé|Surch.ETR<br>mot.|Courroie<br>cassée|Courant de<br>sortie bas|Variateur de<br>fréquence prêt|
|9|00000200|512|Surch.ondule<br>ur|Réservé|Réservé|Surch.ondule<br>ur|Réservé|Fréq. sortie<br>haute|Arrêt rapide|
|10|00000400|1024|Sous-tension<br>CC|Échec au<br>démar.|Réservé|Sous-tension<br>CC|Réservé|Fréq. sortie<br>basse|Freinage CC|
|11|00000800|2048|Surtension<br>CC|Vitesse<br>limite|Réservé|Surtension<br>CC|Réservé|Contrôle<br>freinage OK|Arrêt|
|12|00001000|4096|Court-circuit|Verrouillage<br>ext.|Réservé|Réservé|Réservé|Freinage<br>max.|Réservé|
|13|00002000|8192|Réservé|Réservé|Réservé|Réservé|Réservé|Freinage|Demande de gel|
|14|00004000|1638<br>4|Perte phase<br>s.|Réservé|Réservé|Perte phase<br>s.|Réservé|Réservé|Gel sortie|
|15|00008000|3276<br>8|AMA pas OK|Réservé|Réservé|Pas de<br>moteur|Freinage CC<br>auto|OVC active|Demande de<br>jogging|
|16|00010000|6553<br>6|Déf zéro<br>signal|Réservé|Réservé|Déf zéro<br>signal|Réservé|Frein CA|Jogging|
|17|00020000|1310<br>72|Erreur<br>interne|Réservé|Réservé|Réservé|Réservé|Réservé|Démarr. demandé|
|18|00040000|2621<br>44|Frein<br>surcharge|Réservé|Réservé|Limite<br>puissance<br>résistance<br>freinage|Réservé|Réservé|Démarrage|
|19|00080000|5242<br>88|Phase U abs.|Réservé|Réservé|Réservé|Réservé|Référence<br>élevée|Réservé|
|20|00100000|1048<br>576|Phase V abs.|Détection<br>option|Réservé|Réservé|Surcharge<br>T27|Référence<br>basse|Retard démar.|
|21|00200000|2097<br>152|Phase W<br>abs.|Erreur<br>option|Réservé|Réservé|Réservé|Réservé|Veille|
|22|00400000|4194<br>304|Défaut<br>com.bus|Rotor<br>verrouillé|Réservé|Défaut<br>com.bus|Module<br>mémoire|Réservé|Augment. de veille|
|23|00800000|8388<br>608|Alim. 24 V<br>bas|Défaut de<br>contrôle de<br>position|Réservé|Alim. 24 V<br>bas|Réservé|Réservé|Fonctionne|
|24|01000000|1677<br>7216|Défaut<br>secteur|Réservé|Réservé|Défaut<br>secteur|Réservé|Réservé|Bipasse|
|25|02000000|3355<br>4432|Réservé|Limite de<br>courant|Réservé|Limite de<br>courant|Réservé|Réservé|Réservé|
|26|04000000|6710<br>8864|Résistance<br>de freinage|Réservé|Réservé|Réservé|Réservé|Réservé|Verrouillage ext.|
|27|08000000|1342<br>1772<br>8|Frein IGBT|Réservé|Réservé|Réservé|Réservé|Réservé|Réservé|

<span id="page-139"></span>

|**prédéfinie**|**Hex**|**Déc**|**Mot**<br>**d'alarme**<br>**(paramétre 1**<br>**6-90 Alarm**<br>**Word)**|**Mot**<br>**d'alarme 2**<br>**(paramétre 1**<br>**6-91 Alarm**<br>**Word 2)**|**Mot**<br>**d'alarme 3**<br>**(paramétre**<br>**16-97 Alarm**<br>**Word 3)**|**Mot d'aver-**<br>**tissement**<br>**(paramétre 1**<br>**6-92 Warning**<br>**Word)**|**Mot d'aver-**<br>**tissement 2**<br>**(paramétre 1**<br>**6-93 Warnin**<br>**g Word 2)**|**Mot d'état**<br>**élargi**<br>**(paramétre 1**<br>**6-94 Ext.**<br>**Status Word)**|**Mot d'état**<br>**élargi 2**<br>**(paramétre 16-95**<br>**Ext. Status Word**<br>**2)**|
|---|---|---|---|---|---|---|---|---|---|
|28|10000000|2684<br>3545<br>6|Modif.<br>option|Réservé|Réservé|Perte codeur|Réservé|Réservé|Démar. volée actif|
|29|20000000|5368<br>7091<br>2|Variateur de<br>fréquence<br>initialisé|Perte codeur|Réservé|Réservé|Tension<br>FCEM trop<br>élevée|Réservé|Avertissement<br>nettoyage<br>radiateur|
|30|40000000|1073<br>7418<br>24|Safe Torque<br>Off|Réservé|Réservé|Safe Torque<br>Off|Réservé|Réservé|Réservé|
|31|80000000|2147<br>4836<br>48|Frein méca.<br>bas|Réservé|Réservé|Réservé|Réservé|Base<br>données<br>occupée|Réservé|

**Tableau 6.3 Description du mot d'alarme, du mot d'avertissement et du mot d'état élargi**

#### AVERTISSEMENT/ALARME 2, Déf zéro signal

Cet avertissement ou cette alarme s'affichent uniquement s'ils ont été programmés au paramétre 6-01 Fonction/ Tempo60. Le signal sur l'une des entrées analogiques est inférieur à 50 % de la valeur minimale programmée pour cette entrée. Cette condition peut provenir d'un câblage rompu ou d'un dispositif défectueux qui envoie le signal.

#### Dépannage

- Vérifier les connexions de toutes les bornes d'entrées analogiques. Bornes de la carte de commande 53 et 54 pour les signaux, borne 55 commune.

- Vérifier que la programmation du variateur de fréquence et les réglages du commutateur correspondent au type de signal analogique.

- Effectuer un test de signal des bornes d'entrée.

#### AVERTISSEMENT/ALARME 4, Perte phase secteur

Une phase manque du côté de l'alimentation ou le déséquilibre de la tension secteur est trop élevé. Ce message apparaît aussi en cas de panne du redresseur d'entrée. Les options sont programmées au par. paramétre 14-12 Fonct.sur désiqui.réseau.

#### Dépannage

- Vérifier la tension d'alimentation et les courants d'alimentation du variateur de fréquence.

#### AVERTISSEMENT/ALARME 7, Surtension CC

Si la tension du circuit intermédiaire est supérieure à la limite, le variateur de fréquence s'arrête au bout d'un moment.

#### Dépannage

- Prolonger le temps de rampe.

- Modifier le type de rampe.

#### AVERTISSEMENT/ALARME 8, Sous-tension CC

Si la tension du circuit intermédiaire (CC) chute en dessous de la limite de sous-tension, le variateur de fréquence s'arrête après un délai défini. La durée est fonction de la taille de l'unité.

#### Dépannage

- Vérifier si la tension d'alimentation correspond bien à la tension du variateur de fréquence.

- Effectuer un test de la tension d'entrée.

- Effectuer le test du circuit de faible charge.

#### AVERTISSEMENT/ALARME 9, Surcharge onduleur

Le variateur de fréquence est sur le point de s'arrêter en raison d'une surcharge (courant trop élevé pendant trop longtemps). Le compteur de la protection thermique électronique de l'onduleur émet un avertissement à 90 % et s'arrête à 100 % avec une alarme. Le variateur de fréquence ne peut pas être remis à zéro tant que le compteur n'est pas inférieur à 0 %.

L’erreur vient du fait que la surcharge du variateur de fréquence est supérieure à 100 % pendant une durée trop longue.

#### Dépannage

- Comparer le courant de sortie indiqué sur le LCP avec le courant nominal du variateur de fréquence.

- Comparer le courant de sortie indiqué sur le LCP avec le courant du moteur mesuré.

<span id="page-140"></span>

- Afficher la charge thermique du variateur de fréquence sur le LCP et contrôler la valeur. Si la valeur dépasse le courant nominal continu du variateur de fréquence, le compteur augmente. Si la valeur est inférieure au courant continu nominal du variateur de fréquence, le compteur diminue.

#### AVERTISSEMENT/ALARME 10, Température surcharge moteur

La protection thermique électronique (ETR) signale que le moteur est trop chaud. Choisir au paramétre 1-90 Protect. thermique mot. si le variateur de fréquence doit émettre un avertissement ou une alarme lorsque le compteur a atteint 100 %. La panne survient lors d'une surcharge de moteur à plus de 100 % pendant trop longtemps.

#### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que le courant du moteur réglé dans le paramétre 1-24 Courant moteur est correct.

- Veiller à ce que les données du moteur dans les paramètres 1-20 à 1-25 soient correctement réglées.

- L'exécution d'une AMA au paramétre 1-29 Adaptation auto. au moteur (AMA) adapte plus précisément le variateur de fréquence au moteur et réduit la charge thermique.

**AVERTISSEMENT/ALARME 11, Surchauffe therm. mot.** Vérifier si la thermistance n'est pas déconnectée. Choisir au paramétre 1-90 Protect. thermique mot. si le variateur de fréquence doit émettre un avertissement ou une alarme.

#### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- En cas d'utilisation de la borne 53 ou 54, vérifier que la thermistance est correctement connectée entre la borne 53 ou 54 (entrée de tension analogique) et la borne 50 (alimentation +10 V). Vérifier aussi que le commutateur de la borne 53 ou 54 est réglé sur tension. Vérifier que le paramétre 1-93 Thermistor Source sélectionne la borne 53 ou 54.

- En cas d'utilisation des bornes 18, 19, 32 ou 33 (entrées digitales), vérifier que la thermistance est correctement connectée entre la borne d'entrée digitale utilisée (seulement PNP entrée digitale) et la borne 50. Sélectionner la borne à utiliser au paramétre 1-93 Thermistor Source.

#### AVERTISSEMENT/ALARME 12, Limite de couple

Le couple a dépassé la valeur du paramétre 4-16 Mode moteur limite couple ou du paramétre 4-17 Mode générateur limite couple. Le Paramétre 14-25 Délais Al./C.limit ? peut être utilisé pour modifier cela en passant d'une condition d'avertissement uniquement à un avertissement suivi d'une alarme.

#### Dépannage

- Si la limite du couple du moteur est dépassée pendant la rampe d'accélération, rallonger le temps de rampe d'accélération.

- Si la limite du couple générateur est dépassée pendant la rampe de décélération, rallonger le temps de rampe de décélération.

- Si la limite de couple est atteinte pendant le fonctionnement, augmenter la limite de couple. S'assurer que le système peut fonctionner de manière sûre à un couple plus élevé.

- Examiner l'application pour chercher d'éventuels appels de courant excessifs sur le moteur.

#### AVERTISSEMENT/ALARME 13, Surcourant

La limite de courant de pointe de l'onduleur (environ 200 % du courant nominal) est dépassée. L'avertissement dure environ 5 s, après quoi le variateur de fréquence s'arrête et émet une alarme. Cette panne peut résulter d'une charge dynamique ou d'une accélération rapide avec des charges à forte inertie.

#### Dépannage

- Couper l'alimentation et vérifier si l'arbre moteur peut tourner.

- Vérifier que la taille du moteur correspond au variateur de fréquence.

- Vérifier que les données du moteur sont correctes aux paramètres 1-20 à 1-25.

#### ALARME 14, Défaut terre (masse)

Présence d'un courant des phases de sortie à la masse, dans le câble entre le variateur de fréquence et le moteur ou dans le moteur lui-même.

#### Dépannage

- Mettre le variateur de fréquence hors tension et réparer le défaut de mise à la terre.

- Rechercher les défauts de mise à la terre dans le moteur en mesurant la résistance à la terre des fils du moteur et du moteur à l'aide d'un mégohmmètre.

#### ALARME 16, Court-circuit

Il y a un court-circuit dans le moteur ou le câblage du moteur.

- Mettre le variateur de fréquence hors tension et remédier au court-circuit.

<span id="page-141"></span>

**AVERTISSEMENT/ALARME 17, Dépas. tps mot de contrôle** Absence de communication avec le variateur de fréquence. L'avertissement est uniquement actif si le paramétre 8-04 Mot de ctrl.Fonct.dépas.tps N'est PAS réglé sur [0] Inactif.

Si le paramétre 8-04 Mot de ctrl.Fonct.dépas.tps a été positionné sur [5] Arrêt et alarme, un avertissement apparaît. Le variateur de fréquence décélère alors jusqu'à l'arrêt, en émettant une alarme. Le Paramétre 8-03 Ctrl.Action dépas.tps pourrait être augmenté.

#### ALARME 28, Test frein

La résistance de freinage n'est pas connectée ou ne marche pas.

#### Dépannage

- Vérifier si la résistance de freinage est raccordée ou si elle est trop grosse pour le variateur de fréquence.

#### ALARME 30, Phase U moteur absente

La phase U moteur entre le variateur de fréquence et le moteur est absente.

#### Dépannage

- Vérifier les connexions sur le câble de communication série.

- Augmenter le paramétre 8-03 Mot de ctrl.Action dépas.tps.

- Vérifier le fonctionnement de l'équipement de communication.

- Vérifier si l'installation est conforme aux exigences CEM.

#### ALARME 25, Court-circuit résistance de freinage

La résistance de freinage est contrôlée pendant le démarrage. En cas de court-circuit, la fonction de freinage est désactivée et l'alarme est émise. Le variateur de fréquence est arrêté.

#### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la connexion de la résistance de freinage.

#### AVERTISSEMENT/ALARME 26, Limite puissance résistance freinage

La puissance transmise à la résistance de freinage est calculée comme une valeur moyenne portant sur les 120 dernières secondes de fonctionnement. Le calcul s'appuie sur la tension de circuit intermédiaire et sur la valeur de la résistance de freinage définie au paramétre 2-11 Brake Resistor (ohm). L'avertissement est actif lorsque la puissance de freinage dégagée est supérieure à la valeur définie au paramétre 2-12 Brake Power Limit (kW). Le variateur de fréquence disjoncte si l'avertissement dure 1200 s.

#### Dépannage

- Réduire l'énergie de freinage en diminuant la vitesse ou en allongeant le temps de rampe.

#### ALARME 27, Court-circuit IGBT frein/hacheur de frein

Le transistor de freinage est contrôlé pendant le démarrage. En cas de court-circuit, la fonction de freinage est désactivé et une alarme est émise. Le variateur de fréquence est arrêté.

#### Dépannage

- Mettre le variateur de fréquence hors tension et retirer la résistance de freinage.

#### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la phase U moteur.

#### ALARME 31, Phase V moteur absente

La phase V moteur entre le variateur de fréquence et le moteur est absente.

#### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la phase V moteur.

#### ALARME 32, Phase W moteur absente

La phase W moteur entre le variateur de fréquence et le moteur est absente.

#### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la phase W moteur.

#### AVERTISSEMENT/ALARME 34, Défaut communication bus

Le bus de terrain sur la carte d'option de communication ne fonctionne pas.

#### ALARME 35, Erreur option

Une alarme d'option est reçue. L'alarme est spécifique à l'option. La cause la plus vraisemblable de l'alarme est un défaut de démarrage ou de communication.

#### AVERTISSEMENT/ALARME 36, Défaut secteur

Cet avertissement/alarme n'est actif que si la tension d'alimentation du variateur est perdue et si le paramétre 14-10 Panne secteur n'est pas réglé sur [0] Pas de fonction.

#### Dépannage

- Vérifier les fusibles vers le variateur de fréquence et l'alimentation électrique vers l'unité.

#### ALARME 38, Erreur interne

Lorsqu'une erreur interne se produit, un numéro de code s'affiche.

#### Dépannage

Consulter le Tableau 6.4 pour connaître les causes et les solutions possibles aux différents défauts internes. Si le défaut persiste, contacter le fournisseur Danfoss ou le service technique pour obtenir de l'aide.

<span id="page-142"></span>

|**N° erreur**|**Cause**|**Solution**<br>i|**N° erreur**<br>**Cause**<br>**Solution**<br>|
|---|---|---|---|
|140–142|Erreur des données<br>EEPROM de la carte<br>de puissance|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version.|Autre<br>Autres erreurs<br>internes<br>Soumettre le variateur de<br>fréquence à un cycle de<br>puissance. Si l'alarme apparaît à<br>nouveau, contacter un|
||Le microprogramme||fournisseur Danfoss.|
|176|du variateur de<br>fréquence ne<br>correspond pas au<br>variateur de<br>fréquence.|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version.|**Tableau 6.4 Liste des erreurs internes**<br>**AVERTISSEMENT 40, Surcharge borne sortie digitale 27**<br>Vérifier la charge connectée à la borne 27 ou supprimer le|
|256|Erreur de somme de<br>contrôle mémoire<br>Flash ROM|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version.|raccordement en court-circuit. Vérifier les<br>paramétre 5-00 Mode E/S digitaletparamétre 5-01 Mode<br>born.27.<br>**ALARME 46, Alim. carte puissance**|
|2304|Incompatibilité du<br>microprogramme<br>entre la carte de<br>commande et la<br>carte de puissance.|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version.|L'alimentation de la commande de gâchette sur la carte de<br>puissance est hors plage. Elle est générée par l'alimen-<br>tation du mode de commutation (SMPS) de la carte de<br>puissance.<br>**Dépannage**|
|2560|Erreur de communi-<br>cation entre la carte<br>de commande et la<br>carte de puissance.|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version. Si l'alarme persiste,<br>vérifier la connexion entre la<br>carte de commande et la carte<br>de puissance.|**•**<br>Rechercher une éventuelle carte de puissance<br>défectueuse.<br>**AVERTISSEMENT 47, Alim. 24 V bas**<br>La tension 24 V CC est mesurée sur la carte de commande.<br>Cette alarme survient lorsque la tension détectée à la<br>borne 12 est inférieure à 18 V.|
|3840|Erreur de la version<br>flash série|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version.|**Dépannage**<br>**•**<br>Rechercher une éventuelle carte de commande<br>défectueuse.<br>**AVERTISSEMENT 49 Vitesse limite**|
|4608|Erreur de puissance<br>du variateur de<br>fréquence|Mettre à jour le firmware du<br>variateur de fréquence en<br>passant à la toute dernière<br>version. Si l'alarme apparaît à<br>nouveau, contacter un<br>fournisseur Danfoss.|**,**<br>Si la vitesse est inférieure à la limite spécifiée au<br>paramétre 1-87 Arrêt vit. basse [Hz](sauf lors du démarrage<br>ou de l'arrêt) pendant plus de 2 s, le variateur de<br>fréquence se déclenche avec cette alarme.<br>**ALARME 50, AMA échouée**<br>|
|||La version matérielle de<br>l'option ou la variante du bus|Une erreur s'est produite. Contacter un fournisseur Danfoss<br>ou le service technique Danfoss.|
|5632|Erreur de la version<br>matérielle en option|<br>de terrain n'est pas compatible<br>avec le logiciel du variateur de<br>fréquence.|**ALARME 51, AMA U et Inom**<br>Les réglages de la tension, du courant et de la puissance<br>du moteur sont erronés.|
|5888|Erreur de la version<br>logicielle en option|La version logicielle de l'option<br>ou la variante du bus de terrain<br>n'est pas compatible avec le<br>logiciel du variateur de<br>fréquence. Modifier le logiciel|**Dépannage**<br>**•**<br>Vérifier les réglages desparamètres 1-20 à 1-25.<br>**ALARME 52, AMA I nom. bas**<br>Le courant moteur est trop bas.|
|||du bus de terrain ou le logiciel|**Dépannage**|
|||du variateur de fréquence.|**•**<br>Vérifier le réglage duparamétre 1-24 Motor|
|6144|L'option n'est pas<br>prise en charge|Vérifier si le produit prend en<br>charge cette option.|Current.<br>**ALARME 53, AMA moteur trop gros**|
|6400|Erreur de<br>combinaison<br>d'options|Supprimer l'option.|<br>Le moteur est trop gros pour que l'AMA puisse fonctionner.<br>**ALARME 54, AMA moteur trop petit**<br>Le moteur utilisé est trop petit pour réaliser l'AMA.|

<span id="page-143"></span>

#### ALARME 55, AMA hors gamme

Les valeurs des paramètres du moteur sont hors de la plage admissible. L'AMA ne fonctionne pas.

#### ALARME 56, AMA interrompue par l'utilisateur

L'AMA est interrompue manuellement.

#### ALARME 57, AMA défaut interne

Essayer de relancer l'AMA. Des tentatives successives peuvent surchauffer le moteur.

#### ALARME 58, AMA défaut interne

Contacter un fournisseur Danfoss.

#### AVERTISSEMENT 59, Limite de courant

Le courant est supérieur à la valeur programmée au paramétre 4-18 Limite courant.

#### Dépannage

- Veiller à ce que les données du moteur dans les paramètres 1-20 à 1-25 soient correctement réglées.

- Augmenter éventuellement la limite de courant.

- **•** S'assurer que le système peut fonctionner de manière sûre à une limite supérieure.

#### AVERTISSEMENT 60, Verrouillage ext.

Un signal d'entrée digitale indique une condition de panne extérieure au variateur de fréquence. Un verrouillage externe a ordonné au variateur de fréquence de s'arrêter.

#### Dépannage

- Supprimer la condition de panne externe.

- Pour reprendre un fonctionnement normal, appliquer 24 V CC à la borne programmée pour le verrouillage ext.

- Réinitialiser le variateur de fréquence.

#### AVERTISSEMENT/ALARME 61, Erreur du signal de retour

Erreur entre la vitesse calculée et la mesure de vitesse provenant du dispositif de retour.

#### Dépannage

- Vérifier les réglages Avertissement/Alarme/ Désactivé au paramétre 4-30 Fonction perte signal de retour moteur.

- L'erreur acceptable est définie au paramétre 4-31 Erreur vitesse signal de retour moteur.

- Le temps de perte du signal de retour acceptable est défini au paramétre 4-32 Fonction tempo. signal de retour moteur.

#### ALARME 63, Frein mécanique bas

Le courant moteur effectif n'a pas dépassé le courant d'activation du frein au cours de la temporisation du démarrage.

#### AVERTISSEMENT/ALARME 65, Surtempérature carte de commande

La température de déclenchement de la carte de commande a dépassé la limite supérieure.

#### Dépannage

- Vérifier que la température ambiante de fonctionnement est dans les limites.

- Vérifier le fonctionnement du ventilateur.

- Vérifier la carte de commande.

#### ALARME 67, La configuration du module d'option a

#### changé

Une ou plusieurs options ont été ajoutées ou supprimées depuis la dernière mise hors tension. Vérifier que le changement de configuration est intentionnel et réinitialiser l'unité.

#### AVERTISSEMENT/ALARME 68, Safe Torque Off

La fonction Safe Torque Off (STO) est activée. Si la fonction STO est en mode de redémarrage manuel (par défaut), pour reprendre le fonctionnement normal, appliquer 24 V CC aux bornes 37 et 38, puis créer un signal de reset (via le bus de terrain, une E/S digitale ou la touche [Reset]/[Off/ Reset]). Si la fonction STO est en mode de redémarrage automatique, l'application de 24 V CC aux bornes 37 et 38 ramène automatiquement le variateur de fréquence en fonctionnement normal.

#### AVERTISSEMENT/ALARME 69, Température carte de puissance

La température de déclenchement de la carte de puissance a dépassé la limite supérieure.

#### Dépannage

- Vérifier que la température ambiante de fonctionnement est dans les limites.

- Vérifier le fonctionnement du ventilateur.

- Examiner la carte de puissance.

#### ALARME 80, Variateur initialisé à val. défaut

Les réglages de paramètres sont initialisés aux réglages par défaut après une réinitialisation manuelle.

#### Dépannage

- Réinitialiser l'unité pour supprimer l'alarme.

#### AVERTISSEMENT 87, Freinage CC auto

Se produit sur le secteur IT lorsque le variateur de fréquence lâche le moteur et que la tension CC est supérieure à 830 V sur les unités 400 V ou à 425 V sur les unités 200 V. Le moteur consomme de l'énergie sur le circuit intermédiaire. Cette fonction peut être activée ou désactivée au paramétre 0-07 Auto DC Braking.

#### ALARME 88, Détection option

Une nouvelle configuration d'option a été détectée. Régler le paramétre 14-89 Option Detection sur [1] Enable Option Change, et effectuer un cycle de puissance du variateur de fréquence pour accepter la nouvelle configuration.

#### ALARME 95, Courroie cassée

Le couple est inférieur au niveau de couple défini pour une absence de charge indiquant une courroie cassée. Le Paramétre 22-60 Fonct.courroi.cassée est réglé pour émettre une alarme.

<span id="page-144"></span>

#### Dépannage

- Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

#### ALARME 99, Rotor verrouillé

Le rotor est bloqué. Il n'est activé que pour le contrôle de moteur PM.

#### Dépannage

- Vérifier si l'arbre du moteur est verrouillé.

- Vérifier si le courant de démarrage déclenche la limite de courant définie au paramétre 4-18 Current Limit.

- Vérifier si cela augmente la valeur du paramétre 30-23 Locked Rotor Detection Time [s].

#### ALARME 126, Moteur en rotation

Pendant le démarrage de l'AMA, le moteur tourne. Cela n'est valide que pour les moteurs PM.

#### Dépannage

- Vérifier si le moteur tourne avant de commencer l'AMA.

#### AVERTISSEMENT 127, Tension FCEM trop élevée

Cet avertissement s'applique uniquement aux moteurs PM. Lorsque la FCEM est supérieure à 90 % x Uinvmax (seuil de surtension) et ne revient pas à un niveau normal au bout de 5 s, cet avertissement apparaît. L'avertissement reste jusqu'à ce que la FCEM revienne à un niveau normal.

#### ALARME 188, STO function fault

L'alimentation 24 V CC est connectée à une seule des 2 bornes STO (37 et 38) ou une panne est détectée dans les canaux STO. S'assurer que les deux bornes sont connectées à l'alimentation 24 V CC et que l'écart entre les signaux aux 2 bornes est inférieur à 12 ms. Si la panne a toujours lieu, contacter le fournisseur local Danfoss.

<span id="page-145"></span>

|**Indice**|
|---|

### Indice

### A

|Abréviations.............................................................................................. 3|
|---|
|Adaptation automatique au moteur........................................ 5, 36|
|Afficheur numérique........................................................................... 14|
|Alarme verrouillée............................................................................. 132|
|AMA........................................................................................... 5, 138, 140|
|Arrêt............................................................................................................. 6|
|Auto on..................................................................................................... 21|
|Avertis. courant haut........................................................................... 54|
|Avertissement courant faible........................................................... 54|

### B

|Borne 42|
|---|
|Mode borne 42................................................................................. 68|
|Borne 53|
|Const.tps.fil.born.53........................................................................ 67|
|Ech.max.U/born.53.......................................................................... 67|
|Ech.min.U/born.53........................................................................... 67|
|Borne 54|
|Const.tps.fil.born.54........................................................................ 68|
|Ech.max.I/born.54............................................................................ 68|
|Ech.max.U/born.54.......................................................................... 68|
|Ech.min.I/born.54............................................................................. 68|
|Ech.min.U/born.54........................................................................... 68|
|Mode borne 54................................................................................. 68|
|Bornes|
|Borne de commande............................................................. 21, 135|
|Borne d'entrée................................................................................ 137|
|Bus de terrain....................................................................................... 133|
|Bus série................................................................................................. 132|

### C

|Carte de commande|
|---|
|Carte de commande..................................................................... 137|
|CEM......................................................................................................... 139|
|Charge thermique......................................................................... 38, 97|
|Commande|
|Borne de commande................................................... 21, 133, 135|
|Câble de commande......................................................................... 9|
|Commande locale................................................................................ 21|
|Communication série..................................................................... 5, 21|
|Compensation de la charge.............................................................. 34|
|Compensation du glissement............................................................ 6|
|Condition d'arrêt................................................................................ 132|
|Configuration de relais....................................................................... 62|
|Couple.................................................................................................... 138|
|Couple [%]............................................................................................... 97|
|Couple de courroie cassée.............................................................. 103|

|Couple de décrochage.......................................................................... 5|
|---|
|Courant de fuite.................................................................................... 13|
|Courant de sortie............................................................................... 137|
|Courant frein CC.................................................................................... 44|
|Courant nominal................................................................................ 138|
|Courant nominal du moteur............................................................... 4|
|Court-circuit......................................................................................... 138|
|Cycle de puissance................................................................................. 6|
|Cycle d'utilisation intermittent........................................................... 6|

### D

|Défaut phase........................................................................................ 137|
|---|
|Démarrage.............................................................................................. 22|
|Démarrage imprévu..................................................................... 12, 90|
|Déséquilibre tension......................................................................... 137|
|Détection de courroie cassée........................................................ 102|

### E

|Entrée impulsions................................................................................. 65|
|---|
|Entrées|
|Entrée analogique.................................................................... 5, 137|
|Entrée digitale.......................................................................... 56, 138|
|Mode E/S digital............................................................................... 56|
|ETR......................................................................................................... 5, 97|

### F

|Frein|
|---|
|Limite puissance résistance freinage..................................... 139|
|Puissance de freinage....................................................................... 5|
|Résistance de freinage...................................................................... 5|
|Fusible.................................................................................................... 139|

### G

|Gel sortie.................................................................................................... 4<br>H|
|---|
|Hand on.................................................................................................... 21|
|Haute tension......................................................................................... 12|
|Homologation et certification............................................................ 4|

### I

|Initialisation|
|---|
|Procédure............................................................................................ 22|
|Procédure manuelle........................................................................ 22<br>J|
|Jogging....................................................................................................... 4|
|Journal d'alarmes................................................................................. 20|

<span id="page-146"></span>

### L

|LCP.................................................................................................. 4, 6, 132|
|---|
|LED.......................................................................................................... 132|
|Liste des avertissements et alarmes............................................ 135|

### M

|Marche/arrêt............................................................................................. 9|
|---|
|Menu principal............................................................................... 18, 20|
|Menu rapide.................................................................................... 16, 20|
|Mode d'exploitation............................................................................ 26|
|Mode E/S digital.................................................................................... 56|
|Moteur<br>Courant................................................................................................ 24|
|Courant moteur................................................................ 20, 36, 140|
|Données....................................................................................... 23, 24|
|Données du moteur............................................................ 138, 141|
|Haute tension FCEM..................................................................... 142|
|Magnétisation moteur à vitesse nulle...................................... 38|
|en rotation....................................................................................... 142|
|Pôle du moteur................................................................................. 37|
|Principe Contrôle Moteur.............................................................. 34|
|Protection thermique du moteur................................................. 4|
|Puiss. moteur................................................................................... 140|
|Puissance moteur............................................................................. 20|
|Sens de vitesse du moteur............................................................ 52|
|Tension moteur................................................................................. 35|

### N

|Norme et conformité de la fonction STO....................................... 4|
|---|

### O

|Option communication................................................................... 139|
|---|

### P

|Réglage par défaut..................................................................... 22, 110|
|---|
|Répartition de la charge.............................................................. 12, 90|
|Reset......................................................................... 20, 21, 23, 137, 141|
|Résistance du rotor.............................................................................. 37|
|Résistance du stator............................................................................. 37|
|Retard démar.......................................................................................... 40|
|Roue libre................................................................................................... 4|

### S

|Secteur|
|---|
|Alimentation secteur......................................................................... 6|
|Tension................................................................................................. 20|
|Sécurité.................................................................................................... 13|
|Signal analogique.............................................................................. 137|
|Signal d'entrée.................................................................................... 141|
|SIL2............................................................................................................... 4|
|SILCL de SIL2............................................................................................. 4|
|Sortie analogique.................................................................................... 5|
|Structure du menu............................................................................... 21|
|Surchauffe............................................................................................. 138|
|Surtempérature.................................................................................. 138|

### T

|Temps de décharge............................................................................. 13|
|---|
|Temps frein CC....................................................................................... 44|
|Tension d'alimentation.................................................................... 139|
|Thermistance............................................................................................ 6|
|Touche de navigation........................................................... 15, 20, 21|
|Touche d'exploitation.................................................................. 15, 20|
|Touche Menu.................................................................................. 15, 20|
|Tps de veille min................................................................................. 102|

|Panne|
|---|

|Mémoire des défauts...................................................................... 20|
|---|
|Personnel qualifié................................................................................. 12|
|Programmation..................................................................... 20, 21, 137|
|Protection thermique............................................................................ 4|

### R

|Rattrapage.............................................................................................. 57|
|---|
|RCD............................................................................................................... 6|
|Réactance de fuite stator............................................................ 36, 37|
|Réactance principale.................................................................... 36, 37|
|Référence................................................................................................. 20|
|Référence d'impulsions......................................................................... 5|
|Référence du potentiomètre............................................................ 10|
|Référence locale.................................................................................... 26|
|Référence prédéfinie........................................................................... 47|

### V

|Vitesse freinage CC............................................................................... 44|
|---|
|Vitesse moteur nominale................................................................... 36|
|Vitesse moteur synchrone................................................................... 4|
|Vitesse nominale du moteur............................................................... 4|
|Vitesse veille [Hz]................................................................................ 102|
|VVC+............................................................................................................ 7|

### Z

|Zéro signal............................................................................................... 67|
|---|

<span id="page-147"></span>

<span id="page-148"></span>

![](_img/p0148-00.png){width=140px}

**Danfoss VLT Drives Danfoss VLT Drives Danfoss AG, VLT® Antriebstechnik** 1 bis Av. Jean d’Alembert, A. Gossetlaan 28, Parkstrasse 6 78990 Elancourt 1702 Groot-Bijgaarden CH-4402 Frenkendorf France Belgique Tél.: +41 61 906 11 11 Tél.: +33 (0) 1 30 62 50 00 Tél.: +32 (0) 2 525 0711 Telefax: +41 61 906 11 21 Fax.: +33 (0) 1 30 62 50 26 Fax.: +32 (0) 2 525 07 57 www.danfoss.ch e-mail: Variateurs.vlt@danfoss.fr e-mail: drives@danfoss.be www.drives.danfoss.fr www.danfoss.be/drives/fr

Danfoss décline toute responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures ou autres documentations écrites. Dans un souci constant d'amélioration, Danfoss se réserve le droit d'apporter sans préavis toutes modifications à ses produits, y compris ceux se trouvant déjà en commande, sous réserve, toutefois, que ces modifications n'affectent pas les caractéristiques déjà arrêtées en accord avec le client. Toutes les marques de fabrique de cette documentation sont la propriété des sociétés correspondantes. Danfoss et le logotype Danfoss sont des marques de fabrique de Danfoss A/S. Tous droits réservés.

Danfoss A/S Ulsnaes 1 DK-6300 Graasten [vlt-drives.danfoss.com](http://vlt-drives.danfoss.com)
