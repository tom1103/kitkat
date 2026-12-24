# 6.24 Groupe de paramètres 24- Fonct. application 2

## 6.24.1 24-0* Mode incendie

**ATTENTION**

#### BLESSURES ET DOMMAGES À L’ÉQUIPEMENT

Le variateur n’est qu’un seul composant du système HVAC. Le bon fonctionnement du mode incendie dépend de la conception et de la sélection appropriées des composants du système. Les systèmes de ventilation fonctionnant dans des applications liées à la sécurité des personnes doivent être homologués par les services locaux de protection contre l’incendie. La noninterruption du variateur en raison du fonctionnement du mode incendie risque de provoquer une surpression et d’endommager le système et ses composants, à savoir registres et conduits d’air. Le variateur lui-même risque d’être endommagé, d’entraîner des dommages et/ou de provoquer un incendie. Lorsque le variateur est programmé en mode incendie, Danfoss n’assume aucune responsabilité concernant les erreurs, dysfonctionnements, blessures corporelles ou dommages causés au variateur lui-même ou à ses composants, de même qu’aux systèmes HVAC ou à leurs composants ou à tout autre élément du système. La garantie de Danfoss est uniquement affectée ou réduite si une alarme critique se produit pendant le fonctionnement en mode incendie, et le variateur est programmé pour continuer même si le système HVAC finit par être endommagé.

- S’assurer que les bons composants sont sélectionnés pour garantir que la conception est adaptée au mode incendie.

- S’assurer que les services locaux de protection contre l’incendie ont approuvé toutes les applications liées à la sécurité des personnes.

<span id="page-541"></span>

Si des alarmes critiques ont été activées pendant le fonctionnement en mode incendie, le variateur indique que les performances et la durée de vie prévue peuvent être affectées (avertissement 280), et une inspection peut être nécessaire pour garantir un fonctionnement maximal dans une nouvelle situation critique.

#### Contexte

Le mode incendie est utilisé dans les situations critiques lorsqu’il est impératif que le moteur continue à fonctionner, quelles que soient les fonctions de protection normale du variateur. Il peut s’agir de ventilateurs d’aération dans les tunnels ou les cages d’escaliers par exemple, où le fonctionnement continu des ventilateurs facilite l’évacuation sûre du personnel et la protection des stocks en cas d’incendie. Certaines options de la fonction mode incendie permettent de ne pas tenir compte des conditions d’alarme et d’arrêt et de laisser ainsi le moteur fonctionner sans interruption.

#### Activation

Le mode incendie peut être activé via une entrée digitale et/ou via le réseau de bus de terrain. En cas d’activation numérique, les niveaux de signal normal ou inversé peuvent être sélectionnés comme signaux fixes continus ou comme activation par impulsion de déclenchement pour s’adapter à l’ensemble du système de protection contre l’incendie. Il peut fonctionner en boucle ouverte avec jusqu’à huit vitesses prédéfinies différentes ou en boucle fermée avec une référence de signal externe et une source du retour. Voir le _groupe de paramètres 5-1* Entrées digitales_ , le paramètre 24-06 Source réf. mode incendie, le paramètre 24-07 Source retour mode incendie et le paramètre 24-43 Fire Mode Signal Operation.

#### Messages affichés

Lorsque le mode incendie est activé, l’affichage indique un message d’état _Mode incendie_ et un avertissement _Mode incendie_ . Une fois le mode incendie désactivé, les messages d’état disparaissent et l’avertissement est remplacé par l’avertissement _M incend. a été actif_ .

- Pour les versions logicielles antérieures à 5.41, ce message ne peut être réinitialisé que par une mise hors tension puis sous tension du variateur. Si une alarme affectant la garantie (voir paramètre 24-09 Trait.alarm.mode incendie) se produit lorsque le variateur est actif en mode incendie, l’affichage indique l’avertissement _Hors lim.incendi_ .

- À partir de la version logicielle 5.41, le message est automatiquement réinitialisé sur le LCP une fois que le mode incendie a été désactivé pendant 1 minute.

- À partir de la version logicielle 5.82, un message de mode incendie (avertissement 280, Fire M service need) est inclus. L’avertissement est émis lorsque le variateur a fonctionné en dehors de ses spécifications, ce qui peut affecter les performances et la durée de vie pendant la suppression d’alarmes critiques. Le variateur peut continuer en mode incendie et à nouveau en mode d’exploitation normal. Cependant, avant qu’un fonctionnement normal ne soit possible, un cycle de puissance est nécessaire sur le variateur pour passer en fonction d’auto-vérification et réinitialiser l’alarme verrouillée. Après l’auto-vérification, l’avertissement 280, Fire M service need apparaît pour indiquer qu’une inspection de maintenance est nécessaire pour garantir un fonctionnement sûr si une nouvelle situation critique se produit. L’avertissement 280, Fire M service need peut uniquement être supprimé par une inspection de maintenance Danfoss.

- À partir de la version logicielle 6.01, il existe un commutateur de process spécial dans les paramètres du mode incendie, qui permet de changer lae proces du mode incendie sans modifier le process général. Le LCP indique à la fois le process FM actif et le numéro d’opération de process général. Le commutateur peut être activé via le signal d’entrée et le mot de contrôle du bus de terrain. Le réglage réel du mode incendie peut être consulté au paramètre 0-17 Active Fire Mode Setup. La valeur 0 indique que le variateur fonctionne selon la sélection de process principal, tandis que les valeurs 1-4 indiquent qu’un process de mode incendie défini est sélectionné.

Il est possible de configurer les sorties digitales et les relais pour les message d’état _M incendie actif_ et l’avertissement _M incend. a été actif_ . Voir le _groupe de paramètres 5-3* Sorties digitales_ et le _groupe de paramètres 5-4* Relais_ . On peut également accéder aux messages de mode incendie dans le mot d’avertissement via la communication série. Accéder aux messages d’état _Mode incendie_ via le mot d’état élargi.

<span id="page-542"></span>

**Tableau 52: Messages affichés**

|**Messages**|**Type**|**LCP**|**Messages affi-**<br>**chés**|**Mot d’alarme**<br>**1-3**|**Mot**<br>**d’avertisseme**<br>**nt 2**|**Warning word**<br>**3**|**Mot état**<br>**élargi 2**|
|---|---|---|---|---|---|---|---|
|_W200 Emer-_<br>_gency Mode_|Avertissement|+|+|–|–|+ (bit 7)|+ (bit 25)|
|_W201 Emerg. M_<br>_Was Active_|Avertissement|+|+|–|+ (bit 3)|+ (bit 8)|–|
|_W202 Emerg. M_<br>_Limits Exceeded_|Alarme (jour-<br>nal)|+|+|–|–|+ (bit 9)|+ (bit 27)|
|_W280 Emcy M_<br>_Service War-_<br>_ning_|Alarme (jour-<br>nal)|+|+|–|–|+ (bit 10)|–|
|_W281 Emcy_<br>_OPR unexpec-_<br>_ted_|Avertissement|+|+|–|–|+ (bit 11)|–|

#### Journal

Pour une vue d’ensemble des événements liés au mode incendie, indiquer le journal du mode incendie (voir _groupe de paramètres 18-1* Journal mode incendie_ , ou appuyer sur [ _Alarm Log_ ] sur le LCP. Le journal comporte au maximum les 10 derniers événements. Les alarmes affectant la garantie sont prioritaires par rapport aux deux autres types d’événement.

Seul un partenaire de service Danfoss agréé est autorisé à réinitialiser le journal des alarmes FM. Pour sécuriser la documentation de fonctionnement FM, les 1ères alarmes critiques ne doivent jamais être supprimées.

Les événements suivants sont enregistrés :

- Avertissement 200 – Mode incendie actif.

- Avertissement 201 – Le mode incendie a été actif (est maintenant désactivé).

- Avertissement 202 – Dépassement des limites du mode incendie (couvert par le numéro d’alarme critique activé).

- (Avertissement 280) – Entretien nécessaire du mode incendie.

- (Avertissement 281) – Le mode incendie ne fonctionne pas comme prévu.

Toutes les alarmes critiques survenant pendant l’activation du mode incendie sont enregistrées comme d’habitude, et les alarmes critiques du mode incendie sont enregistrées dans le journal du mode incendie du _groupe de paramètres 18-1* Journal mode incendie_ .

**REMARQUE**

Lors d’un fonctionnement en mode incendie, tous les ordres d’arrêt du variateur sont ignorés, y compris roue libre/lâchage et verrouillage externe. Le clavier est également verrouillé en mode incendie pour éviter toute intervention de l’utilisateur pendant le fonctionnement du système de sécurité. Cependant, si la fonction Safe Torque Off est disponible sur le variateur, celle-ci reste active.

**REMARQUE**

Le mode incendie dispose d’une fonction zéro signal particulière permettant de gérer les entrées de signal analogique perdues utilisées pour la consigne/retour du mode incendie, par exemple pour gérer un câble grillé. La façon dont le mode incendie doit se poursuivre dans ces situations de zéro signal est configurée au paramètre 6-02 Fonction/tempo60 mode incendie. Si la fonction zéro signal est activée, l’avertissement 281, Fire Mode not Working as Expected, est également activé pour permettre à un système redondant de prendre le relais ou d’activer un changement de process. Un avertissement de zéro signal a une priorité plus élevée que l’avertissement _Mode incendie_ et remplace cette information à l’écran.

<span id="page-543"></span>

**REMARQUE**

Si l’on choisit l’ordre [11] Démarrage avec inv. sur une entrée digitale au paramètre 5-10 E.digit.born.18, le variateur interprète cela comme une commande d’inversion.

#### 24-00 Fonct. mode incendie

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Les alarmes sont générées ou ignorées selon la sélection faite au paramètre 24-09 Trait.alarm.mode incendie.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé|La fonction mode incendie n’est pas active.|
|[1]|Activé-hor|Dans ce mode, le moteur continue à tourner dans le sens horaire.<br>Fonctionne uniquement en boucle ouverte. Régler leparamètre<br>24-01 Config. mode incendiesur[0] Boucle ouverte.|
|[2]|Activé-antihor|Dans ce mode, le moteur continue à tourner dans le sens<br>antihoraire. Fonctionne uniquement en boucle ouverte. Régler le<br>paramètre 24-01 Config. mode incendiesur[0] Boucle ouverte.|
|[3]|Activé-Roue libre|Dans ce mode, la sortie est désactivée et le moteur peut se mettre<br>en roue libre jusqu’à l’arrêt.|
|[4]|Activé hor-antihor||
|[8]|Alarm suppression|Dans ce mode, le variateur continue de fonctionner normalement<br>avec les paramètres et le fonctionnement de commande standard,<br>mais les alarmes sont supprimées comme en mode incendie<br>normal. Les informations FM du LCP et le mot d’état sont mis à<br>jour lorsque le fonctionnement en mode incendie est enregistré<br>dans le journal du mode incendie.|

#### 24-01 Config. mode incendie

|Valeur par défaut :|[0] Boucle ouverte|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Avant de régler le contrôleur du PID, régler le paramètre 24-09 Trait.alarm.mode incendie sur [9] Trip, all alarms/test.

**REMARQUE**

Si [2] Activé-antihor est sélectionné au paramètre 24-00 Fonct. mode incendie, [3] Boucle fermée ne peut pas être sélectionné au paramètre 24-01 Config. mode incendie.

<span id="page-544"></span>

Le mode incendie peut être contrôlé en boucle ouverte avec jusqu’à huit valeurs prédéfinies différentes (zones) ou en boucle fermée par un signal de référence et un signal de retour. Le signal de référence et le signal de retour peuvent provenir des signaux d’entrée du variateur ou du bus de terrain.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Boucle ouverte|Lorsque le mode incendie est actif, le moteur fonctionne à une<br>vitesse fixe qui s’appuie sur une référence définie. L’unité est<br>identique à celle sélectionnée auparamètre 0-02 Unité vit. mot.|
|[3]|Boucle fermée|Lorsque le mode incendie est actif, le contrôleur du PID intégré<br>contrôle la vitesse à partir de la consigne et d’un signal de retour<br>sélectionné auparamètre 24-07 Source retour mode incendie.<br>Sélectionner l’unité auparamètre 24-02 Unité mode incendie.<br>Pour les autres réglages du contrôleur du PID, utiliser le_groupe_<br>_de paramètres 20-** Boucl.fermé.variat._pour le fonctionnement<br>normal. La même configuration PID peut être sélectionnée pour le<br>mode normal et le mode incendie, et le fonctionnement peut être<br>poursuivi comme dans les process 1 à 4.|

#### 24-02 Unité mode incendie

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Par défaut, le mode incendie est configuré pour un contrôle en boucle ouverte où seule l’unité moteur est sélectionnée au paramètre 0-02 Unité vit. mot. Pour un fonctionnement en boucle fermée, sélectionner l’une des options suivantes.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Aucun||
|[1]|%||
|[2]|tr/min||
|[3]|Hz||
|[4]|Nm||
|[5]|PPM||
|[10]|1/min||
|[11]|tr/min||
|[12]|Imp/s||
|[20]|l/s||
|[21]|l/min||
|[22]|l/h||
|[23]|m<sup>3</sup>/s||
|[24]|m<sup>3</sup>/min||
|[25]|m<sup>3</sup>/h||
|[30]|kg/s||

<span id="page-545"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[31]|kg/min||
|[32]|kg/h||
|[33]|t/min||
|[34]|t/h||
|[40]|m/s||
|[41]|m/min||
|[45]|m||
|[60]|°C||
|[70]|mbar||
|[71]|bar||
|[72]|Pa||
|[73]|kPa||
|[74]|m WG||
|[75]|mm Hg||
|[80]|kW||
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||
|[140]|pi/s||
|[141]|pi/min||
|[145]|pi||
|[160]|°F||
|[170]|psi||
|[171]|lb/po<sup>2</sup>||
|[172]|po WG||
|[173]|pi WG||
|[174]|po Hg||
|[180]|ch||

![](../_img/p0545-02.png){width=720px}

<span id="page-546"></span>

#### 24-03 Réf. min. mode incendie

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, -999999,999 à par. 24-04<br>FireModeMaxReference|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Valeur minimale de la référence/consigne (limitant la somme des valeurs au paramètre 24-05 Réf. prédéf. mode incendie et de la valeur du signal à l’entrée sélectionnée au paramètre 24-06 Source réf. mode incendie). En fonctionnement en boucle ouverte lorsque le mode incendie est actif, l’unité est sélectionnée par le réglage du paramètre 0-02 Unité vit. mot. Pour une boucle fermée, sélectionner l’unité au paramètre 24-02 Unité mode incendie.

24-04 Réf. max. mode incendie

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, par. 24-03 à 999999,999<br>FireModeMinReference|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Ce paramètre définit la référence de vitesse maximale à laquelle le mode incendie peut fonctionner, bien que les limites du moteur au paramètre 4-10 Sens de rotation du moteur aient la priorité la plus élevée. Cette valeur maximale est également utilisée comme valeur de référence pour les huit calculs de valeur prédéfinie en %. En fonctionnement en boucle ouverte lorsque le mode incendie est actif, l’unité est sélectionnée par le réglage du paramètre 0-02 Unité vit. mot. Pour une boucle fermée, sélectionner l’unité au paramètre 24-02 Unité mode incendie.

24-05 Réf. prédéf. mode incendie

|Valeur par défaut :|0 %|Type de paramètre :|Plage, -100 à 100 %, tableau [8]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Int16|Changement pendant<br>l’exploitation :|Vrai|

Tableau de paramètres avec huit éléments (0 à 7). Les huit valeurs prédéfinies (zones) sont destinées au contrôle en boucle ouverte. L’indice [0] est utilisé pour le contrôle de base du mode incendie. Les indices 1 à 7 sont utilisés pour améliorer le contrôle du mode incendie, qui écrase également le contrôle de base. D’autres valeurs de référence peuvent être ajoutées via le _groupe de paramètres 24-** Fonct. application 2_ .

24-06 Source réf. mode incendie

|Valeur par défaut :|[0] Pas de fonction|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner l’entrée de référence externe à utiliser pour le mode incendie. En mode boucle ouverte, cette valeur de signal est ajoutée aux valeurs prédéfinies au paramètre 24-05 Réf. prédéf. mode incendie. Il peut y avoir une mise à l’échelle différente entre les valeurs prédéfinies et les valeurs externes.

<span id="page-547"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de fonction||
|[1]|Entrée ANA 53||
|[2]|Entrée ANA 54||
|[7]|Entrée impulsions 29||
|[8]|Entrée impulsions 33||
|[11]|Référence bus locale|Entrées série des interfaces COM internes.|
|[20]|Potentiomètre digital||
|[21]|Entrée ANA X30/11||
|[22]|Entrée ANA X30/12||
|[23]|Entrée ANA X42/1||
|[24]|Entrée ANA X42/3||
|[25]|Entrée ANA X42/5||
|[37]|Entrée ANA X49/1||
|[38]|Entrée ANA X49/3||
|[39]|Entrée ANA X49/5||
|[133]|Fieldbus REF 1|Une valeur de référence peut également provenir du bus de<br>terrain sélectionné.|

#### 24-07 Source retour mode incendie

|Valeur par défaut :|[0] Pas de fonction|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

En fonctionnement en boucle fermée en mode incendie, un retour est demandé au contrôleur du PID interne. Sélectionner l’entrée de retour à utiliser comme signal de retour.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Pas de fonction||
|[1]|Entrée ANA 53||
|[2]|Entrée ANA 54||
|[3]|Entrée impulsions 29||
|[4]|Entrée impulsions 33||
|[7]|Entrée ANA X30/11||
|[8]|Entrée ANA X30/12||
|[9]|Entrée ANA X42/1||
|[10]|Entrée ANA X42/3||
|[11]|Entrée ANA X42/5||
|[15]|Entrée ANA X48/2||

![](../_img/p0547-06.png){width=720px}

<span id="page-548"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[16]|Entrée ANA X49/1||
|[17]|Entrée ANA X49/3||
|[18]|Entrée ANA X49/5||
|[19]|Pressure 3||
|[20]|Pressure 4||
|[21]|Pressure 1||
|[22]|Pressure 2||
|[99]|Normal feedback||
|[100]|Retour du bus 1|Différents canaux de retour peuvent être sélectionnés via le<br>réseau de bus de terrain.|
|[101]|Retour du bus 2|Différents canaux de retour peuvent être sélectionnés via le<br>réseau de bus de terrain.|
|[102]|Retour bus 3|Différents canaux de retour peuvent être sélectionnés via le<br>réseau de bus de terrain.|
|[104]|Sensorless flow|Sélectionner cette option lorsque le contrôle du retour doit être lié<br>au débit d’eau.|
|[105]|Sensorless pressure|Sélectionner cette option lorsque le contrôle du retour doit être lié<br>à la pression d’eau.|
|[110]|Air pres. to flow|Sélectionner cette option lorsque le contrôle du retour doit être lié<br>au débit d’air.|
|24-09 Trait.ala|rm.mode incendie||

|Valeur par défaut :|[0] Arrêt&RAZ alrm critiq|Type de paramètre :|Option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Faux|

**REMARQUE**

Alarmes affectant la garantie. Certaines alarmes peuvent affecter la durée de vie du variateur. Si l’une de ces alarmes ignorées survient en mode incendie, elles sont enregistrées dans le journal du mode incendie.

**REMARQUE**

Le réglage du paramètre 14-20 Mode reset n’est pas pris en compte si le mode incendie est actif (voir le _groupe de paramètres 24-0* Mode incendie_ ).

Sélectionner une option pour définir la réponse aux alarmes lorsque le mode incendie est actif et qu’une alarme est émise.

<span id="page-549"></span>

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Arrêt&RAZ alrm critiq|Les alarmes sont ignorées même si des dommages peuvent<br>être causés, à l’exception des alarmes critiques mentionnées<br>dans le tableau suivant. Lorsque ces alarmes se produisent, le<br>variateur s’arrête immédiatement, suivi d’un reset automatique, et<br>redémarre même si le fonctionnement entraîne une boucle infinie<br>d’arrêt et de redémarrage.|
|[1]|Arrêt alrms critiques|Les alarmes sont ignorées même si des dommages peuvent<br>être causés, à l’exception des alarmes critiques mentionnées<br>dans le tableau suivant. Les alarmes critiques entraînent un<br>arrêt. Un reset manuel est nécessaire avant le redémarrage. Un<br>redémarrage manuel nécessite la désactivation du mode incendie<br>et sa réactivation.|
|[2]|Arrêt ttes alrm/test|Option permettant de tester le fonctionnement en mode incendie<br>sans compromettre la gestion normale des avertissements et des<br>alarmes. Toutes les alarmes sont traitées normalement comme<br>défini au_chapitre Liste des codes d’alarme/d’avertissement_.|

**Tableau 53: Trait.alarm.mode incendie**

|**Numéro alarme**|**Description**|**Traitement des al**<br>_paramètre 24-09 Tr_<br>**provoquent un ar**|**armes en mode ince**<br>_ait.alarm.mode ince_<br>**rêt.**|**ndie sélectionné dans le**<br>_ndie_**. Les alarmes critiques**|**Alarmes affectant la**<br>**garantie en mode**<br>**incendie**|
|---|---|---|---|---|---|
|||[0] Arrêt&RAZ|[1] Arrêt|[2] Test||
|4|Perte phase réseau|Ignoré|Ignoré|(Avertissement/Ar-<br>rêt)|X|
|7|Surtension CC|Arrêt+RAZ|Arrêt|Avertissement/arrêt|–|
|8|Soustension CC|Arrêt+RAZ|Arrêt|Avertissement/arrêt|–|
|9|Surcharge onduleur|Ignoré|Ignoré|(Avertissement/Ar-<br>rêt)|X|
|13|Surcourant|Arrêt+RAZ|Arrêt|(Avertissement/Arrê<br>t/Alarme verrouillée)|–|
|14|Défaut de terre|Arrêt+RAZ|Arrêt|(Avertissement/Arrê<br>t/Alarme verrouillée)|–|
|16|Court-circuit|Arrêt+RAZ|Arrêt|(Arrêt/Alarme ver-<br>rouillée)|–|
|29|Power module temp|Ignoré|Ignoré|(Avertissement/Arrê<br>t/Alarme verrouillée)|X|
|33|Erreur charge|Ignoré|Ignoré|Alarme/Alarme verr.|X|
|38|Erreur interne|Ignoré|Ignoré|Alarme/Alarme verr.|X|
|39|Capteur radiatr|Ignoré|Ignoré|(Arrêt/Alarme ver-<br>rouillée)|X|
|45|Défaut terre 2||||–|
|65|Surtempérature<br>carte de commande|Ignoré|Ignoré|Avertissement/Arrêt<br>/(Alarme verrouillée)|X|
|68|Arrêt sécurité|Arrêt|Arrêt|Arrêt|–|

<span id="page-550"></span>

**Tableau 53: Trait.alarm.mode incendie -** (suite)

|**Numéro alarme**|**Description**|**Traitement de**<br>_paramètre 24-0_<br>**provoquent u**|**s alarmes en mode inc**<br>_9 Trait.alarm.mode ince_<br>**n arrêt.**|**endie sélectionné dans le**<br>_ndie_**. Les alarmes critiques**|**Alarmes affectant la**<br>**garantie en mode**<br>**incendie**|
|---|---|---|---|---|---|
|69|T° carte puis.|Ignoré|Ignoré|Arrêt/(Alarme ver-<br>rouillée)|X|
|79|ConfigPSprohib||||–|
|200|Mode incendie||||–|
|201|M incend. a été actif||||–|
|202|Hors lim.incendi||||–|
|244|Temp. radiateur|Ignoré|Ignoré|(Arrêt/Alarme ver-<br>rouillée)|X|
|245|Capteur radiatr|Ignoré|Ignoré|(Arrêt/Alarme ver-<br>rouillée)|X|
|247|T° carte puis.|Ignoré|Ignoré|(Arrêt/Alarme ver-<br>rouillée)|X|
|280|Fire M service war-<br>ning||||–|
|281|Le mode incendie<br>ne fonctionne pas<br>comme prévu||||–|

## 6.24.2 24-1* Bipasse variateur

Le variateur comprend une fonction qui peut être utilisée pour activer automatiquement un bipasse électromécanique externe en cas d’arrêt du variateur ou de mise en roue libre en mode incendie (voir le paramètre 24-00 Fonct. mode incendie).

Le bipasse fait commuter le moteur sur une exploitation directe sur le réseau. Le bipasse externe est activé via l’une des sorties digitales ou l’un des relais du variateur, selon la programmation du _groupe de paramètres 5-3* Sorties digitales_ ou du _groupe de paramètres 5-4* Relais_ .

**REMARQUE**

Une fois la fonction bipasse variateur activée, le variateur n’est plus certifié en matière de sécurité (pour l’utilisation de la fonction Safe Torque Off dans les versions qui la comportent).

Pour désactiver le bipasse variateur en fonctionnement normal (mode incendie désactivé), effectuer l’une des actions suivantes :

- Appuyer sur _[Off]_ sur le LCP ou programmer deux des entrées digitales pour Hand On-Off-Auto.

- Activer le verrouillage externe via une entrée digitale.

- Effectuer un cycle de puissance.

**REMARQUE**

Le bipasse variateur ne peut pas être désactivé si le mode incendie est activé. Il faut soit annuler le signal d’ordre du mode incendie, soit couper l’alimentation du variateur.

Lorsque la fonction bipasse variateur est activée, l’affichage du LCP indique le message d’état _Bipasse var_ . Ce message est prioritaire par rapport aux messages d’état du mode incendie. Lorsque la fonction bipasse variateur automatique est activée, cela déclenche le bipasse externe comme indiqué sur l’Illustration 100.

<span id="page-551"></span>

![](../_img/p0551-01.png){width=682px}

**Illustration 100: Bipasse variateur**

L’état peut être consulté dans le mot d’état élargi 2, bit numéro 24.

#### 24-10 Fonct.contourn.

|Valeur par défaut :|[0] Désactivé|Type de paramètre :|option|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Une fois la fonction bipasse variateur activée, la fonction Safe Torque Off (sur les versions qui en sont équipées) n’est pas conforme à la norme EN 954-1, installations cat. 3.

Ce paramètre détermine les circonstances qui activent la fonction bipasse du variateur.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Désactivé||
|[1]|Activé|En fonctionnement normal, la fonction bipasse variateur s’active<br>dans les conditions suivantes :|
|||l<br>En cas d’alarme verrouillée ou d’arrêt.|
|||l<br>En fonction du nombre de tentatives de reset programmé|
|||dans leparamètre 14-20 Mode reset.|
|||l<br>Si la temporisation de bipasse (paramètre 24-11 Retard|
|||contourn.) expire avant les tentatives de réinitialisation.|

|[2]|Activé (M incendie)|
|---|---|

#### 24-11 Retard contourn.

|Valeur par défaut :|0 s|Type de paramètre :|Plage, 0 à 600 s|
|---|---|---|---|
|Process :|2 process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

<span id="page-552"></span>

Programmable par incréments de 1 s. Une fois la fonction de bipasse activée selon le réglage du paramètre 24-10 Retard contourn., la temporisation de bipasse commence. Si plusieurs tentatives de redémarrage du variateur ont été définies, la temporisation continue lorsque le variateur essaie de redémarrer. Si le moteur redémarre pendant le délai de temporisation du bipasse, la temporisation est réinitialisée. Si le moteur ne redémarre pas à la fin de la temporisation de bipasse, le relais de bipasse variateur programmé pour bipasse au paramètre 5-40 Fonction relais est activé. Si un retard de relais a été programmé au paramètre 5-41 Relais, retard ON [Relais] ou au paramètre 5-42 Relais, retard OFF [Relais], ce temps doit aussi s’écouler avant que l’action du relais ne soit effectuée. Lorsqu’aucune tentative de redémarrage n’a été programmée, la temporisation fonctionne pendant la période prévue dans ce paramètre et active ensuite le relais de bipasse variateur programmé sur bipasse au paramètre 5-40 Fonction relais. Si un retard de relais a été programmé au paramètre 5-41 Relais, retard ON ou au paramètre 5-42 Relais, retard OFF [Relais], ce temps doit aussi s’écouler avant que l’action du relais ne soit effectuée.

## 6.24.3 24-4* Fire Mode 2

#### 24-40 Fire Mode Ramp Up Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1,0 à 3600 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Changement pendant|Vrai|
|||l’exploitation :||

Ce temps de rampe est utilisé pour l’accélération lorsque le mode incendie est actif.

#### 24-41 Fire Mode Ramp Down Time

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1,0 à 3600 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint32|Modifications au cours du|Vrai|
|||fonctionnement :||

Ce temps de rampe est utilisé pour la décélération lorsque le mode incendie est actif.

#### 24-42 Timeout for Fire Mode Test

|Valeur par défaut :|10 min|Type de paramètre :|Plage, 1 à 60 min|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|70|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Une impulsion digitale déclenche le fonctionnement en mode incendie avec arrêt sur toutes les alarmes en option [2] Arrêt ttes alrm/ test au paramètre 24-09 Trait.alarm.mode incendie. Ce signal d’impulsion de test peut uniquement activer une seule période de test et le fonctionnement normal en mode incendie reprend dès la fin de la période de test, ou il arrête la période de test si le signal de mode incendie disparaît. Seuls les signaux « impulsion haute normale » peuvent déclencher la temporisation de test et les informations de test sont incluses dans le LCP et le mot d’état, car la sortie mode incendie « ne fonctionne pas comme prévu » est activée.

#### 24-43 Fire Mode Signal Operation

|Valeur par défaut :|–|Type de paramètre :|Option|
|---|---|---|---|
|Process :|1 process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

![](../_img/p0552-14.png){width=701px}

<span id="page-553"></span>

**REMARQUE**

S’assurer que les sélections d’entrée et les connexions sont correctes, car il n’est pas possible de faire fonctionner le LCP lorsque le mode incendie est activé.

**REMARQUE**

Si le traitement du signal est réglé sur Inverse, une valeur basse [196] FM active et une valeur basse 197] FM was active indiquent que le variateur est hors tension ou effectue un cycle de puissance, ce qui peut être utilisé pour activer un système redondant.

Sélectionner le mode de traitement des signaux d’entrée et de sortie du mode incendie. Avant de modifier ce paramètre, désactiver le paramètre 24-00 Fonct. mode incendie.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]|Standard, active-high|Les signaux d’entrée et de sortie normalement hauts actionnent la<br>fonction de mode incendie tant qu’ils sont actifs (hauts).|
|[1]|Inverse, active-low|Cette option ajoute des règles de sécurité pour s’assurer que le<br>mode incendie fonctionne toujours en cas de perte d’un signal.|
|[2]|Impulse, set-reset|Cette option active et arrête le fonctionnement en mode incendie<br>en cas d’impulsion de signal élevée. Le mode de fonctionnement<br>est défini et activé par les signaux d’entrée sélectionnés et est<br>gelé 2 s après la première activation du signal. Le signal de<br>réinitialisation a la priorité la plus élevée et est nécessaire pour<br>arrêter le fonctionnement ou passer à une nouvelle configuration<br>de fonctionnement. Une impulsion de signal valide doit être<br>active pendant au moins 2 s.|

|**REMARQUE**|
|---|
|La copie LCP et le téléchargement du logiciel acceptent|
|uniquement les modifications de paramètres si le|
|paramètre 24-00 Mode incendieest réglé sur[0] Désactivé.|

## 6.24.4 24-9* Fct° mot. multiples

#### 24-90 Fonct. mot. manquant

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Définir l’action à effectuer si le courant moteur descend sous la limite calculée comme une fonction de la fréquence de sortie. La fonction permet de détecter, par exemple, un moteur manquant dans des applications multimoteurs.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Avertissement||

<span id="page-554"></span>

#### 24-91 Coeff. 1 moteur manquant

|Valeur par défaut :|0|Type de paramètre :|Plage, -10 à 10|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-4|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir le coefficient cubique de la fonct. détection moteur manquant, multiplié par 1000.

#### 24-92 Coeff. 2 moteur manquant

|Valeur par défaut :|0|Type de paramètre :|Plage, -100 à 100|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-4|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le coefficient quadratique de la fonction de détection de moteur manquant, multiplié par 1000.

#### 24-93 Coeff. 3 moteur manquant

|Valeur par défaut :|0|Type de paramètre :|Plage, -100 à 100|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-4|
|Type de données|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le coefficient linéaire de la fonction de détection de moteur manquant, multiplié par 1000.

24-94 Coeff. 4 moteur manquant

|Valeur par défaut :|0|Type de paramètre :|Plage, -500 à 500|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le coefficient constant de la fonction de détection de moteur manquant, multiplié par 1000.

#### 24-95 Fonction rotor verrouillé

|Valeur par défaut :|[0] Inactif|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Définir action à effectuer si courant moteur excède la lim. calculée comme une fonction de la fréquence de sortie. La fonction permet de détecter par exemple un rotor bloqué dans des applications multimoteurs.

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Inactif||
|[1]|Avertissement||

![](../_img/p0554-17.png){width=701px}

<span id="page-555"></span>

#### 24-96 Coeff. 1 rotor verrouillé

|Valeur par défaut :|0|Type de paramètre :|Plage, -10 à 10|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-4|
|Type de données :|Int32|Changement pendant<br>l’exploitation :|Vrai|

Saisir le coefficient cubique de la fonct. détection rotor verrouillé, multiplié par 1000.

#### 24-97 Coeff. 2 rotor verrouillé

|Valeur par défaut :|0|Type de paramètre :|Plage, -100 à 100|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-4|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le coefficient quadratique de la fonction de détection de rotor verrouillé, multiplié par 1000.

#### 24-98 Coeff. 3 rotor verrouillé

|Valeur par défaut :|0|Type de paramètre :|Plage, -100 à 100|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-4|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le coefficient linéaire de la fonction de détection de rotor bloqué, multiplié par 1000.

#### 24-99 Coeff. 4 rotor verrouillé

|Valeur par défaut :|0|Type de paramètre :|Plage, -500 à 500|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Int32|Changement pendant|Vrai|
|||l’exploitation :||

Saisir le coefficient constant de la fonction de détection de rotor bloqué, multiplié par 1000.
