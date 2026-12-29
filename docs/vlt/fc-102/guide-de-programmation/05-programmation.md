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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Touches du LCP</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[Status]</td><td>Indique l’état du variateur et/ou du moteur.<br>Choix possible entre 3 affichages différents en appuyant sur [Status] : affichages 5 lignes, affi-chages 4 lignes ou contrôleur logique avancé.<br>Appuyer sur [Status] pour sélectionner le mode d’affichage ou pour passer au mode d’affichage à partir des modes Menu rapide, Menu principal et Alarme. Utiliser également cette touche pour passer en mode affichage simple ou double.</td></tr>
<tr><td>[Quick Menu]</td><td>Permet un accès rapide à différents menus rapides tels que :<br>• Mon menu personnel<br>• Configuration rapide<br>• Modif. effectuées<br>• Enregistrements<br>Appuyer sur [Quick Menu] pour programmer les paramètres appartenant au menu rapide. Il est possible de basculer directement entre le mode Menu rapide et le mode Menu principal.</td></tr>
<tr><td>[Main Menu]</td><td>Le menu principal est utilisé pour programmer tous les paramètres. Il est possible de basculer directement entre le mode Menu principal et le mode Menu rapide. Pour établir un raccourci de paramètre, appuyer sur [Main Menu] pendant 3 s. Ce raccourci permet d’accéder directe-ment à n’importe quel paramètre.</td></tr>
<tr><td>[Alarm Log]</td><td>Affiche une liste des cinq dernières alarmes (numérotées de A1 à A5). Pour obtenir des détails supplémentaires au sujet d’une alarme, utiliser les touches de navigation pour trouver le nu-méro de l’alarme, puis appuyer sur [OK]. Des informations concernant l’état du variateur, juste avant qu’il ne passe en mode alarme, s’affichent.</td></tr>
<tr><td>[Back]</td><td>Renvoie à l’étape ou au niveau précédent de la structure de navigation.</td></tr>
<tr><td>[Cancel]</td><td>Annule la dernière modification ou le dernier ordre tant que l’affichage n’a pas été modifié.</td></tr>
<tr><td>[Info]</td><td>Fournit des informations au sujet d’un ordre, d’un paramètre ou d’une fonction dans n’importe quelle fenêtre de visualisation. [Info] fournit des informations détaillées en cas de besoin. Pour quitter le mode Info, appuyer sur [Info], [Back] ou [Cancel].</td></tr>
<tr><td>Touches de navigation</td><td>Ces quatre touches permettent de faire défiler les différentes options disponibles dans Menu rapide, Menu principal et Journal alarme. Appuyer sur les touches pour déplacer le curseur.</td></tr>
<tr><td>[OK]</td><td>Permet de sélectionner un paramètre indiqué par le curseur ou de valider la modification d’un paramètre.</td></tr>
</table>
</div>

<span id="page-29"></span>

##### Touches de commande locales

Les touches de commande locales se trouvent en bas du panneau de commande.

**Tableau 3: Touches de commande locales et descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Touches du LCP</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[Hand On]</td><td>Permet de commander le variateur via le LCP.<br>[Hand On] démarre aussi le moteur. Il est maintenant possible d’introduire les données de vitesse du moteur à l’aide des touches de navigation. La touche peut être sélectionnée en tant que [1] Activé ou [0] Désactivé via le paramètre 0-40 Touche [Hand on] sur LCP.<br>Les signaux d’arrêt externes activés à l’aide de signaux de com-mande ou d’un bus de terrain annulent une commande de démar-rage donnée via le LCP.<br>Les signaux de commande suivants restent toujours actifs lorsque [Hand On] est activé :<br>• [Hand On]-[Off]-[Auto On]<br>• Reset<br>• Arrêt en roue libre, inverse<br>• Inversion<br>• Sélect.proc.bit 0-Sélect.proc.bit 1<br>• Commande d’arrêt de la communication série<br>• Arrêt rapide<br>• Freinage CC</td></tr>
<tr><td>[Off]</td><td>Arrête le moteur connecté. La touche peut être sélectionnée comme [1] Activé ou [0] Désactivé via le paramètre 0-41 Touche [Off] sur LCP. Si la fonction d’arrêt externe n’est pas sélectionnée et que la touche [Off] est inactive, le moteur peut être arrêté en cou-pant l’alimentation.</td></tr>
<tr><td>[Auto On]</td><td>Permet de commander le variateur à partir des bornes de com-mande et/ou de la communication série.<br>Lorsqu’un signal de démarrage est appliqué aux bornes de com-mande et/ou au bus, le variateur démarre. La touche peut être sé-lectionnée en tant que [1] Activé ou [0] Désactivé via le paramètre 0-42 Touche [Auto on] sur LCP.<br><strong>REMARQUE</strong><br>Un signal HAND-OFF-AUTO actif via les entrées digitales présente une priorité supérieure aux touches de<br>commande [Hand On] – [Auto On].</td></tr>
<tr><td>[Reset]</td><td>Utiliser la touche [Reset] pour réinitialiser le variateur après une alarme (arrêt). Elle peut être sélectionnée comme [1] Activé ou [0] Désactivé via le paramètre 0-43 Touche [Reset] sur LCP.<br>Pour établir un raccourci de paramètre, appuyer sur [Main<br>Menu] pendant 3 s. Ce raccourci permet d’accéder directement à n’importe quel paramètre.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Variable d’exploitation</strong></th><th><strong>Unité</strong></th></tr>
<tr><td>Paramètre 16-00 Mot contrôle</td><td>hex</td></tr>
<tr><td>Paramètre 16-01 Réf. [unité]</td><td>[Unité]</td></tr>
<tr><td>Paramètre 16-02 Réf. %</td><td>%</td></tr>
</table>
</div>

<span id="page-31"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Variable d’exploitation</strong></th><th><strong>Unité</strong></th></tr>
<tr><td>Paramètre 16-03 Mot état</td><td>hex</td></tr>
<tr><td>Paramètre 16-05 Valeur réelle princ. [%]</td><td>%</td></tr>
<tr><td>Paramètre 16-06 Position réelle</td><td></td></tr>
<tr><td>Paramètre 16-09 Lect.Paramétr</td><td></td></tr>
<tr><td>Paramètre 16-10 Puissance moteur [kW]</td><td>[kW]</td></tr>
<tr><td>Paramètre 16-11 Puissance moteur[CV]</td><td>[CV]</td></tr>
<tr><td>Paramètre 16-12 Tension moteur</td><td>[V]</td></tr>
<tr><td>Paramètre 16-13 Fréquence moteur</td><td>[Hz]</td></tr>
<tr><td>Paramètre 16-14 Courant moteur</td><td>[A]</td></tr>
<tr><td>Paramètre 16-15 Fréquence [%]</td><td>%</td></tr>
<tr><td>Paramètre 16-16 Couple [Nm]</td><td>Nm</td></tr>
<tr><td>Paramètre 16-17 Vitesse moteur [tr/min]</td><td>[tr/min]</td></tr>
<tr><td>Paramètre 16-18 Thermique moteur</td><td>%</td></tr>
<tr><td>Paramètre 16-20 Angle moteur</td><td></td></tr>
<tr><td>Paramètre 16-21 Torque [%] High Res.</td><td>%</td></tr>
<tr><td>Paramètre 16-22 Couple [%]</td><td>%</td></tr>
<tr><td>Paramètre 16-23 Motor Shaft Power [kW]</td><td>kW</td></tr>
<tr><td>Paramètre 16-24 Calibrated Stator Resistance</td><td>Ω</td></tr>
<tr><td>Paramètre 16-25 Torque [Nm] High</td><td>Nm</td></tr>
<tr><td>Paramètre 16-30 Tension DC Bus</td><td>V</td></tr>
<tr><td>Paramètre 16-32 Puis.Frein. /s</td><td>kW</td></tr>
<tr><td>Paramètre 16-33 Puis.Frein. /2 min</td><td>kW</td></tr>
<tr><td>Paramètre 16-34 Temp. radiateur</td><td>°C</td></tr>
<tr><td>Paramètre 16-35 Thermique onduleur</td><td>%</td></tr>
<tr><td>Paramètre 16-36 Inom</td><td>A</td></tr>
<tr><td>Paramètre 16-37 ImaxVLT</td><td>A</td></tr>
<tr><td>Paramètre 16-38 Etat ctrl log avancé (il s’agit d’un paramètre de tableau avec les sélections 16-38.0 à 16-38.3).</td><td></td></tr>
<tr><td>Paramètre 16-39 Temp. carte ctrl.</td><td>°C</td></tr>
<tr><td>Paramètre 16-40 Tampon enregistrement saturé</td><td></td></tr>
<tr><td>Paramètre 16-42 Service Log Counter</td><td></td></tr>
<tr><td>Paramètre 16-43 État actions tempo</td><td></td></tr>
<tr><td>Paramètre 16-45 Motor Phase U Current</td><td>A</td></tr>
<tr><td>Paramètre 16-46 Motor Phase V Current</td><td>A</td></tr>
<tr><td>Paramètre 16-47 Motor Phase W Current</td><td>A</td></tr>
<tr><td>Paramètre 16-48 Speed Ref. After Ramp [RPM]</td><td>tr/min</td></tr>
</table>
</div>

<span id="page-32"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Variable d’exploitation</strong></th><th><strong>Unité</strong></th></tr>
<tr><td>Paramètre 16-49 Source défaut courant</td><td></td></tr>
<tr><td>Paramètre 16-50 Réf.externe</td><td></td></tr>
<tr><td>Paramètre 16-51 Pulse Reference</td><td></td></tr>
<tr><td>Paramètre 16-52 Signal de retour [Unité]</td><td>[Unité]</td></tr>
<tr><td>Paramètre 16-53 Référence pot. dig.</td><td></td></tr>
<tr><td>Paramètre 16-57 Feedback [RPM]</td><td>tr/min</td></tr>
<tr><td>Paramètre 16-60 Entrée dig.</td><td>binaire</td></tr>
<tr><td>Paramètre 16-61 Régl.commut.born.53</td><td>V</td></tr>
<tr><td>Paramètre 16-62 Entrée ANA 53</td><td></td></tr>
<tr><td>Paramètre 16-63 Régl.commut.born.54</td><td>V</td></tr>
<tr><td>Paramètre 16-64 Entrée ANA 54</td><td></td></tr>
<tr><td>Paramètre 16-65 Sortie ANA 42 [ma]</td><td>[mA]</td></tr>
<tr><td>Paramètre 16-66 Sortie digitale [bin]</td><td>[bin]</td></tr>
<tr><td>Paramètre 16-67 Entrée impulsions 29 [Hz]</td><td>[Hz]</td></tr>
<tr><td>Paramètre 16-68 Entrée impulsions 33 [Hz]</td><td>[Hz]</td></tr>
<tr><td>Paramètre 16-69 Sortie impulsions 27 [Hz]</td><td>[Hz]</td></tr>
<tr><td>Paramètre 16-70 Sortie impulsions 29 [Hz]</td><td>[Hz]</td></tr>
<tr><td>Paramètre 16-71 Sortie relais [bin]</td><td></td></tr>
<tr><td>Paramètre 16-72 Compteur A</td><td></td></tr>
<tr><td>Paramètre 16-73 Compteur B</td><td></td></tr>
<tr><td>Paramètre 16-74 Prec. Stop Counter</td><td></td></tr>
<tr><td>Paramètre 16-80 Mot ctrl.1 bus</td><td>hex</td></tr>
<tr><td>Paramètre 16-82 Réf.1 port bus</td><td>hex</td></tr>
<tr><td>Paramètre 16-84 Impulsion démarrage</td><td>hex</td></tr>
<tr><td>Paramètre 16-85 Mot ctrl.1 port FC</td><td>hex</td></tr>
<tr><td>Paramètre 16-86 Réf.1 port FC</td><td>hex</td></tr>
<tr><td>Paramètre 16-87 Bus Readout Alarm/Warning (il s’agit d’un para-mètre de tableau avec les sélections 16-87.0 à 16-87.2).</td><td></td></tr>
<tr><td>Paramètre 16-88 Fieldbus Torque FF.</td><td></td></tr>
<tr><td>Paramètre 16-89 Configurable Alarm/Warning Word</td><td></td></tr>
<tr><td>Paramètre 16-90 Mot d’alarme</td><td>hex</td></tr>
<tr><td>Paramètre 16-92 Mot avertis.</td><td>hex</td></tr>
<tr><td>Paramètre 16-93 Mot d’avertissement 2</td><td>hex</td></tr>
<tr><td>Paramètre 16-94 Mot état élargi</td><td>hex</td></tr>
<tr><td>Paramètre 16-95 Mot état élargi 2</td><td>hex</td></tr>
<tr><td>Paramètre 16-96 Mot maintenance</td><td>hex</td></tr>
</table>
</div>

<span id="page-33"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Variable d’exploitation</strong></th><th><strong>Unité</strong></th></tr>
<tr><td>Paramètre 16-97 Mot d’alarme 3</td><td>hex</td></tr>
<tr><td>Paramètre 16-98 Warning Word 3</td><td>hex</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>Paramètre 0-01 Langue</td><td>Sélectionner la langue. Le réglage par défaut est [0] Anglais.</td></tr>
<tr><td>Paramètre 1-20 Puissance moteur [kW]</td><td>[kW]</td></tr>
<tr><td>Paramètre 1-22 Tension moteur</td><td>[V]</td></tr>
<tr><td>Paramètre 1-23 Fréq. moteur</td><td>[Hz]</td></tr>
<tr><td>Paramètre 1-24 Courant moteur</td><td>[A]</td></tr>
<tr><td>Paramètre 1-25 Vit.nom.moteur</td><td>[tr/min]</td></tr>
<tr><td>Paramètre 1-28 Ctrl rotation moteur</td><td>[Hz]</td></tr>
<tr><td>Paramètre 3-41 Temps d’accél. rampe 1</td><td>[s]</td></tr>
<tr><td>Paramètre 3-42 Temps décél. rampe 1</td><td>[s]</td></tr>
<tr><td>Paramètre 4-11 Vit. mot., limite infér. [tr/min]</td><td>[tr/min]</td></tr>
<tr><td>Paramètre 4-12 Vitesse moteur limite basse [Hz]</td><td>[Hz]</td></tr>
<tr><td>Paramètre 4-13 Vit.mot., limite supér. [tr/min]</td><td>[tr/min]</td></tr>
<tr><td>Paramètre 4-14 Vitesse moteur limite haute [Hz]</td><td>[Hz]</td></tr>
</table>
</div>

<span id="page-35"></span>

**Tableau 5: Choix de paramètres -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Paramètre</strong></th><th><strong>Réglage</strong></th></tr>
<tr><td>Paramètre 3-19 Fréq.Jog. [tr/min]</td><td>[tr/min]</td></tr>
<tr><td>Paramètre 3-11 Fréq.Jog. [Hz]<sup>(1)</sup></td><td>[Hz]</td></tr>
<tr><td>Paramètre 5-12 E.digit.born.27</td><td>[0] Inactif<sup>(2)</sup></td></tr>
<tr><td>Paramètre 5-40 Fonction relais<sup>(3)</sup></td><td></td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Q3-10 Régl. mot. avancés</strong></th><th><strong>Q3-11 Sortie ana.</strong></th><th><strong>Q3-12 Régl. horloge</strong></th><th><strong>Q3-13 Régl. affichage</strong></th></tr>
<tr><td>Paramètre 1-90 Protect. thermique mot.</td><td>Paramètre 6-50 S.born.42</td><td>Paramètre 0-70 Régler date&amp;heure</td><td>Paramètre 0-20 Affich. ligne 1.1 petit</td></tr>
<tr><td>Paramètre 1-93 Source Thermistance</td><td>Paramètre 6-51 Echelle min s.born.42</td><td>Paramètre 0-71 Format date</td><td>Paramètre 0-21 Affich. ligne 1.2 petit</td></tr>
<tr><td>Paramètre 1-29 Adaptation auto. au moteur (AMA)</td><td>Paramètre 6-52 Echelle max s.born.42</td><td>Paramètre 0-72 Format heure</td><td>Paramètre 0-22 Affich. ligne 1.3 petit</td></tr>
<tr><td>Paramètre 14-01 Fréq. commut.</td><td>–</td><td>Paramètre 0-74 Heure d’été</td><td>Paramètre 0-23 Affich. ligne 2 grand</td></tr>
<tr><td>Paramètre 4-53 Avertis. vitesse haute</td><td>–</td><td>Paramètre 0-76 Début heure d’été</td><td>Paramètre 0-24 Affich. ligne 3 grand</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 0-77 Fin heure d’été</td><td>Paramètre 0-37 Affich. texte 1</td></tr>
<tr><td>–</td><td>–</td><td>–</td><td>Paramètre 0-38 Affich. texte 2</td></tr>
<tr><td>–</td><td>–</td><td>–</td><td>Paramètre 0-39 Affich. texte 3</td></tr>
</table>
</div>

#### 5.1.12.4 Régl. fonction Q3-2 Régl.boucl.ouverte

**Tableau 7: Q3-2 Régl.boucl.ouverte**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Q3-20 Référence digitale</strong></th><th><strong>Q3-21 Référence analogique</strong></th></tr>
<tr><td>Paramètre 3-02 Référence minimale</td><td>Paramètre 3-02 Référence minimale</td></tr>
<tr><td>Paramètre 3-03 Réf. max.</td><td>Paramètre 3-03 Réf. max.</td></tr>
<tr><td>Paramètre 3-10 Réf.prédéfinie</td><td>Paramètre 6-10 Ech.min.U/born.53</td></tr>
</table>
</div>

<span id="page-39"></span>

**Tableau 7: Q3-2 Régl.boucl.ouverte -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Q3-20 Référence digitale</strong></th><th><strong>Q3-21 Référence analogique</strong></th></tr>
<tr><td>Paramètre 5-13 E.digit.born.29</td><td>Paramètre 6-11 Ech.max.U/born.53</td></tr>
<tr><td>Paramètre 5-14 E.digit.born.32</td><td>Paramètre 6-12 Ech.min.I/born.53</td></tr>
<tr><td>Paramètre 5-15 E.digit.born.33</td><td>Paramètre 6-13 Ech.max.I/born.53</td></tr>
<tr><td>–</td><td>Paramètre 6-14 Val.ret./Réf.bas.born.53</td></tr>
<tr><td>–</td><td>Paramètre 6-15 Val.ret./Réf.haut.born.53</td></tr>
</table>
</div>

#### 5.1.12.5 Régl. fonction Q3-3 Régl. boucle fermée

**Tableau 8: Q3-3 Régl. boucle fermée**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Q3-30 Consigne int. zone consigne</strong></th><th><strong>Q3-31 Consigne ext. zone consigne</strong></th><th><strong>Q3-32 Zone multiple/av.</strong></th></tr>
<tr><td>Paramètre 1-00 Mode Config.</td><td>Paramètre 1-00 Mode Config.</td><td>Paramètre 1-00 Mode Config.</td></tr>
<tr><td>Paramètre 20-12 Unité référence/retour</td><td>Paramètre 20-12 Unité référence/retour</td><td>Paramètre 3-15 Source référence 1</td></tr>
<tr><td>Paramètre 20-13 Réf./retour minimum</td><td>Paramètre 20-13 Réf./retour minimum</td><td>Paramètre 3-16 Source référence 2</td></tr>
<tr><td>Paramètre 20-14 Réf./retour maximum</td><td>Paramètre 20-14 Réf./retour maximum</td><td>Paramètre 20-00 Source retour 1</td></tr>
<tr><td>Paramètre 6-22 Ech.min.I/born.54</td><td>Paramètre 6-10 Ech.min.U/born.53</td><td>Paramètre 20-01 Conversion retour 1</td></tr>
<tr><td>Paramètre 6-24 Val.ret./Réf.bas.born.54</td><td>Paramètre 6-11 Ech.max.U/born.53</td><td>Paramètre 20-02 Unité source retour 1</td></tr>
<tr><td>Paramètre 6-25 Val.ret./Réf.haut.born.54</td><td>Paramètre 6-12 Ech.min.I/born.53</td><td>Paramètre 20-03 Source retour 2</td></tr>
<tr><td>Paramètre 6-26 Const.tps.fil.born.54</td><td>Paramètre 6-13 Ech.max.I/born.53</td><td>Paramètre 20-04 Conversion retour 2</td></tr>
<tr><td>Paramètre 6-27 Zéro signal borne 54</td><td>Paramètre 6-14 Val.ret./Réf.bas.born.53</td><td>Paramètre 20-05 Unité source retour 2</td></tr>
<tr><td>Paramètre 6-00 Temporisation/60</td><td>Paramètre 6-15 Val.ret./Réf.haut.born.53</td><td>Paramètre 20-06 Source retour 3</td></tr>
<tr><td>Paramètre 6-01 Fonction/Tempo60</td><td>Paramètre 6-22 Ech.min.I/born.54</td><td>Paramètre 20-07 Conversion retour 3</td></tr>
<tr><td>Paramètre 20-21 Consigne 1</td><td>Paramètre 6-24 Val.ret./Réf.bas.born.54</td><td>Paramètre 20-08 Unité source retour 3</td></tr>
<tr><td>Paramètre 20-81 Contrôle normal/inversé PID</td><td>Paramètre 6-25 Val.ret./Réf.haut.born.54</td><td>Paramètre 20-12 Unité référence/retour</td></tr>
<tr><td>Paramètre 20-82 Vit.dém. PID [tr/mn]</td><td>Paramètre 6-26 Const.tps.fil.born.54</td><td>Paramètre 20-13 Réf./retour minimum</td></tr>
<tr><td>Paramètre 20-83 Vit.de dém. PID [Hz]</td><td>Paramètre 6-27 Zéro signal borne 54</td><td>Paramètre 20-14 Réf./retour maximum</td></tr>
<tr><td>Paramètre 20-93 Gain proportionnel PID</td><td>Paramètre 6-00 Temporisation/60</td><td>Paramètre 6-10 Ech.min.U/born.53</td></tr>
<tr><td>Paramètre 20-94 Tps intégral PID</td><td>Paramètre 6-01 Fonction/Tempo60</td><td>Paramètre 6-11 Ech.max.U/born.53</td></tr>
<tr><td>Paramètre 20-70 Type boucle fermée</td><td>Paramètre 20-81 Contrôle normal/inversé PID</td><td>Paramètre 6-12 Ech.min.I/born.53</td></tr>
<tr><td>Paramètre 20-71 Mode réglage</td><td>Paramètre 20-82 Vit.dém. PID [tr/mn]</td><td>Paramètre 6-13 Ech.max.I/born.53</td></tr>
<tr><td>Paramètre 20-72 Modif. sortie PID</td><td>Paramètre 20-83 Vit.de dém. PID [Hz]</td><td>Paramètre 6-14 Val.ret./Réf.bas.born.53</td></tr>
<tr><td>Paramètre 20-73 Niveau de retour min.</td><td>Paramètre 20-93 Gain proportionnel PID</td><td>Paramètre 6-15 Val.ret./Réf.haut.born.53</td></tr>
<tr><td>Paramètre 20-74 Niveau de retour max.</td><td>Paramètre 20-94 Tps intégral PID</td><td>Paramètre 6-16 Const.tps.fil.born.53</td></tr>
<tr><td>Paramètre 20-79 Régl. auto PID</td><td>Paramètre 20-70 Type boucle fermée</td><td>Paramètre 6-17 Zéro signal borne 53</td></tr>
<tr><td>–</td><td>Paramètre 20-71 Mode réglage</td><td>Paramètre 6-20 Ech.min.U/born.54</td></tr>
<tr><td>–</td><td>Paramètre 20-72 Modif. sortie PID</td><td>Paramètre 6-21 Ech.max.U/born.54</td></tr>
<tr><td>–</td><td>Paramètre 20-73 Niveau de retour min.</td><td>Paramètre 6-22 Ech.min.I/born.54</td></tr>
</table>
</div>

<span id="page-40"></span>

**Tableau 8: Q3-3 Régl. boucle fermée -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Q3-30 Consigne int. zone consigne</strong></th><th><strong>Q3-31 Consigne ext. zone consigne</strong></th><th><strong>Q3-32 Zone multiple/av.</strong></th></tr>
<tr><td>–</td><td>Paramètre 20-74 Niveau de retour max.</td><td>Paramètre 6-23 Ech.max.I/born.54</td></tr>
<tr><td>–</td><td>Paramètre 20-79 Régl. auto PID</td><td>Paramètre 6-24 Val.ret./Réf.bas.born.54</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 6-25 Val.ret./Réf.haut.born.54</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 6-26 Const.tps.fil.born.54</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 6-27 Zéro signal borne 54</td></tr>
<tr><td></td><td>–</td><td>Paramètre 6-00 Temporisation/60</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 6-01 Fonction/Tempo60</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 4-56 Avertis.retour bas</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 4-57 Avertis.retour haut</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-20 Fonction de retour</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-21 Consigne 1</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-22 Consigne 2</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-81 Contrôle normal/inversé PID</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-82 Vit.dém. PID [tr/mn]</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-83 Vit.de dém. PID [Hz]</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-93 Gain proportionnel PID</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-94 Tps intégral PID</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-70 Type boucle fermée</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-71 Mode réglage</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-72 Modif. sortie PID</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-73 Niveau de retour min.</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-74 Niveau de retour max.</td></tr>
<tr><td>–</td><td>–</td><td>Paramètre 20-79 Régl. auto PID</td></tr>
</table>
</div>

#### 5.1.12.6 Régl. fonction Q3-4 Réglages application

**Tableau 9: Q3-4 Réglages application**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Q3-40 Fonctions ventilateur</strong></th><th><strong>Q3-41 Fonctions pompe</strong></th><th><strong>Q3-42 Fonctions compresseur</strong></th></tr>
<tr><td>Paramètre 22-60 Fonct. courroi. cassée</td><td>Paramètre 22-20 Config. auto puiss.faible</td><td>Paramètre 1-03 Caract.couple</td></tr>
<tr><td>Paramètre 22-61 Coupl.courroi.cassée</td><td>Paramètre 22-21 Détect.puiss.faible</td><td>Paramètre 1-71 Retard démar.</td></tr>
<tr><td>Paramètre 22-62 Retar.courroi.cassée</td><td>Paramètre 22-22 Détect. fréq. basse</td><td>Paramètre 22-75 Protect. court-circuit</td></tr>
<tr><td>Paramètre 4-64 Régl. bipasse semi-auto</td><td>Paramètre 22-23 Fonct. abs débit</td><td>Paramètre 22-76 Tps entre 2 démarrages</td></tr>
<tr><td>Paramètre 1-03 Caract.couple</td><td>Paramètre 22-24 Retard abs. débit</td><td>Paramètre 22-77 Tps de fct min.</td></tr>
<tr><td>Paramètre 22-22 Détect. fréq. basse</td><td>Paramètre 22-40 Retard abs. débit</td><td>Paramètre 5-01 Mode born.27</td></tr>
<tr><td>Paramètre 22-23 Fonct. abs débit</td><td>Paramètre 22-41 Tps de veille min.</td><td>Paramètre 5-02 Mode born.29</td></tr>
<tr><td>Paramètre 22-24 Retard abs. débit</td><td>Paramètre 22-42 Vit. réveil [tr/min]</td><td>Paramètre 5-12 E.digit.born.27</td></tr>
<tr><td>Paramètre 22-40 Tps de fct min.</td><td>Paramètre 22-43 Vit. réveil [Hz]</td><td>Paramètre 5-13 E.digit.born.29</td></tr>
</table>
</div>

<span id="page-41"></span>

**Tableau 9: Q3-4 Réglages application -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Q3-40 Fonctions ventilateur</strong></th><th><strong>Q3-41 Fonctions pompe</strong></th><th><strong>Q3-42 Fonctions compresseur</strong></th></tr>
<tr><td>Paramètre 22-41 Tps de veille min.</td><td>Paramètre 22-44 Différence réf/ret. réveil</td><td>Paramètre 5-40 Fonction relais</td></tr>
<tr><td>Paramètre 22-42 Vit. réveil [tr/min]</td><td>Paramètre 22-45 Consign.surpres.</td><td>Paramètre 1-73 Démarr. volée</td></tr>
<tr><td>Paramètre 22-43 Vit. réveil [Hz]</td><td>Paramètre 22-46 Tps surpression max.</td><td>Paramètre 1-86 Arrêt vit. basse [tr/min]</td></tr>
<tr><td>Paramètre 22-44 Différence réf/ret. réveil</td><td>Paramètre 22-26 Fonct. pompe à sec</td><td>Paramètre 1-87 Arrêt vit. basse [Hz]</td></tr>
<tr><td>Paramètre 22-45 Consign.surpres.</td><td>Paramètre 22-27 Retar.pomp.à sec</td><td>–</td></tr>
<tr><td>Paramètre 22-46 Tps surpression max.</td><td>Paramètre 22-80 Compensat. débit</td><td>–</td></tr>
<tr><td>Paramètre 2-10 Fonction Frein et Surtension</td><td>Paramètre 22-81 Approx. courbe linéaire-quadratique</td><td>–</td></tr>
<tr><td>Paramètre 2-16 Courant max. frein CA</td><td>Paramètre 22-82 Calcul pt de travail</td><td>–</td></tr>
<tr><td>Paramètre 2-17 Contrôle Surtension</td><td>Paramètre 22-83 Vit abs débit [tr/min]</td><td>–</td></tr>
<tr><td>Paramètre 1-73 Démarr. volée</td><td>Paramètre 22-84 Vit. abs. débit [Hz]</td><td>–</td></tr>
<tr><td>Paramètre 1-71 Retard démar.</td><td>Paramètre 22-85 Vit pt de fonctionnement [tr/min]</td><td>–</td></tr>
<tr><td>Paramètre 1-80 Fonction à l’arrêt</td><td>Paramètre 22-86 Vit. à pt de fonctionnement [Hz]</td><td>–</td></tr>
<tr><td>Paramètre 2-00 I maintien/préchauff.CC</td><td>Paramètre 22-87 Pression à vit. ss débit</td><td>–</td></tr>
<tr><td>Paramètre 4-10 Sens de rotation du moteur</td><td>Paramètre 22-88 Pression à vit. nominal</td><td>–</td></tr>
<tr><td>–</td><td>Paramètre 22-89 Débit pt de fonctionnement</td><td>–</td></tr>
<tr><td>–</td><td>Paramètre 22-90 Débit à vit. nom.</td><td>–</td></tr>
<tr><td>–</td><td>Paramètre 1-03 Caract.couple</td><td>–</td></tr>
<tr><td>–</td><td>Paramètre 1-73 Démarr. volée</td><td>–</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>635 tr/min</td><td>0,44 A 1 (1)</td></tr>
<tr><td>Réglages dém.</td><td>1-7*</td></tr>
<tr><td colspan="2">1 - 71 Retard démar.<br>00.0s</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Touches du LCP</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Touches de navigation</td><td>Ces deux touches de navigation permettent de faire défiler les différentes options dispo-nibles dans Menu rapide et Menu principal. Appuyer sur les touches pour déplacer le cur-seur.</td></tr>
<tr><td>[OK]</td><td>Permet de sélectionner un paramètre indiqué par le curseur ou de valider la modification d’un paramètre.</td></tr>
</table>
</div>

**Touches de commande locales :** Les touches de commande locales se trouvent en bas du panneau de commande.

**Tableau 11: Touches de commande locales et descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Touches du LCP</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[Hand On]</td><td>Permet de commander le variateur via le LCP.<br>[Hand On] démarre aussi le moteur. Il est maintenant possible d’introduire les données de vitesse du moteur à l’aide des touches de navigation. La touche peut être sélectionnée en tant que [1] Activé ou [0] Désactivé via le paramètre 0-40 Touche [Hand on] sur LCP.<br>Les signaux d’arrêt externes activés à l’aide de signaux de com-mande ou d’un bus de terrain annulent une commande de démar-rage donnée via le LCP.<br>Les signaux de commande suivants restent toujours actifs lorsque [Hand On] est activé :<br>• [Hand On]-[Off]-[Auto On]<br>• Reset<br>• Arrêt en roue libre, inverse<br>• Inversion<br>• Sélection process lsb – Sélection process msb<br>• Commande d’arrêt de la communication série<br>• Arrêt rapide<br>• Freinage CC</td></tr>
<tr><td>[Off]</td><td>Arrête le moteur connecté. La touche peut être sélectionnée comme [1] Activé ou [0] Désactivé via le paramètre 0-41 Touche [Off] sur LCP.<br>Si aucune fonction d’arrêt externe n’est sélectionnée et que la touche [Off] est inactive, le moteur peut être arrêté en coupant l’alimentation.</td></tr>
</table>
</div>

<span id="page-47"></span>

**Tableau 11: Touches de commande locales et descriptions -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Touches du LCP</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[Auto On]</td><td>Permet de commander le variateur à partir des bornes de com-mande et/ou de la communication série.<br>Lorsqu’un signal de démarrage est appliqué aux bornes de com-mande et/ou au bus, le variateur démarre. La touche peut être sé-lectionnée en tant que [1] Activé ou [0] Désactivé via le paramètre 0-42 Touche [Auto on] sur LCP.<br><strong>REMARQUE</strong><br>Un signal HAND-OFF-AUTO actif via les entrées digitales présente une priorité supérieure aux touches de<br>commande [Hand On] – [Auto On].</td></tr>
<tr><td>[Reset]</td><td>Permet de réinitialiser le variateur après une alarme (arrêt). Elle peut être sélectionnée comme [1] Activé ou [0] Désactivé via le pa-ramètre 0-43 Touche [Reset] sur LCP.</td></tr>
</table>
</div>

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
