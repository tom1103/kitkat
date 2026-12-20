# 7 Maintenance, diagnostics et dépannage

Ce chapitre comprend :

- les directives de maintenance et de service ;

- les messages d'état ;

- les avertissements et alarmes ;

- le dépannage de base.

## 7.1 Maintenance et service

Dans des conditions de fonctionnement normal et avec des profils de charge normaux, le variateur de fréquence ne nécessite aucune maintenance tout au long de sa durée de vie. Pour éviter pannes, dangers et dommages, examiner le variateur de fréquence à intervalles réguliers en fonction des conditions d'exploitation. Remplacer les pièces usées ou endommagées par des pièces de rechange d'origine ou standard. Pour le service et l'assistance, contacter le fournisseur local Danfoss.

**AVERTISSEMENT**

![](_img/p0043-12.png){width=230px}

- 1 Mode d'exploitation (voir le Tableau 7.1)

![](_img/p0043-14.png){width=313px}

**Illustration 7.1 Écran d'état**

#### DÉMARRAGE IMPRÉVU

**Lorsque le variateur de fréquence est connecté au secteur CA, à l'alimentation CC ou est en répartition de la charge, le moteur peut démarrer à tout moment. Un démarrage imprévu pendant la programmation, une opération d'entretien ou de réparation peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré par un commutateur externe, un ordre du bus série, un signal de référence d'entrée, à partir du LCP ou du LOP, par commande à distance à l'aide du Logiciel de programmation MCT 10 ou suite à la suppression d'une condition de panne.**

## 7.2 Messages d'état

Lorsque le variateur de fréquence est en mode État, les messages d'état sont générés automatiquement et apparaissent sur la ligne inférieure de l'écran (voir l'Illustration 7.1).

Les Tableau 7.1 à Tableau 7.3 décrivent les messages d'état affichés.

|Arrêt|Le variateur de fréquence ne réagit à aucun<br>signal de commande jusqu'à ce que l'on<br>appuie sur [Auto On] ou [Hand On].|
|---|---|
|Auto On|Le variateur de fréquence peut être<br>commandé via les bornes de commande ou<br>via la communication série.|
|Hand On|Commander le variateur de fréquence via les<br>touches de navigation sur le LCP. Les ordres<br>d'arrêt, les réinitialisations, l'inversion, le<br>freinage par injection de courant continu et<br>d'autres signaux appliqués aux bornes de<br>commande peuvent annuler la commande<br>locale.|

**Tableau 7.1 Mode d'exploitation**

|À distance|La référence de vitesse est donnée par des|
|---|---|
||signaux externes, la communication série ou|
||des références prédéfinies internes.|
|Local|Le variateur de fréquence utilise les valeurs de|
||référence ou de contrôle [Hand On] du LCP.|

**Tableau 7.2 Type référence**

|Frein CA|[2] Frein CAest sélectionné au|
|---|---|
||paramétre 2-10 Brake Function. Le frein CA|
||surmagnétise le moteur pour obtenir un|
||ralentissement contrôlé.|
|Fin AMA OK|L'AMA a été réalisée avec succès.|

<span id="page-44"></span>

|AMA prêt|L'AMA est prête à commencer. Appuyer sur<br>[Hand On] pour démarrer.|Gel sortie|La référence distante est active et maintient la<br>vitesse actuelle.|
|---|---|---|---|
|AMA active|<br>Le processus d'AMA est en cours.||**•** <sup>[20] Gel sortie est sélectionné comme</sup>|
|Freinage|Le hacheur de freinage est en fonctionnement.<br>L'énergie génératrice est absorbée par la<br>résistance de freinage.||fonction d'une entrée digitale (groupe de<br>paramètres 5-1* Entrées digitales). La borne<br>correspondante est active. La commande|
|Freinage max.|Le hacheur de freinage est en fonctionnement.<br>La limite de puissance pour la résistance de<br>freinage définie auparamétre 2-12 Brake Power<br>||de vitesse n'est possible que via les<br>options de borne[21] Accélérationet[22]<br>Décélération.|
||Limit (kW)est atteinte.||**•** <sup>La rampe de maintien est activée via la</sup>|
|Roue libre|**•** <sup>La roue libre a été sélectionnée comme</sup><br>'||communication série.|
||fonction dune entrée digitale (groupe de<br>paramètres 5-1* Entrées digitales). La borne<br>correspondante n'est pas raccordée.|Demande de gel|Un ordre de gel sortie a été donné, mais le<br>moteur reste arrêté jusqu'à la réception d'un<br>signal d'autorisation de marche.|
||**•** <sup>Roue libre activée via la communication</sup><br>série.|Réf. Gel|[19] Gel référenceest choisi comme fonction<br>pour une entrée digitale (groupe de paramètres|
|Décélération|[1] Décélération ctrléea été sélectionné au par.||5-1* Entrées digitales). La borne correspondante|
|ctrlée|paramétre 14-10 Mains Failure.<br>**•** <sup>La tension secteur est inférieure à la valeur</sup><br>réglée auparamétre 14-11 Mains Voltage at<br>Mains Faulten cas de panne du secteur.||est active. Le variateur de fréquence enregistre<br>la référence effective. Le changement de<br>référence n'est possible que via les options de<br>borne[21] Accélérationet[22] Décélération.|
||**•** <sup>Le variateur de fréquence fait décélérer le</sup><br>moteur à l'aide d'une rampe de décélé-<br>ration contrôlée.|Demande de<br>jogging|Un ordre de jogging a été donné, mais le<br>moteur reste arrêté jusqu'à la réception d'un<br>signal d'autorisation de marche via une entrée<br>digitale.|
|Courant haut|Le courant de sortie du variateur de fréquence<br>est au-dessus de la limite réglée au<br>paramétre 4-51 Warning Current High.|Jogging|Le moteur fonctionne selon la programmation<br>duparamétre 3-19 Jog Speed [RPM].<br>**•** <sup>[14] Jogging a été sélectionné comme</sup>|
|Courant bas|Le courant de sortie du variateur de fréquence<br>est au-dessous de la limite réglée au<br>paramétre 4-52 Warning Speed Low.||fonction pour une entrée digitale (groupe<br>de paramètres 5-1* Entrées digitales). La<br>borne correspondante (p. ex. borne 29) est|
|Maintien CC|[1] Maintien CCest sélectionné au||active.|
||paramétre 1-80 Function at Stopet un ordre<br>d'arrêt est actif. Le moteur est maintenu par<br>un courant CC réglé auparamétre 2-00 DC<br>Hold/Preheat Current.||**•** <sup>La fonction Jogging est activée via la</sup><br>communication série.<br>**•** <sup>La fonction Jogging est sélectionnée en</sup><br>|
|Arrêt inj.CC|Le moteur est maintenu par un courant CC<br>(paramétre 2-01 DC Brake Current) pendant un<br>temps spécifié (paramétre 2-02 DC Braking||tant que réaction pour une fonction de<br>surveillance (p. ex. Pas de signal). La<br>fonction de surveillance est active.|
||Time).<br>**•** <sup>La vitesse d'application du frein CC est</sup><br>atteinte auparamétre 2-03 DC Brake Cut In<br>Speed [RPM]et un ordre d'arrêt est actif.<br>**•** <sup>[5] Frein NF-CC est sélectionné comme</sup><br>fonction pour une entrée digitale (groupe|Test moteur|Auparamétre 1-80 Function at Stop, l'option[2]<br>Test moteurest sélectionnée. Un ordre d'arrêt<br>est actif. Pour s'assurer qu'un moteur est<br>connecté au variateur de fréquence, un<br>courant de test permanent est appliqué au<br>moteur.|
||de paramètres 5-1* Entrées digitales). La<br>borne correspondante n'est pas active.<br>**•** <sup>Le frein CC est activé via la communication</sup><br>série.|Ctrl surtens.|Le contrôle de surtension est activé au<br>paramétre 2-17 Over-voltage Control,[2] Activé.<br>Le moteur raccordé fournit une énergie<br>génératrice au variateur de fréquence. Le<br>contrôle de surtension ajuste le rapport V/Hz|
|Sign.retour ht|La somme de tous les retours actifs est<br>supérieure à la limite des retours définie au<br>paramétre 4-57 Warning Feedback High.||<br>pour faire tourner le moteur en mode contrôlé<br>et pour empêcher le variateur de fréquence<br>de disjoncter.|
|Sign.retour bs|La somme de tous les retours actifs est<br>inférieure à la limite des retours définie au<br>paramétre 4-56 Warning Feedback Low.|||

<span id="page-45"></span>

|Pas tension|(Uniquement sur les variateurs de fréquence<br>avec alimentation 24 V externe installée).<br>L'alimentation secteur du variateur de<br>fréquence a été coupée et la carte de|En attente|En mode Auto On, le variateur de fréquence<br>démarre le moteur avec un signal de<br>démarrage via une entrée digitale ou la<br>communication série.|
|---|---|---|---|
||commande est alimentée par l'alimentation 24<br>V externe.|Retard démar.|Auparamétre 1-71 Start Delay, une tempori-<br>sation pour le démarrage est définie. Un ordre|
|Mode protect.|Le mode de protection est actif. L'unité a<br>détecté un état critique (surcourant ou<br>surtension).||de démarrage est activé et le moteur démarre<br>une fois que la temporisation de démarrage<br>expire.|
||**•** <sup>Pour éviter un déclenchement, la</sup><br>fréquence de commutation est réduite à 4<br>kHz.|Démar. av./ar.|[12] Marche sens hor.et[13] Marche sens<br>antihor.ont été sélectionnés comme options<br>de deux entrées digitales différentes (groupe|
||**•** <sup>Si cela est possible, le mode de protection</sup><br>se termine après environ 10 s.||de paramètres 5-1* Entrées digitales). Le moteur<br>démarre en avant ou en arrière selon la borne<br>qui est activée.|
||**•** <sup>Le mode de protection peut être restreint</sup><br>auparamétre 14-26 Trip Delay at Inverter<br>Fault.|Arrêt|<br>Le variateur de fréquence a reçu un ordre<br>d'arrêt par le biais du LCP, d'une entrée<br>digitale ou de la communication série.|
|Arrêt rapide|Le moteur décélère en utilisant le<br>paramétre 3-81 Quick Stop Ramp Time.<br>**•** <sup>[4] Arrêt rapide NF est choisi comme</sup><br>fonction d'une entrée digitale (groupe de<br>paramètres 5-1* Entrée digitales). La borne<br>correspondante n'est pas active.|Arrêt|Une alarme s'est produite et le moteur est<br>arrêté. Une fois que la cause de l'alarme a été<br>éliminée, le variateur de fréquence peut être<br>réinitialisé manuellement en appuyant sur la<br>touche [Reset] ou à distance via les bornes de<br>commande ou la communication série.|
||**•** <sup>La fonction d'arrêt rapide a été activée via</sup><br>la communication série.|Alarme<br>verrouillée|Une alarme s'est produite et le moteur est<br>arrêté. Une fois que la cause de l'alarme a été<br>éliminée le variateur de fréquence doit être|
|Marche rampe|Le moteur accélère/décélère à l'aide de la<br>rampe d'accélération/décélération active. La<br>référence, une valeur limite ou un arrêt n'a pas<br>encore été atteint.||,<br>éteint puis rallumé. Le variateur de fréquence<br>peut être réinitialisé manuellement en<br>appuyant sur la touche [Reset] ou à distance<br>i l b d d  l i|
|Réf. haute|La somme de toutes les références actives est<br>supérieure à la limite de référence définie au||va es ornes e commane ou a commun-<br>cation série.|
||paramétre 4-55 Warning Reference High.|**Tableau 7.3 Éta**|**t d'exploitation**|
|Réf. basse|La somme de toutes les références actives est<br>inférieure à la limite de référence définie au<br>|**AVIS!**||
||paramétre 4-54 Warning Reference Low.|**En mode auto/**|**distant, le variateur de fréquence**|
|F.sur réf|Le variateur de fréquence fonctionne dans la<br>plage de référence. La valeur du signal de<br>retour correspond à la valeur de consigne.|<br>**nécessite des o**<br>|<br>**rdres externes pour réaliser les fonctions.**<br>'  '|
|Demande de fct|<br>Un ordre de démarrage a été donné, mais le<br>moteur reste arrêté jusqu'à la réception d'un<br>'|7.3 Types<br>**Avertissement**|avertissement et dalarme<br>**s**|
||signal dautorisation de marche via une entrée<br>diil|Un avertisseme|nt est émis lorsqu'une situation d'alarme es|
||gtae.|imminente ou l|orsqu'une condition de fonctionnement|
|Fonctionne|Le variateur de fréquence fait tourner le<br>moteur.|<br>anormale est p   f<br>même lorsque|<br>résente. Un avertissement s'efface de lui-<br>la condition anormale est supprimée.|
|Mode veille|La fonction d'économie d'énergie est activée.<br>Le moteur s'est arrêté mais il redémarre<br>automatiquement lorsque nécessaire.|<br>**Alarmes**<br>Une alarme sig<br>|<br>nale une erreur qui nécessite une attention<br>|
|Vit. haute|<br>La vitesse du moteur est supérieure à la valeur<br>réglée auparamétre 4-53 Warning Speed High.|particulière im<br>un arrêt ou un<br>|médiatement. La panne déclenche toujours<br>e alarme verrouillée. Réinitialiser le système<br>|
|Vit. basse|La vitesse du moteur est inférieure à la valeur|après une alar|e.|
||réglée auparamétre 4-52 Warning Speed Low.|**Arrêt**||

Un avertissement est émis lorsqu'une situation d'alarme est imminente ou lorsqu'une condition de fonctionnement anormale est présente. Un avertissement s'efface de luimême lorsque la condition anormale est supprimée.

Une alarme est émise lorsque le variateur de fréquence est déclenché, c'est-à-dire lorsque le variateur suspend son fonctionnement pour éviter toute détérioration du système. Le moteur tourne en roue libre jusqu'à l'arrêt. La logique du variateur de fréquence continue à fonctionner

<span id="page-46"></span>

et à surveiller l'état du variateur de fréquence. Une fois que la cause de la panne est supprimée, le variateur de fréquence peut être réinitialisé. Il est ensuite prêt à fonctionner à nouveau.

##### Réinitialisation du variateur de fréquence après un déclenchement/une alarme verrouillée

Il est possible de réinitialiser un déclenchement de 4 manières :

- appuyer sur [Reset] sur le LCP ;

- ordre de réinitialisation via une entrée digitale ;

- ordre de réinitialisation via la communication série ;

- reset automatique.

##### Alarme verrouillée

Un cycle de déconnexion/connexion de l'alimentation d'entrée est effectué. Le moteur tourne en roue libre jusqu'à l'arrêt. Le variateur de fréquence continue de surveiller l'état du variateur de fréquence. Couper l'alimentation d'entrée vers le variateur de fréquence, corriger la cause de la panne et réinitialiser le variateur de fréquence.

**Affichages d'avertissement et d'alarme**

- Un avertissement s'affiche sur le LCP avec le numéro d'avertissement.

- Une alarme clignote avec le numéro d'alarme.

![](_img/p0046-15.png){width=303px}

**Illustration 7.2 Exemple d'alarme**

![](_img/p0046-17.png){width=306px}

![](_img/p0046-18.png){width=313px}

**Illustration 7.3 Voyants d'état**

## 7.4 Liste des avertissements et alarmes

Les informations contenues dans ce chapitre concernant chaque avertissement/alarme définissent la condition de l'avertissement/alarme, indiquent la cause probable de la condition et décrivent une solution ou une procédure de dépannage.

##### AVERTISSEMENT 1, 10 V bas

La tension de la carte de commande est inférieure à 10 V à partir de la borne 50.

Réduire la charge de la borne 50, puisque l'alimentation 10 V est surchargée. Maximum 15 mA ou minimum 590 Ω.

Un court-circuit dans un potentiomètre connecté ou un câblage incorrect du potentiomètre peut être à l'origine de ce problème.

##### Dépannage

- Retirer le câble de la borne 50.

- Si l'avertissement s'efface, le problème vient du câblage client.

Outre le texte et le code d'alarme sur le LCP, 3 voyants d'état sont présents.

- Si l'avertissement persiste, remplacer la carte de commande.

##### AVERTISSEMENT/ALARME 2, Déf zéro signal

Cet avertissement ou cette alarme s'affichent uniquement s'ils ont été programmés au paramétre 6-01 Live Zero Timeout Function. Le signal sur l'une des entrées analogiques est inférieur à 50 % de la valeur minimale programmée pour cette entrée. Cette condition peut provenir d'un câblage rompu ou de signaux envoyés par un dispositif défectueux.

##### Dépannage

- Vérifier les connexions de toutes les bornes d'entrées analogiques. Bornes de la carte de commande 53 et 54 pour les signaux, borne 55

<span id="page-47"></span>

commune. Bornes 11 et 12 du VLT<sup>®</sup> General Purpose I/O MCB 101 pour les signaux, borne 10 commune. Bornes 1, 3 et 5 du VLT<sup>®</sup> Analog I/O Option MCB 109 pour les signaux, bornes 2, 4 et 6 communes.

##### Dépannage

   - Vérifier si la tension d'alimentation correspond bien à la tension du variateur de fréquence.

   - Effectuer un test de la tension d'entrée.

   - Effectuer un test du circuit de faible charge.

- Vérifier que la programmation du variateur de fréquence et les réglages du commutateur correspondent au type de signal analogique.

- Effectuer un test de signal des bornes d'entrée.

##### AVERTISSEMENT/ALARME 3, Pas de moteur

Aucun moteur n'a été connecté à la sortie du variateur de fréquence.

##### AVERTISSEMENT/ALARME 4, Perte phase secteur

Une phase manque du côté de l'alimentation ou le déséquilibre de la tension secteur est trop élevé. Ce message apparaît aussi en cas de panne du redresseur d'entrée sur le variateur de fréquence. Les options sont programmées au paramétre 14-12 Function at Mains Imbalance.

##### Dépannage

- Vérifier la tension d'alimentation et les courants d'alimentation du variateur de fréquence.

##### AVERTISSEMENT 5, Tension CC bus haute

La tension du circuit intermédiaire est plus élevée que la limite d'avertissement haute tension. La limite dépend de la tension nominale du variateur de fréquence. Unité encore active.

##### AVERTISSEMENT 6, Tension CC bus basse

La tension du circuit intermédiaire est inférieure à la limite d'avertissement basse tension. La limite dépend de la tension nominale du variateur de fréquence. Unité encore active.

##### AVERTISSEMENT/ALARME 7, Surtension CC

Si la tension du circuit intermédiaire est supérieure à la limite, le variateur de fréquence s'arrête au bout d'un moment.

##### Dépannage

- Relier une résistance de freinage.

- Prolonger le temps de rampe.

- Modifier le type de rampe.

- Activer les fonctions au paramétre 2-10 Brake Function.

- Augmenter le paramétre 14-26 Trip Delay at Inverter Fault.

##### AVERTISSEMENT/ALARME 8, Sous-tension CC

Si la tension du circuit intermédiaire (CC) tombe en dessous de la limite de sous-tension, le variateur de fréquence vérifie si une alimentation électrique de secours de 24 V est connectée. Si aucune alimentation 24 V CC n'est raccordée, le variateur de fréquence se déclenche après une durée déterminée. La durée est fonction de la taille de l'unité.

##### AVERTISSEMENT/ALARME 9, Surcharge onduleur

Le variateur de fréquence est sur le point de s'arrêter en raison d'une surcharge (courant trop élevé pendant trop longtemps). Le compteur de la protection thermique électronique de l'onduleur émet un avertissement à 98 % et s'arrête à 100 % avec une alarme. Le variateur de fréquence ne peut pas être remis à zéro tant que le compteur n'est pas inférieur à 90 %.

##### Dépannage

- Comparer le courant de sortie indiqué sur le LCP avec le courant nominal du variateur de fréquence.

- Comparer le courant de sortie indiqué sur le LCP avec le courant du moteur mesuré.

- Afficher la charge thermique sur le LCP et contrôler la valeur. Si la valeur dépasse le courant continu nominal du variateur de fréquence, le compteur doit augmenter. Si la valeur est inférieure au courant continu nominal du variateur de fréquence, le compteur doit diminuer.

##### AVERTISSEMENT/ALARME 10, Température surcharge moteur

La protection thermique électronique (ETR) signale que le moteur est trop chaud. Choisir au paramétre 1-90 Motor Thermal Protection si le variateur de fréquence doit émettre un avertissement ou une alarme lorsque le compteur a atteint 100 %. La panne survient lors d'une surcharge de moteur à plus de 100 % pendant trop longtemps.

##### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que le courant du moteur réglé dans le paramétre 1-24 Motor Current est correct.

- Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées.

- Si une ventilation externe est utilisée, vérifier qu'elle est bien sélectionnée au paramétre 1-91 Motor External Fan.

- L'exécution d'une AMA au paramétre 1-29 Automatic Motor Adaptation (AMA) adapte plus précisément le variateur de fréquence au moteur et réduit la charge thermique.

<span id="page-48"></span>

**AVERTISSEMENT/ALARME 11, Surchauffe therm. mot.** La thermistance peut être déconnectée. Choisir au paramétre 1-90 Motor Thermal Protection si le variateur de fréquence doit émettre un avertissement ou une alarme.

##### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que la thermistance est correctement connectée entre la borne 53 ou 54 (entrée de tension analogique) et la borne 50 (alimentation +10 V) et que le commutateur de la borne 53 ou 54 est réglé sur tension. Vérifier que le paramétre 1-93 Thermistor Source sélectionne la borne 53 ou 54.

- En cas d'utilisation de l'entrée digitale 18 ou 19, vérifier que la thermistance est correctement connectée entre la borne 18 ou 19 (seulement PNP entrée digitale) et la borne 50.

- En cas d'utilisation d'un capteur KTY, vérifier la connexion entre les bornes 54 et 55.

- En cas d'utilisation d'un commutateur thermique ou d'une thermistance, vérifier que la programmation du paramétre 1-93 Thermistor Source concorde avec le câblage du capteur.

##### AVERTISSEMENT/ALARME 12, Limite de couple

Le couple a dépassé la valeur du paramétre 4-16 Torque Limit Motor Mode ou du paramétre 4-17 Torque Limit Generator Mode. Le Paramétre 14-25 Trip Delay at Torque Limit peut être utilisé pour modifier cela en passant d'une condition d'avertissement seul à un avertissement suivi d'une alarme.

##### Dépannage

- Si la limite du couple du moteur est dépassée pendant la rampe d'accélération, rallonger le temps de rampe d'accélération.

- Si la limite du couple générateur est dépassée pendant la rampe de décélération, rallonger le temps de rampe de décélération.

- Si la limite de couple est atteinte pendant le fonctionnement, augmenter la limite de couple. S'assurer que le système peut fonctionner de manière sûre à un couple plus élevé.

- Examiner l'application pour chercher d'éventuels appels de courant excessifs sur le moteur.

##### AVERTISSEMENT/ALARME 13, Surcourant

La limite de courant de pointe de l'onduleur (environ 200 % du courant nominal) est dépassée. L'avertissement dure env. 1,5 s, après quoi le variateur de fréquence s'arrête et émet une alarme. Cette panne peut résulter d'une charge dynamique ou d'une accélération rapide avec des charges à forte inertie. Si la commande de frein mécanique étendue est sélectionnée, le déclenchement peut être réinitialisé manuellement.

##### Dépannage

- Couper l'alimentation et vérifier si l'arbre moteur peut tourner.

- Vérifier que la taille du moteur correspond au variateur de fréquence.

- Vérifier que les données du moteur sont correctes aux paramètres 1-20 à 1-25.

##### ALARME 14, Défaut terre (masse)

Présence d'un courant des phases de sortie à la masse, dans le câble entre le variateur de fréquence et le moteur ou dans le moteur lui-même.

##### Dépannage

- Mettre le variateur de fréquence hors tension et réparer le défaut de mise à la terre.

- Rechercher les défauts de mise à la terre dans le moteur en mesurant la résistance à la terre des fils du moteur et du moteur à l'aide d'un mégohmmètre.

- Tester le capteur de courant.

##### ALARME 15, Incompatibilité matérielle

Une option installée n'est pas compatible avec le matériel ou le logiciel actuel de la carte de commande.

Noter la valeur des paramètres suivants et contacter le fournisseur local Danfoss :

- Paramétre 15-40 FC Type.

- Paramétre 15-41 Power Section.

- Paramétre 15-42 Voltage.

- Paramétre 15-43 Software Version.

- Paramétre 15-45 Actual Typecode String.

- Paramétre 15-49 SW ID Control Card.

- Paramétre 15-50 SW ID Power Card.

- Paramétre 15-60 Option Mounted.

- Paramétre 15-61 Option SW Version (pour chaque emplacement).

##### ALARME 16, Court-circuit

Il y a un court-circuit dans le moteur ou le câblage du moteur.

##### Dépannage

**•** Mettre le variateur de fréquence hors tension et remédier au court-circuit.

##### AVERTISSEMENT/ALARME 17, Dépas. tps mot de contrôle

Absence de communication avec le variateur de fréquence. L'avertissement est uniquement actif si le

paramétre 8-04 Control Timeout Function N'est PAS réglé sur [0] Inactif.

Si le paramétre 8-04 Control Timeout Function a été réglé sur [5] Arrêt et alarme, un avertissement apparaît et le variateur de fréquence suit la rampe de décélération jusqu'à ce qu'il s'arrête, en émettant une alarme.

<span id="page-49"></span>

##### Dépannage

- Vérifier les connexions sur le câble de communication série.

- Augmenter le paramétre 8-03 Control Timeout Time.

- Vérifier le fonctionnement de l'équipement de communication.

- Vérifier si l'installation est conforme aux exigences CEM.

##### AVERTISSEMENT/ALARME 22, Frein mécanique pour

##### applications de levage

Lorsque cet avertissement est actif, le LCP indique le type de problème.

0 = La réf. du couple n'a pas été atteinte avant temporisation.

1 = Il n'y a eu aucun retour de frein avant temporisation.

##### AVERTISSEMENT 23, Panne de ventilateur interne

La fonction d'avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L'avertissement du ventilateur peut être désactivé au paramétre 14-53 Fan Monitor ([0] Désactivé).

fréquence s'arrête lorsque la puissance de freinage émise atteint 100 %.

##### AVERTISSEMENT/ALARME 27, Panne hacheur de freinage

La résistance de freinage est contrôlée en cours de fonctionnement. En cas de court-circuit, la fonction de freinage est désactivée et un avertissement est émis. Le variateur de fréquence est toujours opérationnel mais puisque le transistor de freinage a été court-circuité, une puissance élevée est transmise à la résistance de freinage même si elle est inactive.

Mettre le variateur de fréquence hors tension et retirer la résistance de freinage.

Cet avertissement/alarme peut également survenir en cas de surchauffe de la résistance de freinage. Les bornes 104 et 106 sont disponibles en tant qu'entrées Klixon de résistance de freinage (voir le chapitre Sonde de température de la résistance de freinage du Manuel de configuration).

##### AVERTISSEMENT/ALARME 28, Échec test frein

La résistance de freinage n'est pas connectée ou ne marche pas.

Contrôler le paramétre 2-15 Brake Check.

##### ALARME 29, Tempér. radiateur

##### Dépannage

- Contrôler la résistance des ventilateurs.

- Contrôler les fusibles à faible charge.

##### AVERTISSEMENT 24, Panne de ventilateur externe

La fonction d'avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L'avertissement du ventilateur peut être désactivé au paramétre 14-53 Fan Monitor ([0] Désactivé).

##### Dépannage

- Contrôler la résistance des ventilateurs.

- Contrôler les fusibles à faible charge.

##### AVERTISSEMENT 25, Court-circuit résistance de freinage

La résistance de freinage est contrôlée en cours de fonctionnement. En cas de court-circuit, la fonction de freinage est désactivée et un avertissement est émis. Le variateur de fréquence continue de fonctionner, mais sans la fonction de freinage. Mettre le variateur de fréquence hors tension et remplacer la résistance de freinage (voir le paramétre 2-15 Brake Check).

##### AVERTISSEMENT/ALARME 26, Limite puissance résistance freinage

La puissance transmise à la résistance de freinage est calculée comme une valeur moyenne portant sur les 120 dernières secondes de fonctionnement. Le calcul s'appuie sur la tension de circuit intermédiaire et sur la valeur de la résistance de freinage définie au paramétre 2-16 AC brake Max. Current. L'avertissement est actif lorsque la puissance de freinage dégagée est supérieure à 90 % de la puissance de la résistance de freinage. Si [2] Alarme est sélectionné au paramétre 2-13 Brake Power Monitoring, le variateur de

La température maximum du radiateur a été dépassée. L'erreur de température ne se réinitialise pas tant que la température ne tombe pas en dessous d'une température de radiateur définie. Le déclenchement et les points de réinitialisation reposent sur la puissance du variateur de fréquence.

##### Dépannage

Vérifier les conditions suivantes :

- la température ambiante est trop élevée ;

- le câble du moteur est trop long,

- le dégagement pour la circulation d'air au-dessus et en dessous du variateur de fréquence est incorrect ;

- le débit d'air autour du variateur de fréquence est entravé ;

- le ventilateur du radiateur est endommagé ;

- le radiateur est sale.

Cette alarme repose sur la température mesurée par le capteur du radiateur, monté à l'intérieur des modules IGBT.

##### Dépannage

- Contrôler la résistance des ventilateurs.

- Contrôler les fusibles à faible charge.

- Vérifier le capteur thermique IGBT.

##### ALARME 30, Phase U moteur absente

La phase U moteur entre le variateur de fréquence et le moteur est absente.

##### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la phase U moteur.

<span id="page-50"></span>

##### ALARME 31, Phase V moteur absente

La phase V moteur entre le variateur de fréquence et le moteur est absente.

##### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la phase V moteur.

##### ALARME 32, Phase W moteur absente

La phase W moteur entre le variateur de fréquence et le moteur est absente.

##### Dépannage

- Mettre le variateur de fréquence hors tension et vérifier la phase W moteur.

##### ALARME 33, Erreur charge

Trop de pointes de puissance se sont produites dans une courte période. Laisser l'unité refroidir jusqu'à la température de fonctionnement.

##### AVERTISSEMENT/ALARME 34, Défaut communication bus

Le bus de terrain sur la carte d'option de communication ne fonctionne pas.

##### AVERTISSEMENT/ALARME 36, Défaut secteur

Cet avertissement/alarme n'est actif que si la tension d'alimentation du variateur de fréquence est perdue et si le paramétre 14-10 Mains Failure N'est PAS réglé sur [0] Pas de fonction.

##### Dépannage

- Vérifier les fusibles vers le variateur de fréquence et de l'alimentation électrique vers l'unité.

##### ALARME 38, Erreur interne

Lorsqu'une erreur interne se produit, un numéro de code défini dans le Tableau 7.4 s'affiche.

##### Dépannage

- Mettre hors tension puis sous tension.

- Vérifier que l'option est correctement installée.

- Rechercher d'éventuels câbles desserrés ou manquants.

Contacter le fournisseur Danfoss ou le service technique de Danfoss, si nécessaire. Noter le numéro de code pour faciliter le dépannage ultérieur.

|**Numéro**|**Texte**|
|---|---|
|0|Impossible d'initialiser le port série. Contacter le<br>fournisseur Danfoss ou le service technique<br>Danfoss.|
|256–258|Données EEPROM de puissance incorrectes ou<br>obsolètes.|
|512|Les données EEPROM de la carte de commande<br>sont incorrectes ou obsolètes.|
|513|Temporisation de communication lecture données<br>EEPROM.|
|514|Temporisation de communication lecture données<br>EEPROM.|

|**Numéro**<br>515|**Texte**<br>Le contrôle orienté application ne peut pas<br>reconnaître les données EEPROM.|
|---|---|
|516|Impossible d'écrire sur l'EEPROM en raison d'un<br>ordre d'écriture en cours.|
|517|Ordre d'écriture sous temporisation.|
|518|Erreur d'EEPROM.|
|519|Données de code à barres manquantes ou non<br>valides dans l'EEPROM.|
|783|Valeur du paramètre hors limites min./max.|
|1024–1279|Échec de l'envoi du télégramme CAN.|
|1281|Temporisation clignotante du processeur de signal<br>numérique.|
|1282|Incompatibilité de version du logiciel de micro<br>puissance.|
|1283|Incompatibilité de version des données EEPROM<br>de puissance.|
|1284|Impossible de lire la version logicielle du<br>processeur de signal numérique.|
|1299|Logiciel option A trop ancien.|
|1300|Logiciel option B trop ancien.|
|1301|Logiciel option C0 trop ancien.|
|1302|Logiciel option C1 trop ancien.|
|1315|Logiciel option A non pris en charge (non<br>autorisé).|
|1316|Logiciel option B non pris en charge (non<br>autorisé).|
|1317|Logiciel option C0 non pris en charge (non<br>autorisé).|
|1318|Logiciel option C1 non pris en charge (non<br>autorisé).|
|1379|Pas de réponse de l'option A lors du calcul de la<br>version plateforme.|
|1380|Pas de réponse de l'option B lors du calcul de la<br>version plateforme.|
|1381|Pas de réponse de l'option C0 lors du calcul de la<br>version plateforme.|
|1382|Pas de réponse de l'option C1 lors du calcul de la<br>version plateforme.|
|1536|Enregistrement d'une exception dans le contrôle<br>orienté application. Inscription d'informations de<br>débogage dans le LCP.|
|1792|Chien de garde DSP actif. Débogage des données<br>partie puissance, transfert incorrect des données<br>de contrôle orienté moteur.|
|2049|Redémarrage des données de puissance.|
|2064–2072|H081x : l'option de l'emplacement x a redémarré.|
|2080–2088|<br>H082x : l'option de l'emplacement x a émis une<br>demande d'attente de mise sous tension.|
|2096–2104|H983x : l'option de l'emplacement x a émis une|
||demande d'attente légale de mise sous tension.|
|2304|Impossible de lire des données de l'EEPROM de<br>puissance.|
|2305<br>2314|Absence version logicielle unité alim.<br>Absence de données de l'unité alim.|

<span id="page-51"></span>

|**Numéro**|**Texte**|
|---|---|
|2315|Absence version logicielle unité alim.|
|2316|Absence Io_statepage (page d'état E/S) de l'unité<br>alim.|
|2324|La configuration de la carte de puissance est<br>déterminée comme étant incorrecte à la mise sous<br>tension.|
|2325|Une carte de puissance a cessé de communiquer<br>lors de l'application de l'alimentation principale.|
|2326|La configuration de la carte de puissance est<br>déterminée comme étant incorrecte après le délai<br>d'enregistrement des cartes de puissance.|
|2327|Le nombre d'emplacements de cartes de puissance<br>enregistrés comme présents est trop élevé.|
|2330|Les informations de puissance entre les cartes ne<br>sont pas cohérentes|
|2561|Aucune communication de DSP vers ATACD.|
|2562|Aucune communication de ATACD vers DSP (état<br>en cours de fonctionnement).|
|2816|Dépassement de pile du module de carte de<br>commande.|
|2817|Tâches lentes du programmateur.|
|2818|Tâches rapides.|
|2819|Fil paramètre.|
|2820|Dépassement de pile LCP.|
|2821|Dépassement port série.|
|2822|Dépassement port USB.|
|2836|cfListMempool trop petit.|
|3072–5122|Valeur de paramètre hors limites.|
|5123|Option A : matériel incompatible avec celui de la<br>carte de commande|
|5124|Option B : matériel incompatible avec celui de la<br>carte de commande|
|5125|Option C0 : matériel incompatible avec celui de la<br>carte de commande|
|5126|Option C1 : matériel incompatible avec celui de la<br>carte de commande|
|5376–6231|Mémoire insuff.|

**Tableau 7.4 Numéros de code des erreurs internes**

### ALARME 39, Capteur du radiateur

Pas de retour du capteur de température du radiateur.

Le signal du capteur thermique IGBT n'est pas disponible sur la carte de puissance. Le problème peut provenir de la carte de puissance, de la carte de commande de gâchette ou du câble plat entre la carte de puissance et la carte de commande de gâchette.

### AVERTISSEMENT 40, Surcharge borne sortie digitale 27

Vérifier la charge connectée à la borne 27 ou supprimer le raccordement en court-circuit. Vérifier le paramétre 5-00 Digital I/O Mode et le paramétre 5-01 Terminal 27 Mode.

### AVERTISSEMENT 41, Surcharge borne sortie digitale 29

Vérifier la charge connectée à la borne 29 ou supprimer le raccordement en court-circuit. Vérifier le paramétre 5-00 Digital I/O Mode et le paramétre 5-02 Terminal 29 Mode.

**AVERTISSEMENT 42, Surcharge sortie digitale sur X30/6 ou Surcharge sortie digitale sur X30/7** Pour X30/6, vérifier la charge connectée à X30/6 ou supprimer le raccordement en court-circuit. Contrôler le paramétre 5-32 Term X30/6 Digi Out (MCB 101).

Pour X30/7, vérifier la charge connectée à X30/7 ou supprimer le raccordement en court-circuit. Contrôler le paramétre 5-33 Term X30/7 Digi Out (MCB 101).

### ALARME 46, Alim. carte puissance

Alimentation de la carte de puissance hors plage.

Il existe 3 alimentations fournies par l'alimentation du mode de commutation (SMPS) de la carte de puissance : 24 V, 5 V et ±18 V. Lorsque l'alimentation correspond à 24 V CC via l'option VLT<sup>®</sup> 24V DC Supply MCB 107, seules les alimentations 24 V et 5 V sont contrôlées. Lorsqu'elles sont alimentées par une tension secteur triphasée, les 3 alimentations sont surveillées.

### AVERTISSEMENT 47, Alim. 24 V bas

L'alimentation 24 V CC est mesurée sur la carte de commande. L'alimentation de secours 24 V CC peut être surchargée, autrement contacter le fournisseur Danfoss local.

### AVERTISSEMENT 48, Alim. 1,8 V bas

L'alimentation 1,8 V CC utilisée sur la carte de commande se situe en dehors des limites admissibles. L'alimentation est mesurée sur la carte de commande. Rechercher une éventuelle carte de commande défectueuse. Si une carte d'option est montée, rechercher une éventuelle condition de surtension.

### AVERTISSEMENT 49, Vitesse limite

Si la vitesse n'est pas dans la plage spécifiée aux paramétre 4-11 Motor Speed Low Limit [RPM] et paramétre 4-13 Motor Speed High Limit [RPM], le variateur de fréquence indique un avertissement. Si la vitesse est inférieure à la limite spécifiée au paramétre 1-86 Trip Speed Low [RPM] (sauf lors du démarrage ou de l'arrêt), le variateur de fréquence se déclenche.

### ALARME 50, AMA calibrage échoué

Contacter le fournisseur Danfoss ou le service technique Danfoss.

### ALARME 51, AMA U et Inom

Les réglages de la tension, du courant et de la puissance du moteur sont erronés. Vérifier les réglages des paramètres 1-20 à 1-25.

### ALARME 52, AMA I nom. bas

Le courant moteur est trop bas. Vérifier les réglages.

### ALARME 53, AMA moteur trop gros

Le moteur est trop gros pour réaliser l'AMA.

<span id="page-52"></span>

### ALARME 54, AMA moteur trop petit

Le moteur utilisé est trop petit pour réaliser l'AMA.

### ALARME 55, AMA hors gamme

Les valeurs des paramètres du moteur sont hors de la plage admissible. L'AMA ne fonctionne pas.

### ALARME 56, AMA interrompue par l'utilisateur

L'utilisateur a interrompu l'AMA.

### ALARME 57, AMA défaut interne

Essayer de redémarrer plusieurs fois l'AMA jusqu'à ce qu'elle s'exécute. Plusieurs lancements risquent de faire chauffer le moteur à un niveau qui élève les résistances Rs et Rr. Généralement, ce n'est pas critique.

### ALARME 58, AMA défaut interne

Contacter le fournisseur Danfoss.

### AVERTISSEMENT 59, Limite de courant

Le courant est supérieur à la valeur programmée au paramétre 4-18 Current Limit. Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées. Augmenter éventuellement la limite de courant. S'assurer que le système peut fonctionner de manière sûre à une limite supérieure.

### AVERTISSEMENT 60, Verrouillage ext.

Fonction de blocage externe activée. Pour reprendre le fonctionnement normal :

1. Appliquer 24 V CC à la borne programmée pour le verrouillage ext.

2. Réinitialiser le variateur de fréquence via

   - 2a la communication série ;

   - 2b les E/S digitales ;

   - 2c la touche [Reset].

### AVERTISSEMENT 62, Fréquence de sortie à la limite

### maximum

La fréquence de sortie est plus élevée que la valeur réglée au paramétre 4-19 Max Output Frequency.

### AVERTISSEMENT 64, Limite tension

La combinaison charge et vitesse exige une tension moteur supérieure à la tension du circuit intermédiaire CC réelle.

### AVERTISSEMENT/ALARME 65, Surtempérature carte de commande

La carte de commande a atteint sa température de déclenchement, à savoir 75 °C (167 °F).

### AVERTISSEMENT 66, Température radiateur basse

Le variateur de fréquence est trop froid pour fonctionner. Cet avertissement repose sur le capteur de température du module IGBT. Une faible quantité de courant peut être fournie au variateur de fréquence chaque fois que le moteur est arrêté en réglant le paramétre 2-00 DC Hold/ Preheat Current sur 5 % et le paramétre 1-80 Function at Stop.

### Dépannage

- Vérifier le capteur de température.

- Vérifier le fil du capteur entre l'IGBT et la carte de commande de gâchette.

### ALARME 67, La configuration du module d'option a

### changé

Une ou plusieurs options ont été ajoutées ou supprimées depuis la dernière mise hors tension. Vérifier que le changement de configuration est intentionnel et réinitialiser l'unité.

### ALARME 68, Arrêt sécurité actif

La fonction STO est activée.

### Dépannage

**•** Pour reprendre le fonctionnement normal, appliquer 24 V CC à la borne 37, puis envoyer un signal de réinitialisation (via le bus, une E/S digitale ou en appuyant sur [Reset]).

**ALARME 69, Température carte de puissance**

Le capteur de température de la carte de puissance est trop chaud ou trop froid.

### Dépannage

- Contrôler le fonctionnement des ventilateurs de porte.

- Vérifier que les filtres des ventilateurs de porte ne sont pas obstrués.

- S'assurer que la plaque presse-étoupe est correctement installée sur les variateurs de fréquence IP21/IP54 (NEMA 1/12).

**ALARME 70, Configuration FC illégale**

La carte de commande et la carte de puissance sont incompatibles.

### Dépannage

- Contacter le fournisseur avec le code de type de l'unité indiqué sur la plaque signalétique et les références des cartes pour vérifier la compatibilité.

**ALARME 71, Arrêt de sécurité PTC 1**

La fonction Safe Torque Off est activée à partir de la carte VLT<sup>®</sup> PTC Thermistor Card MCB 112 (moteur trop chaud). Le fonctionnement normal reprend lorsque le MCB 112 applique à nouveau 24 V CC à la borne 37 (lorsque la température du moteur atteint un niveau acceptable) et lorsque l'entrée digitale depuis le MCB 112 est désactivée. Après cela, un signal de reset doit être envoyé (via bus, E/S digitale ou en appuyant sur [Reset]).

**AVIS!**

### Avec l'activation du redémarrage automatique, le moteur peut démarrer à la suppression de la panne.

**ALARME 72, Panne dangereuse**

Safe Torque Off (STO) avec alarme verrouillée. Niveaux de signal inattendus sur le Safe Torque Off et l'entrée digitale depuis la VLT<sup>®</sup> PTC Thermistor Card MCB 112.

<span id="page-53"></span>

### AVERTISSEMENT 73, Arrêt de sécurité redémarrage auto

Safe Torque Off (STO). Avec l'activation du redémarrage automatique, le moteur peut démarrer à la suppression de la panne.

### AVERTISSEMENT 76, Configuration de l'unité d'alimentation

Le nombre requis d'unités d'alimentation ne correspond pas au nombre détecté d'unités d'alimentation actives. Lors du remplacement d'un module de taille F, cet avertissement se produit si les données spécifiques de puissance dans la carte de puissance du module ne correspondent pas au reste du variateur de fréquence. En cas de perte de connexion de la carte de puissance, l'unité déclenche aussi cet avertissement.

### Dépannage

- Confirmer que la pièce détachée et sa carte de puissance ont le bon numéro de code.

### ALARME 93, Pompe à sec

Une condition d'absence de débit dans le système alors que le variateur de fréquence fonctionne à haute vitesse peut indiquer une pompe à sec. Le Paramétre 22-26 Dry Pump Function est réglé pour émettre une alarme.

### Dépannage

- Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

### ALARME 94, Fin de courbe

La valeur du signal de retour est inférieure à la valeur de consigne. Cette condition peut indiquer une fuite dans le système. Le Paramétre 22-50 End of Curve Function est réglé pour émettre une alarme.

### Dépannage

- Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

### ALARME 95, Courroie cassée

- S'assurer que les câbles à 44 broches entre les cartes MDCIC et de puissance sont montés correctement.

### AVERTISSEMENT 77, Mode Puiss. rédt

Cet avertissement indique que le variateur de fréquence fonctionne en puissance réduite (c'est-à-dire à un niveau inférieur au nombre autorisé de sections d'onduleur). Cet avertissement est émis et reste actif lors du cycle de mise hors/sous tension du variateur de fréquence avec moins d'onduleurs.

**ALARME 79, Configuration partie puiss. illégale** Référence incorrecte ou absence de la carte de mise à l'échelle. De la même façon, le connecteur MK102 peut ne pas avoir été installé sur la carte de puissance.

### ALARME 80, Variateur initialisé à val. défaut

Les réglages de paramètres sont initialisés aux réglages par défaut après une réinitialisation manuelle.

### Dépannage

- Réinitialiser l'unité pour supprimer l'alarme.

### ALARME 81, CSIV corrompu

Erreurs de syntaxe dans le fichier CSIV (Valeurs d'initialisation spécifiques au client).

### ALARME 82, Err. par. CSIV

Échec CSIV pour lancer un paramètre.

### ALARME 85, Danger PB

Erreur PROFIBUS/PROFIsafe.

### ALARME 92, Abs. de débit

Une condition d'absence de débit a été détectée dans le système. Le Paramétre 22-23 No-Flow Function est réglé pour émettre une alarme.

### Dépannage

- Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

Le couple est inférieur au niveau de couple défini pour une absence de charge indiquant une courroie cassée. Le Paramétre 22-60 Broken Belt Function est réglé pour émettre une alarme.

### Dépannage

- Réparer le système et réinitialiser le variateur de fréquence après que la panne a été corrigée.

### ALARME 100, Erreur de limite de décolmatage

La fonction décolmatage a échoué pendant l'exécution. Vérifier l'absence d'obstructions dans le rotor de pompe.

### AVERTISSEMENT/ALARME 104, Panne ventil.

La surveillance du ventilateur contrôle que le ventilateur tourne à la mise sous tension du variateur de fréquence ou à chaque fois que le ventilateur de mélange est activé. Si le ventilateur ne fonctionne pas, l'erreur est signalée. L'erreur du ventilateur de mélange peut être configurée sous la forme d'un avertissement ou d'un déclenchement d'alarme au par. paramétre 14-53 Fan Monitor.

### Dépannage

- Mettre le variateur de fréquence hors tension, puis sous tension afin de déterminer si l'avertissement/alarme revient.

### AVERTISSEMENT 250, Nouvelle pièce

Un composant du variateur de fréquence a été remplacé. Pour reprendre un fonctionnement normal, remettre le variateur de fréquence à zéro.

### AVERTISSEMENT 251, Nouv. code de type

La carte de puissance ou d'autres composants ont été remplacés et le code de type a été modifié.

### Dépannage

- Réinitialiser pour éliminer l'avertissement et reprendre le fonctionnement normal.

<span id="page-54"></span>

## 7.5 Dépannage

|**Symptôme**|**Cause possible**|**Test**|**Solution**|
|---|---|---|---|
||Défaut d'alimentation d'entrée|Voir leTableau 4.3.|Vérifier la source de l'alimentation d'entrée.|
||Fusibles manquants ou ouverts<br>ou disjoncteur déclenché.|Consulter la section de ce tableau sur les<br>fusibles ouverts et le disjoncteur déclenché<br>pour connaître les causes possibles.|i<br>Suivre les recommandations fournies.|
||LCP non alimenté|Vérifier que le câble du LCP est bien<br>raccordé et intact.|Remplacer le LCP ou le câble de connexion<br>défectueux.|
|Affichage<br>|Court-circuit de la tension de<br>commande (borne 12 ou 50) ou<br>au niveau des bornes de<br>commande|Vérifier l'alimentation de commande 24 V<br>des bornes 12/13 à 20-39 et 10 V pour les<br>bornes 50 à 55.|Câbler les bornes correctement.|
|obscur/inactif||–|Utiliser uniquement le LCP 101 (P/N<br>130B1124) ou le LCP 102 (P/N 130B1107).|
||Mauvais réglage du contraste|–|Appuyer sur [Status] et sur les flèches<br>[▲]/[▼] pour ajuster le contraste.|
||L'affichage (LCP) est défectueux|Faire un test en utilisant un LCP différent.|Remplacer le LCP ou le câble de connexion<br>défectueux.|
||Panne de l'alimentation de la<br>tension interne ou SMPS<br>défectueuse|–|Contacter le fournisseur.|
||Alimentation (SMPS) en<br>surcharge en raison d'un|Pour remédier à un problème lié au câblage<br>de commande, débrancher tous les câbles|Si l'affichage reste allumé, le problème<br>provient du câblage de commande.|
|Affichage<br>intermittent|câblage de commande incorrect<br>ou d'une panne dans le<br>variateur de fréquence|de commande en retirant les borniers.|Inspecter le câblage pour détecter des<br>courts-circuits ou des branchements<br>incorrects. Si l'affichage continue à<br>clignoter, suivre la procédure comme si<br>l'affichage était obscur.|
||Interrupteur secteur ouvert ou<br>raccordement du moteur<br>manquant|Vérifier si le moteur est raccordé et que la<br>connexion n'est pas interrompue (par un<br>interrupteur de service ou autre dispositif).|Raccorder le moteur et inspecter l'inter-<br>rupteur secteur.|
||Pas d'alimentation secteur avec<br>la carte d'option 24 V CC|Si l'affichage fonctionne mais sans sortie,<br>vérifier que l'alimentation secteur est bien<br>appliquée au variateur de fréquence.|Appliquer une tension secteur pour faire<br>fonctionner l'unité.|
||Arrêt LCP|Vérifier si la touche [Off] a été enfoncée.|Appuyer sur [Auto On] ou [Hand On] (selon<br>le mode d'exploitation) pour faire<br>fonctionner le moteur.|
|Moteur ne<br>fonctionnant|Signal de démarrage absent<br>(veille)|Vérifier que leparamétre 5-10 Terminal 18<br>Digital Inputest bien réglé pour la borne 18<br>(utiliser le réglage par défaut).|Appliquer un signal de démarrage valide<br>pour démarrer le moteur.|
|pas|Signal de roue libre du moteur<br>actif (roue libre)|Vérifier que leparamétre 5-12 Terminal 27<br>Digital Inputest bien réglé pour la borne 27<br>(utiliser le réglage par défaut).|Appliquer 24 V à la borne 27 ou<br>programmer cette borne surInactif.|
||Source du signal de référence<br>erronée|Vérifier les points suivants :<br>**•** <sup>Signal de référence : référence locale,</sup><br>distante ou bus.<br>**•** <sup>Référence prédéfinie</sup><br>**•** <sup>Raccordement des bornes.</sup><br>**•** <sup>Mise à l'échelle des bornes.</sup><br>**•** <sup>Disponibilité du signal de référence</sup>|Programmer les réglages corrects. Contrôler<br>leparamétre 3-13 Reference Site. Régler la<br>référence prédéfinie active dans legroupe<br>de paramètres 3-1* Consignes.|

<span id="page-55"></span>

|**Symptôme**|**Cause possible**<br>|**Test**<br>i|**Solution**<br>|
|---|---|---|---|
||Limite de rotation du moteur|Vérifier que leparamétre 4-10 Motor Speed<br>Directionest correctement programmé.|Programmer les réglages corrects.|
|Moteur<br>tournant dans<br>le mauvais<br>|Signal d'inversion actif|Vérifier si un ordre d'inversion est<br>programmé pour la borne augroupe de<br>paramètres 5-1* Entrées digitales.|Désactiver le signal d'inversion.|
|sens|Connexion des phases moteur<br>incorrecte|–|Voir lechapitre 5.5 Contrôle de la rotation<br>du moteur.|
|Moteur|Les limites de fréquence sont<br>mal réglées.|Vérifier les limites de sortie aux<br>paramétre 4-13 Motor Speed High Limit<br>[RPM],paramétre 4-14 Motor Speed High<br>Limit [Hz]etparamétre 4-19 Max Output<br>Freuenc|Programmer les bonnes limites.|
|n'atteignant<br>pas la vitesse<br>maximale|Le signal d'entrée de référence<br>est mal mis à l'échelle.|qy.<br>Vérifier la mise à l'échelle du signal d'entrée<br>de référence dans legroupe de paramètres<br>6-0* Mode E/S ana.et legroupe de<br>paramètres 3-1* Consignes.Vérifier les<br>limites de référence dans legroupe de<br>paramètres 3-0* Limites de réf.|Programmer les réglages corrects.|
|Vitesse du<br>moteur<br>instable|Réglages des paramètres<br>éventuellement incorrects|<br>Vérifier les réglages de tous les paramètres<br>du moteur, y compris tous les réglages de<br>compensation du moteur. Pour le fonction-<br>nement en boucle fermée, contrôler les<br>réglages PID.|Vérifier les réglages dugroupe de<br>paramètres 1-6-* Proc.dépend. charge. Pour<br>le fonctionnement en boucle fermée,<br>contrôler les réglages dugroupe de<br>paramètres 20-0* Retour.|
|Le moteur<br>tourne de<br>façon<br>irrégulière|Surmagnétisation possible|Rechercher les réglages incorrects du<br>moteur dans tous les paramètres du<br>moteur.|Vérifier les réglages du moteur dans les<br>groupes de paramètres 1-2* Données moteur,<br>1-3* Données av. moteuret1-5* Proc.indép.<br>charge.|
|Le moteur ne<br>freine pas|Éventuels réglages incorrects au<br>niveau des paramètres de<br>freinage Rampes de décélé-<br>ration possiblement trop<br>courtes.|Vérifier les paramètres de freinage. Vérifier<br>les réglages du temps de rampe.|Vérifier lesgroupes de paramètres 2-0*<br>Frein-CCet3-0* Limites de réf.|
||Court-circuit phase à phase|Court-circuit entre phases du moteur ou du<br>panneau. Rechercher de possibles courts-<br>circuits sur les phases du moteur et du<br>panneau.|Éliminer les courts-circuits détectés.|
|Fusibles<br>d'alimentation<br>ouverts ou<br>déclen-<br>chement du<br>disjoncteur|Surcharge moteur|Le moteur est en surcharge pour l'appli-<br>cation.|Effectuer un test de démarrage et vérifier<br>que le courant du moteur figure dans les<br>spécifications. Si le courant du moteur<br>dépasse le courant de pleine charge de la<br>plaque signalétique, le moteur ne peut<br>fonctionner qu'avec une charge réduite.<br>Examiner les spécifications pour l'appli-<br>cation.|
||Connexions desserrées|Procéder à une vérification avant le<br>démarrage pour rechercher les éventuelles<br>connexions desserrées.|Serrer les connexions desserrées.|
|Déséquilibre<br>du courant|Problème lié à l'alimentation<br>secteur (voir la description de<br>l'alarme 4, Perte de phase<br>secteur).|<br>Décaler les fils de l'alimentation d'entrée<br>d'une position sur le variateur de<br>fréquence : A sur B, B sur C, C sur A.|Si le déséquilibre de la colonne suit le fil, il<br>s'agit d'un problème de puissance.<br>Contrôler l'alimentation secteur.|
|secteur<br>supérieur à<br>3 %|Problème lié au variateur de<br>fréquence|Décaler les fils de l'alimentation d'entrée<br>d'une position sur le variateur de<br>fréquence : A sur B, B sur C, C sur A.|Si le déséquilibre de colonne reste sur la<br>même borne d'entrée, il s'agit d'un<br>problème dans l'unité. Contacter le<br>fournisseur.|

<span id="page-56"></span>

|**Symptôme**|**Cause possible**|**Test**|**Solution**|
|---|---|---|---|
|Déséquilibre<br>du courant du<br>|Problème avec le moteur ou le<br>câblage du moteur|Décaler les câbles du moteur de sortie<br>d'une position : U sur V, V sur W, W sur U.|Si le déséquilibre de la colonne suit le fil,<br>le problème se trouve dans le moteur ou<br>le câblage du moteur. Vérifier le moteur et<br>le câblage du moteur.|
|moteur<br>supérieur à<br>3 %|Problème lié au variateur de<br>fréquence|Décaler les câbles du moteur de sortie<br>d'une position : U sur V, V sur W, W sur U.|Si le déséquilibre de colonne reste sur la<br>même borne de sortie, il s'agit d'un<br>problème dans le variateur de fréquence.<br>Contacter le fournisseur Danfoss.|
|Problèmes<br>d'accélération<br>du variateur<br>de fréquence|Les données du moteur n'ont<br>pas été correctement saisies.|Si des avertissements ou des alarmes se<br>produisent, voir lechapitre 7.4 Liste des<br>avertissements et alarmes.<br>Vérifier que les données du moteur ont été<br>correctement saisies.|Augmenter le temps de rampe d'accélé-<br>ration auparamétre 3-41 Ramp 1 Ramp Up<br>Time. Augmenter la limite de courant au<br>paramétre 4-18 Current Limit. Augmenter la<br>limite de couple auparamétre 4-16 Torque<br>Limit Motor Mode.|
|Problèmes de<br>décélération<br>du variateur<br>de fréquence|Les données du moteur n'ont<br>pas été correctement saisies|Si des avertissements ou des alarmes se<br>produisent, voir lechapitre 7.4 Liste des<br>avertissements et alarmes.<br>Vérifier que les données du moteur ont été<br>correctement saisies.|Augmenter le temps de rampe de décélé-<br>ration auparamétre 3-42 Ramp 1 Ramp<br>Down Time. Activer le contrôle de<br>surtension auparamétre 2-17 Over-voltage<br>Control.|
||Résonances|Fréquences critiques de bipasse à l'aide des<br>paramètres dugroupe 4-6* Bipasse vit.|Vérifier si le bruit et/ou la vibration ont été<br>réduits à une limite acceptable.|
|||Désactiver la surmodulation au||
|Bruit||paramétre 14-03 Overmodulation.||
|acoustique ou||Modifier le type de modulation et la||
|vibration||fréquence dans legroupe de paramètres<br>14-0* Commut. onduleur.||
|||Augmenter l'atténuation des résonances au<br>paramétre 1-64 Resonance Damping.||

**Tableau 7.5 Dépannage**

<span id="page-57"></span>
