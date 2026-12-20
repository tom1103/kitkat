# 3 Sécurité fonctionnelle pour variateurs de fréquence avec STO, non évolutive (+BEF1)

## 3.1 Sécurité fonctionnelle pour iC7

### 3.1.1 Vue d’ensemble

Les variateurs de fréquence dotés de la fonction **STO avec option de sécurité fonctionnelle non évolutive (+BEF1)** fournissent la fonction de sécurité Safe Torque Off (STO) avec une entrée à deux canaux isolée galvaniquement et un signal de retour STO à des fins de diagnostic.

Le variateur intègre la fonctionnalité STO via les bornes d’E/S de sécurité fonctionnelle, comme décrit au Tableau 3.

Le variateur de fréquence iC7 doté de la fonction STO a été conçu et approuvé comme acceptable pour les exigences suivantes :

- Catégorie 3 de la norme EN ISO 13849-1

- Niveau de performance « e » selon la norme EN ISO 13849-1

- SIL 3 selon les normes CEI 61508 et 61800-5-2

La fonction de sécurité STO est active si l’une ou les deux entrées STO ne sont pas raccordées à un signal +24 V. Le variateur de fréquence ne peut pas passer à l’état RUN. Pour plus d’informations, voir <u>Tableau 4.</u>

Les conditions préalables au fonctionnement normal (fonction STO inactive) sont les suivantes :

- Les signaux STO A et STO B sont sous tension.

- Aucun défaut interne n’est actif.

Toutes les entrées et sorties de commande sont isolées galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension, sauf indication contraire.

**Tableau 3: Bornes d’E/S de sécurité fonctionnelle dans les variateurs de fréquence**

|**Borne X31**|||**Borne X32**|||
|---|---|---|---|---|---|
|**Numérotation**|**Nom de la borne**|**Fonctions**|**Numérotation**|**Nom de la borne**|**Fonctions**|
|41|24 V|+ Sortie 24 V CC|45|GND|0 V/GND|
|42|S.INA+|+ Entrée STO canal A|46|S.INA-|- Entrée STO canal A|
|43|S.INB+|+ Entrée STO canal B|47|S.INB-|- Entrée STO canal B|
|44|S.FB+|+ Retour STO|48|S.FB-|- Retour STO|

**Tableau 4: instances de la fonction STO et de la sortie de retour STO**

|**Entrées STO**|**Conditions de fonction-**|**Fonction STO**|**Signal de retour STO**|**Texte de défaut ou**|
|---|---|---|---|---|
||**nement**|||**d’avertissement**|
|Les deux entrées sont|Fonctionnement normal|Désactivée|Désactivée|Aucun défaut ou avertis-|
|sous tension 24 V CC||||sement|
|Alimentation coupée aux|Demande STO|Activée|Activée|« STO activée »<sup>(1)</sup>|
|deux entrées|||||
|Une seule entrée sous|Panne demandée ou due|Activée|Désactivée|« STO – Défaut [nom du|
|tension|à un défaut interne|||canal] »<sup>(2)</sup>|

_1) Demande STO normale : Il peut s’agir d’un défaut ou d’un avertissement en fonction des réglages de redémarrage._

_2) Panne demandée ou due à un défaut interne (toujours un « défaut », non configurable). Indiqué après l’expiration de la temporisation d’écart (500 ms)._

<span id="page-11"></span>

### 3.1.2 Sécurité relative à la configuration système

Les variateurs iC7 sont équipés de fonctions de sécurité obligatoires et configurables qui empêchent tout accès non autorisé au variateur, garantissent une connectivité sécurisée au variateur et protègent le variateur contre toute modification logicielle non autorisée.

Pour plus de détails sur les fonctions de sécurité incluses dans l’application logicielle, se reporter à la documentation de l’application logicielle.

Les fonctions de sécurité configurables peuvent être adaptées aux exigences de l’application. Les paramètres liés à la sécurité sont protégés par mot de passe.

### 3.1.3 Safe Torque Off (STO)

**REMARQUE**

- Sélectionner et appliquer correctement les composants du système de contrôle de la sécurité pour obtenir le niveau requis de sécurité fonctionnelle. Avant d’intégrer et d’utiliser la STO dans une installation, procéder à une analyse approfondie des risques de l’installation afin de déterminer si la fonctionnalité STO et les niveaux de sécurité sont appropriés et suffisants.

La fonction Safe Torque Off (STO) est un composant du système de contrôle de la sécurité. La fonction STO empêche l’unité de générer la puissance requise pour faire tourner le moteur.

Les variateurs iC7 sont disponibles avec :

- Safe Torque Off (STO), selon la norme EN CEI 61800-5-2:2017

- Catégorie d’arrêt 0, selon la norme EN CEI 60204-1:2018

La fonction STO est disponible pour les variateurs iC7-Automation avec code plus de sécurité fonctionnelle +BEF1. Les révisions matérielles spécifiques sont répertoriées dans l’annexe du certificat de sécurité fonctionnelle.

### 3.1.4 Activation de la fonction STO

La fonction STO est activée par suppression des tensions au niveau des entrées STO du variateur de fréquence. En raccordant le variateur de fréquence à des dispositifs de sécurité externes fournissant une temporisation de sécurité, une installation d’arrêt de sécurité 1 peut être obtenue. Les dispositifs de sécurité externes doivent être conformes à la Cat./au niveau PL ou SIL requis(e) lorsqu’ils sont connectés aux entrées STO.

Selon les réglages par défaut, le variateur de fréquence émet un défaut, disjoncte l’unité et met le moteur en roue libre lorsque la fonction STO est activée. Un redémarrage manuel est nécessaire.

Utiliser la fonction STO pour arrêter le variateur de fréquence dans les situations nécessitant une fonction de sécurité. En mode d’exploitation normal lorsque la fonction STO n’est pas nécessaire, utiliser plutôt la fonction d’arrêt habituelle.

### 3.1.5 Comportement de redémarrage automatique/manuel

L’état par défaut de la fonction STO empêche tout redémarrage imprévu (comportement de prévention de redémarrage).

**REMARQUE**

La prévention contre tout redémarrage imprévu après la désactivation de la fonction STO ne répond pas aux exigences SIL 2 ou SIL 3.

l Si un redémarrage imprévu est critique pour l’installation, il doit être contrôlé par le biais de la fonction STO, aussi bien suite à l’activation de la fonction STO que dans le cadre de démarrages normaux, après un cycle de puissance par exemple.

<span id="page-12"></span>

**ATTENTION**

- Le comportement de redémarrage par défaut est défini sur Manuel. Avant de passer en mode Automatique, s’assurer que les exigences de la norme EN ISO 12100:2011, paragraphe 6.3.3.2.5, sont respectées.

##### Arrêt de la fonction STO et reprise du fonctionnement normal

1. Appliquer à nouveau l’alimentation 24 V CC aux entrées de sécurité.

2. Envoyer un signal de reset via le bus de terrain, l’E/S numérique ou le panneau de commande.

Régler la fonction STO sur redémarrage automatique en réglant la valeur du paramètre 7.3.1 Safe Torque Off Response de la valeur par défaut Fault (reset manuel) à la valeur Warning (reset automatique). Le reset automatique signifie que la fonction STO prend fin et que le fonctionnement normal reprend dès que l’alimentation 24 V CC est appliquée aux entrées STO. Aucun signal de reset n’est requis.

### 3.1.6 Propriétés de la fonction STO

Pour s’adapter facilement au système de sécurité, les entrées STO présentent les propriétés suivantes :

- **Isolation galvanique des bornes** : Les borniers d’E/S de sécurité fonctionnelle sur la carte de commande (X31, X32) comportent des entrées séparées isolées galvaniquement pour permettre, par exemple, d’intervertir les polarités des bornes d’entrée STO comme indiqué dans <u>Illustration 1 et Illustration 2.</u>

- **Filtrage des impulsions de test** : Plusieurs modules de commande testent leurs sorties de sécurité à l’aide d’un diagramme d’impulsions de test (tests marche/arrêt) afin d’identifier les défauts causés par des courts-circuits. Lors du raccordement des entrées STO à une sortie de sécurité d’un module de commande, les impulsions de test ne doivent pas activer la fonction STO. Pour cette raison, les impulsions de test de moins de 2 ms sont ignorées sur les lignes d’entrée STO.

![](_img/p0012-11.png){width=661px}

**Illustration 1: Filtrage des impulsions de test**

- **Tolérance d’entrée asynchrone** : Les signaux d’entrée aux bornes STO ne sont pas toujours synchrones. Si la différence entre les deux signaux est supérieure à 500 ms, le variateur indique un défaut STO comme décrit dans <u>Tableau 4. Cette fonction ne temporise</u> pas l’activation de la fonction STO.

<span id="page-13"></span>

![](_img/p0013-01.png){width=324px}

![](_img/p0013-02.png){width=273px}

**Illustration 2: Durée de l’écart**

### 3.1.7 Retour STO

Le retour STO est un signal de retour à canal unique qui peut être utilisé à des fins de diagnostic et pour indiquer qu’une fonction STO est active. Il peut aider à améliorer la sécurité au niveau du système, par exemple dans les cas de mise à niveau, où un retour diagnostique vers le système de sécurité est nécessaire.

**ATTENTION**

l Le signal de retour n’est pas conçu pour faire partie de la fonction de sécurité et n’a pas de niveau d’intégrité de sécurité.

![](_img/p0013-08.png){width=682px}

**Illustration 3: Exemple de retour STO pour les variateurs de fréquence iC7**

Il peut également être utilisé comme sortie digitale pour fournir un signal d’état. Dans ce cas, la charge peut être une entrée digitale d’un PLC.

<span id="page-14"></span>

![](_img/p0014-01.png){width=682px}

**Illustration 4: Exemple de retour STO pour les variateurs de fréquence iC7**

Le retour STO fonctionne comme un contacteur qui se ferme dès que les deux canaux d’entrée STO sont mis hors tension.

## 3.2 Installation

### 3.2.1 Installation de la fonction STO pour les variateurs de fréquence avec groupe de sécurité fonctionnelle 1 (STO – non évolutive)

##### Conditions préalables:

Pour le raccordement du moteur, la connexion au réseau CA et le câblage de commande, suivre les consignes d’installation sûre se trouvant dans la documentation fournie avec le variateur.

Tous les câblages associés à la sécurité fonctionnelle doivent être effectués sur les borniers X31 et X32. Voir l’Illustration 5 pour connaître l’emplacement des bornes.

**REMARQUE**

Si des câbles multibrins sont utilisés au cours de l’installation, des embouts ou d’autres moyens appropriés doivent être utilisés pour éviter qu’un seul brin ne court-circuite les broches voisines.

<span id="page-15"></span>

![](_img/p0015-01.png){width=682px}

**Illustration 5: Bornes de sécurité fonctionnelle**

**Tableau 5: Bornes d’E/S de sécurité fonctionnelle dans les variateurs de fréquence**

|**Borne X31**|||**Borne X32**|||
|---|---|---|---|---|---|
|**Numérotation**|**Nom de la borne**|**Fonctions**|**Numérotation**|**Nom de la borne**|**Fonctions**|
|41|24 V|+ Sortie 24 V CC|45|GND|0 V/GND|
|42|S.INA+|+ Entrée STO canal A|46|S.INA-|- Entrée STO canal A|
|43|S.INB+|+ Entrée STO canal B|47|S.INB-|- Entrée STO canal B|
|44|S.FB+|+ Retour STO|48|S.FB-|- Retour STO|

Le variateur de fréquence est livré sans aucun câble aux bornes d’E/S de sécurité fonctionnelle. Par conséquent, toutes les entrées de sécurité sont mises hors tension et la fonction STO est active.

1. Si la fonction de sécurité STO n’est pas nécessaire, câbler le bornier comme indiqué dans l’Illustration 6 ou utiliser les cavaliers STO du sac d’accessoires et les monter sur X31 et X32. Cela garantit que les deux entrées STO sont alimentées en 24 V CC pour permettre un fonctionnement normal.

![](_img/p0015-07.png){width=638px}

**Illustration 6: Bornier câblé (à gauche) et cavalier STO (à droite)**

<span id="page-16"></span>

### 3.2.2 Exemples de raccordement

En raison de l’isolation galvanique des entrées STO, divers raccordements et différentes polarités sont possibles dans le câblage. Par exemple, raccorder un actionneur de sécurité aux bornes d’entrée STO, et régler les références de tension comme indiqué sur l’Illustration 7 et l’Illustration 8. Les configurations avec le même niveau de tension sur les deux canaux (+24 V) sont prises en charge, mais aussi celles avec des niveaux de tension différents (+24 V et GND).

**REMARQUE**

##### NIVEAU DE TENSION DANGEREUX

l Pour éviter l’accumulation et le décalage des tensions à un niveau dangereux, la PELV GND du variateur et le dispositif de sécurité externe doivent être interconnectés.

![](_img/p0016-06.png){width=682px}

**Illustration 7: Exemple de raccordement STO utilisant les mêmes polarités (canal A et canal B = 24 V)**

![](_img/p0016-08.png){width=682px}

**Illustration 8: Exemple de raccordement STO utilisant différentes polarités**

Pour d’autres exemples de câblage, se reporter à la documentation de l’application logicielle.

<span id="page-17"></span>

## 3.3 Mise en service

### 3.3.1 Consignes de sécurité pour la mise en service

Voir 2.2 <u>Considérations générales de sécurité et consulter les guides spécifiques aux produits correspondants pour plus d’informations</u> sur la sécurité. Toujours respecter les consignes fournies par le fabricant du moteur.

**AVERTISSEMENT**

##### ROTATION RÉSIDUELLE

La fonction STO peut être utilisée pour les moteurs à induction, les moteurs synchrones et les moteurs à aimants permanents. Deux défauts peuvent survenir dans le semi-conducteur de puissance du variateur. Lorsque des moteurs synchrones ou des moteurs à aimants permanents sont utilisés, une rotation résiduelle peut provenir de défauts. La rotation peut être calculée comme suit : angle = 360/(nombre de paires de pôles).

- L’application utilisant des moteurs synchrones ou à aimants permanents doit tenir compte de cette rotation résiduelle et veiller à ce qu’il n’y ait pas de risque en termes de sécurité. Cette situation ne concerne pas les moteurs à induction.

### 3.3.2 Essai de mise en service

#### 3.3.2.1 Vue d’ensemble

Après l’installation et avant le premier fonctionnement, un essai de mise en service faisant usage de la fonction STO est requis. L’essai de mise en service est également requis après chaque modification de l’installation ou de l’application relative à la STO.

**REMARQUE**

##### ESSAI DE MISE EN SERVICE

Après avoir installé les fonctions de sécurité, effectuer un essai de mise en service.

Un essai de mise en service réussi est nécessaire après l’installation initiale et après chaque modification de l’installation ou de l’application associée à la sécurité fonctionnelle.

Si l’essai de mise en service échoue, il n’est pas possible de garantir un fonctionnement sûr.

Pour réaliser un essai de mise en service :

- Voir <u>3.3.2.2 Essai de mise en service pour les applications STO en mode de redémarrage manuel</u> si la fonction STO est réglée sur le mode de redémarrage manuel (paramètre 7.3.1 Réaction STO (Arrêt sécurisé du couple) réglé sur le réglage par défaut Défaut, réinitialisation requise) (reset manuel).

- Voir 3.3.2.3 <u>Essai de mise en service pour les applications STO en mode de redémarrage automatique</u> si la fonction STO est réglée sur le mode de redémarrage automatique (paramètre 7.3.1 Réaction STO (Arrêt sécurisé du couple) réglé sur Avertissement, aucune réinitialisation requise) (reset automatique).

#### 3.3.2.2 Essai de mise en service pour les applications STO en mode de redémarrage manuel

**Tableau 6: Essai de mise en service en mode de redémarrage manuel**

|**Procédu**|**re d’essai**|**Approuvé**|
|---|---|---|
|1|Mettre le variateur de fréquence sous tension.|☐|
|2|Vérifier qu’il n’y a pas de défaut de sécurité.|☐|
|3|Démarrer le moteur.|☐|

<span id="page-18"></span>

**Tableau 6: Essai de mise en service en mode de redémarrage manuel -** (suite)

|**Procédu**|**re d’essai**|**Approuvé**|
|---|---|---|
|4|Couper l’alimentation 24 V CC des deux bornes d’entrée STO à l’aide du dispositif de sécurité, pen-<br>dant que le moteur est entraîné par le variateur de fréquence (c.-à-d. que l’alimentation réseau<br>n’est pas interrompue).|☐|
|5|Vérifier que le moteur tourne en roue libre.<br>Cela peut prendre beaucoup de temps avant que le moteur s’arrête.|☐|
|6|Si un panneau de commande est installé, vérifier si**STO activée**s’affiche sur le panneau de com-<br>mande.|☐|
||Si le panneau de commande n’est pas installé, vérifier si**STO activée**est répertorié dans le journal<br>des événements.||
|7|Si le retour STO est utilisé, vérifier que la fonction STO est activée en vérifiant l’état du retour STO.<br>VoirIllustration<br>12<br>.|☐|
|8|Appliquer à nouveau 24 V CC aux entrées STO.|☐|
|9|S’assurer que le moteur demeure en état de roue libre et que tous les relais raccordés restent acti-<br>vés.|☐|
|10|Envoyer un signal de reset via le bus de terrain, l’E/S numérique ou le panneau de commande.|☐|
|11|S’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.|☐|

#### 3.3.2.3 Essai de mise en service pour les applications STO en mode de redémarrage automatique

**Tableau 7: Essai de mise en service en mode de redémarrage automatique**

|**Procédu**|**re d’essai**|**Approuvé**|
|---|---|---|
|1|Mettre le variateur de fréquence sous tension.|☐|
|2|Vérifier qu’il n’y a pas de défaut de sécurité.|☐|
|3|Démarrer le moteur.|☐|
|4|Couper l’alimentation 24 V CC des deux bornes d’entrée STO à l’aide du dispositif de sécurité, pen-<br>dant que le moteur est entraîné par le variateur de fréquence (c.-à-d. que l’alimentation réseau<br>n’est pas interrompue).|☐|
|5|Vérifier que le moteur tourne en roue libre.<br>Cela peut prendre beaucoup de temps avant que le moteur s’arrête.|☐|
|6|Si un panneau de commande est installé, vérifier si**STO activée**s’affiche sur le panneau de com-<br>mande.|☐|
||Si le panneau de commande n’est pas installé, vérifier si**STO activée**est répertorié dans le journal<br>des événements.||
|7|Si le retour STO est utilisé, vérifier que la fonction STO est activée en vérifiant l’état du retour STO.<br>VoirIllustration<br>12<br>.|☐|
|8|Appliquer à nouveau 24 V CC aux entrées STO.|☐|
|9|S’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.|☐|

<span id="page-19"></span>

## 3.4 Fonctionnement et maintenance

### 3.4.1 Tests fonctionnels

#### 3.4.1.1 Réalisation de tests fonctionnels

Pour se conformer à la norme EN CEI 61800-5-2 et aux normes de sécurité au niveau du système et pour éviter l’accumulation de défauts de veille potentiels dans le variateur, il est nécessaire d’effectuer un test périodique de la fonction STO, sur demande.

- Il est **obligatoire** pour PL e ou SIL 3 de réaliser un test fonctionnel tous les 3 mois afin de détecter toute panne ou tout dysfonctionnement de la fonction STO.

- Il est **obligatoire** pour PL d ou SIL 2 de réaliser un test fonctionnel tous les 12 mois afin de détecter toute panne ou tout dysfonctionnement de la fonction STO.

- Il est **recommandé** , mais pas obligatoire, pour PL c ou SIL 1 de réaliser un test fonctionnel tous les 12 mois afin de détecter toute panne ou tout dysfonctionnement de la fonction STO.

**REMARQUE**

Si le test fonctionnel échoue, un fonctionnement sûr ne peut pas être garanti.

1. Effectuer le test fonctionnel en suivant les étapes décrites dans <u>3.4.1.2 Test fonctionnel utilisant le signal de retour STO</u> ou <u>3.4.1.3 Test fonctionnel sans utiliser le signal de retour STO.</u>

#### 3.4.1.2 Test fonctionnel utilisant le signal de retour STO

Le signal de retour est actif chaque fois que la fonction STO est activée en interne par les deux canaux STO redondants (A+B). Il permet d’indiquer facilement que les deux canaux fonctionnent.

**Tableau 8: Test fonctionnel utilisant le signal de retour STO**

|**Procédu**|**re d’essai**|**Approuvé**|
|---|---|---|
|1|Mettre le variateur de fréquence sous tension.|☐|
|2|Vérifier qu’il n’y a pas de défaut de sécurité.|☐|
|3|Démarrer le moteur.|☐|
|4|Vérifier que la sortie de retour STO n’indique pas une STO active.|☐|
|5|Activer la fonction STO en coupant l’alimentation 24 V CC des**canaux d’entrée STO A et B**pen-<br>dant que le moteur est entraîné par le variateur de fréquence (c.-à-d. que l’alimentation réseau<br>n’est pas interrompue).|☐|
|6|Vérifier que le moteur tourne en roue libre.<br>Cela peut prendre beaucoup de temps avant que le moteur s’arrête.|☐|
|7|Vérifier que la sortie de retour STO indique une STO active. La sortie indique une STO complète<br>uniquement lorsque les deux canaux sont appelés.|☐|
|8|Donner une commande de démarrage pour s’assurer que la fonction STO bloque le fonctionne-<br>ment du variateur. Le moteur ne doit pas démarrer.|☐|
|9|Appliquer à nouveau 24 V CC aux entrées STO.|☐|
|10|**Étape optionnelle, uniquement avec le réglage du mode reset manuel :**<br>Envoyer un signal de reset via le bus de terrain, l’E/S digitale ou le panneau de commande.|☐|
|11|S’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.|☐|

<span id="page-20"></span>

#### 3.4.1.3 Test fonctionnel sans utiliser le signal de retour STO

Il est également possible de vérifier la fonction STO sans signal de retour. Dans ce cas, les deux canaux doivent être testés séparément.

**Tableau 9: Test fonctionnel sans utiliser le signal de retour STO**

|**Procéd**|**ure d’essai**|**Approuvé**|
|---|---|---|
|1|Mettre le variateur de fréquence sous tension.|☐|
|2|Vérifier qu’il n’y a pas de défaut de sécurité.|☐|
|3|Démarrer le moteur.|☐|
|4|Couper l’alimentation 24 V CC des bornes du**canal d’entrée STO A**tandis que le moteur est en-<br>traîné par le variateur de fréquence (c.-à-d. que l’alimentation réseau n’est pas interrompue).|☐|
|5|Vérifier que le moteur tourne en roue libre.<br>Cela peut prendre beaucoup de temps avant que le moteur s’arrête.|☐|
|6|Si un panneau de commande est installé, vérifier si**STO – Défaut canal A**s’affiche sur le panneau<br>de commande.|☐|
|7|Si le panneau de commande n’est pas installé, vérifier si**STO – Défaut canal A**est répertorié dans<br>le journal des événements.|☐|
|8|Donner une commande de démarrage pour s’assurer que la fonction STO bloque le fonctionne-<br>ment du variateur. Le moteur ne doit pas démarrer.|☐|
|9|Appliquer à nouveau 24 V CC aux entrées STO.|☐|
|10|Envoyer un signal de reset via le bus de terrain, l’E/S digitale ou le panneau de commande.|☐|
|11|S’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.|☐|
|12|Couper l’alimentation 24 V CC des bornes du**canal d’entrée STO B**tandis que le moteur est en-<br>traîné par le variateur de fréquence (c.-à-d. que l’alimentation réseau n’est pas interrompue).|☐|
|13|Vérifier que le moteur tourne en roue libre.<br>Cela peut prendre beaucoup de temps avant que le moteur s’arrête.|☐|
|14|Si un panneau de commande est installé, vérifier si**STO – Défaut canal B**s’affiche sur le panneau<br>de commande.|☐|
|15|Si le panneau de commande n’est pas installé, vérifier si**STO – Défaut canal B**est répertorié dans<br>le journal des événements.|☐|
|16|Donner une commande de démarrage pour s’assurer que la fonction STO bloque le fonctionne-<br>ment du variateur. Le moteur ne doit pas démarrer.|☐|
|17|Appliquer à nouveau 24 V CC aux entrées STO.|☐|
|18|Envoyer un signal de reset via le bus de terrain, l’E/S digitale ou le panneau de commande.|☐|
|19|S’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.|☐|

### 3.4.2 Tests de diagnostic

Si le signal de retour STO est utilisé, effectuer un test supplémentaire pour SIL 3 tous les 24 mois afin de détecter d’éventuelles pannes de la fonctionnalité de retour STO.

**Tableau 10: Test de diagnostic du signal de retour STO**

|**Procédu**|**re d’essai**|**Approuvé**|
|---|---|---|
|1|Mettre le variateur de fréquence sous tension.|☐|
|2|Vérifier qu’il n’y a pas de défaut de sécurité.|☐|

<span id="page-21"></span>

**Tableau 10: Test de diagnostic du signal de retour STO -** (suite)

|**Procéd**|**ure d’essai**|**Approuvé**|
|---|---|---|
|3|Démarrer le moteur.|☐|
|4|Vérifier que la sortie de retour STO n’indique pas une STO active.|☐|
|5|Couper l’alimentation 24 V CC des bornes du**canal d’entrée STO A**tandis que le moteur est en-<br>traîné par le variateur de fréquence (c.-à-d. que l’alimentation réseau n’est pas interrompue).|☐|
|6|Vérifier que le moteur tourne en roue libre.<br>Cela peut prendre beaucoup de temps avant que le moteur s’arrête.|☐|
|7|Si un panneau de commande est installé, vérifier si**STO – Défaut canal A**s’affiche sur le panneau<br>de commande.|☐|
|8|Si le panneau de commande n’est pas installé, vérifier si**STO – Défaut canal A**est répertorié dans<br>le journal des événements.|☐|
|9|Vérifier que la sortie de retour STO n’indique pas une STO active. (La sortie indique une STO com-<br>plète uniquement lorsque les deux canaux sont appelés.)|☐|
|10|Donner une commande de démarrage pour s’assurer que la fonction STO bloque le fonctionne-<br>ment du variateur. Le moteur ne doit pas démarrer.|☐|
|11|Appliquer à nouveau 24 V CC aux entrées STO.|☐|
|12|Envoyer un signal de reset via le bus de terrain, l’E/S digitale ou le panneau de commande.|☐|
|13|S’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.|☐|
|14|Couper l’alimentation 24 V CC des bornes du**canal d’entrée STO B**tandis que le moteur est en-<br>traîné par le variateur de fréquence (c.-à-d. que l’alimentation réseau n’est pas interrompue).|☐|
|15|Vérifier que le moteur tourne en roue libre.<br>Cela peut prendre beaucoup de temps avant que le moteur s’arrête.|☐|
|16|Si un panneau de commande est installé, vérifier si**STO – Défaut canal B**s’affiche sur le panneau<br>de commande.|☐|
|17|Si le panneau de commande n’est pas installé, vérifier si**STO – Défaut canal B**est répertorié dans<br>le journal des événements.|☐|
|18|Vérifier que la sortie de retour STO n’indique pas une STO active. (La sortie indique une STO com-<br>plète uniquement lorsque les deux canaux sont appelés.)|☐|
|19|Donner une commande de démarrage pour s’assurer que la fonction STO bloque le fonctionne-<br>ment du variateur. Le moteur ne doit pas démarrer|☐|
|20|Appliquer à nouveau 24 V CC aux entrées STO.|☐|
|21|Envoyer un signal de reset via le bus de terrain, l’E/S digitale ou le panneau de commande.|☐|
|22|S’assurer que le moteur se met à fonctionner, et ce, dans la plage de vitesse d’origine.|☐|

## 3.5 Spécifications

### 3.5.1 Normes et performances en matière de sécurité fonctionnelle

Toutes les fonctions de sécurité des variateurs iC7 répondent aux exigences des normes répertoriées dans ce chapitre.

<span id="page-22"></span>

**Tableau 11: Normes et performances en matière de sécurité fonctionnelle**

|**Directive ou norme**||**Version**|
|---|---|---|
|**Directives européennes**|Directive Machines (2006/42/CE)|EN ISO 13849-1:2015, EN ISO 13849-2:2012|
|||EN CEI 61800-5-2:2007|
||Directive CEM (2014/30/UE)|EN CEI 61800-3:2018 – second environne-<br>ment|
|||EN CEI 61326-3-1:2017|
||Directive basse tension (2014/35/UE)|EN CEI 61800-5-1:2017|
|**Normes de sécurité**|Sécurité des machines|EN ISO 13849-1:2015, CEI 60204-1:2018|
||Sécurité fonctionnelle|CEI 61508-1:2010, CEI 61508-2:2010,<br>EN CEI 61800-5-2:2017|
|**Fonction de sécurité**||EN CEI 61800-5-2:2017 Safe Torque<br>Off (STO)|
|||CEI 60204-1:2018 Catégorie d’arrêt 0|
|**Performance de sécurité**|**EN ISO 13849-1:2015**||
||Catégorie|Cat. 3|
||Couverture du test (fonctionnel) de diag-<br>nostic|> 90 % (moyen)|
||Niveau de performance|Jusqu’à PL e|
||Intervalle maximal des tests de diagnostic|PL e : 3 mois|
||pour le niveau de performance associé|PL d : 12 mois|
||Durée moyenne de fonctionnement avant<br>une panne dangereuse|Élevée (100 ans par canal)|
||**CEI 61508:2010**||
||Niveau d’intégrité de sécurité|Jusqu’à SIL 3|
||Intervalle maximal des test de diagnostic|SIL 3 : 3 mois|
||pour le niveau d’intégrité de sécurité asso-<br>cié|SIL 2 : 12 mois|
||Probabilité de panne dangereuse par heure|PFH : < 8 FIT|
||Probabilité de panne dangereuse sur de-<br>mande|PFD : < 5·10<sup>-4</sup>|
||HFT|Tolérance aux défauts du matériel = 1|
||Classement du sous-système|Type A|
||Intervalle des tests de validité T1|20 ans|
||Durée de mission TM|20 ans|
|Temps de réaction|Temps de réponse de l’entrée à la sortie|<30 ms|
||Temps de réaction en cas de défaut|< 30 ms|
|Mode de fonctionnement|Forte demande, faible demande et continu||

_1) Temps de réponse entre l’entrée et la sortie avec des câbles blindés. Sinon, un maximum de 20 ms peut être ajouté à cette valeur dans les conditions CEM les plus défavorables._

<span id="page-23"></span>

### 3.5.2 Caractéristiques techniques

L’entrée et les sorties de commande sont isolées galvaniquement de la tension d’alimentation (PELV) et d’autres bornes haute tension, sauf indication contraire.

**Tableau 12: Entrée digitale 24 V pour entrée STO**

|**Fonction**|**Données**|
|---|---|
|Type d’entrée|À une seule extrémité/flottante|
|Logique|PNP|
|Niveau de tension|0-24 V CC|
|Niveau de tension, logique 0 PNP|<5 V|
|Niveau de tension, logique 1 PNP|>11 V|
|Tension maximale sur l’entrée au niveau de l’état fonctionnel|30 V|
|Tension maximale sur l’entrée au niveau de l’état de sécurité|60 V|
|Courant d’entrée|8 mA > Ic> 5 mA à 24 V|
|Résistance interne équivalente|3 kΩ < Ri < 4,7 kΩ à 24 V|
|Isolation|Fonctionnel|
|Protection contre l’inversion de polarité|Oui|
|Courant d’entrée maximal à l’état désactivé|0,1 mA|

**Tableau 13: Sorties digitales 24 V pour retour STO**

|**Fonction**|**Données**|
|---|---|
|Type de sortie|Radiateur/source|
|Tension nominale|Collecteur ouvert 24 V CC/60 V maximum|
|Courant nominal|50 mA|
|Isolation|Oui|
|Protection surcharge|Oui|
|Protection contre l’inversion de polarité|Oui|
|Tension à l’état ON|>17,4 V|
|Courant de fuite dans l’état désactivé|0,1 mA|

**Tableau 14: Tensions auxiliaires**

|**Fonction**||**Données**|
|---|---|---|
|Sortie 24 V, sécurité fonctionnelle (X31,|Tension de sortie|24 V ±15 %|
|X32)|Charge maximale|100 mA|

### 3.5.3 Conditions de fonctionnement

**Tableau 15: Conditions de fonctionnement pour la sécurité fonctionnelle**

|**Fonction**|**Données**|
|---|---|
|Température de fonctionnement|Selon les spécifications du variateur de fréquence.|
|Température de stockage|-40 °C...+70 °C (-40 °F...+158 °F)|

<span id="page-24"></span>

Sécurité fonctionnelle pour iC7-Automation > Manuel d’utilisation > Sécurité fonctionnelle pour variateurs de fréquence avec STO, non évolutive (+BEF1)

**Tableau 15: Conditions de fonctionnement pour la sécurité fonctionnelle -** (suite)

|**Fonction**|**Données**|
|---|---|
|Humidité relative de l’air|Selon les spécifications du variateur de fréquence (sans condensation).|
|Altitude de fonctionnement|Selon les spécifications du variateur de fréquence.|
|Conditions environnementales|Le produit doit être installé dans un environnement conforme à la norme<br>EN CEI 61800-5-1:2017 Degré de pollution 2 – sans condensation.|
||Pour les environnements de degré de pollution 2 avec condensation, le pro-<br>duit doit être installé dans une armoire IP54/NEMA 12 conformément à la norme<br>EN CEI 60529 AMD 2:2013 ou équivalente.|

Vérifier les conditions de fonctionnement de chaque variateur dans le manuel de configuration ou le manuel d’utilisation spécifique au produit. Les dernières versions des manuels de produit Danfoss peuvent être téléchargées sur <u>[https://www.danfoss.com/en/service-and-](https://www.danfoss.com/en/service-and-support/documentation/) [support/documentation/.](https://www.danfoss.com/en/service-and-support/documentation/)</u>

### 3.5.4 Spécifications des câbles

**Tableau 16: Dimensionnement des câbles pour les connecteurs X31, X32**

|**Type de fil**|**Section [mm**<sup>**2**</sup>**(AWG)]**|**Longueur de dénudage [mm (po)]**|
|---|---|---|
|Solide|0,5-1,5 (24-16)|10 (0,4)|
|Flexible|0,5-1,5 (24-16)|10 (0,4)|
|Flexible avec embout sans manchon en|0,5-1,5 (24-16)|10 (0,4)|
|plastique|||
|Flexible avec embout et manchon en plas-|0,5 (24)|10 (0,4)|
|tique|||

<span id="page-25"></span>
