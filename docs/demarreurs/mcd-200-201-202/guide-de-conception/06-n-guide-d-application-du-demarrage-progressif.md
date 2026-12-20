# n Guide d ' application du démarrage progressif

<span id="page-23"></span>

## Manuel de configuration MCD 200

## ■ Guide d’application du démarrage progressif

## ■ Guide d’application

Ce chapitre fournit des données utiles pour la sélection et l’application de démarreurs progressifs.

## ■ Démarrage à tension réduite

Démarrés dans des conditions de pleine tension, les moteurs CA asynchrones tirent initialement du courant à rotor bloqué (LRC) et produisent un couple à rotor bloqué (LRT). Au fur et à mesure que le moteur accélère, le courant diminue et le couple augmente jusqu’au couple de décrochage afin de tomber aux niveaux de plein régime. Aussi bien la grandeur que la forme des courbes de courant et de couple dépendent de la conception du moteur.

![](_img/p0023-06.png){width=222px}

Les capacités de démarrage de moteurs dont les caractéristiques à plein régime sont presque identiques varient souvent de façon significative. Les courants à rotor bloqué s’échelonnent de 500 % à plus de 900 % du courant nominal du moteur. Les couples à rotor bloqué s’échelonnent de 70 % à environ 230 % du couple moteur à pleine charge (FLT). Les caractéristiques de courant et de couple du moteur à pleine tension fixent les limites de ce qu’il est possible d’obtenir avec un démarreur à réduction de tension. Pour les installations dans lesquelles la minimisation du courant de démarrage ou la maximisation du couple de démarrage est critique, il est important de veiller à utiliser un moteur à faible courant à rotor bloqué (LRC) et à couple à rotor bloqué (LRT) élevé. L’utilisation d’un démarreur à réduction de tension permet de réduire le couple de démarrage du moteur selon la formule suivante.

- TST = Couple de démarrage

- IST = Courant de démarrage LRC = Courant à rotor bloqué du moteur

- LRT = Couple à rotor bloqué du moteur

Il est possible de réduire le courant de démarrage uniquement jusqu’au point où le couple de démarrage résultant dépasse toujours le couple exigé par la charge. En-dessous de ce point, l’accélération du moteur cesse et le moteur/la charge n’atteint pas le plein régime.

Les démarreurs à réduction de tension les plus communs sont les suivants :

- Démarreurs étoile/triangle

- Démarreurs autotransformateurs

- Démarreurs à résistance primaire

- Démarreurs progressifs

Le démarrage étoile/triangle est la forme de démarrage à réduction de tension la moins onéreuse. Cependant, ses performances sont limitées.

Les deux limitations les plus significatives sont les suivantes :

1. L’absence de commande du niveau de réduction du courant et du couple, ceux-ci étant fixés à un tiers des niveaux de pleine tension.

2. La présence quasi systématique d’importants transitoires de courant et de couple lorsque le démarreur change d’étoile en triangle. Cela entraîne des contraintes mécaniques et électriques risquant souvent d’endommager l’équipement. L’apparition de ces transitoires est due au fait que le moteur tourne rapidement, puis est déconnecté du secteur. Il fonctionne alors comme un alternateur avec une tension de sortie qui peut être de même amplitude que l’alimentation. Cette tension, toujours présente lors du couplage en triangle, peut être totalement déphasée. Le résultat est un courant qui peut atteindre deux fois le courant à rotor bloqué et quatre fois le couple à rotor bloqué.

Le démarrage autotransformateur permet un meilleur contrôle que la méthode étoile/triangle, la tension étant cependant toujours appliquée par pas.

<span id="page-24"></span>

## Manuel de configuration MCD 200

Les limites du démarrage autotransformateur sont notamment :

1. Des transitoires de couple occasionnés par la commutation entre tensions.

2. Le nombre réduit de prises de tension de sortie qui limite la sélection précise du courant de démarrage idéal.

3. Le prix élevé des appareils adaptés aux conditions de démarrages fréquents ou étendus.

4. L’impossibilité de fournir un démarrage à tension réduite efficace pour les charges dont les besoins de démarrage varient. Par exemple, un convoyeur de matériaux peut démarrer chargé ou non. Le démarreur autotransformateur ne peut être optimisé que pour une condition.

Les démarreurs à résistance primaire assurent également une commande de démarrage plus performante que les démarreurs étoile/triangle. Ils ont cependant aussi un certain nombre de caractéristiques qui réduisent leur efficacité.

## Celles-ci incluent :

1. Une difficulté à optimiser la performance de démarrage au moment de la mise en service, la valeur de la résistance devant être calculée lorsque le démarreur est fabriqué et ne pouvant pas être facilement changée ultérieurement.

2. Une performance faible dans des situations de démarrages fréquents du fait que la valeur de la résistance change avec la génération de chaleur dans les résistances lors d’un démarrage. Une longue période de refroidissement nécessaire entre les démarrages.

3. Une performance faible pour les démarrages à gros rendement ou étendus du fait que la chaleur accumulée dans les résistances modifie la valeur de la résistance.

4. L’impossibilité de fournir un démarrage à tension réduite efficace pour les charges dont les besoins de démarrage varient.

Les démarreurs progressifs sont les plus perfectionnés parmi les démarreurs à réduction de tension. Ils offrent un contrôle supérieur du courant et du couple ainsi que l’intégration de caractéristiques perfectionnées de protection du moteur et de l’interface. Les principaux avantages des démarreurs progressifs sont :

1. Une commande simple et souple du courant et du couple de démarrage.

2. Une commande précise de la tension et du courant sans pas ou transitions.

3. Une capacité de démarrages fréquents.

   4. Une capacité de traitement de conditions de démarrage changeantes.

   5. Une commande d’arrêt progressif afin d’étendre les temps de décélération du moteur.

   6. Une commande de freinage afin de réduire les temps de décélération du moteur.

- **Types de commandes de démarrage progressif** L’expression « démarrage progressif » s’applique à différentes technologies. Elles sont toutes en relation avec le démarrage de moteurs mais il existe des différences significatives entre les méthodes utilisées et les avantages disponibles. Vous trouverez certaines différences clés ci-après.

La philosophie : les démarreurs progressifs peuvent généralement être répartis en deux groupes.

- Systèmes TVR (rampe de tension temporisée)

- Systèmes commandés en courant

Les démarreurs TVR commandent la tension appliquée au moteur de manière prédéfinie et ne reçoivent aucun signal de retour concernant le courant de démarrage du moteur. Les utilisateurs prennent le contrôle des performances de démarrage par l’intermédiaire de réglages, tels que la tension initiale et le temps de rampe d’accélération. L’arrêt progressif est généralement disponible et permet d’étendre les temps d’arrêt du moteur.

Les démarreurs progressifs commandés en courant surveillent le courant du moteur et utilisent ce signal de retour pour régler la tension de manière à ce que le courant de démarrage spécifié par l’utilisateur soit maintenu. L’arrêt progressif est aussi fourni dans la gamme des fonctions de protection du moteur.

Ensembles de puissance : les démarreurs progressifs peuvent commander une, deux ou trois phases. Les contrôleurs monophasés éliminent le choc de couple associé au démarrage du moteur, mais ne fournissent pas de réduction de courant significative. Ils doivent être utilisés avec un contacteur de ligne et une surcharge de moteur. Ils conviennent parfaitement aux très petits moteurs et ne doivent être mis en oeuvre qu’avec des applications légères dont la fréquence de démarrage est faible ou moyenne.

Les contrôleurs biphasés ne commandent que deux phases. Ils fournissent un démarrage progressif et une réduction de courant. Il faut veiller à ce que les algorithmes de commande des contrôleurs biphasés équilibrent la forme d’onde de sortie afin qu’elle soit symétrique. Les contrôleurs biphasés de base soumettent le moteur à une forme d’onde de sortie asymétrique qui crée un champ CC dans le moteur. Ce champ CC stationnaire augmente le courant de

<span id="page-25"></span>

## Manuel de configuration MCD 200

démarrage requis et la surchauffe du moteur. Certains contrôleurs non équilibrés ne doivent pas être appliqués à des charges à inertie élevée ou dans des situations avec des fréquences de démarrage élevées. Les contrôleurs triphasés commandent toutes les phases et sont les plus adaptés aux très gros moteurs.

Connexion bipasse externe ou interne : les thyristors d’un démarreur progressif peuvent être dérivés dès lors que le moteur est à plein régime. Cela réduit la production de chaleur et évite d’endommager le thyristor en raison des événements de surcourant ou de surtension qui surviennent au cours du fonctionnement du moteur. Certains démarreurs progressifs sont dotés de contacteurs de bipasse intégrés tandis que d’autres disposent de bornes pour raccorder un contacteur de bipasse externe.

## ■ Comprendre les caractéristiques du démarreur

La valeur maximale d’un démarreur progressif est calculée de manière à ce que la température de jonction des modules de puissance (SCR) ne dépasse pas 125 °C. La température de jonction des SCR est influencée par cinq paramètres opérationnels : _courant du moteur, courant de démarrage, durée de démarrage, nombre de démarrages par heure, temps inactif_ . L’ensemble des caractéristiques d’un démarreur progressif donné doit tenir compte de tous ces paramètres. L’appréciation du courant seul ne suffit pas pour décrire la capacité du démarreur.

La norme IEC 60947-4-2 détaille les catégories d’utilisation AC53 pour décrire les caractéristiques d’un démarreur progressif.

de fonctionnement spécifiés par les autres éléments présents dans le code AC53a.

   - _Courant de démarrage_ : courant de démarrage

   - maximum prélevé lors du démarrage.

   - _Temps de démarrage_ : temps d’accélération

   - du moteur.

   - _Rapport cyclique en charge_ : pourcentage

   - de chaque cycle de fonctionnement effectué par le démarreur.

   - _Démarrages par heure_ : nombre de cycles

   - de fonctionnement par heure.

2. AC53b : pour les démarreurs progressifs utilisés avec contacteurs de bipasse. Par exemple, le code AC53b suivant décrit un démarreur progressif qui, en bipasse, est capable de fournir un courant de service de 145 A et un courant de démarrage de 4,5 x FLC (courant nominal du moteur) pendant 30 s avec un minimum de 570 s entre la fin d’un démarrage et le début du suivant.
��������������������������

![](_img/p0025-13.png){width=174px}

En résumé, un démarreur progressif a de nombreuses caractéristiques de courant. Celles-ci dépendent du courant de démarrage et des performances nécessaires à l’application.

Afin de comparer les caractéristiques de courant de différents démarreurs, il est important de s’assurer que les paramètres de fonctionnement sont identiques.

Il existe deux codes AC53 :

## ■ Sélection du modèle

1. AC53a : pour les démarreurs progressifs utilisés sans contacteur de bipasse. Par exemple, le code AC53a suivant décrit un démarreur progressif capable de fournir un courant de service de 256 A et un courant de démarrage de 4,5 x FLC (courant nominal du moteur) pendant 30 s, 10 fois par heure, lorsque le moteur tourne pendant 70 % de chaque cycle de fonctionnement (cycle de fonctionnement = 60 minutes/démarrages par heure).
����������������������������

![](_img/p0025-20.png){width=177px}

## N.B. !

Pour comprendre totalement les procédures de sélection d’un modèle, il est important de bien connaître les principes fondamentaux des caractéristiques des démarreurs. Voir _Comprendre les caractéristiques du démarreur_ .

Pour sélectionner le modèle MCD 200 correct :

   1. Déterminer si l’application nécessite une caractéristique pour une utilisation normale ou intensive. Le tableau ci-dessous peut être utilisé comme un guide.

   2. Voir les tableaux de _Caractéristiques_ et sélectionner un modèle MCD 200 avec une caractéristique FLC supérieure à celle du moteur.

- _Courant nominal du démarreur_ : valeur maximale

- du courant nominal du moteur qui peut être connecté au démarreur en fonction des paramètres

<span id="page-26"></span>

## Manuel de configuration MCD 200

|**Application**<br>**Générale et eau**|**Cycle de service**|
|---|---|
|Agitateur|Normal|
|Pompe centrifuge|Normal|
|Compresseur (vis, non chargé)|Normal|
|Compresseur (alternatif, non chargé)|Normal|
|Convoyeur|Normal|
|Ventilateur (amorti)|Normal|
|Ventilateur (non amorti)|Intensif|
|Mélangeur|Intensif|
|Pompe volumétrique|Normal|
|Pompe immergée|Normal|
|**Métaux et exploitation minière**||
|Convoyeur à bande|Intensif|
|Capteur de poussière|Normal|
|Broyeur|Normal|
|Broyeur à marteau|Intensif|
|Concasseur de roches|Normal|
|Convoyeur à rouleaux|Normal|
|Broyeur à cylindres|Intensif|
|Tambour|Normal|
|Tréfileuse|Intensif|
|**Industrie alimentaire**||
|Rince-bouteilles|Normal|
|Centrifugeuse|Normal|
|Séchoir|Intensif|
|Broyeur|Intensif|
|Palletiseur|Intensif|
|Séparateur|Intensif|
|Trancheuse|Normal|
|**Pâte et papier**||
|Séchoir|Intensif|
|Triturateur|Intensif|
|Déchiqueteuse|Intensif|
|**Pétrochimie**||
|Broyeur à boulets|Intensif|
|Centrifugeuse|Normal|
|Extrudeuse<br>|Intensif|
|Convoyeur à vis|Normal|
|**Transport et machines-outils**||
|Broyeur à boulets|Intensif|
|Broyeur|Normal|
|Convoyeur de matériaux|Normal|
|Palletiseur|Intensif|
|Presse|Normal|
|Broyeur à cylindres|Intensif|
|Table rotative|Normal|
|**Bois et produits à base de bois**||
|Scie à ruban|Intensif|
|Broyeur|Intensif|
|Sciecirculaire|Normal|
|<br>Machine à écorcer|Normal|
|Déligneuse|Normal|
|Bloc d’alimentation hydraulique|Normal|
|Raboteuse<br>Ponceuse|Normal<br>Normal|

## N.B. !

Les exigences de courant de démarrage ci-dessus sont typiques et conviennent dans la plupart des circonstances. Cependant, les exigences de couple de démarrage, ainsi que les performances des moteurs et des machines varient. Contacter Danfoss si l’application requiert des cycles de fonctionnement autres que ceux répertoriés dans ce manuel.

## ■ Applications typiques

Les démarreurs progressifs MCD 200 présentent des avantages pour quasiment toutes les applications de démarrage de moteurs. Les principaux avantages sont mis en évidence dans le schéma ci-dessous.

<span id="page-27"></span>

## Manuel de configuration MCD 200

|**Application**|**Avantages**|**Application**<br>|**Avantages**<br>|
|---|---|---|---|
|Pompes|**•**<br>Choc hydraulique minimisé<br>dans les canalisations lors du<br>démarrage et de l’arrêt.<br>**•**<br>Courant de démarrage réduit.<br>**•**<br>Contrainte mécanique minimisée<br>sur l’arbre du moteur.<br>**•**<br>La protection contre la rotation de<br>phase empêche les dommages<br>dus à la rotation inverse<br>des pompes.|Compresseurs<br>|**•**<br>Le choc mécanique réduit allonge<br>la durée de vie du compresseur,<br>des accouplements et du moteur.<br>**•**<br>Le courant de démarrage limité<br>permet aux gros compresseurs<br>d’être démarrés lorsque la<br>puissance maximale est limitée.<br>**•**<br>La protection contre la<br>rotation de phase empêche le<br>fonctionnementensensinverse.<br>|
|Transporteurs à<br>bande|**•**<br>Démarrage progressif contrôlé<br>sans choc mécanique, p.<br>ex. des bouteilles sur une<br>bande ne tombent pas lors<br>du démarrage, allongement<br>minimisé de la bande, contrainte<br>de contrepoids réduite.<br>**•**<br>Arrêt contrôlé sans choc<br>mécanique. Arrêt progressif.<br>**•**<br>Performance optimale de<br>déifê|Ventilateurs|**•**<br>Plus longue durée de vie<br>des accouplements par<br>l’intermédiaire du choc<br>mécanique réduit.<br>**•**<br>Le courant de démarrage réduit<br>permet aux gros ventilateurs<br>d’être démarrés lorsque la<br>puissance maximale est limitée.<br>**•**<br>La protection contre la<br>rotation de phase empêche le<br>fonctionnementensensinverse.|
||marrage progress mme<br>avec des charges de démarrage<br>variables, p.<br>ex.<br>des<br>transporteurs de charbon<br>démarrés avec ou sans charge.<br>**•**<br>Plus longue durée de vie<br>mécaniue|Mélangeurs|**•**<br>La rotation modérée lors de<br>la mise en marche réduit la<br>contrainte mécanique.<br>**•**<br>Le courant de démarrage<br>est réduit.|
||q.<br>**•**<br>Sans maintenance.|■**Amélioration du **|**facteur de puissance**|
|Centrifugeuses|**•**<br>L’application souple du couple<br>empêche la contrainte<br>mécanique.<br>**•**<br>Temps de démarrage réduits<br>par rapport au démarrage<br>étoile/triangle.|En cas d’utilisati<br>du facteur de pu<br>reliée au côté se<br>L<br>e<br>b<br>r<br><br>d<br>’<br>a<br>m<br>|on d’un démarreur avec amélioration<br>issance statique, celle-ci doit être<br>cteur du démarreur.<br>a<br>n<br>c<br>h<br>e<br>m<br>e<br>n<br>t<br>d<br>e<br>c<br>o<br>n<br>d<br>e<br>n<br>s<br>a<br>t<br>e<br>u<br>r<br>s<br>é<br>l<br>i<br>o<br>r<br>a<br>t<br>i<br>o<br>n<br>d<br>u<br>f<br>a<br>c<br>t<br>e<br>u<br>r<br>d<br>e<br>p<br>u<br>i<br>s<br>s<br>a<br>n<br>c<br>e|
|Remonte-pentes|**•**<br>L’accélération sans à-coups<br>augmente le confort du skieur<br>et empêche les barres en<br>T d’osciller, etc.<br>**•**<br>Le courant de démarrage<br>réduit permet le démarrage<br>de gros moteurs avec une<br>faible alimentation.<br>**•**<br>Accélération souple et<br>progressive que le remonte-pente<br>soit légèrement ou lourdement<br>chargé.<br>**•**<br>La protection contre la<br>rotation de phase empêche le<br>fonctionnement en sens inverse.|s<br>u<br>r<br>l<br>a<br>d<br>’<br>e<br>n<br>d<br>o<br>m<br>m<br>a<br>g<br>e<br>r<br>|s<br>o<br>r<br>t<br>i<br>e<br>d<br>u<br>d<br>é<br>m<br>a<br>r<br>r<br>e<br>u<br>r<br>r<br>i<br>s<br>q<br>u<br>e<br>c<br>e<br>d<br>e<br>r<br>n<br>i<br>e<br>r<br>.|

<span id="page-28"></span>

![](_img/p0028-00.png){width=140px}

![](_img/p0028-01.png){width=209px}

����������������������

![](_img/p0028-03.png){width=682px}

��������

��������

����������

���������������
