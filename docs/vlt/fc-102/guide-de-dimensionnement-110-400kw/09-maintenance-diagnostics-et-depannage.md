# 9 Maintenance, diagnostics et dépannage

Ce chapitre comprend :

- les directives de maintenance et de service.

- les messages d'état.

- les avertissements et alarmes.

   - 9.2 Panneau d’accès au dissipateur de chaleur

   - 9.2.1 Retrait du panneau d’accès au dissipateur de chaleur

- le dépannage de base.

## 9.1 Maintenance et service

Dans des conditions de fonctionnement normal et avec des profils de charge normaux, le variateur ne nécessite aucune maintenance tout au long de sa durée de vie. Pour éviter pannes, dangers et dommages, examiner le variateur à intervalles réguliers en fonction des conditions d’exploitation. Remplacer les pièces usées ou endommagées par des pièces de rechange d’origine ou standard. Pour le [service et l’assistance, consulter www.danfoss.com/en/](http://www.danfoss.com/en/contact-us/contacts-list/?filter=type%3Adanfoss-sales-service-center%2Csegments%3ADDS) [contact-us/contacts-list/?filter=type%3Adanfoss-sales-service-](http://www.danfoss.com/en/contact-us/contacts-list/?filter=type%3Adanfoss-sales-service-center%2Csegments%3ADDS) [center%2Csegments%3ADDS.](http://www.danfoss.com/en/contact-us/contacts-list/?filter=type%3Adanfoss-sales-service-center%2Csegments%3ADDS)

**AVERTISSEMENT**

#### DÉMARRAGE IMPRÉVU

**Lorsque le variateur est connecté au secteur CA, à l’alimentation CC ou est en répartition de la charge, le moteur peut démarrer à tout moment. Un démarrage imprévu pendant la programmation, une opération d’entretien ou de réparation peut entraîner la mort, des blessures graves ou des dégâts matériels. Le moteur peut être démarré par un commutateur externe, un ordre du bus de terrain, un signal de référence d’entrée à partir du LCP ou du LOP, par commande à distance à l’aide du Logiciel de programmation MCT 10 ou suite à la suppression d’une condition de panne.**

**Pour éviter un démarrage imprévu du moteur :**

- **Activer la touche [Off/Reset] sur le LCP avant de programmer les paramètres.**

Le variateur peut être commandé avec un panneau d’accès en option à l’arrière de l’unité. Ce panneau permet d’atteindre le dissipateur de chaleur et de le nettoyer de toute accumulation de poussière.

![](_img/p0088-19.png){width=252px}

![](_img/p0088-20.png){width=8px}

**Illustration 9.1 Panneau d’accès au dissipateur de chaleur**

**AVIS!**

- **Déconnecter le variateur du secteur.**

#### DOMMAGES DU DISSIPATEUR DE CHALEUR

- **Câbler et assembler entièrement le variateur, le moteur et tous les équipements entraînés avant de connecter le variateur au secteur CA, à l’alimentation CC ou en répartition de la charge.**

**L’utilisation de fixations plus longues que celles fournies à l’origine avec le panneau du dissipateur de chaleur risque d’endommager les ailettes de refroidissement du dissipateur de chaleur.**

1. Mettre le variateur hors tension et attendre 20 minutes que les condensateurs soient complètement déchargés. Se reporter au chapitre 2 Sécurité.

2. Placer le variateur afin que l’arrière du variateur soit accessible.

3. Retirer les vis (3 mm [0,12 po] à tête hexagonale interne) raccordant le panneau d’accès à l’arrière du boîtier. Il y a 5 ou 9 vis selon la taille du variateur.

<span id="page-89"></span>

4. Inspecter le dissipateur de chaleur à la recherche de dommages ou de toute accumulation de poussières.

5. Éliminer les poussières ou les débris à l’aide d’un aspirateur.

6. Réinstaller le panneau et le fixer à l’arrière du boîtier à l’aide des vis précédemment retirées. Serrer les fixations conformément au chapitre 10.8 Couples de serrage des fixations.

## 9.3 Messages d’état

Lorsque le variateur est en mode État, les messages d’état apparaissent automatiquement sur la ligne la plus basse de l’écran du LCP. Se reporter à l'Illustration 9.2. Les messages d’état sont définis dans les tableaux suivants : Tableau 9.1Tableau 9.3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Hand</td><td>Les touches de navigation sur le LCP peuvent servir à commander le variateur. Les ordres d’arrêt, les réinitialisations, l’inversion, le freinage par injection de courant continu et d’autres signaux appliqués aux bornes de commande peuvent annuler la commande locale.</td></tr>
</table>
</div>

**Tableau 9.1 Mode d’exploitation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A distance</td><td>La référence de vitesse est fournie par :<br><strong>•</strong> <sup>des signaux externes.</sup><br><strong>•</strong> <sup>la communication série.</sup><br><strong>•</strong> <sup>des références prédéﬁnies internes.</sup></td></tr>
<tr><td>Local</td><td>Le variateur utilise les valeurs de référence du LCP.</td></tr>
</table>
</div>

**Tableau 9.2 Type référence**

![](_img/p0089-12.png){width=198px}

|||799RPM                     7.83A                              36.4kW<br>Auto<br>Manuel<br>Inactif<br>1|A distance<br>Local|2|0.000<br>53.2%|Rampe<br>Arret<br>Marche<br>Marche ra...<br>.<br>.<br>.<br>Stand by|3|( )|130BB03|Frein CA<br>Fin AMA OK<br>AMA prêt<br>AMA active<br>Freinage|paramétre 2-10 Brake Function . Le freinage CA<br>Frein CA a été sélectionné au<br>surmagnétise le moteur pour obtenir une<br>décélération contrôlée.<br>L’adaptation automatique au moteur (AMA) a<br>été menée avec succès.<br>L’AMA est prête à commencer. Pour<br>commencer, appuyer sur [Hand On].<br>Le processus d’AMA est en cours.<br>Le hacheur de freinage est en fonctionnement.<br>La résistance de freinage absorbe l’énergie<br>génératrice.||
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|1|Origine de l’ordre de marche/arrêt. Se reporter au<br>Tableau 9.1 .|||||||||Freinage max.|Le hacheur de freinage est en fonctionnement.<br>La limite de puissance pour la résistance de||
|2|Origine de la commande de vitesse. Se reporter au<br>Tableau 9.2 .||||||||||freinage déﬁnie au paramétre 2-12 Brake Power<br>Limit (kW) est atteinte.||
|3|Indique l’état du variateur. Se reporter au Tableau 9.3 .|||||||||Roue libre|**•** [2] Lâchage a été sélectionné comme|fonction d’une entrée digitale ( groupe de|
|**Illustration 9.2 Écran d’état**|||||||||||**•** Roue libre activée via la communication|paramètres 5-1* Entrées digitales ). La borne<br>correspondante n’est pas raccordée.<br>série.|

**AVIS!**

|Décélération|[1] Décélération ctrlée a été sélectionné au|
|---|---|

**En mode auto/distant, le variateur nécessite des ordres externes pour réaliser les fonctions.**

|ctrlée|paramétre 14-10 Mains Failure .|**•**|La tension secteur est inférieure à la<br>valeur réglée au|
|---|---|---|---|

Les tableaux du Tableau 9.1 au Tableau 9.3 donnent la signification des messages d’état affichés.

||||||paramétre 14-11 Mains Voltage at<br>Mains Fault en cas de panne du|
|---|---|---|---|---|---|
|Oﬀ|Le variateur ne réagit à aucun signal de<br>commande jusqu’à ce que l’on appuie sur<br>[Auto On] ou [Hand On].|||**•**|secteur.<br>Le variateur fait décélérer le moteur<br>à l’aide d’une décélération contrôlée.|
|Auto|Les ordres de démarrage/arrêt sont envoyés<br>via les bornes de commande et/ou la<br>communication série.|Courant haut|Le courant de sortie du variateur de fréquence<br>est au-dessus de la limite réglée au<br>paramétre 4-51 Warning Current High .|||

<span id="page-90"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Courant bas</td><td>Le courant de sortie du variateur de fréquence est en dessous de la limite réglée au paramétre 4-52 Warning Speed Low.</td></tr>
<tr><td>Maintien CC</td><td>Maintien CC est sélectionné au<br>paramétre 1-80 Function at Stop et un ordre d’arrêt est actif. Le moteur est maintenu par un courant CC réglé au paramétre 2-00 DC Hold Current.</td></tr>
<tr><td>Arrêt inj.CC</td><td>Le moteur est maintenu par un courant CC (paramétre 2-01 DC Brake Current) pendant un temps spéciﬁé (paramétre 2-02 DC Braking Time).<br><strong>•</strong> <sup>Le freinage CC est activé au</sup><br>paramétre 2-03 DC Brake Cut In Speed [RPM] et un ordre d’arrêt est actif.<br><strong>•</strong> <sup>Frein NF-CC est sélectionné comme</sup> fonction pour une entrée digitale (groupe de paramètres 5-1* Entrées digitales). La borne correspondante n’est pas active.<br><strong>•</strong> <sup>Le frein CC est activé via la communication</sup> série.</td></tr>
<tr><td>Sign.retour ht</td><td>La somme de tous les signaux de retour actifs est supérieure à la limite des signaux de retour déﬁnie au paramétre 4-57 Warning Feedback High.</td></tr>
<tr><td>Sign.retour bs</td><td>La somme de tous les signaux de retour actifs est inférieure à la limite des signaux de retour déﬁnie au paramétre 4-56 Warning Feedback Low.</td></tr>
<tr><td>Gel sortie</td><td>La référence distante qui maintient la vitesse actuelle est active.<br><strong>•</strong> <sup>[20] Gel sortie a été sélectionné comme</sup> fonction d’une entrée digitale (groupe de paramètres 5-1* Entrées digitales). La borne correspondante est active. La commande de vitesse n’est possible que via les fonctions de borne Accélération et Décélé-ration.<br><strong>•</strong> <sup>La rampe de maintien est activée via la</sup> communication série.</td></tr>
<tr><td>Demande gel sortie</td><td>Un ordre de gel sortie a été donné, mais le moteur reste arrêté jusqu’à la réception d’un signal d’autorisation de marche.</td></tr>
<tr><td>Réf. Gel</td><td>[19] Gel référence a été choisi comme fonction pour une entrée digitale (groupe de paramètres 5-1* Entrées digitales). La borne correspondante est active. Le variateur enregistre la référence eﬀective. Le changement de référence n’est possible que via les fonctions de borne Accélération et Décélération.</td></tr>
<tr><td>Demande de jogging</td><td>Un ordre de jogging a été donné, mais le moteur reste arrêté jusqu’à la réception d’un signal d’autorisation de marche via une entrée digitale.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Jogging</td><td>Le moteur fonctionne selon la programmation du paramétre 3-19 Jog Speed [RPM].<br><strong>•</strong> <sup>[14] Jogging a été sélectionné comme</sup> fonction pour une entrée digitale (groupe de paramètres 5-1* Entrées digitales). La borne correspondante (p. ex. borne 29) est active.<br><strong>•</strong> <sup>La fonction Jogging est activée via la</sup> communication série.<br><strong>•</strong> <sup>La fonction Jogging a été sélectionnée en</sup> tant que réaction pour une fonction de surveillance (p. ex. Pas de signal). La fonction de surveillance est active.</td></tr>
<tr><td>Test moteur</td><td>Au paramétre 1-80 Function at Stop, la fonction [2] Test moteur a été sélectionnée. Un ordre d’arrêt est actif. Pour s’assurer qu’un moteur est connecté au variateur, un courant de test permanent est appliqué au moteur.</td></tr>
<tr><td>Ctrl surtens.</td><td>Le contrôle de surtension est activé au paramétre 2-17 Over-voltage Control, [2] Activé. Le moteur raccordé fournit une énergie génératrice au variateur. Le contrôle de surtension ajuste le rapport V/Hz pour faire tourner le moteur en mode contrôlé et pour empêcher le variateur de s’arrêter.</td></tr>
<tr><td>Unité hors tension</td><td>(Uniquement pour les variateurs avec alimen-tation externe 24 V CC installée). L’alimentation secteur du variateur est coupée, mais la carte de commande est alimentée par l’alimentation externe 24 V CC.</td></tr>
<tr><td>Mode protect.</td><td>Le mode de protection est actif. L’unité a détecté un état critique (surcourant ou surtension).<br><strong>•</strong> <sup>Pour éviter un déclenchement, la</sup> fréquence de commutation est réduite à<br>1 500 kHz si le paramétre 14-55 Output Filter est réglé sur [2] Filtre sinus ﬁxe. Sinon, la fréquence de commutation est réduite à 1 000 Hz.<br><strong>•</strong> <sup>Si cela est possible, le mode de protection</sup> se termine après environ 10 s.<br><strong>•</strong> <sup>Le mode de protection peut être restreint</sup> au paramétre 14-26 Trip Delay at Inverter Fault.</td></tr>
<tr><td>Arrêt rapide</td><td>Le moteur décélère en utilisant le<br>paramétre 3-81 Quick Stop Ramp Time.<br><strong>•</strong> <sup>[4] Arrêt rapide NF a été choisi comme</sup> fonction d’une entrée digitale (groupe de paramètres 5-1* Entrée digitales). La borne correspondante n’est pas active.<br><strong>•</strong> <sup>La fonction d’arrêt rapide a été activée via</sup> la communication série.</td></tr>
</table>
</div>

<span id="page-91"></span>

|Marche rampe|Le moteur accélère/décélère à l’aide de la|Alarme|Une alarme s’est produite et le moteur est|
|---|---|---|---|
||rampe d’accélération/décélération active. La<br>référence, une valeur limite ou un arrêt n’a pas<br>encore été atteint.||arrêté. Une fois que la cause de l’alarme est<br>éliminée, réinitialiser le variateur de l’une des<br>manières suivantes :|
|Réf. haute|La somme de toutes les références actives est<br>supérieure à la limite de référence définie au<br>paramétre 4-55 Warning Reference High.||**•** <sup>en appuyant sur [Reset].</sup><br>**•** <sup>à distance par les bornes de commande.</sup><br>|
|Réf. basse|La somme de toutes les références actives est<br>inférieure à la limite de référence définie au<br>paramétre 4-54 Warning Reference Low.||**•** <sup>via la communication série.</sup><br>En appuyant sur la touche [Reset] ou à<br>distance via les bornes de commande ou via|
|F.sur réf|Le variateur fonctionne dans la plage de||la communication série.|
||référence. La valeur du signal de retour<br>correspond à la valeur de consigne.|Alarme verr.|Une alarme s’est produite et le moteur est<br>arrêté. Une fois que la cause de l’alarme est|
|Demande de fct|Un ordre de démarrage a été donné, mais le<br>moteur est arrêté jusqu’à la réception d’un<br>signal d’autorisation de marche via une entrée<br>digitale.||éliminée, le variateur de fréquence doit être<br>éteint puis rallumé. Réinitialiser le variateur<br>manuellement de l’une des manières<br>suivantes :|
|En fonction.|Le variateur entraîne le moteur.||**•** <sup>en appuyant sur [Reset].</sup>|
|Mode veille|La fonction d’économie d’énergie est activée.<br>Cela signifie que le moteur est arrêté, mais<br>qu’il redémarrera automatiquement lorsque||**•** <sup>à distance par les bornes de commande.</sup><br>**•** <sup>via la communication série.</sup>|
||nécessaire.||**’**|
|Vit. haute|La vitesse du moteur est supérieure à la valeur<br>|**Tableau 9.3 État dexploitation**||
||réglée auparamétre 4-53 Warning Speed High.||’  ’|
|Vit. basse|<br>La vitesse du moteur est inférieure à la valeur<br>réglée auparamétre 4-52 Warning Speed Low.|9.4 Types d<br>Le logiciel du v|avertissement et dalarme<br>ariateur émet des avertissements et des|
|En attente|En mode Auto On, le variateur démarre le<br>moteur avec un signal de démarrage via une<br>entrée digitale ou la communication série.|<br>alarmes pour p<br>numéro d’avert   fi|<br>ermettre de diagnostiquer les problèmes. Le<br>issement ou d’alarme s’affiche sur le LCP.|
|Retard démar.|Auparamétre 1-71 Start Delay, une tempori-<br>sation pour le démarrage est définie. Un ordre<br>de démarrage est activé et le moteur démarre<br>une fois que la temporisation de démarrage<br>expire.|**Avertissement**<br>Un avertisseme<br>condition de fo<br>alarme. Un aver<br>anormale est su|nt indique que le variateur connaît une<br>nctionnement anormale qui génère une<br>tissement s’arrête lorsque la condition<br>pprimée ou résolue.|
|Démar. av./ar.|[12] Marche sens hor.et[13] Marche sens<br>antihor.ont été sélectionnés comme fonctions<br>de deux entrées digitales différentes (groupe<br>de paramètres 5-1* Entrées digitales). Le moteur<br>démarre en avant ou en arrière selon la borne<br>correspondante qui est activée.|<br>**Alarme**<br>Une alarme sig<br>particulière imm<br>un arrêt ou une<br>après une alarm|<br>nale une erreur qui nécessite une attention<br>édiatement. La panne déclenche toujours<br>alarme verrouillée. Réinitialiser le variateur<br>e.|
|Arrêt|<br>Le variateur a reçu un ordre d’arrêt de l’un des<br>éléments suivants :|Réinitialiser le v<br>**•**<br>appuy  f|ariateur de l’une des 4 manières suivantes :<br>er sur [Reset]/[Off/Reset].|
||**•** <sup>LCP,</sup><br>**•** <sup>entrée digitale,</sup>|**•**<br>ordre<br>**•**<br>ordre|de réinitialisation via une entrée digitale.<br>de réinitialisation via la communication|
||**•** <sup>communication série.</sup>|série.||
|||**•**<br>reset|automatique.|

**9 9**

##### Alarme

En cas de déclenchement, le variateur cesse de fonctionner afin d’éviter tout endommagement du variateur et des autres équipements. Lors d’un déclenchement, le moteur s’arrête en roue libre. La logique du variateur continue à fonctionner et à surveiller l’état du variateur. Une fois que la cause de la panne est supprimée, le variateur peut être réinitialisé.

<span id="page-92"></span>

##### Alarme verrouillée

En cas d’ alarme verrouillée, le variateur cesse de fonctionner afin d’éviter tout endommagement du variateur et des autres équipements. Lors d’une alarme verrouillée, le moteur s’arrête en roue libre. La logique du variateur continue à fonctionner et à surveiller l’état du variateur. Le variateur lance une alarme verrouillée seulement lorsque des fautes graves susceptibles d’endommager le variateur ou d’autres équipements se produisent. Une fois les pannes réparées, lancer un cycle de puissance avant de réinitialiser le variateur.

##### Affichages d’avertissement et d’alarme

- Un avertissement s’affiche sur le LCP avec le numéro d’avertissement.

- Une alarme clignote avec le numéro d’alarme.

![](_img/p0092-08.png){width=303px}

**Illustration 9.3 Exemple d’alarme**

Outre le texte et le code d’alarme sur le LCP, 3 voyants d’état sont présents.

![](_img/p0092-11.png){width=311px}

||**Voyant d’avertissement**|**Voyant d’alarme**|
|---|---|---|
|Avertis-|Actif|Off|
|sement|||
|Alarme|Off|Allumé (clignotant)|
|Alarme|Actif|Allumé (clignotant)|
|verrouillée|||

**Illustration 9.4 Voyants d’état**

## 9.5 Liste des avertissements et alarmes

Ci-dessous, les informations concernant chaque avertissement et alarme définissent la condition de l'avertissement et alarme, indiquent la cause probable de la condition et décrivent une solution ou une procédure de dépannage.

##### AVERTISSEMENT 1, 10 V bas

La tension de la carte de commande est inférieure à 10 V à partir de la borne 50.

Réduire la charge de la borne 50, puisque l'alimentation 10 V est surchargée. Maximum 15 mA ou minimum 590 Ω.

Un court-circuit dans un potentiomètre connecté ou un câblage incorrect du potentiomètre peut être à l'origine de ce problème.

##### Dépannage

- Retirer le câble de la borne 50. Si l'avertissement s'efface, le problème vient du câblage. Si l'avertissement persiste, remplacer la carte de commande.

##### AVERTISSEMENT/ALARME 2, Déf.zéro signal

Cet avertissement ou cette alarme s'affichent uniquement s'ils ont été programmés au paramétre 6-01 Fonction/ Tempo60. Le signal sur l'une des entrées analogiques est inférieur à 50 % de la valeur minimale programmée pour cette entrée. Cette condition peut provenir d'un câblage rompu ou d'un dispositif défectueux qui envoie le signal.

##### Dépannage

- Vérifier les connexions de toutes les bornes secteur analogiques.

   - Bornes de la carte de commande 53 et 54 pour les signaux, borne 55 commune.

   - Bornes 11 et 12 du VLT<sup>®</sup> General Purpose I/O MCB 101 pour les signaux, borne 10 commune.

   - Bornes 1, 3 et 5 de l'option E/S analogique du VLT<sup>®</sup> MCB 109 pour les signaux, bornes 2, 4 et 6 communes.

- Vérifier que la programmation du variateur et les réglages du commutateur correspondent au type de signal analogique.

- Effectuer un test de signal des bornes d'entrée.

##### AVERTISSEMENT/ALARME 3, Pas de moteur

Aucun moteur n’a été connecté à la sortie du variateur. Cet avertissement ou cette alarme s’affiche uniquement s’il ou elle a été programmé(e) au paramétre 1-80 Fonction à l'arrêt.

##### Dépannage

- Vérifier la connexion entre le variateur et le moteur.

<span id="page-93"></span>

##### AVERTISSEMENT/ALARME 4, Perte phase s.

Une phase manque du côté de l’alimentation ou le déséquilibre de la tension secteur est trop élevé. Ce message apparaît aussi en cas de panne du redresseur d’entrée. Les options sont programmées au paramétre 14-12 Fonct.sur désiqui.réseau.

##### Dépannage

- Contrôler la tension et les courants d’alimentation vers le variateur.

##### AVERTISSEMENT 5, Tens.DC Bus Hte

La tension du circuit intermédiaire (CC) est plus élevée que la limite d'avertissement haute tension. La limite dépend de la tension nominale du variateur. Unité encore active.

##### AVERTISSEMENT 6, Tens.CCbus bas

La tension du circuit intermédiaire (CC) est inférieure à la limite d’avertissement basse tension. La limite dépend de la tension nominale du variateur. Unité encore active.

##### AVERTISSEMENT/ALARME 7, Surtension CC

Si la tension du circuit intermédiaire est supérieure à la limite, le variateur s’arrête au bout d’un moment.

##### Dépannage

- Relier une résistance de freinage.

- Prolonger le temps de rampe.

- Modifier le type de rampe.

- Activer les fonctions au paramétre 2-10 Fonction Frein et Surtension.

- Augmenter le paramétre 14-26 Temps en U limit..

- Si l’alarme/avertissement survient pendant une baisse de puissance, utiliser la sauvegarde cinétique (paramétre 14-10 Mains Failure).

##### AVERTISSEMENT/ALARME 8, Soustension CC

Si la tension du circuit intermédiaire tombe en dessous de la limite de sous-tension, le variateur vérifie si une alimentation 24 V CC de secours est connectée. Si aucune alimentation 24 V CC de secours n'est raccordée, le variateur disjoncte après une durée déterminée. La durée est fonction de la taille de l'unité.

##### Dépannage

- Contrôler que la tension d’alimentation correspond à la tension du variateur.

- Effectuer un test de la tension d'entrée.

- Effectuer un test du circuit de faible charge.

##### AVERTISSEMENT/ALARME 9, Surch.onduleur

La surcharge du variateur est supérieure à 100 % pendant une durée trop longue ; le variateur est sur le point de s'arrêter. Le compteur de la protection thermique électronique de l'onduleur émet un avertissement à 98 % et s'arrête à 100 % avec une alarme. Le variateur ne peut être remis à zéro tant que le compteur n'est pas inférieur à 90 %.

##### Dépannage

- Comparer le courant de sortie indiqué sur le LCP avec le courant nominal du variateur.

- Comparer le courant de sortie indiqué sur le LCP avec le courant du moteur mesuré.

- Afficher la charge thermique du variateur sur le LCP et contrôler la valeur. Si la valeur dépasse le courant continu nominal du variateur, le compteur augmente. Si la valeur est inférieure au courant continu nominal du variateur, le compteur diminue.

##### AVERTISSEMENT/ALARME 10, Surch.ETR mot.

La protection thermique électronique (ETR) signale que le moteur est trop chaud.

##### Sélectionner l’une de ces options :

- Le variateur émet un avertissement ou une alarme lorsque le compteur est > 90 % si le paramétre 1-90 Protect. thermique mot. est réglé sur l’option avertissement.

- Le variateur s’arrête lorsque le compteur atteint 100 % si le paramétre 1-90 Protect. thermique mot. est réglé sur l’option alarme.

La panne survient lors d’une surcharge de moteur à plus de 100 % pendant trop longtemps.

##### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- Vérifier que le courant du moteur réglé dans le paramétre 1-24 Motor Current est correct.

- Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées.

- Si une ventilation externe est utilisée, vérifier qu’elle est bien sélectionnée dans le paramétre 1-91 Ventil. ext. mot..

- L’exécution d’une AMA au paramétre 1-29 Adaptation auto. au moteur (AMA) adapte plus précisément le variateur au moteur et réduit la charge thermique.

##### AVERTISSEMENT/ALARME 11, Surt.therm.mot

Vérifier si la thermistance n’est pas déconnectée. Choisir au paramétre 1-90 Protect. thermique mot. si le variateur émet un avertissement ou une alarme.

##### Dépannage

- Vérifier si le moteur est en surchauffe.

- Vérifier si le moteur est en surcharge mécanique.

- En cas d’utilisation de la borne 53 ou 54, vérifier que la thermistance est correctement connectée entre la borne 53 ou 54 (entrée de tension analogique) et la borne 50 (alimentation +10 V). Vérifier aussi que le commutateur de la borne 53 ou 54 est réglé sur tension. Vérifier que le

<span id="page-94"></span>

- paramétre 1-93 Thermistor Source sélectionne la borne 53 ou 54.

- En cas d’utilisation des bornes 18, 19, 31, 32 ou 33 (entrées digitales), vérifier que la thermistance est correctement connectée entre la borne d’entrée digitale utilisée (seulement PNP entrée digitale) et la borne 50. Sélectionner la borne à utiliser au paramétre 1-93 Thermistor Source.

##### AVERTISSEMENT/ALARME 12, Limite couple

Le couple a dépassé la valeur du paramétre 4-16 Mode moteur limite couple ou du paramétre 4-17 Mode générateur limite couple. Le Paramétre 14-25 Délais Al./C.limit ? peut être utilisé pour modifier cela en passant d’une condition d’avertissement uniquement à un avertissement suivi d’une alarme.

##### Dépannage

- Si la limite du couple du moteur est dépassée pendant la rampe d’accélération, rallonger le temps de rampe d’accélération.

- Si la limite du couple générateur est dépassée pendant la rampe de décélération, rallonger le temps de rampe de décélération.

- Si la limite de couple est atteinte pendant le fonctionnement, augmenter la limite de couple. S’assurer que le système peut fonctionner de manière sûre à un couple plus élevé.

- Examiner l’application pour chercher d’éventuels appels de courant excessifs sur le moteur.

##### AVERTISSEMENT/ALARME 13, Surcourant

La limite de courant de pointe de l’onduleur (environ 200 % du courant nominal) est dépassée. L’avertissement dure environ 1,5 s, après quoi le variateur s’arrête avec une alarme. Cette panne peut résulter d’une charge dynamique ou d’une accélération rapide avec des charges à forte inertie. Si l’accélération pendant la rampe d’accélération est rapide, la panne peut également se produire après une sauvegarde cinétique.

Si la commande de frein mécanique étendue est sélectionnée, le déclenchement peut être réinitialisé manuellement.

##### Dépannage

##### ALARME 14, Défaut terre

Présence d’un courant de la phase de sortie à la terre, dans le câble entre le variateur et le moteur ou dans le moteur lui-même. Les transformateurs de courant détectent le défaut de mise à la terre en mesurant le courant qui sort du variateur et le courant qui arrive dans le variateur depuis le moteur. Un défaut de mise à la terre est émis si l’écart entre les deux courants est trop important. Le courant sortant du variateur doit être identique à celui qui y entre.

##### Dépannage

- Mettre le variateur hors tension et réparer le défaut de mise à la terre.

- Rechercher les défauts de mise à la terre dans le moteur en mesurant la résistance à la terre des fils du moteur et du moteur à l’aide d’un mégohmmètre.

- Réinitialiser tout décalage potentiel dans les 3 transformateurs de courant du variateur. Lancer l’initialisation manuelle ou une AMA complète. Cette méthode est plus pertinente après modification de la carte de puissance.

##### ALARME 15, HW incomp.

Une option installée n’est pas compatible avec le matériel ou le logiciel actuel de la carte de commande.

Noter la valeur des paramètres suivants et contacter Danfoss :

- Paramétre 15-40 FC Type.

- Paramétre 15-41 Power Section.

- Paramétre 15-42 Voltage.

- Paramétre 15-43 Software Version.

- Paramétre 15-45 Actual Typecode String.

- Paramétre 15-49 SW ID Control Card.

- Paramétre 15-50 SW ID Power Card.

- Paramétre 15-60 Option Mounted.

- Paramétre 15-61 Option SW Version (pour chaque emplacement en option).

Il y a un court-circuit dans le moteur ou le câblage du moteur.

- Couper l’alimentation et vérifier si l’arbre moteur peut tourner.

- Vérifier que la taille du mot. correspond au variateur.

- Vérifier que les données du moteur sont correctes aux paramètres 1-20 à 1-25.

<span id="page-95"></span>

**AVERTISSEMENT**

#### HAUTE TENSION

**Les variateurs contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation secteur CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.**

##### ALARME 16, Court-circuit

##### Dépannage

- Mettre le variateur hors tension et réparer le court-circuit.

- Vérifier que le variateur contient la bonne carte de mise à l’échelle du courant et comporte le nombre adéquat de cartes de mise à l’échelle du courant pour le système.

##### AVERTISSEMENT/ALARME 17, Dép.tps.mot ctrl

Pas de communication avec le variateur. L’avertissement est uniquement actif si le paramétre 8-04 Control Timeout Function N’est PAS réglé sur [0] Inactif.

Si le paramétre 8-04 Control Timeout Function a été réglé sur [5] Arrêt et alarme, un avertissement apparaît et le variateur suit la rampe de décélération jusqu’à ce qu’il s’arrête, en émettant une alarme.

##### Dépannage

- Vérifier les connexions sur le câble de communication série.

- Augmenter le paramétre 8-03 Control Timeout Time.

- Vérifier le fonctionnement de l’équipement de communication.

- Vérifier que l’installation a été effectuée conformément aux exigences CEM.

##### AVERTISSEMENT/ALARME 20, Err. entrée t°

Le capteur de température n'est pas connecté.

##### AVERTISSEMENT/ALARME 21, Erreur par.

Paramètre hors gamme. Le numéro du paramètre est affiché à l'écran.

##### Dépannage

- Régler le paramètre concerné sur une valeur valide.

##### AVERTISSEMENT/ALARME 22, Pas sur FC 102

La valeur de cet avertissement/alarme indique la cause : 0 = la référence du couple n’a pas été atteinte avant temporisation (paramétre 2-27 Torque Ramp Time). 1 = retour de frein attendu non reçu avant temporisation (paramétre 2-23 Activate Brake Delay, paramétre 2-25 Brake Release Time).

##### AVERTISSEMENT 23, Ventil. int.

La fonction d'avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L'avertissement du ventilateur peut être désactivé au paramétre 14-53 Fan Monitor ([0] Désactivé).

Les variateurs munis de ventilateurs CC comportent un capteur de retour monté dans le ventilateur. Si le ventilateur reçoit un ordre de marche et qu'il n'y a pas de retour du capteur, cette alarme apparaît. Pour les variateurs à ventilateurs CA, la tension en direction du ventilateur est contrôlée.

##### Dépannage

- Vérifier que le ventilateur fonctionne correctement.

- Mettre le variateur hors tension puis sous tension et vérifier que le ventilateur fonctionne brièvement au démarrage.

- Vérifier les capteurs sur la carte de commande.

##### AVERTISSEMENT 24, Ventil. ext.

La fonction d’avertissement du ventilateur constitue une protection supplémentaire chargée de vérifier si le ventilateur fonctionne/est monté. L’avertissement du ventilateur peut être désactivé au paramétre 14-53 Fan Monitor ([0] Désactivé).

Un capteur de signal de retour est monté dans le ventilateur. Si le ventilateur reçoit un ordre de marche et qu’il n’y a pas de retour du capteur, cette alarme apparaît. Cette alarme indique aussi s’il y a une erreur de communication entre la carte de puissance et la carte de commande.

Vérifier dans le journal d’alarmes la valeur associée à cet avertissement.

Si la valeur rapportée est 1, il s’agit d’un problème matériel avec l’un des ventilateurs. Si la valeur rapportée est 11, il s’agit d’un problème de communication entre la carte de puissance et la carte de commande.

##### Dépannage du ventilateur

- Mettre le variateur hors tension puis sous tension et vérifier que le ventilateur fonctionne brièvement au démarrage.

- Vérifier que le ventilateur fonctionne correctement. Utiliser le groupe de paramètres 43-** Unit Readouts pour afficher la vitesse de chaque ventilateur.

##### Dépannage de carte de puissance

- Vérifier le câblage entre la carte de puissance et la carte de commande.

- Il peut être nécessaire de remplacer la carte de puissance.

- Il peut être nécessaire de remplacer la carte de commande.

<span id="page-96"></span>

##### AVERTISSEMENT 25, Résis. freinage

La résistance de freinage est contrôlée en cours de fonctionnement. En cas de court-circuit, la fonction de freinage est désactivée et un avertissement est émis. Le variateur continue de fonctionner, mais sans la fonction de freinage.

##### Dépannage

- Mettre le variateur hors tension et remplacer la résistance de freinage (voir le paramétre 2-15 Brake Check).

##### AVERTISSEMENT/ALARME 26, Frein surcharge

La puissance transmise à la résistance de freinage est calculée comme une valeur moyenne portant sur les 120 dernières secondes de fonctionnement. Le calcul s’appuie sur la tension de circuit intermédiaire et sur la valeur de la résistance de freinage définie au paramétre 2-16 Courant max. frein CA. L’avertissement est actif lorsque la puissance de freinage émise est supérieure à 90 % de la puissance de la résistance de freinage. Si [2] Alarme est sélectionné au paramétre 2-13 Brake Power Monitoring, le variateur s’arrête lorsque la puissance de freinage émise atteint 100 %.

Le transistor de freinage est contrôlé en cours de fonctionnement ; en cas de court-circuit, la fonction de freinage est désactivée et un avertissement est émis. Le variateur est toujours opérationnel mais puisque le transistor de freinage a été court-circuité, une puissance élevée sera transmise à la résistance de freinage même si elle est inactive.

**AVERTISSEMENT**

#### RISQUE DE SURCHAUFFE

**Une surtension peut causer la surchauffe de la résistance de freinage, laquelle peut s’enflammer. Si le variateur n’est pas mis hors tension et si la résistance de freinage n’est pas retirée, cela peut endommager l’équipement.**

##### Dépannage

- Mettre le variateur hors tension.

- Retirer la résistance de freinage.

- Réparer le court-circuit.

##### AVERTISSEMENT/ALARME 28, Test frein

La résistance de freinage n'est pas connectée ou ne marche pas.

##### Dépannage

- Contrôler le paramétre 2-15 Brake Check.

##### ALARME 29, Power Module temp

La température maximum du dissipateur de chaleur a été dépassée. L’erreur de température ne se réinitialise pas tant que la température ne tombe pas en dessous d’une température de dissipateur de chaleur définie. Les points de déclenchement et de réinitialisation diffèrent selon la puissance du variateur.

##### Dépannage

Vérifier les conditions suivantes :

- la température ambiante est trop élevée.

- le câble du moteur est trop long.

- le dégagement pour le débit d’air au-dessus et en dessous du variateur est inapproprié.

- le débit d’air est entravé autour du variateur.

- le ventilateur du dissipateur de chaleur est endommagé.

- le dissipateur de chaleur est sale.

Pour les variateurs avec boîtiers de tailles D et E, cette alarme repose sur la température mesurée par le capteur du dissipateur de chaleur, monté à l’intérieur des modules IGBT.

##### Dépannage

- Contrôler la résistance des ventilateurs.

- Contrôler les fusibles à faible charge.

- Vérifier le capteur thermique IGBT.

##### ALARME 30, Phase U abs.

La phase U moteur entre le variateur et le moteur est absente.

**AVERTISSEMENT**

#### HAUTE TENSION

**Les variateurs contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation secteur CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.**

- **L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.**

- **Avant tout entretien ou toute réparation, utiliser un dispositif de mesure de tension approprié pour s’assurer que les variateurs sont complètement déchargés.**

##### Dépannage

- Mettre le variateur hors tension et vérifier la phase U moteur.

<span id="page-97"></span>

##### ALARME 31, Phase V abs.

La phase V moteur entre le variateur et le moteur est absente.

**AVERTISSEMENT**

#### HAUTE TENSION

**Les variateurs contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation secteur CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.**

- **L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.**

- **Avant tout entretien ou toute réparation, utiliser un dispositif de mesure de tension approprié pour s’assurer que les variateurs sont complètement déchargés.**

##### Dépannage

- Mettre le variateur hors tension et vérifier la phase V moteur.

##### ALARME 32, Phase W abs.

La phase W moteur entre le variateur et le moteur est absente.

**AVERTISSEMENT**

#### HAUTE TENSION

**Les variateurs contiennent des tensions élevées lorsqu’ils sont reliés à l’alimentation secteur CA, à l’alimentation CC ou à la répartition de la charge. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.**

- **L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.**

- **Avant tout entretien ou toute réparation, utiliser un dispositif de mesure de tension approprié pour s’assurer que les variateurs sont complètement déchargés.**

##### ALARME 33, Erreur charge

Trop de pointes de puissance se sont produites dans une courte période.

##### Dépannage

- Laisser l'unité refroidir jusqu'à la température de fonctionnement.

- Vérifier les pannes potentielles de mise à la terre du circuit intermédiaire.

##### AVERTISSEMENT/ALARME 34, Défaut com.bus

Le bus de terrain sur la carte d'option de communication ne fonctionne pas.

##### AVERTISSEMENT/ALARME 35, Erreur option

Une alarme d'option est reçue. L'alarme est spécifique à l'option. La cause la plus vraisemblable de l'alarme est un défaut de démarrage ou de communication.

##### AVERTISSEMENT/ALARME 36, Panne secteur

Cet avertissement/alarme n’est actif que si la tension d’alimentation du système variateur est perdue et si le paramétre 14-10 Panne secteur n’est pas réglé sur [0] Pas de fonction.

- Vérifier les fusibles vers le système variateur et l’alimentation secteur vers l’unité.

- Vérifier que la tension secteur est conforme aux spécifications du produit.

- Vérifier que les conditions suivantes ne sont pas présentes :

   - alarme 307, THD(V) excessif, alarme 321, Déséquilibre tension, avertissement 417, Soustension secteur ou avertissement 418, Surtension secteur est signalé si l’une des conditions ci-après est vérifiée :

      - L’amplitude de la tension triphasée chute en dessous de 25 % de la tension secteur nominale.

      - Toute tension monophasée dépasse 10 % de la tension secteur nominale.

      - Le pourcentage du déséquilibre de phase ou d’amplitude dépasse 8 %.

      - La tension THD dépasse 10 %.

##### ALARME 37, Défautphasemot.

Déséquilibre actuel entre les unités de puissance.

##### Dépannage

- Mettre le variateur hors tension et vérifier la phase W moteur.

##### ALARME 38, Déf.chge DC Bus

Lorsqu’une erreur interne se produit, un numéro de code défini dans le Tableau 9.4 s’affiche.

##### Dépannage

- Mettre hors tension puis sous tension.

- Vérifier que l’option est correctement installée.

- Rechercher d’éventuels câbles desserrés ou manquants.

<span id="page-98"></span>

Il peut être nécessaire de contacter le fournisseur Danfoss ou le service technique. Noter le numéro de code pour faciliter le dépannage ultérieur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Texte</strong></th></tr>
<tr><td>5126</td><td>Option C1 : matériel incompatible avec celui de la carte de commande.</td></tr>
<tr><td>5376–6231</td><td>Erreur interne. Contacter le fournisseur Danfoss ou le service technique Danfoss.</td></tr>
</table>
</div>

|**Numéro**|**Texte**|le service technique Danfoss.|
|---|---|---|
|0|Impossible d’initialiser le port série. Contacter le<br>fournisseur Danfoss ou le service technique<br>Danfoss.|**Tableau 9.4 Codes d’erreur interne**|
|256–258|Les données EEPROM de puissance sont<br>incorrectes ou obsolètes. Remplacer la carte de<br>puissance.|**ALARME 39, Capteur radiatr**<br>Pas de retour du capteur de température du dissipateur de<br>chaleur.|
|512–519|Erreur interne. Contacter le fournisseur Danfoss ou<br>le service technique Danfoss.|Le signal du capteur thermique IGBT n’est pas disponible<br>sur la carte de puissance.|
|783|Valeur du paramètre hors limites min./max.||
|1024–1284|Erreur interne. Contacter le fournisseur Danfoss ou<br>le service technique Danfoss.|**Dépannage**<br>**•**<br>Contrôler le câble plat entre la carte de puissance<br>|
|1299|Logiciel option A trop ancien.|et la carte de commande de gâchette.|
|1300|Logiciel option B trop ancien.|**•**<br>Rechercher une éventuelle carte de puissance<br>|
|1302|Logiciel option C1 trop ancien.|défectueuse.|
|1315|Logiciel option A non pris en charge/non autorisé.|**•**<br>Rechercher une éventuelle carte de commande|
|1316|Logiciel option B non pris en charge/non autorisé.|de gâchette défectueuse.|
|1318|Logiciel option C1 non pris en charge/non<br>autorisé.|**AVERTISSEMENT 40, Surcharge T27**<br>i|
|1379–2819|Erreur interne. Contacter le fournisseur Danfoss ou<br>le service technique Danfoss.|Vérifier la charge connectée à la borne 27 ou supprimer le<br>raccordement en court-circuit. Vérifier le<br>paramétre 5-00 Mode E/S digitalet le|
|1792|Réinitialisation matérielle du processeur de signal<br>numérique.|<br>paramétre 5-01 Terminal 27 Mode.|
|1793|Paramètres dérivés du moteur non transférés<br>correctement au processeur de signal numérique.|**AVERTISSEMENT 41, Surcharge T29**<br>Vérifier la charge connectée à la borne 29 ou supprimer le<br>raccordement en court-circuit Vérifier aussi le|
|1794|Données de puissance non transférées correc-<br>tement au processeur de signal numérique lors de<br>la mise sous tension.|. i<br>paramétre 5-00 Mode E/S digitalet leparamétre 5-02 Mode<br>born.29.|
|1795|Le processeur de signal numérique a reçu trop de<br>télégrammes SPI inconnus. Le variateur de<br>fréquence utilise aussi ce code de défaut si le MCO<br>ne s’allume pas correctement. Cette situation peut<br>survenir en raison d’une mauvaise protection CEM|**AVERTISSEMENT 42, Surcharge X30/6-7**<br>Pour la borne X30/6, vérifier la charge connectée à la<br>borne X30/6 ou supprimer le raccordement en court-<br>circuit. Vérifier aussi leparamétre 5-32 Term X30/6 Digi Out<br>(MCB 101)(VLT<sup>®</sup>General Purpose I/O MCB 101).|
||ou d’une mise à la terre inadéquate.|Pour la borne X30/7, vérifier la charge connectée à la|
|1796|Erreur copie RAM.|borne X30/7 ou supprimer le raccordement en court-|
|1798|Veiller à utiliser une nouvelle version de la carte de<br>commande. Il est recommandé d’utiliser la version<br>logicielle 48.30 ou une version plus récente avec<br>carte de commande MKII version 8.|circuit. Vérifier aussi leparamétre 5-33 Term X30/7 Digi Out<br>(MCB 101)(VLT<sup>®</sup>General Purpose I/O MCB 101).<br>**ALARME 43, Alim. ext. (opt°)**<br>|
|2561|Remplacer la carte de commande.|VLT<sup>®</sup>Extended Relay Option MCB 113 est montée sans<br>|
|2820|Dépassement de pile LCP.|alimentation externe 24 V CC. Connecter une alimentation<br>i|
|2821|<br>Dépassement port série.|externe 24 V CC ou spécifier qu’aucune alimentation<br>’|
|2822|<br>Dépassement port USB.|externe nest utilisée via leparamétre 14-80 Option Supplied<br>  i|
|3072–5122|<br>Valeur de paramètre hors limites.|by External 24VDC,[0] Non. Toute modification du<br>|
|5123|<br>Option A : matériel incompatible avec celui de la<br>carte de commande.|paramétre 14-80 Option Supplied by External 24VDC<br>nécessite un cycle de puissance.|
|5124|Option B : matériel incompatible avec celui de la<br>carte de commande.||
|5125|Option C0 : matériel incompatible avec celui de la<br>carte de commande.||

<span id="page-99"></span>

##### ALARME 45, Défaut terre 2

##### Défaut terre

##### Dépannage

- S'assurer que la mise à la terre est correcte et rechercher d'éventuelles connexions desserrées.

- Vérifier que la taille des câbles est adaptée.

- Examiner les câbles du moteur pour chercher d'éventuels courts-circuits ou courants de fuite.

##### ALARME 46, Alim. carte puis.

Alimentation de la carte de puissance hors plage.

Il existe 4 alimentations générées par l’alimentation du mode de commutation de la carte de puissance :

- 48 V

- 24 V

- 5 V

- ± 18 V

Lorsque l’alimentation est fournie par l’alimentation du VLT<sup>®</sup> 24 V CC Supply MCB 107, seules les alimentations 24 V et 5 V sont contrôlées. Lorsqu’elles sont alimentées par une tension secteur triphasée, les 4 alimentations sont surveillées.

##### Dépannage

- Rechercher une éventuelle carte de puissance défectueuse.

- Rechercher une éventuelle carte de commande défectueuse.

- Rechercher une éventuelle carte d’option défectueuse.

- Si une alimentation 24 V CC est utilisée, vérifier qu’elle est correcte.

- Contrôler les variateurs de taille D à la recherche d’un ventilateur de dissipateur de chaleur, d’un ventilateur supérieur ou d’un ventilateur de porte défectueux.

- Contrôler les variateurs de taille E à la recherche d’un ventilateur de mélange défectueux.

##### AVERTISSEMENT 47, Alim. 24 V bas

Alimentation de la carte de puissance hors plage.

Il existe 4 alimentations générées par l’alimentation du mode de commutation (SMPS) de la carte de puissance :

- 48 V

##### AVERTISSEMENT 48, Alim 1,8 V bas

L'alimentation 1,8 V CC utilisée sur la carte de commande se situe en dehors des limites admissibles. L'alimentation est mesurée sur la carte de commande.

##### Dépannage

- Rechercher une éventuelle carte de commande défectueuse.

- Si une carte d'option est montée, rechercher une éventuelle surtension.

##### AVERTISSEMENT 49, Limite Vit.

Cet avertissement apparaît lorsque la vitesse n’est pas dans la plage spécifiée au paramétre 4-11 Vit. mot., limite infér. [tr/min] et au paramétre 4-13 Vit.mot., limite supér. [tr/min]. Si la vitesse est inférieure à la limite spécifiée au paramétre 1-86 Arrêt vit. basse [tr/min] (sauf lors du démarrage ou de l’arrêt), le variateur se déclenche.

**ALARME 50, Étalonnage AMA** Contacter le fournisseur Danfoss ou le service technique Danfoss.

**ALARME 51, AMA Vérif. U et I nom.**

Les réglages de la tension, du courant et de la puissance du moteur sont erronés.

##### Dépannage

- Vérifier les réglages des paramètres 1-20 à 1-25.

**ALARME 52, AMA I nom.bas**

Le courant moteur est trop bas.

##### Dépannage

- Vérifier les réglages au paramétre 1-24 Motor Current.

##### ALARME 53, AMAgrosmoteur

Le moteur est trop gros pour que l'AMA puisse fonctionner.

##### ALARME 54, AMA-petit mot

Le moteur utilisé est trop petit pour réaliser l'AMA.

##### ALARME 55, AMA hors gam.

L'AMA ne peut pas fonctionner car les valeurs des paramètres du moteur sont hors de la plage admissible.

##### ALARME 56, Interrup. AMA

L'AMA est interrompue manuellement.

##### ALARME 57, AMA dépas.tps

Essayer de relancer l'AMA. Des tentatives successives peuvent surchauffer le moteur.

##### ALARME 58, AMA déf. Int.

Contacter le fournisseur Danfoss.

- 24 V

- 5 V

- ± 18 V

##### Dépannage

- Rechercher une éventuelle carte de puissance défectueuse.

##### AVERTISSEMENT 59, I limite

Le courant est supérieur à la valeur programmée au paramétre 4-18 Limite courant. Vérifier que les données du moteur aux paramètres 1-20 à 1-25 sont correctement réglées. Augmenter la limite de courant si nécessaire. S’assurer que le système peut fonctionner de manière sûre à une limite supérieure.

<span id="page-100"></span>

##### AVERTISSEMENT 60, Verrouillage ext.

Un signal d’entrée digitale indique une condition de panne extérieure au variateur. Un verrouillage externe a ordonné au variateur de s’arrêter. Supprimer la condition de panne externe. Pour reprendre un fonctionnement normal, appliquer 24 V CC à la borne programmée pour le verrouillage ext. et réinitialiser le variateur.

##### AVERTISSEMENT/ALARME 61, Err. traînée

Une erreur est détectée entre la vitesse calculée et la mesure de la vitesse provenant du dispositif de signal de retour.

##### Dépannage

- Vérifier les réglages Avertissement/Alarme/ Désactivé au paramétre 4-30 Motor Feedback Loss Function.

- L’erreur acceptable est définie au paramétre 4-31 Motor Feedback Speed Error.

- Le temps de perte du signal de retour acceptable est défini au paramétre 4-32 Motor Feedback Loss Timeout.

##### AVERTISSEMENT 62, Lim.fréq. sortie

Si la fréquence de sortie atteint la valeur définie au paramétre 4-19 Frq.sort.lim.hte, le variateur émet un avertissement. L'avertissement cesse lorsque la sortie descend sous la limite maximale. Si le variateur ne peut pas limiter la fréquence, il se déclenche et émet une alarme. Cette dernière peut se produire dans le mode flux si le variateur perd le contrôle du moteur.

##### Dépannage

- Rechercher les causes possibles dans l'application.

- Augmenter la limite de fréquence de sortie. S'assurer que le système peut fonctionner de manière sûre à une fréquence de sortie supérieure.

##### ALARME 63, Frein méca. bas

Le courant moteur effectif n'a pas dépassé le courant d'activation du frein au cours de la temporisation du démarrage.

##### AVERTISSEMENT 64, Limite tension

La combinaison charge et vitesse exige une tension moteur supérieure à la tension du circuit intermédiaire CC réelle.

##### AVERTISSEMENT/ALARME 65, Ctrl T° carte

La température de déclenchement de la carte de commande est de 85 °C (185 °F).

##### AVERTISSEMENT 66, Temp. basse

Le variateur est trop froid pour fonctionner. Cet avertissement repose sur le capteur de température du module IGBT. Augmenter la température ambiante de l’unité. Une faible quantité de courant peut également être fournie au variateur chaque fois que le moteur est arrêté en réglant le paramétre 2-00 I maintien/préchauff.CC sur 5 % et le paramétre 1-80 Fonction à l'arrêt.

##### ALARME 67, Modif. option

Une ou plusieurs options ont été ajoutées ou supprimées depuis la dernière mise hors tension. Vérifier que le changement de configuration est intentionnel et réinitialiser l'unité.

##### ALARME 68, Arrêt sécurité

La fonction Safe Torque Off (STO) a été activée. Pour reprendre le fonctionnement normal, appliquer 24 V CC à la borne 37, puis envoyer un signal de réinitialisation (via le bus, une E/S digitale ou en appuyant sur [Reset]).

##### ALARME 69, T° carte puis.

Le capteur de température de la carte de puissance est trop chaud ou trop froid.

##### Dépannage

- Vérifier que la température ambiante de fonctionnement est dans les limites.

- Rechercher d'éventuels filtres bouchés.

- Vérifier le fonctionnement du ventilateur.

- Examiner la carte de puissance.

##### ALARME 70, ConfigFCprohibé

La carte de commande et la carte de puissance sont incompatibles. Contacter le fournisseur Danfoss avec le code de type indiqué sur la plaque signalétique de l'unité et les références des cartes pour vérifier la compatibilité.

##### AVERTISSEMENT/ALARME 71, Arrêt sécurité PTC 1

La fonction Safe Torque Off (STO) a été activée à partir de la carte VLT<sup>®</sup> PTC Thermistor Card MCB 112 (moteur trop chaud). Une fois le moteur refroidi et l’entrée digitale du MCB 112 désactivée, le fonctionnement normal peut reprendre lorsque le MCB 112 applique à nouveau 24 V CC à la borne 37. Lorsque le moteur est prêt à fonctionner normalement, un signal de reset est envoyé (par communication série, E/S digitale ou en appuyant sur la touche [Reset] du LCP). Avec l’activation du redémarrage automatique, le moteur peut démarrer à la suppression de la panne.

##### Dépannage

- Vérifier que la température ambiante de fonctionnement est dans les limites.

- Rechercher d'éventuels filtres bouchés.

- Vérifier le fonctionnement du ventilateur.

- Vérifier la carte de commande.

<span id="page-101"></span>

### ALARME 72, Panne danger

STO avec alarme verrouillée. Une combinaison inattendue d’ordres de STO s’est produite :

- la carte thermistance PTC MCB 112 du VLT<sup>®</sup> active la borne X44/10, mais la fonction STO n’est pas activée.

- le MCB 112 est le seul dispositif utilisant la fonction STO (spécifié via le choix [4] Alarme PTC 1 ou [5] Avertissement PTC 1 au paramétre 5-19 Terminal 37 Safe Stop), la fonction STO est activée mais la borne X44/10 ne l’est pas.

### AVERTISSEMENT 73, Arrêtredém. auto

Fonction Safe Torque Off (STO) activée. Avec l’activation du redémarrage automatique, le moteur peut démarrer à la suppression de la panne.

### ALARME 74, Thermistance PTC

Alarme liée à la VLT<sup>®</sup> PTC Thermistor Card MCB 112. La thermistance PTC ne fonctionne pas.

### ALARME 75, Sél. profil illégal

Ne pas écrire la valeur du paramètre lorsque le moteur est en marche. Arrêter le moteur avant d’écrire le profil MCO au paramétre 8-10 Control Profile.

### AVERTISSEMENT 76, Config alim.

Le nombre requis d’unités d’alimentation ne correspond pas au nombre détecté d’unités d’alimentation actives. Lors du remplacement d’un module de boîtier F, cet avertissement se produit si les données spécifiques de puissance dans la carte de puissance du module ne correspondent pas au reste du variateur. En cas de perte de connexion de la carte de puissance, l’unité déclenche aussi cet avertissement.

### Dépannage

- Confirmer que la pièce détachée et sa carte de puissance ont le bon numéro de code.

- S’assurer que les câbles à 44 broches entre les cartes MDCIC et de puissance sont montés correctement.

### AVERTISSEMENT 77, M puiss. réduit

Cette alarme s’applique uniquement aux systèmes multivariateurs. Le système fonctionne en puissance réduite (c’est-à-dire à un niveau inférieur au nombre autorisé de modules de variateur). Il est émis et reste actif lors du cycle de mise hors/sous tension du système avec moins de modules de variateur.

### ALARME 78, Err. traînée

La différence entre la valeur de consigne et la valeur effective dépasse la valeur du paramétre 4-35 Tracking Error.

### Dépannage

- Désactiver la fonction ou sélectionner une alarme ou un avertissement au paramétre 4-34 Tracking Error Function.

- Examiner la mécanique autour de la charge et du moteur. Vérifier les raccordements du signal de retour du codeur moteur vers le variateur.

- Sélectionner la fonction de signal de retour du moteur au paramétre 4-30 Motor Feedback Loss Function.

- Ajuster l’intervalle d’erreur de traînée au paramétre 4-35 Tracking Error et au paramétre 4-37 Tracking Error Ramping.

### ALARME 79, ConfigPSprohib

Référence incorrecte ou absence de la carte de mise à l’échelle. De la même façon, le connecteur MK101 peut ne pas avoir été installé sur la carte de puissance.

### ALARME 80, Init. variateur

Les réglages de paramètres sont initialisés aux réglages par défaut après une réinitialisation manuelle. Réinitialiser l'unité pour supprimer l'alarme.

### ALARME 81, CSIV corrompu

Erreurs de syntaxe dans le fichier CSIV.

### ALARME 82, Err.par. CSIV

Échec CSIV pour lancer un paramètre.

### ALARME 83, Combinaison d’options illégale

Les options installées ne sont pas compatibles.

### ALARME 84, No safety option (Pas d’option de sécurité)

L'option de sécurité a été supprimée sans appliquer de réinitialisation générale. Reconnecter l'option de sécurité.

### ALARME 88, Option detection

Un changement au niveau de la disposition des options a été détecté. Le Paramétre 14-89 Option Detection est réglé sur [0] Protect Option Config. et la disposition des options a été modifiée.

- Pour appliquer le changement, activer les changements de disposition des options au paramétre 14-89 Option Detection.

- Il est aussi possible de restaurer la configuration correcte des options.

### AVERTISSEMENT 89, Frein mécanique coulissant

Le dispositif de surveillance du frein détecte une vitesse de moteur supérieure à 10 tr/min.

### ALARME 90, Surv. codeur

Vérifier la connexion de l'option codeur/résolveur et, le cas échéant, remplacer le VLT<sup>®</sup> Encoder Input MCB 102 ou le VLT<sup>®</sup> Resolver Input MCB 103.

<span id="page-102"></span>

### ALARME 91, Erreur déf.AI54

Désactiver le commutateur S202 (entrée tension) en présence d'un capteur KTY connecté à la borne d'entrée analogique 54.

### ALARME 96, Démar. retardé

Le démarrage du moteur a été retardé en raison de la protection contre les cycles courts. Le Paramétre 22-76 Tps entre 2 démarrages est actif.

### Dépannage

- Réparer le système et réinitialiser le variateur après avoir corrigé la panne.

### AVERTISSEMENT 97, Arrêt retardé

L'arrêt du moteur a été retardé car le moteur a fonctionné moins de temps que la durée minimum programmée au paramétre 22-77 Tps de fct min..

### AVERTISSEMENT 98, Déf.horloge

L'heure n'est pas réglée ou l'horloge RTC est en panne. Réinitialiser l'horloge au paramétre 0-70 Régler date&heure.

### ALARME 99, Rotor verrouill

Le rotor est verrouillé.

### AVERTISSEMENT/ALARME 104, Ventil. interne

Le ventilateur ne fonctionne pas. La surveillance du ventilateur contrôle que le ventilateur tourne à la mise sous tension ou à chaque fois que le ventilateur de mélange est activé. L’erreur du ventilateur de mélange peut être configurée sous la forme d’un avertissement ou d’un déclenchement d’alarme au paramétre 14-53 Surveillance ventilateur.

### Dépannage

- Mettre le variateur hors tension, puis sous tension afin de déterminer si l’avertissement/alarme revient.

### AVERTISSEMENT/ALARME 122, Mot. rotat. unexp.

Le variateur réalise une fonction qui nécessite l'arrêt du moteur, par exemple, maintien CC pour moteurs PM.

### ALARME 144, Inrush Supply

Une tension d’alimentation sur la carte d’appel est hors plage. Voir la valeur rapportée du résultat du champ des bits pour plus de détails.

- Bit 2 : VCC élevé

- Bit 3 : VCC bas

- Bit 4 : VDD élevé

- Bit 5 : VDD bas

### ALARME 145, Ext. SCR disable

L’alarme indique un déséquilibre de la tension du condensateur du circuit intermédiaire de la série.

### AVERTISSEMENT/ALARME 146, Mains Voltage

La tension secteur est hors de la plage de fonctionnement valide. Les valeurs de rapport suivantes fournissent plus de détails à cet égard.

- Tension trop basse : 0 = R-S, 1 = S-T, 2 = T-R

- Tension trop élevée : 3 = R-S, 4 = S-T, 5 = T-R

### AVERTISSEMENT/ALARME 147, Mains Frequency

La fréquence secteur est hors de la plage de fonctionnement valide. La valeur rapportée fournit plus de détails à cet égard.

- 0 : fréquence trop basse.

- 1 : fréquence trop élevée.

### AVERTISSEMENT/ALARME 148, System Temp

Au moins une mesure de la température du système est trop élevée.

### AVERTISSEMENT 163, ATEX ETR cur.lim.warning

Le variateur a dépassé la courbe caractéristique pendant plus de 50 s. L'avertissement est activé à 83 % et désactivé à 65 % de la surcharge thermique autorisée.

### ALARME 164, ATEX ETR cur.lim.alarm

Un fonctionnement au-dessus de la courbe caractéristique pendant plus de 60 s sur une période de 600 s active l'alarme et fait disjoncter le variateur.

### AVERTISSEMENT 165, ATEX ETR freq.lim.warning

Le variateur a fonctionné plus de 50 s sous la fréquence minimale autorisée (paramétre 1-98 ATEX ETR interpol. points freq.).

### ALARME 166, ATEX ETR freq.lim.alarm

Le variateur a fonctionné plus de 60 s (sur une période de 600 s) sous la fréquence minimale autorisée (paramétre 1-98 ATEX ETR interpol. points freq.).

### AVERTISSEMENT 200, M incendie actif

Le variateur fonctionne en mode incendie. L’avertissement s’efface lorsque le mode incendie est supprimé. Voir les données du mode incendie dans le journal des alarmes.

### AVERTISSEMENT 201, M incend. a été actif

Le variateur est passé en mode incendie. Mettre l’unité hors tension, puis sous tension pour supprimer l’avertissement. Voir les données du mode incendie dans le journal des alarmes.

### AVERTISSEMENT 202, Hors lim.incendi

En cas de fonctionnement en mode incendie, une ou plusieurs conditions d'alarmes qui auraient dû arrêter l'unité ont été ignorées. Le fonctionnement dans ces conditions annule la garantie de l'unité. Mettre l'unité hors tension, puis sous tension pour supprimer l'avertissement. Voir les données du mode incendie dans le journal des alarmes.

<span id="page-103"></span>

### AVERTISSEMENT 203, Moteur manqnt

Alors que le variateur entraîne plusieurs moteurs, une situation de charge insuffisante a été détectée. Cette situation peut indiquer un moteur manquant. Vérifier que le système fonctionne correctement.

### AVERTISSEMENT 204, Rotor verrouill

Alors que le variateur entraîne plusieurs moteurs, une situation de surcharge a été détectée. Cette situation peut s’expliquer par un rotor verrouillé. Vérifier si le moteur fonctionne correctement.

### AVERTISSEMENT 219, Verrouill. comp.

Au moins 1 compresseur est verrouillé de façon inverse via une entrée digitale. Les compresseurs verrouillés s’affichent dans le paramétre 25-87 Inverse Interlock.

### ALARME 243, Frein IGBT

L’alarme ne concerne que les systèmes multi-variateurs. Elle est équivalente à l’alarme 27, Frein IGBT. La valeur rapportée dans le journal d’alarme indique le module variateur à l’origine de l’alarme. Cette panne d’IGBT peut être causée par l’un des points suivants :

- Le fusible CC a grillé.

- Le cavalier de frein n’est pas en position.

- Le commutateur Klixon s’est ouvert en raison d’une surchauffe de la résistance de freinage.

La valeur rapportée dans le journal d’alarme indique le module de puissance à l’origine de l’alarme :

- 1 = module variateur gauche.

2 = deuxième module variateur en partant de la gauche.

3 = troisième module variateur en partant de la gauche (dans les systèmes à 4 modules de variateur).

4 = quatrième module variateur en partant de la gauche (dans les systèmes à 4 modules de variateur).

### ALARME 245, Capteur radiatr

Pas de retour du capteur de température du dissipateur de chaleur. Le signal du capteur thermique IGBT n’est pas disponible sur la carte de puissance. Cette alarme équivaut à l’alarme 39, Capteur radiatr. La valeur rapportée dans le journal d’alarme indique le module de puissance à l’origine de l’alarme :

1 = module variateur gauche.

2 = deuxième module variateur en partant de la gauche.

3 = troisième module variateur en partant de la gauche (dans les systèmes à 4 modules de variateur).

4 = quatrième module variateur en partant de la gauche (dans les systèmes à 4 modules de variateur).

### Dépannage

Vérifier les points suivants :

- Carte de puissance

- Carte de commande de gâchette

- Câble plat entre la carte de puissance et la carte de commande de gâchette.

### ALARME 246, Alim. carte puis.

L’alarme ne concerne que les systèmes multi-variateurs. Elle est équivalente à l’alarme 46, Alim.carte puis. La valeur rapportée dans le journal d’alarme indique le module de puissance à l’origine de l’alarme :

- 1 = module variateur gauche.

2 = deuxième module variateur en partant de la gauche.

3 = troisième module variateur en partant de la gauche (dans les systèmes à 4 modules de variateur).

4 = quatrième module variateur en partant de la gauche (dans les systèmes à 4 modules de variateur).

### ALARME 247, T° carte puis.

L’alarme ne concerne que les systèmes multi-variateurs. Elle est équivalente à l’alarme 69, T° carte puis. La valeur rapportée dans le journal d’alarme indique le module de puissance à l’origine de l’alarme :

- 1 = module variateur gauche.

- 2 = deuxième module variateur en partant de la gauche.

- 3 = troisième module variateur en partant de la gauche (dans les systèmes à 4 modules de variateur).

- 4 = quatrième module variateur en partant de la gauche (dans les systèmes à 4 modules de variateur).

### ALARME 248, ConfigPSprohib

L’alarme ne concerne que les systèmes multi-variateurs. Elle est équivalente à l’alarme 79, ConfigPSprohib. La valeur rapportée dans le journal d’alarme indique le module de puissance à l’origine de l’alarme :

- 1 = module variateur gauche.

- 2 = deuxième module variateur en partant de la gauche.

- 3 = troisième module variateur en partant de la gauche (dans les systèmes à 4 modules de variateur).

4 = quatrième module variateur en partant de la gauche (dans les systèmes à 4 modules de variateur).

<span id="page-104"></span>

### Dépannage

Vérifier les points suivants :

- Les cartes de mise à l’échelle du courant sur la MDCIC

### AVERTISSEMENT 250, Nouvelle pièce

Échange de l'alimentation ou du mode de commutation. Restaurer le code du type de variateur dans l'EEPROM. Sélectionner le code de type correct au paramétre 14-23 Réglage code de type conformément à

l'étiquette du variateur. Ne pas oublier de sélectionner Enregistrer dans EEPROM à la fin.

### AVERTISSEMENT 251, Nouv. code type

La carte de puissance ou d’autres composants ont été remplacés et le code de type a été modifié.

### Dépannage

**•** Réinitialiser pour éliminer l’avertissement et reprendre le fonctionnement normal.

## 9.6 Dépannage

|**Symptôme**|**Cause possible**|**Test**|**Solution**|
|---|---|---|---|
|Affichage<br>obscur/inactif|Défaut d’alimentation d’entrée|Voir leTableau 6.1.|Vérifier la source de l’alimentation<br>d’entrée.|
||Fusibles ouverts ou manquants|Consulter la sectionFusibles de puissance<br>ouvertsdans ce tableau pour connaître les<br>causes possibles.|Suivre les recommandations fournies.|
||LCP non alimenté|Vérifier que le câble du LCP est bien raccordé<br>et intact.|Remplacer le LCP ou le câble de<br>connexion défectueux.|
||Court-circuit de la tension de<br>commande (borne 12 ou 50)<br>ou au niveau des bornes de<br>commande|Vérifier l’alimentation de commande 24 V des<br>bornes 12/13 à 20-39 ou 10 V pour les bornes<br>50 à 55.|Câbler les bornes correctement.|
||LCP incompatible (LCP du VLT<sup>®</sup><br>2800 ou 5000/6000/8000/ FCD<br>ou FCM)|–|Utiliser uniquement le LCP 101 (P/N<br>130B1124) ou le LCP 102 (P/N 130B1107).|
||Mauvais réglage du contraste|–|Appuyer sur [Status] et sur les flèches<br>[▲]/[▼] pour ajuster le contraste.|
||L’affichage (LCP) est défectueux|Faire un test en utilisant un LCP différent.|Remplacer le LCP ou le câble de<br>connexion défectueux.|
||Panne de l’alimentation de la<br>tension interne ou SMPS<br>défectueuse|–|Contacter le fournisseur.|
|Affichage<br>intermittent|Alimentation (SMPS) en<br>surcharge en raison d’un<br>câblage de commande<br>incorrect ou d’une panne dans<br>le variateur de fréquence|Pour remédier à un problème lié au câblage<br>de commande, débrancher tous les câbles de<br>commande en retirant les borniers.|Si l’affichage reste allumé, le problème<br>provient du câblage de commande.<br>Inspecter le câblage pour détecter des<br>courts-circuits ou des branchements<br>incorrects. Si l’affichage continue à<br>clignoter, suivre la procédure indiquée<br>pourAffichage obscur/inactif.|

<span id="page-105"></span>

|**Symptôme**<br>|**Cause possible**<br>|**Test**<br>i|**Solution**<br>|
|---|---|---|---|
|Moteur ne<br>fonctionnant<br>pas|Interrupteur secteur ouvert ou<br>raccordement du moteur<br>manquant|Vérifier si le moteur est raccordé et si la<br>connexion n’est pas interrompue par un<br>interrupteur secteur ou un autre dispositif.|Raccorder le moteur et inspecter l’inter-<br>rupteur secteur.|
||Pas d’alimentation secteur avec<br>la carte d’option 24 V CC|Si l’affichage fonctionne mais sans sortie,<br>vérifier que l’alimentation secteur est bien<br>appliquée au variateur de fréquence.|Appliquer une tension secteur.|
||Arrêt LCP|Vérifier si la touche [Off] a été enfoncée.|Appuyer sur [Auto On] ou [Hand On]<br>(selon le mode d’exploitation).|
||Signal de démarrage absent<br>(veille)|Vérifier que leparamétre 5-10 Terminal 18<br>Digital Inputest bien réglé pour la borne 18.<br>Utiliser le réglage par défaut.|Appliquer un signal de démarrage valide.|
||Signal de roue libre du moteur<br>actif (en roue libre)|Vérifier que leparamétre 5-12 Terminal 27<br>Digital Inputest bien réglé pour la borne 27<br>(utiliser le réglage par défaut).|Appliquer 24 V à la borne 27 ou<br>programmer cette borne sur[0] Inactif.|
||Source du signal de référence<br>erronée|Vérifier le signal de référence :<br>**•** <sup>Local</sup><br>**•** <sup>Référence distante ou bus ?</sup><br>**•** <sup>Référence prédéfinie active ?</sup><br>**•** <sup>Connexion des bornes correcte ?</sup><br>**•** <sup>Mise à l’échelle des bornes correcte ?</sup><br>**•** <sup>Signal de référence disponible ?</sup>|Programmer les réglages corrects.<br>Contrôler leparamétre 3-13 Reference Site.<br>Régler la référence prédéfinie active dans<br>legroupe de paramètres 3-1* Consignes.<br>Vérifier que le câblage est correct. Vérifier<br>la mise à l’échelle des bornes. Vérifier le<br>signal de référence.|
|Moteur<br>tournant dans|Limite de rotation du moteur|Vérifier que leparamétre 4-10 Motor Speed<br>Directionest correctement programmé.|Programmer les réglages corrects.|
|le mauvais<br>sens|Signal d’inversion actif|Vérifier si un ordre d’inversion est programmé<br>pour la borne augroupe de paramètres 5-1*<br>Entrées digitales.|Désactiver le signal d’inversion.|
||Connexion des phases moteur<br>incorrecte|–|Voir lechapitre 7.3.1 Avertissement -<br>Démarrage du moteur.|
|Moteur<br>n’atteignant<br>pas la vitesse<br>maximale|Limites de fréquence mal<br>réglées|Vérifier les limites de sortie au<br>paramétre 4-13 Motor Speed High Limit [RPM],<br>auparamétre 4-14 Motor Speed High Limit [Hz]<br>et auparamétre 4-19 Max Output Frequency.|Programmer des limites correctes.|
||Signal d’entrée de référence<br>incorrectement mis à l’échelle|Vérifier la mise à l’échelle du signal d’entrée<br>de référence dans legroupe de paramètres<br>6-0* Mode E/S ana.et legroupe de paramètres<br>3-1* Consignes.|Programmer les réglages corrects.|
|Vitesse du<br>moteur<br>instable|Réglages des paramètres<br>éventuellement incorrects|Vérifier les réglages de tous les paramètres du<br>moteur, y compris tous les réglages de<br>compensation du moteur. Pour le fonction-<br>nement en boucle fermée, contrôler les<br>réglages du PID.|Vérifier les réglages dugroupe de<br>paramètres 1-6* Proc.dépend. charge. Pour<br>le fonctionnement en boucle fermée,<br>contrôler les réglages dugroupe de<br>paramètres 20-0* Retour.|
|Le moteur<br>tourne de<br>façon<br>irrégulière|Surmagnétisation possible|Rechercher les réglages incorrects du moteur<br>dans tous les paramètres du moteur.|Vérifier les réglages du moteur dans les<br>groupes de paramètres1-2* Données<br>moteur, 1-3* Données av. moteuret1-5*<br>Proc.indép.charge.|
|Le moteur ne<br>freine pas|Éventuels réglages incorrects<br>au niveau des paramètres de<br>freinage. Il est possible que les<br>rampes de décélération soient<br>trop courtes.|Vérifier les paramètres de freinage. Vérifier les<br>réglages du temps de rampe.|Vérifier lesgroupes de paramètres 2-0*<br>Frein-CCet3-0* Limites de réf.|

<span id="page-106"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Symptôme</strong></th><th><strong>Cause possible</strong></th><th><strong>Test</strong></th><th><strong>Solution</strong></th></tr>
<tr><td rowspan="3">Fusibles de puissance ouverts</td><td>Court-circuit entre phases</td><td>Court-circuit entre phases du moteur ou du panneau. Rechercher de possibles courts-circuits sur les phases du moteur et du panneau.</td><td>Éliminer les courts-circuits détectés.</td></tr>
<tr><td>Surcharge moteur</td><td>Le moteur est en surcharge pour l’application.</td><td>Eﬀectuer un test de démarrage et vériﬁer que le courant du moteur ﬁgure dans les spéciﬁcations. Si le courant du moteur dépasse le courant de pleine charge de la plaque signalétique, le moteur ne peut fonctionner qu’avec une charge réduite. Examiner les spéciﬁcations pour l’appli-cation.</td></tr>
<tr><td>Connexions desserrées</td><td>Procéder à une vériﬁcation avant le démarrage pour rechercher les éventuelles connexions desserrées.</td><td>Serrer les connexions desserrées.</td></tr>
<tr><td rowspan="2">Déséquilibre du courant secteur supérieur à<br>3 %</td><td>Problème lié à l’alimentation secteur (voir la description de l’alarme 4, Perte phase s.)</td><td>Décaler les ﬁls d’alimentation d’entrée d’une position : A vers B, B vers C, C vers A.</td><td>Si le déséquilibre de la colonne suit le ﬁl, il s’agit d’un problème de puissance. Contrôler l’alimentation secteur.</td></tr>
<tr><td>Problème lié au variateur de fréquence</td><td>Décaler les ﬁls d’alimentation d’entrée d’une position sur le variateur de fréquence : A vers B, B vers C, C vers A.</td><td>Si le déséquilibre de colonne reste sur la même borne d’entrée, il s’agit d’un problème dans le variateur de fréquence. Contacter le fournisseur.</td></tr>
<tr><td rowspan="2">Déséquilibre du courant du moteur supérieur à<br>3 %</td><td>Problème avec le moteur ou le câblage du moteur</td><td>Décaler les câbles du moteur de sortie d’une position : U vers V, V vers W, W vers U.</td><td>Si le déséquilibre de la colonne suit le ﬁl, le problème se trouve dans le moteur ou le câblage du moteur. Vériﬁer le moteur et le câblage du moteur.</td></tr>
<tr><td>Problème lié au variateur de fréquence</td><td>Décaler les câbles du moteur de sortie d’une position : U vers V, V vers W, W vers U.</td><td>Si le déséquilibre de la colonne reste sur la même borne de sortie, il existe un problème dans l’unité. Contacter le fournisseur.</td></tr>
<tr><td>Le variateur de fréquence présente des problèmes d’accélération</td><td>Les données du moteur n’ont pas été correctement saisies</td><td>Si des avertissements ou des alarmes se produisent, consulter le chapitre 9.5 Liste des avertissements et alarmes.<br>Vériﬁer que les données du moteur ont été correctement saisies.</td><td>Augmenter le temps de rampe d’accélé-ration au paramétre 3-41 Temps d'accél. rampe 1. Augmenter la limite de courant au paramétre 4-18 Limite courant. Augmenter la limite de couple au paramétre 4-16 Mode moteur limite couple.</td></tr>
<tr><td>Le variateur de fréquence présente des problèmes de décélération</td><td>Les données du moteur n’ont pas été correctement saisies</td><td>Si des avertissements ou des alarmes se produisent, consulter le chapitre 9.5 Liste des avertissements et alarmes.<br>Vériﬁer que les données du moteur ont été correctement saisies.</td><td>Augmenter le temps de rampe de décélé-ration au paramétre 3-42 Temps décél. rampe 1. Activer le contrôle de surtension au paramétre 2-17 Contrôle Surtension.</td></tr>
</table>
</div>

**Tableau 9.5 Dépannage**

<span id="page-107"></span>
