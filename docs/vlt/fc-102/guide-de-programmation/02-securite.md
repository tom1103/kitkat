# 2 Sécurité

## 2.1 Symboles de sécurité

Les symboles suivants sont utilisés dans la documentation Danfoss.

**DANGER**

Indique une situation dangereuse qui, si elle n’est pas évitée, entraînera des blessures graves, voire mortelles.

**AVERTISSEMENT**

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures graves, voire mortelles.

**ATTENTION**

Indique une situation dangereuse qui, si elle n’est pas évitée, peut entraîner des blessures superficielles à modérées.

**REMARQUE**

Donne des informations considérées comme importantes, mais ne présentant pas de danger (p. ex. messages concernant des dégâts matériels).

Le guide comprend également des symboles d’avertissement ISO relatifs aux surfaces chaudes et au risque de brûlure, à la haute tension et aux chocs électriques, ainsi que des références aux instructions.

Symbole d’avertissement ISO pour les surfaces chaudes et le risque de brûlure

Symbole d’avertissement ISO pour la haute tension et les chocs électriques Symbole d’action ISO pour référence aux instructions

## 2.2 Précautions de sécurité

**AVERTISSEMENT**

##### ABSENCE DE SENSIBILISATION À LA SÉCURITÉ

Ce guide contient des informations importantes visant à éviter les blessures et les dommages causés à l’équipement ou au système. Si ces informations ne sont pas prises en compte, cela risque d’entraîner des blessures graves voire mortelles, ou des dommages importants sur l’équipement.

l Veiller à bien comprendre les dangers et les mesures de sécurité liés à l’application concernée.

- Avant d’effectuer des travaux d’électricité sur le variateur, verrouiller et étiqueter toutes les sources d’alimentation du variateur.

<span id="page-18"></span>

**AVERTISSEMENT**

##### TENSION DANGEREUSE

Les variateurs de fréquence contiennent une tension dangereuse lorsqu’ils sont raccordés au réseau CA ou aux bornes CC. Le non-respect de la réalisation de l’installation, du démarrage et de la maintenance par du personnel qualifié peut entraîner la mort ou des blessures graves.

l L’installation, le démarrage et la maintenance ne doivent être effectués que par du personnel qualifié.

**AVERTISSEMENT**

##### DÉMARRAGE IMPRÉVU

Lorsque le variateur est connecté au réseau CA, à l’alimentation CC ou est en répartition de la charge, le moteur peut démarrer à tout moment. Un démarrage imprévu pendant la programmation, une opération d’entretien ou de réparation peut entraîner la mort, des blessures graves ou des dégâts matériels. Démarrer le moteur par un commutateur externe, un ordre de bus de terrain, un signal de référence d’entrée, à partir du panneau de commande local (LCP), par commande à distance à l’aide du logiciel MCT 10 ou suite à la suppression d’une condition de panne.

- Déconnecter le variateur du réseau.

- Appuyer sur la touche _[Off/Reset]_ sur le LCP avant de programmer les paramètres.

- Vérifier que le variateur est entièrement câblé et assemblé lorsqu’il est raccordé au réseau CA, à l’alimentation CC ou en répartition de la charge.

**AVERTISSEMENT**

##### TEMPS DE DÉCHARGE

Le variateur contient des condensateurs de bus CC qui peuvent rester chargés même lorsque le variateur n’est pas alimenté. Une haute tension peut être présente même lorsque les voyants d’avertissement sont éteints.

Le non-respect du temps d’attente spécifié après la mise hors tension avant un entretien ou une réparation peut entraîner des blessures graves, voire mortelles.

- Arrêter le moteur.

- Déconnecter le réseau CA, les moteurs à magnétisation permanente et les alimentations à distance du bus CC, y compris les batteries de secours, les alimentations sans interruption et les connexions du bus CC à d’autres variateurs.

- Attendre que les condensateurs soient complètement déchargés avant de procéder à un entretien ou à une réparation. Le temps de décharge est indiqué sur la plaque signalétique du variateur.

- Utiliser un dispositif de mesure pour s’assurer de l’absence de tension avant d’ouvrir le variateur ou de réaliser toute intervention sur les câbles.

**REMARQUE**

##### UTILISATION DE LA FONCTION SAFE TORQUE OFF

Pour les instructions d’utilisation de la fonction Safe Torque Off, se reporter au Manuel d’utilisation de la fonction Safe Torque Off des variateurs VLT®.

<span id="page-19"></span>

**REMARQUE**

##### SIGNAUX DE COMMANDE

Des signaux de commande internes ou venant du variateur peuvent, en de rares occasions, être activés par erreur, être retardés ou ne pas se produire. En cas d’utilisation dans des situations critiques pour la sécurité, p. ex. commande de la fonction de frein électromécanique dans une application de levage, ne pas tenir compte exclusivement de ces signaux de commande.

**REMARQUE**

##### SITUATIONS DANGEREUSES

Les situations dangereuses doivent être identifiées par le fabricant de machines/l’intégrateur chargé des moyens préventifs nécessaires. Des dispositifs de protection et de surveillance supplémentaires peuvent être inclus, conformément aux réglementations de sécurité nationales en vigueur, p. ex. législation sur les outils mécaniques et réglementations sur la prévention des accidents.

## 2.3 Mode protection

Lorsqu’une limite matérielle au niveau du courant du moteur ou de la tension du bus CC est dépassée, le variateur passe en mode protection. Le mode protection implique un changement de la stratégie de modulation PWM et une fréquence de commutation basse pour minimiser les pertes. Cela continue pendant 10 s après la dernière panne et augmente la fiabilité et la robustesse du variateur tout en rétablissant le contrôle complet du moteur.

Les situations suivantes entraînent le passage du variateur en mode protection :

- Sous-tension, la tension a chuté en dessous de la limite basse.

- Surtension, la tension a dépassé la limite supérieure. Le mode protection peut être évité en activant le contrôle de surtension au paramètre 2-17 Contrôle Surtension. Toutefois, l’activation du contrôle de surtension prolonge les temps de rampe.

- Surcourant, le courant a dépassé la limite définie au paramètre 4-18 Limite courant.

- Défaut de terre, un défaut de terre est apparu.

Pour supprimer le mode protection, régler le paramètre 14-26 Temps en U limit. sur 0.

<span id="page-20"></span>
