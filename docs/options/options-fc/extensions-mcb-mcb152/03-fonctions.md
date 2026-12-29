# 3 Fonctions

## 3.1 Fonctions de sécurité

Les normes internationales EN ISO 13850 et EN CEI 60204-1 spécifient les exigences fonctionnelles et les principes de conception des dispositifs d’arrêt d’urgence.

Dans les systèmes de commande où il existe un risque de dommages matériels ou de blessures, des pièces liées à la sécurité de systèmes de commande (SRP/CS) sont nécessaires pour minimiser les risques. Les SRP/CS comprennent les composants généraux suivants :

![](_img/p0017-08.png){width=83px}

**Illustration 3: Chaîne de sécurité capteur-logique-actionneur**

Les fonctions de sécurité sont définies en fonction de l’application et du danger. Elles sont souvent spécifiées dans une norme de type C (norme produit) qui fournit des caractéristiques précises pour certaines machines. Si une norme C n’est pas disponible, le concepteur de la machine définit les fonctions de sécurité. Les fonctions de sécurité typiques sont décrites en détail dans la norme EN ISO 13849-1, section 5, Spécification des fonctions de sécurité. Les fonctions de sécurité des systèmes de variateur sont décrites dans la norme CEI 61800-5-2.

## R E M A R Q U E

Lors de la conception de l’application de la machine, tenir compte du temps et de la distance nécessaires à l’arrêt en roue libre (arrêt de catégorie 0 ou Safe Torque Off (STO)). Pour plus d’informations sur les catégories d’arrêt, consulter la norme EN CEI 60204-1.

## 3.2 Safe Torque Off - STO

La fonction de sécurité Safe Torque Off coupe l’alimentation du moteur. Elle est mise en œuvre par le circuit d’arrêt du variateur et par les sorties de sécurité de l’option de sécurité.

Caractéristiques de la sous-fonction de sécurité

- Le moteur passe en mode sans couple et ne génère plus de mouvements dangereux.

- La fonction de sécurité STO correspond à un arrêt de catégorie 0 (arrêt incontrôlé) conformément à la norme EN CEI 60204-1.

- La sous-fonction de sécurité Safe Torque Off correspond à un arrêt de catégorie 0 (arrêt incontrôlé) conformément à la norme EN CEI 60204-1.

Conditions préalables à un fonctionnement normal

- L’API de sécurité a acquitté le fonctionnement des entrées de sécurité.

- La fonction STO n’est pas activée par le bus de terrain de sécurité.

- La fonction STO n’est pas activée via l’entrée digitale 1 ou 2 si ces entrées sont configurées.

- La communication PROFIsafe est établie et fonctionnelle.

- L’option de sécurité n’a détecté aucun défaut et aucune fonction de sécurité n’est en attente.

Lorsque les pré-requis d’un fonctionnement normal sont respectés, la sortie de sécurité S37 est active (signal 1, +24 V CC). La fonction de sécurité est activée dans les cas suivants :

- défaut interne de l’option de sécurité ;

- autotest de mise sous tension (PUST) ;

- défauts externes au niveau des entrées digitales ;

<span id="page-18"></span>

![](_img/p0018-03.png){width=68px}

- changements de configuration via le module Safe du MCT 10 si le variateur actuel est en marche ;

- transition 1/0 sur une entrée digitale ou le signal STO par le bus de terrain de sécurité ;

- la communication PROFIsafe n’est pas établie.

La fonction STO désactive la tension de commande de sortie du variateur, ce qui empêche le variateur de générer la tension requise pour faire tourner le moteur (voirl’Illustration 4). Elle convient à la réalisation d’un travail mécanique sur le système de variateur ou sur la zone concernée d’une seule machine. Elle ne confère pas de sécurité électrique. La fonction STO ne doit pas être utilisée comme commande de démarrage et/ou d’arrêt du variateur.

![](_img/p0018-08.png){width=316px}

**Illustration 4: Safe Torque Off**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>A Fréquence réelle<br>1 Activation de la fonction STO</td><td>2 Arrêt du moteur</td></tr>
</table>
</div>

## 3.3 Spécification des fonctions de sécurité

Les normes nécessitent une spécification des exigences fonctionnelles. La spécification doit contenir des détails sur chaque fonction de sécurité devant être exécutée. Il faut aussi définir :

- les interfaces nécessaires avec les autres fonctions de contrôle ;

- les réponses requises aux défauts ;

- le niveau de performance requis PLr ou le niveau SIL réalisable.

## 3.4 Activation des fonctions de sécurité

- Les fonctions de sécurité sont activées à l’aide des entrées de sécurité à deux voies de l’option de sécurité ou en utilisant la communication PROFIsafe.

- Ces entrées fonctionnent selon le principe de courant de repos (à activer lors de la mise hors tension). Le système de contrôle de la sécurité active les fonctions de sécurité par une transition 1/0.

## 3.5 Activation de la fonction STO à partir de multiples sources

Si plusieurs sources activent la fonction STO (via les entrées digitales et le bus de terrain de sécurité), toutes les sources doivent désactiver la fonction STO de l’option de sécurité pour revenir à un fonctionnement normal. Lorsque toutes les sources désactivent la fonction STO, un reset de l’option de sécurité peut s’avérer nécessaire sur les réglages des entrées digitales.

<span id="page-19"></span>

![](_img/p0019-03.png){width=68px}

## 3.6 Essais de validité fonctionnelle

Les normes de sécurité fonctionnelle exigent que des essais de validité fonctionnelle soient réalisés sur les équipements utilisés dans le système. Les essais de validité sont effectués à des intervalles définis par l’utilisateur et dépendent des valeurs de PFD et de PFH.

## 3.7 Définitions de PFD et de PFH

Les systèmes liés à la sécurité peuvent fonctionner en mode à faible sollicitation ou en mode continu/à forte sollicitation.

Mode à faible sollicitation

La fréquence des demandes de fonctionnement envoyées à un système lié à la sécurité est d’une par an au maximum. La valeur SIL pour un système de sécurité fonctionnant en mode à faible sollicitation est directement liée aux plages d’ordre de grandeur de sa probabilité moyenne de défaillance à la sollicitation (PFD).

#### Mode continu/à forte sollicitation

La fréquence de fonctionnement envoyée à un système lié à la sécurité est supérieure à une par an. La valeur SIL pour un système de sécurité fonctionnant en mode continu/à forte sollicitation est directement liée à la probabilité de défaillance dangereuse par heure (PFH).

## 3.8 Défauts internes

Tout défaut interne de l’option de sécurité active la fonction de sécurité STO. Le variateur met le moteur en roue libre.

Les défauts internes nécessitent toujours de mettre le variateur hors/sous tension afin de les réinitialiser. Il est aussi possible d’utiliser le paramètre 42-90 Redém. option de sécurité pour redémarrer l’option de sécurité après un défaut interne sans mettre le variateur hors/sous tension.

## 3.9 Entrées et sorties

### 3.9.1 Types de capteur autorisés sur les entrées digitales

La liste suivante décrit comment les entrées digitales sont activées selon les types de capteur.

- NFNF : une entrée digitale est active lorsque la tension est de 0 V aux deux voies de l’entrée.

- Commutateurs antivalents : une entrée digitale est active uniquement lorsque la tension est de 0 V dans la voie A et de 24 V dans la voie B.

- NF : la fonctionnalité est similaire à NFNF.

Les capteurs munis de deux commutateurs NO ne sont pas applicables.

Les entrées digitales de sécurité sont configurées aussi bien pour raccorder directement les capteurs de sécurité (p. ex. les dispositifs de commande d’arrêt d’urgence ou les barrières immatérielles) que pour raccorder les relais de sécurité de prétraitement (p. ex. les commandes de sécurité). Voir des exemples de raccordement de l’entrée digitale de sécurité conformément aux normes EN ISO 13849-1 et EN CEI 62061 dans 8.1 Raccordement des entrées digitales de sécurité.

### 3.9.2 Entrées

Les entrées digitales à deux voies permettent d’activer les fonctions de sécurité. Une entrée digitale ou les deux peuvent être désactivées.

L’entrée digitale 1 peut comporter l’une des fonctions suivantes :

- STO : Safe Torque Off.

- SO Mon : surveillance de l’option de sécurité par le bus de terrain de sécurité.

L’entrée digitale 2 peut comporter l’une des fonctions suivantes :

- STO : Safe Torque Off.

- SO Mon : surveillance de l’option de sécurité.

- Reset : entrée de sécurité supplémentaire pour réinitialiser l’option de sécurité après un défaut ou après la désactivation d’une fonction de sécurité sur l’entrée digitale 1.

### 3.9.3 Surveillance de l’option de sécurité (SO Mon)

Le PLC peut utiliser les entrées digitales de l’option de sécurité comme entrées de sécurité. Si une entrée digitale est réglée sur Surveillance de l’option de sécurité (SO Mon), l’option de sécurité maintient toutes les vérifications de signal (écart, etc.) sur les entrées digitales, mais n’active pas les fonctions de sécurité en cas de changement de signal. Toute la logique de sécurité est exécutée par le PLC.

<span id="page-20"></span>

![](_img/p0020-02.png){width=68px}

### Guide d'installation

### 3.9.4 Sortie

S37 est la sortie de sécurité à une voie connectée à l’entrée STO du variateur. Pour plus d’informations sur les événements déclencheurs de la fonction STO, voir 3.2 Safe Torque Off-STO.

### 3.9.5 Filtrage du signal

Si un capteur avec NFNF ou antivalent est sélectionné, l’option de sécurité vérifie la cohérence des signaux de l’entrée digitale de sécurité. Si NFNF est sélectionné, des signaux cohérents aux deux entrées impliquent toujours un état identique des signaux (haut ou bas). Si antivalent est sélectionné, elle vérifie le bon état de chaque entrée.

Avec des capteurs électromécaniques (p. ex. boutons d’arrêt d’urgence ou commutateurs de porte), les deux commutateurs du capteur ne commutent jamais simultanément (écart). Un écart à long terme indique un défaut dans le câblage d’une entrée de sécurité, p. ex. une rupture de fil. Un filtre réglable dans l’option de sécurité permet de prévenir les défauts causés par un écart temporaire ou à court terme. Au cours de la période de tolérance de filtre (paramètre 42-22 Durée de l’écart), l’option de sécurité n’assure pas la surveillance de l’écart des entrées de sécurité.

Si les signaux présentent différents niveaux après expiration de la durée de l’écart, l’option répond par une erreur externe.

## R E M A R Q U E

La durée de l’écart ne rallonge pas le temps de réponse de l’option de sécurité. L’option de sécurité active sa fonction de sécurité en cas de transition de signal sur l’une des deux voies d’une entrée digitale.

![](_img/p0020-12.png){width=316px}

**Illustration 5: Durée de l’écart**

### 3.9.6 Temps de signal stable issu des sorties de sécurité

Normalement, l’option de sécurité répond immédiatement à des changements de signal au niveau de son entrée de sécurité (DI1 ou DI2). Cette réponse n’est toutefois pas obligatoire dans les cas suivants :

- Lors de l’interconnexion de l’entrée de sécurité de l’option et d’un capteur électromécanique, le saut de contact peut entraîner des changements de signal auxquels l’option pourrait réagir.

- Plusieurs modules de commande testent leurs sorties de sécurité à l’aide d’un diagramme d’impulsions d’essai (tests marche/ arrêt) afin d’identifier les défauts causés par des courts-circuits ou des courts-circuits transversaux. Lors de l’interconnexion de l’entrée de sécurité de l’option et d’une sortie de sécurité d’un module de commande, l’option pourrait répondre à ces signaux de test.

Un changement de signal pendant un diagramme d’impulsions d’essai dure généralement 1 ms.

Pendant un temps de signal stable, de courtes impulsions susceptibles de mener à l’activation incorrecte des fonctions de sécurité peuvent être filtrées.

<span id="page-21"></span>

![](_img/p0021-02.png){width=68px}

### Guide d'installation

## R E M A R Q U E

Le temps de signal stable rallonge le temps de réponse de l’option de sécurité. L’option de sécurité active la fonction de sécurité uniquement après l’expiration du temps de réponse.

Si le signal envoyé à l’entrée de l’option de sécurité n’est pas stable, l’option répond par un défaut externe après expiration du temps de signal stable.

#### Définition d’un signal stable

Après un changement des signaux d’entrée digitale, l’option déclenche un temps de surveillance interne. Utiliser le paramètre 42-23 Temps de signal stable pour sélectionner un temps de signal stable approprié. Un niveau de signal constant est en état haut ou bas pendant une durée au moins égale au paramètre 42-23 Temps de signal stable.

![](_img/p0021-09.png){width=316px}

**Illustration 6: Filtre permettant de supprimer les changements de signal temporaires**

<span id="page-22"></span>

![](_img/p0022-03.png){width=68px}
