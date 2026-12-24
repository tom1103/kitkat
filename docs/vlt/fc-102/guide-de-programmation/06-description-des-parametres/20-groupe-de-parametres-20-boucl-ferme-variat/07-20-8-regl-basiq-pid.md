# 6.20.7 20-8* Régl. basiq. PID

Ce groupe de paramètres permet de configurer l’exploitation de base du contrôleur du PID, y compris :

- Réponse au retour supérieure ou inférieure à la consigne.

- Vitesse à laquelle le contrôleur commence à fonctionner.

- Lorsque le contrôleur indique que le système a atteint la consigne.

### 20-81 Contrôle normal/inversé PID

|Valeur par défaut :|[0] Normal|Type de paramètre :<br>Option|
|---|---|---|
|Process :|Tous les process|Indice de conversion :<br>–|
|Type de données :|Uint8|Changement pendant<br>l’exploitation :<br>Vrai|
|**Option**|**Nom**|**Description**|
|[0]*|Normal|La fréquence de sortie du variateur diminue lorsque le retour<br>est supérieur à la référence de consigne. Ce comportement<br>est courant pour les applications de pompe et de ventilateur à<br>alimentation pressostatique.|
|[1]|Inverse|La fréquence de sortie du variateur augmente lorsque le retour<br>est supérieur à la référence de consigne. Ce comportement est<br>courant pour les applications de refroidissement à commande de<br>température, telles que les tours de refroidissement.|

<span id="page-466"></span>

### 20-82 Vit.dém. PID [tr/mn]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à par. 4-13 [tr/min]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|67|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Ce paramètre est uniquement visible si le paramètre 0-02 Unité vit. mot. est réglé sur [0] Tr/min.

Au premier démarrage du variateur, celui-ci accélère d’abord jusqu’à sa fréquence de sortie en mode boucle ouverte, conformément à la rampe d’accélération active. Lorsque la fréquence de sortie programmée est atteinte, le variateur passe automatiquement en mode boucle fermée et le contrôleur du PID commence à fonctionner. Ce réglage est utile dans les applications qui nécessitent une accélération rapide à une vitesse minimum au démarrage.

### 20-83 Vit.de dém. PID [Hz]

|Valeur par défaut :|Dépend de la taille|Type de paramètre :|Plage, 0 à par. 4-14 [Hz]|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|-1|
|Type de données :|Uint16|Changement pendant<br>l’exploitation :|Vrai|

**REMARQUE**

Ce paramètre est uniquement visible si le paramètre 0-02 Unité vit. mot. est réglé sur [1] Hz.

Au premier démarrage du variateur, celui-ci accélère d’abord jusqu’à sa fréquence de sortie en mode boucle ouverte, conformément à la rampe d’accélération active. Lorsque la fréquence de sortie programmée est atteinte, le variateur passe automatiquement en mode boucle fermée et le contrôleur du PID commence à fonctionner. Ce réglage est utile dans les applications qui nécessitent une accélération rapide à une vitesse minimum au démarrage.

### 20-84 Largeur de bande sur réf.

|Valeur par défaut :|5 %|Type de paramètre :|Plage, 0 à 200 %|
|---|---|---|---|
|Process :|Tous les process|Indice de conversion :|0|
|Type de données :|Uint8|Changement pendant|Vrai|
|||l’exploitation :||

Lorsque la différence entre le retour et la référence de consigne est inférieure à la valeur de ce paramètre, l’affichage du variateur indique _F.sur réf_ . Cet état peut être communiqué en externe en programmant la fonction d’une sortie digitale sur [8] F.sur réf/pas avert. De plus, pour la communication série, le bit d’état Sur réf du mot d’état du variateur est élevé (valeur = 1). La _Largeur de bande sur réf._ est calculée en pourcentage de la référence de consigne.
