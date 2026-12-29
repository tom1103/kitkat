# 3 Variateurs de fréquence iC2-Micro

## 3.1 Utilisation prévue

Le variateur est un contrôleur de moteur électronique destiné :

- à réguler la vitesse du moteur en fonction du signal de retour du système ou des ordres distants venant de contrôleurs externes. Un système de variateur de puissance se compose du variateur et du moteur.

- à la surveillance de l’état du moteur et du système.

Le variateur peut aussi servir à protéger le moteur contre la surcharge.

En fonction de la configuration, le variateur peut être utilisé dans des applications autonomes ou intégré à un plus vaste ensemble (appareil ou installation).

Le variateur est destiné à une utilisation dans des environnements résidentiels, industriels et commerciaux conformément aux lois et aux normes locales.

**REMARQUE**

Dans un environnement résidentiel, ce produit peut provoquer des interférences radioélectriques, auquel cas des mesures d’atténuation supplémentaires sont requises.

#### Abus prévisible

Ne pas utiliser le variateur dans des applications qui ne sont pas conformes aux conditions d’exploitation et aux environnements spécifiés. Veiller à assurer la conformité avec les conditions stipulées au _chapitre Spécifications._

## 3.2 Schéma fonctionnel

![](_img/p0016-15.png){width=684px}

*Illustration 1: Schéma fonctionnel des variateurs de fréquence iC2-Micro*

**Tableau 5: Fonctions de chaque composant**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Zone</strong></th><th><strong>Composant</strong></th><th><strong>Fonctions</strong></th></tr>
<tr><td>1</td><td>Entrée réseau</td><td>Alimentation réseau CA du variateur.</td></tr>
<tr><td>2</td><td>Filtre RFI</td><td>Le filtre RFI est utilisé pour répondre aux exigences réglementaires en matière de compatibilité élec-tromagnétique.</td></tr>
<tr><td>3</td><td>Redresseur</td><td>Le pont redresseur convertit l’entrée CA en courant CC pour alimenter l’onduleur.</td></tr>
<tr><td>4</td><td>Bus CC</td><td>Le circuit du bus CC intermédiaire traite le courant CC.</td></tr>
</table>
</div>

<span id="page-17"></span>

**Tableau 5: Fonctions de chaque composant** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Zone</strong></th><th><strong>Composant</strong></th><th><strong>Fonctions</strong></th></tr>
<tr><td>5</td><td>Réactance CC<sup>(1)</sup></td><td>• Filtre le courant du bus CC.<br>• Assure la protection contre les transitoires réseau.<br>• Réduit la valeur efficace (RMS) du courant.<br>• Augmente le facteur de puissance répercuté vers la ligne.<br>• Réduit les harmoniques sur l’entrée CA.</td></tr>
<tr><td>6</td><td>Batterie de condensateurs</td><td>• Stocke l’énergie CC.<br>• Assure une protection anti-panne pendant les courtes pertes de puissance.</td></tr>
<tr><td>7</td><td>Hacheur de frei-nage<sup>(2)</sup></td><td>Le hacheur de freinage est utilisé sur le bus CC pour réguler la tension CC lorsque la charge renvoie de l’énergie.</td></tr>
<tr><td>8</td><td>Onduleur</td><td>Convertit le courant CC en une forme d’onde CA à modulation d’impulsions en durée (PWM) régulée pour une sortie variable contrôlée du moteur.</td></tr>
<tr><td>9</td><td>Sortie vers le mo-teur</td><td>Alimentation de sortie triphasée régulée vers le moteur.</td></tr>
<tr><td>10</td><td>Circuit de com-mande</td><td>• La puissance d’entrée, le traitement interne, la sortie et le courant du moteur sont surveillés pour assurer un fonctionnement et un contrôle efficaces.<br>• L’interface utilisateur et les ordres externes sont surveillés et mis en œuvre.<br>• La sortie d’état et le contrôle peuvent être assurés.</td></tr>
</table>
</div>

_1) La réactance CC s’applique uniquement au coffret de taille MA05a._

_2) Le hacheur de freinage ne s’applique pas au coffret de taille MA01a._

## 3.3 Écoconception des systèmes de variateur de puissance

### 3.3.1 Vue d’ensemble

L’efficacité énergétique de l’ensemble du système est importante et la conformité à la législation en vigueur est requise dans le marché unique étendu de l’Espace économique européen.

Les variateurs de fréquence sont classifiés selon les classes de rendement IE0 à IE2 sur la base des normes CEI 61800-9-2 et EN 50598-2. Selon la norme, les pertes de puissance sont calculées en pourcentage de la puissance de sortie apparente nominale à 8 points de charge, comme indiqué dans . Avec des informations sur d’autres éléments du système, ces informations peuvent être utilisées pour calculer l’efficacité au niveau du système (IES).

Les éléments à l’origine des pertes sont décrits dans 3.3.2 <u>Pertes de puissance et efficacité.</u>

![](_img/p0017-11.png){width=684px}

**Illustration 2: Point de fonctionnement selon la norme CEI 61800-9-2 (EN 50598)**

Le variateur de fréquence est étiqueté avec la classe d’efficacité et les pertes de puissance à 100 % du courant nominal de production de couple et 90 % de la fréquence nominale du stator du moteur.

<span id="page-18"></span>

<u>[MyDrive® ecoSmart™ peut être utilisé pour :](https://ecosmart.mydrive.danfoss.com/introduction)</u>

- Rechercher les données de charge partielle telles que définies dans la norme CEI 61800-9-2.

- Calculer la classe de rendement et le rendement à charge partielle du variateur de fréquence et du système de variateur de puissance.

- Créer un rapport consignant les données de perte de charge partielle et la classe d’efficacité IE et IES.

### 3.3.2 Pertes de puissance et efficacité

Les éléments provoquant une perte de puissance dans le système sont indiqués dans l’.

![](_img/p0018-08.png){width=684px}

**Illustration 3: Conception du système de variateur**

Les composants suivants peuvent entraîner des pertes dans le système :

- Câble d’alimentation réseau.

- Filtre d’entrée externe (si installé).

- Variateur de fréquence avec filtres intégrés.

- Filtre de sortie externe (si installé).

- Câble moteur.

- Moteur.

Le variateur de fréquence lui-même ne fournit qu’une partie des pertes totales du système.

##### Câble d’alimentation réseau

Les pertes dans le câble d’alimentation réseau sont principalement dues à la résistance ohmique du câble. Pour minimiser les pertes, la longueur du câble doit être courte et adaptée au courant nominal.

##### Filtre d’entrée externe

Les filtres d’entrée ajoutés en externe ajoutent des pertes dans le système. Les réactances de ligne utilisées pour équilibrer la charge entre plusieurs variateurs dans une configuration de répartition de la charge ont généralement une chute de tension d’approximativement 1 %, entraînant jusqu’à 1 % de pertes à pleine charge.

Les filtres harmoniques dédiés affichent généralement des pertes de 2 à 5 %.

##### Variateur de fréquence

Les pertes du variateur de fréquence dépend de la charge. Les classifications spécifiques et les données de perte de puissance sont [indiquées sur l’étiquette du produit et sont détaillées dans MyDrive® ecoSmart™.](https://ecosmart.mydrive.danfoss.com/introduction)

<span id="page-19"></span>

##### Filtre de sortie externe

Les filtres de sortie raccordés en externe augmentent les pertes sur le système :

- Les filtres sinus suppriment le modèle PWM de la fréquence de sortie, ce qui entraîne une sortie de forme sinusoïdale. La perte résultante dépend de la charge et peut atteindre 1 à 1,5 % de la puissance maximale. L’utilisation d’un filtre sinus peut améliorer le rendement global dans les installations comportant de longs câbles moteur.

- Des filtres dU/dt limitent le temps de montée en tension du modèle PWM. Par conséquent, les filtres introduisent une perte dans le système – la perte dépend de la charge et peut atteindre 0,5 à 1 % de la puissance maximale.

- Des noyaux de mode commun atténuent le bruit haute fréquence dans le câble moteur. Par conséquent, une perte limitée est ajoutée au système.

##### Câble moteur

Les pertes dans le câble moteur sont principalement causées par des pertes ohmiques, mais en raison de la fréquence de commutation du variateur de fréquence, les pertes sont également causées par le couplage capacitif à la terre. Les pertes dues au couplage capacitif peuvent être réduites en sélectionnant soigneusement le câble moteur et en maintenant la longueur du câble aussi courte que possible. Si un filtre sinus est utilisé sur la sortie du variateur de fréquence, la perte causée par la charge capacitive est plus faible.

##### Moteur

Les pertes du moteur dépendent du type de moteur et de la catégorie de rendement sélectionnés. La norme CEI 60034-30-1 définit les différentes classes de rendement de IE1 à IE4.

## 3.4 Matériel électrique

Les Variateurs de fréquence iC2-Micro sont conçus pour s’adapter à un large éventail d’emplacements d’installation. Les unités sont disponibles dans différents niveaux de protection, ce qui les rend adaptées à une installation dans des armoires, directement sur des machines, dans des salles de contrôle dédiées et librement installées.

- La protection IP20/type ouvert est conçue pour une installation dans des armoires fermées et des configurations similaires.

- L’IP21/UL type 1 (kit de conversion IP21/type 1 en option) est conçu pour une installation en intérieur.

Les Variateurs de fréquence iC2-Micro peuvent être utilisés dans une large plage de températures. La plage de températures de fonctionnement est comprise entre -20 °C et +55 °C (-4 °F et +131 °F) et entre -10 °C et +50 °C (14 °F et +122 °F) sans déclassement.

La sortie du moteur des Variateurs de fréquence iC2-Micro est protégée contre les courts-circuits, les défauts de terre et la surcharge. Une surveillance thermique est également prévue pour protéger le moteur. La commutation illimitée sur la sortie permet d’utiliser un contacteur ou déconnecte entre le variateur et le moteur.

Les filtres intégrés optimisent les performances CEM, réduisent les harmoniques sur le réseau et répondent aux exigences de sortie. Les filtres CEM intégrés peuvent être adaptés aux exigences d’installation liées à la CEM. L’offre couvre :

- Variateurs sans filtre (variantes conformes à C4).

- Variateurs avec filtres pour utilisation dans les réseaux industriels (variantes conformes C2) et les installations domestiques (variantes conformes C1).

## 3.5 Contrôle et interfaces

### 3.5.1 Bornes de commande

- Toutes les bornes des câbles de commande sont placées sous le cache du bornier à l’avant du variateur.

- Voir à l’arrière du cache du bornier la disposition des bornes de commande et des commutateurs.

<span id="page-20"></span>

**REMARQUE**

##### Retirer le cache du bornier à l’aide d’un tournevis, voir .

![](_img/p0020-04.png){width=684px}

*Illustration 4: Démontage de la protection borniers*

**Illustration 5: Vue d’ensemble des bornes de commande**

### 3.5.2 Port RJ45 et commutateur de terminaison RS485

Le variateur dispose d’un port RJ45 conforme au protocole Modbus 485. Le port RJ45 est utilisé pour connecter les éléments suivants :

- Panneau de commande externe (Control Panel 2.0 OP2)

- Outil PC (MyDrive® Insight) via l’adaptateur rapide USB-C/RJ45 OAX00

- 1 2

- **Illustration 6: Port RJ45 et commutateur de terminaison RS485 1** Port RJ45 **2** Commutateur de terminaison RS485 (ON=RS485 terminé, OFF=Ouvert)

**Illustration 6: Port RJ45 et commutateur de terminaison RS485**

<span id="page-21"></span>

**REMARQUE**

Le port RJ45 prend en charge jusqu’à 3 m (9,8 pi) de câble blindé CAT5e, qui n’est **PAS** utilisé pour connecter directement le variateur à un PC. Le non-respect de cette consigne peut endommager le PC.

**REMARQUE**

l Le commutateur de terminaison RS485 doit être réglé sur ON si le variateur se trouve à l’extrémité du bus de terrain.

l Ne pas actionner le commutateur de terminaison RS485 lorsque le variateur est sous tension.

|1 2 3 4 5 6 7 8|e30bv088.10|
|---|---|

**Illustration 7: Définition des broches du RJ45**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>1</strong></td><td>Alimentation 5 V</td><td><strong>2</strong></td><td>Alimentation 5 V</td></tr>
<tr><td><strong>3</strong></td><td>GND</td><td><strong>4</strong></td><td>RS485_P</td></tr>
<tr><td><strong>5</strong></td><td>RS485_N</td><td><strong>6</strong></td><td>GND</td></tr>
<tr><td><strong>7</strong></td><td>Réservé</td><td><strong>8</strong></td><td>Réservé</td></tr>
</table>
</div>

### 3.5.3 Panneau de commande et panneau de commande 2.0 OP2

Le variateur comporte deux types de panneaux de commande :

- **Panneau de commande :** Il est intégré et livré par défaut avec le variateur. Les boutons et indicateurs du panneau de commande sont décrits au point 3.5.4 <u>Boutons et indicateurs du panneau de commande.</u>

- **Panneau de commande 2.0 OP2 :** Un panneau de commande (accessoire) en option qui offre une meilleure expérience utilisateur. Ce type de panneau de commande permet de configurer facilement le variateur à l’aide de paramètres, de surveiller l’état du variateur et de visualiser les notifications d’événements. Les boutons et indicateurs du panneau de commande 2.0 OP2 sont décrits au point <u>3.5.5 Boutons et indicateurs du panneau de commande 2.0 OP2.</u>

Voici une vue d’ensemble plus détaillée du panneau de commande 2.0 OP2 :

- Interface utilisateur monochrome 2,03".

- LED visuelles permettant d’identifier l’état du variateur.

- Commande du variateur et basculement facile entre les opérations locales et à distance.

- Affichage multilingue qui affiche plus clairement les paramètres, les sélections et l’état.

- L’affichage des paramètres prend en charge les caractères alphanumériques, les caractères spéciaux, les nombres entiers, les virgules flottantes, les listes de sélection et les instructions de configuration des données d’application.

- Les réglages des paramètres du variateur peuvent être copiés sur d’autres variateurs pour faciliter la mise en service.

- Montage sur une porte d’armoire à l’aide d’un kit de montage en option.

<span id="page-22"></span>

### 3.5.4 Boutons et indicateurs du panneau de commande

||e30bu992.10<br>15|
|---|---|
|1|14<br>**MON**<br>**PGM**<br>**TOR**<br>**LOC**<br>**REV**<br>**ST2**|
|2<br>3<br>4<br>5|13<br>11<br>9<br>10<br>12<br>**WARN**<br>**READY**<br>**OK**<br>**REM**<br>**LOC**<br>**FAULT**|
|**Illustra**<br>**1**<br>**3**<br>**5**<br>**7**<br>**9**|8<br>6<br>7<br>**RUN**<br>**tion 8: Panneau de commande**<br>Indicateurs de statut<br>**2**<br>Témoins de fonctionnement<br>Home/Menu<br>**4**<br>Gauche<br>Arrêt/Reset<br>**6**<br>Haut<br>Bas<br>**8**<br>Témoin de marche<br>Démarrage<br>**10**<br>Retour|
|**11**<br>**13**<br>**15**<br>**Tableau**<br>**Nom**|Distant/local<br>**12**<br>OK<br>Potentiomètre<br>**14**<br>Indicateurs de statut<br>Écran principal<br>**6: Boutons de fonctionnement et potentiomètre**<br>**Fonction**|
|Home|/Menu<br>Bascule entre l’affichage d’état et le menu principal.<br>Appuyer longuement pour accéder au menu de raccourcis permettant de lire et de modifier rapidement les para-<br>mètres.|
|Haut/|bas<br>Commute l’état/le groupe de paramètres/les numéros de paramètres et règle les valeurs des paramètres.|
|Gauche<br>Déplace le curseur d’un bit vers la gauche.||
|Retour<br>Permet de revenir à l’étape précédente de la structure du menu ou d’annuler le réglage pendant l’ajustement des<br>valeurs des paramètres.||
|OK|Confirme l’opération.|
|Distant/local<br>Bascule entre le mode distant et le mode local.||
|Démarrage<br>Démarre le variateur en mode local.||
|Arrêt/|Arrête le variateur en mode local.<br>Reset|
||Réinitialise le variateur pour effacer un défaut.|
|Potentiomètre<br>Modifie la valeur de référence lorsque celle-ci est sélectionnée comme potentiomètre.||

<span id="page-23"></span>

**Tableau 7: Voyants de statut**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>MON</td><td>Actif : L’écran principal affiche l’état du variateur.</td></tr>
<tr><td>PGM</td><td>Actif : Le variateur est en mode programmation.</td></tr>
<tr><td rowspan="2">TOR</td><td>Actif : L’entraînement est en mode couple.</td></tr>
<tr><td>Inactif : Le variateur est en mode vitesse.</td></tr>
<tr><td rowspan="2">LOC</td><td>Actif : Le variateur est en mode local.</td></tr>
<tr><td>Inactif : Le variateur est en mode distant.</td></tr>
<tr><td rowspan="2">REV</td><td>Actif : Le variateur est en marche arrière.</td></tr>
<tr><td>Inactif : Le variateur est en marche avant.</td></tr>
<tr><td>ST2</td><td>Se reporter au .</td></tr>
</table>
</div>

**Tableau 8: Témoins lumineux de fonctionnement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>WARN</td><td>Allumé en permanence en cas d’avertissement.</td></tr>
<tr><td>READY</td><td>Allumé en permanence lorsque le variateur est prêt.</td></tr>
<tr><td>FAULT</td><td>Clignote en cas d’erreur.</td></tr>
</table>
</div>

**Tableau 9: Voyant de fonctionnement**

|**Nom**|**Fonction**|||||
|---|---|---|---|---|---|
|RUN|Actif : Le variateur est en fonctionnement normal.|||||
||Inactif : Le variateur s’est arrêté.|||||
|**Tableau 10: Voyant**|Clignoteme<br>quence en s<br>**de configuration**|nt : Pendant le processu<br>ortie.<br>**multiple**|s d’arrêt du moteur ; ou le variateur a reçu un ordre_RUN_, mais aucune fré-|||
|**ST2**||**Inactif**|**Actif**|**Clignotement**|**Clignotement rapide**|
|Process actif<sup>(1)</sup>||Proc. 1|Proc. 2|Proc. 1|Proc. 2|
|Programmation|process<sup>(2)</sup>|Proc. 1|Proc. 2|Proc. 2|Proc. 1|
|_1) Sélectionner le proce_|_ss actif au_paramètre P 6.6.1 Process actif_._|||||

_2) Sélectionner la programmation process au paramètre_ P 6.6.2 Process actif _._

<span id="page-24"></span>

### 3.5.5 Boutons et indicateurs du panneau de commande 2.0 OP2

![](_img/p0024-03.png){width=684px}

**Illustration 9: Vue d’ensemble du panneau de commande 2.0 OP2**

**Tableau 11: Description des éléments du panneau de commande**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Légende</strong></th><th><strong>Nom de l’élément</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Écran</td><td>Permet d’accéder au contenu et aux paramètres. L’écran fournit des informations détaillées sur l’état du variateur.</td></tr>
<tr><td>2</td><td>Home/Menu</td><td>• Bascule entre l’affichage d’état et le menu principal.<br>• Appuyer longuement pour accéder au menu de raccourcis permettant de lire et de modifier rapidement les paramètres.</td></tr>
<tr><td>3</td><td>Flèches et [OK]</td><td>• <strong>Flèches</strong> : Naviguer dans les différents écrans et menus, et régler les valeurs des paramètres.<br>• <strong>[OK]</strong> : Confirme les sélections et les données sur l’écran du panneau de commande.</td></tr>
<tr><td>4</td><td>Info</td><td>Fournit des informations relatives au variateur en appuyant sur le bouton Info depuis la page d’accueil, par exemple le type de variateur, le code du modèle commandé, le numéro de série du variateur, la version de l’application.</td></tr>
<tr><td>5</td><td>Arrêt/Reset</td><td>Arrête le fonctionnement du variateur.</td></tr>
<tr><td>6</td><td>LED OFF</td><td>Le voyant présente les états suivants :<br>• <strong>Allumé en continu :</strong> Le voyant est dans cet état lorsque :<br>-Le variateur n’est pas en modulation et est en roue libre.<br>-Le signal d’arrêt ou de roue libre est appliqué. Les temps de rampe, les protections et les fonctions d’arrêt peuvent prolonger cet état.<br>• <strong>Inactif :</strong> Le variateur fonctionne, un signal de démarrage est appliqué, et la sortie est active. Cela inclut également la rampe, le fonctionnement sur référence et l’AMA.</td></tr>
</table>
</div>

<span id="page-25"></span>

**Tableau 11: Description des éléments du panneau de commande** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Légende</strong></th><th><strong>Nom de l’élément</strong></th><th><strong>Description</strong></th></tr>
<tr><td>7</td><td>LED RUN</td><td>Le voyant présente les états suivants :<br>• <strong>Actif :</strong> Le variateur est en fonctionnement normal.<br>• <strong>Inactif :</strong> Le variateur s’est arrêté.<br>• <strong>Clignotement :</strong> Le voyant est dans cet état lorsque :<br>-Pendant le processus d’arrêt du moteur (rampe de décélération).<br>-Le variateur a reçu un ordre RUN, mais aucune fréquence en sortie.</td></tr>
<tr><td>8</td><td>Run</td><td>Lance le fonctionnement du variateur.</td></tr>
<tr><td>9</td><td>REM/LOC</td><td>Permet de passer de la commande distance à la commande locale.</td></tr>
<tr><td>10</td><td>Retour</td><td>Permet de naviguer vers l’écran affiché précédemment ou vers un niveau de menu supérieur au menu actuel.</td></tr>
<tr><td>11</td><td>Indicateurs de statut du variateur</td><td>Les LED correspondantes indiquent l’état du variateur.<br>• <strong>[WARN]</strong> : Un voyant jaune allumé en continu indique un avertissement.<br>• <strong>[READY]</strong> : Un voyant vert allumé en continu indique que le variateur est prêt.<br>• <strong>[FAULT]</strong> : Un voyant rouge clignotant indique un défaut.</td></tr>
</table>
</div>

### 3.5.6 Porte coulissante sur le cache du bornier

Une porte coulissante, qui sert de capot de protection au port RJ45, est conçue sur le cache du bornier du variateur. Lorsque le variateur est raccordé à l’option Panneau de commande 2.0 OP2 qui peut être installée sur la porte d’armoire, retirer la porte coulissante pour s’assurer que le cache du bornier reste sur le variateur, afin d’assurer un fonctionnement en toute sécurité.

![](_img/p0025-06.png){width=299px}

![](_img/p0025-07.png){width=162px}

**Illustration 10: Porte coulissante sur le cache du bornier**

![](_img/p0025-09.png){width=706px}

##### Démontage

**1.** Retirer le cache du bornier à l’aide d’un tournevis, voir <u>3.5.1 Bornes de commande.</u>

**2.** Depuis l’intérieur du cache du bornier, appuyer sur l’emplacement à l’aide d’un tournevis pour libérer la porte coulissante et la faire glisser vers l’extérieur.

<span id="page-26"></span>

![](_img/p0026-02.png){width=684px}

**Illustration 11: Retrait de la porte coulissante**

#### Remontage

**1.** Faire glisser la porte coulissante dans le cache du bornier.

![](_img/p0026-06.png){width=684px}

**Illustration 12: Installation de la porte coulissante**

## 3.6 Application logicielle

### 3.6.1 Vue d’ensemble de l’application logicielle IC2-Micro

L’application logicielle est le logiciel standard par défaut livré avec les Variateurs de fréquence iC2-Micro. Les fonctions sont brièvement décrites dans les sections suivantes :

- Fonctions de base

- Contrôleurs

- Caractéristiques de protection

- Outils logiciels

<span id="page-27"></span>

### 3.6.2 Fonctions de base

#### 3.6.2.1 Vue d’ensemble des fonctions de base

L’application logicielle comprend un large éventail de fonctions de base qui permettent au variateur de commander n’importe quelle application à l’aide du variateur iC2-Micro.

#### 3.6.2.2 Utilisation des références

Les références provenant de sources multiples, correspondant aux besoins de contrôle de l’application, peuvent être définies librement.

Sources de référence :

- Entrées analogiques

- Entrées digitales comme entrée impulsions

- Référence provenant d’un bus de terrain

- Paramètres internes

- Référence locale depuis le panneau de commande

- Potentiomètre intégré sur le panneau de commande

Des signaux de référence peuvent être ajoutés pour générer la référence vers le variateur de fréquence. La référence finale est mise à l’échelle de -100 % à 100 %.

#### 3.6.2.3 Deux configurations

Le variateur de fréquence propose 2 configurations. Chaque configuration peut être paramétrée indépendamment pour répondre à divers besoins d’application.

Il est possible de passer d’une configuration à l’autre pendant le fonctionnement, ce qui permet un changement rapide.

#### 3.6.2.4 Rampes

Les rampes linéaire, S et S 2 sont prises en charge sur le variateur de fréquence. Les rampes linéaires assurent une accélération constante.

Les rampes sinusoïdales assurent une accélération non linéaire avec une transition en douceur au début et à la fin du processus d’accélération.

#### 3.6.2.5 Arrêt rapide

Dans certains cas, il peut être nécessaire d’arrêter l’application rapidement. À cette fin, le variateur prend en charge un temps de rampe de décélération spécifique allant de la vitesse du moteur synchrone à 0 tr/min.

#### 3.6.2.6 Sens de rotation limite

Le sens de rotation du moteur peut être préréglé pour fonctionner dans un seul sens (sens horaire ou antihoraire), évitant ainsi tout sens de rotation involontaire.

#### 3.6.2.7 Commutateur de phase moteur

Si les câbles de phase moteur ont été installés dans le mauvais ordre lors du montage, le sens de rotation peut être modifié. Il n’est alors plus nécessaire de modifier l’ordre des phases moteur.

#### 3.6.2.8 Marche par à-coups avec modes jogging

Le variateur de fréquence comporte des réglages de vitesse prédéfinis à utiliser lors de la mise en service, de la maintenance ou de l’entretien. Le fonctionnement en mode jogging est réglé à la vitesse prédéfinie.

<span id="page-28"></span>

#### 3.6.2.9 Bipasse de la fréquence

Des fréquences moteur spécifiques peuvent être contournées pendant le fonctionnement. Cette fonction permet de minimiser et d’éviter la résonance mécanique de la machine, limitant ainsi les vibrations et le bruit du système.

#### 3.6.2.10 Redémarrage automatique

En cas de défaut mineur et d’arrêt, le variateur peut effectuer un redémarrage automatique, ce qui évite de réinitialiser manuellement le variateur. Cela améliore le fonctionnement automatisé dans les systèmes contrôlés à distance. Veiller à ce que des situations dangereuses ne puissent pas se produire lors de l’utilisation du redémarrage automatique.

#### 3.6.2.11 Démarrage à la volée

Le démarrage à la volée permet au variateur de se synchroniser sur un moteur en rotation libre avant de prendre le contrôle du moteur. La prise de contrôle du moteur à la vitesse réelle minimise les contraintes mécaniques sur le système. Par exemple, cette fonction est utile dans les applications de ventilateurs et de centrifugeuses.

#### 3.6.2.12 Chute de la tension réseau

En cas de chute de la tension réseau, lorsque le variateur ne peut pas continuer à fonctionner, il est possible de sélectionner des actions prédéfinies, p. ex. arrêt, roue libre ou réalisation d’une rampe de décélération contrôlée.

#### 3.6.2.13 Sauvegarde cinétique

La sauvegarde cinétique permet au variateur de garder le contrôle s’il y a suffisamment d’énergie dans le système, par exemple en tant qu’inertie ou lors de l’abaissement d’une charge. Cela permet un arrêt contrôlé de la machine.

#### 3.6.2.14 Atténuation des résonances

Le bruit de résonance du moteur haute fréquence peut être éliminé par l’atténuation des résonances. Deux modes d’amortissement de fréquence sont disponibles : automatique et manuel.

#### 3.6.2.15 Commande de frein mécanique

Dans les applications telles que les palans simples, les palettiseurs, les entrepôts stéréoscopiques ou les convoyeurs en descente, un frein mécanique est utilisé pour maintenir la charge à l’arrêt, lorsque le moteur n’est pas contrôlé par le variateur ou lorsque l’alimentation est coupée.

La fonction de commande de frein mécanique garantit un passage en douceur entre le frein mécanique et le moteur maintenant la charge, en contrôlant l’activation et la désactivation du frein mécanique.

#### 3.6.2.16 Contrôleurs

Le variateur comporte 3 contrôleurs différents qui permettent un contrôle optimal de l’application en cours. Les contrôleurs couvrent :

- Contrôle de process

- Commande de vitesse en boucle ouverte

- Commande de couple, boucle ouverte

#### Contrôleur de process

Le contrôleur de process peut contrôler un process, par exemple dans un système où une pression, un débit ou une température constant(e) est nécessaire. Un retour de l’application est connecté au variateur, fournissant la valeur de sortie réelle. Le contrôleur garantit que la sortie correspond à la référence fournie en contrôlant la vitesse du moteur. La source de référence et les signaux de retour sont convertis et mis à l’échelle aux valeurs réelles contrôlées.

#### Contrôleur de vitesse

La commande de vitesse en boucle ouverte assure un contrôle précis de la vitesse de rotation des moteurs.

<span id="page-29"></span>

En mode boucle ouverte (sans signal de retour externe de la vitesse), il n’est pas nécessaire d’utiliser des capteurs externes. La commande de vitesse en boucle ouverte facilite l’installation et la mise en service, et élimine le risque de capteurs défectueux.

#### Contrôleur de couple

Un contrôleur de couple intégré assure un contrôle optimal du couple et prend en charge le contrôle en boucle ouverte.

### 3.6.3 Commande E/S et affichages

En fonction de la configuration matérielle du variateur, des entrées digitales et analogiques, des sorties digitales et analogiques et des sorties relais sont disponibles. Les E/S peuvent être configurées et utilisées pour commander l’application à partir du variateur.

Toutes les E/S peuvent être utilisées comme nœuds E/S distants, car elles sont toutes adressées par le bus de terrain du variateur.

### 3.6.4 Fonctions de contrôle moteur

#### 3.6.4.1 Vue d’ensemble des fonctions de contrôle moteur

Le contrôle moteur couvre un large éventail d’applications, allant des applications les plus simples aux applications nécessitant un contrôle moteur haute performance.

#### 3.6.4.2 Types de moteur

Le variateur prend en charge les moteurs standard tels que :

- Moteurs à induction

- Moteurs à magnétisation permanente

#### 3.6.4.3 Caractéristiques de charge

Différentes caractéristiques de charge sont prises en charge pour répondre aux besoins réels de l’application :

- **Couple variable :** Caractéristique de charge typique des ventilateurs et des pompes centrifuges, où la charge est proportionnelle au carré de la vitesse.

- **Couple constant :** Caractéristique de charge utilisée dans les mécanismes où le couple est nécessaire sur toute la plage de vitesse. Les applications types sont les tapis roulants, les extrudeuses, les décanteurs, les surpresseurs et les treuils.

#### 3.6.4.4 Principe Contrôle Moteur

Différents principes de contrôle peuvent être sélectionnés pour contrôler le moteur, en fonction des besoins de l’application :

- Commande U/f pour commande spéciale

- Régulation VVC+ pour les besoins des applications générales

#### 3.6.4.5 Plaque signalétique du moteur et catalogue

Les données typiques du moteur pour le variateur actuel sont préréglées en usine, ce qui permet de faire fonctionner la plupart des moteurs. Lors de la mise en service, les données réelles du moteur sont saisies dans les réglages du variateur, ce qui optimise le contrôle moteur.

#### 3.6.4.6 Adaptation automatique au moteur (AMA)

L’adaptation automatique au moteur (AMA) optimise les paramètres du moteur pour améliorer les performances de l’arbre. Sur la base des données de la plaque signalétique du moteur et des mesures du moteur à l’arrêt, les paramètres clés du moteur sont recalculés et utilisés pour affiner l’algorithme de contrôle moteur.

#### 3.6.4.7 Optimisation automatique de l’énergie (AEO)

La fonction d’optimisation automatique de l’énergie (AEO) optimise le contrôle en se concentrant sur la réduction de la consommation d’énergie au point de charge réel.

<span id="page-30"></span>

### 3.6.5 Freinage de la charge

#### 3.6.5.1 Vue d’ensemble du freinage de la charge

Lors du freinage du moteur commandé par le variateur, différentes fonctions peuvent être utilisées. La fonction spécifique est sélectionnée d’après l’application et la vitesse d’arrêt nécessaire.

#### 3.6.5.2 Freinage par résistance

Dans les cas où un freinage continu ou rapide est nécessaire, on utilise généralement un variateur équipé d’un hacheur de freinage. L’énergie excédentaire générée par le moteur pendant le freinage de l’application se dissipera dans une résistance de freinage connectée. La performance de freinage dépend de la valeur nominale spécifique du variateur et de la résistance de freinage sélectionnée.

#### 3.6.5.3 Contrôle de surtension (OVC)

Si le temps de freinage n’est pas critique ou si la charge varie, la fonction de contrôle de surtension (OVC) est utilisée pour contrôler l’arrêt de l’application. Le variateur prolonge le temps de la rampe de décélération lorsqu’il n’est pas possible de freiner pendant la période de décélération définie. Cette fonction ne doit pas être utilisée dans les applications de levage, les systèmes à forte inertie ou lorsqu’un freinage continu est nécessaire.

#### 3.6.5.4 Freinage CC

En cas de freinage à faible vitesse, il est possible d’améliorer le freinage du moteur en utilisant la fonction de freinage CC. Elle ajoute un faible courant CC au-dessus du courant CA, ce qui augmente légèrement la capacité de freinage.

#### 3.6.5.5 Freinage CA

Dans les applications avec fonctionnement non cyclique du moteur, le freinage CA peut être utilisé pour raccourcir le temps de freinage et est uniquement pris en charge pour les moteurs à induction. L’énergie excédentaire est dissipée en augmentant les pertes dans le moteur pendant le freinage.

#### 3.6.5.6 Maintien CC

Le maintien CC fournit un couple de maintien limité sur le rotor à l’arrêt.

#### 3.6.5.7 Répartition de la charge

Dans certaines applications, deux variateurs ou plus contrôlent l’application en même temps. Si l’un des variateurs freine un moteur, l’énergie excédentaire peut être transmise au bus CC d’un variateur entraînant un moteur, avec une réduction de la consommation énergétique totale. Cette fonction est pratique, par exemple, dans les décanteurs et les cardeurs, où des variateurs de plus petite puissance fonctionnent en mode générateur.

### 3.6.6 Fonctions de protection

#### 3.6.6.1 Protections du réseau

Le variateur offre une protection contre les conditions du réseau électrique susceptibles d’affecter le bon fonctionnement.

Le déséquilibre et la perte de phase du réseau sont contrôlés. Si le déséquilibre dépasse les seuils internes, un avertissement est émis et l’utilisateur peut prendre les mesures appropriées.

En cas de sous-tension ou de surtension sur le réseau, le variateur émet un avertissement et arrête le fonctionnement si le problème persiste ou dépasse des limites critiques.

#### 3.6.6.2 Fonctions de protection du variateur

Le variateur est surveillé et protégé pendant le fonctionnement.

<span id="page-31"></span>

Les capteurs de température intégrés mesurent la température réelle et fournissent des informations pertinentes pour protéger le variateur. Si la température dépasse ses conditions de température nominales, un déclassement sera appliqué. Si la température se trouve en dehors de la plage de fonctionnement autorisée, le variateur s’arrête.

Le courant du moteur est contrôlé en permanence sur les 3 phases. En cas de court-circuit entre 2 phases ou de défaut à la terre, le variateur le détecte et s’arrête immédiatement. Si le courant de sortie dépasse ses valeurs nominales en cours de fonctionnement pendant une durée supérieure à celle autorisée, le variateur s’arrête et émet une alarme de surcharge.

La tension du bus CC du variateur est contrôlée. Si elle dépasse des niveaux critiques, un avertissement est émis et le variateur s’arrête. Si le problème persiste, le variateur émet une alarme.

#### 3.6.6.3 Fonctionnalités de protection du moteur

Le variateur offre diverses fonctions pour protéger le moteur et l’application.

La mesure du courant de sortie fournit des informations pour protéger le moteur. Il est possible de détecter les surcourants, les courtscircuits, les défauts de mise à la terre et les connexions de phase moteur perdues et de mettre en place les protections appropriées.

La surveillance des limitations de vitesse, de courant et de couple fournit une protection supplémentaire au moteur et à l’application.

La protection du rotor bloqué empêche le variateur de démarrer avec un rotor moteur bloqué.

La protection thermique du moteur est fournie soit en calculant la température du moteur en fonction de la charge réelle, soit au moyen de capteurs de température externes, p. ex. PTC.

#### 3.6.6.4 Protection des composants connectés en externe

Il est possible de surveiller les options raccordées en externe, comme les résistances de freinage.

Les résistances de freinages sont contrôlées pour détecter une surcharge thermique, un court-circuit et une connexion manquante.

#### 3.6.6.5 Déclassement automatique

Le déclassement automatique du variateur permet le fonctionnement en continu même si les conditions de fonctionnement nominales sont dépassées. La température, une tension du bus CC élevée, une charge élevée du moteur ou un fonctionnement proche de 0 Hz sont des facteurs typiques qui ont une incidence. Le déclassement est généralement appliqué comme une diminution de la fréquence de commutation ou un changement du type de modulation, entraînant des pertes thermiques plus faibles.

### 3.6.7 Fonctions de surveillance

#### 3.6.7.1 Vue d’ensemble des fonctions de surveillance

Le variateur offre un large éventail de fonctions de surveillance fournissant des informations sur les conditions de fonctionnement, les conditions du réseau et les données historiques du variateur. L’accès à ces informations permet d’analyser les conditions de fonctionnement et d’identifier les défauts.

#### 3.6.7.2 Contrôle vitesse

Il est possible de contrôler la vitesse du moteur en cours de fonctionnement. Si la vitesse dépasse les limites minimale et maximale, l’utilisateur en est informé et peut entreprendre les actions appropriées.

#### 3.6.7.3 Journal des événements et compteurs d’exploitation

Le journal des événements donne accès aux derniers défauts enregistrés, fournissant des informations pertinentes pour l’analyse de ce qui s’est produit dans le variateur.

Les compteurs d’exploitation fournissent des informations sur l’utilisation du variateur. Exemples d’affichages disponibles : heures d’exploitation, heures de fonctionnement, kWh utilisé, nombre de mises sous tension, surtensions et surtempératures.

<span id="page-32"></span>

### 3.6.8 Outils logiciels

#### 3.6.8.1 Vue d’ensemble des outils logiciels

Danfoss propose une suite d’outils logiciels de bureau conçus pour offrir un fonctionnement facile et le plus haut niveau de personnalisation des variateurs de fréquence.

Les API et l’interface de dispositif Danfoss permettent d’intégrer les outils dans des systèmes et des processus commerciaux exclusifs. Les outils MyDrive® prennent en charge tout le cycle de vie du variateur, de la conception du système à l’entretien. Certains outils sont disponibles gratuitement et d’autres nécessitent un abonnement.

Pour plus d’informations sur les outils MyDrive®, voir la documentation MyDrive.

#### 3.6.8.2 MyDrive® Select

MyDrive® Select effectue le dimensionnement du variateur de fréquence en fonction des courants en charge du moteur calculés, de la température ambiante et des limitations de courant. Les résultats de dimensionnement sont disponibles en format graphique et numérique, et incluent des calculs de rendement, de pertes de puissance et de courants en charge de l’onduleur. Les documents obtenus sont disponibles au format .pdf ou .xls, et peuvent être importés dans MyDrive® Harmonics pour évaluer la distorsion harmonique ou valider la conformité aux normes et aux recommandations les plus reconnues en matière d’harmoniques.

[MyDrive® Select est disponible en tant qu’outil en ligne sur select.mydrive.danfoss.com, et en tant qu’application pour appareil mobile](https://select.mydrive.danfoss.com) pouvant être téléchargée depuis les boutiques d’applications.

#### 3.6.8.3 MyDrive® Harmonics

MyDrive® Harmonics évalue les avantages que constitue l’ajout de solutions d’atténuation des harmoniques dans une installation, et calcule la distorsion harmonique du système. L’évaluation peut être effectuée à la fois pour les nouvelles installations et lors de l’extension d’une installation existante.

La version gratuite offre une vue d’ensemble rapide des performances générales attendues du système. La version expert de MyDrive® Harmonics nécessite un abonnement, et offre d’autres fonctionnalités, notamment la possibilité d’enregistrer et de partager des projets harmoniques, d’importer des projets depuis MyDrive® Select et d’ajouter des produits d’atténuation des harmoniques Danfoss.

#### 3.6.8.4 MyDrive® ecoSmart™

MyDrive® ecoSmart™ détermine le rendement énergétique du variateur utilisé et la classe de rendement du système conformément à la norme CEI 61800-9.

MyDrive® ecoSmart™ utilise des informations sur le moteur, les points de charge et le variateur de fréquence sélectionnés pour calculer la classe de rendement et le rendement à charge partielle d’un variateur de fréquence Danfoss, soit pour un variateur autonome (CDM), soit pour un variateur équipé d’un moteur (PDS).

[MyDrive® ecoSmart™ est disponible en tant qu’outil en ligne sur ecosmart.mydrive.danfoss.com, et en tant qu’application pour appareil](https://ecosmart.mydrive.danfoss.com) mobile pouvant être téléchargée depuis les boutiques d’applications.

#### 3.6.8.5 MyDrive® Insight

MyDrive® Insight est un outil logiciel pour la mise en service, l’ingénierie et la surveillance des variateurs. MyDrive® Insight peut être utilisé pour configurer les paramètres, mettre à niveau le logiciel et configurer les fonctions de sécurité et de surveillance conditionnelle.

La sauvegarde, la restauration du système à partir d’une sauvegarde et l’enregistrement de données dans MyDrive® Insight prennent en charge l’utilisation d’une carte micro-SD comme dispositif de stockage.

## 3.7 Fonctions de freinage

### 3.7.1 Frein de maintien mécanique

Le frein de maintien mécanique monté directement sur l’arbre moteur effectue normalement un freinage statique.

<span id="page-33"></span>

**REMARQUE**

Lorsqu’un frein de maintien est compris dans une chaîne de sécurité, un variateur ne peut pas assurer le contrôle de sécurité d’un frein mécanique.

l Prévoir un circuit de redondance pour la commande de frein dans l’installation complète.

### 3.7.2 Freinage dynamique

Le freinage dynamique est effectué par :

- Freinage par résistance : Un IGBT de freinage maintient la surtension sous un certain seuil en dirigeant l’énergie de freinage du moteur vers la résistance de freinage connectée (paramètre P 3.2.1 Activation du hacheur de freinage = [1] Activation). Régler le seuil dans le paramètre P 3.2.2 Réduction de la tension du hacheur de freinage, avec une plage de 70 V pour 3x380-480 V.

- Frein CA : L’énergie de freinage est répartie dans le moteur en modifiant les conditions de perte dans celui-ci. La fonction de freinage CA ne peut pas être utilisée dans les applications avec une fréquence de cycle élevée car cela entraîne une surchauffe du moteur ( paramètre P 3.2.1 Activation du hacheur de freinage = [1] Activation).

- Freinage CC : Un courant CC en surmodulation ajouté au courant CA fonctionne comme un frein magnétique (paramètre P 5.7.3 Durée freinage CC≠0 s).

### 3.7.3 Sélection de la résistance de freinage

#### 3.7.3.1 Présentation

Pour gérer des exigences plus élevées par freinage génératorique, une résistance de freinage est nécessaire. L’utilisation d’une résistance de freinage garantit que l’énergie est absorbée par celle-ci et non par le variateur.

Si la quantité d’énergie cinétique transférée à la résistance à chaque période de freinage est inconnue, calculer la puissance moyenne à partir du temps de cycle et du temps de freinage. Le cycle d’utilisation intermittent de la résistance indique le cycle d’utilisation pendant lequel la résistance est active. Un cycle de freinage typique est présenté dans l’.

![](_img/p0033-14.png){width=684px}

**Illustration 13: Cycle de freinage type**

Le cycle d’utilisation intermittent de la résistance est calculé comme suit :

Cycle d’utilisation=tb/T

tb est le temps de freinage en secondes.

T = temps de cycle en secondes.

<span id="page-34"></span>

**Tableau 12: Freinage en surcouple Niveau de couple**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Temps de cycle (s)</td><td>120</td></tr>
<tr><td>Cycle d’utilisation du freinage au couple de 100 %</td><td>Continu</td></tr>
<tr><td>Cycle d’utilisation du freinage en surcouple (150/160 %)</td><td>40 %</td></tr>
</table>
</div>

Danfoss propose des résistances de freinage avec des cycles d’utilisation de 10 et 40 %. Si un cycle d’utilisation de 10 % est appliqué, les résistances de freinage sont capables d’absorber la puissance de freinage pendant 10 % du temps de cycle. Les 90 % restants du temps de cycle sont utilisés pour évacuer la chaleur excédentaire.

**REMARQUE**

|Vérifier que la résistance est conçue pour gérer le temps de freinage requis.|
|---|

#### 3.7.3.2 Calcul de la résistance de freinage

La charge maximale autorisée pour la résistance de freinage est indiquée comme une puissance de pointe à un cycle d’utilisation intermittent donné et peut être calculée comme suit :

où

Comme indiqué, la résistance de freinage dépend de la tension du bus CC (Udc).

**Tableau 13: Seuil de la résistance de freinage**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Taille</strong></th><th><strong>Frein actif Udc,br</strong></th><th><strong>Avertissement avant désactivation</strong></th><th><strong>Désactivation (arrêt)</strong></th></tr>
<tr><td>3x380-480 V</td><td>770 V</td><td>800 V</td><td>800 V</td></tr>
</table>
</div>

Le seuil peut être ajusté au paramètre P 3.2.2 Réduction de la tension du hacheur de freinage, avec une plage de 70 V.

|**REMARQUE**|
|---|

Plus la valeur de réduction est importante, plus rapide est la réaction vers une surcharge du générateur. À utiliser uniquement en cas de problèmes de surtension sur le bus CC.

|**REMARQUE**|
|---|
|Vérifier que la résistance de freinage peut supporter une tension de 800 V.|

#### 3.7.3.3 Calcul de la résistance de freinage recommandé par Danfoss

Danfoss recommande de calculer la résistance de freinage Rrec à l’aide de la formule suivante. La résistance de freinage recommandée garantit que le variateur peut freiner au couple de freinage le plus élevé (Mfr(%)) de 150 %.

ηmoteur est généralement à 0,80 (≤ 7,5 kW/10 HP) ; 0,85 (11-22 kW/15-30 HP).

ηVLT est généralement à 0,97.

Pour Variateurs de fréquence iC2-Micro, Rrec au couple de freinage de 150 % s’écrit :

<span id="page-35"></span>

pour les variateurs ≤ 7,5 kW (10 HP) à la sortie d’arbre.

pour les variateurs à la sortie d’arbre 11-22 kW (15-30 HP).

**REMARQUE**

La valeur de la résistance de freinage ne doit pas être supérieure à celle recommandée par Danfoss. Pour les résistances de freinage de valeur ohmique supérieure, il est possible que l’on n’obtienne pas un couple de freinage de 150 % puisque le variateur risque de se désactiver par mesure de sécurité. La résistance doit être supérieure à Rmin.

**REMARQUE**

En cas de court-circuit dans le transistor de freinage, empêcher la dissipation de puissance dans la résistance de freinage en utilisant un interrupteur réseau ou un contacteur afin de déconnecter le variateur du réseau. Le variateur peut contrôler le contacteur.

**REMARQUE**

Ne pas toucher la résistance de freinage car celle-ci peut être très chaude pendant le freinage. Pour éviter tout risque d’incendie, placer la résistance de freinage dans un environnement sûr.

#### 3.7.3.4 Contrôle avec fonction de freinage

Le frein est protégé contre les courts-circuits de la résistance de freinage. D’autre part, le transistor de freinage est contrôlé de manière à garantir la détection du court-circuit du transistor. Une sortie relais/digitale peut être utilisée pour protéger la résistance de freinage contre la surcharge causée par une panne du variateur.

Le frein permet également d’afficher la puissance instantanée et la puissance moyenne des 120 dernières secondes. Le frein peut aussi surveiller la mise sous tension et s’assurer qu’elle ne dépasse pas une limite sélectionnée dans le paramètre P 3.3.3 Limite de puissance résistance de freinage.

**AVERTISSEMENT**

La surveillance de la puissance de freinage n’est pas une fonction de sécurité. Un interrupteur thermique est nécessaire pour éviter que la puissance de freinage dépasse la limite. Le circuit de la résistance de freinage n’est pas protégé contre les fuites à la terre.

Le contrôle de surtension (OVC) (à l’exclusion de la résistance de freinage) peut être sélectionné comme fonction de freinage de remplacement au paramètre P 2.3.1 Activation du contrôleur de surtension. Cette fonction est active pour toutes les unités et permet d’éviter un arrêt si la tension du bus CC augmente. Elle génère une augmentation de la fréquence de sortie pour limiter la tension du bus CC. Cette fonction est utile, par exemple, si la rampe de décélération est trop courte pour éviter l’arrêt du variateur. La rampe de décélération est alors rallongée.

**REMARQUE**

L’OVC ne peut pas être activé lors du fonctionnement d’un moteur à magnétisation permanente (si le paramètre P 4.2.1.1 Type de moteur est réglé sur [1] PM, SPM non saillant).

<span id="page-36"></span>
