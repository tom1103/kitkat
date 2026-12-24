# 7.6.10 Commande de frein mécanique (indice de menu 5.11)

### P 5.11.1 Vit. fermeture frein

Utiliser ce paramètre pour régler la fréquence du moteur à l’activation du frein mécanique, en présence d’une condition d’arrêt.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (0,0-400,0)|
|---|---|---|---|
|**Numéro de**|222|**Unité :**|Hz|
|**paramètre :**||||
|**Type de données :**|uint16|**Type d’accès :**|Lecture/écriture|

### P 5.11.2 Temporisation de fermeture frein

Utiliser ce paramètre pour saisir la temporisation du freinage en roue libre après la rampe de décélération. L’arbre est maintenu à vitesse nulle avec couple de maintien complet. S’assurer que le frein mécanique a verrouillé la charge avant le passage du moteur en mode roue libre.

|**Valeur par défaut :**|0,0|**Type de paramètre :**|Plage (0,0-5,0)|
|---|---|---|---|
|**Numéro de**|223|**Unité :**|s|
|**paramètre :**||||
|**Type de données :**|uint8|**Type d’accès :**|Lecture/écriture|

![](../../_img/p0175-17.png){width=720px}

<span id="page-176"></span>

#### P 5.11.3 Activation courant frein

Utiliser ce paramètre pour régler le courant du moteur de déclenchement du frein mécanique, en présence d’une condition de démarrage. La limite supérieure est spécifiée au P 2.1.5 Limite de courant de sortie.

|**Valeur par défaut :**|0,00|**Type de paramètre :**|Plage (0,00-100,00)|
|---|---|---|---|
|**Numéro de**|220|**Unité :**|A|
|**paramètre :**||||
|**Type de données :**|uint32|**Type d’accès :**|Lecture/écriture|

**REMARQUE**

Lorsque la sortie de commande de frein mécanique est sélectionnée alors qu’aucun frein mécanique n’est raccordé, la fonction ne marche pas à la valeur par défaut en raison du courant du moteur trop faible.

#### P 5.11.4 Frein méc. av. changement sens

Utiliser ce paramètre pour choisir si le frein mécanique doit être utilisé dans les changements de sens. Sélectionner [1] Actif si le frein mécanique doit être engagé lorsque l’arbre change de sens. La vitesse à laquelle le frein mécanique s’engage est sélectionnée au P 5.11.1 Vit. fermeture frein.

|**Valeur par défaut :**|0 [Inactif]|**Type de paramètre :**|Sélection|
|---|---|---|---|
|**Numéro de**|239|**Unité :**|–|
|**paramètre :**||||
|**Type de données :**|enum|**Type d’accès :**|Lecture/écriture|

Voici les sélections du paramètre :

**Numéro de sélection Nom de la sélection** 0 Inactif 1 Actif 2 Actif avec retard du démarrage
