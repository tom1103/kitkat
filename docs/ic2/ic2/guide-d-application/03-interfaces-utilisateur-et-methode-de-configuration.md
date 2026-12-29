# 3 Interfaces utilisateur et méthode de configuration

## 3.1 Vue d’ensemble des interfaces utilisateur

Pour interagir avec le variateur iC2-Micro, utiliser soit le panneau de commande comme interface directe, soit MyDrive® Insight, qui est un outil PC permettant d’interagir plus efficacement avec le variateur.

Le variateur iC2-Micro dispose d’un panneau de commande avec écran, boutons de commande et indicateurs de statut. L’utilisation de MyDrive® Insight permet d’accéder au variateur à distance.

## 3.2 Panneau de commande

### 3.2.1 Vue d’ensemble du panneau de commande

Le chapitre fournit une vue d’ensemble des divers panneaux de commande, des éléments associés, des fonctions et fonctionnalités essentielles, ainsi que des instructions succinctes sur l’utilisation du panneau de commande.

### 3.2.2 Panneau de commande et panneau de commande 2.0 OP2

Le variateur comporte deux types de panneaux de commande :

- **Panneau de commande :** Il est intégré et livré par défaut avec le variateur. Les boutons et indicateurs du panneau de commande sont décrits au point 3.2.3 <u>Boutons et indicateurs du panneau de commande.</u>

- **Panneau de commande 2.0 OP2 :** Un panneau de commande (accessoire) en option qui offre une meilleure expérience utilisateur. Ce type de panneau de commande permet de configurer facilement le variateur à l’aide de paramètres, de surveiller l’état du variateur et de visualiser les notifications d’événements. Les boutons et indicateurs du panneau de commande 2.0 OP2 sont décrits au point <u>3.2.5 Boutons et indicateurs du panneau de commande 2.0 OP2.</u>

Vue d’ensemble du panneau de commande 2.0 OP2.

- Interface utilisateur monochrome 2,03".

- LED visuelles indiquant l’état du variateur.

- Commande le variateur et facilite le basculement entre opération locale et à distance.

- L’affichage multilingue améliore la clarté des paramètres, des sélections et des informations d’état.

- L’affichage des paramètres prend en charge les caractères alphanumériques, les caractères spéciaux, les nombres entiers, les virgules flottantes, les listes de sélection et les instructions de configuration des données d’application.

- Les réglages des paramètres peuvent être copiés aisément sur d’autres variateurs pour une mise en service facilitée.

- Le panneau de commande 2.0 OP2 présente un indice de protection nominal IP20.

- L’installation sur porte d’armoire à l’aide d’un kit de montage en option offre une protection IP55.

<span id="page-23"></span>

### 3.2.3 Boutons et indicateurs du panneau de commande

![](_img/p0023-02.png){width=682px}

*Illustration 1: Panneau de commande*

- 1 Indicateurs de statut 3 Home/Menu 5 Arrêt/Reset 7 Bas 9 Démarrage 11 Distant/local 13 Potentiomètre 15 Écran principal

- 2 Témoins de fonctionnement 4 Gauche 6 Haut 8 Témoin de marche 10 Retour 12 OK 14 Indicateurs de statut

**Tableau 2: Boutons de fonctionnement et potentiomètre**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>Home/Menu</td><td>Bascule entre l’affichage d’état et le menu principal.<br>Appuyer longuement pour accéder au menu de raccourcis permettant de lire et de modifier rapidement les para-mètres.</td></tr>
<tr><td>Haut/bas</td><td>Commute l’état/le groupe de paramètres/les numéros de paramètres et règle les valeurs des paramètres.</td></tr>
<tr><td>Gauche</td><td>Déplace le curseur d’un bit vers la gauche.</td></tr>
<tr><td>Retour</td><td>Permet de revenir à l’étape précédente de la structure du menu ou d’annuler le réglage pendant l’ajustement des valeurs des paramètres.</td></tr>
<tr><td>OK</td><td>Confirme l’opération.</td></tr>
<tr><td>Distant/local</td><td>Bascule entre le mode distant et le mode local.</td></tr>
<tr><td>Démarrage</td><td>Démarre le variateur en mode local.</td></tr>
<tr><td rowspan="2">Arrêt/Reset</td><td>Arrête le variateur en mode local.</td></tr>
<tr><td>Réinitialise le variateur pour effacer un défaut.</td></tr>
<tr><td>Potentiomètre</td><td>Modifie la valeur de référence lorsque celle-ci est sélectionnée comme potentiomètre.</td></tr>
</table>
</div>

<span id="page-24"></span>

**Tableau 3: Voyants de statut**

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
<tr><td>ST2</td><td>Se reporter au Tableau 6.</td></tr>
</table>
</div>

**Tableau 4: Témoins lumineux de fonctionnement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>WARN</td><td>Allumé en permanence en cas d’avertissement.</td></tr>
<tr><td>READY</td><td>Allumé en permanence lorsque le variateur est prêt.</td></tr>
<tr><td>FAULT</td><td>Clignote en cas d’erreur.</td></tr>
</table>
</div>

**Tableau 5: Voyant de fonctionnement**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Nom</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td rowspan="3">RUN</td><td>Actif : Le variateur est en fonctionnement normal.</td></tr>
<tr><td>Inactif : Le variateur s’est arrêté.</td></tr>
<tr><td>Clignotement : Pendant le processus d’arrêt du moteur ; ou le variateur a reçu un ordre RUN, mais aucune fré-quence en sortie.</td></tr>
</table>
</div>

**Tableau 6: Voyant de configuration multiple**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ST2</strong></th><th><strong>Inactif</strong></th><th><strong>Actif</strong></th><th><strong>Clignotement</strong></th><th><strong>Clignotement rapide</strong></th></tr>
<tr><td>Process actuel<sup>(1)</sup></td><td>Proc.1</td><td>Proc. 2</td><td>Proc. 1</td><td>Proc.2</td></tr>
<tr><td>Programmation process<sup>(2)</sup></td><td>Proc.1</td><td>Proc. 2</td><td>Proc. 2</td><td>Proc.1</td></tr>
</table>
</div>

_1) Sélectionner le process actif au paramètre_ P6.6.1 Process actif _._

_2) Sélectionner la programmation process au paramètre_ P 6.6.2 Process actif _._

### 3.2.4 Configuration de base du panneau de commande

#### 3.2.4.1 Vue d’ensemble de la configuration de base du panneau de commande.

Voici quelques-unes des configurations de base du panneau de commande :

- Afficher l’état du moteur et du variateur, y compris les avertissements et les défauts.

- Accéder aux menus pour afficher ou modifier les réglages des paramètres du variateur.

Après la mise sous tension du variateur, appuyer sur le bouton _Home/Menu_ pour basculer entre l’affichage d’état et le menu principal. Utiliser les boutons _Haut/Bas_ pour sélectionner les éléments, puis appuyer sur le bouton _OK_ pour valider.

<span id="page-25"></span>

**Illustration 2: Fonctionnement avec le panneau de commande**

#### 3.2.4.2 Explication des écrans d’affichage

Lorsque le variateur est prêt, l’écran du panneau de commande affiche l’écran d’ _accueil_ sur l’affichage principal. Par défaut, en tant que réglage d’usine, l’écran d’ _accueil_ affiche le réglage de la référence en mode local, comme illustré ci-dessous.

![](_img/p0025-05.png){width=208px}

**Illustration 3: Écran d’accueil**

Appuyer sur les boutons _Haut/Bas_ du panneau de commande pour basculer entre les éléments d’affichage.

**Affichages en mode local :** Les affichages suivants sont accessibles depuis le panneau de commande en mode _Local_ .

- Réglage de référence (Hz)

- Fréquence de sortie (Hz)

- Courant moteur (A)

- Couple (Nm)

<span id="page-26"></span>

- Tension Ucc (V)

- Puissance (kW)

- Affichage client (unité)<sup>(1)(1)</sup>

**Affichages en mode distant :** Les affichages suivants sont accessibles depuis le panneau de commande en mode _Distant_ .

- Fréquence de sortie (Hz)

- Courant moteur (A)

- Couple (Nm)

- Tension Ucc (V)

- Puissance (kW)

- Référence (%)

- Affichage client (unité)<sup>(1)</sup>

- Signal de retour (Unité)<sup>(1)</sup>

#### 3.2.4.3 Écran de groupe de menus et navigation

##### 3.2.4.3.1 Vue d’ensemble de l’écran de groupe de menus et navigation

Appuyer sur le bouton _Home/Menu_ pour basculer entre les écrans d’affichage et l’écran du groupe de paramètres.

Le menu se compose des éléments suivants :

- **Accès rapide :** Assistant de démarrage facilitant la configuration des réglages du moteur et le démarrage du moteur. Utiliser l’accès rapide pour configurer les données du moteur, les réglages de sélection d’application et les réglages du contrôle moteur étape par étape.

- **Tous les paramètres :** Pour afficher tous les paramètres des Variateurs de fréquence iC2-Micro.

- **Informations sur les événements :** Pour afficher tous les événements en cours et historiques, tels que les défauts dans les Variateurs de fréquence iC2-Micro.

Appuyer sur les flèches _Haut/Bas_ du panneau de commande pour sélectionner les fonctions du menu, comme illustré à la Illustration 4.

![](_img/p0026-21.png){width=11px}

![](_img/p0026-22.png){width=11px}

![](_img/p0026-23.png){width=11px}

![](_img/p0026-24.png){width=11px}

![](_img/p0026-25.png){width=11px}

![](_img/p0026-26.png){width=11px}

Accès rapide Tous les paramètres Informations sur les événements

**Illustration 4: Fonctions du menu**

##### 3.2.4.3.2 Navigation par accès rapide

L’accès rapide comprend les 3 fonctions suivantes pour une configuration facile des Variateurs de fréquence iC2-Micro étape par étape.

- **q1 – Réglage des données du moteur :** Permet de sélectionner d’abord le type de moteur, puis de saisir des données du moteur en fonction de la plaque signalétique du moteur.

**REMARQUE**

Après avoir terminé les réglages des données du moteur, il est recommandé d’exécuter l’adaptation automatique au moteur (AMA), si P 5.4.3 Principe Contrôle Moteur est réglé sur [1] VVC+.

Voir la procédure AMA au point <u>5.4.5 Adaptation automatique au moteur (AMA).</u>

<span id="page-27"></span>

- **q2 – Sélection d’application :** Permet de sélectionner des configurations d’applications types. Les sélections d’application sont des réglages de paramètres préconfigurés. 5 applications courantes prédéfinies sont prises en charge dans le variateur de fréquence iC2Micro, à savoir :

   - ¢ Mode de commande de vitesse

   - ¢ Mode de contrôle de process

   - ¢ Mode de commande de vitesses multiples

   - ¢ Mode de commande à 3 fils

   - ¢ Mode de commande de couple

Pour plus d’informations, voir 5.5.1 <u>Vue d’ensemble de la sélection d’application.</u>

**REMARQUE**

Pour optimiser la configuration de l’application, configurer des modifications essentielles des paramètres en fonction de la sélection d’application requise.

- **q3 – Réglage du contrôle moteur :** Permet de régler les données de contrôle moteur qui influencent les performances du moteur, telles que les rampes d’accélération et de décélération, la limite de référence, etc.

L’illustration suivante montre la procédure de réglage lors de l’utilisation de l’accès rapide pour démarrer le moteur.

![](_img/p0027-12.png){width=682px}

**Illustration 5: Fonctions d’accès rapide**

<span id="page-28"></span>

##### 3.2.4.3.3 Écran de groupe de paramètres et navigation

#### Vue d’ensemble

Appuyer sur les boutons _Haut/Bas_ pour sélectionner le menu _Tous les paramètres_ . Voir une vue d’ensemble des paramètres complets au point <u>3.2.4.3.1 Vue d’ensemble de l’écran de groupe de menus et navigation. Appuyer sur</u> _OK_ pour entrer dans les sous-menus.

Utiliser les boutons de navigation du panneau de commande pour naviguer entre les différents groupes de paramètres et à l’intérieur de ces derniers.

- Utiliser les boutons _Haut/Bas_ du panneau de commande pour accéder aux différents groupes de paramètres.

- Le bouton _Retour_ sert à naviguer jusqu’à un niveau supérieur et le bouton _OK_ jusqu’à un niveau inférieur dans les écrans des paramètres/groupes de paramètres.

La <u>Illustration 6</u> montre comment accéder à un paramètre. L’exemple considéré est le P 2.3.1 Activation du contrôleur de surtension.

![](_img/p0028-08.png){width=8px}

![](_img/p0028-09.png){width=9px}

![](_img/p0028-10.png){width=8px}

![](_img/p0028-11.png){width=9px}

![](_img/p0028-12.png){width=322px}

![](_img/p0028-13.png){width=8px}

![](_img/p0028-14.png){width=8px}

![](_img/p0028-15.png){width=9px}

![](_img/p0028-16.png){width=9px}

![](_img/p0028-17.png){width=70px}

![](_img/p0028-18.png){width=10px}

**Illustration 6: Navigation parmi les différents paramètres**

#### Modification des sélections dans un paramètre

Le P 5.5.4.1 Sélect. type rampe 1 est illustré dans cet exemple.

La Illustration 7 présente une vue d’ensemble des écrans pertinents lors de la modification des sélections dans un paramètre.

![](_img/p0028-23.png){width=682px}

**Illustration 7: Modification des sélections dans un paramètre**

1. Appuyer sur les boutons _Haut/Bas_ pour accéder au paramètre.

2. Appuyer sur _OK_ pour afficher le réglage de sélection actuel.

3. Appuyer sur _OK_ pour modifier la sélection.

   - Les numéros de sélection commencent à clignoter.

4. Utiliser les boutons _Haut/Bas_ pour parcourir les numéros de sélection.

5. Appuyer sur _OK_ au numéro de sélection requis.

   - Le clignotement s’arrête.

#### Modification de la valeur d’un paramètre

Le P 5.5.4.2 Temps d’accél. rampe 1 est illustré dans cet exemple.

La <u>Illustration 8</u> présente une vue d’ensemble des écrans pertinents lors de la modification de la valeur d’un paramètre.

<span id="page-29"></span>

**OK OKOK**

**Illustration 8: Modification de la valeur d’un paramètre**

1. Appuyer sur les boutons _Haut/Bas_ pour accéder au paramètre.

2. Appuyer sur _OK_ pour afficher la valeur actuelle du paramètre.

3. Appuyer à nouveau sur _OK_ pour modifier la valeur du paramètre.

Le dernier bit de la valeur clignote et indique l’emplacement du curseur.

4. Pour déplacer le curseur vers la gauche, utiliser la flèche gauche du panneau de commande.

   - Le clignotement indique l’emplacement actif du curseur, au niveau du chiffre.

5. Appuyer sur les boutons _Haut/Bas_ du panneau de commande pour augmenter ou diminuer la valeur du chiffre sur lequel le curseur est actif.

6. Appuyer sur le bouton _OK_ pour confirmer les modifications.

#### 3.2.4.4 Restauration des réglages par défaut

##### 3.2.4.4.1 Vue d’ensemble

Pour restaurer les paramètres par défaut, initialiser le variateur. L’initialisation peut se faire via le P 6.6.8 Mod. exploitation (recommandé) ou manuellement.

L’initialisation recommandée via le P 6.6.8 Mod. exploitation ne réinitialise pas les réglages suivants :

- Heures de fonctionnement.

- Sélections de communication série.

- Mémoire des défauts.

- Autres fonctions de surveillance.

- P 1.2.1 Réglages régionaux.

- P 4.4.1.4 Sens horaire.

L’initialisation manuelle efface toutes les données relatives au moteur, à la programmation, à la localisation et à la surveillance, et restaure les préréglages usine. L’initialisation manuelle ne réinitialise pas les informations suivantes :

- P 1.2.1 Réglages régionaux.

- P 4.4.1.4 Sens horaire.

- P 6.1.2 Heures de fonctionnement.

- P 6.1.5 Nombre de mises sous tension.

- P 6.1.6 Nombre Surtemp.

- P 6.1.7 Nombre Surtensions.

##### 3.2.4.4.2 Initialisation recommandée (via les paramètres)

1. Sélectionner P 6.6.8 Mod. exploitation et appuyer sur _OK_ .

2. Sélectionner [2] Initialisation et appuyer sur _OK_ .

<span id="page-30"></span>

3. Mettre l’unité hors tension et attendre que l’affichage s’éteigne.

4. Mettre l’unité sous tension. Les réglages des paramètres par défaut sont restaurés lors du démarrage. Cela peut prendre plus de temps que la normale.

5. Le défaut 80, Init. variateur, s’affiche à sa valeur par défaut.

6. Appuyer sur _Arrêt/Reset_ pour revenir au mode d’exploitation.

##### 3.2.4.4.3 Initialisation manuelle

1. Mettre l’unité hors tension et attendre que l’affichage s’éteigne.

2. Appuyer simultanément sur les boutons _Home/Menu_ et _OK_ lors de la mise sous tension de l’unité.

Les réglages d’usine par défaut sont restaurés pendant le démarrage. Cela peut prendre plus de temps que la normale.

### 3.2.5 Boutons et indicateurs du panneau de commande 2.0 OP2

![](_img/p0030-10.png){width=682px}

**Illustration 9: Vue d’ensemble du panneau de commande 2.0 OP2**

**Tableau 7: Description des éléments du panneau de commande**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Légende</strong></th><th><strong>Nom de l’élément</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Écran</td><td>Permet d’accéder au contenu et aux paramètres. L’écran fournit des informations détaillées sur l’état du variateur.</td></tr>
<tr><td>2</td><td>Home/Menu</td><td>• Bascule entre l’affichage d’état et le menu principal.<br>• Appuyer longuement pour accéder au menu de raccourcis permettant de lire et de modifier rapidement les paramètres.</td></tr>
<tr><td>3</td><td>Flèches et OK</td><td>• <strong>Flèches</strong> : Naviguer dans les différents écrans et menus, et régler les valeurs des paramètres.<br>• <strong>[OK]</strong> : Confirme les sélections et les données sur l’écran du panneau de commande.</td></tr>
<tr><td>4</td><td>Info</td><td>Fournit des informations relatives au variateur en appuyant sur le bouton Info depuis la page d’accueil, par exemple le type de variateur, le code du modèle commandé, le numéro de série du variateur, la version de l’application.</td></tr>
<tr><td>5</td><td>Arrêt/Reset</td><td>Arrête le fonctionnement du variateur.</td></tr>
</table>
</div>

<span id="page-31"></span>

**Tableau 7: Description des éléments du panneau de commande -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Légende</strong></th><th><strong>Nom de l’élément</strong></th><th><strong>Description</strong></th></tr>
<tr><td>6</td><td>LED OFF</td><td>Le voyant présente les états suivants :<br>• <strong>Allumé en continu :</strong> Le voyant est dans cet état lorsque :<br>• Le variateur n’est pas en modulation et est en roue libre.<br>• Le signal d’arrêt ou de roue libre est appliqué. Les temps de rampe, les protections et les fonctions d’arrêt peuvent prolonger cet état.<br>• <strong>Inactif :</strong> Le variateur fonctionne, un signal de démarrage est appliqué, et la sortie est active. Cela inclut également la rampe, le fonctionnement sur référence et l’AMA.</td></tr>
<tr><td>7</td><td>LED RUN</td><td>Le voyant présente les états suivants :<br>• <strong>Actif :</strong> Le variateur est en fonctionnement normal.<br>• <strong>Inactif :</strong> Le variateur s’est arrêté.<br>• <strong>Clignotement :</strong> Le voyant est dans cet état lorsque :<br>• Pendant le processus d’arrêt du moteur (rampe de décélération).<br>• ou le variateur a reçu un ordre RUN, mais aucune fréquence en sortie.</td></tr>
<tr><td>8</td><td>Run</td><td>Lance le fonctionnement du variateur.</td></tr>
<tr><td>9</td><td>REM/LOC</td><td>Permet de passer de la commande à distance à la commande locale.</td></tr>
<tr><td>10</td><td>Back</td><td>Permet de naviguer vers l’écran affiché précédemment ou vers un niveau de menu supérieur au menu actuel.</td></tr>
<tr><td>11</td><td>Indicateurs de statut du variateur</td><td>Les LED correspondantes indiquent l’état du variateur.<br>• <strong>[WARN]</strong> : Un voyant jaune allumé en continu indique un avertissement.<br>• <strong>[READY]</strong> : Un voyant vert allumé en continu indique que le variateur est prêt.<br>• <strong>[FAULT]</strong> : Un voyant rouge clignotant indique un défaut.</td></tr>
</table>
</div>

### 3.2.6 Configurations de base du panneau de commande 2.0 OP2

#### 3.2.6.1 Vue d’ensemble

Voici quelques-unes des configurations de base du panneau de commande :

- Afficher l’état du moteur et du variateur, y compris les avertissements et les défauts.

- Accéder aux menus pour afficher ou modifier les réglages des paramètres du variateur.

#### 3.2.6.2 Explication des écrans d’affichage

Lorsque le variateur est prêt, l’écran du panneau de commande 2.0 OP2 affiche l’ _Écran d’accueil_ . Par défaut, en réglage d’usine, l’ _Écran d’accueil_ s’affiche comme suit.

![](_img/p0031-10.png){width=682px}

*Illustration 10: Écran d’accueil*

<span id="page-32"></span>

- 1 l Le premier chiffre indique le process actif.<sup>(1)</sup> 2 l Sur les _Écrans d’affichage_ , la valeur avec l’unité après l’icône du point de consigne correspond aux données

- Le nombre entre parenthèses indique la de réglage de référence.

   - Le nombre entre parenthèses indique la programmation process.<sup>(2)</sup>

   - Sur les _Écrans de menu_ , la valeur avec l’unité (pas d’icône de point de consigne) correspond aux données de sortie.

- 3 **Icône de sens** : indique le sens de rotation du moteur. 4 **LOC/REM** : indique le mode de commande locale ou distance. l LOC : mode de commande locale. l REM : mode de commande distance.

- 5 **Valeur au centre** : indique la valeur d’affichage. 6 **Type d’affichage**

- _1) Sélectionner le process actif au paramètre_ P6.6.1 Process actif _._

_2) Sélectionner la programmation process au paramètre_ P6.6.2 Programmation process _._

#### Sélection du type d’affichage

Appuyer sur le bouton fléché _Haut_ ou _Bas_ du panneau de commande 2.0 OP2 dans l’ _Écran d’affichage_ . L’écran du panneau de commande permet de naviguer dans l’ordre des éléments d’affichage. Voir <u>3.2.4.2 Explication des écrans d’affichage.</u>

#### Réglage de référence en mode local

En mode local, appuyer sur le bouton _OK_ sur l’ _Écran d’affichage_ pour saisir le réglage de référence. La valeur de référence est valide immédiatement en appuyant sur les boutons fléchés _Haut_ , _Bas_ ou _Gauche_ pour le réglage.

![](_img/p0032-11.png){width=682px}

**Illustration 11: Réglage de la valeur de référence**

#### 3.2.6.3 Écran de menu et navigation

Utiliser le bouton _Home/Menu_ pour basculer entre l’ _Écran d’affichage_ et l’ _Écran de menu_ .

|0.0 Hz<br>1(1)|LOC|
|---|---|
|Menu||
|Quick Access||
|All Parameters||

**Illustration 12: Écran de menu**

Le _Menu_ principal comprend différentes fonctions qui sont présentées au Tableau 8.

**Tableau 8: Écran de menu**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Menu</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>Accès rapide</td><td>Accès rapide pour la configuration rapide d’un variateur. Voir 3.2.4.3.2 Navigation par accès rapide.</td></tr>
<tr><td>Tous les paramètres</td><td>Afficher et régler les paramètres.</td></tr>
<tr><td>Événements</td><td>Liste des événements (y compris les défauts et les avertissements survenus dans le variateur).</td></tr>
</table>
</div>

<span id="page-33"></span>

**Tableau 8: Écran de menu -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Menu</strong></th><th><strong>Fonction</strong></th></tr>
<tr><td>Régl.affich.</td><td>Régler la langue et le rétroéclairage de l’écran.</td></tr>
<tr><td>Sauvegarde et restaura-tion</td><td>Sauvegarder et restaurer les informations relatives au variateur.</td></tr>
</table>
</div>

Techniques de navigation de base

- Utiliser les boutons de navigation du panneau de commande 2.0 OP2 pour naviguer entre les différente fonctionnalités ou les différents groupes de paramètres et à l’intérieur de ces derniers.

- Utiliser le bouton _Retour_ pour passer à un niveau supérieur, et le bouton _OK_ pour passer à un niveau inférieur.

#### 3.2.6.4 Écrans de groupe de paramètres et navigation globale

Le menu _Tous les paramètres_ comprend tous les paramètres de configuration. Un écran type de groupe de paramètres est illustré cidessous.

![](_img/p0033-08.png){width=682px}

**Illustration 13: Écran de groupe de paramètres**

L’écran de groupe de paramètres contient les informations suivantes :

**Tableau 9: Tableau de légende**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Légende</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>État de contrôle du variateur. La valeur au centre sans icône de point de consigne indique la fréquence de sortie.</td></tr>
<tr><td>2</td><td>Nom du menu, du groupe et du paramètre actif actuellement dans le variateur.</td></tr>
<tr><td>3</td><td>Groupe, sous-groupe ou liste de paramètres.</td></tr>
<tr><td>4</td><td>Barre de défilement</td></tr>
</table>
</div>

#### 3.2.6.5 Modification des sélections dans un paramètre

Le paramètre P 5.5.4.1 Sélect. type rampe 1 est illustré dans cet exemple. Lorsqu’un paramètre présente des sélections, l’indice et le nom du paramètre sont surlignés en noir, comme indiqué.

![](_img/p0033-15.png){width=682px}

**Illustration 14: Modification des sélections dans un paramètre**

1. Pour afficher les sélections du paramètre, appuyer sur le bouton _OK_ . Les sélections disponibles pour le paramètre s’affichent. Une icône cochée devant la sélection indique le choix sélectionné.

<span id="page-34"></span>

1(1) 0.0 Hz LOC **Ramp 1 Type Selector** 0 Linear 1 Sine Ramp

**Illustration 15: Sélections dans un paramètre (exemple)**

2. Utiliser le bouton fléché _Haut_ ou _Bas_ pour parcourir les sélections.

|LOC<br>0.0 Hz<br>1(1)|
|---|
|**Ramp 1 Type Selector**|
|0 Linear|
|1 Sine Ramp|

**Illustration 16: Navigation dans les sélections (exemple)**

3. Appuyer sur le bouton _OK_ à la sélection requise. L’icône cochée se déplace vers cette sélection.

|LOC<br>0.0 Hz<br>1(1)|148.10|
|---|---|
|**Ramp 1 Type Selector**|e30bv|
|0 Linear||
|1 Sine Ramp||

**Illustration 17: Confirmation des sélections (exemple)**

#### 3.2.6.6 Modification de la valeur d’un paramètre

Le paramètre P 5.5.4.2 Temps d’accél. rampe 1 est illustré dans cet exemple, et la Illustration 18 montre le changement de valeur de 3 s à 5 s.

1. Accéder au paramètre P 5.5.4.2 Temps d’accél. rampe 1 et appuyer sur le bouton _OK_ .

2. Appuyer à nouveau sur le bouton _OK_ pour accéder à l’écran de modification des valeurs. Pour accéder aux valeurs avant ou après les décimales, utiliser les boutons fléchés _Gauche_ ou _Droit_ . Le chiffre est surligné en noir pour indiquer l’emplacement où le curseur est actif.

3. Utiliser le bouton fléché _Haut_ ou _Bas_ du panneau de commande 2.0 OP2 pour augmenter ou diminuer la valeur.

4. Appuyer sur le bouton _OK_ pour confirmer les modifications.

La Illustration 18 montre tous les écrans pertinents pour modifier la valeur d’un paramètre.

<span id="page-35"></span>

![](_img/p0035-01.png){width=557px}

**Illustration 18: Modification de la valeur d’un paramètre**

## 3.3 MyDrive® Insight

### 3.3.1 Vue d’ensemble de MyDrive® Insight

MyDrive® Insight est un outil logiciel indépendant des plateformes, qui prend en charge la mise en service, la configuration et la surveillance des Variateurs de fréquence iC2-Micro. Voici quelques-unes des fonctionnalités clés :

- Configuration et mise en service simples et rapides.

- Surveiller les variateurs dans le cadre des opérations quotidiennes.

- Collecter des données et des informations pour le dépannage, la maintenance et l’entretien.

- Découverte et accès à plusieurs variateurs sur un réseau.

- Interface utilisateur conviviale.

- Notifications et visualisations d’informations et d’événements en temps réel sur le variateur.

- Contrôle PC pour effectuer des opérations telles que le démarrage ou l’arrêt du variateur, la définition des références, la direction, le reset et la mise en roue libre du variateur.

- Mettre à jour des variateurs individuels.

- Sauvegarde et restauration des réglages des paramètres.

- Enregistrement et analyse des données pour le dépannage.

**REMARQUE**

La section est documentée pour MyDrive® Insight version 2.13.0 ou supérieure. S’assurer de désinstaller les versions inférieures de MyDrive® Insight du dispositif pour utiliser les dernières fonctions de MyDrive® Insight.

<span id="page-36"></span>

**REMARQUE**

La section MyDrive® Insight du guide d’application couvre des informations de base telles que la prise en main de MyDrive® Insight, l’accès et la visualisation ou la modification des paramètres, et le contrôle PC pour faire fonctionner le variateur à l’aide de MyDrive® Insight. Pour plus d’informations sur les différents écrans MyDrive®, l’aide intégrée dans MyDrive® Insight sera disponible dans les prochaines versions.

### 3.3.2 Prise en main de MyDrive® Insight

Tout d’abord, s’assurer que MyDrive® Insight est installé sur le dispositif (PC ou portable). Télécharger et installer MyDrive® Insight à partir [de MyDrive® Suite disponible sur https://suite.mydrive.danfoss.com/.](https://suite.mydrive.danfoss.com/)

1. Pour établir une connexion point à point entre le variateur et le dispositif, procéder de l’une des deux manières suivantes :

   - Connecter les fils de signal aux bornes RS-485 comme indiqué à l’arrière du capot. Un adaptateur classique peut être utilisé pour la connexion au port USB du dispositif.

   - Utiliser le port RJ45 sur le variateur à l’aide d’un adaptateur et d’un câble pour connecter le variateur au port USB du dispositif.

**REMARQUE**

La 1<sup>re</sup> méthode de connexion prend en charge toutes les fonctionnalités depuis MyDrive® Insight, y compris la mise à niveau du micrologiciel et le contrôle PC pour les opérations.

**REMARQUE**

La 2<sup>e</sup> méthode de connexion n’offre que des fonctionnalités limitées, par exemple la configuration des paramètres, la sauvegarde et la restauration des paramètres/projets, la mise en service, la surveillance et le diagnostic.

l Pour la 2<sup>e</sup> méthode de connexion, utiliser la vitesse de transmission fixe 115200 et l’adresse 1.

2. Après la mise sous tension du variateur et lorsque celui-ci est à l’état _Prêt_ , ouvrir MyDrive® Insight sur l’appareil.

3. Cliquer sur l’icône _Connexion directe_ , comme illustré.

![](_img/p0036-15.png){width=638px}

**Illustration 19: Établir la connexion**

4. Définir le type de connexion sur _Série_ et choisir le port série auquel le variateur a été connecté. Utiliser la vitesse de transmission et l’adresse correctes définies sur le variateur.

<span id="page-37"></span>

![](_img/p0037-01.png){width=638px}

**Illustration 20: Connexion en série**

- Une fois la connexion établie, l’ _écran Infos dispositif_ s’affiche.

3.3.3 Accès aux paramètres et explication des écrans des paramètres dans MyDrive® Insight

#### Accès aux paramètres

1. Pour accéder aux paramètres du variateur connecté, cliquer sur _Setup & Service_ (Configuration et entretien). Cela ouvre les menus liés à _Setup & Service_ (Configuration et entretien).

2. Cliquer sur _Paramètres_ → _En direct_ , comme indiqué.

<span id="page-38"></span>

![](_img/p0038-01.png){width=292px}

**Illustration 21: Configuration et entretien**

#### Vue d’ensemble de l’écran Parameters (Paramètres)

Voici une vue d’ensemble de l’écran _Parameters (Live)_ (Paramètres [en direct]) dans MyDrive® Insight, qui décrit l’écran _Parameters_ (Paramètres).

![](_img/p0038-06.png){width=611px}

**Illustration 22: Écran Paramètres**

<span id="page-39"></span>

**Tableau 10: Tableau de légende**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Légende</strong></th><th><strong>Nom</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Groupe de para-mètres</td><td>Naviguer dans les différents groupes de paramètres du variateur.</td></tr>
<tr><td>2</td><td>Bouton Rechercher</td><td>Pour trouver un paramètre spécifique.</td></tr>
<tr><td>3</td><td>Champ de valeur</td><td>Afficher et modifier la valeur ou la sélection d’un paramètre. Sur l’écran En direct, tous les paramètres du variateur sont affichés dans MyDrive® Insight.</td></tr>
<tr><td>4</td><td>Bouton de com-mande PC</td><td>Passer au contrôle via PC pour démarrer ou arrêter le variateur à l’aide de MyDrive® Insight.</td></tr>
</table>
</div>

#### Naviguer dans les différents groupes de paramètres

Le groupe de paramètres 4 Moteur est illustré dans cet exemple.

![](_img/p0039-05.png){width=610px}

**Illustration 23: Accès à un groupe de paramètres**

1. Cliquer sur le groupe de paramètres dans l’écran _Tous les paramètres_ .

2. Cliquer sur le sous-groupe de paramètres.

3. Répéter l’étape 2 jusqu’à ce que le niveau correct du sous-groupe de paramètres soit atteint pour trouver les paramètres spécifiques (4).

**REMARQUE**

Dans un sous-groupe de paramètres spécifique, seuls les paramètres pertinents pour le sous-groupe de paramètres sont accessibles.

#### Recherche d’un paramètre spécifique

1. Dans le champ _Rechercher_ , saisir le mot-clé requis. Un mot-clé peut être le nom d’un groupe de paramètres ou d’un sous-groupe de paramètres, ou le nom ou numéro d’un paramètre spécifique.

Contrôle moteur est illustré dans cet exemple. Il est possible d’accéder au groupe de paramètres et au paramètre spécifique depuis les résultats de la recherche.

<span id="page-40"></span>

![](_img/p0040-01.png){width=701px}

**Illustration 24: Bouton Rechercher**

### 3.3.4 Affichage et modification des réglages des paramètres

Dans un groupe de paramètres spécifique, tous les paramètres associés au groupe de paramètres sont affichés. En fonction du type d’accès du paramètre, il est possible d’afficher le réglage des paramètres ou de modifier la sélection ou la valeur actuelle du paramètre.

Le groupe de paramètres 4 Moteur est illustré dans cet exemple.

![](_img/p0040-06.png){width=682px}

**Illustration 25: Vue d’ensemble des paramètres**

**Tableau 11: Tableau de légende**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Nom du champ</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Indice</td><td>En fonction de l’arborescence du groupe de paramètres, l’indice détermine l’emplacement du para-mètre. L’indice n’est pas utilisé comme identificateur unique d’un paramètre.</td></tr>
<tr><td>2</td><td>Nom</td><td>Nom du paramètre.</td></tr>
<tr><td>3</td><td>État ou valeur du paramètre</td><td>Indique l’état ou la valeur actuel(le) d’un paramètre. Le paramètre affiché en gris clair ne peut pas être modifié.</td></tr>
<tr><td>4</td><td>Paramètres de sé-lection</td><td>Pour voir toutes les sélections disponibles pour le paramètre, cliquer sur la valeur dans le champ Va-leur.</td></tr>
<tr><td>5</td><td>Par défaut</td><td>Le réglage d’usine (valeur par défaut) du paramètre.</td></tr>
</table>
</div>

<span id="page-41"></span>

**Tableau 11: Tableau de légende -** (suite)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Numéro</strong></th><th><strong>Nom du champ</strong></th><th><strong>Description</strong></th></tr>
<tr><td>6</td><td>Plage de para-mètres</td><td>La valeur du paramètre peut être modifiée en fonction des plages définies (valeurs maximales et mi-nimales).</td></tr>
<tr><td>7</td><td>Unité</td><td>Le cas échéant, l’unité utilisateur du paramètre s’affiche dans le champ Unité.</td></tr>
<tr><td>8</td><td>Numéro</td><td>Le numéro de paramètre (PUN) est l’identifiant unique d’un paramètre pour les registres Modbus. Voir 6.1.6.2.8 Numéro de paramètre (PNU).</td></tr>
<tr><td>9</td><td>Aide</td><td>Cliquer sur le bouton ? pour afficher la description du paramètre. Pour des descriptions plus dé-taillées, voir 7.1 Lecture du tableau des paramètres.</td></tr>
<tr><td>10</td><td>Favori</td><td>Pour ajouter des paramètres aux favoris, cliquer sur le bouton.</td></tr>
<tr><td>11</td><td>Modifier et ré-initialiser les co-lonnes</td><td>Utiliser l’icône à trois points pour sélectionner les types de colonnes requis ou réinitialiser toutes les colonnes. L’ordre des colonnes peut être modifié en cliquant sur l’une d’entre elles et en la faisant glisser tout en maintenant le bouton de la souris enfoncé.</td></tr>
</table>
</div>

### 3.3.5 Commande PC pour faire fonctionner le variateur à l’aide de MyDrive® Insight

Pour faire fonctionner le variateur à l’aide de la commande PC, cliquez sur le bouton Panneau de commande dans MyDrive® Insight. La <u>Illustration 26 montre les différents écrans pour faire fonctionner le variateur via MyDrive® Insight.</u>

![](_img/p0041-05.png){width=682px}

**Illustration 26: Faire fonctionner le variateur à l’aide de MyDrive® Insight**

<span id="page-42"></span>

##### Pour accéder à la commande PC dans MyDrive® Insight et faire fonctionner le variateur, procéder comme suit :

1. Cliquer sur le bouton _DEMANDER CONTRÔLE_ .

2. Cliquer sur _Continue_ (Continuer) pour confirmer les conditions de fonctionnement sécurisées, tout en commandant le variateur à l’aide de MyDrive® Insight.

3. Utiliser les boutons _START_ (DÉMARRAGE), _STOP_ (ARRÊT), _STOP COAST_ (ARRÊT EN ROUE LIBRE) pour effectuer une opération du variateur.

4. Augmenter ou diminuer la vitesse de référence.

5. En cas de défaut, cliquer sur _RÉINITIALISER DÉFAUTS_ pour réinitialiser un variateur.

### 3.3.6 Sauvegarde du variateur

1. Pour sauvegarder le variateur, le sélectionner, puis aller dans _Setup & Services_ (Configuration et services) → _Parameters_ (Paramètres).

   - L’écran _Parameters Live_ (Paramètres en direct) s’affiche.

2. Cliquer sur l’icône comme indiqué sur la figure.

![](_img/p0042-11.png){width=638px}

**Illustration 27: Icône d’emplacement de sauvegarde**

-  Cela ouvre un écran permettant de sélectionner l’emplacement de la sauvegarde. Les emplacements de sauvegarde sont :

   - ¢ **Projet :** Sauvegarder un projet existant ou un nouveau projet.

<span id="page-43"></span>

![](_img/p0043-01.png){width=638px}

*Illustration 28: Emplacement de sauvegarde*

3. Cliquer sur _Next_ (Suivant). L’écran permet de spécifier un nom pour le fichier de sauvegarde.

4. Cliquer sur _Backup_ (Sauvegarder) pour démarrer la sauvegarde.

   -  Une fois la sauvegarde terminée, un écran apparaît avec une notification. Si une sauvegarde de projet est créée, elle s’affiche dans le menu de l’appareil dans la section _Parameters_ (Paramètres).

![](_img/p0043-05.png){width=593px}

*Illustration 29: Fichier de sauvegarde dans le menu*

### 3.3.7 Restauration des données sur le variateur

1. Pour restaurer des données sur le variateur, le sélectionner, puis aller dans _Setup & Services_ (Configuration et services) → _Parameters_ (Paramètres).

2. Cliquer sur l’icône comme indiqué dans l’image ci-dessous.

<span id="page-44"></span>

![](_img/p0044-02.png){width=638px}

**Illustration 30: Icône de restauration des données**

3. Sélectionner le projet source des données à restaurer sur le variateur.

![](_img/p0044-05.png){width=588px}

**Illustration 31: Source des données à restaurer**

4. Cliquer sur _Next_ (Suivant) et sélectionner un variateur source de sauvegarde.

5. Cliquer sur _Next_ (Suivant) et sélectionner une sauvegarde.

6. Sélectionner le contenu pour restaurer les données sur le variateur, puis cliquer sur _Next_ (Suivant).

   - Une fois la restauration des données réussie, un message s’affiche.

<span id="page-45"></span>

![](_img/p0045-01.png){width=593px}

**Illustration 32: Restauration effectuée**

<span id="page-46"></span>
