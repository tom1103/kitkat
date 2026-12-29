# 3 Principes de fonctionnement de base

## 3.1 Généralités

Ce chapitre propose un aperçu des principaux assemblages et circuits du variateur de fréquence. Il vise à décrire les fonctions électriques internes et de traitement des signaux. Une description de la structure interne de contrôle est également incluse.

Sont également décrites les fonctions automatisées et optionnelles du variateur de fréquence pour la conception de systèmes d'exploitation robustes présentant des performances de contrôle sophistiquées et de rapports d'état.

## 3.2 Description du fonctionnement

Le variateur de fréquence fournit une quantité régulée de puissance CA à un moteur à induction triphasé pour contrôler la vitesse du moteur. Le variateur de fréquence fournit une fréquence et une tension variables au moteur.

Le variateur de fréquence est divisé en quatre modules principaux.

## 3.3 Séquence de fonctionnement

### 3.3.1 Section redresseur

Lorsqu'une puissance est appliquée pour la première fois au variateur de fréquence, elle entre via les bornes d'entrée (L1, L2, L3) et arrive au sectionneur et/ou à l'option de filtre RFI, selon la configuration de l'appareil.

### 3.3.2 Section intermédiaire

Après la section du redresseur, la tension passe dans la section intermédiaire. Cette tension redressée est lissée par un circuit de filtre sinus composé de la bobine d'induction et de la batterie de condensateurs du bus CC.

La bobine d'induction du bus CC fournit une impédance série au courant changeant. Ceci participe au processus de filtrage tout en réduisant la distorsion harmonique sur la forme d'onde du courant CA d'entrée normalement inhérente aux circuits redresseurs.

- Redresseur

### 3.3.3 Section d'onduleur

- Circuit intermédiaire

- Onduleur

- Commande et régulation

Au chapitre 3.3 Séquence de fonctionnement, ces modules sont décrits dans le détail et indiquent comment les signaux de puissance et de commande se déplacent dans le variateur de fréquence.

Dès qu'un ordre de fonctionnement et la référence de vitesse sont présents, les IGBT commencent à commuter pour créer la forme d'onde de la sortie. Cette forme d'onde, telle que générée par le principe PWM VVC<sup>plus</sup> Danfoss de la carte de commande, offre des performances optimales et des pertes minimales dans le moteur.

![](_img/p0017-23.png){width=307px}

**Illustration 3.1 Logique de commande interne**

### 3.3.4 Option de freinage

Pour les variateurs de fréquence équipés de l'option de freinage dynamique, un IGBT de freinage, avec les bornes 81(R-) et 82(R+), est inclus pour la connexion d'une résistance de freinage externe.

La fonction de l'IGBT de freinage consiste à limiter la tension du circuit intermédiaire, chaque fois que la limite de tension maximale est dépassée. Pour ce faire, l'IGBT commute la résistance montée en externe, au niveau du bus CC, pour supprimer la tension CC excessive présente dans les condensateurs du bus. La tension excessive du bus CC est généralement le résultat d'une charge trop importante provoquant une énergie renouvelable qui retourne vers le bus CC. Cela survient par exemple lorsque la charge entraîne le moteur, ce qui fait revenir la tension vers le circuit du bus CC.

<span id="page-18"></span>

L'installation externe de la résistance de freinage présente les avantages suivants : choix de la résistance en fonction des besoins de l'application, dissipation de l'énergie hors du panneau de commande et protection du variateur de fréquence contre les surchauffes si la résistance de freinage est en surcharge.

Le signal de gâchette de l'IGBT de freinage émane de la carte de commande et est transmis à l'IGBT de freinage via la carte de puissance et la carte de commande de gâchette. De plus, les cartes de puissance et de commande surveillent la connexion de l'IGBT de freinage et de la résistance de freinage pour éviter les éventuels courtscircuits ou surcharges.

### 3.3.5 Répartition de la charge

Les unités avec option de répartition de la charge intégrée comportent les bornes 89 (+) CC et 88 (-) CC. Dans le variateur de fréquence, ces bornes sont raccordées au bus CC devant la bobine de réactance du circuit intermédiaire et les condensateurs du bus.

L'utilisation des bornes de répartition de la charge repose sur deux configurations différentes.

## 3.4 Interface de commande

### 3.4.1 Principe de contrôle

Le variateur de fréquence reçoit une entrée de commande de plusieurs sources.

- Panneau de commande local (mode Hand)

- Bornes de commande analogiques, digitales et analogiques/digitales programmables (mode Auto)

- Ports de communication RS-485, USB ou série (mode Auto)

Lorsqu'elles sont câblées et correctement programmées, les bornes de commande fournissent un retour, une référence et d'autres signaux d'entrées au variateur de fréquence, l'état de sortie et les conditions de défauts depuis le variateur de fréquence, des relais à l'équipement auxiliaire et une interface de communication série. Une 24 V commune est également fournie. Les bornes de commande sont programmables pour plusieurs fonctions en sélectionnant des options de paramètres via le panneau de commande local (LCP) à l'avant de l'unité ou de sources externes. La plupart des câbles de commande sont fournis par le client, sauf si une commande a été passée en usine.

Dans la première méthode, les bornes sont utilisées pour relier les circuits de bus CC de plusieurs variateurs de fréquence entre eux. Cela permet à une unité en mode régénératif de partager sa tension du bus excessive avec un autre variateur de fréquence en mode entraînement moteur. La répartition de la charge peut ainsi réduire la nécessité de résistances de freinage dynamique externes, tout en économisant de l'énergie. En théorie, le nombre d'unités pouvant être raccordées de cette façon est infini. Elles doivent toutefois toutes présenter la même tension nominale. En outre, selon la taille et le nombre d'unités, il peut s'avérer nécessaire d'installer des bobines de réactance CC et des fusibles CC dans les connexions du circuit intermédiaire et des bobines de réactance CA sur le secteur. Une telle configuration requiert des considérations spécifiques et ne doit pas être essayée sans consultation préalable de Danfoss Application Engineering.

Dans la seconde méthode, le variateur de fréquence est alimenté exclusivement par une source CC. Cette solution est un peu plus compliquée. D'abord, une source CC est nécessaire. Ensuite, un moyen d'abaisser la tension dans le bus CC à la mise sous tension doit aussi être prévu. Enfin, une source de tension secteur est indispensable pour alimenter les ventilateurs de l'unité. Là encore, une telle configuration ne doit pas être mise en place sans consultation préalable de Danfoss Application Engineering.

<span id="page-19"></span>

## 3.5 Schéma de câblage

![](_img/p0019-04.png){width=599px}

**Illustration 3.2 Schéma de câblage de base**

A = analogique, D = digitale

*La borne 37 (en option) est utilisée pour l'Absence sûre du couple. Pour les instructions d'installation de l'Absence sûre du couple, se reporter au Manuel d'utilisation de l'Absence sûre du couple des variateurs de fréquence Danfoss VLT<sup>®</sup> . La borne 37 n'est pas incluse dans le FC 301 (sauf type de protection A1). Le relais 2 et la borne 29 n'ont aucune fonction sur le FC 301. **Ne pas connecter le blindage.

<span id="page-20"></span>

![](_img/p0020-01.png){width=58px}

![](_img/p0020-02.png){width=649px}

*Illustration 3.3 Raccordement-électrique conforme CEM*

Pour plus d'informations sur la CEM, voir le chapitre 4.1.15 Conformité CEM.

<span id="page-21"></span>

**AVIS!**

#### INTERFÉRENCES CEM

**Utiliser des câbles blindés pour le câblage de commande et du moteur, et des câbles séparés pour le câblage de commande, d'alimentation et du moteur. Toute mauvaise isolation des câblages de l'alimentation, du moteur et de commande risque de provoquer une baisse de la performance ou un comportement inattendu. Au moins 200 mm (7,9 po) d'espace entre les câbles d'alimentation, du moteur et de commande sont nécessaires.**

## 3.6 Contrôles

### 3.6.1 Principe de contrôle

Un variateur de fréquence redresse la tension CA du secteur en tension CC, laquelle est ensuite convertie en courant CA avec une amplitude et une fréquence variables.

La tension/le courant et la fréquence variables qui alimentent le moteur offrent des possibilités de régulation de vitesse variable pour les moteurs standard triphasés et les moteurs à aimant permanent.

Le variateur de fréquence peut contrôler la vitesse ou le couple sur l'arbre moteur. Le réglage du par. 1-00 Mode Config. détermine le type de contrôle.

#### Commande de couple

La fonction de commande de couple est utilisée dans les applications où le couple sur l'arbre de sortie du moteur contrôle l'application, pour contrôler la tension par exemple. La commande de couple est sélectionnée au par. 1-00 Mode Config., soit en boucle ouverte VVC<sup>plus</sup> [4] Boucl.ouverte couple ou en boucle fermée contrôle de flux avec [2] Retour de vitesse du moteur. Le réglage du couple s'effectue en ajustant une référence analogique, digitale ou contrôlée par bus. Le facteur de limite de vitesse max. est défini au par. 4-21 Source facteur vitesse limite. En cas d'utilisation de la commande de couple, il est recommandé de réaliser une procédure d'AMA complète car les données correctes du moteur sont cruciales pour une performance optimale.

- La boucle fermée en mode flux avec le retour codeur offre de meilleures performances dans les quatre quadrants et à toutes les vitesses du moteur.

- Boucle ouverte en mode VVC<sup>plus</sup> . Cette fonction est utilisée dans des applications mécaniques robustes mais la précision est limitée. La fonction de couple en boucle ouverte fonctionne dans une seule direction de vitesse. Le couple est calculé sur la base de la mesure de courant interne du variateur de fréquence.

#### Référence vitesse/couple

#### Commande de vitesse

Il en existe deux types :

- Contrôle en boucle ouverte qui ne nécessite pas de signal de retour du moteur (sans capteur).

La référence pour ces contrôles peut être soit une référence unique soit la somme de plusieurs références, y compris celles mises à l'échelle de manière relative. L'utilisation des références est détaillée dans le chapitre chapitre 3.7 Utilisation des références.

- Le régulateur PID en boucle fermée nécessite un signal de retour de vitesse vers une entrée. Une commande de la vitesse en boucle fermée correctement optimisée est plus précise qu'une commande en boucle ouverte.

Sélectionne l'entrée à utiliser comme signal de retour du PID de vitesse au par. 7-00 PID vit.source ret.

<span id="page-22"></span>

### 3.6.2 FC 301 vs. FC 302 Principe de fonctionnement

Le FC 301 est un variateur de fréquence à usage général destiné aux applications à vitesse variable. Son principe de fonctionnement repose sur la commande vectorielle de tension (VVC<sup>plus</sup> ). Le FC 301 peut gérer des moteurs asynchrones et PM.

Le principe de détection du courant dans le FC 301 repose sur la mesure du courant dans le circuit intermédiaire ou la phase moteur. La protection contre tout défaut de mise à la terre côté moteur est résolue par un circuit de désaturation dans les IGBT raccordés à la carte de commande.

Le comportement relatif aux courts-circuits sur le FC 301 dépend du transformateur de courant dans le circuit intermédiaire positif et de la protection de désaturation avec signal de retour des trois IGBT inférieurs et du frein.

![](_img/p0022-07.png){width=570px}

**Illustration 3.4 Principe de fonctionnement FC 301**

Le FC 302 est un variateur de fréquence haute performance destiné aux applications exigeantes. Le variateur de fréquence peut gérer divers types de principes de fonctionnement de moteur, tels que le mode spécial U/f, VVC<sup>plus</sup> ou le vecteur de flux. Le

FC 302 peut prendre en charge des moteurs synchrones à aimant permanent (servomoteurs sans balais) ainsi que des moteurs asynchrones normaux à cage.

Le comportement relatif aux courts-circuits sur le FC 302 dépend des trois transformateurs de courant dans les phases moteur et de la protection de désaturation avec signal de retour du frein.

![](_img/p0022-12.png){width=562px}

**Illustration 3.5 Principe de fonctionnement FC 302**

<span id="page-23"></span>

### 3.6.3 Structure de contrôle dans VVC<sup>plus</sup>

![](_img/p0023-04.png){width=643px}

**Illustration 3.6 Structure de contrôle dans les configurations en boucles ouverte et fermée VVC**<sup>**plus**</sup>

Consulter les Paramètres actifs/inactifs dans les modes de contrôle des différents onduleurs du Guide de programmation pour obtenir un aperçu de la configuration de contrôle disponible, selon le choix d'un moteur CA ou d'un moteur PM non saillant. Dans la configuration présentée sur l'Illustration 3.6, le par. 1-01 Principe Contrôle Moteur est réglé sur [1] VVCplus et le par. 1-00 Mode Config. sur [0] Boucle ouverte vit. La référence résultant du système de gestion des références est reçue et soumise à la limite de rampe et de vitesse avant d'être transmise au contrôle du moteur. La sortie du contrôle du moteur est alors limitée par la limite maximum de fréquence.

Si le par. 1-00 Mode Config. est réglé sur [1] Boucle fermée vit., la référence résultante passe de la limite de rampe et de vitesse à un régulateur PID de vitesse. Les paramètres du régulateur PID de vitesse se trouvent dans le groupe de paramètres 7-0* PID vit.régul. La référence résultant du régulateur PID de vitesse est transmise au contrôle du moteur soumis à la limite de fréquence.

Sélectionner [3] Process au par. 1-00 Mode Config. afin d'utiliser le régulateur PID de process pour le contrôle en boucle fermée, de la vitesse ou de la pression par exemple, dans l'application contrôlée. Les paramètres du process PID se trouvent dans les groupes de paramètres 7-2* PIDproc/ctrl retour et7-3* PID proc./Régul.

<span id="page-24"></span>

### 3.6.4 Structure de contrôle flux sans capteur (FC 302 seulement)

![](_img/p0024-04.png){width=643px}

**Illustration 3.7 Structure de contrôle dans les configurations boucles ouverte et fermée flux sans capteur**

Consulter les Paramètres actifs/inactifs dans les modes de contrôle des différents onduleurs du Guide de programmation pour obtenir un aperçu de la configuration de contrôle disponible, selon le choix d'un moteur CA ou d'un moteur PM non saillant. Dans la configuration illustrée, le par. 1-01 Principe Contrôle Moteur est réglé sur [2] Flux ss capteur et le par. 1-00 Mode Config. sur [0] Boucle ouverte vit. La référence résultant du système de gestion des références est soumise aux limites de rampe et de vitesse telles que déterminées par les réglages des paramètres indiqués.

Un signal de retour de la vitesse estimée est généré à destination du PID de vitesse afin de contrôler la fréquence de sortie. Le PID de vitesse doit être défini avec ses paramètres P, I et D (groupe de paramètres 7-0* Régulateur PID de vitesse).

Sélectionner [3] Process au par. 1-00 Mode Config. afin d'utiliser le régulateur PID de process pour le contrôle en boucle fermée, de la vitesse ou de la pression par exemple, dans l'application contrôlée. Les paramètres du process PID se trouvent dans les groupes de paramètres 7-2* PIDproc/ et7-3* PID proc./Régul.

<span id="page-25"></span>

### 3.6.5 Structure de contrôle en flux avec signal de retour du moteur (FC 302 seulement)

![](_img/p0025-04.png){width=643px}

**Illustration 3.8 Structure de contrôle dans la configuration Flux avec signal de retour du moteur (uniquement disponible dans le FC 302) :**

Consulter les Paramètres actifs/inactifs dans les modes de contrôle des différents onduleurs du Guide de programmation pour obtenir un aperçu de la configuration de contrôle disponible, selon le choix d'un moteur CA ou d'un moteur PM non saillant. Dans la configuration illustrée, le par. 1-01 Principe Contrôle Moteur est réglé sur [3] Flux retour moteur et le par. 1-00 Mode Config. sur [1] Boucle fermée vit.

Dans cette configuration, le contrôle du moteur repose sur un signal de retour d'un codeur ou un résolveur monté directement sur le moteur (défini au par. 1-02 Source codeur arbre moteur).

Sélectionner [1] Boucle fermée vit. au par. 1-00 Mode Config. afin d'utiliser la référence résultante comme entrée du régulateur PID de vitesse. Les paramètres du régulateur PID de vitesse se trouvent dans le groupe de paramètres 7-0* Régulateur PID de vitesse.

Sélectionner [2] Couple au par. 1-00 Mode Config. pour utiliser la référence résultante directement comme une référence de couple. La commande de couple peut être sélectionnée uniquement dans la configuration Flux avec signal de retour du moteur (1-01 Principe Contrôle Moteur). Lorsque ce mode est sélectionné, l'unité de référence est le Nm. Il ne nécessite aucun retour concernant le couple réel puisque celui-ci est calculé sur la base de la mesure de courant du variateur de fréquence.

Sélectionner [3] Process au par. 1-00 Mode Config. afin d'utiliser le régulateur PID de process pour le contrôle en boucle fermée, de la vitesse ou d'une variable de process par exemple, dans l'application contrôlée.

<span id="page-26"></span>

### 3.6.6 PID

#### 3.6.6.1 Régulateur PID de vitesse

Le régulateur PID maintient une vitesse de moteur constante indépendamment des variations de charge sur le moteur.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>1-00 Mode Config.</strong></th><th colspan="4"><strong>1-01 Principe Contrôle Moteur</strong></th></tr>
<tr><td><strong>U/f</strong></td><td><strong>Contrôle vectoriel avancéVVC<sup>plus</sup></strong></td><td><strong>Flux ss capteur</strong></td><td><strong>Flux retour moteur</strong></td></tr>
<tr><td>[0] Boucle ouverte vit.</td><td>ACTIF</td><td>ACTIF</td><td>ACTIF</td><td>N.A.</td></tr>
<tr><td>[1] Boucle fermée vit.</td><td>N.A.</td><td>Inactif</td><td>N.A.</td><td>ACTIF</td></tr>
<tr><td>[2] Couple</td><td>N.A.</td><td>N.A.</td><td>N.A.</td><td>Inactif</td></tr>
<tr><td>[3] Process</td><td>Inactif</td><td>Inactif</td><td>Inactif</td><td>N.A.</td></tr>
<tr><td>[4] Boucl.ouverte couple</td><td>N.A.</td><td>Inactif</td><td>N.A.</td><td>N.A.</td></tr>
<tr><td>[5] Modulation (Wobble)</td><td>Inactif</td><td>Inactif</td><td>Inactif</td><td>Inactif</td></tr>
<tr><td>[6] Bobin. enroul. surface</td><td>Inactif</td><td>Inactif</td><td>Inactif</td><td>N.A.</td></tr>
<tr><td>[7] Boucl.ouv. vit. PID ét.</td><td>Inactif</td><td>Inactif</td><td>Inactif</td><td>N.A.</td></tr>
<tr><td>[8] Boucl.ferm.vit.PID ét.</td><td>N.A.</td><td>Inactif</td><td>N.A.</td><td>Inactif</td></tr>
</table>
</div>

**Tableau 3.1 Configurations de contrôle avec commande de vitesse active**

« N.A. » signifie que le mode spécifique n'est absolument pas disponible. « Inactif » signifie que le mode spécifique est disponible, mais que la commande de vitesse n'est pas active dans ce mode.

**AVIS!**

**Le régulateur PID de vitesse fonctionne avec la valeur de paramètre par défaut, mais le réglage précis des paramètres est fortement recommandé afin d'optimiser les performances de commande du moteur. Il est tout particulièrement recommandé de régler correctement les deux principes de contrôle du moteur de flux si l'on souhaite obtenir un rendement optimal.**

Tableau 3.2 résume les caractéristiques éventuellement configurables pour le contrôle de la vitesse. Voir le Guide de programmation du VLT<sup>®</sup> AutomationDrive FC 301/FC 302 pour plus de précisions sur la programmation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Description de la fonction</strong></th></tr>
<tr><td>7-00 PID vit.source ret.</td><td>Sélectionner l'entrée qui fournit le signal de retour au régulateur PID de vitesse.</td></tr>
<tr><td>7-02 PID vit.gain P</td><td>Plus la valeur est élevée, plus le contrôle est rapide. Cependant, une valeur trop élevée peut entraîner des oscillations.</td></tr>
<tr><td>7-03 PID vit.tps intég.</td><td>Élimine l'erreur de vitesse en état stable. Une valeur faible entraîne une réaction rapide. Cependant, une valeur trop faible peut entraîner des oscillations.</td></tr>
<tr><td>7-04 PID vit.tps diff.</td><td>Fournit un gain proportionnel à la vitesse de modification du signal de retour. Le réglage de ce paramètre sur 0 désactive le différenciateur.</td></tr>
<tr><td>7-05 PID vit.limit gain D</td><td>Dans le cas d'une application, pour laquelle la référence ou le retour change très vite, d'où un changement rapide de l'erreur, le différenciateur peut rapidement devenir trop dominant. Cela provient du fait qu'il réagit aux changements au niveau de l'écart. Plus l'écart change rapidement, plus le gain différentiel est important. Il est donc possible de limiter le gain différentiel de manière à pouvoir régler un temps de dérivée raisonnable en cas de modifications lentes et un gain raisonna-blement rapide en cas de modifications rapides.</td></tr>
</table>
</div>

<span id="page-27"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th colspan="3"><strong>Description de la fonction</strong></th></tr>
<tr><td rowspan="6">7-06 PID vit.tps filtre</td><td colspan="3">Un filtre passe-bas atténue les oscillations du signal de retour et améliore la stabilité de l'état. Un temps de filtre trop important risque cependant de détériorer la performance dynamique du régulateur PID de vitesse.<br>Réglages pratiques du paramètre 7-06 pris selon le nombre d'impulsions par tour depuis le codeur (PPR) :</td></tr>
<tr><td><strong>Codeur PPR</strong></td><td><strong>7-06 PID vit.tps filtre</strong></td><td rowspan="5"></td></tr>
<tr><td>512</td><td>10 ms</td></tr>
<tr><td>1024</td><td>5 ms</td></tr>
<tr><td>2048</td><td>2 ms</td></tr>
<tr><td>4096</td><td>1 ms</td></tr>
<tr><td>7-07 Rapport démultiplic. ret.PID vit.</td><td colspan="3">Le variateur de fréquence multiplie le retour vitesse par ce rapport.</td></tr>
<tr><td>7-08 Facteur d'anticipation PID vitesse</td><td colspan="3">Le signal de référence contourne le contrôleur de vitesse de la valeur spécifiée. Cette fonction augmente la performance dynamique de la boucle de contrôle de la vitesse.</td></tr>
<tr><td>7-09 Speed PID Error Correction w/ Ramp</td><td colspan="3">L'erreur de vitesse entre la rampe et la vitesse réelle est comparée au réglage de ce paramètre. Si elle dépasse la valeur de ce paramètre, elle est corrigée via la rampe de manière contrôlée.</td></tr>
</table>
</div>

**Tableau 3.2 Paramètres pertinents en matière de contrôle de vitesse**

**Programmer dans l'ordre indiqué (voir le détail des réglages dans le Guide de programmation).** Le Tableau 3.3 suppose que tous les autres paramètres et commutateurs conservent leur réglage par défaut.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td colspan="3">1) Veiller à ce que le moteur fonctionne correctement. Procéder comme suit :</td></tr>
<tr><td>Régler les paramètres du moteur conformément aux données de la plaque signalétique</td><td>1-2*</td><td>Tel que spécifié par la plaque signalétique du moteur</td></tr>
<tr><td>Exécuter une adaptation automatique du moteur</td><td>1-29 Adaptation auto. au moteur (AMA)</td><td>[1] Exécuter un AMA complet</td></tr>
<tr><td colspan="3">2) Vérifier que le moteur fonctionne et que le codeur est correctement raccordé. Procéder comme suit :</td></tr>
<tr><td>Appuyer sur la touche [Hand On] du LCP. Vérifier que le moteur fonctionne et noter son sens de rotation (qui sera donc le « sens positif »).</td><td></td><td>Définir une référence positive.</td></tr>
<tr><td>Aller au par. 16-20 Angle moteur. Faire doucement tourner le moteur dans le sens positif. La rotation doit être aussi lente que possible (seulement quelques tours par minute) de manière à pouvoir déterminer si la valeur au par. 16-20 Angle moteur augmente ou diminue.</td><td>16-20 Angle moteur</td><td>N.A. (paramètre en lecture seule) Remarque : une valeur croissante repart à 0 lorsqu'elle atteint 65535.</td></tr>
<tr><td>Si le par. 16-20 Angle moteur décroît, modifier le sens de rotation du codeur au par. 5-71 Sens cod.born.32 33.</td><td>5-71 Sens cod.born.32 33</td><td>[1] Sens antihoraire (si le par. 16-20 Angle moteur décroît)</td></tr>
<tr><td colspan="3">3) Veiller à ce que les limites du variateur soient réglées sur des valeurs sûres.</td></tr>
<tr><td>Définir des limites acceptables pour les références.</td><td>3-02 Référence minimale<br>3-03 Réf. max.</td><td>0 tr/min (par défaut)<br>1 500 tr/min (défaut)</td></tr>
<tr><td>Vérifier que les réglages des rampes correspondent aux capacités du variateur et aux spécifications de fonction-nement autorisées de l’application.</td><td>3-41 Temps d'accél. rampe 1 3-42 Temps décél. rampe 1</td><td>réglage par défaut<br>réglage par défaut</td></tr>
</table>
</div>

<span id="page-28"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fonction</strong></th><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>Définir des limites acceptables pour la vitesse et la fréquence du moteur.</td><td>4-11 Vit. mot., limite infér. [tr/min]<br>4-13 Vit.mot., limite supér. [tr/min]<br>4-19 Frq.sort.lim.ht e</td><td>0 tr/min (par défaut)<br>1 500 tr/min (par défaut)<br>60 Hz (valeur par défaut 132 Hz)</td></tr>
<tr><td colspan="3">4) Configurer la commande de vitesse et sélectionner le principe de contrôle du moteur</td></tr>
<tr><td>Activation de la commande de vitesse</td><td>1-00 Mode Config.</td><td>[1] Boucle fermée vit.</td></tr>
<tr><td>Sélection du principe de contrôle du moteur</td><td>1-01 Principe Contrôle Moteur</td><td>[3] Flux retour moteur</td></tr>
<tr><td colspan="3">5) Configurer la référence et la mettre à l’échelle par rapport à la commande de vitesse</td></tr>
<tr><td>Définir l'entrée ANA 53 comme source de référence</td><td>3-15 Ress.? Réf. 1</td><td>Inutile (par défaut)</td></tr>
<tr><td>Régler l'entrée ANA 53 0 tr/min (0 V) sur 1 500 tr/min (10 V)</td><td>6-1*</td><td>Inutile (par défaut)</td></tr>
<tr><td colspan="3">6) Configurer le signal du codeur 24 V HTL comme signal de retour pour le contrôle du moteur et de la vitesse</td></tr>
<tr><td>Définir les entrées digitales 32 et 33 comme entrées du codeur HTL</td><td>5-14 E.digit.born.32 5-15 E.digit.born.33</td><td>[0] Inactif (par défaut)</td></tr>
<tr><td>Choisir la borne 32/33 comme signal de retour du moteur</td><td>1-02 Source codeur arbre moteur</td><td>Inutile (par défaut)</td></tr>
<tr><td>Choisir la borne 32/33 comme signal de retour du PID de vitesse</td><td>7-00 PID vit.source ret.</td><td>Inutile (par défaut)</td></tr>
<tr><td colspan="3">7) Régler les paramètres du régulateur PID de vitesse</td></tr>
<tr><td>Consulter si nécessaire les consignes de réglage ou procéder au réglage manuel</td><td>7-0*</td><td>Voir les consignes</td></tr>
<tr><td colspan="3">8) Enregistrer pour terminer</td></tr>
<tr><td>Enregistrer le réglage des paramètres sur le LCP afin de les conserver</td><td>0-50 Copie LCP</td><td>[1] Lect.par.LCP</td></tr>
</table>
</div>

**Tableau 3.3 Ordre de programmation**

#### 3.6.6.2 Réglage du régulateur PID de vitesse

Les consignes de réglage suivantes sont pertinentes lorsque l'on utilise l'un des principes de contrôle du moteur avec flux dans les applications où la charge est principalement inerte (faible quantité de frottement).

La valeur du 30-83 PID vit.gain P dépend de l'inertie combinée du moteur et de la charge ; la largeur de bande sélectionnée peut être calculée à l'aide de la formule suivante :

![](_img/p0028-07.png){width=314px}

**AVIS!**

**Le par. 1-20 Puissance moteur [kW] correspond à la puissance du moteur exprimée en [kW] (c.-à-d. saisir 4 kW au lieu de 4 000 W dans la formule).**

20 rad/s est une valeur pratique pour la largeur de bande. Vérifier le résultat du calcul du 7-02 PID vit.gain P par rapport à la formule suivante (inutile si l'on utilise un signal de retour haute résolution tel que SinCos) :

![](_img/p0028-11.png){width=258px}

Ondulation de couple max. %

5 ms est la valeur de départ recommandée pour le 7-06 PID vit.tps filtre (une résolution de codeur plus faible nécessite une valeur de filtre plus élevée). Une ondulation de couple max. de 3 % est généralement acceptable. Pour les codeurs incrémentaux, la résolution se trouve soit au par. 5-70 Pts/tr cod.born.32 33 (24 V HTL sur variateur de fréquence standard), soit au par. 17-11 Résolution (PPR) (5 V TTL sur option d'encodeur MCB 102).

<span id="page-29"></span>

Généralement, la limite pratique maximale du par. 7-02 PID vit.gain P est déterminée par la résolution du codeur et le temps de filtre du signal de retour, mais d'autres facteurs de l'application peuvent restreindre le par. 7-02 PID vit.gain P à une valeur plus faible.

Pour atténuer le dépassement, le par. 7-03 PID vit.tps intég. peut être réglé sur 2,5 s environ (varie selon l'application).

Le par. 7-04 PID vit.tps diff. doit être réglé sur 0 jusqu'à ce que tout le reste soit réglé. Le cas échéant, pour terminer le réglage, augmenter cette valeur par petits incréments.

#### 3.6.6.3 Régulateur PID de process

Utiliser le régulateur PID de process pour contrôler les paramètres de l'application mesurés par un capteur (c.-à-d. pression, température, débit) et affectés par le moteur raccordé par l'intermédiaire d'une pompe, d'un ventilateur ou un autre dispositif.

Le Tableau 3.4 répertorie les configurations où le contrôle de process est possible. Lorsqu'un principe de contrôle du moteur à vecteur de flux est utilisé, veiller également à régler les paramètres du régulateur PID de vitesse. Se reporter au chapitre 3.6 Contrôles pour l'activation de la commande de vitesse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>1-00 Mode Config.</strong></th><th colspan="4"><strong>1-01 Principe Contrôle Moteur</strong></th></tr>
<tr><td><strong>U/f</strong></td><td><strong>Contrôle vectoriel avancéVVC<sup>plus</sup></strong></td><td><strong>Flux ss capteur</strong></td><td><strong>Flux retour moteur</strong></td></tr>
<tr><td>[3] Process</td><td>Inactif</td><td>Process</td><td>Process &amp; vitesse</td><td>Process &amp; vitesse</td></tr>
</table>
</div>

**Tableau 3.4 Configurations de contrôle avec contrôle de process**

**AVIS!**

**Le régulateur PID de process fonctionne avec la valeur de paramètre par défaut mais le réglage précis des paramètres est fortement recommandé afin d'optimiser le rendement du contrôle de l'application. Les deux principes de contrôle du moteur avec flux dépendent largement, pour pouvoir atteindre leur rendement optimal, du réglage approprié du régulateur PID de vitesse (avant même le réglage du régulateur PID de process).**

![](_img/p0029-12.png){width=643px}

**Illustration 3.9 Diagramme du régulateur PID de process**

<span id="page-30"></span>

Le Tableau 3.5 résume les caractéristiques qui peuvent être configurées pour le contrôle de process.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Description de la fonction</strong></th></tr>
<tr><td>7-20 PID proc./1 retour</td><td>Sélectionner la source (c.-à-d. entrée analogique ou impulsions) qui fournit le signal de retour au régulateur PID de process.</td></tr>
<tr><td>7-22 PID proc./2 retours</td><td>En option : déterminer si le régulateur PID de process doit obtenir un signal de retour supplémentaire (et en spécifier la source). Si une source de retour supplé-mentaire est sélectionnée, les deux signaux de retour sont ajoutés avant d'être utilisés dans le régulateur PID de process.</td></tr>
<tr><td>7-30 PID proc./Norm.Inv.</td><td>Sous [0] Normal, le contrôle de process répond par une augmentation de la vitesse du moteur si le signal de retour passe en dessous de la référence. Dans la même situation, mais sous [1] Inverse, le contrôle de process répond par une vitesse décroissante.</td></tr>
<tr><td>7-31 PID proc./Anti satur.</td><td>La fonction anti-saturation implique l'initialisation de l'intégrateur à une fréquence correspondant à la fréquence de sortie actuelle lorsqu'une limite de fréquence ou de couple est atteinte. Cela empêche l'intégration d'un écart qui ne peut, en aucun cas, être compensé par un changement de vitesse. Pour désactiver cette fonction, sélectionner [0] Inactif.</td></tr>
<tr><td>7-32 PID proc./Fréq.dém.</td><td>Dans certaines applications, un temps très long s'écoule avant d'atteindre la vitesse/point de consigne requis. Dans ces applications, régler la vitesse fixe du moteur sur le variateur de fréquence avant d'activer le régulateur de process peut présenter un avantage. Pour cela, régler une valeur de démarrage du process PID (vitesse) au par. 7-32 PID proc./Fréq.dém.</td></tr>
<tr><td>7-33 PID proc./Gain P</td><td>Plus la valeur est élevée, plus le contrôle est rapide. Cependant, une valeur trop élevée peut entraîner des oscillations.</td></tr>
<tr><td>7-34 PID proc./Tps intégral.</td><td>Élimine l'erreur de vitesse en état stable. Une valeur faible entraîne une réaction rapide. Cependant, une valeur trop faible peut entraîner des oscillations.</td></tr>
<tr><td>7-35 PID proc./Tps diff.</td><td>Fournit un gain proportionnel à la vitesse de modification du signal de retour. Le réglage de ce paramètre sur 0 désactive le différenciateur.</td></tr>
<tr><td>7-36 PID proc./ Limit.gain D.</td><td>Dans le cas d'une application, pour laquelle la référence ou le retour change très vite, d'où un changement rapide de l'erreur, le différenciateur peut rapidement devenir trop dominant. Cela provient du fait qu'il réagit aux changements au niveau de l'écart. Plus l'écart change rapidement, plus le gain différentiel est important. Il est donc possible de limiter le gain différentiel de manière à pouvoir régler un temps de dérivée raisonnable en cas de modifications lentes.</td></tr>
<tr><td>7-38 Facteur d'anticipation PID process</td><td>Pour les applications dans lesquelles il existe une corrélation acceptable (et quasiment linéaire) entre la référence de process et la vitesse du moteur nécessaire à l'obtention de cette référence, le facteur d'anticipation peut servir à obtenir une meilleure performance dynamique du régulateur PID de process.</td></tr>
<tr><td>5-54 Tps filtre pulses/29 (borne impulsions 29), 5-59 Tps filtre pulses/33 (borne impulsions 33), 6-16 Const.tps.fil.born.53 (borne analogique 53), 6-26 Const.tps.fil.born.54 (borne analogique 54) 6-36 Constante tps filtre borne X30/11<br>6-46 Constante tps filtre borne X30/12<br>35-46 Term. X48/2 Filter Time Constant</td><td>En cas d'oscillation du signal de retour de courant/tension, il est possible d'amortir ces oscillations au moyen d'un filtre de retour. Cette constante de temps est l'expression de la limite de vitesse des ondulations présentes sur le signal de retour. Exemple : si le filtre passe-bas a été réglé sur 0,1 s, la limite de vitesse est de 10 rad/s (réciproque de 0,1 s), ce qui correspond à (10/(2 x π)) = 1,6 Hz. Cela signifie que tous les courants/tensions déviant de plus de 1,6 oscillations par seconde sont atténués par le filtre. La commande ne porte que sur un signal de retour dont la fréquence (vitesse) varie de moins de 1,6 Hz.<br>Le filtre passe-bas améliore la stabilité de l'état mais la sélection d'un temps de filtre trop important détériore la performance dynamique du régulateur PID de process.</td></tr>
</table>
</div>

**Tableau 3.5 Paramètres pertinents du contrôle de process**

<span id="page-31"></span>

#### 3.6.6.4 Régulateur PID avancé

Consulter le Guide de Programmation des VLT<sup>®</sup> AutomationDrive FC 301/FC 302 pour les paramètres du régulateur PID avancé

### 3.6.7 Contrôle de courant interne en mode VVC<sup>plus</sup>

Lorsque le couple/courant moteur dépasse les limites de couple définies aux par. 4-16 Mode moteur limite couple, 4-17 Mode générateur limite couple et 4-18 Limite courant, le contrôle de limite de courant intégral est activé. Si le variateur de fréquence est en limite de courant en mode moteur ou en mode régénérateur, il tente de descendre le plus rapidement possible en dessous des limites de couple réglées sans perdre le contrôle du moteur.

## Référence active et mode de configuration

La référence active peut correspondre à la référence locale ou distante.

Au par. 3-13 Type référence, la référence locale peut être sélectionnée en permanence en sélectionnant [2] Local. Pour sélectionner en permanence la référence distante, régler sur [1] A distance. En réglant sur [0] Mode hand/auto (par défaut), l'emplacement de la référence dépend du mode activé (mode Hand ou mode Auto).

![](_img/p0031-10.png){width=124px}

**Illustration 3.11 Référence active**

### 3.6.8 Contrôle local (Hand On) et distant (Auto On)

Le variateur de fréquence peut être actionné manuellement via le panneau de commande locale (LCP) ou à distance via les entrées analogiques et digitales et le bus série. Si l'autorisation est donnée aux par. 0-40 Touche [Hand on] sur LCP, 0-41 Touche [Off] sur LCP, 0-42 Touche [Auto on] sur LCP et 0-43 Touche [Reset] sur LCP, il est possible de démarrer et d'arrêter le variateur de fréquence via le LCP à l'aide des touches [Hand On] et [Off]. Les alarmes peuvent être réinitialisées via la touche [Reset]. Après avoir appuyé sur la touche [Hand On], le variateur de fréquence passe en mode Hand (manuel) et suit (par défaut) la référence locale définie à l'aide des touches fléchées du LCP.

Après avoir appuyé sur la touche [Auto On], le variateur de fréquence passe en mode Auto et suit (par défaut) la référence distante. Dans ce mode, il est possible de contrôler le variateur via les entrées digitales et diverses interfaces série (RS-485, USB ou un bus de terrain en option). Consulter les informations complémentaires concernant le démarrage, l'arrêt, les rampes variables et les configurations de paramètres, etc. dans le groupe de paramètres 5-1* Entrées digitales ou 8-5* Communication série.

![](_img/p0031-15.png){width=285px}

![](_img/p0031-16.png){width=8px}

![](_img/p0031-17.png){width=140px}

**Illustration 3.12 Mode Config.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Touches [Hand On] [Auto on]</strong></th><th><strong>3-13 Type référence</strong></th><th><strong>Référence active</strong></th></tr>
<tr><td>Hand</td><td>Mode hand/auto</td><td>Local</td></tr>
<tr><td>Hand ⇒ Off</td><td>Mode hand/auto</td><td>Local</td></tr>
<tr><td>Auto</td><td>Mode hand/auto</td><td>A distance</td></tr>
<tr><td>Auto ⇒ Off</td><td>Mode hand/auto</td><td>A distance</td></tr>
<tr><td>Toutes les touches</td><td>Local</td><td>Local</td></tr>
<tr><td>Toutes les touches</td><td>A distance</td><td>A distance</td></tr>
</table>
</div>

**Tableau 3.6 Conditions d'activation des références locales/distantes**

**Illustration 3.10 Touches d'exploitation**

<span id="page-32"></span>

Le par. 1-00 Mode Config. détermine le type de principe de fonctionnement de l'application (à savoir le contrôle de vitesse, le couple ou le process) utilisé lorsque la référence distante est active. Le par. 1-05 Configuration mode Local détermine le type de principe de fonctionnement de l'application utilisé lorsque la référence locale est active. L'une d'elles est toujours active, mais les deux ne peuvent pas l'être en même temps.

## 3.7 Utilisation des références

### 3.7.1 Références

## Référence analogique

Signal analogique appliqué à l'entrée 53 ou 54. Le signal peut être une tension 0-10 V (FC 301 et FC 302) ou -10 à +10 V (FC 302). Signal de courant 0-20 mA ou 4-20 mA.

## Référence binaire

Signal appliqué au port de communication série (RS-485 bornes 68-69).

## Référence prédéfinie

Référence prédéfinie pouvant être réglée entre -100 % et +100 % de la plage de référence. Huit références prédéfinies peuvent être sélectionnées par l'intermédiaire des bornes digitales.

## Référence d'impulsions

Référence d'impulsions appliquée à la borne 29 ou 33, sélectionnée au par.5-13 E.digit.born.29 ou 5-15 E.digit.born. 33 [32] Entrée impulsions. La mise à l'échelle est effectuée via le groupe de paramètres 5-5* Entrée impulsions.

## RefMAX

Détermine la relation entre l'entrée de référence à 100 % de la valeur de l'échelle complète (généralement 10 V, 20 mA) et la référence résultante. Valeur de référence maximum définie au par. 3-03 Réf. max.

## RefMIN

Détermine la relation entre l'entrée de référence à la valeur 0 % (généralement 0 V, 0 mA, 4 mA) et la référence résultante. Valeur de référence minimum définie au par. 3-02 Référence minimale.

## Référence locale

La référence locale est active lorsque le variateur de fréquence fonctionne avec la touche [Hand On] activée. Ajuster la référence avec les touches de navigation [▲]/[▼] et [◄]/[►].

<span id="page-33"></span>

## Référence distante

Le système de gestion des références permettant de calculer la référence distante est présenté sur l'Illustration 3.13.

![](_img/p0033-05.png){width=643px}

**Illustration 3.13 Référence distante**

<span id="page-34"></span>

**La référence distante est calculée à chaque intervalle de balayage et comporte initialement deux types d'entrée de référence :**

1. X (référence réelle) : addition (voir 3-04 Fonction référence) de quatre références maximum sélectionnées en externe, comprenant toute combinaison (déterminée par le réglage des 3-15 Ress.? Réf. 1, 3-16 Ress.? Réf. 2 et 3-17 Ress.? Réf. 3) d'une référence prédéfinie fixe (3-10 Réf.prédéfinie), de références analogiques variables, de références d'impulsions digitales variables et de références de bus série variables, et ce quel que soit le variateur de fréquence contrôlé ([Hz], [tr/min], [Nm], etc.).

2. Y (référence relative) : addition d'une référence prédéfinie fixe (3-14 Réf.prédéf.relative) et d'une référence analogique variable (3-18 Echelle réf.relative) en [%].

Les deux types d'entrée de référence sont associés dans le calcul suivant : Référence distante = X + X * Y / 100 %. Si la référence relative n'est pas utilisée, le par. 3-18 Echelle réf.relative doit être réglé sur [0] Pas de fonction et le par. 3-14 Réf.prédéf.relative sur 0%. Les fonctions rattrapage/ ralentissement et gel référence peuvent toutes deux être activées par les entrées digitales sur le variateur de fréquence. Les fonctions et les paramètres sont décrits dans le Guide de programmation.

La mise à l'échelle des références analogiques est décrite dans les groupes de paramètres 6-1* Entrée ANA 1 et 6-2* Entrée ANA 2 et celle des références d'impulsions digitales est décrite dans le groupe de paramètres 5-5* Entrée impulsions.

Les limites et plages de référence sont définies dans le groupe de paramètres 3-0* Limites de réf.

### 3.7.2 Limites de référence

Les par.3-00 Plage de réf., 3-02 Référence minimale et 3-03 Réf. max. définissent ensemble la plage autorisée de la somme de toutes les références. Cette dernière est verrouillée si nécessaire. La relation entre la référence résultante (après verrouillage) et la somme de toutes les références est représentée sur l'Illustration 3.14.

![](_img/p0034-11.png){width=307px}

**Illustration 3.14 Relation entre la référence résultante et la somme de toutes les références**

![](_img/p0034-13.png){width=307px}

**Illustration 3.15 Référence résultante**

<span id="page-35"></span>

La valeur du par. 3-02 Référence minimale ne peut pas présenter une valeur inférieure à 0, à moins que le par. 1-00 Mode Config. ne soit réglé sur [3] Process. Dans ce cas, les relations entre la référence résultante (après verrouillage) et la somme de toutes les références sont telles que présentées sur l'Illustration 3.16.

![](_img/p0035-04.png){width=307px}

**Illustration 3.16 Somme de toutes les références avec le par. 1-00 Mode Config. réglé sur [3] Process**

### 3.7.3 Mise à l'échelle des références prédéfinies et des références du bus

### 3.7.4 Mise à l'échelle des références et du retour analogiques et d'impulsions

Les références et le signal de retour sont mis à l'échelle à partir des entrées analogiques et d'impulsions de la même façon. La seule différence est qu'une référence au-dessus ou en dessous des « valeurs limites » minimale et maximale spécifiées (P1 et P2 sur l'Illustration 3.17) est verrouillée, contrairement à un signal de retour au-dessus ou en dessous de ces limites.

![](_img/p0035-09.png){width=213px}

**Illustration 3.17 Mise à l'échelle des références et du retour analogiques et d'impulsions**

## Les références prédéfinies sont mises à l'échelle selon les règles suivantes :

- Lorsque le par. 3-00 Plage de réf. : [0] Min - Max, la référence 0 % est égale à 0 [unité] où « unité » peut être toute unité (à savoir tr/min, m/s, bar, etc.) et la référence 100 % est égale à Max. (abs. (3-03 Réf. max.), abs. (3-02 Référence minimale)).

- Lorsque le par. 3-00 Plage de réf. : [1] -Max - +Max, la référence 0 % est égale à 0 [unité], la référence -100 % est égale à -Réf. max. et la référence 100% est égale à Réf. max.

## Les références de bus sont mises à l'échelle selon les

## règles suivantes :

- Lorsque le par. 3-00 Plage de réf. : [0] Min - Max. Pour obtenir une résolution maximum sur la référence de bus, la mise à l'échelle est la suivante : la référence 0 % est égale à Référence minimale et la référence 100 % à la Réf. max.

- Lorsque le par. 3-00 Plage de réf. : [1] -Max - +Max, la référence -100 % est égale à -Réf. max. et la référence 100% à Réf. max.

![](_img/p0035-18.png){width=305px}

**Illustration 3.18 Mise à l'échelle de la sortie de référence**

<span id="page-36"></span>

### 3.7.5 Zone morte autour de zéro

Dans certains cas, la référence (dans de rares cas, le signal de retour aussi) doit présenter une zone morte autour de zéro (c'est-à-dire qu'il faut veiller à ce que la machine soit arrêtée lorsque la référence est proche de zéro).

## Pour activer la zone morte et en définir la largeur, appliquer les réglages suivants :

- La valeur de la référence minimale ou de la référence maximale doit être égale à zéro. En d'autres termes, P1 ou P2 doit être sur l'axe X sur l'Illustration 3.19.

- Et les deux points définissant le graphique de mise à l'échelle se trouvent dans le même quadrant.

Les dimensions de la zone morte sont définies par P1 ou P2, comme sur l'Illustration 3.19.

![](_img/p0036-09.png){width=305px}

![](_img/p0036-10.png){width=303px}

**Illustration 3.20 Zone morte inversée**

Ainsi, une valeur limite de référence de P1 = (0 V, 0 tr/min) ne provoque pas de zone morte. Une valeur limite de référence de p. ex. P1 = (1 V, 0 tr/min) provoque une zone morte de -1 V à +1 V dans ce cas, tant que la valeur limite P2 est placée dans le Quadrant 1 ou le Quadrant 4.

**Illustration 3.19 Zone morte**

<span id="page-37"></span>

- L'Illustration 3.21 présente comment l'entrée de référence, dont les limites sont comprises entre Min et Max, est verrouillée.

![](_img/p0037-04.png){width=643px}

**Illustration 3.21 Référence positive avec zone morte, entrée digitale pour déclencher l'inversion.**

<span id="page-38"></span>

L'Illustration 3.22 présente comment l'entrée de référence, dont les limites ne sont pas comprises entre -Max et +Max, est verrouillée par rapport aux limites d'entrée haute et basse avant l'ajout à la référence externe. L'Illustration 3.22 présente également comment la référence réelle est verrouillée sur -Max à +Max par l'algorithme de référence.

![](_img/p0038-04.png){width=643px}

**Illustration 3.22 Référence positive avec zone morte, entrée digitale pour déclencher l'inversion. Règles de verrouillage.**

<span id="page-39"></span>

![](_img/p0039-02.png){width=643px}

![](_img/p0039-03.png){width=500px}

*Illustration 3.23 Référence négative à positive avec zone morte, le signe détermine le sens, -Max à +Max.*

<span id="page-40"></span>
