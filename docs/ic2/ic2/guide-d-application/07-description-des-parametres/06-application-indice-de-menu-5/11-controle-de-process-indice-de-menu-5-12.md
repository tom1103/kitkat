# 7.6.11 Contrôle de process (indice de menu 5.12)

## 7.6.11.1 État (indice de menu 5.12.1)

### P 5.12.1.1 PID proc./Erreur

Ce paramètre indique la valeur d’erreur dans le régulateur PID Process.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (-200,0-200,0)|
|---|---|---|---|
|**Numéro de**|1890|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

### P 5.12.1.2 PID proc./Sortie

Ce paramètre indique la valeur de sortie brute du régulateur PID Process.

|**Valeur par défaut :**<br>0,0<br>**Type de paramètre :**|Plage (-200,0-200,0)|
|---|---|

<span id="page-177"></span>

|**Numéro de**|1891|**Unité :**|%|
|---|---|---|---|
|**paramètre :**||||
|**Type de données :**<br>5.12.1.3 PID proc./|int16<br>Sortie lim. verr.|**Type d’accès :**|Lecture|
|e paramètre indique<br>**Valeur par défaut :**|la valeur de sortie du régulateur<br>0,0|PID Process après avoir atteint une limite d<br>**Type de paramètre :**|e bride.<br>Plage (-200,0-200,0)|
|**Numéro de**|1892|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

### P 5.12.1.3 PID proc./Sortie lim. verr.

Ce paramètre indique la valeur de sortie du régulateur PID Process après avoir atteint une limite de bride.

### P 5.12.1.4 PID proc./Sortie à l’éch. gain

Ce paramètre indique la valeur de sortie du régulateur PID Process après avoir atteint une limite de bride et après avoir mis la valeur résultante à l’échelle en tenant compte du gain.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (-200,0-200,0)|
|---|---|---|---|
|**Numéro de**|1893|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int16|**Type d’accès :**|Lecture|

### P 5.12.1.5 Valeur de retour

Utiliser ce paramètre pour afficher le signal de retour résultant de la mise à l’échelle sélectionnée aux paramètres 5.5.3.1 Plage de référence, P 5.5.3.3 Référence maximale et P 5.5.3.4 Référence minimale.

|**Valeur par défaut :**|0,000|**Type de paramètre :**|Plage (-4999,000-4999,000)|
|---|---|---|---|
|**Numéro de**|1652|**Unité :**|Process Ctrl Unit|
|**paramètre :**||||
|**Type de données :**|int32|**Type d’accès :**|Lecture|

## 7.6.11.2 Retour (indice de menu 5.12.4)

### P 5.12.4.1 Source retour 1

Utiliser ce paramètre pour sélectionner l’entrée du variateur traitée comme source du retour.

|**Valeur par défaut :**|0 [Pas de fonction]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|720|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de fonction|
|1|Entrée ANA 33|
|2|Entrée ANA 34|
|4|Entrée fréquence 18|

![](../../_img/p0177-16.png){width=720px}

<span id="page-178"></span>

### P 5.12.4.2 Source retour 2

Utiliser ce paramètre pour sélectionner l’entrée du variateur à traiter comme la source du signal de retour.

|**Valeur par défaut :**|0 [Pas de fonction]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|722|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Pas de fonction|
|1|Entrée ANA 33|
|2|Entrée ANA 34|
|4|Entrée fréquence 18|

### P 5.12.4.3 Conversion retour 1

Utiliser ce paramètre pour sélectionner une conversion pour le signal de retour 1. Sélectionner [0] Linéaire pour laisser le signal de retour inchangé.

|**Valeur par défaut :**|0 [Linéaire]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|760|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Linéaire|
|1|Racine carrée|

### P 5.12.4.4 Conversion retour 2

Utiliser ce paramètre pour sélectionner une conversion pour le signal de retour 2. Sélectionner [0] Linéaire pour laisser le signal de retour inchangé.

|**Valeur par défaut :**|0 [Linéaire]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|762|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Linéaire|
|1|Racine carrée|

<span id="page-179"></span>

## 7.6.11.3 Contrôleur du PID (indice de menu 5.12.5)

### P 5.12.5.1 PID/Gain P

Utiliser ce paramètre pour saisir le gain proportionnel du contrôleur de process. Un gain élevé se traduit par régulation rapide. Cependant, un gain trop important peut affecter la régularité du process.

|**Valeur par défaut :**|0,01|**Type de paramètre :**|Plage (0,0-10,00)|
|---|---|---|---|
|**Numéro de**|733|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.10.5.2 Temps d’intégration PID

Utiliser ce paramètre pour saisir le temps d’intégration du contrôleur de process. Un temps d’intégration de courte durée se traduit par une régulation rapide, mais si cette durée est trop courte, le process devient instable. Un temps d’intégration trop long désactive l’action intégrale.

|**Valeur par défaut :**|9999,00|**Type de paramètre :**|Plage (0,10-9999,00)|
|---|---|---|---|
|**Numéro de**|734|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

### P 5.12.5.4 Anti-enroulement activé

Utiliser ce paramètre pour commander la régulation des erreurs. Pour continuer à réguler une erreur même si la fréquence de sortie ne peut pas être augmentée ou réduite, sélectionner [0] Inactif. Pour stopper la régulation d’une erreur lorsque la fréquence de sortie ne peut plus être ajustée, sélectionner [1] Actif.

|**Valeur par défaut :**|1 [Actif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|731|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Inactif|
|1|Actif|

### P 5.12.5.5 Temps de dérivée du PID

Utiliser ce paramètre pour saisir le temps de dérivée du contrôleur de process. Le différenciateur ne réagit pas à erreur constante. Il fournit un gain proportionnel à la vit. de modificat du signal de ret. de process. Si paramètre = 0 : différenciateur désactivé.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (0,00-20,00)|
|---|---|---|---|
|**Numéro de**|735|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.12.5.6 PID, limite gain diff.

<span id="page-180"></span>

Utiliser ce paramètre pour saisir une limite pour le gain différentiel. S’il n’y a pas de limite, le gain différentiel augmente en cas de changements rapides. Pour obtenir un gain différentiel pur gain différentielaux changements lents et un gain différentiel constant aux changements rapides, limiter le gain différentiel.

|**Valeur par défaut :**|5,0|**Type de paramètre :**|Plage (1,0-50,0)|
|---|---|---|---|
|**Numéro de**|736|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.12.5.7 Contrôle normal/inversé PID

Utiliser ce paramètre pour sélectionner le changement de fréquence de sortie en cas d’erreurs. Sélectionner [0] Normal pour que le contrôle de process augmente la fréquence de sortie lorsque l’erreur de process est positive. Sélectionner [1] Inverse pour réduire la fréquence de sortie lorsque l’erreur de process est positive.

|**Valeur par défaut :**|0 [Normal]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|730|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre :

|**Numéro de sélection**|**Nom de la sélection**|
|---|---|
|0|Normal|
|1|Inverse|

### P 5.12.5.8 Vit. de dém. PID

Utiliser ce paramètre pour saisir la vitesse du moteur à atteindre comme signal de démarrage du régulateur PID. À la mise sous tension, le variateur fonctionne en commande de vitesse en boucle ouverte. Lorsque la vitesse de démarrage du régulateur process PID est atteinte, le variateur commute sur régulateur PID.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-6000)|
|---|---|---|---|
|**Numéro de**|732|**Unité :**|tr/min|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.12.5.9 Largeur de bande sur réf.

Utiliser ce paramètre pour saisir la largeur de bande sur réf. Lorsque l’erreur PI (différence entre la référence et le retour) est supérieure à la valeur de ce paramètre, le bit d’état Sur réf. est défini sur 0.

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0-200)|
|---|---|---|---|
|**Numéro de**|739|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

## 7.6.11.4 Anticipation (indice de menu 5.12.6)

P 5.12.6.1 Facteur d’anticipation PID

<span id="page-181"></span>

Utiliser ce paramètre pour saisir le facteur d’anticipation du PID. Le facteur d’anticipation émet une fraction constante du signal de référence pour contourner le régulateur PID, si bien que ce dernier n’agit que sur la fraction restante du signal de commande. Cette fonction augmente la performance dynamique.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-200)|
|---|---|---|---|
|**Numéro de**|738|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

## 7.6.11.5 Mode veille (indice de menu 5.12.7)

La séquence lors du fonctionnement en mode veille en boucle ouverte [1] Vitesse est sélectionnée au P 5.12.7.1 Mode veille en mode process en boucle fermée

1. La vitesse du moteur est inférieure au P 5.12.7.8 Vitesse veille [Hz] et le moteur fonctionne depuis plus longtemps que le P 5.12.7.2 Tps de fct min.

2. Le variateur fait décélérer le moteur jusqu’au P 5.7.2 Vit. min. pour fonct. à l’arrêt [Hz].

3. Le variateur active le P 5.7.1 Fonction à l’arrêt. Le variateur est maintenant en mode veille.

4. Le variateur compare la consigne de vitesse au P 5.12.7.4 Vit. réveil [Hz] pour détecter une situation de réveil.

5. La consigne de vitesse est supérieure au P 5.12.7.4 Vit. réveil [Hz] et la condition de veille a duré plus longtemps que le P 5.12.7.3 Tps de veille min.. Le variateur est désormais sorti du mode veille.

6. Revenir à un contrôle de vitesse en boucle ouverte (vitesse du moteur accélérant jusqu’à la consigne de vitesse).

La séquence lors du fonctionnement en mode veille en boucle fermée [0] Ret. et vitesse est sélectionnée au P 5.12.7.1 Mode veille en mode process en boucle fermée

1. Lorsque l’erreur entre la référence et le signal de retour est supérieure au P 5.12.7.5 Différence réf/ret. réveil, et que la fréquence de sortie est inférieure à la vitesse en mode veille, le variateur passe en état de surpression. Si le P 5.12.7.6 Consign.surpres. n’est pas défini, le variateur passe en mode veille.

2. Après le P 5.12.7.7 Tps surpression max., le variateur fait décélérer le moteur jusqu’au P 5.7.2 Vit. min. pour fonct. à l’arrêt [Hz].

3. Le variateur active le P 5.7.1 Fonction à l’arrêt. Le variateur est maintenant en mode veille.

4. Lorsque l’erreur entre la référence et le signal de retour est supérieure au P 5.12.7.5 Différence réf/ret. réveil, et que la condition dure plus longtemps que le P 5.12.7.3 Tps de veille min., le variateur sort du mode veille.

5. Le variateur revient à la commande en boucle fermée.

La séquence lors du fonctionnement en mode veille en boucle fermée [2] Retour est sélectionnée au P 5.12.7.1 Mode veille en mode process en boucle fermée

1. Lorsque l’erreur entre la référence et le signal de retour est supérieure au P 5.12.7.5 Différence réf/ret. réveil, le variateur passe en état de surpression. Si le P 5.12.7.6 Consign.surpres. n’est pas défini, le variateur passe en mode veille.

2. Après le P 5.12.7.7 Tps surpression max., le variateur fait décélérer le moteur jusqu’au P 5.7.2 Vit. min. pour fonct. à l’arrêt [Hz].

3. Le variateur active le P 5.7.1 Fonction à l’arrêt. Le variateur est maintenant en mode veille.

4. Lorsque l’erreur entre la référence et le signal de retour est supérieure au P 5.12.7.5 Différence réf/ret. réveil, et que la condition dure plus longtemps que le P 5.12.7.3 Tps de veille min., le variateur sort du mode veille.

5. Le variateur revient à la commande en boucle fermée.

**REMARQUE**

Le mode veille n’est pas actif tant que la référence locale l’est (régler manuellement la vitesse à l’aide des boutons de navigation du panneau de commande). Ne fonctionne pas en mode local. La configuration à distance en boucle ouverte doit être effectuée avant de régler l’entrée/sortie en boucle fermée.

<span id="page-182"></span>

### P 5.12.7.1 Mode veille en mode process en boucle fermée

En cas de fonctionnement en mode veille, en boucle fermée process. Utiliser ce paramètre pour définir si le signal de retour est détecté pour passer en mode veille.

|**Valeur par défaut :**|0|**Type de paramètre :**<br>Sélection|
|---|---|---|
|**Numéro de**<br>**paramètre :**|2202|**Unité :**<br>–|
|**Type de données :**|enum|**Type d’accès :**<br>Lecture/écriture|
|**Numéro de**<br>**sélection**|**Nom de la sélection**|**Description de la sélection**|
|0|Ret. et vitesse|Le signal de retour est détecté avec la vitesse.|
|1|Vitesse|Le signal de retour n’est pas détecté, seule la vitesse en veille et le<br>temps sont contrôlés.|
|2|Retour|Seul le signal de retour est détecté.|

### P 5.12.7.2 Tps de fct min.

Régler la durée de fonctionnement minimale souhaitée pour le moteur après un ordre de démarrage (entrée digitale ou bus) avant l’accès au mode veille.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0-600)|
|---|---|---|---|
|**Numéro de**|2240|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.12.7.3 Tps de veille min.

Régler le temps de maintien minimum en mode veille. Ce réglage est prioritaire sur les conditions de réveil.

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0-600)|
|---|---|---|---|
|**Numéro de**|2241|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.12.7.4 Vit. réveil [Hz]

Ce paramètre est utilisé lorsque le P 5.4.2 Mod. exploitation est réglé sur boucle ouverte et que la référence de vitesse provient d’un contrôleur externe. Régler la vitesse de référence quand le mode veille est désactivé.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0-4000)|
|---|---|---|---|
|**Numéro de**|2243|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.12.7.5 Différence réf/ret. réveil

Ce paramètre est utilisé lorsque le P 5.4.2 Mod. exploitation est réglé sur boucle fermée process. Régler la chute de pression admissible en pourcentage de la consigne de pression (Pset) avant d’annuler le mode veille.

<span id="page-183"></span>

|**Valeur par défaut :**|10|**Type de paramètre :**|Plage (0-100)|
|---|---|---|---|
|**Numéro de**|2244|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

### P 5.12.7.6 Consign.surpres.

Ce paramètre est utilisé lorsque le P 5.4.2 Mod. exploitation est réglé sur boucle fermée process. Dans les systèmes avec contrôle permanent de la pression par exemple, il est avantageux d’augmenter la pression du système avant l’arrêt du moteur. Le temps d’arrêt du moteur est alors allongé, ce qui évite d’arrêter/démarrer fréquemment. Régler la surpression/température en pourcentage du point de consigne de la pression (Pset)/température avant d’accéder au mode veille. Si le réglage équivaut à 5 %, la pression de suralimentation correspond à Pset*1,05. Il est possible d’utiliser des valeurs négatives, par exemple pour le contrôle de la tour de refroidissement où un changement négatif est nécessaire.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (-100-100)|
|---|---|---|---|
|**Numéro de**|2245|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|int8|**Type d’accès :**|Lecture/écriture|

### P 5.12.7.7 Tps surpression max.

Ce paramètre est utilisé lorsque le P 5.4.2 Mod. exploitation est réglé sur boucle fermée process. Définir la durée maximale du mode de surpression. Si le temps défini est dépassé, le variateur n’attend pas que la pression de suralimentation définie soit atteinte et passe en mode veille.

|**Valeur par défaut :**|60|**Type de paramètre :**|Plage (0-600)|
|---|---|---|---|
|**Numéro de**|2246|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.12.7.8 Vitesse veille [Hz]

Régler la vitesse en veille. Lorsque la vitesse du variateur est inférieure à la vitesse en veille, le variateur passe en mode veille.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-4000)|
|---|---|---|---|
|**Numéro de**|2247|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.12.7.9 Délai tempo. veille

Régler la durée pendant laquelle le moteur attend avant de passer en mode veille lorsque la condition d’accès au mode veille est satisfaite.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-3600)|
|---|---|---|---|
|**Numéro de**|2248|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.12.7.10 Retard au réveil

<span id="page-184"></span>

Régler la durée pendant laquelle le moteur attend avant de sortir du mode veille lorsque la condition de réveil est satisfaite.

|**Valeur par défaut :**|0|**Type de paramètre :**|Plage (0-3600)|
|---|---|---|---|
|**Numéro de**|2249|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|
