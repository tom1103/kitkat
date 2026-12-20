# 5 Programmation

## 5.1 Panneau de commande local graphique

### 5.1.1 Vue d’ensemble du LCP

Programmer facilement le variateur via le panneau de commande local (LCP).

![](_img/p0026-05.png){width=682px}

**Illustration 9: LCP**

- 1 Affichage graphique avec lignes d’état. 2 Touches de menu et voyants – pour modifier des paramètres et basculer entre les fonctions d’affichage.

- 3 Touches de navigation et voyants. 4 Touches de fonctionnement et voyants. a Ligne d’état : message d’état contenant des icônes et des b Lignes 1-2 : lignes de données de l’opérateur présentant graphiques. des données définies ou sélectionnées. Ajouter jusqu’à une ligne supplémentaire en appuyant sur [Status].

- c Ligne d’état : messages d’état affichant un texte.

L’écran du LCP peut afficher jusqu’à cinq éléments de variables d’exploitation lors de l’affichage associé à _Etat_ .

**REMARQUE**

Si le démarrage est retardé, le LCP affiche le message INITIALISATION jusqu’à ce qu’il soit prêt. L’ajout ou le retrait d’options peut retarder le démarrage.

<span id="page-27"></span>

### 5.1.2 Écran LCD

L’écran dispose d’un rétroéclairage et affiche 6 lignes alphanumériques. Les lignes d’affichage indiquent le sens de rotation (flèche), le process sélectionné ainsi que le process de programmation. Il est divisé en 3 sections.

##### Partie supérieure

La partie supérieure affiche jusqu’à 2 mesures en état d’exploitation normal.

**REMARQUE**

Le numéro EM-x au milieu de la ligne supérieure indique le process actif dans les groupes de paramètres 24-0x Emergency Mode et 24-4x Emergency Mode 2. Le process du mode d’urgence actif peut également être consulté au paramètre 0-17 Active Emergency Setup.

##### Partie centrale

La ligne du haut affiche jusqu’à 5 mesures avec l’unité correspondante, indépendamment de l’état (sauf en cas d’avertissement ou d’alarme).

##### Partie inférieure

La partie inférieure indique en permanence l’état du variateur en mode _État_ .

![](_img/p0027-11.png){width=682px}

**Illustration 10: Vue d’ensemble de l’écran**

Le process actif (sélectionné comme process actif au paramètre 0-10 Process actuel) est indiqué. Lors de la programmation d’un process autre que le process actif, le numéro du process programmé apparaît à droite.

##### Réglage du contraste de l’affichage

Appuyer sur [Status] et [▲] pour assombrir l’affichage.

Appuyer sur [Status] et sur [▼] pour éclaircir l’affichage.

La plupart des configurations de paramètres peuvent être modifiées immédiatement via le LCP, à moins qu’un mot de passe n’ait été créé via le paramètre 0-60 Mt de passe menu princ. ou le paramètre 0-65 Mot de passe menu personnel.

##### Voyants

En cas de dépassement de certaines valeurs de seuil, les voyants d’alarme et/ou d’avertissement s’allument et un texte d’état et d’alarme s’affiche sur le LCP. Le voyant de tension est activé lorsque le variateur est alimenté par la tension réseau, par une borne du bus CC ou par une alimentation externe 24 V. Le rétroéclairage est également allumé.

- LED verte/Marche : indique que la section de contrôle fonctionne.

- LED jaune/Avert. : indique un avertissement.

- LED rouge clignotante/Alarme : indique une alarme.

<span id="page-28"></span>

Actif Avertis.

Alarme

**Illustration 11: Voyants**

### 5.1.3 Touches du LCP

##### Touches de commande

Les touches de commande sont réparties en fonctions. Les touches situées sous l’écran et les voyants sont utilisés pour configurer des paramètres, notamment le choix des indications de l’affichage en cours de fonctionnement normal.

**Tableau 2: Touches du LCP et descriptions**

|**Touches du LCP**|**Description**|
|---|---|
|[Status]|Indique l’état du variateur et/ou du moteur.<br>Choix possible entre 3 affichages différents en appuyant sur [Status] : affichages 5 lignes, affi-<br>chages 4 lignes ou contrôleur logique avancé.<br>Appuyer sur [Status] pour sélectionner le mode d’affichage ou pour passer au mode<br>d’affichage à partir des modes Menu rapide, Menu principal et Alarme. Utiliser également<br>cette touche pour passer en mode affichage simple ou double.|
|[Quick Menu]|Permet un accès rapide à différents menus rapides tels que :<br>l<br>Mon menu personnel<br>l<br>Configuration rapide<br>l<br>Modif. effectuées<br>l<br>Enregistrements<br>Appuyer sur [Quick Menu] pour programmer les paramètres appartenant au menu rapide. Il<br>est possible de basculer directement entre le mode Menu rapide et le mode Menu principal.|
|[Main Menu]|Le menu principal est utilisé pour programmer tous les paramètres. Il est possible de basculer<br>directement entre le mode Menu principal et le mode Menu rapide. Pour établir un raccourci<br>de paramètre, appuyer sur [Main Menu] pendant 3 s. Ce raccourci permet d’accéder directe-<br>ment à n’importe quel paramètre.|
|[Alarm Log]|Affiche une liste des cinq dernières alarmes (numérotées de A1 à A5). Pour obtenir des détails<br>supplémentaires au sujet d’une alarme, utiliser les touches de navigation pour trouver le nu-<br>méro de l’alarme, puis appuyer sur [OK]. Des informations concernant l’état du variateur, juste<br>avant qu’il ne passe en mode alarme, s’affichent.|
|[Back]|Renvoie à l’étape ou au niveau précédent de la structure de navigation.|
|[Cancel]|Annule la dernière modification ou le dernier ordre tant que l’affichage n’a pas été modifié.|
|[Info]|Fournit des informations au sujet d’un ordre, d’un paramètre ou d’une fonction dans<br>n’importe quelle fenêtre de visualisation. [Info] fournit des informations détaillées en cas de<br>besoin. Pour quitter le mode Info, appuyer sur [Info], [Back] ou [Cancel].|
|Touches de navigation|Ces quatre touches permettent de faire défiler les différentes options disponibles dans Menu<br>rapide, Menu principal et Journal alarme. Appuyer sur les touches pour déplacer le curseur.|
|[OK]|Permet de sélectionner un paramètre indiqué par le curseur ou de valider la modification d’un<br>paramètre.|

<span id="page-29"></span>

##### Touches de commande locales

Les touches de commande locales se trouvent en bas du panneau de commande.

**Tableau 3: Touches de commande locales et descriptions**

|**Touches du LCP**|**Description**|
|---|---|
|[Hand On]|Permet de commander le variateur via le LCP.<br>[Hand On] démarre aussi le moteur. Il est maintenant possible<br>d’introduire les données de vitesse du moteur à l’aide des touches<br>de navigation. La touche peut être sélectionnée en tant que[1]<br>Activéou[0] Désactivévia le paramètre 0-40 Touche [Hand on] sur<br>LCP.<br>Les signaux d’arrêt externes activés à l’aide de signaux de com-<br>mande ou d’un bus de terrain annulent une commande de démar-<br>rage donnée via le LCP.<br>Les signaux de commande suivants restent toujours actifs lorsque<br>[Hand On] est activé :<br>l<br>[Hand On]-[Off]-[Auto On]<br>l<br>Reset<br>l<br>Arrêt en roue libre, inverse<br>l<br>Inversion<br>l<br>Sélect.proc.bit 0-Sélect.proc.bit 1<br>l<br>Commande d’arrêt de la communication série<br>l<br>Arrêt rapide<br>l<br>Freinage CC|
|[Off]|Arrête le moteur connecté. La touche peut être sélectionnée<br>comme[1] Activéou[0] Désactivévia le paramètre 0-41 Touche<br>[Off] sur LCP. Si la fonction d’arrêt externe n’est pas sélectionnée et<br>que la touche [Off] est inactive, le moteur peut être arrêté en cou-<br>pant l’alimentation.|
|[Auto On]|Permet de commander le variateur à partir des bornes de com-<br>mande et/ou de la communication série.<br>Lorsqu’un signal de démarrage est appliqué aux bornes de com-<br>mande et/ou au bus, le variateur démarre. La touche peut être sé-<br>lectionnée en tant que[1] Activéou[0] Désactivévia le paramètre<br>0-42 Touche [Auto on] sur LCP.|
||**REMARQUE**|
||Un signal HAND-OFF-AUTO actif via les entrées digitales<br>présente une priorité supérieure aux touches de<br>commande [Hand On] – [Auto On].|
|[Reset]|Utiliser la touche [Reset] pour réinitialiser le variateur après une<br>alarme (arrêt). Elle peut être sélectionnée comme[1] Activéou[0]<br>Désactivé via le paramètre 0-43 Touche [Reset] sur LCP.<br>Pour établir un raccourci de paramètre, appuyer sur [Main<br>Menu] pendant 3 s. Ce raccourci permet d’accéder directement à<br>n’importe quel paramètre.|

<span id="page-30"></span>

### 5.1.4 Transfert rapide de réglages des paramètres entre plusieurs variateurs

Une fois la configuration d’un variateur terminée, enregistrer les données dans le LCP. Raccorder le LCP à un autre variateur et copier les réglages des paramètres sur le nouveau variateur.

### 5.1.5 Transfert de données

#### 5.1.5.1 Transfert de données du variateur vers le LCP

1. Accéder au paramètre 0-50 Copie LCP.

2. Appuyer sur [OK].

3. Sélectionner [1] Lect.PAR.LCP.

4. Appuyer sur [OK].

#### 5.1.5.2 Transfert de données du LCP vers le variateur

1. Accéder au paramètre 0-50 Copie LCP.

2. Appuyer sur [OK].

3. Sélectionner [2] Ecrit.PAR. LCP.

4. Appuyer sur [OK].

### 5.1.6 Mode d’affichage

En fonctionnement normal, il est possible d’indiquer en continu jusqu’à 5 variables d’exploitation différentes dans la section centrale : 1.1, 1.2 et 1.3 ainsi que 2 et 3.

### 5.1.7 Mode d’affichage – Sélection des affichages

Il est possible d’alterner entre les 3 écrans d’affichage de l’état en appuyant sur [Status].

Les variables d’exploitation avec différents formatages sont affichées dans chaque écran d’état (écran d’état I, écran d’état II et écran d’état III).

Se reporter au <u>Tableau 4 pour voir les mesures pouvant être liées à chacune des variables d’exploitation. Lorsque des options sont</u> installées, des mesures supplémentaires sont disponibles.

Définir les liens :

- Paramètre 0-20 Affich. ligne 1.1 petit.

- Paramètre 0-21 Affich. ligne 1.2 petit.

- Paramètre 0-22 Affich. ligne 1.3 petit.

- Paramètre 0-23 Affich. ligne 2 grand.

- Paramètre 0-24 Affich. ligne 3 grand.

Chaque paramètre d’affichage sélectionné dans les paramètres 0-20 Affich. ligne 1.1 petit à 0-24 Affich. ligne 3 grand dispose de sa propre échelle et de ses propres chiffres après l’éventuelle virgule décimale. Plus la valeur numérique d’un paramètre est élevée, moins il y a de chiffres après la virgule.

Exemple : affichage du courant 5,25 A, 15,2 A, 105 A.

**Tableau 4: Unités**

|**Variable d’exploitation**|**Unité**|
|---|---|
|Paramètre 16-00 Mot contrôle|hex|
|Paramètre 16-01 Réf. [unité]|[Unité]|
|Paramètre 16-02 Réf. %|%|

<span id="page-31"></span>

|**Variable d’exploitation**|**Unité**|
|---|---|
|Paramètre 16-03 Mot état|hex|
|Paramètre 16-05 Valeur réelle princ. [%]|%|
|Paramètre 16-06 Position réelle||
|Paramètre 16-09 Lect.Paramétr||
|Paramètre 16-10 Puissance moteur [kW]|[kW]|
|Paramètre 16-11 Puissance moteur[CV]|[CV]|
|Paramètre 16-12 Tension moteur|[V]|
|Paramètre 16-13 Fréquence moteur|[Hz]|
|Paramètre 16-14 Courant moteur|[A]|
|Paramètre 16-15 Fréquence [%]|%|
|Paramètre 16-16 Couple [Nm]|Nm|
|Paramètre 16-17 Vitesse moteur [tr/min]|[tr/min]|
|Paramètre 16-18 Thermique moteur|%|
|Paramètre 16-20 Angle moteur||
|Paramètre 16-21 Torque [%] High Res.|%|
|Paramètre 16-22 Couple [%]|%|
|Paramètre 16-23 Motor Shaft Power [kW]|kW|
|Paramètre 16-24 Calibrated Stator Resistance|Ω|
|Paramètre 16-25 Torque [Nm] High|Nm|
|Paramètre 16-30 Tension DC Bus|V|
|Paramètre 16-32 Puis.Frein. /s|kW|
|Paramètre 16-33 Puis.Frein. /2 min|kW|
|Paramètre 16-34 Temp. radiateur|°C|
|Paramètre 16-35 Thermique onduleur|%|
|Paramètre 16-36 Inom|A|
|Paramètre 16-37 ImaxVLT|A|
|Paramètre 16-38 Etat ctrl log avancé(il s’agit d’un paramètre de<br>tableau avec les sélections 16-38.0 à 16-38.3).||
|Paramètre 16-39 Temp. carte ctrl.|°C|
|Paramètre 16-40 Tampon enregistrement saturé||
|Paramètre 16-42 Service Log Counter||
|Paramètre 16-43 État actions tempo||
|Paramètre 16-45 Motor Phase U Current|A|
|Paramètre 16-46 Motor Phase V Current|A|
|Paramètre 16-47 Motor Phase W Current|A|
|Paramètre 16-48 Speed Ref. After Ramp [RPM]|tr/min|

<span id="page-32"></span>

|**Variable d’exploitation**|**Unité**|
|---|---|
|Paramètre 16-49 Source défaut courant||
|Paramètre 16-50 Réf.externe||
|Paramètre 16-51 Pulse Reference||
|Paramètre 16-52 Signal de retour [Unité]|[Unité]|
|Paramètre 16-53 Référence pot. dig.||
|Paramètre 16-57 Feedback [RPM]|tr/min|
|Paramètre 16-60 Entrée dig.|binaire|
|Paramètre 16-61 Régl.commut.born.53|V|
|Paramètre 16-62 Entrée ANA 53||
|Paramètre 16-63 Régl.commut.born.54|V|
|Paramètre 16-64 Entrée ANA 54||
|Paramètre 16-65 Sortie ANA 42 [ma]|[mA]|
|Paramètre 16-66 Sortie digitale [bin]|[bin]|
|Paramètre 16-67 Entrée impulsions 29 [Hz]|[Hz]|
|Paramètre 16-68 Entrée impulsions 33 [Hz]|[Hz]|
|Paramètre 16-69 Sortie impulsions 27 [Hz]|[Hz]|
|Paramètre 16-70 Sortie impulsions 29 [Hz]|[Hz]|
|Paramètre 16-71 Sortie relais [bin]||
|Paramètre 16-72 Compteur A||
|Paramètre 16-73 Compteur B||
|Paramètre 16-74 Prec. Stop Counter||
|Paramètre 16-80 Mot ctrl.1 bus|hex|
|Paramètre 16-82 Réf.1 port bus|hex|
|Paramètre 16-84 Impulsion démarrage|hex|
|Paramètre 16-85 Mot ctrl.1 port FC|hex|
|Paramètre 16-86 Réf.1 port FC|hex|
|Paramètre 16-87 Bus Readout Alarm/Warning(il s’agit d’un para-<br>mètre de tableau avec les sélections 16-87.0 à 16-87.2).||
|Paramètre 16-88 Fieldbus Torque FF.||
|Paramètre 16-89 Configurable Alarm/Warning Word||
|Paramètre 16-90 Mot d’alarme|hex|
|Paramètre 16-92 Mot avertis.|hex|
|Paramètre 16-93 Mot d’avertissement 2|hex|
|Paramètre 16-94 Mot état élargi|hex|
|Paramètre 16-95 Mot état élargi 2|hex|
|Paramètre 16-96 Mot maintenance|hex|

<span id="page-33"></span>

|**Variable d’exploitation**|**Unité**|
|---|---|
|Paramètre 16-97 Mot d’alarme 3|hex|
|Paramètre 16-98 Warning Word 3|hex|

### 5.1.8 Écran d’état

#### 5.1.8.1 Écran d’état I

L’état lecture est standard après le démarrage ou l’initialisation. Appuyer sur [Info] pour consulter les informations relatives aux unités liées aux variables d’exploitation affichées (1.1, 1.2, 1.3, 2 et 3). Consulter les variables d’exploitation dans l’illustration suivante.

![](_img/p0033-06.png){width=682px}

**Illustration 12: Écran d’état I**

#### 5.1.8.2 Écran d’état II

Consulter les variables d’exploitation (1.1, 1.2, 1.3 et 2) dans l’illustration suivante. Dans l’exemple, vitesse, courant moteur, puissance moteur et fréquence sont sélectionnés dans la première et la deuxième ligne.

![](_img/p0033-10.png){width=682px}

**Illustration 13: Écran d’état II**

#### 5.1.8.3 Écran d’état III

Cet état indique l’événement et l’action du contrôleur logique avancé.

![](_img/p0033-14.png){width=682px}

**Illustration 14: Écran d’état III**

<span id="page-34"></span>

### 5.1.9 Configuration des paramètres

Le variateur est conçu pour s’adapter à des applications très variées. Le variateur propose deux modes de programmation :

- Mode Menu principal

- Mode Menu rapide

Le mode Menu principal permet d’accéder à tous les paramètres.

Le mode Menu rapide permet de faire fonctionner le variateur en ne définissant que quelques paramètres de base.

Les paramètres peuvent être modifiés en mode Menu principal ou Menu rapide.

### 5.1.10 Fonctions de la touche [Quick Menu]

Appuyer sur [Quick Menu] pour afficher une liste des différentes zones du menu rapide.

![](_img/p0034-10.png){width=682px}

**Illustration 15: Menus rapides**

Sélectionner _Q1 Mon menu personnel_ pour afficher les paramètres personnels sélectionnés. Ces paramètres sont sélectionnés au paramètre 0-25 Mon menu personnel. On peut ajouter jusqu’à 50 paramètres différents dans ce menu.

Sélectionner _Q2 Config. rapide_ pour accéder à une sélection de paramètres de manière à faire fonctionner le moteur de manière quasi optimale. Les réglages par défaut des autres paramètres prennent en compte les fonctions de commande souhaitées et la configuration des entrées/sorties de signaux (bornes de commande).

Les paramètres sont sélectionnés à l’aide des touches de navigation. Les paramètres du <u>Tableau 5 sont accessibles.</u>

**Tableau 5: Choix de paramètres**

|**Paramètre**|**Réglage**|
|---|---|
|Paramètre 0-01 Langue|Sélectionner la langue. Le réglage par défaut est[0] Anglais.|
|Paramètre 1-20 Puissance moteur [kW]|[kW]|
|Paramètre 1-22 Tension moteur|[V]|
|Paramètre 1-23 Fréq. moteur|[Hz]|
|Paramètre 1-24 Courant moteur|[A]|
|Paramètre 1-25 Vit.nom.moteur|[tr/min]|
|Paramètre 1-28 Ctrl rotation moteur|[Hz]|
|Paramètre 3-41 Temps d’accél. rampe 1|[s]|
|Paramètre 3-42 Temps décél. rampe 1|[s]|
|Paramètre 4-11 Vit. mot., limite infér. [tr/min]|[tr/min]|
|Paramètre 4-12 Vitesse moteur limite basse [Hz]|[Hz]|
|Paramètre 4-13 Vit.mot., limite supér. [tr/min]|[tr/min]|
|Paramètre 4-14 Vitesse moteur limite haute [Hz]|[Hz]|

<span id="page-35"></span>

**Tableau 5: Choix de paramètres -** (suite)

|**Paramètre**|**Réglage**|
|---|---|
|Paramètre 3-19 Fréq.Jog. [tr/min]|[tr/min]|
|Paramètre 3-11 Fréq.Jog. [Hz]<sup>(1)</sup>|[Hz]|
|Paramètre 5-12 E.digit.born.27|[0] Inactif<sup>(2)</sup>|
|Paramètre 5-40 Fonction relais<sup>(3)</sup>||

_1) Les informations affichées dépendent des sélections effectuées au paramètre 0-02 Unité vit. mot. et au paramètre 0-03 Réglages régionaux. Les réglages par défaut du paramètre 0-02 Unité vit. mot. et du paramètre 0-03 Réglages régionaux dépendent de la région du monde où le variateur est livré, mais ils peuvent être reprogrammés si nécessaire._

_2) Si_ [0] Inactif _est sélectionné à la borne 27, aucune connexion à +24 V n’est nécessaire sur cette borne._

_3) Le paramètre 5-40 est un tableau. Choisir entre [0] Relay 1 ou [1] Relay 2. Le réglage standard est [0] Relay 1 avec l’option par défaut [9] Alarme._

**REMARQUE**

Si [0] Inactif est sélectionné au paramètre 5-12 E.digit.born.27, le démarrage peut être activé sans raccorder +24 V à la borne 27.

Sélectionner _Modif. effectuées_ pour obtenir des informations concernant :

- les 10 dernières modifications. Utiliser les touches de navigation [▲] [▼] pour faire défiler les 10 derniers paramètres modifiés.

- les modifications apportées depuis le réglage par défaut.

Sélectionner _Enregistrements_ pour obtenir des informations concernant les lignes d’affichage. Les informations apparaissent sous forme graphique. Seuls les paramètres sélectionnés entre le paramètre 0-20 Affich. ligne 1.1 petit et le paramètre 0-24 Affich. ligne 3 grand peuvent être visualisés. Il est possible de mémoriser jusqu’à 120 exemples à des fins de référence ultérieure.

### 5.1.11 Programmation dans Config. rapide

Cette procédure montre un exemple de programmation de la rampe de décélération dans Config. rapide.

###### Procédure

1. Sélectionner _Config. rapide_ .

   -  Le paramètre 0-01 Langue apparaît dans Config. rapide.

2. Appuyer sur [▼] de façon répétée jusqu’à ce que le paramètre 3-42 Temps décél. rampe 1 apparaisse avec le réglage par défaut de 20 s.

3. Appuyer sur [OK].

4. Appuyer sur [￿] pour mettre en surbrillance le 3e chiffre avant la virgule.

5. Remplacer _0_ par _1_ en appuyant sur [▲].

6. Appuyer sur [￿] pour mettre le chiffre _2_ en surbrillance.

7. Remplacer _2_ par _0_ en appuyant sur [▼].

8. Appuyer sur [OK].

 Le temps de rampe de décélération est désormais réglé sur 100 s.

### 5.1.12 Vue d’ensemble de Régl. fonction

#### 5.1.12.1 Régl. fonction

Régl. fonction facilite l’accès à tous les paramètres requis pour la plupart des applications HVAC, notamment :

- La plupart des ventilateurs de retour et d’alimentation VAV et CAV

<span id="page-36"></span>

- Les ventilateurs de tour de refroidissement

- Les pompes primaires

- Les pompes secondaires

- Les pompes de retour d’eau du condenseur

- Autres applications de pompe, ventilateur et compresseur.

#### 5.1.12.2 Accès à Régl. fonction

1. Allumer le variateur.

![](_img/p0036-08.png){width=638px}

2. Appuyer sur [Quick Menu].

![](_img/p0036-10.png){width=638px}

3. Appuyer sur [▲] et [▼] pour faire défiler jusqu’à _Régl. fonction_ .

<span id="page-37"></span>

![](_img/p0037-01.png){width=638px}

   -  Les options de Régl. fonction apparaissent.

4. Sélectionner _Q3-1 Régl. généraux_ et appuyer sur [OK].

![](_img/p0037-04.png){width=638px}

5. Appuyer sur [▲] et [▼] pour faire défiler jusqu’à _Q3-11 Sortie ana_ et appuyer sur [OK].

![](_img/p0037-06.png){width=638px}

6. Sélectionner le paramètre 6-50 S.born.42 et appuyer sur [OK].

<span id="page-38"></span>

![](_img/p0038-01.png){width=638px}

7. Appuyer sur [▲] et [▼] pour choisir entre les différentes options et appuyer sur [OK] pour sélectionner.

![](_img/p0038-03.png){width=638px}

#### 5.1.12.3 Régl. fonction Q3-1 Régl. généraux

**Tableau 6: Q3-1 Régl. généraux**

|**Q3-10 Régl. mot. avancés**|**Q3-11 Sortie ana.**|**Q3-12 Régl. horloge**|**Q3-13 Régl. affichage**|
|---|---|---|---|
|Paramètre 1-90 Protect.<br>thermique mot.|Paramètre 6-50 S.born.42|Paramètre 0-70 Régler<br>date&heure|Paramètre 0-20 Affich. ligne 1.1<br>petit|
|Paramètre 1-93 Source<br>Thermistance|Paramètre 6-51 Echelle min<br>s.born.42|Paramètre 0-71 Format date|Paramètre 0-21 Affich. ligne 1.2<br>petit|
|Paramètre 1-29 Adaptation<br>auto. au moteur (AMA)|Paramètre 6-52 Echelle max<br>s.born.42|Paramètre 0-72 Format heure|Paramètre 0-22 Affich. ligne 1.3<br>petit|
|Paramètre 14-01 Fréq. commut.|–|Paramètre 0-74 Heure d’été|Paramètre 0-23 Affich. ligne 2<br>grand|
|Paramètre 4-53 Avertis. vitesse<br>haute|–|Paramètre 0-76 Début heure<br>d’été|Paramètre 0-24 Affich. ligne 3<br>grand|
|–|–|Paramètre 0-77 Fin heure d’été|Paramètre 0-37 Affich. texte 1|
|–|–|–|Paramètre 0-38 Affich. texte 2|
|–|–|–|Paramètre 0-39 Affich. texte 3|

#### 5.1.12.4 Régl. fonction Q3-2 Régl.boucl.ouverte

**Tableau 7: Q3-2 Régl.boucl.ouverte**

|**Q3-20 Référence digitale**|**Q3-21 Référence analogique**|
|---|---|
|Paramètre 3-02 Référence minimale|Paramètre 3-02 Référence minimale|
|Paramètre 3-03 Réf. max.|Paramètre 3-03 Réf. max.|
|Paramètre 3-10 Réf.prédéfinie|Paramètre 6-10 Ech.min.U/born.53|

<span id="page-39"></span>

**Tableau 7: Q3-2 Régl.boucl.ouverte -** (suite)

|**Q3-20 Référence digitale**|**Q3-21 Référence analogique**|
|---|---|
|Paramètre 5-13 E.digit.born.29|Paramètre 6-11 Ech.max.U/born.53|
|Paramètre 5-14 E.digit.born.32|Paramètre 6-12 Ech.min.I/born.53|
|Paramètre 5-15 E.digit.born.33|Paramètre 6-13 Ech.max.I/born.53|
|–|Paramètre 6-14 Val.ret./Réf.bas.born.53|
|–|Paramètre 6-15 Val.ret./Réf.haut.born.53|

#### 5.1.12.5 Régl. fonction Q3-3 Régl. boucle fermée

**Tableau 8: Q3-3 Régl. boucle fermée**

|**Q3-30 Consigne int. zone consigne**|**Q3-31 Consigne ext. zone consigne**|**Q3-32 Zone multiple/av.**|
|---|---|---|
|Paramètre 1-00 Mode Config.|Paramètre 1-00 Mode Config.|Paramètre 1-00 Mode Config.|
|Paramètre 20-12 Unité référence/retour|Paramètre 20-12 Unité référence/retour|Paramètre 3-15 Source référence 1|
|Paramètre 20-13 Réf./retour minimum|Paramètre 20-13 Réf./retour minimum|Paramètre 3-16 Source référence 2|
|Paramètre 20-14 Réf./retour maximum|Paramètre 20-14 Réf./retour maximum|Paramètre 20-00 Source retour 1|
|Paramètre 6-22 Ech.min.I/born.54|Paramètre 6-10 Ech.min.U/born.53|Paramètre 20-01 Conversion retour 1|
|Paramètre 6-24 Val.ret./Réf.bas.born.54|Paramètre 6-11 Ech.max.U/born.53|Paramètre 20-02 Unité source retour 1|
|Paramètre 6-25 Val.ret./Réf.haut.born.54|Paramètre 6-12 Ech.min.I/born.53|Paramètre 20-03 Source retour 2|
|Paramètre 6-26 Const.tps.fil.born.54|Paramètre 6-13 Ech.max.I/born.53|Paramètre 20-04 Conversion retour 2|
|Paramètre 6-27 Zéro signal borne 54|Paramètre 6-14 Val.ret./Réf.bas.born.53|Paramètre 20-05 Unité source retour 2|
|Paramètre 6-00 Temporisation/60|Paramètre 6-15 Val.ret./Réf.haut.born.53|Paramètre 20-06 Source retour 3|
|Paramètre 6-01 Fonction/Tempo60|Paramètre 6-22 Ech.min.I/born.54|Paramètre 20-07 Conversion retour 3|
|Paramètre 20-21 Consigne 1|Paramètre 6-24 Val.ret./Réf.bas.born.54|Paramètre 20-08 Unité source retour 3|
|Paramètre 20-81 Contrôle normal/inversé<br>PID|Paramètre 6-25 Val.ret./Réf.haut.born.54|Paramètre 20-12 Unité référence/retour|
|Paramètre 20-82 Vit.dém. PID [tr/mn]|Paramètre 6-26 Const.tps.fil.born.54|Paramètre 20-13 Réf./retour minimum|
|Paramètre 20-83 Vit.de dém. PID [Hz]|Paramètre 6-27 Zéro signal borne 54|Paramètre 20-14 Réf./retour maximum|
|Paramètre 20-93 Gain proportionnel PID|Paramètre 6-00 Temporisation/60|Paramètre 6-10 Ech.min.U/born.53|
|Paramètre 20-94 Tps intégral PID|Paramètre 6-01 Fonction/Tempo60|Paramètre 6-11 Ech.max.U/born.53|
|Paramètre 20-70 Type boucle fermée|Paramètre 20-81 Contrôle normal/inversé<br>PID|Paramètre 6-12 Ech.min.I/born.53|
|Paramètre 20-71 Mode réglage|Paramètre 20-82 Vit.dém. PID [tr/mn]|Paramètre 6-13 Ech.max.I/born.53|
|Paramètre 20-72 Modif. sortie PID|Paramètre 20-83 Vit.de dém. PID [Hz]|Paramètre 6-14 Val.ret./Réf.bas.born.53|
|Paramètre 20-73 Niveau de retour min.|Paramètre 20-93 Gain proportionnel PID|Paramètre 6-15 Val.ret./Réf.haut.born.53|
|Paramètre 20-74 Niveau de retour max.|Paramètre 20-94 Tps intégral PID|Paramètre 6-16 Const.tps.fil.born.53|
|Paramètre 20-79 Régl. auto PID|Paramètre 20-70 Type boucle fermée|Paramètre 6-17 Zéro signal borne 53|
|–|Paramètre 20-71 Mode réglage|Paramètre 6-20 Ech.min.U/born.54|
|–|Paramètre 20-72 Modif. sortie PID|Paramètre 6-21 Ech.max.U/born.54|
|–|Paramètre 20-73 Niveau de retour min.|Paramètre 6-22 Ech.min.I/born.54|

<span id="page-40"></span>

**Tableau 8: Q3-3 Régl. boucle fermée -** (suite)

|**Q3-30 Consigne int. zone consigne**|**Q3-31 Consigne ext. zone consigne**|**Q3-32 Zone multiple/av.**|
|---|---|---|
|–|Paramètre 20-74 Niveau de retour max.|Paramètre 6-23 Ech.max.I/born.54|
|–|Paramètre 20-79 Régl. auto PID|Paramètre 6-24 Val.ret./Réf.bas.born.54|
|–|–|Paramètre 6-25 Val.ret./Réf.haut.born.54|
|–|–|Paramètre 6-26 Const.tps.fil.born.54|
|–|–|Paramètre 6-27 Zéro signal borne 54|
||–|Paramètre 6-00 Temporisation/60|
|–|–|Paramètre 6-01 Fonction/Tempo60|
|–|–|Paramètre 4-56 Avertis.retour bas|
|–|–|Paramètre 4-57 Avertis.retour haut|
|–|–|Paramètre 20-20 Fonction de retour|
|–|–|Paramètre 20-21 Consigne 1|
|–|–|Paramètre 20-22 Consigne 2|
|–|–|Paramètre 20-81 Contrôle normal/inversé<br>PID|
|–|–|Paramètre 20-82 Vit.dém. PID [tr/mn]|
|–|–|Paramètre 20-83 Vit.de dém. PID [Hz]|
|–|–|Paramètre 20-93 Gain proportionnel PID|
|–|–|Paramètre 20-94 Tps intégral PID|
|–|–|Paramètre 20-70 Type boucle fermée|
|–|–|Paramètre 20-71 Mode réglage|
|–|–|Paramètre 20-72 Modif. sortie PID|
|–|–|Paramètre 20-73 Niveau de retour min.|
|–|–|Paramètre 20-74 Niveau de retour max.|
|–|–|Paramètre 20-79 Régl. auto PID|

#### 5.1.12.6 Régl. fonction Q3-4 Réglages application

**Tableau 9: Q3-4 Réglages application**

|**Q3-40 Fonctions ventilateur**|**Q3-41 Fonctions pompe**|**Q3-42 Fonctions compresseur**|
|---|---|---|
|Paramètre 22-60 Fonct. courroi. cassée|Paramètre 22-20 Config. auto puiss.faible|Paramètre 1-03 Caract.couple|
|Paramètre 22-61 Coupl.courroi.cassée|Paramètre 22-21 Détect.puiss.faible|Paramètre 1-71 Retard démar.|
|Paramètre 22-62 Retar.courroi.cassée|Paramètre 22-22 Détect. fréq. basse|Paramètre 22-75 Protect. court-circuit|
|Paramètre 4-64 Régl. bipasse semi-auto|Paramètre 22-23 Fonct. abs débit|Paramètre 22-76 Tps entre 2 démarrages|
|Paramètre 1-03 Caract.couple|Paramètre 22-24 Retard abs. débit|Paramètre 22-77 Tps de fct min.|
|Paramètre 22-22 Détect. fréq. basse|Paramètre 22-40 Retard abs. débit|Paramètre 5-01 Mode born.27|
|Paramètre 22-23 Fonct. abs débit|Paramètre 22-41 Tps de veille min.|Paramètre 5-02 Mode born.29|
|Paramètre 22-24 Retard abs. débit|Paramètre 22-42 Vit. réveil [tr/min]|Paramètre 5-12 E.digit.born.27|
|Paramètre 22-40 Tps de fct min.|Paramètre 22-43 Vit. réveil [Hz]|Paramètre 5-13 E.digit.born.29|

<span id="page-41"></span>

**Tableau 9: Q3-4 Réglages application -** (suite)

|**Q3-40 Fonctions ventilateur**|**Q3-41 Fonctions pompe**|**Q3-42 Fonctions compresseur**|
|---|---|---|
|Paramètre 22-41 Tps de veille min.|Paramètre 22-44 Différence réf/ret. réveil|Paramètre 5-40 Fonction relais|
|Paramètre 22-42 Vit. réveil [tr/min]|Paramètre 22-45 Consign.surpres.|Paramètre 1-73 Démarr. volée|
|Paramètre 22-43 Vit. réveil [Hz]|Paramètre 22-46 Tps surpression max.|Paramètre 1-86 Arrêt vit. basse [tr/min]|
|Paramètre 22-44 Différence réf/ret. réveil|Paramètre 22-26 Fonct. pompe à sec|Paramètre 1-87 Arrêt vit. basse [Hz]|
|Paramètre 22-45 Consign.surpres.|Paramètre 22-27 Retar.pomp.à sec|–|
|Paramètre 22-46 Tps surpression max.|Paramètre 22-80 Compensat. débit|–|
|Paramètre 2-10 Fonction Frein et<br>Surtension|Paramètre 22-81 Approx. courbe linéaire-<br>quadratique|–|
|Paramètre 2-16 Courant max. frein CA|Paramètre 22-82 Calcul pt de travail|–|
|Paramètre 2-17 Contrôle Surtension|Paramètre 22-83 Vit abs débit [tr/min]|–|
|Paramètre 1-73 Démarr. volée|Paramètre 22-84 Vit. abs. débit [Hz]|–|
|Paramètre 1-71 Retard démar.|Paramètre 22-85 Vit pt de fonctionnement<br>[tr/min]|–|
|Paramètre 1-80 Fonction à l’arrêt|Paramètre 22-86 Vit. à pt de<br>fonctionnement [Hz]|–|
|Paramètre 2-00 I maintien/préchauff.CC|Paramètre 22-87 Pression à vit. ss débit|–|
|Paramètre 4-10 Sens de rotation du moteur|Paramètre 22-88 Pression à vit. nominal|–|
|–|Paramètre 22-89 Débit pt de<br>fonctionnement|–|
|–|Paramètre 22-90 Débit à vit. nom.|–|
|–|Paramètre 1-03 Caract.couple|–|
|–|Paramètre 1-73 Démarr. volée|–|

### 5.1.13 Mode Menu principal

Appuyer sur [Main Menu] pour entrer dans le mode Menu principal. L’affichage de l’illustration suivante apparaît à l’écran. Les parties centrale et basse de l’écran répertorient une liste de groupes de paramètres qui peuvent être sélectionnés à l’aide des touches [▲] et [▼].

|1107 tr/min       3,84 A|1(1)|6.13|
|---|---|---|
|Main Menu<br>0-** Fonction./Affichage||e30bp06|
|2-** Freins<br>1-** Charge/moteur|||
|3-** Références/rampes|||

**Illustration 16: Mode Menu principal**

Chaque paramètre a un nom et un numéro qui restent les mêmes quel que soit le mode de programmation. En mode Menu principal, les paramètres sont répartis en groupes. Le premier chiffre du numéro de paramètre (en partant de la gauche) indique le numéro du groupe de paramètres.

<span id="page-42"></span>

Tous les paramètres peuvent être modifiés dans le menu principal. Cependant, selon le choix de configuration (paramètre 1-00 Mode Config.), certains paramètres peuvent être masqués. Boucle ouverte, par exemple, masque tous les paramètres PID et l’activation d’autres options affiche un plus grand nombre de groupes de paramètres.

### 5.1.14 Sélection des paramètres

En mode Menu principal, les paramètres sont répartis en groupes. Sélectionner un groupe de paramètres à l’aide des touches de navigation.

Après avoir choisi un groupe, sélectionner un paramètre à l’aide des touches de navigation.

La partie centrale de l’écran indique le numéro et le nom du paramètre ainsi que sa valeur.

|740 tr/min|10,64 A|1 [1]|7.10|
|---|---|---|---|
|Réglages de base||0-0*|p06|
|0-01 Langue|||e30b|
|[0] Anglais||||

**Illustration 17: Sélection des paramètres**

### 5.1.15 Modification de données

La procédure de modification des données est identique en mode Menu rapide et Menu principal. Appuyer sur [OK] pour modifier le paramètre sélectionné.

La procédure de modification de la valeur du paramètre sélectionné dépend du fait que celui-ci représente une valeur numérique ou un texte.

### 5.1.16 Modification d’une valeur de texte

Si le paramètre sélectionné est un texte, le modifier à l’aide des touches [▲] [▼].

Placer le curseur sur la valeur à enregistrer et appuyer sur [OK].

|740 tr/min<br>0 -01  Langue<br>Réglages de base|10,64 A|1 [1]<br>0-0*|e30bp068.11|
|---|---|---|---|
|[0] English||||

**Illustration 18: Modification d’une valeur de texte**

### 5.1.17 Modification d’une valeur de donnée

Si le paramètre sélectionné affiche une valeur de données numérique, modifier cette valeur à l’aide des touches de navigation [￿] [￿] et [▲] [▼]. Appuyer sur les touches [￿] [￿] pour déplacer le curseur horizontalement.

|113 tr/min|1,78 A|1(1)|9.10|
|---|---|---|---|
|Proc.dépend.charge<br>1 - 60 Comp.charge||1-6*|e30bp06|
|à vit.basse||||
|100 %||||

**Illustration 19: Modification d’une valeur de donnée**

<span id="page-43"></span>

Appuyer sur les touches [▲] [▼] pour modifier la valeur des données. [▲] augmente la valeur, tandis que [▼] la réduit. Placer le curseur sur la valeur à enregistrer et appuyer sur [OK].

![](_img/p0043-02.png){width=682px}

**Illustration 20: Enregistrement d’une valeur de donnée**

### 5.1.18 Modification à l’infini d’une valeur de données numérique

Si le paramètre sélectionné affiche une valeur de données numérique, sélectionner un chiffre à l’aide des touches [￿] [￿].

|635 tr/min|0,44 A|1 (1)|
|---|---|---|
|Réglages dém.||1-7*|
|1 - 71 Retard démar.|||
|00.0s|||

|e30bp073.10|
|---|

**Illustration 21: Sélection d’un chiffre**

Modifier le chiffre sélectionné à l’infini à l’aide de [▲] [▼]. Le curseur indique le chiffre sélectionné. Placer le curseur sur le chiffre à enregistrer et appuyer sur [OK].

|957 tr/min<br>11,58 A|1 (1)|72.10|
|---|---|---|
|1-71 Temps couple dém. élevé<br>Réglages dém.|1-7*|e30bp0|
|0   s<br>4|||

**Illustration 22: Enregistrement**

### 5.1.19 Valeur, progressivement

Certains paramètres peuvent être modifiés progressivement. Cela s’applique à :

- Paramètre 1-20 Puissance moteur [kW]

- Paramètre 1-22 Tension moteur.

- Paramètre 1-23 Fréq. moteur.

Cela signifie que les paramètres sont modifiés soit en tant que groupe de valeurs de données numériques, soit en tant que valeurs de données numériques variant à l’infini.

### 5.1.20 Affichage et programmation des paramètres indexés

Les paramètres sont indexés en cas de placement dans une pile roulante. Les paramètres 15-30 Journal alarme : code à 15-32 Journal alarme : heure contiennent une mémoire des défauts, qui peut être consultée. Sélectionner un paramètre, appuyer sur [OK] et utiliser les touches [▲] [▼] pour faire défiler le journal des valeurs.

### 5.1.21 Modification des valeurs de paramètres indexés

Modification du paramètre 3-10 Réf.prédéfinie à titre d’exemple.

<span id="page-44"></span>

###### Procédure

1. Choisir un paramètre, appuyer sur [OK] et utiliser les touches [▲] [▼] pour naviguer dans les valeurs indexées.

2. Pour modifier la valeur du paramètre, sélectionner la valeur indexée et appuyer sur [OK].

3. Modifier la valeur en appuyant sur [▲] [▼].

4. Pour accepter la nouvelle valeur, appuyer sur [OK].

5. Appuyer sur [Cancel] pour annuler. Appuyer sur [Back] pour quitter le paramètre.

## 5.2 Panneau de commande numérique

### 5.2.1 Vue d’ensemble du LCP numérique

![](_img/p0044-09.png){width=682px}

**Illustration 23: NLCP**

![](_img/p0044-11.png){width=696px}

###### Ligne d’affichage

Messages d’état composés d’icônes et d’une valeur numérique.

###### Voyants

- LED verte/Marche : indique que la section de commande est active.

- LED jaune/Avert. : indique un avertissement.

<span id="page-45"></span>

- LED rouge clignotante/Alarme : indique une alarme.

### 5.2.2 Touches du LCP, LCP numérique

Les touches de commande sont réparties en fonctions. Les touches situées sous l’écran et les voyants sont utilisés pour configurer des paramètres, notamment le choix des indications de l’affichage en cours de fonctionnement normal.

**Tableau 10: Touches du LCP et descriptions**

![](_img/p0045-05.png){width=698px}

*Illustration 24: Mode État*

*Illustration 25: Alarme*

*Illustration 26: Menu principal/Config. rapide*

<span id="page-46"></span>

**Tableau 10: Touches du LCP et descriptions -** (suite)

|**Touches du LCP**|**Description**|
|---|---|
|Touches de navigation|Ces deux touches de navigation permettent de faire défiler les différentes options dispo-|
||nibles dans Menu rapide et Menu principal. Appuyer sur les touches pour déplacer le cur-|
||seur.|
|[OK]|Permet de sélectionner un paramètre indiqué par le curseur ou de valider la modification<br>d’un paramètre.|

**Touches de commande locales :** Les touches de commande locales se trouvent en bas du panneau de commande.

**Tableau 11: Touches de commande locales et descriptions**

|**Touches du LCP**|**Description**|
|---|---|
|[Hand On]|Permet de commander le variateur via le LCP.<br>[Hand On] démarre aussi le moteur. Il est maintenant possible<br>d’introduire les données de vitesse du moteur à l’aide des touches<br>de navigation. La touche peut être sélectionnée en tant que[1]<br>Activéou[0] Désactivévia le paramètre 0-40 Touche [Hand on] sur<br>LCP.<br>Les signaux d’arrêt externes activés à l’aide de signaux de com-<br>mande ou d’un bus de terrain annulent une commande de démar-<br>rage donnée via le LCP.<br>Les signaux de commande suivants restent toujours actifs lorsque<br>[Hand On] est activé :|
||l<br>[Hand On]-[Off]-[Auto On]|
||l<br>Reset|
||l<br>Arrêt en roue libre, inverse|
||l<br>Inversion|
||l<br>Sélection process lsb – Sélection process msb|
||l<br>Commande d’arrêt de la communication série<br>l<br>Arrêt rapide|
||l<br>Freinage CC|
|[Off]|Arrête le moteur connecté. La touche peut être sélectionnée<br>comme[1] Activéou[0] Désactivévia le paramètre 0-41 Touche<br>[Off] sur LCP.|
||Si aucune fonction d’arrêt externe n’est sélectionnée et que la<br>touche_[Off]_est inactive, le moteur peut être arrêté en coupant<br>l’alimentation.|

<span id="page-47"></span>

**Tableau 11: Touches de commande locales et descriptions -** (suite)

|**Touches du LCP**|**Description**|
|---|---|
|[Auto On]|Permet de commander le variateur à partir des bornes de com-<br>mande et/ou de la communication série.<br>Lorsqu’un signal de démarrage est appliqué aux bornes de com-<br>mande et/ou au bus, le variateur démarre. La touche peut être sé-<br>lectionnée en tant que[1] Activéou[0] Désactivévia leparamètre<br>0-42 Touche [Auto on] sur LCP.|
||**REMARQUE**|
||Un signal HAND-OFF-AUTO actif via les entrées digitales<br>présente une priorité supérieure aux touches de<br>commande [Hand On] – [Auto On].|
|[Reset]|Permet de réinitialiser le variateur après une alarme (arrêt). Elle<br>peut être sélectionnée comme[1] Activéou[0] Désactivévia le pa-<br>ramètre 0-43 Touche [Reset] sur LCP.|

## 5.3 Restauration des réglages par défaut d’usine

### 5.3.1 Restauration des réglages d’usine par défaut via l’initialisation recommandée

**REMARQUE**

##### PERTE DE DONNÉES

La restauration des réglages par défaut entraîne une perte de la programmation, des données moteur, de la localisation et des dossiers de surveillance.

l Pour réaliser une sauvegarde, charger les données vers le LCP avant l’initialisation.

1. Appuyer deux fois sur [Main Menu] pour accéder aux paramètres.

2. Accéder au paramètre 14-22 Mod. exploitation et appuyer sur [OK].

Le paramètre 14-22 Mod. exploitation ne réinitialise pas les réglages suivants :

      - ¢ Heures de fonctionnement.

      - ¢ Options de communication série.

      - ¢ Réglages du menu personnel.

      - ¢ Mémoire des défauts, journal des alarmes et autres fonctions de surveillance.

   3. Faire défiler jusqu’à _Initialisation_ et appuyer sur [OK].

   4. Mettre l’unité hors tension et attendre que l’affichage s’éteigne.

   5. Mettre l’unité sous tension. Les réglages des paramètres par défaut sont restaurés lors du démarrage. Le démarrage prend un peu plus de temps que d’habitude.

   6. Après l’apparition de l’ _alarme 80, Init. variateur_ , appuyer sur [Reset].

- 5.3.2 Restauration des réglages d’usine par défaut via l’initialisation manuelle

<span id="page-48"></span>

**REMARQUE**

##### PERTE DE DONNÉES

La restauration des réglages par défaut entraîne une perte de la programmation, des données moteur, de la localisation et des dossiers de surveillance.

l Pour réaliser une sauvegarde, charger les données vers le LCP avant l’initialisation.

**REMARQUE**

Une initialisation manuelle réinitialise aussi les réglages de la communication série, du filtre RFI et de la mémoire des défauts.

###### Procédure

1. Mettre l’unité hors tension et attendre que l’affichage s’éteigne.

2. Appuyer simultanément sur [Status], [Main Menu] et [OK] lors de la mise sous tension de l’unité (environ 5 s ou jusqu’à ce qu’un clic retentisse et que le ventilateur démarre).

L’initialisation manuelle ne réinitialise pas les réglages des paramètres suivants :

- ¢ Paramètre 15-00 Heures mises ss tension

- ¢ Paramètre 15-03 Mise sous tension

- ¢ Paramètre 15-04 Surtemp.

- ¢ Paramètre 15-05 Surtension

Le démarrage prend un peu plus de temps que d’habitude.

<span id="page-49"></span>
