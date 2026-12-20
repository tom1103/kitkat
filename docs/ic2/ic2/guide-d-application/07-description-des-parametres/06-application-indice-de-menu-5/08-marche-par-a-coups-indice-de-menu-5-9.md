# 7.6.8 Marche par à-coups (indice de menu 5.9)

### P 5.9.1 Tps rampe Jog.

Utiliser ce paramètre pour saisir le temps de la rampe de jogging, c.-à-d. le temps de décélération/accélération entre 0 Hz et la fréquence nominale du moteur P 4.2.2.4 Fréquence nominale. S’assurer que le courant de sortie qui en résulte, nécessaire pour le temps de la rampe de jogging donné, ne dépasse pas la limite de courant définie au P 2.7.1 Limite de courant.

|**Valeur par défaut :**|Dépend de la taille|**Type de paramètre :**|Plage (0,01-3600,00)|
|---|---|---|---|
|**Numéro de**|380|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0173-11.png){width=682px}

**Illustration 79: Tps rampe Jog.**

<span id="page-174"></span>

### P 5.9.2 Référence Jog

Utiliser ce paramètre pour définir la vitesse de jogging. La vitesse de jogging est la fréquence de sortie fixe à laquelle le variateur de fréquence tourne lorsque la fonction Jogging est activée.

|**Valeur par défaut :**|5,0|**Type de paramètre :**|Plage (0,0-500,0)|
|---|---|---|---|
|**Numéro de**|311|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|
