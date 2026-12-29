# 7 Exemples d'applications

## 7.1 Exemples d'applications

### 7.1.1 Marche/arrêt

Borne 18 = arrêt/démarrage 5-10 E.digit.born.18 [8] Démarrage

Borne 27 = Inactif 5-12 E.digit.born.27 [0] Inactif (par défaut, Lâchage)

- 5-10 E.digit.born.18 = Démarrage (par défaut)

5-12 E.digit.born.27 = Lâchage (par défaut)

![](_img/p0139-10.png){width=225px}

![](_img/p0139-11.png){width=284px}

**Illustration 7.1 Borne 37 : uniquement disponible avec la fonction d'arrêt de sécurité !**

### 7.1.2 Marche/arrêt par impulsion

Borne 18 = marche/arrêt 5-10 E.digit.born.18 [9] Démarrage par impulsion

Borne 27 = Arrêt 5-12 E.digit.born.27 [6] Arrêt NF

- 5-10 E.digit.born.18 = Impulsion démarrage

5-12 E.digit.born.27 = Arrêt NF

![](_img/p0139-18.png){width=268px}

![](_img/p0139-19.png){width=270px}

**Illustration 7.2 Borne 37 : Disponible avec la fonction d'absence sûre du couple uniquement.**

<span id="page-140"></span>

### 7.1.3 Référence potentiomètre

Référence de tension via un potentiomètre.

- 3-15 Source référence 1 [1] = Entrée ANA 53

- 6-10 Ech.min.U/born.53 = 0 V

- 6-11 Ech.max.U/born.53 = 10 V

- 6-14 Val.ret./Réf.bas.born.53 = 0 tr/min

- 6-15 Val.ret./Réf.haut.born.53 = 1 500 tr/min

Commutateur S201 = Inactif (U)

![](_img/p0140-11.png){width=141px}

**Illustration 7.3 Référence de tension via un potentiomètre**

### 7.1.4 Adaptation automatique au moteur (AMA)

L'AMA est un algorithme qui permet de mesurer les paramètres du moteur électrique à l'arrêt. Cela signifie que l'AMA lui-même ne fournit aucun couple. L' AMA est utile pour mettre en service des systèmes et optimiser le réglage du variateur de fréquence par rapport au moteur employé. Cette caractéristique est notamment utilisée lorsque les réglages par défaut ne s'appliquent pas au moteur raccordé.

Le par. 1-29 Adaptation auto. au moteur (AMA) permet de choisir une AMA complète avec détermination de tous les paramètres électriques du moteur ou une AMA réduite avec uniquement détermination de la résistance stator Rs. La durée d'une AMA complète varie de quelques minutes pour les petits moteurs à plus de 15 minutes pour les gros.

#### Limitations et conditions préliminaires :

- Pour que l'AMA détermine de manière optimale les paramètres du moteur, saisir les données exactes figurant sur la plaque signalétique du moteur aux paramètres 1-20 Puissance moteur [kW] à 1-28 Ctrl rotation moteur.

#### Limitations et conditions préliminaires :

- Une AMA ne peut être exécutée que si le courant nominal du moteur correspond au minimum à 35 % du courant nominal de sortie du variateur de fréquence. L'AMA peut être réalisée sur un moteur surdimensionné d'une puissance maximum.

- Il est possible d'exécuter un essai d'AMA réduite avec un filtre sinus installé. Éviter d'exécuter une AMA complète avec un filtre sinus. Si un paramétrage général est nécessaire, retirer le filtre sinus tout en exécutant une AMA complète. À l'issue de l'AMA, réinsérer le filtre sinus.

- En cas de couplage de moteurs en parallèle, n'exécuter qu'une AMA réduite le cas échéant.

- Éviter d'effectuer une AMA complète lorsque des moteurs synchrones sont utilisés. Si des moteurs synchrones sont appliqués, exécuter une AMA réduite puis définir manuellement les données étendues du moteur. La fonction AMA ne s'applique pas aux moteurs à magnétisation permanente.

- Le variateur de fréquence ne délivre pas de couple au cours d'une AMA. Au cours d'une AMA, il est impératif que l'application ne force pas l'arbre moteur à fonctionner ; on sait que cela arrive p. ex. dans les systèmes de ventilation. Cela nuit à la fonction AMA.

- L'AMA ne peut pas être activé lorsqu'un moteur PM fonctionne (si le par. 1-10 Construction moteur est réglé sur [1] PM, SPM non saillant).

### 7.1.5 Contrôleur logique avancé

Le contrôleur logique avancé (SLC, Smart Logic Control) est une fonctionnalité utile du variateur de fréquence. Dans les applications où le PLC génère une séquence simple, le SLC peut prendre en charge des tâches élémentaires à la place de la commande principale. Le SLC est conçu pour agir à partir d'un événement envoyé au variateur de fréquence ou généré dans celui-ci. Le variateur de fréquence effectue alors l'action préprogrammée.

- Réaliser l'AMA avec le moteur froid afin d'obtenir la meilleure adaptation du variateur de fréquence. Plusieurs AMA peuvent entraîner l'échauffement du moteur avec pour résultat une augmentation de la résistance stator Rs. Cela n'est normalement pas critique.

<span id="page-141"></span>

### 7.1.6 Programmation du contrôleur logique avancé

Le contrôleur logique avancé (SLC) est essentiellement une séquence d'actions définies par l'utilisateur (voir par. 13-52 Action contr. logique avancé), exécutées par le SLC lorsque l'événement associé défini par l'utilisateur (voir par. 13-51 Événement contr. log avancé) est évalué comme étant VRAI par le SLC.

Les événements et actions sont numérotés et liés par paires appelées états. Cela signifie que lorsque l'événement [1] est satisfait (atteint la valeur TRUE (VRAI)), l'action [1] est exécutée. Après cela, les conditions d'événement [2] sont évaluées et si elles s'avèrent être TRUE (VRAI), l'action [2] est exécutée et ainsi de suite. Les événements et actions sont placés dans des paramètres de type tableau.

Un seul événement est évalué à chaque fois. Si un événement est évalué comme étant FALSE (FAUX), rien ne se passe (dans le SLC) pendant l'intervalle de balayage actuel et aucun autre événement n'est évalué. Cela signifie que lorsque le SLC démarre, il évalue l'événement [1] (et uniquement l'événement [1]) à chaque intervalle de balayage. Uniquement lorsque l'événement [1] est évalué comme étant TRUE (VRAI), le SLC exécute l'action [1] et commence l'évaluation de l'événement [2].

Il est possible de programmer de 0 à 20 événements et actions. Lorsque le dernier événement/action a été exécuté, la séquence recommence à partir de l'événement [1]/action [1]. L'Illustration 7.4 donne un exemple avec trois événements/ actions :

![](_img/p0141-08.png){width=514px}

**Illustration 7.4 Exemple avec trois événements/actions**

<span id="page-142"></span>

### 7.1.7 Exemple d'application du SLC

![](_img/p0142-04.png){width=548px}

**Illustration 7.5 Une séquence 1 : Démarrer – accélérer – fonctionner 2 s à la vitesse de référence – décélérer et maintenir l'arbre jusqu'à arrêt.**

Régler les temps de rampe souhaités aux par. 3-41 Temps d'accél. rampe 1 et 3-42 Temps décél. rampe 1. trampe = tacc × nnormréf tr/minpar.. 1  ㈲ 25

Régler la borne 27 sur Inactif (5-12 E.digit.born.27).

Régler la référence prédéfinie 0 à la première vitesse prédéfinie (3-10 Réf.prédéfinie [0]) en pourcentage de la vitesse de référence max. (3-03 Réf. max.). Ex. : 60 %

Régler la référence prédéfinie 1 à la deuxième vitesse prédéfinie (3-10 Réf.prédéfinie [1]. Ex. : 0 % (zéro) Régler la temporisation 0 pour une vitesse de fonctionnement constante au par. 13-20 Tempo.contrôleur de logique avancé [0]. Ex. : 2 s.

Régler Événement 1 au par. 13-51 Événement contr. log avancé [1] sur Vrai [1] Régler Événement 2 au par. 13-51 Événement contr. log avancé [2] sur Sur réf. [4] Régler Événement 3 au par. 13-51 Événement contr. log avancé [3] sur Temporisation 0 [30] Régler Événement 4 au par. 13-51 Événement contr. log avancé [4] sur Faux [0]

Régler Action 1 au par. 13-52 Action contr. logique avancé [1] sur Réf. prédéf. 0 [10] Régler Action 2 au par. 13-52 Action contr. logique avancé [2] sur Tempo début 0 [29] Régler Action 3 au par. 13-52 Action contr. logique avancé [3] sur Réf. prédéf. 1 [11] Régler Action 4 au par. 13-52 Action contr. logique avancé [4] sur Aucune action [1]

<span id="page-143"></span>

![](_img/p0143-03.png){width=643px}

**Illustration 7.6 Définir l'événement et l'action**

Régler le contrôleur logique avancé sur ACTIF au par. 13-00 Mode contr. log avancé.

L'ordre de démarrage/d'arrêt est appliqué sur la borne 18. Si le signal d'arrêt est appliqué, le variateur de fréquence décélère et passe en fonctionnement libre.

<span id="page-144"></span>

### 7.1.8 Contrôleur de cascade

![](_img/p0144-04.png){width=209px}

**Illustration 7.7 Application de la pompe**

Le contrôleur de cascade est utilisé pour les applications de pompage dans lesquelles une certaine pression (« hauteur ») ou niveau doit être maintenu au-dessus d'une large plage dynamique. Faire fonctionner une grosse pompe à vitesse variable sur une plage étendue n'est pas une solution idéale en raison de la faible efficacité de la pompe et de la limite pratique du fonctionnement d'une pompe, soit environ 25 % de la vitesse nominale à pleine charge.

Avec le contrôleur de cascade, le variateur de fréquence commande un moteur à vitesse variable en tant que pompe à vitesse variable (principale) et permet le démarrage et l'arrêt de deux pompes à vitesse constante supplémentaires. Le changement de vitesse de la pompe initiale fournit une commande de vitesse variable au système. Cela favorise le maintien d'une pression constante tout en éliminant les oscillations de pression, permettant ainsi une réduction de la fatigue du système et une exploitation plus constante.

#### Pompe principale fixe

Les moteurs doivent avoir les mêmes dimensions. Le contrôleur de cascade permet au variateur de fréquence de contrôler jusqu'à cinq pompes de taille égale à l'aide de deux relais intégrés au variateur de fréquence et aux bornes 27 et 29 (DI/DO). Lorsque la pompe variable (principale) est raccordée directement au variateur de fréquence, les quatre autres pompes sont contrôlées par les deux relais intégrés et les bornes 27 et 29 (DI/DO). L'alternance de pompe principale ne peut pas être sélectionnée lorsque la pompe principale est fixe.

#### Alternance de pompe principale

Les moteurs doivent avoir les mêmes dimensions. La fonction permet de cycler le variateur de fréquence entre les pompes dans le système (lorsque 25-57 Relais par pompe =1, le nombre maximum de pompes est de 4. Lorsque 25-57 Relais par pompe=2, le nombre maximum de pompes est de 3). Dans cette exploitation, le temps de fonctionnement entre les pompes est compensé par la réduction des besoins de maintenance des pompes et l'augmentation de la fiabilité et la durée de vie du système. L'alternance de la pompe principale peut avoir lieu sur un signal de commande ou au démarrage (en ajoutant une pompe primaire).

L'ordre peut être une alternance manuelle ou un signal d'événement d'alternance. Si l'événement d'alternance est sélectionné, l'alternance de la pompe principale a lieu chaque fois que l'événement se produit. Les sélections interviennent chaque fois qu'une temporisation de l'alternance expire, lorsque la pompe principale passe en mode veille. Le démarrage est déterminé par la charge réelle du système.

25-55 Alterne si charge < 50%= 1, si l'alternance de charge >50 % ne se produit pas. Si la charge <=50 %, l'alternance se produit. Lorsque 25-55 Alterne si charge < 50%= 0, l'alternance se produit indépendamment de la charge. La capacité totale des pompes est déterminée par la capacité de la pompe principale plus celles des pompes à vitesse primaire.

#### Gestion de la largeur de bande

Dans les systèmes à contrôle en cascade, afin d'éviter une commutation fréquente des pompes à vitesse fixe, la pression du système voulue est maintenue dans une largeur de bande plutôt qu'à un niveau constant. La largeur de bande de déclenchement offre la largeur de bande nécessaire à l'exploitation. Lorsqu'une modification importante et rapide intervient dans la pression du système, la largeur de bande prioritaire se substitue à la largeur de bande de déclenchement pour éviter une réponse immédiate à un changement de pression de courte durée. Il est possible de programmer une temporisation de la largeur de bande prioritaire pour empêcher le déclenchement jusqu'à la stabilisation de la pression du système et l'établissement d'un contrôle normal.

Lorsque le contrôleur de cascade est activé et qu'il fonctionne normalement, et que le variateur de fréquence émet une alarme d'arrêt, la hauteur du système est maintenue par le démarrage et l'arrêt des pompes à vitesse fixe. Pour éviter le démarrage et l'arrêt fréquents et minimiser les fluctuations de pression, une largeur de bande à vitesse fixe plus large est utilisée au lieu de la largeur de bande de démarrage.

<span id="page-145"></span>

- 7.1.9 Démarrage de la pompe avec alternance de la pompe principale

![](_img/p0145-04.png){width=179px}

**Illustration 7.8 Démarrage de la pompe avec alternance de la pompe principale**

Avec l'alternance de la pompe principale activée, un maximum de deux pompes peut être contrôlé. Sur un ordre d'alternance, la pompe principale décélère jusqu'à la fréquence minimale (fmin) et, après un temps, accélère jusqu'à la fréquence maximale (fmax). Lorsque la vitesse de la pompe principale atteint la fréquence d'arrêt, la pompe à vitesse fixe s'arrête. La pompe principale continue à accélérer puis décélère jusqu'à l'arrêt et les deux relais s'arrêtent.

Après un retard, le relais de la pompe à vitesse fixe démarre et cette pompe devient la nouvelle pompe principale. La nouvelle pompe principale accélère jusqu'à la vitesse maximale puis décélère jusqu'à la vitesse minimale. Lors de la rampe de décélération et lorsqu'elle atteint la fréquence de démarrage, l'ancienne pompe principale démarre maintenant sur le secteur en tant que nouvelle pompe à vitesse fixe.

Si la pompe principale a fonctionné à la fréquence minimale (fmin) pendant une durée programmée, avec une pompe à vitesse fixe en fonctionnement, la pompe principale contribue peu au système. Lorsque la valeur programmée du temporisateur expire, la pompe principale est enlevée, évitant un problème de circulation d'eau chaude.

### 7.1.10 État et fonctionnement du système

Si la pompe principale passe en mode veille, la fonction est affichée sur le LCP. Il est possible d'alterner la pompe principale lorsque celle-ci est en mode veille.

Lorsque le contrôleur de cascade est activé, l'état d'exploitation de chaque pompe et du contrôleur de cascade est affiché sur le LCP. Les informations affichées comprennent :

   - L'état des pompes, qui est une lecture de l'état des relais affectés à chaque pompe. L'affichage montre les pompes désactivées, éteintes, en fonctionnement sur le variateur de fréquence ou sur le démarreur secteur/moteur.

   - L'état cascade est une lecture de l'état du contrôleur de cascade. L'affichage indique si le contrôleur de cascade est désactivé, si toutes les pompes sont éteintes et un arrêt d'urgence a arrêté toutes les pompes, si toutes les pompes fonctionnent, si les pompes à vitesse fixe démarrent/s'arrêtent et si l'alternance de la pompe principale se produit.

   - L'arrêt en l'absence de débit assure que toutes les pompes à vitesse fixe s'arrêtent individuellement jusqu'à ce que l'état d'absence de débit disparaisse.

- 7.1.11 Schéma de câblage de la pompe à vitesse variable/fixe

![](_img/p0145-16.png){width=307px}

**Illustration 7.9 Schéma de câblage de la pompe à vitesse variable/fixe**

<span id="page-146"></span>

### 7.1.12 Schéma de câblage d'alternance de la pompe principale

![](_img/p0146-04.png){width=307px}

**Illustration 7.10 Schéma de câblage d'alternance de la pompe principale**

Chaque pompe doit être connectée à deux contacteurs (K1/K2 et K3/K4) à l'aide d'un verrouillage mécanique. Des relais thermiques ou d'autres dispositifs de protection du moteur doivent être appliqués conformément à la réglementation locale et/ou aux exigences particulières.

- Les RELAIS 1 (R1) et 2 (R2) sont les relais intégrés du variateur de fréquence.

- Quand tous les relais sont hors tension, le premier relais actif enclenche le contacteur correspondant à la pompe contrôlée par le relais. Ex. : le RELAIS 1 enclenche le contacteur K1, qui devient la pompe principale.

- Blocs K1 pour K2 via le verrouillage mécanique, évitant que le secteur ne soit connecté à la sortie du variateur de fréquence (via K1).

- Le contact normalement fermé auxiliaire sur K1 empêche K3 de démarrer.

- Le RELAIS 2 contrôle le contacteur K4 pour le contrôle on/off de la pompe à vitesse fixe.

- Lors de l'alternance, les deux relais sont hors tension et désormais le relais 2 est mis sous tension en tant que premier relais.

<span id="page-147"></span>

### 7.1.13 Schéma de câblage du contrôleur de cascade

Le schéma de câblage montre un exemple avec le contrôleur de cascade BASIC intégré, une pompe à vitesse variable (principale) et deux pompes à vitesse fixe, un transmetteur 4-20 mA et un verrouillage de sécurité du système.

![](_img/p0147-05.png){width=366px}

**Illustration 7.11 Schéma de câblage du contrôleur de cascade**

### 7.1.14 Conditions démarrage/arrêt

Voir 5-1* Entrées digitales.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Commandes d'entrées digitales</strong></th><th><strong>Pompe à vitesse variable (principale)</strong></th><th><strong>Pompes à vitesse fixe (décalée)</strong></th></tr>
<tr><td>Démarrage (démarrage/arrêt du système)</td><td>Accélère (si arrêtée et s'il y a une demande)</td><td>Démarrage (si arrêtées et s'il y a une demande)</td></tr>
<tr><td>Démarrage pompe principale</td><td>Accélère si DÉMARRAGE SYSTÈME est actif</td><td>Non affectées</td></tr>
<tr><td>Roue libre (ARRÊT D'URGENCE)</td><td>Arrêt en roue libre</td><td>Arrêt (correspond aux relais, bornes 27/29 et 42/45)</td></tr>
<tr><td>Verrouillage externe</td><td>Arrêt en roue libre</td><td>Arrêt (relais intégrés mis hors tension)</td></tr>
</table>
</div>

**Tableau 7.1 Commandes affectées aux entrées digitales**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Touches du LCP</strong></th><th><strong>Pompe à vitesse variable (principale)</strong></th><th><strong>Pompes à vitesse fixe (décalée)</strong></th></tr>
<tr><td>[Hand On]</td><td>Accélère (si arrêté par un ordre d'arrêt normal) ou reste en exploitation si fonctionne déjà</td><td>Arrêt (si elles fonctionnent)</td></tr>
<tr><td>[Off]</td><td>Décélère</td><td>Arrêt</td></tr>
<tr><td>[Auto On]</td><td>Les démarrages et arrêts selon les ordres via les bornes ou le contrôleur de cascade de bus série ne peuvent fonctionner que lorsque le variateur est en mode Auto ON.</td><td>Démarrage/arrêt</td></tr>
</table>
</div>

**Tableau 7.2 Fonctions des touches du LCP**

<span id="page-148"></span>
