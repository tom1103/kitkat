# 2.6 Absence sûre du couple

Le FC 102 peut appliquer la fonction de sécurité Absence sûre du couple (tel que défini par la norme EN CEI 61800-5-2<sup>1</sup> ) et la Catégorie d'arrêt 0 (telle que définie dans la norme EN 60204-1<sup>2</sup> ).

Avant d'intégrer et d'utiliser l'absence sûre du couple sur une installation, il convient de procéder à une analyse approfondie des risques de l'installation afin de déterminer si la fonctionnalité d'absence sûre du couple et les niveaux de sécurité sont appropriés et suffisants. Elle est conçue et approuvée comme acceptable pour les exigences de :

- Catégorie 3 de la norme EN ISO 13849-1

- Niveau de performance « d » selon la norme EN ISO 13849-1:2008

- Capacité SIL 2 selon CEI 61508 et EN 61800-5-2

- SILCL 2 selon EN 62061

1) Se reporter à la norme EN CEI 61800-5-2 pour connaître les détails de la fonction Absence sûre du couple (STO). 2) Se reporter à la norme EN CEI 60204-1 pour connaître les détails des catégories d'arrêt 0 et 1.

**Activation et désactivation de l'absence sûre du couple** La fonction Absence sûre du couple (STO) est activée par suppression de la tension au niveau de la borne 37 de l'onduleur de sécurité. En raccordant l’onduleur de sécurité à des dispositifs de sécurité externes conférant un retard de sécurité, une installation pour une catégorie 1 d'absence sûre du couple peut être obtenue. La fonction Absence sûre du couple de FC 102 peut être utilisée pour les moteurs synchrones, asynchrones et les moteurs à magnétisation permanente. Voir les exemples au paragraphe chapitre 2.6.1 Borne 37, fonction Absence sûre du couple.

<span id="page-17"></span>

## Manuel de configuration

**AVERTISSEMENT**

**Après installation de l'absence sûre du couple (STO), un essai de mise en service, tel que spécifié dans la section Essai de mise en service de l'absence sûre du couple, doit être réalisé. Un essai de mise en service réussi est obligatoire après la première installation et après chaque remplacement au niveau de l'installation de sécurité.**

**Caractéristiques techniques de l'absence sûre du couple**

Les valeurs suivantes sont associées aux différents types de niveaux de sécurité :

## Temps de réaction de T37

- Temps de réaction maximum : 20 ms

Temps de réaction = délai entre l'arrêt de l'alimentation de l'entrée STO et l'arrêt du pont de sortie.

## Données de la norme EN ISO 13849-1

- Niveau de performance « d »

- MTTFd (durée moyenne de fonctionnement avant défaillance) : 14 000 ans

- DC (couverture du diagnostic) : 90 %

- Catégorie 3

- Durée de vie de 20 ans

## Données des normes EN CEI 62061, EN CEI 61508, EN CEI 61800-5-2

   - Capacité SIL 2, SILCL 2

   - PFH (probabilité de défaillance dangereuse par heure) = 1E-10/h

   - SFF (pourcentage de défaillance en sécurité) > 99 %

   - HFT (tolérance aux défaillances du matériel) = 0 (architecture 1001)

   - Durée de vie de 20 ans

- **Données de la norme EN CEI 61508 (faible sollicitation)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abrév.</strong></th><th><strong>Réf.</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Cat.</td><td>EN ISO 13849-1</td><td>Catégorie, niveau « B, 1-4 »</td></tr>
<tr><td>FIT</td><td></td><td>Taux de défaillance : 1E-9 heures</td></tr>
<tr><td>HFT</td><td>CEI 61508</td><td>Tolérance aux défaillances du matériel : HFT = n signifie que n+1 défaillances peuvent entraîner une perte de la fonction de sécurité</td></tr>
<tr><td>MTTFd</td><td>EN ISO 13849-1</td><td>Durée moyenne de fonctionnement avant défaillance Unité : années</td></tr>
<tr><td>PFH</td><td>CEI 61508</td><td>Probabilité de défaillance dangereuse par heure. Cette valeur doit être prise en compte si le dispositif de sécurité fonctionne à forte sollicitation (plus d'une fois par an) ou en mode de fonctionnement continu, lorsque la fréquence des demandes de fonction-nement sur un système lié à la sécurité est supérieure à une fois par an.</td></tr>
<tr><td>PFD</td><td>CEI 61508</td><td>Probabilité moyenne de défaillance à la sollicitation : valeur utilisée pour un fonctionnement à faible demande.</td></tr>
<tr><td>PL</td><td>EN ISO 13849-1</td><td>Niveau discret utilisé pour spécifier la capacité de pièces liées à la sécurité de systèmes de contrôle à exécuter une fonction de sécurité dans des conditions prévisibles. Niveaux a-e</td></tr>
<tr><td>SFF</td><td>CEI 61508</td><td>Pourcentage de défaillance en sécurité [%] : pourcentage des défaillances de sécurité et pannes dangereuses détectées d'une fonction de sécurité ou d'un sous-système lié à toutes les pannes.</td></tr>
<tr><td>SIL</td><td>CEI 61508</td><td>Niveau d'intégrité de sécurité</td></tr>
<tr><td>STO</td><td>EN 61800-5-2</td><td>Absence sûre du couple</td></tr>
<tr><td>SS1</td><td>EN 61800 -5-2</td><td>Arrêt de sécurité 1</td></tr>
</table>
</div>

- Valeur PFDavg pour un essai sur 1 an : 1E-10

**Tableau 2.2 Abréviations liées à la sécurité fonctionnelle**

- Valeur PFDavg pour un essai sur 3 ans : 1E-10

- Valeur PFDavg pour un essai sur 5 ans : 1E-10

Aucune maintenance de la fonctionnalité STO n'est nécessaire.

Prendre des mesures de sécurité : seul le personnel qualifié par exemple doit pouvoir accéder et procéder à l'installation dans des armoires fermées.

## Données SISTEMA

Les données de sécurité fonctionnelles sont disponibles auprès de Danfoss, via une bibliothèque de données à utiliser conjointement avec l'outil de calcul SISTEMA développé par l'IFA (Institute for Occupational Safety and Health of the German Social Accident Insurance), de même que les données de calcul manuel. La bibliothèque est complétée et développée en permanence.

## 2.6.1 Borne 37, fonction Absence sûre du couple

Le FC 102 est disponible avec une fonctionnalité d'absence sûre du couple via la borne de commande 37. L'absence sûre du couple désactive la tension de contrôle des semiconducteurs de puissance de l'étage de sortie du variateur de fréquence, ce qui empêche la génération de la tension requise pour faire tourner le moteur. Lorsque l'absence sûre du couple (borne 37) est activée, le variateur de fréquence émet une alarme, arrête l'unité et fait tourner le moteur en roue libre jusqu'à l'arrêt. Un redémarrage manuel est nécessaire. La fonction d'absence sûre du couple peut être utilisée pour arrêter le variateur de fréquence dans les situations d'urgence.

<span id="page-18"></span>

En mode de fonctionnement normal lorsque l'absence sûre du couple n'est pas nécessaire, utiliser plutôt la fonction d'arrêt habituelle du variateur de fréquence. Lorsque le redémarrage automatique est utilisé, les exigences de la norme ISO 12100-2, paragraphe 5.3.2.5 doivent être remplies.

## Conditions de responsabilité

Il incombe à l'utilisateur de s'assurer que le personnel qui installe et utilise la fonction d'absence sûre du couple :

- a lu et compris les réglementations de sécurité concernant la santé et la sécurité, et la prévention des accidents ;

- a compris les consignes générales et de sécurité fournies dans cette description et dans la description détaillée du Manuel de configuration ;

- a une bonne connaissance des normes générales et de sécurité applicables à l'application spécifique.

## Normes

L'utilisation de l'absence sûre du couple sur la borne 37 oblige l'utilisateur à se conformer à toutes les dispositions de sécurité, à savoir les lois, les réglementations et les directives concernées. La fonction d'absence sûre du couple en option est conforme aux normes suivantes :

CEI 60204-1 : 2005 catégorie 0 - arrêt non contrôlé

CEI 61508 : 1998 SIL2

CEI 61800-5-2 : 2007 – fonction d'absence sûre du couple (STO) CEI 62061 : 2005 SIL CL2

ISO 13849-1 : 2006 catégorie 3 PL « d »

ISO 14118 : 2000 (EN 1037) – prévention d'un démarrage imprévu

Les informations et instructions du Manuel d'utilisation ne sont pas suffisantes pour utiliser la fonctionnalité d'absence sûre du couple de manière correcte et sécurisée. Les informations et instructions correspondantes du Manuel de configuration doivent être respectées.

## Mesures de protection

- Les systèmes de sécurité peuvent être installés et mis en service par un personnel qualifié et compétent uniquement.

- L'unité doit être installée dans une armoire IP54 ou dans un environnement similaire. Dans des applications spéciales, un degré de protection IP supérieur peut être nécessaire.

- Le câble entre la borne 37 et le dispositif de sécurité externe doit être protégé contre les courts-circuits conformément à la norme ISO 13849-2 tableau D.4.

- Si des forces externes influencent l'axe du moteur (p. ex. charges suspendues), des mesures supplémentaires (p. ex. frein de maintien de sécurité) sont nécessaires pour éliminer tout danger.

## Installation et configuration de l'absence sûre du couple

**AVERTISSEMENT**

## FONCTION D'ABSENCE SÛRE DU COUPLE !

**La fonction d'absence sûre du couple N'isole PAS la tension secteur vers le variateur de fréquence ou les circuits auxiliaires. N'intervenir sur les parties électriques du variateur de fréquence ou du moteur qu'après avoir isolé l'alimentation secteur et après avoir attendu le temps spécifié dans la section Sécurité de ce manuel. Le non-respect de ces consignes peut entraîner le décès ou des blessures graves.**

- Il est déconseillé d'arrêter le variateur de fréquence à l'aide de la fonction d'absence sûre du couple. Si un variateur de fréquence en marche est arrêté à l'aide de cette fonction, l'unité disjoncte et s'arrête en roue libre. Si cela n'est pas acceptable (p. ex. génère un danger), le variateur de fréquence et les machines doivent être stoppés à l'aide du mode d'arrêt approprié avant de recourir à cette fonction. Selon l'application, un frein mécanique peut être nécessaire.

- Concernant les variateurs de fréquence pour moteurs synchrones et à magnétisation permanente en cas de panne de plusieurs semiconducteurs de puissance des IGBT : malgré l'activation de la fonction Absence sûre du couple, le système du variateur de fréquence peut produire un couple d'alignement qui fait tourner l'arbre moteur à son maximum de 180/p degrés, « p » représentant le nombre de paires de pôles.

- Cette fonction convient pour effectuer un travail mécanique sur le système du variateur de fréquence ou sur la zone concernée d'une seule machine. Elle ne confère pas de sécurité électrique. Cette fonction ne doit pas être utilisée en tant que contrôle du démarrage et/ou de l'arrêt du variateur de fréquence.

Veiller à respecter les exigences suivantes pour une installation sûre du variateur de fréquence :

1. Retirer le cavalier entre les bornes de commande 37 et 12 ou 13. La coupure ou la rupture du cavalier n'est pas suffisante pour éviter les courtscircuits. (Voir le cavalier sur l'Illustration 2.1.)

<span id="page-19"></span>

2. Connecter un relais de surveillance de sécurité externe via une fonction de sécurité NO (l'instruction pour le dispositif de sécurité doit être respectée) à la borne 37 (Absence sûre du couple) et à la borne 12 ou 13 (24 V CC). Le relais de surveillance de sécurité doit être conforme à la catégorie 3/PL « d » (ISO 13849-1) ou SIL 2 (EN 62061).

![](../_img/p0019-04.png){width=282px}

![](../_img/p0019-05.png){width=8px}

**Essai de mise en service de l'absence sûre du couple** Après l'installation et avant la première mise en marche, procéder à un essai de mise en service de l'installation en utilisant l'absence sûre du couple. Procéder par ailleurs à l'essai après chaque modification de l'installation.

## Exemple avec STO (absence sûre du couple)

Un relais de sécurité évalue les signaux du bouton d'arrêt d'urgence et déclenche une fonction STO sur le variateur de fréquence en cas d'activation de ce bouton (voir l'Illustration 2.3). Cette fonction de sécurité correspond à un arrêt de catégorie 0 (arrêt non contrôlé) selon la norme CEI 60204-1. Si la fonction est déclenchée pendant le fonctionnement, le moteur ralentit de manière incontrôlée. L'alimentation du moteur est suspendue en toute sécurité afin d'empêcher tout autre mouvement. Il n'est pas nécessaire de surveiller le site à l'arrêt. S'il convient d'anticiper une force externe, des mesures additionnelles doivent être prises pour prévenir tout mouvement éventuel (p. ex. freins mécaniques).

**AVIS!**

**Pour toutes les applications avec absence sûre du couple, il est important d'exclure tout court-circuit dans le câblage vers T37. Pour ce faire, se conformer à la norme EN ISO 13849-2 D4 et utiliser un câblage protégé (blindé ou séparé).**

**Illustration 2.1 Cavalier entre les bornes 12/13 (24 V) et 37**

## Exemple avec l'arrêt de sécurité SS1

![](../_img/p0019-13.png){width=156px}

**Illustration 2.2 Installation pour obtenir une catégorie d'arrêt 0 (EN 60204-1) avec catégorie de sécurité 3/PL « d » (ISO 13849-1) ou SIL 2 (EN 62061).**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Relais de sécurité (cat. 3, PL d ou SIL2)</td></tr>
<tr><td>2</td><td>Bouton d'arrêt d'urgence</td></tr>
<tr><td>3</td><td>Bouton Reset</td></tr>
<tr><td>4</td><td>Câble protégé contre les courts-circuits (s'il n'est pas installé dans l'armoire IP54)</td></tr>
</table>
</div>

**Tableau 2.3 Légende de l'Illustration 2.2**

SS1 correspond à un arrêt contrôlé de catégorie 1 selon la norme CEI 60204-1 (voir l'Illustration 2.4). Lors de l'activation de la fonction de sécurité, un arrêt contrôlé normal se produit. L'activation peut avoir lieu via la borne 27. Une fois la temporisation de sécurité expirée sur le module de sécurité externe, le STO est déclenché et la borne 37 est réglée à un niveau bas. La décélération est exécutée conformément à la configuration du variateur de fréquence. Si le variateur de fréquence n'est pas arrêté après la temporisation de sécurité, l'activation du STO place le variateur de fréquence en roue libre.

**AVIS!**

**Lors de l'utilisation de la fonction SS1, la rampe de freinage du variateur de fréquence n'est pas surveillée en termes de sécurité.**

## Exemple avec l'application de catégorie 4/PL e

Aux endroits où le système de contrôle de la sécurité requiert deux canaux pour que la fonction STO soit de catégorie 4/PL e, il est possible de mettre en œuvre un canal par l'intermédiaire de l'absence sûre du couple T37 (STO) et l'autre canal par un contacteur, qui peut être connecté dans le circuit de puissance d'entrée ou de sortie du variateur de fréquence et contrôlé par le relais de sécurité (voir l'Illustration 2.5). Le contacteur doit être contrôlé via un contact auxiliaire guidé et connecté à l'entrée de réinitialisation du relais de sécurité.

<span id="page-20"></span>

## Mise en parallèle de l'entrée de l'absence sûre du couple avec celle du relais de sécurité

Les entrées de l'absence sûre du couple T37 (STO) peuvent être connectées directement s'il est nécessaire de contrôler plusieurs variateurs de fréquence à partir de la même ligne de commande via un relais de sécurité (voir l'Illustration 2.6). La connexion d'entrées augmente la probabilité de défaillance en matière de sécurité, car un défaut dans un variateur peut entraîner la désactivation de tous les variateurs de fréquence. La probabilité de défaut pour T37 est si faible que le résultat éventuel reste cependant toujours conforme aux exigences SIL2.

![](../_img/p0020-05.png){width=225px}

![](../_img/p0020-06.png){width=157px}

**Illustration 2.4 Exemple SS1**

![](../_img/p0020-08.png){width=156px}

**Illustration 2.5 Exemple STO de catégorie 4**

![](../_img/p0020-10.png){width=113px}

**Illustration 2.6 Exemple de mise en parallèle de plusieurs variateurs de fréquence**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Relais de sécurité</td></tr>
<tr><td>2</td><td>Bouton d'arrêt d'urgence</td></tr>
<tr><td>3</td><td>Bouton Reset</td></tr>
<tr><td>4</td><td>24 V CC</td></tr>
</table>
</div>

**Tableau 2.4 Légende de l'Illustration 2.3 à l'Illustration 2.6**

**AVERTISSEMENT**

**L'activation de l'absence sûre du couple (c.-à-d. la suppression de la tension 24 V CC sur la borne 37) ne confère pas de sécurité électrique. La fonction d'absence sûre du couple elle-même ne suffit donc pas à mettre en œuvre la fonction d'arrêt d'urgence telle que définie par la norme EN 60204-1. L'arrêt d'urgence nécessite des mesures d'isolation électrique comme la coupure du secteur par un contacteur supplémentaire.**

1. Activer la fonction d'absence sûre du couple en supprimant l'alimentation 24 V CC à la borne 37.

2. Après activation de l'absence sûre du couple (c.à-d. après le temps de réponse), le variateur passe en roue libre (il s’arrête en créant un champ rotationnel dans le moteur). Le temps de réponse est généralement inférieur à 10 ms pour la plage de rendement complète du variateur de fréquence.

Ainsi, le variateur ne recommence pas la création d'un champ rotationnel par erreur interne (conformément à la cat. 3 PL d de la norme EN ISO 13849-1 et SIL 2 selon la norme EN 62061). Après activation de l'absence sûre du couple, l'écran du variateur de fréquence affiche le texte Absence sûre du couple activée. Le texte d’aide associé indique « L'absence sûre du couple a été activée ». Cela signifie que l'absence sûre du couple a été activée ou que le fonctionnement normal n’a pas encore repris après son activation.

<span id="page-21"></span>

**AVIS!**

**Les exigences de la cat. 3/PL « d » (ISO 13849-1) sont respectées uniquement lorsqu'une alimentation 24 V CC de la borne 37 est coupée ou reste faible grâce à un dispositif de sécurité lui-même conforme à la cat. 3/PL « d » (ISO 13849-1). Si des forces externes agissent sur le moteur, p. ex. en cas d'axe vertical (charges suspendues) et si un mouvement involontaire, lié à la gravité par exemple, est susceptible d'être à l'origine d'un danger, le moteur ne doit pas fonctionner sans mesures complémentaires de protection anti-chute. Des freins mécaniques, p. ex., doivent également être installés.**

Pour reprendre le fonctionnement après l'activation de l'absence sûre du couple, appliquer d'abord à nouveau une tension 24 V CC à la borne 37 (le texte Absence sûre du couple activée reste affiché) puis créer un signal de reset (via le bus, l'E/S digitale ou la touche [Reset] de l'onduleur).

Par défaut, cette fonction est réglée sur un comportement de prévention contre tout redémarrage imprévu. Cela signifie que, pour mettre fin à l'absence sûre du couple et reprendre un fonctionnement normal, la tension de 24 V CC doit être à nouveau appliquée à la borne 37. Un signal de reset doit ensuite être donné (via le bus, l'E/S digitale ou la touche [Reset]).

La fonction Absence sûre du couple peut être réglée sur un comportement de redémarrage automatique en modifiant la valeur du par. 5-19 Arrêt de sécurité borne 37 de la valeur par défaut [1] à la valeur [3]. Si une option MCB 112 est connectée au variateur de fréquence, le comportement de redémarrage automatique est défini par les valeurs [7] et [8].

Le redémarrage automatique signifie que l'absence sûre du couple prend fin et que le fonctionnement normal reprend, dès que la tension de 24 V CC est appliquée à la borne 37 ; aucun signal de reset n'est nécessaire.

**AVERTISSEMENT**

**Le comportement de redémarrage automatique est uniquement autorisé dans l'une de ces deux situations :**

**1. La prévention contre tout redémarrage imprévu est appliquée par les autres parties de l'installation d'absence sûre du couple.**

**2. La présence en zone dangereuse peut être physiquement exclue lorsque l'absence sûre du couple n'est pas active. En particulier, le paragraphe 5.3.2.5 de la norme ISO 12100-2 2003 doit être respecté.**

## 2.6.2 Installation du dispositif de sécurité externe associé au MCB 112

Si le module de thermistance certifié Ex MCB 112, qui utilise la borne 37 comme canal de mise hors tension pour motif de sécurité, est raccordé, la sortie X44/12 du MCB 112 doit être liée (opérateur AND) au capteur de sécurité (tel qu'un bouton d'arrêt d'urgence, un commutateur de sécurité, etc.), qui active l'absence sûre du couple. Cela signifie que la sortie vers la borne 37 de l'absence sûre du couple est ÉLEVÉE (24 V) uniquement si le signal venant de la sortie X44/12 du MCB 112 et le signal du capteur de sécurité sont ÉLEVÉS. Si au moins un des deux signaux est BAS, la sortie vers la borne 37 devient BASSE également. Le dispositif de sécurité avec cette logique AND doit être conforme à la norme CEI 61508, SIL 2. La connexion depuis la sortie du dispositif de sécurité avec logique AND sûre à la borne 37 Absence sûre du couple doit être protégée contre les courts-circuits. Voir l'Illustration 2.7.

![](../_img/p0021-15.png){width=7px}

![](../_img/p0021-16.png){width=290px}

**Illustration 2.7 Illustration des aspects essentiels de l'installation d'une combinaison d'absence sûre du couple et de MCB 112. Le diagramme montre une entrée de redémarrage pour le dispositif de sécurité externe. Cela signifie que dans cette installation, le par.5-19 Arrêt de sécurité borne 37 pourrait être réglé sur la valeur [7] PTC 1 & Relay W ou [8] PTC 1 & relais A/W. Se reporter au Manuel d'utilisation du MCB 112 pour obtenir plus de détails.**

<span id="page-22"></span>

## Réglages des paramètres du dispositif de sécurité externe en association avec MCB 112

SI MCB 112 est connecté, les choix supplémentaires ([4] Alarme PTC 1 à [9] PTC 1 & relais W/A) deviennent alors possibles pour le par. 5-19 Arrêt de sécurité borne 37. Les choix [1] Absence sûre du couple alarme et [3] Absence sûre du couple avertissement restent toujours disponibles mais ne doivent pas être utilisés comme pour les installations sans MCB 112 ou un dispositif de sécurité externe. Si [1] Absence sûre du couple alarme ou [3] Absence sûre du couple avertissement devaient être sélectionnés par erreur et si le MCB 112 est déclenché, le variateur de fréquence réagit avec une alarme Panne dangereuse [A72] et place le variateur en roue libre de manière sûre, sans redémarrage automatique. Les choix [4] Alarme PTC 1 et [5] PTC 1 Warning ne doivent pas être sélectionnés lorsqu'un dispositif de sécurité externe est utilisé. Ces choix servent uniquement lorsque le MCB 112 utilise l'absence sûre du couple. Si les choix [4] Alarme PTC 1 ou [5] PTC 1 Warning sont sélectionnés par erreur et si le dispositif de sécurité externe déclenche l'absence sûre du couple, le variateur de fréquence réagit par une alarme Panne dangereuse [A72] et place le variateur en roue libre de manière sûre, sans redémarrage automatique.

Les choix [6] PTC 1 & Relay A à [9] PTC 1 & relais W/A doivent être sélectionnés pour la combinaison d'un dispositif de sécurité externe et MCB 112.

**AVIS!**

**Noter que les choix [7] PTC 1 & Relay W et [8] PTC 1 & relais A/W s'activent pour le redémarrage automatique lorsque le dispositif de sécurité externe est à nouveau désactivé.**

Ceci n'est autorisé que dans les cas suivants :

- La prévention contre tout redémarrage imprévu est appliquée par les autres parties de l'installation d'absence sûre du couple.

- La présence en zone dangereuse peut être physiquement exclue lorsque l'absence sûre du couple n'est pas active. En particulier, le paragraphe 5.3.2.5 de la norme ISO 12100-2 2003 doit être observé :

Voir le Manuel d'utilisation du MCB 112 pour plus d'informations.

## 2.6.3 Essai de mise en service de l'absence sûre du couple

Après l'installation et avant la première mise en marche, procéder à un essai de mise en service d'une installation ou d'une application en utilisant l'absence sûre du couple. Procéder ensuite à l'essai après chaque modification de l'installation ou de l'application dont l'absence sûre du couple fait partie.

**AVIS!**

**Un essai de mise en service réussi est obligatoire après la première installation et après chaque remplacement au niveau de l'installation de sécurité.**

**Essai de mise en service (sélectionner le cas 1 ou 2 selon les besoins) :**

**Cas 1 : la prévention contre tout démarrage intempestif pour l'absence sûre du couple est nécessaire (c.-à-d. l'absence sûre du couple uniquement lorsque le par. 5-19 Arrêt de sécurité borne 37 est réglé sur la valeur par défaut [1] ou Absence sûre du couple et MCB 112 associés lorsque le par. 5-19 Arrêt de sécurité borne 37 est réglé sur [6] ou [9]) :**

- 1.1 Supprimer l'alimentation 24 V CC de la borne 37 grâce au dispositif de coupure tandis que le moteur est entraîné par le FC 102 (c.-à-d. que l'alimentation secteur n'est pas interrompue). L'essai est concluant si le moteur réagit en passant en roue libre et que le frein mécanique (s'il est raccordé) est activé et si l'alarme Absence sûre du couple [A68] s'affiche lorsqu'un LCP est installé.

- 1.2 Envoyer un signal de reset (via le bus, l'E/S digitale ou la touche [Reset]). L'essai est concluant si le moteur reste en état d'absence sûre du couple et que le frein mécanique (s'il est raccordé) reste activé.

- 1.3 Appliquer à nouveau la tension 24 V CC à la borne 37. L'essai est concluant si le moteur reste en état de roue libre et que le frein mécanique (s'il est connecté) reste activé.

- 1.4 Envoyer un signal de reset (via le bus, l'E/S digitale ou la touche [Reset]). L'essai est concluant si le moteur reprend son fonctionnement.

L'essai de mise en service est concluant si les quatre étapes 1.1, 1.2, 1.3 et 1.4 le sont également.

<span id="page-23"></span>

**Cas 2 : le redémarrage automatique de l'absence sûre du couple est souhaité et autorisé (soit l'absence sûre du couple uniquement lorsque le par. 5-19 Arrêt de sécurité borne 37 est réglé sur [3] ou l'absence sûre du couple et le MCB112 associés lorsque le par. 5-19 Arrêt de sécurité borne 37 est réglé sur [7] ou [8]) :**

- 2.1 Supprimer l'alimentation 24 V CC de la borne 37 grâce au dispositif de coupure tandis que le moteur est entraîné par le FC 102 (c.-à-d. que l'alimentation secteur n'est pas interrompue). L'essai est concluant si le moteur réagit en passant en roue libre et que le frein mécanique (s'il est raccordé) est activé et si l'avertissement Absence sûre du couple [W68] s'affiche lorsqu'un LCP est installé.

![](../_img/p0023-05.png){width=307px}

**Illustration 2.8 Courbes de ventilateur (A, B et C) pour des volumes de ventilation réduits**

- 2.2 Appliquer à nouveau la tension 24 V CC à la borne 37.

L'essai est concluant si le moteur reprend son fonctionnement. L'essai de mise en service est concluant si les deux étapes 2.1 et 2.2 le sont également.

**AVIS!**

**Voir l'avertissement sur le comportement du redémarrage au paragraphe chapitre 2.6.1 Borne 37, fonction Absence sûre du couple.**

- 2.7 Avantages

- 2.7.1 Pourquoi utiliser un variateur de fréquence pour contrôler les ventilateurs et les pompes ?

Un variateur de fréquence utilise le fait que les ventilateurs et les pompes centrifuges suivent les lois de la proportionnalité. Pour plus d'informations, voir le texte et la figure Les lois de la proportionnalité.

- 2.7.2 Un avantage évident : des économies d'énergie

Le principal avantage de l'utilisation d'un variateur de fréquence pour réguler la vitesse des ventilateurs et des pompes réside dans les économies d'électricité réalisées. Comparé à des technologies et des systèmes de contrôle alternatifs, un variateur de fréquence offre le moyen de contrôle d'énergie optimal pour la régulation des ventilateurs et des pompes.

![](../_img/p0023-16.png){width=307px}

**Illustration 2.9 Lors de l'utilisation d'un variateur de fréquence pour diminuer la capacité du ventilateur à 60 %, des économies d'énergie de plus de 50 % peuvent être obtenues dans des applications typiques.**

<span id="page-24"></span>

## 2.7.3 Exemple d'économies d'énergie

Comme indiqué sur la figure (les lois de la proportionnalité ), le débit est régulé en modifiant les tr/min. En diminuant la vitesse de 20 % seulement par rapport à la vitesse nominale, le débit est également réduit de 20 % car il est directement proportionnel aux tr/min. La consommation d'électricité est, quant à elle, réduite de 50 %. Si le système en question doit fournir un débit correspondant à 100 % seulement quelques jours par an, tandis que la moyenne est inférieure à 80 % du débit nominal le reste de l'année, la quantité d'énergie économisée peut être supérieure à 50 %.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Les lois de la proportionnalité</strong></th></tr>
<tr><td colspan="2">L'Illustration 2.10 décrit le rapport entre débit, pression et puissance consommée en tr/min.</td></tr>
<tr><td>Q = débit</td><td>P = puissance</td></tr>
<tr><td>Q1 = débit nominal</td><td>P1 = puissance nominale</td></tr>
<tr><td>Q2 = débit réduit</td><td>P2 = puissance réduite</td></tr>
<tr><td>H = pression</td><td>n = régulation de vitesse</td></tr>
<tr><td>H1 = pression nominale</td><td>n1 = vitesse nominale</td></tr>
<tr><td>H2 = pression réduite</td><td>n2 = vitesse réduite</td></tr>
</table>
</div>

**Tableau 2.5 Abréviations utilisées dans les équations**

![](../_img/p0024-07.png){width=239px}

**Illustration 2.10 Rapport entre débit, pression et puissance consommée en tr/min**

## 2.7.4 Comparaison des économies d'énergie

La solution de variateur de fréquence Danfoss offre des économies plus élevées par rapport aux solutions d'économie d'énergie traditionnelles. Cela vient du fait que le variateur de fréquence est capable de contrôler la vitesse d'un ventilateur en fonction de la charge thermique du système et du fait que le variateur de fréquence dispose d'un équipement intégré qui lui permet de fonctionner comme un système de gestion d'immeubles (BMS).

L'Illustration 2.12 montre les économies d'énergie typiques, que l'on obtient avec 3 solutions bien connues lorsque le volume du ventilateur est réduit à 60 % par exemple. L' Illustration 2.12 montre que des économies supérieures à 50 % peuvent être réalisées dans des applications typiques.

![](../_img/p0024-12.png){width=308px}

*Illustration 2.11 Trois systèmes habituels d'économies*

<u>Q1</u> n1 Débit : Q2<sup>=</sup> n2 H1 n1 2 Pression : H2<sup>=</sup> n2 P1 n1 3 Puissance : P2<sup>=</sup> n2

<span id="page-25"></span>

![](../_img/p0025-03.png){width=276px}

**Illustration 2.12 Les registres de décharge réduisent légèrement la puissance consommée. Les aubes directrices d'entrée offrent une réduction de 40 % mais l'installation est onéreuse. La solution offerte par le variateur de fréquence Danfoss réduit la consommation d'énergie de plus de 50 % et est facile à installer.**

## 2.7.5 Exemple avec un débit variable sur une année

L'exemple suivant est calculé sur la base des caractéristiques d'une pompe tirées de sa fiche technique. Le résultat obtenu révèle des économies d'énergie de plus de 50 % selon la répartition donnée du débit sur l'année. La période de récupération dépend du prix du kWh et du prix du variateur de fréquence. Dans le cas présent, cela revient à moins d'une année si l'on compare avec les systèmes à vannes et vitesse constante.

![](../_img/p0025-07.png){width=311px}

**Tableau 2.6 Économies d'énergie**

<span id="page-26"></span>

![](../_img/p0026-03.png){width=281px}

**Illustration 2.13 Exemple avec un débit variable**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>m<sup>3</sup>/h</strong></th><th colspan="2"><strong>Répartition</strong></th><th colspan="2"><strong>Régulation par vanne</strong></th><th colspan="2"><strong>Contrôle par variateur de fréquence</strong></th></tr>
<tr><td></td><td><strong>%</strong></td><td><strong>Heures</strong></td><td><strong>Puissance</strong></td><td><strong>Consommation</strong></td><td><strong>Puissance</strong></td><td><strong>Consommation</strong></td></tr>
<tr><td></td><td></td><td></td><td><strong>A1-B1</strong></td><td><strong>kWh</strong></td><td><strong>A1-C1</strong></td><td><strong>kWh</strong></td></tr>
<tr><td>350</td><td>5</td><td>438</td><td>42,5</td><td>18,615</td><td>42,5</td><td>18,615</td></tr>
<tr><td>300</td><td>15</td><td>1314</td><td>38,5</td><td>50,589</td><td>29,0</td><td>38,106</td></tr>
<tr><td>250</td><td>20</td><td>1752</td><td>35,0</td><td>61,320</td><td>18,5</td><td>32,412</td></tr>
<tr><td>200</td><td>20</td><td>1752</td><td>31,5</td><td>55,188</td><td>11,5</td><td>20,148</td></tr>
<tr><td>150</td><td>20</td><td>1752</td><td>28,0</td><td>49,056</td><td>6,5</td><td>11,388</td></tr>
<tr><td>100</td><td>20</td><td>1752</td><td>23,0</td><td>40,296</td><td>3,5</td><td>6,132</td></tr>
<tr><td><strong>Σ</strong></td><td>100</td><td>8760</td><td></td><td>275,064</td><td></td><td>26,801</td></tr>
</table>
</div>

**Tableau 2.7 Consommation**

## 2.7.6 Meilleur contrôle

On obtient un meilleur contrôle en utilisant un variateur de fréquence pour réguler le débit ou la pression d'un système. Un variateur de fréquence peut faire varier la vitesse du ventilateur ou de la pompe, pour obtenir un contrôle variable du débit et de la pression.

De plus, il peut adapter rapidement la vitesse du ventilateur ou de la pompe aux nouvelles conditions de débit ou de pression du système.

Contrôle simple du procédé (débit, niveau ou pression) en utilisant le régulateur PID intégré.

## 2.7.7 Compensation cos φ

En règle générale, le VLT<sup>®</sup> HVAC Drive a un cos φ de 1 et fournit une correction du facteur de puissance du cos φ du moteur. Ainsi, il n'est pas nécessaire de tenir compte du cos φ du moteur lors de la configuration de l'unité de correction du facteur de puissance.

<span id="page-27"></span>

## 2.7.8 Démarreur étoile/triangle ou démarreur progressif non requis

Lors du démarrage de gros moteurs, il est nécessaire, dans beaucoup de pays, d'utiliser un équipement qui limite le courant de démarrage. Dans les systèmes plus traditionnels, on utilise couramment un démarreur étoile/ triangle ou un démarreur progressif. De tels démarreurs de moteur ne sont pas nécessaires lorsqu'on utilise un variateur de fréquence.

Comme indiqué sur l'Illustration 2.14, un variateur de fréquence ne consomme pas plus que le courant nominal.

![](../_img/p0027-06.png){width=246px}

![](../_img/p0027-07.png){width=292px}

1 VLT<sup>®</sup> HVAC Drive 2 Démarreur étoile/triangle 3 Démarreurprogressif 4 Démarrage direct sur secteur

**Tableau 2.8 Légende de l'Illustration 2.14**

## 2.7.9 Des économies grâce à l'utilisation d'un variateur de fréquence

L'exemple présenté à la page suivante révèle que bon nombre d'équipements ne sont plus nécessaires avec un variateur de fréquence. Il est possible de calculer le coût d'installation des deux systèmes différents. Dans l'exemple suivant, le coût d'installation est à peu près identique pour les deux systèmes.

<span id="page-28"></span>

## 2.7.10 Sans variateur de fréquence

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>D.D.C.</td><td>=</td><td>Contrôle digital direct</td><td>E.M.S.</td><td>=</td><td>Système de gestion de l'énergie</td></tr>
<tr><td>V.A.V.</td><td>=</td><td colspan="4">Volume d'air variable</td></tr>
<tr><td>Capteur P</td><td>=</td><td>Pression</td><td>Capteur T</td><td>=</td><td>Température</td></tr>
</table>
</div>

**Tableau 2.9 Abréviations utilisées dans Illustration 2.15 et Illustration 2.16**

![](../_img/p0028-06.png){width=627px}

**Illustration 2.15  Système de ventilateur traditionnel**

<span id="page-29"></span>

## 2.7.11 Avec un variateur de fréquence

![](../_img/p0029-04.png){width=643px}

**Illustration 2.16 Système de ventilation commandé par des variateurs de fréquence.**

## 2.7.12 Exemples d'applications

Des exemples typiques d'applications HVAC sont présentés aux pages suivantes.

Pour plus d'informations sur une application donnée, demander une fiche d'information au distributeur Danfoss pour obtenir une description complète de l'application.

Volume d'air variable

Demander Le variateur pour...améliorer les systèmes de ventilation à volume d'air variable MN.60.A1.02

Volume d'air constant

Demander Le variateur pour...améliorer les systèmes de ventilation à volume d'air constant MN.60.B1.02

Ventilateur de tour de refroidissement

Demander Le variateur pour...améliorer la commande du ventilateur de tours de refroidissement MN.60.C1.02

Pompes de condenseur

Demander Le variateur pour...améliorer les systèmes de pompage de retour d'eau de condenseur MN.60.F1.02

Pompesprimaires

Demander Le variateur pour...améliorer le pompage primaire dans les systèmes de pompage primaire/secondaire MN.60.D1.02

Pompes secondaires

Demander Le variateur pour...améliorer le pompage secondaire dans les systèmes de pompage primaire/secondaire MN.60.E1.02

<span id="page-30"></span>

## 2.7.13 Volume d'air variable

Les systèmes VAV ou à volume d'air variable sont utilisés pour contrôler la ventilation et la température afin de répondre aux besoins d'un bâtiment. Les systèmes VAV centraux sont considérés comme la méthode la plus efficace d'un point de vue énergétique pour assurer la climatisation des bâtiments. En concevant des systèmes centraux plutôt que répartis, on obtient une meilleure efficacité.

L'efficacité réside dans l'utilisation de ventilateurs et de refroidisseurs plus grands et donc plus efficaces que les petits moteurs et les refroidisseurs par air répartis. Les économies découlent également des besoins d'entretien réduits.

## 2.7.14 La solution apportée par le VLT

Tandis que registres et IGV permettent de maintenir une pression constante dans le réseau de conduites, une solution réduit considérablement la consommation d'énergie ainsi que la complexité de l'installation. Au lieu de créer une baisse de pression artificielle ou d'entraîner une diminution de l'efficacité du ventilateur, le diminue la vitesse du ventilateur pour fournir le débit et la pression nécessaires au système.

Les dispositifs centrifuges comme les ventilateurs suivent les lois de la force centrifuge. Cela signifie que lorsque la vitesse des ventilateurs diminue, la pression et le débit qu'ils produisent décroissent aussi. La puissance consommée est par conséquent considérablement réduite.

Le ventilateur de retour est fréquemment contrôlé pour maintenir une différence de circulation d'air fixe entre l'alimentation et le retour. L'utilisation du régulateur PID avancé du HVAC peut éviter le recours à des contrôleurs supplémentaires.

![](../_img/p0030-11.png){width=614px}

<span id="page-31"></span>

## 2.7.15 Volume d'air constant

Les systèmes CAV ou à volume d'air constant sont des systèmes de ventilation centraux servant généralement à fournir une quantité minimale d'air frais tempéré à de grandes zones communes. Ils ont précédé les systèmes VAV et sont donc présents dans les anciens bâtiments commerciaux multizones. Ces systèmes préchauffent des quantités d'air frais grâce à des groupes de traitement d'air (AHU) dotés d'un serpentin de chauffage. De même, ils sont souvent présents dans les bâtiments climatisés et disposent d'un serpentin de refroidissement. Des ventilo-convecteurs sont souvent utilisés pour participer aux besoins de chauffage et de refroidissement des zones individuelles.

## 2.7.16 La solution apportée par le VLT

Avec un variateur de fréquence, des économies d'énergie significatives peuvent être obtenues tout en maintenant un contrôle approprié du bâtiment. Les capteurs de température ou de CO2 peuvent être utilisés comme signaux de retour vers les variateurs de fréquence. Lorsqu'il est nécessaire de contrôler la température, la qualité de l'air ou les deux, un système CAV peut être contrôlé pour fonctionner sur la base des conditions réelles du bâtiment. Lorsque le nombre de personnes dans les zones contrôlées baisse, les besoins en air frais diminuent. Le capteur de CO2 détecte les niveaux les plus bas et réduit la vitesse des ventilateurs d'alimentation. Le ventilateur de retour vise à maintenir un point de consigne de pression statique ou une différence fixe entre les circulations d'air d'alimentation et de retour.

En cas de contrôle de la température, utilisé spécialement dans les systèmes d'air conditionné, alors que la température extérieure varie tout comme le nombre de personnes dans les zones contrôlées, différents besoins de refroidissement existent. Lorsque la température est inférieure au point de consigne, le ventilateur d'alimentation peut réduire sa vitesse. Le ventilateur de retour se régule pour maintenir un point de consigne de pression statique. En diminuant la circulation d'air, l'énergie utilisée pour chauffer ou refroidir l'air frais est également réduite, d'où de plus grandes économies. De par ses caractéristiques, le variateur de fréquence HVAC Danfoss peut être utilisé pour améliorer les performances d'un système CAV. L'un des problèmes associés au contrôle d'un système de ventilation est la mauvaise qualité de l'air. La fréquence minimale programmable peut être réglée pour maintenir une quantité minimale d'air fourni indépendamment du signal de retour ou de référence. Le variateur de fréquence comporte également un régulateur PID à 3 points de consigneet à 3 zones permettant de contrôler à la fois la température et la qualité de l'air. Même si les besoins en matière de température sont satisfaits, le variateur de fréquence maintient un niveau d'air fourni suffisant pour convenir au capteur de qualité de l'air. Le variateur de fréquence peut surveiller et comparer deux signaux de retour pour contrôler le ventilateur de retour en maintenant une différence de circulation d'air fixe entre les conduites d'alimentation et de retour.

![](../_img/p0031-08.png){width=641px}

<span id="page-32"></span>

## 2.7.17 Ventilateur de tour de refroidissement

Les ventilateurs de tour de refroidissement sont utilisés pour refroidir l'eau du condenseur dans les systèmes de refroidissement par eau. Les refroidisseurs par eau constituent un moyen très efficace pour générer de l'eau froide. Ils sont 20 % plus efficaces que les refroidisseurs par air. Selon le climat, les tours de refroidissement sont souvent plus efficaces d'un point de vue énergétique pour refroidir l'eau du condenseur des refroidisseurs. Les ventilateurs refroidissent l'eau du condenseur par évaporation.

L'eau du condenseur est pulvérisée dans la tour de refroidissement sur le « garnissage » des tours pour augmenter sa surface active. Le ventilateur de la tour souffle de l'air sur le garnissage et de l'eau pulvérisée pour faciliter l'évaporation. L'évaporation libère l'énergie de l'eau, faisant ainsi chuter sa température. L'eau froide est collectée dans le bassin des tours de refroidissement où elle est pompée à nouveau vers le condenseur des refroidisseurs et le cycle est répété.

## 2.7.18 La solution apportée par le VLT

Grâce à un variateur de fréquence, la vitesse des ventilateurs des tours de refroidissement peut être régulée pour maintenir la température de l'eau du condenseur. Les variateurs de fréquence peuvent également être utilisés pour allumer ou éteindre le ventilateur selon les besoins.

De par ses caractéristiques, le variateur de fréquence HVAC Danfoss peut être utilisé pour améliorer les performances des applications de ventilateurs de tours de refroidissement. Lorsque la vitesse des ventilateurs de tours de refroidissement descend en dessous d'un certain seuil, l'effet du ventilateur sur le refroidissement de l'eau devient faible. De même, lors de l'utilisation d'une boîte de vitesse pour contrôler la fréquence du ventilateur de tour, une vitesse minimale de 40-50 % peut être nécessaire.

Le réglage de la fréquence minimale programmable par le client est disponible pour maintenir cette fréquence minimale même lorsque les références de retour ou de vitesse exigent des vitesses inférieures.

Il est également possible de programmer le variateur de fréquence pour passer en mode veille et arrêter le ventilateur jusqu'à ce qu'une vitesse supérieure soit nécessaire. De plus, certains ventilateurs de tours de refroidissement présentent des fréquences indésirables susceptibles de provoquer des vibrations. Ces fréquences sont facilement évitables en programmant les plages de fréquences de bipasse sur le variateur de fréquence.

<span id="page-33"></span>

![](../_img/p0033-02.png){width=644px}

![](../_img/p0033-03.png){width=228px}

<span id="page-34"></span>

## 2.7.19 Pompes de condenseur

Les pompes de retour d'eau du condenseur sont d'abord utilisées pour faire circuler l'eau dans la section du condenseur des refroidisseurs par eau et dans la tour de refroidissement associée. L'eau du condenseur absorbe la chaleur de la section du condenseur du refroidisseur et la relâche dans l'atmosphère de la tour de refroidissement. Ces systèmes constituent le moyen le plus efficace de créer de l'eau froide. Ils sont 20 % plus efficaces que les refroidisseurs par air.

## 2.7.20 La solution apportée par le VLT

En ajoutant des variateurs de fréquence aux pompes de retour d'eau du condenseur, il n'est pas nécessaire d'équilibrer les pompes avec une soupape d'étranglement ou de rogner la roue de la pompe.

L'utilisation d'un variateur de fréquence au lieu d'une soupape d'étranglement économise l'énergie qui aurait été absorbée par la soupape. Cela peut entraîner des économies de 15-20 % ou plus. Le rognage de la roue de la pompe est irréversible, donc si les conditions changent et si un débit supérieur est nécessaire, la roue doit être remplacée.

![](../_img/p0034-08.png){width=642px}

![](../_img/p0034-09.png){width=228px}

<span id="page-35"></span>

## 2.7.21 Pompes primaires

Les pompes primaires dans un système de pompage primaire/secondaire peuvent être utilisées pour maintenir un débit constant dans les dispositifs qui présentent des difficultés d'exploitation ou de contrôle lorsqu'ils sont exposés à un débit variable. La technique de pompage primaire/secondaire découple la boucle de production primaire de la boucle de distribution secondaire. Cela permet à des dispositifs tels que les refroidisseurs d'obtenir un débit constant et de fonctionner correctement tout en autorisant une variation du débit dans le reste du système.

Lorsque le débit de l'évaporateur diminue dans un refroidisseur, l'eau refroidie commence à devenir trop froide. Dans ce cas, le refroidisseur tente de diminuer sa capacité de refroidissement. Si le débit tombe trop bas ou trop rapidement, le refroidisseur ne peut pas délester suffisamment sa charge et la sécurité de température d'évaporateur basse arrête le refroidisseur qui nécessite alors un reset manuel. Cette situation est fréquente sur les grandes installations, notamment lorsqu'au moins deux refroidisseurs sont installés en parallèle si aucun pompage primaire/secondaire n'est utilisé.

## 2.7.22 La solution apportée par le VLT

Selon la taille du système et de la boucle primaire, la consommation d'énergie de la boucle primaire peut devenir importante.

Un variateur de fréquence peut être ajouté au système primaire pour remplacer la soupape d'étranglement et/ou le rognage des roues, favorisant une baisse des dépenses d'exploitation. Voici deux méthodes de contrôle :

La première méthode utilise un débitmètre. Comme le débit souhaité est connu et constant, un débitmètre installé à la sortie de chaque refroidisseur peut être utilisé pour contrôler directement la pompe. En utilisant le régulateur PID intégré, le variateur de fréquence maintient en permanence le débit approprié, en compensant même la résistance changeante dans la boucle de canalisation primaire alors que les refroidisseurs et leurs pompes démarrent et s'arrêtent.

La seconde méthode est la détermination de la vitesse locale. L'opérateur diminue simplement la fréquence de sortie jusqu'à obtention de la configuration du débit souhaitée.

L'utilisation d'un variateur de fréquence pour diminuer la vitesse des pompes est très similaire au rognage de la roue des pompes, sauf qu'elle ne nécessite aucun travail et que l'efficacité des pompes reste élevée. L'entrepreneur en équilibrage diminue simplement la vitesse de la pompe jusqu'à ce que le débit approprié soit obtenu et fixe la vitesse définie. La pompe fonctionne à cette vitesse à chaque démarrage du refroidisseur. Comme la boucle primaire ne dispose pas de vannes de régulation ou d'autres dispositifs qui peuvent provoquer un changement de la courbe du système et comme l'écart dû au démarrage et à l'arrêt des pompes et des refroidisseurs est habituellement petit, la vitesse fixée reste appropriée. Si le débit doit être augmenté ultérieurement au cours de la vie des systèmes, la vitesse des pompes peut être augmentée simplement grâce au variateur de fréquence, donc sans recourir à une nouvelle roue de pompe.

<span id="page-36"></span>

![](../_img/p0036-02.png){width=642px}

<span id="page-37"></span>

## 2.7.23 Pompes secondaires

Les pompes secondaires dans un système de pompage primaire/secondaire d'eau froide sont utilisées pour répartir l'eau froide vers les charges depuis la boucle de production primaire. Le système de pompage primaire/secondaire est utilisé pour découpler de manière hydronique une boucle de canalisation d'une autre. Dans ce cas, la pompe primaire sert à maintenir un débit constant dans les refroidisseurs et les pompes secondaires permettent de varier le débit, d'augmenter le contrôle et d'économiser de l'énergie.

Si le concept de configuration primaire/secondaire n'est pas utilisé et si un système à volume variable est conçu, lorsque le débit tombe trop bas ou trop vite, le refroidisseur ne peut pas délester sa charge correctement. La sécurité de température basse de l'évaporateur du refroidisseur arrête alors le refroidisseur qui nécessite un reset manuel. Cette situation est fréquente sur les grandes installations notamment lorsqu'au moins deux refroidisseurs sont installés en parallèle.

## 2.7.24 La solution apportée par le VLT

Le système primaire/secondaire avec vannes bidirectionnelles favorise les économies d'énergie et limite les problèmes de contrôle du système. Cependant, l'ajout de variateurs de fréquence offre de véritables économies d'énergie et un réel potentiel de contrôle.

Avec un capteur correctement placé, l'ajout de variateurs de fréquence permet de faire varier la vitesse des pompes pour suivre la courbe du système plutôt que la courbe de la pompe.

Cela élimine le gaspillage d'énergie et la plupart des problèmes de surpressurisation auxquels les vannes bidirectionnelles sont parfois soumises.

Lorsque les charges surveillées sont atteintes, les vannes bidirectionnelles se ferment. Cela augmente la pression différentielle mesurée pour la charge et la vanne bidirectionnelle. Lorsque cette pression différentielle commence à augmenter, la pompe est ralentie pour maintenir la hauteur de contrôle également appelée valeur de consigne. Cette valeur de consigne est calculée en ajoutant la baisse de pression de la charge à celle de la vanne bidirectionnelle dans les conditions de la configuration.

Noter que lorsque plusieurs pompes sont installées en parallèle, elles doivent fonctionner à la même vitesse pour maximiser les économies d'énergie, soit avec des variateurs individuels dédiés soit avec un entraînant plusieurs pompes en parallèle.

![](../_img/p0037-12.png){width=634px}

![](../_img/p0037-13.png){width=8px}

<span id="page-38"></span>
