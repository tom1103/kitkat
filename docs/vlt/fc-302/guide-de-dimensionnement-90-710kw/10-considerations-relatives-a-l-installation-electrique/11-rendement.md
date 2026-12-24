# 10.11 Rendement

### Rendement du variateur (ηVLT)

La charge du variateur a peu d’influence sur son rendement. En général, le rendement résultant de la fréquence nominale du moteur fM,N est identique, que le moteur développe un couple nominal sur l'arbre de 100 % ou de 75 %, avec une charge partielle.

Le rendement du variateur n'est pas modifié même si d'autres caractéristiques U/f sont sélectionnées. Ces dernières affectent cependant le rendement du moteur.

Le rendement baisse légèrement lorsque la fréquence de commutation est réglée sur une valeur supérieure à 5 kHz. Le rendement baisse également un peu en présence d'une tension secteur de 480 V ou d'un câble du moteur dont la longueur dépasse 30 m (98 pi).

### Calcul du rendement du variateur

Calculer le rendement du variateur à différentes vitesses et charges selon l'Illustration 10.16. Le facteur de ce graphique doit être multiplié par le facteur de rendement spécifique répertorié dans les tableaux de spécifications au chapitre 7.1 Données électriques, 380-500 V et au chapitre 7.2 Données électriques, 525-690 V.

![](../_img/p0164-18.png){width=301px}

*Illustration 10.16 Courbes de rendement typique*

Exemple : prenons comme hypothèse un variateur de fréquence 160 kW, 380-480/500 V CA avec une charge de 25 % à 50 % de la vitesse. L'Illustration 10.16 indique 0,97 ; le rendement nominal d'un variateur 160 kW est de 0,98. Le rendement réel est donc : 0,97 x 0,98 = 0,95.

### Rendement du moteur (ηMOTEUR)

Le rendement d'un moteur raccordé à un variateur est lié au niveau de magnétisation. D'une manière générale, on peut dire que ce rendement est comparable à celui qui résulte d'une exploitation alimentée par le secteur. Le rendement du moteur dépend de son type.

Dans la plage de 75 à 100 % du couple nominal, le rendement du moteur est pratiquement constant dans le cas d'une exploitation avec le variateur et avec l'alimentation directe sur secteur.

Lorsque l'on utilise des petits moteurs, l'influence de la caractéristique U/f sur le rendement est marginale, mais avec des moteurs de 11 kW (15 HP) et plus, les avantages sont significatifs.

La fréquence de commutation n'affecte généralement pas le rendement des petits moteurs. Le rendement des moteurs à partir de 11 kW (15 HP) est amélioré (1-2 %), puisque la sinusoïde du courant du moteur est presque parfaite à fréquence de commutation élevée.

<span id="page-165"></span>

### Rendement du système ( η SYSTÈME)

Pour calculer le rendement du système, multiplier le rendement du variateur (ηVLT) par le rendement du moteur (ηMOTEUR) :

Quand un transistor est activé dans le pont de l'onduleur, la tension appliquée au moteur augmente selon un rapport dU/dt dépendant du câble du moteur (type, section, longueur, blindé ou non) et de l'inductance.

ηSYSTÈME = ηVLT x ηMOTEUR
