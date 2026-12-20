# 6.6.13 Commande de frein mécanique (indice de menu 5.12)

## 6.6.13.1 Vue d’ensemble de la commande de frein mécanique

Cette fonction contrôle l’ouverture et la fermeture du frein mécanique et assure une transition fluide de la charge entre le variateur et le frein mécanique. Le frein mécanique maintient la charge lorsque le variateur est à l’arrêt. Le frein mécanique peut être fermé ou desserré en contrôlant le couple, la vitesse et la position. Cette fonctionnalité prend en charge les types de charge suivants :

- **Charge unidirectionnelle :** Généralement utilisée dans les cas de figure où la charge se déplace dans le même sens, comme dans les applications de convoyeurs, de treuils ou de ponts roulants.

- **Charge bidirectionnelle :** Généralement utilisée dans les cas de figure où le sens de la charge est inconnu au démarrage, par exemple dans les applications chariot élévateur.

La commande de frein mécanique prend en charge les fonctions suivantes :

- 2 voies pour le signal de retour du frein mécanique afin d'assurer une plus grande protection contre les comportements imprévus suite à une rupture de câble.

- Surveillance du signal de retour du frein mécanique tout au long du cycle. Cela permet de protéger le frein mécanique, en particulier si plusieurs variateurs sont raccordés au même arbre.

- L'absence de rampe d'accélération jusqu'au signal de retour confirme que le frein mécanique est ouvert.

- Contrôle de charge amélioré à l'arrêt. Si la valeur de temporisation est trop faible, un avertissement est émis et le couple ne peut pas suivre une rampe de décélération.

- La transition lorsque le moteur reprend la charge du frein peut être configurée. Il est possible d’augmenter la valeur du paramètre Release Bandwidth pour minimiser le mouvement.

Pour parvenir à une transition en douceur, passer de la commande de vitesse à la commande de position pendant le changement.

#### Démarrage avec frein mécanique

- Le moteur doit être amorcé en appliquant progressivement un couple de maintien contre le frein, de sorte que l’étape de couple soit minimisée lorsque le frein est desserré.

- Lorsque le couple configuré est appliqué et que le temps d’amorçage est écoulé, le frein est desserré. Le couple et le temps d’amorçage sont définis via les paramètres 5.12.2.2 Brake Priming Torque et 5.12.2.4 Brake Priming Time. Après l’amorçage, le frein est desserré.

- Il existe une temporisation physique entre le desserrage électrique du frein et le desserrage physique du frein. C’est ce que l’on appelle le délai de déclenchement du frein, défini via le paramètre 5.12.2.6 Brake Release Time. Lorsque cela se produit, la charge est transférée instantanément du frein mécanique vers le moteur.

#### Arrêt avec frein mécanique

- Au moment de l’arrêt, la commande de frein mécanique surveille la vitesse du moteur et effectue une rampe de décélération jusqu’à la vitesse 0 pour fermer le frein.

- Lorsque la vitesse de fermeture est atteinte, le frein s’active et le moteur se maintient à une vitesse nulle tandis que le frein se referme.

- Lorsque le frein est fermé, le couple suit une rampe de décélération jusqu’à 0, déplaçant progressivement la charge du moteur vers le frein.

Les images suivantes représentent les différentes fonctions de la commande de frein mécanique.

<span id="page-243"></span>

![](../../_img/p0243-02.png){width=682px}

*Illustration 76: Commande de frein mécanique sans maintien*

**Illustration 77: Commande de frein mécanique avec maintien**

Les caractéristiques suivantes font partie de la commande de frein mécanique :

- **Contrôle par :** Commande de frein via une sortie digitale et un relais.

- **Optimisation :** S’adapte automatiquement à la construction du moteur et au principe de contrôle.

- **Signal de retour :** Prend en charge le retour de freinage numérique pour les boucles ouverte et fermée, ce qui permet d’assurer un contrôle et une surveillance plus rapidement.

- Configuration utilisateur de la commande de frein mécanique via les paramètres.

   - ¢ Entrées digitales pour retour de freinage

   - ¢ Temporisations pour l’ouverture et la fermeture en cas d’utilisation du retour de freinage

   - ¢ Sortie digitale/relais pour le frein mécanique

<span id="page-244"></span>

- ¢ Temps et sens du couple appliqué pour l’engagement ou le désengagement du frein mécanique

- ¢ Temps d’ouverture et de fermeture du frein mécanique

- ¢ Délai de maintien

- ¢ Vitesse de fermeture du frein

- ¢ Tempo. amorçage

**REMARQUE :** La commande de frein mécanique fonctionne en mode FVC+.

## 6.6.13.2 État Commande frein mécanique (indice de menu 5.12.1)

### P 5.12.1.1 Mot d’état frein mécanique

Affiche le mot d’état du frein mécanique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (\* à \*)|
|---|---|---|---|
|**Numéro de**|3016|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|WORD|**Type d’accès :**|Lecture seule|

### P 5.12.1.2 État du frein mécanique

Indique l’état du contrôleur de frein mécanique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 32767)|
|---|---|---|---|
|**Numéro de**|3017|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|INT|**Type d’accès :**|Lecture seule|

### P 5.12.1.3 Temps d'ouverture du frein détecté

Indique le temps écoulé entre le relâchement du frein et la détection du changement de charge, lorsque le moteur reprend la charge du frein mécanique.

|**Valeur par défaut :**|NA|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|3041|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture seule|

## 6.6.13.3 Commande de glissement du frein mécanique

La commande de glissement du frein mécanique détecte si l’arbre moteur se déplace lorsque le frein mécanique est appliqué et réagit par une réponse configurable. Cette fonction est utilisée, par exemple, pour contrôler le glissement du frein dans les applications de levage et de pont roulant.

La commande de glissement du frein mécanique peut être utilisée seulement en boucle fermée avec le principe de contrôle FVC+ et la configuration du codeur.

La commande de glissement du frein mécanique est configurée avec les paramètres de réglages du frein 5.12.2.21 Brake Slip Detection Response et 5.12.2.22 Brake Slip Limit.

<span id="page-245"></span>

## 6.6.13.4 Réglages du frein (indice de menu 5.12.2)

### P 5.12.2.1 Sortie de frein

Sélectionner la borne de sortie destinée au contrôle du frein mécanique.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>3007|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/Écriture conditionnelle|

### P 5.12.2.2 Couple d’amorçage du frein

Configurer le couple à appliquer contre le frein mécanique pendant l'amorçage avant d'ouvrir le frein.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 200)|
|---|---|---|---|
|**Numéro de**|3012|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.3 Sens d’amorçage du frein

Sélectionner le sens du couple appliqué pendant l'amorçage avant d'ouvrir le frein.

|**Valeur par défaut :**|0 (Sens horaire)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|3001|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Clockwise|Le couple de maintien est appliqué dans le sens horaire avant<br>l’ouverture du frein.|
|1|Sens antihoraire|Le couple de maintien est appliqué dans le sens inverse des<br>aiguilles d’une montre avant d’ouvrir le frein.|
|2|Sens de référence|Le couple de maintien est appliqué dans la même direction que la<br>référence avant l’ouverture du frein.|

### P 5.12.2.4 Temps d’amorçage du frein

Configurer le temps d'amorçage.

|**Valeur par défaut :**|0,2|**Type de paramètre :**|Plage (0 à 5)|
|---|---|---|---|
|**Numéro de**|3000|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.5 Délai temps amorçage du frein

Configurer le délai à respecter avant de générer un avertissement si l’amorçage ne peut pas être finalisé.

<span id="page-246"></span>

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (2 à 10)|
|---|---|---|---|
|**Numéro de**|3006|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.6 Temps d’ouverture du frein

Configurer le temps nécessaire du frein mécanique pour l’ouverture et le relâchement de la charge.

|**Valeur par défaut :**|0,5|**Type de paramètre :**|Plage (0.1 à 30)|
|---|---|---|---|
|**Numéro de**|3003|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.7 Entrée frein ouvert

Sélectionner la borne d’entrée pour un signal d’indication d’ouverture du frein mécanique.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>3010|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.8 Temps de maintien

Configurer le temps de maintien. Le temps de maintien correspond à la durée pendant laquelle le variateur maintient la charge avant la fermeture du frein mécanique pour permettre un redémarrage instantané.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 60)|
|---|---|---|---|
|**Numéro de**|3013|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.9 Vit. fermeture frein

Configurer la vitesse d’activation du frein (borne de commande basse).

|**Valeur par défaut :**|5|**Type de paramètre :**|Plage (0 à 25)|
|---|---|---|---|
|**Numéro de**|3002|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.10 Temporisation de fermeture frein

Configurer le temps nécessaire à la fermeture et au maintien de la charge du frein mécanique.

|**Valeur par défaut :**|0,5|**Type de paramètre :**|Plage (0.1 à 30)|
|---|---|---|---|
|**Numéro de**|3004|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.11 Entrée frein fermé

<span id="page-247"></span>

Sélectionner la borne d’entrée pour un signal de fermeture du frein mécanique.

|**Valeur par défaut :**<br>–|**Type de paramètre :**|Sélection|
|---|---|---|
|**Numéro de**<br>3011|**Unité :**|–|
|**paramètre :**|||
|**Type de données :**<br>UINT|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.12 Temps de désengagement du frein

Configurer la durée entre la fermeture du frein et le relâchement du couple de maintien.

|**Valeur par défaut :**|0,2|**Type de paramètre :**|Plage (0 à 5)|
|---|---|---|---|
|**Numéro de**|3005|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.13 Largeur de bande ouverture du frein

Configurer la largeur de bande du contrôle d'ouverture.

|**Valeur par défaut :**|100|**Type de paramètre :**|Plage (0 à 10000)|
|---|---|---|---|
|**Numéro de**|3015|**Unité :**|%|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

### P 5.12.2.15 Fermeture immédiate du frein en cas de défaut

Permet la fermeture immédiate du frein en cas de défaut. Certains défauts provoquent la décélération jusqu’à zéro. Si ce n’est pas le cas, le frein attend que la vitesse soit suffisamment basse.

|**Valeur par défaut :**|1 (Activé)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|3040|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|BOOL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0247-13.png){width=362px}

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Désactivé|Désactive la fonction.|
|1|Activée|Active cette fonction.|

### P 5.12.2.20 Temps d’erreur de retour état du frein

Configurer le temps de surveillance de l’erreur de retour de freinage. L’erreur est déclenchée si le(s) retour(s) d’ouverture ou de fermeture du frein diffère(nt) du signal de commande pendant le temps défini. La surveillance démarre lorsque la commande d’ouverture ou de fermeture du frein est envoyée ou lorsqu’au moins un signal de retour change d’état.

|**Valeur par défaut :**|–|**Type de paramètre :**|Plage (0 à 30)|
|---|---|---|---|
|**Numéro de**|3043|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0247-19.png){width=701px}

<span id="page-248"></span>

### P 5.12.2.21 Réponse de détection de glissement de frein

Sélectionner la réponse à un glissement de frein détecté.

|**Valeur par défaut :**|1 (Avertissement)|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|3031|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|UINT|**Type d’accès :**|Lecture/écriture|

Voici les sélections pour le paramètre.

|**Numéro de**|**Nom de la sélection**|**Description de la sélection**|
|---|---|---|
|**sélection**|||
|0|Off|Cette caractéristique est désactivée.|
|1|Avertissement|Le variateur émet un avertissement.|
|2|Mode de rattrapage|Le mode de rattrapage maintient la charge en place lorsqu’une<br>erreur de glissement du frein est détectée.|

### P 5.12.2.22 Limite de glissement du frein

Configurer l’angle du glissement de frein maximal autorisé.

|**Valeur par défaut :**|60|**Type de paramètre :**|Plage (0 à 3600)|
|---|---|---|---|
|**Numéro de**|3030|**Unité :**|°|
|**paramètre :**||||
|**Type de données :**|REAL|**Type d’accès :**|Lecture/écriture|
