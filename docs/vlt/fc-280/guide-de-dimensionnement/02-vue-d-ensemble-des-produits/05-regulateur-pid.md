# 2.5 Régulateur PID

## 2.5.1 Régulateur PID de vitesse

|**Paramétre 1-00 Mode Config.**|**Paramétre 1-01 Principe Contrôle Moteur**<br>**U/f**|**VVC**<sup>**+**</sup>|
|---|---|---|
|[1] Boucle fermée vit.|Indisponible<sup>1)</sup>|Actif|

**Tableau 2.6 Configurations de contrôle, commande de vitesse active**

1) « Indisponible » signifie que le mode spécifique n'est absolument pas disponible.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Paramétre 1-00 Mode Conﬁg.</strong></th><th colspan="2"><strong>Paramétre 1-01 Principe Contrôle Moteur</strong></th></tr>
<tr><td><strong>U/f</strong></td><td><strong>VVC<sup>+</sup></strong></td></tr>
<tr><td>[1] Boucle fermée vit.</td><td>Indisponible<sup>1)</sup></td><td>Actif</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th colspan="2"><strong>Description de la fonction</strong></th></tr>
<tr><td>Paramétre 7-00 PID vit.source ret.</td><td colspan="2">Sélectionner l'entrée qui fournit le signal de retour au régulateur PID de vitesse.</td></tr>
<tr><td>Paramétre 7-02 Speed PID Proportional Gain</td><td colspan="2">Plus la valeur est élevée, plus le contrôle est rapide. Cependant, une valeur trop élevée peut entraîner des oscillations.</td></tr>
<tr><td>Paramétre 7-03 PID vit.tps intég.</td><td colspan="2">Élimine l'erreur de vitesse en état stable. Des valeurs plus basses impliquent une réaction plus rapide. Cependant, une valeur trop faible peut entraîner des oscillations.</td></tr>
<tr><td>Paramétre 7-04 PID vit.tps diﬀ.</td><td colspan="2">Fournit un gain proportionnel à la vitesse de modiﬁcation du signal de retour. Le réglage de ce paramètre sur 0 désactive le diﬀérenciateur.</td></tr>
<tr><td>Paramétre 7-05 PID vit.limit gain D</td><td colspan="2">Dans le cas d'une application, pour laquelle la référence ou le retour change très vite, d'où un changement rapide de l'erreur, le diﬀérenciateur peut rapidement devenir trop dominant. Cela provient du fait qu'il réagit aux changements au niveau de l'écart. Plus l'écart change rapidement, plus le gain diﬀérentiel est important. Il est donc possible de limiter le gain diﬀérentiel de manière à pouvoir régler un temps de dérivée raisonnable en cas de modiﬁcations lentes et un gain raisonnablement rapide en cas de modiﬁcations rapides.</td></tr>
<tr><td rowspan="6">Paramétre 7-06 PID vit.tps ﬁltre</td><td colspan="2">Un ﬁltre passe-bas atténue les oscillations du signal de retour et améliore la stabilité de l'état. Un temps de ﬁltre trop important risque cependant de détériorer la performance dynamique du régulateur PID de vitesse.<br>Réglages pratiques du paramétre 7-06 Speed PID Lowpass Filter Time à partir du nombre d'impulsions par tour du codeur (PPR) :</td></tr>
<tr><td><strong>Codeur PPR</strong></td><td><strong>Paramétre 7-06 PID vit.tps ﬁltre</strong></td></tr>
<tr><td>512</td><td>10 ms</td></tr>
<tr><td>1024</td><td>5 ms</td></tr>
<tr><td>2048</td><td>2 ms</td></tr>
<tr><td>4096</td><td>1 ms</td></tr>
</table>
</div>

**Tableau 2.7 Paramètres de commande de vitesse**

## Exemple de programmation de la commande de vitesse

Dans cet exemple, le régulateur PID de vitesse est utilisé pour maintenir une vitesse de moteur constante indépendamment des variations de charge sur le moteur. La vitesse requise du moteur est réglée via un potentiomètre raccordé à la borne 53. La plage de vitesse est comprise entre 0 et 1500 tr/min correspondant à 0-10 V sur le potentiomètre. Le démarrage et l'arrêt sont commandés par un commutateur raccordé à la borne 18. Le régulateur PID de vitesse surveille le régime effectif du moteur à l'aide d'un codeur incrémental 24 V (HTL) comme signal de retour. Le capteur du signal de retour est un codeur (1024 impulsions par tour) raccordé aux bornes 32 et 33. La plage de fréquences d'impulsion aux bornes 32 et 33 est 4 Hz-32 kHz.

<span id="page-31"></span>

![](../_img/p0031-03.png){width=302px}

**Illustration 2.22 Programmation de la commande de vitesse**

**Suivre les étapes indiquées dans le Tableau 2.8 pour programmer la commande de vitesse (voir l'explication des réglages dans le Guide de programmation).**

Le Tableau 2.8 suppose que tous les autres paramètres et commutateurs conservent leur réglage par défaut.

|**Fonction**|**Numéro de paramètre**|**Réglage**|
|---|---|---|
|1) Veiller à ce que le moteur fonctionne correctement. Procéder comme suit :|||
|Régler les paramètres du moteur conformément aux<br>données de la plaque signalétique.|Groupe de par.1-2*<br>Données moteur|Tel que spécifié par la plaque signalétique du<br>moteur.|
|Effectuer une AMA.|Paramétre 1-29 Automatic<br>Motor Adaption (AMA)|[1] AMA activée compl.|
|2) Vérifier que le moteur fonctionne et que le codeur est co|i          rrectement raccordé. Procéd|i            er comme suit :|
|Appuyer sur [Hand On]. Vérifier que le moteur fonctionne<br>et noter son sens de rotation (qui sera donc le sens<br>positif).||Définir une référence positive.|
|3) Veiller à ce que les limites du variateur de fréquence soie i|nt définies à des valeurs sûr|i    es.|
|Définir des limites acceptables pour les références.|Paramétre 3-02 Minimum<br>Reference|0|
||Paramétre 3-03 Maximum<br>Reference|50|
|Vérifier que les réglages des rampes correspondent aux<br>capacités du variateur et aux spécifications de fonction-|Paramétre 3-41 Ramp 1<br>Ramp Up Time|Réglage par défaut|
|nement autorisées de l’application.|Paramétre 3-42 Ramp 1<br>Ramp Down Time|Réglage par défaut|
|Définir des limites acceptables pour la vitesse et la<br>fréquence du moteur.|Paramétre 4-12 Motor<br>Speed Low Limit [Hz]|0 Hz|
||Paramétre 4-14 Motor<br>Speed High Limit [Hz]|50 Hz|
||Paramétre 4-19 Max<br>Output Frequency|60 Hz|
|4) Configurer la commande de vitesse et sélectionner le pri|i        ncipe de contrôle du moteur|i             :|

<span id="page-32"></span>

## Vue d'ensemble des produits

## VLT<sup>®</sup> Midi Drive FC 280

|Activation de la commande de vitesse|Paramétre 1-00 Configu-<br>ration Mode|[1] Boucle fermée vit.|
|---|---|---|
|Sélection du principe de contrôle du moteur|Paramétre 1-01 Motor<br>Control Principle|[1] VVC<sup>+</sup>|
|5) Configurer la référence et la mettre à l’échelle par rapport|i          à la commande de vitesse|i               :|
|Définir l'entrée ANA 53 comme source de référence.|Paramétre 3-15 Reference 1<br>Source|Inutile (par défaut)|
|Metre à l'échelle l'entrée analogique 53 de 0 Hz (0 V) à 50<br>Hz (10 V).|Groupe de paramètres 6-1*<br>Entrée ANA 1|Inutile (par défaut)|
|6) Configurer le signal du codeur 24 V HTL comme signal de|i           retour pour la commande|i               du moteur et de la vitesse :|
|Définir les entrées digitales 32 et 33 comme entrées du<br>codeur.|Paramétre 5-14 Terminal<br>32 Digital Input|[82] Entrée codeur B|
||Paramétre 5-15 Terminal<br>33 Digital Input|[83] Entrée codeur A|
|Choisir la borne 32/33 comme signal de retour PID de<br>vitesse.|Paramétre 7-00 Speed PID<br>Feedback Source|[1] Codeur 24 V|
|7) Régler les paramètres du régulateur PID de vitesse :|||
|Consulter si nécessaire les consignes de réglage ou<br>procéder au réglage manuel.|Groupe de par. 7-0* PID<br>vit.régul.||
|8) Terminer :|||
|Enregistrer le réglage des paramètres sur le LCP afin de les<br>conserver.|Paramétre 0-50 Copie LCP|[1] Lect.PAR.LCP|

**Tableau 2.8 Ordre de programmation du régulateur PID de vitesse**

<span id="page-33"></span>

## 2.5.2 Régulateur PID de process

Le régulateur PID de process peut servir à contrôler les paramètres de l'application mesurés par un capteur (p. ex. pression, température, débit) et affectés par le moteur raccordé par l'intermédiaire d'une pompe, d'un ventilateur ou d'autres appareils connectés.

Le Tableau 2.9 répertorie les configurations où le contrôle de process est possible. Se reporter au chapitre 2.3 Structures de contrôle pour l'activation de la commande de vitesse.

|**Paramétre 1-00 Configuration Mode**|**Paramétre 1-01 Motor Control Principle**|
|---|---|
||**U/f**<br>**VVC**<sup>**+**</sup>|
|[3] Boucle fermée|Boucle fermée<br>Boucle fermée|

**Tableau 2.9 Configuration de la commande**

**AVIS!**

**Le régulateur PID de process fonctionne avec la valeur de paramètre par défaut mais l'ajustement des paramètres est fortement recommandé afin d'optimiser le rendement du contrôle de l'application.**

![](../_img/p0033-10.png){width=641px}

*Illustration 2.23 Diagramme du régulateur PID de process*

<span id="page-34"></span>

## 2.5.3 Paramètres pertinents du contrôle de process

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Description de la fonction</strong></th></tr>
<tr><td>Paramétre 7-20 Process CL Feedback 1 Resource</td><td>Sélectionner la source (entrée analogique ou impulsions) qui fournit le signal de retour au régulateur PID de process.</td></tr>
<tr><td>Paramétre 7-22 Process CL Feedback 2 Resource</td><td>En option : déterminer si le régulateur PID de process doit obtenir un signal de retour supplémentaire (et en spéciﬁer la source). Si une source de retour supplémentaire est sélectionnée, les deux signaux de retour sont ajoutés avant d'être utilisés dans le régulateur PID de process.</td></tr>
<tr><td>Paramétre 7-30 Process PID Normal/ Inverse Control</td><td>Sous [0] Normal, le contrôle de process répond par une augmentation de la vitesse du moteur si le signal de retour est inférieur à la référence. Sous [1] Inverse, le contrôle de process répond par une vitesse décroissante.</td></tr>
<tr><td>Paramétre 7-31 Process PID Anti Windup</td><td>La fonction anti-saturation implique l'initialisation de l'intégrateur à une fréquence corres-pondant à la fréquence de sortie actuelle lorsqu'une limite de fréquence ou de couple est atteinte. Cela empêche l'intégration d'un écart qui ne peut pas être compensé par un changement de vitesse. Désactiver cette fonction en sélectionnant [0] Inactif.</td></tr>
<tr><td>Paramétre 7-32 Process PID Start Speed</td><td>Dans certaines applications, un temps long s'écoule avant d'atteindre la vitesse/le point de consigne requis. Dans ces applications, régler une vitesse de moteur ﬁxe sur le variateur de fréquence avant d'activer le contrôle de process peut présenter un avantage. Déﬁnir une vitesse de moteur ﬁxe en réglant une valeur de démarrage de process PID (vitesse) au paramétre 7-32 Process PID Start Speed.</td></tr>
<tr><td>Paramétre 7-33 Process PID Proportional Gain</td><td>Plus la valeur est élevée, plus le contrôle est rapide. Cependant, une valeur trop élevée peut entraîner des oscillations.</td></tr>
<tr><td>Paramétre 7-34 Process PID Integral Time</td><td>Élimine l'erreur de vitesse en état stable. Une valeur plus basse implique une réaction plus rapide. Cependant, une valeur trop faible peut entraîner des oscillations.</td></tr>
<tr><td>Paramétre 7-35 Process PID Diﬀerentiation Time</td><td>Fournit un gain proportionnel à la vitesse de modiﬁcation du signal de retour. Le réglage de ce paramètre sur 0 désactive le diﬀérenciateur.</td></tr>
<tr><td>Paramétre 7-36 Process PID Diﬀ. Gain Limit</td><td>Dans le cas d'une application, pour laquelle la référence ou le retour change très vite, d'où un changement rapide de l'erreur, le diﬀérenciateur peut rapidement devenir trop dominant. Cela provient du fait qu'il réagit aux changements au niveau de l'écart. Plus l'écart change rapidement, plus le gain diﬀérentiel est important. Il est donc possible de limiter le gain diﬀérentiel de manière à pouvoir régler un temps de dérivée raisonnable en cas de modiﬁcations lentes.</td></tr>
<tr><td>Paramétre 7-38 Process PID Feed Forward Factor</td><td>Pour les applications dans lesquelles il existe une corrélation acceptable (et quasiment linéaire) entre la référence de process et la vitesse du moteur nécessaire à l'obtention de cette référence, utiliser le facteur d'anticipation pour obtenir une meilleure performance dynamique du régulateur PID de process.</td></tr>
<tr><td><strong>•</strong> <sup>Paramétre 5-54 Pulse Filter Time Constant</sup> #29 (borne impulsions 29)<br><strong>•</strong> <sup>Paramétre 5-59 Pulse Filter Time Constant</sup> #33 (borne impulsions 33)<br><strong>•</strong> <sup>Paramétre 6-16 Terminal 53 Filter Time</sup> Constant (borne analogique 53)<br><strong>•</strong> <sup>Paramétre 6-26 Terminal 54 Filter Time</sup> Constant (borne analogique 54)</td><td>En cas d'oscillation du signal de retour de courant/tension, utiliser un ﬁltre passe-bas pour amortir ces oscillations. La constante de temps du ﬁltre d'impulsions est l'expression de la limite de vitesse des ondulations présentes sur le signal de retour.<br>Exemple : si le ﬁltre passe-bas a été réglé sur 0,1 s, la limite de vitesse est de 10 rad/s (réciproque de 0,1 s), ce qui correspond à (10/(2 x π)) = 1,6 Hz. Cela signiﬁe que tous les courants/tensions déviant de plus de 1,6 oscillation par seconde sont atténués par le ﬁltre. La commande ne porte que sur un signal de retour dont la fréquence (vitesse) varie de moins de 1,6 Hz.<br>Le ﬁltre passe-bas améliore la stabilité de l'état mais la sélection d'un temps de ﬁltre trop important détériore la performance dynamique du régulateur PID de process.</td></tr>
</table>
</div>

**Tableau 2.10 Paramètres du contrôle de process**

<span id="page-35"></span>

## 2.5.4 Exemple de régulateur PID de process

L'Illustration 2.24 est un exemple de régulateur PID de process utilisé dans une installation de ventilation :

![](../_img/p0035-05.png){width=296px}

**Illustration 2.24 Régulateur PID de process dans une installation de ventilation**

Dans une installation de ventilation, la température peut être réglée entre -5 et 35 °C (23–95 °F) avec un potentiomètre de 0 à 10 V. Utilise le contrôle de process pour maintenir la température à un niveau défini constant.

Il s'agit d'une commande inverse, ce qui signifie que lorsque la température monte, la vitesse du ventilateur augmente afin de livrer davantage d'air. Lorsque la température baisse, la vitesse diminue. Le transmetteur utilisé est un capteur thermique dont la plage de service va de -10 à +40 °C (14–104 °F), 4–20 mA.

![](../_img/p0035-09.png){width=298px}

**Illustration 2.25 Transmetteur à deux fils**

1. Démarrage/arrêt via commutateur raccordé à la borne 18

2. Référence de température via potentiomètre (-5 à 35 °C (23–95 °F), 0 à 10 V CC) raccordé à la borne 53.

3. Signal de retour de température via transmetteur (-10 à 40 °C (14–104 °F), 4 à 20 mA) raccordé à la borne 54.

|**Fonction**|**Numéro de**<br>**paramètre**|**Réglage**|
|---|---|---|
|Initialiser le variateur de fréquence.|Paramétre 14-2<br>2 Mod. exploi-<br>tation|[2] Initialisation– Mettre hors tension, puis sous tension – Appuyer<br>sur reset.|
|1) Régler les paramètres du moteur :|||
|Régler les paramètres du moteur conformément<br>aux données de la plaque signalétique.|Groupe de<br>paramètres<br>1-2* Données<br>moteur|Comme indiqué sur la plaque signalétique du moteur.|
|Effectuer une AMA complète.|Paramétre 1-29<br>Adaptation<br>auto. au<br>moteur (AMA)|[1] AMA activée compl.|

2) Vérifier que le moteur tourne dans le bon sens. Lorsque le moteur est connecté au variateur de fréquence avec un ordre de phase direct tel que U-U, V-V, W-W, l'arbre moteur tourne habituellement dans le sens horaire, si l'on observe l'extrémité de l'arbre. Appuyer sur [Hand On]. Vérifier la direction de l'arbre en appliquant une référence manuelle.

<span id="page-36"></span>

## Vue d'ensemble des produits

## VLT<sup>®</sup> Midi Drive FC 280

|**Fonction**|**Numéro de**|**Réglage**|
|---|---|---|
||**paramètre**||
|Si le moteur tourne à l'inverse du sens requis :<br>1. Changer le sens du moteur au<br>paramétre 4-10 Motor Speed Direction.|Paramétre 4-10<br>Direction vit.<br>moteur|Sélectionner le bon sens de l'arbre moteur.|
|2. Mettre hors tension et attendre que le circuit<br>intermédiaire soit déchargé.<br>3. Intervertir deux des phases moteur.|||
|Régler le mode de configuration.|Paramétre 1-00<br>Mode Config.|[3] Process.|
|3) Régler la configuration des références, c.-à-d. la p<br>de paramètres 6-** E/S ana.|i     lage d'utilisation|i       des références. Mettre à l'échelle l'entrée analogique dans legroupe|
|Définir les unités de référence/retour.<br>Définir la référence minimum (10°C (50°F)).<br>Définir la référence maximale (80°C (176°F)).<br>Si la valeur définie est déterminée à partir d'une<br>valeur prédéfinie (paramètre de tableau), régler les<br>autres sources de référence sur[0] Pas de fonction.|Paramétre 3-01<br>Reference/<br>Feedback Unit<br>Paramétre 3-02<br>Minimum<br>Reference<br>Paramétre 3-03<br>Maximum<br>Reference<br>Paramétre 3-10<br>Preset<br>Reference|[60]°C, unité à afficher.<br>-5°C (23°F).<br>35°C (95°F).<br>[0] 35 %.<br>_Ré f_=<br>_Par_. 3 ′ 10<br>0<br>100<br> ×<br>_Par_. 3 ′ 03<br>′<br>_par_. 3 ′ 02<br>= 24, 5°_C_<br>DuParamétre 3-14 Réf.prédéf.relativeauparamétre 3-18 Echelle<br>réf.relative [0] = Pas de fonction|
|4) Régler les limites du variateur de fréquence :|||
|Régler les temps de rampe sur une valeur<br>appropriée telle que 20 s.|Paramétre 3-41<br>Ramp 1 Ramp<br>Up Time<br>Paramétre 3-42<br>Ramp 1 Ramp<br>Down Time|20 s<br>20 s|
|Régler les limites de vitesse min.<br>Régler la limite max. de la vitesse du moteur.<br>Régler la fréquence de sortie maximum.|Paramétre 4-12<br>Motor Speed<br>Low Limit [Hz]<br>Paramétre 4-14<br>Motor Speed<br>High Limit [Hz]<br>Paramétre 4-19<br>Max Output<br>Frequency|10 Hz<br>50 Hz<br>60 Hz|
|Définir leparamétre 6-19 Terminal 53 modeet lepar|amétre 6-29 Terminal 54 modesur le mode tension ou courant.||
|5) Mettre à l'échelle les entrées analogiques utilisées pour la référence et le signal de retour :|||

<span id="page-37"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Numéro de paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>Régler la basse tension de la borne 53.<br>Régler la haute tension de la borne 53.<br>Régler la valeur de retour basse de la borne 54. Régler la valeur de retour haute de la borne 54. Déﬁnir la source du retour.</td><td>Paramétre 6-10 Terminal 53 Low Voltage Paramétre 6-11 Terminal 53 High Voltage Paramétre 6-24 Terminal 54 Low Ref./Feedb. Value Paramétre 6-25 Terminal 54 High Ref./Feedb. Value Paramétre 7-20 Process CL Feedback 1 Resource</td><td>0 V<br>10 V<br>-5 °C (23 °F)<br>35 °C (95 °F)<br>[2] Entrée ANA 54</td></tr>
<tr><td colspan="3">6) Réglages PID basiques :</td></tr>
<tr><td>Process PID, contrôle normal/inversé</td><td>Paramétre 7-30 Process PID Normal/Inverse Control</td><td>[0] Normal</td></tr>
<tr><td>Anti-saturation du process PID</td><td>Paramétre 7-31 Process PID Anti Windup</td><td>[1] Actif</td></tr>
<tr><td>Vitesse de démarrage du process PID.</td><td>Paramétre 7-32 PID proc./Fréq.dém.</td><td>300 RPM</td></tr>
<tr><td>Enregistrer les paramètres sur le LCP.</td><td>Paramétre 0-50 Copie LCP</td><td>[1] Lect.PAR.LCP</td></tr>
</table>
</div>

**Tableau 2.11 Exemple de configuration du régulateur PID de process**

## 2.5.5 Optimisation du contrôleur de process

Après avoir configuré les réglages de base comme décrit dans le chapitre 2.5.5 Ordre de programmation, optimiser le gain proportionnel, le temps d'action intégrale et le temps de dérivée (paramétre 7-33 Process PID Proportional Gain, paramétre 7-34 Process PID Integral Time et paramétre 7-35 Process PID Differentiation Time). Pour la plupart des process, utiliser la procédure suivante :

1. Démarrer le moteur.

2. Régler le paramétre 7-33 Process PID Proportional Gain sur 0,3 et l'augmenter jusqu'à ce que le signal de retour commence, à nouveau, à varier de manière continue. Diminuer la valeur jusqu'à ce que le signal de retour soit stabilisé. Diminuer le gain proportionnel de 40-60 %.

3. Régler le paramétre 7-34 Process PID Integral Time sur 20 s et diminuer la valeur jusqu'à ce que le signal de retour commence, à nouveau, à varier de manière continue. Augmenter le temps d'action intégrale jusqu'à ce que le signal de retour se stabilise, suivi d'une augmentation de 15-50 %.

4. N'utiliser le paramétre 7-35 Process PID Differentiation Time que pour les systèmes à action rapide (temps de dérivée). La valeur caractéristique correspond à quatre fois le temps d'action intégrale défini. Utiliser le différenciateur une fois que les réglages du gain proportionnel et du temps d'action intégrale ont été entièrement optimisés. Veiller à ce que les oscillations du signal de retour soient suffisamment atténuées par le filtre passe-bas.

<span id="page-38"></span>

**AVIS!**

**Si nécessaire, il est possible d'activer plusieurs fois démarrage/arrêt de manière à provoquer un changement du signal de retour.**

## 2.5.6 Méthode de réglage de Ziegler Nichols

Pour ajuster les régulateurs PID du variateur de fréquence, Danfoss recommande la méthode de réglage de Ziegler Nichols.

![](../_img/p0038-07.png){width=307px}

**AVIS!**

**Ne pas utiliser la méthode de réglage de Ziegler Nichols dans les applications qui pourraient être endommagées par les oscillations créées par des réglages de contrôle marginalement stables.**

Les critères de réglage des paramètres reposent sur l'évaluation du système à la limite de la stabilité plutôt que sur une réponse graduelle. Augmenter le gain proportionnel jusqu'à ce que des oscillations continues soient observées (telles que mesurées sur le signal de retour), c.à-d. jusqu'à ce que le système devienne marginalement stable. Le gain correspondant (Ku), appelé gain ultime, est le gain pour lequel l'oscillation est obtenue. La période d'oscillation (Pu) (appelée période ultime) est déterminée conformément aux indications de l'Illustration 2.26 et doit être mesurée lorsque l'amplitude de l'oscillation est faible.

**Illustration 2.26 Système marginalement stable**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Type de contrôle</strong></th><th><strong>Gain propor-tionnel</strong></th><th><strong>Temps intégral</strong></th><th><strong>Temps de dérivée</strong></th></tr>
<tr><td>Contrôle PI</td><td>0,45 x Ku</td><td>0,833 x Pu</td><td>–</td></tr>
<tr><td>Contrôle strict PID</td><td>0,6 x Ku</td><td>0,5 x Pu</td><td>0,125 x Pu</td></tr>
<tr><td>Dépassement PID</td><td>0,33 x Ku</td><td>0,5 x Pu</td><td>0,33 x Pu</td></tr>
</table>
</div>

**Tableau 2.12 Réglage de Ziegler Nichols pour le régulateur**

1. Ne sélectionner que le contrôle proportionnel, ce qui signifie que le temps intégral est réglé sur la valeur maximale, tandis que le temps de dérivée est sur 0.

2. Augmenter la valeur du gain proportionnel jusqu’à ce que le point d’instabilité soit atteint (oscillations soutenues). La valeur critique du gain, Ku, est atteinte.

3. Mesurer la période d’oscillation pour obtenir la constante de temps critique, Pu.

4. Utiliser le Tableau 2.12 pour calculer les paramètres nécessaires du régulateur PID.

L'opérateur peut réitérer les réglages finaux du régulateur afin d'obtenir un contrôle satisfaisant.

<span id="page-39"></span>
