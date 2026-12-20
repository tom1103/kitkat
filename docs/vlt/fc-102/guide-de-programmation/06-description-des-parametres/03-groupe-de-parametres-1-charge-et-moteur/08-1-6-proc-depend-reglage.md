# 6.3.8 1-6* Proc.dépend. Réglage

### 1-60 Comp.charge à vit.basse

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 300 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Le paramètre 1-60 Comp.charge à vit.basse n’a d’effet que lorsque le paramètre 1-10 Construction moteur = [0] Asynchrone.

<span id="page-104"></span>

Saisir la valeur en % pour compenser la tension en fonction de la charge quand le moteur tourne à faible vitesse et obtenir une caractéristique U/f optimale. La taille du moteur détermine la plage de fréquences à laquelle ce paramètre est actif.

#### Taille du moteur [kW]

![](../../_img/p0104-03.png){width=689px}

![](../../_img/p0104-04.png){width=682px}

**Illustration 35: Comp.charge à vit.basse**

### 1-61 Compens. de charge à vitesse élevée

|Valeur par défaut :|100 %|Type de paramètre :|Plage, 0 à 300 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Le paramètre 1-61 Compens. de charge à vitesse élevée n’a d’effet que lorsque le paramètre 1-10 Construction moteur = [0] Asynchrone.

Saisir la valeur en % pour compenser la tension en fonction de la charge quand le moteur tourne à vitesse élevée et obtenir la caractéristique U/f optimale. La taille du moteur détermine la plage de fréquences à laquelle ce paramètre est actif.

|**Taille du moteur**|**Inversion**|
|---|---|
|0,25 à 7,5 kW|> 10 Hz|
|11 à 45 kW|>5 Hz|
|55 à puissance maximaleHz taille kW|>3 à 4|

### 1-62 Comp. gliss.

|Valeur par défaut :|0 %|Type de paramètre :|Plage, -500 à 500 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Int16|Changement pendant|Vrai|
|||l’exploitation :||

![](../../_img/p0104-14.png){width=701px}

<span id="page-105"></span>

**REMARQUE**

Le paramètre 1-62 Comp. gliss. n’a d’effet que lorsque le paramètre 1-10 Construction moteur = [0] Asynchrone.

Saisir la valeur en % de la compensation du glissement pour corriger les tolérances inhérentes à la valeur nM,N. La compensation du glissement se calcule automatiquement à partir de la vitesse nominale du moteur nM,N. La compensation du glissement est calculée automatiquement en utilisant la vitesse nominale du moteur nM,N.

### 1-63 Cste tps comp.gliss.

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0,05 à 5 s|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-2|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Le paramètre 1-63 Cste tps comp.gliss. n’a d’effet que lorsque le paramètre 1-10 Construction moteur = [0] Asynchrone.

Saisir le temps de réaction de la compensation du glissement. Une valeur élevée se traduit par une réaction lente, une valeur basse par une réaction rapide. Allonger ce temps si des résonances interviennent à basses fréquences.

### 1-64 Amort. résonance

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à 500 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Le _paramètre 1-64 Amort. résonance_ n’a d’effet que lorsque le _paramètre 1-10 Construction moteur_ = _[0] Asynchrone_ .

Saisir la valeur d’atténuation des résonances. Régler le paramètre 1-64 Amort. résonance et le paramètre 1-65 Tps amort.resonance pour éliminer les problèmes de résonance à haute fréquence. Pour réduire l’oscillation des résonances, augmenter la valeur du paramètre 1-64 Amort. résonance.

### 1-65 Tps amort.résonance

|Valeur par défaut :|5 ms|Type de paramètre :|Plage, 1 à 50 ms|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-3|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

**REMARQUE**

Le paramètre 1-65 Tps amort.resonance n’a d’effet que lorsque le paramètre 1-10 Construction moteur = [0] Asynchrone.

Régler le paramètre 1-64 Amort. résonance et le paramètre 1-65 Tps amort.resonance pour éliminer les problèmes de résonance à haute fréquence. Saisir la constante de temps permettant une atténuation maximale.

<span id="page-106"></span>

### 1-66 Courant min. à faible vitesse

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 1 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Si le paramètre 40-50 Flux Sensorless Model Shift est réglé sur [0] Inactif, ce paramètre est ignoré.

Saisir le courant du moteur minimal à faible vitesse, voir le paramètre 1-53 Changement de modèle fréquence. L’augmentation de ce courant améliore le couple du moteur à basse vitesse. Le paramètre 1-66 Courant min. à faible vitesse est activé lorsque le paramètre 1-00 Mode Config. est réglé sur [0] Boucle ouverte uniquement. Le variateur fonctionne avec un courant constant pour des vitesses inférieures à 10 Hz. Pour des vitesses supérieures à 10 Hz, le modèle de flux du moteur dans le variateur contrôle le moteur. Le _paramètre 4-16 Mode moteur limite couple_ et/ou le _paramètre 4-17 Mode générateur limite couple_ règlent automatiquement le paramètre 1-66 Courant min. à faible vitesse. Le paramètre dont la valeur est la plus élevée règle le paramètre 1-66 Courant min. à faible vitesse. Le réglage de courant du paramètre 1-66 Courant min. à faible vitesse comprend la composante couple et la composante courant de magnétisation. **Exemple :** Régler le paramètre 4-16 Mode moteur limite couple à 100 % et le paramètre 4-17 Mode générateur limite couple à 60 %. Le paramètre 1-66 Courant min. à faible vitesse se règle automatiquement sur environ 127 %, selon la taille du moteur.

### 1-67 Type de charge

|Réglage par défaut :|[0] Charge passive|Type de paramètre :<br>Option|
|---|---|---|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]*|Charge passive|Pour convoyeurs, ventilateurs et applications de pompage.|
|[1]|Charge active|Pour les applications de levage. Cette option permet au variateur<br>d’accélérer à partir de 0 tr/min. Lorsque[1] Charge activeest<br>sélectionné, régler leparamètre 1-66 Courant min. à faible vitesse<br>à un niveau correspondant au couple maximal.|

1-68 Inertie min.

|Valeur par défaut :|0 kgm|Type de paramètre :|Plage, 0,0000<br>à10000,0000 kgm<sup>2</sup>|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-4|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

Saisir l’inertie du moteur pour obtenir une meilleure valeur de couple et par conséquent une meilleure estimation du couple mécanique sur l’arbre. Disponible en principe de contrôle de flux uniquement.

### 1-69 Inertie maximale

|Valeur par défaut :<br>Dépend de la taille|Type de paramètre :|Plage, 0000 à 10000,0000 kgm<sup>2</sup>|
|---|---|---|

<span id="page-107"></span>

|Process :|Tous les process|Indice de conversion :|-4|
|---|---|---|---|
|Type de données :|Uint32|Changement pendant<br>l’exploitation :|Faux|

**REMARQUE**

Ce paramètre ne peut pas être réglé lorsque le moteur est en marche.

L’inertie du système et le paramètre 7-08 Facteur d’anticipation PID vitesse sont utilisés pour calculer l’anticipation d’accélération du contrôleur du PID de vitesse. Une mesure automatique de l’inertie du système et le réglage de ce paramètre sont activés en réglant le paramètre sur 0. L’inertie du système est calculée après le premier cycle de fonctionnement avec des données suffisantes et le paramètre est défini automatiquement après l’arrêt. La fonction est uniquement active lorsque le paramètre 1-01 Principe Contrôle Moteur est réglé sur [2] Flux ss retour. Accélérer jusqu’à au moins la fréquence de changement de modèle (paramètre 1-53 Changement de modèle fréquence) + 10 Hz et décélérer pour produire un résultat. La mesure est possible en mode vitesse, position ou synchronisation.
