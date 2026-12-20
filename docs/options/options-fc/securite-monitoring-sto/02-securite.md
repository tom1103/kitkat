# 2 Sécurité

## 2.1 Symboles de sécurité

Les symboles suivants sont utilisés dans ce manuel :

**AVERTISSEMENT**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures graves ou le décès.**

**ATTENTION**

**Indique une situation potentiellement dangereuse qui peut entraîner des blessures superficielles à modérées. Ce signe peut aussi être utilisé pour mettre en garde contre des pratiques non sûres.**

**AVIS!**

**Fournit des informations importantes, notamment sur les situations qui peuvent entraîner des dégâts matériels.**

## 2.2 Personnel qualifié

Les produits ne peuvent être assemblés, installés, programmés, mis en service, entretenus et mis hors service que par des personnes aux compétences éprouvées. Les personnes aux compétences éprouvées :

- sont des ingénieurs électriciens qualifiés ou des personnes ayant été formées par des ingénieurs électriciens qualifiés et possédant l’expérience adéquate pour exploiter des dispositifs, des systèmes, une installation ou des machines conformément aux normes générales et aux directives relatives à la technologie de sécurité ;

- maîtrisent les réglementations de base concernant la santé et la sécurité, et la prévention des accidents ;

- ont lu et compris les consignes de sécurité fournies dans ce manuel et les instructions données dans le manuel d’utilisation du variateur de fréquence ;

- ont une bonne connaissance des normes générales et spécialisées applicables à l’application spécifique.

Les utilisateurs des systèmes de variateur de puissance (associés à la sécurité) (PDS(SR)) sont chargés :

- d’analyser les risques et les dangers de l’application ;

- d’autres sous-systèmes et de valider les signaux et les ordres en provenance de ceux-ci ;

- de concevoir des systèmes de commande liés à la sécurité et appropriés (matériel, logiciel, paramétrage, etc.).

### Mesures de protection

- Seul du personnel qualifié et expérimenté est autorisé à installer et mettre en service les systèmes de sécurité.

- Installer le variateur de fréquence dans une armoire IP54 selon la norme CEI 60529 ou dans un environnement équivalent. Dans des applications spéciales, un indice de protection nominale supérieur peut être nécessaire.

- Le câble situé entre l’option de sécurité et le dispositif de sécurité externe doit être protégé contre les courts-circuits conformément à la norme ISO 13849-2 tableau D.4. Si des forces externes influencent l’axe du moteur (p. ex. charges suspendues), des mesures supplémentaires (p. ex. frein de maintien de sécurité) sont nécessaires pour éliminer tout danger.

## 2.3 Précautions de sécurité

Consulter le chapitre Sécurité du manuel d’utilisation/des guides à des fins de précautions de sécurité générale.

**ATTENTION**

**Après l’installation de la fonction STO, procéder à un essai de mise en service comme indiqué au chapitre 4.5 Essai de mise en service de la fonction STO. Un essai de mise en service réussi est obligatoire après la première installation et après chaque modification de l’installation de sécurité.**

**AVERTISSEMENT**

### RISQUE DE DÉCÈS OU DE BLESSURES GRAVES

**Si des forces externes agissent sur le moteur, p. ex. en cas d’axe vertical (charges suspendues) et si un mouvement involontaire, lié à la gravité par exemple, est susceptible d’entraîner un danger, le moteur doit être équipé de dispositifs supplémentaires de protection contre les chutes. Par exemple, installer des freins mécaniques supplémentaires.**

- d’identifier les fonctions de sécurité nécessaires et d’attribuer le SIL ou le Plr à chacune des fonctions ;

<span id="page-8"></span>

**AVERTISSEMENT**

### RISQUE DE DÉCÈS OU DE BLESSURES GRAVES

**La fonction STO (c.-à-d. suppression de la tension 24 V CC sur la borne 37) ne fournit pas de sécurité électrique. La fonction STO elle-même ne suffit pas à mettre en œuvre la fonction d’arrêt d’urgence telle que définie par la norme EN 60204-1. L’arrêt d’urgence nécessite des mesures d’isolation électrique comme, p. ex., la coupure du secteur par un contacteur supplémentaire.**

**AVERTISSEMENT**

### RISQUE DE CHOC ÉLECTRIQUE

**La fonction STO N’isole PAS la tension secteur vers le variateur de fréquence ou les circuits auxiliaires. N’intervenir sur les parties électriques du variateur de fréquence ou du moteur qu’après avoir isolé l’alimentation secteur et après avoir attendu le temps de décharge spécifié au chapitre Sécurité du manuel d’utilisation/des guides concernés. Le non-respect de ces consignes peut entraîner le décès ou des blessures graves.**

- **Ne pas arrêter le variateur de fréquence à l’aide de la fonction STO. Si un variateur de fréquence en marche est arrêté à l’aide de cette fonction, l’unité disjoncte et s’arrête en roue libre. Si cette limitation n’est pas acceptable (p.ex. si elle génère un danger), utiliser le mode d’arrêt approprié pour stopper le variateur de fréquence et les machines avant de recourir à la fonction STO. Selon l’application, un frein mécanique peut être nécessaire.**

- **La fonction STO convient pour effectuer un travail mécanique sur le système du variateur de fréquence ou sur la zone concernée d’une seule machine. Elle ne confère pas de sécurité électrique. La fonction STO ne doit pas être utilisée comme commande de démarrage et/ou d’arrêt du variateur de fréquence.**

## ATTENTIONREDÉMARRAGE AUTOMATIQUE

**AVERTISSEMENT**

### RISQUE DE DÉCÈS OU DE BLESSURES GRAVES

**La fonction STO peut être utilisée pour les moteurs synchrones, asynchrones et les moteurs à magnétisation permanente. Deux pannes peuvent survenir dans le semi-conducteur de puissance du variateur de fréquence. Lorsque des moteurs synchrones ou des moteurs à magnétisation permanente sont utilisés, une rotation résiduelle peut provenir de défaillances. La rotation peut être calculée comme suit : angle = 360/(nombre de pôles). L’application utilisant des moteurs synchrones ou à magnétisation permanente doit tenir compte de cette rotation résiduelle et veiller à ce qu’il n’y ait pas de risque en termes de sécurité. Cette situation ne concerne pas les moteurs asynchrones.**

**AVIS!**

**Procéder à une évaluation des risques pour chaque fonction d’arrêt afin de déterminer la sélection d’une catégorie d’arrêt conforme à la norme EN 60204-1 :**

- **La catégorie d’arrêt 0 est atteinte avec un arrêt immédiat de la puissance vers l’actionneur, ce qui entraîne une roue libre incontrôlée jusqu’à l’arrêt. La fonction STO conforme à la norme EN 61800-5-2 réalise un arrêt de catégorie d’arrêt 0.**

- **La catégorie d’arrêt 1 est obtenue avec une puissance disponible vers les actionneurs de la machine pour obtenir l’arrêt. La puissance est éliminée des actionneurs lorsque l’arrêt est obtenu conformément à la norme EN 61800-5-2 Arrêt de sécurité 1 (SS1).**

- **Un arrêt de catégorie 2 est un arrêt contrôlé avec de la puissance disponible vers les actionneurs des machines. Une position de maintien sous tension suit l’arrêt.**

**AVIS!**

**Lors de la conception de l’application de la machine, tenir compte du temps et de la distance nécessaires à l’arrêt de la roue libre (arrêt de catégorie 0 ou STO). Pour plus d’informations sur les catégories d’arrêt, consulter la norme EN 60204-1.**

**Le comportement de redémarrage automatique est autorisé uniquement dans l’une de ces deux situations :**

- **La prévention contre tout redémarrage imprévu est appliquée par les autres parties de l’installation de la fonction STO.**

- **la présence en zone dangereuse peut être physiquement exclue lorsque la fonction STO n’est pas active. En particulier, le paragraphe 6.3.3.2.5 de la norme ISO 12100 : 2010 doit être respecté.**

<span id="page-9"></span>
