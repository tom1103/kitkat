# 6.3.10 1-8* Réglages arrêts

### 1-80 Fonction à l’arrêt

|Valeur par défaut :|[0] Roue libre|Type de paramètre :|Option|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|–|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Sélectionner la fonction du variateur après une commande d’arrêt ou après décélération de la vitesse jusqu’aux réglages effectués dans le paramètre 1-81 Vit. min. pour fonct. à l’arrêt [tr/min]. Les sélections disponibles dépendent du paramètre 1-10 Construction moteur :

- [0] Asynchrone :

   - ¢ [0] Roue libre

   - ¢ [1] DC hold

   - ¢ [2] Test moteur, avertis.

   - ¢ [6] Test moteur, alarme

- [1] PM, SPM non saillant :

   - ¢ [0] Roue libre

|**Option**|**Nom**|**Description**|
|---|---|---|
|[0]*|Roue libre|Laisse le moteur en fonctionnement libre. Le moteur est<br>déconnecté du variateur.|
|[1]|Maint./préch.mot. CC|Applique au moteur un courant de maintien CC (voir leparamètre<br>2-00 I maintien/préchauff.CC).|
|[2]|Test moteur, avertis.|Le variateur émet un avertissement s’il manque une ou plusieurs<br>phases moteur.|
|[6]|Test moteur, alarme|Le variateur émet une alarme s’il manque une ou plusieurs phases<br>moteur.|

### 1-81 Vit. min. pour fonct. à l’arrêt [tr/min]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 600 tr/min|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la vitesse à laquelle le paramètre 1-80 Fonction à l’arrêt doit être activé.

<span id="page-112"></span>

### 1-82 Vit. min. pour fonct. à l’arrêt [Hz]

|Défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 20,0 Hz|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

Régler la fréquence de sortie à laquelle le paramètre 1-80 Fonction à l’arrêt est activé.

### Arrêt à vitesse moteur limite basse

Au paramètre 4-11 Vit. mot., limite infér. [tr/min] et au paramètre 4-12 Vitesse moteur limite basse [Hz], il est possible de définir une vitesse minimale pour le moteur afin d’assurer une distribution d’huile correcte. Dans certains cas, p. ex. en fonctionnement en limite de courant en raison d’un défaut au niveau du compresseur, la vitesse de sortie du moteur peut descendre en dessous de la limite basse de vitesse moteur. Pour éviter tout dégât du compresseur, il est possible de régler une limite d’arrêt. Si la vitesse du moteur chute en dessous de cette limite, le variateur s’arrête et émet une alarme (A49). Le reset aura lieu conformément à la fonction sélectionnée au paramètre 14-20 Mode reset.

Si l’arrêt doit avoir lieu à une vitesse exacte (tr/min), régler le paramètre 0-02 Unité vit. mot. sur Tr/min et utiliser la compensation du glissement, qui peut être définie au paramètre 1-62 Comp. gliss.

**REMARQUE**

Pour obtenir la meilleure précision possible avec la compensation du glissement, effectuer une adaptation automatique au moteur (AMA). Activer l’AMA dans le paramètre 1-29 Adaptation auto. au moteur (AMA).

**REMARQUE**

L’arrêt n’est pas actif en cas d’utilisation d’une commande d’arrêt normale ou en roue libre.

### 1-86 Arrêt vit. basse [tr/min]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à paramètre 4-13<br>Vit.mot., limite supér. [tr/min]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Ce paramètre est uniquement disponible si le paramètre 0-02 Unité vit. mot. est réglé sur [11] Tr/min.

Saisir la limite basse correspondant à la vitesse du moteur à laquelle le variateur s’arrête. Si la valeur est 0, la fonction n’est pas active. Si à tout moment après le démarrage (ou pendant un arrêt), la vitesse chute en dessous de la valeur de ce paramètre, le variateur s’arrête avec l’ _alarme 49, Limite Vit_ .

### 1-87 Arrêt vit. basse [Hz]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 àparamètre 4-14|
|---|---|---|---|
||||Vitesse moteur limite haute [Hz]|
|Process :|Tous les process|Indice de conversion :|-1|

<span id="page-113"></span>

|Type de données :<br>Uint16|Changement pendant|Vrai|
|---|---|---|
||l’exploitation :||

**REMARQUE**

Ce paramètre est uniquement disponible si le paramètre 0-02 Unité vit. mot. est réglé sur [1] Hz.

Saisir la limite basse correspondant à la vitesse du moteur à laquelle le variateur s’arrête. Si la valeur est 0, la fonction n’est pas active. Si à tout moment après le démarrage (ou pendant un arrêt), la vitesse chute en dessous de la valeur de ce paramètre, le variateur s’arrête avec l’ _alarme 49, Limite Vit_ .
