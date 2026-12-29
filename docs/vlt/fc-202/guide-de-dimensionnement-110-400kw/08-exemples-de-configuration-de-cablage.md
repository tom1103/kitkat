# 8 Exemples de configuration de câblage

Les exemples de cette partie servent de référence rapide pour les applications courantes.

   - Les réglages des paramètres correspondent aux valeurs régionales par défaut sauf indication contraire (sélection au paramétre 0-03 Regional Settings).

   - Les paramètres associés aux bornes et leurs réglages sont indiqués à côté des dessins.

   - Le réglage des commutateurs des bornes analogiques A53 ou A54 est indiqué lorsque c'est nécessaire.

   - Pour STO, un cavalier peut être nécessaire entre la borne 12 et la borne 37 lorsque les valeurs de programmation d'usine par défaut sont utilisées.

- 8.1 Configurations de câblage pour l'adaptation automatique au moteur (AMA)

||||**Param**<br>|**ètres**<br>|
|---|---|---|---|---|
|FC||.10|**Fonction**|**Réglage**|
|+24 V|12|B929|Paramétre 1-29|[1] AMA|
|+24 V|13|30B|Automatic Motor|activée compl.|
|D IN|18|1|Adaptation||
|D IN|19||(AMA)||
|COM|20||Paramétre 5-12 T|[2]* Lâchage|
|D IN|27||erminal 27||
|D IN|29||Digital Input||
|D IN<br>|32<br>||* = valeur par défaut||
|D IN<br>D IN|33<br>37||**Remarques/com**<br>régler legroupe d|**mentaires :**<br>e paramètres|
|+10 V<br>A IN|50<br>53||1-2* Données mot<br>fonction de la pla|euren<br>que|
|A IN|54||signalétique du moteur.||
|COM|55||||
|A OUT|42||||
|COM|39||||

**Tableau 8.1 Configuration de câblage pour l’AMA avec borne 27 connectée**

![](_img/p0078-12.png){width=313px}

**Tableau 8.2 Configuration de câblage pour l’AMA sans borne 27 connectée**

## 8.2 Configurations de câblage pour la référence de vitesse analogique

![](_img/p0078-15.png){width=313px}

**Tableau 8.3 Configuration de câblage pour la référence de vitesse analogique (Tension)**

<span id="page-79"></span>

![](_img/p0079-03.png){width=313px}

**Tableau 8.4 Configuration de câblage pour la référence de vitesse analogique (Courant)**

## 8.3 Configurations de câblage pour marche/arrêt

![](_img/p0079-06.png){width=313px}

**Tableau 8.5 Configurations de câblage pour ordre de marche/arrêt avec Safe Torque Off**

![](_img/p0079-08.png){width=308px}

**Illustration 8.1 Démarrage/Arrêt avec Safe Torque Off**

![](_img/p0079-10.png){width=313px}

**Tableau 8.6 Configurations de câblage pour impulsion de démarrage/arrêt**

![](_img/p0079-12.png){width=302px}

**Illustration 8.2 Démarrage par impulsion/arrêt**

<span id="page-80"></span>

![](_img/p0080-03.png){width=649px}

**Tableau 8.7 Configurations de câblage pour marche/arrêt avec inversion et quatre vitesses prédéfinies**

**Tableau 8.8 Configurations de câblage pour une réinitialisation d’alarme externe**

<span id="page-81"></span>

## 8.5 Configuration de câblage pour la référence de vitesse à l'aide d'un potentiomètre manuel

![](_img/p0081-04.png){width=313px}

**Tableau 8.9 Configuration de câblage pour la référence de vitesse (à l’aide d’un potentiomètre manuel)**

## 8.6 Configuration de câblage pour l'accélération/la décélération

![](_img/p0081-07.png){width=313px}

![](_img/p0081-08.png){width=284px}

![](_img/p0081-09.png){width=8px}

**Illustration 8.3 Accélération/décélération**

## 8.7 Configurations de câblage pour le raccordement du réseau RS485

||||**Param**<br>|**ètres**<br>|
|---|---|---|---|---|
|FC||.10|**Fonction**|**Réglage**|
|+24 V<br>+24 V|12<br>13|30BB685|Paramétre 8-30<br>Protocol|FC*|
|D IN|18|1|Paramétre 8-31|1*|
|D IN|19||Address||
|COM|20||Paramétre 8-32|9600*|
|D IN|27||Baud Rate||
|D IN|29||* = valeur par défaut||
|D IN|32||||
|D IN<br>D IN|33<br>37||**Remarques/com**<br>Sélectionner le<br>l'adresse et la vi|**mentaires :**<br>protocole,<br>tesse de|
|+10 V|50||transmission dans les||
|A IN|53||paramètres.||
|A IN|54||||
|COM|55||||
|A OUT|42||||
|COM|39||||
|R1|01<br>02<br>03||||
|R2|04<br>05<br>06|RS-485|||
||61<br>68<br>69|-<br>+|||

**Tableau 8.11 Configuration de câblage pour le raccordement du réseau RS485**

**Tableau 8.10 Configuration de câblage pour l’accélération/décélération**

<span id="page-82"></span>

## 8.8 Configuration de câblage pour une thermistance moteur

**AVIS!**

**Les thermistances doivent présenter une isolation renforcée ou double pour satisfaire aux exigences d’isolation PELV.**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th colspan="2"><strong>Paramètres</strong></th></tr>
<tr><td rowspan="5">VLT<br>+24 V 12<br>+24 V 13<br>D IN 18<br>D IN 19<br>COM 20<br>D IN 27<br>D IN 29<br>D IN 32<br>D IN 33<br>D IN 37<br>+10 V 50<br>A IN 53<br>A IN 54<br>COM 55<br>A OUT 42<br>COM 39<br>AU5 3- I 130BB686.12</td><td><strong>Fonction</strong></td><td><strong>Réglage</strong></td></tr>
<tr><td>Paramétre 1-90 Motor Thermal Protection</td><td>[2] Arrêt thermistance</td></tr>
<tr><td>Paramétre 1-93 Thermistor Source</td><td>[1] Entrée ANA 53</td></tr>
<tr><td colspan="2">* = valeur par défaut</td></tr>
<tr><td colspan="2"><strong>Remarques/commentaires :</strong><br>Si seul un avertissement est souhaité, régler le<br>paramétre 1-90 Motor Thermal Protection sur [1] Avertis. Thermist.</td></tr>
</table>
</div>

**Tableau 8.12 Configuration de câblage pour une thermistance moteur**

## 8.9 Configuration de câblage pour une configuration de relais avec contrôleur logique avancé

||**Paramètres**||
|---|---|---|
|FC|9.10<br>**Fonction**|**Réglage**|
|+24 V|12<br>B83<br>Paramétre 4-30|[1] Avertis-|
|+24 V|13<br>30B<br>Motor Feedback|sement|
|D IN|18<br>1<br>Loss Function||
|D IN|19<br>Paramétre 4-31|100 RPM|
|COM|20<br>Motor Feedback|(100 tr/min)|
|D IN|27<br>Speed Error||
|D IN<br>|29<br><br>Paramétre 4-32|5 s|
|D IN|32<br>Motor Feedback||
|D IN|33<br>Loss Timeout||
|D IN|||
||37<br>Paramétre 7-00 S|[2] MCB 102|
|+10 V|50<br>peed PID||
|A IN|53<br>Feedback Source||
|A IN|54<br>Paramétre 17-11|1024*|
|COM|55<br>Resolution (PPR)||
|A OUT|42<br>Paramétre 13-00|[1] Actif|
|COM|39<br>SL Controller<br>Mode||
||01<br><br>Paramétre 13-01|[19] Avertis-|
|R1|02<br><br>Start Event|sement|
||03<br>04<br>Paramétre 13-02<br>Stop Event|[44] Touche<br>Reset|
|R2|05<br>06<br>Paramétre 13-10<br>Comparator<br>Operand|[21] N°<br>avertiss.|
||Paramétre 13-11<br>Comparator<br>Operator|[1] ≈ (égal)*|
||Paramétre 13-12<br>Comparator<br>Value|90|
||Paramétre 13-51<br>SL Controller<br>Event|[22]<br>Comparateur 0|
||Paramétre 13-52<br>SL Controller<br>Action|[32] Déf. sort.<br>dig. A bas|
||Paramétre 5-40 F|[80] Sortie|
||unction Relay|digitale A|
||* = valeur par défaut||

##### Remarques/commentaires :

Si la limite dans la surveillance du signal de retour est dépassée, l’avertissement 90, Surv. codeur apparaît. Le SLC surveille l’avertissement 90, Surv. codeur et s’il devient VRAI, le relais 1 est déclenché.

L’équipement externe peut nécessiter un entretien. Si l’erreur de signal de retour redescend sous la limite en moins de 5 s, le variateur continue à fonctionner et l’avertissement disparaît. Réinitialiser le relais 1 en appuyant sur [Reset] sur le LCP.

**Tableau 8.13 Configuration de câblage pour une configuration de relais avec contrôleur logique avancé**

<span id="page-83"></span>

## 8.10 Configuration de câblage pour une pompe submersible

Le système est constitué d'une pompe submersible contrôlée par un VLT<sup>®</sup> AQUA Drive Danfoss et un transmetteur de pression. Le transmetteur donne un signal de retour de 4-20 mA au variateur, ce qui maintient une pression constante en contrôlant la vitesse de la pompe. Pour configurer un variateur pour une application de pompe submersible, quelques aspects importants doivent être pris en compte. Sélectionner le variateur selon le courant du moteur.

- Le moteur à stator chemisé est un moteur muni d'une chemise en acier inoxydable entre le rotor et le stator, contenant un entrefer plus grand, avec une résistance magnétique plus élevée que sur un moteur normal. En raison de ce champ plus faible, les moteurs sont conçus avec un courant nominal plus élevé qu'un moteur normal avec une puissance nominale identique.

- La pompe comporte des paliers de butée qui sont endommagés en cas de fonctionnement en dessous de la vitesse minimale, laquelle est normalement de 30 Hz.

- La réactance du moteur est non linéaire sur les moteurs de pompe submersible et l'adaptation automatique au moteur (AMA) n'est pas toujours possible. Généralement, les pompes submersibles fonctionnent avec des câbles de moteur longs qui peuvent éliminer la réactance non linéaire du moteur et permettre au variateur de réaliser une AMA. Si l'AMA échoue, les données moteur peuvent être saisies dans le groupe de paramètres 1-3*. Données av. moteur (voir la fiche technique du moteur). Si l'AMA réussit, le variateur compense la chute de tension dans les câbles de moteur longs. Si les données de moteur avancées sont réglées manuellement, la longueur du câble du moteur doit être prise en compte pour optimiser la performance du système.

- Il est important que le système en fonctionnement entraîne une usure minimale de la pompe et du moteur. Un filtre sinus Danfoss peut réduire la contrainte d'isolation du moteur et augmenter la durée de vie (vérifier l'isolation réelle du moteur et les spécifications dU/dt du variateur). La plupart des fabricants de pompes submersibles requièrent l'utilisation de filtres de sortie.

- La performance CEM peut être difficile à obtenir car le câble de pompe spécial, capable de supporter les conditions d'humidité du puits, est normalement non blindé. Une solution pourrait être d'utiliser un câble blindé au-dessus du puits

et de fixer le blindage au tuyau du puits si celuici est en acier. Un filtre sinus réduit également les interférences électromagnétiques des câbles de moteur non blindés.

Le moteur à stator chemisé spécial est utilisé en raison des conditions d'humidité de l'installation. Configurer le système en fonction du courant de sortie afin de pouvoir faire tourner le moteur à la puissance nominale.

Pour éviter l'endommagement des paliers de butée de la pompe et pour garantir de façon rapide le refroidissement suffisant du moteur, il est important de faire accélérer la pompe de l'arrêt à la vitesse min. le plus vite possible. La plupart des fabricants de pompes submersibles recommandent que la pompe atteigne la vitesse min. (30 Hz) en 2 à 3 secondes maximum. Le VLT<sup>®</sup> AQUA Drive FC 202 est conçu avec une rampe initiale et finale pour ces applications. Les rampes initiale et finale sont deux rampes individuelles : la rampe initiale, si elle est activée, fait accélérer le moteur de l'arrêt à la vitesse min. et passe automatiquement à la rampe normale lorsque la vitesse **8 8** min. est atteinte. La rampe finale fait l'inverse de la vitesse min. à l'arrêt dans une situation d'arrêt. Envisager également la gestion avancée de la vitesse minimum de la façon décrite dans le manuel de configuration.

Pour obtenir une protection supplémentaire de la pompe, utiliser la détection de fonctionnement à sec. Pour plus d'informations, se reporter au guide de programmation.

Le mode de remplissage des tuyaux peut être activé pour éviter les coups de bélier. Le variateur Danfoss peut remplir des tuyaux verticaux à l'aide du contrôleur du PID pour faire monter lentement la pression avec un taux spécifié par l'utilisateur (unités/seconde). S'il est activé, le variateur entre en mode de remplissage des tuyaux lorsqu'il atteint la vitesse minimum après le démarrage. La pression augmente lentement jusqu'à atteindre une consigne remplie définie par l'utilisateur, après cela le variateur désactive automatiquement le mode de remplissage des tuyaux et continue en fonctionnement normal en boucle fermée.

##### Câblage électrique

![](_img/p0083-15.png){width=299px}

*Illustration 8.4 Câblage de l'application de pompe submersible*

<span id="page-84"></span>

**AVIS!**

##### Performance

![](_img/p0084-05.png){width=642px}

**Tableau 8.14 Paramètres pertinents de la pompe submersible Application**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>Paramétre 3-02 Minimum Reference</td><td>L'unité de référence minimale correspond à l'unité au paramétre 20-12 Reference/Feedback Unit</td></tr>
<tr><td>Paramétre 3-03 Maximum Reference</td><td>L'unité de référence maximale correspond à l'unité au paramétre 20-12 Reference/Feedback Unit</td></tr>
<tr><td>Paramétre 3-84 Initial Ramp Time</td><td>(2 s)</td></tr>
<tr><td>Paramétre 3-88 Final Ramp Time</td><td>(2 s)</td></tr>
<tr><td>Paramétre 3-41 Ramp 1 Ramp Up Time</td><td>(8 s selon la taille)</td></tr>
<tr><td>Paramétre 3-42 Ramp 1 Ramp Down Time</td><td>(8 s selon la taille)</td></tr>
<tr><td>Paramétre 4-11 Motor Speed Low Limit [RPM]</td><td>(30 Hz)</td></tr>
<tr><td>Paramétre 4-13 Motor Speed High Limit [RPM]</td><td>(50/60 Hz)</td></tr>
<tr><td colspan="2">Utiliser l'assistant Boucle fermée sous Quick Menu⇒Régl. fonction pour déﬁnir les réglages du signal de retour du contrôleur du PID.</td></tr>
</table>
</div>

**Tableau 8.15 Exemple de réglages de la pompe submersible Application**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>Paramétre 29-00 Pipe Fill Enable</td><td>Désactivé</td></tr>
<tr><td>Paramétre 29-04 Pipe Fill Rate</td><td>(unités de retour)</td></tr>
<tr><td>Paramétre 29-05 Filled Setpoint</td><td>(unités de retour)</td></tr>
</table>
</div>

**Tableau 8.16 Exemple de réglages du mode de remplissage des tuyaux**

<span id="page-85"></span>

## 8.11 Configuration de câblage pour un contrôleur de cascade

L’Illustration 8.6 montre un exemple avec le contrôleur de cascade de base intégré, une pompe à vitesse variable (principale) et deux pompes à vitesse fixe, un transmetteur 4-20 mA et un verrouillage de sécurité du système.

![](_img/p0085-05.png){width=643px}

![](_img/p0085-06.png){width=55px}

![](_img/p0085-07.png){width=55px}

**Illustration 8.6 Schéma de câblage du contrôleur de cascade**

<span id="page-86"></span>

## 8.12 Configuration de câblage pour une pompe à vitesse fixe/variable

![](_img/p0086-04.png){width=122px}

![](_img/p0086-05.png){width=54px}

![](_img/p0086-06.png){width=54px}

**Illustration 8.7 Schéma de câblage de la pompe à vitesse variable/fixe**

- Les relais 1 (R1) et 2 (R2) sont les relais intégrés au variateur.

- Quand tous les relais sont hors tension, le premier relais intégré actif enclenche le contacteur correspondant à la pompe contrôlée par le relais. Par exemple, le relais 1 démarre le contacteur K1, qui devient la pompe principale.

- K1 bloque K2 via le verrouillage mécanique, évitant que le secteur ne soit connecté à la sortie du variateur (via K1).

- Le contact normalement fermé auxiliaire sur K1 empêche K3 de démarrer.

- Le relais 2 contrôle le contacteur K4 pour le contrôle on/off de la pompe à vitesse fixe.

- Lors de l'alternance, les deux relais sont hors tension et c'est désormais le relais 2 qui est mis sous tension en tant que premier relais.

Pour obtenir une description détaillée de la mise en service d'une pompe mixte et d'applications maître/ esclave, consulter le manuel d'utilisation des options du VLT<sup>®</sup> Cascade Controller Options MCO 101/102.

- 8.13 Configuration de câblage pour une alternance de pompe principale

![](_img/p0086-16.png){width=307px}

**Illustration 8.8 Schéma de câblage d'alternance de la pompe principale.**

Chaque pompe doit être connectée à deux contacteurs (K1/K2 et K3/K4) à l'aide d'un verrouillage mécanique. Des relais thermiques ou d'autres dispositifs de protection du moteur contre la surcharge doivent être appliqués conformément à la réglementation locale et/ou aux exigences particulières.

<span id="page-87"></span>
