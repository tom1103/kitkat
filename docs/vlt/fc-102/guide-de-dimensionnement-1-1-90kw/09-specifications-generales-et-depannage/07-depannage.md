# 9.7 Dépannage

Un avertissement ou une alarme est signalé par le voyant correspondant sur l'avant du et par un code affiché à l'écran.

Un avertissement reste actif jusqu'à ce que sa cause soit éliminée. Dans certaines circonstances, le moteur peut continuer de fonctionner. Certains messages d'avertissement peuvent être critiques mais ce n'est pas toujours le cas.

En cas d'alarme, le s'arrête. Pour reprendre l'exploitation, les alarmes doivent être remises à zéro une fois leur cause éliminée.

**AVIS!**

**Après un reset manuel, appuyer sur la touche [RESET] du LCP, puis sur [Auto On] ou [Hand On] pour redémarrer le moteur.**

S'il est impossible de remettre une alarme à zéro, il se peut que la cause n'ait pas été éliminée ou que l'alarme soit verrouillée (voir également le Tableau 9.34).

**ATTENTION**

**Les alarmes verrouillées offrent une protection supplémentaire : l'alimentation secteur doit être déconnectée avant de pouvoir remettre l'alarme à zéro. Une fois remis sous tension, le n'est plus verrouillé et peut être réinitialisé comme indiqué ci-dessus une fois la cause éliminée.**

**Les alarmes qui ne sont pas à arrêt verrouillé peuvent également être remises à zéro à l'aide de la fonction de reset automatique dans le par. 14-20 Mode reset (avertissement : une activation automatique est possible !) Si, dans le tableau, un avertissement et une alarme sont indiqués à côté d'un code, cela signifie soit qu'un avertissement arrive avant une alarme, soit que l'on peut décider si un avertissement ou une alarme doit apparaître pour une panne donnée.**

**Ceci est possible, par exemple, au par. 1-90 Protect. thermique mot.Après une alarme ou un déclenchement, le moteur se met en roue libre et l'alarme et l'avertissement clignotent sur le . Une fois que le problème a été résolu, seule l'alarme continue de clignoter.**

**AVIS!**

**Aucune détection de phase moteur manquante (n° 30-32), ni de détection de calage n'est active si le par. 1-10 Construction moteur présente la valeur [1] PM, SPM non saillant.**

## Cela peut être réalisé de 4 façons :

1. en appuyant sur [RESET] sur le LCP

2. via une entrée digitale avec la fonction Reset

3. via la communication série/le bus de terrain optionnel

4. par un reset automatique à l'aide de la fonction Reset automatique, qui est un réglage par défaut du variateur VLT<sup>®</sup> HVAC Drive. Voir le par. 14-20 Mode reset dans le Guide de programmation du variateur FC 102.

<span id="page-194"></span>

|**N°**|**Description**|**Avertis-**<br>**sement**|**Alarme/**<br>**déclen-**<br>**chement**|**Alarme/alarme**<br>**verrouillée**|**Référence du**<br>**paramètre**|
|---|---|---|---|---|---|
|1|10 V bas|X||||
|2|Déf zéro signal|(X)|(X)||6-01|
|3<br>|Pas de moteur<br>|(X)<br>|||1-80<br>|
|4|Pertephase secteur|(X)|(X)|(X)|14-12|
|5|Tension CC bus haute|X||||
|6|Tension CC bus basse|X||||
|7|Surtension CC|X|X|||
|8|Sous-tension CC|X|X|||
|9|Surcharge onduleur|X|X|||
|10|Surchauffe ETR mot.|(X)|(X)||1-90|
|11|Surchauffe therm. mot.|(X)|(X)||1-90|
|12|Limite de couple|X|X|||
|13|Surcourant|X|X|X||
|14|Défaut terre|X|X|X||
|15|Incompatibilité matérielle||X|X||
|16|Court-circuit||X|X||
|17|Dépas. tps mot de contrôle|(X)|(X)||8-04|
|18|Échec au démar.||X|||
|23|Panne de ventilateur interne|X||||
|24|Panne de ventilateur externe|X|||14-53|
|25|Court-circuit résistance de freinage|X||||
|26|Limitepuissance résistance freinage|(X)|(X)||2-13|
|27|Court-circuit hacheur de freinage|X|X|||
|28|Ctrl freinage|(X)|(X)||2-15|
|29|Surchauffe variateur|X|X|X||
|30|Phase U moteur absente|(X)|(X)|(X)|4-58|
|31|Phase V moteur absente|(X)|(X)|(X)|4-58|
|32|Phase W moteur absente|(X)|(X)|(X)|4-58|
|33|Erreur charge||X|X||
|34|Défaut com.bus|X|X|||
|35|Hors de laplage de fréquence|X|X|||
|36|Défaut secteur|X|X|||
|37|Défaut dephase moteur|X|X|||
|38|Erreur interne||X|X||
|39|Capteur radiateur||X|X||
|40|Surcharge borne de sortie digitale 27|(X)|||5-00, 5-01|
|41|Surcharge borne de sortie digitale 29|(X)|||5-00, 5-02|
|42|Surcharge sortie digitale sur X30/6|(X)|||5-32|
|42|Surcharge sortie digitale sur X30/7|(X)|||5-33|
|46|Alim. cartepuis.||X|X||
|47|Alim. 24 V bas|X|X|X||
|48|Alim. 1,8 V bas||X|X||
|49|Limite vit.|X|(X)||1-86|
|50|AMA échouée||X|||
|51|AMA Unomet Inom||X|||
|52|AMA Inombas||X|||
|53|AMA moteur trop gros||X|||
|54|AMA moteur trop petit||X|||
|55|AMA horsgam.||X|||
|56|AMA interrompuepar l'utilisateur||X|||
|57|Dépas. tps AMA||X|||

<span id="page-195"></span>

## Spécifications générales et... Manuel de configuration

|**N°**|**Description**|**Avertis-**<br>**sement**|**Alarme/**<br>**déclen-**<br>**chement**|**Alarme/alarme**<br>**verrouillée**|**Référence du**<br>**paramètre**|
|---|---|---|---|---|---|
|58|AMA défaut interne|X|X|||
|59|Limite de courant|X||||
|60|Verrouillage externe|X||||
|62|Limite fréquence de sortie|X||||
|64|Limite tension|X||||
|65|Surtempérature carte de commande|X|X|X||
|66|Température radiateur basse|X||||
|67|La configuration des options a changé||X|||
|68|Arrêt de sécurité|(X)|X<sup>1)</sup>||5-19|
|69|T° cartepuis.||X|X||
|70|Configuration FC illégale|||X||
|71|Arrêt de sécurité PTC 1|X|X<sup>1)</sup>|||
|72|Panne dangereuse|||X<sup>1)</sup>||
|73|Arrêt de sécurité Redém. auto|||||
|76|Configalim.|X||||
|79|ConfigPSprohib||X|X||
|80|Variateur initialisé à val. défaut||X|||
|91|Réglages incorrects entrée analogique 54|||X||
|92|Abs. de débit|X|X||22-2*|
|93|Pompe à sec|X|X||22-2*|
|94|Fin de courbe|X|X||22-5*|
|95|Courroie cassée|X|X||22-6*|
|96|Démar. retardé|X|||22-7*|
|97|Arrêt retardé|X|||22-7*|
|98|Déf.horloge|X|||0-7*|
|201|M.inc. été act.|||||
|202|Lim.m.inc. dép.|||||
|203|Mot. manquant|||||
|204|Rotor verrouil.|||||
|243|Frein IGBT|X|X|||
|244|Temp. radiateur|X|X|X||
|245|Capteur radiateur||X|X||
|246|Alim. cartepuis.||X|X||
|247|T° cartepuis.||X|X||
|248|ConfigPSprohib||X|X||
|250|Nouvellespièces|||X||
|251|Nouv. code type||X|X||

**Tableau 9.34 Liste des codes d'alarme/avertissement**

(X) Dépendant du paramètre

1) Ne peut pas être réinitialisé automatiquement via le par. 14-20 Mode reset

Un déclenchement est l'action qui se produit lorsqu'une alarme apparaît. Il met le moteur en roue libre et peut être réinitialisé en appuyant sur la touche [Reset] ou en faisant un reset via une entrée digitale (groupe de paramètres 5-1* [1]). L'événement à l'origine d'une alarme ne peut pas endommager le ni provoquer de conditions dangereuses. Un déclenchement verrouillé est une action qui se produit en cas d'alarme ; il peut endommager le ou les éléments raccordés. Une situation d'alarme verrouillée ne peut être réinitialisée que par un cycle de mise hors tension puis sous tension.

<span id="page-196"></span>

|Avertissement|jaune|
|---|---|
|Alarme|rouge clignotant|
|Alarme verrouillée|jaune et rouge|

**Tableau 9.35 Indication LED**

|**Mot d'**|**alarme et mot d'ét**|**at élargi**||||
|---|---|---|---|---|---|
|**Bit**|**Hex**|**Déc**|**Mot d'alarme**|**Mot avertis.**|**Mot d'état élargi**|
|0|00000001|1|Contrôle freinage|Contrôle freinage|Marche rampe|
|1|00000002|2|T° cartepuis.|T° cartepuis.|AMA active|
|2|00000004|4|Défaut terre|Défaut terre|Démarrage SH/SAH|
|3|00000008|8|Ctrl T° carte|Ctrl T° carte|Ralentis.|
|4|00000010|16|Dép. tps.mot ctrl|Dép. tps.mot ctrl|Rattrapage|
|5|00000020|32|Surcourant|Surcourant|Sign.retour ht|
|6|00000040|64|Limite couple|Limite couple|Sign.retour bs|
|7|00000080|128|Surt.therm.mot.|Surt.therm.mot.|Courant sortie haut|
|8|00000100|256|Surch.ETR mot.|Surch.ETR mot.|Courant sortie bas|
|9|00000200|512|Surch.onduleur|Surch.onduleur|Fréq. sortie haute|
|10|00000400|1024|Soustension CC|Soustension CC|Fréq. sortie basse|
|11|00000800|2048|Surtension CC|Surtension CC|Test frein OK|
|12|00001000|4096|Court-circuit|Tens.CCbus bas|Freinage max.|
|13|00002000|8192|Erreur charge|Tens.DC Bus Hte|Freinage|
|14|00004000|16384|Pertephase secteur|Pertephase secteur|Horsplage de vitesse|
|15|00008000|32768|AMApas OK|Pas de moteur|OVC active|
|16|00010000|65536|Déf.zéro signal|Déf.zéro signal||
|17|00020000|131072|Erreur interne|10 V bas||
|18|00040000|262144|Frein surcharge|Frein surcharge||
|19|00080000|524288|Phase U abs.|Résistance de freinage||
|20|00100000|1048576|Phase V abs.|Frein IGBT||
|21|00200000|2097152|Phase W abs.|Limite Vit.||
|22|00400000|4194304|Défaut com.bus|Défaut com.bus||
|23|00800000|8388608|Alim. 24 V bas|Alim. 24 V bas||
|24|01000000|16777216|Panne secteur|Panne secteur||
|25|02000000|33554432|Alim. 1,8 V bas|Limite courant||
|26|04000000|67108864|Résistance de freinage|Temp. basse||
|27|08000000|134217728|Frein IGBT|Limite tension||
|28|10000000|268435456|Modif. option|Inutilisé||
|29|20000000|536870912|Init. variateur|Inutilisé||
|30|40000000|1073741824|Arrêt de sécurité|Inutilisé||
|31|80000000|2147483648|Frein méca. bas (A63)|Mot d'état élargi||

**Tableau 9.36 Description du mot d'alarme, du mot d'avertissement et du mot d'état élargi**

Les mots d'alarme, d'avertissement et d'état élargi peuvent être lus à des fins diagnostiques par l'intermédiaire du bus série ou du bus de terrain optionnel. Voir aussi les par. 16-90 Mot d'alarme, 16-92 Mot avertis. et 16-94 Mot état élargi.

<span id="page-197"></span>

![](../_img/p0197-03.png){width=649px}

**Tableau 9.37 16-90 Mot d'alarme**

**Tableau 9.38 16-91 Mot d'alarme 2**

<span id="page-198"></span>

![](../_img/p0198-03.png){width=649px}

*Tableau 9.40 16-93 Mot d'avertissement 2*

**Tableau 9.39 16-92 Mot avertis.**

<span id="page-199"></span>

## 9.7.3 Mots d'état élargi

|**Bit**<br>**(Hex)**|**Mot d'état élargi**<br>**(16-94 Mot état élargi)**|
|---|---|
|00000001|Marche rampe|
|00000002|Adaptation AMA|
|00000004|Démarrage SH/SAH|
|00000008|Non utilisé|
|00000010|Non utilisé|
|00000020|Signal de retour haut|
|00000040|Sign.retour bs|
|00000080|Courant de sortie haut|
|00000100|Courant de sortie bas|
|00000200|Fréquence de sortie élevée|
|00000400|Fréquence de sortie basse|
|00000800|Contrôle freinage OK|
|00001000|Freinage max.|
|00002000|Freinage|
|00004000|Horsgamme vit.|
|00008000|OVC active|
|00010000|Frein CA|
|00020000|Serrure à horloge avec mot depasse|
|00040000|Protectionpar mot depasse|
|00080000|Référence élevée|
|00100000|Référence basse|
|00200000|Réf. locale/réf.dist.|
|00400000|Réservé|
|00800000|Réservé|
|01000000|Réservé|
|02000000|Réservé|
|04000000|Réservé|
|08000000|Réservé|
|10000000|Réservé|
|20000000|Réservé|
|40000000|Réservé|
|80000000|Réservé|

**Tableau 9.41 Mot d'état élargi, 16-94 Mot état élargi**

|**Bit**<br>**(Hex)**|**Mot d'état élargi 2**<br>**(16-95 Mot état élargi 2)**|
|---|---|
|00000001|Inactif|
|00000002|Mode manuel/automatique|
|00000004|Non utilisé|
|00000008|Non utilisé|
|00000010|Non utilisé|
|00000020|Relais 123 actif|
|00000040|Démarrage empêché|
|00000080|Commandeprête|
|00000100|Variateurprêt|
|00000200|Arrêt rapide|
|00000400|Freinage CC|
|00000800|Arrêt|
|00001000|En attente|
|00002000|Demande degel sortie|
|00004000|Gel sortie|
|00008000|Demandejog.|
|00010000|Jogging|
|00020000|Démarr. demandé|
|00040000|Démarrage|
|00080000|Démarrage appliqué|
|00100000|Retard démar.|
|00200000|Veille|
|00400000|Augm. veille|
|00800000|Fonctionne|
|01000000|Bipasse|
|02000000|Mode incendie|
|04000000|Réservé|
|08000000|Réservé|
|10000000|Réservé|
|20000000|Réservé|
|40000000|Réservé|
|80000000|Réservé|

**Tableau 9.42 Mot d'état élargi 2, 16-95 Mot état élargi 2**

Ci-dessous, les informations concernant chaque avertissement/alarme définissent la condition de l'avertissement/ alarme, indiquent la cause probable de la condition et décrivent une solution ou une procédure de dépannage.

<span id="page-200"></span>

## AVERTISSEMENT 1, 10 V bas

La tension de la carte de commande est inférieure à 10 V à partir de la borne 50. Réduire la charge de la borne 50, puisque l'alimentation 10 V est surchargée. Max. 15 mA ou min. 590 Ω.

Un court-circuit dans un potentiomètre connecté ou un câblage incorrect du potentiomètre peut être à l'origine de ce problème.

## Dépannage

Retirer le câble de la borne 50. Si l'avertissement s'efface, le problème vient du câblage. Si l'avertissement persiste, remplacer la carte de commande.

## AVERTISSEMENT/ALARME 2, Déf zéro signal

Cet avertissement ou cette alarme s'affichent uniquement s'ils ont été programmés au par. 6-01 Fonction/Tempo60. Le signal sur l'une des entrées analogiques est inférieur à 50 % de la valeur minimale programmée pour cette entrée. Cette condition peut provenir d'un câblage rompu ou d'un dispositif défectueux qui envoie le signal.

## Dépannage

Vérifier les connexions de toutes les bornes d'entrées analogiques. Carte de commande : bornes 53 et 54 pour les signaux, borne 55 commune. MCB 101 : bornes 11 et 12 pour les signaux, borne 10 commune. MCB 109 : bornes 1, 3, 5 pour les signaux, bornes 2, 4, 6 communes.

Vérifier que la programmation du variateur de fréquence et les réglages du commutateur correspondent au type de signal analogique.

Effectuer un test de signal des bornes d'entrée.

## AVERTISSEMENT/ALARME 4, Perte phase secteur

Une phase manque du côté de l'alimentation ou le déséquilibre de la tension secteur est trop élevé. Ce message apparaît aussi en cas de panne du redresseur d'entrée sur le variateur de fréquence. Les options sont programmées au par. 14-12 Fonct.sur désiqui.réseau.

## Dépannage

Vérifier la tension d'alimentation et les courants d'alimentation du variateur de fréquence.

## AVERTISSEMENT 5, Tension DC bus haute

La tension du circuit intermédiaire (CC) est plus élevée que la limite d'avertissement de tension élevée. La limite dépend de la tension nominale du variateur de fréquence. L'unité est encore active.

## AVERTISSEMENT 6, Tension CC bus basse

La tension (CC) du circuit intermédiaire est inférieure à la limite d'avertissement de tension basse. La limite dépend de la tension nominale du variateur de fréquence. Unité encore active.

## AVERTISSEMENT/ALARME 7, Surtension CC

Si la tension du circuit intermédiaire dépasse la limite, le variateur de fréquence s'arrête après un certain laps de temps.

## Dépannage

Relier une résistance de freinage.

Prolonger le temps de rampe.

Modifier le type de rampe.

Activer les fonctions dans le par. 2-10 Fonction Frein et Surtension.

Augmenter le par. 14-26 Temps en U limit.

Si l'alarme/avertissement survient pendant une baisse de puissance, utiliser la sauvegarde cinétique (14-10 Panne secteur).

## AVERTISSEMENT/ALARME 8, Sous-tension CC

Si la tension du circuit intermédiaire tombe en dessous de la limite de sous-tension, le variateur de fréquence vérifie si une alimentation électrique de secours de 24 V CC est connectée. Si aucune alimentation 24 V CC n'est raccordée, le variateur de fréquence se déclenche après une durée déterminée. La durée est fonction de la taille de l'unité.

## Dépannage

Vérifier si la tension d'alimentation correspond bien à la tension du variateur de fréquence.

Effectuer un test de la tension d'entrée.

Effectuer un test du circuit de faible charge.

## AVERTISSEMENT/ALARME 9, Surcharge onduleur

Le variateur de fréquence est sur le point de s'arrêter en raison d'une surcharge (courant trop élevé pendant trop longtemps). Le compteur de la protection thermique électronique de l'onduleur émet un avertissement à 98 % et s'arrête à 100 % avec une alarme. Le variateur de fréquence ne peut pas être remis à zéro tant que le compteur n'est pas inférieur à 90 %.

L’erreur vient du fait que la surcharge du variateur de fréquence est supérieure à 100 % pendant une durée trop longue.

## Dépannage

Comparer le courant de sortie indiqué sur le LCP avec le courant nominal du variateur de fréquence.

Comparer le courant de sortie indiqué sur le LCP avec le courant du moteur mesuré.

Afficher la charge thermique du variateur sur le LCP et contrôler la valeur. Si la valeur dépasse le courant continu nominal du variateur de fréquence, le compteur augmente. Si la valeur est inférieure au courant continu nominal du variateur de fréquence, le compteur diminue.

<span id="page-201"></span>

## AVERTISSEMENT/ALARME 10, Température surcharge moteur

La protection thermique électronique (ETR) signale que le moteur est trop chaud. Choisir au par. 1-90 Protect. thermique mot. si le variateur de fréquence doit émettre un avertissement ou une alarme lorsque le compteur a atteint 100 %. La panne survient lors d'une surcharge de moteur à plus de 100 % pendant trop longtemps.

## Dépannage

Vérifier si le moteur est en surchauffe.

Vérifier si le moteur est en surcharge mécanique. Vérifier que le courant du moteur réglé dans le par. 1-24 Courant moteur est correct.

Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées.

Si une ventilation externe est utilisée, vérifier qu'elle est bien sélectionnée dans le par. 1-91 Ventil. ext. mot.

L'exécution d'une AMA au par. 1-29 Adaptation auto. au moteur (AMA) adapte plus précisément le variateur de fréquence au moteur et réduit la charge thermique.

## AVERTISSEMENT/ALARME 11, Surchauffe therm. mot.

Vérifier si la thermistance n'est pas déconnectée. Choisir au par. 1-90 Protect. thermique mot. si le variateur de fréquence doit émettre un avertissement ou une alarme.

## Dépannage

## Dépannage

Si la limite du couple du moteur est dépassée pendant la rampe d'accélération, rallonger le temps de rampe d'accélération.

Si la limite du couple générateur est dépassée pendant la rampe de décélération, rallonger le temps de rampe de décélération.

Si la limite de couple est atteinte pendant le fonctionnement, augmenter la limite de couple. S'assurer que le système peut fonctionner de manière sûre à un couple plus élevé.

Examiner l'application pour chercher d'éventuels appels de courant excessifs sur le moteur.

## AVERTISSEMENT/ALARME 13, Surcourant

La limite de courant de pointe de l'onduleur (environ 200 % du courant nominal) est dépassée. L'avertissement dure env. 1,5 s, après quoi le variateur de fréquence s'arrête avec une alarme. Cette panne peut résulter d'une charge dynamique ou d'une accélération rapide avec des charges à forte inertie. Si l'accélération pendant la rampe d'accélération est rapide, la panne peut également se produire après une sauvegarde cinétique. Si la commande de frein mécanique étendue est sélectionnée, le déclenchement peut être réinitialisé manuellement.

## Dépannage

Couper l'alimentation et vérifier si l'arbre moteur peut tourner.

Vérifier que la taille du moteur correspond au variateur de fréquence.

Vérifier si le moteur est en surchauffe.

Vérifier si le moteur est en surcharge mécanique.

En cas d'utilisation de la borne 53 ou 54, vérifier que la thermistance est correctement connectée entre la borne 53 ou 54 (entrée de tension analogique) et la borne 50 (alimentation +10 V). Vérifier aussi que le commutateur de la borne 53 ou 54 est réglé sur tension. Vérifier que le par. 1-93 Source Thermistance est sur la borne 53 ou 54.

En cas d'utilisation de l'entrée digitale 18 ou 19, vérifier que la thermistance est correctement connectée entre la borne 18 ou 19 (seulement PNP entrée digitale) et la borne 50. Vérifier que le par. 1-93 Source Thermistance est sur la borne 18 ou 19.

## AVERTISSEMENT/ALARME 12, Limite de couple

Le couple a dépassé la valeur du par. 4-16 Mode moteur limite couple ou 4-17 Mode générateur limite couple. Le par. 14-25 Délais Al./C.limit ? peut être utilisé pour modifier cela en passant d'une condition d'avertissement uniquement à un avertissement suivi d'une alarme.

Vérifier que les données du moteur sont correctes aux paramètres 1-20 à 1-25.

## ALARME 14, Défaut terre (masse)

Présence d'un courant des phases de sortie à la masse, dans le câble entre le variateur et le moteur ou dans le moteur lui-même.

## Dépannage

Mettre le variateur de fréquence hors tension et réparer le défaut de mise à la terre.

Rechercher les défauts de mise à la terre dans le moteur en mesurant la résistance à la masse des fils du moteur et du moteur à l'aide d'un mégohmmètre.

## ALARME 15, Incompatibilité matérielle

Une option installée n'est pas compatible avec le matériel ou le logiciel actuel de la carte de commande.

Noter la valeur des paramètres suivants et contacter le fournisseur Danfoss :

15-40 Type. FC 15-41 Partie puiss.

15-42 Tension

15-43 Version logiciel

<span id="page-202"></span>

15-45 Code composé var

15-49 N°logic.carte ctrl.

15-50 N°logic.carte puis

15-60 Option montée

15-61 Version logicielle option (pour chaque emplacement)

## ALARME 16, Court-circuit

Il y a un court-circuit dans le moteur ou le câblage du moteur.

Mettre le variateur de fréquence hors tension et remédier au court-circuit.

## AVERTISSEMENT/ALARME 17, Dépas. tps mot de contrôle

Absence de communication avec le variateur de fréquence. L'avertissement est uniquement actif si le par. 8-04 Contrôle Fonct.dépas.tps N'est PAS réglé sur [0] Inactif.

Si le par. 8-04 Contrôle Fonct.dépas.tps a été réglé sur [5] Arrêt et Alarme, un avertissement apparaît et le variateur de fréquence suit la rampe de décélération jusqu'à ce qu'il s'arrête, en émettant une alarme.

## Dépannage

Vérifier les connexions sur le câble de communication série.

Augmenter le par. 8-03 Ctrl.Action dépas.tps.

Vérifier le fonctionnement de l'équipement de communication.

Vérifier si l'installation est conforme aux exigences CEM.

## ALARME 18, Échec au démar.

La vitesse n'a pas pu dépasser le par. 1-77 Compressor Start Max Speed [RPM] lors du démarrage dans le délai imparti (réglé dans le par. 1-79 Pump Start Max Time to Trip). Cela peut être provoqué par un moteur bloqué.

## AVERTISSEMENT 23, Panne de ventilateur interne

La fonction d'avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L'avertissement du ventilateur peut être désactivé au par. 14-53 Surveillance ventilateur ([0] Désactivé).

Pour les filtres de châssis D, E et F, la tension stabilisée en direction des ventilateurs est contrôlée.

## Dépannage

Vérifier que le ventilateur fonctionne correctement.

Mettre le variateur de fréquence hors tension puis sous tension et vérifier que le ventilateur fonctionne brièvement au démarrage.

Vérifier les capteurs sur le radiateur et la carte de commande.

## AVERTISSEMENT 24, Panne de ventilateur externe

La fonction d'avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L'avertissement du ventilateur peut être désactivé au par. 14-53 Surveillance ventilateur ([0] Désactivé).

## Dépannage

Vérifier que le ventilateur fonctionne correctement.

Mettre le variateur de fréquence hors tension puis sous tension et vérifier que le ventilateur fonctionne brièvement au démarrage.

Vérifier les capteurs sur le radiateur et la carte de commande.

## AVERTISSEMENT 25, Court-circuit résistance de freinage

La résistance de freinage est contrôlée en cours de fonctionnement. En cas de court-circuit, la fonction de freinage est désactivée et un avertissement est émis. Le variateur de fréquence continue de fonctionner, mais sans la fonction de freinage. Mettre le variateur de fréquence hors tension et remplacer la résistance de freinage (voir le par. 2-15 Contrôle freinage).

## AVERTISSEMENT/ALARME 26, Limite puissance résistance freinage

La puissance transmise à la résistance de freinage est calculée comme une valeur moyenne portant sur les 120 dernières secondes de fonctionnement. Le calcul s'appuie sur la tension de circuit intermédiaire et sur la valeur de la résistance de freinage définie dans le par. 2-16 Courant max. frein CA. L'avertissement est actif lorsque la puissance de freinage émise est supérieure à 90 % de la puissance de la résistance de freinage. Si [2] Alarme est sélectionné au par. 2-13 Frein Res Therm, le variateur de fréquence s'arrête lorsque la puissance de freinage émise atteint 100 %.

## AVERTISSEMENT/ALARME 27, Panne hacheur de freinage

Le transistor de freinage est contrôlé en cours de fonctionnement ; en cas de court-circuit, la fonction de freinage est désactivée et un avertissement est émis. Le variateur de fréquence est toujours opérationnel mais puisque le transistor de freinage a été court-circuité, une puissance élevée sera transmise à la résistance de freinage même si elle est inactive.

Mettre le variateur de fréquence hors tension et retirer la résistance de freinage.

## AVERTISSEMENT/ALARME 28, Échec test frein

La résistance de freinage n'est pas connectée ou ne marche pas.

Contrôler le par. 2-15 Contrôle freinage.

## ALARME 29, Temp. radiateur

La température maximum du radiateur a été dépassée. L'erreur de température ne se réinitialise pas tant que la température ne tombe pas en dessous d'une température de radiateur définie. L'alarme et les points de réinitialisation diffèrent selon la puissance du variateur de fréquence.

<span id="page-203"></span>

## Manuel de configuration

## Dépannage

|Vérifier les conditions suivantes :<br>la température ambiante est trop élevée,|
|---|
|le câble du moteur est trop long,|
|le dégagement pour la circulation d'air au-dessus<br>et en dessous du variateur de fréquence est<br>incorrect,|
|le débit d'air autour du variateur de fréquence est<br>entravé,|
|le ventilateur de radiateur est endommagé,|
|le radiateur est encrassé.|

## ALARME 30, Phase U moteur absente

La phase U moteur entre le variateur de fréquence et le moteur est absente. Mettre le variateur de fréquence hors tension et vérifier la phase U moteur. **ALARME 31, Phase V moteur absente** La phase V moteur entre le variateur de fréquence et le moteur est absente. Mettre le variateur de fréquence hors tension et vérifier la phase V moteur.

## ALARME 32, Phase W moteur absente

La phase W moteur entre le variateur de fréquence et le moteur est absente.

Mettre le variateur de fréquence hors tension et vérifier la phase W moteur.

## ALARME 33, Erreur charge

Trop de pointes de puissance sont advenues dans une courte période. Laisser l'unité refroidir jusqu'à la température de fonctionnement.

## AVERTISSEMENT/ALARME 34, Défaut com.bus

Le bus de terrain sur la carte d'option communication ne fonctionne pas.

## AVERTISSEMENT/ALARME 36, Défaut secteur

Cet avertissement/alarme n'est actif que si la tension d'alimentation du variateur de fréquence est perdue et si le par. 14-10 Panne secteur N'est PAS réglé sur [0] Pas de fonction. Vérifier les fusibles du variateur de fréquence et l'alimentation électrique de l'unité.

## ALARME 38, Erreur interne

Lorsqu'une erreur interne se produit, un numéro de code défini dans le Tableau 9.43 s'affiche.

## Dépannage

Mettre hors tension puis sous tension.

Vérifier que l'option est correctement installée. Rechercher d'éventuels câbles desserrés ou manquants.

Il peut être nécessaire de contacter le fournisseur Danfoss local ou le service technique. Noter le numéro de code pour faciliter le dépannage ultérieur.

|**N°**|**Texte**|
|---|---|
|0|Impossible d'initialiser le port série. Contacter le<br>fournisseur Danfoss local ou le service technique<br>de Danfoss.|
|256-258|Données EEPROM de puissance incorrectes ou<br>obsolètes. Remplacer la carte depuissance.|
|512-519|Erreur interne. Contacter le fournisseur Danfoss<br>local ou le service technique de Danfoss.|
|783|Valeur duparamètre hors limites min/max|
|1024-1284|Erreur interne. Contacter le fournisseur Danfoss<br>local ou le service technique de Danfoss.|
|1299|Logiciel option A tropancien|
|1300|Logiciel option B tropancien|
|1302|Logiciel option C1 tropancien|
|1315|Logiciel option A nonpris en charge (non autorisé)|
|1316|Logiciel option B nonpris en charge (non autorisé)|
|1318|Logiciel option C1 non pris en charge (non<br>autorisé)|
|1379-2819|Erreur interne. Contacter le fournisseur Danfoss<br>local ou le service technique de Danfoss.|
|1792|Reset HW de DSP|
|1793|Paramètres dérivés du moteur non transférés<br>correctement au DSP|
|1794|Données de puissance non transférées correc-<br>tement au DSP lors de la mise sous tension|
|1795|Le DSP a reçu tropde télégrammes SPI inconnus|
|1796|Erreur copie RAM|
|2561|Remplacer la carte de commande.|
|2820|Dépassement depile LCP|
|2821|Dépassementport série|
|2822|Dépassementport USB|
|3072-5122|Valeur deparamètre hors limites|
|5123|Option A : matériel incompatible avec celui de la<br>carte de commande|
|5124|Option B : matériel incompatible avec celui de la<br>carte de commande|
|5125|Option C0 : matériel incompatible avec celui de la<br>carte de commande|
|5126|Option C1 : matériel incompatible avec celui de la<br>carte de commande|
|5376-6231|Erreur interne. Contacter le fournisseur Danfoss<br>local ou le service technique de Danfoss.|

## Tableau 9.43 Codes d'erreur interne

## ALARME 39, Capteur radiateur

Pas de retour du capteur de température du radiateur.

Le signal du capteur thermique IGBT n'est pas disponible sur la carte de puissance. Le problème peut provenir de la carte de puissance, de la carte de commande de gâchette ou du câble plat entre la carte de puissance et la carte de commande de gâchette.

## AVERTISSEMENT 40, Surcharge borne sortie digitale 27

Vérifier la charge connectée à la borne 27 ou supprimer le raccordement en court-circuit. Vérifier les par. 5-00 Mode E/S digital et 5-01 Mode born.27.

<span id="page-204"></span>

## AVERTISSEMENT 41, Surcharge borne sortie digitale 29

Vérifier la charge connectée à la borne 29 ou supprimer le raccordement en court-circuit. Vérifier les par. 5-00 Mode E/S digital et 5-02 Mode born.29.

## AVERTISSEMENT 42, Surcharge sortie digitale sur X30/6 ou Surcharge sortie digitale sur X30/7

Pour X30/6, vérifier la charge connectée à X30/6 ou supprimer le raccordement en court-circuit. Contrôler le par. 5-32 S.digit.born. X30/6.

Pour X30/7, vérifier la charge connectée à X30/7 ou supprimer le raccordement en court-circuit. Contrôler le par. 5-33 S.digit.born. X30/7.

## ALARME 45, Défaut terre 2

Défaut terre

## Dépannage

S'assurer que la mise à la terre est correcte et rechercher d'éventuelles connexions desserrées.

Vérifier que la taille des câbles est adaptée.

Examiner les câbles du moteur pour chercher de possibles courts-circuits ou courants de fuite.

## ALARME 46, Alim. carte puissance

Alimentation de la carte de puissance hors plage.

Il existe 3 alimentations générées par l'alimentation du mode de commutation (SMPS) de la carte de puissance : 24 V, 5 V, ±18 V. Lorsqu'elles sont alimentées par du 24 V CC avec l'option MCB 107, seules les alimentations 24 V et 5 V sont contrôlées. Lorsqu'elles sont alimentées par une tension secteur triphasée, les 3 alimentations sont surveillées.

## Dépannage

Rechercher une éventuelle carte de puissance défectueuse.

Rechercher une éventuelle carte de commande défectueuse.

Rechercher une éventuelle carte d'option défectueuse.

Si une alimentation 24 V CC est utilisée, vérifier qu'elle est correcte.

## AVERTISSEMENT 47, Alim. 24 V bas

La tension 24 V CC est mesurée sur la carte de commande. L'alimentation de secours 24 V CC peut être surchargée, autrement contacter le fournisseur Danfoss local.

## AVERTISSEMENT 48, Alim. 1,8 V bas

L'alimentation 1,8 V CC utilisée sur la carte de commande se situe en dehors des limites admissibles. L'alimentation est mesurée sur la carte de commande. Rechercher une éventuelle carte de commande défectueuse. Si une carte d'option est montée, rechercher une éventuelle condition de surtension.

## AVERTISSEMENT 49, Limite vit.

Si la vitesse n'est pas dans la plage spécifiée aux par. 4-11 Vit. mot., limite infér. [tr/min] et 4-13 Vit.mot., limite supér. [tr/min], le variateur de fréquence indique un avertissement. Si la vitesse est inférieure à la limite spécifiée au par. 1-86 Arrêt vit. basse [tr/min] (sauf lors du démarrage ou de l'arrêt), le variateur de fréquence se déclenche.

## ALARME 50, AMA échouée

Contacter le fournisseur Danfoss local ou le service technique de Danfoss.

## ALARME 51, AMA U et Inom

Les valeurs de la tension, du courant et de la puissance du moteur sont fausses. Vérifier les réglages des paramètres 1-20 à 1-25.

## ALARME 52, AMA Inom bas

Le courant moteur est trop bas. Vérifier les réglages.

## ALARME 53, AMA moteur trop gros

Le moteur est trop gros pour réaliser l'AMA.

## ALARME 54, AMA moteur trop petit

Le moteur utilisé est trop petit pour réaliser l'AMA.

## ALARME 55, AMA hors gamme

Les valeurs des paramètres du moteur sont hors de la plage admissible. L'AMA ne peut pas fonctionner.

## ALARME 56, AMA interrompue par l'utilisateur

L'utilisateur a interrompu l'AMA.

## ALARME 57, AMA défaut interne

Essayer de relancer l'AMA. Des tentatives successives peuvent faire chauffer le moteur.

## ALARME 58, AMA défaut interne

Contacter le fournisseur Danfoss.

## AVERTISSEMENT 59, Limite de courant

Le courant est supérieur à la valeur programmée au par. 4-18 Limite courant. Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées. Augmenter éventuellement la limite de courant. S'assurer que le système peut fonctionner de manière sûre à une limite supérieure.

## AVERTISSEMENT 60, Verrouillage sécu.

Un signal d'entrée digitale indique une condition de panne extérieure au variateur de fréquence. Un verrouillage externe a ordonné au variateur de fréquence de s'arrêter. Supprimer la condition de panne externe. Pour reprendre un fonctionnement normal, appliquer 24 V CC à la borne programmée pour le verrouillage ext. Réinitialiser le variateur de fréquence.

<span id="page-205"></span>

## AVERTISSEMENT 62, Fréquence de sortie à la limite maximum

La fréquence de sortie a atteint la valeur réglée au par. 4-19 Frq.sort.lim.hte. Vérifier l'application pour en déterminer la cause. Augmenter éventuellement la limite de la fréquence de sortie. S'assurer que le système peut fonctionner de manière sûre avec une fréquence de sortie supérieure. L'avertissement s'efface lorsque la sortie descend sous la limite maximale.

## AVERTISSEMENT/ALARME 65, Surtempérature carte de commande

la température de déclenchement de la carte de commande est de 80 °C.

## Dépannage

- Vérifier que la température ambiante de fonctionnement est dans les limites.

- Rechercher d'éventuels filtres bouchés.

## ALARME 70, Configuration FC illégale

La carte de commande et la carte de puissance sont incompatibles. Contacter le fournisseur avec le code de type de l'unité indiqué sur la plaque signalétique et les références des cartes pour vérifier la compatibilité.

## ALARME 71, Arrêt de sécurité PTC 1

L'absence sûre du couple a été activée à partir de la carte thermistance PTC MCB 112 (moteur trop chaud). Le fonctionnement normal reprend lorsque le MCB 112 applique à nouveau 24 V CC à la borne 37 (lorsque la température du moteur atteint un niveau acceptable) et lorsque l'entrée digitale depuis le MCB 112 est désactivée. Après cela, un signal de reset doit être envoyé (via bus, E/S digitale ou en appuyant sur [Reset]).

## ALARME 72, Panne dangereuse

Absence sûre du couple avec alarme verrouillée. Une combinaison inattendue d'ordres d'absence sûre du couple s'est produite :

- Vérifier le fonctionnement du ventilateur.

- Vérifier la carte de commande.

## AVERTISSEMENT 66, Temp. radiateur bas

Le variateur de fréquence est trop froid pour fonctionner. Cet avertissement repose sur le capteur de température du module IGBT.

Augmenter la température ambiante de l'unité. De même, une faible quantité de courant peut être fournie au variateur de fréquence chaque fois que le moteur est arrêté en réglant le par. 2-00 I maintien/préchauff.CC sur 5 % et le par. 1-80 Fonction à l'arrêt.

## ALARME 67, La configuration du module d'option a changé

Une ou plusieurs options ont été ajoutées ou supprimées depuis la dernière mise hors tension. Vérifier que le changement de configuration est intentionnel et réinitialiser l'unité.

## ALARME 68, Arrêt sécurité actif

L'absence sûre du couple a été activée. Pour reprendre le fonctionnement normal, appliquer 24 V CC à la borne 37, puis envoyer un signal de réinitialisation (via le bus, une E/S digitale ou en appuyant sur [Reset]).

## ALARME 69, Température carte de puissance

Le capteur de température de la carte de puissance est trop chaud ou trop froid.

## Dépannage

Vérifier que la température ambiante de fonctionnement est dans les limites.

Rechercher d'éventuels filtres bouchés.

- la carte thermistance VLT PTC active la borne X44/10 mais l'arrêt de sécurité n'est pas activé.

- Le MCB 112 est le seul dispositif utilisant l'absence sûre du couple (spécifié via le choix [4] ou [5] au par. 5-19 Arrêt de sécurité borne 37), l'absence sûre du couple est activée mais la borne X44/10 ne l'est pas.

## ALARME 80, Variateur initialisé à val. défaut

Les réglages des paramètres sont initialisés aux valeurs par défaut après un reset manuel. Réinitialiser l'unité pour supprimer l'alarme.

## ALARME 92, Abs. de débit

Une condition d'absence de débit a été détectée dans le système. Le par. 22-23 Fonct. abs débit est réglé pour émettre une alarme. Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

## ALARME 93, Pompe à sec

Une condition d'absence de débit dans le système alors que le variateur de fréquence fonctionne à haute vitesse indique une pompe à sec. Le par. 22-26 Fonct.pompe à sec est réglé pour émettre une alarme. Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

## ALARME 94, Fin de courbe

Le retour est inférieur au point de consigne. Ceci peut indiquer une fuite dans le système. Le par. 22-50 Fonction fin courbe est réglé pour émettre une alarme. Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

Vérifier le fonctionnement du ventilateur.

Examiner la carte de puissance.

<span id="page-206"></span>

## ALARME 95, Courroie cassée

Le couple est inférieur au niveau de couple défini pour une absence de charge indiquant une courroie cassée. Le par. 22-60 Fonct.courroi.cassée est réglé pour émettre une alarme. Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

## ALARME 96, Démar. retardé

Le démarrage du moteur a été retardé en raison de la protection contre les cycles courts. Le par. 22-76 Tps entre 2 démarrages est actif. Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

## AVERTISSEMENT 250, Nouvelle pièce

Un composant du variateur de fréquence a été remplacé. Réinitialiser le variateur de fréquence pour un fonctionnement normal.

## AVERTISSEMENT 251, Nouv. code de type

La carte de puissance ou d'autres composants ont été remplacés et le code de type a changé. Réinitialiser pour éliminer l'avertissement et reprendre le fonctionnement normal.

## AVERTISSEMENT 97, Arrêt retardé

L'arrêt du moteur a été retardé du fait de la protection contre les cycles courts. Le par. 22-76 Tps entre 2 démarrages est actif. Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

## AVERTISSEMENT 98, Déf.horloge

L'heure n'est pas réglée ou l'horloge RTC est en panne. Réinitialiser l'horloge au par. 0-70 Régler date&heure.

## AVERTISSEMENT 200, Mode incendie

Cet avertissement indique que le variateur de fréquence fonctionne en mode incendie. L'avertissement s'efface lorsque le mode incendie est supprimé. Voir les données du mode incendie dans le journal des alarmes.

## AVERTISSEMENT 201, Mode incendie était actif

Ceci indique que le variateur de fréquence est passé en mode incendie. Mettre l'unité hors tension, puis sous tension pour supprimer l'avertissement. Voir les données du mode incendie dans le journal des alarmes.

## AVERTISSEMENT 202, Limites mode incendie dépassées

En cas de fonctionnement en mode incendie, une ou plusieurs conditions d'alarmes ont été ignorées alors qu'elles auraient normalement dû arrêter l'unité. Le fonctionnement dans ces conditions annule la garantie de l'unité. Mettre l'unité hors tension, puis sous tension pour supprimer l'avertissement. Voir les données du mode incendie dans le journal des alarmes.

## AVERTISSEMENT 203, Moteur manquant

Alors que le variateur de fréquence entraîne plusieurs moteurs, une situation de charge insuffisante a été détectée. Cela peut indiquer un moteur manquant. Vérifier que le système fonctionne correctement.

## AVERTISSEMENT 204, Rotor verrouillé

Alors que le variateur de fréquence entraîne plusieurs moteurs, une condition de surcharge a été détectée. Cela peut s'expliquer par un rotor verrouillé. Vérifier si le moteur fonctionne correctement.

<span id="page-207"></span>

## Indice

## Indice

## A

|Abréviations.............................................................................................. 7|
|---|
|Absence sûre du couple..................................................................... 14|
|Accès aux bornes de commande................................................. 122|
|Adaptation automatique au moteur............................................... 3|
|Adaptation automatique du moteur (AMA)............................ 136|
|Adaptations automatiques pour garantir les performances......<br>189|
|Ajustement du contrôleur en boucle fermée du variateur de<br>fréquence...... 45|
|Alarmes et avertissements.............................................................. 191|
|Alimentation 24 V CC externe.......................................................... 64|
|Alimentation secteur........................................................ 10, 166, 170|
|AMA...................................................................................... 138, 199, 202|
|AMA complète ou réduite.............................................................. 136|
|Applications de couple constant (mode CT)............................ 190|
|Applications de couple variable (quadratique) (VT).............. 190|
|Avertissement........................................................................................ 12|
|Avertissement relatif aux démarrages imprévus...................... 11|
|AWG........................................................................................................ 166|

## B

|BACnet...................................................................................................... 77|
|---|
|Batterie de secours de la fonction d'horloge............................. 64|
|Blindé/armé................................................................................... 97, 127|
|Borne d'entrée..................................................................................... 198|
|Bornes de commande............................................................. 123, 124|
|Boucles de mise à la terre................................................................ 134|
|Bruit acoustique................................................................................. 181|

## C

|Câblage de la résistance de freinage............................................. 55|
|---|
|Câble moteur....................................................................................... 117|
|Câbles conformes CEM.................................................................... 133|
|Câbles de commande.................................................... 126, 131, 134|
|Câbles de commande blindés....................................................... 134|
|Câbles du moteur............................................................................... 131|
|Calcul de la résistance de freinage................................................. 54|
|Capteur de CO2..................................................................................... 29|
|Capteur de température Ni1000..................................................... 65|
|Capteur de température Pt1000..................................................... 65|
|Caractéristique de couple............................................................... 175|
|Caractéristiques de contrôle.......................................................... 178|
|Caractéristiques de sortie (U, V, W).............................................. 175|

|Carte de commande......................................................................... 198|
|---|
|Carte de commande, communication série RS-485.............. 177|
|Carte de commande, communication série USB.................... 179|
|Carte de commande, sortie 10 V CC............................................ 178|
|Carte de commande, sortie 24 V CC............................................ 177|
|Chocs......................................................................................................... 14|
|Circuit intermédiaire......................................................... 55, 181, 198|
|Codes de fonction.............................................................................. 158|
|Codes d'exceptions Modbus.......................................................... 158|
|Communication Modbus................................................................ 147|
|Communication série.............................................................. 134, 179|
|Commutateur RFI............................................................................... 135|
|Commutateurs S201, S202 et S801............................................. 124|
|Commutation sur la sortie................................................................. 55|
|Comparaison des économies d'énergie....................................... 22|
|Compensation cos φ........................................................................... 24|
|Conditions de refroidissement........................................................ 91|
|Conditions démarrage/arrêt.......................................................... 145|
|Conditions d'émission........................................................................ 47|
|Conditions d'émission harmonique.............................................. 49|
|Conditions d'exploitation extrêmes.............................................. 55|
|Conditions d'immunité...................................................................... 50|
|Configuration du variateur de fréquence................................. 148|
|Configuration matérielle du variateur de fréquence............ 146|
|Conformité et marquage CE............................................................. 12|
|Connexion du bus de terrain......................................................... 122|
|Connexion USB................................................................................... 123|
|Contrôle de pression multi-zone.................................................... 64|
|Contrôle en boucle fermée pour un système de ventilation<br>...... 43|
|Contrôle local (Hand On) et distant (Auto On).......................... 38|
|Contrôle variable du débit et de la pression.............................. 24|
|Contrôle vectoriel avancé.................................................................... 9|
|Contrôleur logique avancé............................................................. 138|
|Correction du facteur de puissance............................................... 24|
|Couple de décrochage.......................................................................... 8|
|Couple de serrage du couvercle avant......................................... 89|
|Courant de fuite à la terre............................................................... 130|
|Courant de sortie............................................................................... 198|
|Courant du moteur............................................................................ 202|
|Courant nominal................................................................................ 198|
|Court-circuit......................................................................................... 200|
|Court-circuit (phase moteur-phase).............................................. 55|

## D

|Débit de l'évaporateur........................................................................ 33|
|---|

<span id="page-208"></span>

## Indice

## Manuel de configuration

|Débit variable sur une année........................................................... 23|
|---|
|Débitmètre.............................................................................................. 33|
|Débouchures.......................................................................................... 94|
|Déclassement pour basse pression atmosphérique............. 189|
|Déclassement pour fonctionnement à faible vitesse........... 190|
|Déclassement pour température ambiante............................. 185|
|Définitions................................................................................................. 8|
|Démarreur étoile/triangle................................................................. 25|
|Démarreur progressif.......................................................................... 25|
|Dépannage........................................................................................... 191|
|Déséquilibre de tension................................................................... 198|
|Détermination de la vitesse locale................................................. 33|
|DeviceNet................................................................................................ 77|
|Directive basse tension (2006/95/CE)........................................... 12|
|Directive CEM (2004/108/CE)........................................................... 12|
|Directive CEM 2004/108/CE.............................................................. 13|
|Directive machines (2006/42/CE)................................................... 12|
|Documentation technique.................................................................. 6|
|Données de la plaque signalétique................................... 135, 136|
|Données du moteur................................................................ 199, 202|
|Droits d'auteur, limitation de responsabilité et droits de révi-<br>sion...... 6|

## E

|E/S pour les entrées de consigne.................................................... 64|
|---|

## É

|Économies d'énergie..................................................................|.. 22, 23|
|---|---|
|Émission par rayonnement....................................................|0<br>, 48|
|Émission transmise....................................................................|0<br>, 48|
|Émissions CEM..............................................................................|......... 46|

## E

|En roue libre.............................................................................................. 8|
|---|
|Encombrement..................................................................................... 87|
|Entrée analogique............................................................................. 198|
|Entrée digitale..................................................................................... 199|
|Entrées analogiques................................................................. 8, 9, 176|
|Entrées de tension analogiques - borne X30/10-12................ 61|
|Entrées de transmetteurs/capteurs............................................... 64|
|Entrées digitales................................................................................. 176|
|Entrées digitales - borne X30/1-4................................................... 61|
|Entrées impulsions............................................................................ 177|
|Entrepreneur en équilibrage............................................................ 33|
|Environnement :................................................................................. 179|
|Environnements agressifs................................................................. 13|

|Essai de haute tension...................................................................... 129|
|---|

## É

|État et fonctionnement du système............................................ 143|
|---|
|E<br>ETR........................................................................................................... 120|
|É<br>Étriers de serrage................................................................................ 131|

## E

|Exemple de câblage de base......................................................... 125|
|---|
|Exemple de régulateur PID en boucle fermée........................... 43|
|Exemples d'applications.................................................................... 27|
|Exigences de sécurité.......................................................................... 86|

## F

|Facteur de puissance........................................................................... 10|
|---|
|FC avec Modbus RTU........................................................................ 148|
|Filtre sinus............................................................................................. 100|
|Filtres de sortie...................................................................................... 72|
|Filtres dU/dt............................................................................................ 72|
|Filtres harmoniques............................................................................. 79|
|Filtres sinus............................................................................................. 72|
|Fonction de freinage........................................................................... 55|
|Freinage................................................................................................. 200|
|Freinage CC.......................................................................................... 163|
|Fusibles......................................................................................... 105, 201|

## G

|Gel sortie.................................................................................................... 8|
|---|
|Généralités concernant les émissions d'harmoniques........... 49|

## H

|Horloge en temps réel (RTC)............................................................ 66|
|---|
|Humidité relative de l'air.................................................................... 13|

## I

|IGV.............................................................................................................. 28|
|---|
|Indice (IND)........................................................................................... 151|
|Installation à haute altitude.............................................................. 11|
|Installation côte à côte....................................................................... 91|
|Installation d'une alimentation externe 24 V CC.................... 123|
|Installation électrique............................................................. 124, 126|
|Installation électrique - Précautions CEM................................. 131|
|Instruction de mise au rebut............................................................ 12|

<span id="page-209"></span>

## Indice

## J

|Jogging............................................................................................. 8, 164|
|---|
|K<br>Kit de protection IP21/IP41/TYPE 1................................................ 70|
|Kit de protection IP21/Type 1.......................................................... 70|

## K

## L

|LCP............................................................................................. 8, 9, 38, 69|
|---|
|Lecture registres de maintien (03 HEX)...................................... 161|
|Liste des codes d'alarme/avertissement................................... 193|
|Lois de la proportionnalité................................................................ 22|
|Longueur du télégramme (LGE)................................................... 149|
|Longueurs et sections de câble.................................................... 175|

## M

|Maintien fréquence de sortie........................................................ 163|
|---|
|Marche/arrêt........................................................................................ 137|
|Marche/arrêt par impulsion........................................................... 137|
|MCT 31................................................................................................... 129|
|Meilleur contrôle.................................................................................. 24|
|Mise à la terre............................................................................... 98, 129|
|Mise à la terre de sécurité............................................................... 130|
|Modbus RTU......................................................................................... 154|
|Moment d'inertie.................................................................................. 55|
|Montage mécanique........................................................................... 91|
|Mot de contrôle.................................................................................. 163|
|Mot d'état.............................................................................................. 164|
|Mot d'état élargi................................................................................. 197|
|Mot d'état élargi 2.............................................................................. 197|
|Mots d'alarme...................................................................................... 195|
|Mots d'avertissement....................................................................... 196|

## N

|Ordre de programmation.................................................................. 44<br>P|
|---|
|Panne de secteur.................................................................................. 56|
|Paramètres du moteur..................................................................... 138|
|Performance de la carte de commande.................................... 179|
|Période de récupération.................................................................... 23|
|Perte de phase.................................................................................... 198|
|Phases moteur....................................................................................... 55|
|Plages de fréquences de bipasse.................................................... 30|
|Plaque de connexion à la terre........................................................ 98|
|Plaque signalétique du moteur.................................................... 135|
|Plusieurs pompes................................................................................. 35|
|Pompes de condenseur..................................................................... 32|
|Pompes primaires................................................................................. 33|
|Pompes secondaires........................................................................... 35|
|Port de communication série............................................................. 8|
|Potentiel de contrôle.......................................................................... 35|
|Précautions CEM................................................................................ 147|
|Pression différentielle......................................................................... 35|
|Profibus.................................................................................................... 77|
|Programmation.................................................................................. 198|
|Programmation du contrôleur logique avancé...................... 139|
|Protection......................................................................................... 13, 52|
|Protection du circuit de dérivation.............................................. 105|
|Protection du moteur....................................................................... 180|
|Protection et caractéristiques........................................................ 180|
|Protection surcharge moteur........................................................ 120|
|Protection thermique............................................................................ 7|
|Protection thermique du moteur................................ 56, 117, 165|
|Puissance de freinage..................................................................... 9, 55|
|Puissance du moteur............................................................... 175, 202|

## P

## Q

Qu'est-ce que la conformité et le marquage CE ?..................... 12

|Niveau de tension.............................................................................. 176|
|---|
|Note de sécurité.................................................................................... 11|
|Numéro de paramètre (PNU)......................................................... 151|

## O

|Option....................................................................................................... 61|
|---|
|Option communication................................................................... 201|
|Option de relais..................................................................................... 61|
|Option de secours 24 V MCB 107 (option D)................................. 1|
|Option d'E/S analogiques MCB 109............................................... 64|
|Options et accessoires........................................................................ 59|

## R

|Raccordement de relais................................................................... 104|
|---|
|Raccordement du bus CC................................................................ 128|
|Raccordement du moteur................................................................. 97|
|Raccordement du réseau................................................................ 146|
|RCD............................................................................................................... 9|
|Référence potentiomètre................................................................ 138|
|Références............................................................................................... 73|
|Références :........................................................................ 82, 83, 84, 85|
|Références : Filtres harmoniques.................................................... 79|

<span id="page-210"></span>

## Indice

|Références : Options et accessoires............................................... 76|
|---|
|Refroidissement.................................................................................. 190|
|Registres.................................................................................................. 28|
|Réglage de la fréquence minimale programmable................. 30|
|Réglage PID manuel............................................................................ 45|
|Réglementations de sécurité........................................................... 11|
|Régulateur PID à 3 points de consigne......................................... 29|
|Relais de protection différentielle................................................ 135|
|Rendement........................................................................................... 180|
|Répartition de la charge.................................................................. 128|
|Réseau IT............................................................................................... 135|
|Réseau public d'alimentation.......................................................... 49|
|Reset.............................................................................................. 198, 203|
|Résistance de freinage........................................................................ 53|
|Résistances de freinage...................................................................... 85|
|Résultats des essais CEM.................................................................... 48|
|Résultats des essais harmoniques (émission)............................ 49|
|Rotation dans le sens horaire........................................................ 120|
|Rotation du moteur........................................................................... 120|
|Roue de la pompe................................................................................ 32|
|Roue libre.................................................................................... 163, 164|
|RS-485.................................................................................................... 146|

|Système de configuration du variateur........................................ 73|
|---|
|Système de gestion d'immeubles (BMS)...................................... 22|
|Système de ventilation commandé par des variateurs de fré-<br>quence...... 27|
|Systèmes de gestion des immeubles............................................ 64|
|Systèmes VAV centraux...................................................................... 28|

## T

|Température d'évaporateur basse................................................. 33|
|---|
|Temps de décharge............................................................................. 12|
|Temps de montée.............................................................................. 181|
|Tension d'alimentation.................................................................... 201|
|Tension de pointe sur le moteur.................................................. 181|
|Tension moteur.................................................................................. 181|
|Thermistance......................................................................................... 10|
|Type de code string - basse et moyenne puissance................ 74|
|Types de données pris en charge par le variateur de fréquen-<br>ce...... 152|

## U

|Un avantage évident : des économies d'énergie...................... 21<br>Utilisation des références.................................................................. 42|
|---|

## V

## S

|Sacs d'accessoires................................................................................. 90|
|---|
|Schéma de câblage d'alternance de la pompe principale..........<br>144|
|Schéma de principe............................................................................. 65|
|Sectionneurs secteur........................................................................ 116|
|Sélection d'E/S analogiques............................................................. 64|
|Sens de rotation du moteur........................................................... 120|
|Signal analogique.............................................................................. 198|
|Signal de retour......................................................................... 201, 203|
|Sortie analogique............................................................................... 177|
|Sortie digitale...................................................................................... 177|
|Sorties analogiques - borne X30/5+8............................................ 61|
|Sorties digitales - borne X30/5-7..................................................... 61|
|Sorties pour les actionneurs............................................................. 64|
|Sorties relais......................................................................................... 178|
|Soupape d'étranglement................................................................... 32|
|Spécifications générales.................................................................. 175|
|Structure de commande en boucle fermée................................ 39|
|Structure de contrôle en boucle ouverte.................................... 36|
|Surcharge statique en mode VVCplus.......................................... 56|
|Surtension générée par le moteur................................................. 55|
|Système CAV.......................................................................................... 29|

|Valeurs de paramètre....................................................................... 159|
|---|
|VAV............................................................................................................ 28|
|Ventilateur de retour........................................................................... 28|
|Ventilateur de tour de refroidissement........................................ 30|
|Version logiciel......................................................................................... 6|
|Versions logicielles............................................................................... 77|
|Vibrations......................................................................................... 14, 30|
|Vitesse nominale du moteur............................................................... 8|
|Volume d'air constant......................................................................... 29|
|Volume d'air variable.......................................................................... 28|
|Vue d'ensemble du protocole....................................................... 148|
|VVCplus)................................................................................................... 10|

<span id="page-211"></span>

<span id="page-212"></span>

![](../_img/p0212-00.png){width=140px}

![](../_img/p0212-01.png){width=209px}

## www.danfoss.com/drives

Danfoss décline toute responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures ou autres documentations écrites. Dans un souci constant d'amélioration, Danfoss se réserve le droit d'apporter sans préavis toutes modifications à ses produits, y compris ceux se trouvant déjà en commande, sous réserve, toutefois, que ces modifications n'affectent pas les caractéristiques déjà arrêtées en accord avec le client. Toutes les marques de fabrique de cette documentation sont la propriété des sociétés correspondantes. Danfoss et le logotype Danfoss sont des marques de fabrique de Danfoss A/S. Tous droits réservés.

Danfoss A/S Ulsnaes 1 DK-6300 Graasten www.danfoss.com/drives

130R0084

MG11BC04

*MG11BC04*
