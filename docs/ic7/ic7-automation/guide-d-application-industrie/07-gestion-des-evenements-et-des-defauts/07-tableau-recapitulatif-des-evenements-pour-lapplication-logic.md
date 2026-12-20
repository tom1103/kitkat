# 7.7 Tableau récapitulatif des événements pour l’application logicielle Industry

Les tableaux suivants répertorient les événements pouvant se produire dans l’application logicielle Industry. Les événements spécifiques à Basic I/O sont répertoriés dans un tableau séparé après le tableau principal.

Les tableaux sont structurés selon les colonnes suivantes :

- Numéro de groupe (colonne 1)

Le numéro du groupe d’événements au format hexadécimal

- Numéro d’événement (colonne 2)

Le numéro d’événement unique

- Nom affiché (colonne 3)

Le nom descriptif court de l’événement

- Description (colonne 4)

   - Une description détaillée de l’événement et, le cas échéant, des causes potentielles et des mesures d’atténuation en vue d’éliminer le problème.

- Type d’événement (colonnes 5-8)

Le type d'événement : I – Info, W – Avertissement, F – Défaut, PF – Défaut bloquant

- Action de l’onduleur/du hâcheur de freinage (colonnes 9-10)

La réaction de l’onduleur (sortie du variateur) et du hâcheur de freinage : C – Mise en roue libre du moteur, RC – Décélération et mise en roue libre du moteur

<span id="page-346"></span>

**Tableau 30: Tableau récapitulatif**

|**Numéro**<br>**de**<br>**groupe**<br>**(Hex)**|**Chiffre**<br>**(déci-**<br>**mal)**|**Nom affichage**|**Description**|**Type**<br>**d'événe**|**ment**|**Action**<br>**l’ondule**<br>**hâcheu**<br>**nage**|**de**<br>**ur et du**<br>**r de frei-**|
|---|---|---|---|---|---|---|---|
|||||**I**<br>**W**|**F**<br>**PF**|**Ondu-**<br>**leur**|**Frein**|
|0x20FF|4372|Injection de courant de<br>courte durée|L’injection de courant à court terme a com-<br>mencé et le convertisseur de réseau se dé-<br>clenchera si la limite de temps est dépassée.|X|X|C||
|0x2110|4379|Courant CM élevé|Courant en mode commun excessif détecté<br>sur le filtre LCL.|X|X|C||
|0x2212|4374|Résonance du bus CC|Détection d’une résonance sur le bus CC avec<br>des valeurs de courant RMS excessives.|X|X|C||
|0x2221|4384|Redresseur surcharge<br>thermique|Le redresseur est en surcharge thermique. Le<br>profil de mission est trop exigeant.|X|X|C||
|0x2222|4373|Surcourant bus CC|Un surcourant a été détecté sur les condensa-<br>teurs principaux du bus CC.|X|X|C||
|0x2310|5170|Temporisation limite de<br>courant|Le variateur a dépassé la durée autorisée<br>dans la limite de courant.||X|C||
|0x2311|4097|Surcharge onduleur|Détection d’une surcharge thermique sur<br>l’onduleur du variateur. Réduire la charge de<br>sortie.|X|X|C||
|0x2311|4368|Courant de sortie haut 0|Le courant de sortie du variateur a excédé sa<br>plage normale à vitesse faible. Ce défaut peut<br>résulter d’une charge dynamique ou d’une<br>accélération trop rapide avec des charges à<br>forte inertie. Vérifier que la taille du moteur<br>correspond au variateur et que les données<br>du moteur sont correctes. Vérifier que l’arbre<br>moteur peut tourner.|X|X|C||
|0x2311|4369|Courant de sortie haut 1|Le courant de sortie du variateur a excédé sa<br>plage normale. Ce défaut peut résulter d’une<br>charge dynamique ou d’une accélération<br>trop rapide avec des charges à forte inertie.<br>Vérifier que la taille du moteur correspond au<br>variateur et que les données du moteur sont<br>correctes. Vérifier que l’arbre moteur peut<br>tourner.|X|X|C||
|0x2311|4375|Limitation de courant ex-<br>cessive|Le courant de sortie du variateur a dépassé<br>plusieurs fois la limite de courant. Vérifier que<br>la taille du moteur correspond au variateur<br>et que les données du moteur sont correctes.<br>Vérifier que l’arbre moteur peut tourner.|X|X|C||
|0x2311|4377|Défaut déclassement in-<br>telligent|Détection d’un défaut de déclassement intel-<br>ligent. La charge est excessive pour le niveau<br>de déclassement du courant. Réduire la fré-<br>quence de commutation si possible.|X|X|C||

<span id="page-347"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**||**Action d**|**e**|
|---|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événe**|**ment**|**l’ondule**<br>**hâcheu**<br>**nage**|**ur et du**<br>**r de frei-**|
|||||**I**<br>**W**|**F**<br>**PF**|**Ondu-**<br>**leur**|**Frein**|
|0x2311|4380|Défaut réglage limite de<br>courant|Le réglage de la limite de courant est trop<br>élevé par rapport au niveau de fréquence de<br>contrôle constant sélectionné. Réduire le ré-<br>glage de la fréquence de contrôle ou le ré-<br>glage de la limite de courant.||X|C|C|
|0x2330|4352|Défaut de terre 0|Détection d’un défaut de terre à haute impé-<br>dance sur la sortie. Vérifier l’isolation du câble<br>moteur et du moteur.|X|X|C||
|0x2330|4353|Défaut de terre 1|Détection d’un défaut de terre à haute impé-<br>dance sur la sortie. Vérifier l’isolation du câble<br>moteur et du moteur.|X|X|C||
|0x2330|4354|Défaut de terre 2|Détection d’un défaut de terre à basse impé-<br>dance sur la sortie. Vérifier l’isolation du câble<br>moteur et du moteur.|X|X|C||
|0x2330|4355|Défaut de terre 21|Détection d’un défaut de terre à haute<br>ou basse impédance sur la sortie. Vérifier<br>l’isolation du câble moteur et du moteur.|X|X|C||
|0x2340|4356|Court-circuit de l’onduleur|Court-circuit détecté à la sortie de l’onduleur.<br>Vérifier le moteur et le câblage du moteur.|X|X|C||
|0x2340|4370|Courant de sortie haut 2|Détection d’une surintensité de sortie cri-<br>tique. Vérifier l’absence de court-circuit sur la<br>sortie.|X|X|C||
|0x2340|4649|Commande de gâchette<br>désaturée|Condition de désaturation détectée par la<br>commande de gâchette.||X|C|C|
|0x23FE|4371|Déséq. courant|Détection d’un déséquilibre de courant entre<br>les modules de puissance mis en parallèle.|X||||
|0x23FF|4175|Moteur déconnecté|Le moteur est déconnecté.|X|X|C||
|0x23FF|4176|Absence de phase moteur|Une absence de phase moteur a été détec-<br>tée. Vérifier le moteur, les câbles moteur et<br>les connexions.|X|X|C||
|0x3110|4162|Pics de tension réseau|Détection de pics de tension excessifs sur le<br>réseau.|X|X|C||
|0x3110|4164|Tension réseau élevée|La tension du réseau a dépassé la limite de<br>haute tension instantanée. Vérifier le para-<br>mètre Limite de défaut instantané de surten-<br>sion réseau (N° 2842).|X|X|C|C|

<span id="page-348"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**||**Action**|**de**|
|---|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événement**||**l’ondule**<br>**hâcheu**<br>**nage**|**ur et du**<br>**r de frei-**|
|||||**I**<br>**W**<br>**F**|**PF**|**Ondu-**<br>**leur**|**Frein**|
|0x3120|4165|Tension réseau basse|La tension du réseau est tombée en dessous<br>de la limite de basse tension instantanée. Vé-<br>rifier le paramètre Limite de défaut instan-<br>tané de sous-tension réseau (N° 2843).|X<br>X||C||
|0x3130|4160|Absence de phase réseau|Phase manquante détectée côté réseau. Vé-<br>rifier l’alimentation réseau, les câbles, les<br>connexions et les fusibles.|X<br>X||C||
|0x3130|4163|Déséquilibre du réseau|Détection d’un déséquilibre important des<br>tensions réseau. Vérifier l’absence de charges<br>inégales sur le réseau.|X<br>X||C||
|0x3140|4161|Fréquence du réseau hors<br>plage|La fréquence du réseau n’est pas conforme<br>à la plage de fonctionnement. Vérifier le pa-<br>ramètre Limite de défaut instantané haute<br>fréquence (N° 2840) pour la limite de surfré-<br>quence et le paramètre Limite de défaut ins-<br>tantané basse fréquence (N° 2841) pour la li-<br>mite de sous-fréquence.|X<br>X||C||
|0x3140|4166|Erreur de synchronisation<br>réseau|Le convertisseur ne parvient pas à maintenir<br>la synchronisation sur la tension réseau. Cette<br>erreur est valable uniquement si le convertis-<br>seur est dans l’un des modes de suivi du ré-<br>seau.|X<br>X||C||
|0x3211|4144|Tension du bus CC élevée<br>2|La tension du bus CC est supérieure à la<br>plage de fonctionnement normale et a at-<br>teint un niveau critique. Peut être causé par<br>un freinage du moteur trop rapide ou des<br>transitoires du réseau. Augmenter le temps<br>de décélération, activer le contrôleur de sur-<br>tension, utiliser le freinage CA ou utiliser une<br>résistance de freinage pendant le freinage.|X<br>X||C|C|
|0x3212|4145|Tension bus CC haute 1|La tension du bus CC est supérieure à la<br>plage de fonctionnement normale. Peut être<br>causé par un freinage du moteur trop rapide<br>ou des transitoires du réseau. Augmenter le<br>temps de décélération, activer le contrôleur<br>de surtension, utiliser le freinage CA ou utili-<br>ser une résistance de freinage pendant le frei-<br>nage.|X<br>X||C||

<span id="page-349"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**||**Action d**|**e**|
|---|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événe**<br>**I**<br>**W**|**ment**<br>**F**<br>**PF**|**l’ondule**<br>**hâcheu**<br>**nage**<br>**Ondu-**<br>**leur**|**ur et du**<br>**r de frei-**<br>**Frein**|
|0x3221|4146|Tension bus CC faible|La tension du bus CC est inférieure à la<br>plage de fonctionnement normale. Essayer<br>d’activer la protection contre les sous-ten-<br>sions pour maintenir le variateur en fonction-<br>nement aussi longtemps que possible.|X|X|C|C|
|0x32FF|4147|Ondulation tension bus<br>CC|Détection d’une ondulation de tension ex-<br>cessive sur les condensateurs du bus CC prin-<br>cipal. Cela peut être dû à un déséquilibre du<br>réseau. Réduire la puissance de sortie.|X|X|C||
|0x32FF|4148|Déséquilibre du bus CC|Déséquilibre détecté entre les condensateurs<br>du bus CC. Le déséquilibre peut être causé<br>par un défaut de composant du bus CC. Si le<br>défaut persiste après la réinitialisation du va-<br>riateur, un entretien est nécessaire.|X|X|C||
|0x4110|4099|Temp. ambiante élevée|La température ambiante est trop élevée. Vé-<br>rifier la température et les conditions de re-<br>froidissement. Diminuer la température ou<br>améliorer les conditions de refroidissement.|X||||
|0x4210|4107|Limit de temp. hâcheur de<br>freinage|La température du radiateur du hâcheur de<br>freinage est à la limite supérieure de la plage<br>de température normale. Vérifier l’état de<br>l’appareil de refroidissement et du radiateur.<br>Réduire la puissance générée.|X||||
|0x4210|4108|Temp. haute hâcheur de<br>freinage 1|La température du radiateur du hâcheur de<br>freinage est supérieure à la plage de tempé-<br>rature normale. Vérifier l’état de l’appareil de<br>refroidissement et du radiateur. Réduire la<br>puissance générée.|X|X|C|C|
|0x4210|4109|Temp. haute hâcheur de<br>freinage 2|La température du radiateur du hâcheur de<br>freinage a atteint un niveau critique. Vérifier<br>l’état de l’appareil de refroidissement et du<br>radiateur. Réduire la puissance générée.|X|X|C|C|
|0x4220|4106|Temp. basse hâcheur de<br>freinage|La température du radiateur du hâcheur de<br>freinage est trop faible. Vérifier la tempéra-<br>ture ambiante. Augmenter la température<br>ambiante ou envisager l’utilisation d’un ap-<br>pareil de chauffage externe pour augmenter<br>la température autour du variateur.|X|X|C|C|
|0x4280|5132|Protection thermique 1|La protection thermique 1 est déclenchée. La<br>température a dépassé la valeur configurée.|X|X|RC||

<span id="page-350"></span>

|**Numéro**<br>|**Chiffre**<br>|**Nom affichage**|**Description**|**Type**<br>||**Action**<br>|**de**<br>|
|---|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événe**|**ment**|**l’ondule**<br>**hâcheu**<br>**nage**|**ur et du**<br>**r de frei-**|
|||||**I**<br>**W**|**F**<br>**PF**|**Ondu-**<br>**leur**|**Frein**|
|0x4280|5133|Protection thermique 2|La protection thermique 2 est déclenchée. La<br>température a dépassé la valeur configurée.|X|X|RC||
|0x4280|5134|Protection thermique 3|La protection de température 3 est déclen-<br>chée. La température a dépassé la valeur<br>configurée.|X|X|RC||
|0x4280|5135|Protection thermique 4|La protection thermique 4 est déclenchée. La<br>température a dépassé la valeur configurée.|X|X|RC||
|0x4280|5136|Protection thermique 5|La protection thermique 5 est déclenchée. La<br>température a dépassé la valeur configurée.|X|X|RC||
|0x4280|5137|Protection thermique 6|La protection thermique 6 est déclenchée. La<br>température a dépassé la valeur configurée.|X|X|RC||
|0x4280|5158|T° moteur|La sonde de température analogique a dé-<br>passé la valeur configurée.|X|X|RC|C|
|0x4281|5157|Thermistance du moteur|La thermistance du moteur est trop chaude.||X|C||
|0x42FE|4136|Tmax1Lcl|Température LCL supérieure à la plage de<br>fonctionnement normal.|X|X|RC||
|0x42FF|4200|Temp. option de puis-<br>sance élevée 1|La température d’une option de puissance<br>est supérieure à la plage de température nor-<br>male. Vérifier les conditions de refroidisse-<br>ment. Réduire la charge ou la température<br>ambiante.|X|X|RC|C|
|0x42FF|4201|Temp. option de puis-<br>sance élevée 2|La température d’une option de puissance a<br>atteint un niveau critique. Vérifier les condi-<br>tions de refroidissement. Réduire la charge<br>ou la température ambiante.|X|X|RC|C|
|0x42FF|4202|Temp. option de puis-<br>sance basse|La température d’un composant de l’option<br>de puissance est trop basse. Vérifier la tem-<br>pérature ambiante. Augmenter la tempéra-<br>ture ambiante ou envisager l’utilisation d’un<br>appareil de chauffage externe pour augmen-<br>ter la température autour de l’option de puis-<br>sance.|X|X|RC|C|
|0x42FF|4203|Limit de temp. option de<br>puissance|La température d’un composant de l’option<br>de puissance a atteint la limite supérieure de<br>la température normale. Vérifier les condi-<br>tions de refroidissement. Réduire la charge<br>ou la température ambiante.|X||||
|0x42FF|4204|Déséqu. 1 temp. option de<br>puissance|Le déséquilibre thermique entre les com-<br>posants de l’option de puissance dépasse la<br>plage de fonctionnement normale.|X|X|RC|C|

<span id="page-351"></span>

|**Numéro**<br>**de**<br>**groupe**<br>**(Hex)**|**Chiffre**<br>**(déci-**<br>**mal)**|**Nom affichage**|**Description**|**Type**<br>**d'événe**<br>**I**<br>**W**|**ment**<br>**F**<br>**PF**|**Action**<br>**l’ondule**<br>**hâcheu**<br>**nage**<br>**Ondu-**<br>**leur**|**de**<br>**ur et du**<br>**r de frei-**<br>**Frein**|
|---|---|---|---|---|---|---|---|
|0x42FF|4205|Déséqu. 2 temp. option de<br>puissance|Détection d’un déséquilibre thermique ex-<br>cessif entre les composants de l’option de<br>puissance.|X|X|RC|C|
|0x42FF|4206|Déséque. temp. option de<br>puissance Limite|Le déséquilibre thermique entre les compo-<br>sants de l’option de puissance a atteint la li-<br>mite supérieure de la plage de fonctionne-<br>ment normal.|X||||
|0x4310|4103|Limit de temp. onduleur|La température du radiateur de l’onduleur<br>a atteint la limite supérieure de la plage<br>de température normale. Vérifier l’état de<br>l’appareil de refroidissement et du radiateur.<br>Réduire le courant de sortie ou la tempéra-<br>ture ambiante. Le variateur peut se déclasser<br>si la température n’est pas réduite.|X||||
|0x4310|4104|Temp. onduleur élevée 1|La température du radiateur de l’onduleur a<br>excédé le niveau de température normal. Vé-<br>rifier l’état de l’appareil de refroidissement et<br>du radiateur. Réduire le courant de sortie ou<br>la température ambiante.|X|X|C|C|
|0x4310|4105|Température élevée 2 on-<br>duleur|La température du radiateur de l’onduleur<br>a atteint un niveau critique. Vérifier l’état de<br>l’appareil de refroidissement et du radiateur.<br>Réduire le courant de sortie pour éviter un<br>défaut de protection.|X|X|C|C|
|0x4310|4110|Temp. IGBT élevée|Détection d’une surtempérature de l’IGBT de<br>l’onduleur. Réduire la température ambiante,<br>le courant de sortie et/ou la fréquence de<br>commutation. Vérifier le refroidissement et<br>l’état du radiateur.||X|C|C|
|0x4310|4113|Limit de temp. redresseur|La température du radiateur du redresseur<br>est à la limite supérieure de la plage de tem-<br>pérature normale. Vérifier l’état de l’appareil<br>de refroidissement et du radiateur. Réduire<br>la puissance de sortie (couple, vitesse) ou la<br>température ambiante.|X||||
|0x4310|4114|Temp. redresseur élevée 1|La température du radiateur du redresseur a<br>excédé la plage de température normale. Vé-<br>rifier l’état de l’appareil de refroidissement et<br>du radiateur. Réduire la puissance de sortie<br>(couple, vitesse) ou la température ambiante.|X|X|C|C|

<span id="page-352"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**||**Action**|**de**|
|---|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événement**<br>**I**<br>**W**<br>**F**|**PF**|**l’ondule**<br>**hâcheu**<br>**nage**<br><br>**Ondu-**<br>**leur**|**ur et du**<br>**r de frei-**<br>**Frein**|
|0x4310|4115|Temp. redresseur élevée 2|La température du radiateur du redresseur<br>a atteint un niveau critique. Vérifier l’état de<br>l’appareil de refroidissement et du radiateur.<br>Réduire la puissance de sortie (couple, vi-<br>tesse) ou la température ambiante.|X<br>X||C|C|
|0x4310|4117|Limit de temp. module de<br>puissance|La température de l’air interne du variateur<br>est à la limite supérieure de la plage de tem-<br>pérature normale. Vérifier l’état de l’appareil<br>de refroidissement et du radiateur. Réduire<br>la puissance de sortie (couple, vitesse) ou la<br>température ambiante.|X||||
|0x4310|4118|Température élevée mo-<br>dule de puissance 1|La température de l’air interne du variateur<br>a dépassé sa plage de température normale.<br>Vérifier l’état de l’appareil de refroidissement<br>et du radiateur. Réduire la puissance de sortie<br>(couple, vitesse) ou la température ambiante.|X<br>X||C|C|
|0x4310|4119|Température élevée mo-<br>dule de puissance 2|La température de l’air interne du variateur<br>a atteint une valeur critique. Vérifier l’état<br>de l’appareil de refroidissement et du radia-<br>teur. Réduire la puissance de sortie (couple,<br>vitesse) ou la température ambiante.|X<br>X||C|C|
|0x4310|4125|Temp. IGBT élevée|La température d’un IGBT de l’onduleur a at-<br>teint une valeur critique. Réduire le courant<br>de sortie du variateur si possible pour éviter<br>un défaut de protection.|X||C|C|
|0x4320|4102|Temp. ambiante basse|Le variateur fonctionne à une température<br>ambiante trop basse. Vérifier la température<br>ambiante. Augmenter la température am-<br>biante ou envisager l’utilisation d’un appa-<br>reil de chauffage externe pour augmenter la<br>température autour du variateur.|X<br>X||C|C|
|0x4320|4112|Temp. redresseur basse|La température du radiateur du redresseur<br>est trop basse. Vérifier la température am-<br>biante. Augmenter la température ambiante<br>ou envisager l’utilisation d’un appareil de<br>chauffage externe pour augmenter la tempé-<br>rature autour du variateur.|X<br>X||C|C|

<span id="page-353"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**||**Action d**|**e**|
|---|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événe**<br>**I**<br>**W**|**ment**<br>**F**<br>**PF**|**l’ondule**<br>**hâcheur**<br>**nage**<br>**Ondu-**<br>**leur**|**ur et du**<br>**de frei-**<br>**Frein**|
|0x4320|4116|Température basse mo-<br>dule de puissance|La température de l’air interne du variateur<br>est inférieure à la plage de fonctionnement<br>normale. Le variateur fonctionne à une tem-<br>pérature ambiante trop basse. Envisager un<br>élément chauffant externe pour éviter cet<br>avertissement ou ce défaut.|X|X|C|C|
|0x4380|5240|Surveillance de refroidis-<br>sement|Le signal de refroidissement est absent.|X|X|C|C|
|0x43FE|4120|Temp. carte de com-<br>mande basse|La température de la carte de commande est<br>inférieure à la plage de température normale.<br>Le variateur fonctionne à une température<br>ambiante trop basse. Vérifier la température<br>ambiante. Augmenter la température am-<br>biante ou envisager un système de chauffage<br>externe pour augmenter la température au<br>niveau du variateur.|X|X|C|C|
|0x43FE|4121|Limite temp. carte de<br>commande|La température de la carte de commande<br>a atteint la limite supérieure de la plage de<br>température normale. Vérifier les conditions<br>de refroidissement et la charge de la carte de<br>commande. Réduire la charge sur la carte de<br>commande ou la température ambiante.|X||||
|0x43FE|4122|Température carte de<br>commande élevée 1|La température de la carte de commande a<br>excédé sa plage normale. Vérifier les condi-<br>tions de refroidissement et la charge de la<br>carte de commande. Réduire la charge sur la<br>carte de commande ou la température am-<br>biante.|X|X|C|C|
|0x43FE|4123|Température carte de<br>commande élevée 2|La température de la carte de commande a<br>atteint un niveau critique. Vérifier les condi-<br>tions de refroidissement et la charge de la<br>carte de commande. Réduire la charge sur la<br>carte de commande ou la température am-<br>biante.|X|X|C|C|
|0x43FF|4124|Déséquilibre de tempé-<br>rature du hacheur de frei-<br>nage|Déséquilibre de température entre un ou plu-<br>sieurs IGBT du hâcheur de freinage.|X||||
|0x43FF|4126|Déséquilibre de tempéra-<br>ture IGBT|Déséquilibre de température entre un ou plu-<br>sieurs IGBT.|X||||

<span id="page-354"></span>

|**Numéro**<br>|**Chiffre**<br>|**Nom affichage**|**Description**|**Type**<br>|**Action**<br>|**de**<br>|
|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événement**|**l’ondule**<br>**hâcheu**<br>**nage**|**ur et du**<br>**r de frei-**|
|||||**I**<br>**W**<br>**F**<br>**PF**|**Ondu-**<br>**leur**|**Frein**|
|0x43FF|4127|Déséquilibre de tempéra-<br>ture IGBT|Détection d’un déséquilibre thermique ex-<br>cessif entre les modules IGBT. Vérifier l’état<br>des modules IGBT, leurs connexions, le refroi-<br>dissement et les cartes de pilote.|X|||
|0x43FF|4131|Déséquilibre de tempéra-<br>ture IGBT de feinage|Déséquilibre de température entre un ou plu-<br>sieurs IGBT du hâcheur de freinage.|X<br>X|C|C|
|0x43FF|4132|Delta température IGBT|Déséquilibre de température entre un ou plu-<br>sieurs IGBT.|X<br>X|C|C|
|0x43FF|4840|Déséquilibre maximal<br>temp. redresseur|Il y a un déséquilibre entre une ou plusieurs<br>températures du module d’alimentation du<br>redresseur.|X<br>X|C|C|
|0x43FF|4841|Déséquilibre temp. redres-<br>seur|Il y a un déséquilibre entre une ou plusieurs<br>températures du module d’alimentation du<br>redresseur.|X|||
|0x4480|5400|Déclass. temp. AHF élevée|Une température trop élevée a été détec-<br>tée sur l’AHF (filtre harmonique avancé)<br>connecté. La sortie est déclassée à 50 %.|X|||
|0x4480|5401|Arrêt temp. AHF élevée|Une température trop élevée a été détec-<br>tée sur l’AHF (filtre harmonique avancé)<br>connecté. Le variateur cesse de fonctionner.|X|RC||
|0x5100|4208|Quitter le mode entretien|Le variateur a quitté le mode entretien. Un<br>cycle de puissance est requis pour réinitiali-<br>ser le variateur.|X|C|C|
|0x5100|4641|Mode sauvegarde 24 V|Le variateur est en mode sauvegarde 24 V. La<br>section de commande (y compris la configu-<br>ration des paramètres) et les options instal-<br>lées restent opérationnelles.|X|||
|0x5100|4803|Mode entretien actif|Le variateur est en mode d’entretien.|X|||
|0x5112|4640|Défaut alimentation 24 V|L’alimentation 24 V n’est pas conforme à sa<br>plage de fonctionnement normale.|X|C|C|
|0x5114|4642|Alimentation 3,3 V basse|La tension de l’alimentation interne 3,3 V est<br>inférieure à sa plage de fonctionnement nor-<br>male.|X|C|C|
|0x5118|4643|Alim. 28 V basse|La tension de l’alimentation interne 28 V est<br>inférieure à sa plage de fonctionnement nor-<br>male.|X|C|C|
|0x51FE|4644|Défaut de tension sur la<br>commande de gâchette|La tension d’alimentation du circuit de com-<br>mande de gâchette n’est pas conforme à sa<br>plage de fonctionnement normale.|X|C|C|

<span id="page-355"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**|**Action**|**de**|
|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événement**<br>**I**<br>**W**<br>**F**<br>**PF**|**l’ondule**<br>**hâcheu**<br>**nage**<br>**Ondu-**<br>**leur**|**ur et du**<br>**r de frei-**<br>**Frein**|
|0x51FE|4653|Défaut de commande de<br>gachette|Un défaut de commande de gachette a été<br>est détecté ou une liaison avec la commande<br>de gachette a été interrompue.|X|C|C|
|0x51FF|4645|Défaut d’alimentation de<br>la carte de puissance|Un défaut d’alimentation sur la carte de puis-<br>sance a été détecté.|X|C|C|
|0x51FF|4646|Tension d’alimentation|Une tension d’alimentation n’est pas<br>conforme à sa plage de fonctionnement nor-<br>male.|X|C|C|
|0x5210|4378|Défaut capteur de courant|Détection d’un capteur de courant défec-<br>tueux ou d’une erreur d’étalonnage des cap-<br>teurs de courant.|X|C|C|
|0x5400|5173|Temporisation limite de<br>puissance mode généra-<br>teur|Le variateur a dépassé le temps autorisé dans<br>la limite de puissance.|X|C||
|0x5400|5174|Temporisation limite de<br>puissance mode moteur|Le variateur a dépassé le temps autorisé dans<br>la limite de puissance.|X|C||
|0x5480|4152|Erreur déclenchement<br>dans Afe|Détection de déclenchement du convertis-<br>seur.|X|C||
|0x54FD|4647|Fonction désactivée|La logique de protection maintient le déclen-<br>chement actif jusqu’à ce que la configura-<br>tion des niveaux de protection du module de<br>puissance soit prête.|X|C|C|
|0x54FE|4628|Fonction STO activée|La fonction STO s’active et empêche tout re-<br>démarrage involontaire tant que la demande<br>STO n’a pas été réinitialisée.|X|C||
|0x54FE|4629|Défaut STO canal A|La fonction STO (Arrêt sécurisé du couple)<br>s’active en raison d’un défaut d’écart : Le ca-<br>nal A n’est pas activé alors que le canal B est<br>activé.|X|C|C|
|0x54FE|4630|Défaut STO canal B|La fonction STO (Arrêt sécurisé du couple)<br>s’active en raison d’un défaut d’écart : Le ca-<br>nal B n’est pas activé alors que le canal A est<br>activé.|X|C|C|
|0x54FF|4149|Court-circuit du bus CC|Court-circuit interne détecté sur le bus CC.<br>Un entretien est nécessaire.|X|C|C|
|0x54FF|4150|Court-circuit du conden-<br>sateur CC|Court-circuit détecté sur un condensateur du<br>bus CC. Un entretien est nécessaire.|X|C|C|
|0x54FF|4151|Court-circuit du bus CC 2|Court-circuit détecté dans le condensateur<br>du bus CC. Un entretien est nécessaire.|X<br>X|C||

<span id="page-356"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**|**Action**|**de**|
|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événement**|**l’ondul**<br>**hâcheu**<br>**nage**|**eur et du**<br>**r de frei-**|
|||||**I**<br>**W**<br>**F**<br>**PF**|**Ondu-**<br>**leur**|**Frein**|
|0x5530|4790|Erreur de données de<br>contrôle|Une erreur de données a été détectée dans la<br>base de données de contrôle EEPROM.|X|||
|0x5530|4791|PUD non valide|Détection d’une erreur de données dans la<br>base de données EEPROM du module de<br>puissance.|X|C||
|0x6100|4134|Réglage de l’heure sys-<br>tème|L’heure du système est réglée.|X|||
|0x6100|4135|Erreur matérielle horloge<br>temps réel|Détection d’une erreur matérielle dans<br>l’horloge temps réel.|X|||
|0x6100|4304|Licence manquante|Une licence requise est manquante.|X|||
|0x6100|4349|Erreur d’authenticité|Une erreur de vérification d’authenticité des<br>fichiers s’est produite.|X|RC|C|
|0x6100|4351|Défaut système|Détection d’un défaut système. Voir les infor-<br>mations complémentaires pour plus de dé-<br>tails.|X|C|C|
|0x6100|4357|Panne du micrologiciel|Une panne du micrologiciel s’est produite et<br>des informations détaillées sont fournies.|X|C|C|
|0x6100|4567|État de la restauration|Fournit des informations sur l’opération de<br>restauration d’un réglage.|X|||
|0x6100|4568|Réinit. automatique|Toutes les conditions d’événement ont été ef-<br>facées et les événements déclenchés sont au-<br>tomatiquement réinitialisés.|X|||
|0x6100|4816|Débordement tâche PLC|La charge élevée de la CPU inhibe le fonc-<br>tionnement normal de l’application (débor-<br>dement de la tâche PLC).|X|||
|0x6100|4817|Erreur d’exécution PLC|Le PLC a cessé de répondre. L’application est<br>arrêtée.|X|C|C|
|0x6100|4832|DécouverteDeNœuds|Découverte et configuration des nœuds en<br>cours. La modulation est inhibée.|X|RC|C|
|0x6100|4833|Mise en service du nœud|Les nœuds sont actuellement mis en service.|X|C|C|
|0x6100|4834|Nœud manquant|Un nœud précédemment mis en service n’est<br>plus disponible. Le variateur attend que le<br>nœud soit disponible. Si le nœud a été sup-<br>primé, remettre le variateur en service.|X|||
|0x6100|4851|Redémarrage nécessaire|Un changement de configuration nécessite<br>un cycle progressif ou un cycle de puissance<br>pour prendre effet. La modulation est inhi-<br>bée.|X|C|C|

<span id="page-357"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**|**Action d**|**e**|
|---|---|---|---|---|---|---|
|**de**|**(déci-**|||**d'événement**|**l’ondule**|**ur et du**|
|**groupe**<br>**(Hex)**|**mal)**||||**hâcheu**<br>**nage**|**r de frei-**|
|||||**I**<br>**W**<br>**F**<br>**PF**|**Ondu-**<br>**leur**|**Frein**|
|0x6100|4853|StartupOccurrence|Cette occurrence masque diverses occur-<br>rences qui peuvent être actives au démar-<br>rage, que l’on ne souhaite pas montrer à<br>l’utilisateur final|X|||
|0x6100|4854|Réinitialisation à la de-<br>mande|La réinitialisation du variateur est demandée<br>par l’utilisateur et sera effectuée sous peu|X|C||
|0x6100|4855|Défaut interne|Détection d’un défaut interne. Mettre hors<br>tension puis sous tension, vérifier le câblage<br>le cas échéant. Contacter le prestataire de<br>service si le défaut persiste. Noter le numéro<br>de l’événement pour faciliter le dépannage<br>ultérieur.|X|RC|C|
|0x6100|4856|Défaut interne|Détection d’un défaut interne (connexion de-<br>puis le contrôleur). Mettre hors tension puis<br>sous tension, vérifier le câblage interne et<br>contacter le prestataire de service si le défaut<br>persiste. Noter le numéro de l’événement<br>pour faciliter le dépannage ultérieur.|X|C|C|
|0x6100|4857|Mise à jour du logiciel|Le variateur effectue actuellement une mise à<br>jour du logiciel.|X|||
|0x6100|5100|Démarrage désactivé dans<br>le sens de référence|Le démarrage est désactivé parce que « auto-<br>riser démarrage avant » ou « autoriser démar-<br>rage inversé » n’est pas activé via l’entrée.|X|||
|0x6180|5260|Simulation d’événement|L’événement portant le numéro 5260 est si-<br>mulé.|X<br>X|C|C|
|0x6180|5264|Simulation d’événement<br>SS2 Inst. 1|Simulation d’événement SS2 Instance 1.|X|C|C|
|0x6180|5265|Simulation d’événement<br>SS2 Inst. 2|Simulation d’événement SS2 Instance 2.|X|C|C|
|0x6181|4980|Une borne d’entrée digi-<br>tale n’est pas reconnue<br>par le système|Une borne d’entrée digitale inconnue du<br>système a été sélectionnée. Il est possible<br>qu’une option ait été déplacée ou supprimée.|X|||
|0x6181|4981|Une borne de sortie digi-<br>tale n’est pas reconnue<br>par le système|Une borne de sortie digitale inconnue du<br>système a été sélectionnée. Il est possible<br>qu’une option ait été déplacée ou supprimée.|X|||
|0x6181|4982|Une borne d’entrée analo-<br>gique n’est pas reconnue<br>par le système|Une borne d’entrée analogique inconnue du<br>système a été sélectionnée. Il est possible<br>qu’une option ait été déplacée ou supprimée.|X|||

<span id="page-358"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**|**Action**|**de**|
|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événement**<br>**I**<br>**W**<br>**F**<br>**PF**|**l’ondule**<br>**hâcheu**<br>**nage**<br>**Ondu-**<br>**leur**|**ur et du**<br>**r de frei-**<br>**Frein**|
|0x6181|4983|Une borne de sortie ana-<br>logique n’est pas recon-<br>nue par le système|Une borne de sortie analogique inconnue<br>du système a été sélectionnée. Il est possible<br>qu’une option ait été déplacée ou supprimée.|X|||
|0x6181|4984|Sortie digitale occupée|Une sortie digitale est utilisée par une autre<br>fonction ou un autre bus de terrain. Si un bus<br>de terrain a pris le contrôle d’une borne, il est<br>prioritaire sur la sélection des paramètres.|X|||
|0x6181|4985|Sortie analogique occu-<br>pée|Une sortie analogique est utilisée par une<br>autre fonction ou un autre bus de terrain.<br>Si un bus de terrain a pris le contrôle d’une<br>borne, il est prioritaire sur la sélection des pa-<br>ramètres.|X|||
|0x61F7|4800|Espace de stockage faible|L’espace de stockage disponible pour le sys-<br>tème de fichiers est bas.|X|||
|0x61F7|4801|Stockage enregistreur de<br>données|Les limites de restriction de volume em-<br>pêchent le stockage de fichiers de capture de<br>journaux de données supplémentaires.|X|||
|0x61F7|4802|Stockage du journal des<br>événements|Les limites de restriction de volume em-<br>pêchent le stockage de fichiers de capture de<br>journaux d’événements supplémentaires.|X|||
|0x61FB|4600|Défaut communication<br>option|Détection d’un défaut de communication<br>avec une option. Mettre hors tension puis<br>sous tension, vérifier que l’option est cor-<br>rectement installée. Contacter le fournis-<br>seur Danfoss ou le service de maintenance<br>si le défaut persiste. Noter le numéro de<br>l’événement pour faciliter le dépannage ulté-<br>rieur.|X|RC|C|
|0x61FB|4601|Erreur de communication<br>interne|Détection d’une erreur de communication in-<br>terne. Mettre hors tension puis sous tension,<br>vérifier le câblage le cas échéant. Contacter<br>le prestataire de service si le défaut persiste.<br>Noter le numéro de l’événement pour faciliter<br>le dépannage ultérieur.|X|RC|C|

<span id="page-359"></span>

|**Numéro**<br>**de**<br>**groupe**<br>**(Hex)**|**Chiffre**<br>**(déci-**<br>**mal)**|**Nom affichage**|**Description**|**Type**<br>**d'événement**<br>**I**<br>**W**<br>**F**<br>**PF**|**Action d**<br>**l’ondule**<br>**hâcheu**<br>**nage**<br>**Ondu-**<br>**leur**|**e**<br>**ur et du**<br>**r de frei-**<br>**Frein**|
|---|---|---|---|---|---|---|
|0x61FB|4602|Défaut communication<br>option|Détection d’un défaut de communication<br>avec une option. Mettre hors tension puis<br>sous tension, vérifier que l’option est cor-<br>rectement installée. Contacter le fournis-<br>seur Danfoss ou le service de maintenance<br>si le défaut persiste. Noter le numéro de<br>l’événement pour faciliter le dépannage ulté-<br>rieur.|X|C|C|
|0x61FB|4607|Erreur de communication<br>interne|Détection d’une erreur de communication in-<br>terne. Mettre l’appareil hors tension puis sous<br>tension, vérifier le câblage le cas échéant.<br>Contacter le fournisseur Danfoss ou le dépar-<br>tement service si le défaut persiste. Noter le<br>numéro de l’événement pour faciliter le dé-<br>pannage ultérieur.|X|C|C|
|0x61FB|4631|Erreur de communication<br>interne|Détection d’une erreur de communication in-<br>terne. Mettre l’appareil hors tension puis sous<br>tension, vérifier le câblage le cas échéant.<br>Contacter le fournisseur Danfoss ou le dépar-<br>tement service si le défaut persiste. Noter le<br>numéro de l’événement pour faciliter le dé-<br>pannage ultérieur.|X|RC|C|
|0x61FB|4632|Erreur de communication<br>interne|Détection d’une erreur de communication in-<br>terne. Mettre hors tension puis sous tension,<br>vérifier le câblage le cas échéant. Contacter<br>le prestataire de service si le défaut persiste.<br>Noter le numéro de l’événement pour faciliter<br>le dépannage ultérieur.|X|||
|0x61FB|4654|Nœud de contrôle décon-<br>necté|Le chemin de communication interne vers<br>un ou plusieurs nœuds de commande est dé-<br>connecté.|X|||
|0x61FC|4605|Erreur de communication<br>interne|Détection d’une erreur de communication in-<br>terne. Mettre hors tension puis sous tension,<br>vérifier le câblage le cas échéant. Contacter<br>le prestataire de service si le défaut persiste.<br>Noter le numéro de l’événement pour faciliter<br>le dépannage ultérieur.|X|C|C|

<span id="page-360"></span>

|**Numéro**<br>**de**<br>**groupe**<br>**(Hex)**|**Chiffre**<br>**(déci-**<br>**mal)**|**Nom affichage**|**Description**|**Type**<br>**d'événement**<br>**I**<br>**W**<br>**F**|**PF**|**Action**<br>**l’ondule**<br>**hâcheu**<br>**nage**<br><br>**Ondu-**<br>**leur**|**de**<br>**ur et du**<br>**r de frei-**<br>**Frein**|
|---|---|---|---|---|---|---|---|
|0x61FC|4606|Erreur de communication<br>interne|Détection d’une erreur de communication in-<br>terne. Mettre l’appareil hors tension puis sous<br>tension, vérifier le câblage le cas échéant.<br>Contacter le fournisseur Danfoss ou le dépar-<br>tement service si le défaut persiste. Noter le<br>numéro de l’événement pour faciliter le dé-<br>pannage ultérieur.|X||C|C|
|0x61FC|4639|Erreur de synchronisation<br>du bus haute vitesse|Erreur interne détectée entre le raccorde-<br>ment du bus haute vitesse et l’unité de<br>contrôle parallèle.|X||C|C|
|0x61FC|4648|Erreur de bus haute vi-<br>tesse|Erreur interne détectée entre le raccorde-<br>ment du bus haute vitesse et l’unité de<br>contrôle parallèle.|X||C|C|
|0x61FC|4858|Défaut interne|Détection d’un défaut interne. Le système de<br>puissance n’a pas reçu la référence requise<br>pour la modulation. Mettre l’appareil hors<br>tension puis sous tension, vérifier le câblage<br>le cas échéant. Contacter le fournisseur Dan-<br>foss ou le département service si le défaut<br>persiste. Noter le numéro de l’événement<br>pour faciliter le dépannage ultérieur.|X<br>X||C||
|0x61FC|4859|Défaut interne|Détection d’un défaut interne (connexion<br>du système d’alimentation). Mettre hors ten-<br>sion puis sous tension, vérifier le câblage<br>interne et contacter le prestataire de ser-<br>vice si le défaut persiste. Noter le numéro de<br>l’événement pour faciliter le dépannage ulté-<br>rieur.|X<br>X||C||
|0x61FC|4860|Ajustement de l’heure im-<br>prévu|Détection d’un défaut interne (réglage<br>d’heure imprévu). Mettre hors tension puis<br>sous tension, vérifier le câblage interne et<br>contacter le prestataire de service si le défaut<br>persiste. Noter le numéro de l’événement<br>pour faciliter le dépannage ultérieur.|X||C|C|
|0x61FC|4861|Défaut synchronisation|Détection d’un défaut interne (erreur de syn-<br>chronisation de l’heure entre le contrôleur<br>et le système d’alimentation). Mettre hors<br>tension puis sous tension, vérifier le câblage<br>interne et contacter le prestataire de ser-<br>vice si le défaut persiste. Noter le numéro de<br>l’événement pour faciliter le dépannage ulté-<br>rieur.|X||C|C|

<span id="page-361"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**||**Action**|**de**|
|---|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'évén**|**ement**|**l’ondule**<br>**hâcheu**<br>**nage**|**ur et du**<br>**r de frei-**|
|||||**I**<br>**W**|**F**<br>**PF**|**Ondu-**<br>**leur**|**Frein**|
|0x61FC|4862|PDS|Détection d’une erreur de communication in-<br>terne. Effectuer un cycle de puissance, vérifier<br>le câblage le cas échéant, puis contacter le<br>fournisseur Danfoss ou le service d’entretien<br>si le défaut persiste. Noter le numéro de<br>l’événement pour faciliter le dépannage ulté-<br>rieur.||X|C|C|
|0x61FC|4863|Défaut interne|Détection d’un défaut interne (connexion<br>au système d’alimentation). Mettre hors ten-<br>sion puis sous tension, vérifier le câblage<br>interne et contacter le prestataire de ser-<br>vice si le défaut persiste. Noter le numéro de<br>l’événement pour faciliter le dépannage ulté-<br>rieur.||X|C|C|
|0x61FF|4608|Panne interne détectée|Détection d’une panne interne.||X|||
|0x61FF|4609|Panne d’E/S détectée|Une panne d’E/S a été détectée.||X|||
|0x6320|4350|Erreur de configuration|Détection d’une configuration système non<br>valide.|X|X|C|C|
|0x6320|5301|Config. contrôle non va-<br>lide.|Une configuration de contrôle non valide<br>empêche le fonctionnement.|X|X|C||
|0x6320|5302|Démarrage bloqué|Le démarrage du moteur est bloqué. Vérifier<br>le Mot d’état prêt du contrôle moteur corres-<br>pondant à la cause.|X|X|C||
|0x7012|5604|Retour du moteur inversé|Le signal de retour fonctionnait dans le sens<br>négatif ta,dis que le moteur fonctionnait<br>dans le sens positif.||X|C|C|
|0x7012|5605|Aucun retour moteur|Le signal de retour est nul ou très faible.||X|C|C|
|0x7080|5220|État incorrect du retour de<br>freinage|L’état du signal de retour du frein méca-<br>nique est incorrect. L’état du signal de retour<br>doit refléter l’état du frein, sauf pendant les<br>phases d’ouverture et de fermeture.|X||||
|0x7080|5221|Dépassement temps<br>amorçage du frein|Le délai d'amorçage du frein a expiré. Le<br>variateur n’a pas pu générer le couple<br>d'amorçage configuré pour ouvrir le frein en<br>toute sécurité.|X||||
|0x7080|5222|Temporisation signal de<br>retour de freinage|Le signal de retour de freinage a expiré. Le<br>signal de retour indique que le frein méca-<br>nique ne s’est pas ouvert ou fermé dans le<br>délai imparti.|X||||

<span id="page-362"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**||**Action**|**de**|
|---|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événe**<br>**I**<br>**W**|**ment**<br>**F**<br>**PF**|**l’ondul**<br>**hâcheu**<br>**nage**<br><br>**Ondu-**<br>**leur**|**eur et du**<br>**r de frei-**<br>**Frein**|
|0x7080|5225|Erreur de glissement du<br>frein|Détection d’un glissement supérieur à la li-<br>mite définie dans le frein mécanique. Vérifier<br>l’état du frein mécanique.|X||||
|0x70FF|4128|Panne du ventilateur de<br>contrôle|Le ventilateur de refroidissement de la carte<br>de commande ne fonctionne pas à la vitesse<br>demandée.|X||||
|0x70FF|4129|Panne ventilateur princi-<br>pal|Le ventilateur de refroidissement principal<br>ne suit pas sa vitesse de référence. Vérifier le<br>câblage du ventilateur et assurez-vous qu’il<br>n’est pas bloqué ou encrassé. Remplacer le<br>ventilateur si nécessaire.|X||||
|0x70FF|4130|Panne du ventilateur in-<br>terne|Le ventilateur interne fonctionne en dessous<br>de sa vitesse de référence. Vérifier le câblage<br>du ventilateur et assurez-vous qu’il n’est pas<br>bloqué ou encrassé. Remplacer le ventilateur<br>si nécessaire.|X||||
|0x70FF|4133|Défaut vitesse ventilateur<br>LCL|Le ventilateur de refroidissement LCL ne suit<br>pas la sortie commandée.||X|C|C|
|0x7110|5204|Test de la résistance de<br>freinage actif|Le test de la résistance de freinage est actif.<br>Le fonctionnement normal du variateur est<br>impossible.|X||||
|0x7110|5205|Échec du test de la résis-<br>tance de freinage|Le test de la résistance de freinage a échoué.<br>Vérifier la résistance de freinage et ses<br>connexions.||X|C|C|
|0x7110|5206|Test de résistance de frei-<br>nage réussi|Le test de la résistance de freinage a été ef-<br>fectué correctement.|X||||
|0x7111|4403|Commutateur hâcheur de<br>freinage court-circuité|Un court-circuit est détecté au niveau du<br>commutateur du hâcheur de freinage, ce qui<br>peut être dangereux. Couper l’alimentation.<br>Un entretien est nécessaire.|X|X|C||
|0x7113|4400|Surcharge du hâcheur de<br>freinage|Détection d’une surcharge du hâcheur de<br>freinage. Réduire le niveau de tension du<br>frein et vérifier la valeur nominale de la résis-<br>tance de freinage.|X|X|C|C|
|0x7113|4401|Temp. élevée résistance<br>de freinage|La température de la résistance de freinage<br>est trop élevée. Vérifier la valeur nominale de<br>la résistance de freinage et les conditions de<br>refroidissement. Réduire la puissance géné-<br>rée.|X|X|C|C|

<span id="page-363"></span>

|**Numéro**<br>**de**<br>**groupe**<br>**(Hex)**|**Chiffre**<br>**(déci-**<br>**mal)**|**Nom affichage**|**Description**|**Type**<br>**d'événe**<br>**I**<br>**W**|**ment**<br>**F**<br>**PF**|**Action d**<br>**l’ondule**<br>**hâcheur**<br>**nage**<br><br>**Ondu-**<br>**leur**|**e**<br>**ur et du**<br>**de frei-**<br>**Frein**|
|---|---|---|---|---|---|---|---|
|0x7113|4402|Résistance de freinage<br>manquante|La résistance de freinage ou sa connexion est<br>manquante.|X|X|C||
|0x7113|4404|Panne frein|Panne du frein détectée. Des tests supplé-<br>mentaires permettront de déterminer la<br>source de la panne. Mettre en roue libre<br>d’abord pour effectuer le test.|X||C||
|0x7120|4177|Surcharge thermique mo-<br>teur|Détection d’une surcharge thermique du mo-<br>teur. Vérifier si le couple de l’arbre est trop<br>élevé.|X|X|C||
|0x7120|4178|Vitesse du moteur élevée|La vitesse du moteur est supérieure à la plage<br>de fonctionnement normale.|X|X|C||
|0x7120|4179|Courant AMA bas|Le courant nominal du moteur est trop<br>faible pour obtenir des résultats précis de<br>l’adaptation automatique au moteur (AMA).|X||||
|0x7120|4180|Erreur de détection angle<br>du rotor|La détection de l’angle du rotor a échoué.<br>Cela peut indiquer que le moteur n’est pas<br>adapté au variateur ou que le moteur est ab-<br>sent.|X|X|C||
|0x7120|4181|Faible saillance du moteur<br>pour le mode d’injection<br>haute fréquence|La saillance du moteur est trop faible pour le<br>mode d’injection HF.|X|X|C||
|0x7120|4382|Rotor bloqué|Le rotor est verrouillé.|X|X|C||
|0x7120|5200|AMA active|L’AMA (adaptation automatique au moteur)<br>est active. Il est impossible de faire fonction-<br>ner le moteur normalement. Appliquer un si-<br>gnal de démarrage pour exécuter l’AMA.|X||||
|0x7120|5201|Données moteur AMA|La mesure des données du moteur de l’AMA<br>(adaptation automatique au moteur) a<br>échoué.||X|C|C|
|0x7120|5202|Type de moteur AMA|La détection du type de moteur de l’AMA<br>(adaptation automatique au moteur) a<br>échoué.||X|C|C|
|0x7120|5203|AMA réussie|L’AMA (adaptation automatique au moteur) a<br>été effectuée correctement.|X||||
|0x7120|5300|Données moteur non va-<br>lides|Des données moteur non valides empêchent<br>le fonctionnement. Vérifier les réglages des<br>données du moteur.|X|X|C||
|0x7120|5600|Test de retour actif|Fonctionnement normal interrompu pour<br>réaliser un cycle de test de retour du moteur.|X||||

<span id="page-364"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**||**Action**|**de**|
|---|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événement**||**l’ondul**<br>**hâcheu**<br>**nage**|**eur et du**<br>**r de frei-**|
|||||**I**<br>**W**<br>**F**|**PF**|**Ondu-**<br>**leur**|**Frein**|
|0x7120|5601|Test de retour réussi|Le test de retour du moteur a pu vérifier le si-<br>gnal de retour du moteur.|X||||
|0x7120|5602|Retour résolution/pôles<br>élevé|Le signal de retour était plus lent que prévu.|X||C|C|
|0x7120|5603|Retour résolution/pôles<br>faible|Le signal de retour était plus rapide que<br>prévu.|X||C|C|
|0x7120|5606|Retour peu stable|Le signal de retour était incohérent.|X||C|C|
|0x7122|4182|Perte de synchronisation<br>moteur|Sélectionnez la réponse du variateur en cas<br>de perte de la synchronisation entre le mo-<br>teur et le variateur. Ceci est valable unique-<br>ment en cas d’utilisation d’un aimant perma-<br>nent ou d’un moteur à réluctance.|X<br>X||C||
|0x72FF|4417|Défaut option de retour|L’option de retour indique une condition de<br>défaut.|X||C|C|
|0x7300|4207|Configuration du capteur|Détection d’une erreur de configuration du<br>capteur. Capteur manquant, imprévu ou mal<br>connecté.|X||RC||
|0x7310|4418|Mauvais retour vitesse|La valeur du retour vitesse n’est pas fiable.|X||C||
|0x7500|4638|Perte de connexion entre<br>variateurs|La connexion entre les variateurs ne fonc-<br>tionne plus.|X<br>X||C|C|
|0x7580|5141|Perte de connexion de<br>panneau de commande|La connexion au panneau de commande ne<br>fonctionne plus. La commande via le pan-<br>neau de commande est libérée.|||||
|0x7580|5142|Perte de connexion PC|La connexion à l’outil PC ne fonctionne plus.<br>La commande PC est relâchée.|||||
|0x8100|4256|Conflit d’adresse|Le bus de terrain a détecté un conflit<br>d’adresses sur le réseau qui a provoqué la<br>désactivation de l’appareil.|X||||
|0x8100|4257|Défaut du câble Ethernet|En l’absence de lien, une mesure est effec-<br>tuée pour déterminer la distance jusqu’à<br>l’autre extrémité du câble. Cet avertissement<br>apparaît à des distances mesurées > 4 m.<br>Cela peut se produire lorsque l’appareil à<br>l’extrémité est éteint, débranché ou que le<br>câble est cassé. Vérifier le câble à la distance<br>indiquée dans les informations détaillées.|X||||

<span id="page-365"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**|**Action d**|**e**|
|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événement**<br>**I**<br>**W**<br>**F**<br>**PF**|**l’ondule**<br>**hâcheur**<br>**nage**<br>**Ondu-**<br>**leur**|**ur et du**<br>**de frei-**<br>**Frein**|
|0x8100|4258|Configuration bus de ter-<br>rain non valide|Détection d’un problème dû à une configu-<br>ration non valide de la connexion au bus de<br>terrain. Fonctionnalités non prises en charge<br>par l’appareil, non concordance entre les<br>fonctionnalités configurées et celles réelle-<br>ment disponibles ou modules non dispo-<br>nibles sur cet appareil. Voir les détails supplé-<br>mentaires.|X<br>X|||
|0x8100|4260|Contrôleur redondant<br>manquant|Un ou plusieurs des contrôleurs de bus de<br>terrain prévus sont absents.|X|||
|0x8100|4261|Non-concordance topolo-<br>gie bus de terrain|La topologie actuelle du bus de terrain ne<br>correspond pas à celle fournie lors de la mise<br>en service.|X|||
|0x8100|4263|État de la liaison Ethernet<br>modifié|Détection d’un changement de l’état de la<br>liaison Ethernet. Des détails sur le port et<br>l’état se trouvent dans les informations sup-<br>plémentaires.|X|||
|0x8100|4265|Erreur de redondance<br>Ethernet|Chemin physique primaire ou de secours<br>manquant.|X|||
|0x8100|4266|Redondance câble X1|Indique que le chemin physique entre<br>l’interface X1 et le contrôleur est absent ou<br>mal configuré.|X|||
|0x8100|4267|Redondance câble X2|Indique que le chemin physique entre<br>l’interface X2 et le contrôleur est absent ou<br>mal configuré.|X|||
|0x8100|4268|FieldbusStartUp|Occurrence interne pour masquer<br>l’occurrence TNon-concordance de topologie<br>au démarrage|X|||
|0x8100|4269|Protocole de synchronisa-<br>tion réseau|Informations sur le serveur NTP. Voir les infor-<br>mations détaillées.|X|||
|0x8100|4280|Le contrôleur ne fonc-<br>tionne pas|Le contrôleur n’est pas dans l’état RUN.|X|||
|0x8100|4281|Changement de configu-<br>ration de l’interface|La configuration de l’interface d’un port<br>Ethernet a changé. Voir les informations dé-<br>taillées.|X|||
|0x8100|5162|Source de commande al-<br>ternative en raison d’une<br>temporisation du bus de<br>terrain|La temporisation des données de traitement<br>du bus de terrain a entraîné un changement<br>de la source de commande alternative.|X|||

<span id="page-366"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**||**Action d**|**e**|
|---|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événement**<br>**I**<br>**W**<br>**F**|**PF**|**l’ondule**<br>**hâcheur**<br>**nage**<br>**Ondu-**<br>**leur**|**ur et du**<br>**de frei-**<br>**Frein**|
|0x81FD|4270|Aucune connexion Mod-<br>bus TCP|Aucune communication Modbus TCP n’est<br>actuellement établie. Cette erreur peut se<br>produire avant l’établissement de la première<br>connexion, ou en cas d’interruption de toutes<br>les connexions (de manière perturbatrice ou<br>non).|X||||
|0x81FD|4271|Aucune connexion PROFI-<br>NET|Aucune communication PROFINET I/O n’est<br>actuellement établie. Cette erreur peut se<br>produire avant l’établissement de la première<br>connexion, ou en cas d’interruption de toutes<br>les connexions (de manière perturbatrice ou<br>non).|X||||
|0x81FD|4272|Aucune connexion<br>EtherNet/IP|Aucune communication Ethernet/IP n’est ac-<br>tuellement établie. Cette erreur peut se pro-<br>duire avant l’établissement de la première<br>connexion, ou en cas d’interruption de toutes<br>les connexions (de manière perturbatrice ou<br>non).|X||||
|0x81FD|4273|Aucune connexion Ether-<br>CAT|Aucune communication EtherCAT n’est ac-<br>tuellement établie. Cette erreur se produit au<br>démarrage avant l’établissement de la pre-<br>mière connexion, ou en cas d’interruption de<br>toutes les connexions (de manière perturba-<br>trice ou non).|X||||
|0x81FD|4282|Aucune connexion Mod-<br>bus RTU|Aucune communication Modbus RTU n’est<br>actuellement établie. Cet événement se pro-<br>duit au démarrage avant l’établissement de la<br>première connexion, ou en cas d’interruption<br>de toutes les connexions (de manière pertur-<br>batrice ou non).|X||||
|0x81FE|4274|Perte I/O Modbus TCP|Une ou plusieurs connexions E/S du bus de<br>terrain ont échoué. Cette condition peut<br>se produire en cas d’interruption d’une<br>connexion E/S de bus de terrain établie, par<br>exemple, à cause de la rupture d’un câble, ou<br>encore d’une coupure de courant sur le PLC<br>ou d’autres composants de l’infrastructure.|X||||

<span id="page-367"></span>

|**Numéro**<br>**de**<br>**groupe**<br>**(Hex)**|**Chiffre**<br>**(déci-**<br>**mal)**|**Nom affichage**|**Description**|**Type**<br>**d'événement**<br>**I**<br>**W**<br>**F**<br>**PF**|**Action d**<br>**l’ondule**<br>**hâcheur**<br>**nage**<br>**Ondu-**<br>**leur**|**e**<br>**ur et du**<br>**de frei-**<br>**Frein**|
|---|---|---|---|---|---|---|
|0x81FE|4275|Perte d’E/S PROFINET|Une ou plusieurs connexion(s) E/S du bus<br>de terrain a/ont échoué. Cette condition<br>peut se produire en cas d’interruption d’une<br>connexion E/S de bus de terrain établie, par<br>exemple, à cause de la rupture d’un câble, ou<br>encore d’une coupure de courant sur le PLC<br>ou d’autres composants de l’infrastructure.|X|||
|0x81FE|4276|Perte d’E/S Ethernet/IP|Une ou plusieurs connexion(s) E/S du bus<br>de terrain a/ont échoué. Cette condition<br>peut se produire en cas d’interruption d’une<br>connexion E/S de bus de terrain établie, par<br>exemple, à cause de la rupture d’un câble, ou<br>encore d’une coupure de courant sur le PLC<br>ou d’autres composants de l’infrastructure.|X|||
|0x81FE|4277|Perte de la connexion<br>EtherCAT|Une ou plusieurs connexions E/S du bus de<br>terrain ont échoué. Cette condition peut<br>se produire en cas d’interruption d’une<br>connexion E/S de bus de terrain établie, par<br>exemple, à cause de la rupture d’un câble, ou<br>encore d’une coupure de courant sur le PLC<br>ou d’autres composants de l’infrastructure.|X|||
|0x81FE|4283|Perte de connexion Mod-<br>bus RTU|Une ou plusieurs connexions E/S du bus de<br>terrain ont échoué. Cette condition peut<br>se produire en cas d’interruption d’une<br>connexion E/S de bus de terrain établie, par<br>exemple, à cause de la rupture d’un câble, ou<br>encore d’une coupure de courant sur le PLC<br>ou d’autres composants de l’infrastructure.|X|||
|0x81FF|4278|Temporisation des don-<br>nées de process primaires|Les données d’E/S du bus de terrain n’ont pas<br>mis à jour les données de process surveillées<br>par la surveillance de données de process pri-<br>maire (Watchdog1). Cela peut arriver en cas<br>de perte de contrôle du bus de terrain ou si<br>les données d’E/S actuellement transférées<br>ne sont pas valides.|X|C|C|
|0x81FF|4279|Temporisation données<br>de process secondaire|Les données d’E/S du bus de terrain n’ont pas<br>mis à jour les données de process surveillées<br>par la surveillance de données de process se-<br>condaire (Watchdog2). Cela peut arriver en<br>cas de perte de contrôle du bus de terrain ou<br>si les données d’E/S actuellement transférées<br>ne sont pas valides.|X|C|C|

<span id="page-368"></span>

|**Numéro**<br>|**Chiffre**<br>|**Nom affichage**|**Description**|**Type**<br>|**Action**<br>|**de**<br>|
|---|---|---|---|---|---|---|
|**de**<br>**groupe**<br>**(Hex)**|**(déci-**<br>**mal)**|||**d'événement**|**l’ondul**<br>**hâcheu**<br>**nage**|**eur et du**<br>**r de frei-**|
|||||**I**<br>**W**<br>**F**<br>**PF**|**Ondu-**<br>**leur**|**Frein**|
|0x8331|5171|Temporisation limite de<br>couple mode moteur|Le variateur a dépassé la durée autorisée<br>dans la limite de couple.|X|C||
|0x8331|5172|Temporisation limite de<br>couple mode générateur|Le variateur a dépassé la durée autorisée<br>dans la limite de couple.|X|C||
|0x8400|5210|Inf. à la vitesse min.|Le contrôleur de vitesse a détecté que la<br>vitesse est inférieure à la vitesse minimale<br>configurée.|X|C|C|
|0x8400|5211|Inf. à la vitesse min.|Le contrôleur de vitesse a détecté que la<br>vitesse est inférieure à la vitesse minimale<br>configurée.|X|||
|0x8400|5290|Vitesse trop élevée|Le contrôleur de vitesse a détecté que la vi-<br>tesse est supérieure au maximum configuré.|X|C|C|
|0x8400|5291|Vitesse trop élevée|Le contrôleur de vitesse a détecté que la vi-<br>tesse est supérieure au maximum configuré.|X|||
|0x8400|5292|Démarrage inf. à la vitesse<br>min.|Le démarrage a pris trop de temps. La vitesse<br>minimale n’a pas été atteinte dans le délai<br>imparti configuré.|X|C|C|
|0x8611|4192|Erreur suivi de position|La position réelle n’est pas conforme à la<br>plage autorisée pendant plus longtemps que<br>le délai d’erreur de position.|X|||
|0x8612|4193|Limite de position positive|La position du moteur n’est pas conxforme à<br>la plage autorisée (PositionMax).|X<br>X|C|C|
|0x8612|4194|Ordre de position rejeté|L’ordre de position a été refusé en raison de la<br>fin de course logicielle de positionnement.|X|||
|0x8612|4195|Limite fin de course maté-<br>rielle positive|Le contrôleur de positionnement a détecté<br>un dépassement des limites de fin de course<br>matérielle positives sur le variateur.|X<br>X|C|C|
|0x8612|4196|Limite de position néga-<br>tive|La position du moteur n’est pas conforme à la<br>plage autorisée (PositionMin).|X<br>X|C|C|
|0x8612|4197|Limite fin de course maté-<br>rielle négative|Le contrôleur de positionnement a détecté<br>un dépassement des limites de fin de course<br>matérielle négatives sur le variateur.|X<br>X|C|C|
|0x9080|5230|Perte de charge détectée|Le variateur ne détecte aucune charge sur<br>l’arbre moteur.||||
|0xF004|5270|Estimation de l’inertie ac-<br>tive|Le variateur est prêt à effectuer l’estimation<br>de l’inertie. Une commande de démarrage<br>est requise.|X|||
|0xF004|5271|Échec de l’estimation de<br>l’inertie|L’estimation de l’inertie a échoué.|X|C|C|

<span id="page-369"></span>

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**||**Action d**|**e**|
|---|---|---|---|---|---|---|---|
|**de**|**(déci-**|||**d'événe**|**ment**|**l’ondule**|**ur et du**|
|**groupe**<br>**(Hex)**|**mal)**|||||**hâcheur**<br>**nage**|**de frei-**|
|||||**I**<br>**W**|**F**<br>**PF**|**Ondu-**<br>**leur**|**Frein**|
|0xF004|5272|Estimation de l’inertie<br>réussie|L’estimation de l’inertie a été effectuée cor-<br>rectement.|X||||
|0xFF01|5123|Exception externe 1|Exception externe 1.||X|C||
|0xFF01|5124|Exception externe 2|Exception externe 2.||X|C||
|0xFF02|5701|Maintenance préventive 1|Demande de service de maintenance<br>préventive 1.|X||||
|0xFF02|5702|Maintenance préventive 2|Demande de service de maintenance<br>préventive 2.|X||||
|0xFF02|5703|Maintenance préventive 3|Demande de service de maintenance<br>préventive 3.|X||||
|0xFF02|5704|Maintenance préventive 4|Demande de service de maintenance<br>préventive 4.|X||||
|0xFF02|5705|Maintenance préventive 5|Demande de service de maintenance<br>préventive 5.|X||||
|0xFF02|5706|Maintenance préventive 6|Demande de service de maintenance<br>préventive 6.|X||||
|0xFF02|5707|Maintenance préventive 7|Demande de service de maintenance<br>préventive 7.|X||||
|0xFF02|5708|Maintenance préventive 8|Demande de service de maintenance<br>préventive 8.|X||||
|0xFF02|5709|Maintenance préventive 9|Demande de service de maintenance<br>préventive 9.|X||||
|0xFF02|5710|Maintenance<br>préventive 10|Demande de service de maintenance<br>préventive 10.|X||||
|0xFF06|5901|Erreur d’entrée logique|La fonction d’entrée configurée signale une<br>erreur.|X||||
|0xFF06|5902|Erreur de sortie logique|La fonction de sortie configurée signale une<br>erreur.|X||||
|0xFF06|5903|Erreur de configuration du<br>bloc logique|La configuration du bloc logique est incor-<br>recte.|X||||
|0xFF06|5904|Erreur d’état logique|Le traitement de l’état logique signale une er-<br>reur.|X||||

<span id="page-370"></span>

**Tableau 31: Tableau récapitulatif Basic I/O**

|**Numéro**|**Chiffre**|**Nom affichage**|**Description**|**Type**|**Action**|**de**|
|---|---|---|---|---|---|---|
|**de**|**(déci-**|||**d'événement**|**l’ondule**|**ur et du**|
|**groupe**<br>**(Hex)**|**mal)**||||**hâcheu**<br>**nage**|**r de frei-**|
|||||**I**<br>**W**<br>**F**|**PF**<br>**Ondu-**<br>**leur**|**Temps**<br>**de**|
|0x5110|4224|Surcharge sur l’entrée ana-<br>logique|Surcharge d’entrée analogique détectée.|X|RC||
|0x5112|4226|Surcharge d’alimentation<br>24 V|Surcharge d’alimentation 24 V détectée.|X|RC||
|0x511A|4227|Surcharge d’alimentation<br>10 V|Surcharge d’alimentation 10 V détectée.|X|RC||
|0x5160|4225|Surcharge de sortie digi-<br>tale|Surcharge de sortie digitale détectée.|X|RC||
|0x7502|4416|Entrée analogique zéro si-<br>gnal|Détection d’un événement de perte du signal<br>sur une borne d’entrée analogique.|X|RC||

* indique que la réponse de l’événement peut être configurée à l’aide d’un paramètre.

<span id="page-371"></span>

<span id="page-372"></span>

![](../_img/p0372-00.png){width=518px}

![](../_img/p0372-01.png){width=137px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Toutes les informations, incluant sans s’y limiter, les informations sur la sélection du produit, son application ou son utilisation, son design, son poids, ses dimensions, sa capacité ou toute autre donnée technique mentionnée dans les manuels du produit, les catalogues, les descriptions, les publicités, etc., qu’elles soient diffusées par écrit, oralement, électroniquement, sur internet ou par téléchargement, sont considérées comme purement indicatives et ne sont contraignantes que si et dans la mesure où elles font explicitement référence à un devis ou une confirmation de commande. Danfoss n’assume aucune responsabilité quant aux erreurs qui se seraient glissées dans les catalogues, brochures, vidéos et autres documentations. Danfoss se réserve le droit d’apporter sans préavis toutes modifications à ses produits. Cela s’applique également aux produits commandés mais non livrés, si ces modifications n’affectent pas la forme, l'adéquation ou le fonctionnement du produit. Toutes les marques commerciales citées dans ce document sont la propriété de Danfoss A/S ou des sociétés du groupe Danfoss. Danfoss et le logo Danfoss sont des marques déposées de Danfoss A/S. Tous droits réservés.

M00104

*136R0283*
